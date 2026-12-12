"""Genera las imágenes de las respuestas completas de ejercicios/resultados.
Uso: python generar_imagenes_respuestas.py ../ejercicios/resultados
(requiere haber generado antes los assets con generar_assets.py ../assets)
Todo se dibuja a resolución nativa y se amplía con vecino más cercano."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generar_assets as G
from PIL import Image, ImageDraw

G.OUT = sys.argv[1]
H = G.hexc
P = {k: H(v) for k, v in {
    "negro": "#1a1c2c", "violeta": "#3b2d4f", "ciruela": "#5d3a5a", "rojo": "#9c4a4a", "naranja": "#d9763b",
    "amarillo": "#f2c25c", "crema": "#f6ecd2", "lima": "#a7d66b", "verde": "#4f9e5d", "pino": "#2f6b5a",
    "azul_osc": "#264d6e", "azul": "#3e7fc1", "celeste": "#79c3e8", "gris": "#8b8fa3", "gris_osc": "#565a75",
    "pizarra": "#333852"}.items()}
CLARO = (214, 214, 200)
random.seed(7)


def lienzo(w, h, fondo=G.BG):
    return Image.new("RGB", (w, h), fondo)


def silueta_desde_mapa(mapa, color, fondo):
    im = lienzo(len(mapa[0]), len(mapa), fondo)
    for y, fila in enumerate(mapa):
        for x, ch in enumerate(fila):
            if ch == "#":
                im.putpixel((x, y), color)
    return im


# ---------------------------------------------------------------- fundamentos/ej1: siluetas por forma
def siluetas():
    w, h = 26, 32
    ims = []
    # redondo: cuerpo de pera, cabeza grande, brazos cortos
    a = lienzo(w, h, CLARO); d = ImageDraw.Draw(a)
    d.ellipse([6, 2, 19, 14], fill=P["negro"]); d.ellipse([4, 12, 21, 29], fill=P["negro"])
    d.ellipse([2, 17, 6, 22], fill=P["negro"]); d.ellipse([19, 17, 23, 22], fill=P["negro"])
    d.rectangle([7, 28, 10, 30], fill=P["negro"]); d.rectangle([15, 28, 18, 30], fill=P["negro"])
    ims.append(a)
    # cuadrado: hombros anchos, cabeza chica, base firme
    b = lienzo(w, h, CLARO); d = ImageDraw.Draw(b)
    d.rectangle([10, 2, 15, 7], fill=P["negro"]); d.rectangle([3, 8, 22, 20], fill=P["negro"])
    d.rectangle([1, 9, 3, 19], fill=P["negro"]); d.rectangle([22, 9, 24, 19], fill=P["negro"])
    d.rectangle([5, 20, 11, 30], fill=P["negro"]); d.rectangle([14, 20, 20, 30], fill=P["negro"])
    ims.append(b)
    # triangular: puntas hacia afuera, base estrecha, arma
    c = lienzo(w, h, CLARO); d = ImageDraw.Draw(c)
    d.polygon([(13, 1), (16, 7), (10, 7)], fill=P["negro"])
    d.polygon([(8, 3), (10, 7), (7, 7)], fill=P["negro"]); d.polygon([(18, 3), (19, 7), (16, 7)], fill=P["negro"])
    d.polygon([(3, 8), (23, 8), (15, 22), (11, 22)], fill=P["negro"])
    d.polygon([(1, 6), (5, 9), (3, 11)], fill=P["negro"]); d.polygon([(25, 6), (21, 9), (23, 11)], fill=P["negro"])
    d.line([(11, 22), (9, 30)], fill=P["negro"], width=2); d.line([(15, 22), (17, 30)], fill=P["negro"], width=2)
    d.line([(23, 12), (25, 1)], fill=P["negro"])
    ims.append(c)
    G.save(G.panel(ims, ["círculo: amable", "cuadrado: fuerte", "triángulo: peligroso"], 6),
           "fundamentos/ej1/siluetas_formas.png")


# ---------------------------------------------------------------- formas iluminadas (fundamentos/ej3, luz/ej1)
RAMPA = [P["negro"], P["violeta"], P["rojo"], P["naranja"], P["amarillo"], P["crema"]]
LUZ = (-0.55, -0.6, 0.58)
nl = math.sqrt(sum(v * v for v in LUZ)); LUZ = tuple(v / nl for v in LUZ)


def idx(lam):
    return min(5, 1 + int((max(0.0, lam) ** 1.2) * 5))


def cubo(modo):
    im = lienzo(28, 28)
    top = [(4, 8), (14, 3), (24, 8), (14, 13)]
    izq = [(4, 8), (14, 13), (14, 25), (4, 20)]
    der = [(14, 13), (24, 8), (24, 20), (14, 25)]
    d = ImageDraw.Draw(im)
    if modo == "pillow":
        for poly in (top, izq, der):
            d.polygon(poly, fill=RAMPA[3])
        d.polygon([(8, 9), (14, 6), (20, 9), (14, 11)], fill=RAMPA[4])
        d.polygon([(7, 12), (12, 15), (12, 21), (7, 18)], fill=RAMPA[4])
        d.polygon([(16, 15), (21, 12), (21, 18), (16, 21)], fill=RAMPA[4])
    else:
        d.polygon(top, fill=RAMPA[5]); d.polygon(izq, fill=RAMPA[3]); d.polygon(der, fill=RAMPA[1])
    for poly in (top, izq, der):
        d.line(poly + [poly[0]], fill=RAMPA[0])
    return im


def cilindro(modo):
    im = lienzo(24, 30)
    cx, r = 11.5, 8
    for y in range(6, 26):
        for x in range(24):
            dx = (x + 0.5 - cx) / r
            if abs(dx) >= 1:
                continue
            if modo == "pillow":
                k = 1 + int((1 - abs(dx)) * 4)
            else:
                nz = math.sqrt(1 - dx * dx)
                k = idx(dx * LUZ[0] + nz * LUZ[2] * 0.9)
            im.putpixel((x, y), RAMPA[min(5, k)])
    d = ImageDraw.Draw(im)
    d.ellipse([3, 2, 20, 9], fill=RAMPA[3] if modo == "pillow" else RAMPA[5])
    d.ellipse([3, 2, 20, 9], outline=RAMPA[0])
    d.arc([3, 21, 20, 29], 0, 180, fill=RAMPA[0])
    d.line([(3, 6), (3, 25)], fill=RAMPA[0]); d.line([(20, 6), (20, 25)], fill=RAMPA[0])
    return im


def esfera_con_sombra(contraluz=False):
    base = G.esfera("luz") if not contraluz else lienzo(28, 28)
    im = lienzo(32, 34)
    d = ImageDraw.Draw(im)
    d.ellipse([10, 26, 30, 32], fill=P["pizarra"])          # sombra proyectada abajo a la derecha
    d.ellipse([12, 27, 22, 30], fill=P["negro"])            # oclusión en el contacto
    if contraluz:
        dd = ImageDraw.Draw(base)
        dd.ellipse([2, 2, 25, 25], fill=P["violeta"])
        dd.arc([2, 2, 25, 25], 180, 300, fill=P["amarillo"])  # rim light arriba a la izquierda (luz de atrás)
        dd.arc([3, 3, 24, 24], 200, 280, fill=P["naranja"])
    im.paste(base, (2, 2))
    return im


def formas_luz():
    G.save(G.panel([esfera_con_sombra(), cubo("luz"), cilindro("luz"), esfera_con_sombra(True)],
                   ["esfera", "cubo", "cilindro", "contraluz"], 6), "fundamentos/ej3/formas_iluminadas.png")
    G.save(G.panel([cubo("pillow"), cubo("luz"), cilindro("pillow"), cilindro("luz")],
                   ["✗ cubo pillow", "✓ cubo con luz", "✗ cilindro pillow", "✓ cilindro con luz"], 6),
           "luz/ej1/pillow_vs_luz_formas.png")


# ---------------------------------------------------------------- fundamentos/ej4: estudio de valor
def escena_juego():
    im = lienzo(64, 40, P["azul_osc"])
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 63, 14], fill=P["pizarra"])                  # cielo
    d.polygon([(0, 26), (14, 12), (30, 24), (46, 10), (63, 22), (63, 30), (0, 30)], fill=P["azul_osc"])
    d.rectangle([0, 30, 63, 39], fill=P["pino"])                     # piso
    d.line([(0, 30), (63, 30)], fill=P["lima"])                      # borde superior del piso
    for x in range(2, 64, 7):
        d.point((x, 33), fill=P["verde"]); d.point((x + 3, 36), fill=P["verde"])
    heroe = Image.open(os.path.join(G.OUT, "../../assets/sprites/heroe_16x16.png")).convert("RGBA")
    im.paste(heroe, (24, 15), heroe)
    return im


def posterizar(im, niveles=4):
    g = im.convert("L")
    grises = [0, 85, 170, 255]
    out = Image.new("RGB", im.size)
    for y in range(im.height):
        for x in range(im.width):
            v = g.getpixel((x, y))
            q = grises[min(niveles - 1, v * niveles // 256)]
            out.putpixel((x, y), (q, q, q))
    return out


def estudio_valor():
    e = escena_juego()
    G.save(G.panel([e, e.convert("L").convert("RGB"), posterizar(e)], ["color", "grises", "4 valores"], 5),
           "fundamentos/ej4/estudio_valor.png")


# ---------------------------------------------------------------- lineas/ej3: manzana con 4 contornos
MANZANA = [
    "..........##..........",
    ".........##...........",
    "......####.####.......",
    "....##############....",
    "...################...",
    "..##################..",
    "..##################..",
    ".####################.",
    ".####################.",
    ".####################.",
    ".####################.",
    ".####################.",
    "..##################..",
    "..##################..",
    "...################...",
    "....##############....",
    ".....#####..#####.....",
]


def manzana(tipo, fondo):
    w, h = len(MANZANA[0]) + 2, len(MANZANA) + 2
    im = lienzo(w, h, fondo)
    m = [[MANZANA[y][x] == "#" for x in range(w - 2)] for y in range(h - 2)]

    def dentro(x, y):
        return 0 <= x < w - 2 and 0 <= y < h - 2 and m[y][x]
    rojo, rojo_osc, rojo_cl, brillo = H("#c8443c"), H("#7a2430"), H("#e8735a"), H("#f6ecd2")
    for y in range(h - 2):
        for x in range(w - 2):
            if not m[y][x]:
                continue
            borde = not all(dentro(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            col = rojo
            if x + y < 12: col = rojo_cl
            if x > 13 and y > 8: col = rojo_osc
            if y <= 1: col = H("#5b3a29")                        # cabito
            if borde and y > 1:
                if tipo == "negro": col = P["negro"]
                elif tipo == "selout": col = rojo_osc if (x > 9 or y > 9) else rojo
                elif tipo == "color": col = H("#5a1e28")
            im.putpixel((x + 1, y + 1), col)
    im.putpixel((6, 6), brillo); im.putpixel((7, 6), brillo); im.putpixel((6, 7), brillo)
    return im


def manzanas():
    tipos = ["negro", "selout", "color", "sin"]
    fila_osc = [manzana(t, G.BG) for t in tipos]
    fila_cl = [manzana(t, CLARO) for t in tipos]
    G.save(G.panel(fila_cl, ["negro", "selout", "de color", "sin contorno"], 6), "lineas/ej3/manzanas_fondo_claro.png")
    G.save(G.panel(fila_osc, ["negro", "selout", "de color", "sin contorno"], 6), "lineas/ej3/manzanas_fondo_oscuro.png")


# ---------------------------------------------------------------- lineas/ej4: limpieza
def limpieza():
    antes = lienzo(24, 24); despues = lienzo(24, 24); marcado = lienzo(24, 24)
    ink = (240, 236, 220)
    sucio = [(8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3), (14, 4), (15, 4), (15, 5), (16, 5), (17, 6), (17, 7), (18, 8),
             (18, 9), (19, 10), (18, 11), (19, 12), (18, 13), (18, 14), (17, 15), (16, 16), (16, 17), (15, 18), (14, 18), (13, 19),
             (12, 19), (11, 19), (10, 19), (9, 18), (8, 18), (7, 17), (6, 16), (6, 15), (5, 14), (5, 13), (4, 12), (5, 11), (4, 10),
             (5, 9), (5, 8), (6, 7), (6, 6), (7, 5), (7, 4), (12, 11)]
    errores = [(15, 5), (17, 7), (19, 10), (19, 12), (16, 17), (6, 15), (4, 12), (4, 10), (7, 4), (12, 11)]
    limpio = [(9, 3), (10, 3), (11, 3), (12, 3), (13, 4), (14, 4), (15, 5), (16, 6), (17, 7), (17, 8), (18, 9), (18, 10),
              (18, 11), (18, 12), (18, 13), (17, 14), (17, 15), (16, 16), (15, 17), (14, 18), (13, 18), (12, 19), (11, 19),
              (10, 19), (9, 18), (8, 18), (7, 17), (6, 16), (5, 15), (5, 14), (4, 13), (4, 12), (4, 11), (4, 10), (5, 9),
              (5, 8), (6, 7), (7, 6), (7, 5), (8, 4)]
    for p in sucio:
        antes.putpixel(p, ink); marcado.putpixel(p, ink)
    for p in errores:
        marcado.putpixel(p, (240, 80, 80))
    for p in limpio:
        despues.putpixel(p, ink)
    G.save(G.panel([antes, marcado, despues], ["antes", "errores marcados", "✓ después"], 8), "lineas/ej4/limpieza.png")


# ---------------------------------------------------------------- luz/ej3: roca con y sin dithering
def roca(dither):
    im = lienzo(32, 32)
    osc, med, cl, bor = P["gris_osc"], P["gris"], H("#c2c3c7"), P["negro"]
    cx, cy, rx, ry = 15.5, 17, 13, 11
    rnd = random.Random(3)
    for y in range(32):
        for x in range(32):
            dx, dy = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            if dx * dx + dy * dy > 1 or y > 27:
                continue
            lam = -dx * 0.6 - dy * 0.7
            col = cl if lam > 0.35 else med if lam > -0.25 else osc
            im.putpixel((x, y), col)
    if dither:      # clusters irregulares de 2-4 px en la zona de transición
        for _ in range(26):
            x, y = rnd.randint(5, 26), rnd.randint(8, 26)
            c0 = im.getpixel((x, y))
            if c0 == G.BG:
                continue
            nuevo = osc if c0 == med and rnd.random() < 0.6 else (med if c0 == cl else cl if c0 == med else med)
            for ddx, ddy in rnd.sample([(0, 0), (1, 0), (0, 1), (1, 1), (-1, 0)], rnd.randint(2, 4)):
                if im.getpixel((x + ddx, y + ddy)) != G.BG:
                    im.putpixel((x + ddx, y + ddy), nuevo)
    src = im.copy()
    for y in range(1, 31):
        for x in range(1, 31):
            if src.getpixel((x, y)) != G.BG and any(src.getpixel((x + a, y + b)) == G.BG for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                im.putpixel((x, y), bor)
    return im


def rocas():
    G.save(G.panel([roca(False), roca(True)], ["sin dithering", "dithering por clusters"], 8), "luz/ej3/roca_dithering.png")


# ---------------------------------------------------------------- color/ej3: día, atardecer y noche
def paisaje(pal):
    im = lienzo(128, 72, pal["cielo1"])
    d = ImageDraw.Draw(im)
    for i, y in enumerate(range(0, 40, 10)):
        d.rectangle([0, y, 127, y + 9], fill=pal["cielo"][min(i, 3)])
    d.ellipse([pal["astro"][0] - 6, pal["astro"][1] - 6, pal["astro"][0] + 6, pal["astro"][1] + 6], fill=pal["astro_col"])
    d.polygon([(0, 46), (24, 28), (52, 44), (84, 24), (127, 42), (127, 72), (0, 72)], fill=pal["monte"])
    d.polygon([(0, 56), (40, 46), (90, 54), (127, 48), (127, 72), (0, 72)], fill=pal["colina"])
    d.rectangle([0, 62, 127, 71], fill=pal["piso"])
    d.rectangle([80, 44, 100, 60], fill=pal["casa"]); d.polygon([(77, 45), (90, 35), (103, 45)], fill=pal["techo"])
    d.rectangle([86, 50, 90, 54], fill=pal["ventana"]); d.rectangle([92, 52, 96, 60], fill=pal["sombra"])
    d.rectangle([24, 44, 27, 62], fill=pal["tronco"]); d.ellipse([16, 30, 36, 48], fill=pal["copa"])
    d.ellipse([22, 33, 30, 40], fill=pal["copa_luz"])
    return im


def dia_tarde_noche():
    dia = dict(cielo1=H("#79c3e8"), cielo=[H("#3e7fc1"), H("#5aa1d8"), H("#79c3e8"), H("#a9dcf0")], astro=(108, 12),
               astro_col=H("#f6ecd2"), monte=H("#5b7fa6"), colina=H("#4f9e5d"), piso=H("#2f6b5a"), casa=H("#d9b38c"),
               techo=H("#9c4a4a"), ventana=H("#264d6e"), sombra=H("#5d3a5a"), tronco=H("#5d3a5a"), copa=H("#2f6b5a"),
               copa_luz=H("#a7d66b"))
    tarde = dict(cielo1=H("#f2c25c"), cielo=[H("#5d3a5a"), H("#9c4a4a"), H("#d9763b"), H("#f2c25c")], astro=(64, 40),
                 astro_col=H("#f6ecd2"), monte=H("#6b3d63"), colina=H("#7a4a4a"), piso=H("#3b2d4f"), casa=H("#c98a5a"),
                 techo=H("#5d3a5a"), ventana=H("#f2c25c"), sombra=H("#3b2d4f"), tronco=H("#3b2d4f"), copa=H("#4a2f45"),
                 copa_luz=H("#d9763b"))
    noche = dict(cielo1=H("#1a1c2c"), cielo=[H("#121322"), H("#1a1c2c"), H("#22253d"), H("#2c3150")], astro=(108, 12),
                 astro_col=H("#c9d4e8"), monte=H("#262a45"), colina=H("#1f3340"), piso=H("#151a26"), casa=H("#3e4766"),
                 techo=H("#2a2640"), ventana=H("#f2c25c"), sombra=H("#151a26"), tronco=H("#1a1c2c"), copa=H("#1d2b33"),
                 copa_luz=H("#2f4a52"))
    ims = [paisaje(p) for p in (dia, tarde, noche)]
    G.save(G.panel(ims, ["día", "atardecer", "noche"], 3), "color/ej3/dia_tarde_noche.png")
    G.save(G.panel([i.convert("L").convert("RGB") for i in ims], ["día (grises)", "atardecer (grises)", "noche (grises)"], 3),
           "color/ej3/dia_tarde_noche_grises.png")


# ---------------------------------------------------------------- color/ej4: simulación de daltonismo
# Matrices de simulación (Machado, Oliveira y Fernandes, 2009, severidad 1.0), en RGB lineal.
MATS = {
    "protanopia": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
    "deuteranopia": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
    "tritanopia": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]],
}


def _lin(c):
    c = c / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _srgb(c):
    c = max(0.0, min(1.0, c))
    return round(255 * (12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055))


def simular(im, m):
    out = Image.new("RGB", im.size)
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = (_lin(v) for v in im.getpixel((x, y)))
            out.putpixel((x, y), tuple(_srgb(m[i][0] * r + m[i][1] * g + m[i][2] * b) for i in range(3)))
    return out


def daltonismo():
    # par conflictivo: lava roja sobre pasto verde con el mismo valor; y la versión corregida
    def muestra(lava, pasto):
        im = lienzo(24, 12, pasto)
        d = ImageDraw.Draw(im)
        d.rectangle([8, 3, 15, 8], fill=lava)
        return im
    mal = muestra(H("#b5503c"), H("#5c8a3c"))
    bien = muestra(H("#f2a03c"), H("#2f5a2a"))
    ims, labs = [], []
    for nombre, im in (("mismo valor", mal), ("valores separados", bien)):
        ims += [im, simular(im, MATS["deuteranopia"])]
        labs += [nombre, "deuteranopia"]
    G.save(G.panel(ims, labs, 6), "color/ej4/daltonismo_lava_pasto.png")


# ---------------------------------------------------------------- tiles/ej1: pasto repetible
def tile_pasto():
    base, osc, cl, flor = P["verde"], P["pino"], P["lima"], P["amarillo"]
    t = Image.new("RGB", (16, 16), base)
    briznas = [(2, 3), (9, 1), (13, 6), (5, 9), (11, 12), (1, 13), (7, 14), (14, 15)]
    for x, y in briznas:
        t.putpixel((x % 16, y % 16), cl); t.putpixel((x % 16, (y + 1) % 16), osc)
    for x, y in [(4, 5), (12, 9), (8, 7), (0, 10), (15, 2)]:
        t.putpixel((x, y), osc)
    var = t.copy(); var.putpixel((6, 4), flor); var.putpixel((7, 4), flor); var.putpixel((6, 5), P["crema"])
    area = Image.new("RGB", (48, 48))
    for j in range(3):
        for i in range(3):
            area.paste(var if (i, j) == (1, 2) else t, (i * 16, j * 16))
    G.save(G.panel([t, var, area], ["base", "variación", "3×3 repetido"], 6), "tiles/ej1/pasto_repetible.png")


# ---------------------------------------------------------------- ui/ej2: panel 9-slice
def nine_slice():
    p = Image.new("RGBA", (24, 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(p)
    d.rectangle([1, 1, 22, 22], fill=P["pizarra"]); d.rectangle([0, 2, 23, 21], fill=P["pizarra"]); d.rectangle([2, 0, 21, 23], fill=P["pizarra"])
    d.rectangle([2, 2, 21, 21], outline=P["gris"]); d.rectangle([3, 3, 20, 20], fill=P["violeta"])
    for x, y in ((3, 3), (20, 3), (3, 20), (20, 20)):
        d.point((x, y), fill=P["amarillo"])

    def escalar(w, h):
        out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        b = 8
        for (sx0, sx1, dx0, dx1) in ((0, b, 0, b), (b, 24 - b, b, w - b), (24 - b, 24, w - b, w)):
            for (sy0, sy1, dy0, dy1) in ((0, b, 0, b), (b, 24 - b, b, h - b), (24 - b, 24, h - b, h)):
                pieza = p.crop((sx0, sy0, sx1, sy1))
                pw, ph = sx1 - sx0, sy1 - sy0
                for yy in range(dy0, dy1, ph):          # repetir (tile), no estirar
                    for xx in range(dx0, dx1, pw):
                        out.paste(pieza.crop((0, 0, min(pw, dx1 - xx), min(ph, dy1 - yy))), (xx, yy))
        return out

    def fondo(im):
        f = lienzo(im.width + 4, im.height + 4); f.paste(im, (2, 2), im); return f
    guia = fondo(p.copy()); d2 = ImageDraw.Draw(guia)
    for v in (10, 18):
        d2.line([(v, 0), (v, guia.height - 1)], fill=(240, 80, 80)); d2.line([(0, v), (guia.width - 1, v)], fill=(240, 80, 80))
    G.save(G.panel([guia, fondo(escalar(48, 24)), fondo(escalar(40, 40)), fondo(escalar(80, 32))],
                   ["24×24 con cortes", "48×24", "40×40", "80×32"], 5), "ui/ej2/panel_nine_slice.png")


# ---------------------------------------------------------------- vfx/ej3: explosión de 12 frames
def explosion():
    W = 48
    cols = dict(b=P["crema"], a=P["amarillo"], n=P["naranja"], r=P["rojo"], h=P["gris_osc"], hc=P["gris"], o=P["negro"])
    rnd = random.Random(11)
    escombros = [(rnd.uniform(-1, 1), rnd.uniform(-1.4, -0.4)) for _ in range(6)]
    frames = []
    for f in range(12):
        im = lienzo(W, W); d = ImageDraw.Draw(im); c = 24
        if f == 0:
            d.ellipse([c - 3, c - 3, c + 3, c + 3], fill=cols["b"])
        elif f == 1:
            d.ellipse([c - 14, c - 14, c + 14, c + 14], fill=cols["b"])
        elif f in (2, 3):
            r = 12 + (f - 2) * 4
            d.ellipse([c - r, c - r, c + r, c + r], fill=cols["n"]); d.ellipse([c - r + 4, c - r + 4, c + r - 4, c + r - 4], fill=cols["a"])
            d.ellipse([c - 4, c - 4, c + 4, c + 4], fill=cols["b"])
        elif f in (4, 5):
            r = 17
            for k in range(7):
                a = k * 2 * math.pi / 7; x, y = c + math.cos(a) * 12, c + math.sin(a) * 12 - (f - 4) * 2
                d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=cols["h"])
            d.ellipse([c - r + 5, c - r + 5, c + r - 5, c + r - 5], fill=cols["r"]); d.ellipse([c - 7, c - 7, c + 7, c + 7], fill=cols["n"])
        else:
            t = f - 6
            for k in range(6):
                a = k * 2 * math.pi / 6 + 0.3; rr = 10 + t * 1.5; rad = max(1, 8 - t * 1.4)
                x, y = c + math.cos(a) * rr, c + math.sin(a) * rr - t * 3
                d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=cols["h"] if t < 4 else cols["hc"])
                if rad > 3:
                    d.ellipse([x - rad + 2, y - rad, x + rad - 2, y - 1], fill=cols["hc"])
        if 4 <= f <= 9:
            t = f - 3
            for vx, vy in escombros:
                x = c + vx * 4 * t; y = c + vy * 4 * t + 0.6 * t * t
                if 0 <= x < W and 0 <= y < W:
                    d.rectangle([x, y, x + 1, y + 1], fill=cols["o"])
        frames.append(im)
    dur = [40, 40, 50, 50, 60, 60, 70, 70, 80, 80, 90, 100]
    G.save_gif(frames, dur, 4, "vfx/ej3/explosion.gif")
    G.save(G.panel(frames[:6], [str(i + 1) for i in range(6)], 3), "vfx/ej3/explosion_frames_1_6.png")
    G.save(G.panel(frames[6:], [str(i + 7) for i in range(6)], 3), "vfx/ej3/explosion_frames_7_12.png")


# ---------------------------------------------------------------- animacion/ej1: pelota liviana vs pesada (alturas)
def pelotas():
    W, H2 = 20, 34
    piso = P["gris_osc"]

    def frame(cy, w, h, col, sombra):
        im = lienzo(W, H2); d = ImageDraw.Draw(im)
        d.line([(0, 31), (W, 31)], fill=piso)
        x0 = W // 2 - w // 2; y0 = min(cy - h // 2, 31 - h)
        d.ellipse([x0, y0, x0 + w - 1, y0 + h - 1], fill=sombra); d.ellipse([x0 + 1, y0, x0 + w - 2, y0 + h - 2], fill=col)
        return im
    liv = [(5, 8, 8), (8, 8, 8), (14, 7, 9), (22, 7, 10), (28, 11, 5), (22, 7, 10), (14, 7, 9), (8, 8, 8)]
    pes = [(13, 10, 10), (17, 10, 10), (22, 10, 10), (26, 10, 10), (26, 11, 9), (24, 10, 10), (26, 10, 10), (26, 10, 10)]
    fl = [frame(*k, P["naranja"], P["rojo"]) for k in liv]
    fp = [frame(*k, P["gris"], P["pizarra"]) for k in pes]
    comb = []
    for a, b in zip(fl, fp):
        im = lienzo(W * 2 + 4, H2); im.paste(a, (0, 0)); im.paste(b, (W + 4, 0)); comb.append(im)
    G.save_gif(comb, [100, 70, 60, 50, 90, 50, 60, 70], 6, "animacion/ej1/liviana_vs_pesada.gif")


if __name__ == "__main__":
    siluetas(); formas_luz(); estudio_valor(); manzanas(); limpieza(); rocas(); dia_tarde_noche()
    daltonismo(); tile_pasto(); nine_slice(); explosion(); pelotas()
    print("listo")
