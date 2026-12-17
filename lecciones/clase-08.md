# 08 · El lápiz y la paleta de Aseprite

[PA03 · Herramientas](../contenido/herramientas.md) · Principiante · Práctica · 3 h

## ¿Cuándo conviene cambiar un color en toda la imagen?

**Pixel Logic** · pp. 14–18, 63–66 · [Herramientas y límites](../contenido/capitulos/00.md) · [Color](../contenido/capitulos/03.md)

Pág. 17   /   Distinguí las herramientas que modifican el dibujo de las que toman una muestra.

En RGB cada píxel guarda su color. En modo indexado guarda una referencia a una entrada de la paleta. Si dos zonas comparten esa entrada, editarla modifica las dos. Esto ayuda a probar variantes de uniforme y puede cambiar por accidente un detalle que querías conservar.

![Un contorno cerrado delimita el relleno. Si cambiás la entrada de color compartida, la ranura se conserva.](../assets/laminas/08.png)

Un contorno cerrado delimita el relleno. Si cambiás la entrada de color compartida, la ranura se conserva.

[Tira PNG](../assets/tiras/08.png) · 3 celdas de 16×16 px

## Demostración y lectura · 45 min

1. Creá un sprite RGB de 16×16. Con lápiz de 1 px cerrá el contorno de un buzón y rellenalo con el balde en modo contiguo.
2. Tomá el color con el cuentagotas. Probá un brillo y borrá una esquina. Guardá el original y una copia con una paleta de cuatro tonos más transparencia.
3. Convertí la copia a indexado con esa paleta. Cambiá la entrada del cuerpo y observá qué regiones quedaron vinculadas.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 08.1 · Primer intento

Dibujá un buzón con una abertura de 1 px en el borde. Probá el balde, deshacé y cerrá la abertura.

<details>
<summary>Ver resolución 08.1</summary>

Al eliminar una celda a mitad del lado, interior y exterior quedan unidos. Deshacé, cerrá el hueco y repetí con relleno contiguo. Si vuelve a escapar, mirá la capa seleccionada.

</details>

### 08.2 · Variación

Pintá dos remaches del mismo tono separados por el cuerpo. Compará rellenar uno de forma contigua y cambiar ambos por selección de color.

<details>
<summary>Ver resolución 08.2</summary>

El relleno contiguo cambia solo el remache señalado. Una selección de color sobre la capa completa alcanza los dos. Revisá que no haya una tercera pieza con el mismo tono.

</details>

### 08.3 · Comparación

Creá una esquina de cristal con una tinta de opacidad parcial en RGB. Contá cuántos tonos aparecen sobre un fondo sólido.

<details>
<summary>Ver resolución 08.3</summary>

Con fondo uniforme y una única pasada de tinta parcial en media imagen se ven dos colores finales, el del fondo y la mezcla. Superponer otra pasada puede crear un tercero.

</details>

### 08.4 · Aplicación

Agregá una bandera al buzón. En la copia indexada asignala a una entrada distinta de la del cuerpo. Recoloreá solo el cuerpo.

<details>
<summary>Ver resolución 08.4</summary>

Asigná a la bandera un índice distinto antes de cambiar el del cuerpo. Recorrela con el cuentagotas después. Un solo remache recoloreado revela una entrada que quedó compartida.

</details>

### 08.5 · Entrega

Exportá dos buzones con colores diferentes. Reabrí los PNG sobre un fondo oscuro y comprobá la transparencia de las esquinas.

<details>
<summary>Ver resolución 08.5</summary>

Probá fondos claros y oscuros debajo de cada PNG. Las esquinas tienen que mostrar ambos sin marco blanco. Si falla, ocultá la capa de prueba antes de exportar con alfa.

</details>

## Revisión · 30 min

Si la bandera se recolorea junto con el cuerpo, asignala a otra entrada antes del cambio. Guardá el RGB original por si la conversión pierde un tono.

**Control** · ¿Lograste cambiar el buzón completo manteniendo la bandera y el fondo intactos?

**Para tu carpeta de la materia** · Señal con capas, clip y tira de intercambio.

## Prácticos de profundización

- [T09 · Una fuga de pintura](../ejercicios/consignas/herramientas/ej1.md) · 15 min · [Resolución](../ejercicios/resultados/herramientas/ej1/README.md)
- [T10 · El cambio equivocado](../ejercicios/consignas/herramientas/ej2.md) · 20 min · [Resolución](../ejercicios/resultados/herramientas/ej2/README.md)

[Herramientas y exportación](../plantillas/README.md) · [Video de la materia](../videos/PA03.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 07](clase-07.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [09 →](clase-09.md)
