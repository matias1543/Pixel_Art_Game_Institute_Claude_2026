# Plantillas y herramientas de producción

Copiá cada modelo a tu carpeta de trabajo. Las filas de ejemplo ilustran el nivel de detalle esperado. Reemplazalas con tus mediciones.

- [Registro de progreso](registro-progreso.md) y [cuaderno de estudios](sketchbook.md)
- [Autocrítica](autocritica.md) y [hoja de tiempos](ficha-animacion.md)
- [Guía de estilo](guia-de-estilo.md) y [lista de recursos](lista-de-assets.csv)
- [Caso de portfolio](lamina-portfolio.md), [procedencia de recursos](procedencia.csv) y [seguimiento de postulaciones](postulaciones.csv)
- [Paleta GPL](correo.gpl) y [colores HEX](correo.hex)

## Abrir y medir una animación

Abrí una copia de la [caminata](../assets/tiras/23.png) en Aseprite. Importá la hoja en celdas de 24×24 desde la esquina superior izquierda, en una sola fila y sin espacios. Asigná 100 ms a cada cuadro. Guardá el archivo editable. En el menú de scripts abrí la carpeta de scripts, copiá [inspeccionar.lua](inspeccionar.lua) y actualizá la lista. Con el archivo activo ejecutá el inspector. Deberías obtener 8 cuadros, 800 ms y una tira de 192×24. Cambiá el ancho y alto esperados en la primera línea de variables si el encargo usa otra medida.

## Exportación repetible

Con Aseprite disponible en el PATH, trabajá sobre una copia en una carpeta de prueba. Guardala como cadete.aseprite y elegí nombres de salida disponibles.

```sh
aseprite -b cadete.aseprite --sheet cadete.png --data cadete.json --format json-array --sheet-type horizontal
```

Compará cuadro a cuadro el JSON y el PNG. Si falta un fotograma, revisá primero la selección de etiquetas y el recorte. El comando de este ejemplo exporta toda la tira horizontal.

- [Aseprite · consola](https://www.aseprite.org/docs/cli/)
- [Aseprite · API de Lua](https://www.aseprite.org/api/app)
- [Godot · resolución y escalado](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html)
- [Godot · mapas de baldosas](https://docs.godotengine.org/en/stable/tutorials/2d/using_tilemaps.html)
- [Unity · Pixel Perfect Camera](https://docs.unity3d.com/Packages/com.unity.2d.pixel-perfect@5.0/manual/index.html)
- [Unity · Rule Tile](https://docs.unity3d.com/Packages/com.unity.2d.tilemap.extras@3.0/manual/RuleTile.html)

[Clase de exportación](../lecciones/clase-41.md) · [Laboratorio de movimiento](../godot/README.md)
