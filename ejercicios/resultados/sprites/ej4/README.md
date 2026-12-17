# Resolución de T29 · El inventario sin etiquetas

[Volver a la consigna](../../../consignas/sprites/ej4.md) · [20 · Enemigos, objetos y señales](../../../../lecciones/clase-20.md)

**Pixel Logic** · pp. 91–96, 106–113 · [Legibilidad](../../../../contenido/capitulos/04.md)

## Problema

Dibujá llave, credencial, sello y sobre en 12×12. Reducí cada ícono a un recorte negro y una marca clara. Probá dos órdenes en una barra de 56×16.

## Una solución razonada

El aro, el corte de una esquina, el mango y la solapa permiten distinguir las funciones. Cuatro casillas de doce más tres huecos de dos dejan un píxel libre en cada extremo. Si llave y sello se confunden, abrí el aro.

## Comprobación

Creá una versión desactivada que conserve esos rasgos.

Conservá el contorno del objeto y apagá el reflejo. Una barra diagonal corta comunica bloqueo en gris.

## Referencia visual de la clase

![Carta, amenaza de papel y botón. Tapá el color y fijate si los picos y el marco todavía indican funciones distintas.](../../../../assets/laminas/20.png)

Carta, amenaza de papel y botón. Tapá el color y fijate si los picos y el marco todavía indican funciones distintas.

[Tira PNG](../../../../assets/tiras/20.png) · 3 celdas de 16×16 px

[Más resoluciones de la materia](../README.md)
