"""Escenas del Short Y9: ¿y si un agujero negro diminuto te atravesara ahora mismo? (estilo con personaje, ver pj.py)"""
import os, math
from pj import *

NAME = "Y9_agujero_diminuto"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y9_agujero_diminuto_voz.json"
HOOK = "¿Y SI UN AGUJERO NEGRO DIMINUTO TE ATRAVESARA?"
ACCENT = ("AGUJERO", "NEGRO", "PROTÓN", "BALA", "ASTEROIDE", "ÁTOMO", "CAFÉ", "TRILLÓN", "ESPALDA", "ESPAGUETI")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 52.0; FLASH = 0.0; ENDY = 1300
SFX = dict(nada="pop", montana="whoosh", veloz="whoosh", cruza="hit", traga=None, cafe="pop", gordo="boom", asteroide="whoosh", atomo="pop", onda="boom", bala="hit", mito="pop",
           fisico="whoosh", cerebro="pop", humanidad="whoosh", trillon="pop", edad=None, existen="whoosh", tranqui="pop", final="boom")
e_ = esc(globals())
COCINA = (250, 176, 96)

def cocina(cr, t, vent=True):
    cuarto(cr, COCINA, (120, 82, 120))
    if vent: ventana(cr, 90, 600, 250, 280, False)
    caja(cr, 780, 560, 260, 210, 12); pinta(cr, (86, 160, 170), 10); linea(cr, [(910, 560), (910, 770)], 8)
def mesa(cr, y=1500): caja(cr, -60, y, 1200, 56, 12); pinta(cr, (150, 96, 66), 10); [(cr.rectangle(x, y + 56, 60, 700), pinta(cr, (120, 74, 52), 9)) for x in (90, 930)]
def traza(cr, k, y0=1230, y1=1080, c=(190, 130, 255), w=16):
    if k <= 0: return
    x = lerp(-80, 1160, k); y = lerp(y0, y1, k); linea(cr, [(-80, y0), (x, y)], w + 12, INK, .8); linea(cr, [(-80, y0), (x, y)], w, c); hoyo(cr, x, y, 17, disco=False)

@e_
def zas(cr, t, lt, d):
    with camara(cr, lt, d, 1.0, 1.08, 540, 1050, 7 * max(0, 1 - lt / .5)):
        cocina(cr, t); traza(cr, 1, 1500, 1390); dumi(cr, 540, 1690, 1.45, "panico" if lt > .35 else "susto", (0, .9), t, md=(180, -330), mi=(-170, -330)); 
        estallido(cr, 655, 1432, 74, rebote(lt / .25 + .5), (190, 130, 255), BLANCO, 9, lt); estallido(cr, 430, 1455, 54, rebote(lt / .25 + .5), (190, 130, 255), BLANCO, 9, -lt); taza(cr, 800, 1470, 1.1, t)

@e_
def nada(cr, t, lt, d):
    cocina(cr, t); k = lt > d * .5; dumi(cr, 540, 1690, 1.5, "chulo" if k else "duda", (0, .8) if not k else (0, 0), t, mi=(-40, -250) if not k else (-190, -330), md=(120, -190) if not k else (190, -330))
    if not k: elipse(cr, 505, 1290, 5, 5); col(cr, INK); cr.fill()

@e_
def montana(cr, t, lt, d):
    grad(cr, (120, 200, 240), (220, 240, 246), 0, 1500); k = ramp(lt, d * .5, d * .68); e = lerp(1, .03, k)
    if k < 1:
        with en(cr, 540, 1180, e):
            for x, h, w in ((-240, 330, 300), (250, 280, 280), (0, 540, 420)): poli(cr, [(x - w, 60), (x, -h), (x + w, 60)]); pinta(cr, (120, 110, 150), 11); q = h * .3; ww = w * .3 * h / (h + 60); poli(cr, [(x, -h), (x + ww, -h + q), (x + ww * .3, -h + q * .75), (x - ww * .2, -h + q * 1.1), (x - ww, -h + q)]); pinta(cr, BLANCO, 8)
    if k > .5:
        hoyo(cr, 540, 1000, 14, t, False); elipse(cr, 540, 1000, 150, 150); col(cr, INK); cr.set_line_width(20); cr.stroke(); linea(cr, [(650, 1110), (780, 1240)], 46); elipse(cr, 540, 1000, 150, 150); col(cr, BLANCO, .25); cr.fill()
        cartel(cr, "COMO UN PROTÓN", 540, 640, lt - d * .66, 72)

