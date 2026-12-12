"""Imágenes de las secciones de profundización (contornos, anti-aliasing, tramado, legibilidad,
perspectiva y sub-píxel) y de las respuestas de los ejercicios nuevos.
Uso: python generar_imagenes_profundizacion.py ..   (la raíz del repositorio)
Todo se dibuja a resolución nativa y se amplía con vecino más cercano. Los dibujos son originales."""
import sys, os, math, random, colorsys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], os.path.join(sys.argv[1] if len(sys.argv) > 1 else "..", "assets")] + sys.argv[2:]
import generar_assets as G
from PIL import Image, ImageDraw

RAIZ = os.path.dirname(G.OUT)
H = G.hexc
P = {k: H(v) for k, v in {
    "negro": "#1a1c2c", "violeta": "#3b2d4f", "ciruela": "#5d3a5a", "rojo": "#9c4a4a", "naranja": "#d9763b",
    "amarillo": "#f2c25c", "crema": "#f6ecd2", "lima": "#a7d66b", "verde": "#4f9e5d", "pino": "#2f6b5a",
    "azul_osc": "#264d6e", "azul": "#3e7fc1", "celeste": "#79c3e8", "gris": "#8b8fa3", "gris_osc": "#565a75",
    "pizarra": "#333852"}.items()}
CLARO = (214, 214, 200)
random.seed(11)


