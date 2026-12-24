"""Escenas del Short Y13: ¿y si el agujero negro del centro de la galaxia despertara? (estilo VIVO, ver ESTILO.md)
Un agujero negro dormilón con gorro de dormir; dumi y su vecino de camping (calvo, bigote, camisa verde) lo viven al revés: uno se esconde y el otro saca una silla."""
import os, math
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["simulacro"]
from vivo_demo import tierra

NAME = "Y13_despierta"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y13_despierta_voz.json"
HOOK = "¿Y SI EL AGUJERO NEGRO DE LA GALAXIA DESPERTARA?"
ACCENT = ("DESPERTADOR", "GALAXIA", "NEGRO", "OJO", "MILLONES", "HAMBRE", "SOLES", "MESA", "NADA", "MIL", "AÑOS", "POLVO", "VENUS", "NO", "MISMO", "ATMÓSFERA", "PASADO", "GOYA", "FOGONAZO", "NADIE", "NASA", "ECO")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: LA PRÓXIMA SIMULACIÓN"
ROOT = 43.65
VIVO = True
SFX = dict(ojo="boom", hambre="pop", brilla="boom", vecino="hit", silla="pop", viaje="whoosh", futuro="whoosh", polvo="pop", tapa="hit", venus="whoosh", traga="hit",
           rayos="whoosh", pasado="boom", goya="whoosh", nadie="pop", eco="whoosh", cuando="pop", final="hit")
e_ = esc(globals())
VEC = dict(peinado="calvo", bigote=True, pelo=(120, 70, 40), ropa=(90, 200, 110), piel=(255, 190, 150), ancho=1.2)
FUEGO = (255, 150, 40); NEGRO = (44, 24, 84); LUZ = (255, 236, 130)

# ---------- objetos de este vídeo ----------
def agujero(cr, x, y, r, expr="normal", t=0.0, mira=(0, 0), brillo=.35, gorro=True, un_ojo=False, dormido=False):
    """El agujero negro: bola oscura con anillo de luz y disco de gas. brillo = 0 dormido … 1 a tope."""
    halo(cr, x, y, r * (1.7 + 1.5 * brillo), mez((150, 90, 255), FUEGO, brillo), .45 + .5 * brillo)
    def disco(a0, a1):
        with en(cr, x, y, 1, -.2):
            for q, w, c in ((1.62, .30, osc(FUEGO, .25)), (1.55, .17, FUEGO), (1.5, .07, LUZ)):
                elipse(cr, 0, 0, r * q, r * q * .3, a0, a1); col(cr, mez((130, 80, 190), c, .35 + .65 * brillo)); cr.set_line_width(r * w); cr.set_line_cap(cairo.LINE_CAP_BUTT); cr.stroke()
            for i in range(9):
                a = (t * (1 + 2 * brillo) + i * TAU / 9) % TAU
                if a0 <= a <= a1: elipse(cr, math.cos(a) * r * 1.55, math.sin(a) * r * .465, r * .05, r * .03); plano(cr, BLANCO, 0, .85)
    disco(TAU / 2, TAU)
    elipse(cr, x, y, r * 1.09, r * 1.09); plano(cr, mez((170, 110, 255), LUZ, brillo)); elipse(cr, x, y, r, r); vol(cr, NEGRO, max(5, r * .05), d=.16, luz=.18)
    ey = y - r * .14
    if dormido: ojos(cr, x, ey, r * .25, "feliz", (0, 0), 0, NEGRO, ceja=LUZ); [linea(cr, [(x + s * r * .4, ey + r * .1), (x + s * r * .24, ey - r * .02), (x + s * r * .06, ey + r * .1)], r * .07, (220, 200, 255), curva=True) for s in (-1, 1)]; elipse(cr, x + r * .04, y + r * .42, r * .1, r * (.09 + .04 * math.sin(t * 3))); vol(cr, BOCA, r * .03)
    elif un_ojo:
        linea(cr, [(x - r * .42, ey + r * .08), (x - r * .25, ey + r * .2), (x - r * .06, ey + r * .08)], r * .07, (220, 200, 255), curva=True)
        cr.save(); cr.rectangle(x, y - r, r, 2 * r); cr.clip(); ojos(cr, x, ey, r * .27, expr, mira, 0, NEGRO, ceja=LUZ); cr.restore(); linea(cr, [(x - r * .2, y + r * .42), (x + r * .02, y + r * .46), (x + r * .25, y + r * .38)], r * .06, (220, 200, 255), curva=True)
    else: ojos(cr, x, ey, r * .25, expr, mira, t, NEGRO, ceja=LUZ); boca(cr, x + r * .03, y + r * .42, r * .26, expr, t) if expr in ("susto", "panico", "feliz", "enfado") else linea(cr, [(x - r * .22, y + r * .4), (x + r * .06, y + r * .5), (x + r * .28, y + r * .33)], r * .07, (220, 200, 255), curva=True)
    if gorro:
        v = .06 * math.sin(t * 3) * r
        with en(cr, x - r * .12, y - r * .72, 1, -.16):
            suave(cr, [(-r * .6, 0), (-r * .3, -r * .62), (r * .3, -r * .86), (r * .95, -r * .4 + v), (r * .7, -r * .36 + v), (r * .45, -r * .3), (r * .62, 0)]); vol(cr, (90, 190, 255), max(5, r * .045))
            for a in (-.25, .1): linea(cr, [(r * a, -r * .1), (r * (a + .12), -r * .55)], r * .08, BLANCO, .8)
            caja(cr, -r * .68, -r * .12, r * 1.36, r * .24, r * .12); vol(cr, BLANCO, max(5, r * .04)); elipse(cr, r * .92, -r * .32 + v, r * .15, r * .15); vol(cr, BLANCO, max(4, r * .035))

def cama(cr, x, y, w, t=0.0):
    """Cama flotante: cabecero, colchón y patas. El agujero va encima; la manta se pinta después."""
    caja(cr, x - w * .56, y - w * .62, w * 1.12, w * .7, w * .16); vol(cr, (200, 110, 60), 12); caja(cr, x - w * .46, y - w * .52, w * .92, w * .5, w * .1); vol(cr, (230, 140, 80), 7)
    for s in (-1, 1): caja(cr, x + s * w * .5 - 22, y + w * .1, 44, w * .3, 10); vol(cr, (200, 110, 60), 9)
    caja(cr, x - w * .4, y - w * .3, w * .8, w * .3, 50); vol(cr, BLANCO, 9)
