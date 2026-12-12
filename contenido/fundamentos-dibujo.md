# PA01 — Fundamentos de dibujo para pixel art

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Fundamentos del Arte (con el Profesor de Dibujo e Ilustración) · **Clases:** 4 · **Correlativas:** PA00
>
> **Objetivos de aprendizaje**
> * Observar y medir proporciones antes de dibujar
> * Construir formas con volumen y silueta legible
> * Entender la luz sobre las formas y el valor
> * Aplicar principios básicos de composición y diseño visual
>
> **Conocimientos previos:** Ninguno. Es la materia más importante de la carrera: el resto se apoya en ella
>
> **Nota del departamento:** si nunca dibujaste, es normal que esta materia cueste. El dibujo es una habilidad motriz y perceptiva: mejora con **horas de práctica**, no con más teoría. Por eso el sketchbook diario forma parte de la nota. Si ya dibujás, usá esta materia para revisar fundamentos que se suelen saltear (medir, valor, luz)

> 🎬 **Video de la clase:** [Fundamentos de dibujo, con Pixi (1:36)](../videos/PA01_fundamentos_de_dibujo.mp4) · verlo antes o después de leer
>
> 📘 **Lecciones guiadas:** [clase 2](../lecciones/clase-02.md) · [clase 3](../lecciones/clase-03.md) · [clase 4](../lecciones/clase-04.md) · [clase 5](../lecciones/clase-05.md) · paso a paso, con prácticas cortas

> Módulo de nivelación. El pixel art es dibujo con una restricción muy fuerte: cada píxel cuenta. Por eso los fundamentos (forma, luz, color, composición, anatomía) importan **más**, no menos. Un mal dibujo no se arregla con buenos píxeles.

## Ver antes de dibujar

* Dibujar es, sobre todo, **observar**: medir proporciones, ángulos, relaciones de tamaño y de valor
* Hábitos que vamos a practicar en todo el curso:
  * Dibujar del natural (objetos, personas, animales) aunque sea 10 minutos por día
  * Usar **referencias** siempre: fotos propias, videos, poses, otros juegos
  * Bocetar rápido y sucio antes de "pixelear"
  * Mirar el trabajo **chico** (al 100 %) y **de lejos**: así lo ve el jugador

## Forma y silueta

* Todo objeto se puede reducir a **formas básicas**: esfera, cubo, cilindro, cono
* La **silueta** es la forma rellena de un solo color. En juegos es lo primero que se lee: si la silueta no se entiende, el sprite no funciona
* **Lenguaje de formas**:
  * **Círculos**: amables, blandos, inofensivos (slimes, personajes simpáticos)
  * **Cuadrados**: estables, fuertes, pesados (golems, tanques, tanques humanos)
  * **Triángulos**: dinámicos, peligrosos, agresivos (enemigos, armas, villanos)
* **Contraste de formas**: grande/chico, recto/curvo, simple/detallado. Un diseño con todo del mismo tamaño se vuelve plano

## Gesto y línea de acción

* El **gesto** es la idea del movimiento o la actitud en pocos trazos
* La **línea de acción** es una curva que atraviesa el cuerpo y define la pose. Una "C" o una "S" dan energía; una línea recta vertical da rigidez
* En pixel art, con 16 o 32 píxeles de alto, el gesto es lo único que sobrevive: **exagerar** la pose

## Proporción y anatomía básica

* La unidad más usada es la **cabeza**:
  * Adulto realista: ≈ 7,5 a 8 cabezas
  * Héroe estilizado: 8 a 9
  * Chibi / super deformed: 2 a 3 (muy común en pixel art de 16 a 32 px)
* Estructura simplificada: caja torácica, pelvis, columna; articulaciones como esferas; extremidades como cilindros
* **Manos y pies**: en sprites chicos se simplifican a 1–3 píxeles, pero tienen que leerse en la pose
* **Animales**: estudiar la estructura de patas (digitígrados, plantígrados), peso y centro de gravedad

## Volumen, luz y sombra

* Para que algo parezca tener volumen necesitamos **luz**. Las zonas de luz sobre una forma:
  * **Luz directa** (highlight): donde la superficie mira a la fuente
  * **Medios tonos**: superficie inclinada respecto de la luz
  * **Terminador**: el borde entre luz y sombra
  * **Sombra propia** (core shadow): la parte que no mira a la luz
  * **Luz rebotada** (reflected light): luz que vuelve del entorno sobre la sombra (nunca más clara que la luz directa)
  * **Sombra proyectada** (cast shadow): la que el objeto tira sobre otras superficies
  * **Oclusión ambiental**: zonas muy oscuras donde dos superficies se tocan
* **Una sola fuente de luz principal** por escena (al menos al aprender). Lo vemos aplicado en [Luz, volumen y texturas](luz-volumen.md)

## Valor

