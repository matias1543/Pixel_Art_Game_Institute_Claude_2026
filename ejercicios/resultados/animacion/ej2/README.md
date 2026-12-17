# Resolución de T32 · Una correa con retraso

[Volver a la consigna](../../../consignas/animacion/ej2.md) · [22 · Respiración y movimiento secundario](../../../../lecciones/clase-22.md)

**Pixel Logic** · pp. 199–212, 224–226 · [Subpíxel](../../../../contenido/capitulos/08.md) · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Animá cuatro cuadros de reposo con la cadera fija. Separá la correa. En una versión hacela seguir al hombro y en otra retrasá un cuadro únicamente el extremo suelto.

## Una solución razonada

Si el hombro sigue bajo, medio, alto, medio, el extremo retrasado puede seguir medio, bajo, medio, alto. El último cuadro prepara el primero. Si la bolsa se desprende, fijá el origen al hombro y mové solo el tramo libre.

## Comprobación

Aislá la correa y comprobá que cada extremo regrese sin salto.

La unión superior vuelve al hombro en el contacto inicial. El centro de la tira todavía puede oscilar.

## Referencia visual de la clase

![Seguí las orejas para ver el ascenso y las botas para comprobar el ancla. El parpadeo ocurre al final.](../../../../assets/laminas/22.png)

Seguí las orejas para ver el ascenso y las botas para comprobar el ancla. El parpadeo ocurre al final.

[Tira PNG](../../../../assets/tiras/22.png) · 4 celdas de 24×24 px · [Animación GIF](../../../../assets/animaciones/22.gif) · 240 / 140 / 240 / 140 ms

[Más resoluciones de la materia](../README.md)
