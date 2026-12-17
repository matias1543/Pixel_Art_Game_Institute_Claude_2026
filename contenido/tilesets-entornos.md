# PA10 · Tilesets y entornos

[Plan de estudios](plan-de-estudios.md) · Intermedio · 12 h de clase · Requisitos · PA06

## Qué vecino falta

Cada cara ocupada aporta un número. Dos vecindarios con las mismas cuatro caras y diagonales distintas comparten índice. Esta limitación explica por qué ciertas esquinas requieren reglas adicionales. Probá el comportamiento en un pasillo antes de dibujar las texturas.

**Pixel Logic** · pp. 137–142, 147–151, 158–159 · [Perspectivas del juego](capitulos/06.md)

![La máscara central cambia de 15 a 13 cuando se quita el este. En el pasillo horizontal vale 10.](../assets/laminas/31.png)

La máscara central cambia de 15 a 13 cuando se quita el este. En el pasillo horizontal vale 10.

[Tira PNG](../assets/tiras/31.png) · 3 celdas de 24×24 px · [Atlas 4×4](../assets/tiras/31_atlas.png)

### Video de la materia

[Ver demostración de 24 segundos](../videos/PA10.mp4) · Sin audio · [31 · Autotiling con cuatro vecinos](../lecciones/clase-31.md)

1. Cuatro vecinos suman 1 + 2 + 4 + 8 = 15.
2. Al sacar el este se restan 2. Quedan 13.
3. Solo este y oeste suman 10 en el pasillo.
4. Predecí qué bordes cambian al quitar una pieza.

## Clases y lecturas

| Clase | Materia | Pixel Logic · pp. | Modalidad | Prácticos extra |
| --- | --- | --- | --- | --- |
| [29 · Baldosas sin costuras](../lecciones/clase-29.md) | PA10 | 116–129, 139–142, 170–173 | Práctica | T41 |
| [30 · Una plataforma que se entiende](../lecciones/clase-30.md) | PA10 | 79, 109–112, 137–140 | TP | T42 |
| [31 · Autotiling con cuatro vecinos](../lecciones/clase-31.md) | PA10 | 137–142, 147–151, 158–159 | TP | T43 |
| [32 · Profundidad por capas](../lecciones/clase-32.md) | PA10 | 83–85, 109–113, 235–236 | TP | T44, T45 |

## Prácticos resueltos de profundización

- [T41 · La costura en el centro](../ejercicios/consignas/tiles/ej1.md) · 25 min · [Resolución](../ejercicios/resultados/tiles/ej1/README.md)
- [T42 · Una plataforma que cambia de largo](../ejercicios/consignas/tiles/ej2.md) · 30 min · [Resolución](../ejercicios/resultados/tiles/ej2/README.md)
- [T43 · Dieciséis máscaras por lados](../ejercicios/consignas/tiles/ej3.md) · 35 min · [Resolución](../ejercicios/resultados/tiles/ej3/README.md)
- [T44 · Una ciudad en tres planos](../ejercicios/consignas/tiles/ej4.md) · 35 min · [Resolución](../ejercicios/resultados/tiles/ej4/README.md)
- [T45 · Luces que compiten](../ejercicios/consignas/tiles/ej5.md) · 25 min · [Resolución](../ejercicios/resultados/tiles/ej5/README.md)

## Evidencia de aprendizaje

Atlas, sala y fondo con movimiento por capas.

- **29** · ¿Hay alguna línea o marca repetida que parezca indicar por error un camino?

- **30** · ¿Se puede marcar dónde aterriza el cadete sin mostrar la capa de colisión?

- **31** · ¿Al retirar una pieza cambian los vecinos correctos y se conserva el interior continuo?

- **32** · ¿Podés encontrar al cadete en las cinco posiciones y ordenar las capas por distancia?

[Cómo evaluar](evaluacion.md) · [Plantillas](../plantillas/README.md) · [Todas las clases](../lecciones/README.md)
