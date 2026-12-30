"""VIVO: el lenguaje visual de los cuatro canales desde el 22/12/2026 (ver ESTILO.md).
Caricatura con volumen: trazo grueso, colores muy saturados, luz arriba a la izquierda, sombra marcada, personajes de cuerpo entero y
escenarios llenos con tres planos de profundidad. Sirve para Shorts (1080×1920), largos (FORMAT=16:9) y miniaturas (vivo_thumb.py).
Cada canal tiene SU personaje, SU mundo y SU rótulo: dumi (SIMULACRO), rey (CUERPO EN JAQUE), tique (BILLETE SOLO IDA), maestro (GOLPE MAESTRO)."""
import os, math, shutil, subprocess, functools
HERE = os.path.dirname(os.path.abspath(__file__))
_fd = os.path.expanduser("~/.fonts"); os.makedirs(_fd, exist_ok=True)
_new = [f for f in os.listdir(HERE + "/fuentes") if f.endswith(".ttf") and not os.path.exists(f"{_fd}/{f}")]
for _f in _new: shutil.copy(f"{HERE}/fuentes/{_f}", _fd)
if _new: subprocess.run(["fc-cache", "-f", _fd])
import numpy as np, cv2, cairocffi as cairo
from rotulos import traduce

W, H = (1920, 1080) if os.environ.get("FORMAT") == "16:9" else (1080, 1920)
TAU = 2 * math.pi
INK = (30, 14, 36); BLANCO = (255, 252, 244); AMARILLO = (255, 208, 0); ROJO = (240, 44, 52); NARANJA = (255, 132, 20)
AZUL = (24, 108, 240); CIELO = (60, 190, 255); VERDE = (74, 190, 60); MORADO = (112, 52, 190); ROSA = (255, 128, 150); PIEL = (255, 196, 150)
METAL = (150, 166, 190); MADERA = (190, 112, 52); BOCA = (120, 16, 40)

# ---------- números y color ----------
def clamp(x, a=0.0, b=1.0): return min(max(x, a), b)
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def ramp(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, x): return a + (b - a) * x
def rebote(x): x = clamp(x); return 1 + 2.9 * (x - 1) ** 3 + 1.9 * (x - 1) ** 2
def mez(a, b, k): return tuple(lerp(p, q, k) for p, q in zip(a, b))
def cla(c, k=.35): return mez(c, (255, 250, 225), k)
def osc(c, k=.35): return mez(c, (46, 10, 70), k)          # las sombras tiran a morado, nunca a gris
def col(cr, c, a=1.0): cr.set_source_rgba(c[0] / 255, c[1] / 255, c[2] / 255, a)

class en:
    """with en(cr, x, y, escala, giro, ex): dibuja con el origen en (x, y). ex=-1 da la vuelta al dibujo."""
    def __init__(s, cr, x=0, y=0, e=1.0, r=0.0, ex=1): s.a = (cr, x, y, e, r, ex)
    def __enter__(s): cr, x, y, e, r, ex = s.a; cr.save(); cr.translate(x, y); cr.rotate(r); cr.scale(ex * max(e, 1e-3), max(e, 1e-3)); return cr
    def __exit__(s, *_): s.a[0].restore()

# ---------- trazados ----------
def elipse(cr, x, y, rx, ry, a0=0, a1=TAU):
    cr.save(); cr.translate(x, y); cr.scale(max(rx, .01), max(ry, .01)); cr.new_sub_path(); cr.arc(0, 0, 1, a0, a1); cr.restore()
def caja(cr, x, y, w, h, r=16):
    r = min(r, w / 2, h / 2); cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -TAU / 4, 0); cr.arc(x + w - r, y + h - r, r, 0, TAU / 4)
    cr.arc(x + r, y + h - r, r, TAU / 4, TAU / 2); cr.arc(x + r, y + r, r, TAU / 2, TAU * .75); cr.close_path()
def poli(cr, p, cierra=True):
    cr.move_to(*p[0]); [cr.line_to(*q) for q in p[1:]]; cr.close_path() if cierra else None
def suave(cr, p, cierra=True):
    """Curva suave que pasa cerca de los puntos p (formas orgánicas: nubes, rocas, telas)."""
    n = len(p); m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if cierra:
        cr.move_to(*m(p[-1], p[0]))
        for i in range(n): a, b = p[i], m(p[i], p[(i + 1) % n]); x, y = cr.get_current_point(); cr.curve_to(x + (a[0] - x) * .67, y + (a[1] - y) * .67, b[0] + (a[0] - b[0]) * .67, b[1] + (a[1] - b[1]) * .67, *b)
        cr.close_path()
    else:
        cr.move_to(*p[0])
        for i in range(1, n - 1): a = p[i]; b = m(p[i], p[i + 1]) if i < n - 2 else p[-1]; x, y = cr.get_current_point(); cr.curve_to(x + (a[0] - x) * .67, y + (a[1] - y) * .67, b[0] + (a[0] - b[0]) * .67, b[1] + (a[1] - b[1]) * .67, *b)

# ---------- pintura con volumen ----------
def vol(cr, c, w=9, luz=.32, som=.42, d=.13, brillo=True, guarda=False):
    """Pinta el trazado actual con volumen: degradado, sombra marcada abajo a la derecha, filo de luz arriba a la izquierda y contorno."""
    p = cr.copy_path(); x0, y0, x1, y1 = cr.path_extents(); s = min(x1 - x0, y1 - y0); q = max(s * d, 3)
    cr.save(); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.clip()
    g = cairo.LinearGradient(x0, y0, x0 + (x1 - x0) * .5, y1); A, B = cla(c, luz), osc(c, .10)
    g.add_color_stop_rgb(0, *[v / 255 for v in A]); g.add_color_stop_rgb(.5, *[v / 255 for v in c]); g.add_color_stop_rgb(1, *[v / 255 for v in B]); cr.set_source(g); cr.paint()
    cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    def media(dx, dy, cc, a):
        cr.new_path(); cr.rectangle(x0 - s, y0 - s, x1 - x0 + 2 * s, y1 - y0 + 2 * s); cr.save(); cr.translate(dx, dy); cr.append_path(p); cr.restore(); col(cr, cc, a); cr.fill()
    if som: media(-q, -q * 1.1, osc(c, .75), som)
    if brillo: k = max(w * .5 + q * .32, 4); media(k, k * 1.1, (255, 255, 240), .5)
    cr.restore(); cr.new_path(); cr.append_path(p)
    if w: cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, INK); cr.set_line_width(w); cr.stroke()
    cr.new_path()
    if guarda: cr.append_path(p)
def plano(cr, c, w=0, a=1.0):
    """Relleno liso (detalles pequeños)."""
    col(cr, c, a); cr.fill_preserve() if w else cr.fill()
    if w: col(cr, INK, a); cr.set_line_width(w); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
def linea(cr, p, w=8, c=INK, a=1.0, curva=False):
    (suave if curva and len(p) > 2 else poli)(cr, p, False); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); col(cr, c, a); cr.set_line_width(w); cr.stroke()
def tubo(cr, p, w, c, borde=8):
    """Brazo, pierna, manguera o cable con volumen. p = 3 puntos (inicio, codo, final) o más."""
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    def tr(dx, dy, ww, cc, a=1.0):
        q = [(x + dx, y + dy) for x, y in p]
        if len(q) == 3: a0, j, b = q; k = (2 * j[0] - (a0[0] + b[0]) / 2, 2 * j[1] - (a0[1] + b[1]) / 2); k = mez(j, k, .8); cr.move_to(*a0); cr.curve_to(a0[0] + (k[0] - a0[0]) * .67, a0[1] + (k[1] - a0[1]) * .67, b[0] + (k[0] - b[0]) * .67, b[1] + (k[1] - b[1]) * .67, *b)
        else: suave(cr, q, False)
        col(cr, cc, a); cr.set_line_width(ww); cr.stroke()
    tr(0, 0, w + 2 * borde, INK); tr(0, 0, w, mez(c, osc(c, .75), .42)); tr(-w * .1, -w * .11, w * .74, c); tr(-w * .2, -w * .24, w * .2, cla(c, .5), .6)
