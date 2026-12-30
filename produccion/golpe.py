"""Kit de dibujo de GOLPE MAESTRO: caricatura 2D de trazo grueso, mapas tácticos vintage y efectos de cómic.
Todo se dibuja en un lienzo cairo de 1080×1920 (1920×1080 con FORMAT=16:9). Los muñecos tienen los pies en (x,y) y miden ~560 px con s=1."""
import os, json, math, shutil, subprocess, functools
HERE = os.path.dirname(os.path.abspath(__file__))
_fd = os.path.expanduser("~/.fonts"); os.makedirs(_fd, exist_ok=True)
_new = [f for f in os.listdir(HERE + "/fuentes") if not os.path.exists(f"{_fd}/{f}")]
for _f in _new: shutil.copy(f"{HERE}/fuentes/{_f}", _fd)
if _new: subprocess.run(["fc-cache", "-f", _fd])
import numpy as np, cairocffi as cairo

# FORMAT=16:9 → lienzo horizontal de 1920×1080 para los vídeos largos (largo_golpe.py)
W, H, FPS = (1920, 1080, 30) if os.environ.get("FORMAT") == "16:9" else (1080, 1920, 30)
CX, CY = W / 2, (540 if W > H else 760)   # centro visual del plano
# paleta de marca
INK = (11, 13, 18); NAVY = (31, 58, 95); GOLD = (227, 169, 59); RED = (209, 52, 63); BONE = (237, 227, 209)
TEAL = (94, 134, 138); OLIVE = (122, 128, 84); BRICK = (160, 84, 62); SAND = (214, 188, 142); WOOD = (122, 78, 48)
SKIN = (240, 200, 160); SKIN2 = (222, 172, 128); WHITE = (250, 246, 236); GREY = (120, 124, 130)

def clamp(x, a=0.0, b=1.0): return min(max(x, a), b)
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def ramp(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, x): return a + (b - a) * x
def back(x):  # entrada con rebote
    x = clamp(x); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def col(cr, c, a=1.0): cr.set_source_rgba(c[0] / 255, c[1] / 255, c[2] / 255, a)
def dark(c, f=.75): return tuple(int(v * f) for v in c)
def light(c, f=.3): return tuple(int(v + (255 - v) * f) for v in c)

class at:
    """with at(cr, x, y, s, rot): … dibuja en coordenadas locales (s negativo en sx = espejo)."""
    def __init__(self, cr, x=0, y=0, s=1.0, rot=0.0, sx=None, sy=None): self.cr = cr; self.a = (x, y, s, rot, sx, sy)
    def __enter__(self):
        x, y, s, r, sx, sy = self.a; self.cr.save(); self.cr.translate(x, y); self.cr.rotate(r)
        self.cr.scale((sx if sx is not None else s) or 1e-4, (sy if sy is not None else abs(s)) or 1e-4); return self.cr
    def __exit__(self, *e): self.cr.restore()

def ink(cr, c=None, w=8, keep=False, a=1.0):
    """Rellena el trazado actual y le pone contorno de tinta."""
    cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if c is not None: col(cr, c, a); cr.fill_preserve()
    if w: col(cr, INK); cr.set_line_width(w); cr.stroke_preserve()
    if not keep: cr.new_path()
def poly(cr, pts, close=True):
    cr.move_to(*pts[0]); [cr.line_to(*p) for p in pts[1:]]
    if close: cr.close_path()
def ell(cr, x, y, rx, ry, a0=0, a1=6.2832):
    cr.save(); cr.translate(x, y); cr.scale(max(rx, .01), max(ry, .01)); cr.new_sub_path(); cr.arc(0, 0, 1, a0, a1); cr.restore()
def rr(cr, x, y, w, h, r=16):
    r = min(r, w / 2, h / 2); cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -1.5708, 0); cr.arc(x + w - r, y + h - r, r, 0, 1.5708)
    cr.arc(x + r, y + h - r, r, 1.5708, 3.1416); cr.arc(x + r, y + r, r, 3.1416, 4.7124); cr.close_path()
def line(cr, pts, w=8, c=INK, dash=None, dashoff=0):
    poly(cr, pts, False); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    cr.set_dash(dash or [], dashoff); col(cr, c); cr.set_line_width(w); cr.stroke(); cr.set_dash([])

