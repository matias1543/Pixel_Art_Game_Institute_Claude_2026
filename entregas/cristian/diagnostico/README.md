# PA00 — Evaluación diagnóstica · Cristian

> **Fecha:** 12 de diciembre de 2026 · **Corrige:** Dirección Académica (modo Art Critique)
>
> La PA00 **no se aprueba ni se desaprueba**: no lleva nota. Sirve para fijar el punto de partida y para comparar al final de la carrera.

## Entregas

| Parte | Archivo |
|---|---|
| A — Autoevaluación | [parte-a.jpg](parte-a.jpg) |
| B — Preguntas conceptuales | [parte-b.jpg](parte-b.jpg) |
| C1 — Dibujo del natural (zapato) | [c1-zapato.jpg](c1-zapato.jpg) |
| C2 — Formas y luz | [c2-formas.jpg](c2-formas.jpg) |
| C3 — Cofre 32×32, 4 colores | ![cofre](c3-cofre_x8.png) |
| C4 — Paleta de bosque de noche y tile de pasto 16×16 | ![tile](c4-tile_x8.png) |
| C4 — El mismo tile repetido 3×3 (lo agregó la corrección) | ![tile repetido](c4-tile_repetido-3x3_x8.png) |
| C5 — Pelota que rebota, 6 cuadros | ![pelota](c5-pelota_x8.gif) |
| D — Lectura de una imagen | [parte-d.jpg](parte-d.jpg) |

Los PSD originales (`c3-cofre.psd`, `c4-tile.psd`, `c5-pelota.psd`) van en esta carpeta; se suben con Git LFS. Las versiones `_x8` son ampliaciones con escala entera hechas por la corrección. El GIF original tenía **duración 0** en todos los cuadros; el ampliado usa 100 ms por cuadro solo para poder verlo.

## Resultado

* **Parte A:** promedio **0** (todas las áreas en 0)
* **Ruta:** **sin experiencia en dibujo** ([plan de estudios](../../../contenido/plan-de-estudios.md#rutas-según-la-experiencia-previa))
* **Ajustes acordados** (según la [tabla de interpretación](../../../contenido/evaluacion-diagnostica.md#interpretación)):
  * Ritmo normal, **sketchbook diario obligatorio** y ejercicios extra de observación en PA01
  * El cofre (C3) queda como **"antes"** del portfolio
  * El timing parejo de la animación es esperable antes de PA08
  * Pendiente: confirmar si programa. Si no, hace la **ruta sin código** en PA13 y PA14

## Devolución

### 1. Qué hiciste bien
* **Honestidad:** en la parte B contestaste "no sé" en lugar de inventar
* **C1, zapato:** se reconoce. Tiene talón, cordones, la puntera que sube y el grosor de la suela. Miraste el objeto, no dibujaste "un zapato de memoria"
* **C2, formas:** la luz es **coherente**: viene del mismo lado en las tres figuras. El rayado de la esfera sigue la curva
* **C3, cofre:** cumple la consigna (4 colores + transparencia), es simétrico, separa tapa y cuerpo y se entiende a 32×32
* **C4, tile:** buen rango de valores, del más oscuro al más claro, sin dos colores con el mismo brillo. El azul oscuro para la noche fue buen instinto
* **C5, pelota:** tiene **squash** al tocar el piso, el principio de animación más importante, aplicado sin que nadie te lo explicara

### 2. Qué mejorar · 3. Errores · 4. Por qué son un problema · 5. Cómo corregirlos

| Práctica | Error | Por qué es un problema | Cómo corregirlo |
|---|---|---|---|
| C2 | Se pidió luz de **arriba a la izquierda**; en las tres figuras parece venir de **arriba a la derecha** | En un juego todos los assets comparten la luz; uno al revés salta a la vista | Dibujar una flechita con la dirección de la luz antes de sombrear |
| C2 cilindro | La base es una **línea recta**, pero arriba hay una elipse | Se ve plano, como un vaso recortado | La base también es una elipse |
| C2 | No hay **sombra proyectada** | Los objetos flotan | Una mancha oscura en el piso, del lado opuesto a la luz |
| C3 | **Todas** las líneas internas son negras | Pesa mucho; contorno, tablas y herrajes compiten | Negro solo en el contorno exterior; el marrón oscuro para las tablas |
| C3 | Sin luz: los dos lados son idénticos | Se ve plano, como un ícono | Aclarar el lado de la luz y oscurecer el otro con los mismos 4 colores |
| C3 | La cerradura son 2 píxeles negros | Es el centro de interés del cofre y casi no se ve | Placa dorada en el centro con el ojo de la llave |
| C4 | Los bordes tienen píxeles oscuros y las esquinas uno muy claro | Al repetir el tile aparece una **cuadrícula de puntos** cada 16 píxeles (ver la imagen 3×3) | Que cada borde continúe en el lado opuesto; probar siempre el tile repetido |
| C4 | Dithering en **filas regulares** | Parece tela o reja, no pasto | Clusters irregulares con forma de matas y hojas |
| C4 | Verdes **amarillentos y claros** | Se ve como pasto de día | Bajar el brillo de los claros y correr los verdes hacia azul o cian (hue shifting) |
| C5 | Al caer baja **7 px por cuadro, siempre igual** | Cae a velocidad constante; una pelota real acelera | Pasos chicos arriba y grandes abajo, por ejemplo 2, 5 y 9 |
| C5 | Al subir: **3, 4 y 7 px**, lenta abajo y rápida arriba | Es al revés: al despegar va rápida y frena arriba | Invertir el espaciado de subida |
| C5 | Al tocar el piso se aplasta **solo abajo**, y en el cuadro siguiente queda **más grande** que la pelota (15×11 contra 11×11) | Parece que se derrite y después se infla | Squash: más ancha y más baja a la vez. Al despegar, stretch: más alta y más angosta |
| C5 | El GIF tiene **duración 0** en todos los cuadros | La velocidad depende del programa con que se abra | Definir el tiempo de cada cuadro (por ejemplo 100 ms) y más tiempo en el punto más alto |

**Parte B:**
* Pregunta 5 ("el borde y colores"): va por buen camino. Lo más preciso es **contraste de valor**, silueta y saturación
* Pregunta 6 ("por la cantidad de frames"): no es la cantidad, es que **todos duran lo mismo**. Un movimiento real acelera y frena
* El resto, en la [resolución de referencia](../../../ejercicios/resultados/diagnostico/ej1/README.md)

**Parte D:** el tamaño es una razón real para mirar primero el gólem. Pero el **fuego** es lo más brillante y saturado (naranja sobre gris azulado), y el ojo suele ir ahí antes. La separación está bien vista; además, los magos son **rojo y azul saturados** sobre un fondo **desaturado** y tienen una **sombra oscura bajo los pies**. Estimar 8 colores para el personaje es razonable.

### 6. Qué practicar antes de PA01
1. **Sketchbook diario, 15 minutos:** objetos de la casa del natural, sin borrar
2. **Esfera, cubo y cilindro todos los días** con luz de arriba a la izquierda: sombra propia, sombra proyectada y la base del cilindro como elipse
3. **Rehacer la pelota** cambiando solo el espaciado y el squash, sin agregar cuadros

La respuesta a la pregunta 7 ("empezar a dibujar") coincide con el diagnóstico. En el zapato y en la luz coherente ya se ve que **observás**, que es lo más difícil de enseñar.
