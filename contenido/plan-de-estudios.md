# Plan de estudios — Carrera de Pixel Art para Videojuegos

> **Departamentos:** Arte y Dirección Visual (responsable) · Animación y Arte Técnico (PA08, PA09, PA13) · Negocios e Industria (PA16)
> **Responsable del plan:** Dirección Académica

## Perfil del estudiante

* Formación como **Analista de Sistemas** y experiencia como **desarrollador Full Stack**
* Cursa una licenciatura en desarrollo y diseño de videojuegos; está aprendiendo **Unity y C#**
* Objetivo: **Game Developer y Game Designer** con interés en el desarrollo **independiente**; quiere desarrollar sus capacidades artísticas
* Su experiencia en programación es mucho mayor que en arte: **el dibujo es su área a desarrollar desde los fundamentos**

**Cómo se adapta la carrera a este perfil:**
* La [nivelación de dibujo](fundamentos-dibujo.md) no es opcional: es la base de todo lo demás y se acompaña con **práctica diaria** ([sketchbook](../plantillas/sketchbook.md))
* **Aprender Aseprite no es lo mismo que entender el pixel art.** Cada materia enseña primero el principio (forma, valor, color, luz, timing) y después la herramienta
* En las materias técnicas (PA13 motores, PA14 pipeline) el estudiante parte con ventaja. Esa ventaja tiene un riesgo: **automatizar y programar para no dibujar**. La academia lo señala cuando aparece
* Las resoluciones de código se presentan como **guía y pseudocódigo**; la implementación completa queda disponible para comparar después de intentarlo
* Se empieza con una [evaluación diagnóstica](evaluacion-diagnostica.md) para ajustar ritmo y profundidad
* El objetivo **no** es formar un artista profesional en 6 meses, sino alguien capaz de **producir arte coherente para sus juegos** y de **dirigir y evaluar** el trabajo de artistas con criterio

## Competencias del egresado

1. **Observar y dibujar** formas, volumen y luz con fundamentos
2. **Usar el valor y el color** con intención: rampas, paletas limitadas, legibilidad, accesibilidad
3. **Dibujar con técnica de píxel**: líneas limpias, clusters, contornos, dithering y anti-aliasing con criterio
4. **Diseñar sprites legibles** que comuniquen función y personalidad
5. **Animar** aplicando los principios de animación al cuadro por cuadro
6. **Crear efectos visuales** que comuniquen y den feedback
7. **Construir entornos** con tilesets, autotiling, parallax y legibilidad de nivel
8. **Trabajar en distintas proyecciones** (lateral, 3/4, isométrica)
9. **Diseñar interfaz y tipografía** pixel legibles
10. **Integrar el arte en un motor** sin distorsión, con shaders útiles
11. **Producir en equipo**: guía de estilo, pipeline, nomenclatura, estimación
12. **Presentar** su trabajo en un portfolio y **criticar** arte con fundamentos (propio y ajeno)

## Estructura en niveles

Se avanza de nivel por **competencias demostradas** (proyecto de nivel aprobado), no solo por tiempo cursado.

| Nivel | Materias | Proyecto de nivel |
|---|---|---|
| **1 — Fundamentos** | PA00 a PA06 | **Lámina de fundamentos**: estudio de un objeto en 4 materiales + sprite estático de 32×32 con paleta propia + autocrítica |
| **2 — Desarrollo de competencias** | PA07 a PA12 | **Personaje y mundo**: personaje con 5 animaciones, tileset con autotiling y mockup de una pantalla del juego |
| **3 — Producción** | PA13 a PA16 | **Arte integrado**: assets del nivel 2 funcionando en el motor con exportación automatizada + portfolio publicado |
| **4 — Profesionalización** | PA17 | **Vertical slice** del arte de un juego, defendido ante el comité |

## Materias, profesores y correlatividades

