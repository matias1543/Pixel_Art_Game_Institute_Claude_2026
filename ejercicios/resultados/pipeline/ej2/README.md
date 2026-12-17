# Resolución de T57 · La tira y los datos

[Volver a la consigna](../../../consignas/pipeline/ej2.md) · [41 · De la fuente a la tira](../../../../lecciones/clase-41.md)

**Pixel Logic** · pp. 17–21, 228–234 · [Herramientas y límites](../../../../contenido/capitulos/00.md) · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Importá la referencia de la clase 41 como cuatro cuadros. Exportá con la orden del laboratorio. Duplicá el último cuadro y cambiale la duración a 90 ms. Contrastá ambos JSON y ambas tiras.

## Una solución razonada

La primera fila mide 96×24 y dura 760 ms. La segunda mide 120×24 y dura 850 ms. La quinta celda empieza en x = 96. Si las dos tiras miden lo mismo, revisá el recorte, la combinación de duplicados o el rango de exportación.

## Comprobación

Registrá una regla para detectar si la cantidad de tiempos deja de coincidir con la de cuadros.

Compará el largo de la lista de tiempos con el número de celdas de la tira. Si falta uno, detené la importación.

## Referencia visual de la clase

![Cuatro celdas de 24×24. Buscá los cortes en las columnas 24, 48 y 72, contando desde cero. El ancho total es 96 px.](../../../../assets/laminas/41.png)

Cuatro celdas de 24×24. Buscá los cortes en las columnas 24, 48 y 72, contando desde cero. El ancho total es 96 px.

[Tira PNG](../../../../assets/tiras/41.png) · 4 celdas de 24×24 px

[Más resoluciones de la materia](../README.md)
