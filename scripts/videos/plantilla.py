"""Videos de materia a partir de un guion: escenas genéricas (portada, imagen, gif, puntos, cierre)
dibujadas con el motor de Pixi. Las imágenes vienen del repositorio de la carrera."""
import re, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageSequence
from num2words import num2words
from motor import *

REPO = "/home/claude/pixel_art_game_institute_claude_2026"

# --------------------------------------------------------------- texto para la voz
PRON = [
    (r"\bAseprite\b", "Asesprait"), (r"\bsprites\b", "espraits"), (r"\bsprite\b", "esprait"),
    (r"\btilesets\b", "tailsets"), (r"\btileset\b", "tailset"), (r"\btiles\b", "tails"), (r"\btile\b", "tail"),
    (r"\bidle\b", "aidol"), (r"\bframes\b", "freims"), (r"\bframe\b", "freim"), (r"\bUnity\b", "Iúniti"),
    (r"\bGodot\b", "Godó"), (r"\bGameMaker\b", "Gueim Méiker"), (r"\bhi-bit\b", "hai bit"), (r"\bsmear\b", "esmir"),
    (r"\bhit stop\b", "jit estop"), (r"\bscreen shake\b", "escrin sheik"), (r"\bgame jams?\b", "gueim yams"),
    (r"\bselout\b", "sel aut"), (r"\bjaggies\b", "yaguis"), (r"\bclusters\b", "clósters"), (r"\bcluster\b", "clóster"),
    (r"\bpixel perfect\b", "píxel pérfect"), (r"\bhue shift\b", "jiu shift"), (r"\bdithering\b", "díthering"),
    (r"\bpillow shading\b", "pílou shéiding"), (r"\bbanding\b", "bánding"), (r"\bsquash\b", "escuash"),
    (r"\bstretch\b", "estretch"), (r"\bonion skin\b", "ónion skin"), (r"\bpivote\b", "pivote"),
    (r"\bAA\b", "anti aliasing"), (r"\banti-aliasing\b", "anti aliasing"), (r"\bUI\b", "interfaz"),
    (r"\b9-slice\b", "nain slais"), (r"\bart bible\b", "art báibel"), (r"\bGit\b", "Guit"), (r"\bLFS\b", "ele efe ese"),
    (r"\bpostmortem\b", "post mórtem"), (r"\bfreelance\b", "frilans"), (r"\bportfolio\b", "portfolio"),
    (r"\bvertical slice\b", "vértical slais"), (r"\bmockup\b", "mocap"), (r"\bkey art\b", "ki art"),
    (r"\bshaders?\b", "shéiders"), (r"\bnormal maps?\b", "nórmal maps"), (r"\bboiling\b", "bóiling"),
    (r"\bfeedback\b", "fidbak"), (r"\bplaytest\b", "pléitest"), (r"\bbrief\b", "brif"),
    (r"\bPPU\b", "pe pe u"), (r"\bpx\b", "píxeles"), (r"%", " por ciento"), (r"×", " por "),
]


def numeros(t):
    t = re.sub(r"(\d+),(\d+)", lambda m: num2words(int(m.group(1)), lang="es") + " coma " + num2words(int(m.group(2)), lang="es"), t)
    t = re.sub(r"(\d+)\.(\d{3})", lambda m: m.group(1) + m.group(2), t)
    return re.sub(r"\d+", lambda m: num2words(int(m.group(0)), lang="es"), t)


def para_voz(t):
    for a, b in PRON:
        t = re.sub(a, b, t, flags=re.I)
    return numeros(t).replace("–", " a ").replace("→", ", ")


# --------------------------------------------------------------- imágenes del repositorio
_cache = {}


def cargar(ruta, max_w=1560, max_h=600):
    if ruta in _cache:
        return _cache[ruta]
    p = os.path.join(REPO, ruta)
    im = Image.open(p)
    cuadros, dur = [], []
    for fr in ImageSequence.Iterator(im):
        cuadros.append(fr.convert("RGBA"))
        dur.append(fr.info.get("duration", 120) or 120)
    w, h = cuadros[0].size
    s = min(max_w / w, max_h / h)
    if s >= 1:
        # las imágenes del repo ya vienen ampliadas x8-x12: un factor no entero casi no se nota
        s = int(s) if s >= 2.5 else min(s, 2.4)
        cuadros = [c.resize((int(w * s), int(h * s)), Image.NEAREST) for c in cuadros]
    else:
        cuadros = [c.resize((int(w * s), int(h * s)), Image.LANCZOS) for c in cuadros]
    _cache[ruta] = (cuadros, dur)
    return _cache[ruta]


def cuadro_en(ruta, t, **kw):
    cuadros, dur = cargar(ruta, **kw)
    if len(cuadros) == 1:
        return cuadros[0]
    total = sum(dur) / 1000
    x = (t % total) * 1000
    for c, d in zip(cuadros, dur):
        if x < d:
            return c
        x -= d
    return cuadros[-1]


def pegar_marco(capa, d, im, cx, cy, a=1.0):
    w, h = im.size
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    d.rounded_rectangle([x0 - 14, y0 - 14, x0 + w + 14, y0 + h + 14], radius=18, fill=C["blanco"] + (235,),
                        outline=C["tinta"], width=5)
    capa.alpha_composite(im, (x0, y0))


# --------------------------------------------------------------- tipos de escena
COLORES_TARJETA = ["rosa", "menta", "cielo", "amarillo", "lila", "durazno"]


