from __future__ import annotations

import asyncio
import contextlib
import logging
from typing import TYPE_CHECKING, Any

from zcord._logging import setup_logging
from zcord.cache import Cache
from zcord.dispatch import dispatch
from zcord.gateway import Gateway
from zcord.http.client import HTTPClient
from zcord.missing import MISSING

if TYPE_CHECKING:
    from collections.abc import Callable

    from zcord.api.gateway.enums import GatewayEvent
    from zcord.api.gateway.models import GatewayPresenceUpdate
    from zcord.bitfields import Intents

__all__ = ["Bot"]

log = logging.getLogger(__name__)

type Listener = Callable[..., Any]
type ListenerDecorator = Callable[[Listener], Listener]


class EventDispatcher:
    """Route events to registered listeners."""

    def __init__(self) -> None:
        self._listeners: dict[str, list[tuple[Listener, bool]]] = {}
        self._tasks: set[asyncio.Task[None]] = set()

    def register(self, event: str, callback: Listener, *, once: bool) -> None:
        self._listeners.setdefault(event, []).append((callback, once))

    def fire(self, event: str, args: tuple[Any, ...]) -> None:
        listeners = self._listeners.get(event, [])
        self._listeners[event] = [
            listener for listener in listeners if not listener[1]
        ]

        for callback, _ in listeners:
            try:
                result = callback(*args)
            except Exception:
                log.exception("failed to dispatch event %s", event)
                continue
            if asyncio.iscoroutine(result):
                task = asyncio.create_task(result)
                self._tasks.add(task)
                task.add_done_callback(self._task_done)

    def _task_done(self, task: asyncio.Task[None]) -> None:
        self._tasks.discard(task)
        if not task.cancelled() and (exc := task.exception()) is not None:
            log.error("failed to dispatch event", exc_info=exc)


class Bot:
    """The user representation of your application."""

    def __init__(
        self,
        token: str,
        *,
        intents: Intents | None = None,
        presence: GatewayPresenceUpdate | MISSING = MISSING,
        large_threshold: int | MISSING = MISSING,
        max_message_cache: int = 1000,
    ) -> None:
        """
        Args:
            token:
                The bot token.
            intents:
                The intents to use for gateway connection.

                Notes:
                    You can leave it None for HTTP-only bot.
            presence:
                The initial presence for the gateway connection.
            large_threshold:
                Total number of members where the gateway stops sending \
                offline members in the guild member list. Between 50 and 250.
            max_message_cache:
                Maximum number of messages to keep in the cache.
        """
        self._http = HTTPClient(token)
        self.cache = Cache(max_messages=max_message_cache)
        self._dispatcher = EventDispatcher()

        if intents is None:
            log.warning(
                "no intents provided, bot will only perform HTTP requests."
            )
            self._gateway = None
        else:
            self._gateway = Gateway(
                http=self._http,
                token=token,
                intents=intents,
                presence=presence,
                large_threshold=large_threshold,
                dispatch=self._on_dispatch,
            )

    async def __aenter__(self) -> Bot:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.close()

    async def close(self) -> None:
        if self._gateway is not None:
            await self._gateway.close()
        await self._http.close()

    async def _on_dispatch(self, name: str, data: dict[str, Any]) -> None:
        try:
            args = dispatch(name, data, cache=self.cache)
        except Exception:
            log.exception("failed to handle gateway event %s", name)
            return
        self._dispatcher.fire(name, args)

    def on(
        self, event: str | GatewayEvent, callback: Listener | None = None
    ) -> Listener | ListenerDecorator:
        """Register a persistent event listener.

        Examples:
            === "Decorator"
                ```py
                @bot.on(GatewayEvent.READY)
                async def on_ready(user: User) -> None:
                    ...
                ```
            === "Callback"
                ```py
                def on_ready(user: User) -> None:
                    ...

                bot.on(GatewayEvent.READY, on_ready)
                ```
        """

        def _decorator(cb: Listener) -> Listener:
            self._dispatcher.register(str(event), cb, once=False)
            return cb

        if callback is None:
            return _decorator
        return _decorator(callback)

    def once(
        self,
        event: str | GatewayEvent,
        callback: Listener | None = None,
    ) -> Listener | ListenerDecorator:
        """Register a one-time event listener.

        Examples:
            See [`Bot.on`][zcord.Bot.on].
        """

        def _decorator(cb: Listener) -> Listener:
            self._dispatcher.register(str(event), cb, once=True)
            return cb

        if callback is None:
            return _decorator
        return _decorator(callback)

    async def start(self) -> None:
        """Start the bot and connect to the gateway."""
        if self._gateway is None:
            return
        await self._gateway.run()

    def run(self) -> None:
        """Setup logging and run the bot."""
        if not logging.getLogger("zcord").handlers:
            setup_logging()

        async def _main() -> None:
            try:
                await self.start()
            finally:
                await self.close()

        try:
            import uvloop

            log.debug("uvloop version %s", uvloop.__version__)
            uvloop.run(_main())
        except ImportError:
            with contextlib.suppress(KeyboardInterrupt):
                asyncio.run(_main())
