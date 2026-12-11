# Resolución — Ejercicio 4: Anti-aliasing

[Ver consigna](../../../consignas/luz/ej4.md)

**Criterios:**
* En el logo, el AA aparece en los escalones de las curvas y diagonales, con 1–2 tonos intermedios
* Los segmentos largos tienen AA más largo
* En el sprite, el borde exterior **no** tiene AA (porque el fondo cambia), solo las líneas internas (brazo sobre torso, cinturón)

**Error común:** usar el mismo color de AA en todos lados en lugar de un intermedio entre los **dos colores que se tocan** en cada lugar.
