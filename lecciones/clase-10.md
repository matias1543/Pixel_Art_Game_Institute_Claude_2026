# 10 · Escalones, curvas y grosor

[PA04 · Líneas y formas](../contenido/lineas-formas.md) · Principiante · Práctica · 3 h

## ¿Dónde se corta el ritmo de una curva?

**Pixel Logic** · pp. 25–29, 45–49, 53–57 · [Arte lineal](../contenido/capitulos/01.md) · [Antialiasing manual](../contenido/capitulos/02.md)

Pág. 27   /   Seguí una diagonal por escalones. Usala como contraste para estudiar una curva.

Una recta digital reparte escalones para mantener su pendiente. En una curva la dirección cambia gradualmente. Dos tramos iguales pueden ser necesarios. Buscá un quiebre que contradiga la forma deseada. El antialiasing manual usa un tono intermedio en puntos elegidos para bajar el contraste de un salto visible.

![Contá los tramos de izquierda a derecha. Pasan de 4, 1, 3, 1 a 4, 2, 2, 1. El tercer ensayo añade dos medios tonos.](../assets/laminas/10.png)

Contá los tramos de izquierda a derecha. Pasan de 4, 1, 3, 1 a 4, 2, 2, 1. El tercer ensayo añade dos medios tonos.

[Tira PNG](../assets/tiras/10.png) · 3 celdas de 16×10 px

## Demostración y lectura · 45 min

1. En 24×16 dibujá un arco por tramos horizontales de 4, 1, 3 y 1 px bajando una fila cada vez.
2. En otra copia repartí los mismos nueve píxeles como 4, 2, 2 y 1. Compará el cambio de inclinación y completá la curva contando por columnas.
3. En una tercera copia colocá un tono intermedio dentro del giro más duro. Alterná las capas para decidir si suaviza o engorda.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 10.1 · Primer intento

Construí rectas que avancen 1, 2 y 3 px por cada fila. Agregá una alternando 1 y 2. Rotulá el patrón.

<details>
<summary>Ver resolución 10.1</summary>

En seis filas las tres rectas ocupan 6, 12 y 18 columnas. La alternada 1, 2, 1, 2, 1, 2 ocupa 9. Si una recta parece curva, volvé a contar el tramo donde cambia la inclinación.

</details>

### 10.2 · Variación

Dibujá un cuarto de círculo en 6×6 y reflejalo para crear un círculo de 12×12. Revisá las cuatro uniones.

<details>
<summary>Ver resolución 10.2</summary>

Ubicá el centro entre las cuatro celdas centrales. En cada cuadrante, pasá de tramos horizontales largos a verticales largos. Si queda una zona plana excesiva, acortá los extremos antes de reflejar.

</details>

### 10.3 · Comparación

Ensuciá una diagonal con dos esquinas en L. Recuperá el trazo fino quitando una celda en cada giro.

<details>
<summary>Ver resolución 10.3</summary>

En cada L identificá los dos extremos que ya se tocan en diagonal. Retirá el vértice redundante. Ampliá y seguí la continuidad desde un extremo hasta el otro para buscar un corte involuntario.

</details>

### 10.4 · Aplicación

Dibujá una hoja curva sobre gris. Probá suavizar tres esquinas y trasladala después a un fondo oscuro.

<details>
<summary>Ver resolución 10.4</summary>

Un tono intermedio calculado para gris puede verse demasiado claro en el fondo oscuro. Conservá el suavizado interior que mezcla dos verdes de la hoja y probá retirar el exterior que produce halo.

</details>

### 10.5 · Entrega

Diseñá un paraguas de 24×24 con cúpula curva, mango recto y gancho. Mostrá el contorno antes y después de la corrección.

<details>
<summary>Ver resolución 10.5</summary>

Una cúpula simétrica puede arrancar con tramos de 4, 3, 2 y 1. Enderezá el mango y reservá el cambio de ritmo para el gancho. Compará dos siluetas de 24×24.

</details>

## Revisión · 30 min

Las dos secuencias suman nueve. Si perdés la punta, revisá los extremos del arco. Si aparece un halo al cambiar de fondo, reducí el suavizado exterior.

**Control** · ¿Podés explicar una repetición que conservaste y un escalón que sí cambiaste?

**Para tu carpeta de la materia** · Estudio de bordes con variantes y correcciones.

## Prácticos de profundización

- [T12 · Tres rutas con el mismo destino](../ejercicios/consignas/lineas/ej1.md) · 20 min · [Resolución](../ejercicios/resultados/lineas/ej1/README.md)
- [T13 · El reloj sin centro](../ejercicios/consignas/lineas/ej2.md) · 25 min · [Resolución](../ejercicios/resultados/lineas/ej2/README.md)

[Video de la materia](../videos/PA04.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 09](clase-09.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [11 →](clase-11.md)
