"""Escenas del Short B2 (BILLETE SOLO IDA): ¿sobrevivirías una semana en un barco pirata?
Estilo: grabado histórico sepia con tramas de tinta y acentos rojos (piezas comunes de sh_pompeya)."""
import os, math, numpy as np, cv2
import vert
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, rgb
from canales import CANALES
from sh_pompeya import (INK, RED, GOLD, mix, fin, bg, hatch, cam, figure, clock, label, frame_border)

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B2_pirata"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B2_pirata_voz.json"
HOOK = "¿SOBREVIVIRÍAS UNA SEMANA EN UN BARCO PIRATA?"
ACCENT = ("PIRATA?", "PIRATA", "SEMANA", "OCHENTA", "VEINTE", "RATAS", "BICHOS", "REGLAS", "VOTOS",
          "OCHOCIENTOS", "BOTÍN", "TRAMPA", "ISLA", "DESIERTA", "MARINA", "AHORCARON", "CIENTOS", "OTRA", "VEZ…")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 43.0
SFX = {"giro": "hit", "isla": "boom", "horca": "hit", "brazo": "hit"}

vert.AMBER = C["ACCENT"]
vert.CYAN = (226, 92, 70)

WOOD0, WOOD1 = (150, 108, 66), (96, 66, 40)
SEA = (88, 104, 100)

# ---------- piezas ----------
def waves(cr, y, t, a=1.0, night=0.0, amp=14, n=4):
    for j in range(n):
        yy = y + j * 46
        cr.move_to(0, H)
        cr.line_to(0, yy)
        for x in range(0, W + 20, 20):
            cr.line_to(x, yy + amp * math.sin(x * 0.02 + t * 1.6 + j * 1.7))
        cr.line_to(W, H); cr.close_path()
        cr.set_source_rgba(*rgb(mix(mix(SEA, (190, 170, 130), 0.25 * j / n), (30, 34, 36), night)), a); cr.fill_preserve()
        cr.set_source_rgba(*rgb(INK), 0.55 * a); cr.set_line_width(2.5); cr.stroke()

def ship(cr, x, y, s=1.0, t=0.0, night=0.0, flag=True, sails=1.0):
    """Balandra/fragata de perfil, con bandera negra."""
    cr.save(); cr.translate(x, y + 6 * math.sin(t * 1.4)); cr.rotate(0.025 * math.sin(t * 1.1)); cr.scale(s, s)
    # casco
    cr.move_to(-300, -40); cr.line_to(300, -60); cr.curve_to(270, 20, 220, 60, 160, 70)
    cr.line_to(-200, 70); cr.curve_to(-260, 50, -290, 0, -300, -40); cr.close_path()
    cr.set_source_rgb(*rgb(mix(WOOD0, (40, 30, 24), night))); cr.fill_preserve()
    cr.save(); cr.clip(); hatch(cr, -300, -60, 300, 70, 10, 0.25, 0.35); cr.restore()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    # franja roja y troneras
    cr.move_to(-292, -14); cr.line_to(292, -30); cr.set_source_rgb(*rgb(RED)); cr.set_line_width(10); cr.stroke()
    for k in range(7):
        cr.rectangle(-220 + k * 62, 8 - k * 1.6, 22, 16); cr.set_source_rgb(*rgb(INK)); cr.fill()
    # mástiles y velas
    for mx, mh in ((-120, 360), (90, 420)):
        cr.move_to(mx, -50); cr.line_to(mx, -50 - mh); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(7); cr.stroke()
        for k in range(2):
            top = -50 - mh + 30 + k * mh * 0.45; hh = mh * 0.38 * sails
            w = 130 - k * 10
            cr.move_to(mx - w, top); cr.line_to(mx + w, top)
            cr.curve_to(mx + w + 14, top + hh * 0.5, mx + w + 8, top + hh, mx + w - 6, top + hh)
            cr.line_to(mx - w + 6, top + hh); cr.curve_to(mx - w + 14, top + hh * 0.5, mx - w - 6, top + hh * 0.3, mx - w, top)
            cr.close_path()
            cr.set_source_rgb(*rgb(mix((232, 216, 178), (80, 72, 62), night))); cr.fill_preserve()
            cr.save(); cr.clip(); hatch(cr, mx - w, top, mx + w, top + hh, 13, 1.4, 0.18); cr.restore()
            cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    # bauprés y jarcia
    cr.move_to(290, -60); cr.line_to(420, -130); cr.set_line_width(6); cr.stroke()
    cr.set_line_width(1.5)
    for mx, mh in ((-120, 360), (90, 420)):
        cr.move_to(mx, -50 - mh); cr.line_to(mx - 170, -45); cr.move_to(mx, -50 - mh); cr.line_to(mx + 170, -55)
    cr.stroke()
    if flag:
        fx, fy = 90, -470
        wv = math.sin(t * 5)
        cr.move_to(fx, fy); cr.curve_to(fx + 40, fy - 10 + 8 * wv, fx + 80, fy + 10 - 8 * wv, fx + 120, fy + 4 * wv)
        cr.line_to(fx + 120, fy + 70 + 4 * wv); cr.curve_to(fx + 80, fy + 80 - 8 * wv, fx + 40, fy + 60 + 8 * wv, fx, fy + 70)
        cr.close_path(); cr.set_source_rgb(0.06, 0.05, 0.05); cr.fill()
        circle(cr, fx + 58, fy + 30, 13, (236, 228, 210))
        cr.move_to(fx + 38, fy + 50); cr.line_to(fx + 78, fy + 62); cr.move_to(fx + 78, fy + 50); cr.line_to(fx + 38, fy + 62)
        cr.set_source_rgb(*rgb((236, 228, 210))); cr.set_line_width(5); cr.stroke()
    cr.restore()

