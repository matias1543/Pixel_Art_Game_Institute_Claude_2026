import math, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
from motor import *

PAL = {"O": C["tinta"], "R": C["rosa"], "D": C["rosa2"], "W": C["blanco"]}
CORAZON = [
    "..OOO...OOO..",
    ".ORRRO.ORRRO.",
    "ORWRRRORRRRRO",
    "ORWRRRRRRRRRO",
    "ORRRRRRRRRRDO",
    ".ORRRRRRRRDO.",
    "..ORRRRRRDO..",
    "...ORRRRDO...",
    "....ORRDO....",
    ".....ODO.....",
    "......O......",
]
CARITA = [
    "...OOOO...",
    ".OORRRROO.",
    "ORWRRRRRRO",
    "ORRORRORRO",
    "ORRORRORRO",
    "ODRRRRRRDO",
    "ORRRDDRRRO",
    ".ODRRRRDO.",
    "..OODDOO..",
    "....OO....",
]


def a_array(mapa, pal, fondo=None):
    h, w = len(mapa), len(mapa[0])
    a = np.zeros((h, w, 3), np.uint8)
    a[:] = fondo or C["crema"]
    for j, f in enumerate(mapa):
        for i, ch in enumerate(f):
            if ch != ".":
                a[j, i] = pal[ch]
    return a


def grilla(d, arr, x, y, celda, visibles=None, linea=True):
    h, w = arr.shape[:2]
    n = 0
    for j in range(h):
        for i in range(w):
            if visibles is not None and n >= visibles:
                return
            n += 1
            d.rectangle([x + i * celda, y + j * celda, x + (i + 1) * celda - 1, y + (j + 1) * celda - 1],
                        fill=tuple(int(v) for v in arr[j, i]))
    if linea:
        for i in range(w + 1):
            d.line([(x + i * celda, y), (x + i * celda, y + h * celda)], fill=(59, 42, 74, 60), width=2)
        for j in range(h + 1):
            d.line([(x, y + j * celda), (x + w * celda, y + j * celda)], fill=(59, 42, 74, 60), width=2)


def foto_achicada():
    big = np.zeros((440, 520, 3), np.float32)
    big[:] = C["crema"]
    yy, xx = np.mgrid[0:440, 0:520]
    xs, ys = (xx - 260) / 200, (220 - yy) / 200 + 0.25
    corazon = (xs ** 2 + ys ** 2 - 1) ** 3 - xs ** 2 * ys ** 3 < 0
    grad = (yy / 440.0)[..., None]
    col = np.array(C["rosa"], np.float32) * (1 - grad) + np.array(C["rosa2"], np.float32) * grad
    col += np.random.default_rng(3).normal(0, 14, big.shape)
    big[corazon] = col[corazon]
    big = cv2.GaussianBlur(big, (0, 0), 9)
    return np.clip(cv2.resize(big, (13, 11), interpolation=cv2.INTER_AREA), 0, 255).astype(np.uint8)


FOTO = foto_achicada()
HEART = a_array(CORAZON, PAL)
CARA = a_array(CARITA, PAL)


def etiqueta(d, xy, txt, ok=None, font=None, alpha=1.0):
    col = C["verde"] if ok is True else C["rojo"] if ok is False else C["tinta"]
    font = font or F_ETI
    A = int(255 * alpha)
    d.text(xy, txt, font=font, fill=col + (A,), anchor="mm", stroke_width=6, stroke_fill=C["blanco"] + (A,))
    if ok is not None:
        w = d.textlength(txt, font=font)
        cx, cy = xy[0] - w / 2 - 34, xy[1]
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=col + (A,), outline=C["blanco"] + (A,), width=4)
        if ok:
            d.line([(cx - 10, cy), (cx - 3, cy + 8), (cx + 11, cy - 9)], fill=C["blanco"] + (A,), width=6)
        else:
            d.line([(cx - 9, cy - 9), (cx + 9, cy + 9)], fill=C["blanco"] + (A,), width=6)
            d.line([(cx - 9, cy + 9), (cx + 9, cy - 9)], fill=C["blanco"] + (A,), width=6)


def titulo(d, txt, t, t0=0.0):
    a = ease((t - t0) / 0.4)
    if a <= 0:
        return
    y = 150 - 30 * (1 - a)
    d.text((FW / 2, y), txt, font=F_TIT, fill=C["tinta"] + (int(255 * a),), anchor="mm",
           stroke_width=8, stroke_fill=C["blanco"] + (int(255 * a),))


