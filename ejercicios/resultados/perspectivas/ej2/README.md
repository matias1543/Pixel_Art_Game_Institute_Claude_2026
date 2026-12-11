# Resolución — Ejercicio 2: Habitación 3/4

[Ver consigna](../../../consignas/perspectivas/ej2.md)

**Construcción:**
* Pared superior: 2 tiles de alto (frente de la pared) + 1 tile de "techo" (el borde de arriba visto desde arriba)
* Piso: tiles cenitales
* Muebles como props con pivote en la **base** (donde tocan el piso)
* **Y-sorting**: el personaje pasa por delante de una mesa cuando está más abajo en pantalla y por detrás cuando está más arriba

**Godot:** activar *Y Sort Enabled* en el nodo padre (y en el `TileMapLayer` si los props son tiles). **Unity:** *Transparency Sort Mode: Custom Axis* (0, 1, 0) en el renderer 2D y el *Sprite Sort Point* en *Pivot*.
