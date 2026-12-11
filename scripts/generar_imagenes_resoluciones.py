"""Genera las imágenes de referencia de ejercicios/resultados.
Uso: python generar_imagenes_resoluciones.py ../ejercicios/resultados
(requiere haber generado antes los assets con generar_assets.py ../assets)"""
import sys, os, colorsys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generar_assets as G
R = sys.argv[1]
G.OUT = R
ink = (240, 236, 220)

# pendientes: un panel por pendiente
def lin(patron, color=ink, w=24, h=12):
    im = G.Image.new("RGB", (w, h), G.BG); x, y, i = 0, h - 1, 0
    while x < w and y >= 0:
        for _ in range(patron[i % len(patron)]):
            if x < w: im.putpixel((x, y), color)
            x += 1
        y -= 1; i += 1
    return im
ims = [lin([1]), lin([2]), lin([3]), lin([4]), lin([1, 2]), lin([3, 1, 2, 4, 1], (240, 110, 110))]
G.save(G.panel(ims, ["1:1", "1:2", "1:3", "1:4", "2:3", "✗ irregular"], 8), "lineas/ej1/pendientes.png")

# círculos (algoritmo de punto medio) diámetros 5, 8, 12, 16, 24
def circulo(d):
    s = d + 2; c = (d - 1) / 2 + 1
    img = G.Image.new("RGB", (s, s), G.BG)
    r = d / 2
    for y in range(s):
        for x in range(s):
            dist = ((x - c) ** 2 + (y - c) ** 2) ** 0.5
            if r - 1 < dist <= r - 0.05 + 0.4:
                img.putpixel((x, y), ink)
    # limpiar dobles: quitar píxeles con vecino ortogonal en 2 direcciones perpendiculares
    src = img.copy()
    for y in range(1, s - 1):
        for x in range(1, s - 1):
            if src.getpixel((x, y)) != ink: continue
            h = src.getpixel((x - 1, y)) == ink or src.getpixel((x + 1, y)) == ink
            v = src.getpixel((x, y - 1)) == ink or src.getpixel((x, y + 1)) == ink
            dist = ((x - c) ** 2 + (y - c) ** 2) ** 0.5
            if h and v and dist > r - 0.2:
                img.putpixel((x, y), G.BG)
    return img
G.save(G.panel([circulo(d) for d in (5, 8, 12, 16, 24)], ["5", "8", "12", "16", "24"], 8), "lineas/ej2/circulos.png")

# rampas por material
mats = {
 "piel":   (0.97, 0.10, 0.55, 0.35, 0.30, 0.98),
 "pasto":  (0.55, 0.20, 0.70, 0.55, 0.20, 0.92),
 "piedra": (0.70, 0.12, 0.30, 0.15, 0.20, 0.90),
 "metal":  (0.65, 0.55, 0.35, 0.10, 0.12, 1.00),
 "fuego":  (0.98, 0.15, 1.00, 0.55, 0.35, 1.00),
}
imgs = []
for nombre, (h0, h1, s0, s1, v0, v1) in mats.items():
    r = G.rampa(5, h0, h1 if h1 > h0 - 0.5 else h1 + 1, s0, s1, v0, v1)
    img = G.Image.new("RGB", (20, 4))
    for i, col in enumerate(r):
        for x in range(4):
            for y in range(4): img.putpixel((i * 4 + x, y), col)
    imgs.append(img)
G.save(G.panel(imgs, list(mats), 8), "color/ej1/rampas_materiales.png")

# héroe con restricciones NES y Game Boy
base = G.Image.open(os.path.join(R, "../../assets/sprites/heroe_16x16.png")).convert("RGBA")
def recolor(mapa, fondo=None):
    out = G.Image.new("RGB", (16, 16), fondo or G.BG)
    for y in range(16):
        for x in range(16):
            p = base.getpixel((x, y))
            if p[3]:
                ch = next(k for k, v in G.SPRITE_COL.items() if G.hexc(v) == p[:3])
                out.putpixel((x, y), mapa[ch])
    return out
nes = {"o": (0, 0, 0), "e": (0, 0, 0), "h": (0, 0, 0), "b": (0, 0, 0), "B": (0, 0, 0),
       "s": (252, 188, 176), "c": (0, 112, 236), "C": (252, 188, 176)}
gb = {"o": (15, 56, 15), "e": (15, 56, 15), "h": (48, 98, 48), "B": (15, 56, 15), "b": (48, 98, 48),
      "s": (155, 188, 15), "c": (48, 98, 48), "C": (139, 172, 15)}
nes_img = recolor(nes)
d = G.ImageDraw.Draw(nes_img)
G.save(G.panel([nes_img, recolor(gb, (139, 172, 15))], ["3 colores + transp.", "4 tonos"], 10), "introduccion/ej3/heroe_restricciones.png")
print("ok")
