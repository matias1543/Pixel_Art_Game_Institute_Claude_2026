# PA04 — Líneas y formas

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Pixel Art · **Clases:** 2 · **Correlativas:** PA01, PA03
>
> **Objetivos de aprendizaje**
> * Dibujar líneas y curvas limpias en la grilla
> * Elegir tipos de contorno según el objetivo
> * Leer y construir imágenes por clusters
> * Detectar y corregir errores de píxel
>
> **Conocimientos previos:** PA01, PA03

> 🎬 **Video de la clase:** [Líneas y formas, con Pixi (1:35)](../videos/PA04_lineas_y_formas.mp4) · verlo antes o después de leer
>
> 📘 **Lecciones guiadas:** [clase 10](../lecciones/clase-10.md) · [clase 11](../lecciones/clase-11.md) · paso a paso, con prácticas cortas

## El píxel como unidad

* En pixel art no hay trazos "finos" ni "gruesos" intermedios: el trazo mínimo es **1 píxel**
* Cada píxel puede tocar a sus vecinos de dos maneras:
  * **Por los lados** (conexión ortogonal, 4 vecinos)
  * **Por las esquinas** (conexión diagonal, 8 vecinos)
* La regla general de los contornos de 1 píxel: **conectar por las esquinas** y no por los lados, para que la línea se vea del mismo grosor

## Pixel perfect

* Al dibujar a mano alzada aparecen "dobles": píxeles que forman una **L** en las esquinas y engordan la línea
* Una línea **pixel perfect** no tiene esos dobles

![Línea con dobles vs. pixel perfect](../assets/lineas/pixel_perfect.png)

* En Aseprite: activar **Pixel-perfect** en la barra del lápiz
* Excepción: a veces se agrega un doble **a propósito** para dar peso o cerrar una forma

## Jaggies

* **Jaggies** (dientes de sierra) son escalones irregulares en una línea, que la hacen ver "rota"
* Una línea recta en pixel art se ve limpia cuando sus segmentos siguen un **patrón constante**:

| Pendiente | Patrón de segmentos |
|---|---|
| 1:1 (45°) | 1-1-1-1… |
| 1:2 | 2-2-2-2… |
| 1:3 | 3-3-3-3… |
| 2:3 | 1-2-1-2… (patrón alternado, también es regular) |

![Jaggies vs. patrón constante](../assets/lineas/jaggies.png)

* Las líneas con patrones "lindos" (1:1, 1:2, 1:3, 1:4) se leen mejor. Si podés elegir el ángulo, elegí uno de esos

## Curvas

* Una curva limpia se arma con segmentos que **crecen o decrecen de forma progresiva**: 4-2-1-1-2-4, 3-2-1, 5-3-2-1…
* Si la progresión salta (4-1-3-1), aparece una "abolladura"

![Curva irregular vs. curva con progresión](../assets/lineas/curvas.png)

* Consejos:
  * Dibujar primero la curva a mano y luego **corregir** los segmentos
  * Evitar segmentos iguales seguidos dentro de una curva (se ven como rectas)
  * Las curvas chicas se simplifican mucho: un círculo de 5×5 tiene casi nada de curva

## Contornos (outlines)

* El contorno ayuda a separar el sprite del fondo. Opciones:

| Tipo | Descripción | Cuándo usarlo |
|---|---|---|
| **Negro / muy oscuro** | Contorno uniforme | Máxima legibilidad, estética "retro" o cartoon |
| **Selout** (*selective outlining*) | El contorno toma el color oscuro de la zona que bordea, y se aclara del lado de la luz | Más integrado, más "pintado" |
| **De color** | Contorno de un tono oscuro saturado (no negro) | Estilos cálidos, suaviza |
| **Interno** | Líneas que separan partes dentro del sprite | Definir brazos sobre el cuerpo, ropa |
| **Sin contorno** | La forma se define solo por contraste de color | Estilos pictóricos, fondos |

* **Fondos sin contorno** y **personajes con contorno** es una forma clásica de separar lo jugable de lo decorativo

## Clusters

* Un **cluster** es un grupo de píxeles del mismo color que forman una mancha
* El pixel art se "lee" por clusters, no por píxeles sueltos
* Reglas:
  * Clusters con **formas intencionales** (que describan volumen, textura o dirección)
  * Evitar clusters de tamaño y forma **todos iguales** (se ve como ruido o patrón mecánico)
* **Píxeles huérfanos** (*orphan pixels*): un píxel solo de un color, sin vecinos iguales. Casi siempre es ruido; usarlos solo como brillos o detalles deliberados

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), capítulos 1 y 7. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Cinco familias de contorno

![Cinco contornos sobre fondo oscuro](../assets/lineas/contornos_fondo_oscuro.png)
![Los mismos sobre fondo claro](../assets/lineas/contornos_fondo_claro.png)

