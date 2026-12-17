# Resolución de T15 · Una escalera dentro de otra

[Volver a la consigna](../../../consignas/lineas/ej4.md) · [11 · La limpieza de un borde](../../../../lecciones/clase-11.md)

**Pixel Logic** · pp. 51–59, 170–173 · [Antialiasing manual](../../../../contenido/capitulos/02.md) · [Limpieza](../../../../contenido/capitulos/07.md)

## Problema

Dibujá una manga de 20×16 con borde en escalones de dos. Copiá la escalera una fila hacia dentro con otro color. En B rompé tres coincidencias cambiando solo el tono interior. En C ensayá una punta más fina.

## Una solución razonada

La doble escalera refuerza cada bloque. En B ensanchá la sombra bajo el codo y dejá que se extinga antes de la muñeca. En C compará una terminación de un píxel con otra de dos. Si la manga encogió, tocaste la silueta al corregir el interior.

## Comprobación

Verificá en silueta que A y B ocupen las mismas celdas.

Superponé las máscaras opacas. En modo diferencia debería quedar negro en toda la imagen.

## Referencia visual de la clase

![El borde interior calca al exterior en A. Variar su espesor rompe las bandas en B. En C cambia también la tinta.](../../../../assets/laminas/11.png)

El borde interior calca al exterior en A. Variar su espesor rompe las bandas en B. En C cambia también la tinta.

[Tira PNG](../../../../assets/tiras/11.png) · 3 celdas de 16×16 px

[Más resoluciones de la materia](../README.md)