def manta(cr, x, y, w, t=0.0):
    b = 10 * math.sin(t * 2.4)
    suave(cr, [(x - w * .62, y + w * .26), (x - w * .6, y - 10), (x - w * .3, y - 40 - b), (x + w * .1, y - 26 - b), (x + w * .5, y - 40 - b), (x + w * .64, y), (x + w * .62, y + w * .28), (x, y + w * .32)]); vol(cr, (255, 90, 140), 12)
    for i in range(5): elipse(cr, x - w * .42 + i * w * .21, y + w * (.08 + .07 * (i % 2)), 20, 20); plano(cr, (255, 230, 120), 5)
def zetas(cr, x, y, t, e=1.0):
    for i in range(3): f = (t * .5 + i / 3) % 1; texto(cr, "Z", x + 130 * f * e + 20 * math.sin(f * 7), y - 220 * f * e, (50 + 60 * f) * e, "simulacro", (190, 230, 255), giro=.2 * math.sin(f * 6))
def desp(cr, x, y, e, t, suena=True, num=None):
    """Despertador rechoncho turquesa con cara de susto."""
    k = 1 if suena else 0
    with en(cr, x + k * 6 * math.sin(t * 60), y, e, k * .07 * math.sin(t * 52)):
        for s in (-1, 1): linea(cr, [(s * 70, 90), (s * 110, 160)], 40); linea(cr, [(s * 70, 90), (s * 110, 160)], 24, AMARILLO); elipse(cr, s * 84, -130, 56, 44); vol(cr, AMARILLO, 8)
        linea(cr, [(0, -120), (0, -180)], 14, METAL); elipse(cr, 12 * k * math.sin(t * 60), -184, 22, 18); vol(cr, METAL, 6)
        elipse(cr, 0, 0, 145, 145); vol(cr, (40, 200, 190), 11); elipse(cr, 0, 0, 112, 112); vol(cr, BLANCO, 7, som=.2)
        for i in range(12): a = TAU * i / 12; linea(cr, [(math.sin(a) * 88, -math.cos(a) * 88), (math.sin(a) * 100, -math.cos(a) * 100)], 7)
        ojos(cr, 0, -22, 24, "susto" if suena else "feliz", (0, 0), t); boca(cr, 0, 44, 24, "grito" if suena else "feliz", t)
    if suena: tiembla(cr, x, y - 20 * e, 185 * e, -.7, -.1, 3, AMARILLO); tiembla(cr, x, y - 20 * e, 185 * e, TAU / 2 + .1, TAU / 2 + .7, 3, AMARILLO)
def foton(cr, x, y, e, t, expr="normal", mira=(1, 0), maleta=True, flip=False):
    """La luz, con piernas y maleta."""
    with en(cr, x, y, e, 0, -1 if flip else 1):
        halo(cr, 0, -90, 190, LUZ, .9); f = t * 12
        for s in (-1, 1): p = 34 * math.sin(f + (s > 0) * math.pi); linea(cr, [(s * 20, -40), (s * 20 + p, 0)], 15); elipse(cr, s * 20 + p + 8, 2, 20, 11); vol(cr, ROJO, 5)
        for i in range(10): a = TAU * i / 10 + t; poli(cr, [(math.cos(a - .16) * 70, -90 + math.sin(a - .16) * 70), (math.cos(a) * 104, -90 + math.sin(a) * 104), (math.cos(a + .16) * 70, -90 + math.sin(a + .16) * 70)]); vol(cr, NARANJA, 5)
        elipse(cr, 0, -90, 74, 74); vol(cr, (255, 222, 60), 8); ojos(cr, 6, -100, 20, expr, mira, t, (255, 222, 60)); boca(cr, 10, -62, 18, expr, t)
        if maleta: caja(cr, 78, -66, 84, 62, 10); vol(cr, (170, 90, 60), 7); linea(cr, [(100, -66), (104, -88), (134, -88), (138, -66)], 9); caja(cr, 100, -66, 10, 62, 2); plano(cr, AMARILLO)
def polvareda(cr, x, y, r, t=0.0, c=(190, 120, 90), semilla=1, expr=None, mira=(0, 0)):
    """Nube de polvo cósmico, marrón y gordita."""
    g = np.random.default_rng(semilla); b = 1 + .03 * math.sin(t * 2 + semilla)
    for i in range(9): a = TAU * i / 9; elipse(cr, x + math.cos(a) * r * .72 * b, y + math.sin(a) * r * .5 * b, r * g.uniform(.36, .5), r * g.uniform(.34, .44)); vol(cr, c, 8, som=.25)
    elipse(cr, x, y, r * .86, r * .6); plano(cr, c); [(elipse(cr, x + g.uniform(-.7, .7) * r, y + g.uniform(-.4, .4) * r, 5, 5), plano(cr, osc(c, .45))) for _ in range(16)]
    if expr: ojos(cr, x, y - r * .1, r * .16, expr, mira, t, c); boca(cr, x, y + r * .22, r * .15, expr, t)
def equis(cr, x, y, e, a=0.0, c=(120, 255, 190)):
    """Un rayo X: la letra, con estela."""
    with en(cr, x, y, e, a):
        for w, cc in ((44, INK), (26, c)): linea(cr, [(-36, -36), (36, 36)], w, cc); linea(cr, [(36, -36), (-36, 36)], w, cc)
def silla(cr, x, y, e=1.0):
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 190)
        for a, b in (((-130, 0), (90, -190)), ((110, 0), (-110, -190))): linea(cr, [a, b], 26); linea(cr, [a, b], 13, METAL)
        poli(cr, [(-150, -470), (-90, -470), (-84, -190), (-124, -180)]); vol(cr, (60, 150, 240), 9); caja(cr, -130, -210, 250, 40, 14); vol(cr, (60, 150, 240), 9)
