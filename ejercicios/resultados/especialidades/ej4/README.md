# Resolución — Ejercicio 4: Desafío PICO-8

[Ver consigna](../../../consignas/especialidades/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**PICO-8 (128×128, 16 colores fijos):**
* Contorno con el **azul oscuro** (color 1) en lugar del negro (color 0): queda menos duro
* Personaje con los colores más saturados (rojo 8, amarillo 10) que **no** se usan en el fondo
* Entorno en verdes (3, 11) y marrones (4) con poco contraste
* Interactivos con el blanco (7) o el rosado (14) para que salten
* UI en una franja superior de 8 px con fuente de 3×5 o 4×6 y fondo negro

**Game Boy (4 tonos):**
* Fondo en los dos tonos claros
* Personaje con contorno en el más oscuro y relleno en el segundo
* Peligros con un patrón distinto (no hay color para diferenciarlos): pinchos, rayas
* UI sobre una franja sólida del tono más oscuro con texto en el más claro

**Lo que se aprende:** con la paleta fija, la legibilidad depende de **reservar** colores para funciones (personaje, peligro, interactivo) y de la forma.

## Cómo se llega

1. Cargá la paleta exacta (PICO-8 o Game Boy) en modo Indexed
2. Antes de dibujar, asigná a cada color una función
3. Dibujá la escena y verificá en grises

## Errores frecuentes

* Usar un color "parecido" que no está en la paleta
* Gastar los colores saturados en el fondo
* UI que tapa demasiado espacio de un lienzo tan chico

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Paleta fija respetada exactamente | 3 |
| Colores reservados por función | 3 |
| Personaje, entorno y UI legibles | 3 |
| UI económica | 1 |
