"""Localizadores verificados contra tests/resources/alias_form.html."""

from interactions.ui import Target

ALIAS = Target("Alias sintético", lambda page: page.get_by_label("Alias sintético", exact=True))
CONFIRM = Target("Confirmar", lambda page: page.get_by_role("button", name="Confirmar", exact=True))
RESULT = Target("Resultado", lambda page: page.get_by_role("status", name="Resultado", exact=True))
VALIDATION = Target("Validación", lambda page: page.get_by_role("status", name="Validación", exact=True))
