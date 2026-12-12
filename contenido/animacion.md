# PA08 — Animación

> **Departamento:** Animación y Arte Técnico · **Profesor responsable:** Profesor de Animación 2D · **Clases:** 6 · **Correlativas:** PA07
>
> **Objetivos de aprendizaje**
> * Aplicar los 12 principios de la animación al cuadro por cuadro
> * Animar ciclos (idle, caminata, carrera) y acciones (salto, ataque, daño, muerte)
> * Controlar el timing por cuadro
> * Organizar animaciones para el motor
>
> **Conocimientos previos:** PA07
>
> **Nota del departamento:** La animación también es diseño: una anticipación de 300 ms puede arruinar el control (ver Game Design GD06, game feel). Probá las animaciones **en el juego**, no solo en Aseprite

> 🎬 **Video de la clase:** [Animación, con Pixi (1:29)](../videos/PA08_animacion.mp4) · verlo antes o después de leer

## Conceptos básicos

* Animar en pixel art es dibujar **cuadro por cuadro** (*frame by frame*)
* **Frame**: cada dibujo. **Timing**: cuánto dura cada uno (en ms en Aseprite)
* Referencias de velocidad:
  * 12 fps (≈ 83 ms por frame) = animación "en dos" del cine de animación clásico
  * La mayoría de los juegos usa **duraciones variables por frame** (60–200 ms), no una frecuencia fija
* **Key frames** (poses clave), **breakdowns** (poses intermedias que definen el arco) e **in-betweens** (intermedios)
* Menos frames bien elegidos > muchos frames sin intención

## Los 12 principios aplicados al pixel art

| Principio | En pixel art |
|---|---|
| **Squash & stretch** (aplastar y estirar) | Aplastar en el impacto, estirar en la velocidad. Mantener el volumen |
| **Anticipación** | Un frame en dirección contraria antes de la acción (agacharse antes de saltar) |
| **Puesta en escena** | La pose tiene que leerse en silueta |
| **Pose a pose / directo** | En juegos casi siempre pose a pose (key frames primero) |
| **Acción continuada y superpuesta** | Pelo, capa, cola y ropa llegan **después** que el cuerpo (secondary motion) |
| **Aceleración y desaceleración** (*ease in/out*) | Frames más juntos (o más duración) cerca de las poses extremas |
| **Arcos** | Las partes se mueven en curvas, no en línea recta |
| **Acción secundaria** | Detalles que acompañan: parpadeo, respiración, polvo al aterrizar |
| **Timing** | Duración de cada frame: define peso y personalidad |
| **Exageración** | Imprescindible con pocos píxeles |
| **Dibujo sólido** | El volumen se mantiene entre frames (no "temblar") |
| **Atractivo** (*appeal*) | Personalidad en cada animación |

## Squash and stretch

![Pelota con squash and stretch](../assets/animacion/pelota_squash.gif)

![Frames de la pelota](../assets/animacion/pelota_frames.png)

* Cuadros más **espaciados** = más velocidad (la pelota cae acelerando)
* Frame de **impacto** aplastado y con un poco más de duración
* El rebote sale **estirado** y desacelera hacia arriba

## Ciclo idle

* La animación de "quieto". Es la que más se ve en todo el juego
* 2 a 6 frames: respiración, balanceo leve, parpadeo ocasional, movimiento de pelo/capa
* El movimiento puede ser de **1 píxel**: subir el torso y la cabeza 1 px, y dejar los pies fijos

![Slime idle](../assets/animacion/slime_idle.gif)

![Frames del slime](../assets/animacion/slime_frames.png)

## Ciclo de caminata

* Poses clave de un paso (lateral):
  1. **Contacto**: piernas abiertas, talón adelantado tocando el piso
  2. **Bajada** (*down*): el cuerpo baja, absorbe el peso
  3. **Paso / cruce** (*passing*): la pierna de atrás pasa al lado de la de apoyo
  4. **Subida** (*up*): el cuerpo en su punto más alto, empujando
* Ciclos comunes: **4 frames** (contacto, paso, contacto, paso), **6 frames** u **8 frames** (los dos pasos completos con bajada y subida)
* Los **brazos** van en oposición a las piernas
* La **cabeza** sube y baja 1 px siguiendo el cuerpo
* En perspectiva top-down se necesitan **4 u 8 direcciones** (o 3 dibujadas + espejo)

## Correr y saltar

* **Correr**: inclinación hacia adelante, fase en el aire (ningún pie en el piso), brazos más activos. 6–8 frames típicos
* **Salto**: separar en partes que el código encadena:
  * Anticipación (agacharse)
  * Despegue
  * Subida (puede ser 1 frame que se mantiene)
  * Ápice (punto más alto, a veces un frame especial)
  * Caída
  * Aterrizaje (squash + polvo)

## Ataques e impactos