def palomitas(cr, x, y, e, t):
    with en(cr, x, y, e):
        for i in range(9): elipse(cr, -56 + (i % 5) * 28, -80 - 22 * (i // 5) - 6 * abs(math.sin(t * 6 + i)), 24, 22); vol(cr, (255, 246, 210), 5)
        poli(cr, [(-74, -70), (74, -70), (52, 70), (-52, 70)]); vol(cr, BLANCO, 8); [(poli(cr, [(-60 + i * 48, -66), (-36 + i * 48, -66), (-30 + i * 38, 66), (-48 + i * 38, 66)]), plano(cr, ROJO)) for i in range(3)]
def barba(cr, x, y, e=1.0, t=0.0, k=1.0):
    """Barba blanca de 26.000 años para dumi. (x, y) = barbilla."""
    with en(cr, x, y, e):
        v = 12 * math.sin(t * 2.5); suave(cr, [(-96, -50), (-60, -22), (0, -14), (60, -22), (96, -50), (88, 70), (50 + v, 190 * k), (v, 270 * k), (-40 + v, 190 * k), (-88, 70)]); vol(cr, (240, 244, 255), 9)
        for q in (-40, 0, 40): linea(cr, [(q, 20), (q * .7 + v * .7, 170 * k)], 5, (180, 190, 230), .8)
def telescopio(cr, x, y, e, a=-.9):
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 150)
        for q in (-110, 0, 110): linea(cr, [(0, -260), (q, 0)], 26); linea(cr, [(0, -260), (q, 0)], 14, MADERA)
        with en(cr, 0, -270, 1, a): caja(cr, -150, -40, 330, 80, 14); vol(cr, (255, 90, 120), 9); caja(cr, 160, -56, 70, 112, 12); vol(cr, AMARILLO, 8); caja(cr, -200, -24, 60, 48, 8); vol(cr, METAL, 7)
def bascula(cr, x, y, e, txt):
    with en(cr, x, y, e):
        sombra(cr, 0, 90, 250); caja(cr, -190, 0, 380, 90, 24); vol(cr, (240, 244, 255), 10); caja(cr, -110, 18, 220, 56, 10); plano(cr, (30, 50, 60), 5); texto(cr, txt, 0, 46, 27, "simulacro", (120, 255, 170), borde=0, fondo=0)
def guinda(cr, x, y, r):                        # un sol pequeño de aperitivo
    halo(cr, x, y, r * 2, LUZ, .6); elipse(cr, x, y, r, r); vol(cr, (255, 200, 40), 5); ojos(cr, x, y - r * .1, r * .26, "susto")
def hoja(cr, x, y, e, a, txt):
    with en(cr, x, y, e, a): caja(cr, -100, -90, 200, 180, 12); vol(cr, BLANCO, 8); caja(cr, -100, -90, 200, 48, 12); vol(cr, ROJO, 8); texto(cr, txt, 0, 24, 66, "simulacro", (60, 40, 120), borde=0, fondo=0)
def campo1820(cr, y=1230):
    """Era soleada con molinos y cerros, hacia 1820."""
    grad(cr, 0, y, (50, 150, 250), (150, 215, 255), (255, 236, 190)); [nube(cr, a, b, e) for a, b, e in ((160, 640, 1.1), (900, 760, 1.3))]
    for c, h in (((230, 190, 90), 260), ((210, 160, 70), 130)): suave(cr, [(-W, 2 * H)] + [(-200 + i * 190, y - h + 60 * math.sin(i * 1.7 + h)) for i in range(9)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03, som=.25)
    for x, e in ((880, 1.0), (640, .6)):
        with en(cr, x, y - 120 * e, e):
            poli(cr, [(-80, 0), (-60, -260), (60, -260), (80, 0)]); vol(cr, (255, 250, 240), 9); poli(cr, [(-74, -256), (0, -340), (74, -256)]); vol(cr, (90, 80, 130), 8); caja(cr, -20, -70, 40, 74, 8); vol(cr, (120, 70, 50), 6)
            for i in range(4):
                with en(cr, 0, -270, 1, .4 + i * TAU / 4): caja(cr, 10, -8, 190, 14, 4); vol(cr, MADERA, 5); caja(cr, 50, -8, 140, 50, 4); vol(cr, (255, 244, 214), 5)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (236, 196, 110), 9, som=0, brillo=False)
    for i in range(22): x, f = (i * 211) % 1150 - 30, (i * 37 % 100) / 100; linea(cr, [(x, y + 40 + f * 560), (x + 16, y + 10 + f * 540)], 7, (200, 150, 60))

# ---------- escenas ----------
@e_
def despertador(cr, t, lt, d):
    """Gancho: el agujero negro duerme en su cama en mitad de la galaxia y el despertador salta; dumi se tapa los oídos."""
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 950, .012 * math.sin(lt * 40)):
        capa(cr, espacio, (30, 14, 110), (120, 40, 190), (255, 130, 150), 41, dx=-14 * lt)
        cama(cr, 480, 930, 620); agujero(cr, 480, 800, 210, t=t, dormido=True, brillo=.15); manta(cr, 480, 1000, 620, t)
        zetas(cr, 700, 640, t, .8) if lt < 1.3 else None
        desp(cr, 830, 1240, 1.05, t)
        dumi(cr, 260, 1470, .86, "susto", (.8, -.4), t, traje="astro", mi=(-136, -505), md=(140, -505), codos=(-1, 1), gi="puño", gd="puño", ai=.3, ad=2.84, gc=.04 * math.sin(lt * 30))

@e_
def ojo(cr, t, lt, d):
    """Primer plano: abre un ojo, enorme; dumi, diminuto delante, se queda tieso."""
    ab = lt > d * .45
    with camara(cr, 1.02 + .1 * ease(lt / d), 540, 760, .01 * math.sin(lt * 50) * ab):
        capa(cr, espacio, (24, 10, 90), (90, 30, 170), (230, 90, 170), 42)
        agujero(cr, 540, 800, 380, "picaro", t, (-.2, .9), .2 + .25 * ab, un_ojo=ab, dormido=not ab)
        halo(cr, 660, 750, 260, LUZ, .35) if ab else None
        x = 300; dumi(cr, x, 1480, .8, "panico" if ab else "duda", (.5, -.8), t, traje="astro", mi=(-150, -300) if not ab else (-190, -470), md=(150, -300) if not ab else (190, -470)); gotas(cr, x, 1010, lt, 3, .9) if ab else None

@e_
def hambre(cr, t, lt, d):
    """A la mesa: el agujero con servilleta, soles de aperitivo, y dumi de camarero con una campana."""
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 950):
        capa(cr, espacio, (40, 14, 100), (170, 40, 150), (255, 150, 120), 43, dx=-10 * lt)
        agujero(cr, 400, 790, 230, "picaro" if lt < 2 else "feliz", t, (.7, .5), .35)
        poli(cr, [(270, 960), (530, 960), (400, 1120)]); vol(cr, BLANCO, 9)
        caja(cr, -60, 1110, 800, 60, 16); vol(cr, (255, 90, 110), 10); poli(cr, [(-60, 1160), (740, 1160), (700, 1330), (-60, 1330)]); vol(cr, (255, 236, 220), 9)
        for i in range(4): caja(cr, 20 + i * 180, 1160, 80, 168, 0); plano(cr, (255, 90, 110), 0, .5)
        for i in range(5): guinda(cr, 90 + i * 130, 1080 - 14 * abs(math.sin(lt * 5 + i)), 42)
        for s, x in ((-1, 110), (1, 660)): linea(cr, [(x, 1000), (x, 830 - 30 * math.sin(lt * 7))], 26); linea(cr, [(x, 1000), (x, 830 - 30 * math.sin(lt * 7))], 14, METAL)
        dumi(cr, 850, 1470, 1.02, "chulo" if lt < 2 else "susto", (-.8, -.4), t, mi=(-190, -440), md=(110, -230), gi="abierta", ai=-1.57)
        with en(cr, 850 - 195, 1470 - 480, 1, .04 * math.sin(lt * 8)): elipse(cr, 0, 0, 120, 22); vol(cr, METAL, 8); elipse(cr, 0, -4, 96, 90, TAU / 2, TAU); cr.close_path(); vol(cr, (210, 220, 240), 8); elipse(cr, 0, -100, 14, 14); vol(cr, AMARILLO, 5)
    rotulo(cr, "4 MILLONES", 540, 290, 104, "simulacro", -.03, (lt - .3) / .35)

