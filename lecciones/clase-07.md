# Clase 7 · Resolución, escala entera y restricciones

**Materia:** [PA02 Introducción al pixel art](../contenido/introduccion.md) · **Tiempo total:** 3 sesiones de 45 minutos

> **Al terminar vas a poder:** elegir la resolución base de un juego con una cuenta, saber si va a quedar con bordes negros en cada pantalla, y dibujar un personaje de 16 × 16 con las reglas de una consola vieja.
>
> **Necesitás:** calculadora, papel cuadriculado o un editor (Aseprite, Pixelorama o [Piskel](https://www.piskelapp.com/) en el navegador).

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, prácticas 1 y 2. Ejercicio 2 de PA02 |
| B | Parte 3 y práctica 3 |
| C | Ejercicio 3 de PA02 (el personaje) y "¿Lo hice bien?" |

---

## Parte 1 · Escala entera

Un juego en pixel art se dibuja **chico** (su resolución base) y se agranda para llenar la pantalla. Si lo agrandás por un **número entero** (×2, ×3, ×4…), cada píxel se convierte en un cuadrado perfecto y todos miden lo mismo.

![Escala entera, no entera y con filtro](../assets/motores/escalado.png)

Si la escala no es entera (×2,5), algunos píxeles quedan de 2 y otros de 3: el dibujo "tiembla". Y si el programa suaviza, se ve borroso.

## Parte 2 · La cuenta de la resolución base

Hay que elegirla **al principio**, porque cambiarla después obliga a redibujar todo. La cuenta es una división:

> **escala = ancho de la pantalla ÷ ancho de la base** (y lo mismo con el alto). Si da un número entero en los dos, no hay bordes.

**Ejemplo resuelto** (plataformas, personajes de 16 px, pantalla de 1920 × 1080):
1. Probamos **320 × 180**: 1920 ÷ 320 = **6** y 1080 ÷ 180 = **6**. Escala ×6 exacta
2. El personaje ocupa 16 ÷ 180 ≈ **9 %** del alto de la pantalla: se ve bien y deja ver el nivel
3. En otras pantallas: 1280 × 720 → ×4; 2560 × 1440 → ×8; 3840 × 2160 → ×12. Todas exactas

**¿Y si no da entero?** Usás el entero de abajo y quedan bordes. Con base 384 × 216 en 1280 × 720: 1280 ÷ 384 = 3,33 → ×3 → el juego ocupa 1152 × 648 y sobran **64 px a cada lado** y **36 arriba y abajo**.

### ✏️ Práctica 1 · Tres cuentas (10 min)

Para una base de **480 × 270**, calculá la escala en 1920 × 1080, 1280 × 720 y 3840 × 2160.

<details>
<summary>Respuestas</summary>

* 1920 × 1080: 1920 ÷ 480 = **×4**, sin bordes
* 1280 × 720: 1280 ÷ 480 = 2,67 → **×2** (960 × 540); bordes de 160 px a los costados y 90 arriba y abajo
* 3840 × 2160: **×8**, sin bordes
</details>

### ✏️ Práctica 2 · ¿Cuánto ocupa mi personaje? (5 min)

Con una base de 320 × 180, ¿qué porcentaje del alto ocupa un personaje de 24 px? ¿Y uno de 48 px? ¿Cuál dejaría ver más nivel?

<details>
<summary>Respuestas</summary>

24 ÷ 180 ≈ **13 %**; 48 ÷ 180 ≈ **27 %**. El de 24 px deja ver mucho más nivel; el de 48 px se ve más grande pero el nivel se achica
</details>

## Parte 3 · Las reglas de una consola vieja

Dibujar con reglas estrictas es un gran entrenamiento. Dos de las más famosas:

![16×16 en cuatro piezas de 8×8, y versión de 4 tonos](img/c07_cuatro_piezas.png)

* **Estilo 8 bits:** el sprite se arma con piezas de **8 × 8** (un personaje de 16 × 16 son 4 piezas) y usa **3 colores más el transparente**
* **Estilo portátil de 4 tonos:** toda la pantalla, fondo incluido, con **4 tonos** de un mismo color

![El sprite con la grilla de 8×8](img/c07_grilla_8x8.png)

Con tan pocos colores, cada uno tiene que trabajar: el más oscuro hace de contorno y de sombra a la vez, el más claro de brillo y de piel.

### ✏️ Práctica 3 · Un objeto en 3 colores (15 min)

1. En una grilla de 8 × 8, dibujá un objeto simple (una llave, una poción, un hongo)
2. Usá solo 3 colores: oscuro, medio y claro
3. Mirá el resultado chico (de lejos o al 100 %)

**Comparalo:** si se lee, el contorno es continuo y el claro está en un solo lado (de donde viene la luz)

---

## Ejercicios de la clase

**[Ejercicio 2 de PA02](../ejercicios/consignas/introduccion/ej2.md)** (resolución para personajes de 24 px):
1. Proponé una base y calculá el porcentaje que ocupa el personaje
2. Hacé la tabla de escalas en las 4 pantallas, con los bordes
3. Si quedan bordes, probá otra base y compará

**[Ejercicio 3 de PA02](../ejercicios/consignas/introduccion/ej3.md) ★** (personaje 16 × 16 con reglas de 8 bits y de portátil):
1. **Silueta** en un solo color dentro de 16 × 16
2. **Tres colores**: oscuro para contorno y sombra, medio para el cuerpo, claro para la cara y los brillos
3. **Revisá las 4 piezas** de 8 × 8 (podés activar una grilla de 8 en tu editor)
4. **Versión de 4 tonos**: repintala con 4 verdes, contando el fondo como uno de ellos

**Punto de control después del paso 2:** mirá el personaje al 100 %. Si los ojos o la cara se pierden, simplificá: dos píxeles oscuros para los ojos y nada más.

## ¿Lo hice bien?

- [ ] ¿Tus cuentas muestran la división y el redondeo hacia abajo?
- [ ] ¿Indicaste los bordes en píxeles en las pantallas donde no da exacto?
- [ ] ¿El personaje usa exactamente 3 colores más el transparente?
- [ ] ¿La versión de 4 tonos cuenta el fondo como uno de los 4?
- [ ] Al 100 %, ¿se entiende qué es el personaje?

Después mirá las resoluciones de referencia: [ejercicio 2](../ejercicios/resultados/introduccion/ej2/README.md) y [ejercicio 3](../ejercicios/resultados/introduccion/ej3/README.md).

## Si te trabaste

* **"No sé qué base elegir":** probá 320 × 180 primero; es la que más pantallas cubre sin bordes
* **"No me alcanzan 3 colores":** está bien que cueste. Sacá detalles, no colores: un personaje de 16 px no necesita cinturón

**Anterior:** [Clase 6](clase-06.md) · **Siguiente:** [Clase 8 · Aseprite paso a paso](clase-08.md)
