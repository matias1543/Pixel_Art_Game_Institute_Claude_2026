# PA10 — Tilesets y entornos

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Arte 2D (entornos) · **Clases:** 4 · **Correlativas:** PA06
>
> **Objetivos de aprendizaje**
> * Crear tiles que se repitan sin costuras
> * Construir tilesets con autotiling
> * Diseñar fondos por capas con parallax
> * Garantizar la legibilidad del nivel
>
> **Conocimientos previos:** PA06
>
> **Nota del departamento:** Esta materia se cruza con Game Design GD14 (level design): un tileset se diseña para que el nivel **comunique**, no solo para que se vea bien

> 🎬 **Video de la clase:** [Tilesets y entornos, con Pixi (1:03)](../videos/PA10_tilesets_y_entornos.mp4) · verlo antes o después de leer

## ¿Qué es un tileset?

* Un **tile** es un bloque cuadrado (8×8, 16×16, 32×32…) que se repite para construir el escenario
* Un **tileset** es el conjunto de tiles de un tipo de terreno o zona
* Un **tilemap** es el nivel armado con esos tiles
* Ventajas: memoria y producción eficientes, niveles fáciles de editar, colisiones simples

## Tamaño de tile

* **16×16** es el más usado. 8×8 para estilos muy retro; 32×32 para más detalle
* El tile define la grilla de todo el juego: altura del personaje, de las plataformas, del salto
* Relación típica: personaje de 1 a 2 tiles de alto

## Tiles que se repiten sin costuras (seamless)

* Un tile es **seamless** cuando sus bordes calzan con copias de sí mismo
* Técnica en Aseprite: *View > Tiled Mode* (dibujar viendo el tile repetido alrededor) o usar una capa de tilemap
* Evitar elementos llamativos en el tile base: **se nota la repetición**. Los detalles se ponen en **tiles de variación** o como **decoración** aparte

## Tileset de plataforma básico

* El esquema mínimo es un **3×3**: esquinas, bordes y centro

![Tileset 3x3 de plataforma](../assets/tiles/plataforma_3x3.png)

* Se completa con:
  * Plataformas de 1 tile de ancho / alto
  * Esquinas interiores (cuando dos bloques se unen en L)
  * Pendientes (si el juego las soporta)
  * Variaciones del centro y del borde superior
  * Bordes que se apoyan contra otros materiales

## Autotiling

* El **autotiling** elige automáticamente el tile correcto según los vecinos. Los sistemas más usados:

| Sistema | Tiles | Descripción |
|---|---|---|
| **Wang 2-corner** | 16 | Cada esquina es "terreno A" o "terreno B". Ideal para transiciones entre dos terrenos (pasto/tierra) |
| **Wang 2-edge** | 16 | Cada lado conecta o no. Ideal para caminos, cables, cañerías |
| **Blob (47)** | 47 | Combina esquinas y lados. Cubre todas las combinaciones de un terreno con bordes y esquinas interiores |
| **Plantilla de RPG Maker (A2)** | Se arma a partir de partes | Un formato muy difundido en ese motor |

![Plantilla 2-corner de 16 tiles](../assets/tiles/autotile_2corner_16.png)

* En la plantilla, cada tile indica qué esquinas tienen pasto (bits NO, NE, SO, SE)
* Implementación en motores:
  * **Godot**: *TileSet > Terrains* (modos *Match Corners and Sides*, *Match Corners*, *Match Sides*)
  * **Unity**: **Rule Tile** (paquete *2D Tilemap Extras*)
  * **LDtk / Tiled**: reglas de autotile y *Wang sets*

## Escenarios por capas

* **Capas de profundidad**:
  * **Fondo lejano** (cielo, montañas): desaturado, poco contraste, sin contorno
  * **Fondo medio** (árboles, edificios)
  * **Capa de juego** (donde está el personaje): máximo contraste y claridad
  * **Primer plano** (*foreground*): elementos que pasan por delante, oscuros o desenfocados por diseño, sin tapar la acción
* **Parallax**: cada capa se mueve a distinta velocidad con la cámara (las lejanas más lento)
* Los fondos de parallax suelen ser **tiras horizontales repetibles**

## Legibilidad del nivel

* El jugador tiene que saber **al instante**:
  * Qué es sólido y qué no
  * Qué es peligroso (pinchos, ácido, lava)
  * Qué es interactivo (palancas, puertas, cofres)
* Técnicas:
  * Bordes y contornos claros en lo sólido; fondos sin contorno
  * Valor: capa de juego con más contraste que el fondo
  * Colores reservados para peligros e interactivos
  * Decoración que **no** parece plataforma

