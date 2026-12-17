# 25 · El arco de un salto

[PA08 · Animación](../contenido/animacion.md) · Intermedio · Práctica · 3 h

## ¿Qué parte del salto controla el dibujo y cuál controla el juego?

**Pixel Logic** · pp. 215–226, 233 · [Animación](../contenido/capitulos/09.md)

Pág. 224   /   Distinguí qué parte lidera el salto y cuál sigue moviéndose al aterrizar.

Un salto jugable suele separar la trayectoria del personaje y la postura dibujada. Si la altura ya la controla el motor, desplazar además todo el sprite dentro de cada cuadro duplica el movimiento. La preparación, el estiramiento y la recepción pueden leerse aun con el ancla fija.

![Poses locales para el motor. El arco de la vista previa añade altura, mientras que la tira conserva un origen común.](../assets/laminas/25.png)

Poses locales para el motor. El arco de la vista previa añade altura, mientras que la tira conserva un origen común.

[Tira PNG](../assets/tiras/25.png) · 6 celdas de 24×24 px · [Animación GIF](../assets/animaciones/25.gif) · 150 / 90 / 130 / 100 / 90 / 180 ms

## Demostración y lectura · 45 min

1. Marcá preparación, salida, ápice, caída, aterrizaje y recuperación. Empezá con seis siluetas alineadas por su ancla.
2. Acercá las rodillas al torso en el ápice. En caída extendé las piernas. En recepción ensanchá la postura durante un instante.
3. En una copia para estudiar, mové las seis poses por un arco. Exportá para el motor una versión local sin altura duplicada.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 25.1 · Primer intento

Dibujá un arco con siete marcas a intervalos iguales de tiempo. Juntá las marcas verticalmente cerca de la cima.

<details>
<summary>Ver resolución 25.1</summary>

Para siete instantes igualmente espaciados usá alturas 0, 5, 8, 9, 8, 5, 0. Los saltos verticales absolutos son 5, 3, 1, 1, 3 y 5. Así la cima parece más lenta.

</details>

### 25.2 · Variación

Separá la postura de subida de la de caída usando solo las botas y la correa.

<details>
<summary>Ver resolución 25.2</summary>

En subida plegá las botas hacia atrás y dejá caer la punta de la correa. En descenso adelantá las plantas para recibir el suelo y levantá el extremo suelto por inercia.

</details>

### 25.3 · Comparación

Dibujá dos aterrizajes de peso distinto y variá el tiempo de recuperación.

<details>
<summary>Ver resolución 25.3</summary>

Probá una flexión de 70 ms y otra más profunda de 160 ms. En la segunda demorá el regreso a la altura normal. Ambas deben recuperar exactamente el mismo contacto de pies.

</details>

### 25.4 · Aplicación

Hacé una versión rápida de cuatro cuadros. Decidí qué poses pueden mantenerse mientras cambia la altura.

<details>
<summary>Ver resolución 25.4</summary>

Cuatro dibujos pueden cubrir impulso, subida, caída y recepción. Sostené la pose de subida mientras aumenta la altura y cambiá a caída cerca del ápice. La altura de juego se calcula aparte.

</details>

### 25.5 · Entrega

Entregá el salto con etiquetas de subida, caída y aterrizaje, junto a una prueba sobre una plataforma.

<details>
<summary>Ver resolución 25.5</summary>

En seis cuadros usá preparación en 1, subida en 2–3, caída en 4 y recepción en 5–6. Reproducí caída sin impulso al bajar de una plataforma. Revisá que el motor no sume la altura dos veces.

</details>

## Revisión · 30 min

Si se teletransporta en la cima, compará las anclas de salida y caída. Si parece liviano, alargá un poco la recuperación antes de aumentar la altura.

**Control** · ¿La fase se reconoce en una imagen quieta? ¿El salto vuelve a la misma línea de suelo?

**Para tu carpeta de la materia** · Ciclos y acción con duraciones y prueba de desplazamiento.

## Prácticos de profundización

- [T34 · Una altura, dos saltos](../ejercicios/consignas/animacion/ej4.md) · 30 min · [Resolución](../ejercicios/resultados/animacion/ej4/README.md)

[Video de la materia](../videos/PA08.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 24](clase-24.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [26 →](clase-26.md)
