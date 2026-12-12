# PA15 — Especialidades y estilos avanzados

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Pixel Art (con el Profesor de Concept Art) · **Clases:** 2 · **Correlativas:** PA08, PA11
>
> **Objetivos de aprendizaje**
> * Conocer especialidades: retratos, ilustración, hi-bit, pixel art desde 3D, normal maps
> * Practicar con restricciones reales de hardware
>
> **Conocimientos previos:** PA08, PA11

> 🎬 **Video de la clase:** [Especialidades y estilos avanzados, con Pixi (1:03)](../videos/PA15_especialidades.mp4) · verlo antes o después de leer

## Retratos

* Usados en diálogos, menús de personaje y cinemáticas: 48×48 a 128×128
* Permiten **expresión facial** que el sprite no puede mostrar
* Proceso: boceto en alta → reducción redibujando → sombreado → hoja de **expresiones** (neutral, feliz, enojado, triste, sorprendido, pensativo)
* Mantener la misma cabeza y cambiar solo ojos, cejas y boca (y a veces la inclinación)
* Cuidado con el **AA**: en retratos se usa más que en sprites porque no se mueven sobre fondos distintos

## Ilustración y key art en pixel art

* Pantallas de título, portadas de tienda, ilustraciones de cinemáticas, arte promocional
* Resoluciones más altas (320×180 a 640×360 o más) con mucho detalle
* Técnicas pictóricas: **más colores**, AA, dithering, texturas, iluminación compleja
* Composición y narrativa importan más que en un sprite

## Hi-bit y pixel art moderno

* Muchos colores, iluminación dinámica, partículas, post-procesado (bloom, color grading)
* Mezcla de píxeles con efectos que no respetan la grilla (luces, niebla, profundidad de campo)
* Riesgo: perder la coherencia. Definir en la guía de estilo **qué efectos se permiten** y a qué resolución

## Pixel art asistido por 3D

* Modelar y animar en 3D (Blender) y **renderizar a baja resolución** como base:
  * Cámara ortográfica, render sin anti-aliasing, iluminación simple
  * Shaders de toon/cel shading y cuantización de color
  * Se usa para rotaciones de 8–16 direcciones, vehículos y objetos complejos
* El render casi siempre se **retoca a mano** (contornos, limpieza de píxeles, brillos)
* Juegos como *Dead Cells* usaron flujos con modelos 3D renderizados como base para sus animaciones
* Ventaja: consistencia y velocidad en muchas direcciones. Desventaja: si no se retoca, se nota "frío"

## Normal maps y luz dinámica

* Un **normal map** indica hacia dónde mira cada píxel; el motor lo usa para iluminar
* Se pueden pintar a mano (colores que codifican direcciones) o generar con herramientas (Laigter, SpriteIlluminator)
* Útil para antorchas, linternas y ciclos de día/noche

## Pixel art con restricciones reales de hardware

* Para **homebrew** (juegos nuevos para consolas antiguas) o desafíos de estilo:
  * NES: tiles de 8×8, 3 colores + transparente por sprite, paletas del sistema
  * Game Boy: 4 tonos, 160×144
  * PICO-8: 128×128, 16 colores fijos
* Excelente ejercicio de diseño: obliga a decidir qué es lo esencial

## Isométrico avanzado

* Edificios modulares, personajes en 8 direcciones, iluminación por cara
* Construcción por **bloques** (como LEGO) para niveles y ciudades
* Orden de dibujo y altura (*elevation*) en el motor

## Animación de personajes grandes

* Juegos de lucha y jefes finales: sprites de 100 px o más, decenas de frames por movimiento
* Técnicas: animar en boceto rápido, limpiar después; reutilizar partes; trabajar con capas por miembro

## Ejemplos resueltos

### Ejemplo resuelto: retrato con expresiones
* A 64×64, la diferencia entre "neutral" y "triste" puede ser de 4 píxeles: los extremos internos de las cejas suben 1 px, los párpados bajan 1 px y las comisuras bajan 1 px

### Ejemplo resuelto: render desde 3D
* Cámara ortográfica a 30°, resolución 32×32, *Filter Size* 0 y *Color Ramp* constante de 3 tonos: el render sale con bordes duros y pocos colores; después se retoca a mano (contorno, limpieza, paleta)

### Ejemplo en un juego
* *Dead Cells* usó modelos 3D renderizados a baja resolución como base de sus animaciones, lo que permitió muchas animaciones fluidas con un equipo chico

### Contraejemplo
* Usar el render 3D sin retocar: los bordes quedan irregulares y los colores no coinciden con la paleta del resto del juego

## Errores frecuentes
* Renders 3D sin retoque presentados como pixel art final
* Efectos hi-bit que rompen la coherencia de estilo
* Retratos que no se parecen al sprite del mismo personaje

## Actividades prácticas
* [Ejercicios de PA15](../ejercicios/consignas/especialidades/README.md) · [Resoluciones](../ejercicios/resultados/especialidades/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Técnica adecuada a la especialidad
* Coherencia con el resto del arte del juego
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [Laigter (generador de normal maps)](https://azagaya.itch.io/laigter)
* [Blender](https://www.blender.org/)
* GDC: charla de Motion Twin sobre el pipeline de arte de *Dead Cells* (buscar "Dead Cells art pipeline")
* [PICO-8](https://www.lexaloffle.com/pico-8.php)

## Autoevaluación
1. ¿Por qué en los retratos se usa más anti-aliasing que en los sprites?
2. ¿Qué ventajas y desventajas tiene renderizar desde 3D?
3. ¿Qué es un normal map y para qué sirve en un juego 2D?
4. ¿Qué limitaciones tiene un sprite de NES?
5. ¿Qué tenés que definir en la guía de estilo si el juego es hi-bit?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Porque son más grandes, no se mueven sobre fondos distintos (suelen estar sobre un panel fijo) y necesitan transiciones suaves en la piel y el pelo.
2. Ventajas: muchas direcciones y animaciones consistentes con menos trabajo, cambios rápidos. Desventajas: el resultado se ve "de computadora" si no se retoca, y requiere saber modelar y animar en 3D.
3. Una textura que indica hacia dónde mira cada píxel de la superficie. En 2D permite que luces dinámicas iluminen los sprites de forma coherente (por ejemplo, una antorcha que se mueve).
4. 3 colores más la transparencia por sprite, bloques de 8×8 (u 8×16), y un límite de sprites por línea horizontal.
5. Qué efectos se permiten (luces, bloom, partículas, profundidad de campo), a qué resolución se renderizan y cómo se combinan con la grilla del pixel art, para no perder la coherencia.

</details>
