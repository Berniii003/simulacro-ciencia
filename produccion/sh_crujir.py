"""Short C13 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si te crujes los dedos cada día? Estilo VIVO (ESTILO.md) con el rey.
Una discusión familiar de 50 años: la madre (reina) y su «artritis» → Donald Unger, sus tías y su suegra → la mano izquierda que cruje y la derecha en huelga →
dentro del nudillo (huesos que se separan y una burbuja con cara) → ni rastro de artritis, lo que no está claro, el premio y el brócoli."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES
from vivo_fondos import _anch

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C13_crujir"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C13_crujir_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI TE CRUJES LOS DEDOS CADA DÍA?"
ACCENT = ("CRUJES", "DEDOS")
ROOT = 50.0
SFX = {"madre": "hit", "suegra": "whoosh", "manos": "whoosh", "anos": "whoosh", "cuenta": "hit", "hueco": "whoosh", "burbuja": "boom", "espera": "whoosh", "pelea": "hit", "resultado": "boom", "uno": "whoosh", "hinchadas": "whoosh", "premio": "hit", "brocoli": "whoosh", "final": "whoosh"}
VIVO = True; ENDY = 318
CORAL = (255, 128, 108); HUESO = (255, 244, 220); LIQ = (110, 210, 250); BURB = (210, 246, 255); ZUR = (255, 150, 90); DIE = (90, 190, 250)
CANA = (226, 226, 236)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__.rstrip("_")] = sc; return sc

# ---------- piezas ----------
def crac(cr, x, y, e, k, g=0.0, s="¡CRAC!", c=AMARILLO):
    """Estallido de cómic con la palabra; k 0–1 = vida (entra de golpe y se va)."""
    if not 0 <= k < 1: return
    z = e * rebote(min(k / .16, 1)) * (1 - ease((k - .75) / .25))
    with en(cr, x, y, max(z, .01), g):
        poli(cr, [((178 if i % 2 else 112) * math.cos(TAU * i / 22), (132 if i % 2 else 84) * math.sin(TAU * i / 22)) for i in range(22)]); vol(cr, c, 10); texto(cr, s, 0, 0, 84, "golpe", ROJO, borde=10, fondo=.05)
def mama(cr, x, y, e, expr, mira, t, pelo=(130, 50, 60), ropa=MORADO, corona=True, **k):
    """La reina madre: piel coral, moño, corona pequeña y vestido."""
    d = dict(piel=CORAL, pelo=pelo, peinado="moño", ropa=ropa, falda=ropa, pant=CORAL, zap=ROSA); d.update(k); persona(cr, x, y, e, expr, mira, t, **d)
    if corona:
        cx, cy = d.get("cc", (0, 0)); ic = d.get("incl", 0)
        with en(cr, x + e * (cx + 420 * math.sin(ic)), y + e * (cy - 656), e, ic): poli(cr, [(-52, 26), (-66, -44), (-28, -12), (0, -62), (28, -12), (66, -44), (52, 26)]); vol(cr, AMARILLO, 8); elipse(cr, 0, 8, 10, 10); vol(cr, ROJO, 5)
def donald(cr, x, y, e, expr, mira, t, edad=.0, **k):
    """Donald Unger en caricatura: gafas, pajarita y bata. edad 0–1 = del pelo castaño al blanco."""
    def dl(cr): poli(cr, [(-46, -428), (-46, -378), (0, -402), (46, -378), (46, -428), (0, -406)]); vol(cr, ROJO, 7)
    d = dict(pelo=mez((120, 70, 40), CANA, edad), ropa=BLANCO, pant=(60, 80, 150), gafas=True, zap=(110, 60, 40), delante=dl); d.update(k); persona(cr, x, y, e, expr, mira, t, **d)
def manaza(cr, x, y, e, t, expr="feliz", mira=(0, 0), g=0.0, ex=1, c=ZUR, tira=-1, k=0.0, gafas=False, hin=0.0, patas=True, banda=ROJO):
    """Mano-personaje con piernecitas; (x, y) = suelo. tira = dedo que se estira (0–3) y k cuánto. hin = hinchada. El pulgar cae a la derecha (ex=-1: a la izquierda)."""
    with en(cr, x, y, e, g):
        if patas:
            for sg in (-1, 1): q = 12 * math.sin(t * 7 + sg); tubo(cr, [(sg * 46, -110), (sg * 52, -60), (sg * 50, -20 - max(0, q) * .6)], 32, c); zapato(cr, sg * 50, -8 - max(0, q) * .6, 0, banda, sg)
        w = 78 * (1 + .45 * hin); cr.save(); cr.scale(ex, 1)
        for i, (r, l) in enumerate(((-.3, 176), (-.1, 214), (.1, 204), (.3, 160))):
            s = k if i == tira else 0
            with en(cr, (i - 1.5) * 74 * (1 + .16 * hin), -392, 1, r + .025 * math.sin(t * 5 + i)):
                L = l * (1 - .1 * hin) + 44 * s; caja(cr, -w / 2, -L, w, L + 50, w / 2); vol(cr, c, 10); caja(cr, -w * .24, -L + 14, w * .48, 42, 16); vol(cr, cla(c, .55), 5, som=.1); linea(cr, [(-w * .26, -L * .46), (w * .26, -L * .46)], 7, osc(c, .35))
                if s > .2: [linea(cr, [(sg * (w / 2 + 16), -40), (sg * (w / 2 + 40), -58)], 11, AMARILLO) for sg in (-1, 1)]
        with en(cr, 128 * (1 + .12 * hin), -268, 1, 1.0): caja(cr, -w / 2, -170, w, 220, w / 2); vol(cr, c, 10)
        cr.restore(); elipse(cr, 0, -268, 158 * (1 + .2 * hin), 156 * (1 + .1 * hin)); vol(cr, c, 11); caja(cr, -104, -140, 208, 54, 24); vol(cr, banda, 9)
        ojos(cr, 0, -296, 42, expr, mira, t, c); boca(cr, 0, -206, 38, expr, t); rubor(cr, 0, -240, 112)
        if gafas: linea(cr, [(-104, -312), (104, -312)], 18); [(caja(cr, sg * 48 - 46, -332, 92, 70, 28), vol(cr, (40, 30, 70), 8)) for sg in (-1, 1)]; [linea(cr, [(sg * 48 - 20, -318), (sg * 48 - 32, -288)], 9, BLANCO, .8) for sg in (-1, 1)]
def burbuja_(cr, x, y, r, t, expr="feliz", mira=(0, 0)):
    """La burbuja de gas con cara."""
    if r < 3: return
    b = 1 + .05 * math.sin(t * 11)
    with en(cr, x, y, r / 100): elipse(cr, 0, 0, 100 * b, 100 / b); vol(cr, BURB, 9, som=.22); ojos(cr, 0, -8, 30, expr, mira, t, BURB); boca(cr, 0, 46, 26, expr, t); cr.new_path(); cr.arc(0, 0, 82, TAU * .54, TAU * .66); col(cr, BLANCO); cr.set_line_width(13); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
def nudillo(cr, x, y, e, t, sep, br=0.0, ex="normal", eb="feliz", mb=(0, 0), g=0.0):
    """La articulación por dentro: dos huesos con cara, cartílago azul, cápsula con líquido. sep = separación (0–1), br = radio de la burbuja."""
    h = 34 + 120 * sep
    with en(cr, x, y, e, g):
        for sg in (-1, 1): caja(cr, -330, min(0, sg * 900), 660, 900, 60); plano(cr, (255, 150, 130), 0, .55)
        suave(cr, [(-150, -330), (-310, -170 - h * .2), (-340, 0), (-310, 170 + h * .2), (-150, 330), (150, 330), (310, 170 + h * .2), (340, 0), (310, -170 - h * .2), (150, -330)]); vol(cr, (236, 80, 110), 13)
        suave(cr, [(-130, -270), (-270, -140 - h * .2), (-292, 0), (-270, 140 + h * .2), (-130, 270), (130, 270), (270, 140 + h * .2), (292, 0), (270, -140 - h * .2), (130, -270)]); vol(cr, LIQ, 9, som=.25)
        for i in range(7): f = (t * .3 + i / 7) % 1; elipse(cr, 250 * math.sin(i * 2.4 + t * .6), 190 * math.cos(i * 1.7 + t * .5), 9, 9); plano(cr, BLANCO, 0, .8 * math.sin(f * math.pi))
        for sg in (-1, 1):                                                       # huesos
            with en(cr, 0, sg * h / 2, 1, 0):
                caja(cr, -112, 60 if sg > 0 else -960, 224, 900, 30); vol(cr, HUESO, 12); elipse(cr, 0, sg * 104, 206, 106); vol(cr, HUESO, 12); elipse(cr, 0, sg * 104, 206, 106); cr.save(); cr.clip(); cr.rectangle(-240, min(0, sg * 54), 480, 54); plano(cr, (150, 224, 250), 0, .85); cr.restore(); cr.new_path()
                ojos(cr, 0, sg * 250 - 20, 36, ex, (0, -sg * .8), t + sg, HUESO); boca(cr, 0, sg * 250 + 46, 32, ex, t)
        if br > 0: [burbuja_(cr, sg * br * 1.5, 8 * sg, br * .55, t + sg, eb, mb) for sg in (-1, 1)]; burbuja_(cr, 0, 0, br, t, eb, mb)
def frente(cr):
    """Interior del dedo (fondo de las escenas de articulación)."""
    dentro_cuerpo(cr, (110, 90, 230), 9)
def brocoli_(cr, x, y, e, t, expr="panico", mira=(0, 0), g=0.0):
    with en(cr, x, y, e, g):
        V = (70, 180, 70); suave(cr, [(-54, 0), (-40, -120), (-110, -190), (0, -230), (110, -190), (40, -120), (54, 0)]); vol(cr, (160, 220, 110), 11)
        for a, b, r in ((-120, -230, 74), (120, -230, 74), (-64, -310, 86), (70, -312, 84), (0, -240, 92)): elipse(cr, a, b + 4 * math.sin(t * 5 + a), r, r * .9); vol(cr, V, 10); [(elipse(cr, a + q, b + p, 11, 9), plano(cr, cla(V, .4))) for q, p in ((-30, -30), (12, -46), (34, -12))]
        ojos(cr, 0, -222, 34, expr, mira, t, V); boca(cr, 0, -150, 30, expr, t)
def manos215(cr):
    """Exactamente 215 manos levantadas, en 11 filas."""
    n = 0; PI = (PIEL, (190, 120, 80), (130, 80, 60), (255, 214, 180), (226, 160, 110)); G = ("abierta", "abierta", "puño", "señala")
    for f in range(11):
        m = 20 if f < 5 else 19 if f < 10 else 20
        for i in range(m):
            e = .62 + .035 * f; x = (i + .5) * 1180 / m - 50 + 14 * math.sin(f * 2.1 + i); y = 560 + 74 * f + 16 * math.sin(i * 1.9 + f); c = PI[(i * 3 + f) % 5]; linea(cr, [(x, y + 20), (x, y + 130)], 40 * e + 12); linea(cr, [(x, y + 20), (x, y + 130)], 40 * e, ((240, 80, 90), (60, 160, 230), (250, 190, 40), (90, 190, 110), (150, 90, 220))[(i + 2 * f) % 5]); mano(cr, x, y, -TAU / 4, G[(i + f) % 4], c, e); n += 1
    assert n == 215, n
def atril(cr, x, y, e=1.0):
    with en(cr, x, y, e): poli(cr, [(-130, -330), (130, -330), (96, 0), (-96, 0)]); vol(cr, (150, 80, 46), 12); caja(cr, -160, -366, 320, 50, 14); vol(cr, (190, 110, 60), 10); elipse(cr, 0, -180, 62, 62); vol(cr, AMARILLO, 9); mano(cr, -14, -176, -TAU / 4, "abierta", BLANCO, .62)
def confeti(cr, t, n=40, semilla=3):
    g = np.random.default_rng(semilla)
    for i in range(n): x, v, f = g.random() * W, g.uniform(.22, .5), g.random(); y = ((t * v + f) % 1) * 1500 - 60; _conf(cr, x + 30 * math.sin(t * 3 + i), y, t * 4 + i, (ROJO, AMARILLO, CIELO, VERDE, ROSA)[i % 5])
def _conf(cr, x, y, a, c):
    with en(cr, x, y, 1, a): caja(cr, -15, -9, 30, 18, 4); vol(cr, c, 5)
def sello(cr, s, x, y, k, g=-.1, c=ROJO, tam=100):
    """Sello de goma que cae de golpe."""
    if k <= 0: return
    z = lerp(2.2, 1, ease(k)); e = _anch(cr, s, tam)
    with en(cr, x, y, z, g): caja(cr, -e / 2 - 40, -tam * .85, e + 80, tam * 1.7, 20); col(cr, BLANCO, .92); cr.fill_preserve(); col(cr, c); cr.set_line_width(14); cr.stroke(); texto(cr, s, 0, 0, tam, "golpe", c, borde=0, fondo=0)

# ---------- escenas ----------
@e2
def crac_(cr, t, lt, d, q):
    """Gancho: el rey se cruje los dedos en primer plano, golpe a golpe, y el salón tiembla."""
    P = .95; u0 = lt + .14; f = (u0 / P) % 1; n = int(u0 / P); tir = ease(f / .2) if f > .62 else 0; a = math.exp(-f * 6)
    with camara(cr, 1.1 + .1 * ease(lt / d) + .03 * a, 540, 960, .012 * a * math.sin(lt * 60)):
        capa(cr, salita, 1230); rayos(cr, 540, 1060, AMARILLO, .3 * a, 16, n)
        s = 30 * ease((f - .55) / .4) * (1 - a)
        rey(cr, 540, 1500, 1.22, "feliz" if f < .5 else "picaro", (0, .5), lt, incl=.04 * math.sin(lt * 3), mi=(-46 - s, -318), md=(46 + s, -318), gi="agarra", gd="agarra", ai=0, ad=TAU / 2, codos=(1, -1))
        sg = 1 if n % 2 else -1; crac(cr, 540 - sg * 330, 1100, .95, f / .8, sg * .14); crac(cr, 540 + sg * 360, 1290, .7, (f - .12) / .6, -sg * .1, c=(255, 150, 60))
@e2
def madre(cr, t, lt, d, q):
    """La reina madre señala y el rey esconde las manos."""
    b = 10 * math.sin(lt * 16)
    with camara(cr, 1.06 + .1 * ease(lt / d), 460, 900):
        capa(cr, salita, 1230, (240, 120, 130)); rayos(cr, 380, 760, BLANCO, .14, 14, lt * .2)
        rey(cr, 850, 1480, .96, "feliz" if lt < .35 else "panico", (-.7, -.5), lt, organo="susto", incl=.1 * ease(lt / .4), mi=(-52, -250), md=(60, -250), atras="id"); gotas(cr, 860, 860, lt + .3, 4, 1)
        mama(cr, 360, 1500, 1.34, "enfado", (.7, .3), lt, incl=.06, mi=(-150, -230), gi="puño", md=(196, -400 + b), gd="señala", ad=.1 + b * .01)
    rotulo(cr, "¡ARTRITIS!", 540, 300, 150, "cuerpo", -.03, (lt - d * .45) / .25, maxw=880)
@e2
def suegra(cr, t, lt, d, q):
    """Madre, tías y suegra van apareciendo y riñen a Donald, que crece entre una y otra."""
    T = (d * .44, d * .56, d * .64, d * .82); may = lt > T[3]
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1040):
        capa(cr, salita, 1230, (80, 150, 230))
        V = ((172, PIEL, (110, 60, 40), (200, 60, 90), "MADRE"), (400, (230, 160, 120), (40, 30, 40), (40, 160, 130), "TÍA"), (670, PIEL, (230, 150, 50), (240, 130, 30), "OTRA TÍA"), (912, PIEL, CANA, (110, 60, 160), "SUEGRA"))
        for i, (x, pi, pe, ro, nom) in enumerate(V):
            k = ease((lt - T[i] + .15) / .3)
            if k <= 0: continue
            y = 1330; z = 12 * math.sin(lt * 13 + i * 2); persona(cr, x, y, .86 * rebote(k), "enfado", ((540 - x) / 500, .5), lt + i, pi, pe, ("moño", "rizos", "largo", "moño")[i], ro, falda=ro, gafas=i == 3, pant=pi, mi=(-130, -240) if i < 2 else (-170, -420 + z), md=(170, -420 + z) if i < 2 else (130, -240), gi="puño" if i < 2 else "señala", gd="señala" if i < 2 else "puño")
            with en(cr, x, 690 + 44 * (i % 2), rebote(k), (-.05, .04, -.03, .05)[i]): caja(cr, -124, -36, 248, 72, 20); vol(cr, AMARILLO, 8); texto(cr, nom, 0, 0, 50, "cuerpo", ROJO, borde=0, fondo=0, maxw=214)
        e = .78 if not may else 1.0; u = lt if not may else lt - T[3]
        donald(cr, 540, 1500, e * (1 if not may else rebote(u / .3)), "feliz" if lt < T[0] else "susto" if not may else "agotado", (.6 * math.sin(lt * 5), -.6), lt, .0, ropa=(255, 90, 80) if not may else BLANCO, bigote=may, mi=(-44, -318), md=(44, -318), gi="agarra", gd="agarra", ai=0, ad=TAU / 2, codos=(1, -1)); crac(cr, 540, 1290 if not may else 1240, .5, (lt % .9) / .6)
    rotulo(cr, "DONALD UNGER", 540, 300, 118, "cuerpo", -.03, (lt - d * .18) / .3, maxw=880)
@e2
def manos(cr, t, lt, d, q):
    """La izquierda cruje; la derecha, con gafas de sol, no da palo al agua."""
    f = (lt / .8) % 1; s = ease(f / .5) if f < .6 else 0; z = math.sin(lt * 34) * s
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1040):
        capa(cr, despacho50, 1230); sombra(cr, 250, 1440, 200); sombra(cr, 825, 1440, 200)
        manaza(cr, 262 + 3 * z, 1440, .98, lt, "susto" if f < .6 else "feliz", (.5, -.5), .03 * z, 1, ZUR, int(lt / .8) % 4, s)
        manaza(cr, 825, 1440, .98, lt * .5, "chulo", (0, 0), .07 * math.sin(lt * 2), -1, DIE, gafas=True, banda=AMARILLO)
        donald(cr, 545, 1560, .86, "picaro", (-.7, -.5), lt, .0, mi=(-176, -330 - 60 * s), md=(150, -250), gi="agarra", gd="abierta")
        crac(cr, 270, 820, .9, (f - .6) / .4 if f >= .6 else -1, -.1)
    rotulo(cr, "IZQUIERDA", 282, 330, 86, "cuerpo", -.04, (lt - .3) / .3, maxw=440); rotulo(cr, "NI TOCARLA", 800, 330, 86, "cuerpo", .04, (lt - d * .6) / .3, maxw=440)
@e2
def anos(cr, t, lt, d, q):
    """Cincuenta años en tres segundos: el pelo se le vuelve blanco y vuelan las hojas del calendario."""
    k = ease((lt - .5) / (d - 1.1)); f = (lt / .42) % 1
    with camara(cr, 1.07 + .1 * ease(lt / d), 540, 1000):
        capa(cr, despacho50, 1230, mez((60, 120, 200), (230, 110, 90), round(k * 4) / 4))
        for i in range(9): u = (lt * .9 + i / 9) % 1; _hoja(cr, 1180 - 1300 * u, 560 + 90 * i * .9 + 120 * math.sin(u * 7 + i), .8 + .1 * (i % 3), u * 6 + i, i)
        s = 26 * f; donald(cr, 540, 1470, 1.3, "picaro" if k < .5 else "feliz", (0, .5), lt, k, bigote=True, incl=.05 * k, mi=(-46 - s, -310), md=(46 + s, -310), gi="agarra", gd="agarra", ai=0, ad=TAU / 2, codos=(1, -1)); crac(cr, 230 if int(lt / .42) % 2 else 860, 1120, .74, f / .9, .1)
    rotulo(cr, f"AÑO {max(1, round(50 * k))}", 540, 300, 160, "cuerpo", -.03, (lt - .1) / .3)
def _hoja(cr, x, y, e, a, i):
    with en(cr, x, y, e, a): caja(cr, -62, -72, 124, 144, 10); vol(cr, BLANCO, 8); caja(cr, -62, -72, 124, 40, 10); vol(cr, ROJO, 7); texto(cr, str(1 + (i * 7) % 30), 0, 20, 70, "cuerpo", INK, borde=0, fondo=0)
@e2
def cuenta(cr, t, lt, d, q):
    """Contador de rodillos hasta 36.500; después, una tarde entera de crujidos con auriculares."""
    c = d * .52
    if lt < c:
        k = ease(lt / (c * .8)); n = int(36500 * k); z = math.sin(lt * 40) * (k < 1)
        with camara(cr, 1.05 + .08 * ease(lt / c), 540, 900, .006 * z):
            capa(cr, despacho50, 1230, (250, 150, 60)); rayos(cr, 540, 860, AMARILLO, .2, 16, lt * .4); caja(cr, 70, 640, 940, 360, 50); vol(cr, (230, 50, 70), 14); caja(cr, 440, 990, 200, 300, 10); vol(cr, (170, 30, 60), 12); caja(cr, 300, 1260, 480, 70, 20); vol(cr, (230, 50, 70), 12)
            for i in range(5): x = 110 + 174 * i; caja(cr, x, 690, 160, 250, 24); vol(cr, BLANCO, 10, som=.35); texto(cr, f"{n:05d}"[i], x + 80, 815 + (5 * z if k < 1 else 0), 190, "cuerpo", INK, borde=0, fondo=0)
            donald(cr, 220, 1580, .84, "feliz", (.5, -.8), lt, 1, bigote=True, mi=(-150, -440), md=(150, -440), codos=(-1, 1)); rey(cr, 850, 1610, .74, "susto", (-.5, -.8), lt, organo="susto", mi=(-150, -440), md=(150, -440), codos=(-1, 1))
        rotulo(cr, "CRUJIDOS", 540, 300, 140, "cuerpo", -.03, (lt - .2) / .3)
    else:
        u = lt - c; k = ease(u / (d - c)); b = abs(math.sin(u * 7))
        with camara(cr, 1.06 + .08 * k, 500, 1040):
            capa(cr, salita, 1230, (255, 150, 90)); X, Y = lerp(560, 1000, k), 560 - 120 * math.sin(k * math.pi)
            rey(cr, 470, 1470, 1.16, "feliz", (0, 0), lt, cad=(0, -150), pi=(-40, 0), pd=(120, 0), mi=(-130, -170), md=(150, -360 - 30 * b), gd="señala", ad=-1.2, cc=(8 * math.sin(u * 7), -10 * b)); hy = 1470 - 1.16 * (355 + 104 + 10 * b); hx = 470 + 9 * math.sin(u * 7)
            [(caja(cr, hx + sg * 124 - 32, hy - 20, 64, 108, 28), vol(cr, (70, 60, 120), 10)) for sg in (-1, 1)]
            with en(cr, 810, 1400, 1.0): caja(cr, -150, -230, 300, 230, 26); vol(cr, (60, 190, 190), 12); [(elipse(cr, sg * 72, -96, 52, 52), vol(cr, (50, 40, 80), 9), elipse(cr, sg * 72, -96, 22 + 6 * b, 22 + 6 * b), vol(cr, AMARILLO, 6)) for sg in (-1, 1)]; caja(cr, -110, -210, 220, 46, 10); vol(cr, BLANCO, 6)
            for i in range(3): f = (u * 1.1 + i / 3) % 1; crac(cr, 820 + 110 * math.sin(i * 2.4 + 1), 1120 - 420 * f, .5, .2 + f * .75, .2 * math.sin(i * 3))
        rotulo(cr, "3 HORAS", 540, 300, 150, "cuerpo", .03, (u - .5) / .3)
@e2
def hueco(cr, t, lt, d, q):
    """Dentro del nudillo: los huesos parecen ir a darse… y se separan."""
    c = d * .5; k = ease((lt - c) / .5); am = .5 + .5 * math.cos(lt * 9); s = lerp(.02 + .25 * am, 1, k)
    with camara(cr, 1.05 + .12 * ease(lt / d), 560, 900, .008 * math.sin(lt * 40) * (1 - k)):
        capa(cr, frente); nudillo(cr, 580, 960, 1.1, lt, s, 0, "enfado" if k < .3 else "susto")
        if k > .1: [flecha(cr, x, 960 + sg * 6, x, 960 + sg * 84, 0, 26, AMARILLO, k) for sg in (-1, 1) for x in (400, 580, 760)]
        rey(cr, 180, 1500, .92, "duda" if k < .5 else "susto", (.8, -.6), lt, organo="susto", mi=(-140, -240), md=(160, -420), gd="abierta" if k < .5 else "señala")
    rotulo(cr, "¿CHOCAN?" if lt < c else "SE SEPARAN", 540, 262, 124, "cuerpo", -.03 if lt < c else .03, (lt - .2) / .3 if lt < c else (lt - c) / .25, maxw=860)
@e2
def burbuja(cr, t, lt, d, q):
    """De golpe, la burbuja: crece, empuja y el rey sale despedido."""
    T = d * .58; u = lt - T; k = clamp(u / .18); r = 104 * rebote(k) if u > 0 else 0; a = math.exp(-max(u, 0) * 4) if u > 0 else 0
    with camara(cr, 1.08 + .05 * ease(lt / d) + .12 * a, 540, 900, .02 * a * math.sin(lt * 50)):
        capa(cr, frente); nudillo(cr, 540, 950, 1.16, lt, .62 + .3 * ease(lt / d) + .1 * math.sin(lt * 7) * (u < 0), r, "normal" if u < 0 else "panico", "feliz", (.4 * math.sin(lt * 3), 0))
        rayos(cr, 540, 950, BLANCO, .5 * a, 18, .2)
        for i in range(10): f = clamp(u / .7) if u > 0 else 0; (elipse(cr, 540 + 560 * f * math.cos(i * .63), 950 + 560 * f * math.sin(i * .63), 20 * (1 - f) + 6, 20 * (1 - f) + 6), vol(cr, BURB, 5)) if 0 < f < 1 else None
        x, y = (205, 1500) if u < 0 else (205 - 20 * ease(u * 2), 1500 - 90 * math.sin(clamp(u / .6) * math.pi)); rey(cr, x, y, .86, "duda" if u < 0 else "panico", (.7, -.7), lt, organo="susto", incl=-.25 * a, mi=(-150, -240 - 200 * (u > 0)), md=(150, -240 - 200 * (u > 0)), codos=(-1, 1)); crac(cr, 860, 560, 1.0, u / 1.1 if u > 0 else -1, .1)
    rotulo(cr, "GAS", 230, 400, 160, "cuerpo", -.03, (u - .35) / .3)
@e2
def espera(cr, t, lt, d, q):
    """La mano cuelga el cartel y se duerme; el rey tira y nada."""
    z = math.sin(lt * 30); k = ease((lt - d * .4) / .35)
    with camara(cr, 1.05 + .09 * ease(lt / d), 560, 1060):
        capa(cr, salita, 1230, (120, 110, 230)); sombra(cr, 740, 1380, 260); manaza(cr, 740, 1380, 1.26, lt * .4, "agotado", (-.3, .4), .03 * math.sin(lt * 2), -1, ZUR)
        with en(cr, 750, 1300 - 300 * (1 - k), 1, .05 * math.sin(lt * 4)): (linea(cr, [(-110, -60), (0, -150), (110, -60)], 12), caja(cr, -190, -70, 380, 170, 20), vol(cr, BLANCO, 11), texto(cr, "VUELVO EN", 0, -24, 50, "cuerpo", INK, borde=0, fondo=0), texto(cr, "20 MINUTOS", 0, 46, 58, "cuerpo", ROJO, borde=0, fondo=0)) if k > 0 else None
        [texto(cr, "Z", 860 + 90 * f + 12 * math.sin(f * 9), 860 - 330 * f, 60 + 60 * f, "cuerpo", BLANCO, fondo=.08) for f in [((lt * .5 + i / 3) % 1) for i in range(3)] if f < .92]
        rx = 340 + 4 * z; rey(cr, rx, 1400, 1.0, "enfado" if k < .6 else "asco", (.7, -.3), lt, organo="enfado", incl=-.22, cad=(-20, -205), pi=(-40, 0), pd=(96, 0), mi=(190, -310), md=(214, -350), gi="agarra", gd="agarra", ai=0, ad=0, codos=(1, 1)); gotas(cr, 250, 800, lt + .2, 4, 1.1)
@e2
def pelea(cr, t, lt, d, q):
    """Dos científicos discuten y la burbuja, en medio, crece y encoge."""
    a = lt < d * .6; r = 92 + 40 * math.sin(lt * 4)
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 980):
        capa(cr, laboratorio, 1230); z = 12 * math.sin(lt * 17); rayos(cr, 540, 960, BLANCO, .16, 14, lt * .3)
        persona(cr, 210, 1470, 1.12, "enfado", (.9, 0), lt, pelo=(40, 30, 40), peinado="largo", ropa=BLANCO, pant=(200, 60, 90), gafas=True, piel=(200, 130, 90), incl=.08 * a, mi=(-140, -240), md=(176, -400 + z * a), gd="señala", gi="puño", ad=.1)
        persona(cr, 870, 1470, 1.12, "enfado", (-.9, 0), lt + 1, pelo=(230, 130, 50), ropa=BLANCO, pant=(50, 110, 190), barba=True, incl=-.08 * (not a), mi=(-176, -400 + z * (not a)), md=(140, -240), gi="señala", gd="puño", ai=TAU / 2 - .1)
        burbuja_(cr, 540, 900, r, lt, "susto", (-.9 if a else .9, 0))
        bocadillo(cr, "¡AL NACER!", 270, 560, 84, (lt - d * .35) / .25, (-50, 150)); bocadillo(cr, "¡AL ENCOGER!", 790, 690, 78, (lt - d * .68) / .25, (70, 130))
    rotulo(cr, "¿CUÁNDO SUENA?", 540, 300, 112, "cuerpo", -.03, (lt - .2) / .3, maxw=880)
@e2
def resultado(cr, t, lt, d, q):
    """Radiografía gigante de las dos manos, sanas."""
    k = ease((lt - d * .38) / .3); b = abs(math.sin(lt * 6)) * k
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 1000):
        capa(cr, hospital, 1230); rayos(cr, 540, 960, AMARILLO, .25 * k, 16, lt * .3)
        caja(cr, 110, 500, 860, 470, 30); vol(cr, (236, 240, 252), 13); caja(cr, 146, 536, 788, 398, 16); vol(cr, (24, 40, 110), 9, brillo=False); halo(cr, 540, 740, 380, (90, 170, 255), .5)
        for sg in (-1, 1):
            with en(cr, 540 + sg * 196, 790, 1, 0, -sg):
                X = (226, 242, 255)
                for i, (r, l) in enumerate(((-.3, 206), (-.1, 244), (.1, 236), (.3, 190), (.95, 150))):
                    with en(cr, (i - 1.5) * 30 if i < 4 else 40, 40 if i < 4 else 56, 1, r): n = 4 if i < 4 else 3; [(caja(cr, -11, -l * (j + 1) / n + 5, 22, l / n - 9, 10), plano(cr, X)) for j in range(n)]
                [(elipse(cr, q, w, 17, 14), plano(cr, X)) for q, w in ((-42, 62), (-8, 58), (26, 66), (-24, 88), (10, 90))]; [(caja(cr, q, 108, 24, 30, 8), plano(cr, X)) for q in (-34, 2)]
            if k > 0:
                with en(cr, 540 + sg * 330, 890, 1.1 * rebote(k)): elipse(cr, 0, 0, 52, 52); vol(cr, VERDE, 9); linea(cr, [(-22, 0), (-6, 18), (24, -18)], 15, BLANCO)
        manaza(cr, 180, 1500 - 40 * b, .78, lt, "duda" if k < .5 else "feliz", (.4, -.8), .05 * math.sin(lt * 6), 1, ZUR); manaza(cr, 900, 1500 - 40 * abs(math.cos(lt * 6)) * k, .78, lt, "duda" if k < .5 else "feliz", (-.4, -.8), .05 * math.sin(lt * 5), -1, DIE, banda=AMARILLO)
        donald(cr, 540, 1510, .94, "duda" if k < .5 else "feliz", (0, -.8), lt, 1, bigote=True, mi=(-150, -240 - 210 * k), md=(150, -240 - 210 * k), codos=(-1, 1))
    rotulo(cr, "0 ARTRITIS", 540, 300, 148, "cuerpo", -.03, (lt - d * .5) / .3, maxw=860)
@e2
def uno(cr, t, lt, d, q):
    """Donald solo bajo un foco… y de pronto 215 manos levantadas."""
    c = d * .32
    if lt < c:
        with camara(cr, 1.1 + .1 * ease(lt / c), 540, 1020): capa(cr, teatro_ig, 1230); halo(cr, 540, 1100, 520, (255, 246, 200), .5); donald(cr, 540, 1470, 1.24, "duda", (.5 * math.sin(lt * 4), 0), lt, 1, bigote=True, mi=(-150, -240), md=(170, -420), gd="señala", ad=-TAU / 4)
        rotulo(cr, "1 PERSONA", 540, 300, 150, "cuerpo", .03, (lt - .1) / .3)
    else:
        u = lt - c; k = rebote(u / .4)
        with camara(cr, 1.05 + .07 * ease(u / (d - c)), 540, 980):
            capa(cr, salita, 1230, (90, 170, 240)); capa(cr, manos215, dx=12 * math.sin(u * 4), dy=700 * (1 - min(k, 1)) + 14 * math.sin(u * 7)) if u > .02 else None
            donald(cr, 250, 1640, .95, "feliz", (.6, -.5), lt, 1, bigote=True, mi=(-140, -250), md=(160, -430)); rey(cr, 800, 1640, .98, "susto" if u < 1.2 else "feliz", (-.3, -.8), lt, mi=(-160, -440), md=(150, -440), codos=(-1, 1))
        rotulo(cr, "215 PERSONAS", 540, 300, 128, "cuerpo", -.03, (u - .2) / .3, maxw=880)
@e2
def hinchadas(cr, t, lt, d, q):
    c = q[1] if len(q) > 1 else d * .7
    if lt < c:                                                                 # 1990: la mano hinchada no puede con el bote
        k = ease((lt - c * .35) / (c * .4)); z = math.sin(lt * 36)
        with camara(cr, 1.05 + .1 * ease(lt / c), 560, 1040):
            capa(cr, cocina, 1230); sombra(cr, 700, 1450, 260); manaza(cr, 700 + 3 * z * k, 1450, 1.3, lt, "duda" if k < .4 else "panico", (-.8, .3), -.06 * k, -1, mez(ZUR, (255, 90, 100), k), hin=k * (1 + .06 * math.sin(lt * 9))); gotas(cr, 700, 690, lt + .2, 5, 1.5) if k > .3 else None
            with en(cr, 420 + 5 * z * k, 1440, 1.1, .05 * z * k): caja(cr, -88, -230, 176, 230, 36); vol(cr, (150, 220, 120), 11); [(elipse(cr, sg * 34, -100 + 20 * sg, 25, 58), vol(cr, (70, 150, 60), 7)) for sg in (-1, 1)]; caja(cr, -96, -280, 192, 64, 16); vol(cr, AMARILLO, 10)
            rey(cr, 150, 1500, .84, "duda" if k < .5 else "susto", (.8, -.3), lt, mi=(-140, -240), md=(150, -250 - 170 * k), gd="abierta")
        rotulo(cr, "1990", 300, 300, 150, "cuerpo", -.03, (lt - .3) / .3); rotulo(cr, "¿MENOS FUERZA?", 710, 440, 84, "cuerpo", .03, (lt - c * .7) / .3, maxw=560)
    else:
        u = lt - c; k = ease((u - .9) / .2)
        with camara(cr, 1.06 + .1 * ease(u / (d - c)), 540, 1020, .01 * math.sin(u * 60) * (0 < k < 1)):
            capa(cr, laboratorio, 1230, (150, 100, 230)); sombra(cr, 540, 1450, 260); manaza(cr, 540, 1450, 1.3, lt, "feliz", (0, 0), .04 * math.sin(u * 6), 1, ZUR)
            for sg, pe, pi in ((-1, (230, 180, 70), PIEL), (1, (30, 24, 34), (150, 92, 66))): persona(cr, 540 + sg * 390, 1500, .98, "duda" if k < .5 else "normal", (-sg * .8, -.2), lt + sg, pi, pe, "moño" if sg < 0 else "corto", BLANCO, pant=(60, 90, 160), **(dict(md=(130, -380), mi=(-130, -240), gd="agarra", ad=-.6) if sg < 0 else dict(mi=(-130, -380), md=(130, -240), gi="agarra", ai=TAU / 2 + .6)))
            for sg in (-1, 1): x, y = 540 + sg * 215, 1050 + 14 * math.sin(u * 5 + sg); linea(cr, [(x + sg * 40, y + 46), (x + sg * 62, y + 84)], 30); linea(cr, [(x + sg * 40, y + 46), (x + sg * 62, y + 84)], 15, MADERA); elipse(cr, x, y, 66, 66); col(cr, (200, 240, 255), .45); cr.fill_preserve(); col(cr, INK); cr.set_line_width(24); cr.stroke_preserve(); col(cr, AMARILLO); cr.set_line_width(11); cr.stroke()
            sello(cr, "SIN CONFIRMAR", 540, 620, k, -.08)
        rotulo(cr, "2017", 540, 300, 150, "cuerpo", .03, (u - .15) / .3)
@e2
def premio(cr, t, lt, d, q):
    """Escenario, confeti y una mano dorada de trofeo."""
    k = ease((lt - .3) / .5); b = abs(math.sin(lt * 9))
    with camara(cr, 1.05 + .1 * ease(lt / d), 560, 980):
        capa(cr, teatro_ig, 1230); halo(cr, 560, 860, 560, (255, 246, 200), .45); confeti(cr, lt)
        donald(cr, 620, 1400, 1.14, "feliz", (-.3, 0), lt, 1, bigote=True, mi=(-150, -250), md=(176, -470 - 20 * k), gd="agarra", ad=-TAU / 4, codos=(1, 1))
        with en(cr, 620 + 1.14 * 176, 1400 - 1.14 * (520 + 20 * k), .9, .06 * math.sin(lt * 6)): halo(cr, 0, -90, 190, AMARILLO, .8); caja(cr, -54, -10, 108, 50, 10); vol(cr, (110, 60, 50), 9); mano(cr, 0, -50, -TAU / 4, "abierta", (255, 200, 30), 1.7)
        atril(cr, 560, 1480, 1.0); rey(cr, 190, 1580, .9, "feliz", (.7, -.6), lt, mi=(-10 - 60 * b, -300), md=(30 + 60 * b, -300), ai=0, ad=TAU / 2, codos=(1, -1)); 
    rotulo(cr, "2009", 540, 370, 150, "cuerpo", -.03, (lt - .2) / .3)
@e2
def brocoli(cr, t, lt, d, q):
    """Donald mira el retrato de su madre; el brócoli, en el plato, se temía lo peor."""
    c = d * .48; k = ease((lt - c) / .3)
    with camara(cr, 1.06 + .1 * ease(lt / d), 600, 1000):
        capa(cr, teatro_ig, 1230, dx=-40); halo(cr, 300, 660, 420, (255, 246, 200), .6)
        with en(cr, 770, 690, 1.1, .03 * math.sin(lt * 3)):                     # retrato de la madre
            elipse(cr, 0, 0, 190, 220); vol(cr, AMARILLO, 13); elipse(cr, 0, 0, 156, 186); vol(cr, (110, 190, 220), 9); cr.save(); elipse(cr, 0, 0, 152, 182); cr.clip(); persona(cr, 0, 560, 1.1, "enfado" if lt < c * .8 else "susto" if lt < c + .7 else "chulo", (-.7, .2), lt, PIEL, (110, 60, 40), "moño", (200, 60, 90), sombra_=False); cr.restore()
        donald(cr, 330, 1480, 1.24, "feliz" if lt < c else "picaro", (.7, -.5 if lt < c else .5), lt, 1, bigote=True, mi=(-150, -250) if lt < c else (-150, -240), md=(180, -430 + 8 * math.sin(lt * 14)) if lt < c else (200 + 40 * k, -235), gd="señala" if lt < c else "abierta", ad=-.3 if lt < c else 0)
        if k > 0: x = lerp(1400, 770, k) + 20 * ease((lt - c - .6) / .8); z = 4 * math.sin(lt * 36); caja(cr, x - 210, 1390, 420, 46, 20); vol(cr, (255, 250, 240), 11); caja(cr, x - 24, 1430, 48, 120, 10); vol(cr, (150, 80, 46), 9); caja(cr, x - 140, 1540, 280, 40, 16); vol(cr, (150, 80, 46), 10); brocoli_(cr, x + z, 1396, 1.15, lt, "panico", (-.8, -.3))
@e2
def final(cr, t, lt, d, q):
    """De noche, el rey junta las manos… y la madre asoma por la puerta. Vuelve al primer plano del vídeo."""
    c = d * .42; k = ease((lt - c) / .35)
    with camara(cr, 1.08 + .1 * ease(lt / d), 540, 1000):
        capa(cr, salita, 1230)
        caja(cr, 764, 540, 340, 720, 10); vol(cr, BLANCO, 11); cr.rectangle(790, 566, 290, 690); plano(cr, (255, 214, 120), 9); cr.save(); cr.rectangle(-W, -H, 2 * W + 74, 3 * H); cr.clip()
        if k > 0: mama(cr, lerp(1260, 930, k), 1330, .98, "picaro" if lt < d * .8 else "enfado", (-.9, .2), lt, incl=-.08, mi=(-110, -250), md=(110, -250))
        cr.restore(); w = lerp(290, 46, k); cr.move_to(1080 - w, 566 - 26 * k); cr.line_to(1080, 566); cr.line_to(1080, 1256); cr.line_to(1080 - w, 1256 + 26 * k); cr.close_path(); vol(cr, (190, 100, 60), 11); (elipse(cr, 1080 - w + 34, 920, 17, 17), vol(cr, AMARILLO, 6)) if k < .5 else None
        s = 20 * abs(math.sin(lt * 2.4)); ex = "picaro" if lt < c else "feliz" if lt < c + .5 else "panico"
        rey(cr, 390, 1480, 1.18, ex, (0, .4) if lt < c + .5 else (.95, -.1), lt, organo="feliz" if lt < c + .5 else "panico", incl=.03 * math.sin(lt * 3), mi=(-46 - s, -318), md=(46 + s, -318), gi="agarra", gd="agarra", ai=0, ad=TAU / 2, codos=(1, -1)); gotas(cr, 390, 840, lt, 4, 1.3) if lt > c + .5 else None
        crac(cr, 690, 1130, .7, (lt - .5) / .9, -.1, "¡CRAC!"); crac(cr, 680, 1190, .55, (lt - c - .9) / 1.0, -.1, "CRIC…", (255, 190, 90))