@e_
def brilla(cr, t, lt, d):
    """Se traga la nube de gas en espiral y se enciende; dumi se pone las gafas de sol y se le queda la sombra pegada."""
    k = ramp(lt, 1.2, 2.2); c = ramp(lt, 0, 1.6)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 850, .012 * math.sin(lt * 45) * k):
        capa(cr, espacio, (50, 14, 110), (190, 40, 150), (255, 150, 90), 44)
        rayos(cr, 540, 760, LUZ, .32 * k, 18, lt * .3) if k > 0 else None
        agujero(cr, 540, 830, 225 + 25 * k, "feliz" if k < .5 else "chulo", t, (0, .4), .3 + .7 * k)
        if c < 1:
            for i in range(9): f = clamp(c * 1.3 - i * .035); a = -.9 + f * 5; q = 420 * (1 - f) + 60; s = (1 - f) * (90 - 5 * i) + 6; elipse(cr, 540 + math.cos(a) * q, 760 + math.sin(a) * q * .8, s, s * .8); vol(cr, (110, 230, 220), 7)
        dumi(cr, 300, 1470, .95, "susto" if k < .5 else "chulo", (.4, -.7), t, traje="astro", mi=(-150, -300), md=(150, -300) if k < .4 else (170, -430), gd="abierta" if k < .4 else "señala", ad=None if k < .4 else -1.0)
        if k > .3:
            gx, gy = 308, 1470 - .95 * 550
            for s in (-1, 1): caja(cr, gx + s * 40 - 36, gy - 30, 72, 54, 16); vol(cr, (30, 24, 50), 7)
            linea(cr, [(gx - 110, gy - 14), (gx + 116, gy - 14)], 10)
    rotulo(cr, "100.000 MILLONES", 540, 290, 100, "simulacro", .03, (lt - 2.0) / .35, maxw=900)

@e_
def vecino(cr, t, lt, d):
    """Camping de noche: el vecino tiembla debajo de la mesa con una olla en la cabeza; dumi lo mira con un café."""
    tm = 5 * math.sin(lt * 50)
    with camara(cr, 1.04 + .05 * ease(lt / d), 600, 1100):
        capa(cr, camping, 1200, dx=-10 * lt)
        persona(cr, 700 + tm, 1500, .74, "panico", (-.6, -.5), t, mi=(-160, -190), md=(160, -190), cad=(0, -130), pi=(-90, 0), pd=(90, 0), **VEC)
        with en(cr, 700 + tm, 1500 - .74 * 535, .7, .06 * math.sin(lt * 50)): caja(cr, -120, -110, 240, 130, 26); vol(cr, (150, 166, 200), 10); caja(cr, -138, 4, 276, 26, 12); vol(cr, (120, 134, 170), 7); [(caja(cr, s * 150 - 24, -60, 48, 24, 10), vol(cr, (60, 50, 80), 6)) for s in (-1, 1)]
        caja(cr, 440, 1000, 540, 44, 14); vol(cr, (230, 150, 70), 10)
        for x in (470, 930): linea(cr, [(x, 1040), (x + (x > 700) * 20 - 10, 1500)], 34); linea(cr, [(x, 1040), (x + (x > 700) * 20 - 10, 1500)], 20, METAL)
        with en(cr, 610, 1000, 1, .1 * math.sin(lt * 50) * .4): caja(cr, -34, -120, 68, 120, 14); vol(cr, (255, 90, 110), 7); caja(cr, -26, -146, 52, 30, 8); vol(cr, BLANCO, 6)
        caja(cr, 760, 960, 150, 40, 14); vol(cr, (255, 220, 120), 7)
        dumi(cr, 240, 1460, 1.05, "normal" if lt < 1.3 else "duda", (.9, .3), t, mi=(-140, -230), md=(110, -330), gd="agarra")
        with en(cr, 372, 1460 - 1.05 * 350, .8): caja(cr, -40, -60, 76, 84, 14); vol(cr, (60, 200, 230), 7); elipse(cr, 0, -90 - 16 * math.sin(lt * 4), 14, 22); plano(cr, BLANCO, 0, .6)
    gotas(cr, 850, 1130, lt, 3, .9)

@e_
def silla_(cr, t, lt, d):
    """dumi en su silla con palomitas; mira el cielo… y no pasa nada. Le contesta un grillo."""
    q = lt > d * .62
    with camara(cr, 1.02 + .07 * ease(lt / d), 460, 1100):
        capa(cr, camping, 1200, dx=8 * lt)
        silla(cr, 400, 1470, 1.15)
        dumi(cr, 400, 1470, 1.15, "feliz" if lt < 1.6 else "normal" if not q else "duda", (.3, -1), t, cad=(-10, -215), pi=(120, 0), pd=(190, 0), mi=(60, -330), md=(150, -330), gi="agarra", gd="agarra", incl=-.1, gc=-.12, sombra_=False)
        palomitas(cr, 545, 1470 - 1.15 * 330, 1.0, t)
        gx, gy = 850, 1440 - 30 * abs(math.sin(lt * 4)); sombra(cr, 850, 1450, 80)
        for s in (-1, 1): linea(cr, [(gx + s * 20, gy - 20), (gx + s * 70, gy - 70), (gx + s * 84, gy)], 12, (60, 130, 50))
        elipse(cr, gx, gy - 40, 60, 36); vol(cr, (120, 210, 80), 8); ojos(cr, gx - 26, gy - 74, 18, "normal", (-1, -.3), t, (120, 210, 80)); linea(cr, [(gx - 20, gy - 96), (gx + 10, gy - 150), (gx + 40, gy - 156)], 6, curva=True)
    texto(cr, "CRI, CRI…", 840, 1230, 60, "simulacro", (190, 255, 150), giro=-.06) if q else None
sc_silla = globals().pop("sc_silla_")