def halo(cr, x, y, r, c, a=.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = [v / 255 for v in c]
    g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(.5, *k, a * .35); g.add_color_stop_rgba(1, *k, 0); cr.new_path(); cr.arc(x, y, r, 0, TAU); cr.set_source(g); cr.fill()
def sombra(cr, x, y, rx, a=.5):
    """Sombra blanda en el suelo: todo lo que pisa el suelo lleva una."""
    with en(cr, x, y):
        cr.scale(1, .2); g = cairo.RadialGradient(0, 0, 0, 0, 0, rx); g.add_color_stop_rgba(0, .1, .02, .2, a); g.add_color_stop_rgba(.55, .1, .02, .2, a * .8); g.add_color_stop_rgba(1, .1, .02, .2, 0); cr.new_path(); cr.arc(0, 0, rx, 0, TAU); cr.set_source(g); cr.fill()
def grad(cr, y0, y1, *cs):
    g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgb(i / (len(cs) - 1), *[v / 255 for v in c]) for i, c in enumerate(cs)]
    cr.rectangle(-W, y0 - 1 if y0 > 0 else -H, 3 * W, 3 * H); cr.set_source(g); cr.fill()

# ---------- capas de fondo ----------
M = .12   # margen alrededor del cuadro para poder mover la cámara
@functools.lru_cache(24)
def _capa(fn, blur, args):
    w, h = int(W * (1 + 2 * M)), int(H * (1 + 2 * M)); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); cr = cairo.Context(s); cr.translate(W * M, H * M); fn(cr, *args); s.flush()
    if blur:
        a = np.ndarray((h, w, 4), np.uint8, s.get_data()); q = cv2.resize(a, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
        a[:] = cv2.resize(cv2.GaussianBlur(q, (0, 0), max(blur / 4, .3)), (w, h), interpolation=cv2.INTER_LINEAR); s.mark_dirty()
    return s
def capa(cr, fn, *args, blur=0, dx=0.0, dy=0.0, z=1.0):
    """Pega un fondo dibujado UNA vez (fn(cr, *args) sin tiempo). blur = desenfoque del plano lejano; dx, dy, z = cámara: mueve menos lo lejano que lo cercano."""
    s = _capa(fn, blur, args); mx, my = W * M, H * M; z = max(z, 1.0); lx, ly = mx * z + W / 2 * (z - 1), my * z + H / 2 * (z - 1)
    cr.save(); cr.translate(W / 2 + clamp(dx, -lx, lx), H / 2 + clamp(dy, -ly, ly)); cr.scale(z, z); cr.translate(-W / 2 - mx, -H / 2 - my); cr.set_source_surface(s, 0, 0); cr.get_source().set_filter(cairo.FILTER_BILINEAR); cr.paint(); cr.restore()

# ---------- texto ----------
SUBT = dict(simulacro=(255, 206, 20), cuerpo=(255, 112, 104), billete=(255, 190, 84), golpe=(255, 206, 62))      # color de la palabra que se está diciendo en los subtítulos
FUENTE = {"simulacro": "Archivo Black", "cuerpo": "Lilita One", "billete": "Alfa Slab One", "golpe": "Bangers"}
def _ancho(cr, s, f, tam): cr.select_font_face(f); cr.set_font_size(tam); return cr.text_extents(s)
IDIOMA = ["es"]                                                    # idioma de los rótulos; solo lo cambia guarda() en las miniaturas de largos
def texto(cr, s, x, y, tam, canal="simulacro", c=AMARILLO, borde=None, giro=0.0, maxw=None, fondo=.13):
    """Letras gordas con cuerpo (extrusión), degradado y contorno. fondo = grosor de la extrusión."""
    s = traduce(s, IDIOMA[0])
    f = FUENTE.get(canal, canal); e = _ancho(cr, s, f, tam)
    if maxw and e[2] > maxw: tam *= maxw / e[2]; e = _ancho(cr, s, f, tam)
    b = tam * .17 if borde is None else borde; hy = _ancho(cr, "H", f, tam)[3]
    with en(cr, x, y, 1, giro):
        cr.select_font_face(f); cr.set_font_size(tam); cr.set_line_join(cairo.LINE_JOIN_ROUND); ox = -e[2] / 2 - e[0]; n = int(tam * fondo)
        for i in range(n, -1, -3): cr.move_to(ox + i * .35, hy / 2 + i); cr.text_path(s); col(cr, INK); cr.set_line_width(b); cr.stroke_preserve(); cr.fill()
        cr.move_to(ox, hy / 2); cr.text_path(s); g = cairo.LinearGradient(0, -hy * .55, 0, hy * .55); A, B = cla(c, .55 if fondo else .12), mez(c, NARANJA if c == AMARILLO else osc(c, .3), .55)
        g.add_color_stop_rgb(0, *[v / 255 for v in A]); g.add_color_stop_rgb(.48, *[v / 255 for v in c]); g.add_color_stop_rgb(1, *[v / 255 for v in B]); cr.set_source(g); cr.fill()
    return e[2] * 1.0
def rotulo(cr, s, x, y, tam=130, canal="simulacro", giro=0.0, k=1.0, maxw=None):
    """El rótulo corto (1–3 palabras o una cifra) que va SOBRE el objeto protagonista. Cada canal tiene el suyo. k = 0–1 entrada con rebote."""
    if k <= 0: return
    s = traduce(s, IDIOMA[0]); f = FUENTE[canal]; e = _ancho(cr, s, f, tam)
    if maxw and e[2] > maxw: tam *= maxw / e[2]; e = _ancho(cr, s, f, tam)
    w, h = e[2] + tam * .75, tam * 1.42
    with en(cr, x, y, rebote(k), giro):
        cr.save(); cr.translate(tam * .06, tam * .1); caja(cr, -w / 2, -h / 2, w, h, tam * .16); col(cr, INK, .45); cr.fill(); cr.restore()
        if canal == "simulacro":                                          # chapa con franjas de peligro
            caja(cr, -w / 2, -h / 2, w, h, tam * .16); cr.save(); cr.clip_preserve(); vol(cr, AMARILLO, 0)
            for i in range(-3, int(w / tam * 2.4) + 3): q = -w / 2 + i * tam * .52; poli(cr, [(q, h / 2), (q + tam * .26, h / 2), (q + tam * .26 + h * .7, -h / 2), (q + h * .7, -h / 2)]); plano(cr, INK)
            cr.restore(); caja(cr, -w / 2, -h / 2, w, h, tam * .16); plano_borde(cr, tam * .07); m = tam * .15; caja(cr, -w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, tam * .1); vol(cr, (44, 40, 66), tam * .04); texto(cr, s, 0, 0, tam * .92, canal, AMARILLO, fondo=.06)
        elif canal == "cuerpo":                                           # etiqueta clínica blanca
            caja(cr, -w / 2, -h / 2, w, h, tam * .34); vol(cr, BLANCO, tam * .08, som=.2); m = tam * .13; caja(cr, -w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, tam * .24); col(cr, ROJO); cr.set_line_width(tam * .06); cr.stroke(); texto(cr, s, 0, 0, tam, canal, ROJO, borde=0, fondo=0)
        elif canal == "billete":                                          # tabla de madera con clavos
            pt = [(-w / 2, -h * .46), (-w * .2, -h / 2), (w * .22, -h * .47), (w / 2, -h / 2), (w * .49, 0), (w / 2, h * .47), (w * .1, h / 2), (-w * .3, h * .46), (-w / 2, h / 2), (-w * .485, 0)]
            poli(cr, pt); vol(cr, (150, 84, 40), tam * .08); [linea(cr, [(-w * .46, q * h), (-w * .1, (q + .03) * h), (w * .46, (q - .01) * h)], tam * .025, osc((150, 84, 40), .5), .7) for q in (-.26, .02, .3)]
            [(elipse(cr, sg * (w / 2 - tam * .19), yy * h, tam * .06, tam * .06), vol(cr, METAL, 3)) for sg in (-1, 1) for yy in (-.3, .3)]; texto(cr, s, 0, 0, tam * .95, canal, BLANCO, fondo=.07)
        else:                                                             # placa dorada de vitrina
            caja(cr, -w / 2, -h / 2, w, h, tam * .08); vol(cr, (240, 176, 30), tam * .08); m = tam * .13; caja(cr, -w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m, tam * .05); vol(cr, (92, 18, 40), tam * .04); texto(cr, s, 0, 0, tam, canal, AMARILLO, fondo=.06)
def plano_borde(cr, w): col(cr, INK); cr.set_line_width(w); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
def flecha(cr, x0, y0, x1, y1, comba=.3, g=44, c=AMARILLO, k=1.0):
    """Flecha gorda y curva que señala el detalle absurdo. k = 0–1 mientras se dibuja."""
    if k <= .03: return
    mx, my = (x0 + x1) / 2 - (y1 - y0) * comba, (y0 + y1) / 2 + (x1 - x0) * comba; P = lambda u: ((1 - u) ** 2 * x0 + 2 * u * (1 - u) * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * u * (1 - u) * my + u * u * y1)
    L = math.hypot(x1 - x0, y1 - y0) * (1 + abs(comba) * .5); cab = min(.5, g * 2.0 / L); N = 26; iz, de = [], []; fin = k * (1 - cab)
    for i in range(N + 1):
        u = fin * i / N; a, b = P(max(u - .01, 0)), P(u + .01); an = math.atan2(b[1] - a[1], b[0] - a[0]); r = g * lerp(.16, .55, i / N); p = P(u); iz.append((p[0] + math.sin(an) * r, p[1] - math.cos(an) * r)); de.append((p[0] - math.sin(an) * r, p[1] + math.cos(an) * r))
    q = P(fin); r = g * 1.3; punta = (q[0] + math.cos(an) * g * 2.1, q[1] + math.sin(an) * g * 2.1); sh = lambda s: (q[0] - math.cos(an) * g * .3 + s * math.sin(an) * r, q[1] - math.sin(an) * g * .3 - s * math.cos(an) * r)
    pts = iz + [sh(1), punta, sh(-1)] + de[::-1]
    cr.save(); cr.translate(g * .12, g * .22); poli(cr, pts); col(cr, INK, .4); cr.fill(); cr.restore(); poli(cr, pts); cr.set_line_join(cairo.LINE_JOIN_ROUND); col(cr, INK); cr.set_line_width(g * .5); cr.stroke(); poli(cr, pts); vol(cr, c, 0, d=.05)

# ---------- efectos ----------
def grietas(cr, x, y, r, n=9, semilla=2, k=1.0):
    rng = np.random.default_rng(semilla)
    for i in range(n):
        a = TAU * i / n + rng.random() * .4; px, py = x, y; L = r * (.5 + .5 * rng.random()) * k; p = [(px, py)]
        for _ in range(4): a += (rng.random() - .5) * .9; px += math.cos(a) * L / 4; py += math.sin(a) * L / 4 * .34; p.append((px, py))
        linea(cr, p, 7)
        linea(cr, [(a_ + 3, b_ + 5) for a_, b_ in p[1:]], 3, BLANCO, .35)
def gotas(cr, x, y, t=0.0, n=3, e=1.0, c=(120, 214, 255)):
    """Sudor que salta de la cabeza."""
    for i in range(n):
        f = (t * 1.3 + i / n) % 1 if t else .45; a = -TAU / 4 + (i - (n - 1) / 2) * .62; r = (60 + 80 * f) * e
        with en(cr, x + math.cos(a) * r, y + math.sin(a) * r, e * (1 - .3 * f), a + TAU / 4): cr.move_to(0, -26); cr.curve_to(20, 4, 14, 20, 0, 20); cr.curve_to(-14, 20, -20, 4, 0, -26); cr.close_path(); vol(cr, c, 5)
def polvo(cr, x, y, k, e=1.0, c=(236, 214, 190)):
    if not 0 < k < 1: return
    for i in range(7): a = math.pi * (1 + i / 6); r = 150 * e * ease(k); q = 40 * e * (1 - k * .8); elipse(cr, x + math.cos(a) * r, y + math.sin(a) * r * .35, q, q); vol(cr, c, 5)
def tiembla(cr, x, y, r, a0=-.5, a1=.5, n=3, c=BLANCO):
    """Rayitas de movimiento a un lado de un objeto."""
    for i in range(n): cr.new_path(); cr.arc(x, y, r + i * 24, a0 + i * .08, a1 - i * .08); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, INK); cr.set_line_width(15); cr.stroke_preserve(); col(cr, c); cr.set_line_width(7); cr.stroke()
