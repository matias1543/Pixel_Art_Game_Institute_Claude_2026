# Resolución — Ejercicio 3: De 3D a píxel

[Ver consigna](../../../consignas/especialidades/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Configuración en Blender:**

| Ajuste | Valor |
|---|---|
| Cámara | Ortográfica, inclinada 30° (o 45°) hacia abajo, según la perspectiva del juego |
| Resolución | 32×32 o 48×48, al 100 % |
| Anti-aliasing | *Render Properties > Film > Filter Size* en **0** |
| Luz | Una luz direccional (*Sun*) desde arriba a la izquierda + ambiente bajo |
| Material | *Shader to RGB* + *Color Ramp* en modo *Constant* con 3–4 tonos (o colores de la paleta) |
| Fondo | Transparente (*Film > Transparent*) |
| 8 direcciones | Rotar el objeto de a 45° (con un *driver* o por fotogramas clave) y renderizar cada una |

**Retoque a mano de 2 direcciones:**
* Agregar contorno de 1 px
* Limpiar píxeles sueltos y escalones irregulares que deja el render
* Reemplazar colores por los de la paleta del juego
* Reforzar brillos y la luz del borde superior

**Comparación:** el render sin retoque se ve "de computadora" (bordes irregulares, colores intermedios); el retocado se ve dibujado y coherente con los sprites hechos a mano.

## Cómo se llega

1. Modelo simple (low poly): el detalle fino no se ve a 32 px
2. Configurá cámara, luz y material, y renderizá una dirección de prueba
3. Ajustá hasta que el render tenga pocos colores y bordes limpios
4. Renderizá las 8 y retocá 2

## Errores frecuentes

* Cámara en perspectiva: los objetos se deforman según la posición
* Filter Size distinto de 0: el render queda suavizado
* Entregar el render sin retocar

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Configuración de cámara, AA y material correcta | 3 |
| 8 direcciones coherentes | 3 |
| Retoque que mejora claramente 2 direcciones | 3 |
| Comparación antes y después | 1 |
