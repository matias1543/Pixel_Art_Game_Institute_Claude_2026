# 48 · Un encuentro que se pueda leer

[PA17 · Proyecto integrador](../contenido/trabajo-integrador.md) · Avanzado  /  Proyecto final · Práctica · 3 h

## ¿Se ve venir el peligro mientras pasan otras cosas?

**Pixel Logic** · pp. 109–113, 208–211, 222–226, 235–236 · [Legibilidad](../contenido/capitulos/04.md) · [Subpíxel](../contenido/capitulos/08.md) · [Animación](../contenido/capitulos/09.md)

Pág. 235   /   Mirá qué movimiento del fondo podría distraer durante un aviso importante.

La atención del jugador es limitada. Si el fondo, la recompensa y los enemigos parpadean a la vez, compiten por ella. Ensayá primero un encuentro con figuras planas, luego incorporá efectos de a uno. Usá el momento de mayor superposición como prueba de lectura.

![Buscá al enemigo antes, durante y después del destello. ¿Dónde moverías el efecto si ocultara la señal previa?](../assets/laminas/48.png)

Buscá al enemigo antes, durante y después del destello. ¿Dónde moverías el efecto si ocultara la señal previa?

[Tira PNG](../assets/tiras/48.png) · 3 celdas de 96×54 px

## Demostración y lectura · 45 min

1. En una zona segura presentá una criatura de papel y un sello saltarín. Asigná a cada uno una pausa y una anticipación distintas. Probá sus ciclos por separado.
2. Añadí interacción con puerta, paquete y carta. Dispará los efectos de contacto, polvo, derrota y recolección desde el evento correspondiente.
3. Colocá tres planos de fondo y sumá HUD y pausa. Grabá una pasada con ambos enemigos simultáneos y mirala sin sonido.

## Práctica · 105 min

Guardá tu versión A antes de abrir cada respuesta. Las soluciones de dibujo muestran una manera de resolver la consigna. Conservá tu decisión si supera la misma prueba.

### 48.1 · Primer intento

Hacé para cada enemigo poses de reposo, movimiento, ataque y muerte. Compará las dos preparaciones en silueta.

<details>
<summary>Ver resolución 48.1</summary>

Una grapadora se comprime antes de saltar. Una pila de papel se inclina antes de deslizarse. Documentá para cada una espera, desplazamiento, preparación y acción dentro del ataque, y una salida que deje claro que ya no actúa.

</details>

### 48.2 · Variación

Señalá en una tira el último cuadro seguro y el primero activo. Alineá el efecto con ese cambio.

<details>
<summary>Ver resolución 48.2</summary>

Si el contacto ocurre en el cuarto cuadro, el tercero puede ser el último seguro. Iniciá el destello en el cuarto. Con cuadros de 80 ms ese instante corresponde a 240 ms desde el inicio.

</details>

### 48.3 · Comparación

Probá una recogida delante de cada plano del fondo. Reducí el área brillante hasta que siga viéndose la amenaza.

<details>
<summary>Ver resolución 48.3</summary>

Compará el mismo instante de recogida contra cielo, edificio y poste. Abrí el centro del destello y desplazá fragmentos hacia afuera. Conservá el contorno del enemigo visible en su fase de aviso.

</details>

### 48.4 · Aplicación

Abrí y cerrá la pausa durante el encuentro. Verificá jerarquía del menú, texto, íconos y continuidad al volver.

<details>
<summary>Ver resolución 48.4</summary>

Tomá una captura al pausar y otra al reanudar. Revisá la posición de cada pie y el cuadro activo. El menú debe diferenciar la opción elegida también en gris y no disparar una acción al cerrarse.

</details>

### 48.5 · Entrega

Presentá la sala con dos enemigos completos, objetos interactivos, cuatro efectos, tres capas de fondo y la interfaz funcionando.

<details>
<summary>Ver resolución 48.5</summary>

Mostrá una toma con ambos avisos, una interacción, una recogida, polvo, impacto y desaparición. Hacé un paneo que revele tres velocidades y abrí la pausa. Si falta evidencia, grabá un segundo plano del mismo tramo.

</details>

## Revisión · 30 min

Si el aviso se pierde detrás del polvo, desplazá primero el origen del efecto hacia el piso y acortá su cola. Volvé a probar antes de modificar al enemigo.

**Control** · ¿Puede alguien reconocer las dos conductas por la preparación sin que le digas cuál es cuál?

**Para tu carpeta de la materia** · Nivel jugable, video de 60 a 120 segundos y defensa.

[Portfolio y empleo](../portfolio/README.md) · [Once controles del proyecto](../contenido/trabajo-integrador.md) · [Video de la materia](../videos/PA17.mp4) · [Bitácora](../plantillas/registro-progreso.md)

---

[← 47](clase-47.md) · [Índice](README.md) · [Evaluación](../contenido/evaluacion.md) · [Entregas](../ENTREGAS.md) · [49 →](clase-49.md)
