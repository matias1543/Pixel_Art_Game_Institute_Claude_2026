// Ejercicio 3 (Motores): palette swap por comparación de colores.
// No requiere redibujar el sprite: se indican los colores originales y sus reemplazos.
// Para muchas variantes conviene la versión por índice (ver teoría de motores).
shader_type canvas_item;

const int MAX_COLORES = 8;
uniform vec4 originales[MAX_COLORES] : source_color;
uniform vec4 reemplazos[MAX_COLORES] : source_color;
uniform int cantidad = 4;
uniform float tolerancia = 0.01;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	COLOR = c;
	for (int i = 0; i < MAX_COLORES; i++) {
		if (i >= cantidad) {
			break;
		}
		if (distance(c.rgb, originales[i].rgb) < tolerancia) {
			COLOR = vec4(reemplazos[i].rgb, c.a);
			break;
		}
	}
}
