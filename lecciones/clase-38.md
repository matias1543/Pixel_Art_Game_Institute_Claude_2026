# 38 · La misma escena en Unity

[PA13 · Integración en motores](../contenido/motores.md) · Avanzado · Práctica · 3 h

## ¿Cómo hacés que un tile mida exactamente una unidad de mundo?

**Pixel Logic** · pp. 19–21, 106–113, 174–179 · [Herramientas y límites](../contenido/capitulos/00.md) · [Legibilidad](../contenido/capitulos/04.md) · [Limpieza](../contenido/capitulos/07.md)

Pág. 177   /   Identificá un detalle que se deformaría al escalar. Usalo como test de importación.

Pixels Per Unit (PPU) relaciona píxeles del archivo con unidades de escena. Con 16 PPU, una baldosa de 16 px mide una unidad y un personaje de 24 px mide una y media. Definí una densidad común antes de ubicar la cámara.

![La referencia cuadrada mide una unidad. Con 32 PPU el personaje mide la mitad que con 16 PPU. Compará A y B.](../assets/laminas/38.png)

La referencia cuadrada mide una unidad. Con 32 PPU el personaje mide la mitad que con 16 PPU. Compará A y B.

[Tira PNG](../assets/tiras/38.png) · 2 celdas de 48×32 px

## Demostración y lectura · 45 min

1. Importá los PNG como Sprite, con 16 PPU, filtro Point, compresión None y sin mipmaps. Para una tira elegí Multiple y cortá por tamaño de celda en Sprite Editor. Aplicá los cambios.
2. Configurá Pixel Perfect Camera con la misma densidad y resolución de referencia 320×180. Conservá la escala 1 del objeto. Probá primero a 640×360.
3. Creá una Tilemap rectangular. Con 2D Tilemap Extras, armá un Rule Tile con una regla para superficie libre arriba y otra de relleno. Ordená primero la más específica.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 38.1 · Primer intento

Calculá cuánto debería medir un cartel de 32×16 y verificá su relación con el piso en la escena.

<details>
<summary>Ver resolución 38.1</summary>

A 16 PPU dividí ancho y alto por 16. El cartel ocupa dos unidades por una. Dos piezas de piso de 16 px colocadas juntas deben alcanzar su ancho con escalas locales iguales a uno.

</details>

### 38.2 · Variación

Importá dos copias del cadete con 16 y 32 PPU. Explicá la diferencia y corregí la que se sale de escala.

<details>
<summary>Ver resolución 38.2</summary>

La celda de 24 ocupa 1,5 unidades con 16 PPU y 0,75 con 32. Volvé a importar la segunda a 16 PPU. Escalar solo ese objeto introduce una excepción en la escena.

</details>

### 38.3 · Comparación

Ensamblá un clip de caminar. Alineá el pivote inferior en todos los recortes y contrastá el apoyo con el GIF.

<details>
<summary>Ver resolución 38.3</summary>

Cortá en ocho celdas de 24×24. Si los pies terminan en la fila 21 desde arriba, la línea de apoyo está dos píxeles por encima del borde inferior. Conservá ese origen en todos los dibujos.

</details>

### 38.4 · Aplicación

Pintá un rectángulo de 6×3 y quitá las dos celdas superiores centrales. Observá si aparece el borde debajo.

<details>
<summary>Ver resolución 38.4</summary>

Al quitar dos de las 18 celdas quedan 16. La zona superior de las dos piezas expuestas debería recibir el borde. Poné la regla específica de vecino superior vacío antes del relleno general.

</details>

### 38.5 · Entrega

Entregá la réplica del cuarto en Unity con una captura anotada y la configuración que produjo el mejor resultado.

<details>
<summary>Ver resolución 38.5</summary>

Documentá 16 PPU, filtro Point, compresión desactivada, cámara de referencia 320×180, recorte de 24 y clip a diez cuadros por segundo. Marcá en la captura una unión y una suela que lo demuestren.

</details>

## Revisión · 30 min

El cartel mide 2×1 unidades. Si el piso encaja pero el cadete tiembla, compará los pivotes, los márgenes transparentes y la posición de la cámara cuadro a cuadro.

**Control** · ¿Podés reemplazar un gráfico por otra variante del mismo tamaño sin tocar la escena?

**Para tu carpeta de la materia** · Escena en motor con escala declarada y movimiento estable.

## Prácticos de profundización

- [T54 · Importar un clip sin saltos](../ejercicios/consignas/motores/ej2.md) · 35 min · [Resolución](../ejercicios/resultados/motores/ej2/README.md)

[Herramientas y exportación](../plantillas/README.md) · [Video de la materia](../videos/PA13.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 37](clase-37.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [39 →](clase-39.md)
