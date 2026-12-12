# Resolución — Ejercicio 4: Estudio de valor

[Ver consigna](../../../consignas/fundamentos/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Estudio de valor](estudio_valor.png)

**Análisis de referencia (con la escena de ejemplo):**
* En color, el fondo es azul y verde oscuro; el personaje tiene piel amarilla y remera azul
* En grises, el fondo queda en **dos valores medios-oscuros**, y el personaje tiene la cara **clara** y el contorno **negro**
* Reducido a 4 valores, el personaje es el único lugar de la pantalla donde conviven el **blanco** y el **negro**: por eso es lo primero que se mira
* El piso tiene un borde superior claro que marca dónde se puede pisar, pero su interior es medio: no compite con el personaje

**Conclusión general:** el juego separa al personaje del fondo con un **rango de valor distinto** (el personaje usa los extremos, el fondo los medios) y con un contorno oscuro.

## Cómo se llega

1. Captura sin compresión, en el momento de juego normal (no un menú)
2. *Sprite > Color Mode > Grayscale* en Aseprite (o cualquier editor)
3. Cargá una paleta de 4 grises (negro, gris oscuro, gris claro, blanco), pasá a *Indexed* y dejá que cada píxel tome el gris más cercano
4. Mirá dónde están los extremos (blanco y negro) y dónde los medios
5. Escribí: qué valores usa el fondo, cuáles el personaje, qué otros elementos usan valores extremos y por qué (peligros, ítems)

## Errores frecuentes

* Analizar la imagen en color y "suponer" los valores
* Concluir solo "el personaje se ve bien" sin decir **por qué**
* Elegir una captura de un menú o una cinemática

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Proceso completo (grises y 4 valores) | 3 |
| Identifica qué rango de valor usa el fondo y cuál el personaje | 3 |
| Menciona otros recursos (contorno, saturación) | 2 |
| Conclusión aplicable a sus propios trabajos | 2 |
