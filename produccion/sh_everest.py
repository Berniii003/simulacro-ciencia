"""Escenas del Short C3 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo a 8.000 metros sin oxígeno?
Estilo del canal: anatomía plana estilizada en rojo y blanco sobre fondo oscuro (nada gore)."""
import os, math, numpy as np
import vert
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, label_box, rgb
from canales import CANALES
from sh_rayo import figure, grid, heart, ecg, head, lungs
from sh_insomnio import big, brain, clock, eye

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]
NAME = "C3_everest"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C3_everest_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO A 8.000 METROS SIN OXÍGENO?"
ACCENT = ("8.000", "OCHO", "MIL", "OXÍGENO?", "TRES", "MINUTOS", "TERCIO.", "CORAZÓN", "MORIR.", "DESPIERTOS.",
          "GLÓBULOS", "ROJOS", "MESSNER", "HABELER", "ENGAÑA:", "LÍQUIDO:", "MUERTE:", "GASTA.", "HORA", "BAJAR.", "PREGÚNTATELO…")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 42.0
SFX = {"golpe": "hit", "sangre": "boom", "giro": "hit", "messner": "whoosh", "edema": "hit", "zona": "boom", "final": "whoosh"}

RED = C["ACCENT"]; WHITE = (255, 255, 255)
vert.AMBER = RED; vert.CYAN = (255, 255, 255)
SKIN = (236, 232, 236); DARK = (40, 18, 26); SNOW = (240, 236, 240); ROCK = (70, 34, 44)

def bg(cr, a=(8, 6, 12), b=(26, 12, 20)): dib.fill_bg(cr, a, b)
def cue(s, i): return s["cues"][i] if len(s["cues"]) > i else 99

# ---------- piezas ----------
def everest(cr, base=1250, s=1.0, cx=540, snow=True):
    """Pico plano estilizado: roca oscura, nieve blanca, arista roja."""
    cr.save(); cr.translate(cx, base); cr.scale(s, s)
    pts = [(-620, 0), (-380, -260), (-260, -200), (-90, -560), (0, -640), (70, -560), (200, -380), (300, -420), (620, 0)]
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.close_path(); cr.set_source_rgb(*rgb(ROCK)); cr.fill()
    if snow:
        cr.move_to(-150, -440); cr.line_to(-90, -560); cr.line_to(0, -640); cr.line_to(70, -560); cr.line_to(140, -460)
        cr.line_to(80, -480); cr.line_to(30, -430); cr.line_to(-20, -500); cr.line_to(-80, -420); cr.close_path()
        cr.set_source_rgb(*rgb(SNOW)); cr.fill()
        cr.move_to(-380, -260); cr.line_to(-330, -200); cr.line_to(-300, -230); cr.line_to(-260, -200); cr.close_path(); cr.fill()
    cr.move_to(-90, -560); cr.line_to(0, -640); cr.line_to(70, -560); cr.line_to(200, -380)
    cr.set_source_rgb(*rgb(RED)); cr.set_line_width(8); cr.stroke()
    cr.restore()

def snowfall(cr, t, n=90, a=0.7, wind=220):
    rng = np.random.default_rng(2)
    for i in range(n):
        x0 = rng.random() * W; y0 = rng.random() * H; sp = 120 + rng.random() * 200
        x = (x0 + t * wind) % (W + 40) - 20; y = (y0 + t * sp) % H
        circle(cr, x, y, 3 + rng.random() * 4, WHITE, a * (0.4 + 0.6 * rng.random()))

def climber(cr, x, y, s=1.0, tilt=0.0, mask=False):
    cr.save(); cr.translate(x, y); cr.rotate(tilt); cr.translate(-x, -y)
    figure(cr, x, y, s, fill=RED, line=SKIN, lw=5)
    if mask:
        circle(cr, x + 40 * s, y + 90 * s, 26 * s, WHITE)
    cr.restore()

def molecules(cr, t, n, x0, y0, x1, y1, seed=1, a=1.0, r=16):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = x0 + rng.random() * (x1 - x0) + 12 * math.sin(t * 2 + i)
        y = y0 + rng.random() * (y1 - y0) + 12 * math.cos(t * 1.7 + i)
        circle(cr, x - r * 0.55, y, r, RED, a); circle(cr, x + r * 0.55, y, r, RED, a)
        cr.arc(x - r * 0.55, y, r, 0, 6.283); cr.arc(x + r * 0.55, y, r, 0, 6.283)
        cr.set_source_rgba(1, 1, 1, 0.8 * a); cr.set_line_width(3); cr.stroke()

