# Resolución de T37 · La pisada deja rastro

[Volver a la consigna](../../../consignas/vfx/ej1.md) · [27 · Impacto, polvo, fuego y humo](../../../../lecciones/clase-27.md)

**Pixel Logic** · pp. 219–226, 232 · [Animación](../../../../contenido/capitulos/09.md)

## Problema

En 24×16 dibujá dos columnas de polvo que nacen debajo del talón. La primera dura cuatro cuadros y la segunda empieza uno después. Anotá la posición mundial del primer contacto.

## Una solución razonada

Con el talón en x = 10, separá las manchas hacia 8 y 12 y después hacia 6 y 14. Disminuí el tamaño al alejarse. Si el polvo arrastra el origen al seguir al cadete, desacoplalo de su posición al nacer.

## Comprobación

Probá el efecto al dar media vuelta encima de la misma baldosa.

La emisión nueva cambia de lado al girar el pie. El polvo anterior queda en el punto de apoyo original.

## Referencia visual de la clase

![La nube se separa y pierde superficie. El quinto cuadro queda vacío para que el polvo se disipe.](../../../../assets/laminas/27.png)

La nube se separa y pierde superficie. El quinto cuadro queda vacío para que el polvo se disipe.

[Tira PNG](../../../../assets/tiras/27.png) · 5 celdas de 24×24 px · [Animación GIF](../../../../assets/animaciones/27.gif) · 60 / 70 / 90 / 100 / 250 ms

[Más resoluciones de la materia](../README.md)