# ---------------- escenas ----------------
def e1(nat, t, st, dur):
    fondo(nat, t)
    d = ImageDraw.Draw(nat)
    for k, (x, y) in enumerate([(60, 40), (262, 50), (90, 110), (240, 118), (40, 80), (285, 92)]):
        destello(d, x, y, t * 4 + k)
    pixi(nat, 160, 128, t, wave=True)

    def hi(capa, d):
        s = pop(t, 0.2)
        if s:
            d.text((FW / 2, 330), "Introducción", font=F_GRANDE, fill=C["tinta"], anchor="mm", stroke_width=10, stroke_fill=C["blanco"])
            d.text((FW / 2, 470), "al pixel art", font=F_GRANDE, fill=C["rosa2"], anchor="mm", stroke_width=10, stroke_fill=C["blanco"])
        if t > st[1] - 0.2:
            etiqueta(d, (FW / 2, 600), "qué es · de dónde viene · cómo elegir la resolución", font=F_ETI)
    return hi


def e2(nat, t, st, dur):
    fondo(nat, t)
    pixi(nat, 300, 148, t, mood="contento" if t > st[1] else "feliz")

    def hi(capa, d):
        titulo(d, "¿Qué es el pixel art?", t)
        cel = 46
        x0, y0 = 190, 300
        n = contar(CORAZON)
        vis = int(clamp((t - 0.6) / max(1.0, st[1] - 0.6)) * n) if t < st[1] else n
        d.rectangle([x0 - 8, y0 - 8, x0 + 13 * cel + 8, y0 + 11 * cel + 8], fill=C["crema"] + (255,))
        # construir de a uno: recorrer el mapa en orden de lectura
        k = 0
        for j, f in enumerate(CORAZON):
            for i, ch in enumerate(f):
                if ch == ".":
                    continue
                if k < vis:
                    d.rectangle([x0 + i * cel, y0 + j * cel, x0 + (i + 1) * cel - 1, y0 + (j + 1) * cel - 1], fill=PAL[ch])
                k += 1
        for i in range(14):
            d.line([(x0 + i * cel, y0), (x0 + i * cel, y0 + 11 * cel)], fill=(59, 42, 74, 50), width=2)
        for j in range(12):
            d.line([(x0, y0 + j * cel), (x0 + 13 * cel, y0 + j * cel)], fill=(59, 42, 74, 50), width=2)
        if t > st[1]:
            etiqueta(d, (x0 + 13 * cel / 2, y0 - 50), "cada píxel, elegido", ok=True)
        if t > st[2]:
            a = ease((t - st[2]) / 0.4)
            x1 = 1070
            d.rectangle([x1 - 8, y0 - 8, x1 + 13 * cel + 8, y0 + 11 * cel + 8], fill=C["crema"] + (int(255 * a),))
            grilla(d, FOTO, x1, y0, cel)
            etiqueta(d, (x1 + 13 * cel / 2, y0 - 50), "foto achicada", ok=False)
    return hi


