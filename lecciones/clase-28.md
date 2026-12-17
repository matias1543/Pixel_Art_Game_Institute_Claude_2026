# 28 · Magia y partículas

[PA09 · Efectos visuales (VFX)](../contenido/vfx.md) · Intermedio · TP · 3 h

## ¿Cómo se lee una secuencia de carga y liberación?

**Pixel Logic** · pp. 118–125, 199–203, 220–226 · [Tramado](../contenido/capitulos/05.md) · [Subpíxel](../contenido/capitulos/08.md) · [Animación](../contenido/capitulos/09.md)

Pág. 220   /   Invertí la idea de acelerar y frenar para comparar la carga con la liberación.

Un efecto de energía puede anticipar, concentrar, expandir y disiparse. Las formas dibujadas controlan el instante reconocible. Las partículas son piezas reutilizables que pueden variar en cantidad y trayectoria. Un shader puede modificar el aspecto de la imagen conservando la animación base.

![Concentración, destello y expansión. Fijate que el centro no se corre aunque se rompa el aro.](../assets/laminas/28.png)

Concentración, destello y expansión. Fijate que el centro no se corre aunque se rompa el aro.

[Tira PNG](../assets/tiras/28.png) · 6 celdas de 32×32 px · [Animación GIF](../assets/animaciones/28.gif) · 140 / 100 / 60 / 90 / 100 / 180 ms

## Demostración y lectura · 45 min

1. Dibujá un sello mágico en 32×32. En dos cuadros acercá cuatro puntos al centro. En el tercero agrupá la luz.
2. Expandí un aro desde el centro, rompelo en cuatro arcos y dejá restos cada vez más chicos. Conservá el centro de emisión.
3. Probá esa secuencia sola y con seis motas independientes. Si usás motor, compará también un cambio breve de tinte del objeto.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 28.1 · Primer intento

Animá una carga de tres cuadros cuya silueta se contraiga antes del estallido.

<details>
<summary>Ver resolución 28.1</summary>

Distribuí cuatro puntos a 11, 5 y 2 píxeles del centro en tres instantes. El área aparente se achica mientras sube la luminosidad. Si parece apagarse, juntá los puntos en una masa central.

</details>

### 28.2 · Variación

Construí una descarga de seis cuadros que cambie de masa central a fragmentos separados.

<details>
<summary>Ver resolución 28.2</summary>

Empezá con núcleo, seguí con disco, abrí un aro, cortalo en arcos, reducí cada arco a un fragmento y terminá vacío. El centro se libera desde la tercera posición.

</details>

### 28.3 · Comparación

Dibujá una tira de cuatro motas y reutilizala en dos direcciones con retrasos diferentes.

<details>
<summary>Ver resolución 28.3</summary>

Probá cuatro dibujos de una mota que se extingue. Emití una copia hacia arriba a tiempo cero y otra en diagonal dos cuadros después. Cambiá también el extremo del trayecto para evitar simetría rígida.

</details>

### 28.4 · Aplicación

Simulá en capas un cambio de tinte y una expansión de partículas. Separá qué dibujo precisa control cuadro a cuadro.

<details>
<summary>Ver resolución 28.4</summary>

Controlá directamente el instante de aparición y desaparición del anillo. El tinte puede resolverse sobre el objeto sin cambiar su silueta. Las motas toleran variación de dirección y retraso.

</details>

### 28.5 · Entrega

Entregá una recolección mágica sobre dos fondos. Registrá cuándo aparece la recompensa y cuánto tarda en despejarse la pantalla.

<details>
<summary>Ver resolución 28.5</summary>

Con tiempos de 140, 100, 60, 90, 100 y 180 ms, el destello empieza a 240 ms. Mostrá la recompensa al abrirse el aro a 300 ms. Retirá los restos a 670 ms.

</details>

## Revisión · 30 min

Si el aro tapa al cadete, vaciá antes el centro. Si parece una simple ampliación, rompé la simetría de los extremos y variá el momento en que desaparecen.

**Control** · ¿Se perciben carga, evento y cierre aun al retirar las partículas secundarias?

**Para tu carpeta de la materia** · Efectos sobre dos fondos con eventos marcados.

## Prácticos de profundización

- [T39 · La carta estalla en papel](../ejercicios/consignas/vfx/ej3.md) · 35 min · [Resolución](../ejercicios/resultados/vfx/ej3/README.md)
- [T40 · Una recompensa silenciosa](../ejercicios/consignas/vfx/ej4.md) · 25 min · [Resolución](../ejercicios/resultados/vfx/ej4/README.md)

[Video de la materia](../videos/PA09.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 27](clase-27.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [29 →](clase-29.md)
