# Resolución de T43 · Dieciséis máscaras por lados

[Volver a la consigna](../../../consignas/tiles/ej3.md) · [31 · Autotiling con cuatro vecinos](../../../../lecciones/clase-31.md)

**Pixel Logic** · pp. 137–142, 157–159 · [Perspectivas del juego](../../../../contenido/capitulos/06.md)

## Problema

Con norte 1, este 2, sur 4 y oeste 8 calculá una T con el brazo vertical hacia abajo. Dibujá el atlas de 4×4 piezas de 16 px. Borrá el brazo central inferior y anotá las máscaras afectadas.

## Una solución razonada

Los índices de la fila superior son 2, 14 y 8. El brazo inferior vale 1. Al quitarlo, el centro vale 10. Su celda del atlas, contando desde cero, es columna 2, fila 2. Las puntas laterales no cambian porque la celda eliminada era diagonal.

## Comprobación

Hacé una isla con un hueco interno. Mostrá una esquina que exigiría información diagonal.

En una grilla de 5×5 vaciá el centro. La pieza al noroeste del hueco sigue teniendo cuatro vecinos cardinales y desconoce la falta al sudeste.

## Referencia visual de la clase

![La máscara central cambia de 15 a 13 cuando se quita el este. En el pasillo horizontal vale 10.](../../../../assets/laminas/31.png)

La máscara central cambia de 15 a 13 cuando se quita el este. En el pasillo horizontal vale 10.

[Tira PNG](../../../../assets/tiras/31.png) · 3 celdas de 24×24 px · [Atlas 4×4](../../../../assets/tiras/31_atlas.png)

[Más resoluciones de la materia](../README.md)
