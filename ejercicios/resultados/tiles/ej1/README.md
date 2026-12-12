# Resolución — Ejercicio 1: Tile seamless

[Ver consigna](../../../consignas/tiles/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Pasto repetible](pasto_repetible.png)

| Tile | Base | Variaciones | Claves |
|---|---|---|---|
| **Pasto** | Verde medio con briznas de 2 px (claro arriba, oscuro abajo) repartidas sin patrón | 1: flor amarilla · 2: piedrita | Ningún elemento llama la atención en el base |
| **Piedra** | Losas irregulares con juntas oscuras que cruzan los bordes | 1: grieta · 2: musgo | Las juntas continúan en el tile vecino |
| **Agua** | Azul con líneas de brillo cortas | 2 frames de animación (brillos desplazados 1–2 px) | Los dos frames también son repetibles |

**Área de 8×6:** base en la mayoría de las celdas y cada variación en **1 de cada 8 a 10** celdas, sin alinearlas en filas ni columnas.

## Cómo se llega

1. Lienzo de 16×16 → *View > Tiled Mode > Tiled in Both Axes*: Aseprite muestra el tile repetido alrededor
2. Dibujá mirando las repeticiones: cualquier detalle que toca un borde aparece del otro lado
3. Buscá los "patrones" que se ven al repetir (una brizna que forma una diagonal con sus copias) y rompelos
4. Las variaciones se hacen duplicando el base y agregando **un** detalle

## Errores frecuentes

* Un detalle llamativo en el tile base: al repetirse forma una grilla visible
* Bordes oscuros en el tile: aparece una cuadrícula
* Variaciones usadas tanto como el base

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 3 tiles sin costuras | 4 |
| Sin patrones visibles al repetir | 2 |
| 2 variaciones por tile | 2 |
| Área de 8×6 bien distribuida | 2 |
