# Resolución — Ejercicio 3: Autotile 2-corner

[Ver consigna](../../../consignas/tiles/ej3.md)

**Referencia:** [plantilla 2-corner](../../../../assets/tiles/autotile_2corner_16.png). Cada tile tiene pasto en las esquinas que indican sus 4 bits (NO, NE, SO, SE).

**Godot:** en el `TileSet`, *Terrain Sets* > modo **Match Corners** > dos terrenos (Tierra, Pasto) > pintar las esquinas de cada tile en la pestaña *Paint* con el terreno correspondiente.

**Unity:** un **Rule Tile** con reglas por vecinos (8 vecinos); para 2-corner se suele usar un *Rule Tile* con una regla por combinación o paquetes de autotile de la comunidad. (Para transiciones entre dos terrenos, Godot y LDtk resuelven el 2-corner de forma más directa).
