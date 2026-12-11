"""Genera las imágenes de ejemplo de la carrera de pixel art.
Todo se dibuja a resolución nativa y se escala con vecino más cercano.
Uso: python generar_assets.py ../assets   (requiere Pillow >= 10.1)"""
import math, os, sys, colorsys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
BG = (34, 32, 52)
try:
    FONT = ImageFont.truetype("DejaVuSans.ttf", 15)
except OSError:
    try:
        FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
    except OSError:
        FONT = ImageFont.load_default(size=15)   # puede no mostrar acentos


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def up(img, s):
    return img.resize((img.width * s, img.height * s), Image.NEAREST)


def panel(imgs, labels, scale, pad=16, title_h=28):
    """Junta varias imágenes (ya en resolución nativa) con un rótulo arriba de cada una."""
    ups = [up(i, scale) for i in imgs]
    w = sum(u.width for u in ups) + pad * (len(ups) + 1)
    h = max(u.height for u in ups) + pad * 2 + title_h
    canvas = Image.new("RGB", (w, h), (24, 22, 36))
    d = ImageDraw.Draw(canvas)
    x = pad
    for u, lab in zip(ups, labels):
        col = (120, 220, 120) if lab.startswith("✓") else (240, 110, 110) if lab.startswith("✗") else (230, 230, 230)
        lab = lab.replace("✓", "BIEN:").replace("✗", "MAL:")
        d.text((x, pad // 2), lab, fill=col, font=FONT)
        canvas.paste(u, (x, pad + title_h - 8))
        x += u.width + pad
    return canvas


def save(img, path):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p)


def save_gif(frames, durations, scale, path):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fr = [up(f, scale).convert("P", palette=Image.ADAPTIVE, colors=32) for f in frames]
    fr[0].save(p, save_all=True, append_images=fr[1:], duration=durations, loop=0, disposal=2)


# ---------------------------------------------------------------- líneas
def jaggies():
    ink = (240, 236, 220)
    mal = Image.new("RGB", (24, 12), BG)
    bien = Image.new("RGB", (24, 12), BG)
    # mal: escalones irregulares
    pasos = [3, 1, 4, 2, 1, 3, 2, 4, 1, 3]
    x, y = 0, 11
    for p in pasos:
        for _ in range(p):
            if x < 24 and y >= 0:
                mal.putpixel((x, y), ink)
            x += 1
        y -= 1
    # bien: escalones regulares de 2 (pendiente 1:2)
    x, y = 0, 11
    while x < 24 and y >= 0:
        for _ in range(2):
            if x < 24:
                bien.putpixel((x, y), ink)
            x += 1
        y -= 1
    save(panel([mal, bien], ["✗ escalones irregulares", "✓ patrón constante 2:1"], 10), "lineas/jaggies.png")


def doubles():
    ink = (240, 236, 220)
    mal = Image.new("RGB", (14, 14), BG)
    bien = Image.new("RGB", (14, 14), BG)
    for i in range(12):
        bien.putpixel((1 + i, 12 - i), ink)
        mal.putpixel((1 + i, 12 - i), ink)
        if i % 2 == 0:  # pixeles dobles en las esquinas (trazo no "pixel perfect")
            mal.putpixel((2 + i, 12 - i), ink)
    save(panel([mal, bien], ["✗ dobles (L)", "✓ pixel perfect"], 12), "lineas/pixel_perfect.png")


def curvas():
    ink = (240, 236, 220)
    mal = Image.new("RGB", (20, 20), BG)
    bien = Image.new("RGB", (20, 20), BG)
    # bien: arco con segmentos 4-2-1-1-2-4 (progresión suave)
    segs = [4, 2, 1, 1]
    x, y = 2, 2
    pts = []
    for s in segs:  # horizontal largo -> vertical
        for _ in range(s):
            pts.append((x, y)); x += 1
        y += 1
    for s in reversed(segs[:-1]):
        for _ in range(s):
            pts.append((x - 1, y)); y += 1
        x += 1
    for p in pts:
        if 0 <= p[0] < 20 and 0 <= p[1] < 20:
            bien.putpixel(p, ink)
    # mal: progresión irregular 4-1-3-1-2
    segs_m = [4, 1, 3, 1, 1]
    x, y = 2, 2
    pts = []
    for s in segs_m:
        for _ in range(s):
            pts.append((x, y)); x += 1
        y += 1
    for s in [1, 3, 1, 2]:
        for _ in range(s):
            pts.append((x - 1, y)); y += 1
        x += 1
    for p in pts:
        if 0 <= p[0] < 20 and 0 <= p[1] < 20:
            mal.putpixel(p, ink)
    save(panel([mal, bien], ["✗ 4-1-3-1", "✓ 4-2-1-1-2-4"], 12), "lineas/curvas.png")


# ---------------------------------------------------------------- color
def rampa(n, h0, h1, s0, s1, v0, v1):
    out = []
    for i in range(n):
        t = i / (n - 1)
        h = (h0 + (h1 - h0) * t) % 1
        s = s0 + (s1 - s0) * t
        v = v0 + (v1 - v0) * t
        out.append(tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v)))
    return out


