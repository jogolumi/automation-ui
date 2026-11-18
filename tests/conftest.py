"""Extiende pytest-playwright sin duplicar la gestión de navegadores."""

import os
import warnings

import allure
import pytest
from playwright.sync_api import expect

from config.settings import Settings
from abilities.browse_the_web import BrowseTheWeb
from screenplay import Actor


@pytest.fixture(scope="session")
def settings():
    return Settings.from_environment()


@pytest.fixture
def actor(page):
    """Actor por prueba; Allure se conecta aquí y no dentro del núcleo."""
    return Actor("Analista QA", report_step=allure.step).who_can(BrowseTheWeb(page))


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args, pytestconfig):
    channel = pytestconfig.getoption("browser_channel")
    executable = os.getenv("QA_EDGE_EXECUTABLE") if channel == "msedge" else os.getenv("QA_BROWSER_EXECUTABLE")
    if executable:
        return {**browser_type_launch_args, "executable_path": executable}
    return browser_type_launch_args


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, settings):
    options = {**browser_context_args, "viewport": {"width": 1280, "height": 720}}
    if settings.base_url:
        options["base_url"] = settings.base_url
    return options


@pytest.fixture(autouse=True)
def configure_page(request, settings):
    if "page" in request.fixturenames:
        expect.set_options(timeout=settings.timeout_ms)
        page = request.getfixturevalue("page")
        page.set_default_timeout(settings.timeout_ms)
        page.set_default_navigation_timeout(settings.timeout_ms)


@pytest.fixture(autouse=True)
def report_environment(request, settings):
    allure.dynamic.label("ambiente", settings.environment)
    if "browser_name" in request.fixturenames:
        allure.dynamic.label("navegador", request.getfixturevalue("browser_name"))
    channel = request.config.getoption("browser_channel")
    allure.dynamic.label("canal", channel or "predeterminado")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    settings = item.funcargs.get("settings")
    page = item.funcargs.get("page")
    if not settings or not settings.screenshot_on_failure or page is None:
        return
    try:
        if not page.is_closed():
            allure.attach(page.screenshot(), name="Fallo con datos sintéticos",
                          attachment_type=allure.attachment_type.PNG)
    except Exception as error:
        # Un fallo de evidencia nunca sustituye la excepción de la prueba.
        warnings.warn(f"No se pudo capturar evidencia ({type(error).__name__})", stacklevel=1)
