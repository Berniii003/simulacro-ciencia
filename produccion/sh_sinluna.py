"""Escenas del Short Y8: ¿y si la Luna desapareciera? (estilo con personaje, ver pj.py)"""
import os, math
from pj import *

NAME = "Y8_sin_luna"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y8_sin_luna_voz.json"
HOOK = "¿Y SI LA LUNA DESAPARECIERA ESTA NOCHE?"
ACCENT = ("LUNA", "DESAPARECIERA", "OSCURIDAD", "TERCIO", "SOL", "PEONZA", "CABECEAR", "TUMBADA", "CENTÍMETROS", "ALEJA")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 44.0; FLASH = 0.0; ENDY = 1300
SFX = dict(oscuro="boom", venus="pop", playa="whoosh", tercio="pop", solmar=None, tortuga="pop", perdida=None, coral="whoosh", planton="pop", lunes="hit", lento="whoosh",
           peonza="pop", estaciones=None, cabeceo="whoosh", tumbada="boom", polos="pop", dudas="hit", seva="whoosh", cm="pop", final=None)
e_ = esc(globals())

def noche(cr, t, c0=(16, 16, 52), c1=(70, 52, 120)): grad(cr, c0, c1, 0, 1500); estrellas(cr, t)
def azotea(cr):
    cr.rectangle(-300, 1500, 1700, 900); pinta(cr, (150, 84, 80), 10); [linea(cr, [(-300, y), (1400, y)], 5, (112, 58, 60)) for y in (1590, 1680, 1770, 1860)]
    cr.rectangle(-300, 1470, 1700, 46); pinta(cr, (214, 196, 176), 9)

@e_
def falta(cr, t, lt, d):
    noche(cr, t); k = ramp(lt, d * .13, d * .24)
    with camara(cr, lt, d, 1, 1.07, 540, 1000):
        if k < 1: luna(cr, 790, 860, 150 * (1 - k), a=1)
        elipse(cr, 790, 860, 150, 150); col(cr, BLANCO, .9 * k); cr.set_line_width(9); cr.set_dash([26, 24], t * 30); cr.stroke(); cr.set_dash([])
        if k > .5: texto(cr, "?", 790, 860, 170, BLANCO, 18, .1 * math.sin(t * 5))
        ciudad(cr, t, 1470); azotea(cr); dumi(cr, 330, 1530, 1.15, "susto" if k > .3 else "normal", (1, -1), t, traje="pijama", md=(170, -420) if k > .3 else (120, -190), giroc=.12)

@e_
def oscuro(cr, t, lt, d):
    noche(cr, t, (8, 8, 26), (24, 20, 50)); ciudad(cr, t, 1470, False, (18, 18, 40)); 
    with camara(cr, lt, d, 1, 1.12, 540, 1000):
        for sg in (-1, 1):
            k = .1 if (t % 1.9) < .12 else 1; elipse(cr, 540 + sg * 95, 980, 66, 78 * k); pinta(cr, BLANCO, 7); elipse(cr, 540 + sg * 95 + 28 * math.sin(lt * 3), 980, 26, 26 * k); col(cr, INK); cr.fill()

@e_
def venus(cr, t, lt, d):
    noche(cr, t); luna(cr, 340, 850, 230 * rebote(lt / .4)); k = ramp(lt, d * .3, d * .5)
    halo(cr, 830, 860, 60 * k, (255, 250, 210), .9); estallido(cr, 830, 860, 26, k, BLANCO, BLANCO, 4)
    texto(cr, "VENUS", 830, 960, 48, BLANCO, 10, a=k); cartel(cr, "x 2.000", 340, 1075, lt - d * .5, 92); ciudad(cr, t, 1560)

def costa(cr, t, nivel=1330, dia=False):
    if dia: grad(cr, (110, 196, 246), (220, 240, 250), 0, 1300)
    else: noche(cr, t)
    mar(cr, nivel, t, 14)
    cr.move_to(-300, 1640); cr.curve_to(300, 1500, 800, 1560, 1400, 1700); cr.line_to(1400, 2600); cr.line_to(-300, 2600); cr.close_path(); pinta(cr, (238, 206, 140) if dia else (176, 150, 130), 9)

@e_
def playa(cr, t, lt, d):
    costa(cr, t * .35, 1370); dumi(cr, 540, 1680, 1.35, "duda", (-.8, .5), t, traje="verano", md=(130, -330), mi=(-130, -190)); 
    with en(cr, 540 + 178, 1235, 1.35, .5): elipse(cr, 0, 0, 46, 14); pinta(cr, (240, 104, 84), 7)

