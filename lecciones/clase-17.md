# Clase 17 · Tramado, anti-aliasing y cierre del Nivel 1

**Materia:** [PA06 Luz, volumen y texturas](../contenido/luz-volumen.md) · **Tiempo total:** 4 sesiones de 45 minutos (la última es para la lámina)

> **Al terminar vas a poder:** simular colores intermedios con tramado (dithering), suavizar curvas con anti-aliasing a mano sin que se vea borroso, y entregar tu Lámina de fundamentos.
>
> **Necesitás:** tu paleta (clase 13) y tus materiales (clase 16).

| Sesión | Qué hacés |
|---|---|
| A | Parte 1 y práctica 1. Ejercicio 3 de PA06 (el cielo) |
| B | Ejercicio 3 de PA06 (la roca) |
| C | Parte 2, práctica 2 y ejercicio 4 de PA06 |
| D | La Lámina de fundamentos |

---

## Parte 1 · Tramado: dos colores que parecen tres

El **tramado** (*dithering*) alterna píxeles de dos colores para que, de lejos, se vea un color intermedio o una transición.

![Patrones de tramado](../assets/luz/dithering_patrones.png)

* **Damas (50 %):** el más común
* **Ordenado:** patrones regulares de 25 %, 12,5 %…
* **Por manchas:** más orgánico, para texturas
* **Estilizado:** formas propias (rombos, cruces) que son a la vez degradado y textura

![Degradado con bandas y con tramado](../assets/luz/dithering_gradiente.png)

**Cuándo sí:** degradados grandes (cielos, fondos), texturas ásperas (piedra, tierra), paletas con muy pocos colores.

**Cuándo no:**
* En sprites chicos que se mueven (parpadean)
* Entre dos colores de **mucho contraste** (se ve como ruido)
* Para tapar que no decidiste la forma

Una regla de oficio: en un patrón de damas hecho a mano, nunca dejes dos píxeles del mismo color tocándose por un lado (se forma un "grumo").

### ✏️ Práctica 1 · Escalera de tramado (10 min)

1. Una tira de 40 × 8 con dos colores de tu paleta **cercanos en valor**
2. De izquierda a derecha: color A puro, A con unos pocos píxeles de B, damas al 50 %, B con unos pocos de A, B puro
3. Mirala al 100 %

**Comparalo:** tiene que verse como un degradado suave de 5 pasos. Probá lo mismo con blanco y negro: vas a ver por qué no conviene tramar entre colores muy distintos

## Parte 2 · Anti-aliasing a mano

El **anti-aliasing (AA)** suaviza los escalones de una curva poniendo **un color intermedio** en el escalón, del lado de adentro.

![Sin AA, AA justo y AA de más](../assets/luz/aa_cantidad.png)

Reglas para empezar:
* **Un solo tono** intermedio. Dos, solo en escalones muy largos
* El tramo de AA mide más o menos **la mitad** del escalón que suaviza
* Las líneas de **45°** casi nunca lo necesitan
* **Mejor quedarse corto:** demasiado AA y el pixel art se ve borroso
* **No** lo pongas en el borde **exterior** de un sprite que se mueve sobre fondos distintos: el color intermedio no combina con todos. Usalo en las líneas **de adentro**

Y un efecto que vas a usar en animación: un AA más **oscuro** hace que la línea parezca más gruesa, y uno más **claro**, más fina.

![El AA cambia el grosor aparente](../assets/luz/aa_grosor.png)

### ✏️ Práctica 2 · Una letra O (10 min)

1. Una O de 24 × 24 con trazo de 2 px, sin AA
2. Duplicala. En la copia, agregá un color intermedio **solo** en los escalones largos (los de arriba, abajo y los costados)
3. Compará las dos al 100 % y al 400 %

**Comparalo:** al 100 % la O con AA tiene que verse más redonda; al 400 % los píxeles intermedios se ven, y está bien. Si al 100 % se ve borrosa, sacá la mitad del AA

---

## Ejercicios de la clase

**[Ejercicio 3 de PA06](../ejercicios/consignas/luz/ej3.md)** (dithering), en pasos:
1. **Cielo** de 128 × 64 con **4 colores**: pintá primero 4 bandas horizontales, una por color
2. Tramá **solo los bordes** entre bandas (unos 4 a 6 píxeles de alto cada transición)
3. **Roca** de 32 × 32 con textura por manchas: sombreala como en la clase 15 y agregá tramado irregular en la zona de la luz
4. La **misma roca sin tramado** al lado, y compará

**[Ejercicio 4 de PA06](../ejercicios/consignas/luz/ej4.md)** (anti-aliasing), en pasos:
1. Una letra o un logo de 48 × 48, sin AA. Duplicalo y agregale AA (como la práctica 2)
2. Un sprite de 24 × 24 con contorno. Agregá AA **solo** en las líneas internas
3. Escribí dónde decidiste **no** poner AA y por qué

**Punto de control del cielo después del paso 2:** el centro de cada banda tiene que quedar **liso**. Si tramaste todo, el cielo parece arena.

**Práctica extra (opcional):** el [Ejercicio 5 de PA06](../ejercicios/consignas/luz/ej5.md) compara cuatro tipos de tramado en un cielo.

## ¿Lo hice bien?

- [ ] ¿El cielo usa exactamente 4 colores?
- [ ] ¿El tramado está solo en las transiciones?
- [ ] ¿La roca con tramado tiene más textura en la luz que en la sombra?
- [ ] ¿El AA usa un solo tono intermedio y no se ve borroso al 100 %?
- [ ] ¿El sprite de 24 × 24 no tiene AA en el borde exterior?

Después mirá las resoluciones: [ejercicio 3](../ejercicios/resultados/luz/ej3/README.md) y [ejercicio 4](../ejercicios/resultados/luz/ej4/README.md).

## Si te trabaste

* **"Mi tramado se ve como un tablero":** está bien en el medio de la transición; en los extremos usá menos píxeles del otro color
* **"No sé dónde va el AA":** buscá el escalón más largo de la curva y poné un píxel intermedio en la punta de adentro. Empezá por ahí, uno por escalón

---

## Sesión D · Lámina de fundamentos ★

Es el proyecto que cierra el Nivel 1 (ver [Trabajo integrador](../contenido/trabajo-integrador.md)). Tiene tres partes y casi todo ya lo hiciste:

1. **Un objeto en 4 materiales** (32 × 32, con la misma luz): elegí 4 de tus 5 materiales de la clase 16 y mejoralos con lo que aprendiste hoy (tramado en la piedra, AA en el metal)
2. **Un sprite quieto de 32 × 32 con tu paleta** (el `.hex` de la clase 13): un personaje u objeto de juego, con contorno elegido a propósito (clase 11), luz desde un lado (clase 15)
3. **Chequeo en grises** de las dos partes y una **autocrítica** con la [plantilla](../plantillas/autocritica.md)

Armá todo en una sola imagen, ampliada con escala entera.

**Antes de entregar, repasá:**
- [ ] ¿Las 4 versiones del objeto tienen la misma luz?
- [ ] ¿El sprite usa **solo** colores de tu paleta?
- [ ] ¿En grises se entiende todo?
- [ ] ¿Revisaste dobles, huérfanos y bandas (clase 11)?

## Cierre del Nivel 1

Completá tu fila de PA06 en el registro de progreso. Terminaste los fundamentos: dibujo, herramientas, líneas, color y luz. En el Nivel 2 empezás con personajes y animación.

**Anterior:** [Clase 16](clase-16.md) · **Volver al [índice del libro](README.md)**
