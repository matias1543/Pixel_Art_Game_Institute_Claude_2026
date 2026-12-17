# 41 · De la fuente a la tira

[PA14 · Producción y pipeline](../contenido/pipeline.md) · Avanzado · Práctica · 3 h

## ¿Una segunda exportación produce los mismos cuadros en el mismo orden?

**Pixel Logic** · pp. 17–21, 177–179, 232–234 · [Herramientas y límites](../contenido/capitulos/00.md) · [Limpieza](../contenido/capitulos/07.md) · [Animación](../contenido/capitulos/09.md)

Pág. 232   /   Pensá cuántos dibujos únicos necesita tu ciclo antes de automatizar la exportación.

Automatizar sirve cuando ya podés reconocer una salida correcta. Cada cuadro ocupa una celda de tamaño fijo. Cuatro cuadros de 24×24 en una fila producen 96×24. El PNG describe colores. El JSON puede guardar información como el orden y la duración de cada cuadro.

![Cuatro celdas de 24×24. Buscá los cortes en las columnas 24, 48 y 72, contando desde cero. El ancho total es 96 px.](../assets/laminas/41.png)

Cuatro celdas de 24×24. Buscá los cortes en las columnas 24, 48 y 72, contando desde cero. El ancho total es 96 px.

[Tira PNG](../assets/tiras/41.png) · 4 celdas de 24×24 px

## Demostración y lectura · 45 min

1. Trabajá sobre una copia de cuatro cuadros. Exportala una vez a mano sin recortar. Anotá medidas, orden y tiempos. Este es tu control.
2. En una carpeta de prueba seguí la ficha técnica para exportar por consola. Compará el PNG y el JSON con el control. Si no usás consola, repetí la exportación con el diálogo.
3. Abrí la copia y ejecutá el script de inspección del taller en Aseprite. Leé qué propiedades consulta y contrastá el informe con tu predicción.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 41.1 · Primer intento

Predecí las medidas de una tira de seis cuadros de 32×24 y de una grilla de tres columnas para esa misma secuencia.

<details>
<summary>Ver resolución 41.1</summary>

Seis celdas de 32×24 en fila miden 192×24. La grilla de tres columnas ocupa dos filas de tres, por lo que mide 96×48. Estos resultados suponen cero margen y separación.

</details>

### 41.2 · Variación

Cambiá únicamente la duración del cuadro dos. Buscá la diferencia en los datos exportados.

<details>
<summary>Ver resolución 41.2</summary>

Al pasar el segundo cuadro de 140 a 200 ms la vuelta crece de 760 a 820 ms. Buscá el valor de duración de la segunda entrada. La imagen de la tira debe permanecer idéntica.

</details>

### 41.3 · Comparación

Agregá un quinto cuadro. Repetí la exportación y revisá si tu motor lo reconoce.

<details>
<summary>Ver resolución 41.3</summary>

Con cinco cuadros de 24 el nuevo ancho es 120. Si el motor conserva solo cuatro, actualizá la división de la tira y verificá que la quinta región se haya añadido al clip.

</details>

### 41.4 · Aplicación

Adaptá el control de tamaño en Lua a 16×16 y probalo con dos archivos. Como alternativa, construí la misma tabla a mano.

<details>
<summary>Ver resolución 41.4</summary>

Cambiá ancho y alto previstos a 16. Un archivo de 16×16 debe coincidir y uno de 24×24 mostrar una advertencia. El script no cambia el tamaño del original. Confirmalo al volver al editor.

</details>

### 41.5 · Entrega

Entregá el comando reproducible, el archivo fuente, la tira y una lista de comprobaciones. Para el proyecto de producción usá una exportación automatizada.

<details>
<summary>Ver resolución 41.5</summary>

Ejecutá la línea de exportación del laboratorio en una carpeta nueva. Con cuatro dibujos esperá 96×24, cuatro entradas y 760 ms. Guardá comando, fuente y salidas de esa misma ejecución para poder repetirla.

</details>

## Revisión · 30 min

Los resultados son 192×24 y 96×48. Si una pieza salta, revisá si su marco perdió el margen transparente. Compará el tamaño de cada celda antes de culpar al motor.

**Control** · ¿Qué modificación cambia solo los datos de tiempo y cuál obliga a recalcular el ancho?

**Para tu carpeta de la materia** · Fuentes, guía de arte, comando y control de calidad.

## Prácticos de profundización

- [T57 · La tira y los datos](../ejercicios/consignas/pipeline/ej2.md) · 25 min · [Resolución](../ejercicios/resultados/pipeline/ej2/README.md)
- [T58 · Un informe antes de exportar](../ejercicios/consignas/pipeline/ej3.md) · 25 min · [Resolución](../ejercicios/resultados/pipeline/ej3/README.md)

[Herramientas y exportación](../plantillas/README.md) · [Video de la materia](../videos/PA14.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 40](clase-40.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [42 →](clase-42.md)