## Decoración y props

* Árboles, rocas, carteles, pasto, muebles: **props** independientes de la grilla
* Rompen la repetición de los tiles
* Agrupar props para crear "momentos" visuales en el nivel

## Iluminación y atmósfera

* Definir la **luz de la zona**: hora del día, clima, fuente (sol, antorchas, cristales)
* Cambiar la **paleta por zona** (bosque verde frío, desierto cálido, cueva violeta)
* Elementos animados que dan vida: agua, antorchas, pasto con viento, partículas en el aire
* Luces dinámicas 2D en el motor (con cuidado de no romper la estética)

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), capítulo 9. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Tres formas de paralaje

* **Capas a distintas velocidades**: lo cercano se mueve rápido y lo lejano despacio; el cielo, el sol o las montañas muy lejanas casi no se mueven
* **Por líneas**: cada fila de píxeles del fondo se desplaza a una velocidad distinta (con código), y el suelo parece tener perspectiva. Muy usado en pisos y en agua
* **Capas que se estiran**: un mismo fondo se estira o comprime a medida que la cámara sube y baja, para mostrar más de un lado
* El paralaje también sirve en vistas desde arriba (por ejemplo, nubes que pasan por encima del mapa)

## Ejemplos resueltos

### Ejemplo resuelto: tile repetible
![Pasto repetible](../ejercicios/resultados/tiles/ej1/pasto_repetible.png)
* El tile base no tiene ningún elemento que llame la atención; la variación (una flor) aparece una vez cada muchos tiles. Repetido 3×3, no se ve la grilla

### Ejemplo resuelto: elegir el tile en un 2-corner
* Esquinas numeradas como bits: NO = 1, NE = 2, SO = 4, SE = 8. Un tile con pasto en NO y NE (arriba) es 1 + 2 = **3**; con pasto en todas menos SE es 1 + 2 + 4 = **7**. Ver la [plantilla](../assets/tiles/autotile_2corner_16.png)

### Ejemplo en un juego
* En *Celeste*, el fondo tiene mucho menos contraste que las plataformas: el jugador nunca duda dónde puede pisar

### Contraejemplo
* Una piedra grande en el tile base de pasto: al repetirse, forma una grilla de piedras que delata los tiles

## Errores frecuentes
* Tiles con elementos llamativos que delatan la repetición
* Fondos más contrastados que la capa de juego
* Decoración que parece plataforma
* Tilesets incompletos que obligan a soluciones raras en el nivel

## Actividades prácticas
* [Ejercicios de PA10](../ejercicios/consignas/tiles/README.md) · [Resoluciones](../ejercicios/resultados/tiles/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Tiles seamless y set completo
* Autotiling funcionando en el motor
* Jerarquía de capas por contraste y saturación
* Sólido, peligroso e interactivo distinguibles
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019). Referencia de la sección de profundización de esta materia
* [Slynyrd — Pixelblog: tiles y entornos](https://www.slynyrd.com/blog)
* [Boris the Brave — Classification of Tilesets (autotiling)](https://www.boristhebrave.com/2021/11/14/classification-of-tilesets/)
* [Godot — Using TileSets / Terrains](https://docs.godotengine.org/en/stable/tutorials/2d/using_tilesets.html)
* [Unity — 2D Tilemap Extras (Rule Tile)](https://docs.unity3d.com/Packages/com.unity.2d.tilemap.extras@latest)

## Autoevaluación
1. ¿Qué diferencia hay entre tile, tileset y tilemap?
2. ¿Por qué no conviene poner un elemento llamativo en el tile base?
3. ¿Cuántos tiles tiene un set Wang 2-corner? ¿Y un blob completo?
4. ¿Qué características tiene un fondo lejano respecto de la capa de juego?
5. Nombrá tres técnicas para que el jugador distinga lo sólido de lo decorativo.

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. **Tile**: una pieza (por ejemplo, 16×16). **Tileset**: el conjunto de piezas de un entorno. **Tilemap**: el mapa armado con esas piezas.
2. Porque se repite en todo el mapa y forma una grilla visible que delata los tiles. Los elementos llamativos van en variaciones de uso poco frecuente.
3. Wang 2-corner: **16** tiles. Blob completo: **47**.
4. Menos contraste, menos saturación, colores más cercanos al del cielo, sin contorno y menos detalle; se mueve más lento (parallax).
5. Borde superior claro en lo sólido, contorno en lo sólido y no en el fondo, y menor contraste y saturación en lo decorativo. (También: sombras de contacto y un color reservado para lo interactivo.)

</details>
