# Resolución de T07 · ¿Cuánto ocupa el personaje?

[Volver a la consigna](../../../consignas/introduccion/ej2.md) · [07 · Elegir la resolución](../../../../lecciones/clase-07.md)

**Pixel Logic** · pp. 19–21, 87–94 · [Herramientas y límites](../../../../contenido/capitulos/00.md) · [Legibilidad](../../../../contenido/capitulos/04.md)

## Problema

Probá siluetas de 16, 24 y 32 píxeles de alto en una ventana de 160×90. Medí cuánto alto queda para el suelo y el salto si el HUD tapa las primeras diez filas y el salto desplaza el cuerpo cuarenta.

## Una solución razonada

Quedan 80 filas utilizables. Descontando el salto y la altura de cada silueta, los márgenes son 24, 16 y 8 filas. La de 32 se ve mejor de cerca, pero deja menos espacio para anticipar un techo. Dibujá ese techo para comprobarlo.

## Comprobación

Recalculá los márgenes para un salto de 32 px y elegí la cámara.

Quedan 32, 24 y 16 filas. Con 24 de alto el personaje dispone de su propia altura de margen.

## Referencia visual de la clase

![A la izquierda, original de 8×8 dentro de 16×16. En el centro se duplicó todo. A la derecha, correa redibujada.](../../../../assets/laminas/07.png)

A la izquierda, original de 8×8 dentro de 16×16. En el centro se duplicó todo. A la derecha, correa redibujada.

[Tira PNG](../../../../assets/tiras/07.png) · 3 celdas de 16×16 px

[Más resoluciones de la materia](../README.md)
