# Resolución — Ejercicio 3: Caminar y correr

[Ver consigna](../../../consignas/animacion/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Caminata de 8 frames (≈ 100 ms cada uno):**

| Frame | Pose | Cabeza | Brazos |
|---|---|---|---|
| 1 | Contacto: pie derecho adelante apoya el talón | Media | Brazo izquierdo adelante |
| 2 | Bajada: el peso cae sobre la pierna derecha | **Baja 1 px** | Se acercan al cuerpo |
| 3 | Paso: la pierna izquierda pasa por debajo | Media | Al costado |
| 4 | Subida: empuje con la derecha | **Sube 1 px** | Brazo derecho empieza a ir adelante |
| 5–8 | Igual que 1–4 con la otra pierna | | Opuestos |

**Carrera de 6 frames (≈ 80 ms):** contacto → impulso → **vuelo** (ningún pie toca el piso) → contacto opuesto → impulso → vuelo. Torso inclinado hacia adelante, brazos flexionados a 90°, mayor recorrido vertical (2 px).

**Checklist de revisión:**
* El pie de apoyo **no patina** (si el juego mueve al personaje por código, el pie acompaña el desplazamiento)
* Brazos en oposición a las piernas
* La cabeza sube y baja
* En loop no hay un "salto" entre el último frame y el primero

## Cómo se llega

1. Dibujá primero los dos contactos (frames 1 y 5)
2. Después los pasos (3 y 7), y al final bajadas y subidas
3. Activá el onion skin para ver el frame anterior y el siguiente
4. Revisá en loop al 100 % y a la velocidad del juego

## Errores frecuentes

* Brazos que se mueven junto con la pierna del mismo lado
* Cabeza fija: parece que se desliza
* Carrera sin frame de vuelo: parece una caminata rápida

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Caminata con contactos, pasos, bajadas y subidas | 3 |
| Carrera con frame de vuelo e inclinación | 3 |
| Brazos en oposición y cabeza que sube y baja | 2 |
| Loops limpios | 2 |
