# Resolución — Ejercicio 4: Salto completo

[Ver consigna](../../../consignas/animacion/ej4.md)

**Tags de referencia:**

| Tag | Frames | Duración |
|---|---|---|
| `jump_anticipation` | 1–2 | 60 ms |
| `jump_takeoff` | 1 | 60 ms |
| `jump_up` | 1–2 (loop) | 100 ms |
| `jump_apex` | 1 | mientras la velocidad vertical ≈ 0 |
| `jump_fall` | 1–2 (loop) | 100 ms |
| `land` | 2–3 | 60–80 ms (squash + polvo) |

* En juegos con control preciso (plataformas), la anticipación **no** retrasa el salto: se reproduce mientras el personaje ya despega o se omite