def e3(nat, t, st, dur):
    fondo(nat, t)
    d = ImageDraw.Draw(nat)
    cajas = [(20, 34, 155, 88), (165, 34, 300, 88), (20, 94, 155, 148), (165, 94, 300, 148)]
    for k, (x0, y0, x1, y1) in enumerate(cajas):
        if t > st[k + 1] - 0.1:
            caja(d, x0, y0, x1, y1, C["blanco"])
    # 1: resolución baja → mini escena de 24x16
    if t > st[1] - 0.1:
        for i in range(24):
            for j in range(16):
                col = C["cielo"] if j < 10 else C["menta2"] if j < 12 else C["menta"]
                d.point([(32 + i, 62 + j)], fill=col)
        d.rectangle([40, 66, 43, 69], fill=C["amarillo"])
        sprite(nat, [".OO.", "ORRO", "ORRO", ".OO."], PAL, 46, 68)
    # 2: paleta limitada
    if t > st[2] - 0.1:
        for k, col in enumerate([C["tinta"], C["rosa2"], C["rosa"], C["durazno"], C["crema"]]):
            caja(d, 176 + k * 12, 62, 186 + k * 12, 78, col)
    # 3: bordes nítidos (el desenfoque se dibuja en alta resolución)
    if t > st[3] - 0.1:
        d.rectangle([34, 118, 47, 131], fill=C["rosa2"])
    # 4: escala entera → el mismo sprite x1, x2, x3 (ilustrado en alta resolución)

    def hi(capa, d):
        titulo(d, "Cuatro rasgos", t)
        textos = ["Resolución baja y fija", "Paleta limitada", "Bordes nítidos", "Escala entera"]
        for k, (x0, y0, x1, y1) in enumerate(cajas):
            if t > st[k + 1] - 0.1:
                d.text((x0 * S + 40, y0 * S + 50), textos[k], font=F_ETI, fill=C["tinta"], anchor="lm")
        if t > st[3] - 0.1:
            # cuadrado borroso a la derecha del nítido
            parche = np.zeros((84, 84, 3), np.uint8)
            parche[:] = C["blanco"]
            parche[14:70, 14:70] = C["rosa2"]
            parche = cv2.GaussianBlur(parche, (0, 0), 7)
            capa.paste(Image.fromarray(parche).convert("RGBA"), (55 * S, 118 * S - 14))
            d.text((34 * S + 40, 143 * S - 8), "sí", font=F_CHI, fill=C["verde"], anchor="mm")
            d.text((55 * S + 42, 143 * S - 8), "no", font=F_CHI, fill=C["rojo"], anchor="mm")
        if t > st[4] - 0.1:
            x = 170 * S + 40
            for k, esc in enumerate((2, 3, 4)):
                big = cv2.resize(CARA, (10 * esc * 3, 10 * esc * 3), interpolation=cv2.INTER_NEAREST)
                capa.paste(Image.fromarray(big).convert("RGBA"), (x, 136 * S - big.shape[0]))
                d.text((x + big.shape[1] / 2, 136 * S + 26), f"×{esc}", font=F_CHI, fill=C["tinta"], anchor="mm")
                x += big.shape[1] + 30
    return hi


GB = [(15, 56, 15), (48, 98, 48), (139, 172, 15), (155, 188, 15)]


def pantalla(nat, x, y, tipo, t):
    d = ImageDraw.Draw(nat)
    caja(d, x - 2, y - 2, x + 53, y + 41, C["tinta"])
    if tipo == 0:   # 4 tonos verdes
        d.rectangle([x, y, x + 51, y + 39], fill=GB[3])
        d.rectangle([x, y + 30, x + 51, y + 39], fill=GB[1])
        d.rectangle([x, y + 28, x + 51, y + 29], fill=GB[2])
        sprite(nat, [".00.", "0110", "0110", ".00."], {"0": GB[0], "1": GB[2]}, x + 20, y + 24 - int(abs(math.sin(t * 4)) * 3))
        d.rectangle([x + 38, y + 6, x + 42, y + 10], fill=GB[2])
    elif tipo == 1:  # sprite de 3 colores + transparente
        d.rectangle([x, y, x + 51, y + 39], fill=(92, 148, 252))
        estrella = ["...a...", "..aba..", "aabbbaa", ".abcba.", "..bbb..", ".ab.ba.", "aa...aa"]
        sprite(nat, estrella, {"a": (200, 76, 12), "b": (252, 188, 60), "c": (255, 255, 255)}, x + 22, y + 14)
    elif tipo == 2:  # muchos colores
        for j in range(40):
            c0, c1 = np.array(C["lila"]), np.array(C["durazno"])
            col = tuple(int(v) for v in c0 * (1 - j / 39) + c1 * (j / 39))
            d.line([(x, y + j), (x + 51, y + j)], fill=col)
        d.rectangle([x, y + 32, x + 51, y + 39], fill=C["menta2"])
        pixi_mini = ["..OOOO..", ".ORRRRO.", "ORWRRRRO", "ORORRORO", "ORRRRRRO", "ODRRRRDO", ".ODDDDO.", "..OOOO.."]
        sprite(nat, pixi_mini, PAL, x + 22, y + 24)
    else:  # renacer indie
        d.rectangle([x, y, x + 51, y + 39], fill=C["crema"])
        sprite(nat, CORAZON, PAL, x + 19, y + 14)
        destello(d, x + 10, y + 10, t * 5)
        destello(d, x + 42, y + 30, t * 5 + 2)


