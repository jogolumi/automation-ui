"""Consultas que esperan la señal de finalización del formulario controlado."""

from playwright.sync_api import expect

from examples.alias_form.ui import RESULT
from screenplay import Actor


class ProcessedAliasText:
    def answered_by(self, actor: Actor) -> str:
        result = RESULT.resolve_for(actor)
        expect(result).to_have_attribute("data-state", "processed")
        return result.inner_text()
