# Resolución — Ejercicio 4: Asset list y estimación

[Ver consigna](../../../consignas/pipeline/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Lista de assets de ejemplo (vertical slice de un plataformas):**

| Asset | Tipo | Tamaño | Frames | Horas est. | Estado |
|---|---|---|---|---|---|
| heroe_idle | Animación | 16×24 | 4 | 3 | pendiente |
| heroe_walk | Animación | 16×24 | 8 | 6 | pendiente |
| heroe_jump (6 partes) | Animación | 16×24 | 8 | 6 | pendiente |
| heroe_attack | Animación | 32×24 | 7 | 6 | pendiente |
| slime (idle, mover, daño, muerte) | Enemigo | 16×16 | 18 | 8 | pendiente |
| murcielago (4 animaciones) | Enemigo | 16×16 | 16 | 8 | pendiente |
| bosque_tileset (3×3, plataformas, 2-corner) | Tiles | 16×16 | 40 | 22 | pendiente |
| fondo_bosque | Parallax | 320×180 ×3 | — | 18 | pendiente |
| vfx (impacto, polvo ×2) | Efectos | 16×16 | 14 | 5 | pendiente |
| hud y panel de diálogo | UI | varios | — | 6 | pendiente |
| **Total** | | | | **88 h** | |

**Comparación con el tiempo disponible:** 6 semanas × 12 horas semanales = **72 h**. Faltan **16 h** (y conviene dejar un 15–20 % de margen para correcciones: el objetivo real es ≈ 60 h).

**Qué recortar, en orden:**
1. Variaciones de tiles y del borde (−6 h)
2. Ataque reducido a 5 frames sin smear elaborado (−2 h)
3. El murciélago pasa a ser un palette swap del slime con otra animación de movimiento (−5 h)
4. Fondo de 2 capas en lugar de 3 (−6 h)
5. Panel de diálogo reutilizando el 9-slice genérico (−2 h)

* Total recortado: 21 h → **67 h**. **Nunca** se recorta la legibilidad del personaje ni la de los peligros

## Cómo se llega

1. Listá todo lo que aparece en pantalla en el vertical slice
2. Estimá horas por asset con tus tiempos reales (medí cuánto tardaste en ejercicios anteriores)
3. Sumá, compará con el tiempo disponible y dejá margen
4. Ordená los recortes de menor a mayor impacto en el juego

## Errores frecuentes

* Estimar sin medir los propios tiempos
* No dejar margen para correcciones
* Recortar primero lo que el jugador más ve

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Lista completa con tamaños y frames | 3 |
| Estimaciones realistas y total calculado | 3 |
| Comparación con el tiempo disponible y margen | 2 |
| Recortes priorizados con criterio | 2 |