@e_
def tercio(cr, t, lt, d):
    grad(cr, (70, 180, 200), (40, 130, 170)); k = ramp(lt, d * .25, d * .7)
    for x, h, s, c in ((300, 460, "CON LUNA", (40, 116, 190)), (780, lerp(460, 146, k), "SIN LUNA", (40, 116, 190))):
        caja(cr, x - 150, 660, 300, 520, 26); pinta(cr, cla((70, 180, 200), .6), 11); cr.save(); caja(cr, x - 145, 665, 290, 510, 22); cr.clip(); mar(cr, 1180 - h, t, 16, c); cr.restore()
        texto(cr, s, x, 600, 50, BLANCO, 12)
    cartel(cr, "1/3", 780, 900, lt - d * .6, 96)

@e_
def solmar(cr, t, lt, d):
    costa(cr, t, 1330 - 60 * abs(math.sin(lt * 1.6)), True); solecito(cr, 540, 770, 130, t)
    with en(cr, 540, 770, .8): cara(cr, "chulo", (0, .8), t, color=(255, 214, 74))
    for x in (230, 850): flecha(cr, x, 1260, x + (540 - x) * .35, 1010, 24, CIAN, .75 + .25 * math.sin(lt * 6))

def tortuguita(cr, x, y, e, t, giro=0, expr=0):
    with en(cr, x, y, e, giro):
        for sx in (-62, 62): 
            with en(cr, sx, 8, 1, .5 * math.sin(t * 9 + sx)): elipse(cr, 0, 14, 20, 44); pinta(cr, (120, 200, 120), 7)
        elipse(cr, 118, -10, 44, 38); pinta(cr, (120, 200, 120), 8); elipse(cr, 130, -20, 13, 15); pinta(cr, BLANCO, 5); elipse(cr, 134, -18, 6, 7); col(cr, INK); cr.fill()
        if expr: linea(cr, [(128, 10), (150, 4)], 6)
        else: cr.new_sub_path(); cr.arc(138, 0, 12, .3, 2.4); col(cr, INK); cr.set_line_width(6); cr.stroke()
        elipse(cr, 0, -14, 88, 62); pinta(cr, (70, 140, 90), 9); [(elipse(cr, a, b, 20, 17), pinta(cr, (104, 176, 110), 5)) for a, b in ((-40, -20), (2, -36), (42, -18), (0, 8))]

@e_
def tortuga(cr, t, lt, d):
    noche(cr, t); luna(cr, 800, 720, 110); mar(cr, 980, t, 12); 
    for i in range(6): elipse(cr, 800, 1010 + i * 26, 110 - i * 12, 7); col(cr, (255, 246, 200), .8); cr.fill()
    cr.move_to(-300, 1190); cr.curve_to(300, 1130, 700, 1170, 1400, 1130); cr.line_to(1400, 2600); cr.line_to(-300, 2600); cr.close_path(); pinta(cr, (196, 166, 136), 9)
    for i, (x, y, e) in enumerate(((150, 1480, 1.5), (560, 1620, 1.25), (300, 1770, 1.1))): tortuguita(cr, x + lt * 90, y - lt * 22, e, t + i, -.15)

@e_
def perdida(cr, t, lt, d):
    noche(cr, t, (8, 8, 26), (30, 24, 60)); cr.rectangle(-300, 1190, 1800, 1500); pinta(cr, (92, 78, 92), 9)
    with camara(cr, lt, d, 1, 1.12, 540, 1000): tortuguita(cr, 500, 1010, 2.6, t * .4, .06 * math.sin(lt * 5), 1); texto(cr, "?", 300, 740, 150, AMBAR, 18, .2 * math.sin(lt * 6)); texto(cr, "?", 830, 690, 110, AMBAR, 16, -.2 * math.sin(lt * 6))

def corales(cr, t, triste=False):
    grad(cr, (30, 90, 150), (14, 34, 84)); cr.rectangle(-300, 1560, 1800, 900); pinta(cr, (92, 84, 120), 9)
    for i, (x, h, c) in enumerate(((150, 420, (244, 110, 130)), (400, 560, (250, 160, 70)), (690, 480, (190, 110, 220)), (930, 400, (244, 110, 130)))):
        for dx, dh in ((-70, .62), (70, .72), (0, 1)):
            for w, cc in ((74, INK), (54, c)):
                cr.move_to(x, 1580); cr.curve_to(x, 1580 - h * .4, x + dx, 1580 - h * dh * .6, x + dx + 10 * math.sin(t * 2 + i), 1580 - h * dh); col(cr, cc); cr.set_line_width(w); cr.stroke()
        y = 1580 - h + 10
        for sg in (-1, 1): elipse(cr, x + sg * 19, y, 14, 14 if not triste else 7); pinta(cr, BLANCO, 5); elipse(cr, x + sg * 19, y - (5 if not triste else -2), 5, 5); col(cr, INK); cr.fill()

