# Resolución de T55 · La cámara y el cambio de tinta

[Volver a la consigna](../../../consignas/motores/ej3.md) · [39 · Una cámara que acompaña](../../../../lecciones/clase-39.md)

**Pixel Logic** · pp. 190–198, 205–207 · [Subpíxel](../../../../contenido/capitulos/08.md)

## Problema

Registrá seis posiciones del personaje a 0,4 píxeles por cuadro, con cámara fija y con cámara a 0,2 por cuadro. Después probá un material que cambie el color visible del sprite manteniendo su transparencia.

## Una solución razonada

Con cámara fija obtenés 0, 0, 1, 1, 2, 2. La posición relativa avanza 0,2, por lo que da 0, 0, 0, 1, 1, 1 al redondear una sola vez. Un rectángulo opaco durante el destello delata que se sustituyó el alfa de la textura.

## Comprobación

Probá el cambio de color contra una puerta clara y hacé que siga siendo reconocible por la pose.

Una postura baja con el brazo delante del rostro sigue indicando daño al perderse el cambio de tinta.

## Referencia visual de la clase

![La línea tiene una muesca fija. A 0,4 px por cuadro, compará los pares 1 y 2, 3 y 4, 5 y 6. ¿Dónde se mueve el bloque?](../../../../assets/laminas/39.png)

La línea tiene una muesca fija. A 0,4 px por cuadro, compará los pares 1 y 2, 3 y 4, 5 y 6. ¿Dónde se mueve el bloque?

[Tira PNG](../../../../assets/tiras/39.png) · 6 celdas de 14×12 px

[Más resoluciones de la materia](../README.md)
