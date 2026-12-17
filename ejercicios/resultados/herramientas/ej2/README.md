# Resolución de T10 · El cambio equivocado

[Volver a la consigna](../../../consignas/herramientas/ej2.md) · [08 · El lápiz y la paleta de Aseprite](../../../../lecciones/clase-08.md)

**Pixel Logic** · pp. 17–18, 63–66, 104 · [Herramientas y límites](../../../../contenido/capitulos/00.md) · [Color](../../../../contenido/capitulos/03.md) · [Legibilidad](../../../../contenido/capitulos/04.md)

## Problema

Dibujá un casillero de 16×24 con puerta y llave del mismo rojo. Convertí una copia a indexado con una paleta pequeña. Intentá cambiar solo la puerta editando la entrada compartida. Después separá la llave.

## Una solución razonada

Al editar la misma entrada cambian ambas regiones aunque estén desconectadas. Asigná a la llave un índice propio con un tono distinguible y después cambiá el anterior. Mirá el índice seleccionado con el cuentagotas en cada zona.

## Comprobación

Creá una variante nocturna y comprobá que la llave siga visible en gris.

El diente de la llave sigue claro al bajar el valor de la pared. Si se borra, separá llave y muro en la paleta.

## Referencia visual de la clase

![Un contorno cerrado delimita el relleno. Si cambiás la entrada de color compartida, la ranura se conserva.](../../../../assets/laminas/08.png)

Un contorno cerrado delimita el relleno. Si cambiás la entrada de color compartida, la ranura se conserva.

[Tira PNG](../../../../assets/tiras/08.png) · 3 celdas de 16×16 px

[Más resoluciones de la materia](../README.md)
