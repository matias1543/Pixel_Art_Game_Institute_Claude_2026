# 07 · Elegir la resolución

[PA02 · Introducción al pixel art](../contenido/introduccion.md) · Principiante · TP · 3 h

## ¿Cuánto lugar necesita el rasgo que importa?

**Pixel Logic** · pp. 19–21, 88–94, 177–179 · [Herramientas y límites](../contenido/capitulos/00.md) · [Legibilidad](../contenido/capitulos/04.md) · [Limpieza](../contenido/capitulos/07.md)

Pág. 19   /   Identificá qué decisiones de tamaño dependen del espacio disponible en pantalla.

La resolución de trabajo decide cuántas celdas podés dedicar a un rasgo. La escala de presentación agranda esas celdas. Ampliar un ícono de 8×8 al doble conserva sus ocho decisiones por fila. Rediseñarlo en 16×16 permite separar los dedos, una hebilla o la abertura de una bolsa.

![A la izquierda, original de 8×8 dentro de 16×16. En el centro se duplicó todo. A la derecha, correa redibujada.](../assets/laminas/07.png)

A la izquierda, original de 8×8 dentro de 16×16. En el centro se duplicó todo. A la derecha, correa redibujada.

[Tira PNG](../assets/tiras/07.png) · 3 celdas de 16×16 px

## Demostración y lectura · 45 min

1. Dibujá una bolsa postal en 8×8 con la correa formando un arco. Reservá dos píxeles para el cierre.
2. Hacé una copia al 200 % por vecino más próximo. En otro archivo de 16×16 reconstruí la bolsa y afiná solo la correa.
3. Poné ambas versiones sobre el mismo fondo. Localizá qué parte del segundo dibujo utiliza las celdas adicionales.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 07.1 · Primer intento

Calculá cuántos bloques de 16×16 entran completos en 320×180. Marcá la franja sobrante.

<details>
<summary>Ver resolución 07.1</summary>

Entran 20 columnas y 11 filas completas, 220 bloques. Ocupan 320×176. Las cuatro filas restantes pueden quedar repartidas arriba y abajo o reservarse para un recorte.

</details>

### 07.2 · Variación

Dibujá un reloj de 8×8 y redibujalo en 16×16. En la versión grande hacé visible una segunda aguja.

<details>
<summary>Ver resolución 07.2</summary>

En 8×8 alcanza una marca vertical y el perímetro. En 16×16 añadí una aguja inclinada de longitud distinta. Evitá que las dos compartan todo el primer tramo.

</details>

### 07.3 · Comparación

Ampliá la misma imagen a 200 % y 150 % sin suavizado. Medí cuánto ocupa cada columna original.

<details>
<summary>Ver resolución 07.3</summary>

Al 200 % cada columna ocupa dos. Al 150 % cada par ocupa tres, normalmente repartidas entre una y dos. El orden varía con el muestreo. Medí varias columnas.

</details>

### 07.4 · Aplicación

Reducí una credencial de 24×24 a 12×12 a mano. Conservá dos rasgos y anotá qué eliminaste.

<details>
<summary>Ver resolución 07.4</summary>

Conservá la ranura del cordón y una mancha de retrato. Unificá el texto en una línea corta. Dibujar letras completas a ese tamaño puede borrar la diferencia entre foto y fondo.

</details>

### 07.5 · Entrega

Presentá la bolsa en 8×8, 16×16 y 24×24 con una justificación de cuál usarías en un inventario de casillas de 16 px.

<details>
<summary>Ver resolución 07.5</summary>

Elegí 16×16 cuando la casilla admita ocuparla entera. La de 8 deja margen pero pierde correa. La de 24 requiere redibujo o una escala que no conserva cada celda.

</details>

## Revisión · 30 min

En 320×180 entran 20 columnas por 11 filas completas y sobran 4 px verticales. A 150 % las celdas pueden ocupar anchos alternados.

**Control** · ¿Podés distinguir una ampliación exacta de un redibujo mirando el grosor de la correa?

**Para tu carpeta de la materia** · Objeto en tres resoluciones y prueba de contexto.

## Prácticos de profundización

- [T07 · ¿Cuánto ocupa el personaje?](../ejercicios/consignas/introduccion/ej2.md) · 20 min · [Resolución](../ejercicios/resultados/introduccion/ej2/README.md)
- [T08 · Una credencial de cuatro tonos](../ejercicios/consignas/introduccion/ej3.md) · 25 min · [Resolución](../ejercicios/resultados/introduccion/ej3/README.md)

[Video de la materia](../videos/PA02.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 06](clase-06.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [08 →](clase-08.md)
