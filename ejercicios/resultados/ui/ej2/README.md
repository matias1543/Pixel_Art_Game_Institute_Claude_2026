# Resolución — Ejercicio 2: Panel 9-slice

[Ver consigna](../../../consignas/ui/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Panel 9-slice](panel_nine_slice.png)

* El panel de 24×24 se divide con dos cortes horizontales y dos verticales a **8 px** de cada borde (en rojo)
* Las 4 **esquinas** (8×8) nunca se deforman
* Los 4 **bordes** se repiten en una dirección
* El **centro** se repite en las dos
* Resultado: el mismo panel sirve para 48×24, 40×40 y 80×32 sin estirar los píxeles

**Configuración:**
* **Aseprite:** herramienta *Slice* (`Shift+C`) → arrastrá un slice del tamaño del panel → doble clic → activá *9-Slices* y ajustá el rectángulo central a 8 px de cada borde
* **Godot 4:** `NinePatchRect` → *Patch Margin* de 8 en los 4 lados → *Axis Stretch* horizontal y vertical en **Tile** (repetir)
* **Unity:** *Sprite Editor* → *Border* de 8 en los 4 lados → en el componente `Image`, *Image Type: Tiled*

## Cómo se llega

1. Diseñá el panel con esquinas decoradas y bordes que se puedan repetir (sin detalles únicos en el medio de un borde)
2. Configurá el slice o los márgenes
3. Probalo en 3 tamaños, incluido uno que **no** sea múltiplo de 8 (para ver cómo se corta la repetición)

## Errores frecuentes

* Usar *Stretch* en lugar de *Tile*: los bordes se estiran y los píxeles se deforman
* Un adorno en el medio del borde: se repite muchas veces
* Margen distinto del tamaño real de la esquina

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Panel diseñado para repetir | 3 |
| Slice o márgenes bien configurados | 3 |
| Probado en 3 tamaños sin deformación | 4 |
