# 36 · Letras, diálogos y mundo

[PA12 · Interfaz y tipografía pixel](../contenido/ui-tipografia.md) · Intermedio · Cierre · 3 h

## ¿Cuánto aire necesita una letra para distinguirse de la siguiente?

**Pixel Logic** · pp. 25–29, 53–57, 91–96, 106–113 · [Arte lineal](../contenido/capitulos/01.md) · [Antialiasing manual](../contenido/capitulos/02.md) · [Legibilidad](../contenido/capitulos/04.md)

Pág. 54   /   Mirá cómo un tono adicional modifica el grosor aparente. Probalo en un trazo de letra.

La altura común, la línea de base y el espacio entre signos hacen legible una tipografía pequeña. Una letra ancha puede pedir más sitio que una estrecha. Agregá espacio vertical para tildes, diéresis y la virgulilla de la Ñ. Probá las palabras reales de tu juego.

![La tilde ocupa dos filas y el cuerpo siete. Una fila vacía los separa. Revisá el cero cruzado y el pie del uno.](../assets/laminas/36.png)

La tilde ocupa dos filas y el cuerpo siete. Una fila vacía los separa. Revisá el cero cruzado y el pie del uno.

[Tira PNG](../assets/tiras/36.png) · 3 celdas de 29×10 px

## Demostración y lectura · 45 min

1. En una matriz de 5×7 dibujá E, N, V, I y O. Reservá dos filas superiores adicionales para acentos.
2. Componé ENVÍO con un píxel de separación inicial y ajustá el espacio alrededor de la I. Compará O y 0, I y 1.
3. Poné el texto en un panel de 80×24. Probá una línea sencilla y otra más larga. Si no entra, cambiá la caja o el corte de línea.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 36.1 · Primer intento

Dibujá un conjunto de signos que permita escribir ENVÍO, AÑO y ¡SÍ! sin recortar acentos.

<details>
<summary>Ver resolución 36.1</summary>

Necesitás E, N, V, Í, O, A, Ñ, ¡, S y !. Reservá dos filas para acentos y una vacía por encima del cuerpo de siete. Revisá la separación entre N y Ñ.

</details>

### 36.2 · Variación

Armá los dígitos de 0 a 9. Compará el ancho de 111 y 888 en un contador con celdas fijas.

<details>
<summary>Ver resolución 36.2</summary>

Con celdas de 5 px y un píxel entre cifras, ambos números ocupan 17 px. Centrá el uno dentro de su propia celda. Cambiá 111 por 888 sin mover el indicador vecino.

</details>

### 36.3 · Comparación

Probá dos interlineados y dos márgenes de un diálogo breve. Elegí la opción que conserve la línea de base.

<details>
<summary>Ver resolución 36.3</summary>

Probá un margen de 2 y otro de 4 con uno o tres píxeles entre líneas. Dos renglones de diez y tres de separación con margen de cuatro necesitan 31 píxeles de alto.

</details>

### 36.4 · Aplicación

Completá un HUD de 320×180 y verificá que las palabras sigan claras con el fondo en movimiento.

<details>
<summary>Ver resolución 36.4</summary>

Usá una placa fija con fondo uniforme para el texto. En una captura frente a una luz y otra sobre sombra, compará el hueco de la O, la tilde y el contraste de los números.

</details>

### 36.5 · Entrega

Entregá Personaje y mundo con idle, caminar, salto, acción y daño, tileset con reglas, captura simulada de 320×180 con HUD y autocrítica.

<details>
<summary>Ver resolución 36.5</summary>

Armá cinco clips independientes con un mismo pivote, una hoja de dieciséis máscaras y una captura del nivel. Conservá la observación previa y la corrección. Revisá por separado las notas de estática y animación.

</details>

## Revisión · 30 min

Si letras contiguas parecen una sola, cambiá el espacio entre ese par antes de ensanchar todo el alfabeto. Si la tilde toca el borde, ampliá el margen superior.

**Control** · ¿El diálogo se lee a tamaño final y el personaje sigue siendo el centro de la acción?

**Para tu carpeta de la materia** · Interfaz con signos, estados y contraste.

## Prácticos de profundización

- [T52 · El letrero que pide una tilde](../ejercicios/consignas/ui/ej3.md) · 30 min · [Resolución](../ejercicios/resultados/ui/ej3/README.md)

[Video de la materia](../videos/PA12.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 35](clase-35.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [37 →](clase-37.md)
