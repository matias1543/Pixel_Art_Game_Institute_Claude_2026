# Resolución de T35 · El sello pesado

[Volver a la consigna](../../../consignas/animacion/ej5.md) · [26 · Acción, reacción y salida](../../../../lecciones/clase-26.md)

**Pixel Logic** · pp. 218–226, 232 · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Construí cinco poses para levantar un sello, prepararlo, bajarlo, tocar el papel y recuperarlo. Marcá el cuadro de emisión de tinta. Creá dos secuencias de medio segundo con idéntico dibujo.

## Una solución razonada

Probá 80, 160, 40, 100 y 120 ms frente a 100 ms por pose. En A el contacto empieza a los 280 ms y en B a los 300. Hacé coincidir tinta y apoyo. Si se siente lento, acortá transición y probá pasar el tiempo sobrante a preparación.

## Comprobación

Sustituí la trayectoria recta por un arco manteniendo fija la marca final.

Desplazá el intermedio hacia un lado y mantené el último contacto sobre la carta en las mismas coordenadas.

## Referencia visual de la clase

![Secuencia de sellado. La base toca la carta en el tercer cuadro, a los 180 ms desde el inicio.](../../../../assets/laminas/26.png)

Secuencia de sellado. La base toca la carta en el tercer cuadro, a los 180 ms desde el inicio.

[Tira PNG](../../../../assets/tiras/26.png) · 4 celdas de 24×24 px · [Animación GIF](../../../../assets/animaciones/26.gif) · 120 / 60 / 70 / 150 ms

[Más resoluciones de la materia](../README.md)
