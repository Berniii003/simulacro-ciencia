"""Short C11 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si se te duerme una pierna? Estilo VIVO (ESTILO.md) con el rey.
La pierna dormida es un personaje con antifaz; el nervio, un cable amarillo con cara; el hormigueo, hormigas con casco que lo reparan.
Sospechoso falso (la sangre) → culpable (el nervio aplastado) → experimentos del manguito (1947 y 1949) → parálisis del sábado noche → bucle al váter."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES
from sh_casco import seso, glob

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C11_pierna"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C11_pierna_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI SE TE DUERME UNA PIERNA?"
ACCENT = ("DUERME", "PIERNA?")
ROOT = 49.0
SFX = {"toca": "whoosh", "sangre": "whoosh", "nervio": "hit", "borde": "boom", "llama": "whoosh", "manguito": "whoosh", "quince": "whoosh", "terciopelo": "whoosh", "soltar": "whoosh", "alfileres": "hit", "despierta": "boom", "giro": "hit", "minutos": "whoosh", "silla": "whoosh", "sabado": "boom", "molesta": "hit", "final": "whoosh"}
VIVO = True; ENDY = 318
TELA = (30, 176, 186); PIELR = (255, 128, 108); NERV = (255, 214, 40); LILA = (150, 80, 220); TERC = (130, 30, 120); PARED = (255, 150, 130)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__.rstrip("_")] = sc; return sc

# ---------- piezas ----------
def antifaz(cr, x, y, e=1.0, g=0.0, ancho=110):
    """Antifaz de dormir con pestañas y goma."""
    with en(cr, x, y, e, g):
        linea(cr, [(-ancho, -4), (ancho, -4)], 26); linea(cr, [(-ancho, -4), (ancho, -4)], 13, osc(LILA, .2))
        suave(cr, [(-104, -34), (-50, -54), (0, -34), (50, -54), (104, -34), (98, 34), (50, 52), (0, 20), (-50, 52), (-98, 34)]); vol(cr, LILA, 8)
        for sg in (-1, 1): cr.new_path(); cr.arc(sg * 50, -8, 28, .25, TAU / 2 - .25); col(cr, BLANCO); cr.set_line_width(8); cr.stroke(); [linea(cr, [(sg * 50 + 28 * math.cos(a), -8 + 28 * math.sin(a)), (sg * 50 + 42 * math.cos(a), -8 + 42 * math.sin(a))], 6, BLANCO) for a in (.6, 1.57, 2.54)]
def zetas(cr, x, y, t, e=1.0, c=BLANCO):
    for i in range(3): f = (t * .55 + i / 3) % 1; texto(cr, "Z", x + 90 * e * f + 14 * math.sin(f * 9), y - 230 * e * f, (44 + 60 * f) * e, "cuerpo", c, giro=.2 * math.sin(f * 7), fondo=.08) if f < .9 else None
def pierna(cr, x, y, e=1.0, t=0.0, L=640, w=190, b=0.0, g=0.0, expr=None, mira=(0, 0), c=TELA, quit=0.0, desnuda=False):
    """La pierna como personaje, con la suela en (x, y). expr=None → dormida con antifaz y ronquido. b = cuánto se dobla. quit = antifaz subido 0–1."""
    with en(cr, x, y, e, g):
        r = 1 + .03 * math.sin(t * 3); k = w / 190; h = -150 * k; my = lerp(-L, h, .5); q = lambda f: ((1 - f) ** 2 * 0 + 2 * f * (1 - f) * b * 1.7, (1 - f) ** 2 * -L + 2 * f * (1 - f) * my + f * f * h)
        tubo(cr, [(0, h - 20), (0, h * .6), (0, -34 * k)], 96 * k, PIELR, 11)
        I, D_ = [], []                                                          # pernera: muslo ancho, rodilla marcada, bajo estrecho
        for i in range(15):
            f = i / 14; (x0, y0), (x1, y1) = q(max(f - .02, 0)), q(min(f + .02, 1)); m = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / m, (x1 - x0) / m; z = w * r * .5 * (lerp(1.16, .82, f) + .07 * math.exp(-((f - .56) / .09) ** 2) - .3 * max(0, .1 - f) * 10 * .6); X, Y = q(f); I.append((X - nx * z, Y - ny * z)); D_.append((X + nx * z, Y + ny * z))
        poli(cr, I + D_[::-1]); vol(cr, c, 12); linea(cr, [(X * .93, Y) for X, Y in D_[2:13]], 6 * k, osc(c, .3), .6, True)
        kx, ky = q(.6); [(cr.new_path(), cr.arc(kx, ky - 6 * k + 26 * k * j, 46 * k, .5, TAU / 2 - .5), col(cr, osc(c, .4), .8), cr.set_line_width(8 * k), cr.stroke()) for j in (0, 1)]
        caja(cr, -88 * k, h - 26 * k, 176 * k, 46 * k, 16 * k); vol(cr, cla(c, .5), 9)
        with en(cr, -14 * k, 0, 2.1 * k): zapato(cr, 0, -2, 0, ROJO)
        fx, fy = q(.27)
        if expr is None: antifaz(cr, fx, fy, .86 * k); elipse(cr, fx + 4, fy + 92 * k, 20 * k * (1 + .5 * abs(math.sin(t * 1.7))), 18 * k * (1 + .6 * abs(math.sin(t * 1.7)))); vol(cr, BOCA, 7, brillo=False)
        else:
            ojos(cr, fx, fy, 44 * k, expr, mira, t, c); boca(cr, fx, fy + 100 * k, 42 * k, expr, t)
            if quit: antifaz(cr, fx, fy - 130 * k * quit, .86 * k, .08)
def conpierna(t, e=.44, b=0.0, expr=None, x=36, L=470, w=236, g=0.0, mira=(0, 0)):
    """Para delante= del rey: su pierna derecha, enorme, es la dormida."""
    return lambda cr: pierna(cr, x, 4, e, t, L, w, b, g, expr, mira)
def nervio(cr, p, t, expr="agotado", w=96, ci=None, mira=(0, 0), c=NERV, r=38, pelos=False):
    """El nervio: cable amarillo y gordo por los puntos p, con cara en el punto ci y fibras en las puntas."""
    for (x, y), (x2, y2) in ((p[0], p[1]), (p[-1], p[-2])):
        a = math.atan2(y - y2, x - x2); [linea(cr, [(x, y), (x + math.cos(a + q) * 100, y + math.sin(a + q) * 100 + 8 * math.sin(t * 7 + q * 5))], z, cc) for z, cc in ((24, INK), (12, NARANJA)) for q in (-.6, -.2, .2, .6)]
    for z, cc in ((w + 22, INK), (w, osc(c, .18)), (w * .7, c)): linea(cr, p, z, cc, 1, True)
    linea(cr, [(x - w * .2, y - w * .1) for x, y in p], w * .12, cla(c, .7), .8, True)
    x, y = p[len(p) // 2] if ci is None else ci
    if pelos: [linea(cr, [(x + q * 26, y - r * 1.5), (x + q * 44 + 6 * math.sin(t * 22 + q), y - r * 2.9 - 12 * (q % 2))], 12, INK) for q in (-2, -1, 0, 1, 2)]
    ojos(cr, x, y, r, expr, mira, t, c); boca(cr, x, y + r * 1.75, r * .8, expr, t)
def vater(cr, x, y, e=1.0, cara=None, t=0.0, mira=(0, 0)):
    """Váter de lado; la tapa del asiento queda a −190 del suelo."""
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 200); caja(cr, -236, -440, 116, 300, 20); vol(cr, BLANCO, 10); caja(cr, -250, -462, 144, 40, 16); vol(cr, BLANCO, 9); caja(cr, -200, -482, 44, 26, 10); vol(cr, METAL, 7)
        suave(cr, [(-150, -180), (150, -180), (140, -90), (60, -50), (70, 0), (-90, 0), (-90, -50), (-150, -90)]); vol(cr, BLANCO, 11); caja(cr, -160, -206, 330, 36, 18); vol(cr, (80, 170, 250), 9)
        if cara: ojos(cr, 0, -126, 24, cara, mira, t); boca(cr, 0, -84, 22, cara, t)
def tele(cr, x, y, e=1.0, g=0.0, t=0.0, c=(255, 90, 140)):
    """Móvil de colores: vídeos que suben sin parar."""
    with en(cr, x, y, e, g):
        caja(cr, -52, -96, 104, 192, 20); vol(cr, (50, 44, 80), 8); caja(cr, -42, -84, 84, 168, 12); cr.save(); cr.clip_preserve(); plano(cr, (40, 40, 110))
        for i in range(4): yy = (i * 90 - t * 160) % 360 - 180; caja(cr, -38, yy, 76, 80, 8); plano(cr, (c, AMARILLO, (90, 220, 200), CIELO)[i]); poli(cr, [(-12, yy + 22), (18, yy + 40), (-12, yy + 58)]); plano(cr, BLANCO)
        cr.restore(); cr.new_path()
def reloj(cr, x, y, r, m, t, cara=None):
    """Reloj de pared; m = minutos que marca la aguja, con el sector pintado."""
    with en(cr, x, y, r / 100):
        elipse(cr, 0, 0, 112, 112); vol(cr, ROJO, 10); elipse(cr, 0, 0, 90, 90); vol(cr, BLANCO, 7, som=.15); a = -TAU / 4 + TAU * m / 60
        if m > .2: cr.move_to(0, 0); cr.arc(0, 0, 80, -TAU / 4, a); cr.close_path(); plano(cr, NARANJA, 0, .75)
        [linea(cr, [(math.cos(q) * 72, math.sin(q) * 72), (math.cos(q) * 84, math.sin(q) * 84)], 7) for q in [TAU * i / 12 for i in range(12)]]; linea(cr, [(0, 0), (math.cos(a) * 66, math.sin(a) * 66)], 11, INK); elipse(cr, 0, 0, 10, 10); plano(cr, ROJO)
def bracazo(cr, x, y, e, t, estado="feliz", k=0.0, g=0.0, manguito=True, guante=None, mira=(0, 0), lacia=0.0):
    """Antebrazo y mano gigantes, de pie. k = manguito inflado 0–1. estado None → dormida con antifaz. guante = color de terciopelo. lacia = muñeca caída."""
    c = guante or PIEL
    with en(cr, x, y, e, g):
        caja(cr, -78, -40, 156, 1500, 50); vol(cr, PIEL, 12)
        if manguito:
            q = 1 + .42 * k; caja(cr, -104 * q, 220, 208 * q, 190, 54); vol(cr, (50, 90, 200), 12); [linea(cr, [(-100 * q, 282 + 62 * i), (100 * q, 282 + 62 * i)], 6, osc((50, 90, 200), .35)) for i in range(2)]; caja(cr, -34, 274, 68, 78, 10); vol(cr, BLANCO, 7); corazon(cr, 0, 314, .36, "panico" if k > .7 else "normal", t)
        with en(cr, 0, 40, 1, lacia):
            if guante: caja(cr, -112, -40, 224, 130, 40); vol(cr, cla(c, .12), 11)
            for i, (r, l) in enumerate(((-.34, 200), (-.11, 240), (.11, 232), (.34, 190))):
                with en(cr, (i - 1.5) * 68, -170, 1, r + .02 * math.sin(t * 5 + i)): caja(cr, -36, -l, 72, l + 50, 36); vol(cr, c, 11); (caja(cr, -18, -l + 12, 36, 38, 16), vol(cr, cla(c, .55), 5, som=.1)) if not guante else None
            with en(cr, 116, -60, 1, 1.0): caja(cr, -38, -170, 76, 210, 38); vol(cr, c, 11)
            elipse(cr, 0, -90, 146, 138); vol(cr, c, 12)
            if estado is None: antifaz(cr, 0, -116, 1.0, 0, 130); elipse(cr, 4, -22, 18 * (1 + .5 * abs(math.sin(t * 1.7))), 16 * (1 + .6 * abs(math.sin(t * 1.7)))); vol(cr, BOCA, 7, brillo=False)
            else: ojos(cr, 0, -118, 44, estado, mira, t, c); boca(cr, 0, -26, 40, estado, t)
def hormiga(cr, x, y, e, t, s=0, casco=True, tool=0, flip=False, expr="feliz", c=(200, 60, 60)):
    """Hormiga obrera con casco amarillo. tool: 0 llave, 1 pincel, 2 martillo, None nada."""
    with en(cr, x, y - 6 * abs(math.sin(t * 9 + s)), e, 0, -1 if flip else 1):
        for i in range(3): q = 14 * math.sin(t * 16 + i * 2 + s); linea(cr, [(-40 + 34 * i, -50), (-56 + 40 * i, -20), (-62 + 44 * i + q, 4)], 11, INK)
        elipse(cr, -84, -66, 58, 44); vol(cr, c, 9); elipse(cr, -8, -62, 36, 32); vol(cr, c, 9)
        if tool is not None:
            with en(cr, 74, -44, 1, -.7 + .45 * math.sin(t * 14 + s)):
                linea(cr, [(0, 0), (70, 0)], 24); linea(cr, [(0, 0), (70, 0)], 11, METAL if tool != 1 else MADERA)
                if tool == 0: cr.new_path(); cr.arc(88, 0, 22, .7, TAU - .7); col(cr, INK); cr.set_line_width(26); cr.stroke(); cr.arc(88, 0, 22, .7, TAU - .7); col(cr, METAL); cr.set_line_width(12); cr.stroke()
                elif tool == 1: caja(cr, 66, -18, 44, 36, 8); vol(cr, NERV, 7)
                else: caja(cr, 62, -36, 38, 72, 8); vol(cr, METAL, 8)
        linea(cr, [(10, -50), (50, -30), (76, -44)], 11, INK); [linea(cr, [(40 + 20 * i, -128), (54 + 34 * i, -172), (84 + 34 * i, -180)], 8, INK, 1, True) for i in range(2)]
        elipse(cr, 50, -96, 50, 46); vol(cr, c, 9); ojos(cr, 60, -100, 18, expr, (.4, .2), t + s, c); boca(cr, 62, -72, 15, expr, t)
        if casco: cr.move_to(2, -118); cr.curve_to(6, -184, 98, -184, 100, -118); cr.close_path(); vol(cr, AMARILLO, 8); caja(cr, -8, -126, 126, 16, 8); vol(cr, AMARILLO, 6)
def rayo(cr, x, y, a, L, c=AMARILLO, w=26):
    with en(cr, x, y, 1, a): poli(cr, [(0, -w * .5), (L * .45, -w), (L * .4, -w * .1), (L, 0), (L * .5, w), (L * .55, w * .2), (0, w * .5)]); vol(cr, c, 8, som=.15)
def medico(cr, x, y, e, expr, mira, t, **k):
    d = dict(ropa=BLANCO, pant=(90, 80, 130), gafas=True, bigote=True, pelo=(70, 50, 50), guante=PIEL); d.update(k); persona(cr, x, y, e, expr, mira, t, **d)
def alfiler(cr, x, y, e, g, c=ROJO):
    with en(cr, x, y, e, g): linea(cr, [(0, 0), (0, -170)], 18); linea(cr, [(0, -4), (0, -170)], 8, METAL); elipse(cr, 0, -186, 34, 34); vol(cr, c, 8)
def telon(cr):
    """Teatro de terciopelo morado con foco."""
    grad(cr, 0, H, (70, 10, 80), (150, 40, 140), (90, 16, 90))
    for i in range(-2, 12): cr.move_to(i * 110, -300); cr.curve_to(i * 110 + 40, 400, i * 110 - 30, 900, i * 110, 1300); cr.line_to(i * 110 + 100, 1300); cr.curve_to(i * 110 + 80, 900, i * 110 + 130, 400, i * 110 + 100, -300); cr.close_path(); vol(cr, mez((150, 40, 140), (190, 60, 170), (i % 2) * .6), 7, som=.5)
    for i in range(-1, 5): elipse(cr, 135 + i * 270, 120, 150, 110); vol(cr, (200, 60, 170), 9); linea(cr, [(20 + i * 270, 190), (135 + i * 270, 236), (250 + i * 270, 190)], 14, AMARILLO, 1, True)
    halo(cr, 540, 900, 620, (255, 230, 170), .75); cr.rectangle(-W, 1290, 3 * W, 1600); vol(cr, (120, 60, 50), 10, som=0, brillo=False); [linea(cr, [(540 + i * 120, 1290), (540 + i * 330, 2400)], 6, osc((120, 60, 50), .4), .8) for i in range(-9, 10)]
def anden(cr):
    """Estación de metro dentro de la pierna."""
    capa(cr, dentro_cuerpo, (240, 110, 110)); caja(cr, -200, 1180, 1500, 60, 10); vol(cr, AMARILLO, 10); cr.rectangle(-W, 1236, 3 * W, 1600); vol(cr, (190, 60, 90), 10, som=0, brillo=False); damas(cr, 1250, (255, 180, 170), (230, 110, 120))

# ---------- escenas ----------
@e2
def vater_(cr, t, lt, d, q):
    """Gancho: ya de pie, tira con las dos manos de una pierna enorme que ronca con antifaz."""
    with camara(cr, 1.08 + .1 * ease(lt / d), 600, 1050, .012 * math.sin(lt * 3)):
        capa(cr, bano, 1230, PARED); vater(cr, 270, 1360, 1.12, "susto", lt, (1, -.4))
        tir = math.sin(lt * 7); y0 = 1450
        rey(cr, 640, y0, 1.06, "panico" if lt > .5 else "susto", (.2, .9), lt, organo="panico", incl=.12 + .05 * tir, pi=(-110, 0), pd=(60, 0), mi=(-22, -128 + 10 * tir), md=(170, -128 + 10 * tir), gi="agarra", gd="agarra", codos=(-1, 1), delante=conpierna(lt, .6, 14 * tir, x=74, L=400))
        gotas(cr, 690, y0 - 700, lt + .3, 4, 1.1); zetas(cr, 860, 1200, lt + .5, 1.15)
@e2
def toca(cr, t, lt, d, q):
    c = d * .46
    if lt < c:                                                                 # la toca: no se entera
        with camara(cr, 1.05 + .1 * ease(lt / c), 600, 1000):
            capa(cr, bano, 1230, PARED); p = 16 * max(0, math.sin(lt * 12)); sombra(cr, 720, 1420, 220); pierna(cr, 700, 1420, 1.32, lt, g=.02 * math.sin(lt * 12)); zetas(cr, 860, 700, lt, 1.2)
            rey(cr, 270, 1440, 1.05, "duda", (.9, -.1), lt, organo="susto", mi=(-140, -230), md=(196 + p, -430), gd="señala", ad=0); tiembla(cr, 520 + p, 990, 40, -.9, .9, 2, AMARILLO)
        bocadillo(cr, "¿EH?", 260, 480, 90, (lt - .3) / .25, (10, 110))
    else:                                                                      # le pide que ande y la pierna es de goma
        u = lt - c; k = ease((u - .5) / .7); w_ = math.sin(u * 13)
        with camara(cr, 1.08 + .06 * ease(u / (d - c)), 540, 1050, .02 * k * w_):
            capa(cr, bano, 1230, PARED, dx=-60 * ease(u)); x = lerp(420, 540, ease(u))
            rey(cr, x, 1420 + 26 * k, 1.2, "chulo" if u < .5 else "panico", (.6, .5), lt, organo="feliz" if u < .5 else "panico", incl=.34 * k + .03 * w_, cad=(-14 * k, -215 + 60 * k), pi=(-120, 0), pd=(70, 0), mi=(-180, -430 - 50 * k + 16 * w_), md=(200, -400 - 60 * k - 16 * w_), delante=conpierna(lt, .56, 150 * k + 26 * w_ * k, L=420, x=56))
            zetas(cr, x + 250, 1190, lt, .9); polvo(cr, x + 60, 1430, u * 1.2 - .6, 1.3)
        bocadillo(cr, "¡ANDA!", 330, 420, 90, (u - .1) / .2, (90, 130)) if u < 1.3 else None
@e2
def sangre(cr, t, lt, d, q):
    """Dentro de la pierna: el metro rojo llega puntual y lleno de glóbulos."""
    k = ease(lt / 1.0); x = lerp(-1300, 0, k) + (0 if lt < d - .5 else 1500 * ease((lt - d + .5) / .9)); z = 4 * math.sin(lt * 30) * (k < 1)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 980):
        capa(cr, anden)
        with en(cr, 540 + x, 1180 + z):
            caja(cr, -640, -520, 1280, 500, 70); vol(cr, (226, 36, 60), 14); caja(cr, -640, -170, 1280, 44, 0); vol(cr, AMARILLO, 8, som=.1); [(elipse(cr, a, -6, 52, 52), vol(cr, (60, 50, 80), 10), elipse(cr, a, -6, 20, 20), vol(cr, METAL, 6)) for a in (-440, -300, 300, 440)]
            for i, a in enumerate((-400, 0, 400)):
                caja(cr, a - 165, -470, 330, 270, 34); vol(cr, (190, 240, 255), 11, som=.12); cr.save(); caja(cr, a - 160, -465, 320, 260, 30); cr.clip()
                for j in (-1, 1): glob(cr, a + j * 78, -300 + 12 * math.sin(lt * 8 + i + j), 74, lt + i + j, ("feliz", "chulo", "feliz")[(i + j) % 3], mira=(j * .4, .4))
                cr.restore()
        rey(cr, 270, 1450, .92, "duda" if lt < 1.1 else "susto", (.5, -.6), lt, organo="feliz", mi=(-140, -250), md=(170, -440), gd="señala", ad=-.5, delante=conpierna(lt, .44, 8 * math.sin(lt * 5)))
        zetas(cr, 440, 1290, lt, .7)
    rotulo(cr, "SANGRE: SÍ", 540, 300, 138, "cuerpo", -.03, (lt - 1.2) / .3, maxw=860)
@e2
def nervio_(cr, t, lt, d, q):
    """El culpable: un cable amarillo, gordo como un dedo, medio desinflado."""
    k = ease((lt - d * .5) / .6)
    with camara(cr, 1.05 + .09 * ease(lt / d), 540, 960):
        capa(cr, dentro_cuerpo, (70, 110, 220)); rayos(cr, 480, 860, (255, 250, 190), .13, 14, lt * .15)
        b = 10 * math.sin(lt * 2.4); nervio(cr, [(470, 330), (440 + b, 640), (500 - b, 900), (450, 1180), (480, 1420)], lt, "agotado", lerp(170, 190, .5 + .5 * math.sin(lt * 2)), (482, 850), (.3, .7), mez(NERV, (190, 190, 170), .3), 62)
        for i in range(3): f = (lt * .7 + i / 3) % 1; elipse(cr, 600 + 60 * f, 760 + 130 * f, 12, 17); plano(cr, CIELO, 5, 1 - f)
        with en(cr, lerp(1300, 815, k), 1260 + 6 * math.sin(lt * 4), 1, .03 * math.sin(lt * 3)):                # el dedo que se mide con él
            caja(cr, -92, -560, 184, 1200, 92); vol(cr, PIELR, 13); caja(cr, -54, -530, 108, 130, 46); vol(cr, cla(PIELR, .55), 7, som=.12); [linea(cr, [(-60, -260 + 26 * i), (0, -250 + 26 * i), (60, -260 + 26 * i)], 8, osc(PIELR, .3), .8, True) for i in range(2)]; ojos(cr, 0, -330, 32, "chulo", (-.9, -.2), lt, PIELR)
        rey(cr, 190, 1460, .74, "susto", (.8, -.6), lt, organo="susto", mi=(-140, -300), md=(170, -440), gd="señala", ad=-.4)
    rotulo(cr, "EL NERVIO", 540, 290, 140, "cuerpo", .03, (lt - .4) / .3, maxw=820)
@e2
def borde(cr, t, lt, d, q):
    """Corte del muslo sentado: el asiento, con cara de malo, muerde el nervio."""
    k = ease((lt - .8) / .9); ap = 6 * math.sin(lt * 22) * k
    with camara(cr, 1.05 + .1 * ease(lt / d), 560, 940):
        capa(cr, bano, 1300, PARED)
        suave(cr, [(-260, 460), (300, 440), (860, 500), (1010, 640), (1000, 860), (840, 960 - 20 * k), (560, 960 - 70 * k), (280, 990), (-260, 1010)]); vol(cr, TELA, 15)
        suave(cr, [(-260, 530), (300, 510), (820, 560), (920, 660), (910, 830), (800, 890 - 14 * k), (560, 890 - 66 * k), (280, 915), (-260, 935)]); vol(cr, (255, 160, 150), 9)
        caja(cr, -200, 575, 900, 74, 36); vol(cr, (250, 240, 220), 10); elipse(cr, 720, 612, 76, 62); vol(cr, (250, 240, 220), 10)                                   # el hueso
        nervio(cr, [(-160, 790), (220, 800), (430, 790 - 10 * k), (560, 800 - 44 * k + ap * .4), (690, 780), (860, 730), (900, 700)], lt, "duda" if k < .3 else "panico", lerp(100, 84, k), (330, 768), (.8, .3), NERV, 36)
        [linea(cr, [(560 + a, 740 + b_), (560 + a * 1.7, 730 + b_ * 1.6)], 14, ROJO) for a, b_ in ((-70, -20), (70, -24), (-30, -44), (30, -46))] if k > .6 else None
        y = 990 - 66 * k + ap                                                    # asiento
        caja(cr, 440, y - 40, 300, 104, 50); vol(cr, (80, 170, 250), 13); suave(cr, [(420, y + 60), (760, y + 60), (800, y + 300), (720, y + 620), (440, y + 620), (380, y + 300)]); vol(cr, BLANCO, 14); ojos(cr, 590, y + 180, 50, "picaro", (0, -.9), lt); boca(cr, 590, y + 290, 52, "picaro", lt)
    rotulo(cr, "APLASTADO", 540, 290, 140, "cuerpo", -.03, (lt - d * .55) / .3, maxw=820)
@e2
def llama(cr, t, lt, d, q):
    c = d * .42
    if lt < c:                                                                 # el nervio se apaga como un cable sin corriente
        k = ease(lt / (c * .7))
        with camara(cr, 1.06 + .08 * k, 540, 950):
            capa(cr, dentro_cuerpo, (90, 60, 190)); nervio(cr, [(-120, 700), (260, 860 + 40 * k), (540, 900 + 90 * k), (820, 860 + 40 * k), (1200, 700)], lt, "agotado", 190, (540, 880 + 90 * k), (0, .8), mez(NERV, (150, 150, 170), k), 66)
            for i in range(4): f = (lt * 1.3 + i / 4) % 1; x = lerp(-60, 300, f); elipse(cr, x, 760 + 90 * f, 30 * (1 - f), 30 * (1 - f)); plano(cr, BLANCO, 6)
            for sg in (-1, 1): bx = 540 + sg * 330; caja(cr, bx - 60, 1120, 120, 170, 24); vol(cr, ROJO, 10); texto(cr, "0 %", bx, 1205, 56, "cuerpo", BLANCO, fondo=.05); linea(cr, [(bx, 1120), (bx, 960 + 50 * k)], 24); linea(cr, [(bx, 1120), (bx, 960 + 50 * k)], 11, ROJO)
            zetas(cr, 700, 760, lt, 1.0)
    else:                                                                      # el cerebro llama y al otro lado roncan
        u = lt - c; r = math.sin(u * 40) * (math.sin(u * 7) > -.2)
        with camara(cr, 1.05 + .06 * ease(u / (d - c)), 540, 980):
            capa(cr, dentro_cuerpo, (250, 130, 90)); seso(cr, 400, 690, 1.42, lt, "enfado" if u > 1.2 else "duda", mira=(.5, .5)); tele(cr, 700, 700, 1.25, .25 + .03 * r, u, CIELO); tiembla(cr, 700, 690, 150, -.9, .5, 3)
            linea(cr, [(620, 860), (560, 1010), (680, 1100), (640, 1190)], 22, INK, 1, True); linea(cr, [(620, 860), (560, 1010), (680, 1100), (640, 1190)], 9, (150, 150, 170), 1, True)
            with en(cr, 760, 1330, .96, -.25 + .02 * math.sin(u * 2)): pierna(cr, 0, 130, .92, lt, 560)
            tele(cr, 420, 1300 + 6 * r, 1.0, -1.2 + .06 * r, u, VERDE); tiembla(cr, 420, 1300, 130, 2.4, 3.9, 3); zetas(cr, 900, 960, lt, 1.0)
        bocadillo(cr, "¿HOLA?", 780, 430, 96, (u - .2) / .25, (-150, 130))
@e2
def manguito(cr, t, lt, d, q):
    k = ease(lt / (d * .8)); b = abs(math.sin(lt * 6))
    with camara(cr, 1.05 + .08 * ease(lt / d), 560, 980):
        capa(cr, laboratorio, 1230, (240, 160, 80))
        bracazo(cr, 560, 950, .92, lt, "normal" if k < .45 else "susto" if k < .8 else "panico", k + .05 * b, mira=(-.7, .5), g=.015 * math.sin(lt * 5))
        linea(cr, [(470, 1250), (380, 1390), (310, 1250)], 26, INK, 1, True); linea(cr, [(470, 1250), (380, 1390), (310, 1250)], 12, (90, 90, 110), 1, True)
        medico(cr, 210, 1440, 1.0, "feliz" if b < .5 else "chulo", (.8, -.2), lt, mi=(-130, -240), md=(96, -240), gd="agarra", ad=-1.2); elipse(cr, 318, 1196, 44 - 12 * b, 56 - 8 * b); vol(cr, ROJO, 9)
        rey(cr, 910, 1450, .84, "susto", (-.8, -.4), lt, organo="susto", mi=(-150, -420), md=(140, -440), codos=(-1, 1))
    rotulo(cr, "AÑOS 40", 540, 290, 140, "cuerpo", .03, (lt - .3) / .3, maxw=780)
@e2
def quince(cr, t, lt, d, q):
    m = 15 * ease(lt / (d * .45)); f = math.sin(lt * 14)
    with camara(cr, 1.06 + .08 * ease(lt / d), 560, 960):
        capa(cr, laboratorio, 1230, (240, 160, 80)); reloj(cr, 235, 640, 150, m, lt)
        bracazo(cr, 640, 990, 1.06, lt, None if lt > .5 else "agotado", 1, g=.05 * math.sin(lt * 1.6)); zetas(cr, 850, 760, lt, 1.1)
        rey(cr, 230, 1450, .92, "picaro" if lt < d * .6 else "duda", (.8, -.4), lt, organo="feliz", mi=(-140, -240), md=(180, -470 + 8 * f), gd="agarra", ad=-.4)
        with en(cr, 425, 990 + 8 * f, 1.0, -.5 + .2 * f): suave(cr, [(0, 0), (60, -44), (170, -50), (230, 0), (170, 36), (60, 34)]); vol(cr, (255, 90, 140), 9); linea(cr, [(-50, 6), (190, -6)], 8, BLANCO)
    rotulo(cr, "15 MINUTOS", 560, 290, 130, "cuerpo", -.03, (lt - d * .3) / .3, maxw=860)
@e2
def terciopelo(cr, t, lt, d, q):
    k = ease(lt / .8)
    with camara(cr, 1.04 + .09 * ease(lt / d), 540, 960):
        capa(cr, telon); rayos(cr, 560, 880, (255, 230, 160), .12, 12, lt * .2)
        caja(cr, 280, 1180, 560, 150, 74); vol(cr, (230, 50, 110), 13); [(elipse(cr, x, 1255, 26, 40), vol(cr, AMARILLO, 8)) for x in (280, 840)]
        bracazo(cr, 560, lerp(1500, 1010, k), 1.0, lt, None, manguito=False, guante=(170, 50, 170), g=.06 * math.sin(lt * 1.8)); caja(cr, 300, 1230, 520, 110, 54); vol(cr, (230, 50, 110), 12)
        for i in range(7): f = (lt * .8 + i / 7) % 1; a = i * 2.4; x, y = 560 + 330 * math.cos(a), 800 + 260 * math.sin(a); s = 26 * math.sin(f * math.pi); poli(cr, [(x, y - s), (x + s * .3, y - s * .3), (x + s, y), (x + s * .3, y + s * .3), (x, y + s), (x - s * .3, y + s * .3), (x - s, y), (x - s * .3, y - s * .3)]); plano(cr, (255, 246, 190))
        rey(cr, 200, 1460, .86, "feliz", (.7, -.4), lt, organo="feliz", mi=(-140, -240), md=(150, -380 + 14 * math.sin(lt * 7)), ad=-.2); zetas(cr, 770, 800, lt, 1.0)
    rotulo(cr, "TERCIOPELO", 540, 300, 134, "cuerpo", .03, (lt - d * .45) / .3, maxw=860)
@e2
def soltar(cr, t, lt, d, q):
    """La válvula se abre y el manguito sale volando como un globo."""
    k = ease(lt / d); a = lt * 9
    with camara(cr, 1.1 + .08 * k, 540, 980, .02 * math.sin(lt * 30)):
        capa(cr, laboratorio, 1230, (240, 160, 80)); bracazo(cr, 640, 990, 1.06, lt, "duda", 0, manguito=False)
        x, y = lerp(620, 260, k) + 90 * math.sin(a), lerp(1350, 560, k) + 60 * math.cos(a)
        for i in range(7): f = i / 7; elipse(cr, lerp(x, 640, f * .6), lerp(y, 1360, f * .6) + 60, 44 * (1 - f), 38 * (1 - f)); plano(cr, BLANCO, 6, .9)
        with en(cr, x, y, 1.1 - .2 * k, a * .5): caja(cr, -120, -86, 240, 172, 50); vol(cr, (50, 90, 200), 12); ojos(cr, 0, -14, 34, "panico", (0, 0), lt, (50, 90, 200)); boca(cr, 0, 48, 28, "panico", lt)
        rey(cr, 230, 1460, .9, "susto", (.4, -.9), lt, organo="susto", mi=(-150, -450), md=(150, -450), codos=(-1, 1))
    bocadillo(cr, "¡PFFF!", 800, 520, 100, (lt - .1) / .2, (-130, 90))
@e2
def alfileres(cr, t, lt, d, q):
    k = clamp(lt / .5); z = 8 * math.sin(lt * 44) * k
    with camara(cr, 1.07 + .1 * ease(lt / d), 560, 960, .01 * math.sin(lt * 37)):
        capa(cr, laboratorio, 1230, (230, 70, 110)); rayos(cr, 620, 860, AMARILLO, .3, 14, lt * .4)
        bracazo(cr, 620 + z, 990, 1.1, lt, "panico" if k > .5 else "susto", 0, manguito=False, mira=(0, -.4))
        CC = (ROJO, AMARILLO, VERDE, CIELO, ROSA)
        for i, (px, py, g) in enumerate(((500, 740, -.7), (560, 690, -.3), (650, 690, .25), (730, 750, .75), (470, 860, -1.3), (775, 880, 1.4), (500, 960, -1.9), (740, 990, 1.9))):
            f = clamp((lt - .1 * i) / .22); s = 1 - f; alfiler(cr, px + z - 700 * s * math.sin(-g), py - 700 * s * math.cos(g), .92, g, CC[i % 5]) if f > 0 else None
        for i in range(6): f = (lt * 1.7 + i / 6) % 1; alfiler(cr, 90 + i * 180, 200 + 1100 * f, .55, TAU / 2 * 0 + .1 * math.sin(i), CC[(i + 2) % 5]) if i not in (2, 3) else None
        rey(cr, 200, 1460, .84, "panico", (.7, -.5), lt, organo="panico", mi=(-70, -590), md=(80, -590), codos=(-1, 1), incl=-.06)
    rotulo(cr, "1 MINUTO", 560, 290, 134, "cuerpo", -.03, (lt - .2) / .3, maxw=780)
@e2
def despierta(cr, t, lt, d, q):
    """El nervio se levanta despeinado y dispara rayos hacia todas partes."""
    n = int(lt * 9); g = np.random.default_rng(n)
    with camara(cr, 1.06 + .08 * ease(lt / d), 540, 920, .016 * math.sin(lt * 31)):
        capa(cr, dentro_cuerpo, (80, 60, 200)); halo(cr, 540, 840, 560, (255, 240, 120), .55 + .25 * math.sin(lt * 30))
        for i in range(9): a = TAU * i / 9 + .5 * g.random(); rayo(cr, 540 + 170 * math.cos(a), 840 + 170 * math.sin(a), a, 230 + 260 * g.random(), (AMARILLO, BLANCO, CIELO)[i % 3], 34)
        b = 26 * math.sin(lt * 24); nervio(cr, [(-140, 1060), (180, 960 + b), (420, 860 - b), (540, 850), (680, 860 + b), (900, 960 - b), (1220, 1060)], lt, "panico" if lt > .7 else "agotado", 176, (540, 830), (.6 * math.sin(lt * 13), 0), NERV, 70, pelos=True)
        x = 540 + 300 * math.sin(lt * 3.2 + .9); rey(cr, x, 1490, .62, "panico", (0, -.9), lt, organo="panico", **{**paso(lt * 17, 90, 60, False), "mi": (-90, -600), "md": (90, -600), "codos": (-1, 1)})
    rotulo(cr, "¡BUENOS DÍAS!", 540, 290, 124, "cuerpo", .03, (lt - .5) / .25, maxw=880)
@e2
def giro(cr, t, lt, d, q):
    """Hormigas con casco: el hormigueo es una cuadrilla arreglando el cable."""
    c = d * .52; ok = lt > c
    with camara(cr, 1.05 + .1 * ease(lt / d), 540, 980):
        capa(cr, dentro_cuerpo, (250, 140, 80)); k = ease((lt - c) / .7)
        nervio(cr, [(-140, 860), (200, 900), (540, 930), (880, 900), (1220, 860)], lt, "duda" if not ok else "feliz", 200, (540, 900), (0, .4), mez((215, 205, 120), NERV, k), 66)
        for i, x in enumerate((210, 860)):                                       # vendas y parches
            with en(cr, x, 900, 1, (.2, -.2)[i]): caja(cr, -52, -112, 104, 224, 18); vol(cr, BLANCO, 9); [linea(cr, [(-46, -60 + 50 * j), (46, -74 + 50 * j)], 6, (190, 190, 210)) for j in range(4)]
        for x, h in ((60, 360), (1000, 360)): [(caja(cr, x - 12 + a, 1010, 24, h, 6), vol(cr, MADERA, 7)) for a in (-60, 60)]; [(caja(cr, x - 80, 1060 + 90 * j, 160, 22, 6), vol(cr, MADERA, 7)) for j in range(4)]
        for i, (x, y, e, tl, fl) in enumerate(((180, 800, 1.0, 2, False), (870, 800, 1.0, 1, True), (350, 1190, 1.1, 0, False), (720, 1200, 1.1, 2, True), (500, 1340, 1.25, 1, False))): hormiga(cr, x, y, e, lt, i * 1.7, True, tl, fl, "feliz" if ok or i % 2 else "chulo")
        if ok: [rayo(cr, 540 + 230 * math.cos(a), 900 + 190 * math.sin(a), a, 90, AMARILLO, 20) for a in [TAU * i / 8 + .2 * math.sin(lt * 6) for i in range(8) if i not in (0, 4, 2)]]
        rey(cr, 950, 1490, .64, "duda" if not ok else "feliz", (-.7, -.5), lt, organo="feliz", mi=(-150, -440 if ok else -260), md=(130, -250), gi="puño" if ok else "abierta")
    rotulo(cr, "¿AVERÍA?" if not ok else "REPARACIÓN", 540, 290, 134, "cuerpo", -.03 if not ok else .03, ((lt if not ok else lt - c) - .15) / .3, maxw=860)
@e2
def minutos(cr, t, lt, d, q):
    k = ease((lt - .5) / .8); f = lt * 8
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1000):
        capa(cr, bano, 1230, PARED); reloj(cr, 890, 420, 118, 4 * lt / d, lt)
        h = 40 * abs(math.sin(f)); rey(cr, 330, 1430 - h, 1.0, "duda" if k < .5 else "feliz", (.5, .2), lt, organo="feliz", pi=(-60, -40 * max(0, math.sin(f))), pd=(66, 0), mi=(-170, -330), md=(170, -330), sombra_=False); sombra(cr, 330, 1440, 170)
        sombra(cr, 800, 1440, 200); pierna(cr, 790, 1440 - 30 * abs(math.sin(f + 1)) * k, 1.02, lt, 620, g=.07 * math.sin(f * .5) * k, expr="agotado" if k < .6 else "feliz", quit=k)
        for i in range(3): e_ = 1 - .35 * i; hormiga(cr, lerp(620, -200 - 160 * i, ease((lt - .2 * i) / d)), 1490, .62, lt, i, True, None, True)
    rotulo(cr, "MINUTOS", 410, 290, 130, "cuerpo", -.03, (lt - .4) / .3, maxw=640)
@e2
def silla(cr, t, lt, d, q):
    """Noche del sábado: uno se ha dormido en el sillón con el brazo colgando; el rey llega con una manta."""
    r = math.sin(lt * 2)
    with camara(cr, 1.04 + .09 * ease(lt / d), 600, 1040):
        capa(cr, dormitorio, 1230); sombra(cr, 640, 1420, 330)
        caja(cr, 440, 780, 400, 560, 90); vol(cr, (230, 70, 90), 13)
        persona(cr, 620, 1420, 1.06, "feliz", (0, .9), lt, ropa=(250, 180, 40), pelo=(50, 36, 60), cad=(-6, -260), pi=(-70, 0), pd=(70, 0), incl=.16, gc=.3 + .03 * r, cc=(0, 6 * r), mi=(-120, -230), md=(236, -120 + 8 * r), codos=(1, -1), gd="abierta", ad=1.5, sombra_=False)
        caja(cr, 420, 1080, 100, 300, 46); vol(cr, (240, 90, 104), 12); caja(cr, 760, 1130, 100, 250, 46); vol(cr, (240, 90, 104), 12)
        tubo(cr, [(760, 1040), (850, 1120), (900, 1330 + 6 * r)], 54, (250, 180, 40)); mano(cr, 902, 1350 + 6 * r, 1.57 + .1 * r, "abierta", PIEL, 1.1)
        with en(cr, 690, 742 + 6 * r, 1, .34): poli(cr, [(-54, 0), (54, 0), (0, -150)]); vol(cr, CIELO, 9); elipse(cr, 0, -156, 22, 22); vol(cr, AMARILLO, 7)                  # gorrito de fiesta
        zetas(cr, 760, 700, lt, 1.2); x = lerp(-60, 210, ease(lt / 1.6)); p = paso(lt * 8, 50, 40); p.update(mi=(90, -360), md=(150, -350)); rey(cr, x, 1460, .92, "susto" if lt > d * .6 else "normal", (.8, .1), lt, organo="susto" if lt > d * .6 else "normal", **p)
        with en(cr, x + 130, 1140, 1, .05 * r): suave(cr, [(-70, -40), (70, -40), (84, 100), (40, 190), (-30, 170), (-80, 110)]); vol(cr, (90, 200, 200), 10); [linea(cr, [(-66, 10 + 50 * i), (72, 10 + 50 * i)], 10, BLANCO) for i in range(3)]
    rotulo(cr, "HORAS", 540, 290, 140, "cuerpo", -.03, (lt - .5) / .3, maxw=700)
@e2
def sabado(cr, t, lt, d, q):
    c = d * .5; u = lt - c
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 980):
        capa(cr, hospital, 1230)
        if lt < c:                                                             # la mano no se levanta
            bracazo(cr, 640, 900, 1.0, lt, None, manguito=False, lacia=1.75 + .08 * math.sin(lt * 4)); caja(cr, 500, 1190, 290, 230, 24); vol(cr, (90, 80, 160), 12); texto(cr, "SÁB", 645, 1305, 96, "cuerpo", BLANCO, fondo=.05)
            rey(cr, 230, 1450, .92, "panico", (.8, -.1), lt, organo="panico", mi=(-150, -420), md=(170, -420 + 20 * math.sin(lt * 9)), codos=(-1, 1))
        else:                                                                  # las semanas caen del calendario
            for i in range(6):
                f = (u * .9 + i / 6) % 1; a = i * 1.9
                with en(cr, 620 + 430 * f * math.cos(a), 800 + 500 * f * f + 160 * f * math.sin(a), .5 + .3 * f, a + 3 * f): caja(cr, -90, -100, 180, 200, 14); vol(cr, BLANCO, 8, som=.2); caja(cr, -90, -100, 180, 50, 12); vol(cr, ROJO, 7)
            with en(cr, 640, 860, 1.25, .03 * math.sin(u * 9)): caja(cr, -190, -210, 380, 420, 26); vol(cr, BLANCO, 13, som=.2); caja(cr, -190, -210, 380, 110, 26); vol(cr, ROJO, 11); texto(cr, "SEMANA", 0, -152, 76, "cuerpo", BLANCO, fondo=.05); texto(cr, str(2 + int(clamp(u / (d - c) * 1.15) * 10)), 0, 50, 230, "cuerpo", INK, borde=0, fondo=0)
            rey(cr, 250, 1450, .95, "agotado", (.6, -.5), lt, organo="susto", mi=(-140, -240), md=(150, -190 + 6 * math.sin(u * 5)), ad=1.7)
    rotulo(cr, "SÁBADO NOCHE" if lt < c else "2 A 12 SEMANAS", 540, 290, 116, "cuerpo", -.03, ((lt if lt < c else u) - .2) / .3, maxw=880)
@e2
def molesta(cr, t, lt, d, q):
    """La pierna, harta, le grita con un megáfono mientras él mira el móvil."""
    c = d * .5; z = math.sin(lt * 30); s = lt > c
    with camara(cr, 1.06 + .07 * ease(lt / d), 540, 1000, .012 * z * (not s)):
        capa(cr, bano, 1230, PARED); sombra(cr, 780, 1430, 230); pierna(cr, 790 + 4 * z, 1430, 1.22, lt, 640, expr="enfado", mira=(-.9, .1), g=-.05)
        for q_ in range(3): hormiga(cr, 640 + 140 * q_, 1500, .62, lt, q_, True, None, True, "enfado")
        with en(cr, 560 + 4 * z, 1040, 1.15, .08 + .03 * z): poli(cr, [(60, -34), (60, 34), (-110, 96), (-110, -96)]); vol(cr, ROJO, 11); elipse(cr, -110, 0, 30, 98); vol(cr, BLANCO, 9); caja(cr, 50, -30, 60, 60, 14); vol(cr, BLANCO, 9)
        for i in range(3): r = 90 + 60 * ((lt * 3 + i / 3) % 1) * 3; cr.new_path(); cr.arc(440, 1030, r, TAU / 2 - .5, TAU / 2 + .5); col(cr, AMARILLO, .9); cr.set_line_width(16); cr.stroke()
        if not s: rey(cr, 230, 1440, .98, "normal", (-.2, .5), lt, organo="feliz", mi=(-20, -330), md=(90, -330), gi="agarra", gd="agarra"); tele(cr, 268, 1440 - 360 * .98, .8, 0, lt)
        else: u = lt - c; rey(cr, 230, 1440 - 160 * math.sin(clamp(u / .5) * math.pi), .98, "panico", (.7, -.3), lt, organo="panico", mi=(-170, -470), md=(170, -470), codos=(-1, 1), pi=(-110, -20), pd=(110, -20)); tele(cr, 110 - 160 * u, 700 - 300 * u + 700 * u * u, .8, 6 * u, lt)
    rotulo(cr, "¡MUÉVETE!", 540, 290, 140, "cuerpo", .03, (lt - .3) / .25, maxw=820)
@e2
def final(cr, t, lt, d, q):
    """Vuelta al váter: suelta el móvil, se apoya para levantarse… y la pierna se pone el antifaz."""
    k = ease((lt - d * .48) / (d * .28)); s = lt > d * .3
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1040):
        capa(cr, bano, 1230, PARED); reloj(cr, 850, 660, 130, 15, lt); vater(cr, 420, 1420, 1.22, "picaro", lt, (.6, -.6))
        a = 6 * math.sin(lt * 6); m = dict(mi=(40, -400), md=(150, -400), gi="agarra", gd="agarra") if not s else dict(mi=(-150, -210), md=(170, -260 - 60 * k), codos=(1, -1))
        rey(cr, lerp(420, 470, k), 1420, 1.22, "normal" if not s else "duda" if k < .4 else "susto", (.3, .6), lt, organo="feliz" if k < .4 else "susto", cad=(lerp(-30, 20, k), lerp(-232, -224, k)), pi=(110, 0), pd=(190, 0), incl=.05 + .28 * math.sin(k * math.pi), **m)
        if s: u = lt - d * .3; tele(cr, 600 + 250 * u, 960 + min(480, 900 * u * u), .95, 5 * min(u, .75), lt)
        else: tele(cr, 545, 920, .95, 0, lt)
        if k > .1: pierna(cr, lerp(420, 470, k) + 235, 1424, .58 * rebote(clamp(k * 1.6)), lt, 590, 236, a, -.56); zetas(cr, 800, 1130, lt, 1.0)
