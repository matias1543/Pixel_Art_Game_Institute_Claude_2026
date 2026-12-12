# PA05 — Color y paletas

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Teoría del Color y Composición · **Clases:** 3 · **Correlativas:** PA01, PA03
>
> **Objetivos de aprendizaje**
> * Usar tono, saturación y valor con intención
> * Construir rampas con hue shifting
> * Diseñar paletas limitadas para un juego
> * Usar el color para la legibilidad y la accesibilidad
>
> **Conocimientos previos:** PA01 (valor), PA03

> 🎬 **Video de la clase:** [Color y paletas, con Pixi (1:30)](../videos/PA05_color_y_paletas.mp4) · verlo antes o después de leer
>
> 📘 **Lecciones guiadas:** [clase 12](../lecciones/clase-12.md) · [clase 13](../lecciones/clase-13.md) · [clase 14](../lecciones/clase-14.md) · paso a paso, con prácticas cortas

## Modelos de color

* **RGB**: cómo la pantalla mezcla rojo, verde y azul. Útil técnicamente, poco intuitivo para elegir colores
* **HSV / HSB** (*Hue, Saturation, Value/Brightness*): el modelo más práctico para pixel art
  * **Hue (tono)**: el "color" en el círculo cromático (0°–360°)
  * **Saturation (saturación)**: intensidad del color (de gris a puro)
  * **Value (valor)**: claridad
* **HSL**: parecido, con *Lightness*. Ojo: HSV y HSL no dan el mismo número para el mismo color
* Ningún modelo es perfectamente perceptual: un amarillo y un azul con el mismo "valor" en HSV **no** se perciben igual de claros. Por eso hacemos el **chequeo en grises**

## Rampas de color

* Una **rampa** es una secuencia de colores de oscuro a claro que se usa para sombrear un material
* Una rampa típica tiene **3 a 6 colores**. Más colores no es mejor: cada color nuevo tiene que tener un propósito
* Rampa "plana": solo cambia el valor → resultado apagado, sin vida
* **Hue shifting**: además del valor, **rotar el tono** a lo largo de la rampa:
  * Las **sombras** van hacia tonos fríos (azul, violeta)
  * Las **luces** van hacia tonos cálidos (amarillo, naranja)
  * La **saturación** suele ser máxima en los medios tonos y baja en los extremos

![Rampa sin y con hue shift](../assets/color/rampa_hue_shift.png)

* El hue shift imita lo que pasa en la realidad (luz del sol cálida, cielo frío llenando las sombras) y hace que los colores se vean más ricos con menos tintas
* No es una ley: con luz fría (luna, neón azul) la lógica se invierte

## Paletas limitadas

* Trabajar con una **paleta cerrada** (8, 16, 32 colores) para todo el juego:
  * Da **coherencia** visual automática
  * Obliga a **reutilizar** colores en distintos materiales
  * Facilita el trabajo en equipo
