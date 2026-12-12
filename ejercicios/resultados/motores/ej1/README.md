# Resolución — Ejercicio 1: Proyecto pixel perfect en Godot

[Ver consigna](../../../consignas/motores/ej1.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

* **Configuración**: viewport 320×180, *Stretch Mode* `viewport`, *Scale Mode* `integer`, filtro de texturas `Nearest`
* **Escena**: `CharacterBody2D` con `AnimatedSprite2D` y una `CollisionShape2D` un poco más chica que el dibujo (perdona roces del jugador)
* **Sub-píxel**: el cuerpo se mueve con decimales y **solo el dibujo** se redondea a la grilla
* **Verificación**: 1280×720 → ×4 sin bordes; 1920×1080 → ×6; ventana de 1000×700 → ×3 con bordes negros, sin deformación
* La guía de abajo explica cada decisión; el código completo está al final

## Guía (intentá implementarlo con esto antes de mirar el código)

**1. Configuración del proyecto** — qué ajustar y **por qué**:
| Ajuste | Valor | Por qué |
|---|---|---|
| Viewport | 320×180 | Es la resolución base: el juego "vive" en esa grilla |
| Stretch Mode | `viewport` | Renderiza en baja resolución y escala la imagen final → fidelidad total |
| Scale Mode | `integer` | Evita píxeles desparejos; agrega bordes si la ventana no es múltiplo |
| Default Texture Filter | `Nearest` | Sin desenfoque |

Detalle de los valores exactos: [`project_settings.md`](project_settings.md)

**2. Escena del héroe:** `CharacterBody2D` → `AnimatedSprite2D` + `CollisionShape2D` (más chica que el dibujo: ¿por qué? pensalo en términos de justicia para el jugador)

**3. El problema del sub-píxel:** la física necesita posiciones con decimales para moverse suave; el dibujo necesita posiciones enteras. Solución: **separar** la posición lógica de la visual.

```
cada frame de dibujo:
    desplazamiento = redondear(posicion_global) - posicion_global
    sprite.posicion_local = desplazamiento      # el cuerpo sigue con decimales
```

**4. Animaciones:** elegir la animación según el estado (en el aire subiendo/bajando, caminando, quieto) y espejar según la dirección.

**Decisiones que tenés que justificar:** ¿por qué no redondear directamente la posición del cuerpo? (pista: ¿qué le pasa a la física?)

**Verificación:** 1280×720 → ×4 sin bordes · 1920×1080 → ×6 · ventana de 1000×700 → bordes negros, sin deformación.

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

* [`heroe.gd`](heroe.gd)
* [`project_settings.md`](project_settings.md)

</details>

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Configuración de stretch y filtro correcta | 3 |
| Animaciones según el estado y espejo según la dirección | 2 |
| Dibujo redondeado sin romper la física | 3 |
| Verificado en 2 resoluciones | 2 |
