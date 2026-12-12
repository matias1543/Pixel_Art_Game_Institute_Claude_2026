# Resolución — Ejercicio 3: Restricción histórica

[Ver consigna](../../../consignas/introduccion/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Héroe con restricciones](heroe_restricciones.png)

* **Versión NES (3 colores + transparente):**
  * Negro: contorno, pelo, ojos y pantalón
  * Piel: cara y manos, y **también** el brillo de la remera (reutilizar un color para dos funciones es la clave)
  * Azul: remera
  * Cada uno de los 4 bloques de 8×8 usa los mismos 3 colores
* **Versión Game Boy (4 tonos, el fondo es uno de ellos):**
  * Tono 1 (el más claro): fondo
  * Tono 2: piel
  * Tono 3: remera y pelo
  * Tono 4 (el más oscuro): contorno, ojos y pantalón
  * Como el fondo ocupa un tono, el personaje **necesita** el contorno más oscuro para separarse

## Cómo se llega

1. Lienzo de 16×16 con una grilla de 8×8 (*View > Grid Settings*)
2. Primero la **silueta** en un solo color: tiene que leerse sin detalle
3. Elegí los 3 colores pensando en **funciones**: uno para el contorno y las zonas oscuras, uno para la piel, uno para la ropa
4. Revisá cada bloque de 8×8: no puede usar un cuarto color
5. Para Game Boy: duplicá el archivo, cargá una paleta de 4 verdes (por ejemplo `#0f380f`, `#306230`, `#8bac0f`, `#9bbc0f`) y reasigná los colores; el fondo pasa a ser uno de los 4

## Errores frecuentes

* Usar un cuarto color "solo para un detalle": rompe la restricción
* En Game Boy, dejar el fondo transparente como si fuera un color extra
* Perder la silueta al quitar colores: con tan pocos, la forma hace casi todo el trabajo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Restricción NES respetada (3 colores, bloques de 8×8) | 3 |
| Restricción Game Boy respetada (4 tonos con el fondo) | 3 |
| Se lee como personaje en ambas versiones | 2 |
| Reutilización inteligente de colores | 2 |
