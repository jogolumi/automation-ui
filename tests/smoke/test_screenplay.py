"""Verifica Screenplay con el navegador real y un formulario sintético controlado."""

from pathlib import Path

import allure
import pytest
from playwright.sync_api import expect

from examples.alias_form.questions import ProcessedAliasText
from examples.alias_form.tasks import SubmitAlias
from examples.alias_form.ui import ALIAS, CONFIRM, VALIDATION
from interactions.ui import Click, Enter, Press

pytestmark = [pytest.mark.smoke, pytest.mark.screenplay, pytest.mark.infrastructure]


@pytest.fixture
def alias_form(page):
    resource = Path(__file__).resolve().parents[1] / "resources" / "alias_form.html"
    page.set_content(resource.read_text(encoding="utf-8"))


@allure.feature("Screenplay mínimo")
@allure.story("Composición de tareas, interacciones y preguntas")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("El actor registra un alias mediante una tarea reutilizable")
@pytest.mark.parametrize("alias", ["QA-SINTETICO-001", "QA-SINTETICO-002"])
def test_actor_submits_alias(actor, alias_form, alias):
    actor.attempts_to(SubmitAlias(alias))
    with allure.step("Esperado: el resultado contiene el alias sintético procesado"):
        obtained = actor.asks_for(ProcessedAliasText())
        assert obtained == f"Procesado: {alias}"
        allure.attach(obtained, "Resultado obtenido sintético", allure.attachment_type.TEXT)


@allure.feature("Screenplay mínimo")
@allure.story("Tab explícito para confirmar un campo")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Enter escribe sin confirmar automáticamente el campo")
def test_enter_does_not_implicitly_press_tab(actor, alias_form):
    actor.attempts_to(Enter("QA-SINTETICO-TAB", ALIAS))
    with allure.step("Esperado: el campo conserva el foco y falta su validación"):
        expect(ALIAS.resolve_for(actor)).to_be_focused()
        expect(CONFIRM.resolve_for(actor)).to_be_disabled()
        expect(VALIDATION.resolve_for(actor)).to_have_text("")

    actor.attempts_to(Press("Tab", ALIAS))
    with allure.step("Esperado: Tab dispara la validación y habilita Confirmar"):
        expect(VALIDATION.resolve_for(actor)).to_have_text("Alias validado")
        expect(CONFIRM.resolve_for(actor)).to_be_enabled()

    actor.attempts_to(Click(CONFIRM))
    assert actor.asks_for(ProcessedAliasText()) == "Procesado: QA-SINTETICO-TAB"


@allure.feature("Screenplay mínimo")
@allure.story("Confirmación mediante teclado")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Press envía Enter al botón indicado")
def test_actor_can_confirm_using_the_keyboard(actor, alias_form):
    actor.attempts_to(
        Enter("QA-SINTETICO-TECLADO", ALIAS),
        Press("Tab", ALIAS),
        Press("Enter", CONFIRM),
    )
    assert actor.asks_for(ProcessedAliasText()) == "Procesado: QA-SINTETICO-TECLADO"
