# Resolución — Ejercicio 5: Reducir una paleta

[Ver consigna](../../../consignas/color/ej5.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![De 32 a 12, 10 y 8 colores](reduccion_paleta.png)

| Paso | Colores | Qué se hizo |
|---|---|---|
| Original | 32 | Cada zona tiene 2 o 3 variantes casi iguales del mismo tono (ruido) |
| 1. Unir tonos casi iguales | **12** | Cada zona queda con su rampa real: corcho (3), vidrio (2 + brillo), líquido (4), etiqueta (2), contorno |
| 2. Compartir colores | **10** | El brillo crema del vidrio pasa a ser el rosa claro del líquido; la sombra del líquido pasa a ser el color del corcho |
| 3. Eliminar lo que casi no se ve | **8** | La sombra más oscura del líquido se une al contorno; el naranja del corcho se une al rojo |

* A **10** colores la poción está intacta. A **8** todavía se lee, pero el corcho pierde su brillo: esa es la frontera
* El orden importa: primero se elimina el **ruido** (lo que nadie ve), y recién después se toman decisiones que cambian el dibujo

## Cómo se llega

1. Mirá la imagen ampliada por zonas: corcho, vidrio, líquido, etiqueta
2. Para cada zona, contá cuántos tonos **distintos de verdad** hay (los que se ven a tamaño real)
3. Uní los casi iguales con el balde en modo *contiguo desactivado* o reemplazando el color en la paleta
4. Buscá pares de zonas que puedan compartir un color sin tocarse
5. Compará cada paso a tamaño real antes de seguir

## Errores frecuentes

* Reducir con *Color Mode > Indexed* automático y no revisar: el programa elige mal qué conservar
* Compartir el mismo color entre dos zonas que se tocan (se funden)
* Sacar primero los colores de luz o de contorno, que son los que definen la forma

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Conteo inicial correcto | 1 |
| 10 colores o menos | 3 |
| Tres pasos guardados y explicados | 3 |
| La poción se sigue leyendo a tamaño real | 3 |