def cell(cr, x, y, r, a=1.0, ox=1.0):
    """Glóbulo rojo plano (disco con centro hundido); ox = cuánto oxígeno lleva."""
    col = tuple(int(lerp(d, c, ox)) for d, c in zip((90, 40, 70), RED))
    cr.save(); cr.translate(x, y); cr.scale(1, 0.62)
    circle(cr, 0, 0, r, col, a); circle(cr, 0, 0, r * 0.5, tuple(int(c * 0.75) for c in col), a)
    cr.arc(0, 0, r, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.7 * a); cr.set_line_width(4); cr.stroke()
    cr.restore()

def vessel(cr, t, y0, y1, n, ox, speed=160, a=1.0, seed=3):
    cr.rectangle(0, y0, W, y1 - y0); cr.set_source_rgba(0.35, 0.08, 0.12, a); cr.fill()
    cr.move_to(0, y0); cr.line_to(W, y0); cr.move_to(0, y1); cr.line_to(W, y1)
    cr.set_source_rgba(1, 1, 1, 0.8 * a); cr.set_line_width(8); cr.stroke()
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = (rng.random() * (W + 200) + t * speed) % (W + 200) - 100
        y = y0 + 40 + rng.random() * (y1 - y0 - 80)
        cell(cr, x, y, 46, a, ox)

# ---------- escenas ----------
def sc_cumbre(t, lt, s):
    s_, cr = surf(); bg(cr)
    z = 1.0 + 0.05 * lt
    cr.save(); cr.translate(540, 1300); cr.scale(z, z); cr.translate(-540, -1300)
    everest(cr, 1500, 1.25)
    climber(cr, 540, 594, 0.14, math.sin(t * 1.5) * 0.05)
    cr.restore()
    snowfall(cr, t, 70, 0.6)
    label_box(cr, "8.849 m · SIN BOTELLA", 540, 1560, 50, WHITE, ramp(lt, 0.6, 1.0))
    return glow(to_bgr(s_), 0.4)

