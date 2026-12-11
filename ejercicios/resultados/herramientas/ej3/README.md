# Resolución — Ejercicio 3: Animación y exportación

[Ver consigna](../../../consignas/herramientas/ej3.md)

**Comandos de referencia:**
```bash
aseprite -b rebote.aseprite \
  --sheet rebote_sheet.png --sheet-type horizontal \
  --data rebote_sheet.json --format json-array \
  --list-tags --split-tags

aseprite -b rebote.aseprite --scale 6 --save-as rebote_x6.gif
```
* En Windows: `"C:\Program Files\Aseprite\Aseprite.exe" -b ...`
* El JSON incluye, por frame, `frame` (x, y, w, h) y `duration` en ms, y en `meta.frameTags` los tags

**Timing de referencia para el rebote:** caída 100–60–50 ms (acelera), impacto 90 ms, subida 50–60–70 ms, arriba 100 ms.
