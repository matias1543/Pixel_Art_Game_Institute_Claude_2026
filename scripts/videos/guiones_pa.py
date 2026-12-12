"""Guiones de los videos de la carrera de Pixel Art (uno por materia)."""

def G(codigo, archivo, chip, titulo, escenas):
    return dict(codigo=codigo, archivo=archivo, chip=chip, titulo=titulo,
                escenas=[dict(tipo="portada", titulo=titulo, frases=escenas[0])] + escenas[1:])


A = "assets/"
R = "ejercicios/resultados/"

GUIONES = [
G("PA01", "PA01_fundamentos_de_dibujo.mp4", "Fundamentos de dibujo", "Fundamentos\nde dibujo", [
    ["¡Hola! Soy Pixi. Antes de poner un solo píxel, vamos a dibujar.",
     "En pixel art, casi todos los problemas de un sprite son problemas de dibujo."],
    dict(tipo="puntos", titulo="Ver antes de dibujar", frases=[
        "El primer paso es aprender a mirar.",
        "Buscá las formas grandes antes que los detalles.",
        "Fijate en las proporciones: cuántas cabezas mide un cuerpo, cuánto ocupa cada parte.",
        "Y entrecerrá los ojos para ver solo las manchas de luz y de sombra."],
        items=["Formas grandes primero", "Proporciones", "Luz y sombra entrecerrando los ojos"]),
    dict(tipo="imagen", titulo="Forma y silueta", img=R + "fundamentos/ej1/siluetas_formas.png", frases=[
        "Las formas transmiten carácter.",
        "Los círculos se sienten amigables, los cuadrados firmes, y los triángulos peligrosos.",
        "Si un personaje se reconoce solo por su silueta, ya tenés medio diseño resuelto."]),
    dict(tipo="imagen", titulo="Volumen, luz y sombra", img=R + "fundamentos/ej3/formas_iluminadas.png", frases=[
        "Con una sola fuente de luz, cada cara de un objeto recibe un valor distinto.",
        "La cara que mira a la luz es la más clara, y la que le da la espalda, la más oscura.",
        "La sombra proyectada apoya al objeto en el piso."]),
    dict(tipo="imagen", titulo="El valor separa", img=R + "fundamentos/ej4/estudio_valor.png", frases=[
        "El valor es qué tan claro u oscuro es un color.",
        "Un personaje se lee porque su valor contrasta con el fondo, no por su color.",
        "Un buen truco: mirá tu dibujo en blanco y negro."]),
    dict(tipo="puntos", titulo="Diseño visual", frases=[
        "Cuatro ideas para diseñar mejor.",
        "Claridad antes que detalle.",
        "Jerarquía: qué se ve primero, segundo y tercero.",
        "Ritmo, repitiendo con variación.",
        "Y coherencia: la misma luz y el mismo nivel de detalle en todo el juego."],
        items=["Claridad > detalle", "Jerarquía", "Ritmo con variación", "Coherencia"]),
    dict(tipo="cierre", titulo="Para llevarte", items=["Mirar antes de dibujar", "Silueta legible", "Una sola luz", "Valor que contrasta"], frases=[
        "Repasemos: mirar antes de dibujar, silueta legible, una sola luz y valor que contrasta.",
        "Ahora hacé el sketchbook de la materia, un ratito todos los días. ¡Nos vemos!"]),
]),

G("PA03", "PA03_herramientas.mp4", "Herramientas", "Herramientas", [
    ["¡Hola! Hoy armamos tu taller de pixel art.",
     "La herramienta no define al artista, pero conocerla bien te ahorra horas."],
    dict(tipo="puntos", titulo="Las cuatro herramientas mínimas", frases=[
        "Cualquier programa sirve si tiene estas cuatro, sin suavizado.",
        "El lápiz de un píxel.",
        "El cuentagotas, para tomar colores de la imagen.",
        "La goma.",
        "Y el balde. Ojo con los huecos en el contorno, porque se llena todo el lienzo."],
        items=["Lápiz de 1 px", "Cuentagotas", "Goma", "Balde (¡cuidado con los huecos!)"]),
    dict(tipo="puntos", titulo="¿Qué programa uso?", frases=[
        "Aseprite es el estándar: animación, capas, paletas y tilemaps.",
        "Si querés algo gratis, Pixelorama o LibreSprite.",
        "Y para armar niveles con tiles, Tiled o LDtk."],
        items=["Aseprite", "Pixelorama · LibreSprite", "Tiled · LDtk (niveles)"], desde=0),
    dict(tipo="imagen", titulo="Pixel perfect", img=A + "lineas/pixel_perfect.png", frases=[
        "Activá la opción pixel perfect del lápiz.",
        "Elimina los píxeles dobles en las esquinas de los trazos a mano alzada."]),
    dict(tipo="puntos", titulo="Siempre a tamaño real", frases=[
        "Mientras trabajás con mucho zoom, dejá abierta una vista previa al cien por ciento.",
        "Es como lo va a ver el jugador.",
        "Con zoom, los errores se esconden o se exageran."],
        items=["Vista previa al 100 %", "Así lo ve el jugador"], desde=0),
    dict(tipo="puntos", titulo="Capas, frames y tags", frases=[
        "Las capas separan boceto, contorno, color y efectos.",
        "Los frames son los cuadros de una animación, y cada uno tiene su duración en milisegundos.",
        "Y los tags nombran animaciones como caminar o atacar, para exportarlas al motor."],
        items=["Capas", "Frames con duración en ms", "Tags: idle, walk, attack"], desde=0),
    dict(tipo="cierre", titulo="Para llevarte", items=["Cuatro herramientas sin suavizado", "Pixel perfect activado", "Vista previa al 100 %"], frases=[
        "Repasemos: cuatro herramientas sin suavizado, pixel perfect activado y vista previa al cien por ciento.",
        "Ahora configurá tu programa con los ejercicios de la materia. ¡Nos vemos!"]),
]),

G("PA04", "PA04_lineas_y_formas.mp4", "Líneas y formas", "Líneas y formas", [
    ["¡Hola! Hoy aprendemos a dibujar líneas y curvas limpias.",
     "Parece fácil, pero en pixel art cada escalón cuenta."],
    dict(tipo="imagen", titulo="Jaggies", img=A + "lineas/jaggies.png", frases=[
        "Los jaggies son escalones irregulares que hacen que una línea se vea rota.",
        "Una línea limpia repite siempre el mismo patrón de escalones: uno, uno, uno, o dos, dos, dos.",
        "Si mezclás escalones de tres, de uno y de dos, la línea tiembla."]),
    dict(tipo="imagen", titulo="Curvas", img=A + "lineas/curvas.png", frases=[
        "Una curva limpia tiene escalones que crecen o se achican de a poco.",
        "Por ejemplo, cuatro, dos, uno, uno, dos, cuatro.",
        "Si salta de cuatro a uno y vuelve a tres, aparece una abolladura."]),
    dict(tipo="imagen", titulo="Cinco familias de contorno", img=A + "lineas/contornos_fondo_oscuro.png", alto=420, frases=[
        "El contorno separa al sprite del fondo.",
        "Puede no tener contorno, tener negro adentro y afuera, negro solo afuera, contorno de color, o contorno selectivo.",
        "El selectivo se aclara del lado de la luz: queda hermoso sobre fondos oscuros, pero se pierde en fondos claros."]),
    dict(tipo="imagen", titulo="Limpiar un contorno", img=R + "lineas/ej4/limpieza.png", frases=[
        "Al limpiar, buscá tres cosas.",
        "Píxeles dobles en las diagonales, espigas que sobresalen, y píxeles huérfanos sueltos.",
        "Un truco: imaginá una curva vectorial encima, y corregí los píxeles que se alejan."]),
    dict(tipo="puntos", titulo="Formas, no trazos", frases=[
        "El pixel art se lee por grupos de píxeles del mismo color, que llamamos clusters.",
        "Cada cluster tiene que tener una forma con intención.",
        "Y cuidado con las líneas perezosas: si una línea no describe nada, sobra."],
        items=["Se lee por clusters", "Formas con intención", "Sin líneas perezosas"], desde=0),
    dict(tipo="cierre", titulo="Para llevarte", items=["Escalones constantes", "Curvas progresivas", "Contorno según el fondo"], frases=[
        "Repasemos: escalones constantes, curvas progresivas y un contorno elegido según el fondo.",
        "Ahora practicá con los ejercicios de líneas. ¡Nos vemos!"]),
]),

G("PA05", "PA05_color_y_paletas.mp4", "Color y paletas", "Color y paletas", [
    ["¡Hola! Hoy hablamos de color, el tema más divertido y más traicionero.",
     "Vas a aprender a armar rampas y paletas que trabajen para el juego."],
    dict(tipo="imagen", titulo="Rampas con hue shift", img=A + "color/rampa_hue_shift.png", frases=[
        "Una rampa es una fila de colores de oscuro a claro para sombrear un material.",
        "Si solo cambia el valor, queda apagada.",
        "Con hue shift, las sombras van hacia tonos fríos y las luces hacia tonos cálidos."]),
    dict(tipo="imagen", titulo="Saturación, no solo tono", img=A + "color/saturacion_rampas.png", frases=[
        "La saturación también se mueve.",
        "Lo más común es tenerla alta en los medios tonos.",
        "Pero también podés tener luces vivas y sombras apagadas, o al revés. Probá y compará."]),
    dict(tipo="imagen", titulo="Negros con intención", img=A + "color/negros_y_grises.png", frases=[
        "El negro puro casi nunca hace falta.",
        "Un violeta o un azul muy oscuro funcionan como negro y combinan mejor.",
        "Y los grises son camaleones: bajo una luz violeta, parecen violetas."]),
    dict(tipo="puntos", titulo="Paletas chicas", frases=[
        "Tres consejos para paletas chicas.",
        "En un sprite de dieciséis píxeles, dos o tres tonos por rampa alcanzan.",
        "Reutilizá colores entre materiales: la sombra del pelo puede ser la de la madera.",
        "Pero si dos objetos se tocan, que no compartan colores, porque se funden."],
        items=["2 o 3 tonos por rampa en sprites chicos", "Compartir colores entre rampas", "No compartir si se tocan"]),
    dict(tipo="imagen", titulo="El color cuenta el clima", img=R + "color/ej3/dia_tarde_noche.png", frases=[
        "La misma escena puede ser de día, de tarde o de noche, solo cambiando la paleta.",
        "Revisala en escala de grises: los valores tienen que seguir separando lo importante."]),
    dict(tipo="cierre", titulo="Para llevarte", items=["Hue shift en las rampas", "Negros con tinte", "Paleta chica y compartida"], frases=[
        "Repasemos: hue shift en las rampas, negros con tinte, y una paleta chica y compartida.",
        "Ahora probá reducir la paleta de la poción, en los ejercicios. ¡Nos vemos!"]),
]),

G("PA06", "PA06_luz_volumen_y_texturas.mp4", "Luz, volumen y texturas", "Luz, volumen\ny texturas", [
    ["¡Hola! Hoy le damos volumen a nuestros sprites.",
     "Vamos a hablar de luz, de anti-aliasing y de tramado."],
    dict(tipo="imagen", titulo="Pillow shading", img=A + "luz/pillow_shading.png", frases=[
        "Este es el error más común: el pillow shading.",
        "El oscuro rodea toda la forma y el claro queda en el centro, como una almohada.",
        "La solución es elegir de dónde viene la luz, y sombrear según hacia dónde mira cada cara."]),
    dict(tipo="imagen", titulo="Anti-aliasing: cuánto", img=A + "luz/aa_cantidad.png", frases=[
        "El anti-aliasing suaviza los escalones con colores intermedios.",
        "Como guía, el tramo de AA mide más o menos la mitad del escalón.",
        "Mejor quedarse corto: demasiado AA vuelve el dibujo borroso."]),
    dict(tipo="imagen", titulo="El AA cambia el grosor", img=A + "luz/aa_grosor.png", frases=[
        "Con el mismo ancho de un píxel, un AA oscuro hace que la línea parezca más gruesa.",
        "Y uno claro la hace parecer más fina. De acá nace el sub-píxel."]),
    dict(tipo="imagen", titulo="Bandas", img=A + "luz/bandas_contorno.png", frases=[
        "Cuando una fila de sombra copia exactamente los escalones del contorno, se ve una línea doble.",
        "Para arreglarlo, sacá o agregá un píxel para romper el paralelo."]),
    dict(tipo="imagen", titulo="Tramado", img=A + "luz/tramado_mas_patrones.png", frases=[
        "El tramado alterna dos colores para simular un tercero.",
        "Hay patrones de damas, de líneas, entrelazados, y estilizados que además son textura.",
        "Usalo en cielos y fondos grandes, y evitalo en sprites chicos y entre colores de mucho contraste."]),
    dict(tipo="cierre", titulo="Para llevarte", items=["Luz desde un lado", "AA justo", "Sin bandas", "Tramado con criterio"], frases=[
        "Repasemos: luz desde un lado, AA justo, sin bandas y tramado con criterio.",
        "Ahora hacé el cielo tramado de los ejercicios. ¡Nos vemos!"]),
]),

G("PA07", "PA07_sprites_y_personajes.mp4", "Sprites y personajes", "Sprites\ny personajes", [
    ["¡Hola! Hoy diseñamos personajes que se lean de un vistazo.",
     "En pocos píxeles, cada decisión pesa mucho."],
    dict(tipo="imagen", titulo="Silueta primero", img=A + "sprites/heroe_silueta.png", frases=[
        "Un buen sprite se reconoce solo por su silueta.",
        "Antes de detallar, rellená tu personaje de un solo color y preguntate si se entiende."]),
    dict(tipo="puntos", titulo="¿De qué tamaño?", frases=[
        "Para elegir el tamaño, preguntate cuál es la parte más chica que tiene que verse.",
        "¿Se ven las manos? ¿La boca se anima? ¿Importan las expresiones?",
        "Esa parte decide el tamaño mínimo. Lo que no entra, se sacrifica."],
        items=["La parte más chica que se tiene que ver", "Eso define el tamaño mínimo", "Lo que no entra, se sacrifica"], desde=0),
    dict(tipo="imagen", titulo="Un píxel cambia todo", img=A + "sprites/un_pixel_cambia.png", frases=[
        "Mirá estas cuatro caras: difieren en muy pocos píxeles.",
        "Dos brillos, una boca abierta, un ceño: y la expresión cambia por completo."]),
    dict(tipo="imagen", titulo="Tangentes", img=A + "sprites/tangentes.png", frases=[
        "Cuando dos partes se tocan, el ojo no sabe dónde termina una y empieza la otra.",
        "Dejá un píxel de aire, como el espacio entre las letras de una palabra."]),
    dict(tipo="puntos", titulo="Probá la legibilidad", frases=[
        "Cuatro maneras de probar si tu sprite se lee.",
        "Miralo siempre a tamaño real.",
        "Desenfocalo: si borroso se ve mal, hay que arreglarlo.",
        "Mostráselo a alguien sin decirle qué es.",
        "Y hacé varias versiones para comparar."],
        items=["Tamaño real", "Desenfocar", "Preguntar sin decir qué es", "Varias versiones"]),
    dict(tipo="cierre", titulo="Para llevarte", items=["Silueta clara", "Tamaño según lo que importa", "Aire entre las partes"], frases=[
        "Repasemos: silueta clara, tamaño según lo que importa, y aire entre las partes.",
        "Ahora hacé la prueba de legibilidad de los ejercicios. ¡Nos vemos!"]),
]),

G("PA08", "PA08_animacion.mp4", "Animación", "Animación", [
    ["¡Hola! Hoy le damos vida a los sprites.",
     "La animación es el estudio del movimiento, cuadro por cuadro."],
    dict(tipo="gif", titulo="Squash and stretch", img=A + "animacion/pelota_squash.gif", frases=[
        "El primer ejercicio de todo animador es la pelota que rebota.",
        "Al caer se estira, al tocar el piso se aplasta, y siempre conserva su volumen."]),
    dict(tipo="gif", titulo="Liviano o pesado", img=R + "animacion/ej1/liviana_vs_pesada.gif", frases=[
        "El timing cuenta el peso.",
        "Una pelota liviana rebota alto y muchas veces; una pesada, casi nada."]),
    dict(tipo="puntos", titulo="Tiempos", frases=[
        "Los programas piden la duración en milisegundos.",
        "A sesenta cuadros por segundo, animar en unos son diecisiete milisegundos por dibujo.",
        "En dos son treinta y tres, y en tres son cincuenta.",
        "Alargá las poses clave y acortá los intermedios."],
        items=["En unos ≈ 17 ms", "En dos ≈ 33 ms · en tres = 50 ms", "Claves largas, intermedios cortos"]),
    dict(tipo="gif", titulo="Sub-píxel", img=[A + "animacion/subpixel_sin.gif", A + "animacion/subpixel_con.gif"], frases=[
        "Un píxel no se puede partir, pero se puede fingir.",
        "Imaginá cada píxel como un vaso de agua: para moverte medio píxel, pasás la mitad del agua al vaso de al lado.",
        "A la izquierda, sin sub-píxel; a la derecha, con intermedios. Usá colores del sprite, y nunca en los ojos."]),
    dict(tipo="puntos", titulo="Cuatro formas de construir", frases=[
        "Hay cuatro formas de construir una animación.",
        "Con siluetas, para planificar movimientos grandes.",
        "Reciclando partes con la selección, y siempre limpiando después.",
        "Animando grande y achicando.",
        "O con línea, color y sombra, cuadro por cuadro."],
        items=["Siluetas", "Reciclaje + limpieza", "Tradicional (grande a chico)", "Arte de línea"]),
    dict(tipo="cierre", titulo="Para llevarte", items=["Squash and stretch", "Timing = peso", "Sub-píxel con cuidado"], frases=[
        "Repasemos: squash and stretch, el timing cuenta el peso, y sub-píxel con cuidado.",
        "Ahora animá el idle con sub-píxel de los ejercicios. ¡Nos vemos!"]),
]),

G("PA09", "PA09_efectos_visuales.mp4", "Efectos visuales", "Efectos\nvisuales", [
    ["¡Hola! Hoy hacemos explosiones. ¡Bum!",
     "Los efectos visuales comunican lo que pasa: un golpe, un poder, un peligro."],
    dict(tipo="puntos", titulo="Estructura de un efecto", frases=[
        "Casi todo efecto tiene tres partes.",
        "Un inicio corto, que concentra energía.",
        "Un pico, el cuadro más grande y brillante.",
        "Y una disipación, donde se rompe en partes chicas y se apaga."],
        items=["Inicio", "Pico", "Disipación"]),
    dict(tipo="gif", titulo="Una explosión", img=R + "vfx/ej3/explosion.gif", frases=[
        "Mirá esta explosión de doce cuadros.",
        "El pico es casi blanco, después aparecen el fuego y el humo, y al final quedan partículas que caen."]),
    dict(tipo="puntos", titulo="Efectos fundamentales", frases=[
        "Los efectos fundamentales son pocos.",
        "Impacto, polvo y explosión.",
        "Fuego, humo y agua.",
        "Magia, energía y rayos."],
        items=["Impacto · polvo · explosión", "Fuego · humo · agua", "Magia · energía · rayos"]),
    dict(tipo="puntos", titulo="El motor ayuda", frases=[
        "El motor del juego completa el efecto.",
        "Con partículas hechas de sprites de pixel art.",
        "Con shaders, como el destello blanco al recibir daño.",
        "Y con screen shake y hit stop, que no son arte, pero hacen sentir el golpe."],
        items=["Partículas", "Shaders: flash de daño", "Screen shake y hit stop"]),
    dict(tipo="cierre", titulo="Para llevarte", items=["Inicio, pico, disipación", "El pico es el más brillante", "El motor completa el efecto"], frases=[
        "Repasemos: inicio, pico y disipación; el pico es el más brillante; y el motor completa el efecto.",
        "Ahora animá tu propia explosión. ¡Nos vemos!"]),
]),

G("PA10", "PA10_tilesets_y_entornos.mp4", "Tilesets y entornos", "Tilesets\ny entornos", [
    ["¡Hola! Hoy construimos mundos con piezas que se repiten.",
     "Un tileset es un juego de baldosas con las que se arma un nivel entero."],
    dict(tipo="imagen", titulo="Tiles sin costuras", img=R + "tiles/ej1/pasto_repetible.png", frases=[
        "Un buen tile se repite sin que se note dónde empieza y termina.",
        "El truco es desplazarlo la mitad, arreglar la costura del medio, y agregar variaciones."]),
    dict(tipo="imagen", titulo="Plataforma básica", img=A + "tiles/plataforma_3x3.png", frases=[
        "Con un bloque de tres por tres tenés esquinas, bordes y centro.",
        "Es la base de casi cualquier plataforma."]),
    dict(tipo="imagen", titulo="Autotiling", img=A + "tiles/autotile_2corner_16.png", frases=[
        "El autotiling elige el tile correcto según los vecinos.",
        "Con dieciséis tiles de esquinas resolvés la transición entre dos terrenos, como pasto y tierra."]),
    dict(tipo="puntos", titulo="Capas y paralaje", frases=[
        "Un escenario se arma por capas.",
        "El fondo lejano, desaturado y sin contorno.",
        "La capa de juego, con el máximo contraste.",
        "Y el paralaje: lo cercano se mueve rápido y lo lejano, despacio."],
        items=["Fondo lejano: desaturado", "Capa de juego: máximo contraste", "Paralaje: cerca rápido, lejos lento"]),
    dict(tipo="cierre", titulo="Para llevarte", items=["Tiles sin costuras", "Autotiling", "Capas con contraste"], frases=[
        "Repasemos: tiles sin costuras, autotiling, y capas con el contraste en lo jugable.",
        "Ahora armá tu tileset en los ejercicios. ¡Nos vemos!"]),
]),

G("PA11", "PA11_perspectivas.mp4", "Perspectivas y proyecciones", "Perspectivas", [
    ["¡Hola! Hoy cambiamos el punto de vista.",
     "En la mayoría de los juegos 2D no hay perspectiva real: hay proyecciones que fingen profundidad."],
    dict(tipo="puntos", titulo="Las vistas más comunes", frases=[
        "Tres familias de vistas.",
        "La lateral, típica de los juegos de plataformas.",
        "La vista desde arriba, que puede mostrar más frente o más tapa de los objetos.",
        "Y las paralelas: isométrica, dimétrica y oblicua."],
        items=["Lateral", "Desde arriba (más frente o más tapa)", "Paralelas: iso, dimétrica, oblicua"]),
    dict(tipo="imagen", titulo="La línea 2:1", img=A + "perspectiva/linea_2_1.png", frases=[
        "La isométrica de los juegos usa la línea dos a uno.",
        "Dos píxeles hacia el costado, uno hacia arriba: queda limpia y fácil de repetir."]),
    dict(tipo="imagen", titulo="Primitivas", img=A + "perspectiva/primitivas_iso.png", frases=[
        "Casi todo se arma con cubos, cilindros, pirámides y conos.",
        "Un cilindro es un barril; una pirámide, un techo; un cono, una torre."]),
    dict(tipo="imagen", titulo="Baldosas sin cruces", img=A + "perspectiva/baldosas_iso.png", frases=[
        "Si dibujás las baldosas con línea, donde se cruzan queda una línea doble.",
        "Dibujalas como formas que alternan color, y queda limpio."]),
    dict(tipo="puntos", titulo="El problema de la pared sur", frases=[
        "Un truco de las mazmorras vistas desde arriba.",
        "Cerca de la pared sur, los personajes parecen acostados.",
        "Por eso muchos juegos no la dibujan: es una cuarta pared invisible."],
        items=["Cerca de la pared sur, todo se ve raro", "Solución: no dibujarla"]),
    dict(tipo="cierre", titulo="Para llevarte", items=["Elegí la vista según el juego", "Línea 2:1", "Construí con primitivas"], frases=[
        "Repasemos: elegí la vista según el juego, usá la línea dos a uno y construí con primitivas.",
        "Ahora pasá un cofre al isométrico en los ejercicios. ¡Nos vemos!"]),
]),

G("PA12", "PA12_interfaz_y_tipografia.mp4", "Interfaz y tipografía pixel", "Interfaz\ny tipografía", [
    ["¡Hola! Hoy diseñamos la interfaz: menús, barras de vida y textos.",
     "La interfaz tiene que informar rápido sin tapar el juego."],
    dict(tipo="imagen", titulo="Paneles 9-slice", img=R + "ui/ej2/panel_nine_slice.png", frases=[
        "Un panel 9-slice se divide en nueve partes.",
        "Las esquinas no se deforman, y los bordes y el centro se repiten.",
        "Así, el mismo panel sirve para una caja chica o para un menú entero."]),
    dict(tipo="puntos", titulo="Íconos", frases=[
        "Los íconos se leen por silueta y por color.",
        "Mantené el mismo tamaño, el mismo contorno y la misma luz en todos.",
        "Y probalos a tamaño real, uno al lado del otro."],
        items=["Silueta y color", "Mismo estilo en todos", "Probar a tamaño real"], desde=0),
    dict(tipo="puntos", titulo="Tipografía pixel", frases=[
        "Una fuente pixel tiene que incluir todas las letras del español.",
        "Las tildes, la eñe, y los signos de apertura.",
        "Probala con textos reales, y con letras que se confunden: ele, i mayúscula y uno; o y cero."],
        items=["Español completo: á é í ó ú ü ñ ¿ ¡", "Textos reales", "l · I · 1 y O · 0"], desde=0),
    dict(tipo="cierre", titulo="Para llevarte", items=["9-slice para paneles", "Íconos coherentes", "Fuente con el español completo"], frases=[
        "Repasemos: 9-slice para los paneles, íconos coherentes, y una fuente con el español completo.",
        "Ahora diseñá tu interfaz en los ejercicios. ¡Nos vemos!"]),
]),

G("PA13", "PA13_integracion_en_motores.mp4", "Integración en motores", "Integración\nen motores", [
    ["¡Hola! Hoy llevamos nuestro pixel art al motor del juego.",
     "Si se configura mal, el mejor sprite se ve borroso o tiembla."],
    dict(tipo="puntos", titulo="Tres reglas de oro", frases=[
        "Tres reglas para cualquier motor.",
        "Filtro por vecino más cercano: nada de suavizado.",
        "Sin compresión, para que no aparezcan colores raros.",
        "Y escala entera para toda la pantalla."],
        items=["Filtro: vecino más cercano", "Sin compresión", "Escala entera"]),
    dict(tipo="imagen", titulo="Por qué escala entera", img=A + "motores/escalado.png", frases=[
        "Con escala entera, cada píxel ocupa lo mismo.",
        "Con escala no entera, algunos píxeles son más anchos; y con filtro, todo se ve borroso."]),
    dict(tipo="puntos", titulo="En Unity y en Godot", frases=[
        "En Unity, configurá los pixels per unit igual al tamaño del tile, y usá la Pixel Perfect Camera.",
        "En Godot, poné el filtro de texturas en nearest, el estiramiento en viewport y la escala en entera.",
        "En los dos podés importar directo desde Aseprite."],
        items=["Unity: PPU = tamaño del tile + Pixel Perfect Camera", "Godot: Nearest + viewport + escala entera", "Importar desde Aseprite"], desde=0),
    dict(tipo="puntos", titulo="Por qué tiembla un sprite", frases=[
        "Si un sprite tiembla al moverse, casi siempre es porque la cámara o el sprite quedan entre dos píxeles.",
        "La solución es redondear las posiciones a píxeles enteros al dibujar.",
        "Y evitar rotar y escalar en tiempo real, porque rompe la grilla."],
        items=["Posiciones entre píxeles", "Redondear al dibujar", "Evitar rotar y escalar en tiempo real"], desde=0),
    dict(tipo="cierre", titulo="Para llevarte", items=["Vecino más cercano", "Escala entera", "Posiciones redondeadas"], frases=[
        "Repasemos: vecino más cercano, escala entera y posiciones redondeadas.",
        "Ahora llevá tu personaje al motor en los ejercicios. ¡Nos vemos!"]),
]),

G("PA14", "PA14_produccion_y_pipeline.mp4", "Producción y pipeline", "Producción\ny pipeline", [
    ["¡Hola! Hoy hablamos de cómo se trabaja en equipo, sin perder archivos ni estilo.",
     "Un buen pipeline es aburrido, y eso es buenísimo."],
    dict(tipo="puntos", titulo="La guía de estilo", frases=[
        "La guía de estilo, o art bible, es la ley del arte del juego.",
        "Define la paleta, la resolución, el tipo de contorno y la luz.",
        "Así, todos los artistas dibujan como si fueran uno."],
        items=["Paleta y resolución", "Contorno y luz", "Ejemplos de sí y de no"], desde=0),
    dict(tipo="puntos", titulo="Nombres y carpetas", frases=[
        "Los archivos necesitan nombres que se entiendan: categoría, nombre y variante.",
        "En minúsculas, sin espacios ni acentos.",
        "Y los archivos fuente separados de los exportados que usa el motor."],
        items=["categoria_nombre_variante", "Minúsculas, sin espacios ni acentos", "Fuentes separados de exportados"], desde=0),
    dict(tipo="puntos", titulo="Automatizar", frases=[
        "Lo que se repite, se automatiza.",
        "Aseprite se puede usar desde la línea de comandos para exportar todo un proyecto.",
        "Y con scripts en Lua podés generar rampas o renombrar capas."],
        items=["Exportar por línea de comandos", "Scripts en Lua"], desde=0),
    dict(tipo="puntos", titulo="Estimar el tiempo", frases=[
        "Estimar es multiplicar.",
        "Si un personaje tiene cinco animaciones de seis cuadros, son treinta cuadros.",
        "A media hora por cuadro, son quince horas, más un margen para corregir."],
        items=["5 animaciones × 6 cuadros = 30", "30 × 0,5 h = 15 h", "+ margen para corregir"], desde=0),
    dict(tipo="cierre", titulo="Para llevarte", items=["Guía de estilo", "Nombres claros", "Automatizar lo repetido"], frases=[
        "Repasemos: guía de estilo, nombres claros, y automatizar lo repetido.",
        "Ahora armá tu pipeline en los ejercicios. ¡Nos vemos!"]),
]),

G("PA15", "PA15_especialidades.mp4", "Especialidades y estilos avanzados", "Especialidades", [
    ["¡Hola! Hoy exploramos caminos avanzados del pixel art.",
     "Retratos, ilustración, hi-bit, ayuda del 3D y restricciones reales de hardware."],
    dict(tipo="puntos", titulo="Retratos e ilustración", frases=[
        "Los retratos muestran emociones de cerca, en los diálogos.",
        "Se hace una base, y las expresiones cambian solo ojos, cejas y boca.",
        "La ilustración en pixel art cuida la composición como un cuadro."],
        items=["Retratos con expresiones", "Base + ojos, cejas, boca", "Ilustración con composición"], desde=0),
    dict(tipo="puntos", titulo="Hi-bit y 3D", frases=[
        "El hi-bit es pixel art moderno: muchos colores, luces y partículas.",
        "Algunos estudios renderizan modelos 3D en baja resolución, y después los limpian a mano.",
        "Sin la limpieza, no es pixel art."],
        items=["Hi-bit: muchos colores y luces", "Render 3D en baja resolución", "Siempre limpiar a mano"], desde=0),
    dict(tipo="puntos", titulo="Restricciones reales", frases=[
        "Otro desafío es respetar las reglas de una consola vieja.",
        "Por ejemplo, tres colores más el transparente por sprite.",
        "Las restricciones obligan a decidir, y eso entrena muchísimo."],
        items=["Reglas de hardware reales", "3 colores + transparente", "Restricción = decisiones"], desde=0),
    dict(tipo="cierre", titulo="Para llevarte", items=["Retratos expresivos", "El 3D ayuda, la limpieza decide", "Restricciones como entrenamiento"], frases=[
        "Repasemos: retratos expresivos, el 3D ayuda pero la limpieza decide, y las restricciones entrenan.",
        "Elegí tu especialidad en los ejercicios. ¡Nos vemos!"]),
]),

G("PA16", "PA16_industria_y_portfolio.mp4", "Industria y portfolio", "Industria\ny portfolio", [
    ["¡Hola! Hoy hablamos de trabajar de esto.",
     "Roles, portfolio, game jams y trabajos por encargo."],
    dict(tipo="puntos", titulo="Roles", frases=[
        "En un equipo hay muchos roles de arte.",
        "Pixel artist, animación, entornos, personajes e interfaz.",
        "Y quienes coordinan: dirección de arte y arte técnico."],
        items=["Pixel artist · animación", "Entornos · personajes · interfaz", "Dirección de arte · arte técnico"], desde=0),
    dict(tipo="puntos", titulo="Portfolio", frases=[
        "En el portfolio, calidad antes que cantidad.",
        "Diez o quince piezas excelentes valen más que cincuenta regulares.",
        "Y mostrá el arte en contexto: dentro de un juego, animado y a tamaño real."],
        items=["Calidad > cantidad", "10 a 15 piezas excelentes", "Arte en contexto"], desde=0),
    dict(tipo="puntos", titulo="Encargos", frases=[
        "Para trabajar por encargo, primero un brief claro: qué, cuántos, de qué tamaño y para cuándo.",
        "Pedí un anticipo antes de empezar.",
        "Y poné por escrito cuántas rondas de correcciones incluye el precio."],
        items=["Brief claro", "Anticipo", "Rondas de corrección por escrito"], desde=0),
    dict(tipo="puntos", titulo="Game jams", frases=[
        "Las game jams son juegos hechos en pocos días.",
        "Son ideales para practicar, terminar proyectos y conocer gente.",
        "Y cada jam terminada es una pieza más para tu portfolio."],
        items=["Pocos días", "Practicar y terminar", "Pieza para el portfolio"], desde=0),
    dict(tipo="cierre", titulo="Para llevarte", items=["Portfolio con calidad", "Brief y contrato", "Jams para crecer"], frases=[
        "Repasemos: portfolio con calidad, brief y contrato, y game jams para crecer.",
        "Ahora armá tu portfolio en los ejercicios. ¡Nos vemos!"]),
]),

G("PA17", "PA17_proyecto_integrador.mp4", "Proyecto integrador", "Proyecto\nintegrador", [
    ["¡Hola! Llegamos al proyecto integrador: el arte de un juego, completo.",
     "Todo lo que aprendiste se junta en una sola entrega."],
    dict(tipo="puntos", titulo="Parte 1: el juego en una imagen", frases=[
        "Primero, un mockup: una captura falsa de cómo se vería el juego.",
        "Ahí se deciden la resolución, la paleta, el tamaño de los personajes y la interfaz.",
        "Si el mockup funciona, el estilo está definido."],
        items=["Mockup del juego", "Resolución, paleta y escala", "El estilo, definido"], desde=0),
    dict(tipo="puntos", titulo="Parte 2: vertical slice", frases=[
        "Después, un vertical slice: un pedacito del juego, terminado como si fuera el final.",
        "Personaje animado, tileset, efectos e interfaz, funcionando en el motor.",
        "Antes de entregar, revisá la lista de control."],
        items=["Un pedazo terminado", "Personaje, tiles, efectos, interfaz", "Lista de control"], desde=0),
    dict(tipo="puntos", titulo="Defensa y postmortem", frases=[
        "Al final, lo defendés ante el comité de profesores.",
        "Cada profesor da su evaluación, los problemas, los riesgos y sus recomendaciones.",
        "Y escribís un postmortem: qué salió bien, qué salió mal, y qué harías distinto."],
        items=["Defensa ante el comité", "Evaluación de cada profesor", "Postmortem"], desde=0),
    dict(tipo="cierre", titulo="Para llevarte", items=["Mockup primero", "Vertical slice terminado", "Aprender del postmortem"], frases=[
        "Repasemos: mockup primero, un vertical slice terminado, y aprender del postmortem.",
        "¡Mucha suerte con tu proyecto! Estoy orgulloso de vos. ¡Nos vemos!"]),
]),
]