def escena(spec):
    tipo = spec["tipo"]

    def dibujar(nat, t, st, dur):
        fondo(nat, t)
        d0 = ImageDraw.Draw(nat)
        if tipo in ("portada", "cierre"):
            for k, (x, y) in enumerate([(50, 36), (272, 46), (84, 112), (244, 120), (34, 84), (288, 96)]):
                destello(d0, x, y, t * 4 + k)
            pixi(nat, 160, 140 if tipo == "cierre" else 130, t, wave=(tipo == "portada" or t > st[-1]),
                 mood="contento" if tipo == "cierre" else "feliz")
        else:
            pixi(nat, 300, 148, t, mood=spec.get("mood", "feliz"))

        def hi(capa, d):
            if tipo == "portada":
                if pop(t, 0.2):
                    d.text((FW / 2, 250), spec["codigo"], font=F_TIT, fill=C["rosa2"], anchor="mm", stroke_width=8, stroke_fill=C["blanco"])
                    lineas = spec["titulo"].split("\n")
                    for i, l in enumerate(lineas):
                        d.text((FW / 2, 380 + i * 130), l, font=F_GRANDE, fill=C["tinta"], anchor="mm", stroke_width=10, stroke_fill=C["blanco"])
                return
            titulo_hi(d, spec["titulo"], t)
            if tipo in ("imagen", "gif"):
                rutas = spec["img"] if isinstance(spec["img"], list) else [spec["img"]]
                for k, ruta in enumerate(rutas):
                    t0 = st[spec.get("en", [0] * len(rutas))[k]] - 0.2 if "en" in spec else 0.3
                    if t < t0:
                        continue
                    n = len(rutas)
                    im = cuadro_en(ruta, t, max_w=(1560 if n == 1 else 720), max_h=spec.get("alto", 580))
                    cx = FW / 2 if n == 1 else FW / 2 + (k - (n - 1) / 2) * 820
                    pegar_marco(capa, d, im, cx, 540)
                if spec.get("nota") and t > st[min(len(st) - 1, spec.get("nota_en", len(st) - 1))]:
                    etiqueta_hi(d, (FW / 2, 860 - 0), spec["nota"])
            if tipo in ("puntos", "cierre"):
                items = spec["items"]
                desde = spec.get("desde", 1 if tipo == "puntos" else 0)
                y0 = 250 if tipo == "puntos" else 230
                for k, it in enumerate(items):
                    i_st = min(len(st) - 1, desde + k) if spec.get("por_frase", True) else 0
                    tk = st[i_st] - 0.15 + (0 if spec.get("por_frase", True) else 0.5 + 0.6 * k)
                    if t < tk:
                        continue
                    s = pop(t, tk)
                    col = C[COLORES_TARJETA[k % len(COLORES_TARJETA)]]
                    alto = 92
                    y = y0 + k * (alto + 18)
                    w = min(1500, d.textlength(it, font=F_ETI) + 150)
                    x0 = FW / 2 - w / 2
                    d.rounded_rectangle([x0, y, x0 + w, y + alto], radius=30, fill=col, outline=C["tinta"], width=5)
                    d.ellipse([x0 + 24, y + 22, x0 + 72, y + 70], fill=C["blanco"], outline=C["tinta"], width=4)
                    d.text((x0 + 48, y + 46), str(k + 1), font=F_CHI, fill=C["tinta"], anchor="mm")
                    d.text((x0 + 100, y + 46), it, font=F_ETI, fill=C["tinta"], anchor="lm")
                if tipo == "cierre" and t > st[-1] + 1.2:
                    d.text((FW / 2, 700), "¡Nos vemos!", font=F_GRANDE, fill=C["rosa2"], anchor="mm", stroke_width=10, stroke_fill=C["blanco"])
        return hi
    return dibujar


def titulo_hi(d, txt, t):
    a = ease(t / 0.4)
    d.text((FW / 2, 150 - 30 * (1 - a)), txt, font=F_TIT, fill=C["tinta"] + (int(255 * a),), anchor="mm",
           stroke_width=8, stroke_fill=C["blanco"] + (int(255 * a),))


def etiqueta_hi(d, xy, txt):
    d.text(xy, txt, font=F_ETI, fill=C["tinta"], anchor="mm", stroke_width=7, stroke_fill=C["blanco"])


def construir(guion):
    escenas = []
    for k, spec in enumerate(guion["escenas"]):
        spec.setdefault("codigo", guion["codigo"])
        frases = [(f, para_voz(f)) for f in spec["frases"]]
        escenas.append(Escena(f"s{k:02d}", frases, escena(spec), cola=spec.get("cola", 0.9 if k < len(guion["escenas"]) - 1 else 2.2)))
    return escenas


def hacer_video(guion, salida_dir="/home/claude/video/salida"):
    import shutil
    carpeta = f"/home/claude/video/trabajo/{guion['codigo']}"
    plan = preparar(construir(guion), carpeta)
    os.makedirs(salida_dir, exist_ok=True)
    salida = os.path.join(salida_dir, guion["archivo"])
    dur = render(plan, carpeta, salida, f"{guion['codigo']} · {guion['chip']}")
    return salida, dur


def previsualizar(guion, carpeta="/home/claude/video/prev"):
    os.makedirs(carpeta, exist_ok=True)
    plan = preparar(construir(guion), f"/home/claude/video/trabajo/{guion['codigo']}")
    rutas = []
    for k, p in enumerate(plan):
        t = p["marcas"][-1]["ini"] + 0.8
        r = f"{carpeta}/{guion['codigo']}_{k}.png"
        img = frame_en(p, t)
        ImageDraw.Draw(img, "RGBA")
        chip(ImageDraw.Draw(img, "RGBA"), f"{guion['codigo']} · {guion['chip']}")
        img.save(r)
        rutas.append(r)
    return rutas, [round(p["dur"], 1) for p in plan]
