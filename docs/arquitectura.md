# Revisión arquitectónica

Esta revisión conserva el plan inicial. La implementación y validación de Screenplay mínimo ya están documentadas en [Fase 2](fase2-screenplay.md), incluido Target y el adaptador de Allure en el fixture.

## 1. Qué conservar

Conservar Actor, capacidades, interacciones, tareas y preguntas; separar el negocio de Playwright, configuración, datos y pruebas. La estructura propuesta favorece la reutilización y el diagnóstico. Su desventaja es repartir una funcionalidad pequeña entre demasiados archivos y crear carpetas sin comportamiento real.

## 2. Qué eliminar de la propuesta inicial

No crear todavía carpetas vacías para cuentas, transferencias, bases de datos o APIs. No crear `get_text.py` como interacción: leer un estado corresponde a una Question. No separar `waits.py` y `wait_until.py` antes de encontrar una espera de negocio que Playwright no resuelva. Evitar `utils` como destino genérico de responsabilidades sin dueño. No versionar resultados, capturas, descargas ni dependencias.

Los archivos Node existentes se conservan como referencia histórica; no forman parte de la ejecución Python. Su retirada del control de versiones, incluidos `node_modules`, reportes y credenciales incrustadas en la prueba antigua, merece un cambio explícito posterior. `.gitignore` no elimina archivos ya versionados. No reutilizar esas credenciales en el framework nuevo.

## 3. Qué modificar

Agrupar por dominio de negocio. `business/client` contendrá los procesos de personas naturales y jurídicas mientras sea pequeño; dividirlo cuando haya reglas distintas comprobadas. Un atributo de datos no debe confundirse con una regla confirmada de registro en el core. Mantener por separado los casos básicos y pasivos cuando se definan sus contratos. No inventar reglas bancarias.

Centralizar evidencias en `reports/`, con retención definida por el equipo. Los fixtures viven inicialmente en un solo `tests/conftest.py`. Dividir fixtures solo cuando su tamaño o dependencias lo justifiquen. Usar `tests/e2e` para recorridos completos y marcadores `smoke`/`regression` para clasificar, evitando copiar una prueba en tres directorios. La comprobación local inicial reside en `tests/smoke` porque valida infraestructura, no negocio.

## 4. Componentes iniciales

Fase 1: entorno, configuración inmutable, fixtures de pytest-playwright, una prueba de navegador local y Allure. Fase 2: Actor, BrowseTheWeb y contratos mínimos, Click, Enter, Press y pruebas útiles de capacidades ausentes y composición. Fase 3: login positivo y negativo contra un ambiente autorizado, con selectores observados y datos sintéticos. Las fases posteriores requieren reglas y contratos del negocio.

## 5. Riesgos de mantenimiento

Duplicación de localizadores, herencia excesiva, Tasks que mezclan todo el flujo E2E, estado compartido y datos que colisionan. Los contextos serán por prueba; el navegador se reutiliza por sesión. Para datos únicos usar un identificador por ejecución y por caso, sin asumir que un documento aleatorio es válido. La limpieza solo se implementará con autorización y un contrato seguro. `pytest-xdist` llegará cuando los datos y los servicios soporten concurrencia.

## 6. Screenplay práctico

Actor guardará capacidades por tipo y dará errores descriptivos cuando falten. Task e Interaction compartirán un contrato pequeño `perform_as(actor)` mediante Protocol, sin jerarquías de clases obligatorias. Question usará `answered_by(actor)` con retorno tipado. `attempts_to` compondrá pasos y `asks_for` devolverá el resultado. Las aserciones seguirán visibles en Pytest; las preguntas de UI podrán usar `expect` para estados con espera. No crear factories ni builders de acciones si una dataclass o función basta.

## 7. Allure limpio

