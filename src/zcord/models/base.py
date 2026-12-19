import dataclasses
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from enum import Enum, IntFlag
from typing import Any, ClassVar, Self

from zcord._image_data import ImageData
from zcord.missing import MISSING
from zcord.snowflake import Snowflake

type Payload = dict[str, Any]
type Loader = Callable[[Any], Any]
type Dumper = Callable[[Any], Any]


@dataclass(frozen=True)
class _FieldSpec:
    """Compiled load/dump recipe for one model field."""

    name: str
    key: str
    has_default: bool
    default: Any
    default_factory: Callable[[], Any] | None
    load: Loader
    dump: Dumper


def _dump_value(value: Any) -> Any:
    if isinstance(value, Snowflake):
        return str(value)
    if isinstance(value, Model):
        return value._to_payload()
    if isinstance(value, ImageData):
        return value.to_string()
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, dict):
        return {_dump_value(k): _dump_value(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [_dump_value(item) for item in value]
    return value


def _ensure_schema(cls: type[Model]) -> None:
    """Compile the schema once, after the dataclass decorator has run."""
    if "_schema" in cls.__dict__ or not dataclasses.is_dataclass(cls):
        return

    transforms: dict[str, Any] = {}
    for base in reversed(cls.__mro__):
        transforms.update(getattr(base, "_transforms", None) or {})

    specs: list[_FieldSpec] = []
    names: list[str] = []
    for f in dataclasses.fields(cls):
        names.append(f.name)
        if f.name.startswith("_"):
            continue
        has_default = f.default is not dataclasses.MISSING
        has_factory = f.default_factory is not dataclasses.MISSING
        specs.append(
            _FieldSpec(
                name=f.name,
                key=f.name,
                has_default=has_default or has_factory,
                default=None if has_factory else f.default,
                default_factory=(
                    f.default_factory
                    if has_factory
                    and f.default_factory is not dataclasses.MISSING
                    else None
                ),
                load=_compile_loader(transforms.get(f.name)),
                dump=_dump_value,
            )
        )

    cls._schema = tuple(specs)
    cls._field_names = tuple(names)


def _compile_loader(transform: Any) -> Loader:
    """Compile a transform into a fast payload loader."""
    if transform is None:
        return lambda value: value

    if isinstance(transform, type) and issubclass(transform, Model):
        from_payload = transform._from_payload

        def load_model(value: Any) -> Any:
            if isinstance(value, (tuple, list)):
                return tuple(from_payload(item) for item in value)
            return from_payload(value)

        return load_model

    def load_value(value: Any) -> Any:
        if isinstance(value, (tuple, list)):
            return tuple(transform(item) for item in value)
        if isinstance(transform, type) and issubclass(transform, IntFlag):
            return transform(int(value))
        return transform(value)

    return load_value


class Model:
    """Base class for Discord API models."""

    __slots__ = ()

    _schema: ClassVar[tuple[_FieldSpec, ...]] = ()
    _field_names: ClassVar[tuple[str, ...]] = ()
    _transforms: ClassVar[dict[str, Any]] = {}

    @classmethod
    def _from_payload(cls, payload: Payload) -> Self:
        _ensure_schema(cls)
        kwargs: dict[str, Any] = {}
        for spec in cls._schema:
            try:
                value = payload[spec.key]
            except KeyError:
                if spec.default_factory is not None:
                    kwargs[spec.name] = spec.default_factory()
                elif spec.has_default:
                    kwargs[spec.name] = spec.default
                else:
                    kwargs[spec.name] = MISSING
                continue
            kwargs[spec.name] = spec.load(value) if value is not None else value
        return cls(**kwargs)

    def _to_payload(self) -> Payload:
        _ensure_schema(type(self))
        self._check_before()
        payload: Payload = {}
        for spec in type(self)._schema:
            value = getattr(self, spec.name)
            if value is MISSING:
                continue
            dumped = spec.dump(value)
            payload[spec.key] = dumped
        return self._check_after(payload)

    def _copy(self, **changes: Any) -> Self:
        """Fast frozen copy for internal trusted updates."""
        _ensure_schema(type(self))
        cls = type(self)
        new = object.__new__(cls)
        for name in cls._field_names:
            if name in changes:
                object.__setattr__(new, name, changes.pop(name))
            else:
                object.__setattr__(new, name, getattr(self, name))
        if changes:
            raise TypeError(
                f"unknown field(s) for {cls.__name__}: {', '.join(changes)}"
            )
        return new

    def __replace__(self, **changes: Any) -> Self:
        return self._copy(**changes)

    def _merge(self, other: Self) -> Self:
        """Overlay `other` onto this model."""
        _ensure_schema(type(self))
        changes = {
            spec.name: getattr(other, spec.name)
            for spec in type(self)._schema
            if getattr(other, spec.name) is not MISSING
        }
        return self._copy(**changes) if changes else self

    def _check_before(self) -> None:
        pass

    def _check_after(self, payload: Payload) -> Payload:
        return payload
