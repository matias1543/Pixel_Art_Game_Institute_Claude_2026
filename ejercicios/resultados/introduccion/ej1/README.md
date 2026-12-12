# Resolución — Ejercicio 1: Análisis de estilos

[Ver consigna](../../../consignas/introduccion/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

| Juego | Estilo | Resolución base (estimada) | Personaje | Colores | Contorno | Qué lo hace reconocible |
|---|---|---|---|---|---|---|
| *Shovel Knight* (Yacht Club, 2014) | Retro (inspirado en NES, con licencias) | 400×240 | ≈ 32×32 con armadura | Paleta tipo NES ampliada; pocos colores por sprite | Negro en personajes | Paleta NES, siluetas grandes y claras, animación expresiva |
| *Celeste* (2018) | Retro minimalista | 320×180 | ≈ 8×11 | Pocos por sprite | Oscuro, de color | Personaje mínimo, mucho trabajo de partículas y efectos |
| *Eastward* (Pixpil, 2021) | Hi-bit | Alta (escenas muy detalladas) | ≈ 32–48 | Muchos | Selout | Iluminación, fondos densos, mucho detalle ambiental |
| *Into the Breach* (Subset, 2018) | Isométrico | Baja, isométrica | ≈ 24–32 | Paleta limitada y saturada | Oscuro | Legibilidad táctica: cada unidad se reconoce al instante |

* Las cifras son **estimaciones** hechas con el método de abajo: si medís otra cosa en tu captura, lo importante es que muestres el cálculo

## Cómo se llega

1. Tomá una captura a **1920×1080** sin compresión fuerte (en lo posible, del propio juego, no de un video)
2. Ampliá la captura y buscá un borde recto del personaje: contá cuántos píxeles de pantalla mide **un** píxel del juego. Ejemplo: si cada píxel del juego mide 6×6 en pantalla, la resolución base es 1920 / 6 = **320** × 1080 / 6 = **180**
3. Contá el tamaño del personaje en píxeles del juego (ancho y alto del sprite en reposo)
4. Para los colores: recortá el personaje y contá los colores distintos (en Aseprite: *Sprite > Color Mode > Indexed* con la opción de paleta automática, o un contador de colores online)
5. Describí el contorno (negro, de color, selout, sin contorno) mirando el borde del personaje sobre fondos distintos

## Errores frecuentes

* Medir sobre un video de YouTube: la compresión borra los bordes y el escalado puede no ser entero
* Confundir "estilo retro" con baja resolución: *Shovel Knight* usa una resolución más alta que la NES real
* Describir el estilo con adjetivos ("lindo", "detallado") en lugar de rasgos concretos

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 4 juegos de estilos realmente distintos | 2 |
| Resolución estimada con el método explicado | 3 |
| Tamaño y colores del personaje medidos | 2 |
| Contorno bien identificado | 1 |
| Rasgos de estilo concretos (no adjetivos) | 2 |