@e_
def veloz(cr, t, lt, d):
    espacio(cr, t); 
    for i in range(34): f = (t * 3.2 + i * .618) % 1; y = (i * 173) % 1920; x = 1300 - f * 1700; linea(cr, [(x, y), (x + 230, y)], 7, BLANCO, .5)
    m = 9 * math.sin(lt * 50); poli(cr, [(420, 900 + m), (1180, 800), (1180, 1080)]); col(cr, (190, 130, 255), .5); cr.fill(); hoyo(cr, 420, 940 + m, 92, t); cartel(cr, "200 km/s", 540, 620, lt - .2, 100)

@e_
def cruza(cr, t, lt, d):
    import pj
    cocina(cr, t); dumi(cr, 340, 1650, 1.4, "normal" if lt < .5 else "duda", (1, 0), t); traza(cr, ramp(lt, .3, .5), 1330, 1230); pj.reloj(cr, 790, 960, 190, .002, ROJO); cartel(cr, "0,000002 s", 700, 650, lt - .5, 74)

@e_
def traga(cr, t, lt, d):
    grad(cr, (150, 90, 200), (70, 40, 130)); f = lt * 1.2 % 1
    hoyo(cr, 540, 930, 150, t); 
    for sg in (-1, 1): elipse(cr, 540 + sg * 55, 900, 36, 42); pinta(cr, BLANCO, 0); elipse(cr, 540 + sg * 55 + 16, 906, 15, 17); col(cr, INK); cr.fill()
    cr.new_sub_path(); cr.arc(540, 1010, 34, TAU / 2 + .4, TAU - .4); col(cr, BLANCO); cr.set_line_width(10); cr.stroke(); x = lerp(980, 700, f); elipse(cr, x, 930, 13, 13); pinta(cr, PIEL, 5)

@e_
def cafe(cr, t, lt, d):
    cocina(cr, t); k = ramp(lt, .1, .7); dumi(cr, 540, 1690, 1.5, "feliz", t=t, md=(150 - 50 * k, -300 - 20 * k)); taza(cr, 540 + 1.5 * (150 - 50 * k) + 14, 1690 - 1.5 * (292 + 20 * k), 1.05, t); mesa(cr, 1610)

@e_
def gordo(cr, t, lt, d):
    with camara(cr, lt, d, 1, 1.1, 540, 950, 6): grad(cr, (190, 40, 60), (90, 16, 50)); rayos(cr, 540, 930, AMBAR, t, 480, 26, .35); hoyo(cr, 540, 930, 190 * rebote(lt / .4), t)

def asteroide(cr, x, y, r, t):
    with en(cr, x, y, 1, t * .25):
        poli(cr, [(r * (1 + .13 * math.sin(i * 2.7)) * math.cos(TAU * i / 13), r * (.86 + .13 * math.sin(i * 3.9)) * math.sin(TAU * i / 13)) for i in range(13)]); pinta(cr, (158, 136, 124), 12)
        for a, b, q in ((-.4, -.3, .2), (.3, .2, .26), (-.1, .5, .15), (.4, -.45, .13)): elipse(cr, a * r, b * r, q * r, q * r * .85); pinta(cr, (120, 100, 94), 7)

@e_
def asteroide_(cr, t, lt, d):
    espacio(cr, t); asteroide(cr, 540, 900, 290 * rebote(lt / .5), t); 
    if lt > d * .45: linea(cr, [(250, 1200 - 20), (830, 1180)], 26); linea(cr, [(250, 1180), (830, 1180)], 11, AMBAR); cartel(cr, "5 km", 540, 600, lt - d * .45, 90)
sc_asteroide = globals().pop("sc_asteroide_")

