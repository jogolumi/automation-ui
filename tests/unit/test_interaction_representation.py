"""Comprueba que la representación de entradas no incluya valores ingresados."""

import pytest

from examples.alias_form.tasks import SubmitAlias
from examples.alias_form.ui import ALIAS
from interactions.ui import Enter, Press


@pytest.mark.screenplay
def test_input_values_are_not_in_action_representations():
    value = "MARCADOR_SINTETICO_PRIVADO"
    for action in (Enter(value, ALIAS), Press(value, ALIAS), SubmitAlias(value)):
        assert value not in repr(action)
