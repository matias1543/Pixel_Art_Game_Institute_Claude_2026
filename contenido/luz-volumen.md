# PA06 — Luz, volumen y texturas

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Pixel Art (con el Profesor de Teoría del Color y Composición) · **Clases:** 3 · **Correlativas:** PA04, PA05
>
> **Objetivos de aprendizaje**
> * Sombrear formas con una fuente de luz definida
> * Representar materiales con pocos colores
> * Usar dithering y anti-aliasing con criterio
>
> **Conocimientos previos:** PA04, PA05

## Sombrear con una fuente de luz

* Definir **de dónde viene la luz** antes de sombrear. La convención más usada en juegos: **arriba a la izquierda** o **arriba al frente**
* Proceso:
  1. Color base plano en toda la forma
  2. **Sombra propia**: la mitad que no mira a la luz (pensar la forma en 3D)
  3. **Medios tonos** en la transición (el terminador)
  4. **Luces** donde la superficie mira directo a la fuente
  5. **Brillos** (*highlights*) puntuales en materiales que reflejan
  6. **Luz rebotada** opcional en la sombra, más oscura que cualquier luz directa
  7. **Oclusión ambiental**: oscurecer donde las formas se tocan
* Pensar **en planos**: incluso una forma redonda se sombrea como si tuviera caras (más fácil de controlar con pocos colores)

## Pillow shading

* Error clásico: sombrear **desde el borde hacia el centro**, siguiendo el contorno, como si la luz viniera "del frente y de todos lados"
* Resultado: la forma parece una almohada inflada y plana

![Pillow shading vs. luz direccional](../assets/luz/pillow_shading.png)

* Solución: elegir una dirección de luz y sombrear la forma **como volumen**, no como silueta

## Banding

* Bandas de colores que siguen el contorno con el mismo ancho, formando "escalones" paralelos
* Aparece mucho en el pillow shading y en degradados
* Solución: variar el ancho de las bandas, cortarlas con clusters de forma interesante, usar dithering o reducir la cantidad de tonos

## Materiales

| Material | Claves |
|---|---|
| **Piel** | Rampa cálida, sombras hacia rojo/violeta, poco contraste, brillos suaves |
| **Metal** | Contraste muy alto, brillos fuertes y duros, reflejos del entorno, sombras casi negras |
| **Oro** | Metal con rampa de marrón oscuro → amarillo → casi blanco |
| **Madera** | Vetas siguiendo la forma, rampas marrones desaturadas, poco brillo |
| **Piedra** | Formas angulares, grietas, clusters irregulares, desaturada |
| **Tela** | Pliegues que siguen la gravedad y la tensión, brillos suaves (salvo seda/cuero) |
| **Vidrio / cristal** | Transparencia (se ve el fondo), brillos duros, bordes claros, refracción |
| **Agua** | Reflejos, color del cielo, transparencia en la orilla, animación |
| **Pelo** | Agrupar en mechones (clusters), brillo en banda (anillo de luz) |
| **Vegetación** | Agrupar hojas en masas, luz arriba y sombra abajo de cada masa |

## Texturas

* La textura se sugiere, no se copia píxel por píxel:
  * Usar **clusters** que respeten el volumen (las texturas también reciben luz y sombra)
  * **Más textura en la luz, menos en la sombra** (en la sombra se pierde el detalle)
  * Evitar el **ruido**: píxeles sueltos al azar no son textura
* En tiles repetibles, la textura no debe tener elementos que llamen la atención (se nota la repetición)

## Dithering

* El **dithering** alterna píxeles de dos colores para simular un tercero o una transición
* Patrones:
  * **Ajedrez (50 %)**: el más común
  * **Ordenado (Bayer)**: patrones regulares de 25 %, 12,5 %, etc.
  * **Por clusters / irregular**: más orgánico, para texturas

![Patrones de dithering](../assets/luz/dithering_patrones.png)

![Gradiente con banding vs. con dithering](../assets/luz/dithering_gradiente.png)

* **Cuándo sí**:
  * Gradientes grandes (cielos, fondos)
  * Texturas ásperas (piedra, tierra, telas rugosas)
  * Estilos con paletas muy limitadas (1-bit, Game Boy)
* **Cuándo no**:
  * En sprites chicos que se mueven (genera "parpadeo" visual)
  * Para tapar falta de decisiones de forma
  * Entre colores con mucho contraste (se ve como ruido)
* Herramientas: Aseprite tiene degradados con dithering (herramienta *Gradient* con *matriz de dithering*)

## Anti-aliasing manual

* El **anti-aliasing (AA)** suaviza los escalones de líneas y curvas colocando **colores intermedios** entre la línea y el fondo
* En pixel art se hace **a mano**, con colores de la paleta

![Sin y con anti-aliasing manual](../assets/luz/antialiasing.png)

* Reglas:
  * El píxel de AA va en el **escalón**, en el lado "de adentro" de la curva
  * Cuanto más largo el segmento, **más largo** el AA
  * Usar AA **con moderación**: demasiado AA vuelve la imagen borrosa
  * **No** usar AA en el borde exterior de un sprite que se moverá sobre fondos distintos (el color intermedio no combina con todos los fondos). Usarlo en líneas **internas**
* El AA se usa cada vez menos en sprites de 16–32 px y más en arte grande o ilustración

## Sub-píxeles

* Con colores intermedios se puede sugerir **detalle menor que un píxel**: una línea que "parece" de medio píxel, un movimiento de medio píxel en animación
* Se usa en animación (ver [Animación](animacion.md#animación-sub-píxel)) y en detalles finos

## Errores frecuentes
* Pillow shading
* Banding
* Ruido en lugar de textura
* Dithering y anti-aliasing usados en todos lados "porque quedan lindos"

## Actividades prácticas
* [Ejercicios de PA06](../ejercicios/consignas/luz/README.md) · [Resoluciones](../ejercicios/resultados/luz/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Luz coherente que define el volumen
* Materiales distinguibles
* Dithering y AA justificados donde se usan
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [Pedro Medeiros (Saint11) — tutoriales de materiales y sombreado](https://saint11.art/blog/pixel-art-tutorials/)
* [Slynyrd — Pixelblog: sombreado y texturas](https://www.slynyrd.com/blog)
* Libro: *Color and Light* — James Gurney (luz en la naturaleza)

## Autoevaluación
1. Describí el proceso de sombreado en 5 pasos.
2. ¿Qué es el pillow shading y cómo se corrige?
3. ¿Qué diferencia hay entre sombrear metal y tela?
4. ¿Cuándo conviene usar dithering y cuándo no?
5. ¿Por qué no conviene el anti-aliasing en el borde exterior de un sprite móvil?
