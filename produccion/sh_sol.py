"""Escenas del Short Y4: ¿y si el Sol se apagara?"""
import os, math, numpy as np, cv2
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, label_box, rgb

NAME = "Y4_sol_apagado"
VOZ = os.path.dirname(os.path.abspath(__file__))+"/Y4_sol_apagado_voz.json"
HOOK = "¿Y SI EL SOL SE APAGARA AHORA MISMO?"
ACCENT = ("SOL", "APAGARA", "OSCURIDAD", "ISLANDIA", "HIDROTERMALES", "NUNCA")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 44.0
SFX = {"apagon": "boom", "frio": "hit", "orbita": "whoosh"}

def town(cr, t, dark=0.0, snow=0.0):
    sky0 = tuple(int(lerp(a, b, dark)) for a, b in zip((80, 150, 230), (2, 3, 8)))
    sky1 = tuple(int(lerp(a, b, dark)) for a, b in zip((190, 220, 250), (6, 8, 16)))
    dib.fill_bg(cr, sky0, sky1)
    if dark > 0.5: dib.stars(cr, t, alpha=(dark - 0.5) * 2)
    g0 = tuple(int(lerp(lerp(a, b, dark), 235, snow)) for a, b in zip((90, 150, 80), (10, 14, 12)))
    cr.move_to(0, 1380)
    for x in range(0, W + 60, 60): cr.line_to(x, 1380 - 40 * math.sin(x / 260))
    cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgb(*rgb(g0)); cr.fill()
    rng = np.random.default_rng(4)
    for i in range(9):  # casas
        x = 40 + i * 120; h = 120 + rng.random() * 160; y = 1400 - h
        wall = tuple(int(lerp(lerp(a, b, dark), 225, snow * 0.3)) for a, b in zip((220, 190, 160), (20, 20, 26)))
        cr.rectangle(x, y, 100, h + 40); cr.set_source_rgb(*rgb(wall)); cr.fill()
        cr.move_to(x - 10, y); cr.line_to(x + 50, y - 50); cr.line_to(x + 110, y); cr.close_path()
        roof = tuple(int(lerp(lerp(a, b, dark), 245, snow)) for a, b in zip((170, 70, 50), (16, 12, 12)))
        cr.set_source_rgb(*rgb(roof)); cr.fill()
        for k in range(2):
            win = (255, 210, 120) if dark > 0.4 else (120, 170, 220)
            cr.rectangle(x + 18 + k * 40, y + 30, 24, 30); cr.set_source_rgba(*rgb(win), 0.9 if dark > 0.4 else 0.7); cr.fill()

def sun(cr, x, y, r, a=1.0):
    glow_dot(cr, x, y, r * 4, (255, 220, 140), 0.6 * a)
    cr.arc(x, y, r, 0, 6.283); cr.set_source(dib.radial(cr, x, y, r, [(0, (255, 255, 230), a), (1, (255, 200, 60), a)])); cr.fill()

def sc_dia(t, lt, s):
    s_, cr = surf(); town(cr, t); sun(cr, 760, 980, 90)
    return glow(to_bgr(s_), 0.5)

def sc_luz(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (3, 4, 10), (8, 10, 24)); dib.stars(cr, t)
    sun(cr, 170, 880, 110)
    dib.earth(cr, 940, 880, 40, t)
    # pulso de luz viajando
    p = (lt / 3.0) % 1
    x = lerp(290, 890, p)
    for k in range(10): glow_dot(cr, x - k * 18, 880, 26 - k * 2, (255, 240, 180), 0.8 - k * 0.07)
    cr.move_to(290, 880); cr.line_to(890, 880); cr.set_source_rgba(1, 0.9, 0.6, 0.25); cr.set_line_width(3); cr.set_dash([10, 14]); cr.stroke(); cr.set_dash([])
    v = min(500, lt * 70)
    label_box(cr, f"{int(v // 60)} MIN {int(v % 60):02d} S", 540, 1540, 58, (255, 176, 32))
    return glow(to_bgr(s_), 0.6)

