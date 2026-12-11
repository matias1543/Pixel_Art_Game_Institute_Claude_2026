# Resolución — Ejercicio 2: Proyecto pixel perfect en Unity

[Ver consigna](../../../consignas/motores/ej2.md)

Ver [`PixelArtImporter.cs`](PixelArtImporter.cs) (configuración automática al importar) y [`PixelSnap.cs`](PixelSnap.cs).

**Pixel Perfect Camera:** Assets PPU = 16, Reference Resolution = 320×180, *Crop Frame* X e Y activados, *Grid Snapping* = **Upscale Render Texture** (o *Pixel Snapping* si se usan luces o efectos que no deben pixelarse).

**Tilemap:** *Grid* con *Cell Size* (1, 1, 0); *Tile Palette* creada desde el tileset; **Rule Tile** desde *Create > 2D > Tiles > Rule Tile* (requiere *2D Tilemap Extras*).
