# Clase 16 · Materiales y texturas

**Materia:** [PA06 Luz, volumen y texturas](../contenido/luz-volumen.md) · **Tiempo total:** 3 sesiones de 45 minutos

> **Al terminar vas a poder:** hacer que el mismo objeto parezca de madera, piedra, metal, oro o cristal cambiando la rampa, el contraste y los brillos, y sugerir una textura sin llenar el dibujo de ruido.
>
> **Necesitás:** tu esfera de la clase 15.

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, práctica 1 |
| B | Parte 3 y práctica 2. Ejercicio: madera, piedra y metal |
| C | Ejercicio: oro y cristal, y la documentación. "¿Lo hice bien?" |

---

## Parte 1 · Qué hace que algo parezca de un material

Con la misma forma y la misma luz, el material lo deciden tres cosas:

* **El contraste** entre la sombra y la luz
* **El brillo:** si hay, qué tan duro y chico es
* **Los colores** de la rampa

![La misma esfera en mate, metal y cristal](img/c16_materiales.png)

* **Mate** (madera, tela, piedra): pasos suaves de color, poco contraste, sin brillo
* **Metal:** contraste muy alto (sombras casi negras, brillo casi blanco), brillo duro y chico, y **reflejos** del entorno (la franja clara que cruza la esfera es el horizonte reflejado)
* **Cristal:** se ve **a través**. La luz entra y sale del lado **opuesto**, así que la parte más clara del cuerpo queda abajo, lejos de la luz. Brillo duro arriba

## Parte 2 · Tabla de materiales

| Material | Claves |
|---|---|
| Madera | Rampa marrón poco saturada, vetas que siguen la forma, casi sin brillo |
| Piedra | Formas angulares, grietas, manchas irregulares, poco saturada |
| Metal | Contraste altísimo, brillo duro, reflejos |
| Oro | Un metal con rampa de marrón oscuro a amarillo y casi blanco |
| Cristal | Transparente, borde claro, brillo duro, luz del lado opuesto |
| Piel | Rampa cálida, sombras hacia el rojo, poco contraste |
| Tela | Pliegues que siguen la gravedad, brillos suaves |

### ✏️ Práctica 1 · Mate contra metal (15 min)

1. Duplicá tu esfera de la clase 15 dos veces
2. A la primera, bajale el contraste: los colores de la rampa más parecidos entre sí, sin brillo. **Mate**
3. A la segunda, subile el contraste: el oscuro casi negro, el brillo casi blanco y **chico**. Agregá una franja clara horizontal un poco debajo del centro. **Metal**

**Comparalo con la figura:** si el metal parece plástico, el brillo es muy grande o muy suave

## Parte 3 · Textura sin ruido

La textura **se sugiere**, no se dibuja grano por grano. Tres reglas:

1. La textura también recibe luz: las vetas de la madera son más claras en la luz y más oscuras en la sombra
2. **Más textura en la luz, menos en la sombra:** en la sombra el detalle se pierde
3. Los píxeles sueltos al azar **no** son textura, son ruido. Usá manchas (clusters, clase 11) con forma: vetas largas, grietas, piedritas

### ✏️ Práctica 2 · Una tabla de madera (15 min)

1. Un rectángulo de 32 × 12, con color base, una sombra abajo y una luz arriba
2. Agregá **3 o 4 vetas** largas, siguiendo el largo de la tabla, de distinto largo
3. Un nudo: un óvalo chico con dos vetas que lo rodean

**Comparalo:** de lejos tiene que leerse "madera". Si se lee "piedra", las vetas son muy cortas o están en todas direcciones

---

## Ejercicio de la clase · Cinco materiales ★

Es el [Ejercicio 2 de PA06](../ejercicios/consignas/luz/ej2.md): el **mismo objeto** de 32 × 32 (una espada o un barril) en madera, piedra, metal, oro y cristal. En pasos:

1. **Dibujá el objeto una sola vez** con contorno y sombreado en grises. Decidí la luz y no la cambies
2. **Duplicalo cinco veces**
3. **Una rampa por material** (usá la tabla de la parte 2). Recoloreá cada copia: en modo Indexed es solo cambiar la paleta, pero también podés pintar encima
4. **Ajustá el contraste y el brillo** de cada uno: el metal y el oro, más duros; la madera y la piedra, más suaves
5. **Textura:** vetas en la madera, grietas en la piedra, reflejos en el metal
6. **Documentá:** para cada material, la rampa (los colores) y los recursos que usaste

**Punto de control después del paso 4:** poné el metal al lado de la piedra y miralos al 100 %. Si se confunden, el metal necesita más contraste y un brillo más chico.

## ¿Lo hice bien?

- [ ] ¿Las cinco versiones son el **mismo** objeto con la **misma** luz?
- [ ] ¿Se distingue cada material al 100 %, sin leer los nombres?
- [ ] ¿El metal tiene más contraste que la madera?
- [ ] ¿El cristal deja ver el fondo o tiene la luz del lado opuesto?
- [ ] ¿La textura es más visible en la luz que en la sombra?

Después mirá la [resolución de referencia](../ejercicios/resultados/luz/ej2/README.md).

## Si te trabaste

* **"El oro parece amarillo plástico":** el oro es un metal: necesita una sombra muy oscura (marrón casi negro) y un brillo casi blanco
* **"El cristal me sale gris":** pintá primero el fondo detrás del objeto y dejalo ver a través, con un borde claro alrededor

## Para tu lámina

Este ejercicio es la mitad de la **Lámina de fundamentos** del Nivel 1 (un objeto en 4 materiales). Guardalo bien: en la clase 17 lo vas a usar.

**Anterior:** [Clase 15](clase-15.md) · **Siguiente:** [Clase 17 · Tramado, anti-aliasing y cierre del Nivel 1](clase-17.md)