El núcleo no dependerá de Allure. En Fase 2 un adaptador de pasos en el borde de ejecución registrará nombres seguros de Tasks e Interactions; nunca serializará argumentos ni capacidades. El negocio no repetirá llamadas de reporte. Durante Fase 1, `allure.step` se utiliza directamente en el smoke de infraestructura. El hook de Pytest adjunta capturas antes de cerrar la página y conserva el fallo original si falla la captura. Se habilita solo con datos sintéticos: las capturas pueden contener información sensible.

Etiquetas de ambiente, navegador y canal acompañan los resultados. Los casos declaran feature, story y severidad. El resultado esperado se documenta en el paso y se verifica con una aserción; el obtenido se adjunta únicamente si es seguro. No habilitar vídeos, traces ni volcados del DOM por defecto. Resultados JSON de pytest y reporte HTML de Allure CLI son productos distintos.

## 8. Localizadores y React

Cada dominio tendrá un `ui.py` con funciones que reciban Page o Locator y devuelvan Locator. Preferir roles, etiquetas y test IDs verificados en el DOM. No almacenar locators asociados a una página global. Los localizadores del smoke local están comprobados sobre su propio HTML; todavía no hay localizadores de la aplicación bancaria.

Un modal activo será el ámbito raíz: por ejemplo, buscar un dialog por nombre accesible **después de verificar que la aplicación lo expone**; usar `expect(root).to_be_visible()` y resolver sus controles relativamente. Si solo hay un div, acordar con desarrollo un rol o test ID estable y comprobar unicidad. No usar `.first` para ocultar ambigüedad. Un modal draggable mantiene su identidad semántica; no requiere coordenadas.

| API | Cuándo utilizarla |
| --- | --- |
| `locator.filter()` | Reducir tarjetas o filas por texto o controles descendientes comprobados. |
| `locator.get_by_role()` | Localizar semánticamente dentro del modal, fila o formulario activo. |
| `locator.fill()` | Reemplazar el valor de un campo editable. |
| `locator.press()` | Enviar Tab, Enter o navegación de teclado solo cuando el control lo requiere. |
| `locator.wait_for()` | Esperar aparición o desaparición cuando esa transición es parte del flujo. |
| `expect()` | Verificar estados observables con reintentos: visible, texto, valor, cantidad o URL. |

Autocompletados: escribir, esperar la opción concreta y seleccionarla en su lista verificada. Formularios dinámicos: observar el siguiente estado habilitado; no esperar segundos fijos. Tab será una interacción explícita. No se usará `force=True` sin una causa demostrada.

## 9. Estructura mínima de Fase 1

```text
config/{__init__.py,settings.py}
tests/{conftest.py,test_settings.py,smoke/test_environment.py}
scripts/setup.sh
docs/arquitectura.md
requirements.txt
requirements.lock
pytest.ini
.env.example
.gitignore
README.md
```

## 10. Arquitectura objetivo, creada según necesidad

```text
screenplay/{actor.py,contracts.py,exceptions.py}
abilities/browse_the_web.py
interactions/ui/{click.py,enter.py,press.py,select.py,upload.py}
business/
  authentication/{ui.py,tasks.py,questions.py}
  client/{ui.py,tasks.py,questions.py}
  references/{ui.py,tasks.py,questions.py}
  economic_activity/{ui.py,tasks.py,questions.py}
  account/       # Cuando se autorice y defina el alcance
  transfers/     # Etapa posterior
models/          # Entidades y datos sintéticos tipados
data/            # Casos estáticos sin secretos; builders al necesitar combinaciones
config/
tests/{conftest.py,unit/,e2e/,api/}
reports/         # Generado e ignorado
docs/
scripts/
```

API REST agregará una capacidad con contexto HTTP y credenciales inyectadas cuando exista un contrato que validar. Oracle e IBM i tendrán capacidades independientes y conectores elegidos según infraestructura disponible. Empezar con consultas de solo lectura y usuarios de mínimo privilegio. No crear implementaciones vacías ni dependencias de conectores en esta fase.
