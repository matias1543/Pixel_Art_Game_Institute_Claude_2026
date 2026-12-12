# PA02 — Introducción al pixel art

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Pixel Art · **Clases:** 2 · **Correlativas:** PA00
>
> **Objetivos de aprendizaje**
> * Definir qué es el pixel art y qué no
> * Ubicar su historia y sus estilos
> * Elegir resolución base y escala entera para un juego
>
> **Conocimientos previos:** Ninguno

> 🎬 **Video de la clase:** [Introducción al pixel art, con Pixi (2:27)](../videos/PA02_introduccion_al_pixel_art.mp4) · verlo antes o después de leer
>
> 📘 **Lecciones guiadas:** [clase 6](../lecciones/clase-06.md) · [clase 7](../lecciones/clase-07.md) · paso a paso, con prácticas cortas

## ¿Qué es el pixel art?

* El **pixel art** es una forma de arte digital donde la imagen se construye **píxel por píxel**, con control deliberado de cada uno
* No es "cualquier imagen de baja resolución": una foto achicada no es pixel art. Lo que lo define es la **intención** sobre cada píxel y una paleta controlada
* Características:
  * Resolución baja y fija
  * **Paleta limitada** de colores elegidos
  * Bordes nítidos: sin desenfoque ni interpolación
  * Se muestra ampliado con **escala entera** (cada píxel se convierte en un cuadrado de 2×2, 3×3, 4×4…)
* Hoy es una **elección estética**, no una limitación técnica: juegos como *Celeste*, *Stardew Valley*, *Dead Cells*, *Eastward*, *Blasphemous*, *Owlboy*, *Sea of Stars* o *Terraria* lo usan por su claridad, su encanto y su costo de producción manejable

## Historia breve

* **Década de 1970–80: arcade y primeras consolas**. Cada píxel costaba memoria. El arte nacía de las restricciones del hardware
* **8 bits** (NES / Famicom, Master System, Commodore 64, ZX Spectrum, MSX):
  * NES: resolución de 256×240, una paleta del sistema de unas 54 colores utilizables
  * Los sprites del NES se arman con piezas de **8×8** píxeles; cada sprite usa **3 colores + transparente**, y hay límite de sprites por línea (por eso los famosos parpadeos)
  * Game Boy (1989): 160×144 y **4 tonos** de gris/verde
* **16 bits** (Super Nintendo, Mega Drive / Genesis, PC Engine, Neo Geo):
  * SNES: 256×224 con colores elegidos de una paleta de 32.768
  * Mega Drive: 320×224, cuatro paletas de 16 colores (incluyendo transparencia) en pantalla
  * Época dorada del sprite: *Chrono Trigger*, *Super Metroid*, *Street Fighter II*, *Metal Slug* (Neo Geo)
* **PC**: VGA (320×200, 256 colores) — aventuras gráficas como las de LucasArts y Sierra
* **Portátiles** (GBA, Nintendo DS): el pixel art siguió vivo cuando las consolas de sobremesa pasaron al 3D
* **2008 en adelante: renacimiento indie**. *Cave Story*, *Braid*, *Fez*, *Super Meat Boy*, *Shovel Knight*, *Undertale*, *Celeste*… el pixel art se convierte en un lenguaje propio
* **Consolas de fantasía** (PICO-8: 128×128 y 16 colores) y **game jams**: la restricción como herramienta creativa

## Estilos

| Estilo | Características | Ejemplos |
|---|---|---|
| **1-bit y paletas mínimas** | Dos colores, o dos más uno de acento | *Minit*, *Downwell* |
| **"8-bit"** | Resoluciones muy bajas, pocas tintas, sprites de 8–16 px | *Shovel Knight*, *Celeste* |
| **"16-bit"** | Sprites de 32–64 px, sombreado detallado, más colores | *Sea of Stars*, *Chained Echoes* |
| **Hi-bit / HD pixel art** | Pixel art moderno con muchos colores, iluminación, partículas y efectos | *Eastward*, *Blasphemous*, *Owlboy* |
| **Isométrico** | Proyección 2:1 para simular 3D | *Into the Breach* |
| **Mixto (2D-HD)** | Sprites pixel sobre escenarios 3D | *Octopath Traveler*, *Triangle Strategy* |

