# Resolución — Ejercicio 4: Parallax

[Ver consigna](../../../consignas/tiles/ej4.md)

**Capas de referencia (320×180):**
* **Lejana** (velocidad 0,2): cielo y montañas, 3 colores fríos y desaturados, sin contorno
* **Media** (0,5): bosque en silueta con algo de detalle
* **Cercana** (0,8): árboles con más contraste
* Capa de juego (1,0)

Cada capa tiene que ser **repetible horizontalmente** (los bordes izquierdo y derecho deben coincidir). En Godot: `Parallax2D` con `scroll_scale` y `repeat_size`.
