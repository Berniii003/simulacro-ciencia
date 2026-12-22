"""Estilo «con personaje» de los Shorts de SIMULACRO: DUMI, un muñeco de pruebas de choque, y sus escenarios.
Un plano por frase. Cada módulo decora sus escenas con @esc(globals()); la función recibe (cr, t, lt, d): tiempo total, tiempo en el plano y duración del plano."""
import math, functools, numpy as np, cairocffi as cairo
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp

INK = (24, 20, 34); AMBAR = (255, 178, 40); CIAN = (70, 214, 232); BLANCO = (250, 248, 240); ROJO = (236, 72, 60)
GRIS = (150, 156, 170); NOCHE = (18, 20, 52); AZUL = (54, 92, 190); VERDE = (96, 180, 92); PIEL = (255, 190, 62)
TAU = 6.28319

# ---------- básicos ----------
def esc(g, brillo=0.10):
    def deco(fn):
        def sc(t, lt, s):
            su, cr = surf(); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            fn(cr, t, lt, s["end"] - s["start"]); return glow(to_bgr(su), brillo)
        g["sc_" + fn.__name__] = sc; return sc
    return deco

def col(cr, c, a=1.0): cr.set_source_rgba(c[0] / 255, c[1] / 255, c[2] / 255, a)
def osc(c, f=.75): return tuple(int(v * f) for v in c)
def cla(c, f=.35): return tuple(int(v + (255 - v) * f) for v in c)
def rebote(x):
    x = min(max(x, 0), 1); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def pinta(cr, c, w=8, a=1.0, tinta=INK):
    col(cr, c, a); cr.fill_preserve() if w else cr.fill()
    if w: col(cr, tinta, a); cr.set_line_width(w); cr.stroke()
def elipse(cr, x, y, rx, ry, a0=0, a1=TAU):
    cr.save(); cr.translate(x, y); cr.scale(max(rx, .01), max(ry, .01)); cr.new_sub_path(); cr.arc(0, 0, 1, a0, a1); cr.restore()
def caja(cr, x, y, w, h, r=16):
    r = min(r, w / 2, h / 2); cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -TAU / 4, 0); cr.arc(x + w - r, y + h - r, r, 0, TAU / 4)
    cr.arc(x + r, y + h - r, r, TAU / 4, TAU / 2); cr.arc(x + r, y + r, r, TAU / 2, TAU * .75); cr.close_path()
def poli(cr, p):
    cr.move_to(*p[0]); [cr.line_to(*q) for q in p[1:]]; cr.close_path()
def linea(cr, p, w=8, c=INK, a=1.0):
    cr.move_to(*p[0]); [cr.line_to(*q) for q in p[1:]]; col(cr, c, a); cr.set_line_width(w); cr.stroke()
def halo(cr, x, y, r, c, a=.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = [v / 255 for v in c]
    g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(1, *k, 0); cr.arc(x, y, r, 0, TAU); cr.set_source(g); cr.fill()
def grad(cr, c0, c1, y0=0, y1=H, x=-W, y=-H, w=3 * W, h=3 * H):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *[v / 255 for v in c0]); g.add_color_stop_rgb(1, *[v / 255 for v in c1])
    cr.rectangle(x, y, w, h); cr.set_source(g); cr.fill()
class en:
    """with en(cr, x, y, escala, giro): dibuja con el origen en (x, y)."""
    def __init__(s, cr, x=0, y=0, e=1.0, r=0.0, ex=None): s.a = (cr, x, y, e, r, ex)
    def __enter__(s):
        cr, x, y, e, r, ex = s.a; cr.save(); cr.translate(x, y); cr.rotate(r); cr.scale((ex if ex is not None else 1) * max(e, .001), max(e, .001))
    def __exit__(s, *_): s.a[0].restore()
class camara:
    """Acercamiento continuo de z0 a z1 hacia (x, y) durante el plano, con temblor opcional."""
    def __init__(s, cr, lt, d, z0=1.0, z1=1.1, x=540, y=900, temblor=0): s.a = (cr, lt, d, z0, z1, x, y, temblor)
    def __enter__(s):
        cr, lt, d, z0, z1, x, y, m = s.a; z = lerp(z0, z1, ease(lt / max(d, .1))); cr.save()
        cr.translate(x + m * math.sin(lt * 61), y + m * math.cos(lt * 53)); cr.scale(z, z); cr.translate(-x, -y)
    def __exit__(s, *_): s.a[0].restore()