* Paletas de ejemplo de la comunidad en [Lospec Palette List](https://lospec.com/palette-list): filtrar por cantidad de colores. **Citar al autor** de la paleta si la usás
* La paleta del curso (16 colores, creada para estos materiales):

![Paleta del curso](../assets/color/paleta_curso_16.png)

* Archivos: [`paleta_curso_16.hex`](../assets/color/paleta_curso_16.hex) (Aseprite, Lospec) y [`paleta_curso_16.gpl`](../assets/color/paleta_curso_16.gpl) (GIMP, Krita, Aseprite)

## Cómo armar una paleta

1. Definir **la cantidad** de colores (empezar con 16)
2. Elegir el **color de la oscuridad** (el negro de la paleta: casi nunca negro puro, suele ser un azul o violeta muy oscuro)
3. Armar **2 o 3 rampas largas** que compartan extremos (oscuros y claros comunes)
4. Agregar **rampas cortas** para materiales específicos (piel, vegetación, metal)
5. Verificar:
   * Que haya suficientes **valores** distintos (chequeo en grises)
   * Que haya colores **saturados** para acentos y **desaturados** para fondos
   * Que los colores se vean bien **unos al lado de otros**
6. **Probar la paleta** pintando escenas y personajes reales del juego, no solo cuadraditos

![Chequeo de valor de la paleta](../assets/color/chequeo_valor.png)

## El color en contexto

* Un color cambia según los que tiene alrededor (**contraste simultáneo**): el mismo gris se ve cálido junto a un azul y frío junto a un naranja
* **Temperatura**: cálidos avanzan, fríos retroceden → útil para separar planos (primer plano cálido y contrastado, fondo frío y desaturado)
* **Perspectiva atmosférica**: lo lejano pierde contraste y saturación y toma el color del cielo/niebla

## Color para videojuegos

* **Legibilidad primero**: el jugador debe distinguir al instante:
  * Personaje vs. fondo
  * Interactivo vs. decorativo
  * Peligroso vs. inofensivo
* Reservar colores: por ejemplo, **el rojo saturado solo para peligros** o **el amarillo solo para lo coleccionable**
* **Fondos** con menos contraste y saturación que el primer plano
* **Accesibilidad / daltonismo**:
  * No transmitir información **solo** con el color (sumar forma, ícono o animación)
  * Evitar distinguir cosas importantes solo por rojo/verde
  * Revisar con simuladores de daltonismo (filtros del sistema operativo o de herramientas como Photoshop/Krita, o webs como Coblis)

## Paletas y variantes (palette swap)

* Con modo **Indexed** o con un shader en el motor se pueden crear **variantes de color** de un mismo sprite: enemigos de distinto nivel, jugador 2, estados (envenenado, congelado)
* Ver el shader de palette swap en [Integración en motores](motores.md#shaders-útiles)

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), capítulo 3. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Negros y grises con intención

![Negro puro, negro con tinte y grises bajo luz de color](../assets/color/negros_y_grises.png)

* El **negro puro** (`#000000`) rara vez es necesario. Un violeta muy oscuro, un marrón o un azul profundo funcionan como negro y combinan mejor con el resto de la paleta
* Las **sombras** también pueden tener tinte: una pared rosada con sombra violeta apagada se ve más rica que con sombra gris
* Los **grises** son camaleones: bajo una luz de color (noche violeta, alarma roja, brillo tóxico verde) parecen del color de la luz. Mezclar dos complementarios da casi un gris, por eso sirven de puente entre colores

## Saturación, no solo tono

![Cuatro formas de mover la saturación en una rampa](../assets/color/saturacion_rampas.png)

* El hue shift crea la atmósfera; la **saturación** decide qué zona llama la atención
* Combinaciones habituales: saturación alta en los medios tonos (lo más común), luces vivas con sombras apagadas (sol fuerte) o sombras vivas con luces apagadas (materiales que absorben luz, como terciopelo)
* No hay una fórmula: lo que importa es **probar** y comparar

## Rampas cortas y colores compartidos

* La cantidad de colores de una rampa depende del **tamaño**: en un sprite de 16 px, **2 o 3** tonos alcanzan; dos tonos casi iguales no se distinguen a esa escala
* **Reutilizar** colores entre rampas mantiene la paleta chica y armónica: la sombra del pelo puede ser la misma que la de la madera
* Cuidado: si dos objetos **que se tocan** usan los mismos colores, se funden en uno solo. Se separan con un color propio (por ejemplo, pelo rojo contra una pared de tono piel)
* Cuando hay que reducir colores, se hace **por pasos**: primero unir tonos casi iguales, después compartir colores entre zonas y al final eliminar lo que casi no se ve (por ejemplo, un anti-aliasing de un color que aparece 2 veces)

## Un color principal por personaje

* Ayuda que cada personaje tenga un **color principal** (la mayor parte del cuerpo o lo más importante) y un **color secundario** que contraste y marque los detalles clave (boca, aletas, un ojo)
* Muchos personajes muy reconocibles se resumen en **2 o 3 colores**
* Un color mal elegido confunde: una nariz naranja en un murciélago puede leerse como un pico

## Ejemplos resueltos

### Ejemplo resuelto: hue shifting
![Rampa con y sin hue shift](../assets/color/rampa_hue_shift.png)
* La rampa de arriba solo cambia el valor: las sombras se ven sucias. La de abajo corre las sombras hacia el azul y las luces hacia el amarillo: más vida con la misma cantidad de colores

### Ejemplo resuelto: la misma escena con tres paletas
![Día, atardecer y noche](../ejercicios/resultados/color/ej3/dia_tarde_noche.png)
* El dibujo es idéntico; solo cambia la paleta. De noche los valores se comprimen hacia lo oscuro, pero la ventana conserva el valor más alto y sigue siendo el punto de atención

### Ejemplo resuelto: accesibilidad
![Simulación de deuteranopia](../ejercicios/resultados/color/ej4/daltonismo_lava_pasto.png)
* Lava roja y pasto verde con el **mismo valor**: con deuteranopia se vuelven iguales. Separando los valores, se distinguen en cualquier caso

### Contraejemplo
* Una paleta de 16 colores elegidos uno por uno, sin rampas: no alcanza para sombrear ningún material sin "inventar" colores nuevos

## Errores frecuentes
* Elegir colores sin revisar el valor (todo se ve igual en grises)
* Rampas "planas" que solo cambian el brillo
* Demasiados colores sin función
* Información transmitida solo por color (rojo/verde)

## Actividades prácticas
* [Ejercicios de PA05](../ejercicios/consignas/color/README.md) · [Resoluciones](../ejercicios/resultados/color/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Rampas con valores escalonados y hue shift justificado
* Paleta con función clara de cada color
* Chequeo en escala de grises
* Consideración de daltonismo
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019). Referencia de la sección de profundización de esta materia
* [Lospec — Palette List](https://lospec.com/palette-list)
* [Slynyrd — Pixelblog: paletas y hue shifting](https://www.slynyrd.com/blog)
* [Coblis — simulador de daltonismo](https://www.color-blindness.com/coblis-color-blindness-simulator/)
* Libro: *Color and Light* — James Gurney
* Libro: *Interaction of Color* — Josef Albers

## Autoevaluación
1. ¿Qué es el hue shifting y por qué se usa?
2. ¿Cuántos colores suele tener una rampa?
3. ¿Por qué el color más oscuro de una paleta rara vez es negro puro?
4. Dá dos estrategias de color para separar personaje y fondo.
5. ¿Qué cuidados de accesibilidad tenés que tener con el color?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Es cambiar el **tono** (además del valor) a lo largo de una rampa: sombras hacia fríos o violetas, luces hacia cálidos. Se usa porque así se comporta la luz real y porque da más riqueza con los mismos colores.
2. Entre **3 y 6** colores, según el tamaño del sprite y el material.
3. Porque el negro puro endurece la imagen y no tiene tono. Un azul o violeta muy oscuro funciona como "negro" y combina con las rampas.
4. Separar por **valor** (personaje claro sobre fondo oscuro o al revés) y por **saturación** (personaje saturado sobre fondo desaturado). También: temperatura (cálido sobre frío) y contorno.
5. No depender solo del color para la información de juego (sumar forma, valor, animación o íconos), separar en valor los pares rojo-verde y azul-verde, y probar la paleta con simuladores de daltonismo.

</details>
