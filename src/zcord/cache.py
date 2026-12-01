from __future__ import annotations

from collections import OrderedDict
from typing import TYPE_CHECKING

from zcord.api.channel.models import Channel
from zcord.api.guild.models import Guild
from zcord.api.message.models import Message
from zcord.api.user.models import User
from zcord.missing import MISSING

if TYPE_CHECKING:
    from collections.abc import Callable

    from zcord.snowflake import Snowflake

Key = tuple[int, ...]


def _key(*parts: int | Snowflake | None | MISSING) -> Key | None:
    out: list[int] = []
    for part in parts:
        if part is None or part is MISSING:
            return None
        out.append(int(part))
    return tuple(out)


class Store[T]:
    """Keyed store with optional secondary indexes.

    Secondary indexes map an index key to primary keys, \
    which makes related object lookups and cascade removals cheap.
    """

    def __init__(
        self,
        key: Callable[[T], Key | None],
        *,
        indexes: dict[str, Callable[[T], Key | None]] | None = None,
    ) -> None:
        self._key = key
        self._indexers = indexes or {}

        self._items: OrderedDict[Key, T] = OrderedDict()
        self._indexes: dict[str, dict[Key, set[Key]]] = {
            name: {} for name in self._indexers
        }

    def get(self, key: Key | None) -> T | None:
        """
        Returns:
            The stored value for `key`, or `None` on cache miss.
        """
        if key is None:
            return None
        return self._items.get(key)

    def set(self, value: T) -> T | None:
        """Upsert the value to the cache.

        Returns:
            The previous value, if any.
        """
        if (key := self._key(value)) is None:
            return None
        if (old := self._items.pop(key, None)) is not None:
            self._unlink(key, old)
        self._items[key] = value
        self._link(key, value)
        return old

    def remove(self, key: Key | None) -> T | None:
        """Remove the value for `key` in the cache.

        Returns:
            The removed value, or `None` on cache miss.
        """
        if key is None:
            return None
        if (old := self._items.pop(key, None)) is not None:
            self._unlink(key, old)
        return old

    def get_by(self, index: str, key: Key | None) -> tuple[T, ...]:
        """
        Returns:
            All values matching `key` in a secondary index.
        """
        if key is None:
            return ()
        keys = self._indexes[index].get(key, ())
        return tuple(self._items[k] for k in keys if k in self._items)

    def remove_by(self, index: str, key: Key | None) -> tuple[T, ...]:
        """Remove all values matching `key` in a secondary index.

        Returns:
            The removed values.
        """
        if key is None:
            return ()
        keys = tuple(self._indexes[index].get(key, ()))
        return tuple(
            item
            for item_key in keys
            if (item := self.remove(item_key)) is not None
        )

    def all(self) -> tuple[T, ...]:
        """
        Returns:
            All stored values in cache.
        """
        return tuple(self._items.values())

    def __len__(self) -> int:
        return len(self._items)

    def clear(self) -> None:
        """Remove all stored values and index entries."""
        self._items.clear()
        for bucket in self._indexes.values():
            bucket.clear()

    def _link(self, key: Key, value: T) -> None:
        for name, indexer in self._indexers.items():
            if (idx_key := indexer(value)) is None:
                continue
            self._indexes[name].setdefault(idx_key, set()).add(key)

    def _unlink(self, key: Key, value: T) -> None:
        for name, indexer in self._indexers.items():
            if (idx_key := indexer(value)) is None:
                continue
            if (bucket := self._indexes[name].get(idx_key)) is None:
                continue
            bucket.discard(key)
            if not bucket:
                self._indexes[name].pop(idx_key, None)


class BoundedStore[T](Store[T]):
    """Store that evicts least recently used values when full."""

    def __init__(
        self,
        key: Callable[[T], Key | None],
        *,
        indexes: dict[str, Callable[[T], Key | None]] | None = None,
        max_size: int = 1000,
    ) -> None:
        """
        Raises:
            ValueError: `max_size` is less than 1.
        """
        if max_size < 1:
            raise ValueError("max_size must be at least 1")

        super().__init__(key, indexes=indexes)
        self._max_size = max_size

    def get(self, key: Key | None) -> T | None:
        """Get the stored value for `key` and refresh its recency.

        Returns:
            The stored value.
        """
        if key is None:
            return None
        if (value := self._items.get(key)) is not None:
            self._items.move_to_end(key)
        return value

    def set(self, value: T) -> T | None:
        """Upsert a value, refresh its recency, evict oldest value if full."""
        if (key := self._key(value)) is None:
            return None
        if (old := self._items.pop(key, None)) is not None:
            self._unlink(key, old)
        self._items[key] = value
        self._items.move_to_end(key)
        self._link(key, value)
        while len(self._items) > self._max_size:
            evicted_key, evicted = self._items.popitem(last=False)
            self._unlink(evicted_key, evicted)
        return old


class Cache:
    """In-memory cache for gateway objects."""

    def __init__(self, *, max_messages: int = 1000) -> None:
        """Create cache stores.

        Args:
            max_messages:
                Maximum number of messages to keep.
        """
        self.guilds = Store[Guild](key=lambda g: _key(g.id))
        self.channels = Store[Channel](
            key=lambda c: _key(c.id),
            indexes={"guild": lambda c: _key(c.guild_id)},
        )
        self.users = Store[User](key=lambda u: _key(u.id))
        self.messages = BoundedStore[Message](
            key=lambda m: _key(m.channel_id, m.id),
            indexes={"channel": lambda m: _key(m.channel_id)},
            max_size=max_messages,
        )

    def remove_guild(self, guild_id: int | Snowflake) -> Guild | None:
        """Remove a guild and cascade remove its channels and messages."""
        guild = self.guilds.remove(_key(guild_id))
        for channel in self.channels.remove_by("guild", _key(guild_id)):
            self.messages.remove_by("channel", _key(channel.id))
        return guild

    def remove_channel(self, channel_id: int | Snowflake) -> Channel | None:
        """Remove a channel and cascade remove its messages."""
        channel = self.channels.remove(_key(channel_id))
        self.messages.remove_by("channel", _key(channel_id))
        return channel

    def hydrate_user(self, user: User) -> User:
        if (cached := self.users.get(_key(user.id))) is not None:
            return cached._merge(user)
        return user

    def upsert_user(self, user: User) -> tuple[User | None, User]:
        user = self.hydrate_user(user)
        if (old := self.users.get(_key(user.id))) is not None:
            user = old._merge(user)
        self.users.set(user)
        return old, user

    def upsert_guild(self, guild: Guild) -> tuple[Guild | None, Guild]:
        if (old := self.guilds.get(_key(guild.id))) is not None:
            guild = old._merge(guild)
        self.guilds.set(guild)
        return old, guild

    def upsert_channel(
        self, channel: Channel
    ) -> tuple[Channel | None, Channel]:
        if (old := self.channels.get(_key(channel.id))) is not None:
            channel = old._merge(channel)
        self.channels.set(channel)
        return old, channel

    def upsert_message(
        self, message: Message
    ) -> tuple[Message | None, Message]:
        if message.author is not MISSING:
            _, author = self.upsert_user(message.author)
            message = message._copy(author=author)

        if (
            old := self.messages.get(_key(message.channel_id, message.id))
        ) is not None:
            message = old._merge(message)
        self.messages.set(message)
        return old, message
