"""Pulsa un control con las comprobaciones y esperas de Playwright."""

from dataclasses import dataclass

from interactions.ui.target import Target
from screenplay import Actor


@dataclass(frozen=True)
class Click:
    target: Target

    def perform_as(self, actor: Actor) -> None:
        self.target.resolve_for(actor).click()
