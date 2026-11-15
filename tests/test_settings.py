"""Verifica rechazos que protegen la configuración del entorno."""

import pytest

from config.settings import Settings


@pytest.mark.parametrize("value", ["0", "-1", "invalido"])
def test_reject_invalid_timeout(monkeypatch, value):
    monkeypatch.setenv("QA_TIMEOUT_MS", value)
    with pytest.raises(ValueError):
        Settings.from_environment()


@pytest.mark.parametrize("value", ["ftp://example.test", "https://user:secret@example.test", "https://example.test?token=x"])
def test_reject_unsafe_base_url(monkeypatch, value):
    monkeypatch.setenv("QA_BASE_URL", value)
    with pytest.raises(ValueError, match="QA_BASE_URL"):
        Settings.from_environment()
