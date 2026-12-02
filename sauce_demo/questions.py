"""Comprobaciones de los resultados de autenticación."""

from dataclasses import dataclass

from playwright.sync_api import expect

from abilities.browse_the_web import BrowseTheWeb
from sauce_demo.ui import INVENTORY, LOGIN_BUTTON, LOGIN_ERROR
from screenplay import Actor


@dataclass(frozen=True)
class InventoryIsVisible:
    url: str

    def answered_by(self, actor: Actor) -> None:
        expect(actor.ability_to(BrowseTheWeb).page).to_have_url(self.url)
        expect(INVENTORY.resolve_for(actor)).to_be_visible()


@dataclass(frozen=True)
class LoginIsRejected:
    url: str

    def answered_by(self, actor: Actor) -> None:
        error = LOGIN_ERROR.resolve_for(actor)
        expect(error).to_be_visible()
        expect(error).to_have_text(
            "Epic sadface: Username and password do not match any user in this service"
        )
        expect(actor.ability_to(BrowseTheWeb).page).to_have_url(self.url)
        expect(LOGIN_BUTTON.resolve_for(actor)).to_be_visible()