def rayos(cr, x, y, c, a=.35, n=16, t=0.0, r0=0):
    for i in range(n): b = TAU * i / n + t; poli(cr, [(x + r0 * math.cos(b), y + r0 * math.sin(b)), (x + 2600 * math.cos(b), y + 2600 * math.sin(b)), (x + 2600 * math.cos(b + TAU / n / 2), y + 2600 * math.sin(b + TAU / n / 2))]); col(cr, c, a); cr.fill()

# ---------- cuerpo común ----------
def _codo(p, r, l, sg):
    dx, dy = r[0] - p[0], r[1] - p[1]; d = math.hypot(dx, dy) or 1; h = math.sqrt(max(l * l - d * d / 4, 0)); return ((p[0] + r[0]) / 2 - dy / d * h * sg, (p[1] + r[1]) / 2 + dx / d * h * sg)
def _codo_brazo(p, m, sg, l=108, dobla=1.0):
    """Codo de una persona de frente: siempre hacia fuera y hacia abajo, nunca hacia la cara. sg = -1 brazo izquierdo, 1 derecho.
    Es continuo: al subir o bajar la mano el codo gira sin saltos y, a medio camino, el brazo queda estirado."""
    dx, dy = m[0] - p[0], m[1] - p[1]; d = math.hypot(dx, dy)
    if d < 1: return (p[0] + sg * l * .8, p[1] + l * .4)
    h = max(math.sqrt(max(l * l - d * d / 4, 0)) * .86 * dobla, 9); nx, ny = -dy / d, dx / d; q = math.tanh(4 * (nx * sg * .91 + ny * .41))
    return ((p[0] + m[0]) / 2 + nx * h * q, (p[1] + m[1]) / 2 + ny * h * q)
def _manga(cr, p, w, c, borde=8):
    """Brazo con hombro, codo y muñeca: dos tramos rectos y el codo redondeado (tubo() es para mangueras, cables y piernas)."""
    a, j, b = p; u, v = mez(j, a, .55), mez(j, b, .55); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    def tr(dx, dy, ww, cc, al=1.0):
        q = [(x + dx, y + dy) for x, y in (a, u, j, v, b)]; k1, k2 = mez(q[1], q[2], .8), mez(q[3], q[2], .8)
        cr.move_to(*q[0]); cr.line_to(*q[1]); cr.curve_to(*k1, *k2, *q[3]); cr.line_to(*q[4]); col(cr, cc, al); cr.set_line_width(ww); cr.stroke()
    tr(0, 0, w + 2 * borde, INK); tr(0, 0, w, mez(c, osc(c, .75), .42)); tr(-w * .1, -w * .11, w * .74, c); tr(-w * .2, -w * .24, w * .2, cla(c, .5), .6)
def _palma(an, sg, gesto):
    """Hacia qué lado cae el pulgar: hacia el cuerpo con la mano baja o alta, arriba con el brazo en horizontal. La mano abierta gira la muñeca al pasar de un lado a otro."""
    a = an if sg > 0 else math.pi - an; k = -math.sin(a - .52) * 4; q = 1 if k >= 0 else -1
    return sg * q * (clamp(abs(k), .5, 1) if gesto == "abierta" else 1)