def e4(nat, t, st, dur):
    fondo(nat, t)
    d = ImageDraw.Draw(nat)
    xs = [18, 92, 166, 240]
    if t > st[1] - 0.2:
        d.rectangle([20, 84, 300, 85], fill=C["tinta"])
    for k in range(4):
        if t > st[k + 1] - 0.15:
            pantalla(nat, xs[k] + 6, 38, k, t)
            d.rectangle([xs[k] + 30, 82, xs[k] + 33, 87], fill=C["rosa2"])

    def hi(capa, d):
        titulo(d, "Un poquito de historia", t)
        if t < st[1] - 0.2:
            etiqueta(d, (FW / 2, 450), "Cada píxel costaba memoria", font=F_TIT)
        eti = [("1989", "160×144", "4 tonos"), ("8 bits", "3 colores", "+ transparente"),
               ("16 bits", "miles de", "colores"), ("2008 en adelante", "renacer", "indie")]
        for k in range(4):
            if t > st[k + 1] - 0.15:
                cx = (xs[k] + 32) * S
                d.text((cx, 570), eti[k][0], font=F_ETI, fill=C["rosa2"], anchor="mm", stroke_width=6, stroke_fill=C["blanco"])
                d.text((cx, 630), eti[k][1], font=F_CHI, fill=C["tinta"], anchor="mm")
                d.text((cx, 672), eti[k][2], font=F_CHI, fill=C["tinta"], anchor="mm")
        if t > st[5] - 0.1:
            s = pop(t, st[5])
            d.rounded_rectangle([FW / 2 - 520, 730, FW / 2 + 520, 830], radius=30, fill=C["amarillo"], outline=C["tinta"], width=5)
            d.text((FW / 2, 780), "Hoy: una elección estética", font=F_TIT, fill=C["tinta"], anchor="mm")
    return hi


def escalados():
    entero = cv2.resize(cv2.resize(CARA, (40, 40), interpolation=cv2.INTER_NEAREST), (320, 320), interpolation=cv2.INTER_NEAREST)
    noent = cv2.resize(cv2.resize(CARA, (35, 35), interpolation=cv2.INTER_NEAREST), (315, 315), interpolation=cv2.INTER_NEAREST)
    suave = cv2.resize(CARA, (316, 316), interpolation=cv2.INTER_LINEAR)
    return [entero, noent, suave]


ESC = escalados()


def e5(nat, t, st, dur):
    fondo(nat, t)
    if t < st[1]:
        pixi(nat, 160, 130, t, mood="sorpresa")

    def hi(capa, d):
        titulo(d, "La resolución base", t)
        if t < st[1]:
            etiqueta(d, (FW / 2, 420), "la decisión más importante", font=F_TIT)
            return
        nombres = [("escala entera", True), ("escala no entera", False), ("suavizado", False)]
        for k in range(3):
            if t > st[k + 1] - 0.1 or (k == 0 and t > st[1]):
                x = 210 + k * 560
                capa.paste(Image.fromarray(ESC[k]).convert("RGBA"), (x, 330))
                etiqueta(d, (x + 160, 290), nombres[k][0], ok=nombres[k][1])
        if t > st[2]:
            # marcar dos columnas de distinto ancho
            x = 210 + 560
            d.rectangle([x + 0, 330, x + 27, 645], outline=C["rojo"], width=4)
            d.rectangle([x + 27, 330, x + 63, 645], outline=C["cielo2"], width=4)
    return hi


def e6(nat, t, st, dur):
    fondo(nat, t)
    pixi(nat, 296, 148, t, mood="contento" if t > st[3] else "feliz")

    def hi(capa, d):
        titulo(d, "Ejemplo resuelto", t)
        if t > st[0]:
            etiqueta(d, (FW / 2, 250), "plataformas · personajes de 16 px · pantalla 1080p", font=F_CHI)
        if t > st[1] - 0.1:
            g = ease((t - st[2]) / 2.5) if t > st[2] else 0
            w, h = 320 + (960 - 320) * g, 180 + (540 - 180) * g
            x0, y0 = 160, 330
            d.rectangle([x0, y0, x0 + w, y0 + h], fill=C["cielo"] + (255,), outline=C["tinta"], width=5)
            d.rectangle([x0, y0 + h * 0.8, x0 + w, y0 + h], fill=C["menta"] + (255,))
            d.text((x0 + 18, y0 + 14), "320×180" if g < 0.98 else "×6 = 1920×1080 (a escala)", font=F_CHI, fill=C["tinta"])
        if t > st[2] - 0.1:
            d.text((1260, 420), "1920 ÷ 320 = 6", font=F_ETI, fill=C["tinta"])
            d.text((1260, 490), "1080 ÷ 180 = 6", font=F_ETI, fill=C["tinta"])
        if t > st[3] - 0.1:
            etiqueta(d, (1480, 600), "×6 exacta, sin bordes", ok=True)
        if t > st[4] - 0.1:
            d.text((1260, 680), "4K: 3840 ÷ 320 = 12", font=F_ETI, fill=C["tinta"])
            etiqueta(d, (1480, 770), "también exacta", ok=True)
    return hi


