# 21 · Peso y rebote

[PA08 · Animación](../contenido/animacion.md) · Intermedio · Práctica · 3 h

## ¿Por qué una pelota sube despacio cerca del punto más alto?

**Pixel Logic** · pp. 214–221, 232–233 · [Animación](../contenido/capitulos/09.md)

Pág. 218   /   Compará la altura y el ancho de una forma durante la compresión.

El timing es cuánto dura cada pose. El espaciado mide la distancia entre poses. A intervalos de tiempo iguales, una pelota que cae por gravedad recorre más espacio al acercarse al suelo. Aplastarla en el contacto puede enfatizar elasticidad si el ancho compensa la pérdida de altura.

![Vista parcial de nueve cuadros. Observá el espacio entre posiciones y la pelota ancha en contacto con el suelo.](../assets/laminas/21.png)

Vista parcial de nueve cuadros. Observá el espacio entre posiciones y la pelota ancha en contacto con el suelo.

[Tira PNG](../assets/tiras/21.png) · 9 celdas de 24×24 px · [Animación GIF](../assets/animaciones/21.gif) · 90 / 90 / 90 / 90 / 90 / 90 / 90 / 90 / 90 ms

## Demostración y lectura · 45 min

1. En 24×24 fijá el piso en la fila 22 contando desde cero. Dibujá una pelota de 8×8 y marcá alturas del centro en 5, 6, 9, 14 y 18.
2. En contacto probá una elipse de 11×6 apoyada en el suelo. Cerca de la salida alargala a 7×9. Conservá aproximadamente su área.
3. Reproducí la bajada y la subida a 90 ms por cuadro sin duplicar el ápice en la unión. Mirá tres vueltas.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 21.1 · Primer intento

Grabá un rebote propio o usá la tira del laboratorio. Marcá el ápice, el contacto y el inicio de la recuperación.

<details>
<summary>Ver resolución 21.1</summary>

En la tira de nueve, el centro está más alto en el 1. El borde toca el piso al final del 5, se comprime en el 6 y comienza a despegar en el 7. Marcá también el cuadro anterior al contacto.

</details>

### 21.2 · Variación

Construí una bajada con distancias iguales y otra con distancias crecientes. Fijá las mismas duraciones.

<details>
<summary>Ver resolución 21.2</summary>

Compará alturas de pantalla 4, 8, 12, 16 con 4, 6, 10, 16. En ambas la pelota recorre doce filas. La segunda aumenta sus desplazamientos de dos a cuatro y seis.

</details>

### 21.3 · Comparación

Probá una pelota rígida y una elástica sin cambiar el recorrido del centro salvo en el contacto.

<details>
<summary>Ver resolución 21.3</summary>

Mantené 8×8 en la rígida. Para la elástica probá 11×6 al apoyarse y 7×9 al salir. Los rectángulos envolventes ocupan 64, 66 y 63 celdas. Revisá el volumen visual del contorno redondo.

</details>

### 21.4 · Aplicación

Agregá una sombra que se comprime cuando la pelota sube. Separala de la pelota.

<details>
<summary>Ver resolución 21.4</summary>

Conservá el centro de la sombra sobre el piso. Pasá de una elipse de 9×3 en contacto a otra de 5×1 en el ápice. Si parece viajar con la pelota, fijá su fila.

</details>

### 21.5 · Entrega

Entregá dos rebotes de entre 6 y 10 cuadros con pesos distintos. Incluí las duraciones y una explicación de la diferencia.

<details>
<summary>Ver resolución 21.5</summary>

Probá ocho poses con 80 ms cada una. En B sostené dos cuadros de apoyo 130 ms cada uno y achicá el segundo rebote. A dura 640 ms y B 740. Compará la sensación de peso.

</details>

## Revisión · 30 min

Si parece que la pelota cuelga, quitá una pausa duplicada arriba. Si atraviesa el piso, apoyá primero la base de la forma aplastada.

**Control** · ¿Podés explicar qué cambiaste en el espaciado y qué cambiaste en el tiempo?

**Para tu carpeta de la materia** · Ciclos y acción con duraciones y prueba de desplazamiento.

## Prácticos de profundización

- [T31 · Dos pelotas, el mismo piso](../ejercicios/consignas/animacion/ej1.md) · 30 min · [Resolución](../ejercicios/resultados/animacion/ej1/README.md)

[Video de la materia](../videos/PA08.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 20](clase-20.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [22 →](clase-22.md)
