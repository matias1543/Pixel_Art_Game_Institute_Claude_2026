# Laboratorio PA13 · Godot 4.3 o posterior

Importá project.godot desde el gestor de proyectos. Abrí laboratorio.tscn y ejecutá el proyecto con F5. La escena de estudio tiene un pasillo recto, un cadete, un sobre y una muestra ampliada. Podés inspeccionar cómo el script recorta los cuadros y crea el TileMapLayer desde el atlas de la clase 31. Para ver esos nodos mientras el juego corre, usá el árbol remoto del editor.

- Flechas izquierda y derecha mueven al cadete. A alterna la ida y vuelta automática.
- V alterna entre 20 y 40 px/s sin cambiar la frecuencia de la marcha. Mirá si la suela acompaña las marcas amarillas del borde.
- F alterna vecino más próximo y filtro lineal. Fijate sobre todo en el sobre grande de la derecha.
- R recupera el inicio. Para la primera prueba de escala usá el tamaño inicial de 960×540 y después 640×360.

Activá A y anotá en qué ajuste patina más el pie. A 10 cuadros por segundo, un cambio de 2 px por cuadro corresponde a 20 px/s. Si elegís 40 px/s, probá duplicar la frecuencia de caminar y volvé a mirar el apoyo. El laboratorio simplifica los pasos y el movimiento queda continuo entre poses discretas.

El sobre sirve de referencia de tamaño. Para completar PA13 construí tu propia habitación, agregá una escalera y volvé a importar tus gráficos. Para PA17 todavía hay que programar la interacción y el resto de la escena jugable.
