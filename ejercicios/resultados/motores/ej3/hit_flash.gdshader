// Ejercicio 3 (Motores): flash de daño.
shader_type canvas_item;

uniform vec4 color_flash : source_color = vec4(1.0, 1.0, 1.0, 1.0);
uniform float intensidad : hint_range(0.0, 1.0) = 0.0;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	COLOR = vec4(mix(c.rgb, color_flash.rgb, intensidad), c.a);
}
