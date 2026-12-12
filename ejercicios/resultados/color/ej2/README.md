# Resolución — Ejercicio 2: Paleta de 16 colores

[Ver consigna](../../../consignas/color/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Paleta de 16 colores de referencia:** la [paleta del curso](../../../../assets/color/paleta_curso_16.png) (archivos [`.hex`](../../../../assets/color/paleta_curso_16.hex) y [`.gpl`](../../../../assets/color/paleta_curso_16.gpl)) se construyó con este proceso:

| Grupo | Colores | Para qué |
|---|---|---|
| Oscuridad | `#1a1c2c` | Contornos y la sombra más profunda (azul violáceo, no negro puro) |
| Rampa cálida larga | `#3b2d4f` `#5d3a5a` `#9c4a4a` `#d9763b` `#f2c25c` `#f6ecd2` | Piel, madera, fuego, oro, luces |
| Rampa verde corta | `#2f6b5a` `#4f9e5d` `#a7d66b` | Vegetación |
| Rampa fría | `#264d6e` `#3e7fc1` `#79c3e8` | Agua, cielo, magia, metal |
| Grises azulados | `#333852` `#565a75` `#8b8fa3` | Piedra, metal, UI |

* El crema `#f6ecd2` funciona como el claro de **todas** las rampas (comparte extremos)
* **Prueba de la paleta:** con esos 16 colores tienen que salir un personaje, un tile de pasto, uno de piedra y un cofre sin que "falte" nada. Si para el cofre necesitás un marrón que no está, la rampa cálida tiene un hueco

## Cómo se llega

1. Elegí la oscuridad (un azul o violeta muy oscuro)
2. Armá una o dos rampas largas (5–6 colores) que cubran los materiales principales
3. Agregá rampas cortas (3 colores) para lo específico (vegetación, magia)
4. Compartí extremos entre rampas para ahorrar colores
5. Exportá desde Aseprite: menú de la paleta > *Save Palette* como `.hex` y `.gpl`
6. Pintá los 4 assets y ajustá la paleta según lo que falte

## Errores frecuentes

* 16 colores elegidos uno por uno sin pensar en rampas: no alcanzan para sombrear
* Negro puro y blanco puro: endurecen todo
* Dos colores casi iguales: uno sobra

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Proceso documentado (oscuridad, rampas largas y cortas) | 3 |
| Exportación en `.hex` y `.gpl` | 1 |
| Los 4 assets pintados solo con la paleta | 4 |
| Sin colores redundantes; valores bien escalonados | 2 |
