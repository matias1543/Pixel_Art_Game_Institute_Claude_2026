# Sprites y diseño de personajes

## ¿Qué es un sprite?

* Un **sprite** es una imagen 2D que representa un objeto del juego: personaje, enemigo, ítem, proyectil, efecto
* Tiene fondo **transparente** y suele estar dentro de un **canvas** de tamaño fijo (16×16, 32×32, 48×48, 64×64…)
* En el motor, el sprite tiene un **pivote** (punto de anclaje, normalmente en los pies) y una **caja de colisión** (*hitbox*) que no necesariamente coincide con el dibujo

## Elegir el tamaño

| Tamaño | Qué permite | Ejemplos de uso |
|---|---|---|
| 8×8 | Iconos, personajes muy abstractos | Juegos de PICO-8, roguelikes |
| 16×16 | Personajes chibi legibles, expresión mínima | RPG clásicos, plataformas retro |
| 24×24 / 32×32 | Expresión facial básica, ropa, armas | La mayoría de los indies |
| 48×48 / 64×64 | Anatomía, detalle de vestuario, animación fluida | Juegos de acción y lucha, hi-bit |
| 96 px o más | Ilustración, jefes, retratos | Jefes finales, cinemáticas |

* El tamaño del personaje se define junto con la **resolución base** y el **tamaño de tile** (ver [Introducción](introduccion.md#resolución-y-escala))
* Un personaje suele medir entre **1 y 2 tiles** de alto
* Más grande no es mejor: duplica el tiempo de dibujo y **cuadruplica** el de animación

## Legibilidad y silueta

* El sprite tiene que entenderse **al 100 %** y **en movimiento**
* **Prueba de silueta**: rellenar todo el sprite de un color. ¿Se entiende qué es y hacia dónde mira?

![Sprite y su silueta](../assets/sprites/heroe_silueta.png)

* Exagerar lo importante: la cabeza (expresión), las manos (acción), el arma, el elemento icónico del personaje
* **Separar partes con valor**: brazo claro sobre torso oscuro, o viceversa
* Dejar **espacio negativo** entre brazos y cuerpo, y entre piernas, para que la pose se lea

## Proceso de diseño de un personaje

1. **Brief**: quién es, qué hace en el juego, qué tiene que comunicar
2. **Referencias** y moodboard
3. **Bocetos** de silueta (muchos, rápidos, en negro)
4. Elegir y desarrollar 2–3 opciones en **alta resolución** o directamente en pixel art grande
5. **Reducir** al tamaño del juego: no se "achica" el dibujo, se **redibuja** a la nueva escala
6. **Color** con la paleta del juego
7. Probar el sprite **en el escenario**, con el resto de los personajes
8. Hoja de **vistas** (frente, perfil, espalda, 3/4 según la perspectiva del juego)

## Diseñar para la jugabilidad

* **Dirección**: el jugador tiene que saber hacia dónde mira el personaje
* **Hitbox legible**: lo que parece sólido debería serlo
* **Enemigos**: la silueta y el color deben anticipar el comportamiento (triángulos y rojos = peligro; formas redondas = débil)
* **Telegrafiado**: la pose previa a un ataque tiene que leerse con claridad
* **Contraste con los fondos** en todos los niveles del juego
* **Variantes de color** de un mismo enemigo para niveles de dificultad (palette swap)

## Construir un sprite paso a paso

1. **Boceto** de forma en un color medio (sin detalle)
2. **Contorno** limpio (pixel perfect, curvas correctas)
3. **Colores planos** por zona
4. **Sombreado** con una fuente de luz
5. **Detalles**: ojos, hebillas, brillos
6. **Limpieza**: píxeles huérfanos, dobles, contornos internos, selout
7. **Revisión** al 100 %, en silueta y en escala de grises

## Expresión facial en pocos píxeles

* A 16 px, la cara es de 4–6 píxeles: los ojos son 1–2 píxeles cada uno
* Lo que más expresa: **la posición y forma de los ojos** y **las cejas** (aunque sea 1 píxel)
* La **pose del cuerpo** expresa más que la cara: cabeza inclinada, hombros caídos
* Para emociones fuertes se usan **retratos** (ver [Especialidades](especialidades.md#retratos)) o **íconos de emoción** (signos de pregunta, gotas de sudor, corazones)

## Ítems, armas e íconos

* Íconos de inventario: suelen ser de **16×16 o 32×32** y verse sobre un fondo de UI
* Reglas:
  * Silueta inconfundible, en **diagonal** (más dinámica y aprovecha mejor el cuadrado)
  * Contorno para separarlos del fondo de la UI
  * Luz consistente con el resto del juego
  * Sistema de color por **rareza** (común, raro, épico…) sin depender solo del color

## Videos y lecturas
* [Pedro Medeiros (Saint11) — tutoriales de personajes](https://saint11.art/blog/pixel-art-tutorials/)
* [Slynyrd — Pixelblog: personajes y sprites](https://www.slynyrd.com/blog)
* Libro: *Creating Characters with Personality* — Tom Bancroft
* Libro: *The Silver Way* — Stephen Silver (diseño de personajes)

## Autoevaluación
1. ¿Qué es el pivote de un sprite y dónde suele ubicarse?
2. ¿Por qué duplicar el tamaño del sprite aumenta tanto el trabajo de animación?
3. Describí la prueba de silueta.
4. ¿Por qué no conviene achicar un dibujo grande para obtener el sprite?
5. ¿Cómo comunicarías que un enemigo es peligroso sin usar texto?
