# PA14 — Producción y pipeline

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Dirección de Arte (con el Departamento de Producción y Gestión) · **Clases:** 2 · **Correlativas:** PA13
>
> **Objetivos de aprendizaje**
> * Escribir una guía de estilo que mantenga la coherencia
> * Organizar archivos, nomenclatura y exportación
> * Automatizar tareas repetitivas
> * Estimar el trabajo de arte
>
> **Conocimientos previos:** PA13

> 🎬 **Video de la clase:** [Producción y pipeline, con Pixi (1:10)](../videos/PA14_produccion_y_pipeline.mp4) · verlo antes o después de leer

## La guía de estilo (art bible)

* Documento que garantiza que **todo el arte del juego** parezca hecho por la misma mano. Plantilla:

```
1. Visión: palabras clave, referencias, qué sí y qué no
2. Especificaciones técnicas
   - Resolución base y escala
   - Tamaño de tile y de personajes
   - Pixels per unit, pivotes
3. Paleta del juego (archivo .hex / .gpl) y reglas de uso
   - Colores reservados (peligro, interactivo, coleccionable)
   - Paletas por zona
4. Línea y contorno: tipo de outline, selout, AA sí/no
5. Luz: dirección, cantidad de tonos por material
6. Personajes: proporciones, hoja de ejemplo, vistas
7. Entornos: tiles, capas de profundidad, contraste por capa
8. Animación: timing de referencia, cantidad de frames por acción
9. VFX: reglas de color y duración
10. UI: escala, fuentes, íconos
11. Ejemplos de lo que NO hay que hacer
```

## Nomenclatura y carpetas

* Archivo fuente (`.aseprite`) separado de los exportados (`.png`, `.json`)
* Nombres en minúsculas, sin espacios ni acentos: `categoria_nombre_variante`

```
arte/
  fuentes/                 ← archivos .aseprite (versionados)
    personajes/heroe.aseprite
    enemigos/slime.aseprite
    tiles/bosque.aseprite
  exportados/              ← lo que usa el motor (generado)
    personajes/heroe_sheet.png
    personajes/heroe_sheet.json
  paletas/juego_32.hex
  guia_de_estilo.md
```

* Tags de animación con nombres que el código entienda: `idle`, `walk`, `run`, `attack_1`, `hurt`, `death`

## Sprite sheets y atlas

* **Sprite sheet**: todos los frames de un sprite en una imagen
* **Texture atlas**: muchos sprites distintos en una sola textura (optimiza el dibujado)
* Cuidados:
  * **Padding** (separación) de 1–2 px entre frames
  * **Extrude** (repetir el borde) en tiles para evitar líneas finas entre tiles al mover la cámara
  * Tamaños de atlas en potencias de 2 si la plataforma lo requiere
* Unity: *Sprite Atlas*; Godot: atlas automáticos o *AtlasTexture*; herramientas externas: TexturePacker

## Automatización

* Exportar a mano 200 archivos es lento y genera errores: automatizar con la **CLI de Aseprite**

```bash
#!/usr/bin/env bash
# exportar_todo.sh — exporta cada .aseprite a sprite sheet + JSON
for f in arte/fuentes/**/*.aseprite; do
  rel="${f#arte/fuentes/}"
  out="arte/exportados/${rel%.aseprite}"
  mkdir -p "$(dirname "$out")"
  aseprite -b "$f" \
    --sheet "${out}_sheet.png" --sheet-type packed \
    --data "${out}_sheet.json" --format json-array \
    --list-tags --shape-padding 1
done
```
(Requiere `shopt -s globstar` en bash para que `**` busque en subcarpetas)

* **Scripts de Lua** dentro de Aseprite. Ejemplo: generar una rampa con hue shift en la paleta

```lua
-- rampa_hue_shift.lua : agrega una rampa de N colores a la paleta activa
local spr = app.activeSprite
if not spr then return app.alert("Abrí un sprite primero") end

local d = Dialog("Rampa con hue shift")
d:color{ id="base", label="Color base", color=app.fgColor }
d:number{ id="n", label="Cantidad", text="5", decimals=0 }
d:number{ id="shift", label="Hue shift total (°)", text="40", decimals=0 }
d:button{ id="ok", text="Crear" }
d:show()
local data = d.data
if not data.ok then return end

local base = data.base
local n = math.max(2, data.n)
local pal = spr.palettes[1]
local inicio = #pal
pal:resize(inicio + n)

for i = 0, n - 1 do
  local t = i / (n - 1)                      -- 0 = sombra, 1 = luz
  local h = (base.hsvHue - data.shift / 2 + data.shift * t) % 360
  local s = math.max(0, math.min(1, base.hsvSaturation * (1.1 - 0.4 * math.abs(t - 0.5) * 2)))
  local v = math.max(0, math.min(1, 0.2 + 0.8 * t))
  pal:setColor(inicio + i, Color{ hue=h, saturation=s, value=v, alpha=255 })
end
app.refresh()
```
* Nota: el desplazamiento de hue en este script va de "más frío" a "más cálido" solo si el color base está en la zona adecuada del círculo; ajustá el signo de `shift` según el tono base