def sc_apagon(t, lt, s):
    s_, cr = surf(); d = ramp(lt, 0.2, 0.5)
    town(cr, t, dark=d); sun(cr, 760, 980, 90, 1 - d)
    c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    if lt > c1:
        m = 1 - ramp(lt, c1 + 0.8, c1 + 2.2)
        circle(cr, 300, 700, 50, (235, 235, 225), m); glow_dot(cr, 300, 700, 140, (200, 210, 255), 0.4 * m)
    return glow(to_bgr(s_), 0.5)

def sc_orbita(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (6, 8, 18)); dib.stars(cr, t, alpha=0.7)
    cx, cy, R = 540, 950, 380
    cr.arc(cx, cy, R, 0, 6.283); cr.set_source_rgba(0.4, 0.6, 1, 0.3); cr.set_line_width(3); cr.set_dash([12, 12]); cr.stroke(); cr.set_dash([])
    circle(cr, cx, cy, 30, (40, 40, 48))
    a0 = -2.2; v = 0.6
    ex, ey = cx + math.cos(a0) * R, cy + math.sin(a0) * R
    tx, ty = -math.sin(a0), math.cos(a0)
    d = lt * 160
    x, y = ex + tx * d, ey + ty * d
    cr.move_to(ex, ey); cr.line_to(x, y); cr.set_source_rgba(0.5, 0.8, 1, 0.6); cr.set_line_width(5); cr.stroke()
    dib.earth(cr, x, y, 46, t)
    return glow(to_bgr(s_), 0.4)

def thermo(cr, val, vmin=-80, vmax=20):
    x, y0, y1 = 880, 620, 1400
    rrect(cr, x - 28, y0, 56, y1 - y0, 28); cr.set_source_rgba(1, 1, 1, 0.15); cr.fill()
    f = (val - vmin) / (vmax - vmin); yy = lerp(y1, y0, f)
    rrect(cr, x - 16, yy, 32, y1 - yy, 16); cr.set_source_rgb(*rgb((80, 170, 255))); cr.fill()
    circle(cr, x, y1 + 20, 46, (80, 170, 255))

