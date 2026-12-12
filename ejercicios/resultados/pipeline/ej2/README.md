# Resolución — Ejercicio 2: Exportación automática

[Ver consigna](../../../consignas/pipeline/ej2.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

* El script recorre `arte/fuentes/`, y para cada `.aseprite` que no tenga una exportación más nueva ejecuta Aseprite en modo batch con sprite sheet *packed*, JSON con tags y slices, 1 px de separación y recorte
* Muestra cuántos archivos exportó; al agregar un archivo nuevo, solo exporta ese
* La guía de abajo explica cada decisión; los scripts completos (Bash y PowerShell) están al final

## Guía (intentá implementarlo con esto antes de mirar el código)

```
para cada archivo .aseprite dentro de arte/fuentes (recursivo):
    calcular la ruta de salida equivalente dentro de arte/exportados
    si el PNG exportado existe y es más nuevo que el fuente: saltear
    ejecutar aseprite en modo batch:
        --sheet <salida>_sheet.png  --sheet-type packed
        --data  <salida>_sheet.json --format json-array
        --list-tags --list-slices --shape-padding 1 --trim
contar y mostrar cuántos se exportaron
```

**Decisiones para justificar:**
* ¿Por qué `--shape-padding 1`? (pista: sangrado entre frames en el motor)
* ¿Qué ganás y qué perdés con `--trim`? (el JSON guarda el desplazamiento: ¿tu motor lo usa?)
* ¿Versionás `arte/exportados/` o lo generás en cada máquina?

<details>
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

* [`exportar_todo.sh`](exportar_todo.sh) — Linux, macOS, Git Bash
* [`exportar_todo.ps1`](exportar_todo.ps1) — Windows PowerShell

</details>

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| Recorre todas las carpetas y mantiene la estructura | 3 |
| Solo exporta lo que cambió | 2 |
| Opciones de exportación justificadas | 3 |
| Probado con un archivo nuevo | 2 |