def rat(cr, x, y, s=1.0, d=1, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s * d, s)
    cr.save(); cr.scale(1.0, 0.55); circle(cr, 0, 0, 26, (60, 46, 36)); cr.restore()
    circle(cr, 24, -4, 12, (60, 46, 36)); circle(cr, 20, -14, 6, (90, 70, 56))
    cr.move_to(-24, 0); cr.curve_to(-50, -10 + 6 * math.sin(t * 8), -60, 10, -80, 0)
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    cr.restore()

def coin(cr, x, y, r=26, a=1.0):
    circle(cr, x, y, r, (226, 196, 110), a)
    cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(2.5); cr.stroke()
    cr.arc(x, y, r * 0.62, 0, 6.283); cr.set_line_width(1.5); cr.stroke()

def candle(cr, x, y, lit=1.0, t=0.0):
    cr.rectangle(x - 22, y - 160, 44, 160); cr.set_source_rgb(*rgb((236, 226, 196))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    cr.move_to(x, y - 160); cr.line_to(x, y - 178); cr.set_line_width(3); cr.stroke()
    if lit > 0:
        glow_dot(cr, x, y - 200, 150, (255, 200, 110), 0.55 * lit)
        fl = 1 + 0.08 * math.sin(t * 20)
        cr.move_to(x, y - 230 * fl); cr.curve_to(x + 18, y - 200, x + 14, y - 182, x, y - 178)
        cr.curve_to(x - 14, y - 182, x - 18, y - 200, x, y - 230 * fl)
        cr.set_source_rgba(*rgb((250, 170, 60)), lit); cr.fill()
    else:
        for i in range(5):
            ph = (t * 0.6 + i / 5) % 1
            circle(cr, x + 10 * math.sin(ph * 9), y - 185 - ph * 160, 6 + ph * 14, (120, 110, 100), 0.4 * (1 - ph))

def parchment(cr, x, y, w, h):
    cr.move_to(x, y); cr.line_to(x + w, y + 6); cr.line_to(x + w - 8, y + h); cr.line_to(x + 6, y + h - 6); cr.close_path()
    cr.set_source_rgb(*rgb((240, 226, 190))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()

def chest(cr, x, y, op=0.0, glowk=1.0):
    w, h = 360, 210
    if op > 0: glow_dot(cr, x, y - 60, 320, (255, 210, 110), 0.6 * op * glowk)
    rrect(cr, x - w / 2, y - h / 2, w, h, 14); cr.set_source_rgb(*rgb(WOOD0)); cr.fill_preserve()
    cr.save(); cr.clip(); hatch(cr, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 12, 0.2, 0.3); cr.restore()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(5); cr.stroke()
    for bx in (-120, 120):
        cr.rectangle(x + bx - 12, y - h / 2, 24, h); cr.set_source_rgb(*rgb((60, 52, 46))); cr.fill()
    if op > 0:
        for i in range(14):
            coin(cr, x - 150 + (i * 23) % 300, y - h / 2 - 8 - 14 * (i % 3), 22, min(1, op * 2))
    # tapa
    cr.save(); cr.translate(x - w / 2, y - h / 2); cr.rotate(-1.9 * op)
    cr.move_to(0, 0); cr.line_to(w, 0); cr.curve_to(w, -120, 0, -120, 0, 0); cr.close_path()
    cr.set_source_rgb(*rgb(WOOD1)); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(5); cr.stroke()
    cr.restore()
    rrect(cr, x - 26, y - h / 2 - 10, 52, 50, 6); cr.set_source_rgb(*rgb(GOLD)); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()

# ---------- escenas ----------
def sc_hook(t, lt, s):
    s_, cr = surf()
    dib.fill_bg(cr, (210, 120, 80), (236, 200, 150))
    glow_dot(cr, 760, 900, 300, (255, 220, 150), 0.6); circle(cr, 760, 930, 90, (250, 210, 140))
    cr.save(); cam(cr, 1.06 - lt * 0.02, 540, 1000)
    waves(cr, 1080, t, n=2, amp=10)
    ship(cr, 520, 1120, 0.82 + 0.03 * lt, t)
    waves(cr, 1180, t + 1, n=2, amp=16)
    cr.restore(); frame_border(cr)
    return fin(s_, 0.35)

def sc_cubierta(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1]
    bg(cr, 0.55)
    cr.save(); cam(cr, lerp(1.12, 1.0, ramp(lt, 0, 3)), 540, 980, dy=8 * math.sin(t * 1.3))
    # bodega en corte
    x, y, w, h = 80, 640, 920, 600
    cr.rectangle(x, y, w, h); cr.set_source_rgb(*rgb((88, 64, 44))); cr.fill_preserve()
    cr.save(); cr.clip(); hatch(cr, x, y, x + w, y + h, 12, 0.15, 0.35)
    for k in range(1, 4):  # cuadernas
        cr.move_to(x + k * w / 4, y); cr.line_to(x + k * w / 4, y + h)
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(8); cr.stroke(); cr.restore()
    cr.rectangle(x, y, w, h); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(6); cr.stroke()
    glow_dot(cr, 540, 720, 260, (255, 190, 100), 0.35)
    n = int(lerp(20, 80, ramp(lt, 0.6, 3.2)))
    rng = np.random.default_rng(4)
    for i in range(n):
        row = i % 4; col = i // 4
        fx = x + 40 + (col * 47 + row * 19) % (w - 80)
        fy = y + 150 + row * 140
        figure(cr, fx, fy, 0.6, mix((206, 178, 130), (240, 222, 180), rng.random()), walk=0)
    if lt > c1:  # ratas y agua en el fondo
        cr.rectangle(x, y + h - 40, w, 40); cr.set_source_rgba(*rgb((70, 84, 60)), 0.8); cr.fill()
        for i in range(3):
            rx = (x + 60 + (lt - c1) * 260 + i * 330) % (w - 40) + x
            rat(cr, rx, y + h - 54, 1.0, 1, t + i)
    cr.restore(); frame_border(cr)
    if lt < c1:
        label(cr, f"{n} HOMBRES", 1505, GOLD, ramp(lt, 0.2, 0.5))
        clock(cr, "UN MERCANTE: 20", 1600, RED, ramp(lt, 2.4, 2.8))
    else:
        label(cr, "RATAS Y AGUA PODRIDA", 1505, GOLD, 1)
        clock(cr, "DÍA 1 · AÑO 1720", 1600, RED, 1)
    return fin(s_, 0.2)

def sc_galleta(t, lt, s):
    s_, cr = surf(); bg(cr, 0.2)
    k = ramp(lt, 0, 3.5)
    cr.save(); cam(cr, lerp(0.9, 1.15, k), 540, 950)
    # plato de madera
    cr.save(); cr.translate(540, 1000); cr.scale(1, 0.45); circle(cr, 0, 0, 420, WOOD0); cr.arc(0, 0, 420, 0, 6.283)
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(6); cr.stroke(); cr.restore()
    # galleta que "camina"
    gx = 540 + 30 * math.sin(lt * 2.4); gy = 950 + 6 * abs(math.sin(lt * 4.8))
    rrect(cr, gx - 220, gy - 150, 440, 300, 40); cr.set_source_rgb(*rgb((214, 180, 120))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(5); cr.stroke()
    for i in range(4):
        for j in range(3): circle(cr, gx - 150 + i * 100, gy - 80 + j * 80, 9, (120, 90, 56))
    rng = np.random.default_rng(9)
    for i in range(int(6 + 26 * k)):
        a = rng.random() * 6.28 + lt * (0.6 + rng.random())
        bx = gx + math.cos(a) * 190 * rng.random(); by = gy + math.sin(a) * 130 * rng.random()
        cr.save(); cr.translate(bx, by); cr.rotate(a)
        cr.save(); cr.scale(1, 0.55); circle(cr, 0, 0, 12, (40, 26, 18)); cr.restore()
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(2)
        for l in (-1, 1):
            for q in (-6, 0, 6):
                cr.move_to(q, 0); cr.line_to(q + 3 * math.sin(lt * 20 + i), 13 * l)
        cr.stroke(); cr.restore()
    # patitas de la galleta
    if lt > 1.8:
        for lx in (-120, 120):
            sw = 18 * math.sin(lt * 9 + lx)
            cr.move_to(gx + lx, gy + 150); cr.line_to(gx + lx + sw, gy + 200)
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(8); cr.stroke()
    cr.restore(); frame_border(cr)
    label(cr, "GALLETA CON BICHOS", 1505, GOLD, ramp(lt, 0.2, 0.5))
    clock(cr, "«ANDABA SOLA»", 1600, RED, ramp(lt, 1.8, 2.2))
    return fin(s_, 0.2)

def sc_codigo(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1]
    if lt < c1:
        night = ramp(lt, 2.6, 3.4)
        bg(cr, 0.4 + 0.5 * night)
        cr.save(); cam(cr, 1.0 + 0.03 * lt, 540, 950)
        parchment(cr, 150, 620, 520, 640)
        cr.set_source_rgba(*rgb(INK), 0.7); cr.set_line_width(4)
        for i in range(11):
            cr.move_to(200, 720 + i * 46); cr.line_to(200 + 400 * (0.6 + 0.4 * math.sin(i * 2.3) ** 2), 720 + i * 46)
        cr.stroke()
        cr.restore()
        candle(cr, 830, 1220, 1 - ramp(lt, 2.8, 3.1), t)
        frame_border(cr)
        label(cr, "EL CÓDIGO DE ROBERTS", 1505, GOLD, ramp(lt, 0.2, 0.5))
        clock(cr, "A LAS 8: VELAS FUERA", 1600, RED, ramp(lt, 2.6, 3.0))
        return fin(s_, 0.25)
    # votación y reparto
    bg(cr, 0.3)
    cr.save(); cam(cr, lerp(1.0, 1.08, ramp(lt, c1, c1 + 4)), 540, 1000)
    for i in range(9):
        x = 140 + i * 100; up = ramp(lt, c1 + 0.2 + i * 0.12, c1 + 0.5 + i * 0.12)
        figure(cr, x, 1060, 1.0)
        cr.move_to(x + 14, 1000 - 92 + 30); cr.line_to(x + 30, lerp(980, 860, up))
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(8); cr.stroke()
    lt2 = lt - c1
    for p in range(5):
        hgt = int(min(lt2 * 4, 6)) if lt2 > 2.0 else 0
        for k in range(hgt):
            coin(cr, 200 + p * 170, 1220 - k * 12, 34)
    cr.restore(); frame_border(cr)
    label(cr, "CAPITÁN ELEGIDO A VOTOS", 1505, GOLD, 1, 44)
    clock(cr, "BOTÍN: CASI A PARTES IGUALES", 1600, RED, ramp(lt, c1 + 2.0, c1 + 2.4))
    return fin(s_, 0.2)

def _over(fr, s2):
    """Pinta encima de fr una superficie cairo transparente (para rótulos sobre texto blit)."""
    import numpy as _np
    s2.flush()
    a = _np.ndarray((H, W, 4), _np.uint8, s2.get_data()).astype(_np.float32)
    al = a[..., 3:4] / 255.0
    fr[:] = (fr.astype(_np.float32) * (1 - al) + a[..., :3] * 1.0).clip(0, 255).astype(_np.uint8)
    return fr

def sc_brazo(t, lt, s):
    s_, cr = surf(); bg(cr, 0.25, 0.15)
    cr.save(); cam(cr, 1.0 + 0.04 * lt, 540, 1000)
    # balanza: un garfio a un lado, monedas al otro
    cx, cy = 540, 760; tilt = 0.22 * ramp(lt, 0.8, 3.0)
    cr.move_to(cx, 1240); cr.line_to(cx, cy); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(12); cr.stroke()
    cr.save(); cr.translate(cx, cy); cr.rotate(-tilt)
    cr.move_to(-330, 0); cr.line_to(330, 0); cr.set_line_width(10); cr.stroke()
    for sx in (-330, 330):
        cr.move_to(sx, 0); cr.line_to(sx - 90, 230); cr.move_to(sx, 0); cr.line_to(sx + 90, 230); cr.set_line_width(3); cr.stroke()
        cr.save(); cr.translate(sx, 230); cr.rotate(tilt)
        cr.move_to(-120, 0); cr.curve_to(-90, 50, 90, 50, 120, 0); cr.close_path()
        cr.set_source_rgb(*rgb(WOOD0)); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.stroke()
        if sx < 0:  # garfio
            cr.arc(0, -70, 36, 0.3, 3.6); cr.set_line_width(12); cr.set_source_rgb(*rgb((90, 90, 96))); cr.stroke()
            cr.rectangle(-16, -34, 32, 34); cr.fill()
        else:
            nco = int(14 * ramp(lt, 0.5, 3.0))
            for k in range(nco): coin(cr, -70 + (k % 5) * 35, -16 - (k // 5) * 26, 20)
        cr.restore()
    cr.restore()
    cr.restore(); frame_border(cr)
    v = int(800 * ramp(lt, 0.5, 3.0))
    label(cr, "SEGURO POR UN BRAZO", 1505, GOLD, ramp(lt, 0.2, 0.5))
    clock(cr, f"{v} PESOS DE PLATA", 1600, RED, 1)
    return fin(s_, 0.25)

def sc_botin(t, lt, s):
    s_, cr = surf(); bg(cr, 0.65)
    op = ramp(lt, 0.3, 1.6)
    cr.save(); cam(cr, lerp(1.0, 1.18, ramp(lt, 0, 4)), 540, 1000)
    chest(cr, 540, 1080, op)
    rng = np.random.default_rng(2)
    for i in range(18):  # monedas saltando
        ph = (lt * 0.8 + rng.random()) % 1
        coin(cr, 540 + (rng.random() - .5) * 600 * ph, 960 - 420 * math.sin(ph * math.pi) * rng.random(), 18, op * (1 - ph))
    cr.restore(); frame_border(cr)
    label(cr, "UN SOLO BOTÍN", 1505, GOLD, ramp(lt, 0.2, 0.5))
    clock(cr, "> AÑOS DE SUELDO", 1600, RED, ramp(lt, 1.6, 2.0))
    return fin(s_, 0.4)

def sc_giro(t, lt, s):
    s_, cr = surf()
    dib.fill_bg(cr, (40, 30, 26), (80, 36, 28))
    op = 1 - ramp(lt, 0.4, 1.4)
    cr.save(); cam(cr, 1.18 + 0.05 * lt, 540, 1000, dx=math.sin(t * 50) * 6 * ramp(lt, 1.3, 1.6) * (1 - ramp(lt, 2.0, 2.6)))
    chest(cr, 540, 1080, op, 0.5)
    cr.restore()
    k = ramp(lt, 1.4, 2.2)
    # calavera grabada sobre el cofre
    circle(cr, 540, 760, 110 * k, (236, 228, 210), k)
    circle(cr, 500, 750, 26 * k, INK, k); circle(cr, 580, 750, 26 * k, INK, k)
    cr.move_to(540, 790); cr.line_to(528, 815 * k + 790 * (1 - k)); cr.line_to(552, 815 * k + 790 * (1 - k)); cr.close_path()
    cr.set_source_rgba(*rgb(INK), k); cr.fill()
    frame_border(cr)
    label(cr, "TIENE TRAMPA", 1505, RED, ramp(lt, 1.4, 1.8), 56)
    return fin(s_, 0.35)

def sc_isla(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1]
    dib.fill_bg(cr, (226, 206, 160), (196, 170, 120))
    glow_dot(cr, 820, 640, 220, (255, 236, 170), 0.6)
    z = lerp(1.0, 1.0, 0) if lt < c1 else lerp(1.0, 1.6, ramp(lt, c1, c1 + 1.2))
    cr.save(); cam(cr, z, 520, 1080)
    waves(cr, 1060, t, n=3, amp=8)
    # barco que se va
    ship(cr, lerp(760, 1180, ramp(lt, 0, c1 + 3)), 1000, 0.32, t)
    # islote con palmera
    cr.move_to(300, 1130); cr.curve_to(380, 1050, 660, 1050, 740, 1130); cr.close_path()
    cr.set_source_rgb(*rgb((230, 206, 150))); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    cr.move_to(600, 1080); cr.curve_to(610, 980, 640, 920, 680, 870); cr.set_line_width(12); cr.stroke()
    for a in (-2.6, -2.0, -1.2, -0.5, 0.2):
        cr.move_to(680, 870); cr.curve_to(680 + 60 * math.cos(a), 870 + 40 * math.sin(a) - 20, 680 + 110 * math.cos(a), 870 + 90 * math.sin(a), 680 + 130 * math.cos(a), 870 + 120 * math.sin(a) + 40)
        cr.set_source_rgb(*rgb((80, 90, 46))); cr.set_line_width(10); cr.stroke()
    figure(cr, 470, 1080, 0.55)
    if lt > c1:  # lo que te dejan
        k1, k2, k3 = (ramp(lt, c1 + 0.2 + i * 0.6, c1 + 0.5 + i * 0.6) for i in range(3))
        cr.save(); cr.translate(410, 1092); cr.rotate(-0.08)
        cr.rectangle(-60, -4, 120, 6); cr.set_source_rgba(*rgb(WOOD1), k1); cr.fill()
        cr.rectangle(-60, -6, 70, 4); cr.set_source_rgba(0.3, 0.3, 0.32, k1); cr.fill(); cr.restore()
        circle(cr, 520, 1090, 9, (120, 96, 60), k2)
        cr.rectangle(548, 1070, 12, 24); cr.set_source_rgba(0.5, 0.65, 0.6, k3); cr.fill()
    cr.restore(); frame_border(cr)
    if lt < c1:
        label(cr, "ABANDONADO EN UNA ISLA", 1505, GOLD, ramp(lt, 0.2, 0.5), 44)
    else:
        label(cr, "FUSIL · PÓLVORA · AGUA", 1505, GOLD, 1)
        label(cr, "«PARA SUBSISTIR O MORIR DE HAMBRE»", 1600, RED, ramp(lt, c1 + 2.4, c1 + 2.8), 38)
    return fin(s_, 0.25)

def gallows(cr, x, y, a=1.0):
    cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(14)
    cr.move_to(x, y); cr.line_to(x, y - 320); cr.line_to(x + 200, y - 320)
    cr.move_to(x, y - 250); cr.line_to(x + 70, y - 320); cr.stroke()
    cr.set_line_width(4); cr.move_to(x + 170, y - 320); cr.line_to(x + 170, y - 220); cr.stroke()
    cr.arc(x + 170, y - 205, 16, 0, 6.283); cr.stroke()

def sc_horca(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1]
    if lt < c1:  # persecución de la Marina
        dib.fill_bg(cr, (170, 160, 140), (210, 190, 150))
        cr.save(); cam(cr, 1.0, 540, 1000, dx=math.sin(t * 40) * 5 * ramp(lt, 2.0, 2.3))
        waves(cr, 1060, t, n=2, amp=12)
        ship(cr, lerp(300, 420, ramp(lt, 0, 5)), 1040, 0.5, t)
        ship(cr, lerp(-200, 140, ramp(lt, 0, 5)), 1080, 0.65, t + 1, flag=False)
        # pabellón rojo de la Marina en el perseguidor
        fx = lerp(-200, 140, ramp(lt, 0, 5)) + 0.65 * 90; fy = 1080 - 0.65 * 470
        cr.rectangle(fx, fy, 60, 36); cr.set_source_rgb(*rgb(RED)); cr.fill()
        for i in range(3):  # fogonazos
            ph = (lt * 0.7 + i * 0.33) % 1
            if ph < 0.25:
                glow_dot(cr, lerp(-200, 140, ramp(lt, 0, 5)) + 120 + i * 50, 1080, 70, (255, 200, 120), 1 - ph * 4)
        waves(cr, 1140, t + 1, n=2, amp=16)
        cr.restore(); frame_border(cr)
        label(cr, "LA MARINA TE CAZA", 1505, GOLD, ramp(lt, 0.2, 0.5))
        yrs = 1 + ramp(lt, 2.4, 3.2)
        clock(cr, "CARRERA MEDIA: 1–2 AÑOS", 1600, RED, ramp(lt, 2.4, 2.8))
        return fin(s_, 0.2)
    bg(cr, 0.55, 0.25)
    k = ramp(lt, c1, c1 + 3.4)
    cr.save(); cam(cr, lerp(1.0, 1.12, k), 540, 1050)
    waves(cr, 1150, t, n=2, amp=6)
    cr.rectangle(0, 1130, W, 40); cr.set_source_rgb(*rgb(WOOD1)); cr.fill()
    for i in range(3):
        gallows(cr, 140 + i * 300, 1130, ramp(lt, c1 + i * 0.4, c1 + 0.4 + i * 0.4))
    for i in range(14):  # multitud
        figure(cr, 60 + i * 72, 1240, 0.7, mix(INK, (90, 70, 50), (i % 3) / 3))
    cr.restore(); frame_border(cr)
    n = int(lerp(0, 400, k))
    label(cr, "AHORCADOS EN EL PUERTO", 1505, GOLD, 1, 44)
    label(cr, "CIENTOS", 1600, RED, ramp(lt, c1 + 0.8, c1 + 1.2), 56)
    return fin(s_, 0.2)

def sc_final(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1]
    if lt < c1:  # de noche, el barco sigue navegando
        dib.fill_bg(cr, (40, 40, 46), (70, 64, 60))
        circle(cr, 260, 600, 46, (236, 226, 196)); glow_dot(cr, 260, 600, 140, (236, 226, 196), 0.4)
        cr.save(); cam(cr, 1.0 + 0.03 * lt, 540, 1000)
        waves(cr, 1040, t, n=2, amp=10, night=0.7)
        ship(cr, lerp(500, 600, ramp(lt, 0, c1)), 1060, 0.8, t, night=0.6)
        waves(cr, 1150, t + 1, n=2, amp=14, night=0.7)
        cr.restore(); frame_border(cr)
        label(cr, "NADIE SE BAJA", 1505, GOLD, ramp(lt, 2.4, 2.8))
        clock(cr, "DÍA 7…", 1600, RED, ramp(lt, 0.2, 0.6))
        return fin(s_, 0.25)
    # vuelve al atardecer del principio
    kk = ramp(lt, c1, c1 + 1.5)
    dib.fill_bg(cr, mix((40, 40, 46), (210, 120, 80), kk), mix((70, 64, 60), (236, 200, 150), kk))
    glow_dot(cr, 760, 900, 300, (255, 220, 150), 0.6 * kk); circle(cr, 760, 930, 90, (250, 210, 140), kk)
    cr.save(); cam(cr, 1.0 + 0.06 * kk, 540, 1000)
    waves(cr, 1010, t, n=2, amp=10, night=0.7 * (1 - kk))
    ship(cr, 520, 1040, 1.05, t, night=0.6 * (1 - kk))
    waves(cr, 1120, t + 1, n=3, amp=16, night=0.7 * (1 - kk))
    cr.restore(); frame_border(cr)
    clock(cr, "¿SUBES A BORDO?", 1600, RED, 1)
    return fin(s_, 0.35)
