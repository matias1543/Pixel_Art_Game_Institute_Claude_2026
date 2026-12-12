# Resolución — Ejercicio 2: Proyecto pixel perfect en Unity

[Ver consigna](../../../consignas/motores/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

* **Importación**: Sprite, PPU = tamaño del tile (16), filtro **Point**, sin compresión, sin mipmaps, pivote abajo al centro, aplicado con un **Preset** por defecto (o un `AssetPostprocessor`)
* **Cámara**: Pixel Perfect Camera con Assets PPU 16, referencia 320×180 y *Crop Frame* en X e Y
* **Tilemap** con *Tile Palette* y un **Rule Tile** de *2D Tilemap Extras*
* **Héroe** animado con el Animator, con la posición del dibujo ajustada a la grilla
* La guía de abajo explica cada decisión; el código completo está al final

## Guía (intentá implementarlo con esto antes de mirar el código)

**1. Importación:** cada textura de arte necesita *Sprite*, PPU = tamaño del tile, filtro **Point**, sin compresión, sin mipmaps, pivote abajo al centro.
* Opción manual: crear un **Preset** y asignarlo por defecto en el *Preset Manager*
* Opción automática (si programás): un `AssetPostprocessor` en una carpeta `Editor` que aplique esos valores **solo la primera vez** que se importa un archivo dentro de `Assets/Arte/`

```
al preprocesar una textura:
    si la ruta no empieza con "Assets/Arte/": salir
    si ya fue importada antes: salir        (respetar cambios manuales)
    aplicar: tipo Sprite, PPU, filtro Point, sin compresión, sin mipmaps, pivote abajo
```
Pregunta para pensar: ¿por qué conviene **no** pisar la configuración en cada reimportación?

**2. Pixel Perfect Camera:** Assets PPU = 16, Reference Resolution = 320×180, Crop Frame X e Y, Grid Snapping = *Upscale Render Texture* (o *Pixel Snapping* si usás luces que no deben pixelarse).

**3. Snap del dibujo** (si no usás Grid Snapping): igual que en Godot, separar la posición lógica de la visual.
```
en LateUpdate:
    visual.posicion = redondear(posicion * PPU) / PPU
```

**4. Tilemap y Rule Tile:** *Grid* con celdas de 1×1, *Tile Palette*, *Rule Tile* del paquete *2D Tilemap Extras*.

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

* [`PixelArtImporter.cs`](PixelArtImporter.cs) — configuración automática de importación
* [`PixelSnap.cs`](PixelSnap.cs) — snap del dibujo a la grilla

</details>

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Importación automática o con Preset correcta | 3 |
| Pixel Perfect Camera bien configurada | 3 |
| Tilemap con Rule Tile funcionando | 2 |
| Héroe animado sin temblores | 2 |
