# Resolución de T13 · El reloj sin centro

[Volver a la consigna](../../../consignas/lineas/ej2.md) · [10 · Escalones, curvas y grosor](../../../../lecciones/clase-10.md)

**Pixel Logic** · pp. 25–29, 45–49 · [Arte lineal](../../../../contenido/capitulos/01.md) · [Antialiasing manual](../../../../contenido/capitulos/02.md)

## Problema

Dibujá una esfera de reloj en 11×11 y otra en 12×12. Empezá por cuatro marcas cardinales, construí un cuarto y reflejalo. Ubicá el eje de las agujas antes de detallar.

## Una solución razonada

En 11×11 la celda central está en 5,5 contando desde cero. En 12×12 el centro cae entre los índices 5 y 6 de cada eje. Un pivote de 2×2 mantiene simetría. Si el arco se aplana, revisá el empalme de los cuadrantes antes de retocar los lados.

## Comprobación

Probá una sola aguja inclinada. Explicá cuál versión tolera mejor su giro.

Con un pivote de un píxel el reloj impar sostiene la aguja sin saltos de eje. El par admite mejor una aguja ancha.

## Referencia visual de la clase

![Contá los tramos de izquierda a derecha. Pasan de 4, 1, 3, 1 a 4, 2, 2, 1. El tercer ensayo añade dos medios tonos.](../../../../assets/laminas/10.png)

Contá los tramos de izquierda a derecha. Pasan de 4, 1, 3, 1 a 4, 2, 2, 1. El tercer ensayo añade dos medios tonos.

[Tira PNG](../../../../assets/tiras/10.png) · 3 celdas de 16×10 px

[Más resoluciones de la materia](../README.md)
