# Resolución — Ejercicio 4: Parallax

[Ver consigna](../../../consignas/tiles/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Fondo de 3 capas de 320×180:**

| Capa | Velocidad de parallax | Contenido | Colores | Contraste |
|---|---|---|---|---|
| Lejana | 0,2 | Cielo y montañas | 3 colores fríos y desaturados, cerca del color del cielo | Muy bajo, sin contorno |
| Media | 0,5 | Bosque en silueta con algo de detalle | 4 colores, más saturados | Medio |
| Cercana | 0,8 | Árboles con troncos y hojas | 5 colores | Alto, pero menor que la capa de juego |
| Juego | 1,0 | Plataformas y personajes | Paleta completa | El más alto |

* **Perspectiva atmosférica:** cuanto más lejos, más se parecen los colores al del cielo (menos contraste y menos saturación)
* **Repetible horizontalmente:** el borde izquierdo de cada capa continúa en su borde derecho (probalo con *Tiled Mode > Tiled in X Axis*)

**En Godot 4:** un `Parallax2D` por capa con `scroll_scale` (0,2; 0,5; 0,8) y `repeat_size` = (320, 0).

## Cómo se llega

1. Pintá primero la capa lejana completa
2. Para cada capa más cercana, aumentá el contraste y la saturación
3. Revisá que cada capa sea repetible en X
4. Hacé un GIF desplazando cada capa a su velocidad (o probalo directo en el motor)

## Errores frecuentes

* Todas las capas con el mismo contraste: el fondo compite con el juego
* Contornos en la capa lejana
* Capas que no se repiten: aparece un corte cada 320 px

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 3 capas con perspectiva atmosférica | 4 |
| Repetibles horizontalmente | 3 |
| Parallax probado | 2 |
| El fondo no compite con la capa de juego | 1 |
