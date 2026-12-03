# Automatización web con Python, Playwright, Pytest y Allure

Proyecto de automatización con Screenplay. Incluye dos recorridos de login contra Sauce Demo y 22 comprobaciones locales del entorno y del framework. Cada caso de navegador usa un contexto independiente y registra sus pasos en Allure.

## Empezar en Windows

Desde la raíz del repositorio, con Python 3.12 y PowerShell:

```powershell
py -3.12 scripts/setup_local.py
.\.venv\Scripts\python.exe -m pytest -m "not sauce_demo" -ra
```

El instalador crea `.venv`, instala las dependencias fijadas y descarga Chromium. La ejecución local debe mostrar **22 pruebas aprobadas**. Para ver el navegador mientras corre el smoke local:

```powershell
.\.venv\Scripts\python.exe -m pytest -m smoke --headed
```

La [guía de Windows](docs/ejecutar-en-windows.md) cubre la descarga del proyecto, Microsoft Edge y la generación del reporte HTML.

## Probar el login

Configura `QA_BASE_URL=https://www.saucedemo.com/`, `QA_USERNAME` y `QA_PASSWORD` en la misma sesión, con las credenciales públicas que muestra Sauce Demo. El listado completo de variables está en [.env.example](.env.example). El archivo sirve como referencia para configurar el entorno.

```powershell
.\.venv\Scripts\python.exe -m pytest -m sauce_demo -ra --alluredir=reports/sauce-demo-results --clean-alluredir
```

Se esperan **2 pruebas aprobadas**. El caso positivo comprueba el inventario. El negativo genera una contraseña incorrecta y verifica el rechazo en el formulario. Con esas variables, `pytest` sin filtro ejecuta los **24 casos**. Sin URL, los dos casos de Sauce Demo se omiten. Consulta los [comandos de PowerShell para introducir las credenciales](docs/ejecutar-en-windows.md#6-probar-el-login-de-sauce-demo).

## GitHub Actions y Allure

El flujo **QA Python en Windows** ejecuta las 22 pruebas locales en cada push a `main` y en los pull requests cuyo destino es `main`. En la página de cada ejecución, descarga el artefacto `allure-windows`. Incluye los resultados JSON y el reporte HTML, también cuando fallan las pruebas y se llega a generar el reporte. La retención es de 14 días. Para visualizarlo tras descomprimir el ZIP, ejecuta `allure open allure-report` desde la carpeta extraída con la CLI instalada.

Para correr también Sauce Demo desde GitHub, guarda sus credenciales de demostración como secretos del repositorio con los nombres `QA_USERNAME` y `QA_PASSWORD`. En **Actions → QA Python en Windows → Run workflow**, marca **Ejecutar también los dos casos contra Sauce Demo**. El flujo usa el sitio público de demostración como URL y ejecuta los 24 casos.

Localmente, los resultados se guardan en `reports/allure-results`. Se requiere Java y la CLI de Allure solo para generar o abrir el HTML. La [guía de Allure en Windows](docs/ejecutar-en-windows.md#reportes-allure-opcionales-para-empezar) incluye los comandos con la versión de CLI usada en CI.

## Añadir un caso

Usa [los casos de login](tests/e2e/test_sauce_demo_login.py) como plantilla.

1. Define los localizadores verificados en el `ui.py` del dominio, como [sauce_demo/ui.py](sauce_demo/ui.py).
2. Compón interacciones reutilizables en `tasks.py` y comprueba el resultado observable en `questions.py`.
3. En `tests/e2e/`, usa el fixture `actor` y declara los pasos con `attempts_to` y `asks_for`. Usa el marcador `sauce_demo` para los casos que dependan de esa aplicación externa.

Las pruebas del núcleo están en `tests/unit/` y las comprobaciones locales de navegador en `tests/smoke/`. Consulta la [guía de Screenplay](docs/fase2-screenplay.md) y las [decisiones de arquitectura](docs/arquitectura.md). El proyecto de Playwright para Node permanece como referencia histórica.

## Ejecutar en Linux

Tras instalar Python 3.12 y las bibliotecas de sistema de Chromium:

```bash
python3 scripts/setup_local.py
.venv/bin/python -m pytest -m "not sauce_demo" -ra
```

Con Chromium instalado por el sistema, puedes exportar `QA_BROWSER_EXECUTABLE` con su ruta y usar `python3 scripts/setup_local.py --omitir-descarga-navegador`. El instalador `scripts/setup.sh`, disponible en Linux, también instala la CLI de Allure cuando dispones de Java y npm.
