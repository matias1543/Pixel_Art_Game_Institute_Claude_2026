# PA06 — Luz, volumen y texturas

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Pixel Art (con el Profesor de Teoría del Color y Composición) · **Clases:** 3 · **Correlativas:** PA04, PA05
>
> **Objetivos de aprendizaje**
> * Sombrear formas con una fuente de luz definida
> * Representar materiales con pocos colores
> * Usar dithering y anti-aliasing con criterio
>
> **Conocimientos previos:** PA04, PA05

> 🎬 **Video de la clase:** [Luz, volumen y texturas, con Pixi (1:27)](../videos/PA06_luz_volumen_y_texturas.mp4) · verlo antes o después de leer
>
> 📘 **Lecciones guiadas:** [clase 15](../lecciones/clase-15.md) · [clase 16](../lecciones/clase-16.md) · [clase 17](../lecciones/clase-17.md) · paso a paso, con prácticas cortas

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

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), capítulos 2, 5 y 8. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Anti-aliasing: cuánto y dónde

![Sin AA, AA justo y AA de más](../assets/luz/aa_cantidad.png)

* **Cuánto**: como guía, el tramo de AA mide **alrededor de la mitad** del escalón que suaviza. Mejor quedarse corto que pasarse: demasiado AA vuelve el pixel art borroso, parecido a una imagen vectorial
* **Cuántos tonos**: empezá con **uno**; dos si el escalón es muy largo y tenés colores; tres solo con mucha experiencia
* **Curvas planas** (casi horizontales): escalones largos → AA más largo
* **Líneas de 45°**: casi nunca necesitan AA
* **Cuándo sí**: estilos suaves y redondeados, retratos, arte que se ve grande, paletas con mucho contraste entre dos colores
* **Cuándo no**: estilos que buscan un trazo crudo o "de crayón", sprites muy simples, colores con poco contraste entre sí

### El AA cambia el grosor aparente

![Boca con AA oscuro y con AA claro](../assets/luz/aa_grosor.png)

* Con el **mismo** ancho de 1 px, un AA más **oscuro** hace que la línea parezca más gruesa y uno más **claro**, más fina
* Esto es la base del **sub-píxel**: mover un color intermedio de lugar hace que la línea parezca moverse menos de un píxel

## Bandas que copian el contorno

![Banda pegada al contorno y banda cortada](../assets/luz/bandas_contorno.png)

* Cuando una fila de sombra **copia exactamente** los escalones del contorno, las dos filas se "abrazan" y se ve una línea doble y tosca, sobre todo a tamaño real
* Soluciones: **sacar** un píxel o dos de la fila, **agregar** uno para romper el paralelo, o usar anti-aliasing

## Más patrones de tramado

![Líneas paralelas, entrelazado, aleatorio sin limpiar y estilizado](../assets/luz/tramado_mas_patrones.png)

* **Líneas paralelas**: muy usadas en consolas que se veían en televisores de tubo (CRT), donde la imagen borrosa mezclaba las líneas como si fueran un color nuevo. Hoy se ven como rayas
* **Entrelazado**: parches de damas que se "tejen", con zonas que van y vuelven entre claro y oscuro. Da degradados más orgánicos
* **Aleatorio**: suele salir de filtros; sin limpieza parece ruido. Si se usa, hay que acomodarlo a mano
* **Estilizado**: formas propias (rombos, cruces, ladrillos) que funcionan a la vez como degradado y como **textura**
* **Tramado como pincel suave**: aun con colores de sobra, unas pocas damas en el borde de una sombra la "difuminan" sin agregar un tono nuevo
* Reglas: en tramado a mano alzada, **nunca** dejar dos píxeles del mismo color tocándose en un patrón de damas (aparece un "grumo"); y **no** tramar entre dos colores de **mucho contraste**

## Sub-píxeles en imágenes quietas

* Un **píxel dividido**: el valor de un píxel se reparte en dos píxeles vecinos, cada uno con la mitad de intensidad. Visto a tamaño real, la línea parece estar "entre" dos píxeles
* Dónde se pone el AA **empuja** la forma: con el mismo contorno, mover los píxeles intermedios hace que una curva parezca inclinarse hacia un lado
* La animación con sub-píxeles está en [Animación](animacion.md#sub-píxel-paso-a-paso)

## Ejemplos resueltos

### Ejemplo resuelto: pillow shading y luz direccional
![Pillow y luz en cubo y cilindro](../ejercicios/resultados/luz/ej1/pillow_vs_luz_formas.png)
* En las versiones pillow el oscuro rodea toda la forma y el claro está al centro: no hay luz. En las versiones con luz, cada cara tiene el valor que le corresponde según hacia dónde mira

### Ejemplo resuelto: dithering como decisión de estilo
![Roca con y sin dithering](../ejercicios/resultados/luz/ej3/roca_dithering.png)
* La misma roca: sin dithering se ve limpia y moderna; con clusters irregulares se ve áspera y más retro. Las dos son correctas; lo que no es correcto es mezclar los dos criterios en el mismo juego

### Ejemplo en un juego
* En *Dead Cells* (Motion Twin, 2018) los personajes se dibujaron con ayuda de modelos 3D y luz direccional marcada: el volumen se lee incluso en movimiento rápido

### Contraejemplo
* Anti-aliasing en el borde exterior de un personaje que cruza un cielo claro y una cueva oscura: sobre uno de los dos fondos, el AA se ve como un halo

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
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019). Referencia de la sección de profundización de esta materia
* [Pedro Medeiros (Saint11) — tutoriales de materiales y sombreado](https://saint11.art/blog/pixel-art-tutorials/)
* [Slynyrd — Pixelblog: sombreado y texturas](https://www.slynyrd.com/blog)
* Libro: *Color and Light* — James Gurney (luz en la naturaleza)

## Autoevaluación
1. Describí el proceso de sombreado en 5 pasos.
2. ¿Qué es el pillow shading y cómo se corrige?
3. ¿Qué diferencia hay entre sombrear metal y tela?
4. ¿Cuándo conviene usar dithering y cuándo no?
5. ¿Por qué no conviene el anti-aliasing en el borde exterior de un sprite móvil?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. 1) Color base plano; 2) sombra propia del lado opuesto a la luz; 3) medios tonos en el terminador; 4) luces donde la superficie mira a la fuente; 5) brillos y, si hace falta, luz rebotada y oclusión.
2. Es sombrear siguiendo el contorno (oscuro alrededor, claro al centro) en lugar de la luz. Se corrige definiendo la dirección de la luz y sombreando según hacia dónde mira cada parte de la forma.
3. El **metal** tiene contraste muy alto, brillos duros y chicos, y refleja el entorno. La **tela** tiene poco contraste, transiciones suaves, sin brillos, y sus pliegues marcan la forma.
4. Conviene para gradientes grandes con pocos colores (cielos), texturas ásperas y estilo retro. No conviene en sprites chicos, en movimiento (titila) ni en superficies lisas donde ensucia.
5. Porque el AA se calcula contra un color de fondo, y en un sprite que se mueve el fondo cambia: sobre otro fondo el AA se ve como un halo claro u oscuro.

</details>
