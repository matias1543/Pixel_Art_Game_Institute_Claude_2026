# Resolución — Ejercicio 5: Ataque

[Ver consigna](../../../consignas/animacion/ej5.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Ataque cuerpo a cuerpo de 7 frames:**

| Frame | Momento | Duración |
|---|---|---|
| 1–2 | **Anticipación**: arma hacia atrás, cuerpo que se carga | 60–80 ms |
| 3 | **Smear**: la estela del arma ocupa todo su recorrido en un solo frame | 50 ms |
| 4 | **Impacto**: pose extendida, arma adelante | 100 ms (+ *hit stop* de 50–80 ms en código) |
| 5–7 | **Recuperación**: vuelve a la guardia | 80 ms cada uno |

**Recibir daño (2 frames):** retroceso (cabeza hacia atrás, ojos cerrados, cuerpo 1–2 px hacia atrás) + recuperación. El **flash blanco** lo hace un shader en el motor (ver Motores).

**Muerte (8 frames):** caída en 3–4 frames, un pequeño rebote al tocar el piso, quietud y desaparición en 2–3 frames (parpadeo o desintegración en píxeles).

**Por qué funciona el smear:** a 10–15 frames por segundo, un arma que se mueve rápido "salta" de una posición a otra; el smear dibuja el **recorrido**, y el ojo lo interpreta como velocidad.

## Cómo se llega

1. Dibujá la guardia, la anticipación y el impacto
2. Entre anticipación e impacto, un solo frame de smear
3. Ajustá duraciones: lo rápido (smear) corto, lo importante (impacto) más largo
4. Probá con el hit stop en el motor: el golpe se siente mucho más fuerte

## Errores frecuentes

* Anticipación demasiado larga en el ataque del jugador (se siente lento)
* Tres frames de transición en lugar de un smear
* Muerte sin rebote ni peso

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Ataque con anticipación, smear, impacto y recuperación | 4 |
| Timing que prioriza el impacto | 2 |
| Daño legible | 2 |
| Muerte con peso | 2 |
