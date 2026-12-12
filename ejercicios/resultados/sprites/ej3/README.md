# Resolución — Ejercicio 3: Enemigos que comunican

[Ver consigna](../../../consignas/sprites/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

| Enemigo | Forma | Colores | Postura | Qué comunica |
|---|---|---|---|---|
| **Débil**: slime | Círculo, sin puntas | Verdes y fríos, poco saturados | Rebota en el lugar | Inofensivo; se puede atacar sin miedo |
| **Intermedio**: goblin con lanza | Cuerpo cuadrado bajo + **un** triángulo (la lanza) | Marrones y verdes neutros, un acento naranja | Agachado, listo para saltar | Cuidado con la lanza |
| **Peligroso**: caballero oscuro | Muchos triángulos (cuernos, hombreras, espada) | Negros y grises con **rojo saturado** como acento | Erguido, más alto que el héroe | Peligro: mejor no acercarse |
| **Élite** (palette swap del slime) | Igual al slime | Violeta y rojo, con ojos brillantes | Igual | Es el mismo enemigo, pero más fuerte |

**Prueba:** si alguien que no conoce el juego los ordena por peligrosidad solo mirándolos, el diseño funciona.

* Ejemplo de referencia del slime: [slime idle](../../../../assets/animacion/slime_idle.gif)

## Cómo se llega

1. Definí el **lenguaje de formas** de cada nivel de peligro antes de dibujar (círculo → cuadrado y triángulo → muchos triángulos)
2. Reservá un **color de peligro** (por ejemplo, el rojo saturado) solo para lo más amenazante
3. Para el élite, duplicá el slime en Indexed y cambiá solo la paleta

## Errores frecuentes

* Los tres enemigos del mismo tamaño y con la misma paleta
* El débil con puntas o rojo: manda señales contradictorias
* El élite redibujado en lugar de recoloreado (pierde la relación con el original)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| El nivel de peligro se entiende por forma | 3 |
| El nivel de peligro se entiende por color | 2 |
| Coherencia con el héroe y el juego | 2 |
| Palette swap del élite correcto | 1 |
| Prueba con otra persona documentada | 2 |
