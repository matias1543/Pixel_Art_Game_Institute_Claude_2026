# Resolución — Ejercicio 5: Ataque

[Ver consigna](../../../consignas/animacion/ej5.md)

**Ataque de 7 frames:**
1–2. Anticipación (arma hacia atrás) — 60–80 ms
3. **Smear** (estela del arma) — 50 ms
4. Impacto (pose extendida) — 100 ms (+ hit stop en código)
5–7. Recuperación — 80 ms cada uno

**Daño:** 1 frame de retroceso (cabeza hacia atrás, ojos cerrados) + 1 de recuperación; el flash blanco lo hace el shader.
**Muerte:** caída en 3–4 frames, rebote en el piso, 2–3 frames de desaparición (parpadeo o desintegración en píxeles).
