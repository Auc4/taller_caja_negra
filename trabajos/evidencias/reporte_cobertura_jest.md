# Reporte de cobertura · Sistema de citas médicas

**IFT 401 B · Equipo 100 — Bryan Montaguano y Sebastián Aucapiña**

**Fecha de reejecución:** 18 de diciembre de 2026.

- Código y pruebas originales: [commit f3ba12a](https://github.com/Auc4/taller_caja_negra/tree/f3ba12a007803a7e99710fb4c4d0e6210cbfd6e8/app).
- Archivos ejecutados: [citasLogic.js](https://github.com/Auc4/taller_caja_negra/blob/f3ba12a007803a7e99710fb4c4d0e6210cbfd6e8/app/citasLogic.js) y [citasLogic.test.js](https://github.com/Auc4/taller_caja_negra/blob/f3ba12a007803a7e99710fb4c4d0e6210cbfd6e8/app/citasLogic.test.js).
- Entorno: Node.js v24.24.0, npm 11.21.3, Jest 30.5.2, proveedor de cobertura V8.
- Comandos: `npm ci` y `CI=true npm test`. No se modificaron el código, las pruebas ni la configuración del repositorio. Los cuatro archivos descargados coinciden con sus SHA de Git.
- [Reporte HTML y archivos originales generados por Jest (ZIP)](cobertura_jest.zip). Descargar y abrir `lcov-report/index.html`.

## Resultados reales

| Indicador | Resultado |
|---|---:|
| Sentencias | 63/63 (100 %) |
| Ramas | 20/20 (100 %) |
| Funciones | 4/4 (100 %) |
| Líneas | 63/63 (100 %) |
| Suites aprobadas | 1/1 |
| Pruebas aprobadas | 14/14 |

La cobertura se limita a la lógica de negocio de `citasLogic.js`, según la configuración original de Jest, y no a toda la aplicación. Se trata de una reejecución de las pruebas originales para capturar evidencia actual, no de la captura histórica de la sesión ni de pruebas nuevas.

## Salida de ejecución

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

> citas-medicas-qa@1.0.0 test
> jest --coverage --coverageProvider=v8

---------------|---------|----------|---------|---------|-------------------
File           | % Stmts | % Branch | % Funcs | % Lines | Uncovered Line #s 
---------------|---------|----------|---------|---------|-------------------
All files      |     100 |      100 |     100 |     100 |                   
 citasLogic.js |     100 |      100 |     100 |     100 |                   
---------------|---------|----------|---------|---------|-------------------
Test Suites: 1 passed, 1 total
Tests:       14 passed, 14 total
Snapshots:   0 total
Time:        0.97 s
Ran all test suites.

Exit status: 0
```
