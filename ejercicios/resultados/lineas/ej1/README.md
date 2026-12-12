# Resolución — Ejercicio 1: Pendientes limpias

[Ver consigna](../../../consignas/lineas/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Pendientes](pendientes.png)

| Pendiente | Patrón de escalones | Ángulo aproximado | Uso típico |
|---|---|---|---|
| 1:1 | 1, 1, 1, 1... | 45° | Diagonales, rampas |
| 1:2 | 2, 2, 2... | ≈ 26,6° | **Isométrico** (líneas 2:1) |
| 1:3 | 3, 3, 3... | ≈ 18,4° | Pendientes suaves |
| 1:4 | 4, 4, 4... | ≈ 14° | Horizontes, techos bajos |
| 2:3 | 1, 2, 1, 2... | ≈ 33,7° | Pendiente intermedia: alterna dos escalones de forma regular |
| "Fea" | 3, 1, 2, 4, 1... | — | Irregular: se ve temblorosa (jaggies) |

* El ángulo es el arcotangente de alto / ancho: 1:2 → atan(1/2) ≈ 26,6°

## Cómo se llega

1. Lienzo de 64×64, lápiz de 1 px con **Pixel Perfect** activado
2. Para cada pendiente, dibujá el patrón de escalones a mano (no con la herramienta de línea): 2 píxeles horizontales, 1 hacia arriba, 2 horizontales...
3. Para 2:3, alterná escalones de 1 y 2 de forma **regular**
4. Rotulá en una capa aparte y ocultala al exportar

## Errores frecuentes

* Dejar que la herramienta de línea genere escalones desparejos en ángulos "raros"
* Escalones con píxeles que se tocan por el costado y por arriba a la vez (dobles)
* En 2:3, alternar sin regularidad (1, 2, 2, 1...): se convierte en una línea fea

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Las 5 pendientes con el patrón exacto en todo el largo | 5 |
| Sin dobles | 2 |
| La línea fea muestra claramente el problema | 1 |
| Rotulado en capa separada | 2 |
