# 39 · Una cámara que acompaña

[PA13 · Integración en motores](../contenido/motores.md) · Avanzado · TP · 3 h

## ¿Qué pasa cuando tenés que avanzar medio píxel por cuadro?

**Pixel Logic** · pp. 190–198, 208–211, 235–236 · [Subpíxel](../contenido/capitulos/08.md) · [Animación](../contenido/capitulos/09.md)

Pág. 190   /   Compará el desplazamiento aparente por color con el desplazamiento real de una celda.

La simulación puede acumular fracciones. La pantalla final muestra una grilla. Si redondeás cada incremento de 0,4 a cero, el objeto queda quieto. Conservá la posición exacta y probá ajustar una sola vez la posición visible respecto de la cámara. Los cambios de brillo también pueden simular vibración.

![La línea tiene una muesca fija. A 0,4 px por cuadro, compará los pares 1 y 2, 3 y 4, 5 y 6. ¿Dónde se mueve el bloque?](../assets/laminas/39.png)

La línea tiene una muesca fija. A 0,4 px por cuadro, compará los pares 1 y 2, 3 y 4, 5 y 6. ¿Dónde se mueve el bloque?

[Tira PNG](../assets/tiras/39.png) · 6 celdas de 14×12 px

## Demostración y lectura · 45 min

1. Hacé una toma de control sobre piso cuadriculado. Para los cuadros 0 a 5 calculá posición = 0,4 × cuadro. Redondeá el total a la celda más cercana.
2. Corré la escena con cámara fija y después con seguimiento. En cada toma marcá la distancia entre el pie y una junta del piso.
3. Activá un efecto de destello que reemplace el color y conserve el alfa. Compará el borde con el material original sobre dos fondos.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 39.1 · Primer intento

Escribí las seis posiciones esperadas y contrastalas con seis capturas consecutivas del mismo movimiento.

<details>
<summary>Ver resolución 39.1</summary>

Para tiempos 0 a 5, las coordenadas exactas son 0, 0,4, 0,8, 1,2, 1,6 y 2. Al redondear cada total se ven 0, 0, 1, 1, 2 y 2. Redondear cada incremento inmoviliza al personaje.

</details>

### 39.2 · Variación

Repetí el recorrido con la cámara quieta y el fondo animado. Anotá qué elemento parece vibrar.

<details>
<summary>Ver resolución 39.2</summary>

Si la figura permanece fija respecto de la grilla y solo el poste oscila, investigá el plano del fondo. Congelá también ese plano. Un salto que persiste puede venir del pivote de la pose.

</details>

### 39.3 · Comparación

En el motor que elegiste, alterná el ajuste a píxel del render y el de la cámara por separado. Guardá la combinación más estable.

<details>
<summary>Ver resolución 39.3</summary>

Probá cuatro combinaciones, ambas opciones apagadas, solo render, solo cámara y ambas activas. Conservá la más estable midiendo la distancia pie–junta. Un único redondeo final evita correcciones sucesivas.

</details>

### 39.4 · Aplicación

Diseñá una versión del destello de daño que también cambie la pose. Compará su lectura sin color.

<details>
<summary>Ver resolución 39.4</summary>

Usá un cuadro de contracción de hombros, uno de retroceso y uno de retorno con los pies fijos. Retirá el destello y mirá la secuencia en gris. Si queda clara la reacción, el color es refuerzo.

</details>

### 39.5 · Entrega

Presentá dos videos breves del mismo recorrido con y sin la corrección, más una explicación del origen del problema.

<details>
<summary>Ver resolución 39.5</summary>

Grabá dos tomas con idéntico recorrido y velocidad. Rotulá el primer cuadro en que divergen. Si estabas redondeando por separado cámara y sprite, mostrá la diferencia entre sus posiciones antes y después.

</details>

## Revisión · 30 min

Los valores visibles son 0, 0, 1, 1, 2, 2. Si la cámara compensa al personaje dos veces, desactivá uno de los ajustes y repetí la toma.

**Control** · ¿Se conserva la distancia con el piso durante el apoyo, incluso al invertir la dirección?

**Para tu carpeta de la materia** · Escena en motor con escala declarada y movimiento estable.

## Prácticos de profundización

- [T55 · La cámara y el cambio de tinta](../ejercicios/consignas/motores/ej3.md) · 30 min · [Resolución](../ejercicios/resultados/motores/ej3/README.md)

[Probar el recorrido en Godot](../godot/README.md) · [Herramientas y exportación](../plantillas/README.md) · [Video de la materia](../videos/PA13.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 38](clase-38.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [40 →](clase-40.md)
