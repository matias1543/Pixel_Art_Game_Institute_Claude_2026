# Resolución — Ejercicio 1: HUD

[Ver consigna](../../../consignas/ui/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**HUD de referencia (resolución 320×180):**

| Elemento | Forma | Ubicación | Tamaño |
|---|---|---|---|
| Vida | 5 corazones de 8×8 (lleno, medio, vacío) | Arriba a la izquierda | 44×8 |
| Energía o maná | Barra de 40×4 con borde | Debajo de la vida | 42×6 |
| Monedas | Ícono de 8×8 + número con fuente pixel | Debajo de la energía | ≈ 30×8 |
| Ítem equipado | Marco de 16×16 con el ícono | Arriba a la derecha | 18×18 |

* **Fondo**: todos los elementos tienen contorno oscuro de 1 px (o una placa semitransparente) para leerse sobre el cielo claro y sobre la cueva oscura
* El HUD ocupa menos del **10 %** de la pantalla y deja libre el centro y la parte de abajo, donde ocurre la acción
* Misma paleta y misma escala de píxel que el juego (nada de UI en alta resolución sobre un juego de 320×180)

**Por qué corazones y barra:** la vida en corazones se lee en un vistazo y comunica el daño en unidades; la energía en barra comunica un recurso continuo.

## Cómo se llega

1. Hacé capturas del fondo más claro y del más oscuro del juego
2. Diseñá el HUD encima de ambas
3. Mirá la pantalla 1 segundo y apartá la vista: ¿recordás cuánta vida tenías?

## Errores frecuentes

* Solo números: se leen más lento que íconos y barras
* HUD que funciona sobre un fondo y desaparece sobre otro
* Elementos dispersos por las cuatro esquinas

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Los 4 elementos legibles en 1 segundo | 3 |
| Funciona sobre fondo claro y oscuro | 3 |
| Agrupado y sin tapar la acción | 2 |
| Coherente con el estilo del juego | 2 |
