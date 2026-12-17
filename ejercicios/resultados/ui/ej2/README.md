# Resolución de T51 · Las esquinas del diálogo

[Volver a la consigna](../../../consignas/ui/ej2.md) · [35 · Interfaz y paneles de nueve zonas](../../../../lecciones/clase-35.md)

**Pixel Logic** · pp. 53–54, 106–108 · [Antialiasing manual](../../../../contenido/capitulos/02.md) · [Legibilidad](../../../../contenido/capitulos/04.md)

## Problema

Con un panel de 24×24 y cortes de 4 px desde cada extremo armá uno de 64×32. Dibujá dos adornos de tres píxeles en esquinas opuestas y comprobá si cambian.

## Una solución razonada

En el original el centro mide 16×16. En el destino mide 56×24. Mantené las esquinas de 4×4 y repetí o ampliá solo bordes y centro. Si el último motivo queda incompleto, reservá una terminación plana antes de llegar al remate.

## Comprobación

Probá 65×31 y justificá cómo resolviste los restos.

El centro pasa a 57×23. Con tramos de 16 entran tres y uno completos, con restos de 9 y 7 que se pueden rematar con color plano.

## Referencia visual de la clase

![Guías sobre el panel original, ampliación horizontal y contador de correo. Las esquinas conservan su tamaño.](../../../../assets/laminas/35.png)

Guías sobre el panel original, ampliación horizontal y contador de correo. Las esquinas conservan su tamaño.

[Tira PNG](../../../../assets/tiras/35.png) · 3 celdas de 64×24 px

[Más resoluciones de la materia](../README.md)
