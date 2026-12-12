# Resolución — Ejercicio 4: Accesibilidad

[Ver consigna](../../../consignas/color/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

![Simulación de deuteranopia](daltonismo_lava_pasto.png)

**Ejemplo:** una lava roja (`#b5503c`) sobre pasto verde (`#5c8a3c`) con **valor parecido**. Con deuteranopia, los dos se vuelven un marrón casi igual: el jugador no ve el peligro. Separando los valores (lava clara `#f2a03c` sobre pasto oscuro `#2f5a2a`), se distinguen en cualquier simulación.

**Resultados típicos con la paleta del curso:**

| Simulación | Pares que se confunden | Ajuste |
|---|---|---|
| Protanopia y deuteranopia (las más frecuentes) | Rojos con verdes y marrones (`#9c4a4a` con `#4f9e5d`); naranja con lima | Separar en valor: uno claro, otro oscuro |
| Tritanopia | Azules con verdes (`#3e7fc1` con `#4f9e5d`); amarillo con rosado | Separar en valor o en saturación |

**Regla para el juego:** *ninguna información de juego depende solo del color*. Los peligros tienen además **forma** (pinchos, burbujas), **animación** y **valor** distinto; las rarezas tienen marco o ícono; los equipos tienen forma o símbolo.

## Cómo se llega

1. Exportá la paleta (o una captura del juego) como imagen
2. Pasala por un simulador: [Coblis](https://www.color-blindness.com/coblis-color-blindness-simulator/) o el *soft proofing* de Krita o Photoshop
3. Anotá los pares que se confunden **y** si alguno de ellos transmite información de juego
4. Ajustá valores y escribí la regla

## Errores frecuentes

* Concluir "mi paleta no sirve" y cambiar todos los colores: alcanza con separar los pares conflictivos
* Probar solo una simulación
* Resolver todo con color (por ejemplo, cambiar rojo por magenta) en lugar de agregar forma o valor

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Las 3 simulaciones hechas | 2 |
| Pares conflictivos identificados | 3 |
| Ajustes por valor o forma | 3 |
| Regla de diseño clara | 2 |
