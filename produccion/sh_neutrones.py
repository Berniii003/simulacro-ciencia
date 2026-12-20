"""Escenas del Short Y1: cucharada de estrella de neutrones en tu cocina."""
import os, math, numpy as np, cv2
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, label_box, rgb

NAME = "Y1_neutrones"
VOZ = os.path.dirname(os.path.abspath(__file__))+"/Y1_neutrones_voz.json"
HOOK = "¿Y SI UNA CUCHARADA DE ESTRELLA DE NEUTRONES CAYERA EN TU COCINA?"
ACCENT = ("NEUTRONES", "COCINA", "TONELADAS", "VAPORIZADOS", "EXPLOSIÓN", "DINOSAURIOS", "TIEMPO", "TODOS")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 49.0
SFX = {"peso": "hit", "freeze": "hit", "boom": "boom", "freeze2": "hit", "caida": "whoosh"}

def shake(lt, amp, f=31):
    return (math.sin(lt * f) * amp, math.cos(lt * f * 1.3) * amp)

def space(cr, t, c0=(4, 6, 16), c1=(10, 14, 34)):
    dib.fill_bg(cr, c0, c1); dib.stars(cr, t)

def sc_cocina(t, lt, s):
    s_, cr = surf()
    land = 1.6
    sh = shake(lt - land, 14 * max(0, 1 - (lt - land) * 2)) if lt > land else (0, 0)
    dib.kitchen(cr, sh, crack=ramp(lt, land, land + 0.4))
    y = lerp(-300, 1110, ease(min(lt / land, 1)) ** 1.6) if lt < land else 1110
    dib.spoon(cr, 470 + sh[0], y + sh[1], 1.15, -0.25 + 0.2 * min(lt / land, 1), 1.0, t)
    return glow(to_bgr(s_), 0.5)

def sc_estrella(t, lt, s):
    s_, cr = surf(); space(cr, t)
    c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    if lt < c1:  # supernova -> estrella
        k = ramp(lt, 0, 1.4)
        for i in range(4):
            r = 80 + (lt * 520 + i * 120) % 900
            cr.arc(540, 900, r, 0, 6.283); cr.set_source_rgba(1, 0.75, 0.4, max(0, 0.5 - r / 1800)); cr.set_line_width(18); cr.stroke()
        dib.glow_dot(cr, 540, 900, 600 * (1 - k) + 60, (255, 200, 120), 1 - k * 0.7)
        dib.neutron_star(cr, 540, 900, 70 * k + 1, t, beams=k > 0.6, field=k > 0.8, a=k)
    else:
        u = lt - c1; k = ramp(u, 0.2, 2.4)
        R = lerp(520, 40, k)
        cr.arc(540, 900, R, 0, 6.283); cr.set_source(dib.radial(cr, 540, 900, R, [(0, (255, 240, 170), 1), (1, (255, 150, 30), 1)])); cr.fill()
        if k > 0.98: dib.neutron_star(cr, 540, 900, 40, t, True, True, ramp(u, 2.4, 2.8))
        label_box(cr, "MÁS MASA QUE EL SOL", 540, 1500, 46, (255, 176, 32), ramp(u, 0.1, 0.4))
        label_box(cr, "20 KM DE ANCHO", 540, 1590, 46, (63, 211, 230), ramp(u, 2.2, 2.5))
    return glow(to_bgr(s_), 0.7)

def sc_estrella2(t, lt, s):
    s_, cr = surf(); space(cr, t)
    dib.neutron_star(cr, 540, 900, 120, t, False, True)
    n = 12; pulse = (lt * 1.4) % 1
    for i in range(n):
        a = i / n * 6.283; r0 = 420 - pulse * 180; r1 = r0 - 110
        x0, y0 = 540 + math.cos(a) * r0, 900 + math.sin(a) * r0; x1, y1 = 540 + math.cos(a) * r1, 900 + math.sin(a) * r1
        cr.move_to(x0, y0); cr.line_to(x1, y1); cr.set_source_rgba(1, 0.69, 0.13, 0.9); cr.set_line_width(12); cr.stroke()
        cr.save(); cr.translate(x1, y1); cr.rotate(a + math.pi)
        cr.move_to(0, 0); cr.line_to(-34, -22); cr.line_to(-34, 22); cr.close_path(); cr.fill(); cr.restore()
    label_box(cr, "GRAVEDAD", 540, 1520, 52, (255, 176, 32))
    return glow(to_bgr(s_), 0.6)

