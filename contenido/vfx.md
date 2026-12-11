# PA09 — Efectos visuales (VFX)

> **Departamento:** Animación y Arte Técnico · **Profesor responsable:** Profesor de VFX · **Clases:** 2 · **Correlativas:** PA08
>
> **Objetivos de aprendizaje**
> * Diseñar efectos con inicio, pico y disipación
> * Animar efectos fundamentales (impacto, polvo, fuego, humo, explosiones, magia)
> * Combinar efectos dibujados con partículas y shaders del motor
>
> **Conocimientos previos:** PA08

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
