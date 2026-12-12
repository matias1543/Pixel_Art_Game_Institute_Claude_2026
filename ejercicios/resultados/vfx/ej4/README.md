# Resolución — Ejercicio 4: Magia

[Ver consigna](../../../consignas/vfx/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Ejemplo: hechizo de hielo**

* **Paleta del elemento**: `#264d6e` `#3e7fc1` `#79c3e8` `#c8ecf7` y blanco. Usa colores de la paleta del juego para no desentonar
* **Forma del elemento**: **angular** (cristales, esquirlas). Cada elemento tiene su forma: el fuego es orgánico y sube, el rayo es zigzag, el agua es redondeada y cae

| Parte | Frames | Duración | Qué se ve |
|---|---|---|---|
| **Carga** (loop) | 4 | 100 ms | 3 cristales chicos orbitan la mano y alternan brillo |
| **Proyectil** (loop) | 3 | 80 ms | Esquirla de 8×4 con estela de 3–4 partículas que quedan atrás |
| **Impacto** | 6 | 50 → 100 ms | Estallido de cristales hacia afuera, anillo de escarcha en el piso, partículas que caen y se apagan |

* El impacto deja un **rastro** de 1 o 2 segundos (escarcha en el piso) que se desvanece con un fundido en el motor

## Cómo se llega

1. Definí la paleta y la forma del elemento
2. Hacé el proyectil primero: es lo que más se ve
3. La carga tiene que anticipar el proyectil (mismos colores y formas)
4. El impacto reutiliza formas del proyectil

## Errores frecuentes

* Hechizo con colores que no existen en el resto del juego
* Carga, proyectil e impacto que parecen de elementos distintos
* Proyectil sin estela: no se lee la dirección

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Las 3 partes coherentes entre sí | 3 |
| Forma característica del elemento | 2 |
| Paleta propia y coherente con el juego | 2 |
| Timing de loops e impacto | 3 |
