# Resolución — Ejercicio 1: Del boceto al sprite

[Ver consigna](../../../consignas/sprites/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Ejemplo de proceso completo (héroe de plataformas):**
1. **8 siluetas** variando: cabeza grande o chica, con capa o sin capa, espada a la espalda o en la mano, bufanda larga, sombrero. Elegida: cabeza grande, **bufanda larga** (se mueve en la animación y da dirección) y espada corta
2. **Versión en alta** (lápiz o digital): ropa, cara, detalles
3. **Redibujado a 32×32** decidiendo qué sobrevive:

| Rasgo | ¿Sobrevive? | Cómo |
|---|---|---|
| Silueta (cabeza grande, bufanda) | Sí | Es lo que lo hace reconocible |
| Color dominante (bufanda roja) | Sí | Contrasta con el fondo verde y azul del juego |
| Elemento icónico (espada) | Sí, exagerado | 2 px más larga que en la proporción real |
| Botones, pliegues, pestañas | No | A 32 px son ruido |

4. **Prueba de silueta:** se entiende hacia dónde mira (la bufanda cae hacia atrás) y qué lleva (la espada sobresale)
5. **Prueba en grises:** cabeza (clara), torso (medio) y piernas (oscuro) separados por valor

Ver el ejemplo de la teoría: [sprite y silueta](../../../../assets/sprites/heroe_silueta.png).

## Cómo se llega

* **Redibujar**, nunca reducir el dibujo grande con un filtro: la reducción produce píxeles mezclados y borrosos

## Errores frecuentes

* Reducir el dibujo en alta y "limpiar" el resultado
* Querer conservar todos los detalles
* Silueta que no se lee porque los brazos están pegados al cuerpo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 8 siluetas variadas | 2 |
| Versión en alta | 1 |
| Sprite redibujado con decisiones explicadas | 3 |
| Prueba de silueta superada | 2 |
| Prueba de grises superada | 2 |
