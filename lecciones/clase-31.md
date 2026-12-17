# 31 · Autotiling con cuatro vecinos

[PA10 · Tilesets y entornos](../contenido/tilesets-entornos.md) · Intermedio · TP · 3 h

## ¿Qué parte del borde queda expuesta cuando se agrega una pieza?

**Pixel Logic** · pp. 137–142, 147–151, 158–159 · [Perspectivas del juego](../contenido/capitulos/06.md)

Pág. 141   /   Localizá la grilla que organiza el suelo. Las reglas numéricas se construyen en el taller.

Una regla de vecindad elige la baldosa según los lados que tocan suelo del mismo tipo. Con norte 1, este 2, sur 4 y oeste 8, sumar los lados presentes identifica una de 16 combinaciones. Las diagonales quedan fuera de este modelo. Para esquinas internas más detalladas hacen falta reglas adicionales.

![La máscara central cambia de 15 a 13 cuando se quita el este. En el pasillo horizontal vale 10.](../assets/laminas/31.png)

La máscara central cambia de 15 a 13 cuando se quita el este. En el pasillo horizontal vale 10.

[Tira PNG](../assets/tiras/31.png) · 3 celdas de 24×24 px · [Atlas 4×4](../assets/tiras/31_atlas.png)

## Demostración y lectura · 45 min

1. En papel o en Aseprite armá una cruz de cinco celdas. Su centro tiene los cuatro vecinos y suma 15. El brazo de arriba solo toca el sur y vale 4.
2. Borrá el brazo derecho. El centro pasa a 13. Dibujá el borde expuesto en ese lado y dejá continuas las otras tres caras.
3. Organizá una hoja de 4×4 con los índices 0 a 15 en orden de lectura. Comprobá pasillos, puntas y piezas solas.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 31.1 · Primer intento

Calculá la máscara de una celda que tiene vecino al este y al oeste. Dibujá su borde superior e inferior.

<details>
<summary>Ver resolución 31.1</summary>

Este 2 más oeste 8 da 10. Uní los laterales sin línea de separación. Quedan libres norte y sur. Usá luz arriba y base oscura abajo.

</details>

### 31.2 · Variación

Representá las cuatro piezas que tienen un solo vecino. Verificá que la luz siga viniendo del mismo lado.

<details>
<summary>Ver resolución 31.2</summary>

Los índices de un solo vecino son 1, 2, 4 y 8. Omití el borde del lado conectado. Si rotás la forma, volvé a colocar el brillo del lado de la luz del mundo.

</details>

### 31.3 · Comparación

Completá las 16 combinaciones de 16×16. Usá una sola textura de relleno para aislar el problema de borde.

<details>
<summary>Ver resolución 31.3</summary>

Enumerá de 0 a 15. Cada bit presente elimina el borde correspondiente. El 0 conserva los cuatro y el 15 ninguno. Los casos 5 y 10 forman pasillos vertical y horizontal respectivamente.

</details>

### 31.4 · Aplicación

Probá una L, una T y un anillo de 3×3 con el centro vacío. Señalá dónde querrías información diagonal.

<details>
<summary>Ver resolución 31.4</summary>

En una L con brazos norte y este el codo vale 3. En una T con brazos este, oeste y sur vale 14. La esquina del anillo con los mismos vecinos que la L no distingue si se llenó su diagonal.

</details>

### 31.5 · Entrega

Entregá la hoja de 64×64, una tabla de correspondencias y un mapa de prueba. Reservá las reglas para la integración.

<details>
<summary>Ver resolución 31.5</summary>

Usá cuatro columnas. Para un índice m, columna = resto de dividir m por 4 y fila = parte entera de m/4. Con 13 corresponde (1,3). Probá la cruz de centro 15 y quitá el brazo derecho.

</details>

## Revisión · 30 min

Este y oeste suman 10. Si una esquina interior queda cuadrada, la máscara de cuatro vecinos no distingue la diagonal vacía. Registrá esa limitación.

**Control** · ¿Al retirar una pieza cambian los vecinos correctos y se conserva el interior continuo?

**Para tu carpeta de la materia** · Atlas, sala y fondo con movimiento por capas.

## Prácticos de profundización

- [T43 · Dieciséis máscaras por lados](../ejercicios/consignas/tiles/ej3.md) · 35 min · [Resolución](../ejercicios/resultados/tiles/ej3/README.md)

[Probar el recorrido en Godot](../godot/README.md) · [Video de la materia](../videos/PA10.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 30](clase-30.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [32 →](clase-32.md)
