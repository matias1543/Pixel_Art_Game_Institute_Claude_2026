# 43 · Del volumen 3D al píxel elegido

[PA15 · Especialidades y estilos avanzados](../contenido/especialidades.md) · Avanzado · Práctica · 3 h

## ¿Qué conservarías de un modelo al pasarlo a 32×32?

**Pixel Logic** · pp. 134–151, 174–179, 227–231 · [Perspectivas del juego](../contenido/capitulos/06.md) · [Limpieza](../contenido/capitulos/07.md) · [Animación](../contenido/capitulos/09.md)

Pág. 177   /   Señalá qué zonas de una imagen reducida necesitan intervención manual.

Un modelo sencillo sirve para sostener la perspectiva entre vistas. Al reducirlo, algunos detalles desaparecen y otros quedan como manchas. Redibujá las agrupaciones importantes. Un mapa de normales codifica orientaciones de superficie para calcular iluminación. Conviene probarlo aparte del color pintado.

![Dos vistas construidas por planos y una reducción a tres tintas. La ranura permanece en las mismas filas.](../assets/laminas/43.png)

Dos vistas construidas por planos y una reducción a tres tintas. La ranura permanece en las mismas filas.

[Tira PNG](../assets/tiras/43.png) · 3 celdas de 32×32 px

## Demostración y lectura · 45 min

1. Armá un buzón con dos prismas en un editor 3D. Usá cámara ortográfica y capturá dos orientaciones. Si trabajás en 2D, construí las dos vistas sobre ejes de caja.
2. En 32×32 reconstruí la silueta y reducí cada plano a un valor. Alineá la ranura según los ejes del frente y corregí escalones aislados.
3. Separá color plano de iluminación. Probá una normal frontal y otra inclinada en una cara con una luz móvil. En papel, predecí qué cara se aclara.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 43.1 · Primer intento

Compará una reducción automática con tu versión manual. Rodeá tres grupos que cambiaste y explicá su función.

<details>
<summary>Ver resolución 43.1</summary>

En un buzón, reabrí la ranura para identificar el uso, enderezá el plano de la tapa para indicar cámara y reuní los reflejos del frente para recuperar el volumen. Mostrá los tres recortes A/B.

</details>

### 43.2 · Variación

Generá una tercera vista y mantené la altura de la ranura y la base en la misma fila que antes.

<details>
<summary>Ver resolución 43.2</summary>

En una rotación horizontal con cámara constante, conservá por ejemplo la ranura en las filas 14–16 y la base en 28. Mové lateralmente la cara visible. Si salta la base, realineá el pivote.

</details>

### 43.3 · Comparación

Simulá una restricción retro inventada de tres colores opacos y transparencia por bloque de 8×8. Rehacé una vista.

<details>
<summary>Ver resolución 43.3</summary>

En cada zona de 8×8 contá solo colores opacos. Usá un tono oscuro común, uno de superficie y un claro. Si una zona necesita un cuarto, probá simularlo con dos vecinos ya presentes.

</details>

### 43.4 · Aplicación

Probá luz desde izquierda y derecha. Detectá dónde se contradice la sombra pintada con la nueva iluminación.

<details>
<summary>Ver resolución 43.4</summary>

Si una cara tiene el brillo pintado a la izquierda, al mover la luz a la derecha pueden quedar dos focos. Quitá temporalmente ese brillo del color base. Revisá la normal vertical con una cara conocida.

</details>

### 43.5 · Entrega

Mostrá las tres vistas, una pieza restringida y la comparación entre luz pintada y dinámica o su previsión dibujada.

<details>
<summary>Ver resolución 43.5</summary>

Presentá tres vistas alineadas, un acercamiento de la grilla restringida y dos luces opuestas. Si hiciste la opción dibujada, rotulala como predicción y explicá qué tendrías que verificar en motor.

</details>

## Revisión · 30 min

Si el relieve parece hundido, revisá la orientación del eje vertical del mapa con una prueba en una cara. Si la silueta se perdió al reducir, redibujá primero su perfil.

**Control** · ¿Qué corrección manual conservaste en todas las vistas aunque el modelo indicara otra cosa?

**Para tu carpeta de la materia** · Tarjeta ilustrada y adaptación a otra cámara.

## Prácticos de profundización

- [T62 · Un objeto desde tres cámaras](../ejercicios/consignas/especialidades/ej3.md) · 40 min · [Resolución](../ejercicios/resultados/especialidades/ej3/README.md)
- [T63 · Tres tintas por cuadrante](../ejercicios/consignas/especialidades/ej4.md) · 30 min · [Resolución](../ejercicios/resultados/especialidades/ej4/README.md)

[Video de la materia](../videos/PA15.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 42](clase-42.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [44 →](clase-44.md)
