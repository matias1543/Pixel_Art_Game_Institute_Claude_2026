# Resolución — Ejercicio 1: Proyecto pixel perfect en Godot

[Ver consigna](../../../consignas/motores/ej1.md)

Ver [`project_settings.md`](project_settings.md) y [`heroe.gd`](heroe.gd).

**Verificación:** en 1280×720 la escala es ×4 sin bordes; en 1920×1080, ×6. En una ventana de tamaño no múltiplo, `scale_mode = integer` agrega bordes negros en lugar de deformar píxeles.

**Detalle importante:** el cuerpo se mueve con decimales (física suave) y solo el **dibujo** se redondea, corrigiendo la posición local del sprite.
