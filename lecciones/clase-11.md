# Clase 11 · Contornos, clusters y limpieza

**Materia:** [PA04 Líneas y formas](../contenido/lineas-formas.md) · **Tiempo total:** 3 sesiones de 45 minutos

> **Al terminar vas a poder:** elegir el tipo de contorno según el fondo, pensar el dibujo en manchas de color (clusters) y revisar un sprite buscando errores como lo haría un corrector.
>
> **Necesitás:** tu editor y la vista previa al 100 %.

| Sesión | Qué hacés |
|---|---|
| A | Partes 1 y 2, prácticas 1 y 2 |
| B | Ejercicio 3 de PA04 (las cuatro manzanas) |
| C | Parte 3, práctica 3 y ejercicio 4 de PA04 (limpieza). "¿Lo hice bien?" |

---

## Parte 1 · Para qué sirve un contorno

El contorno **separa** el sprite del fondo. No hay uno correcto: depende de dónde va a estar el sprite. Mirá el mismo hongo con cinco contornos, sobre fondo oscuro y sobre fondo claro:

![Cinco contornos sobre fondo oscuro](../assets/lineas/contornos_fondo_oscuro.png)
![Los mismos sobre fondo claro](../assets/lineas/contornos_fondo_claro.png)

| Contorno | Cómo es | Funciona bien… |
|---|---|---|
| Sin contorno | La forma la da el contraste de color | En fondos y escenarios |
| Negro por dentro y por fuera | Negro en el borde y en las divisiones | Con muy pocos colores; en sprites chicos "embarra" |
| Negro solo afuera | Negro en el borde, divisiones internas de color | Casi siempre: se despega de cualquier fondo |
| De color | Cada zona con el oscuro de su propio color | En estilos cálidos y suaves |
| Selectivo (*selout*) | Se aclara del lado de la luz | Sobre fondos oscuros; se pierde en fondos claros |

Una combinación clásica: **personajes con contorno y fondos sin contorno**. Así el jugador distingue al toque qué es jugable.

### ✏️ Práctica 1 · Mirar contornos (10 min)

Abrí dos capturas de juegos y respondé para cada uno: ¿el personaje tiene contorno? ¿De qué tipo? ¿Y el fondo? Anotalo en dos renglones.

## Parte 2 · Pensar en manchas

El pixel art no se lee píxel por píxel sino por **clusters**: grupos de píxeles del mismo color que forman una mancha. Tres reglas:

* Cada cluster tiene que **contar algo**: una sombra, un pliegue, una veta
* Si todos los clusters tienen el **mismo tamaño y forma**, se ve como ruido o como un patrón de máquina
* Un **píxel huérfano** (solo, sin vecinos de su color) casi siempre sobra. Salvo que sea a propósito: un brillo en el ojo, una chispa

Michael Azzi propone pensarlo como un **rompecabezas**: cada mancha es una pieza que encaja con sus vecinas. Antes de poner una línea, preguntate qué cuenta; si no cuenta nada, es una **línea perezosa** y sobra.

### ✏️ Práctica 2 · Tres piezas (10 min)

1. Dibujá una piedra de 16 × 16 con contorno y un color de relleno
2. Agregá la sombra como **una sola mancha** (no píxeles sueltos), del lado contrario a la luz
3. Agregá **dos** grietas: una larga y una corta, distintas entre sí

**Comparalo:** si con los ojos entrecerrados ves 3 o 4 manchas claras, está bien. Si ves "arena", hay demasiados píxeles sueltos

## Parte 3 · Revisar como un corrector

Antes de dar por terminado un sprite, se revisa buscando cuatro errores:

1. **Dobles:** píxeles en L en las esquinas del contorno
2. **Jaggies:** escalones irregulares en una línea o curva
3. **Huérfanos:** píxeles solos sin sentido
4. **Banding:** bandas de sombra que copian exactamente el contorno

### ✏️ Práctica 3 · ¿Cuántos errores encontrás? (10 min)

![Un círculo con errores](img/c11_buscar_errores.png)

Antes de mirar la respuesta, contá cuántos errores ves y de qué tipo.

<details>
<summary>Respuesta</summary>

![Errores marcados y versión limpia](img/c11_errores_marcados.png)

Hay **5 píxeles huérfanos** (rojo), adentro y afuera del círculo, y **3 dobles** en el contorno (naranja). Además el contorno tiene **jaggies**: los segmentos no crecen ni decrecen de forma pareja. La versión limpia tiene la progresión simétrica de la clase 10.
</details>

---

## Ejercicios de la clase

**[Ejercicio 3 de PA04](../ejercicios/consignas/lineas/ej3.md)** (una manzana de 24 × 24 con 4 contornos), en pasos:
1. Dibujá la manzana **una sola vez**, con relleno, sombra y brillo, pero **sin contorno**
2. Duplicala tres veces (copiar y pegar)
3. Agregale a cada copia un contorno: negro, selectivo, de color, y dejá la cuarta sin contorno
4. Poné las cuatro sobre un fondo claro y después sobre uno oscuro
5. Escribí cuál funciona mejor en cada fondo y por qué

**[Ejercicio 4 de PA04](../ejercicios/consignas/lineas/ej4.md) ★** (limpieza), en pasos:
1. Desactivá *Pixel-perfect* y dibujá rápido, a mano alzada, un sprite de 32 × 32 (una taza, un pájaro, una llave)
2. Creá una capa nueva y marcá con **rojo** cada error, como en la práctica 3
3. Duplicá el sprite y corregí los errores en la copia
4. Exportá antes y después lado a lado

**Punto de control después del paso 2:** un dibujo rápido de 32 × 32 suele tener más de 10 errores. Si marcaste 2 o 3, revisá de nuevo con zoom, una zona por vez.

## ¿Lo hice bien?

- [ ] ¿Las cuatro manzanas son el **mismo** dibujo con distinto contorno?
- [ ] ¿Tu conclusión dice qué contorno conviene en cada fondo?
- [ ] ¿Marcaste errores de los cuatro tipos (o explicaste por qué no había de alguno)?
- [ ] ¿La versión limpia sigue pareciéndose al dibujo original?

Después mirá las resoluciones: [ejercicio 3](../ejercicios/resultados/lineas/ej3/README.md) y [ejercicio 4](../ejercicios/resultados/lineas/ej4/README.md).

## Si te trabaste

* **"El selectivo no me sale":** empezá con el contorno negro y después reemplazá por un tono más claro **solo** los píxeles del lado de la luz
* **"No sé si algo es un error o un detalle":** preguntate si lo pusiste a propósito. Si no lo podés explicar, sacalo y compará

## Cierre de PA04

Completá tu fila de PA04 en el registro de progreso. Desde la próxima clase empieza el color.

**Anterior:** [Clase 10](clase-10.md) · **Siguiente:** [Clase 12 · Rampas de color](clase-12.md)
