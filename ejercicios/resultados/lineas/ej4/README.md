# Resolución — Ejercicio 4: Limpieza

[Ver consigna](../../../consignas/lineas/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Limpieza](limpieza.png)

**Errores marcados en el ejemplo (en rojo):**
* **Dobles**: píxeles que forman una "L" en la diagonal (arriba a la derecha, abajo a la izquierda)
* **Jaggies**: escalones de distinto largo en la curva derecha
* **Espigas**: píxeles sueltos que sobresalen del contorno (costados izquierdo y derecho)
* **Píxel huérfano**: un punto aislado en el medio
* Además, en un sprite real se suelen encontrar **banding** (franjas de color paralelas al contorno) y contornos de 2 px de ancho no intencionales

**Después:** contorno de 1 px, progresión de segmentos limpia y simétrica, sin huérfanos.

## Cómo se llega

1. Dibujá rápido a mano alzada, sin Pixel Perfect (para generar errores reales)
2. Creá una capa roja encima y marcá cada error con un píxel rojo
3. Limpiá en este orden: **silueta y contorno exterior** → líneas internas → clusters de color
4. Compará antes y después **al 100 %**

## Errores frecuentes

* Limpiar el interior antes que la silueta
* Corregir un doble y crear un escalón irregular
* Dejar huérfanos "porque son detalle": un píxel suelto casi siempre se lee como ruido

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Errores identificados y marcados (al menos 8) | 3 |
| Versión limpia sin dobles ni huérfanos | 3 |
| Curvas con progresión regular | 2 |
| Antes y después presentados juntos | 2 |
