"""Escenas del Short Y10: ¿y si la Tierra entera cupiera en la palma de tu mano? (estilo con personaje, ver pj.py)"""
import os, math
from pj import *

NAME = "Y10_tierra_palma"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y10_tierra_palma_voz.json"
HOOK = "¿Y SI LA TIERRA CUPIERA EN TU MANO?"
ACCENT = ("TIERRA", "MANO", "CANICA", "AGUJERO", "NEGRO", "CAES", "FLOTAS", "ESTIRARTE", "LUNA", "ASPIRADORA")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 46.0; FLASH = 0.0; ENDY = 1300
SFX = dict(canica="pop", negra="boom", tiron="whoosh", billones="pop", adios="hit", rebobina="whoosh", suelo="boom", igual="pop", debajo=None, cae="whoosh", flota=None, estira="whoosh",
           decima="hit", luna="pop", orbita=None, satelites="pop", pesa="whoosh", masa="pop", final="hit")
e_ = esc(globals())

def manaza(cr, x, y, e=1.0, cierra=0.0, c=PIEL):
    """Palma abierta vista de frente, con la manga."""
    with en(cr, x, y, e):
        caja(cr, -130, 210, 260, 700, 40); pinta(cr, (62, 104, 196), 12); caja(cr, -150, 190, 300, 80, 30); pinta(cr, (46, 80, 160), 11)
        for dx, a, L in ((-150, -.42, 180), (-62, -.12, 230), (34, .08, 230), (122, .3, 190)):
            with en(cr, dx * .8, -30, 1, a): caja(cr, -42, -L * (1 - .6 * cierra), 84, L + 60, 42); pinta(cr, c, 11)
        caja(cr, -160, -60, 320, 290, 110); pinta(cr, c, 12)
        with en(cr, 150, 90, 1, .95): caja(cr, -44, -190 * (1 - .3 * cierra), 88, 230, 44); pinta(cr, c, 11)
        caja(cr, -148, -30, 290, 240, 100); col(cr, c); cr.fill(); cr.new_sub_path(); cr.arc(110, 140, 110, TAU * .47, TAU * .68); col(cr, osc(c, .72)); cr.set_line_width(9); cr.stroke()

@e_
def mano(cr, t, lt, d):
    with camara(cr, lt, d, 1, 1.08, 540, 1100): espacio(cr, t); manaza(cr, 540, 1330, 1.25); tierra(cr, 540, 1080 + 12 * math.sin(t * 4), 165, t * 3)

@e_
def canica(cr, t, lt, d):
    cuarto(cr, (110, 190, 170)); tierra(cr, 380, 960, 165, t * 3); elipse(cr, 760, 960, 165, 165); pinta(cr, (120, 220, 200), 11); cr.save(); elipse(cr, 760, 960, 158, 158); cr.clip()
    for i, c in enumerate((ROJO, AMBAR, BLANCO)): cr.move_to(600, 900 + i * 50); cr.curve_to(700, 780 + i * 50, 820, 1120 + i * 40, 930, 940 + i * 50); col(cr, c); cr.set_line_width(24); cr.stroke()
    cr.restore(); elipse(cr, 705, 895, 34, 22); col(cr, BLANCO, .8); cr.fill(); cartel(cr, "1,8 cm", 540, 640, lt - d * .3, 90)

@e_
def negra(cr, t, lt, d):
    k = ramp(lt, d * .2, d * .5)
    with camara(cr, lt, d, 1, 1.12, 540, 1050, 8 * k): espacio(cr, t, (20, 10, 40), (110, 40, 110)); manaza(cr, 540, 1370, 1.2); tierra(cr, 540, 1070, 160 * (1 - k) + 1, t * 6) if k < .98 else None; hoyo(cr, 540, 1070, 92 * k + .5, t) if k > .1 else None

