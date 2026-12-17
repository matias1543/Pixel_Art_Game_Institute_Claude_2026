# Resolución de T54 · Importar un clip sin saltos

[Volver a la consigna](../../../consignas/motores/ej2.md) · [38 · La misma escena en Unity](../../../../lecciones/clase-38.md)

**Pixel Logic** · pp. 19–21, 177–179, 228–234 · [Herramientas y límites](../../../../contenido/capitulos/00.md) · [Limpieza](../../../../contenido/capitulos/07.md) · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Importá en Unity la caminata de 192×24 con 16 PPU. Cortá por grilla de 24×24. Usá pivote común en el centro de la base de apoyo. Animá a 10 cuadros por segundo y compará con el GIF.

## Una solución razonada

Se obtienen ocho cuadros de 1,5 unidades de ancho. El ciclo dura 0,8 s y un avance de 20 px/s equivale a 1,25 unidades por segundo. Si cambia la altura de la base, comprobá las celdas y el pivote antes de animar el Transform.

## Comprobación

Convertí la escena a 32 PPU en una copia y ajustá cámara, piso y velocidad en conjunto.

El cuadro pasa a 0,75 unidades y el avance a 0,625 unidades/s. Para 180 px de alto la semialtura ortográfica es 2,8125 unidades.

## Referencia visual de la clase

![La referencia cuadrada mide una unidad. Con 32 PPU el personaje mide la mitad que con 16 PPU. Compará A y B.](../../../../assets/laminas/38.png)

La referencia cuadrada mide una unidad. Con 32 PPU el personaje mide la mitad que con 16 PPU. Compará A y B.

[Tira PNG](../../../../assets/tiras/38.png) · 2 celdas de 48×32 px

[Más resoluciones de la materia](../README.md)
