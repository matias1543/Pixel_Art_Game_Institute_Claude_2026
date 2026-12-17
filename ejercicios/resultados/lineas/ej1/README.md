# Resolución de T12 · Tres rutas con el mismo destino

[Volver a la consigna](../../../consignas/lineas/ej1.md) · [10 · Escalones, curvas y grosor](../../../../lecciones/clase-10.md)

**Pixel Logic** · pp. 23–29 · [Arte lineal](../../../../contenido/capitulos/01.md)

## Problema

Trazá tres cables de 12 columnas y seis filas de grosor unitario. En A usá tramos 2,2,2,2,2,2. En B usá 3,1,3,1,3,1. En C usá 3,3,2,2,1,1. Bajá una fila entre tramos.

## Una solución razonada

Las tres rutas usan doce píxeles y llegan a la misma celda. A mantiene la pendiente, B vibra por alternar saltos y C acelera el giro. Usá A para una barra y C para un cable que cae. Un quiebre aislado en A suele delatar una corrección accidental.

## Comprobación

Reflejá C y uní las dos mitades sin engordar el vértice.

Compartí la última celda como eje. Las dos mitades usan 23 columnas y la punta sigue ocupando una.

## Referencia visual de la clase

![Contá los tramos de izquierda a derecha. Pasan de 4, 1, 3, 1 a 4, 2, 2, 1. El tercer ensayo añade dos medios tonos.](../../../../assets/laminas/10.png)

Contá los tramos de izquierda a derecha. Pasan de 4, 1, 3, 1 a 4, 2, 2, 1. El tercer ensayo añade dos medios tonos.

[Tira PNG](../../../../assets/tiras/10.png) · 3 celdas de 16×10 px

[Más resoluciones de la materia](../README.md)
