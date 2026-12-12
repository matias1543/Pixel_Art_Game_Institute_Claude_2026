# Clase 10 · Líneas y curvas limpias

**Materia:** [PA04 Líneas y formas](../contenido/lineas-formas.md) · **Tiempo total:** 3 sesiones de 45 minutos · **Video:** [🎬 PA04](../videos/PA04_lineas_y_formas.mp4)

> **Al terminar vas a poder:** dibujar líneas rectas sin "dientes", elegir ángulos que se vean limpios y armar curvas y círculos a mano contando segmentos.
>
> **Necesitás:** tu editor con *Pixel-perfect* activado y la vista previa al 100 % abierta (clase 8).

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, prácticas 1 y 2. Ejercicio 1 de PA04 |
| B | Parte 3 y práctica 3 |
| C | Ejercicio 2 de PA04 (círculos). "¿Lo hice bien?" |

---

## Parte 1 · El trazo mínimo es un píxel

En pixel art no hay trazos "un poquito más finos": la línea más fina mide **1 píxel**. Y dos píxeles pueden tocarse de dos maneras: **por un lado** o **por una esquina**.

![Conectar por los lados o por las esquinas](img/c10_conexiones.png)

Las dos diagonales tienen el mismo largo, pero la de la izquierda (conectada por los lados) se ve **el doble de gruesa**. Regla de oro para líneas de 1 píxel: **conectar por las esquinas**.

Cuando dibujás a mano alzada aparecen **dobles**: un píxel de más en cada esquina, que forma una L. *Pixel-perfect* los saca mientras dibujás, pero conviene que los sepas ver vos.

### ✏️ Práctica 1 · Cazar dobles (10 min)

1. Desactivá *Pixel-perfect* y dibujá rápido la letra **S** de unos 20 píxeles de alto
2. Hacé zoom y borrá con la goma cada píxel que forme una L en una esquina
3. Volvé a activar *Pixel-perfect* y dibujá otra S

**Comparalo:** tu S limpia tiene que verse igual de fina en toda la curva. Si en alguna parte se ve más gruesa, quedó un doble

## Parte 2 · Pendientes con patrón

Una línea recta se ve limpia cuando sus **segmentos** (los grupos de píxeles en la misma fila) siguen un **patrón constante**.

![Patrón constante y patrón roto](img/c10_patrones.png)

| Pendiente | Segmentos | Se ve |
|---|---|---|
| 1:1 (45°) | 1-1-1-1 | Limpia |
| 1:2 | 2-2-2-2 | Limpia (es la del suelo isométrico) |
| 1:3 | 3-3-3-3 | Limpia |
| 2:3 | 1-2-1-2 | Limpia: el patrón alterna, pero se repite |
| Cualquier otra "a ojo" | 2-1-3-2-1 | Con **jaggies** (dientes de sierra) |

**Truco:** si una línea tiene que ir hacia un lugar que no da con un patrón lindo, movés un poco el final hasta que dé.

### ✏️ Práctica 2 · Contar segmentos (10 min)

1. Con la herramienta de línea, trazá 5 rectas en ángulos cualquiera
2. En cada una, contá los segmentos desde un extremo y escribilos (por ejemplo, 3-2-3-2-3)
3. Corregí las que tengan un patrón irregular moviendo píxeles o el punto final

## Parte 3 · Curvas: los segmentos crecen y decrecen

En una curva, los segmentos **cambian de largo de a poco**: 4-2-1-1-2-4, o 5-3-2-1. Si saltan (4-1-3-1), la curva se ve **abollada**.

![Curva abollada y curva con progresión](../assets/lineas/curvas.png)

Tres consejos:
* Dibujá la curva a mano y **después** corregí los segmentos
* No pongas dos segmentos **iguales** seguidos dentro de una curva: se ven como un tramo recto
* Las curvas chicas casi no tienen curva: un círculo de 5 píxeles es casi un cuadrado con las esquinas cortadas

### ✏️ Práctica 3 · Un cuarto de círculo (15 min)

1. En un lienzo de 16 × 16, dibujá un **cuarto de círculo** de radio 12 (de la esquina de abajo a la izquierda hacia arriba a la derecha)
2. Contá los segmentos desde la parte plana: tienen que ir de **largos a cortos** (algo como 5-3-2-1-1)
3. Si un segmento rompe la progresión, corregilo

**Comparalo:** después de la curva, los segmentos deberían seguir en espejo (1-1-2-3-5). Así se arma un círculo entero: un cuarto, y lo copiás rotado

---

## Ejercicios de la clase

**[Ejercicio 1 de PA04](../ejercicios/consignas/lineas/ej1.md)** (pendientes), en pasos:
1. Lienzo de 64 × 64. Trazá 1:1, 1:2, 1:3, 1:4 y 2:3, una debajo de otra, con espacio
2. Agregá una pendiente "fea" a propósito, para comparar
3. En una **capa aparte**, escribí el nombre de cada una y el patrón de segmentos

**[Ejercicio 2 de PA04](../ejercicios/consignas/lineas/ej2.md)** (círculos a mano: 5, 8, 12, 16 y 24 px), en pasos:
1. Empezá por el de **12**: dibujá un cuarto (como en la práctica 3), copialo y espejalo (`Shift+H` y `Shift+V`) para armar el círculo
2. Con ese método, hacé el de 16 y el de 24
3. Los de 5 y 8 hacelos directo: son tan chicos que casi no tienen curva
4. Dibujá al lado los mismos círculos con la herramienta de elipse y anotá las diferencias

**Punto de control después del paso 1:** el círculo de 12 tiene que verse redondo al 100 %, no como un octógono. Si se ve con "aristas", tenés segmentos iguales seguidos.

## ¿Lo hice bien?

- [ ] ¿Ninguna línea tiene dobles?
- [ ] ¿Las pendientes rotuladas tienen el patrón que dice su nombre?
- [ ] ¿Las curvas tienen segmentos que crecen o decrecen sin saltos?
- [ ] ¿Los círculos son simétricos (izquierda igual a derecha, arriba igual a abajo)?
- [ ] ¿Anotaste en qué se diferencian tus círculos de los de la herramienta?

Después mirá las resoluciones: [ejercicio 1](../ejercicios/resultados/lineas/ej1/README.md) y [ejercicio 2](../ejercicios/resultados/lineas/ej2/README.md).

## Si te trabaste

* **"Mi círculo no cierra":** dibujá solo un cuarto y copialo; es mucho más fácil que dibujarlo entero
* **"No sé cuál es un segmento":** son los píxeles que están en la misma fila, uno al lado del otro. En una curva casi vertical, contá por columnas

**Anterior:** [Clase 9](clase-09.md) · **Siguiente:** [Clase 11 · Contornos y limpieza](clase-11.md)
