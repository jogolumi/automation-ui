# Estado de la Fase 1

## Diseñado

Revisión arquitectónica completa en `arquitectura.md`: componentes iniciales y futuros, responsabilidades, localizadores y modales React, adaptación sencilla de Screenplay y frontera de Allure.

## Implementado

Configuración por variables de entorno, fixtures de pytest-playwright, aislamiento por contexto, timeout central, ejecución headless/headed, selección de Chromium/Edge, marcadores, etiquetas Allure, pasos y adjuntos seguros optativos. Scripts reproducibles, dependencias transitivas fijadas y documentación en español. Actor, Tasks y Questions quedan para Fase 2; no hay implementaciones vacías.

## Ejecutado y validado en esta instancia

| Comprobación | Resultado |
| --- | --- |
| Python | 3.12.14 |
| Instalación y repetición de `scripts/setup.sh` | Correctas |
| `pip check` | Sin dependencias incompatibles |
| Chromium del sistema 156.0.8078.79 | 7 pruebas aprobadas: 6 de configuración y 1 de UI local |
| Microsoft Edge 155.0.4283.62 | 7 pruebas aprobadas: mismos casos en ejecución separada |
| Paquete Edge oficial | SHA256 comprobado antes de extraer |
| Allure CLI 2.36.0 y Java 21 | HTML generado, `index.html` presente |
| Evidencia de fallo | Prueba temporal deliberadamente fallida, salida 1; PNG adjunta no vacía y error original en JSON |
| Archivos heredados | Conservados; los resultados nuevos se escriben en `reports/` |

Los siete casos por navegador corresponden a seis variantes de validación de configuración y un formulario local; no equivalen a catorce escenarios bancarios. El formulario controla su propio DOM y verifica un resultado visible con Playwright. Los resultados actuales se encuentran en `reports/final-chromium`, `reports/final-edge` y `reports/allure-report`. La prueba deliberadamente fallida está separada en `reports/evidencia-controlada`, fuera de la suite.

## Limitaciones y pendientes

La descarga del navegador empaquetado por Playwright recibió 403 por política de red en `cdn.playwright.dev`. Se usó `/usr/bin/chromium` y se verificó funcionalmente. No se debilitó TLS ni la comprobación de integridad. Edge se obtuvo de `packages.microsoft.com` usando HTTPS y SHA256 publicado en el índice oficial.

No se ejecutó modo headed, login real, React, altas de clientes, API, Oracle ni AS400. La URL del proyecto JavaScript heredado respondió 403 desde el proxy y no se considera validada. No se dedujeron reglas del core ni se inventaron selectores de una aplicación inaccesible. Se requieren URL autorizada, datos sintéticos y observación del DOM para Fase 3.

La suite Python no ejecuta los workflows Node existentes. No se retiraron dependencias/reportes ya versionados ni los valores del caso JS heredado; no utilizarlos como secretos del framework nuevo. La migración y limpieza del legado se recomienda como un cambio posterior explícito.

La ejecución local no demuestra restauración en una tarea nueva. La configuración reutilizable se guarda como borrador; su publicación corresponde al usuario desde los ajustes del entorno.

## Criterios de aceptación

Cumplidos para la base de Fase 1 en esta instancia: importaciones, dependencias, navegador Chromium y Edge, aislamiento por fixtures del plugin, smoke funcional, resultados Allure y HTML, captura de fallo sintético y conservación de la excepción. El siguiente incremento es Fase 2. No se avanzó automáticamente a fases de negocio.
