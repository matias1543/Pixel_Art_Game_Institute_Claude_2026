# Clase 8 · Aseprite paso a paso

**Materia:** [PA03 Herramientas](../contenido/herramientas.md) · **Tiempo total:** 3 sesiones de 45 minutos · **Video:** [🎬 PA03](../videos/PA03_herramientas.mp4)

> **Al terminar vas a poder:** configurar Aseprite (o un programa gratuito equivalente) para trabajar cómodo, dibujar con el lápiz sin errores en las esquinas, cargar una paleta y sombrear con la tinta Shading.
>
> **Necesitás:** [Aseprite](https://www.aseprite.org/) (pago) o una alternativa gratuita: [LibreSprite](https://libresprite.github.io/) o [Pixelorama](https://orama-interactive.itch.io/pixelorama). Los menús de esta lección son los de Aseprite; en los otros se llaman parecido.

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, prácticas 1 y 2 (ejercicio 1 de PA03) |
| B | Parte 3 y práctica 3 |
| C | Parte 4 y ejercicio 2 de PA03. "¿Lo hice bien?" |

---

## Parte 1 · Conocer la pantalla

![Esquema de la interfaz](img/c08_esquema_interfaz.png)

* **Lienzo:** donde dibujás. Zoom con la rueda del mouse
* **Paleta:** los colores del archivo
* **Barra de contexto:** las opciones de la herramienta que tengas elegida (tamaño, tinta, *Pixel-perfect*)
* **Línea de tiempo:** capas y cuadros; la abrís y cerrás con `Tab`
* **Vista previa:** una ventanita con la imagen al **100 %**. Es la más importante de todas

## Parte 2 · Tu plantilla de trabajo

### ✏️ Práctica 1 · Configurar (15 min)

1. *File > New*: **64 × 64**, modo RGB, fondo transparente
2. *View > Show > Pixel Grid*: la grilla de píxeles (aparece con zoom)
3. *View > Grid Settings*: una grilla de **16 × 16**, y *View > Show > Grid* para verla
4. *View > Preview* (o `F7`): dejala abierta al costado
5. En la paleta: *Load Palette* y elegí [`paleta_curso_16.hex`](../assets/color/paleta_curso_16.hex)
6. *File > Save As*: `plantilla_64.aseprite`

**Comparalo:** tenés que ver el lienzo con dos grillas, la paleta de 16 colores y la vista previa chiquita al costado

### ✏️ Práctica 2 · Pixel-perfect (10 min)

1. Elegí el lápiz (`B`). En la barra de contexto, **desactivá** *Pixel-perfect*
2. Trazá una curva a mano alzada. Hacé zoom: en las esquinas hay **píxeles dobles** (un escalón con dos píxeles en L)
3. **Activá** *Pixel-perfect* y trazá otra curva

**Comparalo:**

![Sin y con pixel-perfect](../assets/lineas/pixel_perfect.png)

La segunda curva no tiene dobles. Dejalo activado casi siempre.

## Parte 3 · Las herramientas que más vas a usar

| Herramienta | Tecla | Para qué |
|---|---|---|
| Lápiz | `B` | Poner píxeles |
| Goma | `E` | Borrar |
| Cuentagotas | `Alt` mientras dibujás | Tomar un color del dibujo |
| Balde | `G` | Rellenar. Ojo: un hueco en el contorno y se llena todo |
| Selección rectangular | `M` | Mover partes, corregir proporciones |
| Lazo | `Q` | Seleccionar formas libres (sin suavizado) |
| Espejo de la selección | `Shift+H` | Revisar la simetría |

### ✏️ Práctica 3 · Los 4 básicos (15 min)

1. Dibujá el contorno de un hongo de 16 × 16 con el lápiz
2. Rellenalo con el balde (si se derrama, buscá el hueco en el contorno)
3. Tomá con el cuentagotas el color del contorno y agregá dos manchas
4. Seleccioná el sombrero con el lazo y movelo un píxel para arriba

**Comparalo:** si pudiste hacer los cuatro pasos sin mirar los menús, ya tenés el flujo básico

## Parte 4 · Tintas y modos de color

* La **tinta Shading** (en la barra de contexto) sombrea **moviéndote por la rampa** de la paleta: elegís un rango de colores y cada pasada oscurece o aclara un paso. Es ideal para sombrear rápido sin cambiar de color a mano
* El modo **Indexed** (*Sprite > Color Mode > Indexed*) guarda en cada píxel el **número** del color de la paleta. Si cambiás un color en la paleta, cambia en todo el dibujo: perfecto para hacer variantes de color (el slime verde, el rojo, el azul)

---

## Ejercicios de la clase

**[Ejercicio 1 de PA03](../ejercicios/consignas/herramientas/ej1.md)** (tu plantilla): ya lo hiciste en la práctica 1; falta configurar **5 atajos** en *Edit > Keyboard Shortcuts* y anotarlos en una tabla (atajo, acción, por qué).

**[Ejercicio 2 de PA03](../ejercicios/consignas/herramientas/ej2.md)** (esfera con Shading y variantes), en pasos:
1. Lienzo de 32 × 32. Dibujá un círculo con el contorno más oscuro de una rampa de 5 colores
2. Seleccioná en la paleta los 5 colores de la rampa y activá la tinta *Shading*
3. Pasá por la esfera: desde la luz (arriba a la izquierda) hacia la sombra. Revisá con lo que aprendiste en la [clase 4](clase-04.md)
4. Pasá a *Indexed* y cambiá los 5 colores de la paleta para obtener 3 versiones
5. Exportá las tres juntas en un PNG ampliado ×6 (*File > Export As*, con *Resize* 600 %)

**Punto de control después del paso 3:** compará tu esfera con las [zonas de luz](img/c04_zonas_de_luz.png). Si el claro quedó en el centro y el oscuro alrededor de todo, hiciste "pillow shading": la luz no viene de ningún lado. Rehacé la sombra solo del lado opuesto a la luz.

## ¿Lo hice bien?

- [ ] ¿La vista previa al 100 % está siempre abierta?
- [ ] ¿*Pixel-perfect* está activado?
- [ ] ¿La esfera tiene la luz de un solo lado?
- [ ] ¿Las 3 variantes salen de cambiar **solo** la paleta?
- [ ] ¿El PNG exportado está ampliado con números enteros (sin borroso)?

Después mirá las resoluciones: [ejercicio 1](../ejercicios/resultados/herramientas/ej1/README.md) y [ejercicio 2](../ejercicios/resultados/herramientas/ej2/README.md).

## Si te trabaste

* **"La tinta Shading no hace nada":** tenés que seleccionar **varios** colores seguidos de la paleta (clic en el primero, `Shift+clic` en el último)
* **"Al exportar se ve borroso":** usá un porcentaje entero (200 %, 600 %) y no lo agrandes después en otro programa

**Anterior:** [Clase 7](clase-07.md) · **Siguiente:** [Clase 9 · Capas, cuadros y exportar](clase-09.md)
