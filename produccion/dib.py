"""Dibujos cairo reutilizables (estilo ilustrado plano)."""
import math, numpy as np, cv2
from vert import W, H, ease, ramp, lerp

def rgb(c): return tuple(x / 255 for x in c)

def vgrad(cr, y0, y1, c0, c1):
    import cairocffi as cairo
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *rgb(c0)); g.add_color_stop_rgb(1, *rgb(c1)); return g

def radial(cr, x, y, r, stops):
    import cairocffi as cairo
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for o, c, a in stops: g.add_color_stop_rgba(o, *rgb(c), a)
    return g

def fill_bg(cr, c0, c1):
    cr.rectangle(0, 0, W, H); cr.set_source(vgrad(cr, 0, H, c0, c1)); cr.fill()

_STARS = None
def stars(cr, t=0, drift=0.0, alpha=1.0, seed=3):
    global _STARS
    if _STARS is None:
        rng = np.random.default_rng(seed); _STARS = np.c_[rng.random(500) * W, rng.random(500) * H * 1.2, rng.random(500) ** 3 * 2.4 + 0.6, rng.random(500)]
    for x, y, r, ph in _STARS:
        tw = 0.6 + 0.4 * math.sin(t * 2 + ph * 20)
        cr.arc(x, (y + drift * t * 30) % (H * 1.2), r, 0, 6.283); cr.set_source_rgba(1, 1, 1, alpha * tw * 0.85); cr.fill()

def circle(cr, x, y, r, c, a=1.0):
    cr.arc(x, y, r, 0, 6.2832); cr.set_source_rgba(*rgb(c), a); cr.fill()

def glow_dot(cr, x, y, r, c, a=1.0):
    cr.arc(x, y, r, 0, 6.2832); cr.set_source(radial(cr, x, y, r, [(0, c, a), (0.35, c, a * 0.35), (1, c, 0)])); cr.fill()

def rrect(cr, x, y, w, h, r):
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -1.5708, 0); cr.arc(x + w - r, y + h - r, r, 0, 1.5708)
    cr.arc(x + r, y + h - r, r, 1.5708, 3.1416); cr.arc(x + r, y + r, r, 3.1416, 4.7124); cr.close_path()

def spoon(cr, x, y, s=1.0, ang=0.0, glow=1.0, t=0):
    """Cuchara con materia de neutrones brillante. (x,y)=centro del cazo."""
    cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(s, s)
    if glow > 0:
        circle(cr, 0, 0, 260, (120, 200, 255), 0.0)
        cr.arc(0, 0, 230, 0, 6.283); cr.set_source(radial(cr, 0, 0, 230, [(0, (190, 230, 255), 0.55 * glow), (1, (80, 160, 255), 0)])); cr.fill()
    # mango
    cr.move_to(70, -8); cr.curve_to(160, -20, 260, -30, 330, -26); cr.curve_to(345, -25, 348, -6, 333, -4)
    cr.curve_to(260, -2, 160, 12, 70, 14); cr.close_path()
    cr.set_source(vgrad(cr, -30, 14, (225, 230, 238), (140, 150, 165))); cr.fill_preserve()
    cr.set_source_rgb(0.1, 0.1, 0.12); cr.set_line_width(5); cr.stroke()
    # cazo
    cr.save(); cr.scale(1.0, 0.62); cr.arc(0, 0, 88, 0, 6.283); cr.restore()
    cr.set_source(vgrad(cr, -55, 55, (235, 238, 245), (120, 128, 140))); cr.fill_preserve()
    cr.set_source_rgb(0.1, 0.1, 0.12); cr.set_line_width(5); cr.stroke()
    # materia
    pulse = 0.85 + 0.15 * math.sin(t * 9)
    cr.save(); cr.scale(1.0, 0.5); cr.arc(0, -6, 66, 0, 6.283); cr.restore()
    cr.set_source(radial(cr, -8, -6, 70, [(0, (255, 255, 255), 1), (0.5, (170, 220, 255), 1), (1, (60, 130, 255), 1)])); cr.fill()
    for i in range(7):
        a = t * 3 + i * 0.9; circle(cr, math.cos(a) * 40, -6 + math.sin(a * 1.3) * 14, 5 * pulse, (255, 255, 255), 0.7)
    cr.restore()

