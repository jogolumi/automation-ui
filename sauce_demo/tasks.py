"""Tareas de navegación y autenticación."""

from dataclasses import dataclass, field

from abilities.browse_the_web import BrowseTheWeb
from interactions.ui import Click, Enter
from sauce_demo.ui import LOGIN_BUTTON, PASSWORD, USERNAME
from screenplay import Actor


@dataclass(frozen=True)
class OpenLogin:
    url: str

    def perform_as(self, actor: Actor) -> None:
        actor.ability_to(BrowseTheWeb).page.goto(self.url, wait_until="domcontentloaded")


@dataclass(frozen=True)
class SignIn:
    username: str = field(repr=False)
    password: str = field(repr=False)

    def perform_as(self, actor: Actor) -> None:
        actor.attempts_to(
            Enter(self.username, USERNAME),
            Enter(self.password, PASSWORD),
            Click(LOGIN_BUTTON),
        )
