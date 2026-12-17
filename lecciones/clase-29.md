# 29 · Baldosas sin costuras

[PA10 · Tilesets y entornos](../contenido/tilesets-entornos.md) · Intermedio · Práctica · 3 h

## ¿Por qué aparece una cuadrícula al repetir un suelo?

**Pixel Logic** · pp. 116–129, 139–142, 170–173 · [Tramado](../contenido/capitulos/05.md) · [Perspectivas del juego](../contenido/capitulos/06.md) · [Limpieza](../contenido/capitulos/07.md)

Pág. 125   /   Identificá un patrón con personalidad propia. ¿Cómo evitarías que se repita en filas?

Una baldosa o tile es una pieza que se repite. Sus bordes deben continuar el patrón del vecino. Incluso si las uniones son perfectas, una mancha muy singular en el centro puede revelar la repetición. Hay que revisar la costura y el ritmo a distancia.

![Buscá la junta horizontal de la grieta. Al variar el interior podés conservar las uniones de las cuatro copias.](../assets/laminas/29.png)

Buscá la junta horizontal de la grieta. Al variar el interior podés conservar las uniones de las cuatro copias.

[Tira PNG](../assets/tiras/29.png) · 3 celdas de 32×32 px

## Demostración y lectura · 45 min

1. En 16×16 pintá una base y tres grupos de desgaste. Si una grieta sale por el lado derecho, continuá su trazo en el izquierdo a la altura correspondiente.
2. Repetí la pieza en una cuadrícula de 4×4. Desplazá el patrón ocho píxeles con envoltura para llevar las uniones al centro.
3. Corregí la junta y devolvé el desplazamiento. Hacé dos variantes cambiando solo el interior y volvé a probarlas mezcladas.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 29.1 · Primer intento

Construí una baldosa lisa y verificá una repetición de 64×64. Identificá las juntas que sí querés conservar.

<details>
<summary>Ver resolución 29.1</summary>

Cuatro repeticiones de 16 por eje producen 64×64. Si querés una superficie lisa, el borde de cada pieza desaparece. Una junta intencional debe mantener grosor constante sin duplicarse al unir dos piezas.

</details>

### 29.2 · Variación

Hacé que una veta salga por arriba y reaparezca abajo. Comprobala en una columna de cuatro piezas.

<details>
<summary>Ver resolución 29.2</summary>

Hacé salir la veta por la columna 6 de la primera fila y retomá en la misma columna de la última. En la torre de 16×64 seguí las tres uniones y buscá cambios bruscos de grosor.

</details>

### 29.3 · Comparación

Creá una mancha clara dominante. Observá la cuadrícula que genera y repartí su contraste en grupos menores.

<details>
<summary>Ver resolución 29.3</summary>

Una mancha blanca idéntica cada dieciséis píxeles revela el módulo. Repartí la luz en dos grupos menores de distinto largo y acercá uno de sus valores al del piso. Volvé a mirar desenfocado.

</details>

### 29.4 · Aplicación

Diseñá tres variantes con el mismo perímetro y distinto desgaste central.

<details>
<summary>Ver resolución 29.4</summary>

Dejá fijo un marco de dos píxeles por lado. Queda un interior de 12×12 para ensayar una grieta, una marca de tránsito y una pieza casi lisa. Los cuatro bordes deben ser idénticos.

</details>

### 29.5 · Entrega

Entregá un piso de 8×5 tiles usando las tres variantes. Rodeá en una copia cualquier repetición que aún llame la atención.

<details>
<summary>Ver resolución 29.5</summary>

La superficie mide 128×80. Distribuí, por ejemplo, 22 lisas, 12 gastadas y 6 agrietadas. Las seis de mayor contraste no deberían formar una diagonal regular. Intercambiá dos posiciones y compará.

</details>

## Revisión · 30 min

Si ves una cruz al juntar cuatro piezas, revisá las cuatro esquinas a la vez. Si las juntas funcionan pero aparece un patrón, cambiá el interior de las variantes.

**Control** · ¿Hay alguna línea o marca repetida que parezca indicar por error un camino?

**Para tu carpeta de la materia** · Atlas, sala y fondo con movimiento por capas.

## Prácticos de profundización

- [T41 · La costura en el centro](../ejercicios/consignas/tiles/ej1.md) · 25 min · [Resolución](../ejercicios/resultados/tiles/ej1/README.md)

[Video de la materia](../videos/PA10.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 28](clase-28.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [30 →](clase-30.md)
