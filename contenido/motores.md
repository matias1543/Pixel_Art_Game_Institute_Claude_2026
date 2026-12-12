# PA13 — Integración en motores

> **Departamento:** Animación y Arte Técnico · **Profesor responsable:** Profesor de Technical Art · **Clases:** 3 · **Correlativas:** PA08, PA10
>
> **Objetivos de aprendizaje**
> * Configurar Unity, Godot o GameMaker para mostrar pixel art sin distorsión
> * Resolver movimiento sub-píxel y cámara
> * Usar shaders útiles para pixel art (flash, contorno, cambio de paleta)
>
> **Conocimientos previos:** PA08, PA10. Programar **no** es obligatorio: cada ejercicio tiene una ruta sin código
>
> **Nota del departamento:** si programás, las resoluciones dan **guía y pseudocódigo** y la implementación completa queda para comparar después; evitá la sobreingeniería (un script de 20 líneas que resuelve el problema es mejor que un sistema genérico). Si no programás, la parte esencial es la **configuración** del motor, que no requiere código, y los shaders se pueden usar ya hechos entendiendo qué hacen

> 🎬 **Video de la clase:** [Integración en motores, con Pixi (1:15)](../videos/PA13_integracion_en_motores.mp4) · verlo antes o después de leer

## Principios

* El motor tiene que mostrar el pixel art **exactamente como lo dibujaste**. Los tres enemigos:
  1. **Filtrado** (bilinear/trilinear): desenfoca los píxeles → usar **filtro de punto / nearest**
  2. **Escalado no entero**: píxeles de distinto tamaño → resolución base + **escala entera**
  3. **Compresión** de texturas: altera colores → **sin compresión** (o compresión sin pérdida)
* Además: **movimiento sub-píxel** (sprites que "tiemblan"), **rotaciones** (rompen la grilla) y **sangrado** entre frames de una sprite sheet (*bleeding*)

## Unity

### Importación de sprites

| Opción | Valor |
|---|---|
| Texture Type | Sprite (2D and UI) |
| Sprite Mode | Single o **Multiple** (sprite sheets) |
| **Pixels Per Unit (PPU)** | El tamaño del tile (ej. 16): así 1 tile = 1 unidad de Unity |
| **Filter Mode** | **Point (no filter)** |
| **Compression** | **None** |
| Generate Mip Maps | Desactivado |
| Wrap Mode | Clamp |

* Crear un **Preset** con esta configuración y asignarlo por defecto en *Project Settings > Preset Manager* para no repetirlo en cada archivo
* **Sprite Editor > Slice > Grid By Cell Size** para cortar sprite sheets
* El paquete **2D Aseprite Importer** permite arrastrar archivos `.aseprite` directamente: importa capas, frames y tags como animaciones

### Pixel Perfect Camera

* Componente **Pixel Perfect Camera** (en URP con el 2D Renderer):
  * **Assets Pixels Per Unit**: el mismo PPU de los sprites
  * **Reference Resolution**: la resolución base (ej. 320×180)
  * **Crop Frame**: agregar bordes negros si la pantalla no es múltiplo
  * **Grid Snapping**: *Pixel Snapping* (ajusta los sprites a la grilla) o *Upscale Render Texture* (renderiza en baja resolución y escala; lo más fiel, también para rotaciones)

### Animación y tilemaps

* **Animator** con clips generados desde los frames (o desde el importador de Aseprite)
* **Tilemap** + **Tile Palette** para pintar niveles; **Rule Tile** del paquete *2D Tilemap Extras* para autotiling
* Tilemaps con **Sprite Atlas** y padding para evitar líneas entre tiles

## Godot 4

### Configuración del proyecto

| Ajuste (*Project Settings*) | Valor |
|---|---|
| Display > Window > Size > Viewport Width/Height | Resolución base (ej. 320×180) |
| Display > Window > Size > Window Width/Height Override | Tamaño de ventana inicial (ej. 1280×720) |
| Display > Window > **Stretch > Mode** | **viewport** (renderiza en baja resolución: lo más fiel) o *canvas_items* |
| Display > Window > Stretch > Aspect | keep |
| Display > Window > **Stretch > Scale Mode** | **integer** (escala entera) |
| Rendering > Textures > Canvas Textures > **Default Texture Filter** | **Nearest** |
| Rendering > 2D > Snap 2D Transforms to Pixel / Snap 2D Vertices to Pixel | Activados (según el caso) |

