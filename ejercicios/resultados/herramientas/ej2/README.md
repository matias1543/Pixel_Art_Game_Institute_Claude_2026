# Resolución — Ejercicio 2: Tintas y modos de color

[Ver consigna](../../../consignas/herramientas/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Pasos y resultado esperado:**
1. Cargá una rampa de 5 colores **contiguos** en la paleta (por ejemplo, de `#1a1c2c` a `#f6ecd2` de la rampa cálida)
2. Seleccioná el rango en la paleta (clic en el primero, Shift+clic en el último): la tinta *Shading* solo se mueve dentro del rango
3. Pintá la esfera con el color del medio; con la tinta *Shading*, si la rampa va de oscuro a claro, clic izquierdo **aclara** un paso y clic derecho **oscurece** un paso
4. *Sprite > Color Mode > Indexed*
5. Guardá 3 copias y en cada una editá **solo los colores de la paleta** (doble clic en cada color): el sprite cambia solo, porque los píxeles guardan el **índice**, no el color
6. Juntá las 3 variantes en un lienzo de 96×32 y exportá con *File > Export As* > *Resize* 600 % → PNG de 576×192

**Variantes de ejemplo:** rampa cálida (naranja), rampa fría (azul), rampa verde: la misma esfera parece de otro material sin redibujar nada.

## Cómo se llega

* La clave es entender la diferencia entre **RGB** (cada píxel guarda un color) e **Indexed** (cada píxel guarda un número de la paleta). El palette swap de los juegos funciona igual

## Errores frecuentes

* Paleta con colores repetidos: en Indexed dos índices con el mismo color confunden a la tinta Shading
* Exportar con escala no entera
* Cambiar los colores en modo RGB: no se propaga

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Esfera sombreada con la tinta Shading | 3 |
| Conversión a Indexed | 2 |
| 3 variantes solo cambiando la paleta | 3 |
| Exportación ×6 correcta | 2 |