def texto(cr, s, x, y, tam=90, c=BLANCO, borde=14, giro=0.0, e=1.0, a=1.0):
    with en(cr, x, y, e, giro):
        cr.select_font_face("Archivo Black"); cr.set_font_size(tam); xb, yb, w, h, _, _ = cr.text_extents(s)
        cr.move_to(-w / 2 - xb, -h / 2 - yb); cr.text_path(s)
        if borde: col(cr, INK, a); cr.set_line_width(borde); cr.stroke_preserve()
        col(cr, c, a); cr.fill()
def cartel(cr, s, x, y, lt=1.0, tam=64, c=AMBAR, tc=INK, giro=-.03):
    """Rótulo de color que entra con rebote."""
    k = rebote(lt / .3)
    if k <= 0: return
    with en(cr, x, y, k, giro):
        cr.select_font_face("Archivo Black"); cr.set_font_size(tam); xb, yb, w, h, _, _ = cr.text_extents(s)
        caja(cr, -w / 2 - 34, -tam * .75, w + 68, tam * 1.5, 22); pinta(cr, c, 9)
        cr.move_to(-w / 2 - xb, -h / 2 - yb); cr.text_path(s); col(cr, tc); cr.fill()
def flecha(cr, x0, y0, x1, y1, w=22, c=AMBAR, k=1.0):
    x1, y1 = lerp(x0, x1, k), lerp(y0, y1, k); an = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    if L < 5: return
    with en(cr, x0, y0, 1, an):
        q = min(L, w * 2.2); poli(cr, [(0, -w / 2), (L - q, -w / 2), (L - q, -w * 1.3), (L, 0), (L - q, w * 1.3), (L - q, w / 2), (0, w / 2)]); pinta(cr, c, 7)
def rayos(cr, x, y, c=BLANCO, t=0, r0=420, n=30, a=.5):
    rng = np.random.default_rng(int(t * 12))
    for i in range(n):
        an = TAU * (i + rng.random() * .6) / n; r = r0 * (1 + .25 * rng.random())
        with en(cr, x, y, 1, an): poli(cr, [(r, 0), (r + 1500, -16), (r + 1500, 16)]); col(cr, c, a); cr.fill()
def estallido(cr, x, y, r, k=1.0, c=AMBAR, c2=BLANCO, n=12, giro=0.0):
    if k <= 0: return
    with en(cr, x, y, k, giro):
        for q, cc, w in ((1.0, c, 9), (.62, c2, 0)):
            poli(cr, [(r * q * (1 if i % 2 == 0 else .62) * math.cos(TAU * i / (2 * n)), r * q * (1 if i % 2 == 0 else .62) * math.sin(TAU * i / (2 * n))) for i in range(2 * n)]); pinta(cr, cc, w)

# ---------- DUMI ----------
def diana(cr, x, y, r, w=5):
    elipse(cr, x, y, r, r); pinta(cr, BLANCO, w)
    for a in (0, TAU / 2): cr.move_to(x, y); cr.arc(x, y, r * .84, a, a + TAU / 4); cr.close_path(); col(cr, INK); cr.fill()

def brazo(cr, x0, y0, x1, y1, c, w=40, comba=.18):
    mx, my = (x0 + x1) / 2 - (y1 - y0) * comba, (y0 + y1) / 2 + (x1 - x0) * comba
    for ww, cc in ((w + 15, INK), (w, c)):
        cr.move_to(x0, y0); cr.curve_to(mx, my, mx, my, x1, y1); col(cr, cc); cr.set_line_width(ww); cr.stroke()

