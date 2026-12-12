# PA03 — Herramientas

> **Departamento:** Arte y Dirección Visual · **Profesor responsable:** Profesor de Pixel Art · **Clases:** 2 · **Correlativas:** PA02
>
> **Objetivos de aprendizaje**
> * Configurar Aseprite (o Pixelorama) para trabajar con comodidad
> * Usar capas, frames, tags, tintas y modos de color
> * Exportar sprite sheets y usar la línea de comandos
>
> **Conocimientos previos:** PA02
>
> **Nota del departamento:** la línea de comandos y los scripts de Lua son opcionales; si programás, te van a resultar naturales. Usalos para **eliminar trabajo repetitivo**, no para reemplazar la práctica de dibujo. Aprender Aseprite no es aprender pixel art

> 🎬 **Video de la clase:** [Herramientas, con Pixi (1:26)](../videos/PA03_herramientas.mp4) · verlo antes o después de leer
>
> 📘 **Lecciones guiadas:** [clase 8](../lecciones/clase-08.md) · [clase 9](../lecciones/clase-09.md) · paso a paso, con prácticas cortas

## Software

| Programa | Precio | Fortalezas |
|---|---|---|
| **Aseprite** | Pago (bajo costo) / código fuente disponible para compilar | El estándar de la industria: animación, capas, tags, paletas, tilemaps, scripting en Lua, exportación de sprite sheets |
| **LibreSprite** | Gratis | Fork libre de una versión antigua de Aseprite |
| **Pixelorama** | Gratis, open source | Hecho en Godot, animación, capas, tilemaps; corre también en navegador |
| **Pyxel Edit** | Pago | Muy bueno para **tilesets** (edición en vivo de tiles repetidos) |
| **Photoshop / Krita / GIMP** | Varios | Usables configurando lápiz sin anti-aliasing y escalado por vecino más cercano |
| **Piskel** | Gratis, en navegador | Rápido para aprender y prototipar |
| **Tiled / LDtk** | Gratis | **Editores de niveles** con tilesets (no de dibujo) |

* En esta carrera usamos **Aseprite** como herramienta principal (todo lo visto se puede hacer en Pixelorama)

## Hardware

* **Mouse**: suficiente y, para muchos artistas, preferido para pixel art (precisión de clic)
* **Tableta gráfica**: útil para bocetar y para pixel art de alta resolución o "pintado"
* **Monitor**: calibrado lo mejor posible; revisar el trabajo también en pantallas de celular y TV
* **Atajos**: un teclado con atajos personalizados (o un macro pad) acelera muchísimo

## Aseprite: la interfaz

* **Canvas**: el lienzo. Zoom con la rueda; activar la **grilla de píxeles** (*View > Pixel Grid*) y una **grilla de tiles** (*View > Grid*, configurable en *View > Grid Settings*)
* **Paleta**: los colores del archivo. Se puede cargar, guardar y ordenar
* **Timeline** (`Tab` la muestra/oculta): **capas** (filas) y **frames** (columnas)
* **Barra de contexto**: opciones de la herramienta actual (tamaño, tinta, *Pixel-perfect*)
* **Preview** (*View > Preview*, o `F7`): una ventana chica con la imagen al 100 %. **Dejala siempre abierta**: es como la ve el jugador

## Aseprite: herramientas y atajos esenciales

| Atajo | Herramienta / acción |
|---|---|
| `B` | Lápiz (*Pencil*) |
| `E` | Goma |
| `G` | Bote de pintura (*Paint Bucket*) — desactivar *Contiguous* para reemplazar un color en toda la imagen |
| `I` o `Alt` (mantener) | Cuentagotas |
| `M` | Selección rectangular |
| `V` | Mover |
| `Shift` + clic | Línea recta desde el último punto |
| `X` | Intercambiar color de frente y fondo |
| `Ctrl+Z` / `Ctrl+Y` | Deshacer / rehacer |
| `Enter` | Reproducir la animación |
| `,` y `.` | Frame anterior / siguiente |
| `Alt+N` | Nuevo frame |

