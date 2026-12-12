# Resolución — Ejercicio 2: Plataforma 3x3

[Ver consigna](../../../consignas/tiles/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Referencia del 3×3:** [plataforma 3×3](../../../../assets/tiles/plataforma_3x3.png).

| Grupo | Tiles | Cantidad |
|---|---|---|
| 3×3 básico | Esquinas superiores, borde superior, esquinas inferiores, bordes laterales, borde inferior, centro | 9 |
| Plataforma de 1 tile de alto | Izquierda, centro, derecha | 3 |
| Columna de 1 tile de ancho | Arriba, medio, abajo | 3 |
| Bloque suelto | 1×1 con los 4 bordes | 1 |
| Esquinas interiores | Las 4 (donde dos superficies se encuentran hacia adentro) | 4 |
| Variaciones del borde superior | Con pasto largo, con piedra | 2 |
| **Total** | | **22** |

**Nivel de prueba de 20×12 tiles:** tiene que usar **todos** los tiles al menos una vez: un piso con escalones (esquinas interiores), una plataforma flotante de 1 de alto, una columna, un bloque suelto y un hueco.

## Cómo se llega

1. Dibujá primero el 3×3 completo como un bloque y recortalo en tiles
2. Derivá las plataformas finas y la columna de los bordes del 3×3
3. Dibujá las esquinas interiores probándolas en contexto
4. Armá el nivel y marcá cada tile usado; si alguno no aparece, el nivel no prueba bien el set (o el tile sobra)

## Errores frecuentes

* Olvidar las esquinas interiores: los escalones quedan con bordes cortados
* Borde superior sin luz clara: no se lee dónde se pisa
* Variaciones que cambian el grosor del borde y no encajan

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Los 22 tiles | 4 |
| Encajan sin costuras en todas las combinaciones | 3 |
| Borde superior legible | 1 |
| Nivel de prueba que usa todos los tiles | 2 |
