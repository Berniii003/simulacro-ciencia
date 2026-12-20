"""Escenas del Short B1 (BILLETE SOLO IDA): ¿sobrevivirías en Pompeya el día que despertó el Vesubio?
Estilo: grabado histórico sepia con tramas de tinta y acentos rojos."""
import os, math, numpy as np, cv2
import vert
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, rgb
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B1_pompeya"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B1_pompeya_voz.json"
HOOK = "¿SOBREVIVIRÍAS EN POMPEYA EL DÍA QUE DESPERTÓ EL VESUBIO?"
ACCENT = ("POMPEYA", "VESUBIO?", "VESUBIO", "DIECIOCHO", "VOLCÁN", "PIEDRA", "PÓMEZ", "TRESCIENTOS", "GRADOS", "YESO", "PRIMERAS", "HORAS", "AMANECER")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 46.0
SFX = {"columna": "boom", "tejado": "hit", "nube": "boom", "giro": "hit"}

# colores de marca en las capas de texto (acento dorado, etiqueta roja)
vert.AMBER = C["ACCENT"]
vert.CYAN = (226, 92, 70)

INK = (48, 33, 20)
PAPER0, PAPER1 = (236, 220, 180), (200, 172, 122)
NIGHT0, NIGHT1 = (58, 48, 40), (30, 25, 22)
RED = (196, 52, 36)
GOLD = C["ACCENT"]

def mix(a, b, k): return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))

