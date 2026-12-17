# Resolución de T44 · Una ciudad en tres planos

[Volver a la consigna](../../../consignas/tiles/ej4.md) · [32 · Profundidad por capas](../../../../lecciones/clase-32.md)

**Pixel Logic** · pp. 235–237 · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Prepará tres capas para una cámara que recorre 48 px horizontales. Probá factores de desplazamiento 1/8, 3/8 y 3/4. Con una ventana de 160 px calculá el ancho necesario sin repetir las capas.

## Una solución razonada

Los planos se desplazan 6, 18 y 36 px. Necesitás al menos 166, 178 y 196 px si la cámara solo avanza desde el extremo inicial. Si un poste lejano adelanta a uno cercano, revisá el orden de los factores y el signo de los desplazamientos.

## Comprobación

Hacé un segundo recorrido hacia el otro lado y reservá margen en ambos extremos.

Con un desplazamiento de cámara de ±40 y un factor de 0,5 dejá 20 px extra a ambos lados del plano.

## Referencia visual de la clase

![Inicio, mitad y fin del paneo. La luna avanza 2 px, la ciudad 6, los postes 12 y el piso 16.](../../../../assets/laminas/32.png)

Inicio, mitad y fin del paneo. La luna avanza 2 px, la ciudad 6, los postes 12 y el piso 16.

[Tira PNG](../../../../assets/tiras/32.png) · 9 celdas de 96×54 px · [Animación GIF](../../../../assets/animaciones/32.gif) · 180 / 110 / 110 / 110 / 110 / 110 / 110 / 110 / 550 ms

[Más resoluciones de la materia](../README.md)
