# Resolución — Ejercicio 1: Pelota

[Ver consigna](../../../consignas/animacion/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Pelota liviana y pesada](liviana_vs_pesada.gif)

Referencia de la liviana: [pelota de ejemplo](../../../../assets/animacion/pelota_squash.gif) y [sus frames](../../../../assets/animacion/pelota_frames.png).

| Momento | Liviana (pelota de goma) | Pesada (bowling) |
|---|---|---|
| Arriba | 100 ms | Rebota muy poco: casi no hay "arriba" |
| Caída | 70 → 60 → 50 ms (acelera) | Cae con pasos grandes y rápidos |
| Impacto | 90 ms, **squash fuerte** (más ancha y más baja) | 120 ms, squash **mínimo** (es rígida) |
| Subida | 50 → 60 → 70 ms (desacelera), stretch | 1 o 2 frames, rebote bajo, sin stretch |

**Por qué:** la liviana tiene poca masa y es elástica: se deforma mucho y rebota alto. La pesada tiene mucha masa y es rígida: casi no se deforma, el impacto "pesa" (se queda más tiempo en el piso) y casi no rebota.

* **Espaciado de la caída**: la distancia entre posiciones **crece** frame a frame (por ejemplo, 2, 5 y 9 px); en la subida, **decrece**
* **Volumen**: en el squash la pelota se ensancha lo mismo que se achata (el área se mantiene)

## Cómo se llega

1. Dibujá primero los extremos: arriba y el impacto
2. Agregá los intermedios con espaciado creciente (caída) y decreciente (subida)
3. Ajustá las duraciones por frame
4. Para la pesada, duplicá y reducí la deformación y la altura del rebote

## Errores frecuentes

* Espaciado parejo: la pelota cae a velocidad constante
* Squash solo de un lado ("se derrite")
* Pelota más grande en el squash que en reposo

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Espaciado que acelera y desacelera | 3 |
| Squash y stretch conservando el volumen | 2 |
| Timing variable por frame | 2 |
| La pesada se diferencia claramente de la liviana | 3 |
