# Resolución — Ejercicio 3: Dithering

[Ver consigna](../../../consignas/luz/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Cielo de 128×64 con 4 colores:** ver [dithering de gradiente](../../../../assets/luz/dithering_gradiente.png) y [patrones](../../../../assets/luz/dithering_patrones.png).
* Colores de arriba hacia abajo: `#264d6e` → `#3e7fc1` → `#79c3e8` → `#c8ecf7`
* Cuatro franjas de 16 px; entre cada par, una banda de transición de 4 a 6 px con patrón 25 % → 50 % → 75 % (dithering ordenado)

**Roca de 32×32:**

![Roca con y sin dithering](roca_dithering.png)

* **Con dithering por clusters**: grupos irregulares de 2 a 4 píxeles del tono vecino en la zona de transición. Se ve áspera, con textura de piedra
* **Sin dithering**: franjas limpias de luz, medio y sombra. Se ve más "moderna" y legible a distancia

**Comparación:** en el cielo el dithering ordenado funciona porque el gradiente es liso y regular; en la roca, un patrón de ajedrez perfecto se vería mecánico, por eso se usan clusters irregulares. Las dos rocas son válidas: es una **decisión de estilo** que hay que sostener en todo el juego.

## Cómo se llega

1. Cielo: rellená las 4 franjas y aplicá en cada transición los patrones de Bayer 4×4 (en Aseprite, la herramienta *Gradient* con *Dithering: Ordered* hace esto entre dos colores)
2. Roca: pintala primero sin dithering; duplicá y agregá clusters a mano en las transiciones
3. Compará las dos a tamaño real y ampliadas ×4

## Errores frecuentes

* Ajedrez 50 % en superficies orgánicas: parece una trama de impresión
* Dithering en todos lados: la imagen se vuelve ruidosa
* Patrones sin orden en el cielo: se ve sucio en lugar de suave

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Cielo con 4 colores exactos y transiciones regulares | 3 |
| Roca con clusters irregulares bien ubicados | 3 |
| Roca sin dithering bien resuelta | 2 |
| Comparación como decisión de estilo | 2 |