* El **valor** es qué tan claro u oscuro es un color, independientemente del tono
* La legibilidad de una imagen depende mucho más del valor que del color
* Ejercicio permanente: **pasar tu trabajo a escala de grises**. Si en gris no se entiende, en color tampoco

## Perspectiva básica

* **Línea de horizonte**: a la altura de los ojos del observador
* **Punto de fuga**: donde convergen las líneas paralelas
* Perspectiva de 1, 2 y 3 puntos
* En juegos 2D casi nunca se usa perspectiva real: se usan **proyecciones** (lateral, cenital, 3/4, isométrica). Lo vemos en [Perspectivas y proyecciones](perspectivas.md)

## Composición

* Dónde está la mirada: **punto focal** con más contraste, detalle y saturación
* **Regla de tercios**, **líneas guía**, **masas** de luz y sombra
* **Espacio negativo**: lo que no se dibuja también compone
* En juegos, la composición tiene una restricción extra: **la jugabilidad**. El fondo no debe competir con el personaje ni con lo interactivo

## Diseño visual

* **Claridad > detalle**: un diseño con pocas ideas fuertes se lee mejor que uno lleno de adornos
* **Jerarquía**: qué se ve primero, segundo y tercero
* **Ritmo y repetición** con variación
* **Coherencia**: mismo nivel de detalle, mismo tipo de luz, misma paleta en todo el juego

## Ejemplos resueltos

### Ejemplo resuelto: lenguaje de formas
![Siluetas por forma](../ejercicios/resultados/fundamentos/ej1/siluetas_formas.png)
* La misma consigna ("un personaje") con tres formas base comunica tres cosas distintas **antes** de agregar color o detalle: amable (círculo), fuerte (cuadrado), peligroso (triángulo)

### Ejemplo resuelto: luz sobre formas
![Formas iluminadas](../ejercicios/resultados/fundamentos/ej3/formas_iluminadas.png)
* Luz desde arriba a la izquierda: la cara superior del cubo es la más clara y la derecha la más oscura; en la esfera, la sombra proyectada cae abajo a la derecha y la oclusión es el punto más oscuro

### Ejemplo en un juego: el valor separa al personaje
![Estudio de valor](../ejercicios/resultados/fundamentos/ej4/estudio_valor.png)
* Reducida a 4 valores, la escena muestra que el personaje es el único lugar donde conviven el blanco y el negro: por eso se lo ve primero

### Contraejemplo
* Un personaje con brazos pegados al cuerpo: en silueta es un rectángulo y no se entiende qué hace. Separar los brazos (aunque sea 1 px) lo vuelve legible

## Errores frecuentes
* Dibujar "de memoria" lo que uno cree que ve en lugar de observar
* Empezar por los detalles antes de la forma general
* Borrar todo el tiempo en lugar de dibujar mucho y rápido
* Saltear la práctica diaria porque "no sale lindo": el progreso viene del volumen de práctica

## Actividades prácticas
* [Ejercicios de PA01](../ejercicios/consignas/fundamentos/README.md) · [Resoluciones](../ejercicios/resultados/fundamentos/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Proporciones medidas y forma general correcta antes del detalle
* Luz coherente con una sola fuente
* Silueta legible
* Constancia en el sketchbook (cantidad y evolución, no perfección)
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* Libro: *Drawing on the Right Side of the Brain* — Betty Edwards (observación)
* Libro: *Figure Drawing for All It's Worth* — Andrew Loomis
* Libro: *Color and Light* — James Gurney
* Libro: *Framed Ink* — Marcos Mateu-Mestre (composición)
* [Proko — anatomía y dibujo de figura (YouTube)](https://www.youtube.com/@ProkoTV)
* [Line of Action — práctica de poses con tiempo](https://line-of-action.com/)

## Autoevaluación
1. ¿Por qué la silueta es tan importante en un videojuego?
2. ¿Qué transmite un diseño basado en triángulos? ¿Y en círculos?
3. Nombrá las zonas de luz sobre una esfera, de la más clara a la más oscura.
4. ¿Por qué conviene revisar el trabajo en escala de grises?
5. ¿Cuántas cabezas de alto tiene un personaje chibi típico?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Porque el jugador reconoce personajes, enemigos y objetos **en movimiento y en una fracción de segundo**, muchas veces a tamaño chico: la silueta es lo primero (y a veces lo único) que se lee.
2. Triángulos: peligro, agresividad, dinamismo. Círculos: amabilidad, suavidad, algo inofensivo. (Cuadrados: estabilidad y fuerza.)
3. Brillo, luz directa, medio tono, terminador, luz rebotada, sombra propia, oclusión (y la sombra proyectada fuera de la esfera). La luz rebotada es siempre más oscura que cualquier zona iluminada.
4. Porque la legibilidad depende sobre todo del **valor**: en grises se ve si las zonas se separan y si el personaje se distingue del fondo, sin que el color engañe.
5. Entre **2 y 3** cabezas de alto.

</details>
