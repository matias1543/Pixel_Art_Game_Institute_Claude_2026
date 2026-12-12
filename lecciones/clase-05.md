# Clase 5 · Valor, perspectiva y composición

**Materia:** [PA01 Fundamentos de dibujo](../contenido/fundamentos-dibujo.md) · **Tiempo total:** 3 sesiones de 45 minutos

> **Al terminar vas a poder:** ver una imagen en valores (claro y oscuro) en lugar de colores, dibujar una caja en perspectiva de un punto y ubicar el centro de atención de una escena.
>
> **Necesitás:** papel y lápiz, y un programa que pase imágenes a blanco y negro (cualquier editor; Aseprite, GIMP o hasta la cámara del celular en modo monocromo).

| Sesión | Qué hacés |
|---|---|
| A | Parte 1 y práctica 1 |
| B | Partes 2 y 3, prácticas 2 y 3 |
| C | Ejercicio de la clase y "¿Lo hice bien?" |

---

## Parte 1 · El valor manda

El **valor** es qué tan claro u oscuro es un color, sin importar si es rojo o azul. Y es lo que más decide si una imagen se entiende. El ojo separa las cosas sobre todo por valor: un personaje se recorta del fondo porque es más claro o más oscuro que lo que tiene detrás, no tanto por su color.

![Escala de 5 valores](img/c05_escala_5_valores.png)

Para entrenar, se usa una escala de **5 valores**: negro, oscuro, medio, claro y blanco. Cualquier imagen se puede simplificar a esos cinco y se sigue entendiendo, si está bien construida.

El truco de siempre: **pasá tu trabajo a escala de grises**. Si en gris no se entiende, en color tampoco.

### ✏️ Práctica 1 · Cinco valores (15 min)

1. Pintá la escala de 5 valores en un papel, con cuadraditos parejos
2. Elegí un objeto o una foto y dibujalo usando **solo** esos 5 valores, sin mezclar ni degradar
3. Entrecerrá los ojos: ¿se entiende igual?

**Comparalo:** si usaste mucho el valor medio y casi nada de negro y blanco, te va a quedar plano. Una imagen clara suele tener una zona muy oscura y una muy clara

## Parte 2 · La perspectiva en dos minutos

Las cosas se ven más chicas cuanto más lejos están. Para dibujarlo hay dos herramientas:

* La **línea de horizonte**, a la altura de tus ojos
* El **punto de fuga**: el punto del horizonte donde parecen juntarse todas las líneas que se alejan de vos (como las vías de un tren)

![Caja en perspectiva de un punto](img/c05_perspectiva_1_punto.png)

En la perspectiva de **un punto**, la cara de adelante de la caja se dibuja como un rectángulo normal, y las aristas que van hacia el fondo apuntan todas al punto de fuga.

**En juegos 2D** casi nunca se usa perspectiva real: se usan vistas "trucadas" (lateral, desde arriba, isométrica) que vas a ver en PA11. Pero entender la perspectiva te ayuda a dibujar fondos y a que nada se vea torcido.

### ✏️ Práctica 2 · Un pasillo (15 min)

1. Trazá un horizonte y un punto de fuga en el medio
2. Dibujá un pasillo: el piso, el techo y dos paredes, con todas las líneas que se alejan apuntando al punto
3. Agregá tres cajas o puertas a distintas distancias: las lejanas, más chicas

**Comparalo:** si alguna línea "de profundidad" no va al punto, el pasillo se ve torcido justo ahí

## Parte 3 · ¿Dónde se mira primero?

**Componer** es decidir qué va a mirar primero quien vea tu imagen. El ojo va hacia el **punto focal**: la zona con más contraste de valor, más detalle o más saturación.

![El mismo foco en tres lugares](img/c05_tercios.png)

Una guía clásica es la **regla de tercios**: dividís la imagen en tres partes iguales de ancho y de alto, y ponés lo importante cerca de un cruce. No es una ley: un foco centrado también funciona, pero se siente más quieto.

**En un juego** hay una regla más: el fondo no puede competir con el personaje ni con lo que se puede tocar. El punto focal tiene que ser lo jugable.

### ✏️ Práctica 3 · Tres miniaturas (15 min)

1. Dibujá tres rectángulos chiquitos (5 × 3 cm)
2. En cada uno, la misma idea (por ejemplo, un faro en una costa) con el foco en un lugar distinto
3. Usá solo 3 valores, como manchas

**Comparalo:** ¿en cuál el ojo va directo al faro? Casi siempre es la que tiene el mayor contraste justo ahí

---

## Ejercicio de la clase · Un juego en cuatro valores

Es el [Ejercicio 4 de PA01](../ejercicios/consignas/fundamentos/ej4.md). En pasos:

1. **Elegí una captura** de un juego en pixel art que te guste
2. **Pasala a escala de grises** (en Aseprite: *Sprite > Color Mode > Grayscale*; o con el filtro de cualquier editor)
3. **Reducila a 4 valores:** negro, gris oscuro, gris claro, blanco. Podés hacerlo pintando encima en otra capa, o con *Posterize* si tu programa lo tiene
4. **Analizá en tres o cuatro renglones:** ¿de qué valor es el personaje? ¿Y el fondo justo detrás de él? ¿Dónde está el contraste más fuerte?

**Punto de control después del paso 3:** si en la versión de 4 valores ya no encontrás al personaje, elegiste una zona muy pareja; probá otra captura o mirá con más atención: el juego seguro lo separa con un borde oscuro o claro.

## ¿Lo hice bien?

- [ ] ¿Tu versión tiene exactamente 4 valores?
- [ ] ¿Explicaste de qué valor es el personaje y de qué valor es el fondo?
- [ ] ¿Encontraste el lugar de mayor contraste y coincide (o no) con lo jugable?

Después mirá la [resolución de referencia](../ejercicios/resultados/fundamentos/ej4/README.md).

## Si te trabaste

* **"No distingo los valores":** entrecerrá los ojos hasta que la imagen se vea borrosa; lo que queda son manchas de valor
* **"El color me confunde":** trabajá siempre en gris; el color viene después (PA05)

## Cierre de PA01

Con esta clase terminás los fundamentos de dibujo. Antes de seguir, completá tu fila de PA01 en el registro de progreso (`entregas/<tu-nombre>/registro-progreso.md`) y escribí qué te costó más.

**Anterior:** [Clase 4](clase-04.md) · **Siguiente:** [Clase 6 · Qué es el pixel art](clase-06.md)
