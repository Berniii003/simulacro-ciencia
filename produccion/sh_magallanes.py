"""Escenas del Short B8 (BILLETE SOLO IDA): ¿sobrevivirías a la vuelta al mundo de Magallanes?
Estilo VIVO (ESTILO.md): tique es el marinero hambriento; la rata de medio ducado es el objeto protagonista y abre y cierra el vídeo.
Fuentes: Pigafetta (hambre, rata, 19 muertos, día perdido); Fundación Elkano (243 hombres, 35 vuelven); Armada, Cuadernos 82 (sueldos); National Geographic."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B8_magallanes"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B8_magallanes_voz.json"
HOOK = "¿SOBREVIVIRÍAS A LA VUELTA AL MUNDO DE MAGALLANES?"
ACCENT = ("MUNDO", "MAGALLANES?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 44.0
SFX = {"sueldo": "whoosh", "encias": "hit", "magallanes": "boom", "elcano": "whoosh", "dia": "hit", "cuenta": "hit", "bucle": "hit"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
ORO = (255, 204, 50); CLAVO = (120, 62, 44)
e_ = esc(globals())

# ---------- objetos ----------
def ducado(cr, x, y, r=40, g=0.0):
    with en(cr, x, y, 1, 0, max(.2, abs(math.cos(g)))): elipse(cr, 0, 0, r, r); vol(cr, ORO, 7); elipse(cr, 0, 0, r * .62, r * .62); plano_borde(cr, 4); linea(cr, [(0, -r * .4), (0, r * .4)], 7, osc(ORO, .4)); linea(cr, [(-r * .3, -r * .1), (r * .3, -r * .1)], 7, osc(ORO, .4))
def marinero(cr, x, y, e, t, i=0, expr="agotado", mira=(0, 0), **k):
    R = ((200, 70, 60), (60, 130, 200), (240, 180, 60), (120, 80, 170), (70, 160, 130)); persona(cr, x, y, e, expr, mira, t + i, ropa=R[i % 5], pelo=((60, 36, 30), (130, 74, 36), (30, 24, 34))[i % 3], barba=i % 2 == 0, gorro=k.pop("gorro", (None, "boina", None)[i % 3]), cg=R[(i + 2) % 5], **k)
def elcano(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(150, 40, 60), pelo=(70, 40, 30), barba=True, gorro="boina", cg=(60, 40, 80), **k)
def magal(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=METAL, pelo=(50, 36, 40), barba=True, gorro="casco", cg=(176, 190, 214), **k)
def portugues(cr, x, y, e, t, expr="enfado", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(40, 130, 80), pelo=(40, 30, 30), bigote=True, gorro="casco", cg=(210, 60, 60), **k)
def alabarda(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): linea(cr, [(0, 200), (0, -520)], 26); linea(cr, [(0, 200), (0, -520)], 13, MADERA); poli(cr, [(-14, -510), (0, -640), (14, -510)]); vol(cr, METAL, 7); suave(cr, [(10, -500), (90, -520), (80, -420), (10, -440)]); vol(cr, METAL, 7)
def hoja(cr, s, x, y, e=1.0, r=0.0, c=ROJO):
    with en(cr, x, y, e, r): caja(cr, -120, -130, 240, 270, 18); vol(cr, BLANCO, 9, som=.15); caja(cr, -120, -130, 240, 74, 18); vol(cr, c, 8); [(elipse(cr, q, -132, 11, 18), vol(cr, METAL, 5)) for q in (-60, 60)]; texto(cr, s, 0, 42, 78, "billete", INK, borde=0, fondo=0, maxw=200)
def mundo(cr, x, y, r, g):
    halo(cr, x, y, r * 1.4, (120, 220, 255), .6); elipse(cr, x, y, r, r); vol(cr, (40, 150, 235), 12, d=.1); cr.save(); elipse(cr, x, y, r - 6, r - 6); cr.clip()
    for i, (lx, ly, s) in enumerate(((0, -.3, 1.1), (1.0, .25, .9), (2.1, -.2, 1.2), (3.2, .2, .8), (4.3, -.35, 1.0), (5.3, .3, .9))):
        a = lx + g; z = math.cos(a)
        if z > -.15: px = x + math.sin(a) * r * .95; rng = np.random.default_rng(i + 3); suave(cr, [(px + math.cos(TAU * j / 9) * r * .44 * s * max(z, .15) * rng.uniform(.7, 1.3), y + ly * r + math.sin(TAU * j / 9) * r * .42 * s * rng.uniform(.7, 1.3)) for j in range(9)]); vol(cr, (110, 200, 80), 8, d=.1)
    cr.restore()
def costal(cr, x, y, e=1.0, que=None, r=0.0):
    with en(cr, x, y, e, r):
        sombra(cr, 0, 4, 110); suave(cr, [(-90, 0), (-110, -90), (-70, -190), (70, -190), (110, -90), (90, 0), (0, 12)]); vol(cr, (226, 190, 136), 9)
        g = np.random.default_rng(4); c = CLAVO if que == "clavo" else (255, 250, 236)
        elipse(cr, 0, -190, 74, 28); vol(cr, osc(c, .15), 7); [(elipse(cr, g.uniform(-58, 58), -196 + g.uniform(-24, 12), 13, 9), vol(cr, c, 4)) for _ in range(18)]
def clavito(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): tubo(cr, [(0, 90), (3, 40), (0, -20)], 24, CLAVO, 7); [(suave(cr, [(0, -10), (sg * 44, -34), (sg * 30, -66), (0, -30)]), vol(cr, CLAVO, 6)) for sg in (-1, 1)]; elipse(cr, 0, -56, 30, 28); vol(cr, (170, 96, 56), 7)
def tablado(cr, t, momento="dia", dx=0.0):
    """Cubierta con el mar y el horizonte que suben y bajan."""
    b = 26 * math.sin(t * 1.6); capa(cr, cielo_mar, 1010, momento, dy=b, dx=dx); oleaje(cr, 1040 + b, t, amp=12); capa(cr, cubierta, SUELO)
def mastil(cr, x, w=90, cuero=0.0):
    caja(cr, x - w / 2, -300, w, 1600, 14); vol(cr, (180, 110, 62), 11)
    if cuero > 0: caja(cr, x - w / 2 - 16, 640, w + 32, 340 * cuero, 18); vol(cr, (214, 130, 90), 9); [linea(cr, [(x - w / 2 - 4, 680 + i * 60), (x + w / 2 + 4, 700 + i * 60)], 7, (250, 220, 170)) for i in range(int(5 * cuero))]

# ---------- escenas ----------
def puesto(cr, t, lt, d, huye=0.0):
    tablado(cr, t); mastil(cr, 990, 100)
    for i in range(3): marinero(cr, 60 + i * 105, 1330 + 14 * (i % 2), .72, t, i, "duda", (1, 0), mi=(-90, -240), md=(110, -250))
    barril(cr, 830, 1410, 1.75)
    if huye <= 0:
        rata(cr, 830, 1085, 1.25, t, "duda", (-1, .1), -1)
        with en(cr, 850, 1250, 1, .06 * math.sin(t * 4)): poli(cr, [(-140, -44), (130, -52), (138, 44), (-130, 50)]); vol(cr, (255, 236, 180), 8); texto(cr, "½ DUCADO", 0, 0, 46, "billete", ROJO, borde=0, fondo=0, maxw=230)
@e_
def sueldo(cr, t, lt, d):
    k = ramp(lt, .2, 1.0); a = .1 * math.sin(lt * 2.2) * (1 - k * .5)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 950):
        tablado(cr, t, "ocaso"); caja(cr, 515, 720, 50, 560, 12); vol(cr, (150, 86, 50), 9)
        with en(cr, 540, 730, 1, a):
            linea(cr, [(-330, 0), (330, 0)], 38); linea(cr, [(-330, 0), (330, 0)], 22, ORO)
            for sg in (-1, 1):
                with en(cr, sg * 310, 0, 1, -a): linea(cr, [(0, 0), (-120, 250)], 7); linea(cr, [(0, 0), (120, 250)], 7); suave(cr, [(-160, 250), (160, 250), (110, 310), (-110, 310)]); vol(cr, ORO, 8)
            with en(cr, -310, 0, 1, -a): rata(cr, 0, 252, .85, t, "chulo", (1, 0))
            with en(cr, 310, 0, 1, -a):
                for i in range(5):
                    q = ramp(lt, .3 + i * .18, .5 + i * .18)
                    if q > 0: caja(cr, -100, 204 - i * 48 - 200 * (1 - q), 200, 44, 8); vol(cr, (BLANCO, (255, 226, 170))[i % 2], 7); texto(cr, f"DÍA {i + 1}", 0, 226 - i * 48 - 200 * (1 - q), 32, "billete", INK, borde=0, fondo=0)
        tique(cr, 540, 1500, .9, "susto" if lt > 1 else "duda", (.5, -.9), t, mi=(-160, -400), md=(160, -400))
    rotulo(cr, "CASI 5 DÍAS", 540, 300, 120, "billete", -.03, (lt - .5) / .35, maxw=900)
@e_
def hambre(cr, t, lt, d):
    n = int(lerp(60, 99, ease(lt / (d * .8))))
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000, .02 * math.sin(t * 1.6)):
        capa(cr, cielo_mar, 860, "dia"); rayos(cr, 756, 800, (255, 250, 200), .12, 18, t * .15)
        oleaje(cr, 980, t, amp=16); nao(cr, 540 + 40 * math.sin(t * .5), 1110 + 14 * math.sin(t * 1.6), 1.15, .035 * math.sin(t * 1.4), t)
        tique(cr, 520, 1010 + 14 * math.sin(t * 1.6), .42, "agotado", (0, .4), t, sombra_=False, mi=(-150, -260), md=(150, -380), incl=.08 * math.sin(t))
        oleaje(cr, 1150, t, (20, 120, 196), 22, 2); oleaje(cr, 1330, t, (18, 104, 184), 26, 4, 480)
        for i in range(3): f = (t * .25 + i / 3) % 1; x = 1180 - 1300 * f; linea(cr, [(x - 40, 1420 + i * 90), (x, 1380 + i * 90), (x + 50, 1420 + i * 90)], 9, (120, 150, 190), .9, curva=True)
    rotulo(cr, f"DÍA {n}", 540, 300, 150, "billete", -.03, (lt - .1) / .35)
@e_
def galleta(cr, t, lt, d):
    with camara(cr, 1.05 + .07 * ease(lt / d), 560, 1050):
        capa(cr, bodega_nao, SUELO, blur=2)
        tique(cr, 330, 1450, 1.15, "duda" if lt < 1.3 else "asco", (.9, .4), t, mochila=False, mi=(-170, -240), md=(170, -330), gd="abierta", incl=-.12 * ramp(lt, 1.2, 1.6))
        caja(cr, 480, 1230, 760, 60, 14); vol(cr, MADERA, 10); caja(cr, 560, 1280, 60, 260, 8); vol(cr, osc(MADERA, .2), 9); caja(cr, 940, 1280, 60, 260, 8); vol(cr, osc(MADERA, .2), 9)
        suave(cr, [(760 + math.cos(TAU * i / 16) * (176 + 10 * (i % 2)), 1050 + math.sin(TAU * i / 16) * (166 + 10 * (i % 2))) for i in range(16)]); vol(cr, (232, 174, 92), 12)
        for i, (a, b) in enumerate(((-90, -50), (20, -100), (100, -10), (-20, 30), (60, 100), (-90, 80))):
            s = 18 * math.sin(t * 6 + i * 1.3); elipse(cr, 760 + a, 1050 + b, 26, 20); plano(cr, (120, 66, 40), 5); tubo(cr, [(760 + a, 1050 + b), (760 + a + 18 + s, 1050 + b - 30), (760 + a + s, 1050 + b - 66)], 20, (190, 230, 120), 6); elipse(cr, 760 + a + s, 1050 + b - 70, 15, 14); vol(cr, (190, 230, 120), 5); [(elipse(cr, 760 + a + s + sg * 6, 1050 + b - 73, 4, 5), plano(cr, INK)) for sg in (-1, 1)]
        for i in range(14): f = (t * .7 + i / 14) % 1; elipse(cr, 620 + (i * 71) % 290, 1130 + 100 * f, 9, 7); plano(cr, (240, 196, 120), 0, 1 - f)
        rata(cr, 960, 1700, .8, t, "picaro", (-1, -.4), -1) if lt > 2 else None
        for i in range(3): f = (t * .5 + i / 3) % 1; linea(cr, [(660 + i * 90 + 16 * math.sin(f * 9 + j), 860 - f * 160 - j * 26) for j in range(4)], 13, (170, 220, 90), .8 * (1 - f), curva=True)
    rotulo(cr, "POLVO Y GUSANOS", 540, 300, 110, "billete", -.03, (lt - .3) / .35, maxw=940)
@e_
def cuero(cr, t, lt, d):
    m = math.sin(t * 9)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 950):
        tablado(cr, t, "ocaso"); mastil(cr, 800, 130, 1.0)
        tira = [(400, 900), (560, 940 + 16 * m), (740, 860)]
        marinero(cr, 960, 1400, .9, t, 1, "agotado", (-1, 0), mi=(-170, -420), md=(120, -240), gi="agarra")
        tique(cr, 330, 1450, 1.15, "enfado", (1, 0), t, mi=(60, -430), md=(110, -440 + 6 * m), gi="agarra", gd="agarra", incl=-.14 - .04 * m)
        tubo(cr, tira, 44, (214, 130, 90), 9)
        with en(cr, 610, 1330): elipse(cr, 0, 0, 120, 34); vol(cr, (150, 86, 50), 9); suave(cr, [(-104, -4), (-40, -80), (10, -96), (60, -66), (104, -4)]); vol(cr, (244, 206, 130), 8); texto(cr, "SERRÍN", 0, 62, 44, "billete", BLANCO, fondo=.04)
    rotulo(cr, "MENÚ: CUERO", 540, 300, 120, "billete", .03, (lt - .3) / .35, maxw=900)
@e_
def encias(cr, t, lt, d):
    if lt < d * .55:
        with camara(cr, 1.75 + .12 * ease(lt / d), 540, 930):
            capa(cr, bodega_nao, SUELO, blur=5); tique(cr, 540, 1510, 1.1, "agotado", (0, .2), t, mochila=False, mi=(-60, -330), md=(76, -335), gc=.04 * math.sin(t * 3))
            with en(cr, 546, 975 + 3 * math.sin(t * 8)):
                caja(cr, -74, -44, 148, 92, 40); vol(cr, BOCA, 9); [(caja(cr, -62, q, 124, 26, 12), vol(cr, (255, 90, 110), 6)) for q in (-38, 16)]; [(caja(cr, -52 + i * 28, -18, 20, 14, 4), plano(cr, (255, 246, 200), 4)) for i in range(4)]
            [halo(cr, 546 + sg * 70, 960, 70, (255, 40, 60), .35 + .15 * math.sin(t * 6)) for sg in (-1, 1)]
        rotulo(cr, "ESCORBUTO", 540, 300, 130, "billete", -.03, (lt - .3) / .35, maxw=920)
    else:
        u = lt - d * .55
        with camara(cr, 1.04 + .04 * ease(u / 2), 540, 1000):
            capa(cr, cielo_mar, 1010, "noche", dy=20 * math.sin(t)); oleaje(cr, 1040, t, (20, 70, 150), 12); capa(cr, cubierta, SUELO)
            for i in range(19):
                k = ramp(u, i * .05, i * .05 + .2); x = 130 + (i % 5) * 205 + (i // 15) * 0; y = 540 + (i // 5) * 135
                if i >= 15: x += 100
                if k > 0:
                    with en(cr, x, y + 8 * math.sin(t * 2 + i), .85 * rebote(k)): halo(cr, 0, 0, 90, (255, 230, 150), .45); cr.move_to(-62, 14); cr.curve_to(-70, -60, 70, -60, 62, 14); cr.close_path(); vol(cr, ((200, 70, 60), (60, 130, 200), (240, 180, 60), (120, 80, 170))[i % 4], 8); elipse(cr, 0, 16, 74, 18); vol(cr, (240, 226, 200), 7)
            tique(cr, 540, 1620, .85, "triste", (0, -.9), t, mi=(-40, -270), md=(40, -270))
        rotulo(cr, "19 HOMBRES", 540, 300, 130, "billete", .03, u / .3, maxw=920)
@e_
def magallanes(cr, t, lt, d):
    k = ramp(lt, d * .35, d * .6)
    with camara(cr, 1.04 + .08 * ease(lt / d), 600, 1000):
        capa(cr, playa_tropical, SUELO)
        nao(cr, 230, 930 + 6 * math.sin(t * 2), .42, .02 * math.sin(t), t)
        for i in range(9):                                                                 # lanzas que caen alrededor
            f = clamp((lt - .5 - i * .14) / .5); x = 560 + (i * 137) % 480; y = lerp(300, 1290 + (i * 53) % 130, f)
            if f > 0:
                with en(cr, x, y, 1, .35): linea(cr, [(0, 0), (0, -230)], 20); linea(cr, [(0, 0), (0, -230)], 10, (190, 130, 70)); poli(cr, [(-14, -4), (14, -4), (0, 34)]); vol(cr, METAL, 5)
        with en(cr, 760, 1400, 1.1, -.5 * k): magal(cr, 0, 0, 1, t, "normal" if lt < .8 else "susto" if k < 1 else "agotado", (-.6, 0), mi=(-150, -330), md=(150, -300), sombra_=False, cad=(0, lerp(-215, -150, k)), pi=(-70 - 30 * k, 0), pd=(70 + 40 * k, 0))
        tique(cr, 220, 1470, 1.0, "normal" if lt < .8 else "panico", (1, 0), t, mi=(-190, -430), md=(170, -440), incl=-.1 * k)
    rotulo(cr, "FILIPINAS, 1521", 540, 300, 110, "billete", -.03, (lt - .3) / .35, maxw=920)
@e_
def plan(cr, t, lt, d):
    u = lt - d * .5
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 950):
        capa(cr, bodega_nao, SUELO, blur=3)
        if u < 0:
            mundo(cr, 560, 830, 250, .4 * math.sin(t)); k = ramp(lt, .3, 1.0)
            linea(cr, [(380, 650), (380 + 360 * k, 650 + 360 * k)], 52); linea(cr, [(380, 650), (380 + 360 * k, 650 + 360 * k)], 32, ROJO)
            k2 = ramp(lt, .7, 1.4)
            if k2 > 0: linea(cr, [(740, 650), (740 - 360 * k2, 650 + 360 * k2)], 52); linea(cr, [(740, 650), (740 - 360 * k2, 650 + 360 * k2)], 32, ROJO)
            magal(cr, 860, 1470, .95, t, "enfado", (-.8, -.5), mi=(-170, -430), gi="señala", md=(130, -230)); tique(cr, 240, 1480, .95, "duda", (.8, -.6), t, mi=(-150, -240), md=(150, -330))
        else:
            for i in range(9): clavito(cr, 130 + (i * 211) % 860, 560 + (i * 97) % 340 + 14 * math.sin(t * 3 + i), .6, .5 * math.sin(i + t))
            halo(cr, 540, 860, 340, (255, 220, 120), .7); clavito(cr, 540, 900, 3.2, .12 * math.sin(t * 3)); tique(cr, 540, 1640, .85, "feliz", (0, -1), t, mi=(-170, -470), md=(170, -470))
    rotulo(cr, "NO ERA EL PLAN" if u < 0 else "CLAVO", 540, 300, 120, "billete", -.03, (lt - .3) / .35 if u < 0 else u / .3, maxw=920)
def manda(cr, t, lt, d):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000, .015 * math.sin(t * 1.6)):
        tablado(cr, t, "dia", dx=-14 * lt)
        elcano(cr, 720, 1400, 1.15, t, "chulo", (-.6, 0), md=(170, -470), gd="señala", ad=-.5, mi=(-120, -250))
        tique(cr, 330, 1430, 1.1, "susto" if lt > 1.6 else "normal", (.4, -1), t, mi=(-150, -250), md=(140, -300))
        for i in range(5):
            x = 130 + i * 205; f = clamp((lt - 1.5 - i * .22) / .7) if i < 4 else 0
            if f < 1: nao(cr, x, 660 + 500 * f * f + 8 * math.sin(t * 2 + i), .24, .9 * f + .03 * math.sin(t * 2 + i), t)
    rotulo(cr, "5 BARCOS" if lt < 2.6 else "QUEDA 1", 540, 300, 130, "billete", -.03, (lt - .3) / .35 if lt < 2.6 else (lt - 2.6) / .3, maxw=900)
@e_
def bomba(cr, t, lt, d):
    a = math.sin(t * 7); n = 1330 - 40 * ease(lt / d)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000, .03 * math.sin(t * 1.8)):
        capa(cr, bodega_nao, SUELO)
        for x, y, q in ((130, 760, 1), (930, 1010, -1), (180, 1060, 1)):
            elipse(cr, x, y, 34, 28); plano(cr, INK); p = [(x, y), (x + q * 110, y + 30), (x + q * 170, n)]; tubo(cr, p, 36 + 6 * math.sin(t * 20 + x), (120, 214, 255), 8)
        caja(cr, 600, 960, 110, 500, 16); vol(cr, (170, 100, 56), 10); [(caja(cr, 588, q, 134, 30, 8), vol(cr, METAL, 7)) for q in (1000, 1200)]
        with en(cr, 655, 970, 1, .28 * a): linea(cr, [(130, 0), (-230, 0)], 40); linea(cr, [(130, 0), (-230, 0)], 24, (214, 140, 80))
        hx, hy = 655 - 230 * math.cos(.28 * a), 970 - 230 * math.sin(.28 * a)
        tique(cr, 330, 1450, 1.12, "agotado", (.6, 0), t, mochila=False, mi=((hx - 330 - 26) / 1.12, (hy - 1450) / 1.12), md=((hx - 330 + 26) / 1.12, (hy - 1450) / 1.12), gi="agarra", gd="agarra", cad=(0, -205 - 16 * a), incl=.1)
        tubo(cr, [(710, 1030), (800, 1030), (840, 1140 + 10 * a)], 40, (120, 214, 255), 8); marinero(cr, 920, 1440, .95, t, 3, "panico", (-1, 0), mi=(-150, -330), md=(130, -330))
        gotas(cr, 340, 760, t, 4, 1.2); oleaje(cr, n, t * 1.5, (60, 170, 220), 12, a=.72)
    rotulo(cr, "SIN PARAR", 540, 300, 140, "billete", -.03, (lt - .3) / .35)
@e_
def caboverde(cr, t, lt, d):
    k = ramp(lt, 1.9, 2.3)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, playa_tropical, SUELO, dx=-30)
        for i in range(4): costal(cr, 640 + i * 90, 1290 + 20 * (i % 2), .8)
        for i in range(4): marinero(cr, 520 + i * 118, 1390 + 16 * (i % 2), .72, t, i, "feliz" if lt < 1.9 else "panico", (0, 0), mi=(-120, -240 - 190 * k), md=(120, -240 - 190 * k))
        if k > 0:
            for sg, x in ((1, 520), (-1, 1010)): portugues(cr, lerp(x - sg * 600, x, k), 1480, 1.0, t, "enfado", (sg, 0), mi=(-120, -260), md=(120, -260)); alabarda(cr, lerp(x - sg * 600, x, k) + sg * 60, 1330, 1.0, sg * .5)
        tique(cr, 170, 1500, 1.0, "feliz" if lt < 1.9 else "panico", (1, 0), t, incl=-.16 * k, mi=(-150, -260), md=(130, -300 - 160 * k)); costal(cr, 330, 1530, .6)
    rotulo(cr, "13 PRESOS", 540, 300, 140, "billete", -.03, (lt - 2.0) / .35)
@e_
def dia(cr, t, lt, d):
    q = lt > d * .62
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, playa_tropical, SUELO, blur=3)
        tique(cr, 290, 1450, 1.08, "susto" if q else "chulo", (1, -.1), t, md=(60, -330), mi=(-90, -330), gi="agarra", gd="agarra"); portugues(cr, 800, 1450, 1.08, t, "duda", (-1, -.1), md=(90, -330), mi=(-60, -330), gi="agarra", gd="agarra")
        hoja(cr, "MIÉ", 280, 1130, 1.0, .05 * math.sin(t * 5), AZUL); hoja(cr, "JUE", 810, 1130, 1.0 * rebote(ramp(lt, d * .6, d * .7)) if q else .01, -.05 * math.sin(t * 5), ROJO)
        if q: texto(cr, "?", 540, 830, 260, "billete", AMARILLO, giro=.1 * math.sin(t * 5))
    rotulo(cr, "¿QUÉ DÍA ES?", 540, 300, 125, "billete", -.03, (lt - .3) / .35, maxw=920)
@e_
def oeste(cr, t, lt, d):
    a = -TAU / 4 - lt / d * TAU * .85; r = 270
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 900):
        capa(cr, cielo_mar, 1500, "noche"); mundo(cr, 540, 900, r, lt * .8)
        cr.new_path(); cr.arc_negative(540, 900, r + 76, -TAU / 4, a); cr.set_dash([26, 22]); col(cr, BLANCO); cr.set_line_width(13); cr.stroke(); cr.set_dash([])
        with en(cr, 540 + math.cos(a) * (r + 30), 900 + math.sin(a) * (r + 30), .34, a + TAU / 4): nao(cr, 0, 0, 1, 0, t, ex=-1)
        s = -TAU / 4 - lt * 2.6; x, y = 540 + math.cos(s) * 440, 900 + math.sin(s) * 440; halo(cr, x, y, 150, (255, 240, 160), .9); elipse(cr, x, y, 56, 56); vol(cr, AMARILLO, 8); ojos(cr, x, y - 6, 15, "feliz")
        k = ramp(lt, d * .62, d * .95); tique(cr, 540, 1680, .8, "susto", (.4, -1), t, mi=(-170, -440), md=(170, -440), sombra_=False)
        if k > 0: hoja(cr, "MIÉ", lerp(540, 150, k), lerp(1180, 640, k), .8 * (1 - .2 * k), -.9 * k)
    rotulo(cr, "FALTA 1 DÍA", 540, 300, 130, "billete", -.03, (lt - d * .55) / .35, maxw=920)
@e_
def dieciocho(cr, t, lt, d):
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, puerto_sur, SUELO); nao(cr, 780, 1050 + 8 * math.sin(t * 2), .8, .02 * math.sin(t), t, (110, 70, 60)); caja(cr, 380, 1168, 900, 70, 0); vol(cr, (190, 150, 130), 9, som=.3)
        for i in range(3): marinero(cr, 560 + i * 165, 1370 + 20 * (i % 2), .8, t, i + 1, "agotado", (-.4, 0), mi=(-110, -230), md=(110, -230), incl=.06 * math.sin(t * 2 + i))
        tique(cr, 280, 1450, 1.1, "agotado", (.3, 0), t, mi=(-110, -230), md=(150, -500), incl=.07 * math.sin(t * 2.2))
        n = 243 - int(225 * ease((lt - .9) / (d * .55))); texto(cr, str(n), 290, 560, 200, "billete", AMARILLO if n > 18 else ROJO)
    rotulo(cr, "LLEGAN", 540, 300, 130, "billete", -.03, (lt - .2) / .35)
@e_
def cuenta(cr, t, lt, d):
    q = ramp(lt, d * .55, d * .7)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, puerto_sur, SUELO, blur=4)
        if q <= 0:
            for i, (n, x) in enumerate((("18", 210), ("17", 540), ("35", 870))):
                k = ramp(lt, .1 + i * .55, .35 + i * .55)
                if k > 0: caja(cr, x - 130, 700, 260, 250, 24); vol(cr, (AZUL, VERDE, ROJO)[i], 10); texto(cr, n, x, 825, 150 * rebote(k), "billete", BLANCO)
                if i and k > 0: texto(cr, "+="[i - 1], x - 165, 825, 110, "billete", AMARILLO)
            tique(cr, 540, 1680, .95, "duda", (0, -.9), t, mi=(-150, -260), md=(120, -420), gd="señala", ad=-1.4)
        else:
            for i in range(7):
                x, y = (150 + i * 260, 1130) if i < 4 else (280 + (i - 4) * 260, 1530)
                if i == 5: halo(cr, x, y - 260, 330, AMARILLO, .8); tique(cr, x, y - 26 * abs(math.sin(t * 6)), .82, "feliz", (0, 0), t, mi=(-170, -480), md=(170, -480))
                else: cr.push_group(); marinero(cr, x, y, .66, t, i, "triste", (0, .3), mi=(-100, -230), md=(100, -230)); cr.pop_group_to_source(); cr.paint_with_alpha(1 - .62 * q)
    rotulo(cr, "VUELVEN 35" if q <= 0 else "1 DE CADA 7", 540, 300, 130, "billete", -.03, (lt - .3) / .35 if q <= 0 else q, maxw=900)
@e_
def clavo(cr, t, lt, d):
    k = ramp(lt, .7, 1.5)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 950):
        capa(cr, puerto_sur, SUELO, blur=2); caja(cr, 515, 780, 50, 500, 12); vol(cr, (150, 86, 50), 9); a = -.2 * k + .012 * math.sin(t * 5)
        with en(cr, 540, 790, 1, a):
            linea(cr, [(-380, 0), (380, 0)], 44); linea(cr, [(-380, 0), (380, 0)], 26, ORO); costal(cr, -270, -14, 1.1, "clavo")
            for i in range(5): nao(cr, 170 + (i % 3) * 110 + (i // 3) * 50, -50 - (i // 3) * 130, .24, 0, t)
        for i in range(8): f = (t * .6 + i / 8) % 1; ducado(cr, 40 + (i * 47) % 300, 640 - 120 * f + 500 * f * f, 26, t * 5 + i)
        tique(cr, 540, 1560, .95, "susto", (-.6, -.9), t, mi=(-170, -420), md=(150, -300))
    rotulo(cr, "VALE MÁS", 540, 300, 140, "billete", .03, (lt - .4) / .35)

def rata_ini(cr, t, lt, d):
    with camara(cr, 1.12 - .06 * ease(lt / d), 600, 1050):
        puesto(cr, t, lt, d); tique(cr, 310, 1480, 1.12, "agotado" if lt < 1.8 else "feliz", (1, -.1), t, mi=(-130, -240), md=(200, -345), gd="agarra", ad=-.2); ducado(cr, 600, 1090, 50, .4 * math.sin(t * 3)); gotas(cr, 310, 740, t, 3, 1.1)
def bucle_(cr, t, lt, d):
    u = d * .5; f = max(0, lt - u)
    with camara(cr, 1.05 + .08 * ease(lt / d), 600, 1050):
        puesto(cr, t, lt, d, f)
        tique(cr, 310, 1480, 1.12, "agotado" if f <= 0 else "panico", (1, -.1), t, mi=(-110, -230) if f <= 0 else (90, -440), md=(130, -260) if f <= 0 else (200, -460), incl=.1 * ramp(f, 0, .3))
        if f > 0: rata(cr, 830 + 200 * f, 1085 - 260 * math.sin(clamp(f / 1.2) * math.pi), 1.25, t, "picaro", (1, 0), 1, True, .3); ducado(cr, 560, 1010 - 60 * f, 44, t * 6)
def _sc(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"]); return acabado(su)
    return sc
sc_rata, sc_bucle, sc_elcano = _sc(rata_ini), _sc(bucle_), _sc(manda)
