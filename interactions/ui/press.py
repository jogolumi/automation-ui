"""Envía una tecla explícita al control indicado."""

from dataclasses import dataclass, field

from interactions.ui.target import Target
from screenplay import Actor


@dataclass(frozen=True)
class Press:
    key: str = field(repr=False)
    target: Target

    def perform_as(self, actor: Actor) -> None:
        self.target.resolve_for(actor).press(self.key)
