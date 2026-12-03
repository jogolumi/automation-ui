# Fase 2: Screenplay mínimo

## 1. Objetivo concreto

Permitir que un actor ejecute acciones técnicas, componga una tarea y consulte un resultado con el navegador real. El alcance es el formulario local sintético. No hay login real ni flujos bancarios en esta fase.

## 2. Decisiones técnicas

- `Actor` administra capacidades por tipo concreto. `who_can` rechaza duplicados sin cambiar parcialmente el actor. `ability_to` conserva el tipo del resultado y explica las capacidades ausentes.
- `Interaction` y `Task` son nombres para el mismo contrato estructural `Performable`. La diferencia es semántica: una interacción realiza una acción técnica y una tarea compone un proceso. No hay clases base con métodos vacíos que deban implementarse para poder ejecutar el código. Los puntos suspensivos de los Protocol declaran contratos de tipado, no implementaciones pendientes.
- `Question[T]` usa `answered_by` y devuelve un valor de tipo `T`. Las clases concretas no necesitan heredar de los Protocol.
- `BrowseTheWeb` contiene la página creada por pytest-playwright. No abre ni cierra navegadores, por lo que conserva el aislamiento de Fase 1.
- `Target` resuelve una función `Page -> Locator` sobre la página del actor al ejecutar una acción. Evita almacenar páginas globales y mantiene los selectores en un solo archivo. El nombre del Target debe describir el control, sin datos personales.
- `Enter(valor, destino)`, `Click(destino)` y `Press(tecla, destino)` son dataclasses inmutables. No se crean builders para escribir estas operaciones.
- El fixture inyecta `allure.step` como `report_step`. Sin ese parámetro, Actor usa un contexto sin reportería. El núcleo no importa Allure ni Playwright.
- Los títulos de paso incluyen únicamente el tipo de operación; no serializan argumentos ni el actor. Los valores de Enter, Press y SubmitAlias se excluyen de `repr`. Esto no sustituye la política de protección de capturas, excepciones de terceros y datos de prueba.
- La tarea de ejemplo vive en `examples/`, sin inventar un dominio bancario. El formulario requiere perder foco para habilitar el botón; Tab se ejecuta explícitamente.

## 3. Estructura actualizada

```text
screenplay/{__init__.py,actor.py,contracts.py,exceptions.py}
abilities/{__init__.py,browse_the_web.py}
interactions/
  __init__.py
  ui/{__init__.py,target.py,click.py,enter.py,press.py}
examples/
  __init__.py
  alias_form/{__init__.py,ui.py,tasks.py,questions.py}
tests/
  conftest.py
  resources/alias_form.html
  unit/{test_actor.py,test_interaction_representation.py}
  smoke/{test_environment.py,test_screenplay.py}
  test_settings.py
```

Se mantienen `config/`, los scripts de instalación y los archivos de dependencias de Fase 1. No se agregan bibliotecas nuevas.

## 4. Archivos nuevos o modificados

Los archivos completos de los componentes nuevos están en las carpetas del árbol anterior. `tests/conftest.py` agrega el fixture `actor`; `pytest.ini` registra el marcador `screenplay`; README y la guía de Windows incorporan los comandos de Fase 2. `tests/smoke/test_environment.py` y las pruebas de configuración originales permanecen intactas.

## 5. Código de uso

La siguiente prueba es ejecutable con el fixture local `alias_form` de `tests/smoke/test_screenplay.py`:

```python
from examples.alias_form.questions import ProcessedAliasText
from examples.alias_form.tasks import SubmitAlias


def test_actor_submits_alias(actor, alias_form):
    actor.attempts_to(SubmitAlias("QA-SINTETICO-001"))
    assert actor.asks_for(ProcessedAliasText()) == "Procesado: QA-SINTETICO-001"
```

`SubmitAlias` compone exactamente estas interacciones:

```python
actor.attempts_to(
    Enter(self.alias, ALIAS),
    Press("Tab", ALIAS),
    Click(CONFIRM),
)
```

El código completo de la tarea, con sus importaciones, está en `examples/alias_form/tasks.py`. Los imports de las interacciones públicas son `from interactions.ui import Click, Enter, Press`.

El fixture construye el actor así:

```python
Actor("Analista QA", report_step=allure.step).who_can(BrowseTheWeb(page))
```

`ProcessedAliasText` espera con `expect` la señal `data-state="processed"` verificada en el HTML del ejemplo y devuelve el texto obtenido. La aserción del resultado permanece en el test. No utiliza esperas fijas ni convierte errores en resultados aprobados.

## 6. Instalación en Windows

Si clonaste la rama `feat/python-qa-local-windows`, abre PowerShell dentro del proyecto y actualiza sin descartar tus cambios:

```powershell
git pull --ff-only
py -3.12 scripts/setup_local.py
```

Si Git informa cambios locales o divergencia, conserva tu trabajo y comparte el mensaje antes de intentar resolverlo. No uses `reset --hard`. Si descargaste un ZIP, descarga la versión nueva y descomprímela en otra carpeta para conservar la anterior; ejecuta el instalador en la carpeta nueva.

La instalación existente sigue siendo válida: no cambiaron `requirements.txt` ni `requirements.lock`.

## 7. Comandos de ejecución en Windows

Solo pruebas unitarias del núcleo y representación segura, sin abrir navegador:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit -v
```

Demostración de Screenplay con el navegador visible:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/smoke/test_screenplay.py -v --headed
```