# ---------- textura de papel (una vez) ----------
_TEX = None
def paper_tex():
    global _TEX
    if _TEX is None:
        rng = np.random.default_rng(11)
        n = rng.standard_normal((H // 4, W // 4)).astype(np.float32)
        n = cv2.GaussianBlur(n, (0, 0), 2.0)
        f = rng.standard_normal((H, W)).astype(np.float32)
        f = cv2.GaussianBlur(f, (0, 0), sigmaX=6, sigmaY=0.6)  # fibras
        t = 1 + 0.05 * cv2.resize(n, (W, H)) / (np.abs(n).max() + 1e-6) + 0.025 * f / (np.abs(f).max() + 1e-6)
        _TEX = t[..., None].astype(np.float32)
    return _TEX

def fin(s_, g=0.25):
    fr = to_bgr(s_)
    fr = np.clip(fr.astype(np.float32) * paper_tex(), 0, 255).astype(np.uint8)
    return glow(fr, g) if g else fr

def bg(cr, night=0.0, glowred=0.0):
    dib.fill_bg(cr, mix(PAPER0, NIGHT0, night), mix(PAPER1, NIGHT1, night))
    if glowred > 0:
        glow_dot(cr, 540, 1000, 900, (210, 70, 40), 0.45 * glowred)

def hatch(cr, x0, y0, x1, y1, sp=11, ang=0.9, a=0.35, w=1.6, c=INK):
    """Trama diagonal en el rectángulo (usa el clip actual)."""
    cr.set_source_rgba(*rgb(c), a); cr.set_line_width(w)
    dx = math.cos(ang); dy = math.sin(ang); L = (x1 - x0) + (y1 - y0)
    k = x0 - (y1 - y0)
    while k < x1 + (y1 - y0):
        cr.move_to(k, y1); cr.line_to(k + dx / dy * (y1 - y0) if dy else k + L, y0); k += sp
    cr.stroke()

def cam(cr, z=1.0, cx=540, cy=960, dx=0, dy=0):
    cr.translate(cx + dx, cy + dy); cr.scale(z, z); cr.translate(-cx, -cy)

# ---------- piezas ----------
def mountain_path(cr, cx, base, w, h):
    cr.move_to(cx - w, base)
    cr.curve_to(cx - w * 0.55, base - h * 0.25, cx - w * 0.28, base - h * 0.85, cx - w * 0.12, base - h)
    cr.line_to(cx + w * 0.1, base - h * 0.97)
    cr.curve_to(cx + w * 0.3, base - h * 0.8, cx + w * 0.6, base - h * 0.2, cx + w, base)
    cr.close_path()

def vesuvius(cr, cx=540, base=1150, w=620, h=430, night=0.0, vines=True):
    mountain_path(cr, cx, base, w, h)
    cr.set_source_rgb(*rgb(mix((176, 150, 104), (44, 38, 34), night))); cr.fill_preserve()
    cr.save(); cr.clip(); hatch(cr, cx - w, base - h, cx + w, base, 9, 1.0, 0.28 + 0.1 * night)
    # sombra en la ladera derecha: trama cruzada
    cr.rectangle(cx, base - h, w, h); cr.clip(); hatch(cr, cx, base - h, cx + w, base, 9, 2.1, 0.25)
    cr.restore()
    if vines and night < 0.5:
        rng = np.random.default_rng(7)
        for i in range(70):
            u = rng.random(); v = rng.random() * 0.55
            x = cx - w * 0.8 + u * w * 1.6; y = base - v * h
            mountain_path(cr, cx, base, w, h)
            inside = cr.in_fill(x, y); cr.new_path()
            if inside: circle(cr, x, y, 4, (92, 96, 50), 0.6 * (1 - night * 2))
    mountain_path(cr, cx, base, w, h); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()

def house(cr, x, y, w, h, night=0.0, roof_drop=0.0, red=True):
    cr.rectangle(x, y, w, h); cr.set_source_rgb(*rgb(mix((226, 206, 166), (60, 50, 42), night))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    cr.save(); cr.rectangle(x, y, w, h); cr.clip(); hatch(cr, x, y, x + w, y + h, 14, 0.7, 0.18); cr.restore()
    # puerta y ventana
    cr.rectangle(x + w * 0.4, y + h * 0.45, w * 0.2, h * 0.55); cr.set_source_rgb(*rgb(mix((90, 60, 36), (20, 16, 14), night))); cr.fill()
    cr.rectangle(x + w * 0.12, y + h * 0.2, w * 0.16, h * 0.18); cr.fill()
    # tejado de tejas rojas
    rd = roof_drop
    cr.move_to(x - 14, y + rd * 0.6); cr.line_to(x + w / 2, y - h * 0.32 + rd); cr.line_to(x + w + 14, y + rd * 0.6); cr.close_path()
    cr.set_source_rgb(*rgb(mix(RED if red else (150, 120, 90), (50, 30, 26), night * 0.8))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()

def town(cr, base=1240, night=0.0, bury=0.0, drops=None):
    xs = [(30, 150, 160), (200, 130, 120), (345, 190, 180), (555, 140, 140), (715, 170, 170), (905, 150, 130)]
    for i, (x, w, h) in enumerate(xs):
        house(cr, x, base - h, w, h, night, (drops or {}).get(i, 0.0))
    # columnas de un templo
    for k in range(4):
        cx = 380 + k * 40
        cr.rectangle(cx, base - 180 - 120, 18, 120); cr.set_source_rgb(*rgb(mix((236, 222, 190), (70, 60, 52), night))); cr.fill_preserve()
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(2); cr.stroke()
    # suelo
    cr.rectangle(0, base, W, H - base); cr.set_source_rgb(*rgb(mix((190, 160, 112), (40, 34, 30), night))); cr.fill()
    cr.move_to(0, base); cr.line_to(W, base); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    if bury > 0:  # capa de pómez que sube
        top = base - bury
        cr.move_to(0, top)
        for x in range(0, W + 30, 30): cr.line_to(x, top - 6 * math.sin(x * 0.07))
        cr.line_to(W, H); cr.line_to(0, H); cr.close_path()
        cr.set_source_rgb(*rgb(mix((222, 214, 196), (120, 112, 100), night * 0.7))); cr.fill_preserve()
        cr.save(); cr.clip(); rng = np.random.default_rng(3)
        for i in range(160): circle(cr, rng.random() * W, top + rng.random() * (H - top), 3 + rng.random() * 5, INK, 0.25)
        cr.restore()

def ash_column(cr, cx, top, k, t, night=0.0, red=0.0):
    """Columna pliniana con copa de pino. k: 0..1 crecimiento."""
    h = (top) * k
    base_y = 735
    rng = np.random.default_rng(5)
    # tronco
    for i in range(26):
        f = i / 26; y = base_y - f * (base_y - (base_y - h))
        r = 40 + f * 70 + 10 * math.sin(t * 2 + i)
        x = cx + 18 * math.sin(i * 1.3 + t)
        c = mix((150, 136, 120), (90, 80, 72), f)
        circle(cr, x, y, r, c); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*rgb(INK), 0.5); cr.set_line_width(2); cr.stroke()
    # copa
    if k > 0.6:
        q = ramp(k, 0.6, 1.0); yc = base_y - h
        for i in range(22):
            a = i / 22 * math.pi; rx = 120 + 360 * q
            x = cx + math.cos(a) * rx * (0.3 + 0.7 * rng.random()) * (1 if i % 2 else -1)
            y = yc - math.sin(a) * 60 * q + rng.random() * 40
            r = 60 + 60 * q * rng.random() + 6 * math.sin(t * 1.5 + i)
            circle(cr, x, y, r, (120, 108, 96)); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*rgb(INK), 0.45); cr.set_line_width(2); cr.stroke()
    if red > 0: glow_dot(cr, cx, base_y, 220, (240, 90, 40), red)

def pumice(cr, lt, n=220, a=0.85, speed=520, seed=1):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = (rng.random() * W + lt * 40) % W
        y = (rng.random() * H * 1.2 + lt * speed * (0.7 + rng.random() * 0.6)) % (H * 1.2) - 60
        r = 3 + rng.random() * 6
        circle(cr, x, y, r, (226, 218, 200), a); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*rgb(INK), 0.6 * a); cr.set_line_width(1.2); cr.stroke()

def figure(cr, x, y, s=1.0, c=INK, bundle=False, walk=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    circle(cr, 0, -92, 15, c)
    cr.move_to(-18, -74); cr.line_to(18, -74); cr.line_to(24, -10); cr.line_to(-24, -10); cr.close_path(); cr.set_source_rgb(*rgb(c)); cr.fill()
    sw = math.sin(walk) * 12
    cr.set_line_width(9); cr.move_to(-8, -12); cr.line_to(-8 - sw, 22); cr.move_to(8, -12); cr.line_to(8 + sw, 22); cr.stroke()
    if bundle:
        circle(cr, 20, -86, 16, (150, 110, 70)); cr.arc(20, -86, 16, 0, 6.283); cr.set_line_width(2); cr.stroke()
    cr.restore()

def clock(cr, text, y=1600, c=RED, a=1.0):
    dib.label_box(cr, text, 540, y, 50, c, a)

def label(cr, text, y=1505, c=GOLD, a=1.0, size=48):
    dib.label_box(cr, text, 540, y, size, c, a)

def frame_border(cr):
    cr.rectangle(36, 236, W - 72, 1440); cr.set_source_rgba(*rgb(INK), 0.55); cr.set_line_width(3); cr.stroke()

# ---------- escenas ----------
def sc_hook(t, lt, s):
    s_, cr = surf(); bg(cr, 0.55, 0.8)
    cr.save(); cam(cr, 1.0 + lt * 0.04, 540, 1000, dx=math.sin(t * 40) * 4 * ramp(lt, 0.5, 1))
    ash_column(cr, 520, 560, 1.0, t, red=0.6)
    vesuvius(cr, 540, 1150, 620, 420, night=0.5, vines=False)
    # lava en la cima
    cr.move_to(470, 735); cr.line_to(600, 740); cr.line_to(640, 860); cr.line_to(560, 800); cr.line_to(520, 900); cr.close_path()
    cr.set_source_rgb(*rgb((236, 96, 40))); cr.fill()
    town(cr, 1240, night=0.45)
    pumice(cr, lt, 90, 0.7)
    cr.restore(); frame_border(cr)
    return fin(s_, 0.45)

def sc_calle(t, lt, s):
    s_, cr = surf(); bg(cr, 0.0)
    c1 = s["cues"][1]
    z = lerp(1.15, 1.0, ramp(lt, 0, c1)) if lt < c1 else lerp(1.0, 1.25, ramp(lt, c1, c1 + 4))
    cr.save(); cam(cr, z, 540, 900)
    glow_dot(cr, 860, 520, 160, (255, 236, 170), 0.6); circle(cr, 860, 520, 50, (248, 226, 160))
    cr.arc(860, 520, 50, 0, 6.283); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    vesuvius(cr, 540, 1150, 620, 400)
    # humo leve que delata
    if lt > c1:
        for i in range(6):
            ph = ((lt - c1) * 0.3 + i / 6) % 1
            circle(cr, 510 + ph * 60, 752 - ph * 160, 10 + ph * 30, (140, 128, 112), 0.4 * (1 - ph))
    town(cr, 1240)
    for i in range(4):
        x = (120 + i * 260 + lt * 30 * (1 if i % 2 else -1)) % W
        figure(cr, x, 1232, 0.8, walk=lt * 6 + i)
    cr.restore(); frame_border(cr)
    label(cr, "POMPEYA · AÑO 79", 1505, GOLD, ramp(lt, 0.2, 0.5))
    clock(cr, "QUEDAN 18 HORAS", 1600, RED, ramp(lt, 1.6, 2.0))
    if lt > c1:
        label(cr, "¿UN VOLCÁN? NADIE LO SABÍA", 1505, GOLD, 1)
    return fin(s_)

def sc_columna(t, lt, s):
    s_, cr = surf(); k = ramp(lt, 0.2, 3.5)
    bg(cr, 0.25 * k, 0.4 * k)
    cr.save(); cam(cr, lerp(1.25, 0.95, k), 540, 1000, dx=math.sin(t * 50) * 6 * (1 - ramp(lt, 0.3, 2)))
    ash_column(cr, 520, 560, k, t, night=0.2, red=0.5 * k)
    vesuvius(cr, 540, 1150, 620, 400, night=0.3 * k)
    town(cr, 1240, night=0.2 * k)
    cr.restore(); frame_border(cr)
    km = int(30 * ramp(lt, 0.2, 3.5))
    c1 = s["cues"][1]
    if lt < c1: label(cr, f"{km} KM DE ALTURA", 1505, GOLD, ramp(lt, 0.2, 0.5))
    else: label(cr, "«COMO UN PINO» · PLINIO EL JOVEN", 1505, GOLD, 1, 42)
    clock(cr, "13:00 · QUEDAN 18 H")
    return fin(s_, 0.35)

def sc_lluvia(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1]
    night = lerp(0.35, 0.95, ramp(lt, 0, c1 + 2))
    bg(cr, night, 0.2)
    cr.save(); cam(cr, 1.0 + lt * 0.015, 540, 1100)
    vesuvius(cr, 540, 1150, 620, 400, night=night, vines=False)
    bury = lerp(10, 120, ramp(lt, 0, 7.5))
    town(cr, 1240, night=night * 0.9, bury=bury)
    pumice(cr, lt, 260, 0.9)
    cr.restore(); frame_border(cr)
    if lt < c1: label(cr, "PIEDRA PÓMEZ", 1505, GOLD, ramp(lt, 0.2, 0.5))
    else: label(cr, "+15 CM CADA HORA", 1505, GOLD, 1)
    hours = 18 - int(4 * ramp(lt, 0, 7))
    clock(cr, f"QUEDAN {hours} H")
    return fin(s_, 0.2)

def sc_decision(t, lt, s):
    s_, cr = surf(); bg(cr, 0.9)
    c1 = s["cues"][1]
    town(cr, 1240, night=0.85, bury=130)
    pumice(cr, lt, 160, 0.8, seed=2)
    # vecinos que huyen hacia la izquierda
    for i in range(6):
        x = 560 - (lt * 120 + i * 90) % 700
        figure(cr, x, 1108, 0.9, (226, 210, 180), bundle=True, walk=lt * 8 + i)
    # tu casa resaltada
    if lt > c1:
        k = ramp(lt, c1, c1 + 0.4)
        cr.rectangle(715 - 10, 1240 - 170 - 70, 190, 250); cr.set_source_rgba(*rgb(RED), k); cr.set_line_width(8); cr.stroke()
        dib.label_box(cr, "TÚ", 810, 960, 56, RED, k)
    frame_border(cr)
    label(cr, "HUIR" if lt < c1 else "QUEDARSE EN CASA", 1505, GOLD if lt < c1 else RED, 1)
    clock(cr, "QUEDAN 13 H")
    return fin(s_, 0.15)

def sc_tejado(t, lt, s):
    s_, cr = surf(); bg(cr, 0.95)
    sh = math.sin(t * 60) * 8 * ramp(lt, 2.2, 2.6)
    cr.save(); cam(cr, 1.0 + 0.05 * ramp(lt, 0, 4), 540, 1000, dx=sh)
    # corte de la casa: interior
    x, y, w, h = 190, 820, 700, 520
    cr.rectangle(x, y, w, h); cr.set_source_rgb(*rgb((92, 74, 56))); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(6); cr.stroke()
    cr.save(); cr.rectangle(x, y, w, h); cr.clip(); hatch(cr, x, y, x + w, y + h, 12, 0.8, 0.3); cr.restore()
    # lámpara de aceite y figura agazapada
    glow_dot(cr, 400, 1200, 200, (255, 190, 90), 0.55); circle(cr, 400, 1250, 12, (255, 210, 120))
    figure(cr, 560, 1318, 1.2, (20, 14, 10))
    # vigas que ceden
    sag = 70 * ramp(lt, 1.0, 3.0) + 40 * ramp(lt, 2.4, 2.6)
    cr.move_to(x - 30, y); cr.curve_to(x + w * 0.3, y + sag, x + w * 0.7, y + sag, x + w + 30, y)
    cr.set_source_rgb(*rgb(RED)); cr.set_line_width(26); cr.stroke()
    # montón de pómez encima
    pile = 120 + 200 * ramp(lt, 0, 3)
    cr.move_to(x - 30, y)
    cr.curve_to(x + w * 0.3, y + sag - pile, x + w * 0.7, y + sag - pile, x + w + 30, y)
    cr.curve_to(x + w * 0.7, y + sag, x + w * 0.3, y + sag, x - 30, y); cr.close_path()
    cr.set_source_rgb(*rgb((210, 202, 186))); cr.fill_preserve()
    cr.save(); cr.clip(); rng = np.random.default_rng(8)
    for i in range(120): circle(cr, x - 30 + rng.random() * (w + 60), y - pile + rng.random() * (pile + sag), 4 + rng.random() * 5, INK, 0.3)
    cr.restore()
    if lt > 2.4:  # grietas
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4)
        for k in range(5):
            cr.move_to(x + 150 + k * 100, y + sag * 0.8); cr.line_to(x + 170 + k * 100, y + sag + 60); cr.line_to(x + 140 + k * 100, y + sag + 120)
        cr.stroke()
        pumice(cr, lt - 2.4, 50, 0.9, 700, seed=4)
    pumice(cr, lt, 80, 0.7, seed=6)
    cr.restore(); frame_border(cr)
    label(cr, "2 METROS DE PIEDRA", 1505, GOLD, ramp(lt, 0.3, 0.7))
    clock(cr, "01:00 · QUEDAN 6 H")
    return fin(s_, 0.25)

def sc_giro(t, lt, s):
    s_, cr = surf()
    dib.fill_bg(cr, (36, 30, 28), (70, 40, 30))
    k = ramp(lt, 0.5, 2.8)
    glow_dot(cr, 540, 1150, 900, (220, 90, 50), 0.35 + 0.35 * k)
    cr.save(); cam(cr, 1.0 + lt * 0.05, 540, 950)
    vesuvius(cr, 540, 1150, 620, 400, night=0.95, vines=False)
    # nube que asoma en la cumbre
    for i in range(10):
        a = i / 10 * math.pi; r = 40 + 40 * k
        circle(cr, 500 + math.cos(a) * 110 * k, 760 - math.sin(a) * 50 * k, r, (110, 90, 80), 0.9 * k)
    town(cr, 1240, night=1.0, bury=140)
    cr.restore(); frame_border(cr)
    label(cr, "LO PEOR AÚN NO HA LLEGADO", 1505, GOLD, ramp(lt, 0.2, 0.5), 44)
    clock(cr, "07:30 · AMANECER")
    return fin(s_, 0.35)

def sc_nube(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1]
    dib.fill_bg(cr, (50, 30, 24), (90, 40, 26))
    p = ramp(lt, 0, c1 + 0.6)
    sh = math.sin(t * 55) * 10 * p
    cr.save(); cam(cr, 1.0 + 0.1 * p, 540, 1100, dx=sh)
    vesuvius(cr, 540, 1150, 620, 400, night=1.0, vines=False)
    town(cr, 1240, night=1.0, bury=140)
    # frente de la nube piroclástica bajando por la ladera
    fx = lerp(560, 1250, p); fy = lerp(780, 1300, p)
    rng = np.random.default_rng(12)
    for i in range(70):
        u = rng.random()
        x = lerp(500, fx, u) + (rng.random() - .5) * 120
        y = lerp(760, fy, u) - rng.random() * 220 * (0.4 + u)
        r = 50 + 90 * rng.random() * (0.4 + u) + 8 * math.sin(t * 3 + i)
        c = mix((120, 96, 84), (60, 46, 40), rng.random())
        circle(cr, x, y, r, c); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*rgb(INK), 0.5); cr.set_line_width(2); cr.stroke()
    glow_dot(cr, fx - 100, fy - 60, 420, (240, 110, 40), 0.55)
    cr.restore()
    # termómetro
    val = 300 * ramp(lt, c1 - 0.5, c1 + 1.5)
    x0, y0, y1 = 950, 520, 1180
    rrect(cr, x0 - 26, y0, 52, y1 - y0, 26); cr.set_source_rgba(0.95, 0.9, 0.8, 0.9); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    yy = lerp(y1, y0 + 20, val / 300)
    rrect(cr, x0 - 13, yy, 26, y1 - yy, 13); cr.set_source_rgb(*rgb(RED)); cr.fill()
    circle(cr, x0, y1 + 24, 42, RED); cr.arc(x0, y1 + 24, 42, 0, 6.283); cr.set_source_rgb(*rgb(INK)); cr.stroke()
    frame_border(cr)
    if lt < c1: label(cr, "NUBE ARDIENTE", 1505, GOLD, 1)
    else: label(cr, f"{int(val)} °C", 1505, RED, 1, 60)
    clock(cr, "QUEDAN 0 H")
    fr = fin(s_, 0.5)
    fl = ramp(lt, s["end"] - s["start"] - 0.8, s["end"] - s["start"] - 0.1)
    if fl > 0: fr = cv2.addWeighted(fr, 1 - fl * 0.85, np.full_like(fr, (190, 225, 245)), fl * 0.85, 0)
    return fr

