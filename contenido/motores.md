# PA13 · Integración en motores

[Plan de estudios](plan-de-estudios.md) · Avanzado · 9 h de clase · Requisitos · PA08, PA10

## Una unidad de mundo

La densidad de importación, la escala de presentación y el filtro resuelven problemas distintos. Una imagen puede tener bordes nítidos y medir el doble de lo necesario. Medí primero un objeto que conserve su tamaño, como la baldosa bajo los pies.

**Pixel Logic** · pp. 19–21, 106–113, 174–179 · [Herramientas y límites](capitulos/00.md) · [Legibilidad](capitulos/04.md) · [Limpieza](capitulos/07.md)

![La referencia cuadrada mide una unidad. Con 32 PPU el personaje mide la mitad que con 16 PPU. Compará A y B.](../assets/laminas/38.png)

La referencia cuadrada mide una unidad. Con 32 PPU el personaje mide la mitad que con 16 PPU. Compará A y B.

[Tira PNG](../assets/tiras/38.png) · 2 celdas de 48×32 px

### Video de la materia

[Ver demostración de 24 segundos](../videos/PA13.mp4) · Sin audio · [38 · La misma escena en Unity](../lecciones/clase-38.md)

1. La baldosa mide 16 px y ocupa una unidad.
2. A 16 PPU, el cadete mide una unidad y media.
3. Con 32 PPU mide 0,75 unidades en la escena.
4. Corregí la importación y volvé a medir.

## Clases y lecturas

| Clase | Materia | Pixel Logic · pp. | Modalidad | Prácticos extra |
| --- | --- | --- | --- | --- |
| [37 · El primer cuarto en Godot](../lecciones/clase-37.md) | PA13 | 19–21, 109–113, 232–234 | TP | T53 |
| [38 · La misma escena en Unity](../lecciones/clase-38.md) | PA13 | 19–21, 106–113, 174–179 | Práctica | T54 |
| [39 · Una cámara que acompaña](../lecciones/clase-39.md) | PA13 | 190–198, 208–211, 235–236 | TP | T55 |

## Prácticos resueltos de profundización

- [T53 · El píxel de control](../ejercicios/consignas/motores/ej1.md) · 35 min · [Resolución](../ejercicios/resultados/motores/ej1/README.md)
- [T54 · Importar un clip sin saltos](../ejercicios/consignas/motores/ej2.md) · 35 min · [Resolución](../ejercicios/resultados/motores/ej2/README.md)
- [T55 · La cámara y el cambio de tinta](../ejercicios/consignas/motores/ej3.md) · 30 min · [Resolución](../ejercicios/resultados/motores/ej3/README.md)

## Laboratorio

[Abrir el ejemplo en Godot](../godot/README.md). En Unity usá la misma [tira de caminata](../assets/tiras/23.png). El laboratorio sirve para estudiar velocidad, escala y filtro. Tu habitación y el juego final se construyen durante la cursada.

## Evidencia de aprendizaje

Escena en motor con escala declarada y movimiento estable.

- **37** · ¿Podés identificar si el fallo nace en la textura, en el nodo o al presentar la ventana?

- **38** · ¿Podés reemplazar un gráfico por otra variante del mismo tamaño sin tocar la escena?

- **39** · ¿Se conserva la distancia con el piso durante el apoyo, incluso al invertir la dirección?

[Cómo evaluar](evaluacion.md) · [Plantillas](../plantillas/README.md) · [Todas las clases](../lecciones/README.md)