@e_
def coral(cr, t, lt, d):
    corales(cr, t); luna(cr, 540, 640, 100, brillo=.9); cr.move_to(460, 700); cr.line_to(620, 700); cr.line_to(900, 1580); cr.line_to(180, 1580); cr.close_path(); col(cr, (255, 250, 210), .13); cr.fill()
    if lt > d * .4:
        for i in range(46):
            f = ((lt - d * .4) * .55 + i * .618) % 1; elipse(cr, 60 + (i * 211) % 960 + 16 * math.sin(t * 3 + i), 1200 - f * 560, 12, 12); pinta(cr, (255, 170, 180), 4, min(1, (lt - d * .4) * 2) * (1 - f * .5))

@e_
def planton(cr, t, lt, d):
    corales(cr, t * .3, True); import pj; pj.reloj(cr, 540, 780, 170, (lt * .5) % 1, CIAN)

@e_
def lunes(cr, t, lt, d):
    if lt < d * .4: 
        cuarto(cr, (110, 130, 200)); ventana(cr, 640, 620, 300, 330, False)
        with camara(cr, lt, d * .4, 1, 1.1, 400, 1000): dumi(cr, 380, 1720, 1.5, "duda", (.8, 0), t, traje="pijama", md=(140, -420))
    else:
        grad(cr, (150, 214, 246), (226, 240, 246), 0, 1400); ciudad(cr, t, 1420, False, (120, 140, 180)); cr.rectangle(-300, 1420, 1800, 900); pinta(cr, (74, 76, 88), 9)
        b = 10 * abs(math.sin(lt * 14)); x = 540 - 30 * (lt - d * .4)
        caja(cr, x - 500, 860 - b, 1000, 620, 60); pinta(cr, ROJO, 12); [(caja(cr, x - 430 + i * 300, 930 - b, 260, 240, 24), pinta(cr, (170, 224, 246), 9)) for i in range(3)]
        cr.save(); caja(cr, x - 130, 930 - b, 260, 240, 24); cr.clip()
        with en(cr, x, 1090 - b, .8): cara(cr, "dormido", (0, 0), t)
        cr.restore(); [(elipse(cr, x + sx, 1480, 86, 86), pinta(cr, INK, 0), elipse(cr, x + sx, 1480, 40, 40), pinta(cr, GRIS, 0)) for sx in (-290, 290)]

@e_
def lento(cr, t, lt, d):
    espacio(cr, t); k = ease(lt / d); tierra(cr, 540, 960, 250, t * (1 + 9 * k)); cartel(cr, "AÑO " + format(int(10 ** (3 + 6 * k)), ",").replace(",", "."), 540, 600, lt, 62)

def peon(cr, x, y, r, t, incl, bal=0.0):
    """La Tierra como peonza, con su eje inclinado."""
    with en(cr, x, y, 1, incl + bal * math.sin(t * 3.2)):
        linea(cr, [(0, -r * 1.45), (0, r * 1.45)], 26); linea(cr, [(0, -r * 1.45), (0, r * 1.45)], 12, AMBAR); tierra(cr, 0, 0, r, t * 4)

@e_
def peonza(cr, t, lt, d):
    espacio(cr, t); a = t * 1.6; mx, my = 540 + 400 * math.cos(a), 930 + 110 * math.sin(a)
    f = lambda: (linea(cr, [(540, 930), (mx, my)], 10, BLANCO, .55), luna(cr, mx, my, 72, 8, .4))
    if math.sin(a) < 0: f()
    peon(cr, 540, 930, 220, t, .41)
    if math.sin(a) >= 0: f()

@e_
def estaciones(cr, t, lt, d):
    v = lt < d * .55
    if v: costa(cr, t, 1340, True); solecito(cr, 850, 680, 90, t); dumi(cr, 480, 1690, 1.45, "feliz", t=t, traje="verano", mi=(-160, -430), md=(160, -430))
    else:
        grad(cr, (150, 186, 220), (226, 236, 246)); cr.rectangle(-300, 1420, 1800, 900); pinta(cr, BLANCO, 9); dumi(cr, 480, 1690, 1.45, "frio", t=t, traje="mono", mi=(-50, -260), md=(50, -260), cabeza=(5 * math.sin(lt * 60), 0))
        for i in range(40): elipse(cr, (i * 137 + 60 * math.sin(t + i)) % 1080, (i * 211 + t * 330) % 1920, 12, 12); pinta(cr, BLANCO, 3)

