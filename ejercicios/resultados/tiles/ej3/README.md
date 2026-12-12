# Resolución — Ejercicio 3: Autotile 2-corner

[Ver consigna](../../../consignas/tiles/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Plantilla de referencia:** [2-corner de 16 tiles](../../../../assets/tiles/autotile_2corner_16.png).

* Cada tile representa una combinación de **4 esquinas** (noroeste, noreste, suroeste, sureste), cada una de pasto o de tierra: 2⁴ = **16 combinaciones**
* Si numerás las esquinas como bits (NO = 1, NE = 2, SO = 4, SE = 8), el tile con pasto solo en NE y SE es el número 2 + 8 = **10**

| Número | Esquinas con pasto | Qué es |
|---|---|---|
| 0 | Ninguna | Tierra entera |
| 15 | Todas | Pasto entero |
| 3 (1 + 2) | NO y NE | Borde: pasto arriba |
| 5 (1 + 4) | NO y SO | Borde: pasto a la izquierda |
| 1 | Solo NO | Esquina exterior de pasto |
| 14 (2 + 4 + 8) | Todas menos NO | Esquina interior |
| 6 (2 + 4) | NE y SO | Diagonal (el caso que más se olvida) |

**Godot 4:** en el `TileSet`, *Terrain Sets* > modo **Match Corners** > terrenos *Tierra* y *Pasto* > en la pestaña *Paint*, pintar las esquinas de cada tile con su terreno. Después se pinta el mapa con la herramienta de terrenos y Godot elige el tile.

**Unity:** un **Rule Tile** (paquete *2D Tilemap Extras*) con una regla por combinación de vecinos. Para transiciones entre dos terrenos, Godot y herramientas como LDtk lo resuelven de forma más directa.

## Cómo se llega

1. Dibujá primero los tiles 0 y 15 (tierra y pasto enteros)
2. Dibujá un borde (3) y obtené los otros 3 bordes rotándolo
3. Igual con las esquinas exteriores e interiores
4. Dibujá las 2 diagonales (6 y 9)
5. Configurá el terreno y pintá un mapa con islas, lagos y pasillos de 1 tile para probar todas las combinaciones

## Errores frecuentes

* Faltan las diagonales: aparecen huecos al pintar
* Rotar tiles con luz direccional (la sombra queda del lado equivocado)
* Asignar mal una esquina en el motor: un tile aparece en el lugar incorrecto

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Los 16 tiles | 4 |
| Configuración de terrenos correcta | 3 |
| Mapa de prueba con todas las transiciones | 3 |