def cara(cr, expr="normal", mira=(0, 0), t=0.0, inf=0.0, parpadea=True, color=PIEL):
    """Cabeza centrada en (0,0), de unos 270 px de ancho."""
    rx, ry = 138 * (1 + .22 * inf), 128 * (1 + .12 * inf)
    elipse(cr, 0, 0, rx, ry); pinta(cr, color, 10)
    cr.save(); elipse(cr, 0, 0, rx - 5, ry - 5); cr.clip(); elipse(cr, 0, ry * 1.18, rx * 1.2, ry * .62); col(cr, osc(color, .86)); cr.fill()
    elipse(cr, -rx * .42, -ry * .68, rx * .3, ry * .13); col(cr, cla(color, .6)); cr.fill()
    linea(cr, [(0, -ry), (0, -ry * .55)], 5, osc(color, .7)); cr.restore()
    diana(cr, -rx * .98, -4, 31); diana(cr, rx * .98, -4, 31)
    cierra = (parpadea and t > 1 and (t % 2.7) < .11) or expr in ("ko", "dormido", "feliz")
    ox, oy = mira[0] * 13, mira[1] * 13
    R = {"susto": 45, "panico": 49, "frio": 36, "dolor": 40}.get(expr, 38)
    for sg in (-1, 1):
        ex = sg * 52
        if expr == "ko":
            for a in (-1, 1): linea(cr, [(ex - 23, -20 - 23 * a), (ex + 23, -20 + 23 * a)], 11)
        elif cierra:
            cr.new_sub_path(); cr.arc(ex, -14 if expr == "feliz" else -34, 27, TAU * .5 + .3, TAU - .3) if expr == "feliz" else cr.arc(ex, -34, 27, .3, TAU / 2 - .3)
            col(cr, INK); cr.set_line_width(10); cr.stroke()
        else:
            elipse(cr, ex, -20, R * .9, R * 1.08); pinta(cr, BLANCO, 7)
            p = R * (.30 if expr in ("susto", "panico") else .48); elipse(cr, ex + ox, -20 + oy, p, p); col(cr, INK); cr.fill()
            elipse(cr, ex + ox - p * .3, -20 + oy - p * .35, p * .3, p * .3); col(cr, BLANCO); cr.fill()
        ceja = {"susto": (-16, 14), "panico": (-20, 20), "enfado": (12, -16), "duda": (-14 if sg > 0 else 4, 0), "dolor": (4, 16), "frio": (0, 14), "chulo": (-4, -6)}.get(expr, (0, 0))
        if expr not in ("ko", "dormido"): linea(cr, [(ex - sg * 28, -80 + ceja[0] - ceja[1]), (ex + sg * 28, -80 + ceja[0] + ceja[1])], 12)
    if expr in ("normal", "chulo", "feliz"):
        cr.new_sub_path(); cr.arc(8 if expr == "chulo" else 0, 26, 40, .35, TAU / 2 - (.9 if expr == "chulo" else .35)); col(cr, INK); cr.set_line_width(10); cr.stroke()
    elif expr in ("susto", "grito", "panico"):
        ab = {"susto": 22, "grito": 40, "panico": 34}[expr] * (1 + .08 * math.sin(t * 38)); elipse(cr, 0, 58, ab * .95, ab); pinta(cr, (110, 26, 36), 8)
        elipse(cr, 0, 58 + ab * .55, ab * .55, ab * .32); col(cr, (240, 120, 120)); cr.fill()
    elif expr == "lengua":
        elipse(cr, 0, 52, 46, 32); pinta(cr, (110, 26, 36), 8); caja(cr, -28, 50, 56, 76, 28); pinta(cr, (244, 120, 124), 7)
    elif expr in ("dolor", "frio"):
        caja(cr, -44, 36, 88, 36, 12); pinta(cr, BLANCO, 8); [linea(cr, [(x, 38), (x, 70)], 5) for x in (-20, 0, 20)]
    elif expr == "mofletes":
        for sg in (-1, 1): elipse(cr, sg * 86, 40, 50, 44); pinta(cr, cla(ROJO, .35), 7)
        elipse(cr, 0, 52, 14, 9); pinta(cr, INK, 5)
    elif expr == "ko": linea(cr, [(-34, 58), (-12, 46), (12, 60), (34, 48)], 9)
    elif expr == "dormido": elipse(cr, 0, 50, 14, 16); pinta(cr, (110, 26, 36), 6)
    else: linea(cr, [(-30, 50 + (8 if expr == "duda" else 0)), (30, 50 - (8 if expr == "duda" else 0))], 10)

