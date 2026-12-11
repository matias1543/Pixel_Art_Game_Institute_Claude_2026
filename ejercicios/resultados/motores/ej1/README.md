# Resolución — Ejercicio 1: Proyecto pixel perfect en Godot

[Ver consigna](../../../consignas/motores/ej1.md)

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
<summary>Implementación completa (abrir después de intentarlo)</summary>

* [`heroe.gd`](heroe.gd)
* [`project_settings.md`](project_settings.md)

</details>
