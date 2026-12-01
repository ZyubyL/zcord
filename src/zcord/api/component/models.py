from __future__ import annotations

from dataclasses import dataclass

from zcord.api.model import Model


@dataclass(frozen=True, slots=True)
class Component(Model): ...


@dataclass(frozen=True, slots=True)
class ComponentInteractionResponse(Model): ...