def mano(cr, x, y, ang=0.0, gesto="abierta", c=BLANCO, e=1.0, ex=1):
    """Guante. ang = hacia dónde apuntan los dedos (0 = derecha). gesto: abierta, puño, señala, agarra."""
    with en(cr, x, y, e, ang):
        cr.scale(1, ex)
        if gesto == "puño": elipse(cr, 12, 0, 37, 35); vol(cr, c, 7); [linea(cr, [(20 + 3 * i, -16 + 14 * i), (42, -15 + 14 * i)], 5) for i in range(3)]; elipse(cr, 6, -24, 22, 13); vol(cr, c, 6); return
        if gesto == "agarra": [(caja(cr, 4, -34 + 17 * i, 48, 20, 10), vol(cr, c, 6)) for i in range(4)]; elipse(cr, 2, 0, 28, 34); vol(cr, c, 7); return
        ded = [(-.62, 46), (-.2, 56), (.2, 54), (.6, 42)] if gesto == "abierta" else [(-.12, 66)]
        for a, l in ded:
            with en(cr, 14 * math.cos(a), 20 * math.sin(a), 1, a): caja(cr, 0, -11, l, 22, 11); vol(cr, c, 6)
        elipse(cr, 6, 0, 31, 30); vol(cr, c, 7)
        if gesto == "señala": [(caja(cr, 8, -2 + 13 * i, 32, 18, 9), vol(cr, c, 5)) for i in range(2)]
        with en(cr, 0, -18, 1, -1.25): caja(cr, 0, -10, 40, 21, 10); vol(cr, c, 6)
def zapato(cr, x, y, ang=0.0, c=AZUL, sg=1, suela=BLANCO):
    with en(cr, x, y, 1, ang, sg):
        cr.move_to(-34, 0); cr.curve_to(-44, -46, -30, -58, 6, -56); cr.curve_to(24, -40, 78, -44, 84, -4); cr.line_to(84, 2); cr.line_to(-36, 2); cr.close_path(); vol(cr, c, 8); caja(cr, -42, -8, 132, 20, 9); vol(cr, suela, 7)
        [linea(cr, [(14 + 13 * i, -46 + 6 * i), (26 + 13 * i, -34 + 5 * i)], 6, BLANCO) for i in range(3)]
def cuerpo(cr, x, y, e=1.0, cabeza=None, torso=None, pi=(-62, 0), pd=(62, 0), mi=(-150, -250), md=(150, -250), cad=(0, -215), incl=0.0, cc=(0, 0), gc=0.0, flip=False,
           pant=(40, 60, 130), manga=AZUL, zap=AZUL, gi="abierta", gd="abierta", ai=None, ad=None, guante=BLANCO, detras=None, delante=None, atras="", rod=(1, -1), codos=None, api=0.0, apd=0.0, sombra_=True, pies=1, t=None):
    """Muñeco articulado de ~640 px de alto con los pies en (x, y). Todas las posiciones son relativas a los pies.
    pi/pd = pies · mi/md = manos · cad = cadera · incl = inclinación del torso (rad) · cc, gc = desplazamiento y giro de la cabeza · gi/gd = gesto de cada mano · ai/ad = ángulo de la mano
    atras = "i", "d" o "id": brazos que pasan por detrás del cuerpo · rod = hacia dónde doblan las rodillas · codos = None: se doblan solos como en una persona (no lo pases salvo para una postura rara) · t = segundos: da vida a las manos abiertas · detras/delante(cr) = dibuja entre capas · api/apd = giro de cada pie · pies = 1 los dos hacia la derecha, 0 abiertos"""
    with en(cr, x, y, e, 0, -1 if flip else 1):
        L = 205; hx, hy = cad; sx, sy = hx + math.sin(incl) * L, hy - math.cos(incl) * L; ux, uy = math.cos(incl), math.sin(incl)
        if sombra_: sombra(cr, (pi[0] + pd[0]) / 2, 6, 120 + abs(pi[0] - pd[0]) * .55)
        hi, hd = (sx - ux * 62, sy - uy * 62 + 26), (sx + ux * 62, sy + uy * 62 + 26)
        def brazo(p, m, g, a, lado, fijo):
            f = 1.3 if lado > 0 else 0; vivo_ = t is not None and g == "abierta"                 # las dos manos nunca van a la vez; las que agarran no se mueven del objeto
            if vivo_: m = (m[0] + 4 * math.sin(t * 1.9 + f), m[1] + 5 * math.sin(t * 2.6 + f * 2))
            j = _codo(p, m, 108, fijo) if fijo else _codo_brazo(p, m, lado, dobla=.4 if g == "señala" else 1.0); _manga(cr, [p, j, m], 43, manga); q = p if g == "señala" else j; an = a if a is not None else math.atan2(m[1] - q[1], m[0] - q[0]) + (.09 * math.sin(t * 2.6 + f * 2 - .9) if vivo_ else 0)
            with en(cr, m[0], m[1], 1, an): caja(cr, -20, -26, 24, 52, 10); vol(cr, cla(manga, .2), 7)
            mano(cr, m[0] + 14 * math.cos(an), m[1] + 14 * math.sin(an), an, g, guante, 1, _palma(an, lado, g))
        ci, cd = codos or (None, None)
        if detras: detras(cr)
        if "i" in atras: brazo(hi, mi, gi, ai, -1, ci)
        if "d" in atras: brazo(hd, md, gd, ad, 1, cd)
        for sg, p, a, r in ((1, pd, apd, rod[1]), (-1, pi, api, rod[0])):
            q = (hx + sg * 30 * ux, hy + sg * 30 * uy); t_ = (p[0], p[1] - 44); tubo(cr, [q, _codo(q, t_, 91, r), t_], 54, pant); zapato(cr, p[0], p[1] - 8, a, zap, 1 if pies or sg > 0 else -1)
        with en(cr, hx, hy, 1, incl):
            (torso or _torso)(cr, manga)
        if delante: delante(cr)
        with en(cr, sx + cc[0] + math.sin(incl) * 20, sy + cc[1] - 4, 1, incl * .4 + gc): cabeza(cr) if cabeza else None
        if "i" not in atras: brazo(hi, mi, gi, ai, -1, ci)
        if "d" not in atras: brazo(hd, md, gd, ad, 1, cd)
def _tronco(cr, a=74, b=62, y0=22, y1=-212):
    cr.move_to(-b, y0); cr.curve_to(-b - 16, -70, -a - 8, y1 + 70, -a, y1 + 30); cr.curve_to(-a + 8, y1, -40, y1 - 4, 0, y1 - 4); cr.curve_to(40, y1 - 4, a - 8, y1, a, y1 + 30); cr.curve_to(a + 8, y1 + 70, b + 16, -70, b, y0); cr.curve_to(b * .5, y0 + 14, -b * .5, y0 + 14, -b, y0); cr.close_path()
def _torso(cr, c): _tronco(cr); vol(cr, c)

def paso(f, z=88, alto=46, brazos=True):
    """Ciclo de andar. f = fase (rad): p. ej. paso(t * 9). Devuelve pi, pd, cad, mi, md para cuerpo()."""
    s, c = math.sin(f), math.cos(f); d = dict(pi=(z * s, -max(0, c) * alto), pd=(-z * s, -max(0, -c) * alto), cad=(0, -212 - 10 * abs(c)), api=.35 * max(0, c), apd=.35 * max(0, -c))
    if brazos: d.update(mi=(-104 - 36 * s, -206 - 74 * max(0, -s) - 16 * max(0, s)), md=(104 + 36 * s, -206 - 74 * max(0, s) - 16 * max(0, -s)))   # cada brazo va con la pierna contraria; el de delante dobla el codo y sube
    return d
_REPOSO = (-116, -196), (116, -196)
_GESTOS = {   # (segundo, mano izquierda, mano derecha): None = en reposo
    "explica": (3.4, [(0, None, None), (.35, (-96, -250), (190, -384)), (1.2, (-104, -244), (200, -374)), (1.6, (-184, -380), (184, -380)), (2.5, (-194, -370), (194, -370)), (3.0, None, None)]),
    "saluda": (3.2, [(0, None, None), (.4, None, (196, -520)), (.68, None, (244, -500)), (.96, None, (190, -522)), (1.24, None, (244, -500)), (1.52, None, (196, -520)), (2.1, None, None)]),
    "piensa": (4.4, [(0, None, None), (.55, (-10, -262), (18, -368)), (3.4, (-6, -266), (14, -374)), (3.9, None, None)]),
    "encoge": (3.0, [(0, None, None), (.4, (-182, -396), (182, -396)), (1.4, (-188, -386), (188, -386)), (1.9, None, None)]),
    "celebra": (1.5, [(0, (-176, -400), (176, -400)), (.34, (-226, -552), (226, -552)), (.8, (-234, -538), (234, -538)), (1.15, (-176, -400), (176, -400))]),
    "asusta": (0, [(0, None, None), (.1, (-128, -186), (128, -186)), (.32, (-168, -470), (168, -470))])}