@e_
def viaje(cr, t, lt, d):
    """La galaxia de canto: la luz camina con su maleta por una carretera desde el centro hasta «TÚ»; dumi la espera con un cartel."""
    k = clamp(lt / d)
    with camara(cr, 1.03 + .05 * ease(k), 540, 900):
        capa(cr, espacio, (16, 10, 80), (60, 30, 150), (180, 70, 170), 46, dx=-24 * lt)
        with en(cr, 330, 640, 1, .12):
            halo(cr, 0, 0, 420, (255, 200, 140), .6); elipse(cr, 0, 0, 620, 60); vol(cr, (190, 140, 255), 8, som=.2); elipse(cr, 0, 0, 190, 130); vol(cr, (255, 214, 130), 8, som=.2); elipse(cr, 0, 6, 600, 14); plano(cr, (120, 60, 90), 0, .8)
        agujero(cr, 330, 640, 58, "picaro", t, (.6, .5), 1, gorro=True)
        P = lambda u: (330 + 90 * math.sin(u * 7) + 420 * u, 800 + 620 * u)
        for w, c in ((130, INK), (112, (96, 80, 170))): linea(cr, [P(i / 24) for i in range(25)], w, c)
        for i in range(0, 24, 2): linea(cr, [P(i / 24 + .012), P(i / 24 + .035)], 9, AMARILLO)
        x, y = P(.08 + .62 * k); foton(cr, x, y + 8, .95, t, "normal" if k < .55 else "agotado", (1, .3))
        dumi(cr, 780, 1490, .85, "duda", (-.7, -.5), t, mi=(-120, -250), md=(205, -400), gd="agarra", ad=-1.57)
        with en(cr, 780 + 178, 1490 - 400, .8, .05 * math.sin(lt * 3)): linea(cr, [(0, 90), (0, -40)], 16, MADERA); caja(cr, -110, -160, 200, 120, 12); vol(cr, BLANCO, 8); texto(cr, "LUZ", -10, -100, 74, "simulacro", (60, 40, 120), borde=0, fondo=0)
    rotulo(cr, "26.000 AÑOS", 540, 290, 116, "simulacro", -.03, (lt - .5) / .35)

@e_
def futuro(cr, t, lt, d):
    """Año 28.000: el mismo sitio con cúpulas y caravanas voladoras; dumi sigue en la silla, con una barba hasta el suelo."""
    with camara(cr, 1.08 - .05 * ease(lt / d), 460, 1050):
        capa(cr, camping_futuro, 1200, dx=-12 * lt)
        fx = lerp(-200, 900, clamp(lt / d)); fy = 640 + 24 * math.sin(lt * 3)
        with en(cr, fx, fy, .95): halo(cr, 0, 90, 150, (120, 255, 240), .8); caja(cr, -160, -90, 320, 160, 50); vol(cr, BLANCO, 10); caja(cr, -160, -10, 320, 34, 4); vol(cr, (255, 120, 90), 6); caja(cr, -120, -66, 90, 56, 14); vol(cr, (120, 220, 255), 6); caja(cr, 20, -66, 90, 56, 14); vol(cr, (120, 220, 255), 6); [(elipse(cr, q, 74, 34, 14), vol(cr, (90, 240, 230), 6)) for q in (-90, 90)]
        silla(cr, 400, 1470, 1.15)
        dumi(cr, 400, 1470, 1.15, "agotado" if lt < d * .55 else "feliz", (.5, -.4), t, cad=(-10, -215), pi=(120, 0), pd=(190, 0), mi=(-120, -240), md=(170, -330 - 100 * (lt > d * .55)), incl=-.05, sombra_=False)
        barba(cr, 400, 1470 - 1.15 * 440, 1.15, t, 1.15)
        with en(cr, 870, 1470, .9): sombra(cr, 0, 0, 130); [linea(cr, [(math.cos(a) * 20, -60), (math.cos(a) * 130, -150 + 90 * math.sin(a))], 20, (110, 90, 60)) for a in (.4, 1.4, 2.5)]; caja(cr, -70, -110, 140, 110, 20); vol(cr, (255, 246, 210), 8); ojos(cr, 0, -70, 20, "feliz"); elipse(cr, 0, -150, 46, 46); vol(cr, (120, 220, 90), 7)
    rotulo(cr, "AÑO 28.000", 540, 290, 124, "simulacro", .03, (lt - .3) / .35)

@e_
def polvo(cr, t, lt, d):
    """dumi, con barba, mira por el telescopio hacia el centro de la galaxia; el telescopio estornuda polvo marrón."""
    f = ramp(lt, .8, 1.3)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1050):
        capa(cr, camping_futuro, 1200, dx=10 * lt)
        for i in range(4): polvareda(cr, 640 + i * 150, 640 - 60 * (i % 2), 170, t, semilla=i + 2)
        telescopio(cr, 640, 1470, 1.15, -.85)
        dumi(cr, 300, 1470, 1.1, "normal" if lt < .8 else "asco", (.9, -.3), t, mi=(-140, -240), md=(200, -330), gd="agarra", incl=.08)
        barba(cr, 330, 1470 - 1.1 * 440, 1.0, t, 1.0)
        for i in range(7): a = -2.4 + i * .28; r = 90 + 170 * f; s = 44 * f * (1.2 - .1 * i); (elipse(cr, 470 + math.cos(a) * r * .6, 1290 + math.sin(a) * r, s, s * .85), vol(cr, (190, 120, 90), 6)) if f > 0 else None
    texto(cr, "¡COF, COF!", 330, 640, 78, "simulacro", AMARILLO, giro=-.08) if lt > 1.0 else None

@e_
def tapa(cr, t, lt, d):
    """El muro de polvo: nubes con cara tapan al agujero, que da saltos detrás; dumi intenta quitarlas con un plumero."""
    b = 70 * abs(math.sin(lt * 4))
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 900):
        capa(cr, espacio, (26, 12, 90), (90, 34, 150), (220, 110, 130), 47)
        rayos(cr, 560, 640, LUZ, .2, 16, lt * .2); agujero(cr, 560, 780 - b, 180, "panico", t, (0, .8), 1)
        for i, (x, y, r, e) in enumerate(((140, 900, 240, "chulo"), (420, 960, 230, "picaro"), (720, 930, 250, "chulo"), (980, 900, 230, None), (280, 1130, 230, None), (600, 1150, 240, "enfado"), (900, 1130, 240, None))): polvareda(cr, x + 12 * math.sin(lt * 1.6 + i), y, r, t, ((190, 120, 90), (170, 100, 90), (206, 140, 100))[i % 3], i + 3, e, (-.3, .6))
        p = math.sin(lt * 14); dumi(cr, 300, 1490, .85, "enfado", (.5, -.6), t, traje="astro", mi=(-140, -250), md=(180, -440 + 40 * p), gd="agarra", ad=-1.0)
        with en(cr, 300 + .85 * 185, 1490 - .85 * (445 - 40 * p), .9, .5 + .4 * p): linea(cr, [(0, 30), (0, -110)], 20, MADERA); [(elipse(cr, 34 * math.cos(i), -170 + 46 * math.sin(i * 1.7), 40, 48), vol(cr, (255, 130, 200), 6)) for i in range(7)]
    rotulo(cr, "POLVO", 540, 290, 130, "simulacro", -.03, (lt - .3) / .35)

