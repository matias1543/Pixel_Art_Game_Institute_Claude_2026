# Resolución — Ejercicio 3: Fuente bitmap

[Ver consigna](../../../consignas/ui/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Medidas de referencia:**

| Medida | Valor |
|---|---|
| Altura de mayúsculas | 7 px |
| Altura de minúsculas (x-height) | 5 px |
| Ascendentes (b, d, h, l) | 7 px |
| Descendentes (g, j, p, q, y) | 2 px por debajo de la línea base |
| Espacio entre letras | 1 px |
| Ancho de la `i` y la `l` | 1–2 px (fuente proporcional) |
| Ancho de la `m` y la `w` | 5 px |
| Acentos de minúsculas | Dentro del espacio de las ascendentes |
| Acentos de mayúsculas | 2 px **extra** arriba |
| Virgulilla de la ñ | 3 px de ancho |
| Interlineado | 11–12 px (7 + 2 de acentos + 2 de descendentes) |

**Párrafo de prueba (con todos los casos difíciles):**
> ¿Pagás vos? ¡Qué lío! —dijo Ñoño, y guardó el pingüino en la mochila.

* Contiene ¿ ¡ á é í ó ñ Ñ ü, mayúscula acentuada a principio de línea si se reordena, y letras con descendentes

**Exportación:**
* **BitFontMaker2**: dibujar cada glifo en la grilla, ajustar el ancho de cada letra y descargar el TTF
* **En el motor**: usar la fuente a un tamaño **múltiplo exacto** de su grilla y sin suavizado. Godot: *Antialiasing: None* en la importación. Unity TextMeshPro: *Render Mode: RASTER*

## Cómo se llega

1. Empezá por las letras que definen el estilo: `n`, `o`, `H`, `O`
2. Derivá las demás (la `h` de la `n`, la `d` de la `o`...)
3. Probá con el párrafo real dentro de un panel de diálogo, no con el alfabeto suelto

## Errores frecuentes

* No reservar altura para las mayúsculas acentuadas: los acentos se cortan
* Todas las letras del mismo ancho en una fuente que se pidió proporcional
* Usar la fuente a un tamaño no entero: se ve borrosa

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Todos los caracteres pedidos | 3 |
| Medidas consistentes y legibles | 3 |
| Párrafo de prueba en contexto | 2 |
| Exportación y uso en el motor sin suavizado | 2 |
