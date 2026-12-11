#!/usr/bin/env bash
# Ejercicio 2 (Pipeline): exporta cada .aseprite de arte/fuentes a arte/exportados
# como sprite sheet (PNG) + datos (JSON con frames, duraciones y tags).
# Uso: ./exportar_todo.sh   (con aseprite en el PATH, o definiendo ASEPRITE=/ruta/al/ejecutable)
set -euo pipefail
shopt -s globstar nullglob

ASEPRITE="${ASEPRITE:-aseprite}"
ORIGEN="arte/fuentes"
DESTINO="arte/exportados"

count=0
for f in "$ORIGEN"/**/*.aseprite; do
  rel="${f#"$ORIGEN"/}"
  out="$DESTINO/${rel%.aseprite}"
  mkdir -p "$(dirname "$out")"

  # Solo re-exportar si el fuente es más nuevo que el exportado
  if [[ -f "${out}_sheet.png" && "${out}_sheet.png" -nt "$f" ]]; then
    continue
  fi

  "$ASEPRITE" -b "$f" \
    --sheet "${out}_sheet.png" --sheet-type packed \
    --data "${out}_sheet.json" --format json-array \
    --list-tags --list-slices \
    --shape-padding 1 --trim
  echo "✔ $rel"
  count=$((count + 1))
done

echo "Exportados: $count archivo(s)"
