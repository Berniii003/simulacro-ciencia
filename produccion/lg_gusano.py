"""Largo SIMULACRO 08 (SERIE): ¿Qué pasaría si cayeras en un agujero de gusano?
Escenas cairo 1920x1080. Estilo SIMULACRO: espacio oscuro, ámbar y cian."""
import os, math, numpy as np, cv2
import vert
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp, ARCH, MONT
import dib
from dib import circle, glow_dot, rrect, rgb, radial, vgrad
from canales import CANALES

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "simulacro"
C = CANALES[CANAL]
NAME = "L1_gusano"
VOZ = HERE + "/L1_gusano_voz.json"
ROOT = 44.0
CAPITULOS = {"esfera": "La puerta", "pellizco": "La trampa", "exotica": "Materia imposible",
             "viaje": "El cruce", "nave": "El giro del reloj", "paradoja": "La paradoja", "erepr": "La última pista"}
SFX = {"tres": "hit", "pellizco": "boom", "aplasta": "hit", "salida": "hit", "bucle": "boom", "final": "whoosh"}

AMB = (255, 176, 32); CYAN = (63, 211, 230); WHITE = (255, 255, 255); RED = (240, 70, 60)
VIO = (120, 80, 220); TAU = 6.2832
ACC = ("AGUJERO", "GUSANO", "ANTES", "1", "2", "3", "BOLA", "EINSTEIN", "PUENTE", "ATAJO", "LUZ", "NADA", "NEGATIVA",
       "EXÓTICA", "CASIMIR", "LAMOREAUX", "VISSER", "AÑO", "PASADO", "TÚ", "INFINITO", "∞", "HAWKING", "SÍ", "NO", "EMPUJE",
       "TIEMPO", "MÁQUINA", "PRESENTE", "ABIERTA", "1 g", "CRONOLOGÍA", "FUTURO", "DIMINUTO", "SIM")

def cue(s, i): return s["cues"][i] if len(s["cues"]) > i else 999.0
def pop(lt, t0, d=0.35): return ramp(lt, t0, t0 + d)

