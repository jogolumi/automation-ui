#!/usr/bin/env bash
# Prepara dependencias sin modificar el código ni las pruebas heredadas.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -c 'import sys; assert sys.version_info >= (3, 12), "Se requiere Python 3.12 o superior"'
venv_path="${QA_VENV_PATH:-.venv}"
python3 -m venv "$venv_path"
"$venv_path/bin/python" -m pip install -r requirements.lock
# Chromium del sistema es una alternativa explícita para redes restringidas.
if [[ -n "${QA_BROWSER_EXECUTABLE:-}" ]]; then
    test -x "$QA_BROWSER_EXECUTABLE"
else
    "$venv_path/bin/python" -m playwright install chromium
fi
command -v java >/dev/null
command -v npm >/dev/null
tools_path="${QA_TOOLS_PATH:-$PWD/.tools}"
npm install --prefix "$tools_path" --cache "${QA_NPM_CACHE:-$tools_path/npm-cache}" --no-audit --no-fund allure-commandline@2.36.0
