# Resolución — Ejercicio 2: Habitación 3/4

[Ver consigna](../../../consignas/perspectivas/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Construcción de la habitación (tiles de 16×16):**
* **Pared del fondo**: 2 tiles de alto para el frente de la pared + 1 tile de "borde superior" visto desde arriba (la pared tiene grosor)
* **Paredes laterales**: solo el borde superior (1 tile de ancho), porque se ven desde arriba
* **Piso**: tiles cenitales (vistos desde arriba), con 1 o 2 variaciones
* **Puerta**: en la pared de abajo (hueco) o en la del fondo (2 tiles de alto)
* **Ventana**: en la pared del fondo, a la altura del primer tile, con luz que cae sobre el piso
* **Muebles (props)**: cama (16×32), mesa (32×16 + patas), silla, estante (16×32), baúl (16×16). Cada uno con **pivote en la base**, donde toca el piso

**Y-sorting:** el objeto que está más abajo en pantalla se dibuja **adelante**. El personaje pasa por delante de la mesa cuando sus pies están más abajo que la base de la mesa, y por detrás cuando están más arriba.

* **Godot:** *Y Sort Enabled* en el nodo padre que contiene al personaje y a los props (y en el `TileMapLayer` si los muebles son tiles con *Y Sort Origin* ajustado)
* **Unity:** *Project Settings > Graphics > Transparency Sort Mode: Custom Axis* (0, 1, 0) y *Sprite Sort Point: Pivot* en cada sprite

## Cómo se llega

1. Dibujá primero un croquis de la habitación de 10×8 tiles
2. Pared del fondo y piso como tiles; muebles como sprites aparte
3. Ubicá el pivote de cada mueble en la línea donde toca el piso
4. Probá caminando alrededor de cada mueble: ¿se tapan en el orden correcto?

## Errores frecuentes

* Pivote en el centro del sprite: el personaje queda delante o detrás en el momento equivocado
* Pared del fondo de 1 tile: la habitación parece no tener altura
* Muebles en perspectivas distintas (unos de frente, otros desde arriba)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Paredes, piso, puerta y ventana en la misma perspectiva 3/4 | 3 |
| 5 muebles coherentes | 2 |
| Pivotes en la base | 2 |
| Y-sorting funcionando (video o GIF) | 3 |
