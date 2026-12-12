# Resolución — Ejercicio 2: Fuego y humo

[Ver consigna](../../../consignas/vfx/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Fogata (6 frames, 80–100 ms, loop):**
* Base de leña fija (no se anima)
* 3 lenguas de fuego que suben a **distinto** ritmo: la del centro tarda 6 frames en subir y desprenderse, las laterales 4 y 5
* Núcleo amarillo casi blanco abajo, naranja en el medio, rojo arriba; las puntas se separan como gotas y desaparecen
* Una chispa ocasional (en 1 de cada 3 loops, si el motor permite variar)

**Humo (8 frames, 120 ms, loop):** volúmenes redondos que suben, se expanden y pierden píxeles (o pasan a dithering) hasta desaparecer arriba. Luz desde arriba: el borde superior de cada volumen es más claro.

**Antorcha (4 frames, 100 ms):** llama chica con 2 tonos y núcleo, que alterna inclinación izquierda y derecha. En el motor se combina con una luz 2D cuya energía varía un 10–15 % al azar.

## Cómo se llega

1. Fuego: dibujá la forma de cada lengua como una gota invertida que sube y se corta
2. Desfasá las lenguas para que el loop no se note
3. Humo: animá un solo "globo" que sube y después repetilo desfasado
4. Probá cada loop 20 segundos: si se nota el ciclo, alargalo o desfasá más

## Errores frecuentes

* Todas las lenguas suben juntas: el fuego "late"
* Fuego con contorno negro
* Humo que se mueve como el fuego (es más lento y más blando)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Fogata con lenguas desfasadas y colores por temperatura | 4 |
| Humo que sube, se expande y se disipa | 3 |
| Antorcha de 4 frames coherente | 1 |
| Loops que no se notan | 2 |
