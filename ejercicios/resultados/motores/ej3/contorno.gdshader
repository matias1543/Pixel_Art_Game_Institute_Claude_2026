// Ejercicio 3 (Motores): contorno de 1 píxel activable.
// El sprite necesita 1 px de margen transparente alrededor.
shader_type canvas_item;

uniform vec4 color_contorno : source_color = vec4(0.96, 0.93, 0.82, 1.0);
uniform bool activo = false;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	COLOR = c;
	if (activo && c.a < 0.5) {
		vec2 p = TEXTURE_PIXEL_SIZE;
		float vecinos = texture(TEXTURE, UV + vec2(p.x, 0.0)).a
		              + texture(TEXTURE, UV - vec2(p.x, 0.0)).a
		              + texture(TEXTURE, UV + vec2(0.0, p.y)).a
		              + texture(TEXTURE, UV - vec2(0.0, p.y)).a;
		if (vecinos > 0.0) {
			COLOR = color_contorno;
		}
	}
}
