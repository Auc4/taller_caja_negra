# Portafolio técnico · IFT 401 B · Equipo 100

**Integrantes:** Bryan Montaguano, Sebastián Aucapiña

## Nuestra historia en una línea

Aprendimos a diseñar pruebas con criterios técnicos, identificar defectos, analizar sus causas y evaluar la calidad del software mediante resultados verificables.

## Trabajos del semestre

| # | Trabajo | Técnica aplicada | Enlace |
|---|---|---|---|
| 1 | Pruebas de caja negra y caja blanca | Particiones, valores límite | [Casos de prueba](https://github.com/Auc4/taller_caja_negra/blob/main/semana-1/casos_prueba.md) · [Caja blanca](https://github.com/Auc4/taller_caja_negra/tree/main/app) |
| 2 | STLC y pipelines de CI/CD | Ciclo de vida, integración continua | [Documentación STLC](README_TALLER.md#desafío-autónomo-con-ci-y-pytest) · [Workflow](https://github.com/Auc4/taller_caja_negra/blob/main/.github/workflows/ci_pipeline.yml) |
| 3 | Modelado combinatorio y all-pairs | Pairwise, PICT/ACTS | [Taller PICT + pytest](https://github.com/Auc4/taller_caja_negra/tree/main/taller-practico-4) |
| 4 | McCabe y cobertura de código | Complejidad ciclomática, cobertura | [Sistema de citas](https://github.com/Auc4/taller_caja_negra/blob/main/app/README.md) · [Migración Java](https://github.com/Auc4/taller_caja_negra/tree/main/app_java) · [Informe de Bryan](trabajos/evidencias/Trabajo_Auditoria_McCabe_Bryan.pdf) |
| 5 | Mutation testing | Puntuación de mutación | [Material de trabajo recuperado](trabajos/mutation_testing.md) |
| 6 | Laboratorio de regresión móvil | Appium, matriz de compatibilidad | [Laboratorio de regresión](https://github.com/Auc4/taller_caja_negra/tree/main/lab-regresion) |
| 7 | Auditoría de ReservaLab | WCAG, OWASP, SRE | [Informe y evidencias](https://github.com/Auc4/taller_caja_negra/tree/main/clase16) |
| 8 | Plan de pruebas y matriz de riesgos | IEEE 829 / ISO 29119, RBT | [Plan y matriz recuperados](trabajos/plan_riesgos.md) |
| 9 | R1 · Testing exploratorio | Charters, SBTM | [Informe completo](trabajos/r1.md) |
| 10 | Flujo de datos | Pares def-uso, todos-los-usos | [Informe completo](trabajos/flujo_datos.md) |
| 11 | R2 · Ejecución simbólica | Condición de camino, factibilidad | [Informe completo](trabajos/r2.md) |
| 12 | R3 · Rendimiento con k6 | Carga, estrés, ley de Little | [Informe completo](trabajos/r3.md) |

## Evidencia técnica

- **Pipeline:** [GitHub Actions](https://github.com/Auc4/taller_caja_negra/actions) · [ejecución exitosa del 24 de noviembre de 2026](https://github.com/Auc4/taller_caja_negra/actions/runs/45332737331). El workflow ejecuta Pytest en `taller-practico-4/`.
- **Reporte de cobertura:** [reporte verificado de Jest](trabajos/evidencias/reporte_cobertura_jest.md) · [reporte HTML y evidencia descargable](trabajos/evidencias/cobertura_jest.zip). Reejecución del 18 de diciembre de 2026: 14/14 pruebas aprobadas y 100 % de sentencias, ramas, funciones y líneas en `citasLogic.js`, sin cambiar el código ni las pruebas originales. Es evidencia actual de la suite existente, no una captura histórica. [Documentación técnica del proyecto](https://github.com/Auc4/taller_caja_negra/blob/main/app/README.md) · [Informe de auditoría individual](trabajos/evidencias/Trabajo_Auditoria_McCabe_Bryan.pdf).
- **Reproducibilidad:** en la carpeta `app/`, ejecutar `npm ci` y luego `npm test`. El pipeline de Python no mide la cobertura del proyecto JavaScript.

## Lecciones aprendidas

Ver [LECCIONES_APRENDIDAS.md](LECCIONES_APRENDIDAS.md).

## Nota de conservación

Este portafolio reúne enlaces y evidencias existentes del semestre. Los cuatro informes de las guías interactivas (R1, flujo de datos, R2 y R3) se incorporaron completos a partir de los textos anteriores proporcionados por Bryan, con formato Markdown y enlaces a las evidencias conservadas. Se respetaron los datos, resultados y limitaciones de cada informe. El trabajo de mutación recuperado es material de estudio, no una corrida de mutantes con puntuación medida. No se inventaron ejecuciones, valores de cobertura ni testimonios.

Se conserva el [README anterior](README_TALLER.md) y el historial de los trabajos en el repositorio compartido.