def rampas():
    plana = rampa(6, 0.33, 0.33, 0.6, 0.6, 0.15, 0.95)       # solo cambia el valor
    shift = rampa(6, 0.70, 0.17, 0.65, 0.45, 0.18, 0.97)     # sombras frías, luces cálidas
    shift[2:4] = [tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, 0.7, v)) for h, v in ((0.42, 0.55), (0.30, 0.72))]
    imgs = []
    for r in (plana, shift):
        im = Image.new("RGB", (len(r) * 4, 4))
        for i, c in enumerate(r):
            for x in range(4):
                for y in range(4):
                    im.putpixel((i * 4 + x, y), c)
        imgs.append(im)
    save(panel(imgs, ["✗ solo valor (sin hue shift)", "✓ con hue shift"], 12), "color/rampa_hue_shift.png")
    return plana, shift


PALETA = ["#1a1c2c", "#3b2d4f", "#5d3a5a", "#9c4a4a", "#d9763b", "#f2c25c", "#f6ecd2", "#a7d66b",
          "#4f9e5d", "#2f6b5a", "#264d6e", "#3e7fc1", "#79c3e8", "#8b8fa3", "#565a75", "#333852"]


def paleta():
    cols = [hexc(h) for h in PALETA]
    im = Image.new("RGB", (8 * 6, 2 * 6))
    for i, c in enumerate(cols):
        x0, y0 = (i % 8) * 6, (i // 8) * 6
        for x in range(6):
            for y in range(6):
                im.putpixel((x0 + x, y0 + y), c)
    save(up(im, 10), "color/paleta_curso_16.png")
    # archivo .hex para importar en Aseprite / Lospec
    with open(os.path.join(OUT, "color", "paleta_curso_16.hex"), "w") as f:
        f.write("\n".join(h.lstrip("#") for h in PALETA) + "\n")
    with open(os.path.join(OUT, "color", "paleta_curso_16.gpl"), "w") as f:
        f.write("GIMP Palette\nName: Paleta del curso 16\nColumns: 8\n#\n")
        for h in PALETA:
            r, g, b = hexc(h)
            f.write(f"{r:3d} {g:3d} {b:3d}\t{h}\n")


def valores():
    """Chequeo de valor: imagen en color y en escala de grises."""
    cols = [hexc(h) for h in PALETA]
    im = Image.new("RGB", (8 * 6, 2 * 6))
    for i, c in enumerate(cols):
        for x in range(6):
            for y in range(6):
                im.putpixel(((i % 8) * 6 + x, (i // 8) * 6 + y), c)
    gris = im.convert("L").convert("RGB")
    save(panel([im, gris], ["color", "valor (escala de grises)"], 8), "color/chequeo_valor.png")


# ---------------------------------------------------------------- luz y volumen
RAMPA_ESFERA = [hexc(h) for h in ["#1a1c2c", "#3b2d4f", "#9c4a4a", "#d9763b", "#f2c25c", "#f6ecd2"]]


def esfera(modo, n=24):
    im = Image.new("RGB", (n + 4, n + 4), BG)
    c = (n + 3) / 2
    r = n / 2
    luz = (-0.55, -0.6, 0.58)
    norm = math.sqrt(sum(v * v for v in luz))
    luz = tuple(v / norm for v in luz)
    for y in range(n + 4):
        for x in range(n + 4):
            dx, dy = (x + 0.5 - c) / r, (y + 0.5 - c) / r
            d2 = dx * dx + dy * dy
            if d2 > 1:
                continue
            if d2 > (1 - 1.3 / r) ** 2:      # contorno limpio igual en las dos esferas
                im.putpixel((x, y), RAMPA_ESFERA[0])
                continue
            if modo == "pillow":
                t = 1 - math.sqrt(d2)  # más claro al centro, oscuro en el borde
                idx = min(5, 1 + int(t * 5))
            else:
                dz = math.sqrt(1 - d2)
                lam = max(0, dx * luz[0] + dy * luz[1] + dz * luz[2])
                idx = min(5, 1 + int((lam ** 1.2) * 5))
            im.putpixel((x, y), RAMPA_ESFERA[idx])
    if modo != "pillow":  # limpiar píxeles huérfanos (ningún vecino del mismo color)
        from collections import Counter
        src = im.copy()
        for y in range(1, n + 3):
            for x in range(1, n + 3):
                c0 = src.getpixel((x, y))
                vec = [src.getpixel((x + a, y + b)) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                if c0 != BG and c0 not in vec:
                    im.putpixel((x, y), Counter(v for v in vec if v != BG).most_common(1)[0][0] if any(v != BG for v in vec) else BG)
    return im


def sombreado():
    save(panel([esfera("pillow"), esfera("luz")], ["✗ pillow shading", "✓ luz direccional"], 8), "luz/pillow_shading.png")


BAYER4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def dithering():
    a, b = hexc("#264d6e"), hexc("#79c3e8")
    w, h = 48, 12
    sin = Image.new("RGB", (w, h))
    bay = Image.new("RGB", (w, h))
    for x in range(w):
        t = x / (w - 1)
        for y in range(h):
            sin.putpixel((x, y), b if t > 0.5 else a)
            bay.putpixel((x, y), b if t * 16 > BAYER4[y % 4][x % 4] + 0.5 else a)
    # patrones sueltos
    pats = Image.new("RGB", (40, 8), a)
    for i, nivel in enumerate([2, 4, 8, 12, 14]):
        for x in range(8):
            for y in range(8):
                if BAYER4[y % 4][x % 4] < nivel:
                    pats.putpixel((i * 8 + x, y), b)
    save(panel([sin, bay], ["banding", "dithering ordenado (Bayer 4x4)"], 8), "luz/dithering_gradiente.png")
    save(panel([pats], ["patrones 12% · 25% · 50% · 75% · 88%"], 12), "luz/dithering_patrones.png")


def antialias():
    ink, bg = hexc("#f6ecd2"), hexc("#264d6e")
    mid = tuple((i + j) // 2 for i, j in zip(ink, bg))
    q1 = tuple((i + 3 * j) // 4 for i, j in zip(ink, bg))
    sin = Image.new("RGB", (16, 16), bg)
    con = Image.new("RGB", (16, 16), bg)
    # cuarto de círculo de radio 13
    for x in range(16):
        for y in range(16):
            d = math.hypot(x + 0.5, y + 0.5)
            cov = max(0, min(1, (13.6 - d) * 1.0 + 0.5)) - max(0, min(1, (12.4 - d) + 0.5))
            if cov > 0.5:
                sin.putpixel((x, 15 - y), ink)
            if cov > 0.8:
                con.putpixel((x, 15 - y), ink)
            elif cov > 0.45:
                con.putpixel((x, 15 - y), mid)
            elif cov > 0.2:
                con.putpixel((x, 15 - y), q1)
    save(panel([sin, con], ["sin anti-aliasing", "con anti-aliasing manual"], 12), "luz/antialiasing.png")


# ---------------------------------------------------------------- animación
def pelota():
    W, H = 24, 32
    col, sombra, piso = hexc("#d9763b"), hexc("#9c4a4a"), hexc("#565a75")
    # (y del centro, ancho, alto) — caída con ease-in, squash en el piso, rebote ease-out
    keys = [(6, 8, 8), (8, 8, 8), (13, 7, 9), (20, 7, 10), (26, 10, 6), (20, 7, 10), (13, 7, 9), (8, 8, 8)]
    frames = []
    for cy, w, h in keys:
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        d.line([(0, 29), (W, 29)], fill=piso)
        x0 = W // 2 - w // 2
        y0 = min(cy - h // 2, 29 - h)
        d.ellipse([x0, y0, x0 + w - 1, y0 + h - 1], fill=col)
        d.ellipse([x0 + 1, y0 + h // 2, x0 + w - 2, y0 + h - 1], fill=sombra)
        d.ellipse([x0 + 1, y0 + 1, x0 + w - 3, y0 + h - 2], fill=col)
        frames.append(im)
    save_gif(frames, [100, 70, 60, 50, 90, 50, 60, 70], 8, "animacion/pelota_squash.gif")
    save(panel(frames, [str(i + 1) for i in range(len(frames))], 4), "animacion/pelota_frames.png")


def slime():
    W, H = 20, 16
    o, c1, c2, c3 = hexc("#1a1c2c"), hexc("#2f6b5a"), hexc("#4f9e5d"), hexc("#a7d66b")
    formas = [(14, 9), (15, 8), (14, 9), (13, 10)]  # (ancho, alto): respiración
    frames = []
    for w, h in formas:
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        x0, y1 = (W - w) // 2, 14
        y0 = y1 - h + 1
        d.ellipse([x0, y0, x0 + w - 1, y1 + 3], fill=o)
        d.ellipse([x0 + 1, y0 + 1, x0 + w - 2, y1 + 2], fill=c1)
        d.ellipse([x0 + 1, y0 + 1, x0 + w - 3, y1], fill=c2)
        im.putpixel((x0 + 3, y0 + 2), c3)
        im.putpixel((x0 + 4, y0 + 2), c3)
        im.putpixel((x0 + 3, y0 + 3), c3)
        ey = y0 + h // 2
        im.putpixel((W // 2 - 2, ey), o)
        im.putpixel((W // 2 + 2, ey), o)
        d.rectangle([0, 15, W, 15], fill=BG)
        d.line([(x0, 15), (x0 + w - 1, 15)], fill=o)
        frames.append(im)
    save_gif(frames, [180, 140, 180, 140], 10, "animacion/slime_idle.gif")
    save(panel(frames, ["1", "2", "3", "4"], 6), "animacion/slime_frames.png")


# ---------------------------------------------------------------- tiles
def autotile16():
    """Plantilla 2-corner (Wang) de 16 tiles: pasto (1) sobre tierra (0)."""
    T = 8
    tierra, tierra2 = hexc("#5d3a5a"), hexc("#9c4a4a")
    pasto, pasto2 = hexc("#4f9e5d"), hexc("#a7d66b")
    im = Image.new("RGB", (4 * T, 4 * T))
    for idx in range(16):
        nw, ne, sw, se = (idx >> 3) & 1, (idx >> 2) & 1, (idx >> 1) & 1, idx & 1
        tx, ty = (idx % 4) * T, (idx // 4) * T
        for y in range(T):
            for x in range(T):
                q = (nw if y < T / 2 else sw) if x < T / 2 else (ne if y < T / 2 else se)
                base = pasto if q else tierra
                # detalles en clusters (no ruido): matas de pasto y piedritas fijas por tile
                if q and (x, y) in ((2, 1), (3, 1), (2, 2), (6, 5), (5, 6), (6, 6)):
                    base = pasto2
                if not q and (x, y) in ((5, 2), (6, 2), (1, 5), (2, 5), (2, 6)):
                    base = tierra2
                im.putpixel((tx + x, ty + y), base)
    grid = up(im, 12)
    d = ImageDraw.Draw(grid)
    for i in range(1, 4):
        d.line([(i * T * 12, 0), (i * T * 12, grid.height)], fill=(20, 20, 20))
        d.line([(0, i * T * 12), (grid.width, i * T * 12)], fill=(20, 20, 20))
    save(grid, "tiles/autotile_2corner_16.png")


def tileset_plataforma():
    """3x3 de plataforma con borde de pasto + tile central repetible."""
    T = 16
    o, t1, t2, t3 = hexc("#1a1c2c"), hexc("#3b2d4f"), hexc("#5d3a5a"), hexc("#9c4a4a")
    g1, g2, g3 = hexc("#2f6b5a"), hexc("#4f9e5d"), hexc("#a7d66b")
    im = Image.new("RGB", (3 * T, 3 * T))
    for ty in range(3):
        for tx in range(3):
            for y in range(T):
                for x in range(T):
                    gx, gy = tx * T + x, ty * T + y
                    c = t2
                    # piedras como clusters de 3-4 px con luz arriba y sombra abajo
                    for px, py in ((3, 7), (10, 11), (12, 5), (5, 13)):
                        if (x, y) in ((px, py), (px + 1, py)):
                            c = t3
                        elif (x, y) in ((px, py + 1), (px + 1, py + 1), (px + 2, py + 1)):
                            c = t1
                    if ty == 0 and y < 4:
                        c = g2 if y > 0 else g3
                        if y == 3 and x % 3 == 0:
                            c = g1
                    if ty == 0 and y == 0 and x % 4 == 1:
                        c = g2
                    borde = (tx == 0 and x == 0) or (tx == 2 and x == T - 1) or (ty == 2 and y == T - 1)
                    if borde:
                        c = o
                    im.putpixel((gx, gy), c)
    save(up(im, 6), "tiles/plataforma_3x3.png")


# ---------------------------------------------------------------- perspectiva
def isometrico():
    W, H = 40, 30
    im = Image.new("RGB", (W, H), BG)
    top, izq, der, o = hexc("#a7d66b"), hexc("#4f9e5d"), hexc("#2f6b5a"), hexc("#1a1c2c")
    cx, cy, s = 20, 6, 8  # cubo con aristas en 2:1
    for y in range(H):
        for x in range(W):
            dx = x - cx
            # cara superior: rombo
            if abs(dx) / 2 + abs(y - (cy + s // 2 * 1)) <= s // 2 * 1 + 0.01 and y <= cy + s:
                pass
    d = ImageDraw.Draw(im)
    a = (cx, cy)
    b = (cx + 2 * s, cy + s)
    c = (cx, cy + 2 * s)
    e = (cx - 2 * s, cy + s)
    h = 10
    d.polygon([e, c, (c[0], c[1] + h), (e[0], e[1] + h)], fill=izq)
    d.polygon([c, b, (b[0], b[1] + h), (c[0], c[1] + h)], fill=der)
    d.polygon([a, b, c, e], fill=top)
    # aristas superiores en patrón 2:1 exacto
    for i in range(2 * s):
        im.putpixel((cx - i, cy + i // 2), o)
        im.putpixel((cx + i, cy + i // 2), o)
    save(up(im, 10), "perspectiva/cubo_isometrico.png")
    linea = Image.new("RGB", (16, 8), BG)
    for i in range(16):
        linea.putpixel((i, 7 - i // 2), hexc("#f6ecd2"))
    save(panel([linea], ["línea isométrica 2:1"], 14), "perspectiva/linea_2_1.png")


# ---------------------------------------------------------------- sprite de ejemplo
SPRITE = [
    "................",
    ".....oooooo.....",
    "....ohhhhhho....",
    "...ohhhhhhhho...",
    "...ohssssssho...",
    "...osseesseso...",
    "...osssssssso...",
    "....osssssso....",
    "...occcccccco...",
    "..occCccccCcco..",
    "..oscccccccsso..",
    "...occcccccco...",
    "....obbo.obbo...",
    "....obbo.obbo...",
    "...oBBBo.oBBBo..",
    "................",
]
SPRITE_COL = {"o": "#1a1c2c", "h": "#5d3a5a", "s": "#f2c25c", "e": "#1a1c2c", "c": "#3e7fc1",
              "C": "#79c3e8", "b": "#565a75", "B": "#333852"}


def sprite_ejemplo():
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for y, fila in enumerate(SPRITE):
        for x, ch in enumerate(fila):
            if ch in SPRITE_COL:
                im.putpixel((x, y), hexc(SPRITE_COL[ch]) + (255,))
    save(up(im, 1), "sprites/heroe_16x16.png")       # tamaño real, para usar en motores
    bg = Image.new("RGB", (16, 16), BG)
    bg.paste(im, (0, 0), im)
    sil = Image.new("RGB", (16, 16), BG)
    for y in range(16):
        for x in range(16):
            if im.getpixel((x, y))[3]:
                sil.putpixel((x, y), (240, 236, 220))
    save(panel([bg, sil], ["sprite", "silueta"], 10), "sprites/heroe_silueta.png")


def escala_entera():
    im = Image.open(os.path.join(OUT, "sprites/heroe_16x16.png")).convert("RGBA")
    base = Image.new("RGB", (16, 16), BG)
    base.paste(im, (0, 0), im)
    entero = base.resize((48, 48), Image.NEAREST)
    frac = base.resize((40, 40), Image.NEAREST)       # x2,5 -> pixeles desparejos
    blur = base.resize((48, 48), Image.BILINEAR)
    save(panel([entero, frac, blur], ["✓ x3 entero", "✗ x2,5 no entero", "✗ filtro bilineal"], 4), "motores/escalado.png")


if __name__ == "__main__":
    jaggies(); doubles(); curvas()
    rampas(); paleta(); valores()
    sombreado(); dithering(); antialias()
    pelota(); slime()
    autotile16(); tileset_plataforma()
    isometrico()
    sprite_ejemplo(); escala_entera()
    for r, _, fs in os.walk(OUT):
        for f in sorted(fs):
            print(os.path.relpath(os.path.join(r, f), OUT))
