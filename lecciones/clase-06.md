# Clase 6 · Qué es el pixel art (y qué no)

**Materia:** [PA02 Introducción al pixel art](../contenido/introduccion.md) · **Tiempo total:** 2 o 3 sesiones de 45 minutos · **Video:** [🎬 PA02](../videos/PA02_introduccion_al_pixel_art.mp4)

> **Al terminar vas a poder:** explicar qué hace que algo sea pixel art, reconocer sus estilos y "medir" un juego: su resolución, el tamaño de sus personajes y cuántos colores usa.
>
> **Necesitás:** papel cuadriculado y 3 o 4 lápices de colores (sí, en papel), y capturas de pantalla de juegos que te gusten.

| Sesión | Qué hacés |
|---|---|
| A | Mirás el video. Partes 1 y 2, prácticas 1 y 2 |
| B | Parte 3 y práctica 3. Ejercicio, pasos 1 y 2 |
| C | Ejercicio, pasos 3 y 4. "¿Lo hice bien?" |

---

## Parte 1 · Cada píxel, a propósito

Una foto achicada tiene pocos píxeles, pero **nadie los eligió**: los calculó un programa. El pixel art, en cambio, se construye **píxel por píxel**, decidiendo cada uno. Esa es la diferencia, y no se ve tanto de lejos como de cerca.

Cuatro rasgos lo acompañan casi siempre:

1. **Resolución baja y fija:** todo el juego se dibuja en una grilla chica (por ejemplo, 320 × 180)
2. **Paleta limitada:** pocos colores, elegidos
3. **Bordes nítidos:** sin desenfoque
4. **Escala entera:** para verlo grande, cada píxel se convierte en un cuadrado de 2 × 2, 3 × 3, 4 × 4…

Michael Azzi (*Pixel Logic*) lo compara con la **escultura**: empezás con una masa y después cincelás, quitando y agregando píxeles hasta que la forma queda limpia.

### ✏️ Práctica 1 · Tu primer sprite en papel (15 min)

Antes de abrir un programa, hagámoslo como los artistas de los años 80, que dibujaban en **papel cuadriculado**:

1. Marcá un cuadrado de 9 × 8 cuadritos
2. Dibujá un corazón pintando cuadritos enteros (nunca medio cuadrito), con **3 colores**: contorno oscuro, relleno, y un brillo claro
3. Mirá el resultado de lejos

**Comparalo con este corazón** (es el mismo del video):

```
. . O O . O O . .
. O R R O R R O .
O R W R R R R R O
O R R R R R R R O
. O R R R R R O .
. . O R R R O . .
. . . O R O . . .
. . . . O . . . .
```
`O` = contorno, `R` = relleno, `W` = brillo, `.` = vacío. Si tus escalones del contorno son parejos (de a uno), vas bien

### ✏️ Práctica 2 · ¿Pixel art o no? (10 min)

Para cada caso, decidí si es pixel art y por qué:
1. Una foto de tu perro achicada a 32 × 32
2. El mismo perro dibujado píxel a píxel en 32 × 32 con 6 colores
3. Un dibujo con pincel duro y mucho zoom, pero a mano alzada, de 800 × 600
4. Un ícono de 16 × 16 que alguien ajustó a mano después de achicarlo

<details>
<summary>Respuestas (abrir después de responder)</summary>

1. **No:** nadie eligió sus píxeles ni sus colores
2. **Sí:** cada píxel está decidido y la paleta es limitada
3. **Probablemente no:** es "arte con alias" (bordes duros), pero sin control píxel a píxel
4. **Sí:** el achique fue un punto de partida; lo que lo convierte en pixel art es la limpieza a mano
</details>

## Parte 2 · Un poco de historia, para entender las reglas

Muchas "reglas" del pixel art nacieron como **límites de las máquinas**:

* En las consolas de 8 bits, cada sprite tenía **3 colores más el transparente** y se armaba con piezas de **8 × 8**
* Las portátiles de 1989 mostraban **160 × 144** píxeles con solo **4 tonos**
* En las de 16 bits llegaron más colores y sprites más grandes
* Desde 2008, los juegos independientes lo convirtieron en una **elección estética**

Hoy no hay límites técnicos, pero los límites siguen siendo útiles: obligan a decidir.

## Parte 3 · Estilos

| Estilo | Cómo se reconoce |
|---|---|
| 1-bit | Dos colores (o dos más un acento) |
| "8-bit" | Sprites de 8 a 16 px, pocas tintas |
| "16-bit" | Sprites de 32 a 64 px, más sombreado |
| Hi-bit | Muchos colores, luces, partículas |
| Isométrico | Vista en diagonal con líneas 2:1 |
| Mixto | Sprites de pixel art sobre escenarios en 3D |

### ✏️ Práctica 3 · Medir un juego (15 min)

1. Sacá una captura de un juego en pixel art en pantalla completa
2. Abrila en cualquier visor con zoom y buscá un píxel del juego: ¿cuántos píxeles de tu pantalla mide de ancho? Ese número es la **escala**
3. Dividí el ancho de tu pantalla por la escala: esa es la **resolución base** aproximada del juego
4. Contá cuántos píxeles del juego mide de alto el personaje

**Ejemplo:** si en una pantalla de 1920 de ancho cada píxel del juego mide 6, la resolución base es 1920 / 6 = **320**

---

## Ejercicio de la clase · Cuatro juegos, cuatro estilos

Es el [Ejercicio 1 de PA02](../ejercicios/consignas/introduccion/ej1.md). En pasos:

1. **Elegí 4 juegos** de estilos distintos (al menos uno independiente o poco conocido)
2. **Medí cada uno** como en la práctica 3: resolución base y alto del personaje
3. **Contá colores** de un personaje (aproximado) y mirá **qué tipo de contorno** usa
4. **Escribí qué hace reconocible el estilo** en dos renglones por juego

## ¿Lo hice bien?

- [ ] ¿Los 4 juegos son de estilos distintos?
- [ ] ¿Explicás **cómo** mediste, no solo el número?
- [ ] ¿Contaste los colores de un personaje concreto?
- [ ] ¿El análisis habla de decisiones (contorno, colores, tamaño), no solo de gustos?

Después mirá la [resolución de referencia](../ejercicios/resultados/introduccion/ej1/README.md).

## Si te trabaste

* **"No encuentro el píxel":** buscá una zona con un borde diagonal y hacé mucho zoom; los escalones son los píxeles
* **"El juego no tiene escala entera":** puede pasar; anotalo, es una observación valiosa

**Anterior:** [Clase 5](clase-05.md) · **Siguiente:** [Clase 7 · Resolución y escala](clase-07.md)