@e_
def tiron(cr, t, lt, d):
    k = ramp(lt, d * .2, d); espacio(cr, t, (30, 14, 50), (90, 36, 100))
    for i in range(24): a = TAU * i / 24; f = 1 - (lt * 1.4 + i * .37) % 1; linea(cr, [(790 + math.cos(a) * 700 * f, 850 + math.sin(a) * 700 * f), (790 + math.cos(a) * (700 * f + 90), 850 + math.sin(a) * (700 * f + 90))], 7, BLANCO, .5 * f)
    hoyo(cr, 790, 850, 70, t); dumi(cr, 330, 1600, 1.25, "panico", (1, -.3), t, giro=.12 + .25 * k, md=(230 + 40 * k, -430 - 40 * k), mi=(-90, -260))

@e_
def billones(cr, t, lt, d):
    grad(cr, (236, 96, 70), (150, 34, 70)); n = "40.000.000.000.000"; q = max(2, int(len(n) * ramp(lt, .2, d * .6))); texto(cr, n[:q], 540, 720, 84, AMBAR, 18)
    dumi(cr, 260, 1560, 1.05, "grito", (1, 0), t, giro=.2, md=(180, -400)); hoyo(cr, 850, 1060, 60, t); linea(cr, [(420, 1150), (780, 1150)], 24); linea(cr, [(420, 1150), (780, 1150)], 10, BLANCO); texto(cr, "1 m", 600, 1080, 66)

@e_
def adios(cr, t, lt, d):
    k = ramp(lt, d * .25, d * .5); espacio(cr, t, (30, 14, 50), (90, 36, 100)); hoyo(cr, 700, 850, 80, t)
    if k < 1: dumi(cr, lerp(330, 700, k), lerp(1600, 880, k), lerp(1.2, .05, k), "panico", (1, 0), t, giro=.3 + 5 * k, md=(200, -480), estira=1 + .8 * k)
    else: estallido(cr, 700, 850, 190, 1 - ramp(lt, d * .5, d * .75), AMBAR); texto(cr, "GLUP", 380, 1080, 110, BLANCO, 20, -.12, rebote((lt - d * .55) / .3))

@e_
def rebobina(cr, t, lt, d):
    if lt < d * .42:
        grad(cr, (40, 60, 110), (20, 26, 60)); [(cr.rectangle(-20, (i * 190 + lt * 1500) % 2000 - 60, 1200, 40), col(cr, BLANCO, .09), cr.fill()) for i in range(10)]
        for dx in (0, 210): x = 330 + dx - 30 * math.sin(lt * 12); poli(cr, [(x + 200, 780), (x, 930), (x + 200, 1080)]); pinta(cr, AMBAR, 13)
    else: cuarto(cr); ventana(cr, 90, 590, 270, 300, False); dumi(cr, 600, 1690, 1.45, "chulo", (0, 0), t, traje="pijama", md=(150, -300)); taza(cr, 600 + 1.45 * 150 + 14, 1690 - 1.45 * 292, 1, t)

def vacio(cr, t): espacio(cr, t, (24, 20, 64), (96, 70, 160))

@e_
def suelo(cr, t, lt, d):
    k = ramp(lt, d * .3, d * .6); vacio(cr, t); r = lerp(1500, 6, k)
    if k < 1: tierra(cr, 540, lerp(1560 + 1500, 1800, k), r, t * .3, w=11)
    else: hoyo(cr, 540, 1800, 12, t, False)
    dumi(cr, 540, 1570, 1.2, "normal" if k < .4 else "susto", (0, .9), t, traje="pijama")

@e_
def igual(cr, t, lt, d):
    vacio(cr, t)
    for x, s in ((290, "ANTES"), (790, "AHORA")): texto(cr, s, x, 590, 56, AMBAR, 12); dumi(cr, x, 1010, .62, "normal" if x < 500 else "duda", (0, .8), t, traje="pijama")
    tierra(cr, 290, 1230, 215, t); hoyo(cr, 790, 1230, 13, t, False); [flecha(cr, x, 1035, x, 1195 if x > 500 else 1160, 20, ROJO, rebote((lt - .4) / .3)) for x in (290, 790)]; linea(cr, [(540, 560), (540, 1480)], 8, BLANCO, .4)
    if lt > d * .5: cartel(cr, "IGUAL", 540, 1540, lt - d * .5, 90, (84, 200, 130))