def mundo(nat, x0, y0, gordo, t):
    d = ImageDraw.Draw(nat)
    caja(d, x0 - 2, y0 - 2, x0 + 131, y0 + 91, C["cielo"])
    k = 3 if gordo else 1

    def bloque(x, y, w, h, col):
        d.rectangle([x0 + x, y0 + y, x0 + x + w - 1, y0 + y + h - 1], fill=col)
    # nube
    nube = ["..XXXX...", ".XXXXXXX.", "XXXXXXXXX", ".XXXXXXX."]
    for j, f in enumerate(nube):
        for i, ch in enumerate(f):
            if ch == "X":
                bloque(12 + i * k, 10 + j * k, k, k, C["blanco"])
    # arbusto y piso
    arb = ["..XX..", ".XXXX.", "XXXXXX"]
    for j, f in enumerate(arb):
        for i, ch in enumerate(f):
            if ch == "X":
                bloque(84 + i * k, 70 - 3 * k + j * k, k, k, C["menta2"])
    bloque(0, 70, 130, 20, C["menta"])
    for i in range(0, 130, 2 * k):
        bloque(i, 70, k, k, C["menta2"])
    pm = ["..OOOO..", ".ORRRRO.", "ORWRRRRO", "ORORRORO", "ORRRRRRO", "ODRRRRDO", ".ODDDDO.", "..OOOO.."]
    sprite(nat, pm, PAL, x0 + 40, y0 + 62 - int(abs(math.sin(t * 4)) * 4))


def e7(nat, t, st, dur):
    fondo(nat, t)
    mundo(nat, 176, 48, False, t)
    if t > st[1] - 0.1:
        mundo(nat, 16, 48, True, t)

    def hi(capa, d):
        titulo(d, "Todo a la misma escala", t)
        etiqueta(d, (241 * S + 20, 245), "misma escala", ok=True)
        if t > st[1] - 0.1:
            etiqueta(d, (81 * S + 20, 245), "mixels", ok=False)
    return hi


def e8(nat, t, st, dur):
    fondo(nat, t)
    d = ImageDraw.Draw(nat)
    for k, (x, y) in enumerate([(40, 30), (280, 40), (30, 120), (290, 120)]):
        destello(d, x, y, t * 4 + k)
    pixi(nat, 160, 146, t, wave=t > st[2], mood="contento" if t > st[2] else "feliz")

    def hi(capa, d):
        titulo(d, "Para llevarte", t)
        items = ["Intención en cada píxel", "Paleta limitada", "Escala entera"]
        for k, it in enumerate(items):
            if t > st[0] + 0.8 + k * 0.9:
                x = 120 + k * 570
                d.rounded_rectangle([x, 300, x + 540, 420], radius=28, fill=[C["rosa"], C["menta"], C["cielo"]][k], outline=C["tinta"], width=5)
                d.text((x + 270, 360), it, font=F_ETI, fill=C["tinta"], anchor="mm")
        if t > st[1] - 0.1:
            etiqueta(d, (FW / 2, 500), "La resolución base sale del tamaño de los personajes", font=F_ETI)
        if t > st[2] + 1.5:
            d.text((FW / 2, 640), "¡Nos vemos!", font=F_GRANDE, fill=C["rosa2"], anchor="mm", stroke_width=10, stroke_fill=C["blanco"])
    return hi


