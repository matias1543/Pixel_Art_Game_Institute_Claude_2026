# 35 · Interfaz y paneles de nueve zonas

[PA12 · Interfaz y tipografía pixel](../contenido/ui-tipografia.md) · Intermedio · Práctica · 3 h

## ¿Qué partes de un panel pueden crecer sin deformarse?

**Pixel Logic** · pp. 53–54, 79–81, 95–96, 106–112 · [Antialiasing manual](../contenido/capitulos/02.md) · [Color](../contenido/capitulos/03.md) · [Legibilidad](../contenido/capitulos/04.md)

Pág. 96   /   Identificá una marca pequeña que siga siendo reconocible al cambiar el panel.

Un panel de nueve zonas conserva cuatro esquinas, extiende los bordes en una dirección y permite cambiar el centro en dos. En una interfaz pequeña, los márgenes son espacio de lectura. Un indicador funcional debe seguir comunicando su estado sobre partes distintas del juego.

![Guías sobre el panel original, ampliación horizontal y contador de correo. Las esquinas conservan su tamaño.](../assets/laminas/35.png)

Guías sobre el panel original, ampliación horizontal y contador de correo. Las esquinas conservan su tamaño.

[Tira PNG](../assets/tiras/35.png) · 3 celdas de 64×24 px

## Demostración y lectura · 45 min

1. En 24×24 trazá guías a 4 px de cada borde. Reservá las cuatro esquinas de 4×4 para remates fijos.
2. Dibujá el centro plano y un borde que pueda repetirse. Reconstruí un panel de 64×24 manteniendo las esquinas.
3. Colocá una carta y un contador dentro. Comprobá si las zonas claras de la escena interfieren con el número.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 35.1 · Primer intento

Separá las nueve zonas en una copia y rotulá qué ejes admite cada una.

<details>
<summary>Ver resolución 35.1</summary>

Las cuatro esquinas no se estiran. Arriba y abajo crecen en horizontal. Los dos laterales crecen en vertical. El centro admite ambos ejes. Dibujá una señal en cada esquina y medí que permanezca intacta.

</details>

### 35.2 · Variación

Construí paneles de 48×24 y 80×32 con el mismo borde y espacio interior de 3 px.

<details>
<summary>Ver resolución 35.2</summary>

Con cortes de cuatro por lado, los centros miden 40×16 y 72×24. Al dejar tres píxeles libres dentro de cada lado del centro quedan 34×10 y 66×18 para texto e íconos.

</details>

### 35.3 · Comparación

Hacé tres estados de energía, lleno, medio y vacío, usando forma además de color.

<details>
<summary>Ver resolución 35.3</summary>

Conservá cuatro divisiones de energía. Llená cuatro, dos o ninguna y mantené visible el marco vacío. La pérdida de segmentos sigue comunicando el estado aunque oculte el color.

</details>

### 35.4 · Aplicación

Dibujá cuatro íconos de 12×12 con un peso de línea similar. Probá cuál se confunde al reducir.

<details>
<summary>Ver resolución 35.4</summary>

Usá bordes de una celda en sobre, moneda, botón y reloj. El círculo del reloj puede confundirse con la moneda. Recuperá una aguja prominente y recortá una esquina de la moneda.

</details>

### 35.5 · Entrega

Entregá un HUD con energía, correo y aviso de interacción en dos fondos de 320×180. Cuidá que la interfaz no cubra al cadete.

<details>
<summary>Ver resolución 35.5</summary>

Agrupá energía y correo en una banda superior. Mostrá el aviso cerca del objeto, con una posición alternativa si invade la cabeza. Probá ambos fondos con el personaje en las cuatro esquinas.

</details>

## Revisión · 30 min

Si el remate se ensancha, la línea de corte cayó dentro de la esquina. Si el número se pierde, reservá una zona uniforme detrás.

**Control** · ¿El marco conserva las esquinas exactas y cada estado sigue siendo legible sobre ambos fondos?

**Para tu carpeta de la materia** · Interfaz con signos, estados y contraste.

## Prácticos de profundización

- [T50 · Tres avisos en una sola barra](../ejercicios/consignas/ui/ej1.md) · 25 min · [Resolución](../ejercicios/resultados/ui/ej1/README.md)
- [T51 · Las esquinas del diálogo](../ejercicios/consignas/ui/ej2.md) · 25 min · [Resolución](../ejercicios/resultados/ui/ej2/README.md)

[Video de la materia](../videos/PA12.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 34](clase-34.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [36 →](clase-36.md)