@e_
def debajo(cr, t, lt, d):
    vacio(cr, t); dumi(cr, 540, 1560, 1.25, "duda" if lt < d * .5 else "panico", (0, 1) if lt < d * .5 else (0, 0), t, traje="pijama", cabeza=(0, 14), piernas=.3 * math.sin(lt * 14))

@e_
def cae(cr, t, lt, d):
    vacio(cr, t)
    for i in range(30): f = (t * 2.6 + i * .618) % 1; x = (i * 197) % 1080; y = 2100 - f * 2400; linea(cr, [(x, y), (x, y + 240)], 8, BLANCO, .55)
    dumi(cr, 540 + 14 * math.sin(lt * 21), 1560, 1.4, "grito", (0, .9), t, traje="pijama", mi=(-210, -520 + 30 * math.sin(lt * 25)), md=(210, -520 - 30 * math.sin(lt * 25)), piernas=.8, giro=.06 * math.sin(lt * 9))

@e_
def flota(cr, t, lt, d):
    vacio(cr, t); a = .5 * math.sin(lt * .9) - .25
    with en(cr, 540, 960 + 24 * math.sin(lt * 2), 1, a): dumi(cr, 0, 480, 1.3, "feliz", t=t, traje="pijama", mi=(-190, -390), md=(190, -350), piernas=.6)
    taza(cr, 860 + 14 * math.sin(lt * 2), 1010 - 24 * lt, .9, t); cartel(cr, "15 MINUTOS", 540, 590, lt - .3, 84)

@e_
def estira(cr, t, lt, d):
    espacio(cr, t, (30, 14, 50), (120, 40, 100)); k = ramp(lt, d * .45, d); hoyo(cr, 540, 1600, 46, t); dumi(cr, 540, 1430, 1.0, "normal" if k < .1 else "panico", (0, 1), t, traje="pijama", estira=1 + .55 * k, mi=(-120 + 60 * k, -190), md=(120 - 60 * k, -190)); cartel(cr, "25 km", 860, 700, lt - d * .3, 76)

@e_
def decima(cr, t, lt, d):
    import pj; k = lt < d * .5; espacio(cr, t, (30, 14, 50), (120, 40, 100))
    if lt < .22:
        with en(cr, 540, 1200, 1): dumi(cr, 0, 400, .35, "panico", (0, 1), t, traje="pijama", estira=5)
    pj.reloj(cr, 540, 900, 230, .1, ROJO, "0,1"); 

@e_
def luna_(cr, t, lt, d):
    vacio(cr, t); x = 540; r = 280; luna(cr, x, 930, r); 
    with en(cr, x, 960, 1.35):
        for sg in (-1, 1): elipse(cr, sg * 52, -20, 36, 42); pinta(cr, BLANCO, 7); elipse(cr, sg * 52 + 14 * math.sin(lt * 3), -20, 15, 17); col(cr, INK); cr.fill()
        cr.new_sub_path(); cr.arc(0, 26, 36, .4, TAU / 2 - .4); col(cr, INK); cr.set_line_width(10); cr.stroke()
sc_luna = globals().pop("sc_luna_")

def orbitando(cr, t, r, ry, a, cosa):
    elipse(cr, 540, 930, r, ry); col(cr, BLANCO, .45); cr.set_line_width(7); cr.set_dash([22, 20]); cr.stroke(); cr.set_dash([])
    x, y = 540 + r * math.cos(a), 930 + ry * math.sin(a); cosa(x, y)

@e_
def orbita(cr, t, lt, d): vacio(cr, t); hoyo(cr, 540, 930, 34, t); orbitando(cr, t, 400, 210, lt * 1.9 + 2.6, lambda x, y: luna(cr, x, y, 82))

