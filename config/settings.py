"""Lee configuración sin cargar ni registrar secretos."""

import os
from dataclasses import dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True)
class Settings:
    environment: str
    base_url: str | None
    timeout_ms: int
    screenshot_on_failure: bool

    @classmethod
    def from_environment(cls) -> "Settings":
        timeout = int(os.getenv("QA_TIMEOUT_MS", "10000"))
        if timeout <= 0:
            raise ValueError("QA_TIMEOUT_MS debe ser un entero positivo")
        base_url = os.getenv("QA_BASE_URL") or None
        if base_url:
            url = urlsplit(base_url)
            if url.scheme not in {"http", "https"} or not url.hostname:
                raise ValueError("QA_BASE_URL debe ser una URL HTTP o HTTPS válida")
            if url.username or url.password or url.query or url.fragment:
                raise ValueError("QA_BASE_URL no debe contener credenciales, consultas ni fragmentos")
        evidence = os.getenv("QA_SCREENSHOT_ON_FAILURE", "false").lower()
        if evidence not in {"true", "false"}:
            raise ValueError("QA_SCREENSHOT_ON_FAILURE debe ser true o false")
        return cls(os.getenv("QA_ENV", "desarrollo"), base_url, timeout, evidence == "true")
