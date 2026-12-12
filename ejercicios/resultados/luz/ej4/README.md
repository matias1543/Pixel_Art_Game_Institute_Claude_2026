# Resolución — Ejercicio 4: Anti-aliasing

[Ver consigna](../../../consignas/luz/ej4.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Logo o letra de 48×48:** ver [anti-aliasing](../../../../assets/luz/antialiasing.png).
* **Sin AA**: la curva muestra los escalones
* **Con AA manual**: en cada escalón se agregan 1 o 2 píxeles de un color **intermedio** entre el de la letra y el del fondo. En los segmentos largos, el AA es más largo (2–3 px); en los cortos, de 1 px

**Sprite de 24×24 con AA solo interno:**
* **Sí lleva AA**: el brazo sobre el torso, el cinturón sobre la ropa, el borde del pelo sobre la cara. Ahí los dos colores que se tocan son **siempre los mismos**
* **No lleva AA**: el contorno exterior, porque el fondo cambia (en un nivel claro, el AA oscuro se ve como un halo sucio; en uno oscuro, el AA claro brilla)

**Explicación de dónde no usar AA (redacción esperada):**
> No usé AA en el contorno exterior porque no sé sobre qué fondo va a aparecer el personaje. Tampoco en los ojos ni en los detalles de 1 px, porque el AA los vuelve borrosos y pierden lectura.

## Cómo se llega

1. Dibujá la forma sin AA
2. Para cada escalón, mirá **qué dos colores se tocan** y elegí un intermedio entre esos dos (no un gris genérico)
3. Revisá a tamaño real: el AA tiene que suavizar sin que se note como "borde"

## Errores frecuentes

* Usar el mismo color de AA en todos lados
* AA en el contorno exterior de sprites que se mueven sobre fondos distintos
* AA tan largo que la forma pierde definición

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Logo con AA proporcional a cada segmento | 3 |
| Colores intermedios correctos según los dos colores que se tocan | 3 |
| Sprite con AA solo interno | 2 |
| Explicación de las decisiones | 2 |