# ---------- texto ----------
def text(cr, s, x, y, size, font="Anton", c=WHITE, stroke=0, sc=INK, rot=0.0, scale=1.0, align=.5, maxw=None, a=1.0):
    """Texto centrado en (x,y) (varias líneas con \\n). maxw encoge el tamaño para que quepa."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(scale or 1e-4, scale or 1e-4)
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(size)
    ls = s.split("\n"); ws = [cr.text_extents(l)[4] for l in ls]
    if maxw and max(ws) > maxw: k = maxw / max(ws); size *= k; ws = [w * k for w in ws]; cr.set_font_size(size)
    lh = size * 1.12
    cap = cr.text_extents("H")[3]
    for i, (l, w) in enumerate(zip(ls, ws)):
        cr.move_to(-w * align, cap / 2 + (i - (len(ls) - 1) / 2) * lh); cr.text_path(l)
    if stroke: cr.set_line_join(cairo.LINE_JOIN_ROUND); col(cr, sc, a); cr.set_line_width(stroke * 2); cr.stroke_preserve()
    col(cr, c, a); cr.fill(); cr.restore(); return max(ws), size

def boom(cr, s, x, y, size=150, t=1.0, c=GOLD, c2=RED, rot=-.12, n=13):
    """Onomatopeya con estallido. t = segundos desde que aparece."""
    k = back(t / .16)
    if t < 0: return
    with at(cr, x, y, k * (1 + .02 * math.sin(t * 24)), rot):
        cr.select_font_face("Bangers"); cr.set_font_size(size); w = cr.text_extents(s)[4] / 2 + size * .55; h = size * .95
        for kk, cc in ((1.16, c2), (.95, c)):
            pts = []
            for i in range(n * 2):
                an = i * math.pi / n; r = kk * (1.18 if i % 2 == 0 else .86); pts.append((math.cos(an) * w * r, math.sin(an) * h * r))
            poly(cr, pts); ink(cr, cc, 9)
        text(cr, s, 0, 0, size, "Bangers", WHITE, 9)
def stamp(cr, s, x, y, size=120, t=1.0, c=RED, rot=-.16):
    """Sello de tinta que cae de golpe."""
    if t < 0: return
    k = lerp(2.6, 1, ease(t / .12)); a = clamp(t / .08)
    with at(cr, x, y, k, rot):
        cr.select_font_face("Anton"); cr.set_font_size(size); w = cr.text_extents(s)[4]
        rr(cr, -w / 2 - 44, -size * .72, w + 88, size * 1.44, 14); col(cr, BONE, .92 * a); cr.fill_preserve(); col(cr, c, a); cr.set_line_width(14); cr.stroke()
        rr(cr, -w / 2 - 26, -size * .57, w + 52, size * 1.14, 8); cr.set_line_width(5); cr.stroke()
        text(cr, s, 0, 0, size, "Anton", c, a=a)
def plate(cr, s, x, y, size=76, t=1.0, c=BONE, tc=INK, rot=-.03):
    """Rótulo de fecha, lugar o nombre."""
    if t < 0: return
    with at(cr, x, y, back(t / .2), rot):
        cr.select_font_face("Anton"); cr.set_font_size(size); w = max(cr.text_extents(l)[4] for l in s.split("\n")); n = s.count("\n") + 1; h = size * (1.12 * n + .45)
        cr.rectangle(-w / 2 - 34 + 10, -h / 2 + 12, w + 68, h); col(cr, INK, .55); cr.fill()
        cr.rectangle(-w / 2 - 34, -h / 2, w + 68, h); ink(cr, c, 8)
        cr.rectangle(-w / 2 - 34, -h / 2, 14, h); ink(cr, RED, 4); text(cr, s, 6, 0, size, "Anton", tc)
def bubble(cr, s, x, y, size=70, t=1.0, tail=(-60, 150), think=False, c=WHITE):
    """Bocadillo (think=True: de pensamiento). tail = punta relativa al centro."""
    if t < 0: return
    with at(cr, x, y, back(t / .18)):
        cr.select_font_face("Bangers"); cr.set_font_size(size); w = max(cr.text_extents(l)[4] for l in s.split("\n")) / 2 + 55; h = size * .62 * (s.count("\n") + 1) + 42
        if think:
            for i in range(3): ell(cr, tail[0] * (.62 + .2 * i), tail[1] * (.62 + .2 * i), 26 - 7 * i, 22 - 6 * i); ink(cr, c, 7)
            for p in (0, 1):
                for i in range(12):
                    an = i * math.pi / 6; ell(cr, math.cos(an) * w * .82, math.sin(an) * h * .74, w * .3, h * .42); ink(cr, c, 14) if p == 0 else (col(cr, c), cr.fill())
            ell(cr, 0, 0, w * .9, h * .85); col(cr, c); cr.fill()
        else:
            ell(cr, 0, 0, w * 1.12, h * 1.05); ink(cr, c, 18); poly(cr, [(-30 + tail[0] * .3, h * .7 * np.sign(tail[1])), tail, (30 + tail[0] * .3, h * .7 * np.sign(tail[1]))]); ink(cr, c, 9)
            ell(cr, 0, 0, w * 1.12, h * 1.05); col(cr, c); cr.fill()
        text(cr, s, 0, 0, size, "Bangers", INK)

# ---------- fondos ----------
def bg(cr, c): cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, c); cr.fill()
def rays(cr, c1, c2, t=0, x=CX, y=CY, n=14):
    bg(cr, c1); col(cr, c2)
    for i in range(n):
        a = i * 6.2832 / n + t * .25; b = a + 3.1416 / n
        poly(cr, [(x, y), (x + 2600 * math.cos(a), y + 2600 * math.sin(a)), (x + 2600 * math.cos(b), y + 2600 * math.sin(b))]); cr.fill()
def dots(cr, c=INK, a=.12, y0=1000, y1=1920, step=34):
    """Trama de puntos de cómic que crece hacia abajo."""
    col(cr, c, a); j = 0; y = y0
    while y < y1:
        r = step * .48 * (y - y0) / (y1 - y0)
        for i in range(-1, int(W / step) + 2): cr.new_sub_path(); cr.arc(i * step + (j % 2) * step / 2, y, r, 0, 6.2832)
        y += step * .86; j += 1
    cr.fill()
def room(cr, wall=TEAL, floor=WOOD, y=1230, stripes=True, zoc=True):
    """Habitación: papel pintado a rayas, zócalo y suelo de tablas. y = línea del suelo."""
    bg(cr, wall)
    if stripes:
        col(cr, dark(wall, .9))
        for i in range(-2, int(W / 120) + 3): cr.rectangle(i * 120, -H, 58, y + H)
        cr.fill()
    cr.rectangle(-W, y, 3 * W, 2 * H); ink(cr, floor, 8)
    if zoc: cr.rectangle(-W, y - 46, 3 * W, 46); ink(cr, dark(wall, .62), 7)
    for i in range(1, 7): yy = y + 26 * i * (1 + i * .28); line(cr, [(-W, yy), (2 * W, yy)], 4, dark(floor, .72))
def speed(cr, t, c=WHITE, x=CX, y=CY, r0=520, n=46, a=.75):
    """Líneas de acción radiales."""
    rng = np.random.default_rng(int(t * 14)); col(cr, c, a)
    for i in range(n):
        an = rng.random() * 6.283; r = r0 * (1 + .5 * rng.random()); w = .012 + .02 * rng.random()
        poly(cr, [(x + r * math.cos(an), y + r * 1.25 * math.sin(an)), (x + 2400 * math.cos(an - w), y + 2400 * math.sin(an - w)), (x + 2400 * math.cos(an + w), y + 2400 * math.sin(an + w))])
    cr.fill()
def spot(cr, x, y, rx, ry, a=.72):
    """Foco: oscurece todo menos una elipse."""
    cr.save(); cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.rectangle(-W, -H, 3 * W, 3 * H); ell(cr, x, y, rx, ry); col(cr, INK, a); cr.fill(); cr.restore()
def table(cr, x, y, w=640, h=300, c=WOOD, cloth=None):
    """Mesa; (x,y) = centro del borde superior."""
    for dx in (-w / 2 + 40, w / 2 - 40): cr.rectangle(x + dx - 18, y + 20, 36, h); ink(cr, dark(c, .8), 8)
    if cloth:
        pts = [(x - w / 2 - 12, y)] + [(x - w / 2 - 12 + (w + 24) * i / 12, y + 92 + (26 if i % 2 else 0)) for i in range(13)] + [(x + w / 2 + 12, y)]
        poly(cr, pts); ink(cr, cloth, 8)
    rr(cr, x - w / 2 - 20, y - 18, w + 40, 38, 10); ink(cr, cloth and light(cloth, .2) or c, 8)
def frame(cr, x, y, w, h, c=GOLD, fill=OLIVE, wd=26, rot=0.0):
    with at(cr, x, y, 1, rot):
        cr.rectangle(-w / 2 - wd, -h / 2 - wd, w + 2 * wd, h + 2 * wd); ink(cr, c, 8); cr.rectangle(-w / 2, -h / 2, w, h); ink(cr, fill, 6)

# ---------- la Mona Lisa ----------
def mona(cr, x, y, s=1.0, rot=0.0, look=(0, 0), expr="sonrisa", marco=True, gafas=False, blink=False):
    """Cuadro de 300×420 centrado en (x,y). expr: sonrisa, susto, guiño, feliz."""
    with at(cr, x, y, s, rot):
        if marco:
            rr(cr, -186, -246, 372, 492, 12); ink(cr, GOLD, 9); rr(cr, -168, -228, 336, 456, 6); ink(cr, dark(GOLD, .8), 5)
            for sx in (-1, 1):
                for sy in (-1, 1): ell(cr, sx * 172, sy * 232, 22, 22); ink(cr, light(GOLD, .25), 6)
        cr.save(); cr.rectangle(-150, -210, 300, 420); ink(cr, (150, 164, 120), 7, True); cr.clip()
        cr.rectangle(-150, -210, 300, 190); col(cr, (176, 188, 160)); cr.fill()
        for pts, c in (([(-150, -60), (-110, -130), (-70, -70), (-40, -100), (0, -40), (0, 60), (-150, 60)], (110, 134, 116)), ([(150, -50), (110, -140), (70, -80), (30, -40), (30, 60), (150, 60)], (120, 140, 118))): poly(cr, pts); col(cr, c); cr.fill()
        line(cr, [(-150, 30), (-90, 10), (-100, 50), (-60, 70)], 12, (196, 176, 122))
        ell(cr, 0, -70, 98, 122); ink(cr, (58, 38, 26), 6); cr.rectangle(-98, -70, 196, 130); col(cr, (58, 38, 26)); cr.fill()         # pelo
        cr.move_to(-150, 220); cr.curve_to(-140, 60, -80, 40, 0, 40); cr.curve_to(80, 40, 140, 60, 150, 220); cr.close_path(); ink(cr, (62, 58, 40), 7)  # vestido
        cr.move_to(-52, 44); cr.curve_to(-30, 92, 30, 92, 52, 44); cr.close_path(); ink(cr, SKIN, 5)
        ell(cr, 0, -64, 72, 92); ink(cr, SKIN, 7)
        if gafas:
            for sx in (-1, 1): rr(cr, sx * 34 - 31, -98, 62, 42, 12); ink(cr, INK, 4)
            line(cr, [(-8, -84), (8, -84)], 8); line(cr, [(-52, -90), (-40, -70)], 6, WHITE); line(cr, [(16, -90), (28, -70)], 6, WHITE)
        else:
            big = 1.35 if expr == "susto" else 1
            for sx in (-1, 1):
                if blink or (expr == "guiño" and sx == 1): line(cr, [(sx * 32 - 18, -76), (sx * 32, -68), (sx * 32 + 18, -76)], 7); continue
                ell(cr, sx * 32, -78, 21 * big, 17 * big); ink(cr, WHITE, 5); ell(cr, sx * 32 + look[0] * 10, -78 + look[1] * 8, 8, 9); col(cr, INK); cr.fill()
        line(cr, [(0, -64), (-8, -38), (4, -36)], 5)
        if expr == "susto": ell(cr, 0, -6, 13, 16); ink(cr, (120, 40, 36), 5)
        elif expr == "feliz": cr.arc(0, -18, 28, .1, 3.04); cr.close_path(); ink(cr, WHITE, 6)
        else: cr.move_to(-24, -14); cr.curve_to(-10, -4, 12, -4, 26, -18); col(cr, INK); cr.set_line_width(6); cr.stroke()
        for sx in (-1, 1): ell(cr, sx * 50, -36, 12, 8); col(cr, RED, .25); cr.fill()
        ell(cr, -26, 168, 62, 24); ink(cr, SKIN, 6); ell(cr, 24, 154, 62, 24); ink(cr, SKIN, 6)
        cr.restore()

# ---------- muñecos ----------
def limb(cr, p, q, r, w, c):
    for ww, cc in ((w + 14, INK), (w, c)):
        cr.move_to(*p); cr.curve_to(*q, *q, *r); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, cc); cr.set_line_width(ww); cr.stroke()
def toon(cr, x, y, s=1.0, flip=False, ropa=NAVY, traje="chaqueta", pant=(52, 54, 62), skin=SKIN, pelo=(58, 38, 26), sombrero=None, sc=INK, bigote=None, barba=False,
         mascara=False, expr="normal", look=(0, 0), hl=(-120, -130), hr=(120, -130), walk=None, t=0.0, tilt=0.0, nariz=1.0, boca=None, sudor=False, piernas=True, cabeza=1.0, corbata=RED, delante=None):
    """Muñeco cabezón. Pies en (x,y). hl/hr = posición de las manos (relativa a los pies, y negativa = arriba).
    expr: normal feliz susto enfado malo triste dormido · traje: chaqueta bata policia rayas peto preso vestido
    sombrero: bombin kepi gorra chistera boina paja · bigote: fino morsa puntas · walk: fase del paso · delante(cr): dibuja algo entre el cuerpo y los brazos"""
    bob = abs(math.sin(walk)) * 14 if walk is not None else 4 * math.sin(t * 5 + x)
    with at(cr, x, y, sx=(-s if flip else s), sy=s):
        if piernas:
            ell(cr, 0, 4, 130, 20); col(cr, INK, .25); cr.fill()
            for sx in (-1, 1):
                ph = (walk or 0) + (0 if sx < 0 else math.pi); fx = sx * 44 + (math.sin(ph) * 62 if walk is not None else 0); fy = -max(0, math.cos(ph)) * 34 if walk is not None else 0
                limb(cr, (sx * 34, -130 - bob), (sx * 40 + fx * .2, -70), (fx, -18 + fy), 40, pant); ell(cr, fx + 14, -12 + fy, 44, 21); ink(cr, (40, 28, 24), 7)
        cr.translate(0, -bob)
        cr.move_to(-62, -290); cr.curve_to(-100, -270, -104, -160, -96, -104); cr.line_to(96, -104); cr.curve_to(104, -160, 100, -270, 62, -290); cr.close_path()
        body = {"bata": WHITE, "policia": (36, 52, 92), "rayas": WHITE, "preso": WHITE, "peto": (196, 78, 56)}.get(traje, ropa)
        ink(cr, body, 9, True); cr.save(); cr.clip()
        if traje in ("rayas", "preso"):
            for i in range(8): cr.rectangle(-120, -286 + i * 26, 240, 12)
            col(cr, NAVY if traje == "rayas" else INK); cr.fill()
        if traje == "peto": cr.rectangle(-60, -230, 120, 140); ink(cr, (58, 88, 128), 7); line(cr, [(-52, -230), (-64, -300)], 20, (58, 88, 128)); line(cr, [(52, -230), (64, -300)], 20, (58, 88, 128)); [(ell(cr, q, -222, 8, 8), col(cr, GOLD), cr.fill()) for q in (-48, 48)]
        if traje == "chaqueta": poly(cr, [(-34, -296), (34, -296), (0, -196)]); ink(cr, WHITE, 6); poly(cr, [(-10, -286), (10, -286), (14, -214), (0, -196), (-14, -214)]); ink(cr, corbata, 5); line(cr, [(0, -196), (0, -100)], 5); [(ell(cr, 16, q, 6, 6), col(cr, INK), cr.fill()) for q in (-170, -138)]
        if traje in ("bata", "policia"): line(cr, [(0, -290), (0, -100)], 5); [(ell(cr, 18, q, 8, 8), ink(cr, GOLD if traje == "policia" else GREY, 3)) for q in (-240, -200, -160, -124)]
        if traje == "policia": cr.rectangle(-120, -140, 240, 24); ink(cr, INK, 0); cr.rectangle(-20, -144, 40, 32); ink(cr, GOLD, 5)
        cr.rectangle(48, -300, 90, 220); col(cr, INK, .16); cr.fill(); cr.restore(); cr.new_path()
        if traje == "bata": poly(cr, [(-97, -112), (97, -112), (108, -62), (-108, -62)]); ink(cr, WHITE, 8)
        if traje == "vestido": poly(cr, [(-92, -140), (92, -140), (150, -20), (-150, -20)]); ink(cr, ropa, 9)
        if delante: delante(cr)
        # cabeza
        cr.save(); cr.translate(0, -300); cr.rotate(tilt); cr.scale(cabeza, cabeza); cr.translate(0, -112)
        if traje == "vestido": ell(cr, 0, -6, 142, 146); ink(cr, pelo, 8); ell(cr, 0, -150, 52, 44); ink(cr, pelo, 8)
        for sx in (-1, 1): ell(cr, sx * 120, 12, 24, 32); ink(cr, skin, 7)
        cr.move_to(-120, -10); cr.curve_to(-124, -150, 124, -150, 120, -10); cr.curve_to(124, 90, 60, 128, 0, 128); cr.curve_to(-60, 128, -124, 90, -120, -10); cr.close_path(); ink(cr, skin, 9, True)
        cr.save(); cr.clip(); ell(cr, 170, 40, 100, 190); col(cr, INK, .1); cr.fill()
        if barba: cr.move_to(-130, 20); cr.curve_to(-60, 60, 60, 60, 130, 20); cr.line_to(130, 150); cr.line_to(-130, 150); cr.close_path(); ink(cr, pelo, 6)
        if sombrero is None and traje != "vestido" and pelo: cr.move_to(-130, -20); cr.curve_to(-90, -90, 20, -60, 60, -96); cr.curve_to(90, -70, 110, -50, 130, -10); cr.line_to(130, -160); cr.line_to(-130, -160); cr.close_path(); ink(cr, pelo, 7)
        if traje == "vestido": cr.move_to(-130, -10); cr.curve_to(-80, -90, 80, -90, 130, -10); cr.line_to(130, -160); cr.line_to(-130, -160); cr.close_path(); ink(cr, pelo, 7)
        if mascara: cr.rectangle(-140, -52, 280, 74); ink(cr, INK, 0)
        cr.restore(); cr.new_path()
        if mascara: line(cr, [(118, -14), (168, -40)], 16); line(cr, [(118, -10), (164, 14)], 16)
        lx, ly = look; big = 1.28 if expr == "susto" else 1.0
        bl = (int(t * 30 + x) % 97) < 4
        for sx in (-1, 1):
            ex = sx * 44 + lx * 12; ey = -16 + ly * 4
            if expr == "dormido" or bl: line(cr, [(ex - 28, ey), (ex, ey + 12), (ex + 28, ey)], 8); continue
            ell(cr, ex, ey, 32 * big, 37 * big); ink(cr, WHITE, 7); ell(cr, ex + lx * 16, ey + ly * 18, 11 if expr != "susto" else 7, 13 if expr != "susto" else 8); col(cr, INK); cr.fill()
            if expr in ("malo", "enfado"): cr.save(); ell(cr, ex, ey, 32, 37); cr.clip(); poly(cr, [(ex - 50, ey - 60), (ex + 50, ey - 60), (ex + 50, ey - (28 if sx > 0 else 4)), (ex - 50, ey - (4 if sx > 0 else 28))]); ink(cr, INK if mascara else skin, 7); cr.restore()
        br = {"susto": (-26, 0), "enfado": (6, 16), "malo": (2, 14), "triste": (-8, -14), "feliz": (-14, 0)}.get(expr, (-4, 0))
        if expr != "dormido" and not mascara:
            for sx in (-1, 1): line(cr, [(sx * 78 + lx * 12, -66 + br[0]), (sx * 22 + lx * 12, -66 + br[0] + br[1])], 13, dark(pelo or INK, .8))
        m = boca or {"feliz": "sonrisa", "susto": "o", "enfado": "mueca", "malo": "picara", "triste": "triste", "dormido": "o"}.get(expr, "recta")
        mx = lx * 14
        if m == "sonrisa": cr.arc(mx, 58, 40, .05, 3.09); cr.close_path(); ink(cr, (120, 36, 36), 7); cr.save(); cr.arc(mx, 58, 40, .05, 3.09); cr.clip(); cr.rectangle(mx - 50, 54, 100, 14); col(cr, WHITE); cr.fill(); cr.restore()
        elif m == "o": ell(cr, mx, 80, 18, 24); ink(cr, (120, 36, 36), 7)
        elif m == "habla": ell(cr, mx, 78, 30, 8 + 18 * abs(math.sin(t * 13))); ink(cr, (120, 36, 36), 7)
        elif m == "mueca": poly(cr, [(mx - 40, 66), (mx + 40, 66), (mx + 36, 92), (mx - 36, 92)]); ink(cr, WHITE, 7); [line(cr, [(mx + q, 68), (mx + q, 90)], 4) for q in (-18, 0, 18)]
        elif m == "picara": cr.move_to(mx - 36, 72); cr.curve_to(mx, 92, mx + 30, 82, mx + 48, 54); col(cr, INK); cr.set_line_width(9); cr.stroke()
        elif m == "triste": cr.arc(mx, 100, 32, 3.5, 5.9); col(cr, INK); cr.set_line_width(9); cr.stroke()
        elif m == "silbido": ell(cr, mx + 14, 76, 11, 12); ink(cr, (120, 36, 36), 6)
        else: line(cr, [(mx - 26, 76), (mx + 26, 76)], 8)
        if bigote == "fino": line(cr, [(mx - 44, 50), (mx, 44), (mx + 44, 50)], 11, pelo)
        if bigote == "puntas": cr.move_to(mx, 42); cr.curve_to(mx - 40, 66, mx - 70, 58, mx - 86, 24); cr.curve_to(mx - 62, 40, mx - 30, 26, mx, 34); cr.curve_to(mx + 30, 26, mx + 62, 40, mx + 86, 24); cr.curve_to(mx + 70, 58, mx + 40, 66, mx, 42); cr.close_path(); ink(cr, pelo, 6)
        if bigote == "morsa": cr.move_to(mx - 70, 74); cr.curve_to(mx - 60, 20, mx - 10, 26, mx, 36); cr.curve_to(mx + 10, 26, mx + 60, 20, mx + 70, 74); cr.curve_to(mx + 40, 60, mx + 20, 62, mx, 58); cr.curve_to(mx - 20, 62, mx - 40, 60, mx - 70, 74); cr.close_path(); ink(cr, pelo, 7)
        ell(cr, lx * 24, 24, 21 * nariz, 17 * nariz); ink(cr, SKIN2 if skin == SKIN else dark(skin, .9), 7)
        if sombrero: hat(cr, sombrero, sc)
        if sudor:
            for i in range(2):
                q = (t * 1.6 + i * .5) % 1; dx = 128 + 10 * i; dy = -60 + q * 120
                cr.move_to(dx, dy - 22); cr.curve_to(dx + 18, dy + 4, dx + 12, dy + 18, dx, dy + 18); cr.curve_to(dx - 12, dy + 18, dx - 18, dy + 4, dx, dy - 22); ink(cr, (140, 200, 226), 5)
        cr.restore()
        arm = {"rayas": WHITE, "preso": WHITE, "peto": body}.get(traje, body)
        for sx, hnd in ((-1, hl), (1, hr)):
            sh = (sx * 82, -258); hx, hy = hnd; mxx, my = (sh[0] + hx) / 2, (sh[1] + hy) / 2; d = math.hypot(hx - sh[0], hy - sh[1]); bend = max(0, 190 - d) * .8
            limb(cr, sh, (mxx + sx * bend, my + bend * .35), (hx, hy), 34, arm); ell(cr, hx, hy, 25, 25); ink(cr, skin, 7)
def hat(cr, k, c):
    if k == "bombin": cr.move_to(-104, -62); cr.curve_to(-104, -196, 104, -196, 104, -62); cr.close_path(); ink(cr, c, 8); cr.rectangle(-104, -92, 208, 26); ink(cr, GOLD if c == INK else INK, 5); rr(cr, -152, -72, 304, 28, 14); ink(cr, c, 8)
    if k == "chistera": poly(cr, [(-92, -66), (-104, -250), (104, -250), (92, -66)]); ink(cr, c, 8); cr.rectangle(-95, -104, 190, 32); ink(cr, RED, 5); rr(cr, -156, -76, 312, 28, 14); ink(cr, c, 8)
    if k == "kepi": poly(cr, [(-108, -56), (-96, -160), (96, -160), (108, -56)]); ink(cr, (36, 52, 92), 8); cr.rectangle(-107, -86, 214, 26); ink(cr, RED, 5); ell(cr, 0, -118, 20, 20); ink(cr, GOLD, 5); cr.move_to(-104, -58); cr.curve_to(-60, -22, 60, -22, 104, -58); cr.close_path(); ink(cr, INK, 6)
    if k == "gorra": cr.move_to(-122, -50); cr.curve_to(-150, -170, 130, -180, 122, -50); cr.close_path(); ink(cr, c, 8); cr.move_to(20, -66); cr.curve_to(90, -84, 170, -60, 176, -34); cr.curve_to(110, -44, 60, -44, 20, -50); cr.close_path(); ink(cr, dark(c, .8), 7)
    if k == "boina": ell(cr, -14, -96, 140, 50); ink(cr, c, 8); line(cr, [(-14, -146), (-8, -166)], 12, c)
    if k == "paja": rr(cr, -90, -140, 180, 80, 10); ink(cr, (228, 200, 128), 8); cr.rectangle(-90, -96, 180, 28); ink(cr, RED, 5); rr(cr, -158, -72, 316, 24, 12); ink(cr, (228, 200, 128), 8)
    if k == "casco": cr.move_to(-128, -50); cr.curve_to(-132, -186, 132, -186, 128, -50); cr.close_path(); ink(cr, c, 8); [line(cr, [(q, -146 + abs(q) * .25), (q * 1.1, -62)], 7, dark(c, .78)) for q in (-52, 0, 52)]; rr(cr, -150, -66, 300, 26, 13); ink(cr, c, 8)
    if k == "plato": cr.move_to(-100, -56); cr.line_to(-146, -128); cr.curve_to(-90, -186, 90, -186, 146, -128); cr.line_to(100, -56); cr.close_path(); ink(cr, (36, 52, 92), 8); cr.rectangle(-102, -86, 204, 26); ink(cr, WHITE, 5); ell(cr, 0, -122, 20, 20); ink(cr, GOLD, 5); cr.move_to(-100, -60); cr.curve_to(-60, -24, 60, -24, 100, -60); cr.close_path(); ink(cr, INK, 6)
def ladron(cr, x, y, s=1.0, **k):
    """El Maestro: la mascota del canal (antifaz, bombín con cinta dorada)."""
    d = dict(ropa=(48, 44, 54), sombrero="bombin", mascara=True, bigote="puntas", expr="malo", corbata=GOLD); d.update(k); toon(cr, x, y, s, **d)

# ---------- objetos ----------
def lupa(cr, x, y, s=1.0, rot=.7, dentro=None):
    with at(cr, x, y, s, rot): rr(cr, -20, 150, 40, 210, 16); ink(cr, WOOD, 9); cr.rectangle(-16, 132, 32, 34); ink(cr, GOLD, 7)
    with at(cr, x, y, s):
        ell(cr, 0, 0, 160, 160); ink(cr, None, 44); cr.save(); ell(cr, 0, 0, 146, 146); col(cr, (206, 226, 226)); cr.fill_preserve(); cr.clip()
        if dentro: dentro(cr)
        cr.restore(); ell(cr, 0, 0, 150, 150); cr.new_sub_path(); col(cr, GOLD); cr.set_line_width(22); ell(cr, 0, 0, 150, 150); cr.stroke()
        cr.arc(0, 0, 118, 3.5, 4.3); col(cr, WHITE, .8); cr.set_line_width(12); cr.stroke()
def huella(cr, x, y, s=1.0, c=INK, a=1.0, rot=0.0):
    with at(cr, x, y, s, rot):
        cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(8):
            r = 14 + i * 14; g = .25 + .1 * (i % 3); cr.save(); cr.scale(.76, 1); cr.new_path()
            cr.arc(0, 0, r, 3.1416 - g * 2.2 - .3, 6.2832 + g); col(cr, c, a); cr.set_line_width(7); cr.stroke()
            if i > 2: cr.arc(0, 6, r, .5 + g, 2.3 - g * .6); cr.stroke()
            cr.restore()
def ganchos(cr, x, y, w=300, h=380):
    """Hueco vacío en la pared con cuatro ganchos."""
    cr.rectangle(x - w / 2, y - h / 2, w, h); col(cr, WHITE, .28); cr.fill(); cr.rectangle(x - w / 2, y - h / 2, w, h); cr.set_dash([22, 18]); col(cr, INK, .7); cr.set_line_width(6); cr.stroke(); cr.set_dash([])
    for sx in (-1, 1):
        for sy in (-1, 1): a, b = x + sx * w * .34, y + sy * h * .36; line(cr, [(a, b - 22), (a, b + 6), (a + 14, b + 16), (a + 22, b + 2)], 11, INK)
def reloj(cr, x, y, r=130, h=0.0):
    ell(cr, x, y, r, r); ink(cr, BONE, 16)
    for i in range(12): a = i * .5236; line(cr, [(x + r * .78 * math.sin(a), y - r * .78 * math.cos(a)), (x + r * .88 * math.sin(a), y - r * .88 * math.cos(a))], 7)
    line(cr, [(x, y), (x + r * .48 * math.sin(h * .5236), y - r * .48 * math.cos(h * .5236))], 14); line(cr, [(x, y), (x + r * .7 * math.sin(h * 6.2832), y - r * .7 * math.cos(h * 6.2832))], 9, RED)
def papel(cr, x, y, w, h, rot=0.0, lineas=0, c=BONE):
    with at(cr, x, y, 1, rot):
        cr.rectangle(-w / 2 + 10, -h / 2 + 12, w, h); col(cr, INK, .35); cr.fill(); cr.rectangle(-w / 2, -h / 2, w, h); ink(cr, c, 8)
        for i in range(lineas): yy = -h * .2 + i * h * .62 / max(1, lineas); line(cr, [(-w * .38, yy), (w * (.38 - .16 * (i % 3 == 2)), yy)], 6, (150, 140, 124))
def rejas(cr, x0=0, x1=1080, y0=0, y1=1920, n=7, w=30):
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; cr.rectangle(x - w / 2, y0, w, y1 - y0); ink(cr, (92, 96, 104), 8); cr.rectangle(x - w / 2 + 6, y0, 6, y1 - y0); col(cr, WHITE, .35); cr.fill()
def coche(cr, x, y, s=1.0, c=RED, t=0):
    with at(cr, x, y + 3 * math.sin(t * 30), sx=s, sy=abs(s)):
        poly(cr, [(-150, -40), (-150, -100), (-40, -110), (-30, -180), (90, -180), (100, -40)]); ink(cr, c, 8); cr.rectangle(-10, -164, 80, 50); ink(cr, (200, 220, 220), 6); cr.rectangle(-190, -84, 60, 44); ink(cr, GOLD, 7)
        for q in (-100, 60): ell(cr, q, -30, 40, 40); ink(cr, INK, 6); ell(cr, q, -30, 18, 18); ink(cr, BONE, 4)
def barco(cr, x, y, s=1.0, t=0):
    with at(cr, x, y + 6 * math.sin(t * 4), sx=s, sy=abs(s), rot=.03 * math.sin(t * 3)):
        for i, q in enumerate((-70, 0, 70)): cr.rectangle(q - 18, -170, 36, 80); ink(cr, RED, 7); ell(cr, q - 20 - 10 * math.sin(t * 3), -200 - 12 * i % 20, 34, 22); col(cr, WHITE, .8); cr.fill()
        cr.rectangle(-120, -100, 240, 46); ink(cr, WHITE, 7); poly(cr, [(-190, -56), (200, -56), (150, 20), (-150, 20)]); ink(cr, INK, 7); cr.rectangle(-150, -40, 300, 12); col(cr, GOLD); cr.fill()
def tren(cr, x, y, s=1.0, t=0):
    with at(cr, x, y + 2 * math.sin(t * 40), sx=s, sy=abs(s)):
        rr(cr, -140, -120, 180, 80, 30); ink(cr, NAVY, 8); cr.rectangle(30, -170, 100, 130); ink(cr, RED, 8); cr.rectangle(50, -150, 56, 46); ink(cr, BONE, 6); cr.rectangle(-110, -170, 34, 54); ink(cr, INK, 6)
        for i in range(3): q = (t * 1.4 + i / 3) % 1; ell(cr, -94 + q * 120, -190 - q * 90, 20 + 30 * q, 18 + 24 * q); col(cr, WHITE, .85 * (1 - q)); cr.fill()
        for q in (-100, -40, 30, 90): ell(cr, q, -28, 28, 28); ink(cr, GOLD, 7)
def torre(cr, x, y, s=1.0, c=(120, 96, 76)):
    with at(cr, x, y, s):
        cr.move_to(-150, 0); cr.curve_to(-60, -160, -30, -330, -10, -600); cr.line_to(10, -600); cr.curve_to(30, -330, 60, -160, 150, 0); cr.line_to(90, 0); cr.curve_to(60, -90, -60, -90, -90, 0); cr.close_path(); ink(cr, c, 8)
        for yy, w in ((-130, 82), (-270, 50)): cr.rectangle(-w, yy - 14, 2 * w, 28); ink(cr, dark(c, .8), 6)
        for a, b, yy, y2 in ((-70, 46, -140, -256), (70, -46, -140, -256), (-40, 22, -290, -420), (40, -22, -290, -420)): line(cr, [(a, yy), (b, y2)], 5)
        line(cr, [(0, -600), (0, -650)], 8)
def louvre(cr, x, y, s=1.0, c=SAND):
    with at(cr, x, y, s):
        cr.rectangle(-520, -300, 1040, 300); ink(cr, c, 8)
        for px, w in ((-430, 190), (430, 190), (0, 260)):
            cr.rectangle(px - w / 2, -350, w, 350); ink(cr, light(c, .15), 8); poly(cr, [(px - w / 2 - 12, -350), (px - w / 2 + 34, -470), (px + w / 2 - 34, -470), (px + w / 2 + 12, -350)]); ink(cr, (86, 102, 116), 8)
        for i in range(12):
            qx = -480 + i * 87
            if abs(qx) < 90: continue
            for yy in (-280, -140): rr(cr, qx - 20, yy, 40, 84, 20); ink(cr, (70, 86, 100), 5)
        rr(cr, -52, -170, 104, 170, 50); ink(cr, (92, 54, 36), 8); line(cr, [(0, -165), (0, 0)], 6); line(cr, [(0, -470), (0, -590)], 8)
        for i, cc in enumerate((NAVY, WHITE, RED)): cr.rectangle(4 + i * 30, -588, 30, 58); ink(cr, cc, 4)

def concha(cr, x, y, s=1.0, c=GOLD, rot=0.0):
    """Vieira del Camino de Santiago."""
    with at(cr, x, y, s, rot):
        cr.move_to(-14, 46); [cr.line_to(62 * math.cos(math.pi + i * math.pi / 8), 6 + (-56 + (7 if i % 2 else 0)) * math.sin(i * math.pi / 8)) for i in range(9)]; cr.line_to(14, 46); cr.close_path(); ink(cr, c, 7)
        [line(cr, [(0, 40), (q, -34 + abs(q) * .5)], 5, dark(c, .6)) for q in (-42, -21, 0, 21, 42)]; rr(cr, -24, 38, 48, 18, 6); ink(cr, c, 6)
def libro(cr, x, y, s=1.0, rot=0.0, look=(0, 0), expr="sonrisa", c=(132, 58, 44), blink=False):
    """Códice medieval con cara, 320×430 centrado en (x,y). expr: sonrisa, susto, guiño, feliz, triste."""
    with at(cr, x, y, s, rot):
        rr(cr, -140, -196, 316, 424, 14); ink(cr, dark(c, .7), 9); cr.rectangle(-130, -200, 292, 414); ink(cr, (240, 226, 186), 6); [line(cr, [(152 + q, -192), (152 + q, 206)], 2, (190, 170, 120)) for q in (-3, 4)]; [line(cr, [(-120, 208 - q), (156, 208 - q)], 2, (190, 170, 120)) for q in (0, 6)]
        rr(cr, -160, -215, 304, 418, 14); ink(cr, c, 9); cr.rectangle(-160, -200, 36, 388); col(cr, dark(c, .72)); cr.fill(); rr(cr, -112, -192, 236, 372, 8); col(cr, GOLD); cr.set_line_width(7); cr.stroke()
        for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): ell(cr, 6 + sx * 112, -6 + sy * 178, 17, 17); ink(cr, GOLD, 6)
        for yy in (-90, 70): cr.rectangle(118, yy - 15, 58, 30); ink(cr, GOLD, 6)
        concha(cr, 6, -118, .85)
        big = 1.3 if expr == "susto" else 1
        for sx in (-1, 1):
            ex = 6 + sx * 44
            if blink or (expr == "guiño" and sx == 1): line(cr, [(ex - 24, -6), (ex, 6), (ex + 24, -6)], 8); continue
            ell(cr, ex, -8, 28 * big, 31 * big); ink(cr, WHITE, 6); ell(cr, ex + look[0] * 13, -8 + look[1] * 14, 10, 12); col(cr, INK); cr.fill()
            if expr == "triste": line(cr, [(ex - sx * 26, -58), (ex + sx * 26, -42)], 10)
        if expr in ("susto",): ell(cr, 6, 78, 19, 26); ink(cr, (60, 20, 20), 6)
        elif expr == "feliz": cr.arc(6, 56, 40, .05, 3.09); cr.close_path(); ink(cr, WHITE, 7)
        elif expr == "triste": cr.arc(6, 104, 34, 3.6, 5.8); col(cr, INK); cr.set_line_width(9); cr.stroke()
        else: cr.arc(6, 52, 36, .3, 2.84); col(cr, INK); cr.set_line_width(9); cr.stroke()
def bolsa(cr, x, y, s=1.0, c=(48, 52, 58), rot=0.0):
    """Bolsa de basura atada; (x,y) = base."""
    with at(cr, x, y, s, rot):
        cr.move_to(-20, -200); cr.curve_to(-60, -170, -140, -130, -128, -30); cr.curve_to(-120, 10, 120, 10, 128, -30); cr.curve_to(140, -130, 60, -170, 20, -200); cr.close_path(); ink(cr, c, 9)
        poly(cr, [(-14, -196), (-54, -256), (-10, -238), (10, -264), (20, -236), (58, -250), (14, -196)]); ink(cr, c, 8); line(cr, [(-22, -198), (22, -198)], 13, RED)
        line(cr, [(-78, -110), (-92, -50)], 9, light(c, .4)); line(cr, [(-20, -150), (-30, -90)], 6, dark(c, .6)); line(cr, [(40, -140), (62, -70)], 6, dark(c, .6))
def periodico(cr, x, y, s=1.0, rot=0.0, titular="NOTICIAS"):
    with at(cr, x, y, s, rot):
        cr.rectangle(-150, -100, 300, 200); ink(cr, (222, 216, 200), 8); text(cr, titular, 0, -66, 46, "Anton", INK, maxw=270); line(cr, [(-134, -34), (134, -34)], 5); cr.rectangle(-134, -18, 110, 96); ink(cr, GREY, 5); [line(cr, [(0, q), (130, q)], 5, GREY) for q in (-8, 16, 40, 64)]
def billete(cr, x, y, s=1.0, rot=0.0, c=(128, 164, 118), sim="€"):
    with at(cr, x, y, s, rot): cr.rectangle(-90, -46, 180, 92); ink(cr, c, 7); cr.rectangle(-74, -31, 148, 62); col(cr, dark(c, .7)); cr.set_line_width(4); cr.stroke(); ell(cr, 0, 0, 25, 25); ink(cr, light(c, .45), 4); text(cr, sim, 0, 0, 36, "Anton", dark(c, .45))
def catedral(cr, x, y, s=1.0, c=(196, 180, 146)):
    """Fachada barroca de dos torres (Santiago). ~700 de ancho y ~860 de alto; (x,y) = centro de la base."""
    with at(cr, x, y, s):
        cr.rectangle(-350, -380, 700, 380); ink(cr, dark(c, .92), 8)
        for sx in (-1, 1):
            q = sx * 235; cr.rectangle(q - 85, -560, 170, 560); ink(cr, c, 8); cr.rectangle(q - 66, -690, 132, 130); ink(cr, light(c, .12), 8); rr(cr, q - 26, -665, 52, 90, 26); ink(cr, (60, 56, 60), 6)
            cr.move_to(q - 60, -690); cr.curve_to(q - 58, -770, q - 24, -770, q - 18, -810); cr.line_to(q + 18, -810); cr.curve_to(q + 24, -770, q + 58, -770, q + 60, -690); cr.close_path(); ink(cr, c, 8); line(cr, [(q, -810), (q, -862)], 8); line(cr, [(q - 15, -845), (q + 15, -845)], 7)
            for a in (-76, 76): poly(cr, [(q + a - 13, -560), (q + a, -630), (q + a + 13, -560)]); ink(cr, c, 6)
            for yy in (-500, -350, -190): rr(cr, q - 26, yy, 52, 86, 10); ink(cr, (70, 70, 80), 6)
            for yy in (-400, -240): cr.rectangle(q - 94, yy, 188, 18); ink(cr, light(c, .2), 5)
        cr.rectangle(-120, -540, 240, 540); ink(cr, light(c, .1), 8); cr.move_to(-126, -540); cr.curve_to(-110, -640, -50, -620, -44, -700); cr.line_to(44, -700); cr.curve_to(50, -620, 110, -640, 126, -540); cr.close_path(); ink(cr, c, 8); line(cr, [(0, -700), (0, -770)], 9); line(cr, [(-20, -745), (20, -745)], 8)
        rr(cr, -80, -500, 160, 210, 80); ink(cr, (70, 84, 104), 7); line(cr, [(0, -498), (0, -292)], 5); line(cr, [(-78, -400), (78, -400)], 5); concha(cr, 0, -586, .7); cr.rectangle(-130, -262, 260, 20); ink(cr, light(c, .2), 5)
        for q in (-58, 58): rr(cr, q - 44, -190, 88, 190, 44); ink(cr, (92, 54, 36), 7)
def caja_fuerte(cr, x, y, s=1.0, ab=0.0, t=0.0, dentro=None):
    """Caja fuerte 560×560 centrada en (x,y). ab = 0 cerrada … 1 abierta (la puerta gira a la izquierda)."""
    m = (108, 120, 130)
    with at(cr, x, y, s):
        for q in (-190, 190): cr.rectangle(q - 40, 270, 80, 50); ink(cr, dark(m, .6), 8)
        rr(cr, -290, -290, 580, 580, 26); ink(cr, m, 11); cr.rectangle(-226, -226, 452, 452); ink(cr, (28, 28, 34), 8)
        if dentro: dentro(cr)
        w = 460 * math.cos(ab * 2.3); x1 = -230 + w; k = 46 * math.sin(ab * 2.3); poly(cr, [(-230, -230), (x1, -230 - k), (x1, 230 + k), (-230, 230)]); ink(cr, light(m, .22) if w > 0 else dark(m, .8), 10)
        if w > 120:
            u = w / 460
            with at(cr, -230 + w / 2, 0, sx=u, sy=1): ell(cr, 0, 0, 96, 96); ink(cr, dark(m, .75), 9); [line(cr, [(0, 0), (112 * math.cos(t * 4 + i * 1.257), 112 * math.sin(t * 4 + i * 1.257))], 18, GOLD) for i in range(5)]; ell(cr, 0, 0, 30, 30); ink(cr, GOLD, 7)
def persiana(cr, x, y, w, h, ab=0.0, c=(136, 148, 152)):
    """Persiana de garaje; (x,y) = centro de la base. ab = 0 cerrada … 1 subida."""
    y0 = y - h; hh = max(30, h * (1 - ab)); cr.rectangle(x - w / 2, y0, w, hh); ink(cr, c, 9)
    q = y0 + hh - 44
    while q > y0: line(cr, [(x - w / 2 + 6, q), (x + w / 2 - 6, q)], 6, dark(c, .7)); q -= 44
    rr(cr, x - 60, y0 + hh - 30, 120, 18, 8); ink(cr, INK, 0)
def cura(cr, x, y, s=1.0, **k):
    """Canónigo con sotana y alzacuellos."""
    def sotana(c): poly(c, [(-64, -292), (64, -292), (104, -150), (128, -14), (-128, -14), (-104, -150)]); ink(c, (38, 36, 44), 9); c.rectangle(-26, -300, 52, 24); ink(c, WHITE, 5); [(ell(c, 0, q, 6, 6), col(c, RED), c.fill()) for q in range(-250, -30, 32)]
    d = dict(ropa=(38, 36, 44), pant=(38, 36, 44), pelo=(196, 194, 190), delante=sotana, nariz=1.2); d.update(k); toon(cr, x, y, s, **d)

# ---------- mapas ----------
@functools.lru_cache(None)
def _mundo(): return json.load(open(HERE + "/mapa_mundo.json"))
def proj(lon, lat, v):
    """v = (lon, lat, zoom) del centro; zoom = píxeles por grado."""
    m = lambda f: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(clamp(f, -80, 80)) / 2)))
    return CX + (lon - v[0]) * v[2], CY - (m(lat) - m(v[1])) * v[2]
def mapa(cr, v, destacar=(), tierra=SAND, mar=(104, 140, 146), c=RED):
    """Mapa vintage real centrado en v. destacar = países (nombre en inglés de Natural Earth)."""
    bg(cr, mar); col(cr, light(mar, .25), .6); cr.set_line_width(3)
    for i in range(-4, 24): cr.move_to(0, i * 96 + 30); cr.line_to(W, i * 96 + 30)
    cr.stroke()
    for pas in (0, 1):
        for n, rs in _mundo().items():
            hi = n in destacar
            if hi != bool(pas): continue
            for r in rs:
                xs = [p[0] for p in r]; x0, x1 = (min(xs) - v[0]) * v[2] + CX, (max(xs) - v[0]) * v[2] + CX
                if x1 < -50 or x0 > W + 50: continue
                pts = [proj(a, b, v) for a, b in r]
                if min(p[1] for p in pts) > H or max(p[1] for p in pts) < 0: continue
                poly(cr, pts); ink(cr, c if hi else tierra, 6)
    cr.rectangle(24, 24, W - 48, H - 48); col(cr, INK, .8); cr.set_line_width(10); cr.stroke()
def pin(cr, x, y, t=1.0, s=1.0, c=RED):
    if t < 0: return
    y -= 260 * (1 - back(t / .25)) ; ell(cr, x, y, 30 * s, 10 * s); col(cr, INK, .3); cr.fill()
    with at(cr, x, y, s): cr.move_to(0, 0); cr.curve_to(-20, -50, -58, -80, -58, -120); cr.curve_to(-58, -200, 58, -200, 58, -120); cr.curve_to(58, -80, 20, -50, 0, 0); cr.close_path(); ink(cr, c, 9); ell(cr, 0, -122, 22, 22); ink(cr, WHITE, 7)
def flecha(cr, p, q, k=1.0, c=RED, w=30, comba=.2):
    """Flecha táctica curva de p a q dibujada hasta k (0..1)."""
    if k <= .02: return None
    mx, my = (p[0] + q[0]) / 2 - (q[1] - p[1]) * comba, (p[1] + q[1]) / 2 + (q[0] - p[0]) * comba
    f = lambda u: ((1 - u) ** 2 * p[0] + 2 * u * (1 - u) * mx + u * u * q[0], (1 - u) ** 2 * p[1] + 2 * u * (1 - u) * my + u * u * q[1])
    pts = [f(k * i / 24) for i in range(25)]; e = pts[-1]; an = math.atan2(e[1] - pts[-3][1], e[0] - pts[-3][0])
    for ww, cc in ((w + 14, INK), (w, c)): line(cr, pts, ww, cc)
    with at(cr, e[0], e[1], 1, an): poly(cr, [(w * 1.7, 0), (-w * .5, -w * 1.3), (-w * .5, w * 1.3)]); ink(cr, c, 8)
    return e
def equis(cr, x, y, t=1.0, s=1.0, c=RED):
    if t < 0: return
    with at(cr, x, y, s * lerp(2.2, 1, ease(t / .12)), .1):
        for ww, cc in ((52, INK), (34, c)): line(cr, [(-52, -52), (52, 52)], ww, cc); line(cr, [(52, -52), (-52, 52)], ww, cc)

# ---------- robos modernos (Shorts G3 y G4) ----------
def nubes(cr, t, y=260):
    for x, dy, e in ((100, 40, 1.0), (640, -50, .8), (1150, 90, 1.1)): ell(cr, (x + t * 26) % 1400 - 150, y + dy, 115 * e, 40 * e); col(cr, WHITE, .85); cr.fill()
def saco(cr, x, y, s=1.0, rot=0.0, c=(176, 140, 92)):
    """Saco de tierra; (x,y) = base."""
    with at(cr, x, y, s, rot):
        ell(cr, 0, -146, 58, 26); ink(cr, (104, 72, 50), 7); cr.move_to(-62, -142); cr.curve_to(-120, -90, -104, 4, -70, 4); cr.line_to(70, 4); cr.curve_to(104, 4, 120, -90, 62, -142); cr.curve_to(30, -126, -30, -126, -62, -142); cr.close_path(); ink(cr, c, 8)
        line(cr, [(-46, -96), (-56, -40)], 5, dark(c, .7)); line(cr, [(44, -100), (58, -36)], 5, dark(c, .7)); line(cr, [(-18, -60), (22, -60)], 5, dark(c, .7))
def pala(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot): line(cr, [(0, -170), (0, 60)], 30); line(cr, [(0, -170), (0, 60)], 16, WOOD); rr(cr, -40, -190, 80, 26, 10); ink(cr, WOOD, 7); poly(cr, [(-46, 50), (46, 50), (44, 130), (0, 178), (-44, 130)]); ink(cr, GREY, 8)
def pico(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot): line(cr, [(0, -120), (0, 140)], 30); line(cr, [(0, -120), (0, 140)], 16, WOOD); cr.move_to(-150, -70); cr.curve_to(-60, -150, 60, -150, 150, -70); cr.curve_to(60, -112, -60, -112, -150, -70); cr.close_path(); ink(cr, GREY, 8)
def monton(cr, x, y, w=600, h=400, n=60, seed=5, k=1.0, c=(128, 164, 118), sim="$", s=.9):
    """Montaña de billetes; (x,y) = centro de la base. k = 0–1 lo que ha crecido."""
    R = np.random.default_rng(seed)
    for i in range(int(n * k)): q = R.random(4); u = i / n; billete(cr, x + (q[0] - .5) * w * (1 - u * .85), y - 30 - u * h + q[1] * 26, s, (q[2] - .5) * 1.0, (c, light(c, .15), dark(c, .9))[i % 3], sim)
def fajo(cr, x, y, s=1.0, rot=0.0, c=(128, 164, 118)):
    with at(cr, x, y, s, rot): cr.rectangle(-80, -24, 160, 48); ink(cr, c, 7); [line(cr, [(-76, q), (76, q)], 2, dark(c, .7)) for q in (-10, 2, 13)]; cr.rectangle(-20, -26, 40, 52); ink(cr, BONE, 5)
def auto(cr, x, y, s=1.0, c=RED, t=0.0, flip=False, abierto=False):
    """Coche actual de lado; (x,y) = suelo bajo el centro. abierto = maletero levantado (a la izquierda)."""
    with at(cr, x, y + 2 * math.sin(t * 34), sx=-s if flip else s, sy=s):
        ell(cr, 0, 4, 250, 18); col(cr, INK, .25); cr.fill()
        if abierto: poly(cr, [(-150, -150), (-236, -250), (-222, -262), (-128, -166)]); ink(cr, c, 8)
        cr.move_to(-142, -120); cr.curve_to(-110, -210, -80, -222, 0, -222); cr.curve_to(70, -222, 100, -190, 140, -122); cr.close_path(); ink(cr, c, 9); poly(cr, [(-108, -128), (-76, -196), (-10, -200), (-10, -128)]); ink(cr, (168, 196, 200), 6); poly(cr, [(12, -128), (12, -200), (62, -188), (104, -128)]); ink(cr, (168, 196, 200), 6)
        cr.move_to(-230, -44); cr.line_to(-228, -112); cr.curve_to(-200, -132, 120, -134, 150, -122); cr.curve_to(210, -110, 236, -92, 236, -44); cr.close_path(); ink(cr, c, 9); line(cr, [(0, -118), (0, -50)], 5); line(cr, [(18, -92), (48, -92)], 7); ell(cr, 220, -86, 12, 15); ink(cr, GOLD, 5); cr.rectangle(-232, -98, 16, 24); ink(cr, RED, 5)
        for q in (-136, 138): ell(cr, q, -42, 44, 44); ink(cr, INK, 6); ell(cr, q, -42, 20, 20); ink(cr, GREY, 5)
def rollo(cr, x, y, s=1.0, rot=0.0, c=(96, 140, 74)):
    """Rollo de césped artificial."""
    with at(cr, x, y, s, rot): rr(cr, -120, -44, 230, 88, 36); ink(cr, c, 8); [line(cr, [(-90 + i * 26, -20 + (i % 3) * 20), (-84 + i * 26, -34 + (i % 3) * 20)], 5, dark(c, .7)) for i in range(7)]; ell(cr, 106, 0, 24, 44); ink(cr, light(c, .3), 7); ell(cr, 106, 0, 10, 20); ink(cr, dark(c, .7), 5)
def taladro(cr, x, y, s=1.0, rot=0.0, t=0.0):
    """Taladro grande, con la broca hacia la derecha."""
    with at(cr, x, y, s, rot): rr(cr, -130, -66, 230, 130, 24); ink(cr, RED, 10); rr(cr, -60, 56, 56, 90, 10); ink(cr, INK, 6); cr.rectangle(-100, -44, 90, 30); ink(cr, BONE, 5); cr.rectangle(98, -40, 50, 78); ink(cr, GREY, 8); poly(cr, [(148, -26), (360, -20), (400, 0), (360, 20), (148, 24)]); ink(cr, light(GREY, .4), 8); [line(cr, [(170 + i * 46 + (t * 90) % 46, -22), (150 + i * 46 + (t * 90) % 46, 20)], 6) for i in range(4)]
def joya(cr, x, y, s=1.0, rot=0.0, c=(140, 200, 210)):
    with at(cr, x, y, s, rot): poly(cr, [(-60, -14), (-32, -54), (32, -54), (60, -14), (0, 62)]); ink(cr, c, 8); line(cr, [(-58, -14), (58, -14)], 5); line(cr, [(-22, -52), (0, 56), (22, -52)], 4)

# ---------- Shorts G5 y G6: juego de mesa, señales de tren, museo ----------
def tablero(cr, x, y, s=1.0, rot=0.0, sy=1.0, casas=0, dentro=None):
    """Tablero de juego de comprar calles (genérico), 600×600 centrado en (x,y). sy < 1 = tumbado en la mesa."""
    CO = (BRICK, TEAL, (176, 96, 120), GOLD, RED, OLIVE, NAVY, (120, 160, 176))
    with at(cr, x, y, sx=s, sy=s * sy, rot=rot):
        cr.rectangle(-300, -300, 600, 600); ink(cr, (206, 214, 186), 11)
        for lado in range(4):
            cr.save(); cr.rotate(lado * math.pi / 2)
            for i in range(7): cr.rectangle(-216 + i * 61.7, 216, 61.7, 84); ink(cr, BONE, 5); (cr.rectangle(-216 + i * 61.7, 216, 61.7, 26), ink(cr, CO[lado * 2 + i // 4], 4)) if i != 3 else (ell(cr, -216 + i * 61.7 + 31, 262, 15, 15), ink(cr, GREY, 4))
            cr.rectangle(216, 216, 84, 84); ink(cr, (GOLD, TEAL, RED, BONE)[lado], 6); cr.restore()
        for i in range(casas): a, b = -196 + (i * 97) % 400, -190 + (i * 61) % 380; casita(cr, a, b, .8, RED if i % 3 == 0 else (84, 128, 84))
        if dentro: dentro(cr)
def casita(cr, x, y, s=1.0, c=(84, 128, 84)):
    with at(cr, x, y, s): poly(cr, [(-26, 20), (-26, -12), (0, -38), (26, -12), (26, 20)]); ink(cr, c, 6)
def dado(cr, x, y, s=1.0, rot=0.0, n=5):
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}
    with at(cr, x, y, s, rot): rr(cr, -40, -40, 80, 80, 14); ink(cr, WHITE, 8); [(ell(cr, a * 21, b * 21, 8, 8), col(cr, INK), cr.fill()) for a, b in P[n]]
def ketchup(cr, x, y, s=1.0, rot=0.0):
    """Bote de kétchup de cristal; (x,y) = base."""
    with at(cr, x, y, s, rot):
        cr.move_to(-80, 0); cr.line_to(-84, -210); cr.curve_to(-84, -290, -34, -300, -32, -380); cr.line_to(32, -380); cr.curve_to(34, -300, 84, -290, 84, -210); cr.line_to(80, 0); cr.close_path(); ink(cr, (176, 44, 40), 10)
        rr(cr, -44, -440, 88, 66, 10); ink(cr, BONE, 8); cr.rectangle(-83, -200, 166, 130); ink(cr, BONE, 7); text(cr, "KÉTCHUP", 0, -135, 44, "Anton", RED, maxw=148); line(cr, [(-60, -225), (-54, -262)], 9, WHITE)
def semaforo(cr, x, y, s=1.0, verde=True, rojo=False, guante=0.0, t=0.0):
    """Señal ferroviaria de dos luces; (x,y) = base del poste."""
    with at(cr, x, y, s):
        cr.rectangle(-20, -900, 40, 900); ink(cr, GREY, 9); rr(cr, -110, -900, 220, 420, 40); ink(cr, (44, 46, 54), 11)
        for yy, on, c in ((-790, rojo, (226, 62, 54)), (-590, verde, (92, 178, 108))):
            if on: ell(cr, 0, yy, 150 + 8 * math.sin(t * 9), 150 + 8 * math.sin(t * 9)); col(cr, c, .3); cr.fill()
            ell(cr, 0, yy, 74, 74); ink(cr, c if on else dark(c, .35), 9); cr.arc(0, yy - 6, 92, 3.3, 6.1); col(cr, INK); cr.set_line_width(16); cr.stroke()
        if guante > 0:
            with at(cr, lerp(420, 0, guante), -590, 1.0, -.1):
                for i, q in enumerate((-66, -24, 20, 62)): rr(cr, q - 22, -150 + 14 * abs(i - 1.5), 44, 130, 22); ink(cr, WOOD, 8)
                rr(cr, -96, -60, 188, 150, 46); ink(cr, WOOD, 9); limb(cr, (-70, 30), (-120, 0), (-128, -50), 40, WOOD); rr(cr, -74, 84, 150, 54, 12); ink(cr, dark(WOOD, .75), 8); [line(cr, [(q, -30), (q, 40)], 5, dark(WOOD, .7)) for q in (-40, 0, 40)]
def vaca(cr, x, y, s=1.0, t=0.0, flip=False):
    with at(cr, x, y, sx=-s if flip else s, sy=s):
        for q in (-120, -70, 70, 120): cr.rectangle(q - 17, -110, 34, 110); ink(cr, WHITE, 7); cr.rectangle(q - 17, -22, 34, 22); ink(cr, INK, 5)
        rr(cr, -170, -260, 340, 170, 70); ink(cr, WHITE, 10, True); cr.save(); cr.clip(); [(ell(cr, a, b, c, d), col(cr, INK), cr.fill()) for a, b, c, d in ((-90, -220, 60, 46), (50, -150, 66, 44), (140, -250, 40, 40))]; cr.restore(); cr.new_path(); line(cr, [(-168, -220), (-206, -150 + 14 * math.sin(t * 6)), (-196, -110)], 10)
        cr.translate(190, -270 + 5 * math.sin(t * 5)); [(poly(cr, [(q * 46, -56), (q * 78, -100), (q * 24, -72)]), ink(cr, BONE, 6), ell(cr, q * 82, -30, 30, 17), ink(cr, INK, 6)) for q in (-1, 1)]; ell(cr, 0, 0, 68, 76); ink(cr, WHITE, 9); ell(cr, 0, 46, 56, 38); ink(cr, (220, 160, 150), 8); [(ell(cr, q * 20, 46, 7, 9), col(cr, INK), cr.fill(), ell(cr, q * 27, -18, 17, 21), ink(cr, WHITE, 6), ell(cr, q * 27 + 4, -16, 7, 9), col(cr, INK), cr.fill()) for q in (-1, 1)]
def martillo(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot): cr.rectangle(-14, 0, 28, 300); ink(cr, WOOD, 8); rr(cr, -120, -70, 240, 120, 16); ink(cr, dark(WOOD, .85), 10); [(cr.rectangle(q - 10, -72, 20, 124), ink(cr, GOLD, 5)) for q in (-86, 86)]
def boton(cr, x, y, s=1.0, k=0.0, t=0.0):
    """Botón rojo de alarma visto de frente; k = 0–1 hundido."""
    with at(cr, x, y, s): rr(cr, -190, -190, 380, 380, 30); ink(cr, GOLD, 12); [(ell(cr, a * 156, b * 156, 13, 13), ink(cr, GREY, 5)) for a in (-1, 1) for b in (-1, 1)]; ell(cr, 0, 14, 140, 140); ink(cr, dark(RED, .6), 10); ell(cr, 0, -16 + 24 * k, 134, 134); ink(cr, RED, 10); cr.arc(0, -16 + 24 * k, 98, 3.5, 4.5); col(cr, WHITE, .8); cr.set_line_width(15); cr.stroke()
def aguila(cr, x, y, s=1.0, rot=0.0, t=0.0):
    """Remate de bandera con águila dorada; (x,y) = base."""
    with at(cr, x, y, s, rot):
        rr(cr, -90, -70, 180, 70, 10); ink(cr, dark(GOLD, .8), 9)
        for q in (-1, 1): cr.move_to(q * 34, -230); cr.curve_to(q * 120, -390, q * 210, -380, q * 240, -330); [cr.line_to(q * (232 - 34 * i - (0 if i % 2 else 26)), -300 + 32 * i) for i in range(6)]; cr.line_to(q * 40, -110); cr.close_path(); ink(cr, GOLD, 9); [line(cr, [(q * 70, -200 + 26 * i), (q * (180 - 30 * i), -290 + 42 * i)], 5, dark(GOLD, .65)) for i in range(4)]
        ell(cr, 0, -180, 66, 116); ink(cr, GOLD, 9); [line(cr, [(q, -210 + 40 * j), (q + 12, -192 + 40 * j), (q + 24, -210 + 40 * j)], 5, dark(GOLD, .65)) for j in range(3) for q in (-34, 8)]; [line(cr, [(q, -74), (q, -96)], 14, dark(GOLD, .7)) for q in (-30, 30)]
        ell(cr, 0, -320, 48, 50); ink(cr, GOLD, 9); poly(cr, [(34, -334), (92, -306), (36, -296)]); ink(cr, dark(GOLD, .7), 7); ell(cr, 14, -332, 13, 15); ink(cr, WHITE, 5); ell(cr, 18, -331, 5, 7); col(cr, INK); cr.fill(); line(cr, [(-4, -354), (32, -346)], 8)
def esposas(cr, x, y, s=1.0):
    with at(cr, x, y, s):
        for w, c in ((22, INK), (11, GREY)): [(cr.new_path(), cr.arc(q, 0, 40, 0, 6.2832), col(cr, c), cr.set_line_width(w), cr.stroke()) for q in (-52, 52)]
        line(cr, [(-14, 0), (14, 0)], 16); line(cr, [(-14, 0), (14, 0)], 8, GREY)
def ladrillos(cr, c, y0=-60, y1=1200, h=66):
    """Pared de ladrillo."""
    cr.rectangle(-W, y0, 3 * W, y1 - y0); col(cr, c); cr.fill(); j = 0; y = y0
    while y < y1: line(cr, [(-60, y), (W + 60, y)], 4, dark(c, .8)); [line(cr, [(x + (j % 2) * 70, y), (x + (j % 2) * 70, min(y + h, y1))], 4, dark(c, .8)) for x in range(-40, W + 60, 140)]; y += h; j += 1

# ---------- Short G8: señuelos, arroyo y contenedor ----------
def mascarilla(cr, x, y, s=1.0, t=0.0, look=(0, 0), walk=None, tilt=0.0, flip=False, c=WHITE):
    """Mascarilla sobre la cara de un toon dibujado con los mismos x, y, s, t, look, walk, tilt y flip."""
    bob = abs(math.sin(walk)) * 14 if walk is not None else 4 * math.sin(t * 5 + x)
    with at(cr, x, y, sx=(-s if flip else s), sy=s):
        cr.translate(0, -bob - 300); cr.rotate(tilt); cr.translate(look[0] * 12, -112)
        for q in (-1, 1): line(cr, [(q * 78, 42), (q * 116 - look[0] * 12, 6)], 9); line(cr, [(q * 74, 94), (q * 114 - look[0] * 12, 30)], 9)
        cr.move_to(-84, 34); cr.curve_to(-50, 26, -24, 6, 0, 4); cr.curve_to(24, 6, 50, 26, 84, 34); cr.curve_to(88, 80, 60, 122, 0, 124); cr.curve_to(-60, 122, -88, 80, -84, 34); cr.close_path(); ink(cr, c, 8); [line(cr, [(-58, q), (0, q + 7), (58, q)], 5, dark(c, .72)) for q in (52, 76)]
def flotador(cr, x, y, s=1.0, t=0.0, parte="todo", c=(228, 184, 60)):
    """Flotador amarillo de lado; parte = todo | detras | delante (para meter a alguien en medio)."""
    with at(cr, x, y + 7 * math.sin(t * 3.4), s, .03 * math.sin(t * 2.7)):
        for p, a, b in (("detras", math.pi, 2 * math.pi), ("delante", 0, math.pi)):
            if parte not in ("todo", p): continue
            for w, cc in ((104, INK), (86, c)): cr.new_path(); ell(cr, 0, 0, 230, 74, a, b); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, cc); cr.set_line_width(w); cr.stroke()
            for i in range(4): k = a + (i + .5) * math.pi / 4; cr.new_path(); ell(cr, 0, 0, 230, 74, k - .09, k + .09); cr.set_line_cap(cairo.LINE_CAP_BUTT); col(cr, INK); cr.set_line_width(86); cr.stroke()
def contenedor(cr, x, y, s=1.0, c=(84, 112, 92)):
    """Contenedor de basura grande; (x,y) = centro de la base."""
    with at(cr, x, y, s):
        [(ell(cr, q, -14, 26, 26), ink(cr, INK, 6)) for q in (-200, 200)]; poly(cr, [(-270, -330), (270, -330), (240, -30), (-240, -30)]); ink(cr, c, 11); [line(cr, [(q, -300), (q * .92, -56)], 8, dark(c, .7)) for q in (-160, -54, 54, 160)]; rr(cr, -300, -372, 600, 54, 14); ink(cr, dark(c, .8), 10); [(cr.rectangle(q - 20, -240, 40, 54), ink(cr, GREY, 7)) for q in (-262, 262)]
def helicoptero(cr, x, y, s=1.0, t=0.0, c=NAVY):
    with at(cr, x, y + 10 * math.sin(t * 5), s, -.05):
        poly(cr, [(120, -40), (380, -70), (380, -40), (120, 40)]); ink(cr, c, 9); ell(cr, 384, -60, 14, 66 * abs(math.sin(t * 30)) + 8); ink(cr, GREY, 6); line(cr, [(0, -100), (0, -150)], 16); k = 330 * (.55 + .45 * abs(math.cos(t * 26))); line(cr, [(-k, -152), (k, -152)], 17); ell(cr, 0, 0, 180, 104); ink(cr, c, 11)
        cr.move_to(-172, 6); cr.curve_to(-160, -70, -90, -92, -30, -88); cr.line_to(-30, 6); cr.close_path(); ink(cr, (168, 196, 200), 7); text(cr, "POLICÍA", 64, 24, 48, "Anton", WHITE); [line(cr, [(q, 96), (q, 136)], 10) for q in (-70, 70)]; line(cr, [(-140, 138), (140, 138)], 14)
def botella(cr, x, y, s=1.0, rot=0.0, c=(206, 128, 62)):
    """Botella de bebida deportiva; (x,y) = base."""
    with at(cr, x, y, s, rot): cr.move_to(-62, 0); cr.line_to(-66, -190); cr.curve_to(-64, -240, -30, -240, -28, -276); cr.line_to(28, -276); cr.curve_to(30, -240, 64, -240, 66, -190); cr.line_to(62, 0); cr.close_path(); ink(cr, (196, 214, 210), 9, True); cr.save(); cr.clip(); cr.rectangle(-80, -96, 160, 100); col(cr, c); cr.fill(); cr.restore(); cr.new_path(); cr.rectangle(-65, -176, 130, 70); ink(cr, OLIVE, 7); rr(cr, -36, -314, 72, 44, 8); ink(cr, RED, 8)
def limon(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot): cr.move_to(-190, 0); cr.curve_to(-150, -20, -120, -120, 0, -120); cr.curve_to(120, -120, 150, -20, 190, 0); cr.curve_to(150, 20, 120, 120, 0, 120); cr.curve_to(-120, 120, -150, 20, -190, 0); cr.close_path(); ink(cr, (226, 200, 76), 11); [(ell(cr, a, b, 5, 5), col(cr, dark((226, 200, 76), .7)), cr.fill()) for a, b in ((-70, -40), (-20, -76), (50, -56), (80, 10), (30, 60), (-50, 50))]

# ---------- Short G9: cámaras, zumo y foto instantánea ----------
AMARILLO = (226, 200, 76)
def camara(cr, x, y, s=1.0, rot=0.0, t=0.0):
    """Cámara de vigilancia que mira a la izquierda; (x,y) = centro del cuerpo. rot > 0 la inclina hacia arriba."""
    with at(cr, x, y, s): cr.rectangle(60, -190, 34, 170); ink(cr, GREY, 9); rr(cr, 10, -214, 134, 36, 8); ink(cr, dark(GREY, .8), 9)
    with at(cr, x, y, s, rot):
        rr(cr, -130, -64, 280, 128, 20); ink(cr, BONE, 11); rr(cr, -160, -84, 320, 34, 12); ink(cr, dark(BONE, .82), 9); rr(cr, -190, -46, 74, 92, 12); ink(cr, (52, 56, 66), 9)
        ell(cr, -192, 0, 22, 38); ink(cr, (120, 160, 176), 8); ell(cr, 104, 14, 15, 15); ink(cr, RED if t % .8 < .5 else dark(RED, .5), 6)
def medio_limon(cr, x, y, s=1.0, rot=0.0):
    """Medio limón con el corte hacia abajo."""
    with at(cr, x, y, s, rot): cr.move_to(-92, 0); cr.curve_to(-92, -96, -30, -110, 0, -136); cr.curve_to(30, -110, 92, -96, 92, 0); cr.close_path(); ink(cr, AMARILLO, 9); ell(cr, 0, 0, 92, 26); ink(cr, light(AMARILLO, .55), 8); [line(cr, [(0, 0), (76 * math.cos(a), 20 * math.sin(a))], 4, dark(AMARILLO, .8)) for a in np.arange(0, 6.2, .785)]
def gota(cr, x, y, r=13, c=(240, 224, 130)): cr.move_to(x, y - 2 * r); cr.curve_to(x + r * 1.3, y, x + r, y + r, x, y + r); cr.curve_to(x - r, y + r, x - r * 1.3, y, x, y - 2 * r); cr.close_path(); ink(cr, c, 5)
def mojado(cr, x, y, s=1.0, t=0.0, look=(0, 0), walk=None, tilt=0.0):
    """Gotas de zumo sobre la cara de un toon dibujado con los mismos x, y, s, t, look, walk y tilt."""
    bob = abs(math.sin(walk)) * 14 if walk is not None else 4 * math.sin(t * 5 + x)
    with at(cr, x, y, s):
        cr.translate(0, -bob - 300); cr.rotate(tilt); cr.translate(0, -112)
        for i, (a, b) in enumerate(((-92, 20), (-66, 74), (72, 66), (96, 16), (-34, 104), (44, 106))): gota(cr, a, b + 12 * ((t * .9 + i * .37) % 1), 10)
def polaroid(cr, x, y, s=1.0, rot=0.0, dentro=None, c=(150, 176, 176)):
    """Foto instantánea de 420×500; dentro(cr) dibuja la imagen con (0,0) en su centro (360×350)."""
    with at(cr, x, y, s, rot):
        cr.rectangle(-198, -236, 420, 500); col(cr, INK, .35); cr.fill(); cr.rectangle(-210, -250, 420, 500); ink(cr, WHITE, 10); cr.save(); cr.translate(0, -45); cr.rectangle(-180, -175, 360, 350); ink(cr, c, 8, True); cr.clip()
        if dentro: dentro(cr)
        cr.restore(); cr.new_path()
def instantanea(cr, x, y, s=1.0, rot=0.0, flash=0.0):
    """Cámara de fotos instantáneas de frente."""
    with at(cr, x, y, s, rot):
        poly(cr, [(-150, 90), (-130, -70), (130, -70), (150, 90)]); ink(cr, BONE, 10); rr(cr, -130, -140, 260, 76, 14); ink(cr, (52, 56, 66), 10); rr(cr, -112, -124, 90, 44, 8); ink(cr, light(GOLD, .5), 7); ell(cr, 66, -102, 20, 20); ink(cr, (120, 160, 176), 6)
        ell(cr, 0, 10, 58, 58); ink(cr, INK, 8); ell(cr, 0, 10, 34, 34); ink(cr, (120, 160, 176), 7); [(cr.rectangle(-150 + i * 60, 90, 60, 22), col(cr, cc), cr.fill()) for i, cc in enumerate((RED, GOLD, OLIVE, TEAL, NAVY))]; cr.rectangle(-150, 90, 300, 22); ink(cr, None, 7)
        if flash > 0: R = np.random.default_rng(3); poly(cr, [((-67 + (420 if i % 2 else 150) * flash * math.cos(i * .3927)), -102 + (420 if i % 2 else 150) * flash * math.sin(i * .3927)) for i in range(16)]); col(cr, WHITE, .85); cr.fill()
def vigilancia(cr, t, rotulo="CÁM 01", hora="", a=.34):
    """Convierte lo ya dibujado en imagen de cámara de seguridad: tinte verde, líneas, esquinas y REC."""
    cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, (34, 120, 74), a); cr.fill(); col(cr, INK, .13); [cr.rectangle(-W, y, 3 * W, 5) for y in range(0, H, 16)]; cr.fill()
    for q, r in ((-1, -1), (1, -1), (-1, 1), (1, 1)): X, Y = 540 + q * 455, 745 + r * 485; line(cr, [(X - q * 90, Y), (X, Y), (X, Y - r * 90)], 13, WHITE)
    if t % 1 < .6: ell(cr, 158, 330, 20, 20); ink(cr, RED, 5)
    text(cr, "REC", 195, 330, 66, "Anton", WHITE, 6, align=0); text(cr, rotulo, 930, 330, 60, "Anton", WHITE, 6, align=1)
    if hora: text(cr, hora, 930, 1165, 60, "Anton", WHITE, 6, align=1)

# ---------- Short G10: juicio al bocadillo ----------
PAN = (206, 150, 84)
def bocata(cr, x, y, s=1.0, rot=0.0, expr="normal", look=(0, 0), t=0.0, brazos=None, cara=True, mord=True):
    """Medio bocadillo de salami con cara, 420×330; (x,y) = base. expr: normal susto triste feliz enfado. brazos = ((xi,yi),(xd,yd)) desde la base."""
    b = 4 * math.sin(t * 5)
    with at(cr, x, y, s, rot):
        ell(cr, 0, 2, 210, 18); col(cr, INK, .25); cr.fill()
        if brazos: [(limb(cr, (q * 180, -110), ((q * 180 + h[0]) / 2 + q * 26, (h[1] - 110) / 2 + 26), h, 26, PAN), ell(cr, h[0], h[1], 25, 25), ink(cr, WHITE, 7)) for q, h in zip((-1, 1), brazos)]
        rr(cr, -200, -66, 392, 66, 30); ink(cr, PAN, 10)
        poly(cr, [(-212, -68)] + [(-212 + 35 * i, -48 if i % 2 else -70) for i in range(13)] + [(204, -92), (-204, -92)]); ink(cr, OLIVE, 7)
        for i in range(5): ell(cr, -152 + 76 * i, -92, 50, 22); ink(cr, (164, 62, 58), 7); [(ell(cr, -152 + 76 * i + q, -92 + p, 6, 4), col(cr, BONE), cr.fill()) for q, p in ((-22, -3), (4, 7), (24, -4))]
        cr.save(); cr.translate(0, b); cr.move_to(-206, -104); cr.curve_to(-222, -330, 180, -330, 196, -214)
        if mord: cr.curve_to(150, -224, 138, -186, 168, -174); cr.curve_to(126, -164, 134, -122, 176, -104)
        else: cr.curve_to(206, -170, 204, -130, 198, -104)
        cr.close_path(); ink(cr, PAN, 10); [line(cr, [(q, p), (q + 34, p - 14)], 8, dark(PAN, .72)) for q, p in ((-150, -222), (-86, -246), (54, -252), (106, -240))]
        if cara:
            big = 1.25 if expr == "susto" else 1
            for q in (-1, 1):
                ex = -26 + q * 40
                if (int(t * 30 + x) % 97) < 4: line(cr, [(ex - 22, -186), (ex, -178), (ex + 22, -186)], 8); continue
                ell(cr, ex, -186, 28 * big, 32 * big); ink(cr, WHITE, 7); ell(cr, ex + look[0] * 13, -186 + look[1] * 14, 10, 12); col(cr, INK); cr.fill()
                if expr in ("triste", "enfado"): k = -1 if expr == "triste" else 1; line(cr, [(ex - q * 26, -228 + 12 * k), (ex + q * 24, -228 - 12 * k)], 10, dark(PAN, .45))
            cr.new_path()
            if expr == "susto": ell(cr, -26, -128, 15, 18); ink(cr, (120, 36, 36), 6)
            elif expr == "feliz": cr.arc(-26, -146, 32, .05, 3.09); cr.close_path(); ink(cr, (120, 36, 36), 7)
            elif expr == "triste": cr.arc(-26, -112, 26, 3.6, 5.8); col(cr, INK); cr.set_line_width(9); cr.stroke()
            else: line(cr, [(-48, -132), (-4, -132)], 8)
        cr.restore()
def tique(cr, x, y, s=1.0, rot=0.0, cara=False, t=0.0, hora="12:56", expr="susto"):
    """Tique de compra de 300×520 centrado en (x,y)."""
    with at(cr, x, y, s, rot):
        B = [(150 - 30 * i, 260 if i % 2 else 236) for i in range(11)]
        cr.save(); cr.translate(12, 14); poly(cr, [(-150, -260), (150, -260)] + B); col(cr, INK, .35); cr.fill(); cr.restore(); poly(cr, [(-150, -260), (150, -260)] + B); ink(cr, WHITE, 9)
        text(cr, "TIENDA", 0, -212, 56, "Anton", INK); line(cr, [(-124, -168), (124, -168)], 5, INK, [14, 12])
        if cara:
            for q in (-1, 1): ell(cr, q * 46, -80, 30, 36); ink(cr, WHITE, 7); ell(cr, q * 46 + 8 * math.sin(t * 5), -80, 9, 11); col(cr, INK); cr.fill()
            cr.new_path(); ell(cr, 0, 2, 17, 22); ink(cr, (120, 36, 36), 6)
        else: text(cr, "SALAMI", -30, -112, 64, "Anton", RED, maxw=190); [line(cr, [(-120, -50 + 40 * i), (40 - 30 * (i % 2), -50 + 40 * i)], 7, (170, 164, 150)) for i in range(3)]; [line(cr, [(84, -112 + 40 * i), (124, -112 + 40 * i)], 7, GREY) for i in range(5) if i]
        line(cr, [(-124, 74), (124, 74)], 5, INK, [14, 12]); text(cr, hora, 0, 136, 88, "Anton", INK); [(cr.rectangle(-110 + 22 * i, 192, 6 + 6 * (i * 5 % 3), 30), col(cr, INK), cr.fill()) for i in range(11)]
def arbol(cr, x, y, s=1.0, c=(88, 104, 72)):
    """Árbol de copa redonda; (x,y) = base."""
    with at(cr, x, y, s): poly(cr, [(-30, 0), (-20, -330), (20, -330), (30, 0)]); ink(cr, (98, 72, 54), 9); ell(cr, 0, -430, 150, 190); ink(cr, c, 10); [(cr.new_path(), cr.arc(a, b, 34, 3.4, 5.6), col(cr, dark(c, .7)), cr.set_line_width(7), cr.stroke()) for a, b in ((-60, -480), (30, -540), (60, -400), (-30, -360))]
def bosque(cr, c=(150, 170, 156), y=1090):
    """Claro de un bosque; y = línea del suelo."""
    bg(cr, c); [(cr.rectangle(q, -60, 34, y + 60), col(cr, dark(c, .78)), cr.fill()) for q in (20, 190, 330, 480, 650, 800, 1000)]
    [arbol(cr, q, y + 20, e, k) for q, e, k in ((60, 1.45, (88, 104, 72)), (1030, 1.55, (78, 96, 70)), (330, 1.05, (104, 118, 80)), (770, 1.1, (96, 110, 78)))]; cr.rectangle(-W, y, 3 * W, H); ink(cr, (118, 104, 72), 10); [line(cr, [(q, y + 60 + (q * 7) % 150), (q + 26, y + 44 + (q * 7) % 150)], 8, (156, 104, 58)) for q in range(30, 1080, 95)]
def estrado(cr, x, y, w=560, h=420, c=WOOD):
    """Tribuna de madera del juzgado; (x,y) = centro del borde superior."""
    cr.rectangle(x - w / 2, y, w, h); ink(cr, c, 11); n = max(2, int(w / 190)); q = w / n; [(rr(cr, x - w / 2 + q * i + 24, y + 62, q - 48, h - 110, 8), ink(cr, dark(c, .82), 7)) for i in range(n)]; rr(cr, x - w / 2 - 26, y - 22, w + 52, 50, 10); ink(cr, light(c, .15), 10)
def sala(cr, c=(116, 92, 86)):
    """Sala de juicios: paneles, balanza y suelo."""
    room(cr, c, (92, 66, 50), 1190, False); [(rr(cr, 40 + 260 * i, 330, 210, 760, 10), ink(cr, dark(c, .86), 7)) for i in range(4)]
def balanza(cr, x, y, s=1.0, k=0.0):
    with at(cr, x, y, s):
        line(cr, [(0, -150), (0, 130)], 24); line(cr, [(0, -150), (0, 130)], 11, GOLD); rr(cr, -80, 120, 160, 30, 10); ink(cr, GOLD, 8); a = (-170, -120 + 40 * k); b = (170, -120 - 40 * k); line(cr, [a, b], 22); line(cr, [a, b], 10, GOLD)
        for q in (a, b): line(cr, [q, (q[0] - 64, q[1] + 120)], 6); line(cr, [q, (q[0] + 64, q[1] + 120)], 6); cr.arc(q[0], q[1] + 118, 74, 0, math.pi); cr.close_path(); ink(cr, GOLD, 8)
def adn(cr, x, y, h=600, w=90, t=0.0, c=(RED, TEAL)):
    """Doble hélice vertical centrada en (x,y)."""
    N = 40; P = [[(x + w * math.sin(i / N * 9 + t * 3 + f), y - h / 2 + h * i / N) for i in range(N + 1)] for f in (0, math.pi)]
    for i in range(1, N, 3): line(cr, [P[0][i], P[1][i]], 18); line(cr, [P[0][i], P[1][i]], 8, BONE)
    for p, k in zip(P, c): line(cr, p, 34); line(cr, p, 20, k)

# ---------- Short G11: barriles de sirope, invierno en Quebec ----------
SIR = (176, 98, 40); AGUA_ = (112, 166, 190); METAL = (150, 176, 190); NIEVE = (228, 234, 232)
def hoja(cr, x, y, s=1.0, c=RED, rot=0.0, w=7):
    """Hoja de arce de ~200 px centrada en (x,y)."""
    P = [(0, -100), (18, -62), (46, -76), (38, -22), (70, -50), (78, -28), (104, -34), (90, 0), (100, 12), (50, 46), (54, 66), (6, 58)]
    with at(cr, x, y, s, rot): poly(cr, P + [(6, 100), (-6, 100)] + [(-a, b) for a, b in P[::-1]][:-1]); ink(cr, c, w)
def bidon(cr, x, y, s=1.0, rot=0.0, nivel=None, c=SIR, oxido=False, abierto=False, t=0.0, metal=METAL, cara=None, look=(0, 0)):
    """Barril metálico de sirope, 240×340; (x,y) = centro de la base. nivel 0–1 = se ve por dentro lo que lleva (color c). cara = susto | feliz | triste."""
    with at(cr, x, y, s, rot):
        cr.move_to(-120, -320); cr.line_to(-120, -14); cr.curve_to(-90, 14, 90, 14, 120, -14); cr.line_to(120, -320); cr.close_path(); ink(cr, metal, 10, True); cr.save(); cr.clip(); cr.rectangle(64, -340, 80, 380); col(cr, INK, .13); cr.fill(); cr.rectangle(-104, -340, 16, 380); col(cr, WHITE, .4); cr.fill()
        if oxido: [(ell(cr, a, b, p, q), col(cr, (158, 84, 44)), cr.fill(), ell(cr, a, b, p * .6, q * .5), col(cr, (122, 60, 34)), cr.fill()) for a, b, p, q in ((-70, -40, 50, 34), (60, -80, 40, 30), (-96, -190, 26, 44), (90, -230, 34, 26), (10, -8, 60, 18), (30, -290, 40, 16))]; [line(cr, [(a, b), (a, b + 46)], 9, (158, 84, 44)) for a, b in ((-70, -20), (60, -66), (-20, -276))]
        cr.restore(); cr.new_path()
        for q in (-214, -108): cr.move_to(-122, q); cr.curve_to(-90, q + 24, 90, q + 24, 122, q); col(cr, INK); cr.set_line_width(17); cr.stroke(); cr.move_to(-120, q); cr.curve_to(-90, q + 24, 90, q + 24, 120, q); col(cr, light(metal, .3)); cr.set_line_width(6); cr.stroke()
        if nivel is not None:
            cr.save(); rr(cr, -84, -286, 168, 266, 22); ink(cr, (52, 56, 64), 9, True); cr.clip(); y0 = -20 - 262 * nivel
            if nivel > .01: cr.move_to(-100, 0); [cr.line_to(-100 + 20 * i, y0 + 6 * math.sin(t * 6 + i)) for i in range(11)]; cr.line_to(100, 0); cr.close_path(); ink(cr, c, 6); cr.rectangle(-70, y0 + 24, 12, 400); col(cr, WHITE, .35); cr.fill()
            cr.restore(); cr.new_path(); rr(cr, -84, -286, 168, 266, 22); ink(cr, None, 9)
        elif cara:
            for q in (-1, 1): ell(cr, q * 44, -196, 28, 33); ink(cr, WHITE, 7); ell(cr, q * 44 + look[0] * 13, -196 + look[1] * 14, 10, 12); col(cr, INK); cr.fill()
            cr.new_path()
            if cara == "susto": ell(cr, 0, -120, 17, 21); ink(cr, (120, 36, 36), 6)
            elif cara == "feliz": cr.arc(0, -140, 34, .05, 3.09); cr.close_path(); ink(cr, (120, 36, 36), 7)
            else: cr.arc(0, -96, 28, 3.6, 5.8); col(cr, INK); cr.set_line_width(9); cr.stroke()
        else: hoja(cr, 0, -160, .62)
        ell(cr, 0, -320, 120, 28); ink(cr, (44, 46, 54) if abierto else light(metal, .25), 10)
        if not abierto: ell(cr, 54, -322, 20, 7); ink(cr, GREY, 5)
def cubo(cr, x, y, s=1.0, rot=0.0, c=AGUA_):
    """Cubo de metal lleno; (x,y) = centro de la base."""
    with at(cr, x, y, s, rot): cr.new_path(); cr.arc(0, -120, 84, math.pi, 2 * math.pi); col(cr, INK); cr.set_line_width(11); cr.stroke(); poly(cr, [(-86, -126), (86, -126), (62, 0), (-62, 0)]); ink(cr, GREY, 10); line(cr, [(-72, -52), (72, -52)], 6, dark(GREY, .7)); ell(cr, 0, -126, 86, 22); ink(cr, c or (52, 56, 64), 9)
def chorro(cr, x, y, h, w=46, t=0.0, c=AGUA_):
    """Chorro vertical que cae de (x,y) a (x,y+h)."""
    cr.move_to(x - w * .5, y); [cr.line_to(x - w * .5 + 5 * math.sin(t * 22 + i), y + h * i / 8) for i in range(9)]; [cr.line_to(x + w * .5 + 5 * math.sin(t * 22 + i + 2), y + h * i / 8) for i in range(8, -1, -1)]; cr.close_path(); ink(cr, c, 8); [line(cr, [(x - 6, y + (t * 600 + 130 * i) % max(h - 40, 1)), (x - 6, y + (t * 600 + 130 * i) % max(h - 40, 1) + 34)], 7, WHITE) for i in range(3)]
def tortitas(cr, x, y, s=1.0, n=4, k=1.0, cs=SIR):
    """Pila de tortitas en un plato; (x,y) = base. k = 0–1 lo que ha caído de sirope (cs)."""
    with at(cr, x, y, s):
        ell(cr, 0, -14, 290, 40); ink(cr, WHITE, 10); ell(cr, 0, -22, 210, 24); ink(cr, BONE, 5)
        for i in range(n): b = -34 - 52 * i; rr(cr, -190 + 8 * (i % 2), b - 50, 380, 56, 28); ink(cr, (206, 146, 78), 9); line(cr, [(-160, b - 16), (160, b - 16)], 9, (236, 196, 128))
        T = -34 - 52 * n + 4
        if k > .02:
            for q, h in ((-150, 90), (-70, 170), (30, 110), (120, 190)): rr(cr, q - 24, T - 6, 48, 30 + h * k, 24); ink(cr, cs, 8)
            ell(cr, 0, T, 176, 30); ink(cr, cs, 8)
        poly(cr, [(-44, T - 44), (30, T - 56), (52, T - 18), (-28, T - 2)]); ink(cr, (246, 218, 122), 8)
def camion(cr, x, y, s=1.0, t=0.0, c=RED, carga=0, flip=False, anda=True):
    """Camión de caja abierta por el lado con carga barriles; (x,y) = suelo bajo el centro. Mira a la derecha."""
    with at(cr, x, y + (3 * math.sin(t * 34) if anda else 0), sx=-s if flip else s, sy=s):
        ell(cr, 0, 4, 420, 18); col(cr, INK, .25); cr.fill(); rr(cr, -420, -350, 560, 290, 14); ink(cr, BONE, 11); cr.rectangle(-396, -326, 512, 236); ink(cr, (70, 66, 66), 8); [bidon(cr, -318 + 118 * i, -92, .46, .02 * math.sin(t * 20 + i)) for i in range(carga)]
        cr.move_to(150, -60); cr.line_to(150, -300); cr.line_to(270, -300); cr.curve_to(300, -290, 320, -210, 330, -180); cr.line_to(400, -166); cr.line_to(410, -60); cr.close_path(); ink(cr, c, 11); poly(cr, [(190, -270), (262, -270), (298, -182), (190, -182)]); ink(cr, (168, 196, 200), 7); ell(cr, 398, -118, 13, 18); ink(cr, GOLD, 5)
        for q in (-320, -200, 280): ell(cr, q, -44, 52, 52); ink(cr, INK, 7); ell(cr, q, -44, 23, 23); ink(cr, GREY, 5)
def pino(cr, x, y, s=1.0, nieve=True, c=(74, 98, 82)):
    with at(cr, x, y, s):
        cr.rectangle(-18, -70, 36, 70); ink(cr, WOOD, 8)
        for i in range(3): b, w = -56 - 110 * i, 150 - 36 * i; poly(cr, [(-w, b), (0, b - 190), (w, b)]); ink(cr, c, 9); (poly(cr, [(-w * .42, b - 110), (0, b - 190), (w * .42, b - 110), (w * .16, b - 90), (0, b - 114), (-w * .18, b - 88)]), ink(cr, WHITE, 6)) if nieve else None
def invierno(cr, t=0.0, y=1090, cae=True, cielo=(146, 166, 178)):
    """Bosque nevado; y = línea del suelo."""
    bg(cr, cielo); [pino(cr, q, y + 16, e, True, k) for q, e, k in ((330, 1.15, (92, 114, 100)), (780, 1.2, (92, 114, 100)), (70, 1.7, (74, 98, 82)), (1020, 1.75, (74, 98, 82)))]; cr.rectangle(-W, y, 3 * W, H); ink(cr, NIEVE, 10)
    if cae: [(ell(cr, (137 * i + 40 * math.sin(t * 1.5 + i)) % 1120 - 20, (211 * i + t * 210) % 1350 - 40, 7 + i % 5, 7 + i % 5), col(cr, WHITE), cr.fill()) for i in range(34)]
def naveb(cr, y=1130, n=3, wall=(112, 120, 118), nivel=None, c=SIR, x0=-20, filas=4, skip=()):
    """Nave industrial con barriles apilados al fondo."""
    bg(cr, wall); [(cr.rectangle(q, -60, 26, y + 60), col(cr, dark(wall, .85)), cr.fill()) for q in range(20, 1080, 170)]; cr.rectangle(-W, y, 3 * W, H); ink(cr, (134, 126, 112), 10)
    for j in range(filas): [bidon(cr, x0 + 160 * i, y - 8 - 214 * j, .62, nivel=nivel, c=c) for i in range(8) if (i, j) not in skip]

# ---------- la corona inglesa (Short G12) ----------
def corona_real(cr, x, y, s=1.0, rot=0.0, k=0.0):
    """Corona inglesa con arcos, cruz y armiño; (x,y) = centro de la base. k = 0 entera … 1 aplastada a mazazos."""
    with at(cr, x, y, rot=rot, sx=s * (1 + .28 * k), sy=s * (1 - .62 * k)):
        cr.move_to(-128, -30); cr.curve_to(-190, -230, -60, -250, 0, -210); cr.curve_to(60, -250, 190, -230, 128, -30); cr.close_path(); ink(cr, (96, 50, 84), 10)
        for sx in (-1, 1): cr.move_to(sx * 128, -40); cr.curve_to(sx * 196, -250, sx * 60, -270, 0, -214); col(cr, INK); cr.set_line_width(42); cr.stroke_preserve(); col(cr, GOLD); cr.set_line_width(24); cr.stroke(); [(ell(cr, sx * a, b, 9, 9), ink(cr, WHITE, 4)) for a, b in ((148, -110), (142, -170), (104, -216), (54, -224))]
        ell(cr, 0, -236, 28, 28); ink(cr, GOLD, 8); poly(cr, [(-10, -262), (-10, -286), (-34, -286), (-34, -308), (-10, -308), (-10, -332), (10, -332), (10, -308), (34, -308), (34, -286), (10, -286), (10, -262)]); ink(cr, GOLD, 8)
        for q in (-84, 0, 84): poly(cr, [(q - 26, -56), (q - 38, -116), (q, -98), (q + 38, -116), (q + 26, -56)]); ink(cr, light(GOLD, .15), 8)
        rr(cr, -148, -82, 296, 52, 10); ink(cr, GOLD, 10); [joya(cr, q, -56, .32, 0, c) for q, c in ((-98, (120, 170, 110)), (-34, RED), (34, (140, 200, 210)), (98, RED))]
        rr(cr, -158, -34, 316, 48, 22); ink(cr, WHITE, 10); [(ell(cr, q, -8 + 6 * (-1) ** i, 6, 9), col(cr, INK), cr.fill()) for i, q in enumerate(range(-126, 140, 42))]
def orbe(cr, x, y, s=1.0, rot=0.0):
    """Orbe de oro con cruz; (x,y) = centro de la bola."""
    with at(cr, x, y, s, rot): poly(cr, [(-12, -96), (-12, -128), (-44, -128), (-44, -152), (-12, -152), (-12, -186), (12, -186), (12, -152), (44, -152), (44, -128), (12, -128), (12, -96)]); ink(cr, light(GOLD, .15), 8); ell(cr, 0, 0, 100, 100); ink(cr, GOLD, 11); cr.rectangle(-99, -14, 198, 30); ink(cr, light(GOLD, .3), 7); cr.rectangle(-14, -98, 28, 86); ink(cr, light(GOLD, .3), 7); [joya(cr, q, 2, .26, 0, c) for q, c in ((-56, RED), (0, (140, 200, 210)), (56, (120, 170, 110)))]
def cetro(cr, x, y, s=1.0, rot=0.0, parte="todo"):
    """Cetro de 760 px centrado en (x,y); parte = todo | arriba | abajo (serrado en dos)."""
    with at(cr, x, y, s, rot):
        if parte != "arriba": cr.rectangle(-15, 0, 30, 360); ink(cr, GOLD, 9); ell(cr, 0, 366, 30, 26); ink(cr, light(GOLD, .15), 8); cr.rectangle(-22, 190, 44, 26); ink(cr, RED, 7)
        if parte != "abajo": cr.rectangle(-15, -260, 30, 260); ink(cr, GOLD, 9); cr.rectangle(-22, -140, 44, 26); ink(cr, RED, 7); joya(cr, 0, -300, 1.0); poly(cr, [(-10, -352), (-10, -376), (-32, -376), (-32, -396), (-10, -396), (-10, -420), (10, -420), (10, -396), (32, -396), (32, -376), (10, -376), (10, -352)]); ink(cr, GOLD, 7)
def torre_londres(cr, x, y, s=1.0, c=(176, 168, 150)):
    """Fortaleza blanca con cuatro torrecillas; (x,y) = centro de la base, ~760 de ancho y ~700 de alto."""
    with at(cr, x, y, s):
        alm = lambda x0, x1, yy, n: [(cr.rectangle(x0 + (x1 - x0) * (2 * i) / (2 * n - 1), yy - 30, (x1 - x0) / (2 * n - 1), 34), ink(cr, c, 7)) for i in range(n)]
        alm(-300, 300, -470, 7); cr.rectangle(-300, -472, 600, 472); ink(cr, c, 11)
        for q in (-320, 320): cr.rectangle(q - 62, -560, 124, 560); ink(cr, light(c, .14), 11); cr.move_to(q - 74, -560); cr.curve_to(q - 74, -640, q - 20, -640, q, -700); cr.curve_to(q + 20, -640, q + 74, -640, q + 74, -560); cr.close_path(); ink(cr, (86, 98, 112), 10); line(cr, [(q, -700), (q, -750)], 8); poly(cr, [(q, -750), (q + 54, -734), (q, -716)]); ink(cr, RED, 6); [(rr(cr, q - 15, yy, 30, 60, 15), ink(cr, (56, 60, 72), 6)) for yy in (-500, -330, -170)]
        [(rr(cr, q - 20, yy, 40, 76, 20), ink(cr, (56, 60, 72), 7)) for q in (-170, 0, 170) for yy in (-400, -250)]; rr(cr, -66, -140, 132, 144, 60); ink(cr, (92, 60, 42), 10); line(cr, [(0, -136), (0, 0)], 6)
        [line(cr, [(a, b), (a + 46, b)], 5, dark(c, .8)) for a, b in ((-230, -300), (70, -430), (-90, -180), (200, -120), (-240, -90), (90, -290))]
def epoca(cr, x, y, s=1.0, flip=False, t=0.0, walk=None, rizos=5, muneco=None, **k):
    """toon con melena rizada del siglo XVII (del color de pelo). muneco = función que dibuja el cuerpo (por defecto, toon)."""
    bob = abs(math.sin(walk)) * 14 if walk is not None else 4 * math.sin(t * 5 + x); p = k.get("pelo", (58, 38, 26)); q = k.get("tilt", 0)
    with at(cr, x, y - bob * s, s):
        with at(cr, 0, -300, 1, -q if flip else q): ell(cr, 0, -150, 152, 128); ink(cr, p, 9); [(ell(cr, sx * (138 + 8 * (i % 2)), -156 + 50 * i, 46, 40), ink(cr, p, 8)) for i in range(rizos) for sx in (-1, 1)]
    (muneco or toon)(cr, x, y, s, flip=flip, t=t, walk=walk, **k)
def rey(cr, x, y, s=1.0, corona=0.0, t=0.0, tilt=0.0, **k):
    """Rey con capa de armiño y melena negra. corona = lo aplastada que está la que lleva (None = sin corona)."""
    def capa(c): poly(c, [(-70, -296), (70, -296), (112, -232), (40, -200), (0, -238), (-40, -200), (-112, -232)]); ink(c, WHITE, 8); [(ell(c, a, b, 6, 10), col(c, INK), c.fill()) for a, b in ((-72, -250), (-44, -270), (72, -250), (44, -270), (-60, -222), (60, -222))]
    d = dict(ropa=(134, 46, 62), pant=(60, 44, 60), pelo=(44, 34, 36), bigote="fino", traje="liso", delante=capa); d.update(k); epoca(cr, x, y, s, t=t, tilt=tilt, **d)
    if corona is not None:
        b = 4 * math.sin(t * 5 + x); f = -1 if k.get("flip") else 1
        with at(cr, x, y - b * s, s):
            with at(cr, 0, -300, 1, f * tilt): corona_real(cr, 0, -196, .84, 0, corona)
def guantes(cr, x, y, s=1.0, rot=0.0, c=(196, 150, 96)):
    """Par de guantes de cuero atados con un lazo."""
    for dx, r, f in ((-54, -.16, 1), (54, .16, -1)):
        with at(cr, x + dx * s, y, rot=rot + r, sx=s * f, sy=s):
            cr.move_to(-58, 130); cr.line_to(-44, 20); cr.curve_to(-60, -20, -56, -60, -52, -120); cr.curve_to(-48, -146, -26, -146, -26, -118); cr.line_to(-24, -60); cr.line_to(-18, -146); cr.curve_to(-14, -170, 8, -170, 10, -146); cr.line_to(10, -60); cr.line_to(20, -128); cr.curve_to(26, -150, 46, -146, 46, -122); cr.line_to(46, -30); cr.curve_to(70, -50, 92, -70, 104, -48); cr.curve_to(104, -20, 66, 20, 46, 36); cr.line_to(58, 130); cr.close_path(); ink(cr, c, 10); cr.rectangle(-64, 104, 128, 44); ink(cr, light(c, .35), 9)
    with at(cr, x, y + 70 * s, s, rot): [(cr.move_to(0, 0), cr.curve_to(sx * 40, -60, sx * 100, -40, sx * 84, 6), cr.curve_to(sx * 100, 40, sx * 40, 44, 0, 0), ink(cr, RED, 8)) for sx in (-1, 1)]; ell(cr, 0, 0, 20, 20); ink(cr, RED, 8)
def sierra(cr, x, y, s=1.0, rot=0.0):
    """Sierra de mano; el mango queda a la derecha."""
    with at(cr, x, y, s, rot): poly(cr, [(-300, -8), (150, -50), (150, 50), (-300, 28)] + []); ink(cr, (176, 184, 188), 9); poly(cr, [(p, 28 + (p + 300) * .049 + (0 if i % 2 else 24)) for i, p in enumerate(range(-300, 151, 25))], False); col(cr, INK); cr.set_line_width(7); cr.stroke(); rr(cr, 140, -76, 130, 150, 34); ink(cr, WOOD, 10); rr(cr, 178, -36, 54, 70, 22); ink(cr, (70, 60, 60), 7)
def bombones(cr, x, y, s=1.0, rot=0.0, dentro=None):
    """Caja de bombones abierta vista de frente, 520×360 centrada en (x,y). dentro = posición del que es un diamante."""
    with at(cr, x, y, s, rot):
        rr(cr, -260, -180, 520, 360, 24); ink(cr, (158, 60, 74), 12); rr(cr, -232, -152, 464, 304, 14); ink(cr, BONE, 8)
        for i in range(6): a, b = -150 + 150 * (i % 3), -74 + 148 * (i // 3); ell(cr, a, b, 62, 62); ink(cr, GOLD, 7); joya(cr, a, b, .8) if dentro is not None and i in dentro else (ell(cr, a, b, 44, 42), ink(cr, (96, 58, 42), 7), line(cr, [(a - 22, b - 8), (a, b - 20), (a + 22, b - 8)], 6, (150, 100, 74)))
