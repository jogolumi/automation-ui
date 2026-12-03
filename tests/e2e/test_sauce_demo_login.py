"""Recorridos de login de Sauce Demo en contextos de navegador independientes."""

import os
from uuid import uuid4

import allure
import pytest

from sauce_demo.questions import InventoryIsVisible, LoginIsRejected
from sauce_demo.tasks import OpenLogin, SignIn


pytestmark = [pytest.mark.regression, pytest.mark.sauce_demo]


@pytest.fixture
def login_url(settings):
    if not settings.base_url:
        pytest.skip("Configura QA_BASE_URL para ejecutar el login de Sauce Demo")
    return settings.base_url.rstrip("/") + "/"


@pytest.fixture
def credentials(login_url):
    names = ("QA_USERNAME", "QA_PASSWORD")
    values = tuple(os.getenv(name, "") for name in names)
    missing = [name for name, value in zip(names, values) if not value.strip()]
    if missing:
        pytest.fail(f"Configura las variables requeridas: {', '.join(missing)}", pytrace=False)
    return values


@allure.feature("Login de Sauce Demo")
@allure.title("El usuario con credenciales válidas accede al inventario")
def test_login_accepts_valid_credentials(login_url, credentials, actor):
    actor.attempts_to(OpenLogin(login_url), SignIn(*credentials))
    actor.asks_for(InventoryIsVisible(login_url + "inventory.html"))


@allure.feature("Login de Sauce Demo")
@allure.title("El usuario con contraseña incorrecta permanece en el login")
def test_login_rejects_incorrect_password(login_url, credentials, actor):
    username, _ = credentials
    incorrect_password = f"invalid-{uuid4().hex}"
    actor.attempts_to(OpenLogin(login_url), SignIn(username, incorrect_password))
    actor.asks_for(LoginIsRejected(login_url))
