# Resolución de T14 · Tres tintas para una capucha

[Volver a la consigna](../../../consignas/lineas/ej3.md) · [11 · La limpieza de un borde](../../../../lecciones/clase-11.md)

**Pixel Logic** · pp. 30–37, 197–198 · [Arte lineal](../../../../contenido/capitulos/01.md) · [Subpíxel](../../../../contenido/capitulos/08.md)

## Problema

Conservá el interior de una capucha de 24×24. Generá tres bordes, negro continuo, violeta continuo y violeta interrumpido en la luz. Mostrá los tres sobre pared clara y sobre una sombra azul.

## Una solución razonada

El negro separa bien sobre pared clara. El borde selectivo puede recortar el lado oscuro si se pierde contra el azul. Recuperá dos segmentos críticos junto al cuello antes de oscurecer todo el perímetro. Buscá una solución que siga funcionando al cambiar de fondo.

## Comprobación

Aplicá el mismo criterio a las botas, donde el piso cambia de valor.

Conservá una sombra corta en la suela y un ribete claro sobre el tramo que pisa suelo oscuro.

## Referencia visual de la clase

![El borde interior calca al exterior en A. Variar su espesor rompe las bandas en B. En C cambia también la tinta.](../../../../assets/laminas/11.png)

El borde interior calca al exterior en A. Variar su espesor rompe las bandas en B. En C cambia también la tinta.

[Tira PNG](../../../../assets/tiras/11.png) · 3 celdas de 16×16 px

[Más resoluciones de la materia](../README.md)
