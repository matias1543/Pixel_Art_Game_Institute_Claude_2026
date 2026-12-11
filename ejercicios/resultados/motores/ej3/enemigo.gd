extends CharacterBody2D
## Ejercicio 3 (Motores): usa los shaders de hit flash y contorno.
## El AnimatedSprite2D tiene un ShaderMaterial con hit_flash.gdshader.
## Un Sprite2D hijo "Resaltado" (o el mismo sprite con otro material) usa contorno.gdshader.

@export var vida := 3
@export var duracion_flash := 0.1

@onready var sprite: AnimatedSprite2D = $AnimatedSprite2D
@onready var area_mouse: Area2D = $AreaMouse   # Area2D con input_pickable = true

var _tween: Tween


func _ready() -> void:
	area_mouse.mouse_entered.connect(func(): _set_contorno(true))
	area_mouse.mouse_exited.connect(func(): _set_contorno(false))


func recibir_danio(cantidad: int) -> void:
	vida -= cantidad
	_flash()
	if vida <= 0:
		sprite.play("death")
		set_physics_process(false)


func _flash() -> void:
	var mat := sprite.material as ShaderMaterial
	if _tween:
		_tween.kill()
	mat.set_shader_parameter("intensidad", 1.0)
	_tween = create_tween()
	# Un flash "duro" se ve mejor en pixel art: se mantiene y se apaga de golpe
	_tween.tween_interval(duracion_flash)
	_tween.tween_callback(func(): mat.set_shader_parameter("intensidad", 0.0))


func _set_contorno(activo: bool) -> void:
	var mat := $Resaltado.material as ShaderMaterial
	mat.set_shader_parameter("activo", activo)
