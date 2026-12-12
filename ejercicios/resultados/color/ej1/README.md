# Resolución — Ejercicio 1: Rampas con hue shift

[Ver consigna](../../../consignas/color/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Rampas de 5 materiales](rampas_materiales.png)

| Material | Rampa sugerida (oscuro → claro) | Hue shift | Por qué |
|---|---|---|---|
| **Piel** | `#5a2a3a` `#9c4a4a` `#d9845a` `#f2b483` `#fbe3c4` | Sombras hacia rojo y violeta; luces hacia amarillo | La piel tiene sangre debajo: las sombras son cálidas y rojizas |
| **Pasto** | `#1f3a3a` `#2f6b5a` `#4f9e5d` `#8cc95a` `#d8ec8a` | Sombras hacia azul verdoso; luces hacia amarillo | La luz del sol es cálida y la sombra recibe el azul del cielo |
| **Piedra** | `#2b2a38` `#4d4a5e` `#77738a` `#a8a4b8` `#d8d2cc` | Sombras violáceas; luces cálidas y desaturadas | Material neutro: el color lo dan la luz y el ambiente |
| **Metal** | `#1a1c2c` `#3e4766` `#7a86a3` `#c3cbe0` `#ffffff` | Frío en todo el recorrido | Contraste máximo; refleja el cielo |
| **Fuego** | `#5a1424` `#9c2a2a` `#e05a24` `#f2a83c` `#fff3a8` | Del rojo oscuro al amarillo casi blanco | El fuego emite luz: lo más caliente es lo más claro |

**Chequeo en grises:** los 5 pasos de cada rampa tienen que verse **equiespaciados** en valor. Si dos se ven iguales en grises, sobra uno o hay que separarlos.

**Comparación sin hue shift:** ver [rampa con y sin hue shift](../../../../assets/color/rampa_hue_shift.png). La rampa que solo cambia el valor se ve "sucia" y apagada en las sombras.

## Cómo se llega

1. Elegí el color base de cada material
2. Para la sombra: bajá el valor **y** corré el tono hacia el frío o hacia el rojo/violeta según el material
3. Para la luz: subí el valor y corré el tono hacia el amarillo; bajá un poco la saturación en el extremo
4. Pasá las 5 rampas a grises y corregí los pasos que no queden parejos

## Errores frecuentes

* Hue shift solo en un extremo de la rampa
* Saturación máxima en todos los pasos: se ve chillón
* Pasos con el mismo valor (en grises son iguales)

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 5 rampas de 5 colores | 2 |
| Hue shift en sombras y luces, justificado | 3 |
| Valores equiespaciados en grises | 3 |
| Comparación con la versión sin hue shift | 2 |
