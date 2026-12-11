# Resolución — Ejercicio 2: Exportación automática

[Ver consigna](../../../consignas/pipeline/ej2.md)

Ver [`exportar_todo.sh`](exportar_todo.sh) (Linux/macOS/Git Bash) y [`exportar_todo.ps1`](exportar_todo.ps1) (Windows).

**Notas:**
* Solo re-exporta los archivos que cambiaron (compara fechas)
* `--trim` recorta el espacio transparente de cada frame (el JSON guarda el offset para reconstruir la posición)
* `--shape-padding 1` deja 1 px entre frames para evitar sangrado
* Agregar `arte/exportados/` al `.gitignore` si el equipo exporta localmente, o versionarlo si el motor lo necesita en el repositorio
