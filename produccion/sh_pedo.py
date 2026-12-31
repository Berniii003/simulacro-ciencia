"""Short C12 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si te aguantas un pedo? Estilo VIVO (ESTILO.md) con el rey.
El gas es una nubecita verde con cara que vive en la ventana de la barriga; la salida, una puerta con candado. Suegros y alubias → Roma y Claudio →
experimento de 2001 (Serra, Azpiroz y Malagelada) → el giro: no molesta el gas, molesta la puerta cerrada → aliento, sueño y más alubias."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES
from sh_casco import glob, pulmones

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C12_pedo"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C12_pedo_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI TE AGUANTAS UN PEDO?"
ACCENT = ("AGUANTAS", "PEDO?")
ROOT = 52.0
SFX = {"apretar": "hit", "roma": "whoosh", "claudio": "whoosh", "ciencia": "whoosh", "diez": "hit", "lata": "whoosh", "barriga": "hit", "freno": "boom", "nada": "whoosh", "puerta": "boom", "boca": "hit", "sangre": "whoosh", "olor": "whoosh", "dormido": "whoosh", "final": "hit"}
VIVO = True; ENDY = 318
GAS = (150, 214, 60); GAZUL = (120, 214, 250); TRIPA = (255, 128, 150); PARED = (250, 176, 70); TOGA = (255, 250, 236); PURP = (130, 40, 150)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"]); return acabado(su)
    globals()["sc_" + fn.__name__.rstrip("_")] = sc; return sc

# ---------- piezas ----------
def gas(cr, x, y, r, t=0.0, expr="picaro", mira=(0, 0), c=GAS, g=0.0, letra=None, patas=False):
    """La nubecita de gas. letra = fórmula en la frente. patas = anda de puntillas."""
    with en(cr, x, y, r / 100, g):
        if patas: [(linea(cr, [(q, 60), (q + 16 * math.sin(t * 12 + q), 128)], 20), elipse(cr, q + 10 + 16 * math.sin(t * 12 + q), 132, 26, 13), vol(cr, osc(c, .3), 7)) for q in (-34, 34)]
        B = [(76 * math.cos(a), 66 * math.sin(a), 46 + 6 * math.sin(t * 4 + i * 1.7)) for i, a in enumerate([TAU * k / 8 + .2 for k in range(8)])] + [(0, 0, 82)]
        for a, b, q in B: elipse(cr, a, b, q + 10, q + 10); plano(cr, INK)
        for a, b, q in B: elipse(cr, a, b, q, q); plano(cr, osc(c, .24))
        for a, b, q in B: elipse(cr, a - 7, b - 9, q * .9, q * .9); plano(cr, c)
        for a, b in ((-56, -62), (6, -86), (-88, -8)): elipse(cr, a, b, 24, 15); plano(cr, cla(c, .65), 0, .85)
        if letra: texto(cr, letra, 0, -62, 54, "cuerpo", BLANCO, borde=12, fondo=.05)
        ojos(cr, 0, -14, 30, expr, mira, t, c); boca(cr, 0, 40, 28, expr, t)
def panza(k, t, expr="picaro", c=(250, 250, 255), aro=(255, 200, 20), mira=(0, 0), n=1, cg=GAS, apr=0.0):
    """Para delante=: barriga hinchada (k 0–1) con ventana y el gas dentro, apretado contra el cristal. n = nubes de más."""
    def f(cr):
        b = 1 + .025 * math.sin(t * 9); rx, ry = (92 + 92 * k) * b, (92 + 74 * k) / b; y = -296
        elipse(cr, 6, y, rx, ry); vol(cr, c, 9, som=.3); q = 58 + 66 * k; qy = 58 + 56 * k
        elipse(cr, 8, y, q + 13, qy + 13); vol(cr, aro, 8); elipse(cr, 8, y, q, qy); vol(cr, (110, 20, 56), 6, brillo=False); cr.save(); elipse(cr, 8, y, q - 3, qy - 3); cr.clip()
        for i in range(n - 1): a = 2.4 + i * 1.9; gas(cr, 8 + q * .62 * math.cos(a), y + qy * .58 * math.sin(a), q * .44, t + i, "feliz" if expr == "feliz" else "picaro", (0, 0), cg)
        z = apr * 7 * math.sin(t * 26); gas(cr, 8 + z, y + 6, q * (.74 if n > 1 else .8), t, expr, mira, cg); cr.restore(); cr.new_path(); cr.arc(8, y, q * .84, TAU * .55, TAU * .68); col(cr, BLANCO, .85); cr.set_line_width(9); cr.stroke()
    return f
def suegra(cr, x, y, e, expr, mira, t, **k):
    d = dict(peinado="moño", pelo=(150, 120, 190), ropa=(150, 60, 190), gafas=True, pant=(80, 50, 120)); d.update(k); persona(cr, x, y, e, expr, mira, t, **d)
def suegro(cr, x, y, e, expr, mira, t, **k):
    d = dict(peinado="calvo", pelo=(120, 110, 120), bigote=True, ropa=(40, 150, 110), pant=(70, 60, 90)); d.update(k); persona(cr, x, y, e, expr, mira, t, **d)
def alubias(cr, x, y, e=1.0, n=9, t=0.0, plato=True):
    """Plato hondo con un monte de alubias."""
    with en(cr, x, y, e):
        if plato: elipse(cr, 0, 6, 150, 34); vol(cr, BLANCO, 8)
        g = np.random.default_rng(3); f = 0
        while n > 0:
            m = min(n, max(1, 6 - f))
            for i in range(m):
                with en(cr, (i - (m - 1) / 2) * 42 + g.uniform(-5, 5), -8 - 30 * f, 1, g.uniform(-.6, .6)): elipse(cr, 0, 0, 27, 18); vol(cr, (176, 50, 50) if (i + f) % 3 else (206, 80, 60), 5)
            n -= m; f += 1
        if plato: cr.move_to(-150, 6); cr.curve_to(-120, 86, 120, 86, 150, 6); cr.curve_to(110, 40, -110, 40, -150, 6); cr.close_path(); vol(cr, BLANCO, 8)
def mesa(cr, x0, x1, y, t=0.0, cosas=True, alto=700):
    """Mesa con mantel de cuadros que cae hasta el suelo."""
    caja(cr, x0 + 14, y, x1 - x0 - 28, alto, 6); vol(cr, (255, 244, 236), 11, som=.2, d=.04); cr.save(); caja(cr, x0 + 18, y + 4, x1 - x0 - 36, alto, 4); cr.clip()
    [(cr.rectangle(q, y, 40, alto), plano(cr, ROJO, 0, .28)) for q in range(int(x0), int(x1), 80)]; [(cr.rectangle(x0, y + 20 + q, x1 - x0, 40), plano(cr, ROJO, 0, .28)) for q in range(0, alto, 80)]; cr.restore(); cr.new_path()
    caja(cr, x0 - 16, y - 24, x1 - x0 + 32, 50, 20); vol(cr, (255, 250, 244), 10)
def copa(cr, x, y, e=1.0, c=(190, 30, 80)):
    with en(cr, x, y, e): linea(cr, [(0, 0), (0, -60)], 12); elipse(cr, 0, 0, 34, 9); vol(cr, cla(CIELO, .6), 6); cr.move_to(-38, -140); cr.curve_to(-40, -50, 40, -50, 38, -140); cr.close_path(); vol(cr, cla(CIELO, .7), 7); cr.move_to(-33, -110); cr.curve_to(-32, -62, 32, -62, 33, -110); cr.close_path(); plano(cr, c)
def pavo(cr, x, y, e=1.0):
    with en(cr, x, y, e):
        elipse(cr, 0, 0, 190, 34); vol(cr, METAL, 8); [(elipse(cr, q, -8, 34, 22), vol(cr, VERDE, 6)) for q in (-140, -80, 80, 140)]; suave(cr, [(-130, -10), (-120, -110), (0, -150), (120, -110), (130, -10)]); vol(cr, (214, 120, 44), 10)
        for sg in (-1, 1): linea(cr, [(sg * 110, -60), (sg * 176, -120)], 34); linea(cr, [(sg * 110, -60), (sg * 176, -120)], 18, BLANCO); suave(cr, [(sg * 60, -30), (sg * 70, -110), (sg * 130, -96), (sg * 126, -30)]); vol(cr, (230, 140, 56), 8)
def familia(cr, t, lt, ex="duda", mira=(.7, .1), y=1130, dy=0):
    """Fondo de la comida: suegros detrás de la mesa."""
    suegra(cr, 190, y + 330 + dy, .92, ex, mira, lt, mi=(-120, -250), md=(120, -262), sombra_=False); suegro(cr, 470, y + 330 + dy, .95, ex, (mira[0] * .8, mira[1]), lt + .7, mi=(-120, -262), md=(120, -262), sombra_=False)
    mesa(cr, -120, 690, y, alto=330); alubias(cr, 330, y - 34, .8, 12); copa(cr, 40, y - 14, .9); copa(cr, 590, y - 14, .9)
def laurel(cr, x, y, e, t=0.0, c=(250, 200, 40)):
    """Corona de laurel, centrada en la frente."""
    with en(cr, x, y, e):
        for sg in (-1, 1):
            for i in range(6):
                a = -1.42 + i * .27; X, Y = sg * 114 * math.cos(a), 106 * math.sin(a) + 6
                with en(cr, X, Y, 1, sg * (a + 1.1)): elipse(cr, 0, 0, 34, 15); vol(cr, c, 6)
def romano(cr, x, y, e, expr, mira, t, banda=ROJO, lau=False, k=None, eg="picaro", **kw):
    """Persona con toga blanca y banda; k = barriga hinchada."""
    def dl(cr):
        if k is not None: panza(k, t, eg, TOGA, METAL, apr=1)(cr)
        else: poli(cr, [(-70, -412), (-20, -418), (84, -200), (40, -186)]); vol(cr, banda, 8)
    d = dict(ropa=TOGA, falda=TOGA, pant=PIEL, zap=(150, 90, 50), pelo=(90, 60, 50), delante=dl); d.update(kw); persona(cr, x, y, e, expr, mira, t, **d)
    if lau: laurel(cr, x + e * (kw.get("cc", (0, 0))[0]), y - e * 545, e)
def cientifica(cr, x, y, e, expr, mira, t, **k):
    d = dict(ropa=BLANCO, pant=(60, 90, 150), gafas=True, peinado="largo", pelo=(150, 60, 40), guante=PIEL); d.update(k); persona(cr, x, y, e, expr, mira, t, **d)
def tripa(cr, p, t, w=150, expr=None, ci=None, mira=(0, 0), r=54, c=TRIPA):
    """Intestino: tubo rosa gordo por los puntos p con anillos y cara."""
    for z, cc in ((w + 24, INK), (w, osc(c, .2)), (w * .78, c)): linea(cr, p, z, cc, 1, True)
    linea(cr, [(x - w * .2, y - w * .22) for x, y in p], w * .12, cla(c, .7), .8, True)
    if expr: x, y = ci; ojos(cr, x, y, r, expr, mira, t, c); boca(cr, x, y + r * 1.8, r * .8, expr, t)
def candado(cr, x, y, e=1.0, g=0.0, expr="enfado", t=0.0):
    with en(cr, x, y, e, g):
        for z, cc in ((52, INK), (30, METAL)): cr.new_path(); cr.arc(0, -60, 62, TAU / 2, 0); cr.line_to(62, 0); cr.move_to(-62, -60); cr.line_to(-62, 0); col(cr, cc); cr.set_line_width(z); cr.stroke()
        caja(cr, -100, -30, 200, 170, 30); vol(cr, AMARILLO, 11); ojos(cr, 0, 34, 28, expr, (0, 0), t, AMARILLO); boca(cr, 0, 88, 28, expr, t)
def prohibido(cr, x, y, e=1.0, g=0.0, t=0.0):
    """Señal de prohibido con una nube de gas."""
    with en(cr, x, y, e, g):
        elipse(cr, 0, 0, 168, 168); vol(cr, ROJO, 11); elipse(cr, 0, 0, 128, 128); vol(cr, BLANCO, 7, som=.12); gas(cr, 0, 4, 72, t, "susto"); linea(cr, [(-94, -94), (94, 94)], 46); linea(cr, [(-94, -94), (94, 94)], 30, ROJO)
def lata(cr, x, y, e, t, expr="feliz", mira=(0, 0), g=0.0):
    with en(cr, x, y, e, g):
        caja(cr, -112, -400, 224, 400, 40); vol(cr, ROJO, 12); elipse(cr, 0, -392, 100, 26); vol(cr, METAL, 9); elipse(cr, 6, -396, 34, 9); vol(cr, cla(METAL, .5), 6); suave(cr, [(-108, -120), (0, -170), (108, -120), (108, -60), (0, -110), (-108, -60)]); plano(cr, BLANCO); ojos(cr, 0, -270, 40, expr, mira, t, ROJO); boca(cr, 0, -196, 36, expr, t); texto(cr, "330 ML", 0, -34, 54, "cuerpo", BLANCO, fondo=.05)

# ---------- escenas ----------
@e2
def mesa_(cr, t, lt, d):
    """Gancho: el rey en primer plano, con la barriga a punto de estallar y una nube verde riéndose dentro."""
    k = .55 + .45 * ease(lt / d); z = math.sin(lt * 30)
    with camara(cr, 1.08 + .12 * ease(lt / d), 680, 1080, .008 * z):
        capa(cr, comedor, 1230, PARED); familia(cr, t, lt, "duda" if lt > 1 else "normal")
        rey(cr, 740 + 3 * z, 1455, 1.16, "susto" if lt < .7 else "panico", (-.7, -.1), lt, incl=.03 * math.sin(lt * 5), pi=(34, 0), pd=(-30, 0), mi=(-172, -262), md=(182, -262), gi="agarra", gd="agarra", delante=panza(k, lt, "picaro", mira=(0, -.4), apr=1))
        gotas(cr, 744, 720, lt + .3, 4, 1.15); tiembla(cr, 744, 1110, 250, -.5, .5, 2, AMARILLO); tiembla(cr, 744, 1110, 250, TAU / 2 - .5, TAU / 2 + .5, 2, AMARILLO)
@e2
def apretar(cr, t, lt, d):
    c = d * .45
    if lt < c:                                                                 # los suegros, clavados en ti
        with camara(cr, 1.06 + .16 * ease(lt / c), 520, 800):
            capa(cr, comedor, 1230, PARED, dx=30); suegra(cr, 300, 1560, 1.5, "duda", (.2, .3), lt, mi=(-140, -230), md=(150, -330), gd="agarra", ad=-1.4, sombra_=False); suegro(cr, 780, 1570, 1.5, "enfado", (-.2, .3), lt, mi=(-140, -230), md=(140, -240), sombra_=False)
            with en(cr, 528, 1050, 1.5, .1 + .02 * math.sin(lt * 3)): linea(cr, [(0, 60), (0, -90)], 22); linea(cr, [(0, 60), (0, -90)], 10, METAL); elipse(cr, 0, -116, 30, 42); vol(cr, METAL, 7)
            mesa(cr, -120, 1200, 1290); pavo(cr, 540, 1262, 1.0)
        bocadillo(cr, "…", 540, 330, 130, (lt - .3) / .25, (-120, 130))
    else:                                                                      # y tú, cruzando las piernas bajo la mesa
        u = lt - c; z = math.sin(u * 34)
        with camara(cr, 1.1 + .16 * ease(u / (d - c)), 540, 1060, .012 * z):
            capa(cr, comedor, 1230, (90, 90, 220)); rayos(cr, 540, 1080, AMARILLO, .2, 14, u * .3)
            rey(cr, 540 + 4 * z, 1470, 1.34, "panico", (.5 * math.sin(u * 6), .2), lt, incl=.02 * z, pi=(46, 0), pd=(-44, 0), mi=(-190, -270), md=(200, -270), gi="puño", gd="puño", cc=(3 * z, 0), delante=panza(.75 + .12 * math.sin(u * 9), lt, "chulo", mira=(.6 * math.sin(u * 5), 0), apr=1))
            gotas(cr, 540, 640, u + .3, 6, 1.5)
@e2
def roma(cr, t, lt, d):
    """Banquete romano: el hombre de la toga aguanta, y el rey le abanica."""
    k = ease(lt / (d * .85)); z = math.sin(lt * 32) * k
    with camara(cr, 1.05 + .1 * ease(lt / d), 560, 1020):
        capa(cr, triclinio, 1230)
        romano(cr, 960, 1330, .8, "duda" if k > .4 else "feliz", (-.7, 0), lt, (60, 110, 200), peinado="moño", pelo=(70, 40, 40), mi=(-150, -330), md=(110, -260), gi="agarra"); copa(cr, 828, 1062, .8)
        romano(cr, 610 + 4 * z, 1440, 1.18, "normal" if k < .25 else "susto" if k < .6 else "panico", (.3, .2), lt, lau=True, k=.25 + .75 * k, eg="picaro", pi=(30, 0), pd=(-26, 0), mi=(-172, -262), md=(182, -262), gi="agarra", gd="agarra"); gotas(cr, 610, 730, lt + .3, 4, 1.2)
        a = .25 * math.sin(lt * 8); rey(cr, 200, 1470, .9, "feliz" if k < .5 else "susto", (.8, -.2), lt, organo="susto", mi=(-140, -230), md=(150, -430), gd="agarra", ad=-.8)
        with en(cr, 345, 1072, .85, .02 + a): linea(cr, [(0, 20), (0, -150)], 24); linea(cr, [(0, 20), (0, -150)], 11, MADERA); suave(cr, [(-30, -120), (-110, -220), (-70, -350), (0, -390), (70, -350), (110, -220), (30, -120)]); vol(cr, (60, 180, 120), 10); [linea(cr, [(0, -130), (q, -330)], 6, osc(VERDE, .3), .8) for q in (-50, 0, 50)]
        for i, x in enumerate((60, 1010)): alubias(cr, x, 1600 + 10 * i, 1.0, 9)
    rotulo(cr, "ROMA", 540, 290, 150, "cuerpo", -.03, (lt - .5) / .3)
@e2
def claudio(cr, t, lt, d):
    """El emperador en su trono piensa en un permiso con sello."""
    k = ease((lt - .5) / .6)
    with camara(cr, 1.05 + .08 * ease(lt / d), 560, 960):
        capa(cr, triclinio, 1230, dx=-60); rayos(cr, 640, 900, (255, 230, 120), .16, 14, lt * .2)
        caja(cr, 420, 1290, 520, 160, 14); vol(cr, (250, 240, 226), 12); caja(cr, 490, 800, 380, 520, 60); vol(cr, (250, 190, 40), 13); caja(cr, 526, 840, 308, 440, 40); vol(cr, (190, 30, 60), 9)
        romano(cr, 680, 1330, 1.05, "duda" if lt < d * .5 else "feliz", (-.3, -.8), lt, PURP, True, ropa=PURP, falda=PURP, pelo=(170, 160, 170), delante=lambda c_: (poli(c_, [(-70, -412), (-20, -418), (84, -200), (40, -186)]), vol(c_, AMARILLO, 8)), mi=(-120, -250), md=(196, -450), gd="señala", ad=-1.4, codos=(1, 1))
        rey(cr, 210, 1470, .92, "susto" if lt < d * .5 else "feliz", (.7, -.5), lt, mi=(-150, -240 - 200 * k), md=(150, -240 - 200 * k), codos=(-1, 1), delante=panza(.45, lt, "feliz", mira=(.5, -.5)))
        if k > 0:                                                              # pensamiento: el permiso
            [(elipse(cr, x, y, r, r * .85), vol(cr, BLANCO, 8, som=.12)) for x, y, r in ((560, 700, 18), (510, 650, 28))]
            with en(cr, 330, 520 + 8 * math.sin(lt * 2), rebote(k), -.05): caja(cr, -190, -150, 380, 300, 110); vol(cr, BLANCO, 11, som=.12); caja(cr, -110, -112, 220, 226, 10); vol(cr, (255, 226, 160), 9); [(caja(cr, -130, q, 260, 30, 15), vol(cr, (230, 180, 110), 7)) for q in (-126, 98)]; gas(cr, 0, -30, 50, lt, "feliz"); linea(cr, [(-36, 62), (-8, 86), (44, 36)], 26); linea(cr, [(-36, 62), (-8, 86), (44, 36)], 13, VERDE)
    rotulo(cr, "CLAUDIO", 700, 270, 128, "cuerpo", .03, (lt - .2) / .3, maxw=600)
@e2
def ciencia(cr, t, lt, d):
    """Una científica mira con lupa a la nube, que posa dentro de un tarro."""
    b = 10 * math.sin(lt * 5)
    with camara(cr, 1.06 + .1 * ease(lt / d), 600, 980):
        capa(cr, sala_gas, 1230); sombra(cr, 640, 1440, 330)
        caja(cr, 420, 1210, 440, 240, 16); vol(cr, (70, 180, 190), 12); caja(cr, 390, 1180, 500, 50, 20); vol(cr, BLANCO, 10)
        gas(cr, 640 + b, 960, 126, lt, "chulo" if lt < d * .5 else "susto", (.8, -.1)); caja(cr, 440, 740, 400, 440, 90); col(cr, (190, 240, 255), .3); cr.fill_preserve(); col(cr, INK); cr.set_line_width(12); cr.stroke(); linea(cr, [(480, 840), (480, 1080)], 18, BLANCO, .85); caja(cr, 470, 690, 340, 70, 20); vol(cr, (250, 150, 50), 11)
        with en(cr, 740, 975, 1, -.9 + .05 * math.sin(lt * 4)): linea(cr, [(0, 80), (0, 160)], 34); linea(cr, [(0, 80), (0, 160)], 18, MADERA); elipse(cr, 0, 0, 86, 86); col(cr, BLANCO, .3); cr.fill_preserve(); col(cr, INK); cr.set_line_width(30); cr.stroke_preserve(); col(cr, AMARILLO); cr.set_line_width(14); cr.stroke()
        cientifica(cr, 940, 1490, 1.12, "duda", (-.8, 0), lt, mi=(-72, -366), md=(130, -250), gi="agarra", ai=-2.4)
        rey(cr, 210, 1480, 1.0, "duda", (.8, -.2), lt, organo="susto", mi=(-140, -240), md=(176, -400), gd="señala", ad=-.3, codos=(1, 1))
    rotulo(cr, "¿PELIGRO?", 540, 290, 138, "cuerpo", -.03, (lt - .3) / .3, maxw=800)
@e2
def diez(cr, t, lt, d):
    c = d * .55
    if lt < c:                                                                 # la manguera
        k = ease(lt / (c * .9))
        with camara(cr, 1.05 + .08 * k, 560, 1020):
            capa(cr, sala_gas, 1230, (60, 180, 190)); P = [(230, 930), (330, 760), (460, 900), (430, 1150), (610, 1130)]
            sombra(cr, 200, 1450, 190); caja(cr, 90, 960, 230, 500, 100); vol(cr, VERDE, 13); caja(cr, 90, 1160, 230, 110, 2); plano(cr, BLANCO, 8); texto(cr, "GAS", 205, 1216, 84, "cuerpo", (40, 120, 50), borde=0, fondo=0); caja(cr, 176, 900, 60, 70, 10); vol(cr, METAL, 9); elipse(cr, 205, 1060, 44, 44); vol(cr, BLANCO, 8); a = -2.4 + 3 * k; linea(cr, [(205, 1060), (205 + 30 * math.cos(a), 1060 + 30 * math.sin(a))], 9, ROJO)
            rey(cr, 690, 1460, 1.2, "normal" if k < .3 else "susto" if k < .7 else "panico", (-.6, .3), lt, incl=.02 * math.sin(lt * 20), mi=(-170, -440), md=(170, -440), codos=(-1, 1), delante=panza(.1 + .8 * k, lt, "feliz", mira=(-.6, 0)))
            for z, cc in ((44, INK), (26, (255, 210, 60))): linea(cr, P, z, cc, 1, True)
            f = (lt * 1.6) % 1; q = P[0] if f < .1 else (lerp(330, 460, f), lerp(800, 1000, f)); elipse(cr, q[0], q[1], 30, 30); vol(cr, GAS, 7); elipse(cr, 612, 1130, 22, 34); vol(cr, METAL, 8)
        rotulo(cr, "EXPERIMENTO", 540, 290, 126, "cuerpo", .03, (lt - .2) / .3, maxw=860)
    else:                                                                      # los diez, prohibido soltar
        u = lt - c; z = math.sin(u * 30)
        with camara(cr, 1.05 + .08 * ease(u / (d - c)), 540, 1000):
            capa(cr, sala_gas, 1230, (60, 180, 190), dx=40)
            CC = ((255, 120, 60), (60, 140, 240), (240, 70, 120), (250, 200, 40), (90, 190, 90)); PE = ((90, 50, 40), (40, 34, 50), (220, 160, 60), (150, 60, 40), (110, 110, 120))
            for i in range(10):
                f, j = divmod(i, 5); x, y = 120 + 210 * j, 1200 + 260 * f
                if i == 7: rey(cr, x + 2 * z, y, .62, "panico", (0, -.8), lt, pi=(26, 0), pd=(-22, 0), mi=(-160, -262), md=(168, -262), delante=panza(.8, lt, "picaro", apr=1))
                else: persona(cr, x + 2 * z * (-1) ** i, y, .62, ("susto", "panico", "enfado")[i % 3], (0, -.7), lt + i, PIEL if i % 3 else (190, 120, 80), PE[(i * 2) % 5], ("corto", "largo", "rizos", "moño")[i % 4], CC[i % 5], pi=(26, 0), pd=(-22, 0), mi=(-160, -262), md=(168, -262), delante=panza(.6 + .04 * (i % 4), lt + i, "picaro", CC[i % 5], METAL, apr=1))
            prohibido(cr, 540, 520, 1.15 * rebote(u / .3), .04 * math.sin(u * 7), lt)
@e2
def lata_(cr, t, lt, d):
    """El gas en un vaso medidor, comparado con una lata: gana el gas."""
    k = ease((lt - .4) / (d * .55)); h = 480 * k
    with camara(cr, 1.05 + .09 * ease(lt / d), 540, 980):
        capa(cr, sala_gas, 1230, (250, 120, 120)); caja(cr, -80, 1290, 1240, 60, 18); vol(cr, BLANCO, 11); caja(cr, -60, 1346, 1200, 700, 8); vol(cr, (70, 120, 210), 11, d=.04)
        lata(cr, 300, 1292, 1.0, lt, "chulo" if k < .7 else "susto", (.8, -.4 if k > .7 else 0)); cr.save(); caja(cr, 520, 760, 280, 530, 30); cr.clip(); cr.rectangle(500, 1290 - h, 320, h + 10); plano(cr, mez(GAS, BLANCO, .25)); halo(cr, 660, 1290 - h * .5, 240, BLANCO, .5)
        [gas(cr, 660 + 60 * (-1) ** i * (.7 if i else 0), 1230 - 118 * i + 6 * math.sin(lt * 5 + i), 70, lt + i, ("feliz", "picaro", "chulo", "feliz")[i], (-.6, 0)) for i in range(4) if h > 118 * i + 40]; cr.restore(); cr.new_path()
        caja(cr, 520, 760, 280, 530, 30); col(cr, (200, 240, 255), .22); cr.fill_preserve(); col(cr, INK); cr.set_line_width(13); cr.stroke(); [linea(cr, [(740, 1200 - 90 * i), (790, 1200 - 90 * i)], 9) for i in range(5)]; linea(cr, [(550, 850), (550, 1180)], 16, BLANCO, .8)
        cr.set_dash([26, 20]); linea(cr, [(170, 892), (830, 892)], 11, ROJO); cr.set_dash([])
        rey(cr, 940, 1560, .98, "duda" if k < .6 else "susto", (-.8, -.3), lt, organo="susto", mi=(-190, -410 + 8 * math.sin(lt * 7)), md=(130, -240), gi="señala", ai=TAU / 2 + .15, codos=(-1, -1), sombra_=False)
        elipse(cr, 890, 590, 104, 104); vol(cr, ROJO, 10); elipse(cr, 890, 590, 88, 88); vol(cr, BLANCO, 7, som=.12); a = -TAU / 4 + 2 * TAU * ease(lt / (d * .6)); linea(cr, [(890, 590), (890 + 62 * math.cos(a), 590 + 62 * math.sin(a))], 11); linea(cr, [(890, 590), (890 + 42 * math.cos(a / 12 + .6), 590 + 42 * math.sin(a / 12 + .6))], 14); elipse(cr, 890, 590, 10, 10); plano(cr, ROJO)
    rotulo(cr, "407 ML", 470, 300, 150, "cuerpo", -.03, (lt - d * .5) / .3)
@e2
def barriga(cr, t, lt, d):
    """La cinta métrica alrededor de la barriga: seis milímetros."""
    k = ease(lt / (d * .5)); z = math.sin(lt * 26)
    with camara(cr, 1.08 + .14 * ease(lt / d), 560, 1060):
        capa(cr, sala_gas, 1230, (240, 150, 60)); rayos(cr, 580, 1080, BLANCO, .14, 14, lt * .2)
        rey(cr, 590 + 2 * z, 1470, 1.22, "duda" if lt < d * .5 else "asco", (-.4, .5), lt, incl=.03 * math.sin(lt * 3), mi=(-170, -470), md=(170, -470), codos=(-1, 1), delante=panza(.8 + .1 * k, lt, "chulo", mira=(-.5, .1), apr=.6))
        y = 1108; w = 232
        for zz, cc in ((62, INK), (44, AMARILLO)): linea(cr, [(590 - w, y - 6), (590 - 120, y + 74), (590 + 130, y + 74), (590 + w, y - 6)], zz, cc, 1, True)
        for i in range(17): f = (i + .5) / 17; X = lerp(590 - w * .92, 590 + w * .92, f); Y = y + 4 + 210 * f * (1 - f); linea(cr, [(X, Y - 16), (X, Y + (2 if i % 2 else 10))], 6)
        cientifica(cr, 170, 1500, .98, "susto" if lt > d * .5 else "duda", (.9, 0), lt, mi=(-120, -240), md=(176, -430 + 4 * z), gd="agarra", ad=0)
    rotulo(cr, "+6 MM", 560, 290, 160, "cuerpo", .03, (lt - d * .3) / .3)
@e2
def freno(cr, t, lt, d):
    """El rey tira de una palanca y el intestino, un tren rosa, se queda dormido."""
    k = ease((lt - d * .35) / .5); f = lt * 6 * (1 - k)
    with camara(cr, 1.06 + .08 * ease(lt / d), 540, 960, .01 * math.sin(lt * 40) * (.2 < k < .9)):
        capa(cr, dentro_cuerpo, (90, 80, 220)); on = 26 * (1 - k)
        P = [(-120, 640 + on * math.sin(f)), (300, 560 + on * math.sin(f + 1)), (840, 590 + on * math.sin(f + 2)), (960, 800), (620, 880 + on * math.sin(f + 3)), (220, 900 + on * math.sin(f + 4)), (140, 1110), (500, 1190 + on * math.sin(f + 5)), (1220, 1150)]
        tripa(cr, P, lt, 178, "feliz" if k < .2 else "agotado", (500, 588 + on * math.sin(f + 1)), (.2, .7), 50)
        for i in range(3): x, y = ((820, 610), (930, 800), (860, 1180))[i]; gas(cr, x, y + on * math.sin(f + i), 56, lt + i, "feliz" if k < .5 else "duda")
        if k > .6: [texto(cr, "Z", 640 + 120 * q + 12 * math.sin(q * 9), 560 - 110 * q, 50 + 40 * q, "cuerpo", BLANCO, fondo=.08) for q in [((lt * .5 + i / 3) % 1) for i in range(3)]]
        a = lerp(-.7, .55, k); caja(cr, 640, 1400, 260, 90, 20); vol(cr, METAL, 12)                       # palanca
        with en(cr, 770, 1410, 1, a): linea(cr, [(0, 0), (0, -290)], 46); linea(cr, [(0, 0), (0, -290)], 26, METAL); elipse(cr, 0, -300, 50, 50); vol(cr, ROJO, 10)
        hx, hy = 770 + 250 * math.sin(a), 1410 - 250 * math.cos(a); ex = 1.0; rx = 420 + 90 * k
        rey(cr, rx, 1500, ex, "enfado" if k < .8 else "chulo", (.5, -.3), lt, incl=lerp(.18, -.05, k), mi=(hx - rx - 20, hy - 1500 + 20), md=(hx - rx, hy - 1500), gi="agarra", gd="agarra", codos=(1, 1))
    rotulo(cr, "FRENADO", 540, 290, 146, "cuerpo", -.03, (lt - d * .45) / .3)
@e2
def nada(cr, t, lt, d):
    """Pantalla partida: el que aprieta sufre; el del intestino frenado, con más gas, tan tranquilo."""
    z = math.sin(lt * 32); u = ease(lt / .35)
    cr.save(); cr.rectangle(-10, 0, 550, H); cr.clip()
    with camara(cr, 1.08 + .05 * ease(lt / d), 270, 1040, .01 * z):
        with en(cr, -270, 0): capa(cr, sala_gas, 1230, (230, 60, 70))
        persona(cr, 270 + 4 * z, 1430, 1.0, "panico", (.5, .1), lt, ropa=(255, 150, 50), pi=(30, 0), pd=(-26, 0), mi=(-172, -262), md=(182, -262), gi="puño", gd="puño", delante=panza(.72, lt, "chulo", (255, 150, 50), METAL, apr=1)); gotas(cr, 270, 830, lt + .3, 5, 1.1)
    cr.restore(); cr.save(); cr.rectangle(540, 0, 560, H); cr.clip()
    with camara(cr, 1.08 + .05 * ease(lt / d), 810, 1040):
        with en(cr, 270, 0): capa(cr, playa_tropical, 1230)
        persona(cr, 800, 1430 - 6 * abs(math.sin(lt * 3)), 1.0, "feliz", (0, 0), lt, piel=(190, 120, 80), pelo=(40, 30, 40), peinado="rizos", ropa=(60, 200, 190), gc=.08 * math.sin(lt * 3), mi=(-150, -200), md=(170, -400), gd="agarra", ad=-1.2, delante=panza(1.0, lt, "feliz", (60, 200, 190), METAL, n=3)); 
        with en(cr, 978, 1010, 1, .08 * math.sin(lt * 3)): elipse(cr, 0, 0, 62, 62); vol(cr, (150, 90, 50), 9); elipse(cr, 0, -34, 48, 16); vol(cr, BLANCO, 6); linea(cr, [(10, -34), (40, -130)], 16); linea(cr, [(10, -34), (40, -130)], 8, ROSA)
    cr.restore(); linea(cr, [(540, -20), (540, H + 20)], 30, BLANCO); linea(cr, [(525, -20), (525, H)], 7); linea(cr, [(555, -20), (555, H)], 7)
    rotulo(cr, "APRIETA", 270, 440, 92, "cuerpo", -.04, (lt - .1) / .3, maxw=400); rotulo(cr, "NO APRIETA", 810, 440, 92, "cuerpo", .04, (lt - d * .4) / .3, maxw=410)
    texto(cr, "407 ML", 270, 580, 70, "cuerpo", BLANCO); texto(cr, "558 ML", 810, 580, 84, "cuerpo", BLANCO) if lt > d * .4 else None
@e2
def puerta(cr, t, lt, d):
    """Las nubes embisten la puerta con candado y el rey la sujeta por el otro lado."""
    b = max(0, math.sin(lt * 7)) ** 6; ok = lt > d * .5
    with camara(cr, 1.05 + .12 * ease(lt / d), 560, 1000, .014 * b):
        capa(cr, dentro_cuerpo, (236, 90, 100)); cr.rectangle(-W, 1400, 3 * W, 900); vol(cr, (190, 50, 90), 12, som=0)
        for i, (x, y, r) in enumerate(((90, 860, 100), (270, 760, 92), (70, 1080, 104), (300, 1240, 120), (90, 1310, 100), (260, 1010, 130))): gas(cr, x + 70 * b + 6 * math.sin(lt * 6 + i), y, r, lt + i, "enfado" if i % 2 else "picaro", (.8, 0), g=.1 * b)
        with en(cr, 520 + 24 * b, 1400, 1, .03 * b):                                 # la puerta, de canto grueso
            caja(cr, -90, -760, 190, 760, 20); vol(cr, (176, 96, 50), 14); [linea(cr, [(-84, q), (94, q)], 8, osc(MADERA, .4)) for q in (-600, -420, -240, -90)]; [(caja(cr, -104, q, 218, 54, 10), vol(cr, METAL, 9)) for q in (-690, -160)]; candado(cr, 6, -420, .92, .12 * math.sin(lt * 14), "enfado" if not ok else "panico", lt)
        for a in (-.8, -.3, .2): linea(cr, [(400 + 20 * b, 1000 + 200 * a), (440 + 20 * b, 1000 + 190 * a)], 14, AMARILLO) if b > .3 else None
        rey(cr, 830 + 26 * b, 1460, 1.12, "enfado" if not ok else "panico", (-.7, -.1), lt, organo="panico", incl=-.2, cad=(24, -205), pi=(20, 0), pd=(130, 0), mi=(-222, -440), md=(-206, -290), codos=(1, 1), ai=TAU / 2, ad=TAU / 2); gotas(cr, 790, 760, lt + .2, 4, 1.1)
    rotulo(cr, "¿EL GAS?" if not ok else "¡LA PUERTA!", 540, 290, 138, "cuerpo", .03 if ok else -.03, ((lt - d * .5) if ok else lt - .3) / .3, maxw=860)
@e2
def boca_(cr, t, lt, d):
    """Una nubecita con maleta sale por la boca del rey y saluda; él se tapa."""
    k = ease((lt - d * .3) / (d * .5))
    with camara(cr, 1.08 + .12 * ease(lt / d), 520, 900):
        capa(cr, comedor, 1230, (70, 170, 190), dx=-40); suegra(cr, 900, 1500, 1.05, "duda" if k < .5 else "susto", (-.8, -.2), lt, mi=(-130, -260), md=(130, -250))
        rey(cr, 380, 1520, 1.3, "susto" if k > .02 else "duda", (.7, .3), lt, organo="susto", mi=(-160, -250), md=(150, -250 if k < .6 else -330), delante=panza(.45, lt, "picaro"))
        x, y = lerp(402, 730, k), lerp(940, 640, k * k) + 14 * math.sin(lt * 6) * k
        if k > 0:
            gas(cr, x, y, lerp(20, 88, k), lt, "feliz", (.5, 0), mez(GAS, BLANCO, .35))
            if k > .5:
                with en(cr, x + 110, y + 60, .9, .1 * math.sin(lt * 9)): caja(cr, -54, -30, 108, 80, 14); vol(cr, (190, 100, 50), 9); caja(cr, -20, -52, 40, 26, 8); cr.set_line_width(12); col(cr, INK); cr.stroke(); caja(cr, -54, 0, 108, 14, 2); plano(cr, AMARILLO, 4)
                with en(cr, x - 10, y - 96, .8, -.1): elipse(cr, 0, 16, 74, 15); vol(cr, (60, 60, 150), 7); caja(cr, -44, -52, 88, 66, 22); vol(cr, (60, 60, 150), 8)
    rotulo(cr, "¿POR AQUÍ?" if k < .75 else "UN POCO", 540, 290, 134, "cuerpo", -.03, (lt - .3) / .3 if k < .75 else (lt - d * .3 - d * .4) / .3 + .3, maxw=820)
@e2
def sangre(cr, t, lt, d):
    """Las burbujas suben por la sangre montadas en glóbulos rojos y los pulmones las soplan fuera."""
    k = .5 + .5 * math.sin(lt * 3.2)
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 900):
        capa(cr, dentro_cuerpo, (70, 120, 220)); Q = lambda f: (lerp(120, 560, f) + 190 * math.sin(f * 5.2), lerp(1700, 960, f))
        P = [Q(i / 12) for i in range(-1, 14)]
        for z, cc in ((290, INK), (264, (170, 20, 50)), (214, (230, 50, 70))): linea(cr, P, z, cc, 1, True)
        pulmones(cr, 590, 760, 1.12, lt, "feliz", (0, .5), k)
        for i in range(5):
            f = (lt * .32 + i / 5) % 1; x, y = Q(f); e = 1 - .5 * max(0, f - .8) * 5; glob(cr, x, y, 74 * e, lt + i, ("feliz", "chulo")[i % 2], mira=(.4, -.6), g=.2 * math.sin(lt * 4 + i)); gas(cr, x + 8, y - 88 * e, 42 * e, lt + i, "feliz", (.3, -.6), mez(GAS, BLANCO, .3))
        for i in range(5): f = (lt * .9 + i / 5) % 1; gas(cr, 590 + 240 * f * math.sin(i * 2.1), 300 - 190 * f + 40, 20 + 38 * f, lt + i, "feliz", c=mez(GAS, BLANCO, .4)) if f < .92 else None
        rey(cr, 900, 1500, .84, "susto", (-.7, -.7), lt, mi=(-150, -440), md=(130, -250), gi="señala", ai=-2.4)
@e2
def olor(cr, t, lt, d):
    """El hidrógeno y el metano desfilan transparentes y con flor; la suegra olfatea y nada."""
    c = d * .5
    with camara(cr, 1.05 + .09 * ease(lt / d), 540, 980):
        capa(cr, comedor, 1230, (240, 110, 130)); rayos(cr, 540, 860, BLANCO, .14, 14, lt * .25)
        for i, (x, l, cc) in enumerate(((330, "H2", GAZUL), (740, "CH4", (190, 170, 255)))):
            x = lerp((-200, 1280)[i], x, ease((lt - .15 * i) / .5)); y = 630 + 14 * math.sin(lt * 4 + i * 2); gas(cr, x, y, 140, lt + i, "feliz", (0, 0), cc, .05 * math.sin(lt * 3 + i), l)
            with en(cr, x + 118, y - 126, .8, lt * .8): [(elipse(cr, 34 * math.cos(TAU * q / 6), 34 * math.sin(TAU * q / 6), 24, 24), vol(cr, (ROSA, AMARILLO)[i], 6)) for q in range(6)]; elipse(cr, 0, 0, 20, 20); vol(cr, (NARANJA, ROJO)[i], 6)
        s = 10 * math.sin(lt * 16); suegra(cr, 300, 1530 + s * .3, .92, "duda" if lt < c else "feliz", (.2, -.9), lt, cc=(s * .4, -abs(s)), mi=(-130, -250), md=(130, -250))
        rey(cr, 790, 1540, .92, "picaro" if lt < c else "feliz", (-.6, -.6), lt, mi=(-150, -240), md=(150, -240 if lt < c else -450), gd="abierta", codos=(1, 1), delante=panza(.45, lt, "feliz"))
    rotulo(cr, "SIN OLOR", 540, 290, 146, "cuerpo", -.03, (lt - d * .3) / .3)
@e2
def dormido(cr, t, lt, d):
    """De noche: el rey ronca y las nubes salen de puntillas de debajo de la manta."""
    r = math.sin(lt * 2.4)
    with camara(cr, 1.05 + .1 * ease(lt / d), 520, 1050):
        capa(cr, dormitorio, 1230); sombra(cr, 520, 1470, 560)
        with en(cr, 130, 200, .86):
            caja(cr, -40, 930, 90, 540, 30); vol(cr, (190, 100, 60), 12); caja(cr, 10, 1230, 860, 170, 40); vol(cr, (255, 250, 244), 12); caja(cr, 10, 1370, 880, 90, 20); vol(cr, (190, 100, 60), 11); caja(cr, 40, 1130, 260, 130, 56); vol(cr, (120, 220, 240), 11)
            with en(cr, 330, 1262, 1.02, -1.42 + .02 * r): rey(cr, 0, 420, 1, "feliz", (0, 0), 1.0, sombra_=False, mi=(-90, -260), md=(90, -260))
            q = 26 * max(0, r); suave(cr, [(330, 1130 - 24 * r), (470, 1080 - 34 * r), (660, 1090 - 20 * r), (860, 1160 - q), (910, 1300 - q), (890, 1420 - q), (600, 1430), (330, 1420), (300, 1280)]); vol(cr, (110, 70, 210), 13); [linea(cr, [(400 + 150 * i, 1120 - 20 * r), (380 + 150 * i, 1270), (410 + 150 * i, 1410)], 12, (250, 200, 60), .9, True) for i in range(3)]
            [texto(cr, "Z", 250 + 110 * f + 14 * math.sin(f * 9), 1010 - 300 * f, 60 + 70 * f, "cuerpo", BLANCO, fondo=.08) for f in [((lt * .5 + i / 3) % 1) for i in range(3)] if f < .92]
        for i in range(3):
            f = (lt * .34 + i / 3) % 1; x = lerp(860, 1160, f); y = 1380 - 30 * abs(math.sin(lt * 8 + i)); gas(cr, x, y, lerp(34, 84, ease(f * 2.5)), lt + i, "picaro", (.8, -.2), patas=True)
        gas(cr, 700, 990 + 10 * math.sin(lt * 5), 78 * ease((lt - .4) / .5), lt, "picaro", (.6, 0)) if lt > .4 else None
    rotulo(cr, "SHHH…", 540, 290, 150, "cuerpo", .03, (lt - d * .35) / .3)
@e2
def final(cr, t, lt, d):
    c = d * .42
    if lt < c:                                                                 # sale del baño como nuevo
        k = ease(lt / (c * .8)); p = paso(lt * 10, 80, 46)
        with camara(cr, 1.06 + .06 * k, 540, 1020):
            capa(cr, bano, 1230, (110, 200, 120)); [gas(cr, 860 + 60 * math.sin(i * 2.2), 800 + 130 * i - 60 * k, 96, lt + i, "feliz", (-.7, .2)) for i in range(4)]
            rey(cr, lerp(700, 420, k), 1460, 1.22, "feliz", (-.4, 0), lt, organo="feliz", flip=True, **p); [(poli(cr, [(x, y - 26), (x + 8, y - 8), (x + 26, y), (x + 8, y + 8), (x, y + 26), (x - 8, y + 8), (x - 26, y), (x - 8, y - 8)]), plano(cr, BLANCO, 5)) for x, y in ((200, 760), (620, 680), (180, 1080))]
        bocadillo(cr, "¡AAAH!", 320, 360, 110, (lt - .2) / .25, (60, 150))
    else:                                                                      # más alubias: el mismo cuadro del principio
        u = lt - c; k = ease(u / ((d - c) * .7)); n = int(9 + 24 * k)
        with camara(cr, 1.06 + .06 * ease(u / (d - c)), 640, 1080):
            capa(cr, comedor, 1230, PARED); s = 30 * math.sin(u * 7)
            suegro(cr, 110, 1460, .88, "feliz", (.7, .2), lt, mi=(-120, -250), md=(120, -262), sombra_=False); suegra(cr, 390, 1450, 1.0, "feliz", (.6, .4), lt, mi=(-120, -262), md=(184, -480 + s * .4), gd="agarra", ad=.2, sombra_=False)
            mesa(cr, -120, 760, 1130, alto=330); alubias(cr, 540, 1096, .95, min(n, 21)); copa(cr, 60, 1116, .9)
            with en(cr, 600, 950 + s * .4, 1, .5 + .2 * math.sin(u * 7)): linea(cr, [(0, 0), (90, 20)], 26); linea(cr, [(0, 0), (90, 20)], 12, METAL); elipse(cr, 116, 30, 50, 32); vol(cr, METAL, 8)
            for i in range(4): f = (u * 1.8 + i / 4) % 1; elipse(cr, 690 - 110 * f + 12 * i, 990 + 90 * f, 24, 16); vol(cr, (190, 60, 54), 5)
            rey(cr, 850, 1460, 1.1, "feliz" if u < .5 else "susto" if u < 1.3 else "panico", (-.7, .2), lt, organo="feliz" if u < .5 else "panico", mi=(-140, -260 - 180 * k), md=(150, -250 - 190 * k), codos=(-1, 1), delante=panza(.5 * ease((u - 1.1) / .8), lt, "picaro", mira=(-.5, -.3)) if u > 1.1 else None)
