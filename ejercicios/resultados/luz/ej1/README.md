# Resolución — Ejercicio 1: Pillow vs. luz

[Ver consigna](../../../consignas/luz/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Pillow shading y luz direccional](pillow_vs_luz_formas.png)

También: [esfera pillow vs. luz](../../../../assets/luz/pillow_shading.png).

| | Pillow shading | Luz direccional |
|---|---|---|
| Dónde está el tono más claro | En el centro de la forma | Del lado de la fuente de luz |
| Dónde está el más oscuro | Todo alrededor del borde | Del lado opuesto a la luz |
| Qué se entiende de la forma | Una mancha inflada, sin volumen real | Volumen, dirección de la luz y material |
| El cubo | Las tres caras iguales: no parece un cubo | Tres caras con tres valores: se lee como cubo |
| El cilindro | Franjas simétricas | Gradación de un lado a otro, tapa clara |

**Explicación:** el pillow shading sombrea siguiendo el **contorno** de la forma, no la **luz**. Por eso todo parece un almohadón. Con luz direccional, cada píxel tiene el valor que le corresponde según hacia dónde mira la superficie respecto de la luz.

## Cómo se llega

1. Elegí una rampa de 5 colores (oscuro → claro) y usala en las seis formas
2. Pillow: pintá el borde con el más oscuro y andá aclarando hacia el centro
3. Luz: dibujá la flecha de luz, ubicá el terminador y pintá en 3 valores; después agregá brillo, rebote y oclusión
4. Poné las seis formas una al lado de la otra y escribí la comparación

## Errores frecuentes

* "Corregir" el pillow y no hacerlo a propósito: el ejercicio necesita el contraejemplo
* En la versión con luz, dejar un anillo oscuro alrededor de toda la forma (pillow escondido)
* Usar rampas distintas en cada forma

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 3 formas pillow a propósito | 2 |
| 3 formas con luz direccional correcta | 4 |
| Misma rampa de 5 colores | 1 |
| Explicación de la diferencia en términos de luz y forma | 3 |