def T(fr, text, x, y, size=84, a=1.0, color=WHITE, font=ARCH, maxw=1500, scale=1.0, accent=ACC, stroke=None, wght=None):
    if a <= 0.01: return
    if y < 175 and size >= 56: y = 175  # títulos superiores: lejos de la marca (arriba a la derecha)
    r = vert.text_rgba(text, size, font, color, stroke if stroke is not None else max(4, size // 9), maxw, accent, 1.08, wght)
    vert.blit(fr, r[0], x, y, a, scale)

def L(fr, text, x, y, a=1.0, size=40, color=CYAN):
    """Rótulo pequeño tipo etiqueta (Montserrat)."""
    T(fr, text, x, y, size, a, color, MONT, 1400, 1.0, None, 5, 800)

# ---------- fondos y objetos ----------
def space(cr, t, drift=0.15, a=1.0, c0=(4, 6, 14), c1=(10, 12, 26)):
    dib.fill_bg(cr, c0, c1)
    neb = radial(cr, W * 0.7, H * 0.35, 900, [(0, (40, 30, 90), 0.35), (1, (0, 0, 0), 0)])
    cr.rectangle(0, 0, W, H); cr.set_source(neb); cr.fill()
    dib.stars(cr, t, drift, a)

_GAL = np.random.default_rng(21)
_GSTAR = np.c_[_GAL.random(260), _GAL.random(260) * TAU, _GAL.random(260) ** 2 * 2.2 + 0.5]

def galaxy(cr, x, y, r, ang, a=1.0, col=AMB):
    glow_dot(cr, x, y, r * 0.6, (255, 230, 190), 0.8 * a)
    for arm in range(2):
        for k in range(90):
            f = k / 90; th = ang + arm * math.pi + f * 4.2; rr = r * (0.08 + f)
            px = x + math.cos(th) * rr; py = y + math.sin(th) * rr * 0.5
            cr.arc(px, py, 1.2 + (1 - f) * 3.2, 0, TAU)
            cr.set_source_rgba(*rgb(col if k % 3 else (190, 210, 255)), a * (1 - f) * 0.9); cr.fill()

def wsphere(cr, x, y, r, t, a=1.0, inner_rot=0.0, band=0.0):
    """Boca de agujero de gusano: bola con otro cielo dentro, lente gravitatoria y anillo de Einstein."""
    glow_dot(cr, x, y, r * 2.2, CYAN, 0.18 * a)
    # estrellas de fondo estiradas en arcos alrededor (lente)
    rng = np.random.default_rng(4)
    cr.set_line_cap(1)
    for i in range(70):
        rr = r * (1.06 + rng.random() ** 2 * 1.1); a0 = rng.random() * TAU + t * 0.05 * (1 + rng.random())
        span = 0.04 + 0.5 / (rr / r) ** 3
        cr.arc(x, y, rr, a0, a0 + span); cr.set_line_width(1.5 + 2.5 * (r / rr) ** 2)
        cr.set_source_rgba(1, 1, 1, a * (0.25 + 0.6 * (r / rr) ** 2)); cr.stroke()
    # interior: otro cielo
    cr.save(); cr.arc(x, y, r, 0, TAU); cr.clip()
    cr.arc(x, y, r, 0, TAU); cr.set_source(radial(cr, x, y, r, [(0, (46, 26, 86), a), (0.8, (14, 10, 40), a), (1, (2, 2, 10), a)])); cr.fill()
    for fr_, th, sz in _GSTAR:
        rr = r * fr_ ** 0.7; px = x + math.cos(th + inner_rot) * rr; py = y + math.sin(th + inner_rot) * rr
        cr.arc(px, py, sz * r / 300, 0, TAU); cr.set_source_rgba(0.85, 0.9, 1, a * 0.9); cr.fill()
    galaxy(cr, x + r * 0.25 * math.cos(inner_rot + 1), y - r * 0.18, r * 0.42, inner_rot * 2 + 0.3, a, (255, 150, 210))
    # borde comprimido (ojo de pez)
    cr.arc(x, y, r, 0, TAU); cr.set_source(radial(cr, x, y, r, [(0.72, (0, 0, 0), 0), (1, (0, 0, 0), 0.85 * a)])); cr.fill()
    cr.restore()
    # anillo de Einstein
    pul = 0.8 + 0.2 * math.sin(t * 2.4)
    cr.arc(x, y, r * 1.015, 0, TAU); cr.set_line_width(r * 0.05); cr.set_source_rgba(*rgb(CYAN), 0.35 * a * pul); cr.stroke()
    cr.arc(x, y, r * 1.015, 0, TAU); cr.set_line_width(max(2, r * 0.012)); cr.set_source_rgba(1, 1, 1, 0.95 * a); cr.stroke()
    if band > 0:  # franja de materia exótica
        cr.arc(x, y, r * 1.05, 0, TAU); cr.set_line_width(r * 0.025); cr.set_source_rgba(*rgb(AMB), band * a * (0.7 + 0.3 * math.sin(t * 7))); cr.stroke()

def saturn(cr, x, y, r, a=1.0, tilt=-0.35):
    def ring(front):
        cr.save(); cr.translate(x, y); cr.rotate(tilt); cr.scale(1, 0.28)
        for k, (rr, al) in enumerate(((2.25, 0.5), (1.95, 0.75), (1.6, 0.55))):
            if front: cr.arc(0, 0, r * rr, 0, math.pi)
            else: cr.arc(0, 0, r * rr, math.pi, TAU)
            cr.set_line_width(r * 0.18); cr.set_source_rgba(*rgb((220, 195, 150)), al * a); cr.stroke()
        cr.restore()
    ring(False)
    cr.arc(x, y, r, 0, TAU); cr.set_source(radial(cr, x - r * .4, y - r * .4, r * 1.7, [(0, (245, 220, 170), a), (0.6, (200, 160, 100), a), (1, (60, 40, 20), a)])); cr.fill()
    cr.save(); cr.arc(x, y, r, 0, TAU); cr.clip()
    for k in range(5):
        cr.rectangle(x - r, y - r + k * r * 0.42 + r * 0.1, 2 * r, r * 0.08); cr.set_source_rgba(0.55, 0.4, 0.25, 0.25 * a); cr.fill()
    cr.restore()
    ring(True)

def astronaut(cr, x, y, s, ang=0.0, a=1.0, visor=AMB, mirror=False):
    cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(-s if mirror else s, s)
    suit = (236, 238, 244); line = (20, 24, 34)
    def shape(fn, col):
        fn(); cr.set_source_rgba(*rgb(col), a); cr.fill_preserve(); cr.set_source_rgba(*rgb(line), a); cr.set_line_width(5); cr.stroke()
    shape(lambda: rrect(cr, -70, -40, 50, 120, 14), (190, 194, 204))           # mochila
    shape(lambda: (cr.move_to(-30, 60), cr.line_to(-48, 190), cr.line_to(-14, 196), cr.line_to(0, 80), cr.close_path()), suit)
    shape(lambda: (cr.move_to(10, 70), cr.line_to(40, 180), cr.line_to(72, 168), cr.line_to(36, 60), cr.close_path()), suit)
    shape(lambda: rrect(cr, -40, -30, 90, 120, 30), suit)                       # torso
    shape(lambda: (cr.move_to(40, -10), cr.line_to(120, -60), cr.line_to(132, -38), cr.line_to(48, 20), cr.close_path()), suit)
    shape(lambda: cr.arc(0, -78, 56, 0, TAU), suit)                             # casco
    cr.save(); cr.translate(14, -80); cr.scale(1, 0.75); cr.arc(0, 0, 38, 0, TAU); cr.restore()
    cr.set_source(radial(cr, 4, -92, 60, [(0, (255, 240, 200), a), (0.4, visor, a), (1, (60, 30, 10), a)])); cr.fill()
    cr.arc(4, -96, 9, 0, TAU); cr.set_source_rgba(1, 1, 1, 0.8 * a); cr.fill()
    rrect(cr, -18, 10, 40, 26, 6); cr.set_source_rgba(*rgb(CYAN), 0.8 * a); cr.fill()
    cr.restore()

def funnel(cr, cx, cy, throat, dip=1.0, a=1.0, col=CYAN, R=560, depth=300, sheets=(True, True), mer=28, rings=13):
    """Diagrama de inmersión: dos láminas del espacio unidas por una garganta."""
    def rr(u): return throat + (R - throat) * u * u
    def yy(u, sgn): return cy + sgn * (depth - depth * (1 - u ** 0.5) * dip)
    for sgn, on in ((-1, sheets[0]), (1, sheets[1])):
        if not on: continue
        cr.set_line_width(2.2)
        for k in range(rings + 1):
            u = (k / rings) ** 1.3; r_ = rr(u); y_ = yy(u, sgn)
            cr.save(); cr.translate(cx, y_); cr.scale(1, 0.22); cr.arc(0, 0, max(r_, 0.5), 0, TAU); cr.restore()
            cr.set_source_rgba(*rgb(col), a * (0.35 + 0.5 * (1 - u))); cr.stroke()
        for m in range(mer):
            ph = m / mer * TAU; fa = 0.35 if math.sin(ph) < 0 else 0.8
            for j, u in enumerate(np.linspace(0, 1, 26)):
                px = cx + rr(u) * math.cos(ph); py = yy(u, sgn) + rr(u) * 0.22 * math.sin(ph)
                cr.line_to(px, py) if j else cr.move_to(px, py)
            cr.set_source_rgba(*rgb(col), a * fa * 0.55); cr.stroke()

def clock(cr, x, y, r, hand, col=AMB, a=1.0, label_hand2=None):
    cr.arc(x, y, r, 0, TAU); cr.set_source_rgba(0.03, 0.04, 0.08, 0.9 * a); cr.fill_preserve()
    cr.set_source_rgba(*rgb(col), a); cr.set_line_width(r * 0.06); cr.stroke()
    for k in range(12):
        an = k / 12 * TAU; cr.move_to(x + math.cos(an) * r * 0.82, y + math.sin(an) * r * 0.82)
        cr.line_to(x + math.cos(an) * r * 0.92, y + math.sin(an) * r * 0.92); cr.set_line_width(r * 0.03); cr.stroke()
    an = hand - math.pi / 2
    cr.move_to(x, y); cr.line_to(x + math.cos(an) * r * 0.75, y + math.sin(an) * r * 0.75); cr.set_line_width(r * 0.06)
    cr.set_line_cap(1); cr.set_source_rgba(1, 1, 1, a); cr.stroke()
    an2 = hand / 12 - math.pi / 2
    cr.move_to(x, y); cr.line_to(x + math.cos(an2) * r * 0.5, y + math.sin(an2) * r * 0.5); cr.set_line_width(r * 0.08); cr.stroke()
    circle(cr, x, y, r * 0.07, col, a)

def ship(cr, x, y, s, a=1.0, flame=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-160, -6); cr.line_to(-260 - 120 * flame, 0); cr.line_to(-160, 6); cr.close_path()
    cr.set_source_rgba(*rgb(CYAN), 0.8 * a); cr.fill()
    glow_dot(cr, -170, 0, 70 * flame, CYAN, 0.7 * a)
    cr.move_to(150, 0); cr.curve_to(110, -40, -60, -46, -160, -34); cr.line_to(-160, 34); cr.curve_to(-60, 46, 110, 40, 150, 0)
    cr.set_source(vgrad(cr, -46, 46, (220, 224, 232), (110, 116, 130))); cr.fill_preserve()
    cr.set_source_rgba(0.08, 0.09, 0.12, a); cr.set_line_width(4); cr.stroke()
    for k in range(4): circle(cr, 70 - k * 40, -8, 7, CYAN, a)
    cr.move_to(-80, -34); cr.line_to(-140, -80); cr.line_to(-150, -34); cr.close_path(); cr.set_source_rgba(*rgb(AMB), a); cr.fill()
    cr.move_to(-80, 34); cr.line_to(-140, 80); cr.line_to(-150, 34); cr.close_path(); cr.fill()
    cr.restore()

def warp_lines(cr, t, cx, cy, n=90, speed=1.0, col=WHITE, a=1.0, seed=8):
    rng = np.random.default_rng(seed); cr.set_line_cap(1)
    for i in range(n):
        an = rng.random() * TAU; ph = (rng.random() + t * speed * (0.3 + rng.random() * 0.4)) % 1.0
        r0 = 40 + ph ** 2 * 1300; r1 = r0 * (1.0 + 0.12 + 0.25 * ph)
        cr.move_to(cx + math.cos(an) * r0, cy + math.sin(an) * r0); cr.line_to(cx + math.cos(an) * r1, cy + math.sin(an) * r1)
        cr.set_line_width(1 + 3 * ph); cr.set_source_rgba(*rgb(col), a * ph); cr.stroke()

def begin(t, drift=0.15):
    s, cr = surf(); space(cr, t, drift); return s, cr

def finish(s, g=0.5):
    fr = to_bgr(s)
    return glow(fr, g) if g else fr

# ---------- escenas ----------
def sc_frio(t, lt, s):
    sf, cr = begin(t)
    z = lerp(0.8, 1.15, ease(lt / 12))
    wsphere(cr, W * 0.62, H * 0.47, 300 * z, t, inner_rot=t * 0.08)
    astronaut(cr, lerp(W * 0.18, W * 0.34, ease(lt / 12)), H * 0.62 + 20 * math.sin(t * 0.8), 1.25, -0.25 + 0.05 * math.sin(t))
    fr = finish(sf)
    T(fr, "SALES ANTES DE ENTRAR", W / 2, 170, 96, pop(lt, 0.4))
    k = pop(lt, cue(s, 1))
    L(fr, "ENTRADA: HOY", W * 0.28, 300, k, 44, CYAN)
    L(fr, "SALIDA: HACE 1 AÑO", W * 0.72, 300, k * (0.75 + 0.25 * math.sin(t * 9)), 44, AMB)
    T(fr, "3 COSAS PUEDEN MATARTE", W / 2, 880, 64, pop(lt, cue(s, 2)))
    return fr

def sc_tres(t, lt, s):
    sf, cr = begin(t)
    xs = (W * 0.2, W * 0.5, W * 0.8); y = H * 0.45
    for i in range(3):
        k = pop(lt, cue(s, i))
        if k <= 0: continue
        cr.save(); cr.translate(xs[i], y); cr.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
        if i == 0:  # puerta que se cierra
            r = 150 * (0.25 + 0.75 * (0.5 + 0.5 * math.cos(t * 2.2)))
            funnel(cr, 0, 0, r * 0.25, 1, k, CYAN, 210, 150, mer=16, rings=8)
        elif i == 1:  # materia imposible
            glow_dot(cr, 0, 0, 200, AMB, 0.6 * k)
            for j in range(26):
                an = t * 1.5 + j * 0.9; rr = 70 + 50 * math.sin(t * 3 + j)
                circle(cr, math.cos(an) * rr, math.sin(an * 1.3) * rr, 7, (255, 230, 170), k)
        else:  # el universo dice no
            cr.arc(0, 0, 150, 0, TAU); cr.set_line_width(22); cr.set_source_rgba(*rgb(RED), k); cr.stroke()
            cr.move_to(-106, 106); cr.line_to(106, -106); cr.stroke()
            wsphere(cr, 0, 0, 70, t, k * 0.8)
        cr.restore()
    k3 = pop(lt, cue(s, 3))
    if k3 > 0:
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0, 0, 0, 0.6 * k3); cr.fill()
    fr = finish(sf, 0.35)
    names = ("UNA PUERTA MÁS RÁPIDA QUE LA LUZ", "MATERIA QUE NO DEBERÍA EXISTIR", "EL UNIVERSO DICE NO")
    for i in range(3):
        k = pop(lt, cue(s, i)) * (1 - k3)
        T(fr, str(i + 1), xs[i], 190, 120, k, AMB)
        T(fr, names[i], xs[i], 770, 46, k, WHITE, ARCH, 520)
    T(fr, "SIMULACRO · EPISODIO 08", W / 2, H / 2 - 70, 70, k3, CYAN)
    T(fr, "AGUJERO DE GUSANO", W / 2, H / 2 + 60, 130, k3 * pop(lt, cue(s, 3) + 0.4), WHITE, ARCH, 1800, 0.95 + 0.05 * k3)
    return fr

def sc_esfera(t, lt, s):
    sf, cr = begin(t, 0.05)
    z = ease(lt / 21)
    saturn(cr, lerp(W * 0.12, W * 0.06, z), H * 0.78, 120)
    r = lerp(140, 330, z) if lt < cue(s, 2) else lerp(lerp(140, 330, z), 360, 0.2)
    wsphere(cr, W * 0.58, H * 0.46, r, t, inner_rot=t * 0.06)
    astronaut(cr, W * 0.2, H * 0.48 + 18 * math.sin(t * 0.7), 1.0, 0.2, 1, AMB)
    fr = finish(sf)
    L(fr, "CERCA DE SATURNO", W * 0.2, 170, pop(lt, 0.3) * (1 - pop(lt, cue(s, 2))))
    T(fr, "NO ES UN AGUJERO", W / 2, 150, 84, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 3))))
    T(fr, "ES UNA BOLA DE CRISTAL", W / 2, 150, 84, pop(lt, cue(s, 3)) * (1 - pop(lt, cue(s, 5))))
    T(fr, "OTRO CIELO", W * 0.58, 860, 72, pop(lt, cue(s, 4)), AMB)
    return fr

