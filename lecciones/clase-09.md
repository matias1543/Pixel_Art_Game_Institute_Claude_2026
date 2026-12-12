# Clase 9 · Capas, cuadros y exportar

**Materia:** [PA03 Herramientas](../contenido/herramientas.md) · **Tiempo total:** 3 sesiones de 45 minutos

> **Al terminar vas a poder:** organizar un dibujo en capas, hacer tu primera animación con duraciones por cuadro, nombrarla con tags y exportarla como sprite sheet y como GIF.
>
> **Necesitás:** Aseprite (o una alternativa) y tu `plantilla_64.aseprite` de la clase 8.

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, práctica 1 |
| B | Parte 3 y práctica 2: el cuadrado que rebota |
| C | Parte 4 y ejercicio 3 de PA03. "¿Lo hice bien?" |

---

## Parte 1 · Capas: separar para no romper

Una **capa** es como una hoja transparente. Separar el boceto, el contorno, el color y los efectos en capas distintas te deja corregir una cosa sin romper las otras.

* `Shift+N`: capa nueva
* El ojito oculta una capa; el candado la bloquea
* Una **capa de referencia** (*Layer > New > New Reference Layer from File*) sirve para tener una foto al costado: no se exporta

Pero ojo, como advierte Azzi: el pixel art **suele terminar en una sola capa**. Usá capas para trabajar, y uní las que ya no necesites separar (*Layer > Merge Down*), sobre todo antes de animar.

### ✏️ Práctica 1 · Tres capas (10 min)

1. En tu plantilla, creá las capas `boceto`, `contorno` y `color`
2. Boceteá un objeto en `boceto` con un color claro
3. Calcalo limpio en `contorno` y rellenalo en `color` (debajo del contorno)
4. Ocultá `boceto`

## Parte 2 · Cuadros, duración y tags

![Línea de tiempo: capas por cuadros y tags](img/c09_linea_de_tiempo.png)

* Cada **columna** de la línea de tiempo es un **cuadro** (*frame*) de la animación. `Alt+N` agrega uno
* Cada cuadro tiene su **duración en milisegundos** (doble clic en el número, o *Frame > Frame Properties*). No tienen que durar todos lo mismo
* Un **tag** (*Frame > Tags > New Tag*) le pone nombre a un rango de cuadros: `rebote`, `quieto`, `caminar`. Los motores de juego leen esos nombres
* La **piel de cebolla** (*onion skin*) muestra el cuadro anterior y el siguiente transparentes, para guiarte

## Parte 3 · Tu primera animación

![Ocho cuadros del rebote](img/c09_rebote_cuadros.png)

![El rebote animado](img/c09_rebote.gif)

### ✏️ Práctica 2 · Un cuadrado que rebota (25 min)

1. Lienzo de 20 × 24. Dibujá el piso en una capa y el cuadrado en otra
2. **Cuadro 1:** el cuadrado tocando el piso, **aplastado** (más ancho y más bajo)
3. Agregá cuadros y subí el cuadrado: 6 px, 11 px, 14 px (arriba de todo), y bajalo igual
4. En los cuadros del aire, hacelo un poco **más alto y angosto** (estirado)
5. Poné duraciones: el de arriba de todo más largo (unos 160 ms), los del medio de la caída más cortos (unos 70 ms)
6. Reproducí con `Enter`

**Comparalo con el GIF.** Si se ve mecánico, revisá las duraciones: en un rebote, arriba se "frena" y en la caída va rápido

## Parte 4 · Exportar

* **Sprite sheet** (*File > Export Sprite Sheet*, `Ctrl+E`): todos los cuadros en una imagen, más un archivo **JSON** con la posición y la duración de cada uno, y los tags. Es lo que usa un motor de juego
* **GIF** (*File > Export As*): para mostrar la animación; usá *Resize* con un número entero (600 %)
* **Línea de comandos:** Aseprite se puede usar desde la terminal para exportar sin abrir la ventana. Por ejemplo:

```bash
aseprite -b rebote.aseprite --sheet rebote_sheet.png --data rebote_sheet.json --format json-array --list-tags --split-tags
aseprite -b rebote.aseprite --scale 6 --save-as rebote_x6.gif
```
(en Windows, la primera palabra es la ruta del programa entre comillas, por ejemplo `"C:\Program Files\Aseprite\Aseprite.exe"`)

---

## Ejercicio de la clase · El rebote completo ★

Es el [Ejercicio 3 de PA03](../ejercicios/consignas/herramientas/ej3.md). En pasos:

1. Tomá tu rebote de la práctica 2 y dejalo en **8 cuadros** con duraciones distintas
2. Agregá un cuadro más con el cuadrado quieto en el piso
3. Creá los tags `rebote` (cuadros 1 a 8) y `quieto` (el último)
4. Exportá la sprite sheet con el JSON (desde el menú está bien)
5. Exportá el GIF ×6 **desde la línea de comandos** y copiá el comando que usaste

**Punto de control después del paso 4:** abrí el JSON con un editor de texto y buscá la palabra `frameTags`: tienen que aparecer tus dos tags.

## ¿Lo hice bien?

- [ ] ¿Los cuadros tienen duraciones **distintas**?
- [ ] ¿Hay aplastamiento al tocar el piso y estiramiento en el aire?
- [ ] ¿El JSON tiene los dos tags?
- [ ] ¿El GIF está ampliado ×6 sin borroso?
- [ ] ¿Entregaste el comando que usaste?

Después mirá la [resolución de referencia](../ejercicios/resultados/herramientas/ej3/README.md). **Ruta sin terminal:** si la línea de comandos te frena, hacé el paso 5 desde el menú (*File > Export As*, *Resize* 600 %) y anotá en la autocrítica que lo hiciste así. Podés volver al comando más adelante: no bloquea el resto de la carrera.

## Si te trabaste

* **"La terminal dice que no encuentra aseprite":** usá la ruta completa del programa, entre comillas
* **"El cuadrado salta en lugar de rebotar":** te faltan cuadros cerca del piso, o todos duran lo mismo

## Cierre de PA03

Completá tu fila de PA03 en el registro de progreso. Con esto ya tenés las herramientas: desde la próxima clase, todo es pixel art.

**Anterior:** [Clase 8](clase-08.md) · **Siguiente:** [Clase 10 · Líneas y curvas limpias](clase-10.md)
