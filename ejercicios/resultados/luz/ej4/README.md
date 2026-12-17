# Resolución de T24 · La curva y el halo

[Volver a la consigna](../../../consignas/luz/ej4.md) · [17 · Tramado, suavizado y subpíxel](../../../../lecciones/clase-17.md)

**Pixel Logic** · pp. 39–54, 55–59 · [Antialiasing manual](../../../../contenido/capitulos/02.md)

## Problema

Dibujá una manija curva de 24×16 con dos tonos. En B añadí tres celdas de valor intermedio solo dentro de los giros. En C extendelas al exterior. Mostrá cada opción sobre crema y tinta.

## Una solución razonada

El interior puede aprovechar el color del objeto. El exterior mezcla con un fondo que puede cambiar. Si aparece una aureola sobre tinta, quitá las celdas que suponían un fondo crema. Para decidir si suavizaste demasiado, mirá el ancho aparente en la punta.

## Comprobación

Probá la misma transición en un arco casi plano y en una diagonal regular de 45 grados.

Un pequeño puente al final de un escalón largo suaviza el arco. A 45° una fila paralela suele engordar la línea.

## Referencia visual de la clase

![Cada bloque tiene 16 celdas. Los claros ocupan 0, 4, 8 y 12. Alejá la vista para ver los tonos aparentes.](../../../../assets/laminas/17.png)

Cada bloque tiene 16 celdas. Los claros ocupan 0, 4, 8 y 12. Alejá la vista para ver los tonos aparentes.

[Tira PNG](../../../../assets/tiras/17.png) · 4 celdas de 4×4 px

[Más resoluciones de la materia](../README.md)