def dumi(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, mi=(-120, -190), md=(120, -190), giro=0.0, traje="mono", casco=False, inf=0.0,
         cabeza=(0, 0), giroc=0.0, piernas=0.0, flip=False, color=PIEL, estira=1.0):
    """(x, y) = pies. mi/md = manos izquierda y derecha respecto a los pies. inf = 0–1 hinchado. estira alarga en vertical."""
    c = {"mono": (62, 104, 196), "astro": (236, 238, 244), "verano": (240, 104, 84), "pijama": (120, 100, 190), "bata": (240, 240, 236)}[traje]
    piel = color if traje != "astro" else (236, 238, 244); res = 1 + .012 * math.sin(t * 5)
    with en(cr, x, y, e, giro, -1 if flip else 1):
        cr.scale(1, estira)
        for sg in (-1, 1):
            px = sg * 40 + sg * piernas * 40; brazo(cr, sg * 34, -150, px, -26, osc(c, .82), 50 + 22 * inf, 0)
            caja(cr, px - 40 + sg * 10, -40, 80, 44, 20); pinta(cr, INK if traje != "astro" else GRIS, 7)
        an = 78 + 74 * inf; cr.save(); cr.scale(1, res)
        caja(cr, -an, -344 - 14 * inf, 2 * an, 214 + 34 * inf, 58 + 50 * inf); pinta(cr, c, 10)
        diana(cr, 0, -236, 34); cr.restore()
        if traje == "astro": caja(cr, -an - 4, -170, 2 * an + 8, 26, 10); pinta(cr, AMBAR, 6)
        for sg, m in ((-1, mi), (1, md)):
            brazo(cr, sg * (an - 14), -300, m[0], m[1], c, 42 + 26 * inf, .16 * -sg); elipse(cr, m[0], m[1], 32 + 12 * inf, 32 + 12 * inf); pinta(cr, piel, 8)
        with en(cr, cabeza[0], -452 + cabeza[1] - 16 * inf, 1, giroc):
            cara(cr, expr, mira, t, inf, color=color)
            if casco:
                elipse(cr, 0, 0, 188, 180); col(cr, CIAN, .16); cr.fill_preserve(); col(cr, INK); cr.set_line_width(20); cr.stroke_preserve(); col(cr, (236, 238, 244)); cr.set_line_width(8); cr.stroke()
                cr.new_sub_path(); cr.arc(0, 0, 152, TAU * .55, TAU * .68); col(cr, BLANCO, .8); cr.set_line_width(13); cr.stroke()

# ---------- cielo ----------
@functools.lru_cache(None)
def _est(n=130, semilla=3):
    r = np.random.default_rng(semilla); return [(r.random() * W * 1.3 - 160, r.random() * H * 1.1 - 90, 2 + 4 * r.random() ** 3, r.random() * 9) for _ in range(n)]
def estrellas(cr, t=0, a=1.0):
    for x, y, r, f in _est(): cr.arc(x, y, r, 0, TAU); col(cr, BLANCO, a * (.55 + .45 * math.sin(t * 2.5 + f))); cr.fill()
def espacio(cr, t=0, c0=(14, 12, 44), c1=(52, 34, 104)): grad(cr, c0, c1); estrellas(cr, t)

CONT = [[(-.62, -.58), (-.3, -.74), (-.08, -.6), (-.2, -.36), (-.36, -.22), (-.3, -.02), (-.52, -.2), (-.74, -.34)], [(-.3, .02), (-.06, .1), (.02, .28), (-.14, .5), (-.2, .78), (-.32, .5), (-.38, .2)],
        [(.3, -.7), (.6, -.6), (.86, -.3), (.7, -.12), (.46, -.26), (.28, -.4)], [(.26, -.22), (.52, -.14), (.66, .08), (.5, .34), (.4, .58), (.28, .3), (.14, .02)]]
def tierra(cr, x, y, r, t=0, expr=None, w=9, sombra=True, giro=0.0):
    halo(cr, x, y, r * 1.35, (110, 180, 255), .45)
    with en(cr, x, y, 1, giro):
        elipse(cr, 0, 0, r, r); pinta(cr, (52, 128, 224), w); cr.save(); elipse(cr, 0, 0, r - w / 2, r - w / 2); cr.clip()
        d = (t * .12) % 2.6
        for dx in (-2.6, 0, 2.6):
            for p in CONT:
                q = [((a + d + dx) * r, b * r) for a, b in p]; n = len(q); cr.move_to((q[-1][0] + q[0][0]) / 2, (q[-1][1] + q[0][1]) / 2)
                for i in range(n):
                    z = q[(i + 1) % n]; cr.curve_to(*q[i], *q[i], (q[i][0] + z[0]) / 2, (q[i][1] + z[1]) / 2)
                cr.close_path(); pinta(cr, VERDE, w * .6)
        for sg in (-1, 1): elipse(cr, 0, sg * r * 1.02, r * .5, r * .17); pinta(cr, BLANCO, w * .5)
        for i in range(4): elipse(cr, ((i * .7 + t * .2) % 2.6 - 1.3) * r, (-.45 + i * .3) * r, r * .22, r * .05); col(cr, BLANCO, .85); cr.fill()
        if sombra: elipse(cr, r * .55, r * .45, r * 1.5, r * 1.5); elipse(cr, -r * .3, -r * .25, r * 1.12, r * 1.12); cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); col(cr, INK, .28); cr.fill(); cr.set_fill_rule(cairo.FILL_RULE_WINDING)
        cr.restore()