def sc_anillo(t, lt, s):
    sf, cr = begin(t, 0.0)
    z = lerp(1.0, 1.35, ease(lt / 22))
    cr.save(); cr.translate(W / 2, H / 2); cr.scale(z, z); cr.translate(-W / 2, -H / 2)
    wsphere(cr, W / 2, H / 2 + 20, 300, t * 1.5, inner_rot=t * 0.05)
    if lt > cue(s, 2):  # rayos de luz que se doblan
        k = pop(lt, cue(s, 2), 0.8)
        for i in range(9):
            y0 = H / 2 + 20 + (i - 4) * 48
            cr.move_to(0, y0)
            off = (i - 4) * 48; bend = 380 / max(abs(off), 60)
            cr.curve_to(W * 0.3, y0, W * 0.42, H / 2 + 20 + off * (1 + bend * 0.5), W / 2, H / 2 + 20 + math.copysign(330, off if off else 1))
            cr.set_line_width(3); cr.set_source_rgba(*rgb(AMB), 0.65 * k); cr.stroke()
    cr.restore()
    fr = finish(sf, 0.6)
    L(fr, "ASÍ SE VERÍA · CÁLCULO PARA «INTERSTELLAR» (2014)", W / 2, 150, pop(lt, 0.3) * (1 - pop(lt, cue(s, 1))))
    T(fr, "UNA VENTANA REDONDA", W / 2, 150, 80, pop(lt, cue(s, 1)) * (1 - pop(lt, cue(s, 3))))
    T(fr, "ANILLO DE EINSTEIN", W / 2, 150, 88, pop(lt, cue(s, 3)), AMB)
    return fr

