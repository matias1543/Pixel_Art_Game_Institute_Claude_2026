# Resolución — Ejercicio 6: Idle con sub-píxel

[Ver consigna](../../../consignas/animacion/ej6.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![A, A', B' y B](idle_subpixel.png)

![Idle con sub-píxel](idle_subpixel.gif)

* **Versión A** (2 cuadros): el personaje "salta" 1 píxel; a ritmo lento parece un tic, no una respiración
* **Versión B**: entre A y B hay dos intermedios. En **A'** la fila de arriba del contorno se aclara un poco y aparece un tono medio encima; en **B'** el tono medio ya ocupa casi toda la fila nueva. El ojo lee un ascenso de 1/3 y 2/3 de píxel
* **Tiempos de ejemplo**: claves 260 ms, intermedios 110 ms (las claves duran más: es una entrada y salida lenta)
* La **cara no se toca**: los ojos se mueven con el cuerpo, en píxeles enteros, y solo en B

## Cómo se llega

1. Dibujá A y B: B es A con la parte de arriba 1 píxel más alta
2. Mirá qué píxeles cambian entre A y B (normalmente una fila del contorno)
3. En A', aclarás esa fila un tono y ponés el tono medio arriba; en B', al revés
4. Ordená la secuencia A, A', B', B, B', A' y probá tiempos

## Errores frecuentes

* Inventar colores nuevos para los intermedios
* Hacer sub-píxel en los ojos
* Intermedios con la misma duración que las claves (el movimiento queda mecánico)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Versión de 2 cuadros | 2 |
| Intermedios con sub-píxel correctos | 4 |
| Solo colores del sprite | 2 |
| Explicación de la diferencia | 2 |
