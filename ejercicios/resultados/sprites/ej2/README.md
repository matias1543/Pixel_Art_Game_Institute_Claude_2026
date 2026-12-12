# Resolución — Ejercicio 2: Escalas

[Ver consigna](../../../consignas/sprites/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

| Tamaño | Qué se conserva | Qué se pierde | Qué se exagera |
|---|---|---|---|
| **64×64** | Dedos, pliegues de ropa, expresión facial con cejas y boca, accesorios chicos | Casi nada | Nada |
| **32×32** | Silueta, colores principales, ojos de 1–2 px, manos de 2–3 px | Dedos, pliegues, boca (salvo en expresiones fuertes) | El arma y el accesorio icónico un poco |
| **16×16** | Silueta, color dominante, elemento icónico | Manos, cara (solo 2 ojos de 1 px), ropa en zonas de color | La **cabeza** (casi un cuarto del sprite) y el elemento icónico (la bufanda ocupa varios píxeles más de lo proporcional) |

**Conclusión (redacción esperada):**
> Lo que hace reconocible al personaje es la silueta, el color de la bufanda y la espada. A medida que se reduce, esos tres rasgos se **exageran** y todo lo demás se elimina. A 16×16 el personaje no es una versión chica del de 64: es una **caricatura** del de 64.

## Cómo se llega

1. Empezá por el de 64×64
2. Para el de 32, redibujalo mirando el de 64 (no lo reduzcas) y preguntá en cada zona: "¿esto se lee a este tamaño?"
3. Igual para el de 16
4. Poné los tres juntos al mismo tamaño en pantalla (64 a ×1, 32 a ×2, 16 a ×4) y compará

## Errores frecuentes

* El de 16×16 con la misma proporción de cabeza que el de 64: la cara desaparece
* Intentar conservar la expresión facial a 16 px

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Los 3 tamaños redibujados (no reducidos) | 3 |
| Se reconoce el mismo personaje en los 3 | 3 |
| Análisis de lo que se pierde y lo que se exagera | 4 |