def _arco(a, b, k, sg):
    """Lleva la mano de a a b girando alrededor del hombro, no en línea recta."""
    h = (sg * 62, -394); pa, pb = [(math.hypot(p[0] - h[0], p[1] - h[1]), math.atan2((p[0] - h[0]) * sg, p[1] - h[1])) for p in (a, b)]; r, g = lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k); return (h[0] + sg * r * math.sin(g), h[1] + r * math.cos(g))
def gesto(nombre, t, desde=0.0):
    """Gesto humano con los dos brazos: arranca despacio, llega, se queda un momento y vuelve. La segunda mano sale un poco más tarde que la primera.
    explica, saluda, piensa, encoge, celebra (se repiten) · asusta (una vez; se queda con las manos arriba). desde = segundo en que empieza. Uso: rey(cr, x, y, 1.2, "feliz", (0, 0), t, **gesto("explica", lt))"""
    dur, cl = _GESTOS[nombre]; out = []
    for i, ret in ((0, .07), (1, 0.0)):
        u = max(0, t - desde - ret); u = u % dur if dur else u; sg = -1 if i == 0 else 1; P = lambda c: c[1 + i] or _REPOSO[i]; v = P(cl[-1])
        for a, b in zip(cl, cl[1:]):
            if a[0] <= u < b[0]: v = _arco(P(a), P(b), ease((u - a[0]) / (b[0] - a[0])), sg); break
        else:
            if dur and u >= cl[-1][0]: v = _arco(P(cl[-1]), P(cl[0]), ease((u - cl[-1][0]) / (dur - cl[-1][0])), sg)
            elif not dur and u >= cl[-1][0]: v = (v[0], v[1] + 5 * math.sin(u * 17 + i))
        out.append(v)
    return dict(mi=out[0], md=out[1])
class camara:
    """with camara(cr, z, x, y, giro, dx, dy): acerca (z ≥ 1) hacia (x, y). Con giro usa z ≥ 1.06 para que no asome el borde."""
    def __init__(s, cr, z=1.0, x=None, y=None, giro=0.0, dx=0.0, dy=0.0): s.a = (cr, z, W / 2 if x is None else x, H / 2 if y is None else y, giro, dx, dy)
    def __enter__(s): cr, z, x, y, g, dx, dy = s.a; cr.save(); cr.translate(x + dx, y + dy); cr.rotate(g); cr.scale(z, z); cr.translate(-x, -y); return cr
    def __exit__(s, *_): s.a[0].restore()

# ---------- cara común ----------
def ojos(cr, x, y, r, expr="normal", mira=(0, 0), t=0.0, piel=BLANCO, sep=1.0, ceja=INK):
    """Dos ojos grandes y pegados. r = radio. Devuelve nada."""
    ab = {"susto": 1.22, "panico": 1.3, "agotado": 1.0}.get(expr, 1.0); pest = t > .6 and (t % 3.1) < .1 and expr not in ("susto", "panico")
    for sg in (-1, 1):
        ex = x + sg * r * .92 * sep; rx, ry = r * .9 * ab, r * 1.14 * ab * (1.06 if sg > 0 else 1)
        if expr == "agotado": cr.new_path(); elipse(cr, ex, y + ry * .62, rx * 1.08, ry * .72); plano(cr, mez(piel, (120, 60, 150), .55), 5)
        if expr == "feliz" or pest: cr.new_sub_path(); cr.arc(ex, y + ry * .35, rx * .8, TAU * .5 + .15, TAU - .15) if expr == "feliz" else cr.arc(ex, y, rx * .8, .2, TAU / 2 - .2); col(cr, INK); cr.set_line_width(r * .26); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); continue
        elipse(cr, ex, y, rx, ry); vol(cr, (255, 255, 255), max(r * .17, 5), som=.16, brillo=False); cr.save(); elipse(cr, ex, y, rx * .94, ry * .94); cr.clip()
        p = r * {"susto": .34, "panico": .24}.get(expr, .54); px, py = ex + mira[0] * rx * .46 - sg * r * .08, y + mira[1] * ry * .5 + (ry * .12 if expr == "agotado" else 0)
        elipse(cr, px, py, p, p * 1.12); plano(cr, (22, 10, 30)); elipse(cr, px - p * .34, py - p * .42, p * .36, p * .36); plano(cr, BLANCO); elipse(cr, px + p * .36, py + p * .4, p * .17, p * .17); plano(cr, BLANCO)
        if expr == "agotado":
            cr.set_line_width(3)
            for q in (-.8, .3, .9): linea(cr, [(ex + math.cos(q) * rx, y + math.sin(q) * ry * .9), (ex + math.cos(q + .2) * rx * .66, y + math.sin(q) * ry * .6)], 4, ROJO, .85)
        par = {"picaro": (.36, .12), "agotado": (.5, 0), "enfado": (.34, .26), "duda": (.42 if sg < 0 else .08, 0), "chulo": (.42, 0), "asco": (.4, -.1)}.get(expr)
        if par: f, inc = par; yy = y - ry + 2 * ry * f; poli(cr, [(ex - rx * 1.3, y - ry * 1.3), (ex + rx * 1.3, y - ry * 1.3), (ex + rx * 1.3, yy - sg * inc * ry), (ex - rx * 1.3, yy + sg * inc * ry)]); plano(cr, mez(piel, osc(piel, .5), .28), r * .15)
        cr.restore(); elipse(cr, ex, y, rx, ry); col(cr, INK); cr.set_line_width(max(r * .17, 5)); cr.stroke()
    if expr == "feliz": return
    d, g = {"susto": (-.42, .3), "panico": (-.5, .42), "agotado": (.0, .3), "picaro": (.12, -.34), "enfado": (.3, -.45), "duda": (-.2, .05), "asco": (.1, .2)}.get(expr, (-.12, 0))
    for sg in (-1, 1):
        q = x + sg * r * 1.0 * sep; yy = y - r * (1.5 + .5 * (ab - 1)) + d * r * .6 - (r * .3 if expr == "duda" and sg > 0 else 0); linea(cr, [(q - sg * r * .62, yy - g * r * .5), (q, yy - r * .16), (q + sg * r * .7, yy + g * r * .75)], r * .32, ceja, curva=True)
def boca(cr, x, y, r, expr="normal", t=0.0):
    """r = media anchura."""
    if expr in ("susto", "panico", "grito"):
        k = 1 + .05 * math.sin(t * 34) if t else 1; cr.move_to(x - r * .72, y - r * .1); cr.curve_to(x - r * .7, y - r * .75, x + r * .7, y - r * .75, x + r * .72, y - r * .1); cr.curve_to(x + r * .85, y + r * 1.25 * k, x - r * .85, y + r * 1.25 * k, x - r * .72, y - r * .1); cr.close_path(); vol(cr, BOCA, r * .16, brillo=False, guarda=True)
        cr.save(); cr.clip(); caja(cr, x - r * .6, y - r * .8, r * 1.2, r * .5, r * .14); plano(cr, BLANCO, r * .06); elipse(cr, x + r * .05, y + r * .85, r * .5, r * .42); plano(cr, ROSA, r * .05); cr.restore(); cr.new_path()
    elif expr in ("feliz", "sonrisa"):
        cr.move_to(x - r, y - r * .3); cr.curve_to(x - r * .5, y - r * .1, x + r * .5, y - r * .1, x + r, y - r * .3); cr.curve_to(x + r * .85, y + r, x - r * .85, y + r, x - r, y - r * .3); cr.close_path(); vol(cr, BOCA, r * .14, brillo=False, guarda=True); cr.save(); cr.clip(); cr.rectangle(x - r, y - r * .5, 2 * r, r * .55); plano(cr, BLANCO, r * .05); elipse(cr, x, y + r * .72, r * .5, r * .3); plano(cr, ROSA); cr.restore(); cr.new_path()
    elif expr in ("picaro", "chulo"): linea(cr, [(x - r * .8, y + r * .1), (x + r * .2, y + r * .42), (x + r, y - r * .35)], r * .19, curva=True); linea(cr, [(x + r * .84, y - r * .5), (x + r * 1.12, y - r * .24)], r * .15)
    elif expr in ("enfado", "dientes", "asco"):
        caja(cr, x - r * .9, y - r * .32, r * 1.8, r * .72, r * .22); vol(cr, BLANCO, r * .14, som=.15); [linea(cr, [(x + q * r, y - r * .3), (x + q * r, y + r * .36)], r * .07) for q in (-.5, -.08, .34)]; linea(cr, [(x - r * .85, y + r * .03), (x + r * .85, y + r * .03)], r * .07)
    elif expr in ("agotado", "mareo"): linea(cr, [(x - r * .8, y + r * .1), (x - r * .4, y - r * .18), (x, y + r * .15), (x + r * .4, y - r * .16), (x + r * .8, y + r * .14)], r * .19, curva=True)
    elif expr == "triste": linea(cr, [(x - r * .7, y + r * .3), (x, y - r * .25), (x + r * .7, y + r * .3)], r * .18, curva=True)
    elif expr == "habla": k = .25 + .55 * abs(math.sin(t * 12)); elipse(cr, x, y, r * .55, r * k); vol(cr, BOCA, r * .14, brillo=False)
    else: linea(cr, [(x - r * .5, y), (x + r * .1, y + r * .1), (x + r * .55, y - r * .06)], r * .18, curva=True)
