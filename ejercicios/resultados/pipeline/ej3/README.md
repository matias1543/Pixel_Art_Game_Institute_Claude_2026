# Resolución — Ejercicio 3: Script de Lua

[Ver consigna](../../../consignas/pipeline/ej3.md)

> **Modo examen:** mirá esta resolución **después** de intentar el ejercicio. Es una respuesta de referencia: tu versión puede ser distinta y estar muy bien si cumple los criterios de la autocorrección.

## Respuesta

* **Exportar capas**: un script que crea la carpeta `<nombre>_capas` y guarda cada capa visible del frame actual como PNG del tamaño del lienzo
* **Crear tags estándar**: un script que pide ancho y alto, crea el sprite con las capas y todos los frames, y define los tags con sus duraciones dentro de una transacción (se deshace en un solo paso)
* La guía de abajo explica cada decisión; los scripts completos están al final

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
<summary>Respuesta completa: código (abrir después de intentarlo)</summary>

* [`exportar_capas.lua`](exportar_capas.lua)
* [`crear_tags.lua`](crear_tags.lua)
* El script de rampas con hue shift está en la teoría ([PA14](../../../../contenido/pipeline.md#automatización))

</details>

## Autocorrección (sobre 10)

| Criterio | Puntos |
|---|---|
| El script resuelve una tarea real y repetitiva | 3 |
| Maneja los errores (sin sprite, sin guardar) | 2 |
| Funciona en un archivo de prueba | 3 |
| Documentado (qué hace y cómo se usa) | 2 |
