# Resolución — Ejercicio 1: Personaje 3/4 en 4 direcciones

[Ver consigna](../../../consignas/perspectivas/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Hoja de 4 direcciones (16×24, 4 frames por dirección):**

| Dirección | Qué se ve | Detalle clave |
|---|---|---|
| Abajo (de frente) | Cara completa, simétrica | Ojos de 1 px separados por 2–3 px; los brazos a los costados |
| Arriba (de espaldas) | Pelo y espalda, sin cara | El pelo ocupa más superficie; sin ojos |
| Derecha (perfil) | Un ojo, nariz marcada con 1 px que sobresale | El brazo lejano casi oculto |
| Izquierda | Espejo de la derecha | Corregir lo asimétrico (espada, cicatriz, flequillo) |

**Caminata de 4 frames (cada uno ≈ 150 ms):**

| Frame | Frente y espalda | Perfil |
|---|---|---|
| 1 | Pose de contacto: pies juntos | Contacto: pierna delantera adelante |
| 2 | Pierna izquierda sube 1 px, cuerpo baja 1 px | Paso: piernas cruzadas, cuerpo 1 px arriba |
| 3 | Igual a 1 | Contacto con la otra pierna |
| 4 | Pierna derecha sube 1 px | Paso |

## Cómo se llega

1. Dibujá primero la vista de frente completa
2. Para la de espaldas, duplicá y redibujá la cabeza (pelo en lugar de cara)
3. Para el perfil, redibujá desde cero manteniendo la altura de ojos, hombros y cintura (marcá esas alturas con guías)
4. Espejá el perfil para la izquierda y corregí lo asimétrico
5. Animá con onion skin y probá en loop a tamaño real

## Errores frecuentes

* Proporciones distintas entre vistas (la cabeza cambia de tamaño)
* Espejar sin corregir: la espada cambia de mano
* Caminata donde el cuerpo no sube ni baja: parece deslizarse

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 4 vistas coherentes en proporciones | 3 |
| Detalles asimétricos corregidos en el espejo | 1 |
| Caminata de 4 frames en las 4 direcciones | 3 |
| Movimiento vertical de 1 px y piernas alternadas | 2 |
| Timing en loop sin saltos | 1 |
