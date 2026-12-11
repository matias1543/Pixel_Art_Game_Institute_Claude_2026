# Especialidades y estilos avanzados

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

## Videos y lecturas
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
