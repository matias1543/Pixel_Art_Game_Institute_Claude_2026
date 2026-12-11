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