* "8-bit" y "16-bit" se usan como **etiquetas estéticas**: casi ningún juego moderno respeta las limitaciones reales del hardware

## Resolución y escala

* La decisión más importante del proyecto: **¿cuál es la resolución base del juego?**
* Se elige una resolución interna y se escala con un **número entero** a la pantalla:

| Resolución base | Escala a 1920×1080 | Uso típico |
|---|---|---|
| 320×180 | ×6 | Pixel art muy "retro", sprites de 16 px |
| 384×216 | ×5 | Intermedio |
| 480×270 | ×4 | Sprites de 24–32 px |
| 640×360 | ×3 | Pixel art con más detalle, sprites de 32–64 px |
| 960×540 | ×2 | Hi-bit, mucho detalle |

* 1280×720 (HD) también se cubre con escala entera desde 320×180 (×4) y 640×360 (×2)
* **Escala entera**: cada píxel ocupa exactamente N×N píxeles de pantalla. Si la escala no es entera, algunos píxeles se ven más anchos que otros

![Escalado entero vs. no entero vs. filtrado](../assets/motores/escalado.png)

* **Regla de oro**: todo el juego (personajes, fondos, UI) a la **misma escala**. Mezclar píxeles de distinto tamaño (*mixels*) rompe la coherencia (salvo que sea una decisión de estilo deliberada)

## Ventajas y desafíos

* **Ventajas**: legibilidad, identidad fuerte, archivos livianos, producción por una sola persona o equipos chicos, animación expresiva con pocos cuadros
* **Desafíos**:
  * Cada píxel tiene que justificar su lugar
  * La animación se hace cuadro por cuadro (no hay interpolación automática)
  * Mantener la **coherencia de estilo** entre muchas personas y muchos assets
  * Rotaciones y escalados en tiempo real rompen la grilla

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), prólogo. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Píxeles con intención: lo que no es pixel art

* El pixel art se suele confundir con otras imágenes que **también tienen bordes duros**:
  * **Arte con alias** (*aliased art*): cualquier dibujo hecho con herramientas sin suavizado. Puede estar hecho a mano alzada, con presión del lápiz y a mucho zoom, sin decidir píxel por píxel
  * **Oekaki** y **arte binario**: estilos de dibujo digital con pincel duro, a veces grandes y con muchos colores
* La diferencia no está en cómo se ve de lejos, sino en el **control**: en pixel art cada píxel se puede justificar. Por eso los filtros y las herramientas automáticas se usan poco
* Una manera útil de pensarlo: el pixel art se parece a la **escultura en 2D**. Se arranca con una masa (silueta o boceto) y se **cincela** quitando y agregando píxeles

## ¿De qué tamaño es el lienzo?

* Se decide **al principio**, porque redimensionar pixel art sin romperlo es casi imposible
* Para personajes jugables, conviene mirar la **proporción entre el sprite y la pantalla**:
  * Un personaje que ocupa mucho alto de pantalla (por ejemplo, 16 px en una pantalla de 144 px de alto, ≈ 11 %) se ve bien pero deja poco nivel a la vista
  * Uno chico (16 px en 360 px, ≈ 4 %) deja ver mucho nivel pero cuesta leer sus gestos
* Si hay que cambiar el tamaño, **siempre con números enteros** (×2, ×3; nunca ×1,5) y **nunca** mezclar tamaños de píxel en una misma imagen

## Cómo se hacían los sprites antes