* Estructura de un ataque: **anticipación → acción → impacto → recuperación**
* La **anticipación** tiene que leerse pero no ser tan larga que el control se sienta lento (en ataques del jugador suele ser muy breve)
* **Smear frames**: un frame con la forma estirada/borroneada que sugiere velocidad (el arma deja una estela)
* **Frame de impacto**: mantener 1–2 frames más (+ el efecto de *hit stop* que congela el juego unos milisegundos, implementado en código)
* **Hit / daño**: retroceso, parpadeo blanco (*hit flash*, en shader), sacudida
* **Muerte**: más larga, con caída, desintegración o efecto

## Animación sub-píxel

* Cuando el movimiento es menor que un píxel (respiración muy sutil, un ojo que se mueve), se **desplaza el color** en lugar del píxel
* Ejemplo: un borde que pasa de oscuro → medio → claro en 3 frames da la sensación de que se movió medio píxel
* Se usa en idles, en movimientos lentos y para suavizar animaciones con pocos frames

## Animación secundaria

* Partes que reaccionan al movimiento principal: pelo, bufanda, capa, cola, orejas, armas colgando, ropa
* Llegan **tarde** (*drag*) y **se pasan** (*overshoot*) antes de asentarse
* Agregan muchísima vida con poco trabajo extra

## Organizar animaciones en Aseprite

* Un archivo por personaje con **tags** por animación (`idle`, `walk`, `run`, `jump_up`, `jump_fall`, `attack`, `hurt`, `death`)
* Tipos de tag: *forward*, *reverse*, *ping-pong*
* **Onion skin** activado para ver frames vecinos
* **Linked cels** para partes que no cambian
* Capas separadas para el personaje y los efectos (se exportan juntos o por separado)

## Lista de animaciones de un personaje de plataformas

| Animación | Frames típicos |
|---|---|
| Idle | 4–6 |
| Caminar | 6–8 |
| Correr | 6–8 |
| Salto (subida / ápice / caída) | 1–2 cada uno |
| Aterrizar | 2–3 |
| Ataque | 4–8 |
| Recibir daño | 2–3 |
| Muerte | 6–12 |
| Agacharse, trepar, deslizarse, dash… | según el diseño |

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), capítulos 8 y 9. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Tiempos: en unos, en dos y en milisegundos

* **En unos**: cada cuadro es un dibujo distinto. **En dos**: cada dibujo dura dos cuadros. **En tres**: tres cuadros
* Aseprite y muchos motores piden la duración en **milisegundos**. Referencia a 60 fps:

| Ritmo | Cuadros de juego | Milisegundos |
|---|---|---|
| En unos | 1 | ≈ 17 ms |
| En dos | 2 | ≈ 33 ms |
| En tres | 3 | 50 ms |
| En cuatro | 4 | ≈ 67 ms |
| En seis | 6 | 100 ms |

* No hace falta que todos los cuadros duren lo mismo: alargar las **poses clave** y acortar los intermedios da más fuerza

## Sub-píxel, paso a paso

![A, dos intermedios con sub-píxel y B](../assets/animacion/subpixel_cuadros.png)

| Sin sub-píxel (2 cuadros) | Con sub-píxel (intermedios) |
|---|---|
| ![sin](../assets/animacion/subpixel_sin.gif) | ![con](../assets/animacion/subpixel_con.gif) |

* **La idea**: un píxel no se puede partir, pero se puede **fingir** que algo se movió menos de un píxel cambiando el **color** de los píxeles vecinos
* **Los vasos de agua**: imaginá cada píxel como un vaso. Para mover medio píxel, pasás la mitad del agua (el valor del color) al vaso de al lado. Los dos quedan "a medias", y el total sigue siendo un píxel
* Reglas prácticas:
  * Usá colores que **ya están** en el sprite; no inventes tonos nuevos
  * La dirección del sub-píxel sigue el **ángulo de la forma**, no la del movimiento: si el pecho sube pero su borde es horizontal, los píxeles intermedios aparecen en filas horizontales
  * Cuando una curva "gana" una fila nueva de píxeles, que aparezcan **2 o 3 píxeles** a la vez, no uno suelto
  * **No** lo uses en la cara ni en los ojos: se deforman y se nota
  * No hace falta en todo el cuerpo: solo donde ayuda (respiración, telas, pelo)
  * Se usa sobre todo en los **intermedios muy cercanos a las poses clave** (las entradas y salidas lentas)
* **Píxeles que nadan**: con pocos colores, en lugar de AA se mueven píxeles enteros **dentro** de la silueta, que no cambia. Sirve para frío, temblor o un idle muy sutil
* Un atajo para estudiar (no para entregar): agrandar al 200 %, mover 1 píxel, volver al 100 % con suavizado y **limpiar a mano**. Muestra hacia dónde van los colores, pero nunca queda bien sin limpieza

## Cuatro formas de construir una animación

