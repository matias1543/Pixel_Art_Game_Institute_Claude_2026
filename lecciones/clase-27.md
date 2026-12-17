# 27 · Impacto, polvo, fuego y humo

[PA09 · Efectos visuales (VFX)](../contenido/vfx.md) · Intermedio · Práctica · 3 h

## ¿Cuándo debe desaparecer un efecto?

**Pixel Logic** · pp. 125–129, 215–224, 232 · [Tramado](../contenido/capitulos/05.md) · [Animación](../contenido/capitulos/09.md)

Pág. 224   /   Pensá cómo el polvo puede continuar una acción después de que el pie se detiene.

Un efecto necesita un origen y una evolución. Un destello alcanza su mayor contraste cerca del comienzo. El polvo se expande y pierde densidad. El fuego renueva su base mientras las puntas cambian. El humo asciende y se desarma. Cada silueta comunica una fuerza diferente.

![La nube se separa y pierde superficie. El quinto cuadro queda vacío para que el polvo se disipe.](../assets/laminas/27.png)

La nube se separa y pierde superficie. El quinto cuadro queda vacío para que el polvo se disipe.

[Tira PNG](../assets/tiras/27.png) · 5 celdas de 24×24 px · [Animación GIF](../assets/animaciones/27.gif) · 60 / 70 / 90 / 100 / 250 ms

## Demostración y lectura · 45 min

1. Marcá el origen de una pisada en 24×24. En el primer cuadro dibujá una forma compacta y clara.
2. Separá dos grupos que se alejen hacia los lados en los cuadros 2 y 3. Reducí el área visible en 4 y dejá 5 vacío.
3. Sobre una copia del suelo probá el efecto al apoyar el pie. Fijá el origen al piso aun si el personaje sigue avanzando.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 27.1 · Primer intento

Armá un destello de tres cuadros con centro claro, expansión y desaparición. Evitá repetirlo como parpadeo continuo.

<details>
<summary>Ver resolución 27.1</summary>

Dibujá un núcleo claro, un anillo abierto y un último cuadro vacío. Desactivá el bucle al reproducirlo en el juego. Si parece una lámpara, verificá que no quede otro evento reiniciándolo.

</details>

### 27.2 · Variación

Dibujá polvo en cinco cuadros. Compará una nube circular con una arrastrada hacia atrás.

<details>
<summary>Ver resolución 27.2</summary>

Partí del mismo punto de apoyo. En la variante arrastrada desplazá el centro hacia atrás dos columnas por fase. En el quinto cuadro limpiá el dibujo. La dirección debe coincidir con la marcha.

</details>

### 27.3 · Comparación

Hacé una llama en cuatro cuadros. Conservá su base y alterná el ancho de las puntas.

<details>
<summary>Ver resolución 27.3</summary>

Mantené una base de cuatro columnas en los cuatro cuadros. Alterná una punta alta, dos puntas bajas, una corta a la derecha y otra centrada. No cambies la fila del origen.

</details>

### 27.4 · Aplicación

Convertí las puntas en tres masas de humo que suban y se separen hasta extinguirse.

<details>
<summary>Ver resolución 27.4</summary>

Separá las puntas en tres grupos de distinto tamaño. Elevá el primero dos filas y los demás con retraso. Quitá bordes exteriores al final hasta que ninguna mancha siga unida a la base.

</details>

### 27.5 · Entrega

Entregá los cuatro efectos en una hoja rotulada. Mostrá la pisada en contexto y anotá el instante de activación.

<details>
<summary>Ver resolución 27.5</summary>

Rotulá impacto, polvo, fuego y humo. En la caminata el polvo puede nacer en 1 y 5. A 100 ms por cuadro eso corresponde a 0 y 400 ms de cada vuelta.

</details>

## Revisión · 30 min

Si parece que el polvo persigue al personaje, fijá su origen en el mundo. Si el humo parece fuego, quitá el núcleo luminoso y suavizá el contraste.

**Control** · ¿Se distinguen los cuatro fenómenos en silueta y queda libre la acción principal?

**Para tu carpeta de la materia** · Efectos sobre dos fondos con eventos marcados.

## Prácticos de profundización

- [T37 · La pisada deja rastro](../ejercicios/consignas/vfx/ej1.md) · 25 min · [Resolución](../ejercicios/resultados/vfx/ej1/README.md)
- [T38 · Vapor de la cafetera](../ejercicios/consignas/vfx/ej2.md) · 30 min · [Resolución](../ejercicios/resultados/vfx/ej2/README.md)

[Video de la materia](../videos/PA09.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 26](clase-26.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [28 →](clase-28.md)
