extends Node2D
# PA13. Los controles cambian una variable a la vez.
const MARCHA = preload("res://caminar.png")
const REPOSO = preload("res://reposo.png")
const PISO = preload("res://suelo.png")
const CARTAS = preload("res://cartas.png")
const Y_PISO = 128
const VECINOS = [Vector2i.UP, Vector2i.RIGHT, Vector2i.DOWN, Vector2i.LEFT]
var cadete := AnimatedSprite2D.new()
var mapa := TileMapLayer.new()
var hud := Label.new()
var x_real := 72.0
var velocidad := 20.0
var lineal := false
var automatico := false
var sentido := 1

func recorte(textura: Texture2D, x: int, y: int, w: int, h: int) -> AtlasTexture:
    var a := AtlasTexture.new()
    a.atlas = textura
    a.region = Rect2(x, y, w, h)
    return a

func preparar_cadete() -> void:
    var clips := SpriteFrames.new()
    clips.remove_animation("default")
    clips.add_animation("reposo")
    clips.set_animation_speed("reposo", 10.0)
    for i in range(4):
        var duracion := 2.4 if i % 2 == 0 else 1.4
        clips.add_frame("reposo", recorte(REPOSO, i * 24, 0, 24, 24), duracion)
    clips.add_animation("caminar")
    clips.set_animation_speed("caminar", 10.0)
    for i in range(8):
        clips.add_frame("caminar", recorte(MARCHA, i * 24, 0, 24, 24))
    cadete.sprite_frames = clips
    cadete.position = Vector2(x_real, Y_PISO - 10)
    add_child(cadete)
    cadete.play("reposo")

func preparar_piso() -> void:
    var atlas := TileSetAtlasSource.new()
    atlas.texture = PISO
    atlas.texture_region_size = Vector2i(16,16)
    for i in range(16):
        atlas.create_tile(Vector2i(i % 4, i >> 2))
    var juego := TileSet.new()
    juego.tile_size = Vector2i(16,16)
    juego.add_source(atlas, 0)
    mapa.tile_set = juego
    add_child(mapa)
    var suelo := Rect2i(0, 8, 20, 4)
    for y in range(8, 12):
        for x in range(20):
            var c := Vector2i(x,y)
            var indice := 0
            for k in range(4):
                if suelo.has_point(c + VECINOS[k]):
                    indice |= 1 << k
            mapa.set_cell(c, 0, Vector2i(indice % 4, indice >> 2))

func _ready() -> void:
    preparar_piso()
    preparar_cadete()
    var carta := Sprite2D.new()
    carta.texture = recorte(CARTAS, 8, 0, 8, 8)
    carta.position = Vector2(252, 118)
    add_child(carta)
    # La copia grande de la derecha hace visible el efecto del filtro.
    var estudio := Sprite2D.new()
    estudio.name = "Ampliacion"
    estudio.texture = recorte(CARTAS, 8, 0, 8, 8)
    estudio.position = Vector2(270, 52)
    estudio.scale = Vector2(6,6)
    add_child(estudio)
    add_child(hud)
    hud.position = Vector2(12,10)
    hud.add_theme_font_size_override("font_size", 10)
    actualizar_hud()

func _draw() -> void:
    draw_rect(Rect2(0,0,320,180), Color("141930"))
    for i in range(16):
        var h := 18 + (i * 7) % 23
        draw_rect(Rect2(i * 20, Y_PISO-h,19,h), Color("252b4c"))
        draw_rect(Rect2(i * 20+5,Y_PISO-h+6,3,5),Color("384361"))
    for i in range(40):
        draw_rect(Rect2(i * 8 + 3, Y_PISO-1, 1,1), Color("ffcf78"))

func actualizar_hud() -> void:
    var filtro := "Lineal" if lineal else "Vecino"
    hud.text = "CORREO NOCTURNO   /   PA13\nFlechas  Mover     A  Automático\nV  %d px/s     F  %s\nR  Reiniciar" % [int(velocidad),filtro]

func _unhandled_key_input(event: InputEvent) -> void:
    if not (event is InputEventKey) or not event.pressed or event.echo:
        return
    match event.keycode:
        KEY_F:
            lineal = not lineal
            texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR if lineal else CanvasItem.TEXTURE_FILTER_NEAREST
        KEY_A:
            automatico = not automatico
        KEY_V:
            velocidad = 40.0 if velocidad == 20.0 else 20.0
        KEY_R:
            x_real = 72.0
            automatico = false
            velocidad = 20.0
            sentido = 1
            lineal = false
            texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
            cadete.flip_h = false
    actualizar_hud()

func _physics_process(delta: float) -> void:
    var d := Input.get_axis("ui_left", "ui_right")
    if automatico:
        if x_real >= 306:
            sentido = -1
        elif x_real <= 14:
            sentido = 1
        d = float(sentido)
    x_real = clampf(x_real + d * delta * velocidad, 13.0, 307.0)
    cadete.position.x = roundf(x_real)
    if d != 0.0:
        cadete.flip_h = d < 0.0
        cadete.play("caminar")
    else:
        cadete.play("reposo")
