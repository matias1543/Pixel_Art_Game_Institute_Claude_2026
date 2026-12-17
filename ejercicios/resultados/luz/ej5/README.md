# Resolución de T25 · Niebla de tres capas

[Volver a la consigna](../../../consignas/luz/ej5.md) · [17 · Tramado, suavizado y subpíxel](../../../../lecciones/clase-17.md)

**Pixel Logic** · pp. 119–133, 235–236 · [Tramado](../../../../contenido/capitulos/05.md) · [Animación](../../../../contenido/capitulos/09.md)

## Problema

En 96×32 construí un cielo de tres bandas. Conservá dos colores por transición. Introducí trama irregular cerca del horizonte y una franja rayada que deje ver el fondo entre celdas. Desplazá el cielo un píxel en una copia.

## Una solución razonada

Si la franja y el fondo tienen patrones de la misma frecuencia, pueden interferir al moverse. Compará las dos posiciones a tamaño real. Reducí el contraste de la trama lejana y dejá una zona sin patrón detrás de la figura.

## Comprobación

Hacé otra prueba con una máscara de transparencia real y anotá qué versión parpadea menos.

Una capa con opacidad uniforme evita el choque periódico entre dos patrones. Compará los dos fondos en movimiento.

## Referencia visual de la clase

![Cada bloque tiene 16 celdas. Los claros ocupan 0, 4, 8 y 12. Alejá la vista para ver los tonos aparentes.](../../../../assets/laminas/17.png)

Cada bloque tiene 16 celdas. Los claros ocupan 0, 4, 8 y 12. Alejá la vista para ver los tonos aparentes.

[Tira PNG](../../../../assets/tiras/17.png) · 4 celdas de 4×4 px

[Más resoluciones de la materia](../README.md)
