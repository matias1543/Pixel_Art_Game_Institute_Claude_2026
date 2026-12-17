# 17 · Tramado, suavizado y subpíxel

[PA06 · Luz, volumen y texturas](../contenido/luz-volumen.md) · Principiante · Cierre · 3 h

## ¿Cómo sugerís un tono o un desplazamiento que falta?

**Pixel Logic** · pp. 39–45, 55–59, 115–125, 188–195 · [Antialiasing manual](../contenido/capitulos/02.md) · [Tramado](../contenido/capitulos/05.md) · [Subpíxel](../contenido/capitulos/08.md)

Pág. 118   /   Contá las celdas de un patrón repetido. Después comparalo con el borde de la página 45.

El tramado alterna colores sobre un área para sugerir una mezcla. El antialiasing manual suaviza un límite con tonos intermedios. El subpíxel reparte contraste entre celdas vecinas para sugerir una posición intermedia. Estas operaciones responden a problemas distintos y pueden combinarse si queda espacio.

![Cada bloque tiene 16 celdas. Los claros ocupan 0, 4, 8 y 12. Alejá la vista para ver los tonos aparentes.](../assets/laminas/17.png)

Cada bloque tiene 16 celdas. Los claros ocupan 0, 4, 8 y 12. Alejá la vista para ver los tonos aparentes.

[Tira PNG](../assets/tiras/17.png) · 4 celdas de 4×4 px

## Demostración y lectura · 45 min

1. En una banda de 16×4 pintá bloques de cuatro columnas. Ocupá 0, 4, 8 y 12 de las 16 celdas de cada bloque con un segundo tono bien repartido.
2. En una curva dura colocá un tono intermedio solo donde cambia bruscamente la dirección. Compará con cubrir todo el borde.
3. Sobre negro, probá dos celdas sucesivas con intensidades claro y negro, luego dos medios y por fin negro y claro. El centro aparente se desplaza.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 17.1 · Primer intento

Construí una transición de cinco densidades en 20×4 y mirala a distancia.

<details>
<summary>Ver resolución 17.1</summary>

Usá cinco bloques de 4×4 con 0, 4, 8, 12 y 16 celdas claras. Cubren 0, 25, 50, 75 y 100 %. Repartí primero los grupos de cuatro en cuadrantes distintos.

</details>

### 17.2 · Variación

Probá damero y líneas quebradas en el lado oscuro de una pared. Conservá igual proporción de los tonos.

<details>
<summary>Ver resolución 17.2</summary>

En cada muestra de 8×8 repartí 32 claros. El damero cruza las filas y las líneas quebradas sugieren una dirección. Si se vuelve el foco de la escena, reducí la distancia entre valores.

</details>

### 17.3 · Comparación

Suavizá una curva interior y una exterior. Cambiá el fondo y decidí qué píxeles conservar.

<details>
<summary>Ver resolución 17.3</summary>

El tono interior queda rodeado por colores de la pieza y suele sobrevivir al cambio de fondo. Retirá los exteriores que forman una aureola. Revisá que el giro siga leyéndose a escala real.

</details>

### 17.4 · Aplicación

Hacé tres imágenes de una luz que avanza una celda. Compará el salto directo con un intermedio de dos tonos medios.

<details>
<summary>Ver resolución 17.4</summary>

En dos celdas sucesivas probá claro y negro, dos medios, negro y claro. La luz parece cruzar la frontera. Si el cuadro medio oscurece demasiado, elevá juntos los medios hasta recuperar continuidad.

</details>

### 17.5 · Entrega

Cerrá la lámina del nivel con los cuatro materiales, un personaje estático propio de 32×32, paleta .hex, prueba en gris y autocrítica. Anotá qué técnica omitiste.

<details>
<summary>Ver resolución 17.5</summary>

Presentá la fila de materiales, el personaje y una copia en gris junto con la paleta. Una decisión justificable es omitir trama en la cara para que las pupilas conserven el contraste principal.

</details>

## Revisión · 30 min

Si el tramado domina, acercá sus dos valores o reducí la superficie. Dos medios son una aproximación visual que puede necesitar ajuste según el fondo.

**Control** · ¿Podés señalar qué problema concreto resuelve cada técnica? Revisá la rúbrica del nivel antes de avanzar.

**Para tu carpeta de la materia** · Primer caso de portfolio con cuatro materiales.

## Prácticos de profundización

- [T23 · El mismo porcentaje, otra textura](../ejercicios/consignas/luz/ej3.md) · 25 min · [Resolución](../ejercicios/resultados/luz/ej3/README.md)
- [T24 · La curva y el halo](../ejercicios/consignas/luz/ej4.md) · 30 min · [Resolución](../ejercicios/resultados/luz/ej4/README.md)
- [T25 · Niebla de tres capas](../ejercicios/consignas/luz/ej5.md) · 35 min · [Resolución](../ejercicios/resultados/luz/ej5/README.md)

[Video de la materia](../videos/PA06.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 16](clase-16.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [18 →](clase-18.md)
