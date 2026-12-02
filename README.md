# Automatización web con Python, Playwright, Pytest y Allure

## Fase 3 · Login de Sauce Demo

La suite comprueba que un usuario válido llega a `/inventory.html` y que una contraseña incorrecta muestra el mensaje de rechazo y deja al usuario en el formulario. Ambos casos usan Screenplay, Playwright y los pasos de Allure de la Fase 2.

Configura `QA_BASE_URL`, `QA_USERNAME` y `QA_PASSWORD` para ejecutar los dos escenarios con `pytest -m sauce_demo`. La [guía de Windows](docs/ejecutar-en-windows.md#6-probar-el-login-de-sauce-demo) incluye los comandos de PowerShell y el reporte.

## Fase 2: Screenplay mínimo disponible

Se incorporaron Actor, BrowseTheWeb, los contratos Interaction/Task/Question y las interacciones Click, Enter y Press. La [entrega de Fase 2](docs/fase2-screenplay.md) explica las decisiones, archivos, comandos, resultados, errores comunes y criterios de aceptación.

Para ejecutar la demostración en tu Windows, desde la raíz del proyecto:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/smoke/test_screenplay.py -v --headed
```

Resultado esperado: **4 passed**. La base de las Fases 1 y 2 tiene 22 casos. El ejemplo es un formulario local sintético, sin credenciales ni servicios externos.

## Empezar en tu computadora Windows

Sigue [la guía paso a paso para Windows](docs/ejecutar-en-windows.md). No necesitas ejecutar comandos de nube ni instalar Java/Node.js para la primera prueba. En PowerShell, dentro de la carpeta del proyecto:

```powershell
py -3.12 scripts/setup_local.py
.\.venv\Scripts\python.exe -m pytest tests/smoke/test_environment.py -v --headed
```

El primer comando instala las dependencias y Chromium en tu computadora; el segundo abre el navegador y ejecuta una prueba local. El resultado esperado es `1 passed`. Las instrucciones con `/workspace` que aparecen más abajo corresponden únicamente al entorno Linux en la nube.

## Fase 1: objetivo y alcance

Preparar una base reproducible y verificable para construir Screenplay en Fase 2. Se comprueba una interacción real de navegador con HTML local sintético; no se simula un login bancario ni se afirma acceso a una aplicación React. La revisión de las diez decisiones solicitadas, estructura mínima y arquitectura objetivo están en [docs/arquitectura.md](docs/arquitectura.md).

Decisión principal: usar fixtures de `pytest-playwright` para browser (sesión), context y page (prueba), con configuración inmutable por sesión. Evita duplicar su ciclo de vida. Cada prueba recibe un contexto independiente. No se crea Actor hasta Fase 2, ni fixtures vacíos para API o bases de datos. Las dependencias principales están en `requirements.txt`; `requirements.lock` fija también las transitivas de la instalación validada.

## Archivos y estructura actualizada

Los archivos nuevos completos se encuentran en `config/`, `tests/conftest.py`, `tests/test_settings.py`, `tests/smoke/test_environment.py`, `scripts/`, `docs/`, `requirements.txt`, `requirements.lock`, `pytest.ini`, `.env.example`, `.gitignore` y este README. `reports/` se genera y no se versiona. No se modificó la aplicación ni las pruebas JavaScript heredadas.

```text
config/                  # Configuración central sin secretos
tests/
  conftest.py            # Fixtures, etiquetas y evidencia de fallo
  test_settings.py       # Rechazo de configuración inválida
  smoke/test_environment.py
scripts/
  setup.sh               # Dependencias Python y Allure CLI
  install_edge.py        # Edge Linux x64 con SHA256 fijado
docs/arquitectura.md     # Revisión y estructura objetivo
```

El repositorio heredado incluye `pages/`, `tests/login.spec.js`, dependencias Node y reportes versionados. Pytest no ejecuta ese test JS. `npm test` sigue siendo un comando heredado sin implementación. Los workflows actuales de GitHub Actions son de Node; la migración de CI queda para la fase prevista de integración.

## Instalación reproducible en Linux x64

Requisitos: Python 3.12+, bibliotecas de sistema de Chromium, Node/npm para distribuir Allure CLI, Java 17+ para generar HTML, `dpkg-deb` para extraer Edge. El entorno actual dispone de Python 3.12, Node 24, Java 21 y `/usr/bin/chromium`. No se requiere Java ni npm para generar únicamente los resultados JSON de pytest.

```bash
cd /workspace/automation-ui
export QA_VENV_PATH=/workspace/automation-ui-venv
export QA_TOOLS_PATH=/workspace/automation-tools
export QA_BROWSER_EXECUTABLE=/usr/bin/chromium
bash scripts/setup.sh
export QA_EDGE_PATH=/workspace/automation-tools/edge
python3 scripts/install_edge.py
export QA_EDGE_EXECUTABLE="$QA_EDGE_PATH/opt/microsoft/msedge/msedge"
source "$QA_VENV_PATH/bin/activate"
```

`setup.sh` se puede repetir. La extracción de Edge descarga de nuevo el paquete oficial, valida el SHA256 fijado y lo extrae fuera del código. Para actualizarlo se deben verificar versión y digest oficiales antes de modificar el script. No se instalan clientes Oracle/AS400 ni se solicitan credenciales en esta fase.

En una máquina sin Chromium, omitir `QA_BROWSER_EXECUTABLE`: el script instala el navegador compatible de Playwright. Las dependencias Linux adicionales se instalan mediante `python -m playwright install-deps chromium` con permisos del sistema. La descarga requiere permitir `cdn.playwright.dev` y los destinos de redirección que indique Playwright; en este entorno dio 403 por dominio bloqueado. No desactivar TLS ni alterar certificados para resolverlo. La alternativa validada aquí es Chromium del sistema, cuya versión puede diferir de la empaquetada con Playwright.

## Configuración y ejecución

`.env.example` enumera las variables. No se carga automáticamente: exportar las necesarias en el shell o inyectarlas desde la configuración del entorno. `QA_ENV` es una etiqueta de ambiente; `QA_BASE_URL` debe configurarse para cada destino autorizado. El smoke local no necesita URL ni credenciales. `QA_TIMEOUT_MS` controla acciones, navegación y expectativas web. Las pruebas de login requieren `QA_USERNAME` y `QA_PASSWORD` cuando se configura `QA_BASE_URL`.

```bash
pytest -m smoke --alluredir=reports/smoke-chromium
pytest --browser chromium --browser-channel msedge -m smoke --alluredir=reports/smoke-edge
pytest --alluredir=reports/allure-results
pytest --headed -m smoke --alluredir=reports/smoke-headed
```

`--headed` requiere una sesión gráfica o Xvfb. La ejecución por defecto es headless. Edge usa `--browser chromium --browser-channel msedge`: no es un browser type diferente. Si Edge está instalado convencionalmente, no hace falta `QA_EDGE_EXECUTABLE`. Esa variable permite utilizar el paquete extraído y verificado por el script. No usar el ejecutable de Chromium como sustituto de Edge.

`pytest -m regression` y `pytest tests/e2e/` seleccionan los dos casos de Sauce Demo. Si `QA_BASE_URL` está vacía, Pytest los marca como omitidos.

## Allure: resultados y reporte

`allure-pytest` escribe JSON y adjuntos durante pytest. La CLI es una herramienta distinta: lee esos resultados y genera HTML. Usar un directorio nuevo por ejecución para no mezclar resultados antiguos. Las etiquetas incluyen ambiente, browser type y canal. Los pasos del smoke contienen esperado, aserción y resultado obtenido sintético.

```bash
/workspace/automation-tools/node_modules/.bin/allure generate reports/smoke-chromium --clean -o reports/allure-report
# En una máquina con visor local, fuera del onboarding:
allure open reports/allure-report
```

El primer comando funciona con la ruta instalada; el segundo requiere añadir `node_modules/.bin` de las herramientas a PATH. El onboarding valida archivos localmente y no ofrece enlaces de vista previa para localhost.

La captura de fallo se habilita con `QA_SCREENSHOT_ON_FAILURE=true`, exclusivamente en ambientes con datos sintéticos y almacenamiento autorizado. Está desactivada por defecto para evitar registrar información personal o bancaria. No se adjuntan variables, contraseñas, tokens, vídeos, traces ni DOM por defecto. El hook conserva la excepción original aunque falle la captura. Definir retención y permisos de artefactos antes de usarlo contra datos reales.

## Verificación y resultado esperado

Obligatorios: instalación repetible, importación/colección de pruebas, formulario real de Chromium y Edge, resultados Allure y generación HTML. Opcional para esta fase: modo headed, acceso remoto a la aplicación y CI; no son sustitutos del smoke local. Los casos de negocio empiezan tras implementar Screenplay.

```bash
python -m pip check
pytest --collect-only -q
pytest -q --alluredir=reports/verificacion
test -s reports/allure-report/index.html
```

Con Sauce Demo configurado se esperan 24 pruebas aprobadas. Sin `QA_BASE_URL` se esperan 22 aprobadas y 2 omitidas. `-m smoke` ejecuta cinco casos: uno de Fase 1 y cuatro de Fase 2. Verificar en los resultados Allure `status=passed`, etiquetas y pasos; abrir el HTML en un visor autorizado cuando se disponga de él.

También se validó el hook provocando un fallo deliberado en una prueba temporal **fuera de la suite**: pytest devolvió 1, el JSON mantuvo el error original y referenció una captura PNG no vacía. No añadir ese fallo a las pruebas normales ni contar esa ejecución como aprobada.

## Errores comunes y solución

| Síntoma | Diagnóstico y acción |
| --- | --- |
| Browser executable no existe | Ejecutar la instalación correspondiente o corregir la ruta exportada. |
| Download 403 | Revisar la política de dominios; utilizar el Chromium instalado si está autorizado. |
| Falta una biblioteca Linux | Instalar dependencias de Playwright con permisos del sistema. |
| Error de display | Usar headless o iniciar una sesión gráfica para `--headed`. |
| `allure` no encontrado | Usar la ruta completa de la CLI o añadirla a PATH. |
| Error Java | Instalar Java compatible; no confundirlo con el plugin Python. |
| Cero pruebas seleccionadas | Revisar marcador y alcance; no declararlo aprobado. |
| `QA_TIMEOUT_MS` inválido | Usar un entero positivo. |
| Sin adjunto al fallar | Revisar la política de evidencia y que la página siga abierta. |
| Datos antiguos en Allure | Utilizar una carpeta nueva por ejecución, sin borrar evidencias ajenas. |

## Criterios de aceptación y próximo incremento

La Fase 1 requiere que los checks obligatorios anteriores pasen, sin secretos nuevos versionados, con resultados distinguibles de los del proyecto legado. Headed y la aplicación real se mantienen como verificaciones separadas. El estado ejecutado de esta entrega se detalla en `docs/validacion-fase1.md`.