@e_
def atomo(cr, t, lt, d):
    grad(cr, (30, 120, 140), (14, 50, 90))
    for i in range(3):
        with en(cr, 540, 920, 1, i * TAU / 6 + .2):
            for w, c in ((20, INK), (9, CIAN)): elipse(cr, 0, 0, 380, 130); col(cr, c); cr.set_line_width(w); cr.stroke()
            a = t * 3 + i * 2; elipse(cr, 380 * math.cos(a), 130 * math.sin(a), 30, 30); pinta(cr, AMBAR, 8)
    hoyo(cr, 540, 920, 15, t, False); flecha(cr, 760, 660, 572, 890, 18, ROJO, rebote((lt - d * .35) / .35)); 
    if lt > d * .35: texto(cr, "AQUÍ", 800, 620, 70, BLANCO, 14)

@e_
def onda(cr, t, lt, d):
    with camara(cr, lt, d, 1, 1.05, 540, 1050, 13 * ramp(lt, d * .3, d * .4) * (1 - ramp(lt, d * .5, d))):
        cocina(cr, t); k = ramp(lt, d * .2, d * .34); dumi(cr, 540, 1690, 1.5, "normal" if k < .5 else "dolor", (-1, .5) if k < .5 else (0, 0), t, giro=.12 * k, inf=.25 * k * (1 + .5 * math.sin(lt * 30)) * (1 - ramp(lt, d * .5, d)))
        traza(cr, k, 1360, 1260, (255, 150, 60), 24)
        if k >= .5:
            for i in range(4):
                r = ((lt - d * .3) * 520 + i * 120) % 640; elipse(cr, 540, 1310, r, r * .8); col(cr, BLANCO, .8 * (1 - r / 640)); cr.set_line_width(20); cr.stroke()

@e_
def bala(cr, t, lt, d):
    grad(cr, (240, 110, 70), (170, 40, 70)); x = lerp(-300, 470, rebote(lt / .45)); 
    for i in range(5): y = 850 + i * 45; linea(cr, [(x - 330 - 40 * (i % 2), y), (x - 160, y)], 13, BLANCO, .7)
    cr.move_to(x - 130, 830); cr.line_to(x + 120, 830); cr.curve_to(x + 260, 840, x + 330, 910, x + 340, 940); cr.curve_to(x + 330, 970, x + 260, 1040, x + 120, 1050); cr.line_to(x - 130, 1050); cr.close_path(); pinta(cr, (226, 164, 74), 13); cr.rectangle(x - 80, 830, 30, 220); pinta(cr, (180, 118, 50), 8)
    if lt > .4: cartel(cr, "≈", 860, 700, lt - .4, 110)

@e_
def mito(cr, t, lt, d):
    grad(cr, (70, 60, 140), (40, 30, 90)); hoyo(cr, 830, 760, 80, t); dumi(cr, 400, 1500, .95, "susto", (1, -1), t, estira=1.35, mi=(-120, -330), md=(150, -520), giro=.18)
    if lt > d * .45: [linea(cr, p, w, c) for w, c in ((74, INK), (46, ROJO)) for p in ([(260, 660), (840, 1200)], [(840, 660), (260, 1200)])]

@e_
def fisico(cr, t, lt, d):
    cuarto(cr, (90, 150, 130)); caja(cr, 480, 600, 540, 440, 14); pinta(cr, (40, 80, 70), 14); texto(cr, "2025", 750, 690, 80, AMBAR, 0); linea(cr, [(540, 800), (540 + 420 * ramp(lt, .2, 1), 800)], 8, BLANCO); linea(cr, [(540, 860), (540 + 330 * ramp(lt, .6, 1.4), 860)], 8, BLANCO)
    hoyo(cr, 860, 950, 24, t, False); linea(cr, [(560, 950), (560 + 260 * ramp(lt, 1, 1.8), 950)], 8, CIAN); dumi(cr, 280, 1650, 1.4, "chulo", (1, -.3), t, traje="bata", md=(170, -470 + 18 * math.sin(lt * 9)), color=(226, 170, 200))

