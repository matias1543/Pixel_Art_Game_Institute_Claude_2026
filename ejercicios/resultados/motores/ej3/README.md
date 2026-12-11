# Resolución — Ejercicio 3: Shaders

[Ver consigna](../../../consignas/motores/ej3.md)

## Guía (intentá implementarlo con esto antes de mirar el código)

**Flash de daño:** mezclar el color de la textura con un color de flash según una intensidad (0 a 1), conservando la transparencia.
```
color_final.rgb = mezclar(textura.rgb, color_flash.rgb, intensidad)
color_final.a   = textura.a
```
* Desde el script: poner la intensidad en 1 y volverla a 0 después de 0,1 s. En pixel art se ve mejor **duro** (sin fundido)

**Contorno de 1 píxel:** un píxel transparente se pinta del color del contorno si **alguno de sus 4 vecinos** es opaco.
```
si textura.a < 0.5:
    vecinos = alfa(arriba) + alfa(abajo) + alfa(izquierda) + alfa(derecha)   # usando el tamaño de un píxel
    si vecinos > 0: pintar color_contorno
```
* El sprite necesita **1 px transparente** alrededor (si no, el contorno se corta)

**Cambio de paleta:** dos enfoques, elegí y justificá:
1. **Comparar colores**: si el color del píxel se parece a un "original", reemplazarlo por su "reemplazo" (simple, pocos colores)
2. **Por índice**: el sprite guarda el número de color en el canal rojo y una textura de paleta define los colores reales (escala mejor; está en la teoría de PA13)

**En Unity** se arma lo mismo con Shader Graph (*Sprite Unlit*): `Lerp` para el flash; muestrear la textura desplazada con el *Texel Size* para el contorno.

<details>
<summary>Implementación completa en Godot (abrir después de intentarlo)</summary>

* [`hit_flash.gdshader`](hit_flash.gdshader)
* [`contorno.gdshader`](contorno.gdshader)
* [`palette_swap.gdshader`](palette_swap.gdshader) (versión por comparación)
* [`enemigo.gd`](enemigo.gd) (uso desde un script)

</details>
