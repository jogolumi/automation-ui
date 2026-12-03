"""Localizador semántico resuelto sobre la página del actor en cada operación."""

from collections.abc import Callable
from dataclasses import dataclass, field

from playwright.sync_api import Locator, Page

from abilities.browse_the_web import BrowseTheWeb
from screenplay import Actor


@dataclass(frozen=True)
class Target:
    name: str
    locate: Callable[[Page], Locator] = field(repr=False)

    def resolve_for(self, actor: Actor) -> Locator:
        return self.locate(actor.ability_to(BrowseTheWeb).page)