@e_
def venus(cr, t, lt, d):
    """dumi pasa la aspiradora, el cielo queda limpio y sale un punto brillantísimo; Venus, celosa."""
    k = ramp(lt, .2, 1.3)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 950):
        capa(cr, camping, 1200, dx=-8 * lt)
        rayos(cr, 360, 620, LUZ, .22 * k, 14, lt * .3); halo(cr, 360, 620, 320 * k + 1, LUZ, 1); agujero(cr, 360, 620, 100, "chulo", t, (1, .1), 1) if k > .2 else None
        halo(cr, 860, 640, 130, (255, 240, 200), .7); elipse(cr, 860, 640, 74, 74); vol(cr, (255, 214, 150), 8); ojos(cr, 860, 628, 20, "normal" if k < .6 else "enfado", (-1, 0), t, (255, 214, 150)); boca(cr, 860, 668, 18, "enfado" if k > .6 else "normal", t); texto(cr, "VENUS", 860, 755, 50, "simulacro", BLANCO)
        for i in range(6): u = clamp(k * 1.5 - i * .08); polvareda(cr, lerp(130 + i * 110, 660, u), lerp(620 + 60 * (i % 2), 1240, u), 130 * (1 - u) + 4, t, semilla=i + 5) if u < 1 else None
        dumi(cr, 330, 1470, 1.05, "enfado" if k < .8 else "feliz", (.5, -.5), t, mi=(60, -300), md=(170, -360), gi="agarra", gd="agarra")
        tubo(cr, [(330 + 1.05 * 60, 1470 - 1.05 * 300), (520, 1130), (660, 1220)], 34, (90, 90, 130), 8); poli(cr, [(630, 1180), (740, 1130), (760, 1260), (660, 1250)]); vol(cr, (255, 200, 30), 9)
        with en(cr, 850, 1480, 1, .02 * math.sin(lt * 50)): sombra(cr, 0, 4, 160); caja(cr, -130, -150, 260, 140, 60); vol(cr, (240, 60, 90), 10); [(elipse(cr, q, -6, 34, 34), vol(cr, (60, 50, 80), 7)) for q in (-80, 80)]; elipse(cr, 0, -84, 40, 40); vol(cr, BLANCO, 6)
        tubo(cr, [(460, 1160), (640, 1420), (740, 1400)], 26, (90, 90, 130), 7)
    rotulo(cr, "MÁS QUE VENUS", 540, 290, 104, "simulacro", .03, (lt - 1.2) / .35, maxw=880)

@e_
def traga(cr, t, lt, d):
    """Dos básculas de baño: dormido y despierto marcan lo mismo; dumi lo apunta en una libreta."""
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 950):
        capa(cr, bano, 1180, (120, 110, 240), dx=-8 * lt)
        s = 8 * math.exp(-lt * 2) * math.sin(lt * 20)
        for x, dor in ((290, True), (790, False)):
            bascula(cr, x, 1080, 1.05, "4 MILLONES"); agujero(cr, x, 900 + s, 165, "chulo", t, (-.5, .3), .15 if dor else 1, gorro=dor, dormido=dor)
        zetas(cr, 400, 700, t, .6)
        texto(cr, "DORMIDO", 225, 1240, 44, "simulacro", (190, 220, 255)); texto(cr, "DESPIERTO", 865, 1240, 44, "simulacro", AMARILLO)
        dumi(cr, 540, 1500, .82, "susto" if lt < 1.2 else "feliz", (-.6 if math.sin(lt * 3) > 0 else .6, -.5), t, mi=(-70, -260), md=(100, -290 + 10 * math.sin(lt * 20)), gd="agarra", gi="agarra")
        with en(cr, 520, 1500 - .82 * 290, .8, -.1): caja(cr, -60, -70, 120, 140, 10); vol(cr, BLANCO, 7); [linea(cr, [(-40, -36 + i * 28), (36, -36 + i * 28)], 5, (120, 130, 180)) for i in range(4)]
    rotulo(cr, "PESA LO MISMO", 540, 290, 106, "simulacro", -.03, (lt - 1.6) / .35, maxw=880)

@e_
def rayos_x(cr, t, lt, d):
    """La Tierra hace de portera: las X rebotan en la burbuja de aire; dumi, encima, toma el sol."""
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 950):
        capa(cr, espacio, (20, 12, 100), (70, 40, 180), (120, 120, 255), 48, dy=10 * lt)
        agujero(cr, 880, 500, 90, "enfado", t, (-.7, .8), 1, gorro=False)
        X, Y, R = 460, 1500, 430
        elipse(cr, X, Y, R + 190, R + 190); col(cr, (120, 230, 255), .28); cr.fill_preserve(); col(cr, (200, 250, 255), .9); cr.set_line_width(12); cr.stroke()
        tierra(cr, X, Y, R, .15 * math.sin(t * .5) + .3)
        for i in range(7):
            f = (lt * .75 + i / 7) % 1; a = -1.75 + (i * .37 % 1) * 1.35; tx, ty = X + math.cos(a) * (R + 205), Y + math.sin(a) * (R + 205)
            if f < .6: u = f / .6; equis(cr, lerp(860, tx, u), lerp(540, ty, u), .75, u * 3)
            else: u = (f - .6) / .4; equis(cr, tx + math.cos(a) * 160 * u, ty + math.sin(a) * 160 * u - 40 * u, .75 * (1 - u) + .02, 3 + u * 6); (tiembla(cr, tx - math.cos(a) * 10, ty - math.sin(a) * 10, 26, a - .7, a + .7, 1, AMARILLO) if u < .5 else None)
        dumi(cr, X, Y - R + 12, .52, "chulo", (.6, -.8), t, mi=(-120, -440), md=(130, -430), codos=(-1, 1))
    rotulo(cr, "ATMÓSFERA", 540, 270, 112, "simulacro", .03, (lt - .9) / .35)
sc_rayos = globals().pop("sc_rayos_x")

