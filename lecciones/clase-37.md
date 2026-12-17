# 37 · El primer cuarto en Godot

[PA13 · Integración en motores](../contenido/motores.md) · Avanzado · TP · 3 h

## ¿Dónde se desdibujó el borde que en Aseprite estaba limpio?

**Pixel Logic** · pp. 19–21, 109–113, 232–234 · [Herramientas y límites](../contenido/capitulos/00.md) · [Legibilidad](../contenido/capitulos/04.md) · [Animación](../contenido/capitulos/09.md)

Pág. 19   /   Partí de la relación entre lienzo y pantalla para elegir una resolución de referencia.

Al dibujar una pantalla de 320×180 en otra de 1280×720, cada celda ocupa 4×4 píxeles físicos. El filtro elige cómo muestrear la imagen y la escala determina cuánto ocupa cada celda. Comprobá las dos cosas por separado. Esta práctica usa Godot 4.3 o posterior.

![Compará el mismo damero a 1×, 2× y 4× dentro de tres marcos iguales. Cada casilla sigue siendo cuadrada.](../assets/laminas/37.png)

Compará el mismo damero a 1×, 2× y 4× dentro de tres marcos iguales. Cada casilla sigue siendo cuadrada.

[Tira PNG](../assets/tiras/37.png) · 3 celdas de 32×32 px

## Demostración y lectura · 45 min

1. Configurá un viewport de 320×180, estiramiento viewport, aspecto keep y escala integer. En CanvasItem usá el filtro Nearest. Revisá que los hijos hereden ese filtro.
2. Creá un AnimatedSprite2D y un recurso SpriteFrames. Cargá la tira de reposo, definí columnas y filas y reproducí los cuadros en orden.
3. En TileMapLayer creá un TileSet con una fuente de atlas y región de 16×16. Pintá una L, agregá al cadete y ejecutá la escena.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 37.1 · Primer intento

Importá un damero de 8×8 y medí una celda en una captura de 640×360. Anotá la medida prevista.

<details>
<summary>Ver resolución 37.1</summary>

Con viewport de 320×180, la salida duplica cada eje. Una celda ocupa 2×2 y el damero completo 16×16 píxeles físicos. Medí en la captura sin el zoom de la aplicación que la muestra.

</details>

### 37.2 · Variación

Duplicá el personaje. Forzá Linear en una copia y ampliá ambas para identificar qué cambia en los bordes.

<details>
<summary>Ver resolución 37.2</summary>

El filtro lineal mezcla las celdas vecinas al ampliar el objeto dentro del mundo. En el laboratorio alterná F y mirá el sobre grande. Cambiar solo el tamaño final de la ventana puede ocultar la diferencia.

</details>

### 37.3 · Comparación

Reconstruí el ciclo de reposo con sus duraciones. Compará el parpadeo con el original.

<details>
<summary>Ver resolución 37.3</summary>

En SpriteFrames a diez cuadros por segundo, duraciones relativas 2,4, 1,4, 2,4 y 1,4 equivalen a 240, 140, 240 y 140 ms. El parpadeo está en el último dibujo de la referencia.

</details>

### 37.4 · Aplicación

Pintá una escalera de seis tiles y hacé que el cadete la recorra. Revisá las uniones en tres posiciones.

<details>
<summary>Ver resolución 37.4</summary>

Colocá tres baldosas en la fila inferior, dos encima y una arriba. A 16 px por pieza son tres escalones. Para ensayar el apoyo, mové el ancla por sus tres centros sin introducir escala fraccionaria.

</details>

### 37.5 · Entrega

Guardá una escena ejecutable y dos capturas a escala entera. Documentá dónde fijaste el filtro, la resolución base y la duración del ciclo.

<details>
<summary>Ver resolución 37.5</summary>

Entregá capturas de 640×360 y 960×540. Registrá 320×180 de base, estiramiento por viewport, factor entero, filtro Nearest y período de 760 ms. Incluí la escena y el recurso de cuadros.

</details>

## Revisión · 30 min

Una celda de la prueba debe medir 2×2. Si se ve nítida pero cambia de ancho, revisá la escala de los padres y la del viewport.

**Control** · ¿Podés identificar si el fallo nace en la textura, en el nodo o al presentar la ventana?

**Para tu carpeta de la materia** · Escena en motor con escala declarada y movimiento estable.

## Prácticos de profundización

- [T53 · El píxel de control](../ejercicios/consignas/motores/ej1.md) · 35 min · [Resolución](../ejercicios/resultados/motores/ej1/README.md)

[Probar el recorrido en Godot](../godot/README.md) · [Herramientas y exportación](../plantillas/README.md) · [Video de la materia](../videos/PA13.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 36](clase-36.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [38 →](clase-38.md)
