# Resolución de T33 · La baldosa de calibración

[Volver a la consigna](../../../consignas/animacion/ej3.md) · [23 · Caminar sin patinar](../../../../lecciones/clase-23.md)

**Pixel Logic** · pp. 215–221, 227–229 · [Animación](../../../../contenido/capitulos/09.md)

## Problema

En un ciclo de ocho cuadros hacé retroceder la suela 2 px por cuadro durante el apoyo. Ensayá 80, 100 y 125 ms por cuadro. Anotá qué velocidad de mundo compensa cada versión.

## Una solución razonada

Dividí el retroceso por la duración en segundos. Resultan 25, 20 y 16 px/s. El ciclo completo dura 640, 800 y 1000 ms respectivamente. Un paso desliza si el piso recorre más distancia que la suela durante el apoyo.

## Comprobación

Convertí la última versión en carrera intercalando una suspensión. Volvé a medir el apoyo.

Un apoyo de 2 px en 80 ms sigue pidiendo 25 px/s. En suspensión dejá de medir la suela contra el piso.

## Referencia visual de la clase

![Primer medio ciclo y contacto opuesto. La misma suela pasa por x = 15, 13, 11, 9 y 7. El piso acompaña el apoyo.](../../../../assets/laminas/23.png)

Primer medio ciclo y contacto opuesto. La misma suela pasa por x = 15, 13, 11, 9 y 7. El piso acompaña el apoyo.

[Tira PNG](../../../../assets/tiras/23.png) · 8 celdas de 24×24 px · [Animación GIF](../../../../assets/animaciones/23.gif) · 100 / 100 / 100 / 100 / 100 / 100 / 100 / 100 ms

[Más resoluciones de la materia](../README.md)
