# Resolución de T30 · Lectura contra tres fondos

[Volver a la consigna](../../../consignas/sprites/ej5.md) · [18 · Un protagonista reconocible](../../../../lecciones/clase-18.md)

**Pixel Logic** · pp. 103–113, 166–169 · [Legibilidad](../../../../contenido/capitulos/04.md) · [Limpieza](../../../../contenido/capitulos/07.md)

## Problema

Poné el mismo sprite sobre piso claro, pared oscura y puerta rayada. En A cambiá solo el fondo. En B cambiá solo el perímetro. Señalá qué solución cuesta menos mantener en movimiento.

## Una solución razonada

Para la puerta, una franja de valor uniforme detrás de la zona de paso evita engrosar al personaje. Si el problema se repite en todas partes, reservá un borde oscuro para la parte iluminada y un reflejo corto en el lado opuesto.

## Comprobación

Probá que la solución elegida también sirva para el enemigo más pequeño.

El enemigo chico debe conservar separación en el peor fondo. Probá una franja detrás de él antes de sumarle otro borde.

## Referencia visual de la clase

![Buscá orejas, bolso y botas en la silueta. Después verificá qué bordes se mezclan con el entorno oscuro.](../../../../assets/laminas/18.png)

Buscá orejas, bolso y botas en la silueta. Después verificá qué bordes se mezclan con el entorno oscuro.

[Tira PNG](../../../../assets/tiras/18.png) · 3 celdas de 24×24 px

[Más resoluciones de la materia](../README.md)