def plaster(cr, x, y, s, ang, seed):
    """Molde de yeso: silueta abstracta acurrucada (sin detalle anatómico)."""
    cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(s, s)
    cr.move_to(-120, 10); cr.curve_to(-120, -40, -60, -60, 0, -50)
    cr.curve_to(60, -45, 110, -20, 120, 10); cr.curve_to(100, 40, 40, 30, 0, 36)
    cr.curve_to(-50, 42, -110, 40, -120, 10); cr.close_path()
    cr.set_source(dib.radial(cr, -20, -20, 160, [(0, (240, 234, 220), 1), (1, (180, 170, 150), 1)])); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    circle(cr, -130, -18, 30, (222, 214, 198)); cr.arc(-130, -18, 30, 0, 6.283); cr.set_source_rgb(*rgb(INK)); cr.stroke()
    cr.restore()

def sc_moldes(t, lt, s):
    s_, cr = surf(); bg(cr, 0.1)
    cr.save(); cam(cr, lerp(1.15, 1.0, ramp(lt, 0, 4.2)), 540, 980)
    # vitrina de museo
    rrect(cr, 120, 640, 840, 620, 16); cr.set_source_rgba(1, 1, 1, 0.18); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(5); cr.stroke()
    cr.rectangle(120, 1180, 840, 80); cr.set_source_rgb(*rgb((150, 120, 84))); cr.fill()
    plaster(cr, 380, 1110, 1.1, 0.05, 1); plaster(cr, 720, 1130, 0.9, -0.1, 2)
    cr.move_to(170, 690); cr.line_to(300, 690); cr.move_to(170, 690); cr.line_to(170, 800)
    cr.set_source_rgba(1, 1, 1, 0.6); cr.set_line_width(6); cr.stroke()
    cr.restore(); frame_border(cr)
    n = int(1000 * ramp(lt, 1.6, 3.4))
    label(cr, "MOLDES DE YESO · 1863", 1505, GOLD, ramp(lt, 0.2, 0.5))
    clock(cr, f"+{n:,}".replace(",", ".") + " CUERPOS", 1600, RED, ramp(lt, 1.4, 1.8))
    return fin(s_)