* Importación: desactivar compresión con pérdida (*Compress Mode: Lossless*), que es lo habitual para texturas 2D

### Nodos

* `Sprite2D` (con `hframes`/`vframes` para sprite sheets), `AnimatedSprite2D` + `SpriteFrames`, `AnimationPlayer`
* `TileMapLayer` + `TileSet` con **Terrains** para autotiling
* `NinePatchRect` para UI
* `CanvasLayer` para HUD; `ParallaxBackground` / `Parallax2D` para fondos

### Importar desde Aseprite

* Plugins de la comunidad (por ejemplo *Aseprite Wizard*) importan archivos `.aseprite` con sus tags como animaciones
* Alternativa: exportar sprite sheet + JSON desde Aseprite y cortar con `hframes`

## GameMaker

* *Game Options > Graphics*: desactivar **Interpolate colours between pixels**
* Sprites con frames (importar tiras con *Import Strip Image*)
* Cámaras y *viewports*: viewport = resolución base × escala entera
* **Tile Sets** con **Auto Tiling** (16 o 47 tiles)

## Movimiento y cámara

* Si un sprite se mueve en posiciones con decimales, puede "temblar" o verse desalineado con el fondo
* Opciones:
  * **Redondear la posición de dibujo** (no la posición lógica) a enteros de píxel
  * Renderizar a baja resolución (viewport/upscale) y escalar al final
  * La cámara también se redondea; para un seguimiento suave sin tirones algunos juegos renderizan a baja resolución con un margen y desplazan la imagen final en sub-píxeles (técnica avanzada)
* **Rotaciones y escalados** en tiempo real rompen la grilla: preferir frames dibujados (ej. 8 direcciones) o renderizar todo en baja resolución para que se mantengan los píxeles

**Ejemplo (Godot, GDScript):** posición lógica con decimales, dibujo redondeado

```gdscript
extends CharacterBody2D

@export var velocidad := 60.0
@onready var sprite: Sprite2D = $Sprite2D

var posicion_real := Vector2.ZERO

func _ready() -> void:
	posicion_real = global_position

func _physics_process(delta: float) -> void:
	var dir := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	posicion_real += dir * velocidad * delta
	global_position = posicion_real.round()  # siempre en un píxel entero
```

## Shaders útiles

* Ejemplos en el lenguaje de shaders de **Godot** (`canvas_item`). La misma lógica se puede hacer en Shader Graph de Unity

**Flash de daño (hit flash)**
```glsl
shader_type canvas_item;

uniform vec4 color_flash : source_color = vec4(1.0);
uniform float intensidad : hint_range(0.0, 1.0) = 0.0;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	COLOR = vec4(mix(c.rgb, color_flash.rgb, intensidad), c.a);
}
```

**Contorno de 1 píxel**
```glsl
shader_type canvas_item;

uniform vec4 color_contorno : source_color = vec4(0.1, 0.1, 0.17, 1.0);

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	vec2 p = TEXTURE_PIXEL_SIZE;
	float vecinos = texture(TEXTURE, UV + vec2(p.x, 0.0)).a
	              + texture(TEXTURE, UV - vec2(p.x, 0.0)).a
	              + texture(TEXTURE, UV + vec2(0.0, p.y)).a
	              + texture(TEXTURE, UV - vec2(0.0, p.y)).a;
	if (c.a < 0.5 && vecinos > 0.0) {
		COLOR = color_contorno;
	} else {
		COLOR = c;
	}
}
```
* El sprite necesita **1 píxel de margen transparente** alrededor para que el contorno no se corte

