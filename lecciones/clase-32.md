# 32 · Profundidad por capas

[PA10 · Tilesets y entornos](../contenido/tilesets-entornos.md) · Intermedio · TP · 3 h

## ¿Qué capa debe moverse menos al seguir al personaje?

**Pixel Logic** · pp. 83–85, 109–113, 235–236 · [Color](../contenido/capitulos/03.md) · [Legibilidad](../contenido/capitulos/04.md) · [Animación](../contenido/capitulos/09.md)

Pág. 235   /   Identificá los planos que se desplazan a distinta velocidad y ordenalos por distancia.

En el paralaje, una capa lejana se desplaza menos en pantalla que una cercana cuando la cámara avanza. El contraste y el nivel de detalle también aportan profundidad. Si los elementos lejanos repiten los bordes del piso jugable, pueden distraer aunque el desplazamiento sea correcto.

![Inicio, mitad y fin del paneo. La luna avanza 2 px, la ciudad 6, los postes 12 y el piso 16.](../assets/laminas/32.png)

Inicio, mitad y fin del paneo. La luna avanza 2 px, la ciudad 6, los postes 12 y el piso 16.

[Tira PNG](../assets/tiras/32.png) · 9 celdas de 96×54 px · [Animación GIF](../assets/animaciones/32.gif) · 180 / 110 / 110 / 110 / 110 / 110 / 110 / 110 / 550 ms

## Demostración y lectura · 45 min

1. Dibujá en 160×90 cielo, silueta de edificios y postes en capas separadas. Reservá una cuarta para el suelo y el cadete.
2. Simulá un avance de cámara de 16 px moviendo las capas hacia la izquierda 2, 6 y 12 px. El suelo se desplaza 16 px hacia la izquierda. Prepará margen adicional para el recorte.
3. Exportá inicio y final. Revisá las zonas detrás del personaje y rebajá ventanas que compitan con sus ojos.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 32.1 · Primer intento

Armá tres siluetas de horizonte con detalle creciente a medida que se acercan.

<details>
<summary>Ver resolución 32.1</summary>

En el plano lejano probá masas continuas de azoteas sin ventanas. En el intermedio añadí dos alturas de ventanas. En el cercano recortá postes y carteles. Verificá que las siluetas distantes no roben atención.

</details>

### 32.2 · Variación

Probá invertir la velocidad del cielo y los postes. Describí qué sensación de distancia se pierde.

<details>
<summary>Ver resolución 32.2</summary>

Si el cielo recorre 12 px y los postes 2 cuando la cámara avanza 16, el fondo parece deslizarse sobre la escena. Restaurá el orden de menor desplazamiento aparente a mayor.

</details>

### 32.3 · Comparación

Convertí un fondo en mosaico horizontal y desplazalo un ancho completo. Buscá saltos al cerrar.

<details>
<summary>Ver resolución 32.3</summary>

Encadená tres copias y recortá la ventana central mientras se mueve un ancho. El último encuadre debe coincidir con el primero. Para un bucle sin pausa, omití esa copia final idéntica.

</details>

### 32.4 · Aplicación

Bajá el contraste de los edificios sin cambiar al cadete. Probá cinco posiciones de la cámara.

<details>
<summary>Ver resolución 32.4</summary>

Probá posiciones 0, 4, 8, 12 y 16. Acercá el valor de las ventanas al de las paredes. Si solo falla la cuarta, observá si una arista vertical toca la cara en ese punto.

</details>

### 32.5 · Entrega

Entregá un fondo de tres capas para una ventana de 320×180 y una secuencia corta que muestre el desplazamiento.

<details>
<summary>Ver resolución 32.5</summary>

Para 16 px de recorrido usá planos que avancen 2, 6 y 12. Si empezás en el borde izquierdo y evitás repetición, prepará anchos mínimos de 322, 326 y 332 con altura 180.

</details>

## Revisión · 30 min

Si una capa salta, comprobá el ancho repetible y el redondeo de su posición. Si la calle resulta confusa aun quieta, revisá primero el contraste.

**Control** · ¿Podés encontrar al cadete en las cinco posiciones y ordenar las capas por distancia?

**Para tu carpeta de la materia** · Atlas, sala y fondo con movimiento por capas.

## Prácticos de profundización

- [T44 · Una ciudad en tres planos](../ejercicios/consignas/tiles/ej4.md) · 35 min · [Resolución](../ejercicios/resultados/tiles/ej4/README.md)
- [T45 · Luces que compiten](../ejercicios/consignas/tiles/ej5.md) · 25 min · [Resolución](../ejercicios/resultados/tiles/ej5/README.md)

[Video de la materia](../videos/PA10.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 31](clase-31.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [33 →](clase-33.md)
