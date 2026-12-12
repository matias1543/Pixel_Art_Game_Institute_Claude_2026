# Resolución — Ejercicio 2: Idle

[Ver consigna](../../../consignas/animacion/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Idle de 4 frames (150–200 ms cada uno) con parpadeo ocasional:**

| Frame | Cuerpo | Pelo o bufanda | Ojos | Duración |
|---|---|---|---|---|
| 1 | Pose base | Arriba | Abiertos | 200 ms |
| 2 | Torso y cabeza bajan **1 px** (los pies no se mueven) | Todavía arriba (llega tarde) | Abiertos | 150 ms |
| 3 | Igual que 2 | Baja 1 px | Abiertos | 200 ms |
| 4 | Vuelve a la pose base | Todavía abajo | Abiertos | 150 ms |

* **Parpadeo**: un frame extra con los ojos cerrados (o una línea de 1 px) que **no** está en el loop normal. El código lo reproduce cada 3 a 5 segundos al azar; si se pone dentro del loop, el personaje parpadea en ritmo, como un robot
* **Movimiento secundario**: el pelo o la bufanda repiten el movimiento del cuerpo **un frame después** (*follow-through*)

Referencia: [slime idle](../../../../assets/animacion/slime_idle.gif).

## Cómo se llega

1. Duplicá la pose base
2. Seleccioná torso y cabeza (sin los pies) y bajalos 1 px
3. Animá el elemento secundario con un frame de retraso
4. Probalo en loop durante 30 segundos: si cansa o "late", alargá las duraciones

## Errores frecuentes

* Mover también los pies: el personaje parece flotar
* Respiración de 2 px o más: parece que jadea
* Parpadeo dentro del loop

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Respiración de 1 px sin mover los pies | 3 |
| Movimiento secundario con retraso | 3 |
| Parpadeo ocasional bien resuelto | 2 |
| Loop sin saltos | 2 |