* **Sin contorno**: la forma se define por contraste de color. Igual hay que limpiar los jaggies de los bordes
* **Negro también por dentro** (*black inline*): el negro marca el borde y las divisiones internas. Fue muy útil con pocos colores; hoy tiende a "embarrar" sprites chicos
* **Negro solo afuera**: el contorno exterior es negro y las divisiones internas se hacen con color. Se despega bien de cualquier fondo; es el más común en juegos actuales
* **De color**: cada zona tiene un contorno del tono más oscuro de su propio color
* **Selectivo** (*selout*): el contorno se aclara del lado de la luz. Se integra muy bien con fondos oscuros, pero se pierde sobre fondos claros o mezclados. Si el sprite va a cruzar fondos de todo tipo, conviene un selectivo "más completo" o directamente otro tipo
* Cuanto **más grueso** el contorno, **más anti-aliasing** va a necesitar para no verse tosco

## Formas, no trazos

* El pixel art se lee por **formas** (grupos de píxeles del mismo color), no por líneas sueltas. Ayuda pensar cada cluster como una pieza que encaja con las vecinas
* Una línea que no describe nada (ni volumen, ni material, ni dirección) es una **línea perezosa**: está "por estar". Antes de poner una línea, preguntate qué cuenta
* Truco para detectar jaggies: imaginá (o dibujá en otra capa) una **curva vectorial** encima de tu línea; los píxeles que se alejan de la curva son los que hay que corregir

## Ejemplos resueltos

### Ejemplo resuelto: pendientes limpias
![Pendientes](../ejercicios/resultados/lineas/ej1/pendientes.png)
* Cada pendiente repite **el mismo** patrón de escalones (1:2 = dos píxeles por escalón). La línea roja mezcla escalones de 3, 1, 2 y 4: se ve temblorosa

### Ejemplo resuelto: limpiar un contorno
![Limpieza](../ejercicios/resultados/lineas/ej4/limpieza.png)
* En rojo, los errores: dobles en las diagonales, espigas que sobresalen y un píxel huérfano. Después: contorno de 1 px con segmentos que se achican hacia la diagonal y crecen después

### Ejemplo: el mismo objeto con 4 contornos
![Manzanas sobre fondo oscuro](../ejercicios/resultados/lineas/ej3/manzanas_fondo_oscuro.png)
* Sobre fondo oscuro, el contorno negro se funde con el fondo y el selout queda integrado; sobre fondo claro pasa lo contrario ([ver](../ejercicios/resultados/lineas/ej3/manzanas_fondo_claro.png))

### Contraejemplo
* Una curva con segmentos 4-1-3-1: el escalón de 1 entre dos largos se ve como un "diente". La progresión correcta es 4-3-2-1

## Errores frecuentes

* **Pillow shading**: sombrear desde el borde hacia el centro, sin una fuente de luz (ver [Luz, volumen y texturas](luz-volumen.md#pillow-shading))
* **Banding**: líneas de color paralelas del mismo ancho que siguen el contorno y forman "escalones" visibles
* **Ruido**: demasiados píxeles sueltos de colores distintos
* **Contornos dobles** y grosores inconsistentes
* **Detalle sin jerarquía**: todo igual de detallado

## Actividades prácticas
* [Ejercicios de PA04](../ejercicios/consignas/lineas/README.md) · [Resoluciones](../ejercicios/resultados/lineas/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Líneas sin dobles ni jaggies no intencionales
* Curvas con progresión de segmentos
* Contornos coherentes con el estilo elegido
* Clusters intencionales, sin píxeles huérfanos
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [Pedro Medeiros (Saint11) — tutoriales sobre líneas y curvas](https://saint11.art/blog/pixel-art-tutorials/)
* [Lospec — Pixel Art Tutorials (filtrar por "lines")](https://lospec.com/pixel-art-tutorials)
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019): capítulos de arte de línea, anti-aliasing y limpieza

## Autoevaluación
1. ¿Qué es un "doble" y cómo se evita en Aseprite?
2. ¿Qué patrón de segmentos tiene una línea de pendiente 1:2?
3. ¿Por qué la secuencia 4-1-3-1 se ve mal en una curva?
4. ¿Qué es el selout?
5. ¿Qué es un píxel huérfano y cuándo es válido usarlo?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Un píxel que forma una "L" en una línea diagonal o curva (toca a sus vecinos por el costado y por arriba a la vez), y hace que la línea se vea gruesa en ese punto. En Aseprite se evita con la casilla **Pixel-perfect** del lápiz.
2. Escalones de **2 píxeles**: 2, 2, 2... (dos horizontales por cada uno vertical).
3. Porque los segmentos no cambian de forma progresiva: después de uno largo viene uno de 1, después otro largo. La curva se ve abollada. Tiene que ser una progresión (4-3-2-1 o 3-2-1-1).
4. Un contorno que en lugar de un solo color usa el **tono oscuro de cada zona** que bordea (y se aclara del lado de la luz). Integra el sprite con el fondo.
5. Un píxel aislado, sin vecinos de su mismo color. Casi siempre se lee como ruido; es válido cuando es un **detalle intencional**: un brillo, un ojo, una chispa.

</details>
