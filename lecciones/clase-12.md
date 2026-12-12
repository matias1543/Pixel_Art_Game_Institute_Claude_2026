# Clase 12 · Rampas de color y hue shifting

**Materia:** [PA05 Color y paletas](../contenido/color.md) · **Tiempo total:** 3 sesiones de 45 minutos · **Video:** [🎬 PA05](../videos/PA05_color_y_paletas.mp4)

> **Al terminar vas a poder:** elegir colores pensando en tono, saturación y valor, armar una rampa de 5 colores que no se vea "plana" y comprobar en grises que funciona.
>
> **Necesitás:** tu editor (el selector de color tiene que mostrar HSV o HSB; en Aseprite, la pestaña **HSV** del selector).

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, prácticas 1 y 2 |
| B | Parte 3, práctica 3. Ejercicio: rampas de piel y pasto |
| C | Ejercicio: piedra, metal y fuego. "¿Lo hice bien?" |

---

## Parte 1 · Tres perillas: tono, saturación y valor

Elegir colores con números de rojo, verde y azul (RGB) es poco intuitivo. Para pintar, conviene pensar en tres "perillas" (el modelo **HSV**):

* **Tono** (*hue*): qué color es, en una vuelta de 0° a 360° (rojo 0°, amarillo 60°, verde 120°, azul 240°…)
* **Saturación:** qué tan intenso es, de gris a puro
* **Valor:** qué tan claro es

De las tres, la más importante es el **valor**. Si los valores funcionan, el dibujo se entiende aunque lo veas en blanco y negro (lo practicaste en la [clase 5](clase-05.md)).

Ojo: el valor que dice el programa **no** es lo que percibís. Un amarillo y un azul con el mismo número de valor no se ven igual de claros. Por eso siempre hacemos el **chequeo en grises**.

### ✏️ Práctica 1 · Mover una perilla por vez (10 min)

1. Elegí un rojo cualquiera y pintá un cuadrado
2. Al lado, tres cuadrados más: uno cambiando **solo** el tono, otro **solo** la saturación y otro **solo** el valor
3. Pasá la imagen a grises (en Aseprite: duplicá el archivo, *Sprite > Color Mode > Grayscale*)

**Comparalo:** el cuadrado al que le cambiaste el valor es el único que se tiene que ver claramente distinto en grises. Si el de tono también cambió mucho, es por lo de la percepción: buen descubrimiento

## Parte 2 · La rampa

Una **rampa** es una fila de colores de oscuro a claro para sombrear un material. Suele tener **3 a 6** colores; cuantos más, más difícil de usar bien.

![Cómo se arma una rampa en tres pasos](img/c12_rampa_pasos.png)

Se arma en tres pasos:
1. **Valores:** decidí 5 escalones de valor bien separados (como la escala de la clase 5)
2. **Un tono:** ponele color a esos valores. Si solo cambiás el valor, la rampa queda **plana**, sin vida
3. **Hue shift:** girá el tono a lo largo de la rampa. Las **sombras** van hacia lo frío (azul, violeta) y las **luces** hacia lo cálido (amarillo, naranja). La saturación suele ser más alta en el medio y más baja en los extremos

¿Por qué funciona? Porque imita lo que pasa afuera: el sol es cálido y las sombras reciben la luz azul del cielo. Por eso no es una ley: bajo una luz fría (luna, neón) se invierte.

### ✏️ Práctica 2 · Tu primera rampa (15 min)

1. Hacé 5 cuadrados grises de oscuro a claro, con saltos parejos
2. Pintalos con un mismo verde respetando sus valores (rampa plana)
3. Copiá la fila y girá el tono: el oscuro hacia el azul (unos 20 a 30 grados), el claro hacia el amarillo
4. Pintá una esfera simple con cada rampa

**Comparalo con la figura de arriba:** la esfera con hue shift tiene que parecer "iluminada por el sol"; la plana, como de plástico

## Parte 3 · La saturación también decide

El hue shift da el clima; la **saturación** decide qué parte llama la atención.

![Cuatro formas de mover la saturación](../assets/color/saturacion_rampas.png)

Lo más común es saturación **alta en el medio** y baja en los extremos. Pero también se usan luces vivas con sombras apagadas (sol fuerte) o al revés (terciopelo).

### ✏️ Práctica 3 · Negro con intención (10 min)

1. Tomá tu rampa verde y reemplazá el color más oscuro por **negro puro**
2. Pintá la esfera otra vez y comparala con la anterior

**Comparalo:** con negro puro la sombra parece un agujero. Un azul o violeta muy oscuro funciona como "negro" y combina con el resto. Mirá la [figura de negros y grises](../assets/color/negros_y_grises.png)

---

## Ejercicio de la clase · Cinco rampas ★

Es el [Ejercicio 1 de PA05](../ejercicios/consignas/color/ej1.md): rampas de 5 colores para **piel, pasto, piedra, metal y fuego**. En pasos, una rampa por vez:

1. **Valores primero:** empezá cada rampa con 5 grises parejos (o copiá los de la práctica 2)
2. **Elegí el tono base** del material en el color del medio
3. **Girá el tono** hacia las sombras y las luces. Anotá en grados cuánto giraste y para qué lado
4. **Versión plana** al lado: la misma rampa sin girar el tono
5. **Chequeo en grises:** pasá todo a grises y mirá que los 5 escalones suban parejo

Pistas por material:
* **Piel:** sombras hacia rojo y violeta, poco contraste
* **Pasto:** sombras hacia azul verdoso, luces hacia amarillo
* **Piedra:** poca saturación; el hue shift es chico pero se nota
* **Metal:** mucho contraste entre el oscuro y el claro
* **Fuego:** casi no tiene sombra: va de rojo oscuro a amarillo casi blanco

**Punto de control después de las dos primeras rampas:** hacé el chequeo en grises ya. Si dos escalones se ven iguales, separalos ahora; después vas a repetir el error en las otras tres.

## ¿Lo hice bien?

- [ ] ¿Cada rampa tiene 5 colores y su versión plana al lado?
- [ ] ¿Escribiste para qué lado giraste el tono y por qué?
- [ ] En grises, ¿los 5 escalones suben parejo, sin dos iguales?
- [ ] ¿El color más oscuro **no** es negro puro?

Después mirá la [resolución de referencia](../ejercicios/resultados/color/ej1/README.md).

## Si te trabaste

* **"No encuentro HSV en el selector":** en Aseprite, hacé clic en el color de frente y buscá las pestañas arriba del selector (RGB, HSV, HSL, Gray)
* **"Mis rampas se ven sucias":** probablemente bajaste mucho la saturación en el medio. Subila en el color central y comparala

**Anterior:** [Clase 11](clase-11.md) · **Siguiente:** [Clase 13 · Tu paleta de 16 colores](clase-13.md)
