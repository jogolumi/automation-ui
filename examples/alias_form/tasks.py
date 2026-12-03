"""Tarea reutilizable que representa el proceso del ejemplo local."""

from dataclasses import dataclass, field

from examples.alias_form.ui import ALIAS, CONFIRM
from interactions.ui import Click, Enter, Press
from screenplay import Actor


@dataclass(frozen=True)
class SubmitAlias:
    alias: str = field(repr=False)

    def perform_as(self, actor: Actor) -> None:
        actor.attempts_to(
            Enter(self.alias, ALIAS),
            Press("Tab", ALIAS),
            Click(CONFIRM),
        )
