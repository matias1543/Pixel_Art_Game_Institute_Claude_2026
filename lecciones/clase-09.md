# 09 · Capas y cuadros de una señal

[PA03 · Herramientas](../contenido/herramientas.md) · Principiante · TP · 3 h

## ¿Qué conviene separar para que una lámpara parpadee?

**Pixel Logic** · pp. 17–18, 216–217, 228–229 · [Herramientas y límites](../contenido/capitulos/00.md) · [Animación](../contenido/capitulos/09.md)

Pág. 216   /   Buscá la relación entre la posición de un cuadro y el tiempo que permanece visible.

Las capas separan partes de la imagen y los cuadros representan momentos. La celda de la línea de tiempo que cruza ambos contiene el dibujo de esa parte en ese instante. Una etiqueta identifica una secuencia. Un PNG común conserva una imagen plana y una tira conserva varios dibujos. Las duraciones se registran aparte.

![300 ms apagada, 100 ms al encender y 200 ms con halo. El soporte queda registrado en la misma fila.](../assets/laminas/09.png)

300 ms apagada, 100 ms al encender y 200 ms con halo. El soporte queda registrado en la misma fila.

[Tira PNG](../assets/tiras/09.png) · 3 celdas de 16×16 px · [Animación GIF](../assets/animaciones/09.gif) · 300 / 100 / 200 ms

## Demostración y lectura · 45 min

1. Creá una señal de 16×16. Dibujá el soporte en una capa y el foco en otra. Duplicá el cuadro completo dos veces.
2. En el segundo cuadro cambiá el foco y en el tercero encendé un halo. Etiquetá los tres como señal y asigná 300, 100 y 200 ms.
3. Exportá los cuadros de izquierda a derecha sin recorte ni separación. Reabrí la tira y verificá que el pie del soporte esté a la misma altura.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 09.1 · Primer intento

Separá una lámpara estática en soporte, vidrio y luz. Ocultá cada capa para identificar dependencias.

<details>
<summary>Ver resolución 09.1</summary>

Ordená soporte, vidrio y luz de abajo arriba. Ocultar la luz deja una lámpara apagada. Ocultar el soporte conserva el vidrio en posición. Si desaparece todo, separá las partes fusionadas.

</details>

### 09.2 · Variación

Prepará tres cuadros de 16×16 con la luz apagada, tenue y encendida. Marcá en qué cuadro empieza a comunicar actividad.

<details>
<summary>Ver resolución 09.2</summary>

Con soporte fijo, el primer cambio de valor ocurre en el cuadro 2. El halo del 3 refuerza la señal. Si la actividad recién se percibe al final, aclarar el segundo reduce la demora.

</details>

### 09.3 · Comparación

Duplicá el segundo cuadro y desplazá el poste un píxel por error. Corregilo con una guía fija y eliminá el duplicado.

<details>
<summary>Ver resolución 09.3</summary>

Trazá una guía por el pie del poste del cuadro 1. En la copia movida, devolvé la capa un píxel en sentido contrario. Eliminá el duplicado y verificá que queden tres cuadros.

</details>

### 09.4 · Aplicación

Reproducí dos secuencias con igual dibujo y distinta duración. Medí el período de cada una.

<details>
<summary>Ver resolución 09.4</summary>

Una prueba de 300, 100 y 200 ms dura 600 ms. Con 150, 50 y 100 ms dura 300. El segundo bucle se repite dos veces en el tiempo del primero.

</details>

### 09.5 · Entrega

Entregá el editable, una tira horizontal y una lista de tiempos. Si disponés de la CLI, repetí la exportación según la ficha técnica del curso.

<details>
<summary>Ver resolución 09.5</summary>

El editable conserva capas, tiempos y etiqueta. La tira mide 48×16 y el archivo de tiempos enumera los tres valores. Reimportá en celdas de 16 y compará dos períodos completos.

</details>

## Revisión · 30 min

Tres cuadros de 16×16 sin márgenes forman 48×16. Las duraciones del ejemplo suman 600 ms. Si todo el poste tiembla, revisá el anclaje antes del ritmo.

**Control** · ¿Al reconstruir la tira con tus tiempos vuelve a verse la misma señal?

**Para tu carpeta de la materia** · Señal con capas, clip y tira de intercambio.

## Prácticos de profundización

- [T11 · Semáforo con pausa](../ejercicios/consignas/herramientas/ej3.md) · 25 min · [Resolución](../ejercicios/resultados/herramientas/ej3/README.md)

[Herramientas y exportación](../plantillas/README.md) · [Video de la materia](../videos/PA03.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 08](clase-08.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [10 →](clase-10.md)
