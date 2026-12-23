"""Short C6 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si aguantas un estornudo? Estilo VIVO (ESTILO.md) con el rey.
Reunión → picor → tapón → mito de la velocidad (360 vs 16 km/h) → giro: la presión → ×20 → el conductor de Escocia (2023) → agujero de 2 mm en la tráquea → se cierra solo → el caso de 2018 → rarísimo → el tapón → bucle."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C6_estornudo"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C6_estornudo_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI AGUANTAS UN ESTORNUDO?"
ACCENT = ("AGUANTAS", "ESTORNUDO?")
ROOT = 48.0
SFX = {"pica": "whoosh", "tapon": "hit", "mito": "whoosh", "giro": "hit", "veinte": "boom", "coche": "whoosh", "cuello": "hit", "agujero": "whoosh", "cura": "whoosh", "otro": "whoosh", "raro": "whoosh", "tapon2": "hit", "final": "whoosh"}
VIVO = True
AIRE = (200, 236, 255); POLEN = (255, 214, 40); TRAQ = (255, 150, 160)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def q_(q, i): return q[i] if len(q) > i else 99
TAPA = dict(mi=(-46, -446), md=(46, -486), gi="abierta", gd="abierta", ai=.15, ad=math.pi - .15)   # manos tapando nariz y boca

# ---------- piezas ----------
def pluma(cr, x, y, e=1.0, g=0.0, c=(120, 220, 255)):
    with en(cr, x, y, e, g):
        suave(cr, [(0, 0), (60, -40), (190, -50), (300, -10), (190, 30), (60, 34)]); vol(cr, c, 8)
        linea(cr, [(-40, 4), (280, -8)], 8)
        for i in range(6): q = 50 + i * 40; linea(cr, [(q, -2), (q + 30, -34 + i * 2)], 4, osc(c, .3)); linea(cr, [(q, 0), (q + 30, 26 - i * 2)], 4, osc(c, .3))
def polen(cr, t, x0=0, y0=300, w=1080, h=900, n=16, semilla=3):
    g = np.random.default_rng(semilla)
    for i in range(n):
        a, b, v = g.random(), g.random(), g.uniform(.03, .08)
        x = x0 + ((a + t * v) % 1) * w; y = y0 + b * h + 30 * math.sin(t * 2 + i)
        with en(cr, x, y, .6 + .5 * g.random(), t + i): poli(cr, [(math.cos(TAU * j / 12) * (22 if j % 2 else 14), math.sin(TAU * j / 12) * (22 if j % 2 else 14)) for j in range(12)]); vol(cr, POLEN, 4)
def nubecilla(cr, x, y, r, expr="feliz", t=0.0, mira=(0, 0), c=AIRE):
    """Una bocanada de aire con cara (el estornudo)."""
    with en(cr, x, y):
        for a, b, s in ((-.6, .15, .62), (.6, .15, .62), (0, -.25, .75), (-.3, .3, .6), (.3, .3, .6)): elipse(cr, a * r, b * r, s * r, s * r * .9)
        vol(cr, c, max(5, r * .07), som=.25)
        ojos(cr, 0, -r * .1, r * .2, expr, mira, t, c); boca(cr, 0, r * .25, r * .17, expr, t)
def bici(cr, x, y, e, t, c=(60, 200, 120)):
    with en(cr, x, y, e):
        for q in (-120, 120):
            elipse(cr, q, 0, 78, 78); col(cr, INK); cr.set_line_width(22); cr.stroke(); elipse(cr, q, 0, 78, 78); col(cr, (90, 90, 120)); cr.set_line_width(10); cr.stroke()
            with en(cr, q, 0, 1, t * 8): [linea(cr, [(0, 0), (math.cos(a) * 70, math.sin(a) * 70)], 4, METAL) for a in (0, TAU / 3, 2 * TAU / 3)]
        for p in ([(-120, 0), (-20, -110), (90, -110), (120, 0)], [(-20, -110), (10, 0), (90, -110)], [(-20, -110), (-30, -150)], [(90, -110), (80, -170), (120, -180)]): linea(cr, p, 22); linea(cr, p, 12, c)
        caja(cr, -70, -166, 80, 24, 10); vol(cr, INK, 4)
def velocimetro(cr, x, y, e, v, t, txt):
    """Cuentakilómetros: v de 0 a 1."""
    with en(cr, x, y, e):
        elipse(cr, 0, 0, 170, 170, math.pi, TAU); cr.close_path(); vol(cr, BLANCO, 11)
        for i, c in enumerate(((120, 210, 90), AMARILLO, NARANJA, ROJO)):
            cr.new_path(); cr.arc(0, 0, 130, math.pi + i * math.pi / 4, math.pi + (i + 1) * math.pi / 4); col(cr, c); cr.set_line_width(30); cr.stroke()
        a = math.pi + v * math.pi + .03 * math.sin(t * 30) * v; linea(cr, [(0, 0), (math.cos(a) * 120, math.sin(a) * 120)], 16, INK); elipse(cr, 0, 0, 18, 18); vol(cr, ROJO, 5)
        texto(cr, txt, 0, 70, 74, "cuerpo", INK, fondo=0, maxw=300)
def manometro(cr, x, y, e, k, t):
    with en(cr, x, y, e, .03 * math.sin(t * 40) * k):
        caja(cr, -30, 150, 60, 120, 10); vol(cr, METAL, 8)
        elipse(cr, 0, 0, 200, 200); vol(cr, METAL, 12); elipse(cr, 0, 0, 165, 165); vol(cr, BLANCO, 8, som=.15)
        cr.new_path(); cr.arc(0, 0, 130, math.pi * .75, math.pi * 1.6); col(cr, (120, 210, 90)); cr.set_line_width(26); cr.stroke()
        cr.new_path(); cr.arc(0, 0, 130, math.pi * 1.6, math.pi * 2.25); col(cr, ROJO); cr.set_line_width(26); cr.stroke()
        for i in range(11): a = math.pi * .75 + i * math.pi * 1.5 / 10; linea(cr, [(math.cos(a) * 100, math.sin(a) * 100), (math.cos(a) * 116, math.sin(a) * 116)], 7)
        a = math.pi * .75 + clamp(k) * math.pi * 1.5 + .05 * math.sin(t * 35) * k; linea(cr, [(0, 0), (math.cos(a) * 128, math.sin(a) * 128)], 18, INK); linea(cr, [(0, 0), (math.cos(a) * 124, math.sin(a) * 124)], 8, ROJO); elipse(cr, 0, 0, 22, 22); vol(cr, INK, 0)
def olla(cr, x, y, e, t, k=0.0):
    """Olla a presión que tiembla; k = cuánta presión."""
    with en(cr, x, y, e, .04 * k * math.sin(t * 38)):
        caja(cr, -190, -230, 380, 240, 40); vol(cr, METAL, 11)
        caja(cr, -210, -270, 420, 60, 26); vol(cr, cla(METAL, .2), 10)
        caja(cr, 190, -260, 140, 36, 14); vol(cr, INK, 6)
        caja(cr, -24, -330 - 20 * k * abs(math.sin(t * 20)), 48, 70, 10); vol(cr, ROJO, 7)
        ojos(cr, 0, -130, 36, "panico" if k > .5 else "susto", (0, 0), t, METAL); boca(cr, 0, -60, 30, "panico" if k > .5 else "susto", t)
    if k > .3: tiembla(cr, x, y - 200 * e, 300 * e, -1.2, 1.2, 4)
def traquea(cr, x, y, e, t, hueco=1.0, tirita=0.0):
    """La tráquea: tubo con anillos. hueco 0–1 = tamaño del agujerito (con burbujas de aire saliendo)."""
    with en(cr, x, y, e):
        caja(cr, -110, -480, 220, 960, 90); vol(cr, TRAQ, 11)
        for i in range(12): yy = -430 + i * 80; caja(cr, -116, yy, 232, 34, 16); vol(cr, cla(TRAQ, .45), 6, som=.2)
        for i in range(5): f = (t * .9 + i / 5) % 1; elipse(cr, -40 + 20 * math.sin(i * 3 + t * 2), 420 - f * 880, 12, 16); col(cr, BLANCO, .5 * (1 - f)); cr.fill()
        if hueco > 0:
            elipse(cr, 60, 10, 26 * hueco, 18 * hueco); vol(cr, (120, 16, 48), 5, brillo=False)
            for i in range(4): f = (t * 1.4 + i / 4) % 1; nubecilla(cr, 90 + f * 190, 10 - 60 * math.sin(i * 2) * f, 16 + 22 * f * hueco, "susto", t + i)
        if tirita > 0:
            with en(cr, 60, 10, rebote(tirita), -.3): caja(cr, -90, -34, 180, 68, 30); vol(cr, (255, 210, 160), 6); caja(cr, -30, -26, 60, 52, 10); plano(cr, (255, 236, 210)); [(elipse(cr, q, r, 4, 4), plano(cr, (220, 170, 120))) for q in (-60, -50, 50, 60) for r in (-10, 10)]
def revista(cr, x, y, e, t, foto=None):
    with en(cr, x, y, e, -.05 + .02 * math.sin(t * 2)):
        caja(cr, -200, -270, 400, 540, 16); vol(cr, BLANCO, 10); caja(cr, -200, -270, 400, 110, 16); vol(cr, (40, 140, 240), 9)
        caja(cr, -150, -240, 300, 50, 10); plano(cr, BLANCO)
        caja(cr, -160, -130, 320, 220, 10); vol(cr, (255, 200, 210), 7)
        if foto: foto(cr)
        for i in range(4): linea(cr, [(-160, 130 + i * 34), (160 - 50 * (i % 2), 130 + i * 34)], 10, (180, 180, 200))
def botella(cr, x, y, e, t, k=0.0):
    """Botella de cava con el corcho; k = 0 dentro, 1 ya ha salido volando."""
    with en(cr, x, y, e, -.12):
        cr.move_to(-90, 0); cr.line_to(-90, -260); cr.curve_to(-90, -340, -36, -360, -36, -440); cr.line_to(36, -440); cr.curve_to(36, -360, 90, -340, 90, -260); cr.line_to(90, 0); cr.close_path(); vol(cr, (40, 170, 110), 10)
        caja(cr, -80, -230, 160, 110, 10); vol(cr, (255, 230, 160), 7); corazon(cr, 0, -176, .45, "feliz", t)
        if k <= 0:
            caja(cr, -44, -500 + 10 * math.sin(t * 30), 88, 80, 20); vol(cr, (220, 160, 90), 8)
            ojos(cr, 0, -470 + 10 * math.sin(t * 30), 14, "chulo", (0, 0), t, (220, 160, 90))
        else:
            for i in range(9): a = -math.pi / 2 + (i - 4) * .22; f = clamp(k * 1.5); nubecilla(cr, math.cos(a) * 260 * f, -460 + math.sin(a) * 280 * f, 26 + 10 * (i % 3), "feliz", t + i, c=(250, 250, 255))
def mesa(cr, y, t):
    """Mesa de reunión con portátiles y tazas (primer término)."""
    caja(cr, -80, y, 1240, 70, 20); vol(cr, (180, 100, 60), 10); caja(cr, 60, y + 60, 50, 320, 10); vol(cr, osc((180, 100, 60), .3), 8); caja(cr, 970, y + 60, 50, 320, 10); vol(cr, osc((180, 100, 60), .3), 8)
    for x, c in ((180, (255, 90, 120)), (880, (40, 200, 200))):
        caja(cr, x - 30, y - 70, 60, 70, 14); vol(cr, c, 6)
        for i in range(2): f = (t * .6 + i / 2) % 1; linea(cr, [(x - 8 + 10 * math.sin(f * 9), y - 90 - f * 80), (x + 8 * math.sin(f * 9 + 1), y - 120 - f * 80)], 8, BLANCO, .6 * (1 - f))
    with en(cr, 540, y, 1): poli(cr, [(-120, -10), (120, -10), (100, 0), (-100, 0)]); vol(cr, METAL, 6); poli(cr, [(-110, -10), (-90, -150), (90, -150), (110, -10)]); vol(cr, (60, 70, 110), 8); texto(cr, "Q4", 0, -80, 60, "cuerpo", AMARILLO, fondo=0)
def companero(cr, x, y, e, t, expr, ropa, pelo, peinado="corto", mira=(0, 0), **k):
    persona(cr, x, y, e, expr, mira, t, ropa=ropa, pelo=pelo, peinado=peinado, **k)

# ---------- escenas ----------
@e2
def pregunta(cr, t, lt, d, q):
    """Gancho: en plena reunión el rey ya está aguantando el estornudo, la cabeza le vibra."""
    with camara(cr, 1.06 + .08 * ease(lt / d), 540, 1000, .01 * math.sin(lt * 30)):
        capa(cr, oficina, 1230, (60, 150, 240))
        companero(cr, 860, 1330, .9, lt, "duda", (255, 150, 40), (40, 30, 30), mi=(-140, -240), md=(140, -260), mira=(-.8, 0))
        dx = 6 * math.sin(lt * 50)
        rey(cr, 390 + dx, 1400, 1.12, "panico", (.3, -.2), lt, organo="panico", incl=-.04, **TAPA)
        tiembla(cr, 390, 1400 - 520 * 1.12, 230, -1.4, 1.4, 4)
        mesa(cr, 1390, lt)
        for i in range(3): f = (lt * 2 + i / 3) % 1; nubecilla(cr, 390 + 150 * math.cos(i * 2.1 + lt * 3), 1400 - 560 * 1.12 + 120 * math.sin(i * 2.1 + lt * 3), 30, "panico", lt + i)

@e2
def pica(cr, t, lt, d, q):
    k = ease(lt / 1.6)
    with camara(cr, 1.04 + .07 * ease(lt / d), 520, 900):
        capa(cr, oficina, 1230, (60, 150, 240))
        polen(cr, lt, 0, 380, 1080, 700, 20)
        mesa(cr, 1390, lt)
        inspira = clamp((lt - 2.0) / 1.2)
        rey(cr, 470, 1400, 1.12, "duda" if inspira < .3 else "susto", (.6, -.5), lt, incl=-.12 * inspira, mi=(-150, -260), md=(150, -300), cc=(0, -10 * inspira))
        pluma(cr, lerp(1000, 640, k) + 10 * math.sin(lt * 9), 1400 - 488 * 1.12 + 20 * math.sin(lt * 14), .8, math.pi + .3 * math.sin(lt * 10))
        if inspira > 0:
            for i in range(4): f = (lt * 2 + i / 4) % 1; linea(cr, [(900 - f * 330, 800 + i * 40), (840 - f * 330, 800 + i * 40)], 10, BLANCO, 1 - f)
    rotulo(cr, "PICOR", 540, 300, 140, "cuerpo", .03, (lt - 2.6) / .3)

@e2
def tapon(cr, t, lt, d, q):
    with camara(cr, 1.08 + .08 * ease(lt / d), 470, 860):
        capa(cr, oficina, 1230, (60, 150, 240))
        mesa(cr, 1390, lt)
        rey(cr, 470, 1400, 1.12, "susto", (0, 0), lt, organo="panico", **TAPA)
        cx, cy = 470, 1400 - 520 * 1.12
        for i in range(3):                                                   # la bocanada rebota dentro: no tiene por dónde salir
            a = lt * 2.4 + i * TAU / 3; nubecilla(cr, cx + 250 * math.cos(a), cy + 200 * math.sin(a), 46, "panico", lt + i)
        for sg in (-1, 1):
            k = clamp((lt - .8 - (sg > 0) * .4) / .3)
            if k > 0:
                with en(cr, cx + sg * 300, cy - 260, rebote(k)): elipse(cr, 0, 0, 60, 60); vol(cr, ROJO, 8); linea(cr, [(-28, -28), (28, 28)], 14, BLANCO); linea(cr, [(28, -28), (-28, 28)], 14, BLANCO)
    rotulo(cr, "SIN SALIDA", 540, 300, 130, "cuerpo", -.03, (lt - 1.2) / .3, maxw=800)

@e2
def mito(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, carretera, 1180)
        cr.rectangle(-200, 1180, 1500, 160); vol(cr, (80, 80, 100), 8, som=0, brillo=False)
        for i in range(8): x = ((i * 220 - lt * (1400 if lt < c1 else 200)) % 1760) - 340; caja(cr, x, 1250, 120, 18, 8); plano(cr, BLANCO)
        if lt < c1:
            for i in range(5): f = (lt * 4 + i / 5) % 1; linea(cr, [(500 - f * 600, 1000 + i * 40), (380 - f * 600, 1000 + i * 40)], 12, BLANCO, 1 - f)
            nubecilla(cr, 620 + 20 * math.sin(lt * 20), 1060, 110, "chulo", lt, (1, 0))
            velocimetro(cr, 700, 640, 1.1, .98, lt, "360")
            rey(cr, 200, 1420, .86, "susto", (.8, -.3), lt, mi=(-140, -420), md=(150, -420))
        else:
            u = lt - c1
            with en(cr, lerp(360, 560, ease(u / d)), 1220, 1): bici(cr, 0, 0, 1, u); nubecilla(cr, -30, -250 + 6 * math.sin(u * 8), 90, "agotado", lt, (1, .2))
            velocimetro(cr, 760, 640, 1.0, .1, lt, "16")
            rey(cr, 900, 1430, .8, "picaro", (-.8, 0), lt, mi=(-150, -260), md=(160, -470 + 30 * math.sin(u * 10)), gd="señala", ad=-1.4)
    rotulo(cr, "¿360 KM/H?" if lt < c1 else "COMO UNA BICI", 540, 300, 120, "cuerpo", .03, ((lt if lt < c1 else lt - c1) - .3) / .3, maxw=860)

@e2
def giro(cr, t, lt, d, q):
    k = ease(lt / d)
    with camara(cr, 1.05 + .06 * k, 540, 1000):
        capa(cr, cocina, 1230, (240, 110, 90))
        olla(cr, 650, 1150, 1.05, lt, .3 + .7 * k)
        rey(cr, 250, 1400, 1.0, "duda" if lt < 1.4 else "susto", (.8, -.2), lt, mi=(-140, -230), md=(170, -440), gd="señala", ad=-.2)
    rotulo(cr, "PRESIÓN", 540, 300, 140, "cuerpo", -.03, (lt - 1.4) / .3)

@e2
def veinte(cr, t, lt, d, q):
    k = ease((lt - .4) / 2.6)
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 980, .015 * math.sin(lt * 25) * k):
        capa(cr, dentro_cuerpo, (60, 120, 220))
        manometro(cr, 680, 760, 1.15, .1 + .88 * k, lt)
        for i in range(int(1 + 19 * k)): a = i * 2.39; r = 60 + 14 * i; nubecilla(cr, 680 + math.cos(a) * min(r, 330), 760 + math.sin(a) * min(r, 330) * .8, 22, "panico", lt + i)
        rey(cr, 230, 1430, .86, "panico" if k > .6 else "susto", (.8, -.3), lt, organo="panico", **TAPA)
    rotulo(cr, "×20", 540, 300, 160, "cuerpo", .03, (lt - 2.4) / .3)

@e2
def coche(cr, t, lt, d, q):
    with camara(cr, 1.15 + .2 * ease(lt / d), 620, 1080):
        capa(cr, carretera, 1180, dx=-lt * 20)
        cr.rectangle(-200, 1180, 1500, 200); vol(cr, (80, 80, 100), 8, som=0, brillo=False)
        for i in range(8): x = ((i * 220 - lt * 700) % 1760) - 340; caja(cr, x, 1280, 120, 18, 8); plano(cr, BLANCO)
        polen(cr, lt * 2, 0, 500, 1080, 500, 14, 5)
        def conductor(cr):
            with en(cr, 58, -52, .2): rey(cr, 0, 0, 1, "susto" if lt > 1.6 else "duda", (.8, 0), lt, sombra_=False, **(TAPA if lt > 1.6 else dict(mi=(-100, -300), md=(240, -320), gd="agarra")))
        auto(cr, 520 + 8 * math.sin(lt * 7), 1330, 2.0, (255, 90, 60), lt, dentro=conductor)
        with en(cr, 700, 640, .8): caja(cr, -150, -80, 300, 160, 16); vol(cr, (40, 130, 70), 9); texto(cr, "DUNDEE", 0, 0, 70, "cuerpo", BLANCO, fondo=0, maxw=260); linea(cr, [(0, 80), (0, 500)], 22); linea(cr, [(0, 80), (0, 500)], 12, METAL)
    rotulo(cr, "ESCOCIA", 540, 300, 140, "cuerpo", -.03, (lt - .3) / .3)

@e2
def cuello(cr, t, lt, d, q):
    crac = clamp((lt - .4) / .25)
    with camara(cr, 1.08 + .08 * ease(lt / d), 520, 840, .02 * math.sin(lt * 30) * (1 - clamp(lt - 1))):
        capa(cr, hospital, 1260)
        hin = .1 * ease((lt - 1.2) / 1.2)
        rey(cr, 480, 1420, 1.15, "panico" if crac > 0 else "susto", (.5, -.3), lt, organo="panico", mi=(-60, -400), md=(150, -300), gi="abierta", ai=0)
        nx, ny = 480, 1420 - 430 * 1.15
        if crac > 0:
            rayos(cr, nx, ny, AMARILLO, .35, 12, lt, 60); bocadillo(cr, "¡CRAC!", nx + 300, ny - 140, 80, crac, (-160, 60))
        if hin > 0: [(elipse(cr, nx + sg * 70, ny, 50 * hin * 10, 30 * hin * 10), col(cr, (255, 100, 120), .45), cr.fill()) for sg in (-1, 1)]
        persona(cr, 900, 1420, .9, "susto", (-.8, 0), lt, peinado="moño", pelo=(60, 40, 30), ropa=(120, 220, 210), mi=(-150, -300), md=(140, -240))

@e2
def agujero(cr, t, lt, d, q):
    with camara(cr, 1.04 + .07 * ease(lt / d), 540, 940):
        capa(cr, dentro_cuerpo, (214, 40, 84))
        traquea(cr, 470, 940, 1.0, lt, clamp(lt / .6))
        with en(cr, 760, 700, 1, .2):                                      # regla con los 2 mm
            caja(cr, -40, -200, 80, 400, 10); vol(cr, AMARILLO, 8)
            for i in range(9): linea(cr, [(-40, -180 + i * 45), (-10 + 10 * (i % 2), -180 + i * 45)], 6)
        rey(cr, 880, 1450, .7, "susto", (-.8, -.4), lt, mi=(-170, -420), md=(140, -260), gi="señala", ai=-2.6)
    rotulo(cr, "2 MM", 540, 300, 150, "cuerpo", .03, (lt - .6) / .3)

@e2
def cura(cr, t, lt, d, q):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, hospital, 1260)
        sem = int(clamp(lt / (d * .8)) * 5)
        for i in range(5):
            with en(cr, 180 + i * 180, 620, .9): caja(cr, -70, -80, 140, 160, 14); vol(cr, BLANCO, 8); caja(cr, -70, -80, 140, 46, 14); vol(cr, (40, 140, 240), 6); texto(cr, str(i + 1), 0, 30, 70, "cuerpo", INK, fondo=0)
            if i < sem: linea(cr, [(110 + i * 180, 590), (170 + i * 180, 660), (260 + i * 180, 530)], 18, (60, 190, 90))
        traquea(cr, 330, 1180, .55, lt, max(0, 1 - lt / (d * .8)), clamp((lt - .3) / .4))
        rey(cr, 720, 1430, 1.0, "feliz" if lt > 1.2 else "duda", (-.6, -.2), lt, mi=(-150, -250), md=(150, -470 + 20 * math.sin(lt * 8)), gd="puño")
    rotulo(cr, "SIN OPERAR", 540, 300, 130, "cuerpo", -.03, (lt - .3) / .3, maxw=800)

@e2
def otro(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .05 * ease(lt / d) + (.06 if lt > c1 else 0), 540, 1000):
        capa(cr, laboratorio, 1230, (150, 120, 240))
        if lt < c1:
            with en(cr, 300, 640, 1, .05 * math.sin(lt * 2)): caja(cr, -170, -190, 340, 360, 20); vol(cr, BLANCO, 10); caja(cr, -170, -190, 340, 100, 20); vol(cr, ROJO, 9); texto(cr, "2018", 0, 40, 110, "cuerpo", INK, fondo=0)
            persona(cr, 700, 1400, 1.05, "panico", (0, 0), lt, pelo=(40, 30, 20), barba=True, ropa=(255, 170, 40), **TAPA)
            tiembla(cr, 700, 1400 - 520 * 1.05, 230, -1.4, 1.4, 3)
            rey(cr, 240, 1440, .74, "susto", (.8, -.3), lt, mi=(-150, -420), md=(150, -420))
        else:
            u = lt - c1
            persona(cr, 640, 1400, 1.05, "agotado", (-.3, .4), lt, pelo=(40, 30, 20), barba=True, ropa=(255, 170, 40), mi=(-60, -440), md=(150, -300), gi="abierta", ai=0)
            with en(cr, 300, 1150, 1): caja(cr, -140, -20, 280, 40, 14); vol(cr, BLANCO, 7); elipse(cr, 0, -30, 120, 40); vol(cr, (255, 200, 60), 7); nubecilla(cr, 0, -90 + 6 * math.sin(u * 4), 40, "duda", lt, c=(255, 230, 150))
            rey(cr, 900, 1440, .72, "duda", (-.8, -.2), lt, mi=(-150, -300), md=(140, -260))
            for i in range(3): f = (u * .6 + i / 3) % 1; texto(cr, "Z", 760 + 60 * i + 30 * f, 760 - 120 * f, 50 + 20 * i, "cuerpo", BLANCO, fondo=0)
    rotulo(cr, "OTRA VEZ" if lt < c1 else "SIN TRAGAR", 540, 300, 130, "cuerpo", .03, ((lt if lt < c1 else lt - c1) - .3) / .3, maxw=800)

@e2
def raro(cr, t, lt, d, q):
    with camara(cr, 1.04 + .06 * ease(lt / d), 560, 960):
        capa(cr, salon, 1230, (40, 90, 180))
        def foto(cr): rey(cr, 0, 70, .3, "panico", (0, 0), lt, sombra_=False, **TAPA)
        revista(cr, 620, 820, 1.15, lt, foto)
        with en(cr, 300 + 160 * 1.05, 1420 - 400 * 1.05, 1.05):           # lupa
            linea(cr, [(10, 10), (50, 80)], 30); linea(cr, [(10, 10), (50, 80)], 16, MADERA); elipse(cr, -30, -40, 60, 60); vol(cr, (200, 240, 255), 0); elipse(cr, -30, -40, 60, 60); col(cr, INK); cr.set_line_width(22); cr.stroke(); elipse(cr, -30, -40, 60, 60); col(cr, AMARILLO); cr.set_line_width(10); cr.stroke()
        rey(cr, 300, 1420, 1.05, "duda" if lt < 1.6 else "picaro", (.8, -.4), lt, mi=(-140, -240), md=(160, -400), gd="agarra", ad=-1.0)
        for i in range(5): f = (lt * .5 + i / 5) % 1; texto(cr, "?", 120 + i * 200, 1150 - f * 500, 70, "cuerpo", AMARILLO, fondo=0) if i % 2 else None
    rotulo(cr, "RARÍSIMO", 540, 300, 140, "cuerpo", -.03, (lt - .3) / .3)

@e2
def tapon2(cr, t, lt, d, q):
    k = clamp((lt - 1.4) / .8)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 980):
        capa(cr, cocina, 1230, (60, 190, 160))
        botella(cr, 640, 1300, 1.1, lt, k)
        if k > 0:
            with en(cr, 640 + 300 * k, 700 - 500 * k + 400 * k * k, 1, k * 9): caja(cr, -44, -40, 88, 80, 20); vol(cr, (220, 160, 90), 8)
        rey(cr, 250, 1420, 1.0, "picaro" if k > 0 else "duda", (.8, -.3), lt, mi=(-140, -230), md=(170, -440), gd="señala", ad=-.4)
    rotulo(cr, "EL TAPÓN", 540, 300, 140, "cuerpo", .03, (lt - .3) / .3)

@e2
def final(cr, t, lt, d, q):
    k = ease(lt / (d - .8))
    with camara(cr, 1.04 + .1 * k, 520, 900):
        capa(cr, oficina, 1230, (60, 150, 240))
        polen(cr, lt, 0, 400, 1080, 600, 12, 9)
        companero(cr, 860, 1330, .9, lt, "picaro", (255, 150, 40), (40, 30, 30), mi=(-140, -240), md=(140, -260), mira=(-.8, 0))
        rey(cr, 400, 1400, 1.12, "feliz" if lt < 2.4 else "duda", (.6, -.4), lt, mi=(-150, -250), md=(160, -300))
        mesa(cr, 1390, lt)
        pluma(cr, lerp(980, 560, k) + 10 * math.sin(lt * 9), 1400 - 470 * 1.12 + 20 * math.sin(lt * 14), .8, math.pi + .3 * math.sin(lt * 10))
    if lt < min(d - 1.9, 2.8): rotulo(cr, "2 SALIDAS", 540, 300, 130, "cuerpo", -.03, (lt - .6) / .3, maxw=800)
