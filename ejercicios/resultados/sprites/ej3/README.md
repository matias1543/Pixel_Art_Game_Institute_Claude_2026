# Resolución de T28 · Dos enemigos de oficina

[Volver a la consigna](../../../consignas/sprites/ej3.md) · [20 · Enemigos, objetos y señales](../../../../lecciones/clase-20.md)

**Pixel Logic** · pp. 95–96, 101–105, 205 · [Legibilidad](../../../../contenido/capitulos/04.md) · [Subpíxel](../../../../contenido/capitulos/08.md)

## Problema

Diseñá una grapadora que salta y una pila de expedientes que avanza despacio. Usá celdas de 24×24. Mostrá reposo y aviso de movimiento de cada una con dos valores.

## Una solución razonada

La grapadora puede abrir una ranura vertical y comprimirse antes del salto. La pila adelanta la hoja superior antes de inclinar el bloque. Si ambas anticipaciones parecen idénticas, cambiá la dirección del gesto y el espacio bajo la base.

## Comprobación

Probá las dos amenazas juntas delante de una pared jaspeada.

Si la pared encubre un ataque, reducí sus saltos de valor detrás de la zona donde se preparan los enemigos.

## Referencia visual de la clase

![Carta, amenaza de papel y botón. Tapá el color y fijate si los picos y el marco todavía indican funciones distintas.](../../../../assets/laminas/20.png)

Carta, amenaza de papel y botón. Tapá el color y fijate si los picos y el marco todavía indican funciones distintas.

[Tira PNG](../../../../assets/tiras/20.png) · 3 celdas de 16×16 px

[Más resoluciones de la materia](../README.md)