def panel(imgs, labels, scale, pad=16):
    """Como G.panel, pero cada celda es al menos tan ancha como su rótulo."""
    ups = [G.up(i, scale) for i in imgs]
    anchos = [max(u.width, int(G.FONT.getlength(l.replace("✓", "BIEN:").replace("✗", "MAL:"))) + 4) for u, l in zip(ups, labels)]
    w = sum(anchos) + pad * (len(ups) + 1)
    h = max(u.height for u in ups) + pad * 2 + 28
    canvas = Image.new("RGB", (w, h), (24, 22, 36))
    d = ImageDraw.Draw(canvas)
    x = pad
    for u, lab, an in zip(ups, labels, anchos):
        col = (120, 220, 120) if lab.startswith("✓") else (240, 110, 110) if lab.startswith("✗") else (230, 230, 230)
        d.text((x, pad // 2), lab.replace("✓", "BIEN:").replace("✗", "MAL:"), fill=col, font=G.FONT)
        canvas.paste(u, (x + (an - u.width) // 2, pad + 20))
        x += an + pad
    return canvas


def guardar(img, ruta):
    """ruta relativa a la raíz del repositorio"""
    p = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)


def guardar_gif(frames, dur, escala, ruta):
    p = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fr = [G.up(f, escala).convert("P", palette=Image.ADAPTIVE, colors=32) for f in frames]
    fr[0].save(p, save_all=True, append_images=fr[1:], duration=dur, loop=0, disposal=2)


def lienzo(w, h, fondo=G.BG):
    return Image.new("RGB", (w, h), fondo)


def desde_mapa(mapa, colores, fondo=G.BG):
    im = lienzo(len(mapa[0]), len(mapa), fondo)
    for y, fila in enumerate(mapa):
        for x, ch in enumerate(fila):
            if ch in colores:
                im.putpixel((x, y), colores[ch])
    return im


def mezcla(a, b, t):
    return tuple(int(round(a[i] * (1 - t) + b[i] * t)) for i in range(3))


# ================================================================ PA04: cinco tipos de contorno
def hongo_regiones():
    """Devuelve un dict (x, y) -> región para un hongo de 18x18."""
    reg = {}
    for y in range(18):
        for x in range(18):
            dx, dy = (x + 0.5 - 9) / 8.2, (y + 0.5 - 9) / 7.2
            if dy <= 0.15 and dx * dx + dy * dy <= 1:
                reg[(x, y)] = "som"
            elif 5 <= x <= 12 and 9 <= y <= 16:
                if not ((x in (5, 12)) and y == 16):
                    reg[(x, y)] = "tallo"
    return reg


def hongo(tipo, fondo):
    reg = hongo_regiones()
    col = {"som": [P["ciruela"], P["rojo"], P["naranja"]], "tallo": [P["gris_osc"], P["gris"], P["crema"]]}
    im = lienzo(18, 18, fondo)
    borde = {p for p in reg if any((p[0] + a, p[1] + b) not in reg for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
    interno = {p for p in reg if reg[p] == "som" and (p[0], p[1] + 1) in reg and reg[(p[0], p[1] + 1)] == "tallo"}
    for (x, y), r in reg.items():
        luz = (x + y) < 14   # luz arriba a la izquierda
        c = col[r][2] if (luz and r == "som" and y < 4) or (r == "tallo" and x < 8) else col[r][1]
        if r == "som" and y >= 7:
            c = col[r][0]
        im.putpixel((x, y), c)
    for x, y in ((6, 3), (7, 3), (11, 5), (12, 5), (11, 4)):   # manchas
        im.putpixel((x, y), P["crema"])
    for x, y in ((7, 12), (10, 12)):                          # ojos
        im.putpixel((x, y), P["negro"])
    if tipo == "sin":
        return im
    for p in borde:
        r = reg[p]
        if tipo in ("negro", "interior"):
            im.putpixel(p, P["negro"])
        elif tipo == "color":
            im.putpixel(p, col[r][0] if r == "tallo" else P["violeta"])
        elif tipo == "selectivo":
            lado_luz = p[0] + p[1] < 12 and p[1] < 9
            base = col[r][0] if r == "tallo" else P["violeta"]
            im.putpixel(p, col[r][1] if lado_luz else base)
    if tipo == "interior":
        for p in interno:
            im.putpixel(p, P["negro"])
    return im


def contornos():
    tipos = [("sin", "sin contorno"), ("interior", "negro (también interno)"), ("negro", "negro solo afuera"),
             ("color", "de color"), ("selectivo", "selectivo")]
    for fondo, nombre in ((P["azul_osc"], "oscuro"), (CLARO, "claro")):
        guardar(panel([hongo(t, fondo) for t, _ in tipos], [l for _, l in tipos], 8),
                f"assets/lineas/contornos_fondo_{nombre}.png")


# ================================================================ PA06: cuánto anti-aliasing
def cobertura_arco(w, h, cx, cy, r, grosor=1.0, ss=8):
    cov = [[0.0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            n = 0
            for j in range(ss):
                for i in range(ss):
                    px, py = x + (i + 0.5) / ss, y + (j + 0.5) / ss
                    dd = math.hypot(px - cx, py - cy)
                    if abs(dd - r) <= grosor / 2 and px >= cx - 0.01 and py <= cy + 0.01:
                        n += 1
            cov[y][x] = n / (ss * ss)
    return cov


def aa_cantidad():
    w = h = 20
    cov = cobertura_arco(w, h, 1, 19, 16)
    tinta, fondo = P["negro"], CLARO
    medios = [mezcla(tinta, fondo, t) for t in (0.3, 0.55, 0.8)]
    sin, justo, mucho = (lienzo(w, h, fondo) for _ in range(3))
    for y in range(h):
        for x in range(w):
            c = cov[y][x]
            if c > 0.45:
                for im in (sin, justo, mucho):
                    im.putpixel((x, y), tinta)
            elif c > 0.22:
                justo.putpixel((x, y), medios[1])
                mucho.putpixel((x, y), medios[0])
            elif c > 0.02:
                mucho.putpixel((x, y), medios[2] if c < 0.1 else medios[1])
    guardar(panel([sin, justo, mucho], ["sin AA", "✓ AA justo (1 tono)", "✗ AA de más"], 10), "assets/luz/aa_cantidad.png")
    # grosor aparente de una boca de 1 px
    bocas = []
    for tono in (0.25, 0.75):
        im = lienzo(14, 8, P["crema"])
        for x in range(4, 10):
            im.putpixel((x, 4), P["ciruela"])
        aa = mezcla(P["ciruela"], P["crema"], tono)
        for x in range(5, 9):
            im.putpixel((x, 5), aa)
        for x in (3, 10):
            im.putpixel((x, 3), P["ciruela"])
        for x in (4, 9):
            im.putpixel((x, 3), aa)
        bocas.append(im)
    guardar(panel(bocas, ["AA oscuro: se ve más gruesa", "AA claro: se ve más fina"], 14), "assets/luz/aa_grosor.png")


# ================================================================ PA06: bandas pegadas al contorno
def bandas():
    def pendiente(arreglada):
        im = lienzo(22, 14, P["celeste"])
        pasos = [(0, 3), (3, 3), (6, 3), (9, 3), (12, 3), (15, 3), (18, 3)]
        for k, (x0, n) in enumerate(pasos):
            y = 12 - k * 2
            for x in range(x0, x0 + n):
                im.putpixel((x, y), P["negro"])
                for yy in range(y + 1, 14):
                    im.putpixel((x, yy), P["verde"])
            # fila de sombra
            sx0, sn = (x0 + 1, n - 1) if arreglada and k % 2 else (x0, n)
            if arreglada and k % 3 == 2:
                continue
            for x in range(sx0, sx0 + sn):
                if y + 1 < 14:
                    im.putpixel((x, y + 1), P["pino"])
        return im
    guardar(panel([pendiente(False), pendiente(True)], ["✗ banda que copia el contorno", "✓ banda cortada"], 10),
            "assets/luz/bandas_contorno.png")


# ================================================================ PA06: más patrones de tramado
def tramados():
    a, b = P["azul_osc"], P["celeste"]
    n = 24
    out = []
    # líneas paralelas: cada vez más líneas claras hacia abajo
    im = lienzo(n, n, a)
    for y in range(n):
        t = y / (n - 1)
        if (t > 0.2 and y % 4 == 0) or (t > 0.45 and y % 2 == 0) or (t > 0.75 and y % 4 != 3) or t > 0.92:
            for x in range(n):
                im.putpixel((x, y), b)
    out.append(im)
    # entrelazado: parches de damas que se tejen
    im = lienzo(n, n, a)
    for y in range(n):
        for x in range(n):
            t = y / (n - 1)
            parche = ((x // 6) + (y // 6)) % 2
            nivel = t + (0.12 if parche else -0.12)
            if nivel > 0.75 or (nivel > 0.35 and (x + y) % 2 == 0):
                im.putpixel((x, y), b)
    out.append(im)
    # aleatorio sin limpiar
    im = lienzo(n, n, a)
    for y in range(n):
        for x in range(n):
            if random.random() < y / (n - 1):
                im.putpixel((x, y), b)
    out.append(im)
    # estilizado: rombitos que crecen
    im = lienzo(n, n, a)
    for y in range(n):
        for x in range(n):
            cx, cy = (x // 6) * 6 + 3, (y // 6) * 6 + 3
            r = (y // 6) * 0.9 + 0.4
            if abs(x - cx) + abs(y - cy) <= r:
                im.putpixel((x, y), b)
    out.append(im)
    guardar(panel(out, ["líneas paralelas", "entrelazado", "✗ aleatorio sin limpiar", "estilizado"], 6),
            "assets/luz/tramado_mas_patrones.png")


# ================================================================ PA05: negros, grises y saturación
def negros():
    base = G.SPRITE
    puro = dict(G.SPRITE_COL)
    puro.update({"o": "#000000", "e": "#000000", "B": "#000000"})
    tinte = dict(G.SPRITE_COL)
    noche = {"o": "#1a1c2c", "h": "#3b2d4f", "s": "#8b8fa3", "e": "#1a1c2c", "c": "#565a75", "C": "#8b8fa3",
             "b": "#3b2d4f", "B": "#333852"}
    ims = []
    for cols, fondo in ((puro, P["pizarra"]), (tinte, P["pizarra"]), (noche, P["violeta"])):
        ims.append(desde_mapa(base, {k: H(v) for k, v in cols.items()}, fondo))
    guardar(panel(ims, ["negro puro", "✓ negro con tinte", "grises bajo luz violeta"], 10), "assets/color/negros_y_grises.png")


def rampa_hsv(h, sats, vals):
    return [tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v)) for s, v in zip(sats, vals)]


def saturacion():
    vals = [0.25, 0.42, 0.6, 0.78, 0.95]
    variantes = [
        ("solo valor", [0.6] * 5),
        ("sat. alta en medios", [0.35, 0.6, 0.75, 0.6, 0.3]),
        ("luces vivas, sombras apagadas", [0.25, 0.35, 0.5, 0.7, 0.85]),
        ("sombras vivas, luces apagadas", [0.85, 0.7, 0.5, 0.35, 0.2]),
    ]
    ims = []
    for _, s in variantes:
        im = lienzo(10, 4)
        for k, c in enumerate(rampa_hsv(0.36, s, vals)):
            for x in range(2):
                for y in range(4):
                    im.putpixel((k * 2 + x, y), c)
        ims.append(im)
    guardar(panel(ims, [n for n, _ in variantes], 12), "assets/color/saturacion_rampas.png")


# ================================================================ PA07: tangentes, expresión y manos
CARA = [
    "...oooooo...",
    ".oossssssoo.",
    ".osssssssso.",
    "osseesseesso",
    "osseesseesso",
    "osssssssssso",
    "osssssssssso",
    "osssssmmssso"[:5] + "mm" + "sssso",
    "osssssssssso",
    ".oossssssoo.",
    "...oooooo...",
]


def cara(cambios=(), boca=None, fondo=P["azul_osc"]):
    cols = {"o": P["negro"], "s": P["amarillo"], "e": P["negro"], "m": P["ciruela"], "w": P["crema"], "r": P["naranja"]}
    mapa = [list(f) for f in CARA]
    for x, y, ch in cambios:
        mapa[y][x] = ch
    if boca:
        for f in range(len(mapa)):
            mapa[f] = [("s" if ch == "m" else ch) for ch in mapa[f]]
        for x, y in boca:
            mapa[y][x] = "m"
    return desde_mapa(["".join(f) for f in mapa], cols, fondo)


def tangentes():
    mal = cara(boca=[(5, 9), (6, 9)])          # la boca toca el contorno del mentón
    bien = cara(boca=[(5, 7), (6, 7)])
    guardar(panel([mal, bien], ["✗ la boca toca el mentón", "✓ un píxel de aire"], 12), "assets/sprites/tangentes.png")
    normal = cara()
    brillo = cara(cambios=[(3, 3, "w"), (7, 3, "w")])
    sorpresa = cara(boca=[(5, 6), (6, 6), (5, 7), (6, 7)])
    enojo = cara(cambios=[(4, 2, "e"), (7, 2, "e"), (3, 3, "s"), (8, 3, "s")])
    guardar(panel([normal, brillo, sorpresa, enojo], ["base", "+2 brillos", "+2 en la boca", "4 cambios"], 10),
            "assets/sprites/un_pixel_cambia.png")


def manos():
    c = {"o": P["negro"], "p": P["naranja"], "P": P["amarillo"], "q": P["rojo"]}
    guante = ["..ooooo...", ".oPPPPPo..", "oPPPPPPPo.", "oPPPPPPPoo", "oppppppPPo", "opppppppPo",
              ".opppppoo.", "..ooooo..."]
    indice = ["....oo....", "...oPPo...", "...oPPo...", ".oooPPooo.", "oPPpPPPPo.", "oPPPpppPPo",
              ".oppppppo.", "..oooooo.."]
    tres = ["..o.oo.o..", ".oPoPPoPo.", ".oPqPPqPo.", "ooPqPPqPoo", "oPpqppqpPo", "oppppppppo",
            ".oppppppo.", "..oooooo.."]
    ims = [desde_mapa(m, c, P["azul_osc"]) for m in (guante, indice, tres)]
    guardar(panel(ims, ["1. guante", "2. índice y pulgar", "3. dedos por color"], 12), "assets/sprites/manos_pasos.png")


# ================================================================ PA11: baldosas isométricas y primitivas
def rombo(im, x0, y0, w, col, borde=None):
    """Rombo 2:1 de ancho w (par) con su esquina superior en (x0 + w/2, y0)."""
    hw = w // 2
    for j in range(hw // 2 * 2):
        y = y0 + j
        k = j if j < hw // 2 else (hw // 2 * 2 - 1 - j)
        xa, xb = x0 + hw - 2 - 2 * k, x0 + hw + 1 + 2 * k
        for x in range(xa, xb + 1):
            im.putpixel((x, y), col)
        if borde:
            for x in (xa, xa + 1, xb - 1, xb):
                im.putpixel((x, y), borde)


def baldosas():
    con, sin = lienzo(52, 30, P["pizarra"]), lienzo(52, 30, P["pizarra"])
    for i, (dx, dy) in enumerate([(12, 0), (0, 6), (24, 6), (12, 12)]):
        rombo(con, dx + 2, dy + 2, 24, P["verde"], P["pino"])
        rombo(sin, dx + 2, dy + 2, 24, P["verde"] if i % 3 == 0 else P["lima"])
    guardar(panel([con, sin], ["✗ líneas: cruces dobles", "✓ formas sin línea"], 8), "assets/perspectiva/baldosas_iso.png")


def cubo_iso(im, x0, y0, w, alto, tapa, izq, der, borde=None):
    hw = w // 2
    for j in range(alto):
        for x in range(x0, x0 + hw):
            k = (x - x0) // 2
            im.putpixel((x, y0 + hw // 2 + k + j), izq)
        for x in range(x0 + hw, x0 + w):
            k = (x0 + w - 1 - x) // 2
            im.putpixel((x, y0 + hw // 2 + k + j), der)
    rombo(im, x0, y0, w, tapa, borde)


def primitivas():
    im = lienzo(84, 34, P["pizarra"])
    cubo_iso(im, 2, 6, 16, 9, P["lima"], P["verde"], P["pino"])
    # cilindro: elipse 2:1 arriba y abajo
    d = ImageDraw.Draw(im)
    cx = 30
    d.ellipse([cx - 8, 20, cx + 7, 28], fill=P["azul_osc"])
    d.rectangle([cx - 8, 12, cx - 1, 24], fill=P["azul"])
    d.rectangle([cx, 12, cx + 7, 24], fill=P["azul_osc"])
    for x in range(cx - 8, cx):
        for y in range(24, 29):
            if (x - cx + 0.5) ** 2 / 64 + (y - 24 + 0.5) ** 2 / 16 <= 1:
                im.putpixel((x, y), P["azul"])
    d.ellipse([cx - 8, 8, cx + 7, 16], fill=P["celeste"])
    # pirámide
    px = 52
    d.polygon([(px, 6), (px - 9, 24), (px, 28)], fill=P["naranja"])
    d.polygon([(px, 6), (px, 28), (px + 9, 24)], fill=P["rojo"])
    # cono
    kx = 72
    d.ellipse([kx - 8, 20, kx + 7, 28], fill=P["ciruela"])
    d.polygon([(kx, 4), (kx - 8, 24), (kx, 27)], fill=P["amarillo"])
    d.polygon([(kx, 4), (kx, 27), (kx + 7, 24)], fill=P["naranja"])
    guardar(panel([im], ["cubo · cilindro · pirámide · cono: casi todo se arma con estas formas"], 6),
            "assets/perspectiva/primitivas_iso.png")


# ================================================================ PA08: sub-píxel en un idle
def blob_frame(dy, w=18, h=16):
    """Dibuja un blob cuya parte de arriba sube dy píxeles (puede ser fraccionario) usando cobertura."""
    ss = 8
    fondo, borde, cuerpo, claro = P["azul_osc"], P["negro"], P["naranja"], P["amarillo"]
    im = lienzo(w, h, fondo)
    cx, base = w / 2, h - 1
    alto = 11 + dy
    for y in range(h):
        for x in range(w):
            dentro = interior = 0
            for j in range(ss):
                for i in range(ss):
                    px, py = x + (i + 0.5) / ss, y + (j + 0.5) / ss
                    ex = (px - cx) / 7.5
                    ey = (py - (base - alto / 2)) / (alto / 2)
                    r = ex * ex + ey * ey
                    if r <= 1 and py <= base:
                        dentro += 1
                        ex2 = (px - cx) / 6.5
                        ey2 = (py - (base - alto / 2)) / (alto / 2 - 1)
                        if ex2 * ex2 + ey2 * ey2 <= 1:
                            interior += 1
            cv, ci = dentro / ss ** 2, interior / ss ** 2
            if cv < 0.2:
                continue
            borde_cov = cv - ci
            if ci > 0.6:
                c = cuerpo
            elif ci > 0.25:
                c = mezcla(borde, cuerpo, 0.5)
            elif cv > 0.65:
                c = borde
            else:
                c = mezcla(fondo, borde, 0.55)
            im.putpixel((x, y), c)
    for x, y in ((6, base - 6), (11, base - 6)):
        im.putpixel((x, y), P["negro"])
    im.putpixel((5, int(base - alto + 3)), claro)
    return im


def subpixel_idle():
    a, b = blob_frame(0), blob_frame(1)
    i1, i2 = blob_frame(0.33), blob_frame(0.66)
    sin = [a, b]
    con = [a, i1, i2, b, i2, i1]
    guardar(panel([a, i1, i2, b], ["A (clave)", "intermedio 1/3", "intermedio 2/3", "B (clave, 1 px arriba)"], 10),
            "assets/animacion/subpixel_cuadros.png")
    guardar_gif(sin * 3, [400, 400] * 3, 10, "assets/animacion/subpixel_sin.gif")
    guardar_gif(con * 2, [260, 110, 110, 260, 110, 110] * 2, 10, "assets/animacion/subpixel_con.gif")
    return a, i1, i2, b


# ================================================================ respuestas de los ejercicios nuevos
POCION = [
    "..........cccc..........",
    ".........cCCCKc.........",
    ".........cCKKKc.........",
    "..........oooo..........",
    "..........ogGo..........",
    "..........ogGo..........",
    ".........oggGGo.........",
    "........oggggGGo........",
    "......ooggggggGGoo......",
    ".....ogggggggggGWWo.....",
    "....oggggggggggGGWWo....",
    "...oggrrrrrrrrrrrGGWo...",
    "...ogrrRRRRRRRRRRrrGo...",
    "..ogrRRRPPRRRRRRRRrrGo..",
    "..ogrRRPPPPRRRRRRRRrgo..",
    "..ogrRRRPPRRRLLLLRRrgo..",
    "..ogrRRRRRRRLllllLRrgo..",
    "..ogrrRRRRRRLllllLrrgo..",
    "...ogrrRRRRRRLLLLrrgo...",
    "...ogsrrrrrrrrrrrrsgo...",
    "....ogsssrrrrrrsssgo....",
    ".....oogsssssssgoo......",
    ".......oooooooooo.......",
    "........................",
]
POCION_COL = {
    "c": "#5d3a5a", "C": "#9c4a4a", "K": "#d9763b", "o": "#1a1c2c", "g": "#264d6e", "G": "#3e7fc1", "W": "#f6ecd2",
    "r": "#7a2e4a", "R": "#c4486c", "P": "#f29bb0", "s": "#4a1f3a", "L": "#f2c25c", "l": "#f6ecd2",
}


def pocion_original():
    # versión con colores de más: cada zona con variaciones casi iguales (lo típico de pintar sin paleta)
    im = desde_mapa(POCION, {k: H(v) for k, v in POCION_COL.items()}, G.BG)
    px = im.load()
    for y in range(24):
        for x in range(24):
            c = px[x, y]
            if c == G.BG:
                continue
            if (x + 2 * y) % 5 == 0:
                px[x, y] = tuple(min(255, max(0, v + d)) for v, d in zip(c, (9, 6, 4)))
            elif (2 * x + y) % 7 == 0:
                px[x, y] = tuple(min(255, max(0, v - d)) for v, d in zip(c, (7, 5, 8)))
    return im


def contar_colores(im):
    return len({c for c in im.getdata() if c != G.BG})


def reducir(im, n):
    q = im.quantize(colors=n + 1, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    px, po = q.load(), im.load()
    for y in range(im.height):
        for x in range(im.width):
            if po[x, y] == G.BG:
                px[x, y] = G.BG
    return q


def respuesta_color():
    orig = pocion_original()
    guardar(G.up(orig, 1), "assets/color/pocion_colores_de_mas.png")
    limpia = desde_mapa(POCION, {k: H(v) for k, v in POCION_COL.items()}, G.BG)
    sin_crema = limpia.copy()
    px = sin_crema.load()
    for y in range(24):
        for x in range(24):
            if px[x, y] == H("#f6ecd2"):
                px[x, y] = H("#f29bb0")    # la etiqueta y el brillo comparten color con el rosa claro
            elif px[x, y] == H("#7a2e4a"):
                px[x, y] = H("#5d3a5a")    # sombra del líquido = color del corcho
    diez = sin_crema.copy()
    px = diez.load()
    for y in range(24):
        for x in range(24):
            if px[x, y] == H("#4a1f3a"):
                px[x, y] = H("#1a1c2c")
            elif px[x, y] == H("#d9763b"):
                px[x, y] = H("#9c4a4a")
    ims = [orig, limpia, sin_crema, diez]
    etiquetas = [f"{contar_colores(i)} colores" for i in ims]
    etiquetas[0] = "original: " + etiquetas[0]
    guardar(panel(ims, etiquetas, 7), "ejercicios/resultados/color/ej5/reduccion_paleta.png")
    return [contar_colores(i) for i in ims]


def respuesta_tramado():
    cols = [P["azul_osc"], P["azul"], P["celeste"]]
    w, h = 48, 30
    ims = []
    for modo in ("damas", "lineas", "estilizado"):
        im = lienzo(w, h)
        for y in range(h):
            t = y / (h - 1) * 2
            i0 = min(1, int(t))
            f = t - i0
            a, b = cols[i0], cols[i0 + 1]
            for x in range(w):
                if modo == "damas":
                    usar_b = f > 0.75 or (0.3 < f <= 0.75 and (x + y) % 2 == 0)
                elif modo == "lineas":
                    usar_b = f > 0.75 or (0.3 < f <= 0.75 and y % 2 == 0)
                else:
                    cx, cy = (x // 4) * 4 + 2, (y // 4) * 4 + 2
                    usar_b = abs(x - cx) + abs(y - cy) <= f * 3.2
                im.putpixel((x, y), b if usar_b else a)
        ims.append(im)
    alto = lienzo(w, h)
    for y in range(h):
        for x in range(w):
            alto.putpixel((x, y), P["amarillo"] if (y > h // 2 and (x + y) % 2 == 0) or y > h * 0.8 else P["negro"])
    ims.append(alto)
    guardar(panel(ims, ["damas", "líneas", "estilizado", "✗ alto contraste"], 6), "ejercicios/resultados/luz/ej5/cielo_tramado.png")


BOMBA = {
    1: ["............", "............", "............", "....oooo....", "...oddddo...", "..oddddddo..",
        "..oddddddo..", "..oddddddo..", "..oddddddo..", "...oddddo...", "....oooo....", "............"],
    2: ["........y...", ".......yY...", "......f.....", "....oofo....", "...oddddo...", "..oddddddo..",
        "..oddddddo..", "..oddddddo..", "..oddddddo..", "...oddddo...", "....oooo....", "............"],
    3: ["........yY..", ".......yYy..", "......f.....", ".....f......", "....oooo....", "...odwddo...",
        "..odwddddo..", "..odddddmo..", "..oddddmmo..", "...odmmmo...", "....oooo....", "............"],
}


def respuesta_legibilidad():
    c = {"o": P["negro"], "d": P["gris_osc"], "f": P["naranja"], "y": P["amarillo"], "Y": P["crema"],
         "w": P["gris"], "m": P["pizarra"]}
    ims = []
    for k in (1, 2, 3):
        ims.append(desde_mapa(BOMBA[k], c, P["lima"]))
    guardar(panel(ims, ["v1: ¿pelota?", "v2: mecha", "v3: mecha separada + brillo"], 12),
            "ejercicios/resultados/sprites/ej5/bomba_versiones.png")
    fila = lienzo(12 * 3 + 8, 14, P["lima"])
    for i, im in enumerate(ims):
        fila.paste(im, (2 + i * 14, 1))
    guardar(panel([fila], ["las mismas tres a tamaño real x2"], 2), "ejercicios/resultados/sprites/ej5/bomba_tamano_real.png")


COFRE_LAT = ["................", "...oooooooooo...", "..ommmmmmmmmmo..", "..omMMMMMMMMmo..", "..oooooyyooooo..",
             "..obbbbyybbbbo..", "..obBBBBBBBBbo..", "..obBBBBBBBBbo..", "..oooooooooooo..", "................"]


def respuesta_iso():
    c = {"o": P["negro"], "m": P["rojo"], "M": P["naranja"], "b": P["ciruela"], "B": P["rojo"], "y": P["amarillo"]}
    lat = desde_mapa(COFRE_LAT, c, P["pizarra"])
    iso = lienzo(30, 26, P["pizarra"])
    cubo_iso(iso, 3, 2, 24, 10, P["naranja"], P["rojo"], P["ciruela"])
    x0, y0, w = 3, 2, 24
    hw = w // 2
    for x in range(x0, x0 + hw):            # borde de la tapa en la cara izquierda
        iso.putpixel((x, y0 + hw // 2 + (x - x0) // 2 + 3), P["negro"])
    for x in range(x0 + hw, x0 + w):        # y en la cara derecha
        iso.putpixel((x, y0 + hw // 2 + (x0 + w - 1 - x) // 2 + 3), P["negro"])
    cx = x0 + hw // 2
    for j in range(3, 7):                    # cerradura centrada en la cara izquierda
        for x in (cx - 1, cx):
            iso.putpixel((x, y0 + hw // 2 + (x - x0) // 2 + j), P["amarillo"])
    guardar(panel([lat, iso], ["vista lateral", "isométrico 2:1 (cubo + detalles)"], 9),
            "ejercicios/resultados/perspectivas/ej4/cofre_iso.png")


if __name__ == "__main__":
    contornos()
    aa_cantidad()
    bandas()
    tramados()
    negros()
    saturacion()
    tangentes()
    baldosas()
    primitivas()
    a, i1, i2, b = subpixel_idle()
    guardar(panel([a, i1, i2, b], ["A", "A'", "B'", "B"], 10), "ejercicios/resultados/animacion/ej6/idle_subpixel.png")
    guardar_gif([a, i1, i2, b, i2, i1] * 2, [260, 110, 110, 260, 110, 110] * 2, 10, "ejercicios/resultados/animacion/ej6/idle_subpixel.gif")
    print("colores en la reducción:", respuesta_color())
    respuesta_tramado()
    respuesta_legibilidad()
    respuesta_iso()
    print("listo")