def rubor(cr, x, y, sep, c=(255, 90, 110)):
    for sg in (-1, 1): elipse(cr, x + sg * sep, y, 22, 13); plano(cr, c, 0, .5); [linea(cr, [(x + sg * sep - 8 + q, y + 7), (x + sg * sep - 1 + q, y - 8)], 4, osc(c, .3), .8) for q in (-2, 9)]

# ---------- los cuatro protagonistas (cabeza + ropa) ----------
def _p(k, **d): d.update(k); return d
def _diana(cr, x, y, r):
    elipse(cr, x, y, r, r); vol(cr, BLANCO, 7, som=.2)
    for a in (0, TAU / 2): cr.move_to(x, y); cr.arc(x, y, r * .8, a, a + TAU / 4); cr.close_path(); plano(cr, INK)
def dumi(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, traje="mono", casco=False, **k):
    """SIMULACRO. Muñeco de pruebas de choque: cabeza amarilla con dianas. traje: mono (naranja), astro (blanco y naranja)."""
    c = {"mono": (255, 104, 30), "astro": (238, 242, 252)}[traje]
    def cab(cr):
        caja(cr, -24, -20, 48, 40, 10); vol(cr, (90, 90, 110), 7)
        with en(cr, 0, -112):
            _diana(cr, -112, 6, 30); elipse(cr, 0, 0, 118, 112); vol(cr, (255, 196, 20), 10); linea(cr, [(-4, -108), (4, -84), (2, -66)], 5, osc(AMARILLO, .4), curva=True); [(elipse(cr, sg * 66, -76, 7, 7), vol(cr, METAL, 3)) for sg in (-1, 1)]
            _diana(cr, 112, 6, 30); ojos(cr, 6 + mira[0] * 8, -22, 36, expr, mira, t, (255, 196, 20)); boca(cr, 8 + mira[0] * 12, 54, 38, expr, t); rubor(cr, 4, 34, 84, NARANJA) if expr not in ("susto", "panico") else None
            if casco: elipse(cr, 0, 0, 168, 162); col(cr, (150, 230, 255), .2); cr.fill_preserve(); col(cr, INK); cr.set_line_width(26); cr.stroke_preserve(); col(cr, (232, 238, 250)); cr.set_line_width(12); cr.stroke(); cr.arc(0, 0, 138, TAU * .53, TAU * .66); col(cr, BLANCO, .9); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.arc(0, 0, 138, TAU * .69, TAU * .71); cr.stroke()
    def tor(cr, _):
        _tronco(cr); vol(cr, c); cr.save(); _tronco(cr); cr.clip(); poli(cr, [(-110, -62), (110, -62), (110, -38), (-110, -38)]); plano(cr, NARANJA if traje == "astro" else AMARILLO, 6); cr.restore(); _diana(cr, 0, -124, 30)
        if traje == "astro": [linea(cr, [(sg * 40, -200), (sg * 46, -160)], 14, NARANJA) for sg in (-1, 1)]
    cuerpo(cr, x, y, e, cab, tor, t=t, **_p(k, manga=c, pant=(50, 60, 130) if traje == "mono" else (216, 224, 242), zap=(40, 190, 220) if traje == "mono" else NARANJA, guante=(255, 196, 20) if traje == "mono" else (255, 150, 40)))
def corazon(cr, x, y, e=1.0, expr="feliz", t=0.0, mira=(0, 0), c=(236, 30, 60)):
    b = 1 + .07 * abs(math.sin(t * 5.2))
    with en(cr, x, y, e * b): cr.move_to(0, 62); cr.curve_to(-96, 0, -78, -70, -34, -66); cr.curve_to(-12, -64, 0, -46, 0, -38); cr.curve_to(0, -46, 12, -64, 34, -66); cr.curve_to(78, -70, 96, 0, 0, 62); cr.close_path(); vol(cr, c, 8); ojos(cr, 0, -14, 16, expr, mira, t, c); boca(cr, 0, 18, 16, expr, t)
def rey(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, ventana=True, organo="feliz", **k):
    """CUERPO EN JAQUE. El rey de ajedrez: piel coral, corona con cruz, camiseta blanca con una ventana en la barriga por la que se le ven los órganos. organo = cara del corazón."""
    P = (255, 128, 108)
    def cab(cr):
        caja(cr, -26, -22, 52, 40, 12); vol(cr, P, 8)
        with en(cr, 0, -104):
            for sg in (-1, 1): elipse(cr, sg * 104, 14, 24, 30); vol(cr, P, 8)
            poli(cr, [(-88, -66), (-106, -168), (-52, -128), (0, -182), (52, -128), (106, -168), (88, -66)]); vol(cr, (255, 200, 20), 9); [(elipse(cr, q, r, 13, 13), vol(cr, ROJO, 6)) for q, r in ((-106, -170), (106, -170))]
            for w, c in ((34, INK), (18, (255, 200, 20))): linea(cr, [(0, -238), (0, -188)], w, c); linea(cr, [(-22, -218), (22, -218)], w, c)
            cr.move_to(-104, -20); cr.curve_to(-112, -112, 112, -112, 104, -20); cr.curve_to(128, 60, 84, 118, 0, 118); cr.curve_to(-84, 118, -128, 60, -104, -20); cr.close_path(); vol(cr, P, 10); caja(cr, -98, -84, 196, 32, 14); vol(cr, (255, 200, 20), 8); [(elipse(cr, q, -68, 9, 9), plano(cr, (40, 190, 200), 4)) for q in (-54, 0, 54)]
            ojos(cr, 4 + mira[0] * 8, 0, 33, expr, mira, t, P, ceja=(110, 26, 40)); elipse(cr, 6 + mira[0] * 16, 40, 17, 13); vol(cr, (255, 96, 84), 6); boca(cr, 6 + mira[0] * 12, 76, 32, expr, t); rubor(cr, 4, 44, 82)
    def tor(cr, _):
        _tronco(cr, 80, 78); vol(cr, (250, 250, 255), som=.3)
        if ventana:
            elipse(cr, 0, -84, 62, 66); vol(cr, (255, 200, 20), 8); elipse(cr, 0, -84, 49, 53); vol(cr, (120, 16, 48), 6, brillo=False); cr.save(); elipse(cr, 0, -84, 47, 51); cr.clip()
            linea(cr, [(-50, -48), (-26, -58), (-8, -40), (14, -56), (30, -42), (52, -54)], 17, ROSA, curva=True); corazon(cr, 0, -92, .54, organo, t); cr.restore(); cr.new_path(); cr.arc(0, -84, 42, TAU * .54, TAU * .68); col(cr, BLANCO, .85); cr.set_line_width(7); cr.stroke()
    cuerpo(cr, x, y, e, cab, tor, t=t, **_p(k, manga=(250, 250, 255), pant=(30, 176, 186), zap=(236, 44, 60), guante=P))
