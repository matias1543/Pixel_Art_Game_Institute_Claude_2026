# Resolución de T45 · Luces que compiten

[Volver a la consigna](../../../consignas/tiles/ej5.md) · [32 · Profundidad por capas](../../../../lecciones/clase-32.md)

**Pixel Logic** · pp. 79, 109–113, 157–159 · [Color](../../../../contenido/capitulos/03.md) · [Legibilidad](../../../../contenido/capitulos/04.md) · [Perspectivas del juego](../../../../contenido/capitulos/06.md)

## Problema

Tomá cinco capturas de un trayecto. Marcá en cada una la zona más brillante y contá cuántas veces una ventana coincide con la cabeza. Prepará B bajando solo el contraste de esas ventanas.

## Una solución razonada

Una banda de fondo de valor cercano a la pared reduce el ruido durante todo el trayecto. Si el contorno se sigue perdiendo en una sola captura, reubicá el poste que lo toca. La evidencia es la nueva serie de cinco capturas, sin mover al personaje.

## Comprobación

Mostrá una toma en gris y pedí que señalen el camino sin explicar la escena.

Se debería poder recorrer la línea superior de las plataformas sin confundir ventanas de fondo con apoyos.

## Referencia visual de la clase

![Inicio, mitad y fin del paneo. La luna avanza 2 px, la ciudad 6, los postes 12 y el piso 16.](../../../../assets/laminas/32.png)

Inicio, mitad y fin del paneo. La luna avanza 2 px, la ciudad 6, los postes 12 y el piso 16.

[Tira PNG](../../../../assets/tiras/32.png) · 9 celdas de 96×54 px · [Animación GIF](../../../../assets/animaciones/32.gif) · 180 / 110 / 110 / 110 / 110 / 110 / 110 / 110 / 550 ms

[Más resoluciones de la materia](../README.md)
