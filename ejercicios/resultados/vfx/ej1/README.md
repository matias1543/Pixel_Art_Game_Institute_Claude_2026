# Resolución — Ejercicio 1: Impacto y polvo

[Ver consigna](../../../consignas/vfx/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Impacto (5 frames, 40–60 ms cada uno):**

| Frame | Qué se ve |
|---|---|
| 1 | Estrella blanca chica (3×3) |
| 2 | Estrella grande con 4–8 líneas radiales |
| 3 | Anillo que se abre, sin centro |
| 4 | 3 o 4 chispas sueltas que se alejan |
| 5 | Desaparece |

**Polvo de aterrizaje (5 frames, 60–80 ms):** dos nubes que salen hacia los costados desde los pies, crecen, suben 1–2 px y se achican hasta desaparecer. Colores del **piso**, desaturados.

**Polvo al correr (3–4 frames, 80 ms):** una sola nube chica que se emite cada 2–3 pasos desde el pie de atrás; el motor la deja en el lugar mientras el personaje sigue.

**Reglas de los efectos rápidos:** los primeros frames son los más brillantes y cortos; los últimos, más largos y con menos píxeles. La forma importa más que el detalle.

## Cómo se llega

1. Dibujá primero el frame de máxima expansión
2. Hacé los anteriores (crecimiento) y los posteriores (disipación)
3. Probalo encima de una captura del juego, a velocidad real

## Errores frecuentes

* Impactos lentos: un golpe dura menos de un cuarto de segundo
* Polvo blanco en un piso de tierra: no pertenece al mundo
* Efectos con el mismo número de píxeles en todos los frames (no se disipan)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Impacto rápido y legible | 3 |
| Polvo de aterrizaje con dirección y disipación | 3 |
| Polvo al correr reutilizable | 2 |
| Colores coherentes con el juego | 2 |