def sc_final(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1]
    if lt < c1:  # los que se fueron pronto: camino hacia fuera, de día
        bg(cr, 0.15)
        cr.save(); cam(cr, 1.0 + lt * 0.02, 540, 1000)
        ash_column(cr, 300, 420, ramp(lt, 0, 3), t)
        vesuvius(cr, 300, 1150, 420, 300, vines=False)
        cr.move_to(380, 1240); cr.curve_to(600, 1260, 800, 1320, 1100, 1300); cr.line_to(1100, 1360); cr.curve_to(800, 1380, 600, 1320, 380, 1290); cr.close_path()
        cr.set_source_rgb(*rgb((214, 190, 140))); cr.fill()
        cr.rectangle(0, 1240, W, 6); cr.set_source_rgb(*rgb(INK)); cr.fill()
        for i in range(5):
            x = 520 + i * 110 + lt * 70; y = 1268 + i * 12
            figure(cr, x, y, 0.8, bundle=i % 2 == 0, walk=lt * 8 + i)
        cr.restore(); frame_border(cr)
        label(cr, "VETE EN LAS PRIMERAS HORAS", 1505, GOLD, ramp(lt, 0.2, 0.5), 44)
        clock(cr, "QUEDAN 18 HORAS", 1600, RED, ramp(lt, 0.6, 1.0))
        return fin(s_)
    # vuelve la montaña que ruge: enlaza con el principio
    k = ramp(lt, c1, c1 + 3)
    bg(cr, 0.3 + 0.25 * k, 0.6 * k)
    cr.save(); cam(cr, 1.0 + 0.06 * k, 540, 1000, dx=math.sin(t * 45) * 5 * k)
    ash_column(cr, 520, 560, 0.3 + 0.7 * k, t, red=0.5 * k)
    vesuvius(cr, 540, 1150, 620, 420, night=0.5 * k, vines=False)
    town(cr, 1240, night=0.4 * k)
    cr.restore(); frame_border(cr)
    clock(cr, "NO ESPERES 18 HORAS", 1600, RED, 1)
    return fin(s_, 0.4)