def sc_peso(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (14, 16, 26), (30, 32, 44))
    # báscula
    rrect(cr, 190, 1040, 700, 150, 28); cr.set_source_rgb(*rgb((60, 64, 76))); cr.fill()
    rrect(cr, 150, 990, 780, 60, 20); cr.set_source_rgb(*rgb((150, 155, 165))); cr.fill()
    rrect(cr, 300, 1070, 480, 92, 14); cr.set_source_rgb(*rgb((10, 30, 20))); cr.fill()
    v = 2_000_000_000 * ease(min(lt / 2.6, 1)) ** 2
    txt = f"{int(v):,}".replace(",", ".") + " t"
    cr.select_font_face("JetBrains Mono", 0, 1); cr.set_font_size(54); e = cr.text_extents(txt)
    cr.move_to(540 - e[2] / 2 - e[0], 1135); cr.set_source_rgb(*rgb((90, 255, 140))); cr.show_text(txt)
    bend = 30 * ramp(lt, 0, 1.0)
    dib.spoon(cr, 520, 930 + bend, 1.0, -0.15, 1.0, t)
    return glow(to_bgr(s_), 0.5)

def sc_humanos(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (14, 16, 26), (30, 32, 44))
    c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    tilt = 0.32 * ramp(lt, 0.3, 1.5)
    drop = ramp(lt, c1 + 0.6, c1 + 1.6) * 900
    cx, cy = 540, 760
    cr.move_to(cx, cy); cr.line_to(cx, 1400); cr.set_source_rgb(*rgb((120, 125, 140))); cr.set_line_width(16); cr.stroke()
    cr.rectangle(-40, 1400, W + 80, H); cr.set_source_rgb(*rgb((50, 40, 34))); cr.fill()
    if drop > 0:  # agujero en el suelo
        cr.save(); cr.scale(1, 0.25); cr.arc(170, 1400 / 0.25, 150 * min(1, drop / 200), 0, 6.283); cr.restore(); cr.set_source_rgb(0, 0, 0); cr.fill()
    L = 380; ax, ay = cx - math.cos(tilt) * L, cy + math.sin(tilt) * L; bx, by = cx + math.cos(tilt) * L, cy - math.sin(tilt) * L
    cr.move_to(ax, ay); cr.line_to(bx, by); cr.set_line_width(14); cr.stroke()
    # platillo izquierdo: cuchara
    py = ay + 200 + drop
    cr.move_to(ax, ay); cr.line_to(ax - 110, py); cr.move_to(ax, ay); cr.line_to(ax + 110, py); cr.set_line_width(4); cr.stroke()
    cr.save(); cr.scale(1, 0.3); cr.arc(ax, py / 0.3, 130, 0, 3.1416); cr.restore(); cr.set_source_rgb(*rgb((170, 175, 190))); cr.fill()
    dib.spoon(cr, ax - 20, py - 40, 0.7, -0.1, 1.0, t)
    # platillo derecho: humanidad
    qy = by + 200
    cr.move_to(bx, by); cr.line_to(bx - 110, qy); cr.move_to(bx, by); cr.line_to(bx + 110, qy); cr.set_source_rgb(*rgb((120, 125, 140))); cr.set_line_width(4); cr.stroke()
    cr.save(); cr.scale(1, 0.3); cr.arc(bx, qy / 0.3, 130, 0, 3.1416); cr.restore(); cr.set_source_rgb(*rgb((170, 175, 190))); cr.fill()
    rng = np.random.default_rng(1)
    for i in range(46):
        px = bx + (rng.random() - .5) * 220; pyy = qy - 10 - rng.random() * 70 - (i // 12) * 22
        dib.person(cr, px, pyy, 0.55, tuple(int(x) for x in rng.integers(40, 200, 3)))
    label_box(cr, "8.000 MILLONES DE PERSONAS", min(bx - 60, 760), qy + 120, 34, (63, 211, 230), ramp(lt, 0.4, 0.8))
    return glow(to_bgr(s_), 0.45)

def sc_caida(t, lt, s):
    s_, cr = surf()
    depth = lt * 900 * (1 + lt * 0.6)
    layers = [(0, (235, 228, 214)), (60, (60, 80, 92)), (500, (110, 80, 55)), (1500, (90, 70, 60)), (3500, (150, 70, 40)), (7000, (230, 120, 40)), (12000, (255, 210, 90))]
    for i, (d0, c) in enumerate(layers):
        d1 = layers[i + 1][0] if i + 1 < len(layers) else 1e9
        y0 = 1000 + d0 - depth; y1 = 1000 + d1 - depth
        if y1 < 0 or y0 > H: continue
        cr.rectangle(0, max(0, y0), W, min(H, y1) - max(0, y0)); cr.set_source_rgb(*rgb(c)); cr.fill()
    if depth < 1000:  # cocina arriba alejándose
        cr.rectangle(0, 0, W, max(0, 1000 - depth)); cr.set_source(dib.vgrad(cr, 0, 1000, (58, 66, 84), (92, 96, 110))); cr.fill()
    cr.rectangle(500, 0, 80, 1000); cr.set_source(dib.vgrad(cr, 0, 1000, (180, 220, 255), (255, 255, 255))); cr.paint_with_alpha(0)
    cr.rectangle(522, 0, 36, 1000); cr.set_source_rgba(0.75, 0.88, 1, 0.55); cr.fill()
    dib.spoon(cr, 540, 1000, 0.9, 1.4, 1.0, t)
    for i, (d0, name) in enumerate([(60, "SUELO"), (1500, "CORTEZA"), (3500, "MANTO"), (12000, "NÚCLEO")]):
        y = 1000 + d0 - depth + 120
        if 300 < y < 1700: label_box(cr, name, 830, y, 34, (255, 176, 32))
    return glow(to_bgr(s_), 0.5)

_FZ = {}
def _frozen(key, fn, t0):
    if key not in _FZ: _FZ[key] = fn(t0)
    return _FZ[key].copy()

def sc_freeze(t, lt, s):
    fr = _frozen("caida", lambda x: sc_caida(x, 1.25, s), 0)
    g = cv2.cvtColor(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    fr = cv2.addWeighted(fr, 0.25, g, 0.75, 0)
    fr[::6] = (fr[::6] * 0.6).astype(np.uint8)
    cv2.rectangle(fr, (440, 820), (500, 980), (230, 211, 63), -1); cv2.rectangle(fr, (580, 820), (640, 980), (230, 211, 63), -1)
    return fr

def sc_freeze2(t, lt, s):
    s_, cr = surf(); sh = shake(lt, 6)
    dib.kitchen(cr, sh, crack=1.0)
    dib.spoon(cr, 470 + sh[0], 1110 + sh[1], 1.15, -0.05, 1.0 + lt, t * 3)
    glow_dot(cr, 470, 1100, 200 + lt * 160, (190, 230, 255), 0.4 + lt * 0.3)
    return glow(to_bgr(s_), 0.8)

def sc_boom(t, lt, s):
    s_, cr = surf(); k = ramp(lt, 0, 0.5)
    sh = shake(lt, 26 * (1 - ramp(lt, 0.4, 3)))
    dib.kitchen(cr, sh, crack=1.0, light=0)
    R = 60 + 2400 * ease(min(lt / 1.4, 1))
    glow_dot(cr, 470, 1100, R * 1.3, (255, 255, 255), 1.0)
    for i in range(3):
        rr = R * (0.7 + i * 0.2); cr.arc(470, 1100, rr, 0, 6.283); cr.set_source_rgba(0.8, 0.9, 1, 0.5 - i * 0.12); cr.set_line_width(40); cr.stroke()
    fr = to_bgr(s_)
    fr = cv2.addWeighted(fr, 1.0, np.full_like(fr, 255), 0.9 * (1 - ramp(lt, 0.0, 2.2)) * k, 0)
    return glow(fr, 0.9)

def sc_tierra(t, lt, s):
    s_, cr = surf(); space(cr, t)
    c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    if lt < c1:
        # comparación de energía
        dib.asteroid(cr, 300, 820, 90, t); dib.spoon(cr, 760, 820, 0.85, -0.2, 1.0, t)
        label_box(cr, "ASTEROIDE", 300, 990, 36, (200, 200, 210)); label_box(cr, "1 CUCHARADA", 760, 990, 36, (63, 211, 230))
        h1 = 40; h2 = 520 * ramp(lt, 0.5, 2.2)
        rrect(cr, 250, 1560 - h1, 100, h1, 10); cr.set_source_rgb(*rgb((200, 200, 210))); cr.fill()
        rrect(cr, 710, 1560 - h2, 100, max(h2, 1), 10); cr.set_source(dib.vgrad(cr, 1560 - h2, 1560, (255, 255, 255), (90, 170, 255))); cr.fill()
        label_box(cr, "ENERGÍA", 540, 1620, 36, (255, 176, 32))
    else:
        u = lt - c1; R = 470
        dib.earth(cr, 540, 1000, R, t)
        g = ramp(u, 0.1, 2.0)
        glow_dot(cr, 470, 700, 520 * g + 10, (255, 220, 160), 1.0)
        glow_dot(cr, 470, 700, 220 * g + 5, (255, 255, 255), 1.0)
        for i in range(3):
            r = (u * 300 + i * 120) % 500
            cr.arc(470, 700, r, 0, 6.283); cr.set_source_rgba(1, 0.8, 0.5, max(0, 0.6 - r / 800)); cr.set_line_width(10); cr.stroke()
    return glow(to_bgr(s_), 0.7)

def sc_cuchara(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (4, 6, 14), (12, 18, 38)); dib.stars(cr, t, alpha=0.5)
    dib.spoon(cr, 470, 960, 2.0 + lt * 0.08, -0.3 + math.sin(lt) * 0.05, 1.0, t)
    return glow(to_bgr(s_), 0.8)

def sc_final(t, lt, s):
    s_, cr = surf(); space(cr, t)
    dib.neutron_star(cr, 540, 860, 110, t, True, True)
    return glow(to_bgr(s_), 0.7)
