# Resolución de T52 · El letrero que pide una tilde

[Volver a la consigna](../../../consignas/ui/ej3.md) · [36 · Letras, diálogos y mundo](../../../../lecciones/clase-36.md)

**Pixel Logic** · pp. 25–29, 53–57, 91–96 · [Arte lineal](../../../../contenido/capitulos/01.md) · [Antialiasing manual](../../../../contenido/capitulos/02.md) · [Legibilidad](../../../../contenido/capitulos/04.md)

## Problema

En letras de 5×7 componé ENVÍO, AÑO y ¡SÍ! con un píxel de separación horizontal y tres filas adicionales para diacríticos. Compará después I y 1, O y 0.

## Una solución razonada

ENVÍO usa 5 × 5 + 4 = 29 columnas si cada glifo ocupa cinco. Una altura de diez deja dos filas para el acento y una de aire. Cruzá el cero si se confunde con O y mantené una base común para la I y el uno.

## Comprobación

Ajustá la I a tres columnas en una segunda versión y comprobá qué ancho recuperás.

Si la Í adopta también el ancho de tres, ENVÍO pasa de 29 a 27 px. Reservá las filas del acento.

## Referencia visual de la clase

![La tilde ocupa dos filas y el cuerpo siete. Una fila vacía los separa. Revisá el cero cruzado y el pie del uno.](../../../../assets/laminas/36.png)

La tilde ocupa dos filas y el cuerpo siete. Una fila vacía los separa. Revisá el cero cruzado y el pie del uno.

[Tira PNG](../../../../assets/tiras/36.png) · 3 celdas de 29×10 px

[Más resoluciones de la materia](../README.md)
