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
* Libro: *Pixel Logic* — Michael Azzi (capítulos de líneas, jaggies y clusters)

## Autoevaluación
1. ¿Qué es un "doble" y cómo se evita en Aseprite?
2. ¿Qué patrón de segmentos tiene una línea de pendiente 1:2?
3. ¿Por qué la secuencia 4-1-3-1 se ve mal en una curva?
4. ¿Qué es el selout?
5. ¿Qué es un píxel huérfano y cuándo es válido usarlo?
