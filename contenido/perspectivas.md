# Perspectivas y proyecciones

## Proyecciones en juegos 2D

* Los juegos 2D casi nunca usan perspectiva real con puntos de fuga. Usan **proyecciones** que mantienen la grilla:

| Proyección | Descripción | Ejemplos |
|---|---|---|
| **Lateral** (*side view*) | Vista de perfil | Plataformas: *Celeste*, *Shovel Knight* |
| **Cenital** (*top-down*) | Vista desde arriba | Shooters top-down, juegos de estrategia |
| **3/4 o "top-down RPG"** | Se ve el piso desde arriba **y** el frente de los objetos | *Stardew Valley*, *Zelda: A Link to the Past*, *Eastward* |
| **Isométrica** (dimétrica 2:1) | Ejes a ≈ 26,57° con patrón 2:1 | *Into the Breach* |
| **Oblicua** | Frente sin deformar + profundidad en diagonal | Algunos beat 'em up y juegos de estrategia |

## Vista lateral

* El piso es una línea horizontal; el personaje se ve de perfil
* Los fondos pueden "mentir" la perspectiva (mostrar techos o pisos) sin afectar el juego
* El personaje se dibuja mirando hacia un lado y se **espeja** para el otro (cuidado con detalles asimétricos: el arma cambia de mano)

## Vista 3/4 (top-down RPG)

* Convención: los objetos se ven con su **frente** y su **techo** al mismo tiempo
* Las paredes se ven como franjas verticales; el piso, desde arriba
* El personaje se dibuja en **4 direcciones** (abajo, arriba, izquierda, derecha; la izquierda suele ser espejo de la derecha) u **8 direcciones**
* **Orden de dibujo (y-sorting)**: los objetos más abajo en la pantalla se dibujan **delante**. El motor ordena por la coordenada Y del pivote (en los pies)
* Altura de las paredes: suele ser de 1–2 tiles; la parte de arriba de la pared se dibuja como un tile de "techo"

## Isométrico

* La "isométrica" de los juegos en realidad es **dimétrica 2:1**: por cada 2 píxeles horizontales, 1 vertical

![Línea isométrica 2:1](../assets/perspectiva/linea_2_1.png)

* Construcción de un cubo:
  * La cara superior es un **rombo** con lados 2:1
  * Las aristas verticales son rectas
  * Las caras laterales con distinto valor según la luz

![Cubo isométrico](../assets/perspectiva/cubo_isometrico.png)

* Tiles isométricos: tamaños comunes de la cara superior **32×16** o **64×32**
* Dificultades:
  * El orden de dibujo (*depth sorting*) es más complejo
  * Los personajes necesitan 4 u 8 direcciones en diagonal
  * Las líneas 2:1 tienen dos variantes: con pares de píxeles alineados (más limpia) o desplazados
* Herramientas: grilla isométrica (Aseprite permite configurar una grilla y usar brushes de líneas 2:1)

## Perspectiva "falsa" y trucos

* **Escalado de profundidad** (*fake 3D*): capas de parallax, escalado de sprites en carreras al estilo "Mode 7"
* **Sombras** bajo los personajes en top-down/isométrico: ayudan a ubicar la altura (saltos)
* **Sprites pre-renderizados** desde 3D: ver [Especialidades](especialidades.md#pixel-art-asistido-por-3d)

## Videos y lecturas
* [Slynyrd — Pixelblog: isométrico](https://www.slynyrd.com/blog)
* [Lospec — Isometric Pixel Art tutorials](https://lospec.com/pixel-art-tutorials)
* Libro: *Perspective Made Easy* — Ernest Norling

## Autoevaluación
1. ¿Qué diferencia hay entre vista cenital y vista 3/4?
2. ¿Qué es el y-sorting y dónde se ubica el pivote para que funcione?
3. ¿Por qué la "isométrica" de los juegos se llama en realidad dimétrica 2:1?
4. ¿Qué tamaños de tile isométrico son comunes?
5. ¿Qué detalle hay que cuidar al espejar un personaje en vista lateral?
