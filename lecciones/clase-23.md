# 23 · Caminar sin patinar

[PA08 · Animación](../contenido/animacion.md) · Intermedio · Práctica · 3 h

## ¿Qué pie sostiene el cuerpo en cada instante?

**Pixel Logic** · pp. 215–221, 227–229, 233–234 · [Animación](../contenido/capitulos/09.md)

Pág. 215   /   Buscá cómo estudiar un movimiento observado. Aplicalo al instante en que apoya el talón.

Una caminata alterna contacto, descenso, paso y elevación. El pie apoyado se desplaza hacia atrás en una animación centrada para compensar el avance del mundo. Si la distancia recorrida por el personaje y el retroceso de la suela difieren, parece que patina.

![Primer medio ciclo y contacto opuesto. La misma suela pasa por x = 15, 13, 11, 9 y 7. El piso acompaña el apoyo.](../assets/laminas/23.png)

Primer medio ciclo y contacto opuesto. La misma suela pasa por x = 15, 13, 11, 9 y 7. El piso acompaña el apoyo.

[Tira PNG](../assets/tiras/23.png) · 8 celdas de 24×24 px · [Animación GIF](../assets/animaciones/23.gif) · 100 / 100 / 100 / 100 / 100 / 100 / 100 / 100 ms

## Demostración y lectura · 45 min

1. En ocho cuadros de 24×24 diseñá contactos opuestos en 1 y 5. Separá el valor de la pierna lejana.
2. En 2 y 6 bajá la cadera. En 3 y 7 pasá la pierna libre bajo el torso. En 4 y 8 elevá el talón que sale.
3. Elegí 100 ms por cuadro. Si la suela retrocede 2 px por cuadro durante el apoyo, probá un avance de 20 px por segundo.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 23.1 · Primer intento

Marcá los contactos de un video de caminata propio. Buscá el instante de máxima flexión.

<details>
<summary>Ver resolución 23.1</summary>

Marcá los instantes en que cada talón empieza a cargar y la pelvis alcanza su altura mínima. En la propuesta del curso, contactos en 1 y 5, descensos en 2 y 6. Un video real puede variar.

</details>

### 23.2 · Variación

Animá solo las piernas con cuatro poses. Usá colores distintos para seguir cada pie.

<details>
<summary>Ver resolución 23.2</summary>

Usá contacto derecho, paso del izquierdo, contacto izquierdo y paso del derecho. Alterná rojo y azul en las piernas. El pie libre adelanta al de apoyo mientras la suela plantada retrocede.

</details>

### 23.3 · Comparación

Sumá los brazos en oposición a las piernas. Conservá del mismo lado la bolsa al intercambiar apoyos.

<details>
<summary>Ver resolución 23.3</summary>

Si avanza la pierna derecha, adelantá el brazo izquierdo. Conservá anclada la correa al hombro elegido. Reflejar el torso entero trasladaría el bolso al otro costado cada medio ciclo.

</details>

### 23.4 · Aplicación

Desplazá el fondo dos píxeles por cuadro hacia atrás. Mirá si un pie plantado acompaña una junta del piso.

<details>
<summary>Ver resolución 23.4</summary>

Seguí una marca con x = 15, 13, 11, 9 y 7 en los primeros cinco cuadros. Si la suela parte de 15 y acompaña esos valores, coincide al muestrear cada pose.

</details>

### 23.5 · Entrega

Entregá el ciclo de ocho cuadros, una tira de poses y la velocidad de prueba que minimiza el deslizamiento.

<details>
<summary>Ver resolución 23.5</summary>

Ocho cuadros de 24×24 forman 192×24. Con 100 ms cada uno hay diez poses por segundo. Dos píxeles por pose equivalen a 20 px/s y 16 px por ciclo.

</details>

## Revisión · 30 min

Si el pie salta al cerrar el ciclo, compará 8 con 1. Si ambos pies se confunden, cambiá el valor de la pierna lejana antes de separar más el paso.

**Control** · ¿Se reconoce qué pie apoya incluso congelando la animación a mitad de ciclo?

**Para tu carpeta de la materia** · Ciclos y acción con duraciones y prueba de desplazamiento.

## Prácticos de profundización

- [T33 · La baldosa de calibración](../ejercicios/consignas/animacion/ej3.md) · 35 min · [Resolución](../ejercicios/resultados/animacion/ej3/README.md)

[Probar el recorrido en Godot](../godot/README.md) · [Video de la materia](../videos/PA08.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 22](clase-22.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [24 →](clase-24.md)
