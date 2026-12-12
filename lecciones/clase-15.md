# Clase 15 · Sombrear con una luz (y no como una almohada)

**Materia:** [PA06 Luz, volumen y texturas](../contenido/luz-volumen.md) · **Tiempo total:** 3 sesiones de 45 minutos · **Video:** [🎬 PA06](../videos/PA06_luz_volumen_y_texturas.mp4)

> **Al terminar vas a poder:** sombrear una esfera, un cubo y un cilindro con una luz que viene de un lado, reconocer el error más común (el *pillow shading*) y evitar las bandas que copian el contorno.
>
> **Necesitás:** una rampa de 5 colores (de la clase 12) y repasar las [zonas de luz de la clase 4](clase-04.md).

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, práctica 1 (la esfera en 4 pasos) |
| B | Parte 3 y práctica 2. Ejercicio, la esfera y el cubo |
| C | Ejercicio, el cilindro y las comparaciones. "¿Lo hice bien?" |

---

## Parte 1 · Primero, de dónde viene la luz

Antes de poner una sola sombra, decidí **de dónde viene la luz**. En los juegos lo más común es **arriba a la izquierda**. Una vez decidida, no cambia en todo el dibujo (ni en todo el juego).

El proceso es siempre el mismo:

![La esfera en cuatro pasos](img/c15_esfera_pasos.png)

1. **Silueta y color base:** toda la forma con el color del medio de la rampa
2. **Sombra propia:** la mitad que **no mira** a la luz, con un color más oscuro. Pensá la forma en 3D: ¿qué parte da la espalda a la luz?
3. **Medio tono hacia la luz:** un color más claro en la zona que mira a la luz
4. **Brillo y luz rebotada:** un brillo chico donde la luz pega de frente y, si querés, un rebote **suave** dentro de la sombra (siempre más oscuro que cualquier zona iluminada)

Un consejo de los libros de pixel art: pensá incluso lo redondo **en planos**, como si tuviera caras. Con pocos colores es mucho más fácil de controlar.

### ✏️ Práctica 1 · La esfera en 4 pasos (20 min)

1. Lienzo de 24 × 24. Hacé un círculo con contorno oscuro y rellenalo con el color del medio
2. Guardá una copia del cuadro (`Alt+N` duplica el cuadro en Aseprite) y hacé el paso 2
3. Otra copia, el paso 3. Otra copia, el paso 4
4. Mirá los cuatro cuadros seguidos

**Comparalo con la figura.** En tu paso 2, la sombra tiene que estar **toda de un lado** (abajo a la derecha si la luz viene de arriba a la izquierda). Si quedó un anillo oscuro alrededor de todo el círculo, mirá la parte 2

## Parte 2 · El error de la almohada

El error más común al empezar es sombrear **desde el borde hacia el centro**: oscuro alrededor de toda la forma y claro en el medio, como si la luz viniera "de todos lados". Se llama **pillow shading** (sombreado de almohada), porque la forma queda inflada y plana.

![Pillow shading y luz direccional](../assets/luz/pillow_shading.png)

¿Cómo darte cuenta? Tapá el dibujo y preguntate: "¿de dónde viene la luz?". Si no lo podés contestar mirando, es almohada.

## Parte 3 · Bandas que copian el contorno

Otro error frecuente: una fila de sombra que repite **exactamente** los escalones del contorno, pegada a él. Se ve como una línea doble y tosca.

![Banda pegada al contorno y banda cortada](../assets/luz/bandas_contorno.png)

Soluciones: **sacar** uno o dos píxeles de la fila, **agregar** uno que rompa el paralelo, o variar el ancho de la sombra.

### ✏️ Práctica 2 · Romper la banda (10 min)

1. Tomá tu esfera y mirá la sombra: ¿hay algún tramo donde la sombra tenga **el mismo ancho** que el contorno y lo siga paso a paso?
2. Rompelo: hacé la sombra más ancha abajo y más angosta arriba, como si girara con la forma

---

## Ejercicio de la clase · Almohada contra luz

Es el [Ejercicio 1 de PA06](../ejercicios/consignas/luz/ej1.md): una esfera, un cubo y un cilindro de 32 × 32, cada uno **dos veces**. En pasos:

1. **Esfera:** con luz (ya la tenés de la práctica, pasala a 32 × 32) y con almohada **a propósito**
2. **Cubo:** es el más fácil con luz: tres caras, tres colores. La de arriba, la más clara; la del lado de la luz, media; la otra, oscura. Después hacelo con almohada
3. **Cilindro:** la tapa de arriba clara; el cuerpo, como una franja vertical de la esfera: claro del lado de la luz y oscuro del otro, con el cambio **vertical**. Después con almohada
4. Usá la **misma rampa** de 5 colores en las seis figuras
5. Escribí en tres renglones qué cambia entre las dos versiones

**Punto de control después del paso 2:** poné el cubo con luz junto a la esfera con luz. ¿La luz viene del mismo lado en los dos? Si no, corregí antes del cilindro.

## ¿Lo hice bien?

- [ ] En las versiones con luz, ¿se puede decir de dónde viene la luz con solo mirar?
- [ ] ¿La sombra de cada figura está del lado opuesto a la luz?
- [ ] ¿Las seis figuras usan la misma rampa?
- [ ] ¿Ninguna sombra copia el contorno paso a paso?
- [ ] ¿La luz rebotada (si la pusiste) es más oscura que las zonas iluminadas?

Después mirá la [resolución de referencia](../ejercicios/resultados/luz/ej1/README.md).

## Si te trabaste

* **"No sé dónde termina la sombra":** imaginá que la esfera es la Luna a la mitad de su fase. La línea entre luz y sombra es una curva, no una recta
* **"El cilindro se ve plano":** te faltó la tapa. Con una elipse clara arriba ya se entiende que es un cilindro

**Anterior:** [Clase 14](clase-14.md) · **Siguiente:** [Clase 16 · Materiales y texturas](clase-16.md)