@e_
def pasado(cr, t, lt, d):
    """dumi tira de la aguja de un reloj gigante hacia atrás y las hojas del calendario vuelan: 2026, 1950, 1900, 1820."""
    k = ease(lt / d)
    with camara(cr, 1.04 + .05 * k, 540, 950, -.02 * math.sin(lt * 6)):
        capa(cr, espacio, (60, 16, 110), (200, 50, 140), (255, 170, 90), 49, dx=26 * lt)
        rayos(cr, 560, 800, (255, 230, 160), .16, 16, -lt * .8)
        elipse(cr, 560, 800, 340, 340); vol(cr, (255, 190, 40), 14); elipse(cr, 560, 800, 280, 280); vol(cr, (255, 250, 232), 10, som=.2)
        for i in range(12): a = TAU * i / 12; linea(cr, [(560 + math.sin(a) * 226, 800 - math.cos(a) * 226), (560 + math.sin(a) * 256, 800 - math.cos(a) * 256)], 14)
        a = 2.4 - 2.6 * k; linea(cr, [(560, 800), (560 + math.sin(a * 5) * 140, 800 - math.cos(a * 5) * 140)], 26); b = 2.55 + .3 * math.sin(lt * 10); hx, hy = 560 + math.sin(b) * 215, 800 - math.cos(b) * 215; linea(cr, [(560, 800), (hx, hy)], 18, ROJO); elipse(cr, 560, 800, 26, 26); vol(cr, INK, 0)
        for i, n in enumerate(("2026", "1950", "1900", "1850", "1820")): f = clamp(lt / d * 1.7 - i * .2); hoja(cr, 860 - 700 * f - 20 * i, 1220 - 800 * math.sin(f * 2.1) + 40 * i, .85, -f * 3 + .1, n) if 0 < f < 1 else None
        dumi(cr, 330, 1480, 1.0, "picaro", (.6, -.7), t, mi=(-120, -260), md=((hx - 330) / 1.0, (hy - 1480)), gd="agarra", incl=.08)
    rotulo(cr, "YA HA PASADO", 540, 290, 110, "simulacro", -.03, (lt - 1.1) / .35, maxw=880)

@e_
def goya(cr, t, lt, d):
    """El taller, hacia 1820: un pintor con chistera retrata a dumi (con gorguera); por la ventana entran rayos X y ni se gira."""
    z = lt > d * .55
    with camara(cr, 1.04 + .04 * ease(lt / d) + .1 * z, 540 if not z else 400, 1050):
        capa(cr, taller_pintor, 1210, dx=-8 * lt)
        fl = .5 + .5 * math.sin(lt * 5); halo(cr, 760, 560, 300, (190, 255, 220), .35 + .35 * fl)
        for i in range(6): f = (lt * .55 + i / 6) % 1; equis(cr, 900 - 640 * f + 40 * (i % 3), 480 + 820 * f, .5 + .3 * f, f * 4 + i)
        dumi(cr, 830, 1440, .95, "susto" if lt > .8 else "feliz", (-.2, -.8), t, mi=(-120, -230), md=(130, -330))
        for i in range(9): elipse(cr, 830 - 88 + i * 22, 1440 - .95 * 436 + 14 * math.sin(math.pi * i / 8), 22, 28); vol(cr, BLANCO, 5)
        with en(cr, 500, 1450, 1):
            for q in (-110, 110): linea(cr, [(0, -560), (q, 0)], 28); linea(cr, [(0, -560), (q, 0)], 16, MADERA)
            caja(cr, -140, -520, 280, 330, 8); vol(cr, (255, 248, 232), 10); caja(cr, -160, -196, 320, 26, 8); vol(cr, MADERA, 7)
            elipse(cr, 0, -360, 78, 74); vol(cr, (255, 196, 20), 7); ojos(cr, 0, -374, 22, "duda"); boca(cr, 0, -330, 22, "chulo"); elipse(cr, 0, -270, 90, 24); vol(cr, BLANCO, 6)
        p = 14 * math.sin(lt * 9); persona(cr, 220, 1470, 1.05, "normal", (.8, -.1 + .2 * math.sin(lt * 2)), t, peinado="corto", pelo=(110, 100, 110), gorro="chistera", cg=(50, 44, 80), ropa=(110, 60, 140), mi=(-120, -240), md=(170, -350 + p), gd="agarra", ad=-.3)
        linea(cr, [(400, 1100 + p), (470, 1070 + p)], 20); linea(cr, [(400, 1100 + p), (470, 1070 + p)], 10, MADERA); elipse(cr, 474, 1068 + p, 14, 10); vol(cr, ROJO, 4)
        elipse(cr, 100, 1235, 70, 48); vol(cr, (220, 160, 90), 8); [(elipse(cr, 66 + i * 24, 1226 - 12 * (i % 2), 11, 9), plano(cr, (ROJO, AZUL, AMARILLO, VERDE)[i], 3)) for i in range(4)]
    rotulo(cr, "HACIA 1820", 540, 270, 112, "simulacro", .03, (lt - .4) / .35)

@e_
def nadie(cr, t, lt, d):
    """Campo de 1820: caen X por todas partes; ella tiende la ropa y él duerme la siesta; dumi grita y señala arriba, ni caso."""
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 1050):
        capa(cr, campo1820, dx=-10 * lt)
        for i in range(9): f = (lt * .5 + i * .37) % 1; equis(cr, (i * 173) % 1000 + 60, 440 + 600 * f, .55, i + lt * 2, (90, 230, 170))
        linea(cr, [(470, 900), (1100, 870)], 8)
        linea(cr, [(480, 880), (480, 1420)], 24); linea(cr, [(480, 880), (480, 1420)], 13, MADERA)
        for i, c in enumerate(((255, 250, 240), (255, 120, 130), (120, 190, 255))): v = 10 * math.sin(lt * 3 + i); poli(cr, [(540 + i * 170, 896 - i * 8), (670 + i * 170, 888 - i * 8), (676 + i * 170 + v, 1060), (536 + i * 170 + v, 1066)]); vol(cr, c, 8)
        persona(cr, 830, 1400, .85, "feliz", (-.3, -.3), t, peinado="moño", pelo=(90, 50, 40), ropa=(200, 70, 90), falda=(90, 110, 200), mi=(-180, -560 + 10 * math.sin(lt * 5)), md=(180, -560))
        s = 6 * math.sin(lt * 2)
        with en(cr, 900, 1665, .72, -1.5): persona(cr, 0, 0, 1, "feliz", (0, 0), t, ropa=(110, 160, 90), gorro="boina", cg=(110, 70, 60), sombra_=False, mi=(-100, -240), md=(100, -240))
        h = 40 * abs(math.sin(lt * 7)); dumi(cr, 230, 1450 - h, 1.0, "panico", (.7, -.4), t, mi=(-185, -590), md=(185, -590), gi="señala", gd="señala", ai=-1.57, ad=-1.57)
    rotulo(cr, "1 AÑO", 540, 290, 130, "simulacro", -.03, (lt - .4) / .35)

