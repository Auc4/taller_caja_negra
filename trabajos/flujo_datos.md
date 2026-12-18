# Flujo de datos

**IFT 401 B · Equipo 100**  
**Integrantes:** Bryan Montaguano y Sebastián Aucapiña  
**Fecha del trabajo:** 11 de diciembre de 2026.

> Resumen del informe elaborado con la guía interactiva. Se recuperaron resultados del cierre del ejercicio, pero no el Markdown íntegro ni las tablas originales de cada variable y par definición-uso.

## Técnica aplicada

Se realizó el análisis del flujo de datos de la función de cálculo del total a pagar, identificando definiciones y usos de variables y los pares definición-uso (DU). Se verificó cobertura de ramas y el criterio todos-los-usos.

## Resultados recuperados

| Apartado de la guía | Resultado |
|---|---:|
| Clasificación de elementos | 19/19 |
| Identificación de pares DU | 11/11 |
| Cobertura de ramas en la guía | 6/6 |
| Criterio todos-los-usos | 16/16 |
| Casos de prueba diseñados | 4 |
| Debrief | 4/4 |

## Hallazgo registrado

La cobertura del flujo de datos no garantizó que todos los valores posibles fueran correctos. El ejercicio identificó un total de **−1,00 USD** ante el caso de un subtotal de 1 USD, cliente VIP y sin cupón. El defecto no dependía solo del camino de ejecución, sino también del valor concreto de la entrada.

Este resultado se retomó en el trabajo de [ejecución simbólica](r2.md).

## Limitación de recuperación

Las cifras corresponden al registro del ejercicio anterior. La tabla literal de pares DU y los cuatro casos completos no se conservaron en los archivos disponibles; no se reemplazan con casos nuevos.
