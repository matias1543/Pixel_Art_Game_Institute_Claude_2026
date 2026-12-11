# Resolución — Ejercicio 3: Script de Lua

[Ver consigna](../../../consignas/pipeline/ej3.md)

## Guía (intentá implementarlo con esto antes de mirar el código)

**Exportar capas como PNG separados:**
```
si no hay sprite abierto o no está guardado: avisar y salir
crear la carpeta <nombre>_capas junto al archivo
para cada capa visible de imagen:
    tomar el cel del frame actual
    dibujarlo en una imagen del tamaño del lienzo, en su posición
    guardarla como <nombre_de_capa>.png (nombre en minúsculas, sin espacios)
```

**Crear tags estándar:**
```
lista de animaciones (nombre, cantidad de frames, duración en ms)
pedir ancho y alto con un diálogo
crear el sprite, las capas "personaje" y "efectos" y todos los frames
dentro de una transacción (para poder deshacer todo junto):
    para cada animación: crear el tag y asignar la duración a sus frames
```

**Instalación:** *File > Scripts > Open Scripts Folder* → copiar los `.lua` → *Rescan Scripts Folder*. Consultá la [API de scripting](https://www.aseprite.org/api/) para los nombres exactos.

**Recordatorio del Departamento:** automatizá lo repetitivo, no el dibujo. Un script no reemplaza la práctica.

<details>
<summary>Implementación completa (abrir después de intentarlo)</summary>

* [`exportar_capas.lua`](exportar_capas.lua)
* [`crear_tags.lua`](crear_tags.lua)
* El script de rampas con hue shift está en la teoría ([PA14](../../../../contenido/pipeline.md#automatización))

</details>
