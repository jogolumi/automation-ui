"""Reemplaza un valor sin enviar Tab ni otras teclas implícitas."""

from dataclasses import dataclass, field

from interactions.ui.target import Target
from screenplay import Actor


@dataclass(frozen=True)
class Enter:
    value: str = field(repr=False)
    target: Target

    def perform_as(self, actor: Actor) -> None:
        self.target.resolve_for(actor).fill(self.value)
