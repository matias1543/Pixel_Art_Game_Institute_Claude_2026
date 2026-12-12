"""Figuras del libro de clases (lecciones/img). Dibujos originales, a resolución nativa y ampliados.
Uso: python generar_imagenes_lecciones.py ..   (la raíz del repositorio)"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], os.path.join(sys.argv[1] if len(sys.argv) > 1 else "..", "assets")]
import generar_assets as G
import generar_imagenes_profundizacion as Pf
from PIL import Image, ImageDraw

RAIZ = os.path.dirname(G.OUT)
P = Pf.P
panel = Pf.panel
lienzo = Pf.lienzo
desde_mapa = Pf.desde_mapa
CLARO = (232, 228, 214)
TINTA = P["negro"]


def guardar(img, nombre):
    p = os.path.join(RAIZ, "lecciones", "img", nombre)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)


def guardar_gif(frames, dur, escala, nombre):
    p = os.path.join(RAIZ, "lecciones", "img", nombre)
    fr = [G.up(f, escala).convert("P", palette=Image.ADAPTIVE, colors=32) for f in frames]
    fr[0].save(p, save_all=True, append_images=fr[1:], duration=dur, loop=0, disposal=2)


# ------------------------------------------------------------------ clase 2: espacio negativo
def silla(mostrar_negativo):
    im = lienzo(30, 34, CLARO)
    d = ImageDraw.Draw(im)
    neg = P["celeste"] if mostrar_negativo else CLARO
    # respaldo y asiento
    d.rectangle([7, 2, 22, 3], fill=TINTA)
    d.rectangle([7, 2, 8, 30], fill=TINTA)
    d.rectangle([21, 2, 22, 30], fill=TINTA)
    for y in (8, 13):
        d.rectangle([9, y, 20, y], fill=TINTA)
    d.rectangle([4, 17, 25, 19], fill=TINTA)
    d.rectangle([4, 17, 5, 31], fill=TINTA)
    d.rectangle([24, 17, 25, 31], fill=TINTA)
    d.rectangle([7, 25, 22, 25], fill=TINTA)
    if mostrar_negativo:
        for caja in ([9, 4, 20, 7], [9, 9, 20, 12], [9, 14, 20, 16], [9, 20, 20, 24], [9, 26, 20, 30], [6, 20, 6, 31], [23, 20, 23, 31]):
            d.rectangle(caja, fill=neg)
    return im


def espacio_negativo():
    guardar(panel([silla(False), silla(True)], ["el objeto", "sus espacios negativos (celeste)"], 8), "c02_espacio_negativo.png")


# ------------------------------------------------------------------ clase 2: prueba de la silueta
def figura(brazos_afuera):
    m = [
        "......oooo......",
        ".....oooooo.....",
        ".....oooooo.....",
        "......oooo......",
        "....oooooooo....",
        "...oooooooooo...",
        "...oooooooooo...",
        "...oooooooooo...",
        "....oooooooo....",
        "....ooo..ooo....",
        "....ooo..ooo....",
        "....ooo..ooo....",
        "...oooo..oooo...",
    ]
    im = desde_mapa(m, {"o": TINTA}, CLARO)
    d = ImageDraw.Draw(im)
    if brazos_afuera:
        d.line([(3, 5), (0, 1)], fill=TINTA)       # brazo arriba: saluda
        d.point([(0, 0), (1, 0)], fill=TINTA)
        d.line([(12, 5), (15, 9)], fill=TINTA)
        d.rectangle([14, 9, 15, 11], fill=TINTA)   # algo en la mano (espada corta)
    return im


def prueba_silueta():
    guardar(panel([figura(False), figura(True)], ["brazos pegados: ¿qué hace?", "brazos afuera: saluda y lleva algo"], 10),
            "c02_prueba_silueta.png")


# ------------------------------------------------------------------ clase 3: línea de acción
def maniqui(curva, h=34, w=26):
    """Figura de palitos cuya columna sigue una curva: 'recta', 'c' o 's'."""
    im = lienzo(w, h, CLARO)
    d = ImageDraw.Draw(im)
    def col(t):
        if curva == "recta":
            return 0
        if curva == "c":
            return 5 * math.sin(math.pi * t)
        return 4 * math.sin(2 * math.pi * t)
    pts = [(int(w / 2 + col(t)), int(6 + t * 16)) for t in [i / 16 for i in range(17)]]
    for a, b in zip(pts, pts[1:]):
        d.line([a, b], fill=P["rojo"])
    hx, hy = pts[0]
    d.ellipse([hx - 3, hy - 6, hx + 3, hy], fill=TINTA)
    cad = pts[-1]
    hombro = pts[4]
    if curva == "recta":
        d.line([hombro, (hombro[0] - 4, hombro[1] + 8)], fill=TINTA)
        d.line([hombro, (hombro[0] + 4, hombro[1] + 8)], fill=TINTA)
        d.line([cad, (cad[0] - 3, h - 2)], fill=TINTA)
        d.line([cad, (cad[0] + 3, h - 2)], fill=TINTA)
    elif curva == "c":
        d.line([hombro, (hombro[0] - 8, hombro[1] - 4)], fill=TINTA)
        d.line([hombro, (hombro[0] + 6, hombro[1] - 6)], fill=TINTA)
        d.line([cad, (cad[0] - 7, h - 2)], fill=TINTA)
        d.line([cad, (cad[0] + 2, h - 2)], fill=TINTA)
    else:
        d.line([hombro, (hombro[0] + 9, hombro[1] - 2)], fill=TINTA)
        d.line([hombro, (hombro[0] - 6, hombro[1] + 6)], fill=TINTA)
        d.line([cad, (cad[0] - 8, h - 4)], fill=TINTA)
        d.line([cad, (cad[0] + 6, h - 2)], fill=TINTA)
    return im


def linea_accion():
    guardar(panel([maniqui("recta"), maniqui("c"), maniqui("s")], ["recta: rígida", "en C: se estira", "en S: con energía"], 8),
            "c03_linea_de_accion.png")


# ------------------------------------------------------------------ clase 3: proporciones por cabezas
def figura_cabezas(n, cab=6):
    h = int(cab * n) + 2
    im = lienzo(18, 50, CLARO)
    d = ImageDraw.Draw(im)
    y0 = 50 - h
    for k in range(n + 1):
        y = y0 + int(k * cab)
        d.line([(0, y), (2, y)], fill=P["gris"])
    cx = 10
    d.ellipse([cx - cab // 2, y0, cx + cab // 2 - 1, y0 + cab - 1], fill=TINTA)
    cuerpo = h - cab - 1
    torso = int(cuerpo * (0.45 if n >= 5 else 0.55))
    ancho = max(2, int(cab * (0.9 if n >= 5 else 0.8)))
    d.rectangle([cx - ancho // 2, y0 + cab, cx + ancho // 2, y0 + cab + torso], fill=TINTA)
    pierna = cuerpo - torso
    d.rectangle([cx - ancho // 2, y0 + cab + torso, cx - 1, y0 + cab + torso + pierna], fill=TINTA)
    d.rectangle([cx + 1, y0 + cab + torso, cx + ancho // 2, y0 + cab + torso + pierna], fill=TINTA)
    return im


def proporciones():
    ims = [figura_cabezas(n) for n in (8, 6, 3, 2)]
    guardar(panel(ims, ["8 cabezas: héroe", "6: realista bajo", "3: chibi", "2: muy chibi (16 px)"], 6), "c03_proporciones.png")


# ------------------------------------------------------------------ clase 4: zonas de luz numeradas
def zonas_luz():
    n = 40
    im = lienzo(64, 52, CLARO)
    c, r = 22, 16
    luz = (-0.6, -0.6, 0.5)
    norm = math.sqrt(sum(v * v for v in luz))
    luz = tuple(v / norm for v in luz)
    col = {0: (60, 52, 72), 1: (96, 86, 110), 2: (150, 140, 160), 3: (205, 198, 210), 4: (250, 248, 240)}
    d = ImageDraw.Draw(im)
    # sombra proyectada
    d.ellipse([c - 4, c + r - 3, c + r + 18, c + r + 6], fill=(170, 164, 150))
    for y in range(52):
        for x in range(64):
            dx, dy = (x + 0.5 - c) / r, (y + 0.5 - c) / r
            d2 = dx * dx + dy * dy
            if d2 > 1:
                continue
            dz = math.sqrt(1 - d2)
            lam = dx * luz[0] + dy * luz[1] + dz * luz[2]
            if lam > 0.85:
                k = 4
            elif lam > 0.45:
                k = 3
            elif lam > 0.1:
                k = 2
            elif lam > -0.05:
                k = 1
            else:
                k = 0
                if dx > 0.55 and dy > 0.3:   # luz rebotada en el borde de la sombra
                    k = 1
            im.putpixel((x, y), col[k])
    # oclusión donde toca el piso
    for x in range(c - 3, c + 4):
        im.putpixel((x, c + r), (40, 34, 48))
    return im


def zonas():
    im = zonas_luz()
    big = G.up(im, 8)
    d = ImageDraw.Draw(big)
    marcas = [(14, 11, "1"), (21, 20, "2"), (30, 27, "3"), (33, 32, "4"), (36, 30, "5"), (46, 40, "6"), (22, 39, "7")]
    for x, y, t in marcas:
        cx, cy = x * 8 + 4, y * 8 + 4
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(255, 255, 255), outline=(26, 28, 44), width=3)
        d.text((cx, cy), t, fill=(26, 28, 44), font=G.FONT, anchor="mm")
    lado = Image.new("RGB", (300, big.height), (24, 22, 36))
    dl = ImageDraw.Draw(lado)
    nombres = ["1 luz directa", "2 medio tono", "3 terminador", "4 sombra propia", "5 luz rebotada", "6 sombra proyectada", "7 oclusión"]
    for i, n in enumerate(nombres):
        dl.text((20, 40 + i * 52), n, fill=(230, 230, 230), font=G.FONT)
    out = Image.new("RGB", (big.width + 300, big.height))
    out.paste(big, (0, 0))
    out.paste(lado, (big.width, 0))
    guardar(out, "c04_zonas_de_luz.png")


# ------------------------------------------------------------------ clase 5: escala de valores y perspectiva
def escala_valores():
    vals = [(26, 26, 30), (80, 80, 86), (134, 134, 140), (190, 190, 194), (246, 246, 246)]
    im = lienzo(50, 10)
    for k, v in enumerate(vals):
        for x in range(10):
            for y in range(10):
                im.putpixel((k * 10 + x, y), v)
    guardar(panel([im], ["los 5 valores: negro · oscuro · medio · claro · blanco"], 10), "c05_escala_5_valores.png")


def perspectiva_un_punto():
    im = lienzo(64, 40, CLARO)
    d = ImageDraw.Draw(im)
    fx, fy = 44, 12
    d.line([(0, fy), (63, fy)], fill=P["azul"])
    d.rectangle([6, 20, 22, 34], outline=TINTA)
    for x, y in ((6, 20), (22, 20), (22, 34), (6, 34)):
        d.line([(x, y), (fx, fy)], fill=P["gris"])
    t = 0.35
    pts = [(int(x + (fx - x) * t), int(y + (fy - y) * t)) for x, y in ((6, 20), (22, 20), (22, 34), (6, 34))]
    d.line([pts[0], pts[1]], fill=TINTA)
    d.line([pts[1], pts[2]], fill=TINTA)
    for a, b in zip([(6, 20), (22, 20), (22, 34)], pts):
        d.line([a, b], fill=TINTA)
    d.rectangle([fx - 1, fy - 1, fx + 1, fy + 1], fill=P["rojo"])
    guardar(panel([im], ["horizonte (azul) · punto de fuga (rojo) · las profundidades van al punto"], 8), "c05_perspectiva_1_punto.png")


def tercios():
    ims = []
    for foco in ((16, 10), (32, 22), (44, 12)):
        im = lienzo(60, 34, P["azul_osc"])
        d = ImageDraw.Draw(im)
        d.rectangle([0, 26, 59, 33], fill=P["pino"])
        for x in (20, 40):
            d.line([(x, 0), (x, 33)], fill=P["gris_osc"])
        for y in (11, 22):
            d.line([(0, y), (59, y)], fill=P["gris_osc"])
        x, y = foco
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=P["amarillo"])
        ims.append(im)
    guardar(panel(ims, ["foco en un cruce (tercios)", "foco centrado y bajo", "foco en otro cruce"], 6), "c05_tercios.png")


# ------------------------------------------------------------------ clase 7: 16x16 en cuatro piezas de 8x8
def cuatro_piezas():
    base = desde_mapa(G.SPRITE, {k: G.hexc(v) for k, v in G.SPRITE_COL.items()}, CLARO)
    big = G.up(base, 16)
    d = ImageDraw.Draw(big)
    d.line([(128, 0), (128, 255)], fill=(236, 88, 96), width=3)
    d.line([(0, 128), (255, 128)], fill=(236, 88, 96), width=3)
    gb = [(15, 56, 15), (48, 98, 48), (139, 172, 15), (155, 188, 15)]
    mapa_gb = {"o": gb[0], "e": gb[0], "B": gb[0], "h": gb[1], "c": gb[1], "b": gb[1], "s": gb[2], "C": gb[2]}
    gbim = desde_mapa(G.SPRITE, mapa_gb, gb[3])
    guardar(panel([base, gbim], ["16×16 = cuatro piezas de 8×8", "versión de 4 tonos tipo portátil"], 10), "c07_cuatro_piezas.png")
    guardar(big, "c07_grilla_8x8.png")


# ------------------------------------------------------------------ clase 8: esquema de la interfaz
def esquema_interfaz():
    W, H = 960, 540
    im = Image.new("RGB", (W, H), (40, 40, 52))
    d = ImageDraw.Draw(im)
    def caja(b, txt, col):
        d.rectangle(b, fill=col, outline=(20, 20, 26), width=3)
        d.text(((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), txt, fill=(20, 20, 26), font=G.FONT, anchor="mm")
    caja([0, 0, W, 30], "menú: File · Edit · Sprite · Layer · Frame · View", (200, 200, 210))
    caja([0, 30, W, 62], "barra de contexto: opciones de la herramienta (tamaño, tinta, pixel-perfect)", (240, 200, 120))
    caja([0, 62, 110, 400], "herramientas", (170, 210, 240))
    caja([110, 62, 220, 400], "paleta", (240, 160, 180))
    caja([220, 62, 760, 400], "lienzo (zoom con la rueda)", (230, 226, 210))
    caja([760, 62, W, 230], "vista previa al 100 %", (170, 230, 190))
    caja([760, 230, W, 400], "(espacio libre)", (90, 90, 104))
    caja([0, 400, W, H], "línea de tiempo: capas (filas) × cuadros (columnas) · Tab la muestra u oculta", (200, 180, 240))
    guardar(im, "c08_esquema_interfaz.png")


# ------------------------------------------------------------------ clase 9: línea de tiempo y cuadrado que rebota
def linea_tiempo():
    W, H = 900, 300
    im = Image.new("RGB", (W, H), (40, 40, 52))
    d = ImageDraw.Draw(im)
    capas = ["efectos", "cuadrado", "piso"]
    for i, c in enumerate(capas):
        y = 60 + i * 60
        d.rectangle([0, y, 150, y + 58], fill=(200, 180, 240), outline=(20, 20, 26), width=2)
        d.text((75, y + 29), c, fill=(20, 20, 26), font=G.FONT, anchor="mm")
        for f in range(8):
            x = 150 + f * 90
            lleno = (c == "piso") or (c == "cuadrado") or (c == "efectos" and f == 4)
            d.rectangle([x, y, x + 88, y + 58], fill=(230, 226, 210) if lleno else (70, 70, 84), outline=(20, 20, 26), width=2)
            if lleno:
                d.ellipse([x + 38, y + 23, x + 50, y + 35], fill=(26, 28, 44))
    for f in range(8):
        x = 150 + f * 90
        d.text((x + 44, 45), f"{f + 1}", fill=(230, 230, 230), font=G.FONT, anchor="mm")
    d.rectangle([150, 6, 150 + 6 * 90 - 2, 30], fill=(120, 220, 140))
    d.text((150 + 3 * 90, 18), "tag: rebote (cuadros 1 a 6)", fill=(20, 20, 26), font=G.FONT, anchor="mm")
    d.rectangle([150 + 6 * 90, 6, 150 + 8 * 90 - 2, 30], fill=(240, 200, 120))
    d.text((150 + 7 * 90, 18), "tag: quieto", fill=(20, 20, 26), font=G.FONT, anchor="mm")
    d.text((450, 270), "cada cuadro tiene su duración en milisegundos (Frame Properties)", fill=(230, 230, 230), font=G.FONT, anchor="mm")
    guardar(im, "c09_linea_de_tiempo.png")


def rebote():
    alturas = [0, 6, 11, 14, 11, 6, 0, 0]
    aplastado = {0: True}
    frames = []
    for k, a in enumerate(alturas):
        im = lienzo(20, 24, P["azul_osc"])
        d = ImageDraw.Draw(im)
        d.rectangle([0, 21, 19, 23], fill=P["pino"])
        y = 20 - a
        if k == 0:
            d.rectangle([5, y - 4, 14, y], fill=P["naranja"])      # aplastado al tocar el piso
        else:
            d.rectangle([7, y - 7, 12, y], fill=P["naranja"])      # estirado en el aire
        frames.append(im)
    dur = [120, 70, 90, 160, 90, 70, 120, 400]
    guardar_gif(frames, dur, 10, "c09_rebote.gif")
    tira = lienzo(20 * 8, 24)
    for k, f in enumerate(frames):
        tira.paste(f, (k * 20, 0))
    guardar(panel([tira], ["8 cuadros · ms: 120 70 90 160 90 70 120 400 · arriba dura más, en plena caída menos"], 5), "c09_rebote_cuadros.png")


# ------------------------------------------------------------------ clase 10: conexiones
def conexiones():
    lado = lienzo(12, 12, CLARO); esq = lienzo(12, 12, CLARO)
    pts_l = [(1,10),(2,10),(2,9),(3,9),(3,8),(4,8),(4,7),(5,7),(5,6),(6,6),(6,5),(7,5),(7,4),(8,4),(8,3),(9,3),(9,2),(10,2),(10,1)]
    for p_ in pts_l: lado.putpixel(p_, TINTA)
    for i in range(10): esq.putpixel((1+i, 10-i), TINTA)
    guardar(panel([lado, esq], ["✗ por los lados: escalera gruesa", "✓ por las esquinas: línea fina"], 10), "c10_conexiones.png")


def segmentos():
    """pendiente 1:2 limpia, rota, y círculo de 12 con su progresión"""
    def linea(patron, w=26, h=12):
        im = lienzo(w, h, CLARO); x, y = 1, h-2
        for n in patron:
            for _ in range(n):
                if x < w: im.putpixel((x, y), TINTA)
                x += 1
            y -= 1
        return im
    limpia = linea([2]*11); rota = linea([2,1,3,2,1,2,4,1,2,2,3])
    guardar(panel([limpia, rota], ["✓ 1:2 → 2-2-2-2…", "✗ 2-1-3-2-1… (jaggies)"], 9), "c10_patrones.png")


# ------------------------------------------------------------------ clase 11: buscar errores
SUCIO = [
    "................",
    "......oooo......",
    ".....o....oo....",
    "....o.......o...",
    "...oo...r....o..",
    "...o.........o..",
    "..o..r.......oo.",
    "..o...........o.",
    "..o.....r.....o.",
    "..oo.........o..",
    "...o.........o..",
    "...o...r....o...",
    "....oo.....oo...",
    "......ooooo.....",
    ".r..............",
    "................",
]
LIMPIO = [
    "................",
    "......oooo......",
    "....oo....oo....",
    "...o........o...",
    "..o..........o..",
    "..o..........o..",
    ".o............o.",
    ".o............o.",
    ".o............o.",
    ".o............o.",
    "..o..........o..",
    "..o..........o..",
    "...o........o...",
    "....oo....oo....",
    "......oooo......",
    "................",
]


def buscar_errores():
    col = {"o": TINTA, "r": TINTA}
    sucio = desde_mapa(SUCIO, col, CLARO)
    guardar(panel([sucio], ["¿cuántos errores encontrás?"], 14), "c11_buscar_errores.png")
    marcado = sucio.copy()
    for y, f in enumerate(SUCIO):
        for x, ch in enumerate(f):
            if ch == "r":
                marcado.putpixel((x, y), (230, 60, 60))
    for (x, y) in [(3,4),(4,4),(14,6),(13,6),(2,9),(3,9)]:
        marcado.putpixel((x, y), (240, 150, 40))
    limpio = desde_mapa(LIMPIO, {"o": TINTA}, CLARO)
    guardar(panel([sucio, marcado, limpio], ["original", "rojo: huérfanos · naranja: dobles", "limpio"], 12), "c11_errores_marcados.png")


# ------------------------------------------------------------------ clase 12: armar una rampa
def rampa_pasos():
    import colorsys
    def tira(cols):
        im = lienzo(5*8, 8)
        for i, c in enumerate(cols):
            ImageDraw.Draw(im).rectangle([i*8, 0, i*8+7, 7], fill=c)
        return im
    vals = [0.22, 0.38, 0.55, 0.72, 0.9]
    gris = [tuple(int(v*255) for v in (x, x, x)) for x in vals]
    plano = [tuple(int(c*255) for c in colorsys.hsv_to_rgb(0.33, 0.55, x)) for x in vals]
    hues = [0.55, 0.47, 0.38, 0.3, 0.2]; sats = [0.55, 0.55, 0.55, 0.5, 0.4]
    shift = [tuple(int(c*255) for c in colorsys.hsv_to_rgb(h, s, v)) for h, s, v in zip(hues, sats, vals)]
    guardar(panel([tira(gris), tira(plano), tira(shift)], ["1 · cinco valores", "2 · un solo tono (plano)", "3 · con hue shift"], 6), "c12_rampa_pasos.png")


# ------------------------------------------------------------------ clase 15: esfera en cuatro pasos
def esfera_pasos():
    col = [(60, 40, 70), (120, 60, 80), (190, 90, 70), (235, 150, 80), (250, 220, 160)]
    def esfera(paso):
        im = lienzo(24, 24, P["azul_osc"]); c, r = 11.5, 9.5
        l = (-0.6, -0.65, 0.45); n_ = math.sqrt(sum(v*v for v in l)); l = tuple(v/n_ for v in l)
        for y in range(24):
            for x in range(24):
                dx, dy = (x+0.5-c)/r, (y+0.5-c)/r; d2 = dx*dx+dy*dy
                if d2 > 1: continue
                if d2 > 0.8: im.putpixel((x, y), col[0]); continue
                lam = dx*l[0]+dy*l[1]+math.sqrt(1-d2)*l[2]
                k = 2
                if paso >= 2 and lam < 0.15: k = 1
                if paso >= 3 and lam > 0.6: k = 3
                if paso >= 4 and lam > 0.93: k = 4
                if paso >= 4 and k == 1 and dx > 0.5 and dy > 0.35: k = 2
                im.putpixel((x, y), col[k])
        return im
    guardar(panel([esfera(i) for i in (1, 2, 3, 4)], ["1 · silueta y color base", "2 · sombra opuesta a la luz", "3 · medio tono hacia la luz", "4 · brillo y luz rebotada"], 7), "c15_esfera_pasos.png")


# ------------------------------------------------------------------ clase 16: mate, brillante, cristal
def materiales_esfera():
    def esfera(tipo):
        im = lienzo(24, 24, P["pizarra"]); c, r = 11.5, 9.5
        l = (-0.6, -0.65, 0.45); n_ = math.sqrt(sum(v*v for v in l)); l = tuple(v/n_ for v in l)
        if tipo == "mate": cols = [(70,50,40),(110,75,50),(150,105,65),(180,135,90)]
        elif tipo == "metal": cols = [(40,44,60),(90,96,120),(170,176,196),(255,255,255)]
        else: cols = [(40,90,120),(70,150,190),(140,210,235),(255,255,255)]
        for y in range(24):
            for x in range(24):
                dx, dy = (x+0.5-c)/r, (y+0.5-c)/r; d2 = dx*dx+dy*dy
                if d2 > 1: continue
                lam = dx*l[0]+dy*l[1]+math.sqrt(1-d2)*l[2]
                if tipo == "mate":
                    k = 0 if lam < -0.1 else 1 if lam < 0.35 else 2 if lam < 0.8 else 3
                elif tipo == "metal":
                    k = 0 if lam < 0.2 else 1 if lam < 0.55 else 2 if lam < 0.94 else 3
                    if 0.25 < dy < 0.45 and d2 < 0.85: k = 2   # reflejo del horizonte
                else:
                    k = 1
                    if d2 > 0.75: k = 0
                    if (dx-0.3)**2 + (dy-0.35)**2 < 0.13: k = 2   # luz que atraviesa
                    if lam > 0.95: k = 3
                im.putpixel((x, y), cols[k])
        return im
    guardar(panel([esfera(t) for t in ("mate", "metal", "cristal")], ["mate: pasos suaves, sin brillo", "metal: contraste duro y reflejo", "cristal: luz del lado opuesto"], 7), "c16_materiales.png")


if __name__ == "__main__":
    espacio_negativo(); prueba_silueta(); linea_accion(); proporciones(); zonas(); escala_valores()
    perspectiva_un_punto(); tercios(); cuatro_piezas(); esquema_interfaz(); linea_tiempo(); rebote()
    conexiones(); segmentos(); buscar_errores(); rampa_pasos(); esfera_pasos(); materiales_esfera()
    print("listo")