@e_
def eco(cr, t, lt, d):
    """El rebote: las X salen del agujero dormido, chocan en una nube con cara y dumi, a caballo de un satélite, las caza con un cazamariposas."""
    k = clamp(lt / d)
    with camara(cr, 1.03 + .06 * ease(k), 540, 900):
        capa(cr, espacio, (16, 20, 100), (50, 50, 180), (190, 90, 210), 50, dx=-16 * lt)
        agujero(cr, 200, 560, 105, t=t, dormido=True, brillo=.2); zetas(cr, 300, 500, t, .5)
        polvareda(cr, 840, 740, 190, t, (90, 200, 190), 9, "susto" if (lt * 1.0) % 1 > .5 else "normal", (-.8, .2))
        gx, gy = 450, 1010
        linea(cr, [(290, 600), (690, 720)], 7, (150, 255, 210), .4); linea(cr, [(690, 780), (gx, gy)], 7, (150, 255, 210), .4)
        for i in range(4):
            f = (lt * .45 + i / 4) % 1
            if f < .5: u = f * 2; equis(cr, lerp(290, 690, u), lerp(600, 725, u), .55, u * 3)
            else: u = f * 2 - 1; equis(cr, lerp(690, gx, u), lerp(775, gy, u), .55, 3 + u * 3)
        o = 16 * math.sin(lt * 2)
        with en(cr, 470, 1400 + o, 1, -.08):
            for s in (-1, 1): caja(cr, s * 270 - 130, -60, 260, 110, 8); vol(cr, (50, 100, 220), 9); [linea(cr, [(s * 270 - 130 + q * 65, -56), (s * 270 - 130 + q * 65, 46)], 5, (150, 200, 255)) for q in (1, 2, 3)]
            caja(cr, -120, -90, 240, 170, 20); vol(cr, (240, 240, 250), 10); texto(cr, "NASA", 0, 0, 62, "simulacro", (40, 80, 200), borde=0, fondo=0)
        dumi(cr, 300, 1350 + o, .72, "feliz" if k > .4 else "picaro", (.6, -.6), t, traje="astro", sombra_=False, mi=(-130, -260), md=(150, -400), gd="agarra", ad=-1.0)
        linea(cr, [(300 + .72 * 150, 1350 + o - .72 * 400), (gx, gy + 40)], 22); linea(cr, [(300 + .72 * 150, 1350 + o - .72 * 400), (gx, gy + 40)], 12, MADERA)
        elipse(cr, gx, gy + 20, 90, 34); col(cr, (255, 255, 255), .35); cr.fill_preserve(); col(cr, INK); cr.set_line_width(20); cr.stroke_preserve(); col(cr, AMARILLO); cr.set_line_width(10); cr.stroke()
        suave(cr, [(gx - 88, gy + 24), (gx - 60, gy + 120), (gx + 30, gy + 160), (gx + 76, gy + 100), (gx + 88, gy + 24), (gx, gy + 54)]); col(cr, BLANCO, .45); cr.fill_preserve(); col(cr, INK); cr.set_line_width(6); cr.stroke()
    rotulo(cr, "EL ECO", 640, 290, 124, "simulacro", .03, (lt - 1.2) / .35)

@e_
def cuando(cr, t, lt, d):
    """De puntillas: dumi le quita el despertador al agujero, que ronca; un ojo se entreabre y se vuelve a cerrar."""
    m = 1.0 < lt < 1.7
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 950):
        capa(cr, espacio, (20, 14, 100), (90, 40, 180), (200, 90, 190), 51)
        cama(cr, 690, 940, 560); agujero(cr, 690, 810, 200, "duda", t, (-1, .4), .15, dormido=not m, un_ojo=m); manta(cr, 690, 1010, 560, t)
        zetas(cr, 850, 620, t, .8) if not m else None
        x = lerp(340, 230, ease(lt / d)); f = lt * 7 if not m else 0
        dumi(cr, x, 1470, 1.0, "picaro" if not m else "panico", (.8, -.4), t, pi=(-50 + 30 * math.sin(f), -20 * max(0, math.cos(f))), pd=(50 - 30 * math.sin(f), -20 * max(0, -math.cos(f))), mi=(-80, -300), md=(110, -300), gi="agarra", gd="agarra", incl=-.05)
        desp(cr, x + 20, 1170, .62, t, suena=False)
    texto(cr, "¿?", 230, 640, 170, "simulacro", AMARILLO, giro=.08 * math.sin(lt * 4)) if lt > .5 else None

@e_
def final(cr, t, lt, d):
    """dumi duerme en su saco dentro de la tienda; suena el despertador y el agujero negro asoma por la puerta. Enlaza con el gancho."""
    s = lt > d * .27
    with camara(cr, 1.03 + .06 * ease(lt / d), 540, 1000, .012 * math.sin(lt * 45) * s):
        capa(cr, tienda_dentro, 1260, dx=-6 * lt)
        k = ramp(lt, d * .3, d * .3 + .5)
        if k > 0: cr.save(); poli(cr, [(540, 336), (214, 1260), (866, 1260)]); cr.clip(); agujero(cr, 560, 1290 - 350 * k, 170, "picaro", t, (-.2, .7), .8); cr.restore()
        with en(cr, 400, 1450, 1.0, -.04):
            sombra(cr, 60, 60, 420); caja(cr, -270, -150, 260, 160, 60); vol(cr, BLANCO, 9)
            cr.save(); cr.rectangle(-900, -1200, 1800, 1230); cr.clip()
            with en(cr, -130, -30, .95, -.25 if not s else 0): dumi(cr, 0, 330 + (0 if not s else -60), 1, "feliz" if not s else "panico", (.6, -.6), t, sombra_=False, mi=(-100, -200), md=(100, -200), pi=(-40, -120), pd=(40, -120), cad=(0, -215))
            cr.restore()
            suave(cr, [(-250, 90), (-240, -10), (-60, -30), (200, -70 - 8 * math.sin(lt * 2)), (420, -40), (450, 60), (300, 110), (0, 120)]); vol(cr, (60, 170, 230), 12); [linea(cr, [(-120 + i * 130, -14 - 6 * i), (-110 + i * 130, 108)], 7, osc((60, 170, 230), .35)) for i in range(4)]
        zetas(cr, 420, 1080, t, .7) if not s else None
        desp(cr, 890, 1330, .95, t, suena=s)
