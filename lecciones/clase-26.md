# 26 · Acción, reacción y salida

[PA08 · Animación](../contenido/animacion.md) · Intermedio · TP · 3 h

## ¿En qué cuadro debería responder el juego?

**Pixel Logic** · pp. 215–226, 232–234 · [Animación](../contenido/capitulos/09.md)

Pág. 222   /   Buscá la pose intermedia más deformada. ¿Se entiende mejor en pausa o en movimiento?

Una acción breve combina aviso, instante activo y recuperación. Al estampar una carta, el cuadro de contacto es la referencia para el sonido y el cambio de estado. Una deformación de paso o smear conecta dos poses muy separadas. Debe durar poco para que la acción se lea.

![Secuencia de sellado. La base toca la carta en el tercer cuadro, a los 180 ms desde el inicio.](../assets/laminas/26.png)

Secuencia de sellado. La base toca la carta en el tercer cuadro, a los 180 ms desde el inicio.

[Tira PNG](../assets/tiras/26.png) · 4 celdas de 24×24 px · [Animación GIF](../assets/animaciones/26.gif) · 120 / 60 / 70 / 150 ms

## Demostración y lectura · 45 min

1. Dibujá al cadete levantando un sello, bajándolo y apoyándolo sobre una carta. Asegurate de que el punto de contacto no cambie entre versiones.
2. Usá 120 ms de preparación, 60 de transición, 70 de contacto y 150 de recuperación como ensayo. Reservá un cuadro para estirar el movimiento si hace falta.
3. Dibujá aparte un retroceso por daño y una desactivación. La última puede terminar quieta fuera del ciclo.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 26.1 · Primer intento

Construí tres siluetas para preparar, ejecutar y cerrar el gesto de estampar.

<details>
<summary>Ver resolución 26.1</summary>

Preparación con el sello separado de la carta, contacto con el brazo extendido y cierre con la mano levantándose. Dejá libre la unión entre cara y herramienta para que se lea incluso en negro.

</details>

### 26.2 · Variación

Intercalá un cuadro alargado y probalo durante 50 y 150 ms. Elegí cuál conserva el sentido del movimiento.

<details>
<summary>Ver resolución 26.2</summary>

A 50 ms el dibujo alargado funciona como transición. A 150 puede parecer un cambio permanente de anatomía. Elegí el primero si solo querés unir dos posiciones que quedan muy lejos.

</details>

### 26.3 · Comparación

Dibujá una reacción de daño en tres cuadros que pueda volver al idle sin mover el pivote.

<details>
<summary>Ver resolución 26.3</summary>

Replegá hombros, bajá el centro y volvé a la postura base. Conservá el pivote entre los pies. Si la cabeza aparece desplazada al cerrar, copiá la guía del cuadro de reposo.

</details>

### 26.4 · Aplicación

Diseñá una salida de cinco cuadros donde un enemigo de papel se pliegue y caiga. Dejá un último estado reconocible.

<details>
<summary>Ver resolución 26.4</summary>

Pasá de hoja entera a diagonal doblada, triángulo, caída de canto y paquete plano. Terminá con una doblez visible sobre el piso. Evitá repetir automáticamente el estado final al inicial.

</details>

### 26.5 · Entrega

Entregá la acción principal, daño y derrota en secuencias independientes. Señalá el cuadro activo en la hoja de tiempos.

<details>
<summary>Ver resolución 26.5</summary>

Con la secuencia de 120, 60, 70 y 150 ms la acción ocupa 400 ms. El contacto está en el cuadro 3 entre 180 y 250 ms. Daño y derrota llevan sus propias etiquetas.

</details>

## Revisión · 30 min

Si el golpe parece tardío, compará el cuadro donde se toca el papel con el instante del efecto. Quitá un intermedio antes de acelerar todo.

**Control** · ¿La reacción y la derrota tienen finales visualmente distintos? ¿Se identifica el contacto sin audio?

**Para tu carpeta de la materia** · Ciclos y acción con duraciones y prueba de desplazamiento.

## Prácticos de profundización

- [T35 · El sello pesado](../ejercicios/consignas/animacion/ej5.md) · 35 min · [Resolución](../ejercicios/resultados/animacion/ej5/README.md)

[Video de la materia](../videos/PA08.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 25](clase-25.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [27 →](clase-27.md)
