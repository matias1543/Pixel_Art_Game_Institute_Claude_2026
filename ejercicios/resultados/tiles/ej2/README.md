# Resolución de T42 · Una plataforma que cambia de largo

[Volver a la consigna](../../../consignas/tiles/ej2.md) · [30 · Una plataforma que se entiende](../../../../lecciones/clase-30.md)

**Pixel Logic** · pp. 109–113, 139–141 · [Legibilidad](../../../../contenido/capitulos/04.md) · [Perspectivas del juego](../../../../contenido/capitulos/06.md)

## Problema

Dibujá nueve celdas de 16×16 para una plataforma rectangular. Conservá dos filas de luz en la cara superior. Armá versiones de 3×3 y 7×3 repitiendo únicamente los centros.

## Una solución razonada

Tres piezas por fila dan 48 px y siete dan 112. Las esquinas conservan 16 px de ancho. Si aparece una marca brillante cada 16 px en la plataforma larga, trasladá esa marca a una variante decorativa del centro.

## Comprobación

Superponé una guía en la línea de colisión y verificá los extremos.

La primera y última celda transitable coinciden con el borde superior. Un remate colgante no amplía el apoyo.

## Referencia visual de la clase

![La franja clara aparece únicamente arriba. Comprobá qué pasa al ensanchar el piso o subir una plataforma.](../../../../assets/laminas/30.png)

La franja clara aparece únicamente arriba. Comprobá qué pasa al ensanchar el piso o subir una plataforma.

[Tira PNG](../../../../assets/tiras/30.png) · 3 celdas de 56×24 px

[Más resoluciones de la materia](../README.md)
