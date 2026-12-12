# PA07 — Sprites y diseño de personajes

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Arte 2D (diseño de personajes) · **Clases:** 3 · **Correlativas:** PA06
>
> **Objetivos de aprendizaje**
> * Elegir el tamaño de sprite adecuado al juego
> * Diseñar personajes y enemigos legibles y con intención
> * Construir un sprite paso a paso hasta la limpieza final
>
> **Conocimientos previos:** PA06
>
> **Nota del departamento:** Coordiná con la carrera de Game Design (GD12): un enemigo bien dibujado que no comunica su rol es un problema de diseño, no solo de arte

> 🎬 **Video de la clase:** [Sprites y personajes, con Pixi (1:20)](../videos/PA07_sprites_y_personajes.mp4) · verlo antes o después de leer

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

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), capítulos 4 y 7. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Legibilidad: lo que se tiene que ver

* Antes de elegir el tamaño, preguntate cuál es **la parte más chica que tiene que leerse**: ¿se ven las manos? ¿la boca se anima? ¿la expresión importa? ¿la espada tiene una gema que importa en el juego?
* Esa parte decide el **tamaño mínimo** del sprite. Si lo que importa son las expresiones, la cara necesita espacio; si no, las manos pueden ser un píxel
* Lo que no entra, **se sacrifica**. Copiar todos los detalles del arte conceptual en 16 px produce manchas
* **Un píxel cambia la lectura**:

![Cuatro caras que difieren en muy pocos píxeles](../assets/sprites/un_pixel_cambia.png)

## Espaciado y tangentes

![La boca toca el mentón y la boca con aire](../assets/sprites/tangentes.png)

* Cuando dos partes del dibujo **se tocan** (una boca que toca el mentón, un ojo que toca el pelo), el ojo no sabe dónde termina una y empieza la otra. A eso se lo llama **tangente**
* Hay que dejar **aire**, como el espacio entre letras de una tipografía: una boca necesita espacio arriba y abajo para leerse como boca
* Si no hay lugar para el aire, se separa con **contraste de color**

## Manos y ojos en pocos píxeles

* **Manos**, de lo simple a lo complejo:
  1. Dibujarlas como un **guante** (una forma), sin dedos
  2. Separar **índice y pulgar**: son los que definen agarrar, señalar o pellizcar
  3. Si hay lugar, **tres dedos y un pulgar**, separados por color o por luz y sombra más que por contorno
  4. Truco con fecha límite: dibujar la mano grande, achicarla y usarla **como referencia** (no como resultado)
* **Ojos**: son lo primero que mira el público
  * Si no hay lugar para el ojo, alcanza con la **sombra** que proyecta la frente
  * Con anteojos, quedarse con el marco y omitir el ojo
  * Un **brillo blanco** de un píxel cambia mucho la expresión

## Proporciones según el uso

* El mismo personaje puede tener **proporciones distintas** según dónde aparece: chibi en el mapa, más realista en combate, detallado en el retrato del diálogo
* Cabezas grandes = más espacio para emociones; proporciones realistas = la actuación pasa al **lenguaje corporal** y la silueta

## Cómo detectar problemas de legibilidad

* Mirar siempre la **vista previa al 100 %**
* **Desenfocar** la imagen (o mirarla de lejos con los ojos entrecerrados): si se ve mal borrosa, hay que arreglarla en píxeles
* Mostrarla a alguien **sin decirle qué es** (mejor si no sabe de pixel art) y escuchar qué ve
* Hacer **varias versiones** y que otros voten; si estás solo, compararlas al día siguiente

## Sprites contra fondos

* Lo jugable tiene que **despegarse** del fondo: contorno más marcado en los sprites, colores más suaves y menos contraste en el fondo

## Limpieza: de lo tosco a lo limpio

* Un orden habitual: **colores planos → sombreado → detalles → limpieza**. La limpieza es repasar todo con lupa, como en animación tradicional
* Mientras se limpia, revisá: silueta, diseño, colores, formas de los clusters, luz y legibilidad
* La **herramienta de selección** permite arreglar proporciones al final sin redibujar
* Un ejercicio muy formativo: **achicar un sprite** y limpiarlo, o **rotarlo** y limpiarlo; obliga a decidir cada píxel
* Nada es definitivo: hasta los sprites de juegos publicados se retocan entre versiones

## Ejemplos resueltos

### Ejemplo resuelto: prueba de silueta
![Sprite y silueta](../assets/sprites/heroe_silueta.png)
* En silueta se entiende la forma del pelo, la postura y las piernas separadas. Si la silueta fuera un rectángulo, el personaje no se leería en movimiento

### Ejemplo resuelto: costo de duplicar el tamaño
* Un sprite de 16×16 tiene 256 píxeles; uno de 32×32 tiene **1.024** (cuatro veces más). Con 40 frames de animación, son 10.240 píxeles contra **40.960** para decidir. Por eso se elige el tamaño más chico que permite expresar lo necesario

### Ejemplo en un juego
* En *Hyper Light Drifter* (Heart Machine, 2016) los enemigos peligrosos usan siluetas angulosas y colores de acento saturados; los débiles son más redondos y apagados

### Contraejemplo
* Reducir un dibujo de 512 px a 32 px con un filtro: aparecen colores intermedios, bordes borrosos y detalles que se convierten en ruido. Siempre se **redibuja**

## Errores frecuentes
* Achicar un dibujo grande en lugar de redibujar a escala
* Detalle que no se ve al 100 %
* Personaje del mismo valor que los fondos
* Enemigos cuya forma no anticipa su comportamiento

## Actividades prácticas
* [Ejercicios de PA07](../ejercicios/consignas/sprites/README.md) · [Resoluciones](../ejercicios/resultados/sprites/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Silueta legible a tamaño real
* Diseño que comunica función (jugador, enemigo, ítem)
* Coherencia con la paleta y la luz del juego
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019). Referencia de la sección de profundización de esta materia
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

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. El punto de referencia del sprite para posicionarlo y rotarlo. En personajes suele ir **abajo al centro**, entre los pies, para que apoyen en el piso y el y-sorting funcione.
2. Porque el área crece al cuadrado: el doble de lado es **cuatro veces** más píxeles por frame, multiplicado por todos los frames de todas las animaciones.
3. Rellenar el sprite con un solo color sobre un fondo de otro color y comprobar que se entiende qué es, hacia dónde mira y qué hace.
4. Porque el filtro mezcla colores y produce bordes borrosos y detalles ilegibles. Hay que redibujar decidiendo qué rasgos sobreviven y exagerarlos.
5. Con la forma (puntas y ángulos), el tamaño (más alto que el héroe), colores de acento reservados para el peligro (rojo saturado), postura agresiva y animaciones de anticipación claras.

</details>
