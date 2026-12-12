# Clase 14 · El color en contexto y la accesibilidad

**Materia:** [PA05 Color y paletas](../contenido/color.md) · **Tiempo total:** 3 sesiones de 45 minutos

> **Al terminar vas a poder:** usar el color para que el jugador entienda la escena (qué está cerca, qué es peligroso, qué es importante), cambiar el clima de una escena solo con la paleta y revisar que tu juego se entienda con daltonismo.
>
> **Necesitás:** tu paleta de la clase 13 y un simulador de daltonismo ([Coblis](https://www.color-blindness.com/coblis-color-blindness-simulator/) funciona en el navegador).

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, prácticas 1 y 2 |
| B | Ejercicio 3 de PA05 (tres climas) |
| C | Parte 3 y ejercicio 4 de PA05 (accesibilidad). "¿Lo hice bien?" |

---

## Parte 1 · Un color cambia según sus vecinos

El mismo gris se ve **cálido** al lado de un azul y **frío** al lado de un naranja. A esto se le llama **contraste simultáneo**: los colores no existen solos.

Dos consecuencias útiles:
* **Temperatura:** los cálidos parecen acercarse y los fríos alejarse. Un primer plano cálido y un fondo frío dan profundidad
* **Perspectiva atmosférica:** lo lejano pierde contraste y saturación y toma el color del cielo (fijate en las montañas a lo lejos)

### ✏️ Práctica 1 · Tres planos (15 min)

1. Lienzo de 64 × 36. Pintá un cielo
2. Montañas lejanas: **muy parecidas al cielo**, poco contraste
3. Colinas medias: un poco más oscuras y saturadas
4. Primer plano: el más oscuro o el más contrastado, con un toque cálido

**Comparalo:** entrecerrá los ojos. Si ves tres planos claros, uno detrás del otro, funciona

## Parte 2 · El color le habla al jugador

En un juego, el color tiene un trabajo: que el jugador entienda **al instante**:
* qué es el personaje y qué es el fondo
* qué se puede tocar y qué es decorado
* qué es peligroso y qué no

Una técnica muy usada: **reservar colores**. Por ejemplo, el rojo saturado solo para peligros o el amarillo solo para lo que se junta. Y que cada personaje tenga un **color principal** y uno **secundario** que lo identifiquen.

### ✏️ Práctica 2 · ¿Qué color está reservado? (10 min)

En un juego que conozcas, buscá un color que se use **solo** para una cosa (monedas, peligro, puertas). Anotá cuál es y qué pasaría si apareciera en el decorado.

## Parte 3 · Daltonismo: no depender solo del color

Una parte de los jugadores (muchos más hombres que mujeres) confunde algunos colores. Lo más frecuente es confundir **rojos con verdes**. Si tu lava roja y tu pasto verde tienen **el mismo valor**, para esos jugadores son el mismo marrón.

![Lava y pasto vistos con deuteranopia](../ejercicios/resultados/color/ej4/daltonismo_lava_pasto.png)

Dos reglas:
1. **Separar en valor** lo que tiene que distinguirse: uno claro y otro oscuro se distinguen con cualquier tipo de visión
2. **No depender solo del color:** sumá forma, ícono o animación (la lava burbujea; el veneno tiene una calavera)

---

## Ejercicios de la clase

**[Ejercicio 3 de PA05](../ejercicios/consignas/color/ej3.md)** (una escena, tres climas), en pasos:
1. Pintá un paisaje simple de 128 × 72 (puede ser el de la práctica 1, más grande) en modo **Indexed**
2. Guardá una copia por clima: día, atardecer y noche
3. En cada copia, cambiá **solo los colores de la paleta**: no toques ningún píxel
   * **Atardecer:** todo hacia naranjas y violetas, sombras largas y cálidas
   * **Noche:** todo hacia azules, menos saturación, poco contraste salvo en las luces
4. Pasá las tres a grises y compará

**Punto de control después del paso 3:** si de noche no se distingue el primer plano del fondo, aumentá la diferencia de valor entre esos dos colores de la paleta.

**[Ejercicio 4 de PA05](../ejercicios/consignas/color/ej4.md)** (accesibilidad), en pasos:
1. Tomá tu paleta de la clase 13 y pintá cuadrados de todos los colores en una fila
2. Pasala por el simulador en tres modos: protanopia, deuteranopia y tritanopia
3. Anotá los **pares** de colores que se confunden
4. Proponé un ajuste para cada par (casi siempre: separarlos en valor)
5. Escribí una regla para tu juego del tipo "nada importante se distingue solo por el color"

## ¿Lo hice bien?

- [ ] ¿Las tres versiones de la escena son **exactamente** el mismo dibujo?
- [ ] En las tres se distinguen los planos, también en grises
- [ ] ¿Revisaste los tres tipos de daltonismo?
- [ ] ¿Cada ajuste dice qué cambiaste (valor, tono, forma) y por qué?

Después mirá las resoluciones: [ejercicio 3](../ejercicios/resultados/color/ej3/README.md) y [ejercicio 4](../ejercicios/resultados/color/ej4/README.md).

## Si te trabaste

* **"Al cambiar la paleta, todo se rompe":** probablemente usaste el mismo color para cosas que de noche deberían verse distintas. Separalas en dos colores de la paleta antes de hacer las copias
* **"El simulador pide subir una imagen":** exportá la fila de colores como PNG (ampliada ×8) y subila

## Cierre de PA05

Completá tu fila de PA05 en el registro de progreso. Quedan tres clases para cerrar el Nivel 1.

**Anterior:** [Clase 13](clase-13.md) · **Siguiente:** [Clase 15 · Sombrear con una luz](clase-15.md)
