"""Localizadores de Sauce Demo basados en sus atributos data-test."""

from interactions.ui import Target

USERNAME = Target("Usuario", lambda page: page.locator('[data-test="username"]'))
PASSWORD = Target("Contraseña", lambda page: page.locator('[data-test="password"]'))
LOGIN_BUTTON = Target("Ingresar", lambda page: page.locator('[data-test="login-button"]'))
LOGIN_ERROR = Target("Error de login", lambda page: page.locator('[data-test="error"]'))
INVENTORY = Target("Inventario", lambda page: page.locator('[data-test="inventory-list"]'))
