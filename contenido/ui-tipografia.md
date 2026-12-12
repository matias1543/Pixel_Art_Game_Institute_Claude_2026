# PA12 — Interfaz (UI) y tipografía pixel

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Arte 2D (interfaz) · **Clases:** 2 · **Correlativas:** PA05
>
> **Objetivos de aprendizaje**
> * Diseñar HUD, paneles e íconos legibles
> * Usar 9-slice
> * Diseñar o elegir una fuente pixel adecuada
>
> **Conocimientos previos:** PA05; se recomienda cursar en paralelo Game Design GD15 (UX)

> 🎬 **Video de la clase:** [Interfaz y tipografía pixel, con Pixi (0:59)](../videos/PA12_interfaz_y_tipografia.mp4) · verlo antes o después de leer

## La UI en pixel art

* La interfaz es la parte del juego que **más se lee**: tiene que ser clara antes que bonita
* Elementos típicos: **HUD** (vida, energía, munición, minimapa), menús, inventario, diálogos, tooltips, botones, cursores, íconos
* Decisión clave: ¿la UI está a la **misma escala** que el juego o a una escala mayor?
  * Misma escala: coherencia total, pero menos espacio para texto
  * Escala distinta (ej. juego ×4 y UI ×2): más espacio para texto, pero hay que cuidar que el estilo combine
  * Muchos juegos renderizan el juego en baja resolución y la UI aparte, a mayor resolución

## Paneles y 9-slice

* **9-slice** (o 9-patch): un panel se divide en 9 partes; las esquinas no se deforman y los bordes/centro se **repiten** (o estiran)
* Permite hacer cajas de diálogo y botones de cualquier tamaño con un solo sprite
* En pixel art: usar **repetición** (*tiled*) en lugar de estiramiento para que los píxeles no se deformen
* En Aseprite se marcan con **Slices** con *9-slices* activado; Unity (Sprite Editor > Border) y Godot (`NinePatchRect`) los usan directamente

## Íconos

* Tamaños: 8×8, 12×12, 16×16, 24×24, 32×32
* Silueta clara, un solo concepto por ícono
* Familia coherente: mismo grosor de contorno, misma luz, mismo nivel de detalle
* Estados: normal, resaltado, deshabilitado (no solo con color: también con opacidad o forma)

## Tipografía pixel (bitmap fonts)

* Las fuentes pixel se dibujan **glifo por glifo** en una grilla
* Medidas:
  * **Altura de mayúsculas** (cap height): 5 a 8 px son comunes
  * **Altura x** (minúsculas): 3 a 6 px
  * **Descendentes** (g, j, p, q, y): 1–2 px
  * **Espaciado** entre letras: normalmente 1 px
  * **Interlineado**: al menos 1–2 px extra
* Tipos:
  * **Monoespaciadas**: todas las letras del mismo ancho (más fácil de programar, estética retro)
  * **Proporcionales**: cada letra con su ancho (más legibles y compactas)
* **Español**: incluir **á é í ó ú ü ñ ¿ ¡** y mayúsculas acentuadas. Si se planifica localizar, considerar otros idiomas desde el principio
* **Legibilidad**: probar con textos reales, en pantalla chica, con las letras que más se confunden (l, I, 1; O, 0; rn, m)
* Herramientas: **BitFontMaker2** (web), **FontStruct**, **Bits'n'Picas**; también se puede dibujar un *sprite sheet* de caracteres y usarlo como fuente en el motor
* Muchas fuentes pixel gratuitas tienen licencias abiertas (OFL, CC0): **revisar siempre la licencia**

## Diálogos

* Caja de diálogo con 9-slice, retrato opcional, nombre del personaje
* Texto que aparece letra por letra (con posibilidad de saltarlo)
* Contraste alto entre texto y fondo
* Ancho de línea limitado para leer cómodo

## Cursores y feedback

* Cursor de 8–16 px con el **punto activo** claro (la punta)
* Feedback de botones: presionado (1 px más abajo, más oscuro), resaltado, deshabilitado
* Animaciones cortas en la UI (aparecer, desaparecer, selección) dan "juice"

## Ejemplos resueltos

### Ejemplo resuelto: 9-slice
![Panel 9-slice](../ejercicios/resultados/ui/ej2/panel_nine_slice.png)
* Un panel de 24×24 cortado a 8 px de cada borde sirve para cualquier tamaño: las esquinas no cambian y los bordes y el centro se **repiten**

### Ejemplo resuelto: medidas de una fuente
* Mayúsculas de 7 px + 2 px reservados arriba para los acentos de las mayúsculas + 2 px de descendentes = 11 px de alto total; con 1 px de separación, el interlineado es de **12 px**

### Contraejemplo
* Estirar el panel en lugar de repetirlo: el borde de 1 px pasa a medir 3 px de un lado y 1 de otro, y los píxeles se deforman

## Errores frecuentes
* HUD que compite con el juego
* Fuentes ilegibles a tamaño real
* Fuentes sin caracteres del español
* Íconos que dependen solo del color

## Actividades prácticas
* [Ejercicios de PA12](../ejercicios/consignas/ui/README.md) · [Resoluciones](../ejercicios/resultados/ui/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Legibilidad desde el jugador, no solo estética
* Familia visual coherente
* Fuente completa y probada con texto real
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* [BitFontMaker2](https://www.pentacom.jp/pentacom/bitfontmaker2/)
* [Game UI Database](https://www.gameuidatabase.com/) (referencias de interfaces de juegos)
* [Godot — NinePatchRect](https://docs.godotengine.org/en/stable/classes/class_ninepatchrect.html)
* [Unity — 9-slicing sprites](https://docs.unity3d.com/Manual/9SliceSprites.html)

## Autoevaluación
1. ¿Qué ventaja tiene el 9-slice y por qué conviene repetir en lugar de estirar?
2. ¿Qué diferencia hay entre una fuente monoespaciada y una proporcional?
3. ¿Qué caracteres no pueden faltar en una fuente para un juego en español?
4. ¿Por qué muchos juegos renderizan la UI a una resolución distinta que el juego?
5. ¿Cómo mostrarías que un botón está deshabilitado sin depender solo del color?

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Permite usar un solo panel para cualquier tamaño sin deformar las esquinas. Repetir conserva el tamaño de los píxeles; estirar los deforma.
2. En la **monoespaciada** todas las letras ocupan el mismo ancho (la `i` igual que la `m`); en la **proporcional** cada letra tiene su ancho. La proporcional se lee mejor y entra más texto.
3. á é í ó ú ü ñ, sus mayúsculas Á É Í Ó Ú Ü Ñ, y los signos de apertura ¿ ¡.
4. Para tener más espacio para texto y mejor legibilidad (por ejemplo, el juego a ×4 y la UI a ×2), a costa de cuidar que los estilos combinen.
5. Con menor contraste o un patrón de dithering, un ícono de candado, sin animación al pasar el cursor y con un texto o tooltip que explique por qué no está disponible.

</details>
