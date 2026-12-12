# PA17 — Proyecto integrador

> **Departamento:** Arte y Dirección Visual · **Responsable:** Comité de profesores (Dirección de Arte, Pixel Art, Animación 2D, Technical Art y Producción) · **Clases:** 5 · **Correlativas:** Nivel 2 completo, PA14
>
> **Objetivos**
> * Producir el arte completo de un vertical slice con coherencia de estilo
> * Demostrar criterio artístico **y** funcional: el arte tiene que verse bien y comunicar el juego
> * Terminar un proyecto con alcance realista

> 🎬 **Video de la clase:** [Proyecto integrador, con Pixi (1:03)](../videos/PA17_proyecto_integrador.mp4) · verlo antes o después de leer

## Proyectos de nivel previos

| Nivel | Proyecto | Entregables | Aprobación |
|---|---|---|---|
| 1 | **Lámina de fundamentos** | Un objeto en 4 materiales (32×32) con la misma luz; un sprite estático de 32×32 con paleta propia (.hex); chequeo en escala de grises; autocrítica | ≥ 6 en la rúbrica de piezas estáticas |
| 2 | **Personaje y mundo** | Personaje con idle, caminar, saltar, atacar y daño; tileset con autotiling (2-corner, 2-edge o blob); mockup de 320×180 con HUD; autocrítica | ≥ 6 en las rúbricas de piezas estáticas y de animación |
| 3 | **Arte integrado y portfolio** | Assets del nivel 2 en el motor (pixel perfect), exportación automatizada, portfolio publicado | ≥ 6 en la rúbrica de integración técnica |


* Integramos todo lo visto produciendo el **arte completo de un vertical slice**: un nivel jugable con calidad final
* Se puede hacer **individual** (arte de un juego propio o de un proyecto de ejemplo) o en **equipo interdisciplinario** con Programación, Game Design, Sonido y Testing

## Parte 1: el juego en una imagen (mockup)

* Antes de producir, se hace un **mockup**: una captura falsa de cómo se verá el juego, a la resolución real
* Debe incluir: personaje, enemigos, tiles, fondo, HUD
* Sirve para validar escala, paleta, contraste y legibilidad **antes** de producir cientos de assets

## Parte 2: producción del vertical slice

### Entregables

1. **Guía de estilo** del juego (ver [Producción y pipeline](pipeline.md#la-guía-de-estilo-art-bible))
2. **Paleta** (`.hex` o `.gpl`)
3. **Personaje principal** con al menos: idle, caminar/correr, salto (subida/caída/aterrizaje), ataque o acción principal, daño y muerte
4. **2 enemigos** con idle, movimiento, ataque y muerte
5. **Tileset** de una zona con autotiling (2-corner, 2-edge o blob) y variaciones
6. **Fondo** con 3 capas de parallax
7. **Props** y elementos interactivos (puertas, cofres, coleccionables)
8. **VFX**: impacto, polvo, muerte de enemigo, recolección
9. **UI**: HUD, menú de pausa, una fuente bitmap o una fuente con licencia adecuada, íconos
10. **Integración** en el motor (Unity, Godot o GameMaker) con escala entera y filtro nearest
11. **Video de gameplay** (1–2 minutos) y **lámina de portfolio**

### Etapas

| Semana | Hito |
|---|---|
| 1 | Concepto, referencias, guía de estilo, paleta |
| 2 | Mockup aprobado |
| 3 | Personaje principal: diseño y animaciones base |
| 4 | Tileset y autotiling en el motor |
| 5 | Enemigos, props y VFX |
| 6 | Fondo, parallax, UI |
| 7 | Integración, pulido, corrección de errores |
| 8 | Presentación, video y postmortem |

### Checklist antes de entregar

* [ ] Todo el arte respeta la misma escala de píxel (sin mixels)
* [ ] Toda la imagen usa la paleta del juego
* [ ] El personaje se distingue del fondo en todas las zonas (prueba en escala de grises)
* [ ] Lo sólido, lo peligroso y lo interactivo se distinguen a simple vista
* [ ] No hay píxeles huérfanos, dobles ni jaggies no intencionales en los sprites principales
* [ ] Las animaciones tienen timing por frame revisado
* [ ] El motor muestra el arte sin filtrado y con escala entera
* [ ] Los tiles no muestran líneas ni costuras al mover la cámara
* [ ] Archivos fuente y exportados ordenados, con nomenclatura consistente y en Git LFS

## Defensa ante el comité

* Presentación de 15 minutos: guía de estilo, decisiones de arte y su relación con el gameplay, antes y después de las piezas principales, qué cambiarías
* **Modo Comité de Profesores**: cada profesor presenta su evaluación, los problemas detectados, los riesgos, las alternativas y sus recomendaciones. La Dirección de Arte y Producción sintetizan las conclusiones considerando la visión estética y la viabilidad

## Postmortem

```
1. Qué salió bien (3 a 5 puntos)
2. Qué salió mal (3 a 5 puntos)
3. Qué aprendimos
4. Qué haríamos distinto
5. Números: cantidad de sprites, frames, tiles, horas
```

* Los criterios de evaluación están en [evaluación y rúbricas](evaluacion.md)

## Seminarios

1. **Pixel art en la industria**: charla con artistas que trabajan en juegos publicados; revisión de portfolios
2. **Animación avanzada y efectos**: sesión práctica de animación de combate y VFX con revisión en vivo

## Salida laboral y portfolio

* Ver [Industria, portfolio y trabajo profesional](industria.md)
* Pieza mínima de portfolio al terminar la carrera:
  * Lámina del personaje con todas sus animaciones (GIF)
  * Mockup / captura del nivel
  * Tileset presentado (con el autotile en uso)
  * Video corto del juego en movimiento
