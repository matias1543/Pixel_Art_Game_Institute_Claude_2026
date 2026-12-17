# Resolución de T09 · Una fuga de pintura

[Volver a la consigna](../../../consignas/herramientas/ej1.md) · [08 · El lápiz y la paleta de Aseprite](../../../../lecciones/clase-08.md)

**Pixel Logic** · pp. 14–18, 25–29 · [Herramientas y límites](../../../../contenido/capitulos/00.md) · [Arte lineal](../../../../contenido/capitulos/01.md)

## Problema

Trazá en 16×16 una caja cerrada con lápiz de un píxel. En una copia borrá el centro de un lado y en otra solo una esquina. Rellená con el balde contiguo y compará la conectividad elegida en el editor.

## Una solución razonada

Con conectividad por lados, el hueco en medio del borde comunica exterior e interior. Una esquina eliminada deja los vacíos en diagonal. Si ambos se inundan, revisá conectividad, tolerancia y si trabajás sobre la capa que tiene la línea.

## Comprobación

Diseñá una ventanita que se rellene sin tocar el marco ni el exterior.

Un marco cerrado de un píxel sin huecos deja dos regiones que el balde puede rellenar por separado.

## Referencia visual de la clase

![Un contorno cerrado delimita el relleno. Si cambiás la entrada de color compartida, la ranura se conserva.](../../../../assets/laminas/08.png)

Un contorno cerrado delimita el relleno. Si cambiás la entrada de color compartida, la ranura se conserva.

[Tira PNG](../../../../assets/tiras/08.png) · 3 celdas de 16×16 px

[Más resoluciones de la materia](../README.md)
