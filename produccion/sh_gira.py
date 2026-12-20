"""Escenas del Short Y5: ¿y si la Tierra dejara de girar de golpe?"""
import os, math, numpy as np, cv2
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, label_box, rgb

NAME = "Y5_tierra_frena"
VOZ = os.path.dirname(os.path.abspath(__file__))+"/Y5_tierra_frena_voz.json"
HOOK = "¿Y SI LA TIERRA DEJARA DE GIRAR DE GOLPE?"
ACCENT = ("GIRAR", "GOLPE", "GOLPE?", "HURACÁN", "POLOS", "AÑO", "ESTE")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 50.0
SFX = {"frenazo": "boom", "bulto": "hit", "mapa": "whoosh"}

def spin_earth(cr, x, y, r, t, rot=0.0):
    cr.save(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    cr.arc(x, y, r, 0, 6.283); cr.set_source(dib.radial(cr, x - r * .3, y - r * .3, r * 1.5, [(0, (70, 140, 230), 1), (1, (12, 40, 110), 1)])); cr.fill()
    rng = np.random.default_rng(9)
    for i in range(14):
        lon = rng.random() * 6.283 + rot; lat = (rng.random() - 0.5) * 2.4
        cx = x + math.sin(lon) * math.cos(lat) * r; cy = y - math.sin(lat) * r * 0.95
        if math.cos(lon) < 0: continue
        cr.save(); cr.translate(cx, cy); cr.scale(max(0.15, math.cos(lon)), 0.7); cr.arc(0, 0, r * (0.12 + rng.random() * 0.18), 0, 6.283); cr.restore()
        cr.set_source_rgb(*rgb((70, 150, 80))); cr.fill()
    cr.restore()
    cr.arc(x, y, r, 0, 6.283); cr.set_source(dib.radial(cr, x - r * 0.5, y - r * 0.5, r * 2.2, [(0.5, (0, 0, 0), 0), (1, (0, 0, 0), 0.7)])); cr.fill()

def space(cr, t):
    dib.fill_bg(cr, (3, 4, 12), (8, 10, 26)); dib.stars(cr, t)

def sc_tierra(t, lt, s):
    s_, cr = surf(); space(cr, t)
    spin_earth(cr, 540, 920, 360, t, t * 0.8)
    cr.save(); cr.translate(540, 920); cr.scale(1, 0.22); cr.arc(0, 0, 470, 0.3, 2.8); cr.restore()
    cr.set_source_rgba(1, 0.69, 0.13, 0.8); cr.set_line_width(8); cr.stroke()
    return glow(to_bgr(s_), 0.4)

def sc_velocidad(t, lt, s):
    s_, cr = surf(); space(cr, t)
    spin_earth(cr, 540, 920, 360, t, t * 0.8)
    c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    cr.move_to(180, 920); cr.line_to(900, 920); cr.set_source_rgba(1, 0.69, 0.13, 0.9); cr.set_line_width(4); cr.stroke()
    label_box(cr, "ECUADOR · 1.670 KM/H", 540, 1520, 46, (255, 176, 32), ramp(lt, 0.3, 0.7))
    if lt > c1:
        circle(cr, 520, 700, 14, (255, 80, 60)); label_box(cr, "ESPAÑA · ~1.280 KM/H", 540, 1610, 40, (63, 211, 230), ramp(lt, c1, c1 + 0.4))
    return glow(to_bgr(s_), 0.4)

def street(cr, t, lt, sx=0.0, wind=0.0, flood=0.0):
    dib.fill_bg(cr, (120, 170, 230), (200, 225, 250))
    rng = np.random.default_rng(6)
    for i in range(7):
        x = (i * 170 + sx * (1 + i * 0.1)) % (W + 300) - 150; h = 260 + rng.random() * 300
        cr.rectangle(x, 1300 - h, 150, h); cr.set_source_rgb(*rgb((150 + i * 8, 140 + i * 5, 130))); cr.fill()
        for k in range(int(h // 70)): cr.rectangle(x + 20, 1300 - h + 20 + k * 70, 110, 34); cr.set_source_rgba(0.5, 0.7, 0.9, 0.7); cr.fill()
    cr.rectangle(0, 1300, W, H); cr.set_source_rgb(*rgb((60, 60, 66))); cr.fill()
    for i in range(6): cr.rectangle(i * 200 + (sx * 2) % 200, 1420, 100, 12); cr.set_source_rgb(0.9, 0.9, 0.85); cr.fill()
    if wind > 0:
        for i in range(70):
            y = rng.random() * 1300; x = (rng.random() * W + lt * 2400 * wind) % (W + 400) - 200
            cr.move_to(x, y); cr.line_to(x + 160 * wind, y); cr.set_source_rgba(1, 1, 1, 0.35 * wind); cr.set_line_width(3); cr.stroke()
    if flood > 0:
        yy = lerp(H + 50, 1000, flood)
        cr.move_to(0, yy)
        for x in range(0, W + 40, 40): cr.line_to(x, yy - 40 * math.sin(x / 90 + lt * 4))
        cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.set_source(dib.vgrad(cr, yy - 40, H, (60, 120, 200), (10, 40, 90))); cr.fill()

def sc_frenazo(t, lt, s):
    s_, cr = surf()
    hit = 0.8
    street(cr, t, lt)
    # coche y persona saliendo disparados hacia el este (derecha)
    v = 0 if lt < hit else (lt - hit) ** 1.6 * 2200
    x = 300 + v; y = 1350 - (0 if lt < hit else min(400, (lt - hit) * 260))
    rrect(cr, x - 110, y - 70, 220, 70, 20); cr.set_source_rgb(*rgb((220, 60, 50))); cr.fill()
    circle(cr, x - 60, y, 26, (20, 20, 20)); circle(cr, x + 60, y, 26, (20, 20, 20))
    dib.person(cr, x - 260 + v * 0.8, y - 10 - v * 0.15, 1.4, (30, 40, 70))
    fr = to_bgr(s_)
    if lt > hit:
        k = 1 - ramp(lt, hit, hit + 0.4)
        fr = cv2.addWeighted(fr, 1, np.full_like(fr, 255), 0.6 * k, 0)
        fr = cv2.blur(fr, (int(1 + 30 * ramp(lt, hit, hit + 1.5)), 1))
    return glow(fr, 0.3)

def sc_viento(t, lt, s):
    s_, cr = surf(); c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    street(cr, t, lt, sx=-lt * 600, wind=1.0, flood=ramp(lt, c1, c1 + 2.0))
    return glow(to_bgr(s_), 0.3)

def sc_bulto(t, lt, s):
    s_, cr = surf(); space(cr, t)
    c2 = s["cues"][2] if len(s["cues"]) > 2 else 99
    k = ramp(lt, 0.3, 2.5)
    cr.save(); cr.translate(540, 920); cr.scale(1 + 0.12 * (1 - k), 1 - 0.0 * k); cr.arc(0, 0, 360, 0, 6.283); cr.restore()
    cr.set_source(dib.radial(cr, 440, 820, 540, [(0, (70, 140, 230), 1), (1, (12, 40, 110), 1)])); cr.fill()
    cr.save(); cr.translate(540, 920); cr.scale(1 + 0.12 * (1 - k), 1); cr.arc(0, 0, 360, 0, 6.283); cr.restore()
    cr.set_source_rgba(1, 0.69, 0.13, 0.8); cr.set_line_width(5); cr.set_dash([16, 12]); cr.stroke(); cr.set_dash([])
    if lt > c2:  # agua hacia los polos
        u = ramp(lt, c2, c2 + 1.6)
        for sgn in (-1, 1):
            for j in range(6):
                y0 = 920 + sgn * 60; y1 = 920 + sgn * (120 + 200 * u)
                x = 400 + j * 56
                cr.move_to(x, y0); cr.line_to(x, y1); cr.set_source_rgba(0.5, 0.8, 1, 0.8); cr.set_line_width(6); cr.stroke()
                cr.move_to(x - 14, y1 - sgn * 18); cr.line_to(x, y1); cr.line_to(x + 14, y1 - sgn * 18); cr.stroke()
    label_box(cr, "ABULTADA EN EL ECUADOR", 540, 1520, 42, (255, 176, 32), ramp(lt, 0.5, 0.9))
    return glow(to_bgr(s_), 0.4)

def sc_mapa(t, lt, s):
    s_, cr = surf(); space(cr, t)
    x, y, r = 540, 860, 320; k = ramp(lt, 0.2, 2.2)
    cr.save(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    cr.rectangle(0, 0, W, H); cr.set_source_rgb(*rgb((20, 70, 150))); cr.fill()
    band = lerp(60, 300, k)
    cr.move_to(x - r, y - band)
    for i in range(0, 2 * r + 20, 20): cr.line_to(x - r + i, y - band - 25 * math.sin(i / 50))
    for i in range(2 * r, -20, -20): cr.line_to(x - r + i, y + band + 25 * math.sin(i / 45))
    cr.close_path(); cr.set_source_rgb(*rgb((120, 140, 80))); cr.fill()
    cr.restore()
    cr.arc(x, y, r, 0, 6.283); cr.set_source(dib.radial(cr, x - r * 0.5, y - r * 0.5, r * 2.2, [(0.5, (0, 0, 0), 0), (1, (0, 0, 0), 0.7)])); cr.fill()
    label_box(cr, "OCÉANO NORTE", 540, 600, 36, (63, 211, 230), k)
    label_box(cr, "MEGACONTINENTE", 540, 860, 40, (255, 176, 32), k)
    label_box(cr, "OCÉANO SUR", 540, 1110, 36, (63, 211, 230), k)
    return glow(to_bgr(s_), 0.4)

def sc_dia(t, lt, s):
    s_, cr = surf(); space(cr, t)
    glow_dot(cr, 120, 920, 260, (255, 220, 140), 0.8); circle(cr, 120, 920, 70, (255, 240, 200))
    x, y, r = 640, 920, 300
    cr.arc(x, y, r, 0, 6.283); cr.set_source(dib.radial(cr, x - r * .3, y, r * 1.5, [(0, (90, 160, 240), 1), (1, (20, 60, 130), 1)])); cr.fill()
    cr.save(); cr.arc(x, y, r, 0, 6.283); cr.clip(); cr.rectangle(x, y - r, r, 2 * r); cr.set_source_rgba(0, 0, 0, 0.8); cr.fill(); cr.restore()
    label_box(cr, "6 MESES DE DÍA", 540, 1500, 36, (255, 176, 32), ramp(lt, 0.4, 0.8))
    label_box(cr, "6 MESES DE NOCHE", 540, 1590, 36, (63, 211, 230), ramp(lt, 1.0, 1.4))
    return glow(to_bgr(s_), 0.5)

def sc_final(t, lt, s):
    s_, cr = surf(); space(cr, t)
    spin_earth(cr, 540, 920, 340, t, t * 0.4)
    c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    if lt > c1: label_box(cr, "+2 MILÉSIMAS / SIGLO", 540, 1530, 44, (255, 176, 32), ramp(lt, c1, c1 + 0.4))
    return glow(to_bgr(s_), 0.4)