* **Pixel-perfect** (casilla en la barra del lápiz): elimina los "dobles" en las esquinas de los trazos a mano alzada. Ver [Líneas y formas](lineas-formas.md#pixel-perfect)
* **Tintas** (*Ink*):
  * *Simple*: pinta el color
  * **Shading**: cada pasada mueve el color a la siguiente posición en la **rampa** seleccionada en la paleta. Ideal para sombrear
  * *Lock Alpha*: pinta solo sobre píxeles ya pintados (no se sale del sprite)
* **Simetría** horizontal/vertical: para personajes de frente y objetos
* **Brushes personalizados**: seleccionar un área y `Ctrl+B` la convierte en pincel (útil para texturas y tiles)

## Modos de color

* **RGB**: cada píxel guarda su color. Flexible
* **Indexed** (*Sprite > Color Mode > Indexed*): cada píxel guarda **el número del color en la paleta**. Si cambiás el color en la paleta, cambia en toda la imagen al instante
  * Ideal para trabajar con paletas limitadas, hacer **variantes de color** (*palette swaps*) y probar paletas
* **Grayscale**: escala de grises

## Capas, frames y tags

* **Capas**: separar boceto, contorno, color, sombras, efectos. Las capas se pueden agrupar
* **Capas de referencia** (*Reference Layer*): no se exportan, sirven para calcar o tener referencias
* **Frames**: cada cuadro de la animación, con **duración en milisegundos** individual (*Frame Properties*)
* **Cels**: el contenido de una capa en un frame. Se pueden **vincular** (*linked cels*) para reutilizar el mismo dibujo en varios frames
* **Tags**: nombran rangos de frames (`idle`, `walk`, `attack`). Se usan al exportar y en los motores
* **Onion skin** (papel cebolla): muestra frames anteriores y siguientes semitransparentes
* **Slices**: marcan zonas con nombre (útiles para 9-slice de UI y hitboxes)

## Tilemaps en Aseprite

* Desde la versión 1.3, Aseprite tiene **capas de tilemap** (*Layer > New > New Tilemap Layer*)
* Se define el tamaño del tile (8, 16, 32…) y se dibuja: Aseprite detecta tiles repetidos y los guarda en un **tileset**
* Modos: **dibujar píxeles** sobre los tiles (se actualizan todas las copias) o **colocar tiles** del tileset
* Lo profundizamos en [Tilesets y entornos](tilesets-entornos.md)

## Exportar

* **File > Export Sprite Sheet** (`Ctrl+E`):
  * *Layout*: por filas, columnas, empaquetado
  * Separar por **tags** o por **capas**
  * **Padding / extrude**: margen entre frames para evitar que se "contaminen" los bordes en el motor
  * **JSON data**: archivo con la posición y duración de cada frame (lo leen motores y librerías)
* **File > Export As**: PNG, GIF animado (para redes), secuencias de PNG
* Exportar siempre en **escala 1x** para el motor; escalar ×N solo para mostrar en redes o portfolio

## Línea de comandos y scripts

* Aseprite se puede usar sin interfaz (*batch mode*) para exportar automáticamente:

```bash
# Exportar una sprite sheet con su JSON, separando por tags
aseprite -b heroe.aseprite \
  --sheet heroe_sheet.png --sheet-type packed \
  --data heroe_sheet.json --format json-array \
  --list-tags --split-tags

# Exportar una versión ampliada x4 para redes
aseprite -b heroe.aseprite --scale 4 --save-as heroe_x4.gif
```

* **Scripts en Lua** (*File > Scripts*): automatizan tareas repetitivas (generar rampas, exportar todo un proyecto, renombrar capas). Ejemplo en [Producción y pipeline](pipeline.md#automatización)

> 📖 **Profundización** con referencia en *Pixel Logic: A Guide to Pixel Art* (Michael Azzi, 2019), prólogo y capítulo 7. Las ideas están explicadas con nuestras palabras y los ejemplos son propios.

## Las cuatro herramientas mínimas

* Cualquier programa sirve si tiene estas cuatro, **sin suavizado**:

| Herramienta | Para qué | Cuidado con |
|---|---|---|
| Lápiz de 1 px | Poner píxeles exactos | Que no tenga suavizado ni presión |
| Cuentagotas | Tomar un color de la imagen (suele estar en el clic derecho o en Alt) | — |
| Goma | Borrar (o pintar con el color de fondo) | — |
| Balde | Rellenar zonas | Un hueco en el contorno y se llena todo el lienzo |

* **Evitar** al principio: pinceles con suavizado, degradados automáticos, desenfoques y filtros. El resultado no se puede predecir, y el pixel art se trata de control
* **Mouse o tableta**: los dos sirven. El mouse da precisión de clic (bueno para limpiar); la tableta da trazos más naturales (buena para bocetar). El **teclado** es la tercera herramienta: aprender los atajos ahorra horas

## La vista previa a tamaño real

* Mientras se trabaja con mucho zoom, hay que tener **siempre** una ventana con la imagen al **100 %** (en Aseprite: *View > Preview*)
* Lo que importa es cómo se ve a tamaño real; con zoom los errores se esconden o se exageran

## Selección sin suavizado y rotaciones

* La **herramienta de selección** (rectángulo y lazo) es la mejor aliada para corregir proporciones al final: se selecciona una parte y se mueve, sin redibujar. El lazo tiene que estar **sin suavizado**
* Rotar un sprite con la herramienta común deforma las líneas. Aseprite incluye el algoritmo **RotSprite**, que da mejores resultados, pero **siempre** hay que limpiar a mano después

## Ejemplos resueltos

### Ejemplo resuelto: exportar desde la línea de comandos
```bash
aseprite -b heroe.aseprite \
  --sheet heroe_sheet.png --sheet-type packed \
  --data heroe_sheet.json --format json-array --list-tags
```
* Resultado: `heroe_sheet.png` con todos los frames y `heroe_sheet.json` con la posición y duración de cada uno, y los tags (`idle`, `walk`...) para que el motor sepa dónde empieza cada animación

### Ejemplo resuelto: palette swap en modo Indexed
* Un sprite en Indexed guarda **números** de la paleta. Si el color 5 era rojo y lo cambiás a violeta, todos los píxeles con el 5 pasan a violeta al instante. Así se hacen los enemigos de élite y el "jugador 2"

### Contraejemplo
* Dibujar sin la ventana de Preview y revisar todo con zoom ×800: los errores de legibilidad (silueta, contraste) solo se ven a tamaño real

## Errores frecuentes
* Trabajar siempre con zoom y nunca mirar el preview al 100 %
* Usar herramientas de selección y transformación (rotar, escalar) que destruyen los píxeles
* Aprender atajos y scripts antes de aprender a dibujar

## Actividades prácticas
* [Ejercicios de PA03](../ejercicios/consignas/herramientas/README.md) · [Resoluciones](../ejercicios/resultados/herramientas/README.md) (modo examen: intentá primero)
* Cada entrega lleva una [autocrítica](../plantillas/autocritica.md)

## Criterios de evaluación
* Configuración y organización del archivo (capas, tags, nombres)
* Exportación correcta (1x para el motor, ampliado con escala entera para mostrar)
* Escala de 1 a 10 según las [rúbricas](evaluacion.md)

## Bibliografía y material complementario
* Libro: *Pixel Logic: A Guide to Pixel Art* — Michael Azzi (2019). Referencia de la sección de profundización de esta materia
* [Aseprite — documentación oficial](https://www.aseprite.org/docs/)
* [Aseprite — referencia de la CLI](https://www.aseprite.org/docs/cli/)
* [Aseprite — API de scripting](https://www.aseprite.org/api/)
* [Pixelorama](https://orama-interactive.itch.io/pixelorama)
* [LDtk](https://ldtk.io/) y [Tiled](https://www.mapeditor.org/)

## Autoevaluación
1. ¿Para qué sirve la casilla *Pixel-perfect* del lápiz?
2. ¿Qué ventaja tiene trabajar en modo de color *Indexed*?
3. ¿Qué es un tag y para qué se usa al exportar?
4. ¿Por qué conviene dejar siempre abierta la ventana de preview?
5. Escribí el comando de Aseprite para exportar un archivo como sprite sheet con JSON.

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. Evita los **dobles** al dibujar líneas a mano: Aseprite elimina automáticamente el píxel que formaría una "L".
2. Los píxeles guardan el **índice** de la paleta: se puede cambiar un color y se actualiza todo el sprite (palette swap), y es imposible usar por error un color fuera de la paleta.
3. Un nombre para un rango de frames (por ejemplo, `walk` del 5 al 12). Al exportar con `--list-tags`, el JSON incluye los tags y el motor sabe qué frames forman cada animación.
4. Porque muestra el sprite a **tamaño real** mientras trabajás ampliado: la legibilidad se juzga al 100 %.
5. `aseprite -b archivo.aseprite --sheet archivo_sheet.png --data archivo_sheet.json --format json-array --list-tags`

</details>
