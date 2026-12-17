# Resolución de T38 · Vapor de la cafetera

[Volver a la consigna](../../../consignas/vfx/ej2.md) · [27 · Impacto, polvo, fuego y humo](../../../../lecciones/clase-27.md)

**Pixel Logic** · pp. 125–129, 199–203, 224–226 · [Tramado](../../../../contenido/capitulos/05.md) · [Subpíxel](../../../../contenido/capitulos/08.md) · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Diseñá dos bucles de seis cuadros en 16×24. Uno emite una llama y otro una nube de vapor. Usá el mismo origen y cambiá agrupación, ritmo y valor.

## Una solución razonada

La llama mantiene una base conectada mientras la punta cambia de dirección. El vapor se separa de la boca y pierde contraste al subir. Si el bucle se corta, iniciá el siguiente grupo antes de que se extinga el primero.

## Comprobación

Quitá los colores cálidos y verificá si se distinguen por movimiento.

Un chorro estrecho que sube y se ensancha puede leerse como vapor. Puntas que se contraen rápido sugieren llama.

## Referencia visual de la clase

![La nube se separa y pierde superficie. El quinto cuadro queda vacío para que el polvo se disipe.](../../../../assets/laminas/27.png)

La nube se separa y pierde superficie. El quinto cuadro queda vacío para que el polvo se disipe.

[Tira PNG](../../../../assets/tiras/27.png) · 5 celdas de 24×24 px · [Animación GIF](../../../../assets/animaciones/27.gif) · 60 / 70 / 90 / 100 / 250 ms

[Más resoluciones de la materia](../README.md)
