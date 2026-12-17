# Resolución de T23 · El mismo porcentaje, otra textura

[Volver a la consigna](../../../consignas/luz/ej3.md) · [17 · Tramado, suavizado y subpíxel](../../../../lecciones/clase-17.md)

**Pixel Logic** · pp. 115–124 · [Tramado](../../../../contenido/capitulos/05.md)

## Problema

En tres parches de 8×8 repartí 32 celdas claras y 32 oscuras. Hacé un damero, franjas horizontales y grupos de cuatro. Aplicá cada parche a la misma pared de 32×16.

## Una solución razonada

Las cantidades coinciden. El damero alterna cada vecino horizontal y vertical. Las franjas sugieren dirección. Los grupos hacen visible una escala mayor. Si la pared parece un tablero, acercá los dos valores antes de subir la densidad.

## Comprobación

Recortá la zona tramada a una franja de dos filas y medí qué textura sobrevive.

En dos filas se ve el damero completo, las franjas dejan un corte y los bloques de 2×2 parecen rayas verticales.

## Referencia visual de la clase

![Cada bloque tiene 16 celdas. Los claros ocupan 0, 4, 8 y 12. Alejá la vista para ver los tonos aparentes.](../../../../assets/laminas/17.png)

Cada bloque tiene 16 celdas. Los claros ocupan 0, 4, 8 y 12. Alejá la vista para ver los tonos aparentes.

[Tira PNG](../../../../assets/tiras/17.png) · 4 celdas de 4×4 px

[Más resoluciones de la materia](../README.md)