@e_
def cerebro(cr, t, lt, d):
    grad(cr, (90, 60, 150), (50, 30, 100)); k = ramp(lt, d * .5, d * .75)
    with en(cr, 300, 930, 1 + .02 * math.sin(lt * 6)):
        for a, b, r in ((-90, 10, 100), (90, 10, 100), (-50, -70, 100), (50, -70, 100), (0, 40, 110)): elipse(cr, a, b, r, r * .85); pinta(cr, (250, 150, 170), 11)
        elipse(cr, 0, -14, 142, 92); col(cr, (250, 150, 170)); cr.fill(); [linea(cr, [(x, -90), (x + 22, -50), (x - 12, -10), (x + 18, 40)], 9, (190, 90, 120)) for x in (-90, -5, 80)]
        for sg in (-1, 1): elipse(cr, sg * 40, 20, 24, 28); pinta(cr, BLANCO, 6); elipse(cr, sg * 40 + 9, 20, 9, 10); col(cr, INK); cr.fill()
    hoyo(cr, 780, 930, lerp(24, 112, k), t); cartel(cr, "x 50", 780, 640, lt - d * .55, 110)

@e_
def humanidad(cr, t, lt, d):
    k = lt > d * .4
    if not k: cocina(cr, t); dumi(cr, 540, 1690, 1.5, "susto", (0, 0), t, mi=(-60, -390), md=(60, -390))
    else:
        grad(cr, (90, 190, 190), (50, 130, 160)); C = (PIEL, (140, 206, 230), (226, 170, 200), (170, 210, 120), (250, 150, 110))
        for f in range(5):
            for c in range(6 + f % 2):
                with en(cr, 60 + c * 192 - (f % 2) * 96, 720 + f * 250 + 12 * math.sin(t * 6 + c + f), .74): cara(cr, ("normal", "feliz", "duda", "susto")[(c * 3 + f) % 4], (0, 0), t + c * .7 + f, color=C[(c + 2 * f) % 5])

@e_
def trillon(cr, t, lt, d):
    espacio(cr, t); k = ramp(lt, 0, d * .7); n = int(1 + 17 * k); s = "1" + "0" * n; s = "".join(("." if i and (len(s) - i) % 3 == 0 else "") + ch for i, ch in enumerate(s))
    p = s.split("."); [texto(cr, ".".join(p[i:i + 4]) + ("." if i + 4 < len(p) else ""), 540, 800 + i // 4 * 130, 108, AMBAR, 18) for i in range(0, len(p), 4)]; texto(cr, "AÑOS", 540, 1090, 80)

@e_
def edad(cr, t, lt, d):
    espacio(cr, t); w = 800; caja(cr, 140, 790, w, 90, 40); pinta(cr, (60, 50, 110), 12); k = rebote(lt / .4); caja(cr, 146, 796, max(16, 20 * k), 78, 8); pinta(cr, AMBAR, 0)
    texto(cr, "UN GOLPE", 780, 720, 56, BLANCO, 12); flecha(cr, 250, 1090, 166, 905, 18, AMBAR, k); texto(cr, "EDAD DEL UNIVERSO", 480, 1140, 56, AMBAR, 12)

@e_
def existen(cr, t, lt, d):
    grad(cr, (24, 22, 60), (60, 44, 110)); estrellas(cr, t); x = 540 + 230 * math.sin(lt * 1.5); cr.move_to(434, 1250); cr.line_to(x - 190, 640); cr.line_to(x + 190, 640); cr.close_path(); col(cr, (255, 246, 190), .4); cr.fill()
    dumi(cr, 330, 1640, 1.3, "duda", ((x - 330) / 300, -.9), t, md=(80, -300)); texto(cr, "?", x, 760, 200, BLANCO, 20, .1 * math.sin(t * 5))

@e_
def tranqui(cr, t, lt, d):
    cocina(cr, t, False); mesa(cr, 1180)
    with camara(cr, lt, d, 1, 1.15, 540, 1000): taza(cr, 520, 1175, 3.4, t); 
    texto(cr, "!", 860, 830, 200, AMBAR, 20, .15 * math.sin(lt * 10))

@e_
def final(cr, t, lt, d):
    k = ramp(lt, d * .3, d * .4)
    with camara(cr, lt, d, 1, 1.08, 540, 1050, 5 * k): cocina(cr, t); dumi(cr, 540, 1740, 1.45, "susto" if k else "normal", (-1, .2) if k else (0, 0), t, md=(120, -190), mi=(-110, -190)); hoyo(cr, 210, 1130, 40 * rebote((lt - d * .35) / .3), t) if k else None