| Método | Cómo | Bueno para |
|---|---|---|
| **Siluetas** | Manchas planas de la pose, después se pinta y se limpia | Movimientos grandes; planificar rápido |
| **Reciclaje** | Duplicar cuadros y mover, rotar, estirar o inclinar partes con la selección, después limpiar | Mantener al personaje "en modelo"; gestos chicos |
| **Tradicional** | Animar grande (en papel o digital), achicar y limpiar en píxeles | Mucha animación con un estilo dibujado |
| **Arte de línea** | Línea → color → sombreado → limpieza, cuadro por cuadro | Control total |

* En reciclaje, **nunca** dejes partes solo deslizadas: sin retocar, el movimiento se ve robótico, como interpolado
* Se combinan con *pose a pose* (primero las claves) o *todo seguido* (cuadro tras cuadro)

## Trucos para pocos cuadros

* Un ciclo convincente puede tener **3 cuadros**; con 4, uno se reutiliza
* La **piel de cebolla** ayuda con formas simples, pero con muchos colores confunde; y en pixel art **no se puede dibujar "entre" dos líneas** que están a un píxel: mejor hacer intermedios que **se parezcan** a la clave más cercana
* **Píxeles retrasados**: cuando una parte se mueve, los píxeles de alrededor la siguen uno o dos cuadros después (superposición en miniatura)
* Evitá el **temblor de línea** (*boiling*): si cada cuadro se redibuja desde cero, los píxeles tiemblan aunque el personaje esté quieto. Usá la selección para mover partes
* ¿Cuesta un ciclo de caminata? Hacé que el personaje **cruce la pantalla**, marcá dónde apoya cada pie y después volvé a centrar los cuadros

## Ejemplos resueltos

### Ejemplo resuelto: espaciado y timing
![Pelota liviana y pesada](../ejercicios/resultados/animacion/ej1/liviana_vs_pesada.gif)
* La pelota liviana cae con espaciado creciente (acelera), se aplasta mucho y rebota alto. La pesada casi no se deforma y rebota poco. El **mismo** movimiento cuenta materiales distintos según el timing y la deformación

### Ejemplo resuelto: movimiento menor a un píxel
* Un personaje en idle "respira" 0,5 px. En lugar de mover todo, se cambia **el color** de los píxeles del borde de los hombros en un frame (un tono intermedio): el ojo percibe un movimiento sutil

### Ejemplo en un juego
* En *Blasphemous* (The Game Kitchen, 2019) los golpes de espada usan estelas (smears) de uno o dos frames: el arma parece moverse más rápido de lo que se podría dibujar frame a frame

### Contraejemplo
* Todos los frames con la misma duración: el movimiento se ve robótico, sin aceleración ni peso

## Errores frecuentes
* Timing uniforme en todos los cuadros
* El personaje "tiembla" o cambia de volumen entre cuadros
* Anticipaciones largas que retrasan el control del jugador
* Animar detalles antes de que funcionen las poses clave

## Actividades prácticas
* [Ejercicios de PA08](../ejercicios/consignas/animacion/README.md) · [Resoluciones](../ejercicios/resultados/animacion/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Poses clave legibles
* Timing que transmite peso e intención
* Loops limpios
* Tags y duraciones listos para el motor
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019). Referencia de la sección de profundización de esta materia
* Libro: *The Animator's Survival Kit* — Richard Williams
* Libro: *The Illusion of Life: Disney Animation* — Frank Thomas & Ollie Johnston
* [Pedro Medeiros (Saint11) — tutoriales de animación](https://saint11.art/blog/pixel-art-tutorials/)
* [Aseprite — documentación de animación y tags](https://www.aseprite.org/docs/animation/)

## Autoevaluación
1. ¿Qué diferencia hay entre key frames, breakdowns e in-betweens?
2. Nombrá las 4 poses clave de un paso de caminata.
3. ¿Qué es un smear frame?
4. ¿Cómo se anima un movimiento menor a un píxel?
5. ¿Por qué el salto se divide en varias animaciones separadas?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. **Key frames**: las poses principales que definen la acción. **Breakdowns**: las poses que definen cómo se pasa de una a otra (el arco, el peso). **In-betweens**: los intermedios que suavizan.
2. **Contacto**, **bajada** (el peso cae), **paso** (la pierna libre pasa) y **subida** (el empuje).
3. Un frame que dibuja la **estela** o el recorrido de algo que se mueve muy rápido (un arma, un brazo), para que el ojo lea la velocidad.
4. Cambiando el color o el valor de los píxeles del borde (un tono intermedio) en lugar de mover el contorno: es una forma de anti-aliasing animado.
5. Porque cada parte depende del juego: la subida dura lo que dure el impulso, el ápice ocurre cuando la velocidad vertical es casi 0 y la caída depende de la altura. Con partes separadas, el motor elige según el estado.

</details>