def sc_frio(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    snow = ramp(lt, 0.3, c1 + 1.5)
    town(cr, t, dark=1.0, snow=snow)
    rng = np.random.default_rng(3)
    for i in range(160):
        x = (rng.random() * W + lt * 30) % W; y = (rng.random() * H + lt * (60 + rng.random() * 80)) % H
        circle(cr, x, y, 2 + rng.random() * 3, (240, 245, 255), 0.7)
    val = lerp(15, -18, ramp(lt, 0.2, c1)) if lt < c1 else lerp(-18, -73, ramp(lt, c1, c1 + 2))
    thermo(cr, val)
    label_box(cr, f"{int(round(val))} °C", 540, 1540, 66, (63, 211, 230))
    label_box(cr, "1 SEMANA" if lt < c1 else "1 AÑO", 540, 1640, 40, (255, 176, 32))
    return glow(to_bgr(s_), 0.4)

def sc_oceano(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (6, 8, 18)); dib.stars(cr, t, alpha=0.6)
    top = 820
    cr.rectangle(0, top, W, H - top); cr.set_source(dib.vgrad(cr, top, H, (10, 40, 80), (2, 8, 20))); cr.fill()
    ice = 60 * ramp(lt, 0.2, 2.5)
    cr.rectangle(0, top - 10, W, ice + 10); cr.set_source(dib.vgrad(cr, top, top + ice + 10, (235, 245, 255), (160, 200, 230))); cr.fill()
    rng = np.random.default_rng(5); cr.set_line_width(3)
    for i in range(12):
        x = rng.random() * W; cr.move_to(x, top); cr.line_to(x + 30, top + ice); cr.set_source_rgba(0.6, 0.75, 0.9, 0.7); cr.stroke()
    label_box(cr, "HIELO", 540, top + ice / 2 + 5, 36, (63, 211, 230), ramp(lt, 1.0, 1.4))
    label_box(cr, "AGUA LÍQUIDA", 540, 1540, 46, (80, 170, 255), ramp(lt, 1.6, 2.0))
    for i in range(30):
        x = (rng.random() * W); y = 1100 + ((rng.random() * 500 - lt * 40) % 500)
        circle(cr, x, y, 3 + rng.random() * 4, (150, 200, 255), 0.35)
    return glow(to_bgr(s_), 0.4)

def sc_islandia(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (8, 10, 22)); dib.stars(cr, t)
    cr.move_to(0, 1000)
    for x in range(0, W + 40, 40): cr.line_to(x, 1000 - 120 * math.exp(-((x - 540) / 260) ** 2) - 20 * math.sin(x / 70))
    cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgb(*rgb((30, 34, 40))); cr.fill()
    cr.rectangle(0, 1080, W, H); cr.set_source_rgb(*rgb((235, 240, 248))); cr.fill()
    # cúpula iluminada y vapor geotérmico
    cr.save(); cr.translate(540, 1090); cr.scale(1, 0.55); cr.arc(0, 0, 230, math.pi, 0); cr.restore()
    cr.set_source_rgba(1, 0.8, 0.45, 0.85); cr.fill()
    glow_dot(cr, 540, 1030, 360, (255, 190, 110), 0.5)
    rng = np.random.default_rng(9)
    for i in range(50):
        ph = (i / 50 + lt * 0.2) % 1
        x = 300 + rng.random() * 120 + math.sin(ph * 6 + i) * 30; y = 1000 - ph * 600
        circle(cr, x, y, 20 + ph * 50, (220, 225, 235), 0.18 * (1 - ph))
    label_box(cr, "ISLANDIA · CALOR GEOTÉRMICO", 540, 1560, 40, (255, 176, 32), ramp(lt, 0.5, 0.9))
    return glow(to_bgr(s_), 0.5)

def sc_fuente(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 10, 22), (0, 2, 6))
    cr.move_to(0, 1150)
    for x in range(0, W + 40, 40): cr.line_to(x, 1150 - 30 * math.sin(x / 120))
    cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgb(*rgb((24, 20, 22))); cr.fill()
    for bx, h in ((380, 380), (700, 300)):
        cr.move_to(bx - 70, 1150); cr.line_to(bx - 25, 1150 - h); cr.line_to(bx + 25, 1150 - h); cr.line_to(bx + 70, 1150); cr.close_path()
        cr.set_source_rgb(*rgb((45, 38, 36))); cr.fill()
        rng = np.random.default_rng(bx)
        for i in range(40):
            ph = (i / 40 + lt * 0.4) % 1
            circle(cr, bx + (rng.random() - .5) * 60 * (1 + ph * 3), 1150 - h - ph * 500, 14 + ph * 40, (40, 36, 40), 0.5 * (1 - ph))
        glow_dot(cr, bx, 1150 - h, 70, (255, 120, 40), 0.6)
    rng = np.random.default_rng(2)
    for i in range(26):  # gusanos tubícolas
        x = 260 + rng.random() * 560; hh = 60 + rng.random() * 70
        cr.move_to(x, 1150); cr.line_to(x + math.sin(lt * 2 + i) * 8, 1150 - hh); cr.set_source_rgb(*rgb((235, 235, 230))); cr.set_line_width(9); cr.stroke()
        circle(cr, x + math.sin(lt * 2 + i) * 8, 1150 - hh, 11, (220, 40, 40))
    return glow(to_bgr(s_), 0.5)

def sc_final(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (6, 8, 18)); dib.stars(cr, t)
    dib.earth(cr, 540, 920, 300, t, tint=((230, 240, 255), 0.55))
    return glow(to_bgr(s_), 0.4)