def tique(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, mochila=True, **k):
    """BILLETE SOLO IDA. El viajero con cabeza de billete de cartón (muescas, taladro y sello), gabardina verde, bufanda roja y mochila."""
    P = (255, 226, 160); G = (30, 130, 96)
    def bil(cr):
        w, h, r = 104, 122, 22; cr.new_path(); cr.move_to(-w, -h)
        n = 6
        for i in range(n): q = -w + 2 * w * (i + .5) / n; cr.line_to(q - 9, -h); cr.arc_negative(q, -h, 9, TAU / 2, 0)
        cr.line_to(w, -h); cr.line_to(w, -r + 10); cr.arc_negative(w, 10, r, -TAU / 4, TAU / 4); cr.line_to(w, h)
        for i in range(n): q = w - 2 * w * (i + .5) / n; cr.line_to(q + 9, h); cr.arc_negative(q, h, 9, 0, -TAU / 2)
        cr.line_to(-w, h); cr.line_to(-w, r + 10); cr.arc_negative(-w, 10, r, TAU / 4, -TAU / 4); cr.close_path()
    def cab(cr):
        with en(cr, 0, -128):
            bil(cr); vol(cr, P, 10); cr.save(); bil(cr); cr.clip(); cr.rectangle(-110, -98, 220, 24); plano(cr, ROJO); [linea(cr, [(-80 + 26 * i, 98 - (i % 2) * 3), (-66 + 26 * i, 98)], 7, osc(P, .4), .8) for i in range(7)]; cr.restore()
            elipse(cr, 72, -50, 13, 13); plano(cr, osc(P, .8), 5); ojos(cr, 2 + mira[0] * 8, -16, 34, expr, mira, t, P); boca(cr, 4 + mira[0] * 12, 56, 36, expr, t); rubor(cr, 2, 34, 74)
        cr.move_to(-64, -14); cr.curve_to(-40, 16, 40, 16, 64, -14); cr.curve_to(70, 20, 40, 40, 0, 40); cr.curve_to(-40, 40, -70, 20, -64, -14); cr.close_path(); vol(cr, ROJO, 8); v = 14 * math.sin(t * 4) if t else 0; cr.move_to(-50, 22); cr.curve_to(-86, 40, -96, 80 + v, -130, 86 + v); cr.line_to(-116, 124 + v); cr.curve_to(-70, 116 + v, -48, 70, -24, 36); cr.close_path(); vol(cr, ROJO, 8)
    def tor(cr, _):
        if mochila: caja(cr, -116, -196, 90, 170, 30); vol(cr, (196, 108, 40), 9); caja(cr, -122, -104, 60, 60, 14); vol(cr, (220, 134, 56), 7); caja(cr, -120, -226, 84, 36, 18); vol(cr, (60, 120, 190), 8)
        cr.move_to(-66, -180); cr.curve_to(-60, -214, 60, -214, 70, -180); cr.curve_to(84, -80, 84, 0, 100, 66); cr.line_to(12, 54); cr.line_to(0, 20); cr.line_to(-12, 54); cr.line_to(-96, 66); cr.curve_to(-82, 0, -80, -80, -66, -180); cr.close_path(); vol(cr, G); linea(cr, [(0, -196), (0, 20)], 6); caja(cr, -84, -66, 170, 24, 8); vol(cr, (110, 64, 34), 6); caja(cr, -16, -72, 34, 36, 6); vol(cr, AMARILLO, 5); [(elipse(cr, 22, q, 8, 8), vol(cr, AMARILLO, 4)) for q in (-150, -110, -20)]
    cuerpo(cr, x, y, e, cab, tor, t=t, **_p(k, manga=G, pant=(92, 70, 120), zap=(130, 70, 36), guante=P))
def maestro(cr, x, y, e=1.0, expr="picaro", mira=(0, 0), t=0.0, **k):
    """GOLPE MAESTRO. El ladrón de guante blanco: bombín con cinta dorada, antifaz, bigote de puntas, traje morado y corbata dorada."""
    P = (255, 190, 142); T = (92, 44, 160)
    def cab(cr):
        caja(cr, -24, -22, 48, 40, 12); vol(cr, P, 8)
        with en(cr, 0, -100):
            for sg in (-1, 1): elipse(cr, sg * 100, 8, 22, 28); vol(cr, P, 8)
            cr.move_to(-100, -20); cr.curve_to(-104, -120, 104, -120, 100, -20); cr.curve_to(106, 60, 50, 116, 0, 116); cr.curve_to(-50, 116, -106, 60, -100, -20); cr.close_path(); vol(cr, P, 10)
            cr.move_to(-103, -46); cr.curve_to(-60, -62, 60, -62, 103, -46); cr.curve_to(110, 10, 60, 34, 6, 12); cr.curve_to(-60, 34, -110, 10, -103, -46); cr.close_path(); vol(cr, (44, 30, 66), 7); poli(cr, [(-98, -30), (-150, -56), (-142, -14)]); vol(cr, (44, 30, 66), 7)
            ojos(cr, 4 + mira[0] * 8, -18, 29, expr, mira, t, (70, 50, 100), 1.15, ceja=(44, 24, 30))
            elipse(cr, 8 + mira[0] * 18, 26, 24, 19); vol(cr, (255, 150, 112), 7); boca(cr, 10 + mira[0] * 12, 82, 26, expr, t); bx = 8 + mira[0] * 14
            for sg in (-1, 1): cr.move_to(bx, 46); cr.curve_to(bx + sg * 34, 40, bx + sg * 56, 66, bx + sg * 92, 26); cr.curve_to(bx + sg * 84, 80, bx + sg * 30, 78, bx, 58); cr.close_path(); vol(cr, (60, 30, 36), 6)
            cr.move_to(-92, -62); cr.curve_to(-96, -206, 96, -206, 92, -62); cr.close_path(); vol(cr, (52, 40, 78), 10); cr.move_to(-94, -92); cr.curve_to(-40, -78, 40, -78, 94, -92); cr.line_to(94, -62); cr.curve_to(40, -48, -40, -48, -94, -62); cr.close_path(); vol(cr, (255, 196, 20), 7)
            cr.move_to(-140, -74); cr.curve_to(-120, -46, 120, -46, 140, -74); cr.curve_to(150, -40, 90, -28, 0, -28); cr.curve_to(-90, -28, -150, -40, -140, -74); cr.close_path(); vol(cr, (52, 40, 78), 9)
    def tor(cr, _):
        _tronco(cr, 78, 66); vol(cr, T); poli(cr, [(-34, -212), (34, -212), (4, -92)]); vol(cr, BLANCO, 7, som=.2); poli(cr, [(-13, -204), (13, -204), (18, -120), (2, -94), (-14, -120)]); vol(cr, AMARILLO, 6); poli(cr, [(-36, -214), (-62, -170), (-30, -150), (2, -90)]); vol(cr, cla(T, .18), 7); poli(cr, [(36, -214), (62, -170), (34, -150), (4, -90)]); vol(cr, cla(T, .1), 7); [(elipse(cr, 6, q, 8, 8), vol(cr, AMARILLO, 4)) for q in (-62, -28)]
    cuerpo(cr, x, y, e, cab, tor, t=t, **_p(k, manga=T, pant=(66, 34, 120), zap=(40, 26, 50), guante=BLANCO))

