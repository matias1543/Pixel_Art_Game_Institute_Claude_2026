# Resolución — Ejercicio 1: Guía de estilo

[Ver consigna](../../../consignas/pipeline/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Ejemplo de guía de estilo (resumen de las secciones obligatorias):**

| Sección | Contenido de ejemplo |
|---|---|
| Resolución y escala | Base 320×180, escala entera; tiles de 16×16; personajes de 16×24 |
| Paleta | 16 colores ([paleta del curso](../../../../assets/color/paleta_curso_16.png)); `#d9763b` y `#9c4a4a` reservados para **peligro**; `#f2c25c` para **interactivos** |
| Contorno | Personajes e ítems: contorno `#1a1c2c` de 1 px; fondo: sin contorno |
| Luz | Desde arriba a la izquierda en todo el juego; sin pillow shading |
| Sombreado | 3 tonos por material + brillo; dithering solo en el cielo |
| Animación | 8–12 fps; idle de 4 frames, caminata de 8, ataque de 6–8 con smear |
| UI | Fuente de 7 px de mayúscula; paneles 9-slice con bordes de 8 px |

**Ejemplos de "no hacer" (con imagen):**
1. Pillow shading ([ejemplo](../../../../assets/luz/pillow_shading.png))
2. Escalado no entero o con filtro ([ejemplo](../../../../assets/motores/escalado.png))
3. Banding ([ejemplo](../../../../assets/luz/dithering_gradiente.png))

**Prueba de la guía:** alguien que no participó del proyecto lee la guía y dibuja un ítem; si queda coherente con el juego, la guía funciona.

## Cómo se llega

1. Copiá la [plantilla de guía de estilo](../../../../plantillas/guia-de-estilo.md)
2. Completá cada sección con **números** y **colores concretos**
3. Agregá los ejemplos visuales de sí y no
4. Hacé la prueba con otra persona

## Errores frecuentes

* "Personajes medianos", "colores vivos": sin números la guía no sirve
* No reservar colores para peligro e interactivos
* Sin ejemplos visuales

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Todas las secciones con especificaciones concretas | 4 |
| Paleta y reglas de uso de color | 2 |
| 3 ejemplos de "no hacer" con imagen | 2 |
| Prueba con otra persona | 2 |
