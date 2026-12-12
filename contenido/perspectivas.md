# PA11 — Perspectivas y proyecciones

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Dibujo e Ilustración · **Clases:** 2 · **Correlativas:** PA10
>
> **Objetivos de aprendizaje**
> * Elegir la proyección adecuada al juego
> * Dibujar personajes y entornos en vista 3/4 e isométrica
> * Entender el orden de dibujo (y-sorting)
>
> **Conocimientos previos:** PA10

> 🎬 **Video de la clase:** [Perspectivas y proyecciones, con Pixi (1:18)](../videos/PA11_perspectivas.mp4) · verlo antes o después de leer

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

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), capítulo 6. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Variantes de la vista desde arriba

* "Desde arriba" no es una sola vista: cambia cuánto se ve del **frente** y cuánto de la **tapa** de cada objeto
  * Mucho frente y poca tapa: como en los juegos de peleas callejeras (*beat 'em up*)
  * Frente y tapa parecidos: el ángulo más común en juegos de rol 2D, y el más fácil para tilesets
  * Mucha tapa y poco frente: sirve para mostrar alturas
  * **Cenital pura** (90°): como un plano o un mapa; muestra bien el espacio pero no tiene profundidad
* **El problema de la pared sur**: en muchas mazmorras la habitación se dibuja casi como perspectiva de un punto y los personajes con cámara inclinada. Cerca de la pared norte se ve bien; cerca de la pared sur, los personajes parecen acostados. Por eso muchos juegos **no dibujan** la pared sur (una "cuarta pared" invisible)

## Oblicua "militar" y otras paralelas

* **Isométrica**: los tres ejes son iguales; en pixel art se usa la línea 2:1
* **Dimétrica**: dos ejes iguales
* **Oblicua**: el frente es plano (como en la vista lateral) y los costados se inclinan, normalmente a **45°** (línea 1:1). Pensala como "vista lateral más dos planos". Una variante con la tapa plana se llama **planométrica** o "militar"

## Baldosas isométricas sin cruces gruesos

![Baldosas con líneas y sin líneas](../assets/perspectiva/baldosas_iso.png)

* Las baldosas con **ancho par** encajan en una grilla, pero donde se cruzan dos contornos la línea queda **doble**
* Solución: dibujar las baldosas como **formas** que alternan color (como un tablero de ajedrez), sin línea
* Aunque dibujes fondos libres, el juego necesita una **grilla** para las colisiones: planificala desde el principio

## Construir con primitivas

![Cubo, cilindro, pirámide y cono isométricos](../assets/perspectiva/primitivas_iso.png)

* Casi cualquier objeto se arma con **cubo, cilindro, pirámide y cono**: un cilindro es un tronco o un barril; una pirámide, un techo o una carpa; un cono, una torre
* Hay dos caminos: **observar** (estimar a ojo, rápido) o **construir** (con líneas guía, más lento y preciso). Al principio conviene construir
* **Pasar un objeto de vista lateral a isométrica**: 1) dibujarlo de costado; 2) separar sus partes y acomodarlas sobre la grilla 2:1 para darles profundidad; 3) limpiar y rellenar los huecos

## Objetos que se leen mal desde arriba

* Visto solo desde arriba, un objeto alto y largo puede confundirse con otra cosa (un barco que parece una torre). Se corrige mostrando un poco del **costado** o eligiendo un ángulo más claro
* Pedí opiniones: si alguien no reconoce el objeto, ajustalo
* Las tomas en **ángulo bajo** casi no se usan en el juego (no se ve por dónde se camina); quedan para escenas

## Ejemplos resueltos

### Ejemplo resuelto: encajar tiles isométricos
* Un tile isométrico de 32×16 (cara superior) se dibuja con aristas 2:1. Para que encajen, cada tile se desplaza **16 px en x y 8 px en y** respecto del vecino: la mitad del ancho y la mitad del alto
* Fórmula de pantalla para la celda (col, fila): x = (col − fila) × 16; y = (col + fila) × 8
* Ejemplo: la celda (2, 1) va en x = (2 − 1) × 16 = **16**, y = (2 + 1) × 8 = **24**

Ver el [cubo isométrico](../assets/perspectiva/cubo_isometrico.png) y la [línea 2:1](../assets/perspectiva/linea_2_1.png).

### Ejemplo resuelto: y-sorting
* Un personaje con pivote en los pies (y = 120) y una mesa con pivote en su base (y = 110): el personaje está **más abajo**, así que se dibuja **adelante**. Si el personaje sube a y = 100, pasa a dibujarse detrás de la mesa

### Contraejemplo
* Pivote en el centro del sprite: un personaje alto queda dibujado detrás de un objeto bajo aunque esté delante de él

## Errores frecuentes
* Mezclar proyecciones en la misma escena
* Líneas isométricas que no respetan el 2:1
* Pivotes mal ubicados que rompen el y-sorting

## Actividades prácticas
* [Ejercicios de PA11](../ejercicios/consignas/perspectivas/README.md) · [Resoluciones](../ejercicios/resultados/perspectivas/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Proyección consistente
* Construcción correcta (2:1, frente + techo en 3/4)
* Orden de dibujo correcto en el motor
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019). Referencia de la sección de profundización de esta materia
* [Slynyrd — Pixelblog: isométrico](https://www.slynyrd.com/blog)
* [Lospec — Isometric Pixel Art tutorials](https://lospec.com/pixel-art-tutorials)
* Libro: *Perspective Made Easy* — Ernest Norling

## Autoevaluación
1. ¿Qué diferencia hay entre vista cenital y vista 3/4?
2. ¿Qué es el y-sorting y dónde se ubica el pivote para que funcione?
3. ¿Por qué la "isométrica" de los juegos se llama en realidad dimétrica 2:1?
4. ¿Qué tamaños de tile isométrico son comunes?
5. ¿Qué detalle hay que cuidar al espejar un personaje en vista lateral?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. La **cenital** muestra todo desde arriba (se ve el techo de las cosas). La **3/4** combina la vista desde arriba con el frente de los objetos y personajes: se ven las paredes y las caras.
2. Es dibujar primero lo que está más arriba en pantalla y después lo que está más abajo, para que lo más cercano tape a lo más lejano. El pivote va en la **base** del objeto, donde toca el piso.
3. Porque en la isometría real los tres ejes forman ángulos iguales (30°), que en píxeles dan líneas irregulares. La proyección de los juegos usa líneas de **2:1** (≈ 26,57°): dos ejes iguales y uno distinto, es decir, dimétrica.
4. Caras superiores de **32×16** o **64×32**.
5. Los elementos **asimétricos**: de qué lado lleva el arma, una cicatriz, el flequillo, un parche. Si se espeja sin corregir, cambian de lado.

</details>
