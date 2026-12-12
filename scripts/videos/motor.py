"""Motor de videos cute para la carrera de Pixel Art.
Todo lo dibujado del mundo va a resolución nativa 320x180 y se escala x6 (vecino más cercano)
a 1920x1080. Los textos y las comparaciones de escala se dibujan encima, en alta resolución."""
import math, os, subprocess, json
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

W, H, S = 320, 180, 6
FW, FH = W * S, H * S
FPS = 30
AQUI = os.path.dirname(os.path.abspath(__file__))

# Paleta pastel propia
C = dict(
    crema=(255, 244, 230), crema2=(250, 233, 214), tinta=(59, 42, 74), rosa=(255, 143, 171),
    rosa2=(232, 96, 136), durazno=(255, 200, 162), menta=(158, 230, 197), menta2=(88, 186, 150),
    cielo=(154, 208, 255), cielo2=(96, 156, 228), lila=(200, 162, 255), amarillo=(255, 226, 138),
    blanco=(255, 255, 255), gris=(176, 160, 184), rojo=(236, 88, 96), verde=(96, 196, 120),
)


def fuente(nombre, tam, peso="Bold"):
    f = ImageFont.truetype(os.path.join(AQUI, "fonts", nombre), tam)
    try:
        f.set_variation_by_name(peso)
    except Exception:
        pass
    return f


F_SUB = fuente("Nunito.ttf", 44, "Bold")
F_TIT = fuente("PixelifySans.ttf", 72, "Bold")
F_ETI = fuente("Nunito.ttf", 44, "ExtraBold")
F_CHI = fuente("Nunito.ttf", 30, "ExtraBold")
F_GRANDE = fuente("PixelifySans.ttf", 120, "Bold")


# ---------- utilidades de animación ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def pop(t, t0, dur=0.35):
    """0 → 1 con un pequeño rebote (para que las cosas 'aparezcan' tiernas)."""
    x = clamp((t - t0) / dur)
    if x <= 0:
        return 0.0
    return 1 + 0.25 * math.sin(x * math.pi) * (1 - x) if x < 1 else 1.0