**Palette swap** (cambio de paleta)
* El sprite se dibuja con colores "índice": el canal rojo guarda el número del color (0, 1, 2…) en escala. Una textura de paleta de N×1 píxeles define los colores reales
```glsl
shader_type canvas_item;

uniform sampler2D paleta : filter_nearest;   // textura de N x 1
uniform float cantidad_colores = 16.0;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	float indice = floor(c.r * 255.0 + 0.5);           // 0..N-1 guardado en el rojo
	vec2 uv_paleta = vec2((indice + 0.5) / cantidad_colores, 0.5);
	COLOR = vec4(texture(paleta, uv_paleta).rgb, c.a);
}
```
* Cambiando la textura `paleta` se obtienen variantes (jugador 2, enemigos de élite, estados)

## Luces 2D y normal maps

* Unity (URP 2D Lights) y Godot (`PointLight2D`, `DirectionalLight2D`) permiten iluminar sprites
* Con **normal maps** dibujados o generados, los sprites reaccionan a la luz como si tuvieran volumen
* Cuidado: la luz dinámica suaviza y mezcla colores fuera de la paleta. Usarla con criterio o cuantizar el resultado con un shader

## Ejemplos resueltos

### Ejemplo resuelto: escala entera en una ventana cualquiera
* Juego a 320×180 en una ventana de 1000×700: 1000 / 320 = 3,1 y 700 / 180 = 3,9 → escala **×3** → imagen de 960×540 centrada, con bordes de 20 px a los costados y 80 px arriba y abajo. Sin deformación

### Ejemplo resuelto: por qué tiembla un sprite
* El personaje se mueve 1,5 px por frame. Si el dibujo se redondea cada frame, avanza 1, 2, 1, 2 px: se ve un temblor. Solución: mantener la posición lógica con decimales y redondear **solo el dibujo**, y mover la cámara con el mismo criterio

![Escalado entero y no entero](../assets/motores/escalado.png)

### Contraejemplo
* Importar las texturas con filtro bilineal: todo el arte queda borroso, como en el tercer panel de la imagen

## Errores frecuentes
* Filtro bilineal o compresión activados
* Escala no entera
* Sprites que tiemblan por posiciones con decimales
* Shaders o luces que rompen la paleta sin intención

## Actividades prácticas
* [Ejercicios de PA13](../ejercicios/consignas/motores/README.md) · [Resoluciones](../ejercicios/resultados/motores/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Fidelidad pixel perfect en distintas resoluciones
* Solución razonada al movimiento sub-píxel
* Shaders funcionando y entendidos (no copiados)
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [Unity — 2D Pixel Perfect](https://docs.unity3d.com/Packages/com.unity.2d.pixel-perfect@latest)
* [Unity — 2D Aseprite Importer](https://docs.unity3d.com/Packages/com.unity.2d.aseprite@latest)
* [Godot — Multiple resolutions](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html)
* [Godot — Shading language (canvas_item)](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/canvas_item_shader.html)
* [GameMaker — Manual](https://manual.gamemaker.io/)

## Autoevaluación
1. ¿Cuáles son los tres ajustes de importación imprescindibles para pixel art?
2. ¿Qué significa Pixels Per Unit en Unity y qué valor le darías?
3. ¿Qué diferencia hay entre los modos de stretch *viewport* y *canvas_items* en Godot?
4. ¿Por qué un sprite puede "temblar" al moverse y cómo se soluciona?
5. Explicá cómo funciona un palette swap con shader.

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Filtro **Nearest** o **Point** (sin suavizado), **sin compresión** y **sin mipmaps**.
2. Cuántos píxeles de la textura equivalen a una unidad del mundo. Conviene que sea el **tamaño del tile** (por ejemplo, 16): un tile = una unidad.
3. *viewport* renderiza todo a la resolución base y escala la imagen final: fidelidad total a la grilla. *canvas_items* renderiza a la resolución de la ventana: permite movimientos y rotaciones más suaves, pero los píxeles pueden no respetar la grilla.
4. Porque la posición tiene decimales y el dibujo se redondea de forma irregular, o la cámara se mueve con decimales. Se soluciona redondeando el dibujo (no la física) y usando una cámara pixel perfect.
5. El shader lee el color (o el índice guardado en un canal) de cada píxel y lo reemplaza por el color correspondiente de una paleta nueva (una textura o una lista de colores).

</details>
