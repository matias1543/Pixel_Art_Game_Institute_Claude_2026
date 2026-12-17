# Laboratorio de píxel

[Índice de clases](../README.md) · [Paleta GPL](../plantillas/correo.gpl) · [Paleta HEX](../plantillas/correo.hex) · [Inspección de Lua](../plantillas/inspeccionar.lua)

Las tiras son estudios del principio de la clase, en píxeles nativos. Sirven para medir, comparar y redibujar. Los tamaños del estudio y de tu entrega pueden ser distintos. El visor agrega un fondo a los ejemplos transparentes. Los GIF están ampliados y pueden incluir piso o desplazamiento. La tira conserva las poses locales.

## Ejemplo de caminata

1. Abrí una copia de [23.png](23.png) en Aseprite. La tira tiene 192×24 px y fondo transparente.
2. Elegí Archivo > Importar hoja de sprites (Import Sprite Sheet). Indicá origen 0,0, celda de 24×24, orden por filas y separación cero. Deben salir ocho cuadros.
3. Marcá 100 ms por cuadro en las propiedades de la línea de tiempo. La duración completa es de 800 ms.
4. En una capa inferior dibujá una línea en la fila 22 contando desde cero. Poné marcas en x = 7, 15 y 23. En cada cuadro desplazá las marcas 2 px hacia la izquierda y repetilas cada 8 px. Compará con [23.gif](../animaciones/23.gif).
5. Guardá como .aseprite. Exportá la tira a 1× sin recortar. Para ampliar una vista de estudio usá un factor entero y vecino más próximo.

## PA14 · Prueba reproducible

Importá [41.png](41.png) como cuatro cuadros de 24×24. Asignales 240, 140, 240 y 140 ms. Guardá el editable como cadete.aseprite dentro de una carpeta de prueba. Ejecutá allí, con el programa disponible en el PATH y sin archivos de salida previos.

```sh
aseprite -b cadete.aseprite --sheet cadete.png --data cadete.json --format json-array --sheet-type horizontal
```

La tira esperada mide 96×24. El JSON debe mostrar cuatro duraciones en milisegundos que sumen 760. Si el ejecutable no está en el PATH usá su ruta entre comillas. Para recrear las tres imágenes de la clase 09 reemplazá cadete por senal en los nombres y verificá 48×16 y 600 ms.

Para la inspección abrí la carpeta de scripts desde Archivo > Scripts, copiá inspeccionar.lua, volvé a explorar los scripts y ejecutalo con el sprite abierto. El script consulta el documento y muestra un informe. Modificá las constantes de la primera línea de código para la prueba de 16×16. Los menús pueden cambiar según idioma y versión.

## Otros archivos

- [Atlas 64×64 de PA10](31_atlas.png). Cuatro columnas y cuatro filas de 16×16. El índice de cada tile es 4 × fila + columna contando desde 0. Cada bit representa una conexión, con norte 1, este 2, sur 4 y oeste 8.
- [Rombo de PA11](34_rombo.png). Desplazá las copias 16 en horizontal y 8 en vertical. Los extremos transparentes forman parte de la celda.
- [Escena de portada](portada.png) en su resolución nativa de 192×92.
- Para cargar la paleta en Aseprite usá la opción de cargar paleta y elegí el archivo .gpl. El archivo .hex sirve para consultar los códigos RGB.

## Documentación oficial