@e_
def cabeceo(cr, t, lt, d): espacio(cr, t); peon(cr, 540, 930, 240, t, .41, .45 * ramp(lt, 0, d * .7))

@e_
def tumbada(cr, t, lt, d):
    espacio(cr, t); k = rebote(ramp(lt, d * .3, d * .8)); peon(cr, 540, 930, 240, t, lerp(.41, 1.48, k)); cartel(cr, "85°", 860, 640, lt - d * .75, 90)

@e_
def polos(cr, t, lt, d):
    grad(cr, (255, 200, 110), (240, 130, 80)); solecito(cr, 880, 660, 120, t); x, y = 440, 1200
    cr.move_to(-200, 1330); cr.line_to(120, 1290); cr.line_to(900, 1290); cr.line_to(1300, 1350); cr.line_to(1300, 2400); cr.line_to(-200, 2400); cr.close_path(); pinta(cr, (206, 236, 250), 10)
    with en(cr, 460, 1290, 1.75):    # pingüino con calor
        elipse(cr, 0, -150, 104, 150); pinta(cr, (40, 44, 70), 9); elipse(cr, 0, -120, 72, 112); pinta(cr, BLANCO, 6)
        for sg in (-1, 1): 
            with en(cr, sg * 100, -190, 1, sg * (-.5 + .3 * math.sin(t * 9))): elipse(cr, 0, 50, 22, 64); pinta(cr, (40, 44, 70), 8)
            elipse(cr, sg * 34, -232, 23, 26); pinta(cr, BLANCO, 6); elipse(cr, sg * 34, -238, 9, 10); col(cr, INK); cr.fill(); elipse(cr, sg * 44, 0, 42, 16); pinta(cr, AMBAR, 7)
        poli(cr, [(-22, -200), (22, -200), (0, -168)]); pinta(cr, AMBAR, 6)
    for i in range(3): f = (lt * 1.1 + i / 3) % 1; elipse(cr, 460 + (i - 1) * 190, 860 + 260 * f, 14, 22); pinta(cr, CIAN, 6, 1 - f)

@e_
def dudas(cr, t, lt, d):
    cuarto(cr, (90, 110, 170)); 
    for sg, s, c in ((-1, "MUCHO", ROJO), (1, "POCO", (84, 200, 130))): cartel(cr, s, 540 + sg * 260, 640, lt - .3 * (sg + 1), 64, c, BLANCO, sg * .06)
    dumi(cr, 280, 1650, 1.3, "enfado", (1, 0), t, traje="bata", md=(150, -400 + 30 * math.sin(lt * 9))); dumi(cr, 800, 1650, 1.3, "duda", (-1, 0), t, traje="bata", mi=(-150, -400 - 30 * math.sin(lt * 9)), color=(140, 206, 230))

@e_
def seva(cr, t, lt, d):
    espacio(cr, t); k = ease(lt / d); tierra(cr, 250, 1050, 190, t); x, y = lerp(620, 900, k), lerp(900, 700, k); luna(cr, x, y, lerp(130, 84, k)); 
    for i in range(4): linea(cr, [(x - 160 - i * 26, y + 90 + i * 22), (x - 190 - i * 26, y + 112 + i * 22)], 12, BLANCO, .8 - i * .18)

@e_
def cm(cr, t, lt, d):
    cuarto(cr, (240, 170, 90)); k = ramp(lt, .1, d * .7)
    with en(cr, 540, 900, 1, -.05):
        caja(cr, -420, -80, 840, 170, 14); pinta(cr, (255, 226, 130), 11)
        for i in range(17): linea(cr, [(-400 + i * 50, -80), (-400 + i * 50, -30 if i % 2 else 0)], 7)
        for i in range(0, 9): texto(cr, str(i), -400 + i * 100, 44, 40, INK, 0)
    flecha(cr, 145, 780, 145 + 380, 760, 34, ROJO, k); cartel(cr, "3,8 cm / AÑO", 540, 600, lt - d * .4, 80)

@e_
def final(cr, t, lt, d):
    with camara(cr, lt, d, 1, 1.07, 540, 1000):
        noche(cr, t); luna(cr, 790, 860, 150, brillo=.7); ciudad(cr, t, 1470); azotea(cr); dumi(cr, 330, 1530, 1.15, "feliz" if lt > d * .5 else "normal", (1, -1), t, traje="pijama", md=(150 + 20 * math.sin(lt * 9), -470), giroc=.12)