def luna(cr, x, y, r, w=9, brillo=.5, a=1.0):
    if brillo: halo(cr, x, y, r * 1.9, (255, 250, 214), brillo * a)
    elipse(cr, x, y, r, r); pinta(cr, (240, 234, 210), w, a)
    for a_, b, q in ((-.35, -.3, .22), (.3, -.05, .28), (-.15, .42, .18), (.36, .5, .13), (.12, -.6, .12), (-.62, .16, .1)):
        elipse(cr, x + a_ * r, y + b * r, q * r, q * r * .9); col(cr, (206, 198, 172), a); cr.fill()
def solecito(cr, x, y, r, t=0, w=9):
    halo(cr, x, y, r * 2.6, (255, 210, 90), .6); estallido(cr, x, y, r * 1.45, 1, (255, 160, 40), (255, 160, 40), 14, t * .3)
    elipse(cr, x, y, r, r); pinta(cr, (255, 214, 74), w)
def hoyo(cr, x, y, r, t=0, disco=True):
    halo(cr, x, y, r * 4, (150, 90, 255), .55)
    if disco:
        for q, c in ((2.5, (255, 120, 50)), (2.05, (255, 190, 70)), (1.6, (255, 240, 190))):
            with en(cr, x, y, 1, -.35): elipse(cr, 0, 0, r * q, r * q * .34); col(cr, c); cr.set_line_width(r * .26); cr.stroke()
    elipse(cr, x, y, r, r); col(cr, (4, 2, 10)); cr.fill_preserve(); col(cr, (255, 226, 160)); cr.set_line_width(max(4, r * .1)); cr.stroke()
    if disco: 
        with en(cr, x, y, 1, -.35): elipse(cr, 0, 0, r * 1.8, r * .6, .25, TAU / 2 - .25); col(cr, (255, 200, 90)); cr.set_line_width(r * .22); cr.stroke()

# ---------- lugares ----------
def lunar(cr, t=0, y=1330, con_tierra=True):
    """Superficie de la Luna, cielo negro y la Tierra al fondo."""
    grad(cr, (8, 8, 26), (30, 26, 66)); estrellas(cr, t)
    if con_tierra: tierra(cr, 850, 640, 105, t * .5, w=7)
    cr.move_to(-W, y - 60)
    for i in range(0, 14): cr.line_to(-300 + i * 130, y - 60 - 70 * abs(math.sin(i * 1.7)))
    cr.line_to(2 * W, y); cr.line_to(2 * W, 2 * H); cr.line_to(-W, 2 * H); cr.close_path(); pinta(cr, (112, 112, 134), 8)
    elipse(cr, 540, y + 700, 1500, 740); pinta(cr, (176, 176, 192), 9)
    for x, yy, r in ((130, y + 90, 90), (930, y + 60, 110), (330, y + 260, 70), (800, y + 300, 130), (560, y + 440, 80)):
        elipse(cr, x, yy, r, r * .32); pinta(cr, (134, 134, 154), 6); elipse(cr, x, yy + r * .07, r * .8, r * .2); col(cr, (108, 108, 130)); cr.fill()
def cuarto(cr, pared=(94, 196, 186), suelo=(190, 128, 84), y=1360):
    grad(cr, cla(pared, .15), pared, 0, y); cr.rectangle(-W, y, 3 * W, 2 * H); pinta(cr, suelo, 9)
    for i in range(-2, 12): linea(cr, [(540 + (i - 4.5) * 130, y), (540 + (i - 4.5) * 320, H + 300)], 5, osc(suelo, .8))
    cr.rectangle(-W, y - 34, 3 * W, 34); pinta(cr, BLANCO, 7)
