# 30 · Una plataforma que se entiende

[PA10 · Tilesets y entornos](../contenido/tilesets-entornos.md) · Intermedio · TP · 3 h

## ¿En qué fila esperás que se apoyen los pies?

**Pixel Logic** · pp. 79, 109–112, 137–140 · [Color](../contenido/capitulos/03.md) · [Legibilidad](../contenido/capitulos/04.md) · [Perspectivas del juego](../contenido/capitulos/06.md)

Pág. 139   /   Buscá la línea donde el personaje se apoya en una vista lateral.

En una vista lateral, el borde que sostiene al personaje comunica una regla de juego. Separá esa superficie del relleno y del adorno. Si una moldura parece otro piso a distinta altura, la lectura visual y la colisión se contradicen.

![La franja clara aparece únicamente arriba. Comprobá qué pasa al ensanchar el piso o subir una plataforma.](../assets/laminas/30.png)

La franja clara aparece únicamente arriba. Comprobá qué pasa al ensanchar el piso o subir una plataforma.

[Tira PNG](../assets/tiras/30.png) · 3 celdas de 56×24 px

## Demostración y lectura · 45 min

1. Armá una cuadrícula de nueve celdas de 16×16. Pintá primero la pieza superior central con una franja clara de dos filas.
2. Adaptá esa franja a las dos esquinas. Completá laterales, relleno y base. Probá la misma familia en anchos de tres y siete piezas.
3. Poné al personaje en tres apoyos. Solapá una guía de color donde empieza la superficie sólida y ocultala después.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 30.1 · Primer intento

Dibujá una sección de piso de tres tiles y mantené la superficie a una altura constante.

<details>
<summary>Ver resolución 30.1</summary>

En 48×16 mantené la primera fila de apoyo en y = 0 en las tres piezas. La esquina de entrada y la de salida pueden cambiar de textura debajo de la franja clara.

</details>

### 30.2 · Variación

Prolongá el conjunto a siete tiles reutilizando la pieza central. Buscá un corte de iluminación.

<details>
<summary>Ver resolución 30.2</summary>

Conservá los extremos y usá cinco centros para llegar a 112×16. Si reaparece un salto de luz cada 16, unificá la altura y el valor de la franja antes de trabajar el desgaste.

</details>

### 30.3 · Comparación

Añadí una baldosa rota que conserve el plano de apoyo. Revisá si parece un pozo.

<details>
<summary>Ver resolución 30.3</summary>

Dejá dos filas continuas en la parte superior y ubicá la grieta por debajo. Un corte oscuro que llega a la zona de apoyo sugiere un hueco. Dibujá encima una bota para comprobarlo.

</details>

### 30.4 · Aplicación

Diseñá un cartel decorativo con poco contraste y otro interactivo con una señal clara.

<details>
<summary>Ver resolución 30.4</summary>

Dale al decorativo un valor cercano a la pared. En el activo añadí una lengüeta de forma reconocible y un claro fijo. Revisá que siga destacándose con el color desactivado.

</details>

### 30.5 · Entrega

Entregá una matriz de 3×3 piezas y una sala lateral con dos alturas. Dibujá en una copia las colisiones previstas.

<details>
<summary>Ver resolución 30.5</summary>

La matriz ocupa 48×48. En una sala con desnivel de 16 px pintá en otra capa las caras superiores sólidas. Si una línea de colisión atraviesa una marca que parece un pozo, revisá el gráfico.

</details>

## Revisión · 30 min

Si el jugador apoya por encima del borde visible, corregí primero la relación entre guía y dibujo. Si la moldura parece jugable, interrumpí su continuidad.

**Control** · ¿Se puede marcar dónde aterriza el cadete sin mostrar la capa de colisión?

**Para tu carpeta de la materia** · Atlas, sala y fondo con movimiento por capas.

## Prácticos de profundización

- [T42 · Una plataforma que cambia de largo](../ejercicios/consignas/tiles/ej2.md) · 30 min · [Resolución](../ejercicios/resultados/tiles/ej2/README.md)

[Video de la materia](../videos/PA10.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 29](clase-29.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [31 →](clase-31.md)
