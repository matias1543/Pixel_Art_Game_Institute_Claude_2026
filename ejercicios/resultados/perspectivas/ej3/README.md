# Resolución — Ejercicio 3: Isométrico

[Ver consigna](../../../consignas/perspectivas/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Cubo isométrico:** ver [cubo isométrico](../../../../assets/perspectiva/cubo_isometrico.png) y [línea 2:1](../../../../assets/perspectiva/linea_2_1.png).
* Aristas horizontales con pendiente **2:1** (2 píxeles horizontales por 1 vertical)
* Aristas verticales rectas
* Luz desde arriba a la izquierda: cara superior la más clara, cara izquierda media, cara derecha la más oscura

**6 tiles (cara superior de 32×16):**

| Tile | Canvas | Detalle |
|---|---|---|
| Pasto | 32×16 | Rombo verde con briznas claras; borde del rombo con el verde más oscuro |
| Tierra | 32×16 | Marrón con piedritas de 1–2 px |
| Agua | 32×16 (2–3 frames) | Azul con brillos que se desplazan entre frames |
| Piedra | 32×16 | Grises con grietas siguiendo las diagonales 2:1 |
| Camino | 32×16 | Tierra clara con bordes irregulares hacia el pasto |
| Bloque alto | 32×32 | Rombo superior + dos caras laterales de 16 px de alto |

**Isla:** se dibuja de **atrás hacia adelante** (de arriba a abajo en pantalla) para que cada tile tape correctamente al anterior. Pivote en el centro del rombo.

## Cómo se llega

1. Dibujá el rombo con líneas 2:1: empezá en el centro de arriba, 16 píxeles de ancho hacia cada lado y 8 hacia abajo
2. Rellená y probá que dos rombos encajen sin huecos ni superposiciones (desplazamiento de 16 en x y 8 en y)
3. Para el bloque alto, agregá debajo del rombo dos paralelogramos de 16 px de alto
4. Armá la isla en una grilla isométrica (Tiled o Godot con *TileSet Shape: Isometric*)

## Errores frecuentes

* Usar ángulos de 30° reales (la línea queda irregular): en pixel art el "isométrico" es la proyección 2:1
* Rombos de 32×17 o 33×16 que dejan huecos al encajar
* Ordenar mal el dibujado: los tiles de adelante quedan detrás

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Cubo con líneas 2:1 limpias y luz en 3 caras | 2 |
| 6 tiles que encajan sin huecos | 4 |
| Isla con orden de dibujado correcto | 2 |
| Coherencia de luz y paleta entre tiles | 2 |