def sc_historia(t, lt, s):
    sf, cr = begin(t, 0.05)
    # ecuaciones de fondo
    cr.select_font_face("DejaVu Serif", 1, 0); cr.set_font_size(56)
    for i, eq in enumerate(("Gμν + Λgμν = 8πG/c⁴ · Tμν", "ds² = −(1−2M/r)dt² + dr²/(1−2M/r) + r²dΩ²", "r = 2M")):
        cr.move_to(80 - (lt * 12) % 400 + i * 180, 300 + i * 170); cr.set_source_rgba(*rgb(CYAN), 0.12); cr.show_text(eq)
    # línea de tiempo
    y = H * 0.56; x0 = W * 0.12; x1 = W * 0.88
    cr.move_to(x0, y); cr.line_to(lerp(x0, x1, ease(lt / 6)), y); cr.set_line_width(6); cr.set_source_rgba(*rgb(AMB), 0.9); cr.stroke()
    pts = ((W * 0.3, cue(s, 1)), (W * 0.68, cue(s, 2)))
    for x, c in pts:
        k = pop(lt, c)
        if k > 0: glow_dot(cr, x, y, 60 * k, AMB, 0.8); circle(cr, x, y, 14 * k, WHITE)
    if lt > cue(s, 3):  # puente entre dos puntos
        k = pop(lt, cue(s, 3), 1.0)
        funnel(cr, W * 0.5, H * 0.56, 40, k, 0.5, CYAN, 260, 120, (True, True), 18, 7)
    fr = finish(sf, 0.4)
    T(fr, "NACIÓ SIN QUE NADIE LA BUSCARA", W / 2, 170, 70, pop(lt, cue(s, 1) * 0 + 0.3) * (1 - pop(lt, cue(s, 1))))
    T(fr, "1916", W * 0.3, y - 140, 96, pop(lt, cue(s, 1)), AMB)
    L(fr, "LUDWIG FLAMM", W * 0.3, y + 90, pop(lt, cue(s, 1)), 42, WHITE)
    T(fr, "1935", W * 0.68, y - 140, 96, pop(lt, cue(s, 2)), AMB)
    L(fr, "EINSTEIN Y ROSEN", W * 0.68, y + 90, pop(lt, cue(s, 2)), 42, WHITE)
    T(fr, "«PUENTE»", W / 2, 170, 110, pop(lt, cue(s, 2) + 3.5) * (1 - pop(lt, cue(s, 3))), CYAN)
    T(fr, "UN ATAJO SALIDO DE LAS MATEMÁTICAS", W / 2, 170, 64, pop(lt, cue(s, 3)))
    return fr

def sc_embudo(t, lt, s):
    sf, cr = begin(t, 0.05)
    dip = ramp(lt, cue(s, 1), cue(s, 1) + 3)
    funnel(cr, W / 2, H * 0.52, 90, dip, 1.0, CYAN, 620, 290)
    k = pop(lt, cue(s, 2))
    if k > 0:
        # camino largo (por fuera) frente al atajo
        cr.move_to(W / 2 + 560, H * 0.52 - 290); cr.curve_to(W / 2 + 900, H * 0.52 - 200, W / 2 + 900, H * 0.52 + 200, W / 2 + 560, H * 0.52 + 290)
        cr.set_dash([14, 12]); cr.set_line_width(5); cr.set_source_rgba(1, 1, 1, 0.55 * k); cr.stroke(); cr.set_dash([])
        ph = ((lt - cue(s, 2)) / 3.0) % 1.0
        yv = lerp(H * 0.52 - 290 * dip, H * 0.52 + 290 * dip, ph)
        xv = W / 2 + 90 + 470 * abs(1 - 2 * ph) ** 2
        glow_dot(cr, xv, yv, 50, AMB, k); circle(cr, xv, yv, 10, WHITE, k)
    if lt > cue(s, 3):
        astronaut(cr, W * 0.2, H * 0.3, 0.6, 0.6)
    fr = finish(sf, 0.5)
    T(fr, "EL ESPACIO ES UNA SÁBANA", W / 2, 130, 72, pop(lt, 0.3) * (1 - pop(lt, cue(s, 2))))
    T(fr, "ATAJO", W / 2 + 170, H * 0.52, 90, k * (1 - pop(lt, cue(s, 4))), AMB)
    L(fr, "AÑOS LUZ POR FUERA", W / 2 + 640, 160, k * (1 - pop(lt, cue(s, 3))), 40, WHITE)
    T(fr, "PRIMER PROBLEMA", W / 2, 130, 90, pop(lt, cue(s, 4)), RED)
    return fr

def sc_pellizco(t, lt, s):
    sf, cr = begin(t, 0.0)
    p = ramp(lt, cue(s, 2), cue(s, 2) + 4.5)
    throat = lerp(130, 0.5, p) if lt < cue(s, 4) else 0.5 + 130 * max(0, math.sin((lt - cue(s, 4)) * 1.1)) * (1 - ramp(lt, cue(s, 4) + 1.5, cue(s, 4) + 2.5))
    funnel(cr, W / 2, H * 0.54, throat, 1.0, 1.0, CYAN if p < 0.9 else RED, 600, 300)
    if lt > cue(s, 2):  # rayo de luz que no llega
        ph = min(1.0, (lt - cue(s, 2)) / 4.0)
        yl = lerp(H * 0.54 - 300, H * 0.54 - 10, ph)
        glow_dot(cr, W / 2 + 40, yl, 60, AMB, 0.9); circle(cr, W / 2 + 40, yl, 8, WHITE)
        if ph >= 1: glow_dot(cr, W / 2, H * 0.54, 160 * (0.6 + 0.4 * math.sin(t * 20)), RED, 0.6)
    fr = finish(sf, 0.5)
    T(fr, "1962 · WHEELER Y FULLER", W / 2, 130, 66, pop(lt, cue(s, 1)) * (1 - pop(lt, cue(s, 2))), AMB)
    T(fr, "NI LA LUZ LLEGA AL OTRO LADO", W / 2, 130, 76, pop(lt, cue(s, 2) + 2.0) * (1 - pop(lt, cue(s, 4))))
    T(fr, "SE CIERRA ANTES DE TU PRIMER PASO", W / 2, 130, 72, pop(lt, cue(s, 4)))
    return fr

def sc_aplasta(t, lt, s):
    sf, cr = begin(t, 0.0)
    cx, cy = W / 2, H * 0.5
    k1 = pop(lt, cue(s, 1))
    # agujero negro central
    glow_dot(cr, cx, cy, 420, (255, 120, 40), 0.5)
    cr.save(); cr.translate(cx, cy); cr.scale(1, 0.3); cr.arc(0, 0, 330, 0, TAU); cr.restore()
    cr.set_line_width(26); cr.set_source_rgba(*rgb(AMB), 0.7); cr.stroke()
    circle(cr, cx, cy, 150, (0, 0, 0))
    sq = ease(min(1, max(0, (lt - cue(s, 1) + 1) / 4)))
    if lt < cue(s, 2):
        cr.save(); cr.translate(lerp(W * 0.2, cx - 140, sq), lerp(H * 0.4, cy, sq)); cr.scale(lerp(1, 0.35, sq), lerp(1, 0.08, sq) if sq > 0.5 else 1)
        astronaut(cr, 0, 0, 0.8, lt * 0.8, 1 - sq * 0.7); cr.restore()
    k2 = pop(lt, cue(s, 2))
    if k2 > 0:  # dos manos (barras) sujetando la puerta
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0, 0, 0, 0.55 * k2); cr.fill()
        wsphere(cr, cx, cy, 230, t, k2)
        for sgn in (-1, 1):
            cr.move_to(cx + sgn * 600, cy); cr.line_to(cx + sgn * 270, cy); cr.set_line_width(18); cr.set_line_cap(1)
            cr.set_source_rgba(*rgb(AMB), k2 * (0.6 + 0.4 * math.sin(t * 6))); cr.stroke()
            cr.move_to(cx + sgn * 300, cy - 40); cr.line_to(cx + sgn * 262, cy); cr.line_to(cx + sgn * 300, cy + 40); cr.stroke()
    fr = finish(sf, 0.5)
    T(fr, "ATRAPADO EN EL CENTRO", W / 2, 140, 80, k1 * (1 - k2), RED)
    T(fr, "HAY QUE SUJETAR LA PUERTA", W / 2, 140, 80, k2 * (1 - pop(lt, cue(s, 3))))
    T(fr, "CON ALGO QUE PESA MENOS QUE NADA", W / 2, 140, 74, pop(lt, cue(s, 3)), AMB)
    return fr

