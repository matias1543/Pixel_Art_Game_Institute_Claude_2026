# Ajustes de `project.godot` (Godot 4.3+)

Se configuran desde *Project > Project Settings* (activar *Advanced Settings*). En el archivo quedan así:

```ini
[display]

window/size/viewport_width=320
window/size/viewport_height=180
window/size/window_width_override=1280
window/size/window_height_override=720
window/stretch/mode="viewport"
window/stretch/aspect="keep"
window/stretch/scale_mode="integer"

[rendering]

textures/canvas_textures/default_texture_filter=0
2d/snap/snap_2d_transforms_to_pixel=true
```

* `default_texture_filter=0` es **Nearest**
* `scale_mode="integer"` existe desde Godot 4.2
* Con `mode="viewport"` todo se renderiza a 320×180 y se escala: es lo más fiel al pixel art

## Acciones de input

*Project Settings > Input Map*: crear `izquierda`, `derecha`, `saltar` (o usar las `ui_*` que trae Godot).

## Escena `heroe.tscn`

```
Heroe (CharacterBody2D)   ← script heroe.gd
├── AnimatedSprite2D      ← SpriteFrames con animaciones idle, walk, jump_up, jump_fall
└── CollisionShape2D      ← RectangleShape2D de 10x22 (más chico que el dibujo)
```
