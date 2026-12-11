extends CharacterBody2D
## Ejercicio 1 (Motores): héroe de plataformas pixel perfect en Godot 4.
## La física usa posiciones con decimales; el sprite se dibuja siempre en un píxel entero.

@export var velocidad := 80.0          # píxeles por segundo
@export var fuerza_salto := 220.0
@export var gravedad := 600.0

@onready var sprite: AnimatedSprite2D = $AnimatedSprite2D


func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity.y += gravedad * delta

	if Input.is_action_just_pressed("ui_accept") and is_on_floor():
		velocity.y = -fuerza_salto

	var dir := Input.get_axis("ui_left", "ui_right")
	velocity.x = dir * velocidad
	move_and_slide()

	_actualizar_animacion(dir)


func _process(_delta: float) -> void:
	# El cuerpo puede estar en x = 103.37; el dibujo se corre para caer en un píxel entero.
	sprite.position = global_position.round() - global_position


func _actualizar_animacion(dir: float) -> void:
	if dir != 0.0:
		sprite.flip_h = dir < 0.0

	if not is_on_floor():
		sprite.play("jump_up" if velocity.y < 0.0 else "jump_fall")
	elif dir != 0.0:
		sprite.play("walk")
	else:
		sprite.play("idle")
