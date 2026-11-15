"""Prepara el entorno local en Windows, macOS o Linux sin activar scripts del shell."""

import argparse
import os
from pathlib import Path
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--omitir-descarga-navegador",
        action="store_true",
        help="Instala solo las dependencias; requiere un navegador ya configurado.",
    )
    options = parser.parse_args()
    if sys.version_info < (3, 12):
        print("Se requiere Python 3.12 o superior.", file=sys.stderr)
        return 1

    root = Path(__file__).resolve().parents[1]
    venv = root / ".venv"
    python = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    try:
        subprocess.run([sys.executable, "-m", "venv", str(venv)], cwd=root, check=True)
        subprocess.run(
            [str(python), "-m", "pip", "install", "-r", "requirements.lock"],
            cwd=root, check=True,
        )
        if not options.omitir_descarga_navegador:
            subprocess.run(
                [str(python), "-m", "playwright", "install", "chromium"],
                cwd=root, check=True,
            )
        subprocess.run([str(python), "-m", "pip", "check"], cwd=root, check=True)
    except subprocess.CalledProcessError as error:
        print("La instalación no terminó. Revisa el error anterior y vuelve a ejecutarla tras corregirlo.",
              file=sys.stderr)
        return error.returncode

    print("Dependencias listas. Ejecuta la prueba desde la carpeta del proyecto:")
    print(f'"{python}" -m pytest tests/smoke/test_environment.py -v --headed')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
