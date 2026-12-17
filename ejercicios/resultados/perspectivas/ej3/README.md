# Resolución de T48 · Un rombo que encastra

[Volver a la consigna](../../../consignas/perspectivas/ej3.md) · [34 · Una oficina isométrica](../../../../lecciones/clase-34.md)

**Pixel Logic** · pp. 145–151, 158 · [Perspectivas del juego](../../../../contenido/capitulos/06.md)

## Problema

Dibujá un rombo de 32×16 y repetilo en los vectores de pantalla (16,8) y (−16,8). Elevá uno de los cuatro centros ocho filas. Hacé visibles las paredes laterales sin cambiar la base del mapa.

## Una solución razonada

Las primeras ocho filas ocupan 2, 6, 10, 14, 18, 22, 26 y 30 celdas. Sumadas y reflejadas cubren 256. Los tramos de las filas superpuestas completan 32 sin huecos. Si se duplica una arista, construí primero los rellenos y trazá una sola división.

## Comprobación

Colocá una maceta con base elíptica sobre la baldosa elevada.

Centrala en la cara superior y dejá atrás la mitad posterior del borde. La sombra nace en la elipse de contacto.

## Referencia visual de la clase

![El rombo ocupa 32×16 dentro de una celda de 32×24. Al elevar el plano se ven dos caras de ocho píxeles.](../../../../assets/laminas/34.png)

El rombo ocupa 32×16 dentro de una celda de 32×24. Al elevar el plano se ven dos caras de ocho píxeles.

[Tira PNG](../../../../assets/tiras/34.png) · 3 celdas de 32×24 px · [Rombo](../../../../assets/tiras/34_rombo.png)

[Más resoluciones de la materia](../README.md)