def sc_exotica(t, lt, s):
    sf, cr = begin(t, 0.05)
    c2, c3, c4, c6 = cue(s, 2), cue(s, 3), cue(s, 4), cue(s, 6)
    if lt < c2:  # 1988: Morris y Thorne, plano de un viaje humano
        astronaut(cr, W * 0.3, H * 0.55, 1.0, 0.1)
        funnel(cr, W * 0.66, H * 0.55, 80, 1, 0.9, CYAN, 360, 220, mer=20, rings=9)
    elif lt < c4:  # la gravedad siempre tira hacia dentro
        glow_dot(cr, W / 2, H * 0.55, 260, (100, 160, 255), 0.5)
        dib.earth(cr, W / 2, H * 0.55, 160)
        for i in range(12):
            an = i / 12 * TAU + t * 0.2; ph = ((lt * 0.8 + i * 0.13) % 1.0)
            r0 = lerp(460, 200, ph)
            x0, y0 = W / 2 + math.cos(an) * r0, H * 0.55 + math.sin(an) * r0
            cr.move_to(x0, y0); cr.line_to(x0 - math.cos(an) * 50, y0 - math.sin(an) * 50)
            cr.set_line_width(8); cr.set_line_cap(1); cr.set_source_rgba(*rgb(CYAN), 0.8); cr.stroke()
    else:  # lo contrario: empuja hacia fuera
        k = pop(lt, c4)
        th = 90 + (40 if lt > c6 else 0) * pop(lt, c6, 1.0) + 8 * math.sin(t * 3)
        funnel(cr, W / 2, H * 0.55, th, 1, 1, CYAN, 560, 270)
        for i in range(14):
            an = i / 14 * TAU + t * 0.3; ph = ((lt * 0.8 + i * 0.17) % 1.0)
            r0 = lerp(th + 10, th + 260, ph)
            x0, y0 = W / 2 + math.cos(an) * r0, H * 0.55 + math.sin(an) * r0 * 0.22
            glow_dot(cr, x0, y0, 22, AMB, k * (1 - ph))
        glow_dot(cr, W / 2, H * 0.55, th * 1.6, AMB, 0.45 * k)
    fr = finish(sf, 0.5)
    T(fr, "1988 · MORRIS Y THORNE", W / 2, 140, 72, pop(lt, 0.3) * (1 - pop(lt, cue(s, 1))), AMB)
    T(fr, "¿PODRÍA CRUZARLO UN HUMANO?", W / 2, 140, 76, pop(lt, cue(s, 1)) * (1 - pop(lt, c2)))
    T(fr, "LA GRAVEDAD TIRA HACIA DENTRO", W / 2, 140, 72, pop(lt, c2 + 0.8) * (1 - pop(lt, c4)))
    L(fr, "TODA LA MATERIA QUE CONOCES ATRAE", W / 2, 860, pop(lt, c2) * (1 - pop(lt, c4)), 42, WHITE)
    T(fr, "ALGO QUE EMPUJE", W / 2, 140, 88, pop(lt, c4) * (1 - pop(lt, cue(s, 5))))
    T(fr, "MATERIA EXÓTICA", W / 2, 140, 96, pop(lt, cue(s, 5)), AMB)
    L(fr, "ENERGÍA NEGATIVA: MENOS QUE EL VACÍO", W / 2, 860, pop(lt, cue(s, 5)), 44, CYAN)
    return fr

def sc_casimir(t, lt, s):
    sf, cr = begin(t, 0.0, )
    gap = lerp(260, 180, pop(lt, cue(s, 3), 2.0)) + 4 * math.sin(t * 5) * pop(lt, cue(s, 3))
    cx, cy = W / 2, H * 0.54
    k1 = pop(lt, cue(s, 1))
    # ondas del vacío: muchas fuera, pocas dentro
    cr.set_line_width(3)
    for i in range(16):
        lam = 30 + i * 22
        for side in (-1, 1):
            x0 = cx + side * (gap / 2 + 40); x1 = cx + side * (W / 2)
            cr.move_to(x0, cy - 260 + i * 34)
            for x in np.linspace(x0, x1, 60):
                cr.line_to(x, cy - 260 + i * 34 + 12 * math.sin((x / lam) * TAU + t * 3))
            cr.set_source_rgba(*rgb(CYAN), 0.28 * k1); cr.stroke()
    if lt > cue(s, 2):
        k2 = pop(lt, cue(s, 2))
        for i in range(3):
            y0 = cy - 160 + i * 160
            cr.move_to(cx - gap / 2 + 30, y0)
            for x in np.linspace(cx - gap / 2 + 30, cx + gap / 2 - 30, 30):
                cr.line_to(x, y0 + 16 * math.sin((x - cx + gap / 2 - 30) / (gap - 60) * math.pi * (i + 1)) * math.sin(t * 3))
            cr.set_source_rgba(*rgb(AMB), 0.9 * k2); cr.stroke()
    for side in (-1, 1):
        x = cx + side * gap / 2
        cr.rectangle(x - 20, cy - 300, 40, 600); cr.set_source(vgrad(cr, cy - 300, cy + 300, (210, 214, 224), (100, 106, 120))); cr.fill()
    if lt > cue(s, 3):
        k3 = pop(lt, cue(s, 3))
        for side in (-1, 1):
            x = cx + side * (gap / 2 + 150)
            cr.move_to(x, cy); cr.line_to(x - side * 90, cy); cr.set_line_width(14); cr.set_source_rgba(*rgb(AMB), k3); cr.stroke()
            cr.move_to(x - side * 80, cy - 30); cr.line_to(x - side * 110, cy); cr.line_to(x - side * 80, cy + 30); cr.stroke()
    fr = finish(sf, 0.45)
    T(fr, "LA ENERGÍA NEGATIVA EXISTE", W / 2, 130, 80, pop(lt, 0.3) * (1 - pop(lt, cue(s, 2))), AMB)
    T(fr, "ENERGÍA < 0", cx, 130, 96, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 4))), AMB)
    T(fr, "1948 · CASIMIR LO PREDICE", W / 2, 130, 70, pop(lt, cue(s, 4)) * (1 - pop(lt, cue(s, 5))))
    T(fr, "1997 · LAMOREAUX LO MIDE", W / 2, 130, 70, pop(lt, cue(s, 5)))
    L(fr, "LA TEORÍA ACIERTA CON UN MARGEN DEL 5 %", W / 2, 920 - 60, pop(lt, cue(s, 5) + 2.5), 42, CYAN)
    return fr

