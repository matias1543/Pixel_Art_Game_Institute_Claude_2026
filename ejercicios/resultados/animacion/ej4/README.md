# Resolución — Ejercicio 4: Salto completo

[Ver consigna](../../../consignas/animacion/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

| Tag | Frames | Duración | Qué se ve |
|---|---|---|---|
| `jump_anticipation` | 1–2 | 60 ms | El personaje se agacha (squash) |
| `jump_takeoff` | 1 | 60 ms | Piernas estiradas, stretch hacia arriba |
| `jump_up` | 1–2 (loop) | 100 ms | Piernas recogidas, bufanda hacia abajo |
| `jump_apex` | 1 | Mientras la velocidad vertical es casi 0 | Cuerpo relajado, bufanda flotando |
| `jump_fall` | 1–2 (loop) | 100 ms | Piernas que se estiran buscando el piso, bufanda hacia arriba |
| `land` | 2–3 | 60–80 ms | Squash al tocar + **polvo** a los costados + recuperación |

* **Polvo**: dos nubes de 4–6 px que salen hacia los costados, suben 1–2 px y se achican en 4–5 frames, con colores del piso desaturados (ver VFX)
* **Control preciso:** en juegos de plataformas, la anticipación **no** puede retrasar el salto. Se reproduce mientras el personaje ya despega, o se omite. La animación sigue al juego, no al revés

## Cómo se llega

1. Dibujá los extremos: anticipación, ápice y aterrizaje
2. Agregá despegue, subida y caída
3. Creá un tag por parte; en el motor, la máquina de estados elige el tag según la velocidad vertical
4. Agregá el polvo en una capa separada (o como efecto aparte)

## Errores frecuentes

* Una sola animación de salto de principio a fin: no se adapta a saltos de distinta altura
* Anticipación que demora el control
* Aterrizaje sin squash: el personaje no "pesa"

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 6 partes separadas en tags | 3 |
| Squash y stretch en anticipación, despegue y aterrizaje | 3 |
| Polvo de aterrizaje | 2 |
| Considera el control del jugador | 2 |