def persona(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, piel=PIEL, pelo=(96, 48, 30), peinado="corto", ropa=(40, 150, 220), falda=None, gorro=None, cg=(36, 60, 150), bigote=False, barba=False, gafas=False, ancho=1.0, torso=None, **k):
    """Secundario de cualquier canal. peinado: corto, largo, moño, calvo, rizos · gorro: policia, chistera, casco, marinero, pirata, gorra, boina, None · ancho = corpulencia · falda = color. NO sustituye al protagonista del canal."""
    def cab(cr):
        caja(cr, -24, -22, 48, 40, 12); vol(cr, piel, 8)
        with en(cr, 0, -98):
            if peinado == "largo": cr.move_to(-112, -30); cr.curve_to(-130, -170, 130, -170, 112, -30); cr.curve_to(140, 60, 120, 110, 100, 140); cr.line_to(-100, 140); cr.curve_to(-120, 110, -140, 60, -112, -30); cr.close_path(); vol(cr, pelo, 9)
            if peinado == "moño": elipse(cr, 0, -150, 52, 48); vol(cr, pelo, 9); elipse(cr, 0, -50, 122, 102); vol(cr, pelo, 9)
            if peinado == "rizos": [(elipse(cr, 104 * math.cos(q), -36 + 92 * math.sin(q), 42, 42), vol(cr, pelo, 8)) for q in [TAU * (.45 + i * .085) for i in range(8)]]
            for sg in (-1, 1): elipse(cr, sg * 98, 10, 22, 28); vol(cr, piel, 8)
            cr.move_to(-98, -20); cr.curve_to(-102, -116, 102, -116, 98, -20); cr.curve_to(108, 70, 56, 114, 0, 114); cr.curve_to(-56, 114, -108, 70, -98, -20); cr.close_path(); vol(cr, piel, 10)
            if barba: cr.move_to(-101, 6); cr.curve_to(-60, 44, 60, 44, 101, 6); cr.curve_to(104, 100, 50, 150, 0, 150); cr.curve_to(-50, 150, -104, 100, -101, 6); cr.close_path(); vol(cr, pelo, 8)
            if peinado in ("corto", "largo", "moño", "rizos") and not gorro: cr.move_to(-104, -14); cr.curve_to(-116, -140, 116, -150, 104, -14); cr.curve_to(84, -56, 50, -70, 20, -66); cr.curve_to(-30, -58, -80, -60, -104, -14); cr.close_path(); vol(cr, pelo, 8)
            ojos(cr, 4 + mira[0] * 8, -8, 31, expr, mira, t, piel, ceja=osc(pelo, .4))
            if gafas: [(elipse(cr, 4 + mira[0] * 8 + sg * 32, -8, 40, 42), plano_borde(cr, 9)) for sg in (-1, 1)]
            elipse(cr, 6 + mira[0] * 16, 34, 20, 16); vol(cr, mez(piel, (255, 90, 80), .35), 7); boca(cr, 6 + mira[0] * 12, 74, 29, expr, t); rubor(cr, 4, 38, 74)
            if bigote: bx = 6 + mira[0] * 14; suave(cr, [(bx, 44), (bx + 40, 40), (bx + 66, 72), (bx + 26, 66), (bx, 60), (bx - 26, 66), (bx - 66, 72), (bx - 40, 40)]); vol(cr, pelo, 7)
            if gorro == "policia": cr.move_to(-96, -56); cr.line_to(-134, -120); cr.curve_to(-80, -172, 80, -172, 134, -120); cr.line_to(96, -56); cr.close_path(); vol(cr, cg, 9); caja(cr, -98, -82, 196, 28, 8); vol(cr, (28, 26, 50), 7); cr.move_to(-92, -58); cr.curve_to(-50, -24, 60, -24, 104, -50); cr.line_to(94, -62); cr.close_path(); vol(cr, (28, 26, 50), 7); elipse(cr, 0, -114, 20, 22); vol(cr, AMARILLO, 6)
            if gorro == "chistera": poli(cr, [(-80, -66), (-90, -230), (90, -230), (80, -66)]); vol(cr, cg, 10); caja(cr, -84, -108, 168, 32, 4); vol(cr, ROJO, 7); caja(cr, -136, -80, 272, 28, 14); vol(cr, cg, 9)
            if gorro == "casco": cr.move_to(-112, -44); cr.curve_to(-116, -176, 116, -176, 112, -44); cr.close_path(); vol(cr, cg, 10); caja(cr, -132, -60, 264, 26, 13); vol(cr, cg, 8)
            if gorro == "gorra": cr.move_to(-106, -44); cr.curve_to(-112, -168, 104, -172, 106, -48); cr.close_path(); vol(cr, cg, 10); cr.move_to(-30, -62); cr.curve_to(40, -84, 130, -76, 168, -36); cr.curve_to(110, -44, 30, -40, -30, -40); cr.close_path(); vol(cr, osc(cg, .2), 8); elipse(cr, 0, -142, 12, 8); vol(cr, cla(cg, .3), 4)
            if gorro == "boina": cr.move_to(-112, -46); cr.curve_to(-150, -120, -40, -160, 40, -146); cr.curve_to(120, -136, 150, -80, 132, -44); cr.curve_to(60, -66, -50, -66, -112, -46); cr.close_path(); vol(cr, cg, 10); cr.move_to(20, -58); cr.curve_to(70, -70, 130, -62, 156, -30); cr.curve_to(110, -36, 60, -38, 20, -38); cr.close_path(); vol(cr, osc(cg, .25), 7)
            if gorro == "marinero": caja(cr, -94, -86, 188, 42, 12); vol(cr, BLANCO, 8); elipse(cr, 0, -96, 86, 34); vol(cr, BLANCO, 8)
            if gorro == "pirata": suave(cr, [(-160, -40), (-110, -90), (-70, -170), (0, -184), (70, -170), (110, -90), (160, -40), (60, -66), (-60, -66)]); vol(cr, cg, 10); elipse(cr, 0, -112, 24, 22); vol(cr, BLANCO, 5); [(elipse(cr, sg * 9, -114, 6, 7), plano(cr, INK)) for sg in (-1, 1)]; caja(cr, -11, -98, 22, 14, 4); vol(cr, BLANCO, 4)
    def tor(cr, _):
        if falda: suave(cr, [(-50, -60), (-90, 60), (-120, 150), (0, 162), (120, 150), (90, 60), (50, -60)]); vol(cr, falda, 9)
        cr.save(); cr.scale(ancho, 1); _tronco(cr); vol(cr, ropa); cr.restore()
        if gorro == "policia": caja(cr, -76 * ancho, -40, 152 * ancho, 28, 6); vol(cr, (28, 26, 50), 6); caja(cr, -18, -44, 36, 36, 5); vol(cr, AMARILLO, 5); [(elipse(cr, 0, q, 7, 7), vol(cr, AMARILLO, 4)) for q in (-180, -140, -100, -64)]; elipse(cr, 40, -150, 18, 20); vol(cr, AMARILLO, 5)
    cuerpo(cr, x, y, e, cab, torso or tor, t=t, **_p(dict(manga=ropa, guante=piel, pant=osc(ropa, .4), zap=(70, 40, 40)), **k))

# ---------- acabado ----------
def lienzo(w=None, h=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w or W, h or H); cr = cairo.Context(s); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_cap(cairo.LINE_CAP_ROUND); return s, cr
def acabado(s, sat=1.14, bloom=.16):
    """Superficie cairo → fotograma BGR con el color subido y un poco de resplandor en las luces."""
    s.flush(); w, h = s.get_width(), s.get_height(); a = np.ndarray((h, w, 4), np.uint8, s.get_data())[..., :3]
    q = cv2.resize(a, (w // 4, h // 4), interpolation=cv2.INTER_AREA); q = cv2.subtract(q, (150, 150, 150, 0)); q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 9), (w, h), interpolation=cv2.INTER_LINEAR)
    g = cv2.cvtColor(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); a = cv2.addWeighted(a, sat, g, 1 - sat, 0); a = cv2.addWeighted(a, 1, q, bloom * 3, 0)
    return cv2.multiply(a, _luz(w, h), scale=1 / 255) if h > w else a
@functools.lru_cache(2)
def _luz(w, h):
    """Caída de luz hacia abajo en vertical: el suelo vacío deja de competir con la escena y el subtítulo se lee mejor."""
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None]; k = 1 - .42 * np.clip((y - .7) / .3, 0, 1) ** 1.3; m = (np.repeat(k, w, 1) * 255).astype(np.uint8)
    return cv2.merge([cv2.convertScaleAbs(m, alpha=.9, beta=25.5), m, m])          # la sombra tira a morado, no a gris
def esc(g):
    """Decorador de escenas para short.py y largo.py: @e_ def nombre(cr, t, lt, d) → crea sc_nombre. t = tiempo total, lt = tiempo dentro del plano, d = duración del plano."""
    def deco(fn):
        def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"]); return acabado(su)
        g["sc_" + fn.__name__] = sc; return sc
    return deco
