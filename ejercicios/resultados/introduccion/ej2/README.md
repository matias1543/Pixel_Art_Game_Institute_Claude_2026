# Resolución — Ejercicio 2: Resolución y escala

[Ver consigna](../../../consignas/introduccion/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Propuesta:** resolución base **384×216**. Un personaje de 24 px ocupa 24 / 216 ≈ **11 %** de la altura: es grande y legible, pero deja espacio para ver el nivel.

| Pantalla | Escala entera máxima | Área usada | Bordes |
|---|---|---|---|
| 1280×720 | ×3 (1280 / 384 = 3,33 → 3) | 1152×648 | 64 px a cada lado, 36 px arriba y abajo |
| 1920×1080 | ×5 (1920 / 384 = 5) | 1920×1080 | ninguno |
| 2560×1440 | ×6 (2560 / 384 = 6,67 → 6) | 2304×1296 | 128 px a cada lado, 72 px arriba y abajo |
| 3840×2160 | ×10 | 3840×2160 | ninguno |

**Alternativa recomendada:** **320×180** entra **sin bordes** en las cuatro pantallas (×4, ×6, ×8 y ×12). El personaje de 24 px ocupa 24 / 180 ≈ **13 %** de la altura, un poco más grande en pantalla.

## Cómo se llega

1. Elegí una resolución base de proporción **16:9** (como las pantallas): 320×180, 384×216, 426×240, 480×270
2. Para cada pantalla, dividí su ancho por el ancho base y su alto por el alto base, y quedate con el **menor entero** de los dos
3. Área usada = base × escala. Bordes = (pantalla − área usada) / 2 de cada lado
4. Compará: ¿cuál cubre más pantallas comunes sin bordes? ¿Qué tamaño relativo tiene el personaje?

**Cálculo de ejemplo (1280×720 con 384×216):** 1280 / 384 = 3,33 y 720 / 216 = 3,33 → escala 3 → 1152×648 → bordes de (1280 − 1152) / 2 = **64** a los costados y (720 − 648) / 2 = **36** arriba y abajo.

## Errores frecuentes

* Usar escalas no enteras (×3,33): los píxeles quedan desparejos (ver [escalado](../../../../assets/motores/escalado.png))
* Calcular solo el ancho y olvidar el alto
* Elegir una resolución que no es 16:9 y deja bordes en todas las pantallas

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Resolución base 16:9 justificada por el tamaño del personaje | 2 |
| Escalas enteras correctas en las 4 pantallas | 4 |
| Bordes calculados correctamente | 2 |
| Comparación con una alternativa | 2 |
