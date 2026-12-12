# Resolución — Ejercicio 3: Explosión

[Ver consigna](../../../consignas/vfx/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Explosión](explosion.gif)

![Frames 1 a 6](explosion_frames_1_6.png)
![Frames 7 a 12](explosion_frames_7_12.png)

| Frames | Paso | Duración | Qué se ve |
|---|---|---|---|
| 1–2 | **Destello** | 40 ms | Punto blanco y después un círculo blanco que casi llena el lienzo |
| 3–4 | **Bola de fuego** | 50 ms | Anillos naranja y amarillo con núcleo blanco, creciendo |
| 5–6 | **Humo** | 60 ms | El fuego se vuelve rojo y aparece humo gris en los bordes |
| 5–10 | **Escombros** | — | Partículas oscuras que salen en arco y caen |
| 7–12 | **Disipación** | 70–100 ms | El humo sube, se divide en volúmenes chicos y desaparece |

* **Regla:** los primeros frames son los más rápidos y brillantes; la disipación es la más larga. Así el golpe se siente instantáneo y el humo deja "peso" después

## Cómo se llega

1. Dibujá el frame de bola de fuego máxima (frame 4)
2. Hacé el destello antes y el humo después
3. Agregá los escombros en una capa aparte con trayectoria parabólica
4. Ajustá duraciones: rápido al principio, lento al final

## Errores frecuentes

* Todos los frames con la misma duración
* Humo que no sube
* Destello demasiado chico: no se siente el impacto

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Los 5 pasos presentes en orden | 4 |
| Timing de rápido a lento | 3 |
| Escombros con trayectoria creíble | 1 |
| Paleta coherente con el juego | 2 |
