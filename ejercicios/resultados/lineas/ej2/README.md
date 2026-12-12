# Resolución — Ejercicio 2: Curvas y círculos

[Ver consigna](../../../consignas/lineas/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Círculos de 5 a 24 px](circulos.png)

| Diámetro | Progresión de segmentos (un cuarto, del centro de arriba hacia el costado) | Observación |
|---|---|---|
| 5 | 3, 1 | Casi un cuadrado con las esquinas cortadas |
| 8 | 2, 1, 1 | El centro de cada lado tiene 2 píxeles (diámetro par) |
| 12 | 3, 1, 1, 1 | Empieza a verse redondo |
| 16 | 4, 2, 1, 1, 1 | Progresión rica: segmentos que se achican hacia la diagonal y crecen después |
| 24 | 5, 3, 2, 1, 1, 1, 1 | Curva suave |

* Regla de la curva limpia: los segmentos **se achican** de forma progresiva hacia los 45° y **crecen** de forma simétrica después. Nunca 3, 1, 3 (un escalón "salta")
* Diámetro **par**: 2 píxeles en el centro de cada lado; **impar**: 1

**Comparación con la herramienta de elipse:** en algunos diámetros genera segmentos desparejos o dobles en la diagonal. Hay que corregirlos a mano.

## Cómo se llega

1. Dibujá primero un cuarto del círculo a mano siguiendo la progresión
2. Espejalo horizontal y verticalmente (*Edit > Flip*) para completar el círculo: queda simétrico
3. Compará con la herramienta de elipse superponiendo ambos en capas
4. Anotá en qué diámetros difieren y quién tiene razón según la regla de progresión

## Errores frecuentes

* Progresiones irregulares (3, 1, 2, 1): la curva se ve abollada
* Dibujar el círculo entero a mano en lugar de un cuarto espejado: queda asimétrico
* Confiar ciegamente en la herramienta de elipse

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 5 círculos a mano con progresión limpia | 5 |
| Simetría | 2 |
| Comparación con la herramienta documentada | 2 |
| Observación sobre diámetros pares e impares | 1 |
