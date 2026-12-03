"""Acceso a la página cuyo ciclo de vida administra pytest-playwright."""

from dataclasses import dataclass, field

from playwright.sync_api import Page


@dataclass(frozen=True)
class BrowseTheWeb:
    page: Page = field(repr=False)