ESCENAS = [
    Escena("e1", ["¡Hola! Soy Pixi, y hoy te acompaño en tu primera clase de pixel art.",
                  "Vamos a ver qué es, de dónde viene, y cómo se elige el tamaño de un juego."], e1),
    Escena("e2", ["El pixel art es una imagen construida píxel por píxel, decidiendo cada uno a propósito.",
                  "Mirá este corazón: cada cuadradito está ahí por una razón.",
                  "Ojo: una foto achicada no es pixel art. Tiene baja resolución, pero nadie eligió sus píxeles."], e2),
    Escena("e3", ["El pixel art tiene cuatro rasgos.",
                  "Una resolución baja y fija.",
                  "Una paleta limitada, con pocos colores elegidos.",
                  "Bordes nítidos, sin desenfoque.",
                  ("Y se agranda con escala entera: cada píxel se vuelve un cuadrado de 2×2, de 3×3, o más.",
                   "Y se agranda con escala entera: cada píxel se vuelve un cuadrado de dos por dos, de tres por tres, o más.")], e3),
    Escena("e4", ["Al principio, cada píxel costaba memoria, y el estilo nació de esas limitaciones.",
                  ("Las portátiles de 1989 mostraban 160 por 144 píxeles, con solo cuatro tonos.",
                   "Las portátiles de mil novecientos ochenta y nueve mostraban ciento sesenta por ciento cuarenta y cuatro píxeles, con solo cuatro tonos."),
                  ("En las consolas de 8 bits, cada sprite tenía tres colores más el transparente.",
                   "En las consolas de ocho bits, cada esprait tenía tres colores, más el transparente."),
                  ("Las de 16 bits sumaron miles de colores y sprites más grandes.",
                   "Las de dieciséis bits sumaron miles de colores, y espraits más grandes."),
                  ("Y desde 2008, los juegos independientes lo convirtieron en un lenguaje propio.",
                   "Y desde dos mil ocho, los juegos independientes lo convirtieron en un lenguaje propio."),
                  "Hoy es una elección estética, no una limitación."], e4),
    Escena("e5", ["Ahora, la decisión más importante del proyecto: la resolución base.",
                  "El juego se dibuja chiquito, y se agranda multiplicando por un número entero.",
                  "Si la escala no es entera, algunos píxeles quedan más anchos que otros.",
                  "Y si se suaviza, el dibujo se ve borroso."], e5),
    Escena("e6", [("Hagamos la cuenta para un juego de plataformas con personajes de 16 píxeles.",
                   "Hagamos la cuenta para un juego de plataformas, con personajes de dieciséis píxeles."),
                  ("Probamos 320 por 180.", "Probamos trescientos veinte por ciento ochenta."),
                  ("1920 dividido 320 da 6, y 1080 dividido 180, también 6.",
                   "Mil novecientos veinte, dividido trescientos veinte, da seis. Y mil ochenta, dividido ciento ochenta, también seis."),
                  ("Escala por 6 exacta, sin bordes negros.", "Escala por seis, exacta, sin bordes negros."),
                  ("Y en una pantalla 4K queda por 12: también exacta.",
                   "Y en una pantalla cuatro ka, queda por doce: también exacta.")], e6),
    Escena("e7", ["Última regla: todo el juego va a la misma escala.",
                  ("Si el personaje tiene píxeles chiquitos y el fondo píxeles gigantes, se rompe la coherencia. A eso se le dice mixels.",
                   "Si el personaje tiene píxeles chiquitos, y el fondo píxeles gigantes, se rompe la coherencia. A eso se le dice míxels.")], e7),
    Escena("e8", ["Repasemos: el pixel art es intención, paleta limitada y escala entera.",
                  "La resolución base se elige pensando en el tamaño de los personajes.",
                  "Ahora te toca a vos: hacé los ejercicios de la materia. ¡Nos vemos en la próxima!"], e8, cola=2.0),
]

if __name__ == "__main__":
    carpeta = "/home/claude/video/pa02"
    plan = preparar(ESCENAS, carpeta)
    if sys.argv[1:] == ["cuadros"]:
        import os
        os.makedirs(carpeta + "/cuadros", exist_ok=True)
        for k, p in enumerate(plan):
            t = p["marcas"][-1]["ini"] + 0.6
            frame_en(p, t).save(f"{carpeta}/cuadros/e{k+1}.png")
        print([round(p["dur"], 1) for p in plan], round(sum(p["dur"] for p in plan), 1))
    else:
        print(render(plan, carpeta, "/home/claude/video/PA02_introduccion_al_pixel_art.mp4", "PA02 · Introducción al pixel art"))