## Control de versiones

* **Git + Git LFS** para `.aseprite`, `.png`, `.psd`
* Los archivos binarios no se pueden fusionar: **acordar quién edita qué** (o usar el *lock* de Git LFS: `git lfs lock archivo`)
* Commits por asset o por tarea, con mensajes claros

## Flujo de trabajo en equipo

1. **Lista de assets** (planilla): nombre, tipo, tamaño, frames, estado, responsable
2. **Placeholder**: rectángulos de color con el tamaño correcto para que programación avance
3. **Primera versión** en el juego (no en el editor: el contexto cambia todo)
4. **Revisión** con el equipo (dirección de arte, diseño)
5. **Pulido** y versión final
6. Integración con pivote, hitbox y nombres de animación correctos

## Estimación de tiempos

* Referencias orientativas (cambian mucho según tamaño, estilo y experiencia):

| Asset | Tiempo aproximado |
|---|---|
| Ícono 16×16 | 15–45 min |
| Personaje 32×32 estático | 2–4 hs |
| Ciclo de caminata (8 frames, 32 px) | 3–6 hs |
| Set completo de un personaje de plataformas (10–12 animaciones) | 2–4 semanas |
| Tileset básico de una zona (con autotile y variaciones) | 1–2 semanas |
| Fondo de parallax (3–4 capas) | 3–7 días |
| Retrato de diálogo (64×64) con 4 expresiones | 1–2 días |

* Sumar siempre **revisiones e integración** (30–50 % extra)

## Ejemplos resueltos

### Ejemplo resuelto: estimación de horas
* 8 enemigos × 4 animaciones × 5 frames = **160 frames**. Si medís que tardás 25 minutos por frame: 160 × 25 = 4.000 min ≈ **67 h**, más diseño, revisiones y un margen del 20 %

### Ejemplo resuelto: sprite sheet contra texture atlas
* **Sprite sheet**: todos los frames de un personaje en una grilla regular
* **Texture atlas**: muchos sprites distintos empaquetados en una textura, con un archivo de datos que dice dónde está cada uno (menos espacio vacío, menos cambios de textura en el motor)

### Contraejemplo
* Dos artistas editando el mismo `.aseprite` el mismo día: Git no puede combinar archivos binarios y uno de los dos pierde su trabajo

## Errores frecuentes
* Guía de estilo genérica sin números ni ejemplos
* Exportar a mano cientos de archivos
* Estimar sin contar revisiones e integración
* Varias personas editando el mismo archivo binario

## Actividades prácticas
* [Ejercicios de PA14](../ejercicios/consignas/pipeline/README.md) · [Resoluciones](../ejercicios/resultados/pipeline/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Guía de estilo usable por otra persona
* Pipeline reproducible
* Lista de assets con estimación realista
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [Aseprite — CLI](https://www.aseprite.org/docs/cli/)
* [Aseprite — API de scripting en Lua](https://www.aseprite.org/api/)
* [TexturePacker](https://www.codeandweb.com/texturepacker)
* [Git LFS — locking](https://github.com/git-lfs/git-lfs/wiki/File-Locking)

## Autoevaluación
1. Nombrá 6 secciones de una guía de estilo.
2. ¿Qué diferencia hay entre una sprite sheet y un texture atlas?
3. ¿Para qué sirve el extrude en los tiles?
4. ¿Por qué hay que coordinar quién edita cada archivo `.aseprite`?
5. ¿Qué es un placeholder y por qué ayuda al equipo?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Por ejemplo: resolución y escala, paleta y uso del color, contorno, luz y sombreado, proporciones de personajes, animación (fps y cantidad de frames), UI y tipografía, y ejemplos de qué hacer y qué no.
2. La **sprite sheet** ordena los frames de una animación o personaje en una grilla; el **texture atlas** empaqueta muchos sprites distintos de forma optimizada, con un archivo de coordenadas.
3. Para repetir el borde de cada tile 1 px hacia afuera y evitar que aparezcan líneas finas entre tiles cuando la cámara se mueve o escala.
4. Porque son archivos binarios: Git no puede combinar dos versiones y una de las dos se pierde. Hay que asignar responsables o usar bloqueo de archivos (Git LFS locking).
5. Un asset provisorio (formas simples con el tamaño y los tiempos correctos) que permite programar y probar el juego antes de tener el arte final, y descubrir problemas de escala o legibilidad temprano.

</details>
