# Resolución de T50 · Tres avisos en una sola barra

[Volver a la consigna](../../../consignas/ui/ej1.md) · [35 · Interfaz y paneles de nueve zonas](../../../../lecciones/clase-35.md)

**Pixel Logic** · pp. 79, 95–96, 109–113 · [Color](../../../../contenido/capitulos/03.md) · [Legibilidad](../../../../contenido/capitulos/04.md)

## Problema

En una franja de 96×16 incluí energía, cartas y una alarma. Reservá 4 px de margen a ambos lados y dos huecos de 4 px. Dividí el interior restante en 40, 24 y 16 px.

## Una solución razonada

Los anchos suman 80 y, con huecos y márgenes, 96. Representá la energía con segmentos, el correo con un sobre y dígitos y la alarma con un signo que cambie de silueta. Si los números saltan, reservá el ancho de la cifra mayor.

## Comprobación

Pasá de 9 a 10 cartas y verificá que los otros dos avisos queden quietos.

Reservá desde el principio dos espacios de cifra y alineá a la derecha dentro del contador.

## Referencia visual de la clase

![Guías sobre el panel original, ampliación horizontal y contador de correo. Las esquinas conservan su tamaño.](../../../../assets/laminas/35.png)

Guías sobre el panel original, ampliación horizontal y contador de correo. Las esquinas conservan su tamaño.

[Tira PNG](../../../../assets/tiras/35.png) · 3 celdas de 64×24 px

[Más resoluciones de la materia](../README.md)
