# Resolución — Ejercicio 2: Materiales

[Ver consigna](../../../consignas/luz/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Barril de 32×32 en 5 materiales, luz desde arriba a la izquierda:**

| Material | Rampa (oscuro → claro) | Recursos | Brillo |
|---|---|---|---|
| **Madera** | `#3b2420` `#5d3a2a` `#8a5a3a` `#b8834f` | Vetas verticales siguiendo los listones; nudos como clusters oscuros de 2–3 px | Suave, sin brillo puntual |
| **Piedra** | `#2b2a38` `#4d4a5e` `#77738a` `#a8a4b8` | Bordes astillados, grietas oscuras de 1 px que se cortan, manchas de dithering por clusters | Casi nulo |
| **Metal** | `#1a1c2c` `#4d5468` `#8b93a8` `#d6dbe8` `#ffffff` | **Contraste máximo**: el oscuro y el claro se tocan; refleja el entorno (un poco de color del piso en la parte baja) | Duro, 1–2 px blancos |
| **Oro** | `#3d2110` `#7a4a18` `#c88a24` `#f2c25c` `#fff3c4` | Igual que el metal, pero toda la rampa cálida | Duro y cálido |
| **Cristal** | `#264d6e` `#3e7fc1` `#79c3e8` `#e8f6ff` | Se ve el fondo a través (colores del fondo dentro de la forma, desplazados); borde claro del lado de la sombra | Duro, con un segundo brillo reflejado abajo |

**Qué diferencia a los materiales:** el **contraste** de la rampa (alto en metal, bajo en madera y piedra), la **forma del brillo** (duro y chico en metal, inexistente en piedra) y la **textura** (vetas, grietas o transparencia). El color solo no alcanza: un barril gris con rampa suave parece piedra aunque se pinte "metal".

## Cómo se llega

1. Dibujá el barril una sola vez en escala de grises con la luz bien resuelta
2. Duplicalo 5 veces y cambiá en cada copia la rampa, el contraste y la textura
3. Mirá las 5 versiones a tamaño real: ¿se distingue cada material sin leer el rótulo?

## Errores frecuentes

* Cambiar solo el color: todos parecen el mismo material pintado
* Brillos duros en madera o piedra
* Metal con poco contraste: se ve como plástico

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Misma forma y misma luz en los 5 | 2 |
| Cada material se reconoce sin rótulo | 4 |
| Rampas y recursos documentados | 2 |
| Brillos coherentes con cada material | 2 |
