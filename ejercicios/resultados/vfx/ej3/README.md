# Resolución de T39 · La carta estalla en papel

[Volver a la consigna](../../../consignas/vfx/ej3.md) · [28 · Magia y partículas](../../../../lecciones/clase-28.md)

**Pixel Logic** · pp. 215–226, 232–234 · [Animación](../../../../contenido/capitulos/09.md)

## Problema

En 32×32 diseñá una apertura mágica de ocho cuadros. Reservá dos de carga, uno de luz, tres de expansión y dos de caída de restos. El centro debe despejarse antes del final.

## Una solución razonada

Usá radios aproximados de 4, 2, 3, 7, 11 y 14 px para los seis primeros estados. Convertí el disco en aro en el cuarto. En el séptimo y octavo dejá dos o tres papeles caer con arcos diferentes. Si tapa la recompensa, despejá el centro antes.

## Comprobación

Reducí a cuatro poses y decidí cuál de las fases puede contarse con duración.

Reservá preparación, ruptura, apertura y caída. Prolongá la primera para sugerir carga sin agregar una quinta pose.

## Referencia visual de la clase

![Concentración, destello y expansión. Fijate que el centro no se corre aunque se rompa el aro.](../../../../assets/laminas/28.png)

Concentración, destello y expansión. Fijate que el centro no se corre aunque se rompa el aro.

[Tira PNG](../../../../assets/tiras/28.png) · 6 celdas de 32×32 px · [Animación GIF](../../../../assets/animaciones/28.gif) · 140 / 100 / 60 / 90 / 100 / 180 ms

[Más resoluciones de la materia](../README.md)
