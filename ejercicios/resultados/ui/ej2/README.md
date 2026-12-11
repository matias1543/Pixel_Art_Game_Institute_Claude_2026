# Resolución — Ejercicio 2: Panel 9-slice

[Ver consigna](../../../consignas/ui/ej2.md)

**Pasos:**
* Panel de 24×24: esquinas de 8×8, bordes y centro repetibles
* Aseprite: herramienta *Slice* (`Shift+C`) → crear un slice del tamaño del panel → en sus propiedades activar *9-Slices* y ajustar el centro
* Godot: `NinePatchRect` con *Patch Margin* de 8 en los 4 lados y *Axis Stretch* en **Tile** (repetir)
* Unity: *Sprite Editor* > *Border* de 8 en los 4 lados; en la `Image` del Canvas, *Image Type: Tiled*