def kitchen(cr, shake=(0, 0), crack=0.0, light=1.0):
    dx, dy = shake
    cr.save(); cr.translate(dx, dy)
    # pared con azulejos
    cr.rectangle(-40, -40, W + 80, 1200); cr.set_source(vgrad(cr, 0, 1180, (58, 66, 84), (92, 96, 110))); cr.fill()
    cr.set_line_width(2); cr.set_source_rgba(1, 1, 1, 0.06)
    for yy in range(640, 1160, 70):
        cr.move_to(-40, yy); cr.line_to(W + 40, yy)
    for i, yy in enumerate(range(640, 1160, 70)):
        for xx in range(-40 + (i % 2) * 45, W + 40, 90): cr.move_to(xx, yy); cr.line_to(xx, yy + 70)
    cr.stroke()
    # ventana nocturna
    rrect(cr, 90, 520, 300, 360, 12); cr.set_source_rgb(*rgb((18, 26, 52))); cr.fill_preserve()
    cr.set_source_rgb(*rgb((200, 190, 170))); cr.set_line_width(14); cr.stroke()
    cr.move_to(240, 520); cr.line_to(240, 880); cr.move_to(90, 700); cr.line_to(390, 700); cr.set_line_width(8); cr.stroke()
    circle(cr, 320, 590, 26, (240, 236, 210))
    # muebles altos
    for x in (560, 820):
        rrect(cr, x, 470, 240, 300, 10); cr.set_source_rgb(*rgb((170, 120, 80))); cr.fill_preserve()
        cr.set_source_rgb(0.12, 0.08, 0.05); cr.set_line_width(5); cr.stroke()
        circle(cr, x + 120, 740, 8, (60, 40, 30))
    # lámpara
    cr.move_to(470, 0); cr.line_to(470, 410); cr.set_source_rgb(0.1, 0.1, 0.1); cr.set_line_width(4); cr.stroke()
    cr.move_to(400, 470); cr.line_to(540, 470); cr.line_to(500, 410); cr.line_to(440, 410); cr.close_path()
    cr.set_source_rgb(*rgb((230, 120, 40))); cr.fill()
    cr.move_to(400, 470); cr.line_to(540, 470); cr.line_to(900, 1180); cr.line_to(40, 1180); cr.close_path()
    cr.set_source(vgrad(cr, 470, 1180, (255, 210, 140), (255, 210, 140))); cr.paint_with_alpha(0) if False else None
    cr.set_source_rgba(1, 0.85, 0.55, 0.07 * light); cr.fill()
    # encimera
    cr.rectangle(-40, 1160, W + 80, 46); cr.set_source(vgrad(cr, 1160, 1206, (235, 228, 214), (190, 180, 165))); cr.fill()
    cr.rectangle(-40, 1206, W + 80, H); cr.set_source(vgrad(cr, 1206, H, (60, 80, 92), (25, 32, 40))); cr.fill()
    cr.set_source_rgba(0, 0, 0, 0.5); cr.set_line_width(4)
    for x in range(0, W, 270): cr.rectangle(x + 15, 1240, 240, 600)
    cr.stroke()
    # tabla, taza y bote como atrezo
    rrect(cr, 120, 1110, 220, 52, 10); cr.set_source_rgb(*rgb((205, 150, 95))); cr.fill()
    rrect(cr, 820, 1060, 100, 102, 14); cr.set_source_rgb(*rgb((210, 70, 60))); cr.fill()
    cr.arc(930, 1105, 28, -1.4, 1.4); cr.set_line_width(10); cr.stroke()
    if crack > 0:
        rng = np.random.default_rng(4); cr.set_source_rgb(0.05, 0.05, 0.06); cr.set_line_width(5)
        for k in range(9):
            a = -math.pi + k * math.pi / 8; L = 60 + 260 * crack * (0.5 + rng.random())
            x, y = 540, 1170; cr.move_to(x, y)
            for s in range(5):
                x += math.cos(a + rng.normal() * 0.4) * L / 5; y += abs(math.sin(a)) * L / 5 * 0.4 + 2
                cr.line_to(x, y)
            cr.stroke()
    cr.restore()