La misma demostración en Edge instalado en Windows:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/smoke/test_screenplay.py -v --headed --browser chromium --browser-channel msedge
```

Toda la suite de Fase 1 y Fase 2:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Para seleccionar todo lo nuevo por marcador: `pytest -m screenplay` usando el Python del entorno virtual. Para omitir la ventana, elimina `--headed`.

## 8. Resultado esperado y reporte

| Alcance | Casos esperados |
| --- | --- |
| `tests/unit` | 11 aprobados |
| `tests/smoke/test_screenplay.py` | 4 aprobados |
| Suite completa | 22 aprobados: 17 sin navegador y 5 con navegador |

El test parametrizado de SubmitAlias se ejecuta con dos alias sintéticos diferentes. Los otros dos casos prueban que Tab es explícito y que Press envía Enter al botón correcto.

Los resultados Allure se generan durante Pytest. Si ya instalaste Allure CLI, guarda una ejecución nueva y genera su HTML:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/smoke/test_screenplay.py --alluredir=reports/fase2-local
.\.tools\node_modules\.bin\allure.cmd generate reports/fase2-local --clean -o reports/fase2-html
.\.tools\node_modules\.bin\allure.cmd open reports/fase2-html
```

El reporte presenta `Acción: SubmitAlias` con Enter, Press y Click anidados, seguido de `Consulta: ProcessedAliasText` dentro de la verificación del resultado. No incluye el alias ni los argumentos de las acciones en sus títulos de paso. Los parámetros automáticos de Pytest y los adjuntos de la demostración contienen exclusivamente datos sintéticos.

## 9. Procedimiento de verificación y estado de entrega

1. Ejecutar unitarias: comprobar capacidades ausentes, duplicadas y aisladas, orden de ejecución, composición, consultas tipadas, pasos anidados y propagación de excepciones.
2. Ejecutar las cuatro pruebas nuevas con Chromium y Edge.
3. Ejecutar toda la suite para conservar la base anterior.
4. Leer los JSON de Allure y verificar los pasos anidados, etiquetas, estados y reporte HTML.
5. Provocar un fallo deliberado fuera de la suite con un actor, captura habilitada y una tarea que lance un error; comprobar paso fallido, excepción original y PNG. No incorporar ese fallo a los casos normales.

**Diseñado e implementado:** núcleo, capacidad, Target, tres interacciones, Task y Question de ejemplo, fixture y documentación.

**Ejecutado y validado en Linux:** 22 casos aprobados con Chromium y 22 con Microsoft Edge, reporte HTML de Allure y estructura de resultados revisada. Son los mismos 22 casos ejecutados dos veces, no 44 procesos de negocio distintos. El núcleo se importó en un proceso aislado para comprobar que no carga Allure ni Playwright.

El fallo deliberado externo también se ejecutó: Pytest devolvió 1, Allure registró `Acción: FailTask` como fallida, mantuvo el mensaje de la excepción original y adjuntó una PNG válida usando el fixture actor. Los artefactos se separaron en `reports/fase2-evidencia-controlada`; no forman parte de las 22 pruebas aprobadas.

**Pendiente:** ejecutar estos comandos en tu Windows y validar modo headed allí. La nube verificó navegadores en headless. No se afirma validado un entorno Windows que no está disponible aquí.

## 10. Errores comunes y solución

| Síntoma | Acción |
| --- | --- |
| `MissingAbilityError` | Asignar `BrowseTheWeb(page)` al actor o utilizar el fixture `actor`. |
| `AbilityAlreadyAssignedError` | No asignar dos veces el mismo tipo de capacidad; crear un actor nuevo para otra prueba. |
| Botón deshabilitado | En este ejemplo, ejecutar Press Tab sobre el campo; Enter solo escribe. |
| Pregunta falla esperando el resultado | Comprobar que la tarea confirmó el formulario; no ocultar la aserción con excepciones genéricas. |
| No encuentra `screenplay` | Ejecutar Pytest con el Python de `.venv` desde la raíz del proyecto y comprobar que actualizaste la rama correcta. |
| No aparecen pasos Allure | Usar el fixture actor o inyectar `report_step=allure.step` en el borde de la ejecución. |
| Edge no encontrado | Instalar Edge localmente o ejecutar primero con Chromium. |

## 11. Criterios de aceptación

- El actor administra capacidades sin estado global y da mensajes útiles si falta una capacidad.
- Una Task compone interacciones sin obligar a heredar de clases base.
- Question devuelve información y no oculta errores; la aserción del negocio queda visible.
- Click, Enter y Press usan APIs reales de Playwright con sus esperas automáticas.
- Tab no se aplica automáticamente; la prueba demuestra esa diferencia.
- Los localizadores están comprobados contra el formulario propio y separados de las tareas.
- Las pruebas existentes siguen pasando y los pasos se observan anidados en Allure.
- No se incorporaron contraseñas, tokens ni datos bancarios reales.

## 12. Próximo incremento recomendado

Fase 3: primer login positivo y negativo. Antes de implementarlo se necesitan URL y ambiente autorizados, datos sintéticos seguros y observación del DOM para verificar los localizadores y estados de éxito/error. No se asumirá que la página heredada corresponde a la aplicación React bancaria. API, Oracle, AS400 y altas de clientes continúan fuera de esta fase.
