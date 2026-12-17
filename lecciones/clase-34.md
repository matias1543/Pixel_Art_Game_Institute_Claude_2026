# 34 · Una oficina isométrica

[PA11 · Perspectivas y proyecciones](../contenido/perspectivas.md) · Intermedio · Práctica · 3 h

## ¿Cómo evitás las líneas gruesas en una unión de cuatro baldosas?

**Pixel Logic** · pp. 145–151, 157–160 · [Perspectivas del juego](../contenido/capitulos/06.md)

Pág. 148   /   Compará cómo se construye un objeto siguiendo ejes. Usá las guías de la página 158.

La convención llamada isométrica en muchos juegos de píxeles usa un rombo de proporción 2 a 1. Una arista avanza dos columnas por cada fila. Geométricamente es una aproximación dimétrica. Construir primero las superficies rellenas ayuda a evitar dos contornos superpuestos en las juntas.

![El rombo ocupa 32×16 dentro de una celda de 32×24. Al elevar el plano se ven dos caras de ocho píxeles.](../assets/laminas/34.png)

El rombo ocupa 32×16 dentro de una celda de 32×24. Al elevar el plano se ven dos caras de ocho píxeles.

[Tira PNG](../assets/tiras/34.png) · 3 celdas de 32×24 px · [Rombo](../assets/tiras/34_rombo.png)

## Demostración y lectura · 45 min

1. En 32×16 creá un rombo centrado. Desde arriba, usá anchos de fila 2, 6, 10, 14, 18, 22, 26 y 30, y repetilos a la inversa.
2. Ubicá copias desplazadas 16 px a la derecha y 8 hacia abajo o arriba. Alterná dos tonos para revisar cruces.
3. Elevá una baldosa ocho filas y uní sus vértices laterales y frontal con verticales. Separá las dos paredes por valor.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 34.1 · Primer intento

Construí una alfombra de 3×3 rombos sin líneas exteriores. Buscá huecos de un píxel.

<details>
<summary>Ver resolución 34.1</summary>

Avanzá con vectores (16,8) y (−16,8). Nueve rombos ocupan una envolvente de 96×48. Un fondo vivo debajo del mosaico revela huecos interiores sin confundirlos con las esquinas exteriores.

</details>

### 34.2 · Variación

Dibujá dos cajas de la misma base y alturas de 6 y 12 px. Verificá que compartan aristas paralelas.

<details>
<summary>Ver resolución 34.2</summary>

Partí de la misma planta de 32×16. Subí una tapa 6 filas y la otra 12, uniendo vértices con verticales. El perímetro inferior de ambas debe coincidir al superponerlas.

</details>

### 34.3 · Comparación

Armá una mesa de dos baldosas. Apoyá una taza dejando que su base siga el plano.

<details>
<summary>Ver resolución 34.3</summary>

Uní las tapas desplazadas (16,8) y quitá la arista interior. Apoyá una elipse de 6×3 dentro de esa superficie. Añadí una sombra que empiece justo en la base de la taza.

</details>

### 34.4 · Aplicación

Representá un escalón de 4 px y otro de 8. Mostrá la cara vertical y la superficie transitable.

<details>
<summary>Ver resolución 34.4</summary>

Trasladá cada tapa completa cuatro u ocho filas y rellená las verticales expuestas con dos tonos. Conservá el color superior para las caras caminables. Marcá la altura en una copia con guías.

</details>

### 34.5 · Entrega

Entregá una oficina de 4×4 baldosas con mesa, archivador y cadete. Reservá una ruta que pueda recorrerse sin atravesar muebles.

<details>
<summary>Ver resolución 34.5</summary>

La planta ocupa 128×64 antes de añadir altura. Dejá libre una fila de cuatro celdas y conectala con otra por un extremo. Verificá la ruta por las bases de los muebles, incluso donde se superponen sus techos.

</details>

## Revisión · 30 min

Con los anchos indicados, las filas correspondientes de rombos vecinos se complementan hasta 32. Si hay huecos, revisá el centrado y los desplazamientos 16 y 8.

**Control** · ¿Las intersecciones conservan el mismo grosor y las patas tocan el suelo?

**Para tu carpeta de la materia** · Objeto en tres cámaras y sala navegable.

## Prácticos de profundización

- [T48 · Un rombo que encastra](../ejercicios/consignas/perspectivas/ej3.md) · 35 min · [Resolución](../ejercicios/resultados/perspectivas/ej3/README.md)
- [T49 · El archivador cambia de cámara](../ejercicios/consignas/perspectivas/ej4.md) · 35 min · [Resolución](../ejercicios/resultados/perspectivas/ej4/README.md)

[Video de la materia](../videos/PA11.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 33](clase-33.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [35 →](clase-35.md)
