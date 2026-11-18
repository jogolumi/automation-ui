# Ejecutar tu primera prueba en Windows

No necesitas usar el entorno en la nube. El código y las pruebas se ejecutarán en tu computadora.

## 1. Instalar Python

Instala Python 3.12 desde https://www.python.org/downloads/windows/ e incluye el Python Launcher (`py`) durante la instalación. Abre PowerShell y comprueba:

```powershell
py -3.12 --version
```

Debe mostrar `Python 3.12.x`. Si no reconoce `py`, cierra y vuelve a abrir PowerShell después de instalar Python. Si sigue sin reconocerlo, revisa que el instalador haya incluido Python Launcher.

## 2. Descargar el código

En https://github.com/jogolumi/automation-ui selecciona la rama `feat/python-qa-local-windows`. Pulsa **Code → Download ZIP**, descomprime el archivo y abre la carpeta donde aparecen `pytest.ini`, `requirements.lock` y `scripts`.

Dentro de esa carpeta, haz clic derecho y selecciona **Abrir en Terminal** (o abre PowerShell y entra a esa carpeta con `cd`). También puedes abrirla con Visual Studio Code y usar **Terminal → New Terminal**.

Si ya utilizas Git, puedes clonar esa rama:

```powershell
git clone --branch feat/python-qa-local-windows https://github.com/jogolumi/automation-ui.git
cd automation-ui
```

El ZIP permite empezar sin instalar Git. No necesitas Java ni Node.js para ejecutar la primera prueba.

## 3. Instalar las dependencias

Ejecuta dentro de la carpeta del proyecto:

```powershell
py -3.12 scripts/setup_local.py
```

Este comando crea `.venv`, instala las versiones fijadas de Python y descarga Chromium. Puede tardar varios minutos la primera vez. Es necesario tener acceso a Internet para esas descargas. Puedes repetir el comando si necesitas completar o actualizar la instalación.

No hace falta activar `.venv`, modificar la política de PowerShell ni configurar rutas de la nube.

## 4. Ejecutar una prueba y ver el navegador

```powershell
.\.venv\Scripts\python.exe -m pytest tests/smoke/test_environment.py -v --headed
```

Se abrirá Chromium, completará un formulario local con datos sintéticos, comprobará el resultado y cerrará el navegador. La ejecución puede ser rápida. Debes ver `PASSED` y `1 passed` en la terminal.

Es una prueba de instalación. Todavía no ingresa a la aplicación bancaria ni realiza un login real.

Para ejecutar sin ventana, omite `--headed`. Para ejecutar toda la suite:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

La suite actual tiene 22 casos: 17 sin navegador y cinco con navegador. Incluye la base de Fase 1 y el Screenplay mínimo de Fase 2.

Para ejecutar las cuatro demostraciones nuevas de Screenplay viendo el navegador:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/smoke/test_screenplay.py -v --headed
```

La [entrega de Fase 2](fase2-screenplay.md) explica Actor, capacidades, tareas, preguntas y los pasos anidados en Allure.

## 5. Probar con Microsoft Edge

Si Edge está instalado en Windows:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/smoke/test_environment.py -v --browser chromium --browser-channel msedge --headed
```

No utilices `scripts/install_edge.py` en Windows: ese script pertenece a la instalación Linux de la nube. No copies las variables `QA_BROWSER_EXECUTABLE` o `QA_EDGE_EXECUTABLE` de la nube a tu PC; Playwright encontrará los navegadores locales.

## Reportes Allure, opcionales para empezar

Las pruebas escriben resultados en `reports/allure-results`. Para convertirlos en un reporte HTML necesitas además Java 17+ y Node.js/npm. Una vez instalados:

```powershell
npm install --prefix .tools allure-commandline@2.36.0
.\.venv\Scripts\python.exe -m pytest --alluredir=reports/prueba-local
.\.tools\node_modules\.bin\allure.cmd generate reports/prueba-local --clean -o reports/allure-report
.\.tools\node_modules\.bin\allure.cmd open reports/allure-report
```

Utiliza una carpeta nueva para los resultados de cada ejecución que quieras conservar. No mezcles resultados antiguos con nuevos al analizar una ejecución.

## Si aparece un error

| Error | Qué hacer |
| --- | --- |
| No encuentra `scripts/setup_local.py` | Abre la terminal en la carpeta que contiene `scripts` y `pytest.ini`. |
| No encuentra `.venv\Scripts\python.exe` | Ejecuta primero el instalador y comprueba que terminó sin errores. |
| Falla la descarga de Chromium | Revisa la conexión, proxy o permisos de red; no desactives TLS. |
| Edge no está instalado | Ejecuta primero la prueba con Chromium o instala Edge desde Microsoft. |
| Aparece una ruta `/workspace/...` | Estás siguiendo la guía de nube; utiliza los comandos de esta guía de Windows. |

Si falla un paso, comparte el comando y el mensaje de error, sin contraseñas ni tokens.

## Qué se comprobó antes de entregarlo

El instalador local se ejecutó en Linux con descarga de navegador omitida y Chromium preinstalado. El código Python y el formulario funcionan en Chromium y Edge en Linux. La ejecución en Windows queda pendiente de comprobar en tu computadora: este entorno no dispone de Windows. El script utiliza las rutas y APIs de Python correspondientes a cada sistema.
