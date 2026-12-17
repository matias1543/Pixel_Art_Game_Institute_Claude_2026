# Resolución de T11 · Semáforo con pausa

[Volver a la consigna](../../../consignas/herramientas/ej3.md) · [09 · Capas y cuadros de una señal](../../../../lecciones/clase-09.md)

**Pixel Logic** · pp. 216–217, 228–229 · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Construí una tira de cinco cuadros de 12×16 para una luz que avisa dos veces. Usá 350, 80, 140, 80 y 350 ms. Poné los destellos en los cuadros pares. Exportá una fila sin márgenes.

## Una solución razonada

La tira mide 60×16 y el período es 1000 ms. Los inicios de los destellos caen en 350 y 570 ms. Entre el último y el primero hay 700 ms de oscuridad continua al repetirse. Si no lo observás, revisá el orden y el bucle.

## Comprobación

Conservá un segundo total y acercá las dos luces 40 ms.

Probá 350, 80, 100, 80 y 390 ms. El segundo destello arranca en 530 ms y el bucle mantiene 1000 ms.

## Referencia visual de la clase

![300 ms apagada, 100 ms al encender y 200 ms con halo. El soporte queda registrado en la misma fila.](../../../../assets/laminas/09.png)

300 ms apagada, 100 ms al encender y 200 ms con halo. El soporte queda registrado en la misma fila.

[Tira PNG](../../../../assets/tiras/09.png) · 3 celdas de 16×16 px · [Animación GIF](../../../../assets/animaciones/09.gif) · 300 / 100 / 200 ms

[Más resoluciones de la materia](../README.md)