def sc_banda(t, lt, s):
    sf, cr = begin(t, 0.05)
    open_ = pop(lt, cue(s, 4), 1.5)
    r = lerp(250, 300, open_)
    wsphere(cr, W / 2, H * 0.52, r, t, inner_rot=t * 0.05, band=pop(lt, cue(s, 1)) * (1 - 0.6 * open_))
    if lt > cue(s, 5):
        k = pop(lt, cue(s, 5), 1.5)
        astronaut(cr, lerp(W * 0.15, W * 0.36, k), H * 0.62, lerp(1.0, 0.55, k), 0.4)
    fr = finish(sf, 0.5)
    T(fr, "¿CUÁNTA HACE FALTA?", W / 2, 130, 82, pop(lt, 0.3) * (1 - pop(lt, cue(s, 1))))
    T(fr, "SOLO EN FRANJAS FINÍSIMAS", W / 2, 130, 76, pop(lt, cue(s, 1)) * (1 - pop(lt, cue(s, 2))), AMB)
    T(fr, "¿MUY IMPROBABLE?", W * 0.25, 130, 70, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 4))), WHITE, ARCH, 700)
    T(fr, "VISSER: BASTARÍA CON POCA", W * 0.73, 130, 62, pop(lt, cue(s, 3)) * (1 - pop(lt, cue(s, 4))), CYAN, ARCH, 800)
    T(fr, "NADIE SABE QUIÉN TIENE RAZÓN", W / 2, 130, 72, pop(lt, cue(s, 4)) * (1 - pop(lt, cue(s, 5))))
    T(fr, "LA PUERTA ESTÁ ABIERTA", W / 2, 130, 90, pop(lt, cue(s, 5)), AMB)
    return fr

def sc_viaje(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 3, 10), (10, 8, 30))
    cx, cy = W / 2, H * 0.5
    for i in range(14):  # anillos del túnel
        ph = ((lt * 0.25 + i / 14) % 1.0)
        rr = 30 + ph ** 2.2 * 1400
        cr.arc(cx, cy, rr, 0, TAU); cr.set_line_width(2 + 8 * ph); cr.set_source_rgba(*rgb(CYAN if i % 2 else VIO), 0.5 * ph); cr.stroke()
    warp_lines(cr, lt, cx, cy, 70, 0.4, WHITE, 0.6)
    wsphere(cr, cx, cy, 90 + lt * 4, t, inner_rot=t * 0.1)
    fr = to_bgr(s_); fr = glow(fr, 0.6)
    T(fr, "3 CONDICIONES PARA UN VIAJE HUMANO", W / 2, 140, 64, pop(lt, 0.3) * (1 - pop(lt, cue(s, 1))))
    items = ("ACELERACIÓN ≤ 1 g", "TIRÓN ≤ 1 g", "VIAJE ≤ 1 AÑO")
    for i, it in enumerate(items):
        k = pop(lt, cue(s, i + 1))
        x = (W * 0.2, W * 0.5, W * 0.8)[i]
        T(fr, it, x, 860, 50, k, AMB if i == 2 else WHITE, ARCH, 560)
    T(fr, "UN ATAJO DE MILLONES DE AÑOS LUZ", W / 2, 140, 64, pop(lt, cue(s, 4)), CYAN)
    return fr

def sc_cruce(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 2, 8), (6, 6, 18))
    g = ease(lt / max(cue(s, 3), 1))
    wsphere(cr, W / 2, H / 2, lerp(300, 1400, g), t * 0.3, inner_rot=t * 0.03)
    if lt > cue(s, 3):
        k = pop(lt, cue(s, 3), 1.0)
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0, 0, 0, 0.5 * k); cr.fill()
        # tu sistema solar, encogido dentro de otra bola de cristal
        bx, by, R = W * 0.5, H * 0.55, 210 * k
        glow_dot(cr, bx, by, R * 1.8, CYAN, 0.35 * k)
        cr.arc(bx, by, R, 0, TAU); cr.set_source(radial(cr, bx, by, R, [(0, (16, 14, 40), k), (0.85, (6, 6, 20), k), (1, (0, 0, 0), k)])); cr.fill()
        cr.save(); cr.arc(bx, by, R, 0, TAU); cr.clip()
        glow_dot(cr, bx - 60, by - 10, 110, (255, 220, 120), k); circle(cr, bx - 60, by - 10, 30, (255, 236, 180), k)
        dib.earth(cr, bx + 70, by + 50, 20, t, a=k)
        saturn(cr, bx + 40, by - 100, 26, k)
        cr.restore()
        cr.arc(bx, by, R * 1.015, 0, TAU); cr.set_line_width(4); cr.set_source_rgba(1, 1, 1, 0.9 * k); cr.stroke()
    fr = to_bgr(s_); fr = glow(fr, 0.5)
    T(fr, "SIN ESPAGUETIS. SOLO SILENCIO", W / 2, 140, 74, pop(lt, 0.3) * (1 - pop(lt, cue(s, 2))))
    T(fr, "TODO LO QUE CONOCES", W / 2, 140, 84, pop(lt, cue(s, 4)), AMB)
    return fr

def sc_salida(t, lt, s):
    sf, cr = begin(t, 0.05)
    wsphere(cr, W * 0.22, H * 0.55, 210, t, inner_rot=t * 0.05)
    # estación espacial
    sx, sy = W * 0.66, H * 0.48
    cr.save(); cr.translate(sx, sy); cr.rotate(math.sin(t * 0.2) * 0.05)
    for dx in (-330, 330):
        cr.rectangle(dx - 120, -40, 240, 80); cr.set_source_rgba(*rgb((40, 70, 140)), 1); cr.fill()
        for k in range(6): cr.rectangle(dx - 120 + k * 40, -40, 2, 80); cr.set_source_rgba(1, 1, 1, 0.3); cr.fill()
    cr.rectangle(-210, -8, 420, 16); cr.set_source_rgba(0.7, 0.7, 0.75, 1); cr.fill()
    rrect(cr, -110, -70, 220, 140, 30); cr.set_source(vgrad(cr, -70, 70, (230, 232, 238), (120, 124, 136))); cr.fill()
    cr.restore()
    astronaut(cr, W * 0.42, H * 0.6, 0.7, -0.3)
    fr = finish(sf, 0.4)
    rrect_y = 250
    k = pop(lt, cue(s, 2))
    if k > 0:
        fr2 = fr
        bad = pop(lt, cue(s, 3))
        T(fr2, "FECHA DE LA ESTACIÓN", W * 0.66, rrect_y - 70, 40, k, CYAN, MONT, 900, 1.0, None, 5, 800)
        txt = "HOY" if bad < 0.5 else "HACE 1 AÑO"
        T(fr2, txt, W * 0.66, rrect_y + 30, 110, k * (1 if bad < 0.5 else 0.8 + 0.2 * math.sin(t * 14)), WHITE if bad < 0.5 else RED)
    T(fr, "Y SALES", W / 2, 140, 96, pop(lt, 0.2) * (1 - pop(lt, cue(s, 2))))
    return fr