- [Aseprite · consola](https://www.aseprite.org/docs/cli/)
- [Aseprite · API de Lua](https://www.aseprite.org/api/app)
- [Godot · resolución y escalado](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html)
- [Godot · mapas de baldosas](https://docs.godotengine.org/en/stable/tutorials/2d/using_tilemaps.html)
- [Unity · Pixel Perfect Camera](https://docs.unity3d.com/Packages/com.unity.2d.pixel-perfect@5.0/manual/index.html)
- [Unity · Rule Tile](https://docs.unity3d.com/Packages/com.unity.2d.tilemap.extras@3.0/manual/RuleTile.html)

## Medidas y tiempos

| Ficha | PNG | Celda | Cantidad | Duración por cuadro en ms | GIF |
|---|---|---|---|---|---|
| [01](../clases/01.md) | [01.png](01.png) | 8×8 | 3 | — | — |
| [02](../clases/02.md) | [02.png](02.png) | 16×16 | 4 | — | — |
| [03](../clases/03.md) | [03.png](03.png) | 24×24 | 3 | — | — |
| [04](../clases/04.md) | [04.png](04.png) | 16×16 | 3 | — | — |
| [05](../clases/05.md) | [05.png](05.png) | 48×27 | 3 | — | — |
| [06](../clases/06.md) | [06.png](06.png) | 16×16 | 3 | — | — |
| [07](../clases/07.md) | [07.png](07.png) | 16×16 | 3 | — | — |
| [08](../clases/08.md) | [08.png](08.png) | 16×16 | 3 | — | — |
| [09](../clases/09.md) | [09.png](09.png) | 16×16 | 3 | 300, 100, 200 | [Ver](../animaciones/09.gif) |
| [10](../clases/10.md) | [10.png](10.png) | 16×10 | 3 | — | — |
| [11](../clases/11.md) | [11.png](11.png) | 16×16 | 3 | — | — |
| [12](../clases/12.md) | [12.png](12.png) | 24×24 | 3 | — | — |
| [13](../clases/13.md) | [13.png](13.png) | 24×16 | 3 | — | — |
| [14](../clases/14.md) | [14.png](14.png) | 16×16 | 3 | — | — |
| [15](../clases/15.md) | [15.png](15.png) | 24×24 | 3 | — | — |
| [16](../clases/16.md) | [16.png](16.png) | 24×24 | 4 | — | — |
| [17](../clases/17.md) | [17.png](17.png) | 4×4 | 4 | — | — |
| [18](../clases/18.md) | [18.png](18.png) | 24×24 | 3 | — | — |
| [19](../clases/19.md) | [19.png](19.png) | 12×12 | 4 | — | — |
| [20](../clases/20.md) | [20.png](20.png) | 16×16 | 3 | — | — |
| [21](../clases/21.md) | [21.png](21.png) | 24×24 | 9 | 90, 90, 90, 90, 90, 90, 90, 90, 90 | [Ver](../animaciones/21.gif) |
| [22](../clases/22.md) | [22.png](22.png) | 24×24 | 4 | 240, 140, 240, 140 | [Ver](../animaciones/22.gif) |
| [23](../clases/23.md) | [23.png](23.png) | 24×24 | 8 | 100, 100, 100, 100, 100, 100, 100, 100 | [Ver](../animaciones/23.gif) |
| [24](../clases/24.md) | [24.png](24.png) | 24×24 | 6 | 80, 80, 80, 80, 80, 80 | [Ver](../animaciones/24.gif) |
| [25](../clases/25.md) | [25.png](25.png) | 24×24 | 6 | 150, 90, 130, 100, 90, 180 | [Ver](../animaciones/25.gif) |
| [26](../clases/26.md) | [26.png](26.png) | 24×24 | 4 | 120, 60, 70, 150 | [Ver](../animaciones/26.gif) |
| [27](../clases/27.md) | [27.png](27.png) | 24×24 | 5 | 60, 70, 90, 100, 250 | [Ver](../animaciones/27.gif) |
| [28](../clases/28.md) | [28.png](28.png) | 32×32 | 6 | 140, 100, 60, 90, 100, 180 | [Ver](../animaciones/28.gif) |
| [29](../clases/29.md) | [29.png](29.png) | 32×32 | 3 | — | — |
| [30](../clases/30.md) | [30.png](30.png) | 56×24 | 3 | — | — |
| [31](../clases/31.md) | [31.png](31.png) | 24×24 | 3 | — | — |
| [32](../clases/32.md) | [32.png](32.png) | 96×54 | 9 | 180, 110, 110, 110, 110, 110, 110, 110, 550 | [Ver](../animaciones/32.gif) |
| [33](../clases/33.md) | [33.png](33.png) | 24×24 | 4 | — | — |
| [34](../clases/34.md) | [34.png](34.png) | 32×24 | 3 | — | — |
| [35](../clases/35.md) | [35.png](35.png) | 64×24 | 3 | — | — |
| [36](../clases/36.md) | [36.png](36.png) | 29×10 | 3 | — | — |
| [37](../clases/37.md) | [37.png](37.png) | 32×32 | 3 | — | — |
| [38](../clases/38.md) | [38.png](38.png) | 48×32 | 2 | — | — |
| [39](../clases/39.md) | [39.png](39.png) | 14×12 | 6 | — | — |
| [40](../clases/40.md) | [40.png](40.png) | 24×24 | 3 | — | — |
| [41](../clases/41.md) | [41.png](41.png) | 24×24 | 4 | — | — |
| [42](../clases/42.md) | [42.png](42.png) | 48×48 | 3 | — | — |
| [43](../clases/43.md) | [43.png](43.png) | 32×32 | 3 | — | — |
| [44](../clases/44.md) | [44.png](44.png) | 96×54 | 3 | — | — |
| [45](../clases/45.md) | [45.png](45.png) | 24×24 | 3 | — | — |
| [46](../clases/46.md) | [46.png](46.png) | 96×54 | 3 | — | — |
| [47](../clases/47.md) | [47.png](47.png) | 96×54 | 2 | — | — |
| [48](../clases/48.md) | [48.png](48.png) | 96×54 | 3 | — | — |
| [49](../clases/49.md) | [49.png](49.png) | 16×16 | 3 | — | — |
| [S1](../clases/50.md) | [50.png](50.png) | 96×54 | 3 | — | — |
| [S2](../clases/51.md) | [51.png](51.png) | 24×24 | 4 | 160, 40, 100, 100 | [Ver](../animaciones/51.gif) |
