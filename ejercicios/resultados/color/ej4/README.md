# Resolución de T19 · Avisos sin depender del rojo

[Volver a la consigna](../../../consignas/color/ej4.md) · [14 · Color en contexto](../../../../lecciones/clase-14.md)

**Pixel Logic** · pp. 79, 95–96, 104–113 · [Color](../../../../contenido/capitulos/03.md) · [Legibilidad](../../../../contenido/capitulos/04.md)

## Problema

Representá tres estados de una cinta transportadora en 12×12. Pintá marcha, espera y fuera de servicio con igual tamaño exterior. Duplicá la fila, quitá color y tapá las palabras.

## Una solución razonada

Ensayá triángulo, dos barras y una cruz. Si las barras se funden, recuperá una columna de aire. Si la cruz desaparece, cambiá el valor del símbolo. La lectura en gris detecta dependencia del color, aunque no cubre todas las formas de visión.

## Comprobación

Reducí los signos a 8×8 y compará de nuevo sin rótulos.

Una cruz, un aro y una punta se distinguen mejor en miniatura si no comparten el mismo marco grueso.

## Referencia visual de la clase

![Los tres centros son #818181. Si los ves distintos, comprobá la muestra con el cuentagotas.](../../../../assets/laminas/14.png)

Los tres centros son #818181. Si los ves distintos, comprobá la muestra con el cuentagotas.

[Tira PNG](../../../../assets/tiras/14.png) · 3 celdas de 16×16 px

[Más resoluciones de la materia](../README.md)
