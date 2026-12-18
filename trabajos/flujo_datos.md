# INFORME · PRUEBAS DE FLUJO DE DATOS

**IFT 401 B · Diseño de pruebas, control de calidad y mantenimiento**  
**Equipo:** Bryan Montaguano y Sebastián Aucapiña

**Hipótesis inicial:** Creemos que la variable descuento de la línea 7 puede causar el total negativo, porque se aplica un descuento fijo de $5 a los clientes VIP sin comprobar si el subtotal es suficiente para cubrirlo.

## 1. Clasificación def/uso: 19/19 correctas

## 2. Pares du (descuento, envio): 11/11 correctos

## 3. Suite de pruebas (4 casos) · ramas 6/6 · todos-los-usos 16/16

- Caso 1: subtotal=100, cupon="PROMO10", es_vip=True → total=85.00 · camino 1-2-3-4-5-6-7-8-9-10-11
- Caso 2: subtotal=20, cupon="", es_vip=False → total=23.00 · camino 1-2-3-4-6-8-10-11
- Caso 3: subtotal=1, cupon="", es_vip=True → total=-1.00 · camino 1-2-3-4-6-7-8-10-11
- Caso 4: subtotal=20, cupon="PROMO10", es_vip=False → total=21.00 · camino 1-2-3-4-5-6-8-10-11

Pares sin cubrir: ninguno.

Violación de la regla: encontrada en el caso 3, donde se obtiene un total de -$1.00 con un subtotal de $1.00.

## 4. Debrief

**¿Por qué ramas no basta?:** Con la suite inicial se logró el 100 % de cobertura de ramas, pero quedaron sin cubrir los pares descuento@3→7, descuento@5→8 y descuento@5→10. Esto sucede porque la cobertura de ramas comprueba las salidas de cada decisión, pero no todas las combinaciones entre las definiciones y los usos de las variables. Por lo tanto, tener todas las ramas cubiertas no garantiza que se hayan evaluado todos los flujos de datos.

**Casos mínimos:** Se necesitaron cuatro casos para alcanzar los 16/16 pares du. No se puede eliminar ninguno sin perder cobertura, ya que cada caso evalúa una combinación diferente entre la validez del cupón y la condición VIP. Cada uno cubre pares que los demás no cubren.

**Total negativo:** Sí, se encontró utilizando un subtotal de $1, sin cupón y con la condición VIP activada. En la línea 7 se aplica un descuento de $5 y en la línea 10 se calcula el total mediante la operación 1 - 5 + 3 = -1. El par du que transporta el valor que provoca el defecto es descuento@7→10. También se comprobó que alcanzar el 100 % de cobertura no garantiza detectar este error si no se seleccionan valores adecuados, por lo que es importante complementar las pruebas de flujo de datos con el análisis de valores límite.

**Contraste con la hipótesis:** La hipótesis inicial fue correcta, tanto en la variable como en la línea identificada. El problema se origina en la línea 7, donde se aplica el descuento VIP sin considerar si el subtotal es suficiente. Posteriormente, el defecto se manifiesta en la línea 10 al calcular un total negativo. Esto confirma que es importante analizar tanto los caminos que recorre el programa como los valores utilizados en las pruebas.

---

*Texto del informe anterior proporcionado por Bryan para el portafolio, con ajuste de formato Markdown. Trabajo relacionado: [R2 · Ejecución simbólica](r2.md).*
