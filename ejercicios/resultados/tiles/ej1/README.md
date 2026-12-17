# Resolución de T41 · La costura en el centro

[Volver a la consigna](../../../consignas/tiles/ej1.md) · [29 · Baldosas sin costuras](../../../../lecciones/clase-29.md)

**Pixel Logic** · pp. 116–129, 170–173 · [Tramado](../../../../contenido/capitulos/05.md) · [Limpieza](../../../../contenido/capitulos/07.md)

## Problema

En una baldosa 16×16 hacé una veta que salga por derecha en la fila 6. Repetí la pieza 4×4. Corré el diseño ocho píxeles con envoltura en ambos ejes, arreglá el centro y devolvé el desplazamiento.

## Una solución razonada

La veta debe continuar en el borde izquierdo y mantener su grosor. El desplazamiento lleva las antiguas juntas al interior. Si aparece otra cruz al repetir, revisá también la unión de las cuatro esquinas con un desplazamiento diagonal.

## Comprobación

Hacé dos variantes que cambien solo el cuadrado interior de 10×10.

En 16×16 conservá tres filas y tres columnas por lado. Alterná una grieta y una mancha dentro de las 100 celdas centrales.

## Referencia visual de la clase

![Buscá la junta horizontal de la grieta. Al variar el interior podés conservar las uniones de las cuatro copias.](../../../../assets/laminas/29.png)

Buscá la junta horizontal de la grieta. Al variar el interior podés conservar las uniones de las cuatro copias.

[Tira PNG](../../../../assets/tiras/29.png) · 3 celdas de 32×32 px

[Más resoluciones de la materia](../README.md)