# ---------- fondo y mascota (resolución nativa) ----------
def fondo(img, t, c1=None, c2=None):
    c1 = c1 or C["crema"]
    c2 = c2 or C["crema2"]
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, H], fill=c1)
    off = int(t * 6) % 16
    for y in range(-16, H + 16, 16):
        for x in range(-16, W + 16, 16):
            if ((x + y) // 16) % 2 == 0:
                d.rectangle([x + off, y + off, x + off + 7, y + off + 7], fill=c2)


def destello(d, x, y, fase, col=None):
    col = col or C["amarillo"]
    k = int(1 + 1.5 * (0.5 + 0.5 * math.sin(fase)))
    d.point([(x, y)], fill=C["blanco"])
    for i in range(1, k + 1):
        for dx, dy in ((i, 0), (-i, 0), (0, i), (0, -i)):
            d.point([(x + dx, y + dy)], fill=col)


def pixi(img, cx, base, t, mood="feliz", wave=False, scale_y=None):
    """Mascota Pixi: un blob rosado de ~26 px. cx = centro, base = y del piso."""
    d = ImageDraw.Draw(img)
    rebote = abs(math.sin(t * 3.2))
    sq = scale_y if scale_y is not None else 1 + 0.08 * (rebote - 0.5)
    w = int(round(26 / sq ** 0.5))
    h = int(round(22 * sq))
    y0 = base - h - int(4 * rebote)
    x0 = cx - w // 2
    # sombra
    d.ellipse([cx - 12, base - 2, cx + 12, base + 1], fill=C["crema2"] if True else None)
    # cuerpo
    d.ellipse([x0, y0, x0 + w, y0 + h], fill=C["tinta"])
    d.ellipse([x0 + 1, y0 + 1, x0 + w - 1, y0 + h - 1], fill=C["rosa"])
    d.ellipse([x0 + 3, y0 + h // 2, x0 + w - 3, y0 + h - 2], fill=C["rosa2"])
    d.ellipse([x0 + 2, y0 + h // 2 - 1, x0 + w - 2, y0 + h - 4], fill=C["rosa"])
    # brillo
    d.rectangle([x0 + 5, y0 + 3, x0 + 7, y0 + 4], fill=C["blanco"])
    d.point([(x0 + 4, y0 + 5)], fill=C["blanco"])
    # ojos (parpadeo)
    ey = y0 + h // 2 - 2
    parpadea = (t % 3.1) < 0.12
    for ex in (cx - 5, cx + 4):
        if parpadea or mood == "contento":
            d.line([(ex - 1, ey + 2), (ex, ey + 1), (ex + 1, ey + 2)], fill=C["tinta"])
        else:
            d.rectangle([ex - 1, ey, ex + 1, ey + 3], fill=C["tinta"])
            d.point([(ex, ey)], fill=C["blanco"])
    # cachetes
    d.rectangle([cx - 10, ey + 4, cx - 8, ey + 5], fill=C["durazno"])
    d.rectangle([cx + 7, ey + 4, cx + 9, ey + 5], fill=C["durazno"])
    # boca
    if mood == "sorpresa":
        d.rectangle([cx - 1, ey + 5, cx, ey + 6], fill=C["tinta"])
    else:
        d.line([(cx - 2, ey + 5), (cx - 1, ey + 6), (cx + 1, ey + 6), (cx + 2, ey + 5)], fill=C["tinta"])
    # bracito saludando
    if wave:
        a = math.sin(t * 9) * 0.6
        bx, by = x0 + w - 1, y0 + h // 2
        ex_, ey_ = bx + int(6 * math.cos(-0.9 + a)), by + int(6 * math.sin(-0.9 + a))
        d.line([(bx, by), (ex_, ey_)], fill=C["tinta"], width=1)
        d.rectangle([ex_ - 1, ey_ - 1, ex_ + 1, ey_ + 1], fill=C["rosa"], outline=C["tinta"])


def sprite(img, mapa, pal, x, y, alpha_px=None):
    """Dibuja un sprite desde una lista de strings. '.' = transparente.
    alpha_px: cantidad de píxeles visibles (para 'construirlo' de a uno)."""
    px = img.load()
    n = 0
    for j, fila in enumerate(mapa):
        for i, ch in enumerate(fila):
            if ch == ".":
                continue
            if alpha_px is not None and n >= alpha_px:
                return n
            n += 1
            xx, yy = x + i, y + j
            if 0 <= xx < W and 0 <= yy < H:
                px[xx, yy] = pal[ch]
    return n


def contar(mapa):
    return sum(1 for f in mapa for ch in f if ch != ".")


def caja(d, x0, y0, x1, y1, relleno, borde=None):
    borde = borde or C["tinta"]
    d.rectangle([x0 + 1, y0, x1 - 1, y1], fill=borde)
    d.rectangle([x0, y0 + 1, x1, y1 - 1], fill=borde)
    d.rectangle([x0 + 1, y0 + 1, x1 - 1, y1 - 1], fill=relleno)


# ---------- capa de alta resolución ----------
def texto_centrado(d, xy, txt, font, fill=None, stroke=0, stroke_fill=None, anchor="mm"):
    d.text(xy, txt, font=font, fill=fill or C["tinta"], anchor=anchor,
           stroke_width=stroke, stroke_fill=stroke_fill or C["blanco"])


def subtitulo(d, txt):
    if not txt:
        return
    # partir en hasta 2 líneas
    palabras, lineas, actual = txt.split(), [], ""
    for p in palabras:
        prueba = (actual + " " + p).strip()
        if d.textlength(prueba, font=F_SUB) > 1560 and actual:
            lineas.append(actual)
            actual = p
        else:
            actual = prueba
    lineas.append(actual)
    alto = 58 * len(lineas) + 30
    y1 = FH - 34
    y0 = y1 - alto
    ancho = max(d.textlength(l, font=F_SUB) for l in lineas) + 70
    x0, x1 = (FW - ancho) / 2, (FW + ancho) / 2
    d.rounded_rectangle([x0, y0, x1, y1], radius=26, fill=(59, 42, 74, 225))
    for i, l in enumerate(lineas):
        d.text((FW / 2, y0 + 15 + 29 + 58 * i), l, font=F_SUB, fill=C["blanco"], anchor="mm")


def chip(d, txt):
    w = d.textlength(txt, font=F_CHI) + 44
    d.rounded_rectangle([30, 28, 30 + w, 82], radius=27, fill=C["blanco"] + (235,), outline=C["tinta"], width=4)
    d.text((30 + w / 2, 55), txt, font=F_CHI, fill=C["tinta"], anchor="mm")


# ---------- voz ----------
_kokoro = None


def voz(texto, ruta, voice="ef_dora", speed=0.95):
    global _kokoro
    if os.path.exists(ruta):
        return sf.info(ruta).duration
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
    s, sr = _kokoro.create(texto, voice=voice, speed=speed, lang="es")
    # recortar silencios de las puntas
    idx = np.where(np.abs(s) > 0.01)[0]
    if len(idx):
        s = s[max(0, idx[0] - 600): idx[-1] + 2400]
    sf.write(ruta, s, sr)
    return len(s) / sr


# ---------- música chiptune suave ----------
def musica(dur, ruta, bpm=104, sr=24000):
    n = int(dur * sr)
    t = np.arange(n) / sr
    beat = 60 / bpm
    # progresión C - Am - F - G, arpegios pentatónicos
    acordes = [(261.63, 329.63, 392.00), (220.00, 261.63, 329.63), (174.61, 220.00, 261.63), (196.00, 246.94, 293.66)]
    out = np.zeros(n)
    paso = beat / 2
    k = 0
    while k * paso < dur:
        ac = acordes[int(k * paso / (beat * 4)) % 4]
        f = ac[k % 3] * (2 if (k // 3) % 2 else 1)
        i0, i1 = int(k * paso * sr), min(n, int((k * paso + paso * 0.9) * sr))
        tt = np.arange(i1 - i0) / sr
        env = np.exp(-tt * 9)
        out[i0:i1] += 0.10 * np.sign(np.sin(2 * np.pi * f * tt)) * env * 0.5
        if k % 2 == 0:  # bajo triangular
            fb = ac[0] / 2
            tri = 2 * np.abs(2 * ((fb * tt) % 1) - 1) - 1
            out[i0:i1] += 0.12 * tri * np.exp(-tt * 3)
        k += 1
    fade = np.minimum(1, np.minimum(t / 1.5, (dur - t) / 2.0))
    out *= np.clip(fade, 0, 1)
    sf.write(ruta, out.astype(np.float32), sr)


# ---------- render ----------
class Escena:
    def __init__(self, nombre, frases, dibujar, cola=0.9, pausa=0.35):
        self.nombre, self.frases, self.dibujar, self.cola, self.pausa = nombre, frases, dibujar, cola, pausa


def preparar(escenas, carpeta, voice="ef_dora"):
    os.makedirs(carpeta, exist_ok=True)
    plan = []
    for e in escenas:
        t, marcas = 0.4, []
        for i, fr in enumerate(e.frases):
            sub, tts = (fr, fr) if isinstance(fr, str) else fr
            ruta = os.path.join(carpeta, f"{e.nombre}_{i:02d}.wav")
            d = voz(tts, ruta, voice)
            marcas.append(dict(ini=t, fin=t + d, sub=sub, wav=ruta))
            t += d + e.pausa
        plan.append(dict(escena=e, marcas=marcas, dur=t + e.cola))
    return plan


def frame_en(p, t):
    e, marcas = p["escena"], p["marcas"]
    starts = [m["ini"] for m in marcas]
    nat = Image.new("RGB", (W, H))
    hi_items = e.dibujar(nat, t, starts, p["dur"])
    big = cv2.resize(np.asarray(nat), (FW, FH), interpolation=cv2.INTER_NEAREST)
    capa = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    if hi_items:
        hi_items(capa, d)
    sub = ""
    for m in marcas:
        if m["ini"] - 0.05 <= t <= m["fin"] + e.pausa * 0.8:
            sub = m["sub"]
    subtitulo(d, sub)
    base = Image.fromarray(big).convert("RGBA")
    base.alpha_composite(capa)
    return base.convert("RGB")


def render(plan, carpeta, salida, chip_txt=""):
    archivos = []
    for k, p in enumerate(plan):
        destino = os.path.join(carpeta, f"esc_{k:02d}.mp4")
        archivos.append(destino)
        if os.path.exists(destino):
            continue
        tmp = destino.replace(".mp4", ".tmp.mp4")
        n = int(round(p["dur"] * FPS))
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                 "-s", f"{FW}x{FH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                                 "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for i in range(n):
            t = i / FPS
            img = frame_en(p, t)
            if chip_txt:
                d = ImageDraw.Draw(img, "RGBA")
                chip(d, chip_txt)
            # fundido a crema al inicio y final de cada escena
            a = clamp(min(t / 0.25, (p["dur"] - t) / 0.25))
            arr = np.asarray(img)
            if a < 1:
                arr = (arr * a + np.array(C["crema"]) * (1 - a)).astype(np.uint8)
            proc.stdin.write(arr.tobytes())
        proc.stdin.close()
        assert proc.wait() == 0
        os.rename(tmp, destino)
    # audio: voz + música
    sr = 24000
    total = sum(p["dur"] for p in plan)
    vozarr = np.zeros(int(total * sr) + sr)
    off = 0.0
    for p in plan:
        for m in p["marcas"]:
            s, _ = sf.read(m["wav"])
            i0 = int((off + m["ini"]) * sr)
            vozarr[i0:i0 + len(s)] += s
        off += p["dur"]
    mus_ruta = os.path.join(carpeta, "musica.wav")
    musica(total + 1, mus_ruta)
    mus, _ = sf.read(mus_ruta)
    mus = mus[:len(vozarr)]
    vozarr[:len(mus)] += mus * 0.55
    vozarr /= max(1.0, np.abs(vozarr).max() / 0.95)
    audio = os.path.join(carpeta, "audio.wav")
    sf.write(audio, vozarr.astype(np.float32), sr)
    lista = os.path.join(carpeta, "lista.txt")
    with open(lista, "w") as f:
        f.writelines(f"file '{os.path.abspath(a)}'\n" for a in archivos)
    solo = os.path.join(carpeta, "video_mudo.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", solo], check=True)
    tmp = salida.replace(".mp4", ".tmp.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", solo, "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", tmp], check=True)
    os.rename(tmp, salida)
    return total