* En los años 80 y 90 muchos estudios dibujaban los sprites en **papel cuadriculado**, los apoyaban sobre una **tableta digitalizadora** y los copiaban píxel a píxel con un disco con mira (un "mouse" de precisión)
* Otros trabajaban directo en la computadora con mouse y teclado, como se sigue haciendo hoy
* La lección sigue vigente: **la herramienta no define al artista**. Se puede hacer buen pixel art con un mouse y un programa gratuito

## Ejemplos resueltos

### Ejemplo resuelto: elegir la resolución base
**Problema:** un juego de plataformas con personajes de 16 px que se va a jugar en monitores de 1080p.
1. Probamos 320×180: 1920 / 320 = **6** y 1080 / 180 = **6** → escala ×6 exacta, sin bordes
2. El personaje ocupa 16 / 180 ≈ **9 %** de la altura: se ve bien y deja ver el nivel
3. Verificamos otras pantallas: 1280×720 → ×4; 2560×1440 → ×8; 3840×2160 → ×12. Todas exactas
4. **Respuesta:** 320×180 con escala ×6 a 1080p

### Ejemplo en un juego
* *Celeste* trabaja a 320×180 y Madeline mide unos 8×11 px: un personaje muy chico en una pantalla grande, que hace sentir la montaña enorme. La resolución también es una decisión expresiva

### Contraejemplo: mixels
* Un juego con el personaje dibujado a escala ×1 y los fondos a escala ×2 (cada "píxel" del fondo mide 2×2): los píxeles tienen tamaños distintos y la imagen pierde coherencia. Ver también [escalado no entero](../assets/motores/escalado.png)

## Errores frecuentes
* Confundir "baja resolución" con pixel art
* Elegir la resolución base por gusto, sin pensar en el tamaño de personajes y tiles
* Mezclar píxeles de distinto tamaño (mixels) sin intención

## Actividades prácticas
* [Ejercicios de PA02](../ejercicios/consignas/introduccion/README.md) · [Resoluciones](../ejercicios/resultados/introduccion/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Uso correcto de los conceptos (escala entera, resolución base, estilos)
* Análisis de juegos con datos observados (no supuestos)
* Cálculos de escala correctos
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [Lospec — tutoriales y paletas](https://lospec.com/)
* [Pedro Medeiros (Saint11) — tutoriales de pixel art](https://saint11.art/blog/pixel-art-tutorials/)
* [Slynyrd — Pixelblog](https://www.slynyrd.com/blog)
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019)
* Para estudiar referentes: buscar el trabajo y las entrevistas de artistas como Paul Robertson, Arne Niklas Jansson o Pedro Medeiros

## Autoevaluación
1. ¿Por qué una foto reducida no es pixel art?
2. ¿Cuántos colores tenía un sprite del NES (sin contar transparencia)?
3. ¿Qué resolución base elegirías para un juego con personajes de 16 px que se juegue a 1080p? ¿Con qué escala?
4. ¿Qué son los mixels y por qué conviene evitarlos?
5. Nombrá 3 juegos modernos en pixel art y describí el estilo de cada uno.

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Porque el pixel art es una decisión sobre **cada píxel** con una **paleta controlada**. Una foto reducida tiene cientos de colores mezclados por el algoritmo, bordes borrosos y ningún criterio de forma.
2. **3 colores** más la transparencia por sprite (por paleta de sprite).
3. **320×180** con escala **×6** (1920 / 320 = 6 y 1080 / 180 = 6): el personaje de 16 px ocupa cerca del 9 % de la altura.
4. Son píxeles de **distinto tamaño** en la misma imagen (por ejemplo, un sprite escalado ×2 junto a otro ×1). Rompen la coherencia visual; solo se aceptan si son una decisión de estilo deliberada.
5. Respuesta abierta. Ejemplo: *Celeste* (sprites mínimos y expresivos, mucho efecto), *Shovel Knight* (estética NES con más libertad), *Eastward* (hi-bit, iluminación y fondos muy detallados).

</details>