def ventana(cr, x, y, w=300, h=340, noche=True, t=0):
    caja(cr, x, y, w, h, 14); pinta(cr, NOCHE if noche else (140, 214, 250), 10)
    if noche: [(cr.arc(x + 40 + (i * 83) % (w - 70), y + 36 + (i * 61) % (h - 70), 4, 0, TAU), col(cr, BLANCO), cr.fill()) for i in range(9)]
    for ww, c in ((30, INK), (16, BLANCO)):
        caja(cr, x, y, w, h, 14); col(cr, c); cr.set_line_width(ww); cr.stroke(); linea(cr, [(x + w / 2, y), (x + w / 2, y + h)], ww * .7, c); linea(cr, [(x, y + h / 2), (x + w, y + h / 2)], ww * .7, c)
def ciudad(cr, t=0, y=1350, luces=True, c=(40, 40, 86)):
    for i in range(12):
        x = -120 + i * 118; h = 170 + (i * 97) % 230; cr.rectangle(x, y - h, 112, h + 900); pinta(cr, c, 7)
        for a in range(2):
            for b in range(int(h // 62)):
                if (i * 7 + a * 3 + b * 5) % 4: cr.rectangle(x + 18 + a * 44, y - h + 22 + b * 62, 28, 34); col(cr, (255, 214, 110) if luces else osc(c, .7)); cr.fill()
def mar(cr, y, t=0, amp=26, c=(40, 116, 190), w=9):
    cr.move_to(-200, 2 * H); cr.line_to(-200, y)
    for i in range(0, 1500, 20): cr.line_to(-200 + i, y + amp * math.sin(i / 88 + t * 2.4))
    cr.line_to(1300, 2 * H); cr.close_path(); pinta(cr, c, w)
def taza(cr, x, y, e=1.0, t=0):
    with en(cr, x, y, e):
        cr.new_sub_path(); cr.arc(52, -40, 26, -1.5, 1.5); col(cr, INK); cr.set_line_width(24); cr.stroke(); cr.new_sub_path(); cr.arc(52, -40, 26, -1.5, 1.5); col(cr, ROJO); cr.set_line_width(10); cr.stroke()
        caja(cr, -50, -92, 100, 96, 18); pinta(cr, ROJO, 8); elipse(cr, 0, -90, 48, 13); pinta(cr, (84, 48, 34), 7)
        for i in (-1, 1): 
            cr.move_to(i * 18, -116); cr.curve_to(i * 18 + 22 * math.sin(t * 4), -140, i * 18 - 22 * math.sin(t * 4), -160, i * 18, -186); col(cr, BLANCO, .7); cr.set_line_width(9); cr.stroke()
def reloj(cr, x, y, r, k, c=ROJO, num=None):
    """Cronómetro; k = parte consumida (0–1)."""
    caja(cr, x - r * .16, y - r * 1.32, r * .32, r * .36, 8); pinta(cr, GRIS, 8); elipse(cr, x, y, r, r); pinta(cr, BLANCO, 13)
    cr.move_to(x, y); cr.arc(x, y, r * .84, -TAU / 4, -TAU / 4 + TAU * max(k, .001)); cr.close_path(); col(cr, c); cr.fill()
    for i in range(12): a = TAU * i / 12; linea(cr, [(x + math.cos(a) * r * .8, y + math.sin(a) * r * .8), (x + math.cos(a) * r * .9, y + math.sin(a) * r * .9)], 8)
    if num is not None: texto(cr, str(num), x, y, r * .95, INK, 0)
    else: a = -TAU / 4 + TAU * k; linea(cr, [(x, y), (x + math.cos(a) * r * .72, y + math.sin(a) * r * .72)], 13); elipse(cr, x, y, 16, 16); col(cr, INK); cr.fill()
def burbujas(cr, x, y, t, n=14, r=110, c=BLANCO, sube=170):
    for i in range(n):
        f = (t * .9 + i * .377) % 1; h = (math.sin((i + 1) * 12.9898 + int(t * .9 + i * .377) * 4.1) * 43758.5) % 1; q = 7 + 14 * ((i * .431) % 1) * (1 - f * .4)
        elipse(cr, x + (2 * h - 1) * r + 9 * math.sin(t * 6 + i), y - f * sube, q, q); pinta(cr, c, 5, 1 - f * .6)
