# Resolución — Ejercicio 1: Configurar Aseprite

[Ver consigna](../../../consignas/herramientas/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Configuración resultante (`plantilla_64.aseprite`):**

| Paso | Dónde | Valor |
|---|---|---|
| Lienzo | *File > New* | 64×64, RGB, fondo transparente |
| Pixel Grid | *View > Show > Pixel Grid* | Activado (visible con zoom) |
| Grilla | *View > Grid Settings* | 16×16; *View > Show > Grid* |
| Preview | *View > Preview* (`F7`) | Ventana al costado, al 100 % |
| Paleta | Menú de la paleta > *Load Palette* | `paleta_curso_16.hex` |

**Ejemplo de 5 atajos documentados:**

| Atajo | Acción | Por qué |
|---|---|---|
| `Q` | Tinta *Shading* | Sombrear con la rampa sin cambiar de color a mano |
| `F` | *Flip Horizontal* | Revisar la simetría y los errores (al espejar se notan) |
| `R` | Rotar selección 90° | Tiles y props |
| `T` | *Tiled Mode* | Probar tiles sin costuras |
| `Shift+Q` | Tinta *Simple* | Volver a pintar normal |

* Además, guardá el **workspace** (la disposición de paneles) que te resulte cómodo

## Cómo se llega

1. Seguí la tabla en orden
2. En *Edit > Keyboard Shortcuts* buscá la acción por nombre y asignale la tecla; si ya está usada, Aseprite avisa
3. Guardá el archivo y abrilo de nuevo para verificar que la paleta y la grilla quedaron

## Errores frecuentes

* Grilla de 16×16 confundida con el Pixel Grid (son dos cosas distintas)
* Pisar atajos que ya usás sin darte cuenta
* Guardar sin la paleta cargada

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Lienzo, grillas y Preview configurados | 3 |
| Paleta cargada | 2 |
| 5 atajos documentados con su motivo | 3 |
| Archivo guardado como plantilla | 2 |
