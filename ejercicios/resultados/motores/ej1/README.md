# Resolución de T53 · El píxel de control

[Volver a la consigna](../../../consignas/motores/ej1.md) · [37 · El primer cuarto en Godot](../../../../lecciones/clase-37.md)

**Pixel Logic** · pp. 19–21, 109–113, 232–234 · [Herramientas y límites](../../../../contenido/capitulos/00.md) · [Legibilidad](../../../../contenido/capitulos/04.md) · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Abrí el laboratorio de Godot. Probá 640×360 y 960×540. Hacé una captura de la carta a la derecha antes y después de alternar el filtro con F. Medí la ampliación en el sobre grande y el pequeño.

## Una solución razonada

La ventana base mide 320×180. El sprite pequeño escala por dos o por tres. En la muestra grande cada celda ya ocupa 6×6 unidades del lienzo. En las capturas debe medir 12 o 18 por lado. El filtro lineal mezcla los límites de la muestra ampliada.

## Comprobación

Repetí en una ventana de proporción diferente y anotá dónde aparecen las bandas.

En 800×600 el mayor múltiplo entero es dos. Al centrar 640×360 quedan 80 px por lado y 120 arriba y abajo.

## Referencia visual de la clase

![Compará el mismo damero a 1×, 2× y 4× dentro de tres marcos iguales. Cada casilla sigue siendo cuadrada.](../../../../assets/laminas/37.png)

Compará el mismo damero a 1×, 2× y 4× dentro de tres marcos iguales. Cada casilla sigue siendo cuadrada.

[Tira PNG](../../../../assets/tiras/37.png) · 3 celdas de 32×32 px

[Más resoluciones de la materia](../README.md)
