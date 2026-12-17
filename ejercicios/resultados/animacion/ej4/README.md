# Resolución de T34 · Una altura, dos saltos

[Volver a la consigna](../../../consignas/animacion/ej4.md) · [25 · El arco de un salto](../../../../lecciones/clase-25.md)

**Pixel Logic** · pp. 218–226, 233 · [Animación](../../../../contenido/capitulos/09.md)

## Problema

Marcá alturas de 0, 5, 8, 9, 8, 5 y 0 px a intervalos iguales. Dibujá un salto con las rodillas extendidas y otro con flexión en el punto más alto. Conservá el ancla de la cadera.

## Una solución razonada

Los desplazamientos son 5, 3, 1, −1, −3 y −5. El ápice se percibe lento aunque los cuadros duren lo mismo. Si el salto con flexión parece más alto, verificá que estés mirando la cadera y no la planta de los pies.

## Comprobación

Reemplazá el recorrido externo por una guía curva en una capa aparte.

La curva conecta los centros de masa. Concentrá las posiciones cerca del punto más alto y espaciá las de caída.

## Referencia visual de la clase

![Poses locales para el motor. El arco de la vista previa añade altura, mientras que la tira conserva un origen común.](../../../../assets/laminas/25.png)

Poses locales para el motor. El arco de la vista previa añade altura, mientras que la tira conserva un origen común.

[Tira PNG](../../../../assets/tiras/25.png) · 6 celdas de 24×24 px · [Animación GIF](../../../../assets/animaciones/25.gif) · 150 / 90 / 130 / 100 / 90 / 180 ms

[Más resoluciones de la materia](../README.md)
