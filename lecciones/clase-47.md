# 47 · Del dibujo al recorrido

[PA17 · Proyecto integrador](../contenido/trabajo-integrador.md) · Avanzado  /  Proyecto final · Práctica · 3 h

## ¿Qué falla cuando el cadete se mueve por la sala por primera vez?

**Pixel Logic** · pp. 139–145, 218–226, 232–234 · [Perspectivas del juego](../contenido/capitulos/06.md) · [Animación](../contenido/capitulos/09.md)

Pág. 218   /   Revisá qué cambia en la silueta al aterrizar. Contrastalo con el punto de apoyo del motor.

El primer recorrido revela errores invisibles en una lámina. Un pivote mal alineado hace temblar al cadete aunque las poses sean buenas. Una baldosa muy clara puede parecer transitable. Construí una vuelta corta desde la entrada hasta el ascensor y repetila después de cada cambio.

![La línea amarilla marca la cara superior del suelo. Las guías rojas ayudan a revisar el apoyo del personaje y el enemigo.](../assets/laminas/47.png)

La línea amarilla marca la cara superior del suelo. Las guías rojas ayudan a revisar el apoyo del personaje y el enemigo.

[Tira PNG](../assets/tiras/47.png) · 2 celdas de 96×54 px

## Demostración y lectura · 45 min

1. En el motor elegido montá un suelo de prueba y un control mínimo de movimiento. Alineá el pivote a los pies. Probá una ida y una vuelta con las poses clave.
2. Agregá reposo, locomoción, salto, acción, daño y derrota. Anotá qué evento inicia y termina cada clip. Fijá el cuadro de contacto de la acción.
3. Reemplazá los bloques por tiles con reglas de vecinos. Dibujá tres variaciones internas. Grabá el mismo recorrido con las formas de colisión visibles y ocultas.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 47.1 · Primer intento

Probá el paso de quieto a caminar y de caminar a saltar a cada lado. Marcá el primer cuadro de cada transición.

<details>
<summary>Ver resolución 47.1</summary>

Grabá reposo, primer apoyo e impulso en ambos sentidos. La primera pose de marcha puede entrar con pie adelantado. En el salto ubicá el cambio de estado en el impulso y conservá el ancla horizontal.

</details>

### 47.2 · Variación

Forzá una caída desde una plataforma sin pasar por la subida. Revisá la pose de entrada y la recepción.

<details>
<summary>Ver resolución 47.2</summary>

Cuando deja de haber suelo sin impulso, entrá directamente en caída. Al volver a tocarlo reproducí la flexión y después reposo. Verlo subir antes de caer revela una transición mal elegida.

</details>

### 47.3 · Comparación

Construí una sala de prueba con un borde, una esquina interna, una punta y una isla. Modificá los vecinos.

<details>
<summary>Ver resolución 47.3</summary>

La isla aislada da 0. Una punta con solo vecino derecho da 2. Un centro conectado en cuatro lados da 15. Si quitás una diagonal, el índice por lados no cambia. Señalá esa limitación en tu mapa.

</details>

### 47.4 · Aplicación

Compará la suela y el borde de apoyo en cinco capturas. Corregí una diferencia de pivote o colisión y documentala.

<details>
<summary>Ver resolución 47.4</summary>

Con la última fila opaca en 21, el contacto inferior está en la coordenada 22. Si la escena usa pivote en 24, quedan dos píxeles de distancia. Alineá el origen y repetí las capturas sin modificar la colisión.

</details>

### 47.5 · Entrega

Entregá una escena recorrible con el protagonista completo, tileset, reglas, variaciones y una grabación que muestre la transición más difícil.

<details>
<summary>Ver resolución 47.5</summary>

Grabá ida, giro, caída y recuperación en una misma toma. Adjuntá estados de acción, daño y derrota por separado si no aparecen. Demostrá que un cambio de vecino actualiza el borde sin retocar la pieza.

</details>

## Revisión · 30 min

Si todo el cuerpo tiembla al cambiar de estado, superponé los cuadros por su pivote. Si solo patina el pie, revisá velocidad de marcha y desplazamiento de la suela.

**Control** · ¿Podés cambiar un tramo de piso y volver a recorrerlo sin corregir bordes a mano?

**Para tu carpeta de la materia** · Nivel jugable, video de 60 a 120 segundos y defensa.

[Portfolio y empleo](../portfolio/README.md) · [Once controles del proyecto](../contenido/trabajo-integrador.md) · [Video de la materia](../videos/PA17.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 46](clase-46.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [48 →](clase-48.md)
