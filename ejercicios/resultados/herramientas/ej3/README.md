# Resolución — Ejercicio 3: Animación y exportación

[Ver consigna](../../../consignas/herramientas/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

**Animación del rebote (8 frames) con duraciones:**

| Frame | Pose | Duración |
|---|---|---|
| 1 | Arriba | 100 ms |
| 2 | Cayendo | 100 ms |
| 3 | Cayendo más rápido | 60 ms |
| 4 | Por tocar el piso | 50 ms |
| 5 | Impacto (squash) | 90 ms |
| 6 | Subiendo rápido | 50 ms |
| 7 | Subiendo | 60 ms |
| 8 | Casi arriba | 70 ms |

* Tags: `rebote` (frames 1–8) y `quieto` (un frame extra, el 9, en el piso)

**Comandos:**
```bash
aseprite -b rebote.aseprite \
  --sheet rebote_sheet.png --sheet-type horizontal \
  --data rebote_sheet.json --format json-array \
  --list-tags --split-tags

aseprite -b rebote.aseprite --scale 6 --save-as rebote_x6.gif
```
* En Windows: `"C:\Program Files\Aseprite\Aseprite.exe" -b ...`

**Fragmento del JSON esperado:**
```json
{ "frames": [
    { "filename": "rebote 0.aseprite", "frame": { "x": 0, "y": 0, "w": 24, "h": 32 }, "duration": 100 }
  ],
  "meta": { "frameTags": [ { "name": "rebote", "from": 0, "to": 7, "direction": "forward" } ] } }
```

## Cómo se llega

1. Duración de cada frame: clic derecho en el número del frame > *Frame Properties*
2. Tags: seleccioná los frames en la línea de tiempo > clic derecho > *New Tag*
3. Probá los comandos en una terminal ubicada en la carpeta del archivo

## Errores frecuentes

* Todos los frames con la misma duración: el rebote parece robótico
* Olvidar `--list-tags`: el motor no sabe dónde empieza cada animación
* Exportar el GIF sin `--scale`: queda diminuto

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| 8 frames con duraciones que aceleran y desaceleran | 3 |
| Dos tags correctos | 2 |
| Sprite sheet y JSON con tags | 3 |
| GIF ×6 por línea de comandos | 2 |