def sc_golpe(t, lt, s):
    s_, cr = surf(); bg(cr, (14, 6, 10), (36, 10, 16))
    rem = max(0.0, 180 - lt * 40)
    m, sec = int(rem // 60), int(rem % 60)
    rrect(cr, 240, 560, 600, 220, 30); cr.set_source_rgba(0, 0, 0, 0.6); cr.fill()
    big(cr, f"{m}:{sec:02d}", 540, 670, 170, RED if rem < 60 else WHITE, 1, False)
    head(cr, 520, 1080, 0.85 + 0.01 * math.sin(t * 6), t, 1.0 - ramp(lt, 1.0, 4.0))
    # niebla que tapa la cabeza
    k = ramp(lt, 1.2, 4.2)
    for i in range(9):
        a = i * 0.7 + t * 0.6
        glow_dot(cr, 520 + math.cos(a) * 160, 1000 + math.sin(a) * 120, 180, (200, 190, 200), 0.25 * k)
    label_box(cr, "SIN ACLIMATARTE", 540, 1560, 50, RED, ramp(lt, 0.4, 0.8))
    return glow(to_bgr(s_), 0.45)

def sc_aire(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr, 0.04)
    k = ramp(lt, 0.8, 2.4)
    for i, (x, lab, n) in enumerate(((290, "NIVEL DEL MAR", 27), (790, "8.000 m", 9))):
        cr.arc(x, 900, 210, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.08); cr.fill_preserve()
        cr.set_source_rgb(1, 1, 1); cr.set_line_width(8); cr.stroke()
        cr.save(); cr.arc(x, 900, 200, 0, 6.283); cr.clip()
        nn = n if i == 0 else int(lerp(27, 9, k))
        molecules(cr, t, nn, x - 170, 730, x + 170, 1070, seed=5 + i, r=17)
        cr.restore()
        big(cr, lab, x, 1170, 44, WHITE if i == 0 else RED, 1, False)
    big(cr, "1/3", 790, 560, 130, RED, ramp(lt, 2.0, 2.5))
    label_box(cr, "MENOS OXÍGENO POR BOCANADA", 540, 1560, 42, WHITE, ramp(lt, 2.4, 2.8))
    return glow(to_bgr(s_), 0.45)

def sc_jadeo(t, lt, s):
    s_, cr = surf(); bg(cr)
    br = math.sin(t * 9)
    figure(cr, 540, 540, 0.85, fill=DARK)
    lungs(cr, 540, 820, 0.75, br)
    for i in range(5):  # vaho
        ph = (t * 1.5 + i / 5) % 1
        circle(cr, 620 + ph * 220, 590 - ph * 60, 20 + ph * 50, WHITE, 0.35 * (1 - ph))
    # medidor de saturación que no sube
    sat = 72 + 2 * math.sin(t * 3)
    rrect(cr, 140, 1470, 800, 40, 20); cr.set_source_rgba(1, 1, 1, 0.12); cr.fill()
    rrect(cr, 140, 1470, 800 * sat / 100, 40, 20); cr.set_source_rgb(*rgb(RED)); cr.fill()
    big(cr, "O₂ EN SANGRE", 540, 1425, 36, WHITE, 0.9, False)
    label_box(cr, "NO SE LLENA", 540, 1600, 50, RED, ramp(lt, 1.6, 2.0))
    return glow(to_bgr(s_), 0.45)

def sc_corazon(t, lt, s):
    s_, cr = surf(); bg(cr, (12, 4, 8), (34, 8, 14)); grid(cr, 0.05)
    rate = lerp(1.2, 2.6, ramp(lt, 0, 2.5))
    beat = 1 + 0.12 * max(0, math.sin(t * rate * 6.283)) ** 8
    heart(cr, 540, 900, 280, RED, 1.0, beat)
    ecg(cr, t * rate / 1.4 * 1.6, 1440, amp=80)
    bpm = int(lerp(70, 140, ramp(lt, 0, 2.5)))
    big(cr, f"{bpm} LPM", 540, 560, 64, WHITE, 1, False)
    label_box(cr, "CORAZÓN A TOPE", 540, 1600, 54, WHITE, ramp(lt, 0.5, 0.9))
    return glow(to_bgr(s_), 0.5)

def sc_sangre(t, lt, s):
    s_, cr = surf(); bg(cr); c1 = cue(s, 1)
    if lt < c1:
        # jeringa y tienda en el campamento
        everest(cr, 1450, 0.8, 540, True)
        k = ramp(lt, 0.3, 1.5)
        cr.save(); cr.translate(540, 820); cr.rotate(-0.5)
        rrect(cr, -60, -260, 120, 420, 20); cr.set_source_rgba(1, 1, 1, 0.9); cr.set_line_width(8); cr.stroke()
        rrect(cr, -48, 150 - 400 * k, 96, 400 * k, 14); cr.set_source_rgb(*rgb((120, 40, 70))); cr.fill()
        cr.rectangle(-8, 160, 16, 160); cr.set_source_rgb(1, 1, 1); cr.fill()
        cr.rectangle(-90, -290, 180, 30); cr.fill()
        cr.restore()
        label_box(cr, "8.400 m · SANGRE ARTERIAL", 540, 1560, 44, WHITE, ramp(lt, 0.5, 0.9))
    else:
        lt2 = lt - c1
        big(cr, "OXÍGENO EN SANGRE", 540, 520, 54, WHITE, 1, False)
        for i, (lab, v, col) in enumerate((("NORMAL", 13, WHITE), ("GRAVE", 8, (255, 150, 150)), ("8.400 m", 3.3, RED))):
            y = 700 + i * 210
            big(cr, lab, 240, y, 46, col, 1, False)
            w = 520 * v / 13 * ramp(lt2, 0.2 + i * 0.4, 0.8 + i * 0.4)
            rrect(cr, 400, y - 40, 520, 80, 20); cr.set_source_rgba(1, 1, 1, 0.1); cr.fill()
            if w > 1: rrect(cr, 400, y - 40, max(40, w), 80, 20); cr.set_source_rgb(*rgb(col)); cr.fill()
        label_box(cr, "NIVEL DE PACIENTE CRÍTICO", 540, 1560, 44, RED, ramp(lt2, 1.6, 2.0))
    return glow(to_bgr(s_), 0.45)

def sc_giro(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr, 0.05)
    snowfall(cr, t, 50, 0.4)
    walk = math.sin(t * 4)
    for i in range(3):
        x = 260 + i * 280
        figure(cr, x, 640 + 10 * abs(walk), 0.75, fill=RED if i == 1 else DARK)
    cr.move_to(380, 520); cr.curve_to(400, 470, 460, 470, 480, 520)
    for i, w in enumerate(("DESPIERTOS", "HABLANDO", "CAMINANDO")):
        label_box(cr, w, 540, 1460, 52, WHITE, ramp(lt, 0.2 + i * 0.7, 0.4 + i * 0.7) * (1 - ramp(lt, 0.9 + i * 0.7, 1.0 + i * 0.7) if i < 2 else 1))
    big(cr, "¿CÓMO?", 540, 1610, 70, RED, ramp(lt, 2.3, 2.6))
    return glow(to_bgr(s_), 0.5)

def sc_globulos(t, lt, s):
    s_, cr = surf(); bg(cr)
    k = ramp(lt, 0.5, 4.5)
    n = int(lerp(6, 22, k))
    vessel(cr, t, 620, 1180, n, 0.9, 140 + 60 * k)
    days = int(lerp(1, 40, k))
    big(cr, f"DÍA {days}", 540, 545, 80, WHITE, 1, False)
    label_box(cr, "MÁS GLÓBULOS ROJOS", 540, 1470, 48, RED, ramp(lt, 1.0, 1.4))
    label_box(cr, "SANGRE MÁS ESPESA", 540, 1600, 48, WHITE, ramp(lt, 3.0, 3.4))
    return glow(to_bgr(s_), 0.45)

def sc_messner(t, lt, s):
    s_, cr = surf(); bg(cr)
    everest(cr, 1450, 1.1)
    k = ramp(lt, 0.2, 4.5)
    # dos escaladores que suben por la arista
    for i in range(2):
        u = max(0, k - i * 0.08)
        x = lerp(240, 520, u); y = lerp(1300, 790, u)
        climber(cr, x - i * 50, y, 0.13, 0.15)
    big(cr, "1978", 540, 590, 100, WHITE, ramp(lt, 0.1, 0.5), True)
    # botella tachada
    bx, by = 880, 1520
    rrect(cr, bx - 40, by - 110, 80, 200, 30); cr.set_source_rgb(*rgb((200, 200, 210))); cr.fill()
    cr.rectangle(bx - 15, by - 140, 30, 30); cr.fill()
    q = ramp(lt, 2.0, 2.4)
    cr.move_to(bx - 90, by + 100); cr.line_to(bx + 90, by - 150); cr.set_source_rgba(*rgb(RED), q); cr.set_line_width(18); cr.stroke()
    label_box(cr, "MESSNER Y HABELER", 420, 1600, 46, WHITE, ramp(lt, 0.8, 1.2))
    return glow(to_bgr(s_), 0.4)

def sc_cerebro(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr, 0.04)
    pat = [0.5 + 0.5 * math.sin(t * 2 + i * 1.3) * (1 - ramp(lt, 0.5, 3.0)) + 0.0 for i in range(24)]
    sway = math.sin(t * 1.6) * 0.06 * ramp(lt, 0.3, 1.5)
    cr.save(); cr.translate(540, 860); cr.rotate(sway); cr.translate(-540, -860)
    brain(cr, 540, 860, 1.2, pat, t)
    cr.restore()
    # flechas que señalan direcciones equivocadas
    k = ramp(lt, 1.6, 2.2)
    for i, (x, y, a) in enumerate(((240, 560, 0.6), (840, 600, 2.5), (820, 1180, -2.2))):
        cr.save(); cr.translate(x, y); cr.rotate(a + math.sin(t * 3 + i) * 0.2)
        cr.move_to(-60, 0); cr.line_to(40, 0); cr.move_to(20, -24); cr.line_to(50, 0); cr.line_to(20, 24)
        cr.set_source_rgba(*rgb(RED), k); cr.set_line_width(12); cr.stroke(); cr.restore()
    label_box(cr, "DECIDES PEOR", 540, 1500, 52, RED, ramp(lt, 0.6, 1.0))
    label_box(cr, "Y NO LO NOTAS", 540, 1610, 44, WHITE, ramp(lt, 2.4, 2.8))
    return glow(to_bgr(s_), 0.45)

def sc_edema(t, lt, s):
    s_, cr = surf(); bg(cr)
    k = ramp(lt, 0.4, 3.0)
    # vaso que gotea líquido claro (agua, no sangre)
    vessel(cr, t, 640, 900, 8, 0.6, 120)
    rng = np.random.default_rng(8)
    for i in range(int(26 * k)):
        x = rng.random() * W; ph = (t * 0.8 + rng.random()) % 1
        y = 900 + ph * 260
        cr.move_to(x, y - 22); cr.curve_to(x + 14, y, x + 10, y + 14, x, y + 14); cr.curve_to(x - 10, y + 14, x - 14, y, x, y - 22)
        cr.set_source_rgba(0.75, 0.88, 1.0, 0.8 * (1 - ph)); cr.fill()
    # iconos pulmón / cerebro
    lungs(cr, 300, 1480, 0.36, math.sin(t * 6))
    cr.save(); cr.translate(780, 1470); cr.scale(0.32, 0.32); brain(cr, 0, 0, 1.0, None, t); cr.restore()
    big(cr, "PULMONES", 300, 1630, 38, WHITE, ramp(lt, 1.6, 2.0), True)
    big(cr, "CEREBRO", 780, 1630, 38, WHITE, ramp(lt, 2.0, 2.4), True)
    big(cr, "PIERDEN LÍQUIDO", 540, 560, 62, RED, ramp(lt, 0.4, 0.8), True)
    return glow(to_bgr(s_), 0.45)

def sc_zona(t, lt, s):
    s_, cr = surf(); bg(cr, (6, 4, 8), (20, 8, 14))
    everest(cr, 1400, 1.2)
    k = ramp(lt, 0.3, 1.2)
    # franja de la zona de la muerte
    cr.rectangle(0, 620, W, 140); cr.set_source_rgba(*rgb(RED), 0.28 * k); cr.fill()
    cr.move_to(0, 760); cr.line_to(W, 760); cr.set_source_rgba(*rgb(RED), k); cr.set_line_width(6); cr.set_dash([24, 16]); cr.stroke(); cr.set_dash([])
    big(cr, "8.000 m", 170, 800, 40, RED, k, False)
    big(cr, "ZONA DE LA MUERTE", 540, 520, 70, WHITE, k, True)
    # batería que se vacía
    c1 = cue(s, 1)
    q = ramp(lt, c1 - 0.5, c1 + 3)
    rrect(cr, 360, 1450, 340, 130, 20); cr.set_source_rgba(1, 1, 1, 0.9); cr.set_line_width(8); cr.stroke()
    cr.rectangle(700, 1485, 24, 60); cr.set_source_rgb(1, 1, 1); cr.fill()
    rrect(cr, 376, 1466, 308 * (1 - 0.85 * q), 98, 12); cr.set_source_rgb(*rgb(RED)); cr.fill()
    return glow(to_bgr(s_), 0.45)

def sc_reloj(t, lt, s):
    s_, cr = surf(); bg(cr); snowfall(cr, t, 60, 0.4)
    clock(cr, 540, 720, 220, lt * 2.2)
    # escaladores que bajan
    for i in range(3):
        x = 230 + i * 280 + lt * 40; y = 1000 + i * 30 + lt * 12
        climber(cr, x, y, 0.15, 0.25)
    cr.move_to(150, 1080); cr.line_to(960, 1220); cr.set_source_rgba(1, 1, 1, 0.5); cr.set_line_width(6); cr.stroke()
    label_box(cr, "CADA HORA CUENTA", 540, 1600, 52, RED, ramp(lt, 0.3, 0.7))
    return glow(to_bgr(s_), 0.45)

def sc_final(t, lt, s):
    s_, cr = surf(); bg(cr)
    z = lerp(0.7, 1.25, ease(min(1, lt / 3.5)))
    cr.save(); cr.translate(540, 1300); cr.scale(z, z); cr.translate(-540, -1300)
    everest(cr, 1500, 1.25)
    climber(cr, 540, 594, 0.14)
    cr.restore()
    snowfall(cr, t, 70, 0.6)
    big(cr, "8.000 m", 540, 1560, 90, RED, ramp(lt, 1.0, 1.5), True)
    return glow(to_bgr(s_), 0.4)