def neutron_star(cr, x, y, r, t, beams=True, field=True, a=1.0):
    if beams:
        ang = t * 1.6
        for s in (0, math.pi):
            cr.save(); cr.translate(x, y); cr.rotate(ang + s)
            cr.move_to(0, 0); cr.line_to(-r * 0.7, -1400); cr.line_to(r * 0.7, -1400); cr.close_path()
            g = vgrad(cr, 0, -1400, (190, 225, 255), (190, 225, 255))
            import cairocffi as cairo
            lg = cairo.LinearGradient(0, 0, 0, -1400); lg.add_color_stop_rgba(0, 0.75, 0.88, 1, 0.55 * a); lg.add_color_stop_rgba(1, 0.75, 0.88, 1, 0)
            cr.set_source(lg); cr.fill(); cr.restore()
    if field:
        cr.set_line_width(3)
        for i in range(6):
            k = 1.6 + i * 0.55; cr.save(); cr.translate(x, y); cr.rotate(math.sin(t * 0.6) * 0.15)
            for sgn in (1, -1):
                cr.move_to(0, -r * 0.9); cr.curve_to(sgn * r * k * 1.4, -r * k, sgn * r * k * 1.4, r * k, 0, r * 0.9)
            cr.set_source_rgba(0.35, 0.85, 1, 0.35 * a * (1 - i / 7)); cr.stroke(); cr.restore()
    glow_dot(cr, x, y, r * 3.2, (140, 200, 255), 0.6 * a)
    cr.arc(x, y, r, 0, 6.283)
    cr.set_source(radial(cr, x - r * 0.3, y - r * 0.3, r * 1.4, [(0, (255, 255, 255), a), (0.6, (180, 215, 255), a), (1, (70, 120, 230), a)])); cr.fill()

def earth(cr, x, y, r, t=0, tint=None, a=1.0):
    cr.save(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    cr.arc(x, y, r, 0, 6.283); cr.set_source(radial(cr, x - r * .3, y - r * .3, r * 1.5, [(0, (70, 140, 230), a), (1, (12, 40, 110), a)])); cr.fill()
    rng = np.random.default_rng(9)
    for i in range(9):
        cx = x + (rng.random() * 2 - 1) * r * 0.8; cy = y + (rng.random() * 2 - 1) * r * 0.8
        cr.save(); cr.translate(cx, cy); cr.rotate(rng.random() * 3); cr.scale(1, 0.6)
        cr.arc(0, 0, r * (0.12 + rng.random() * 0.22), 0, 6.283); cr.restore()
        cr.set_source_rgba(*rgb((70, 150, 80)), a); cr.fill()
    if tint is not None:
        cr.arc(x, y, r, 0, 6.283); cr.set_source_rgba(*rgb(tint[0]), tint[1]); cr.fill()
    cr.restore()
    cr.arc(x, y, r * 1.04, 0, 6.283); cr.set_source(radial(cr, x, y, r * 1.12, [(0.9, (120, 190, 255), 0), (0.95, (120, 190, 255), 0.5 * a), (1, (120, 190, 255), 0)])); cr.fill()
    # sombra
    cr.arc(x, y, r, 0, 6.283); cr.set_source(radial(cr, x - r * 0.5, y - r * 0.5, r * 2.2, [(0.5, (0, 0, 0), 0), (1, (0, 0, 0), 0.75 * a)])); cr.fill()

def person(cr, x, y, s, c=(30, 30, 36)):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    circle(cr, 0, -50, 12, c); rrect(cr, -13, -36, 26, 40, 8); cr.set_source_rgb(*rgb(c)); cr.fill()
    cr.rectangle(-11, 0, 9, 30); cr.rectangle(2, 0, 9, 30); cr.fill(); cr.restore()

def asteroid(cr, x, y, r, t=0):
    cr.save(); cr.translate(x, y); cr.rotate(t * 0.3); cr.move_to(r, 0)
    rng = np.random.default_rng(2)
    for i in range(1, 12):
        a = i / 12 * 6.283; rr = r * (0.8 + 0.25 * rng.random()); cr.line_to(math.cos(a) * rr, math.sin(a) * rr)
    cr.close_path(); cr.set_source(radial(cr, -r * .3, -r * .3, r * 1.4, [(0, (150, 140, 130), 1), (1, (60, 55, 50), 1)])); cr.fill()
    for i in range(4): circle(cr, (rng.random() - .5) * r, (rng.random() - .5) * r, r * 0.12, (70, 64, 58))
    cr.restore()

def label_box(cr, text, x, y, size=44, c=(63, 211, 230), a=1.0):
    from PIL import ImageFont
    cr.select_font_face("Montserrat", 0, 1); cr.set_font_size(size)
    xb, yb, ew, eh, _, _ = cr.text_extents(text); w = ew + 40; h = size * 1.5
    rrect(cr, x - w / 2, y - h / 2, w, h, 12); cr.set_source_rgba(0.02, 0.03, 0.05, 0.75 * a); cr.fill_preserve()
    cr.set_source_rgba(*rgb(c), a); cr.set_line_width(3); cr.stroke()
    cr.move_to(x - ew / 2 - xb, y + size * 0.36); cr.show_text(text)
