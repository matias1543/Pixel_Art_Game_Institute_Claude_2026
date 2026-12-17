# Resolución de T63 · Tres tintas por cuadrante

[Volver a la consigna](../../../consignas/especialidades/ej4.md) · [43 · Del volumen 3D al píxel elegido](../../../../lecciones/clase-43.md)

**Pixel Logic** · pp. 80–85, 118–122 · [Color](../../../../contenido/capitulos/03.md) · [Tramado](../../../../contenido/capitulos/05.md)

## Problema

Dibujá un cartel de 16×16 con cuatro bloques de 8×8. Usá en cada bloque como máximo tres tintas opacas y transparencia. Conservá una tinta común a los cuatro. Es una limitación inventada para practicar.

## Una solución razonada

El máximo teórico es nueve tonos opacos distintos si cada bloque agrega dos exclusivos. Compartir más colores permite cruzar las fronteras con un trazo continuo. Si el letrero se cuartea, unificá el medio antes de sumar trama.

## Comprobación

Reducí a seis colores globales y pasá un borde en diagonal por los cuatro cuadrantes.

Usá ternas ABC, ABD, ABE y ABF. Una línea quebrada en A puede atravesar los cuatro bloques sin costura.

## Referencia visual de la clase

![Dos vistas construidas por planos y una reducción a tres tintas. La ranura permanece en las mismas filas.](../../../../assets/laminas/43.png)

Dos vistas construidas por planos y una reducción a tres tintas. La ranura permanece en las mismas filas.

[Tira PNG](../../../../assets/tiras/43.png) · 3 celdas de 32×32 px

[Más resoluciones de la materia](../README.md)