def satelite(cr, x, y, e, giro):
    with en(cr, x, y, e, giro):
        for sg in (-1, 1): linea(cr, [(0, 0), (sg * 60, 0)], 14); cr.rectangle(sg * 100 - 50, -34, 100, 68); pinta(cr, (62, 104, 196), 7); linea(cr, [(sg * 100, -34), (sg * 100, 34)], 5)
        caja(cr, -36, -44, 72, 88, 12); pinta(cr, AMBAR, 8); elipse(cr, 0, 0, 16, 16); pinta(cr, CIAN, 6)

@e_
def satelites(cr, t, lt, d):
    vacio(cr, t); hoyo(cr, 540, 930, 34, t)
    for i, (r, ry) in enumerate(((210, 120), (320, 190), (420, 270))): orbitando(cr, t, r, ry, lt * (2.6 - .5 * i) + i * 2.2, lambda x, y: satelite(cr, x, y, .75, .3 * i))

@e_
def pesa(cr, t, lt, d):
    if lt < d * .55:
        grad(cr, (90, 190, 180), (50, 130, 150)); cr.move_to(300, 1130); cr.curve_to(120, 700, 560, 560, 640, 900)
        for w, c in ((66, INK), (44, GRIS)): cr.move_to(300, 1130); cr.curve_to(120, 700, 560, 560, 640, 900); col(cr, c); cr.set_line_width(w); cr.stroke()
        poli(cr, [(190, 1120), (410, 1120), (450, 1190), (150, 1190)]); pinta(cr, INK, 8); caja(cr, 540, 880, 360, 290, 90); pinta(cr, ROJO, 13); [(elipse(cr, x, 1175, 52, 52), pinta(cr, INK, 0)) for x in (620, 830)]; hoyo(cr, 720, 1015, 50, t, False)
        if lt > d * .28: [linea(cr, p, w, c) for w, c in ((74, INK), (46, ROJO)) for p in ([(260, 660), (840, 1200)], [(840, 660), (260, 1200)])]
    else:
        grad(cr, (90, 80, 170), (50, 40, 110)); f = lt - d * .55; k = .16 * math.exp(-3 * f) * math.sin(f * 14) + .28
        poli(cr, [(540, 800), (470, 1190), (610, 1190)]); pinta(cr, GRIS, 12)
        with en(cr, 540, 800, 1, -k):
            caja(cr, -400, -16, 800, 32, 14); pinta(cr, AMBAR, 10); hoyo(cr, -330, -56, 34, t, False)
            with en(cr, 320, -20, .42): dumi(cr, 0, 0, 1, "susto", (-1, 0), t)

@e_
def masa(cr, t, lt, d):
    espacio(cr, t)
    if lt < d * .35: tierra(cr, 540, 930, 260, t); cartel(cr, "NO", 540, 930, lt - .25, 200, ROJO, BLANCO, -.1)
    else:
        solecito(cr, 900, 860, 330, t); tierra(cr, 260, 930, 34, t, w=5); 
        for sg in (-1, 1): elipse(cr, 860 + sg * 72, 830, 46, 54); pinta(cr, BLANCO, 8); elipse(cr, 860 + sg * 72 - 20, 836, 19, 21); col(cr, INK); cr.fill()
        cr.new_sub_path(); cr.arc(850, 900, 52, .3, TAU / 2 - .5); col(cr, INK); cr.set_line_width(12); cr.stroke()
        texto(cr, "TIERRA", 240, 1030, 54, BLANCO, 12)

@e_
def final(cr, t, lt, d):
    with camara(cr, lt, d, 1.06, 1, 540, 1100): k = 1 - ramp(lt, .1, .8); espacio(cr, t); manaza(cr, 540, 1330, 1.25, k); tierra(cr, 540, 1080 + 12 * math.sin(t * 4), 165 * (1 - .6 * k), t * 3)
