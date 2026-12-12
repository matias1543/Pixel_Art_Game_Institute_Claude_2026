# Resolución — Ejercicio 4: Íconos

[Ver consigna](../../../consignas/sprites/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Set de 12 íconos de 16×16:**

| Categoría | Íconos | Orientación |
|---|---|---|
| Armas | Espada, hacha, arco | Diagonal de abajo a la izquierda hacia arriba a la derecha |
| Pociones | Vida (roja), maná (azul), veneno (verde) | Verticales, con el mismo frasco |
| Llaves | Llave de bronce, llave de jefe | Diagonal |
| Comida | Manzana, pan | Frontal |
| Gemas | Rubí, zafiro | Frontal, con brillo duro |

**Reglas de la familia:**
* Mismo contorno (`#1a1c2c`) en todos
* Luz desde arriba a la izquierda en todos
* 1 px de margen transparente alrededor (para el contorno o el resaltado en el motor)

**Sistema de rareza sin depender solo del color:**

| Rareza | Marco | Color | Extra |
|---|---|---|---|
| Común | Sin marco | Gris | — |
| Raro | Marco simple de 1 px | Azul | — |
| Épico | Marco con esquinas decoradas | Violeta | Brillo animado de 2 frames |

* En grises, las rarezas se siguen distinguiendo por el **marco**

## Cómo se llega

1. Dibujá primero la espada y la poción: definen el estilo
2. Hacé el resto copiando contorno, luz y margen
3. Revisá todos juntos en una grilla y en grises

## Errores frecuentes

* Íconos con distinta dirección de luz
* Rareza solo por color (no la ven jugadores con daltonismo)
* Íconos que llenan los 16×16 sin margen

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 12 íconos legibles a tamaño real | 3 |
| Familia coherente (contorno, luz, margen, orientación) | 3 |
| Rareza por forma además de color | 2 |
| Prueba en grises | 2 |
