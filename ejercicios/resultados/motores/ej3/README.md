# Resolución — Ejercicio 3: Shaders

[Ver consigna](../../../consignas/motores/ej3.md)

Ver [`hit_flash.gdshader`](hit_flash.gdshader), [`contorno.gdshader`](contorno.gdshader), [`palette_swap.gdshader`](palette_swap.gdshader) y [`enemigo.gd`](enemigo.gd).

**Notas:**
* El flash se ve mejor "duro" (encendido y apagado, sin fundido) en pixel art
* El contorno necesita **1 px transparente** alrededor del sprite en la sprite sheet
* Esta versión del palette swap compara colores (práctica para pocos colores); la versión por índice de la teoría escala mejor para muchas variantes
* En Unity: los mismos efectos se arman con **Shader Graph** (*Sprite Unlit*): `Lerp` entre la textura y el color de flash; para el contorno, muestrear la textura desplazada en 4 direcciones con el `Texel Size`