| Código | Materia | Profesor responsable | Clases | Correlativas |
|---|---|---|---|---|
| PA00 | [Evaluación diagnóstica](evaluacion-diagnostica.md) | Dirección Académica | 1 | — |
| PA01 | [Fundamentos de dibujo](fundamentos-dibujo.md) | Profesor de Fundamentos del Arte | 4 | PA00 |
| PA02 | [Introducción al pixel art](introduccion.md) | Profesor de Pixel Art | 2 | PA00 |
| PA03 | [Herramientas](herramientas.md) | Profesor de Pixel Art | 2 | PA02 |
| PA04 | [Líneas y formas](lineas-formas.md) | Profesor de Pixel Art | 2 | PA01, PA03 |
| PA05 | [Color y paletas](color.md) | Profesor de Teoría del Color y Composición | 3 | PA01, PA03 |
| PA06 | [Luz, volumen y texturas](luz-volumen.md) | Profesor de Pixel Art | 3 | PA04, PA05 |
| PA07 | [Sprites y personajes](sprites-personajes.md) | Profesor de Arte 2D | 3 | PA06 |
| PA08 | [Animación](animacion.md) | Profesor de Animación 2D | 6 | PA07 |
| PA09 | [Efectos visuales (VFX)](vfx.md) | Profesor de VFX | 2 | PA08 |
| PA10 | [Tilesets y entornos](tilesets-entornos.md) | Profesor de Arte 2D | 4 | PA06 |
| PA11 | [Perspectivas y proyecciones](perspectivas.md) | Profesor de Dibujo e Ilustración | 2 | PA10 |
| PA12 | [Interfaz y tipografía pixel](ui-tipografia.md) | Profesor de Arte 2D | 2 | PA05 |
| PA13 | [Integración en motores](motores.md) | Profesor de Technical Art | 3 | PA08, PA10 |
| PA14 | [Producción y pipeline](pipeline.md) | Profesor de Dirección de Arte | 2 | PA13 |
| PA15 | [Especialidades y estilos avanzados](especialidades.md) | Profesor de Pixel Art | 2 | PA08, PA11 |
| PA16 | [Industria, portfolio y trabajo profesional](industria.md) | Profesor de Desarrollo Profesional | 1 | PA14 |
| PA17 | [Proyecto integrador](trabajo-integrador.md) | Comité de profesores | 5 | Nivel 2 completo, PA14 |
| — | 2 seminarios | Invitados | 2 | — |

**Total:** 49 clases de 3 horas + 2 seminarios → con 2 clases por semana, **≈ 6 meses**. Ver el [cronograma](cronograma.md).

## Mapa de correlatividades

```
PA00 ─► PA01 ──────────────┐
PA00 ─► PA02 ─► PA03 ──────┤   (PA04 y PA05 piden PA01 y PA03)
                           ├─► PA04 ─┐
                           └─► PA05 ─┼─► PA06 ─┬─► PA07 ─► PA08 ─► PA09
                                     │         └─► PA10 ─► PA11
                                     └─► PA12
PA08 + PA10 ─► PA13 ─► PA14 ─► PA16
PA08 + PA11 ─► PA15
Nivel 2 completo + PA14 ─► PA17 (proyecto integrador)
```

## Relación con otras carreras de la academia

| Esta materia | Se complementa con |
|---|---|
| PA07 Sprites y personajes | Game Design GD12 (enemigos que comunican su rol) |
| PA08 Animación / PA09 VFX | Game Design GD06 (game feel, juice) |
| PA10 Tilesets y entornos | Game Design GD14 (level design: legibilidad, landmarks) |
| PA12 Interfaz | Game Design GD15 (UX y accesibilidad) |
| PA09 VFX | Game Audio (el sonido completa el feedback) |
| PA13 Motores | Programación de Videojuegos (shaders, cámara) |

* Carrera de Game Design: [repositorio](https://github.com/matias1543/Game_Design_Institute_Claude_2026)
* Carrera de Game Audio: [repositorio](https://github.com/matias1543/Game_Audio_Institute_Claude_2026)

## Modalidad

* Cada materia indica departamento, profesor responsable, correlativas, objetivos y conocimientos previos, y termina con errores frecuentes, criterios de evaluación, bibliografía y autoevaluación
* **Práctica deliberada**: un ejercicio por clase y [sketchbook](../plantillas/sketchbook.md) diario (20–30 min)
* **Crítica de arte**: cada entrega lleva una [autocrítica](../plantillas/autocritica.md) con criterios artísticos **y** funcionales (¿se lee en el juego?)
* **Evaluación formativa** de 1 a 10 con [rúbricas](evaluacion.md). Se evalúa la comunicación y la coherencia, **no el gusto** del docente por un estilo
* **Seguimiento**: [registro de progreso](../plantillas/registro-progreso.md) al final de cada materia
