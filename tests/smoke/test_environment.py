"""Comprueba el navegador con una página local de datos sintéticos."""

import allure
import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
@pytest.mark.infrastructure
@allure.feature("Infraestructura")
@allure.story("Ejecución de Playwright y resultados Allure")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("El navegador completa un formulario local aislado")
def test_browser_form(page):
    with allure.step("Preparar un formulario sintético sin servicios externos"):
        page.set_content('''
            <label for="alias">Alias sintético</label><input id="alias">
            <button type="button" onclick="document.getElementById('result').textContent =
                'Procesado: ' + document.getElementById('alias').value">Confirmar</button>
            <p role="status" id="result"></p>
        ''')
    with allure.step("Completar el alias y confirmar"):
        page.get_by_label("Alias sintético").fill("QA-SINTETICO-001")
        page.get_by_role("button", name="Confirmar", exact=True).click()
    with allure.step("Esperado: se presenta el alias procesado"):
        expect(page.get_by_role("status")).to_have_text("Procesado: QA-SINTETICO-001")
        allure.attach(page.get_by_role("status").inner_text(), "Resultado obtenido",
                      allure.attachment_type.TEXT)