def sc_nave(t, lt, s):
    sf, cr = begin(t, 0.0)
    v = pop(lt, cue(s, 2), 2.0)
    warp_lines(cr, lt, W * 0.85, H * 0.5, int(30 + 90 * v), 0.3 + 1.2 * v, WHITE, 0.3 + 0.6 * v)
    x = lerp(W * 0.42, W * 0.62, ease(lt / 22)) + 8 * math.sin(t * 6) * v
    # remolque con la boca
    cr.move_to(x - 140, H * 0.52); cr.line_to(x - 330, H * 0.52); cr.set_line_width(6); cr.set_source_rgba(0.8, 0.8, 0.85, 1); cr.stroke()
    wsphere(cr, x - 420, H * 0.52, 100, t, inner_rot=t * 0.1)
    ship(cr, x + 40, H * 0.52, 1.2, 1.0, 0.4 + 0.8 * v)
    fr = finish(sf, 0.5)
    T(fr, "EL GIRO", W / 2, 140, 100, pop(lt, 0.2) * (1 - pop(lt, cue(s, 1))), AMB)
    T(fr, "ESTA BOCA HA VIAJADO", W / 2, 140, 84, pop(lt, cue(s, 1)) * (1 - pop(lt, cue(s, 2))))
    T(fr, "CASI A LA VELOCIDAD DE LA LUZ", W / 2, 140, 76, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 4))), CYAN)
    T(fr, "99 % DE LA LUZ", W / 2, 140, 90, pop(lt, cue(s, 4)), AMB)
    L(fr, "1 AÑO A BORDO = UNOS 7 AÑOS EN CASA", W / 2, 860, pop(lt, cue(s, 4) + 1.0), 48, WHITE)
    return fr

def sc_relojes(t, lt, s):
    sf, cr = begin(t, 0.0)
    clock(cr, W * 0.3, H * 0.52, 200, lt * 2.4, CYAN)
    clock(cr, W * 0.7, H * 0.52, 200, lt * 2.4 * 0.14, AMB)
    if lt > cue(s, 2):  # túnel entre las dos bocas
        k = pop(lt, cue(s, 2), 1.0)
        cr.move_to(W * 0.3 + 210, H * 0.52); cr.curve_to(W * 0.45, H * 0.85, W * 0.55, H * 0.85, W * 0.7 - 210, H * 0.52)
        cr.set_line_width(26); cr.set_source_rgba(*rgb(VIO), 0.6 * k); cr.stroke()
    fr = finish(sf, 0.4)
    L(fr, "LA BOCA QUE SE QUEDÓ", W * 0.3, 270, pop(lt, 0.3), 44, CYAN)
    L(fr, "LA BOCA QUE VIAJÓ", W * 0.7, 270, pop(lt, 0.3), 44, AMB)
    T(fr, "PARADOJA DE LOS GEMELOS", W / 2, 110, 70, pop(lt, 0.3) * (1 - pop(lt, cue(s, 2))))
    T(fr, "POR DENTRO: MISMA HORA", W / 2, 110, 72, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 3))))
    T(fr, "POR FUERA: 1 AÑO DE DIFERENCIA", W / 2, 110, 72, pop(lt, cue(s, 3)), AMB)
    return fr

def sc_antes(t, lt, s):
    sf, cr = begin(t, 0.05)
    xa, xb, y = W * 0.25, W * 0.75, H * 0.5
    wsphere(cr, xa, y, 170, t, inner_rot=t * 0.05)
    wsphere(cr, xb, y, 170, t + 3, inner_rot=-t * 0.05)
    ph = ((lt - 0.5) / 3.2) % 1.0
    cr.move_to(xa, y - 190); cr.curve_to(W * 0.4, y - 420, W * 0.6, y - 420, xb, y - 190)
    cr.set_line_width(6); cr.set_dash([16, 12]); cr.set_source_rgba(1, 1, 1, 0.5); cr.stroke(); cr.set_dash([])
    bx = lerp(xa, xb, ph); by = y - 190 - math.sin(ph * math.pi) * 175
    glow_dot(cr, bx, by, 50, AMB, 0.9); circle(cr, bx, by, 10, WHITE)
    if lt > cue(s, 3):  # línea temporal con suelo
        k = pop(lt, cue(s, 3))
        yy = H * 0.86 - 60
        cr.move_to(W * 0.15, yy); cr.line_to(W * 0.85, yy); cr.set_line_width(6); cr.set_source_rgba(*rgb(CYAN), k); cr.stroke()
        cr.rectangle(W * 0.33 - 6, yy - 40, 12, 80); cr.set_source_rgba(*rgb(RED), k); cr.fill()
    fr = finish(sf, 0.45)
    L(fr, "PRESENTE", xa, y + 240, pop(lt, 0.3), 46, CYAN)
    L(fr, "PASADO (−1 AÑO)", xb, y + 240, pop(lt, 0.3), 46, AMB)
    T(fr, "1988 · MORRIS, THORNE Y YURTSEVER", W / 2, 120, 60, pop(lt, cue(s, 1)) * (1 - pop(lt, cue(s, 2))), AMB)
    T(fr, "UNA MÁQUINA DEL TIEMPO", W / 2, 120, 88, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 3))))
    T(fr, "NO VA MÁS ATRÁS DE SU FABRICACIÓN", W / 2, 120, 68, pop(lt, cue(s, 3)) * (1 - pop(lt, cue(s, 4))))
    T(fr, "HOY NO HAY NINGUNA", W / 2, 120, 84, pop(lt, cue(s, 4)), AMB)
    return fr

def sc_paradoja(t, lt, s):
    sf, cr = begin(t, 0.03)
    wsphere(cr, W / 2, H * 0.48, 200, t, inner_rot=t * 0.05)
    k2 = pop(lt, cue(s, 2), 1.0)
    astronaut(cr, W * 0.2 + 60 * k2, H * 0.58, 0.9, 0.05)
    if k2 > 0: astronaut(cr, W * 0.8 - 60 * k2, H * 0.58, 0.9, -0.05, k2, CYAN, True)
    fr = finish(sf, 0.45)
    T(fr, "1 AÑO DE VENTAJA", W / 2, 130, 84, pop(lt, 0.2) * (1 - pop(lt, cue(s, 2))), AMB)
    T(fr, "TÚ", W / 2, 130, 150, pop(lt, cue(s, 3)) * (1 - pop(lt, cue(s, 4))), AMB)
    T(fr, "¿Y SI LE CIERRAS EL PASO?", W / 2, 130, 80, pop(lt, cue(s, 4)) * (1 - pop(lt, cue(s, 6))))
    T(fr, "LA PARADOJA DEL ABUELO… CONTIGO", W / 2, 140, 60, pop(lt, cue(s, 6)), CYAN, ARCH, 1700)
    return fr

def sc_bucle(t, lt, s):
    sf, cr = begin(t, 0.0)
    xa, xb, y = W * 0.3, W * 0.7, H * 0.55
    grow = ramp(lt, cue(s, 3), cue(s, 6))
    boom = pop(lt, cue(s, 6) + 0.6, 0.6)
    wsphere(cr, xa, y, 150, t, 1 - boom * 0.8)
    wsphere(cr, xb, y, 150, t + 2, 1 - boom * 0.8)
    n = int(6 + 120 * grow)
    for i in range(n):
        ph = (lt * (0.3 + 0.002 * i) + i * 0.0137) % 1.0
        an = ph * TAU
        px = W / 2 + math.cos(an) * (xb - xa) / 2 * (1 + 0.15 * math.sin(i))
        py = y + math.sin(an) * 230 * (1 + 0.2 * math.cos(i * 1.7))
        circle(cr, px, py, 3 + 3 * grow, AMB if i % 3 else WHITE, 0.4 + 0.6 * grow)
    for x in (xa, xb):
        glow_dot(cr, x, y, 180 + 500 * grow ** 2, (255, 200, 120), 0.3 + 0.6 * grow)
    if boom > 0:
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(1, 0.95, 0.85, boom * (1 - pop(lt, cue(s, 6) + 1.4, 1.5)) * 0.9); cr.fill()
    fr = finish(sf, 0.5)
    T(fr, "1992 · STEPHEN HAWKING", W / 2, 130, 72, pop(lt, cue(s, 1)) * (1 - pop(lt, cue(s, 2))), AMB)
    T(fr, "EL VACÍO NUNCA ESTÁ QUIETO", W / 2, 130, 76, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 3))))
    T(fr, "DAN LA VUELTA… Y OTRA… Y OTRA", W / 2, 130, 72, pop(lt, cue(s, 3)) * (1 - pop(lt, cue(s, 5))))
    T(fr, "ENERGÍA → ∞", W / 2, 130, 110, pop(lt, cue(s, 5)) * (1 - boom), RED)
    T(fr, "SE DESTRUYE A SÍ MISMO", W / 2, 130, 90, pop(lt, cue(s, 6) + 1.2), AMB)
    return fr

