# PA09 — Efectos visuales (VFX)

> **Departamento:** Animación y Arte Técnico · **Profesor responsable:** Profesor de VFX · **Clases:** 2 · **Correlativas:** PA08
>
> **Objetivos de aprendizaje**
> * Diseñar efectos con inicio, pico y disipación
> * Animar efectos fundamentales (impacto, polvo, fuego, humo, explosiones, magia)
> * Combinar efectos dibujados con partículas y shaders del motor
>
> **Conocimientos previos:** PA08

> 🎬 **Video de la clase:** [Efectos visuales, con Pixi (1:08)](../videos/PA09_efectos_visuales.mp4) · verlo antes o después de leer

## El rol de los efectos

* Los VFX dan **feedback** (el golpe conectó), **comunican** (este ataque viene), y dan **impacto** y **juice**
* En pixel art los efectos se dibujan cuadro por cuadro, y se complementan con **partículas** y **shaders** en el motor
* Reglas generales:
  * **Rápidos**: la mayoría dura entre 4 y 10 frames
  * **Legibles**: forma clara, aunque sea muy breve
  * **Con jerarquía**: los efectos del jugador no deben tapar a los enemigos ni a los proyectiles peligrosos
  * **Coherentes** con la paleta y el estilo

## Estructura de un efecto

* **Inicio** (*anticipation / build-up*): breve, concentra energía
* **Pico** (*impact*): el frame más grande y brillante (a veces casi blanco)
* **Disipación** (*dissipation*): se rompe en partes más chicas, pierde color y se desvanece
* El **tamaño** crece rápido y la **disipación** es más lenta

## Efectos fundamentales

### Impacto / golpe
* Destello de 1–2 frames con forma de estrella o círculo, del color más claro de la paleta
* Líneas radiales de velocidad
* Partículas que salen despedidas

### Polvo
* Al aterrizar, frenar, correr: pequeñas nubes que se expanden y suben levemente
* Formas redondeadas, colores desaturados del piso

### Explosión
1. Destello blanco/amarillo
2. Bola de fuego que crece (naranjas, rojos)
3. Humo oscuro que reemplaza al fuego y sube
4. Escombros y chispas
5. Disipación del humo

### Fuego
* Loop de 4–8 frames
* Llamas que **suben**, se separan y se achican
* Base más clara y caliente (amarillo/blanco), puntas más oscuras (rojo)

### Humo
* Volúmenes redondeados, con luz arriba
* Se expande, sube y se desvanece (dithering o reducción de tamaño)

### Agua
* Salpicaduras: gotas que salen en arco y caen
* Ondas: elipses que se expanden
* Cascadas y superficies: loops con **desplazamiento** de clusters

### Magia y energía
* Formas geométricas, espirales, partículas brillantes
* Paletas saturadas y un color "núcleo" casi blanco
* El brillo (*glow*) puede venir del motor (bloom) o dibujarse con anillos de colores

### Rayos y electricidad
* Zigzags que cambian en cada frame (2–3 variantes en loop rápido)

## Herramientas complementarias del motor

* **Sistemas de partículas** con sprites de pixel art (chispas, polvo, hojas)
  * Cuidar que las partículas también respeten la grilla de píxeles (ver [Integración en motores](motores.md#movimiento-y-cámara))
* **Shaders**: flash de daño, disolución, contorno, distorsión
* **Screen shake** y **hit stop**: no son arte, pero completan el impacto
* **Luces 2D** (Unity URP 2D, Godot `PointLight2D`) para destellos e iluminación dinámica

## Ejemplos resueltos

### Ejemplo resuelto: explosión en 5 pasos
![Explosión](../ejercicios/resultados/vfx/ej3/explosion.gif)
* Destello (frames 1 y 2, los más rápidos), bola de fuego (3 y 4), humo (5 y 6), escombros (5 a 10) y disipación (7 a 12, los más lentos)

### Ejemplo en un juego
* En *Nuclear Throne* (Vlambeer, 2015) los disparos y explosiones son exagerados, pero cortos y acompañados de screen shake: dan impacto sin tapar a los enemigos por mucho tiempo

### Contraejemplo
* Un efecto de ataque del jugador grande y opaco que dura medio segundo: tapa el ataque del enemigo que viene y el jugador recibe un golpe que no pudo ver

## Errores frecuentes
* Efectos largos que tapan la acción
* Efectos del jugador que esconden peligros
* Colores fuera de la paleta del juego
* Destellos sin opción de reducirlos (fotosensibilidad)

## Actividades prácticas
* [Ejercicios de PA09](../ejercicios/consignas/vfx/README.md) · [Resoluciones](../ejercicios/resultados/vfx/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Estructura clara (inicio, pico, disipación)
* Legibilidad y jerarquía respecto del gameplay
* Coherencia con el estilo
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [Pedro Medeiros (Saint11) — tutoriales de efectos (explosiones, fuego, humo, impactos)](https://saint11.art/blog/pixel-art-tutorials/)
* Libro: *Elemental Magic* — Joseph Gilland (efectos de animación tradicional)
* GDC: *Juice it or lose it* — Martin Jonasson & Petri Purho (charla clásica sobre "juice")

## Autoevaluación
1. ¿Cuáles son las tres fases de un efecto?
2. Describí los pasos de una explosión.
3. ¿Por qué los efectos del jugador no deben tapar a los enemigos?
4. ¿Qué parte de una llama es más clara?
5. Nombrá dos recursos del motor que complementan los VFX dibujados.

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. **Inicio** (breve, concentra energía), **pico** (el momento de máxima expansión) y **disipación** (se rompe en partes más chicas y desaparece; es la más larga).
2. Destello, bola de fuego que crece, humo que reemplaza al fuego, escombros que salen en arco y disipación del humo.
3. Porque el jugador tiene que ver las anticipaciones y los ataques enemigos para reaccionar: un efecto propio que los tapa le hace perder información y se siente injusto.
4. La **base**, cerca del combustible: es la parte más caliente (amarilla o casi blanca); las puntas son más rojas y oscuras.
5. Por ejemplo: sistemas de partículas, luces 2D, screen shake, hit stop, shaders (flash, distorsión).

</details>
