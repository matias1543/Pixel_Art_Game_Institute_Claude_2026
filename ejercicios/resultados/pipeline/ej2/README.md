# Resolución — Ejercicio 2: Exportación automática

[Ver consigna](../../../consignas/pipeline/ej2.md)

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
<summary>Implementación completa (abrir después de intentarlo)</summary>

* [`exportar_todo.sh`](exportar_todo.sh) — Linux, macOS, Git Bash
* [`exportar_todo.ps1`](exportar_todo.ps1) — Windows PowerShell

</details>