def sc_hawking(t, lt, s):
    sf, cr = begin(t, 0.05)
    k1 = pop(lt, cue(s, 1))
    if k1 > 0 and lt < cue(s, 3):  # sillas vacías: nadie del futuro
        for r_ in range(3):
            for c in range(9):
                x = W * 0.14 + c * 190 + r_ * 40; yy = H * 0.5 + r_ * 120
                cr.rectangle(x - 40, yy, 80, 14); cr.rectangle(x - 40, yy - 70, 12, 84); cr.rectangle(x + 28, yy, 12, 60); cr.rectangle(x - 40, yy, 12, 60)
                cr.set_source_rgba(*rgb(CYAN), 0.6 * k1); cr.fill()
    if lt > cue(s, 3):
        k = pop(lt, cue(s, 3))
        cx, cy = W / 2, H * 0.58
        glow_dot(cr, cx - 200, cy, 200, VIO, 0.6 * k); glow_dot(cr, cx + 200, cy, 200, AMB, 0.6 * k)
        cr.arc(cx - 200, cy, 150, 0, TAU); cr.set_line_width(6); cr.set_source_rgba(*rgb(VIO), k); cr.stroke()
        cr.arc(cx + 200, cy, 150, 0, TAU); cr.set_source_rgba(*rgb(AMB), k); cr.stroke()
    fr = finish(sf, 0.4)
    T(fr, "PROTECCIÓN DE LA CRONOLOGÍA", W / 2, 140, 80, pop(lt, 0.2) * (1 - pop(lt, cue(s, 1))), AMB)
    T(fr, "NINGÚN TURISTA DEL FUTURO", W / 2, 140, 80, k1 * (1 - pop(lt, cue(s, 2))))
    T(fr, "UN UNIVERSO SEGURO PARA LOS HISTORIADORES", W / 2, 140, 62, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 3))), CYAN)
    T(fr, "NO ESTÁ DEMOSTRADO", W / 2, 140, 90, pop(lt, cue(s, 3)) * (1 - pop(lt, cue(s, 4))), RED)
    L(fr, "RELATIVIDAD", W / 2 - 200, H * 0.58, pop(lt, cue(s, 3)), 36, WHITE)
    L(fr, "CUÁNTICA", W / 2 + 200, H * 0.58, pop(lt, cue(s, 3)), 36, WHITE)
    T(fr, "NADIE LAS HA UNIDO", W / 2, 140, 84, pop(lt, cue(s, 4)), AMB)
    return fr

def sc_erepr(t, lt, s):
    sf, cr = begin(t, 0.05)
    xa, xb, y = W * 0.18, W * 0.82, H * 0.52
    k1 = pop(lt, cue(s, 1))
    for x, c in ((xa, CYAN), (xb, AMB)):
        glow_dot(cr, x, y, 90, c, 0.8); circle(cr, x, y, 22, WHITE)
        an = t * 3 * (1 if x == xa else -1)
        cr.move_to(x, y); cr.line_to(x, y - 70); cr.set_line_width(6); cr.set_source_rgba(1, 1, 1, 0.9); cr.stroke()
    if k1 > 0:
        cr.move_to(xa, y)
        for i, x in enumerate(np.linspace(xa, xb, 80)):
            cr.line_to(x, y + 30 * math.sin(x / 90 + t * 3) * math.sin((x - xa) / (xb - xa) * math.pi))
        cr.set_line_width(10); cr.set_source_rgba(*rgb(VIO), 0.85 * k1); cr.stroke()
    k2 = pop(lt, cue(s, 2))
    if k2 > 0:
        rng = np.random.default_rng(3)
        for i in range(40):
            x0, y0 = rng.random() * W, rng.random() * H * 0.8 + 100; x1, y1 = x0 + rng.normal() * 200, y0 + rng.normal() * 120
            cr.move_to(x0, y0); cr.line_to(x1, y1); cr.set_line_width(2); cr.set_source_rgba(*rgb(VIO), 0.5 * k2); cr.stroke()
            circle(cr, x0, y0, 4, CYAN, k2); circle(cr, x1, y1, 4, AMB, k2)
    fr = finish(sf, 0.5)
    T(fr, "UNA ÚLTIMA PISTA", W / 2, 140, 88, pop(lt, 0.2) * (1 - pop(lt, cue(s, 1))), AMB)
    T(fr, "ER = EPR · 2013", W / 2, 140, 88, k1 * (1 - pop(lt, cue(s, 2))), CYAN)
    L(fr, "MALDACENA Y SUSSKIND", W / 2, 860, k1 * (1 - pop(lt, cue(s, 2))), 44, WHITE)
    T(fr, "¿AGUJEROS DE GUSANO POR TODAS PARTES?", W / 2, 140, 66, k2)
    return fr

def sc_final(t, lt, s):
    sf, cr = begin(t, 0.05)
    z = lerp(1.0, 1.2, ease(lt / 26))
    wsphere(cr, W / 2, H * 0.52, 260 * z, t, inner_rot=t * 0.05)
    astronaut(cr, W * 0.24, H * 0.6 + 16 * math.sin(t * 0.7), 0.9, 0.25)
    k4 = pop(lt, cue(s, 4))
    if k4 > 0:
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0, 0, 0, 0.55 * k4); cr.fill()
        warp_lines(cr, lt, W / 2, H / 2, 90, 0.8, WHITE, k4)
    fr = finish(sf, 0.5)
    T(fr, "¿PUEDES SALIR ANTES DE ENTRAR?", W / 2, 140, 76, pop(lt, 0.2) * (1 - pop(lt, cue(s, 1))))
    T(fr, "LAS ECUACIONES: SÍ", W * 0.3, 140, 66, pop(lt, cue(s, 1)) * (1 - pop(lt, cue(s, 3))), CYAN, ARCH, 800)
    T(fr, "EL UNIVERSO: QUIZÁ NO", W * 0.72, 140, 66, pop(lt, cue(s, 2)) * (1 - pop(lt, cue(s, 3))), AMB, ARCH, 800)
    T(fr, "…Y NOS LO CUENTE AYER", W / 2, 140, 84, pop(lt, cue(s, 3) + 2.5) * (1 - k4), AMB)
    T(fr, "PRÓXIMO EPISODIO · SIM 09", W / 2, 640, 56, k4, CYAN)
    T(fr, "¿Y SI VIAJARAS A LA VELOCIDAD DE LA LUZ?", W / 2, 760, 60, pop(lt, cue(s, 5)), WHITE, ARCH, 1800)
    return fr
