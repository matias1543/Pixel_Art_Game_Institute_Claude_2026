# Resolución de T58 · Un informe antes de exportar

[Volver a la consigna](../../../consignas/pipeline/ej3.md) · [41 · De la fuente a la tira](../../../../lecciones/clase-41.md)

**Pixel Logic** · pp. 19–21, 216–217 · [Herramientas y límites](../../../../contenido/capitulos/00.md) · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Ejecutá el inspector de Lua en el archivo de cuatro cuadros y en un sprite de 16×16 con un solo cuadro de 200 ms. Cambiá el tamaño previsto por el script y repetí la prueba.

## Una solución razonada

Con constantes 24 y 24, la primera pieza coincide y la segunda da aviso. Con 16 y 16 se invierte el resultado. El segundo archivo predice una tira de 16×16 y 200 ms en ambos casos. Un aviso solo indica que el archivo difiere de la especificación.

## Comprobación

Agregá una condición para avisar si la duración total supera un segundo.

Después del bucle agregá «if total > 1000 then app.alert("Supera un segundo") end». Con 1000 exactos no hay aviso.

## Referencia visual de la clase

![Cuatro celdas de 24×24. Buscá los cortes en las columnas 24, 48 y 72, contando desde cero. El ancho total es 96 px.](../../../../assets/laminas/41.png)

Cuatro celdas de 24×24. Buscá los cortes en las columnas 24, 48 y 72, contando desde cero. El ancho total es 96 px.

[Tira PNG](../../../../assets/tiras/41.png) · 4 celdas de 24×24 px

[Más resoluciones de la materia](../README.md)
