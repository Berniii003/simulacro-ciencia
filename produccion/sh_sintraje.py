"""Escenas del Short Y7: ¿y si estuvieras en la Luna sin traje? (estilo con personaje, ver pj.py)"""
import os, math
from pj import *

NAME = "Y7_luna_sin_traje"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y7_luna_sin_traje_voz.json"
HOOK = "¿Y SI ESTUVIERAS EN LA LUNA SIN TRAJE?"
ACCENT = ("LUNA", "TRAJE", "CASCO", "DOBLE", "HIERVE", "OXÍGENO", "EXPLOTAS", "TERMO")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 48.0; FLASH = 0.0; ENDY = 1300
SFX = dict(reloj="pop", grito="hit", aire="whoosh", aguanta="pop", pulmon="boom", saliva="pop", presion=None, camara="whoosh", manguera="hit", desmayo=None, vivo="pop",
           hincha=None, doble="boom", piel="pop", hielo="whoosh", termo="pop", rescate="whoosh", tarde="hit", causa="boom", final="whoosh")
e_ = esc(globals())

def casco_suelto(cr, x, y, e=1.0, giro=0.0):
    with en(cr, x, y, e, giro):
        elipse(cr, 0, 0, 188, 180); col(cr, CIAN, .25); cr.fill_preserve(); col(cr, INK); cr.set_line_width(22); cr.stroke_preserve(); col(cr, (236, 238, 244)); cr.set_line_width(10); cr.stroke()
        cr.new_sub_path(); cr.arc(0, 0, 150, TAU * .55, TAU * .68); col(cr, BLANCO, .85); cr.set_line_width(14); cr.stroke()

@e_
def casco(cr, t, lt, d):
    k = lerp(.35, 1, ramp(lt, 0, 1.2))
    with camara(cr, lt, d, 1.0, 1.06, 540, 1200):
        lunar(cr, t, con_tierra=False); tierra(cr, 900, 860, 88, t * .5, w=7)
        dumi(cr, 540, 1740, 1.4, "susto", (0, -.8 * k), t, traje="astro", mi=(-150 - 20 * k, -520 - 70 * k), md=(150 + 20 * k, -520 - 70 * k))
        casco_suelto(cr, 540, 1107 - 200 * k, 1.4 * .98, .12 * math.sin(lt * 6) * k)

@e_
def reloj(cr, t, lt, d):
    import pj
    n = max(0, 10 - int(lt / d * 6)); lunar(cr, t, con_tierra=False)
    dumi(cr, 330, 1625, 1.35, "panico", (1, -.4), t, traje="astro", mi=(-150, -470), md=(140, -480))
    b = 1 + .05 * abs(math.sin(lt * 9)); pj.reloj(cr, 760, 880, 220 * b * rebote(lt / .3), (10 - n) / 10, ROJO, n)

@e_
def grito(cr, t, lt, d):
    c = lt > d * .5
    with camara(cr, lt, d, 1.0, 1.08, 540, 900, 5 if not c else 0):
        lunar(cr, t, con_tierra=False); 
        if not c: rayos(cr, 540, 900, AMBAR, t, 480, 26, .55)
        dumi(cr, 540, 1880, 2.0, "grito", (0, 0), t, traje="astro", mi=(-150, -330), md=(150, -330))
    if c:
        with en(cr, 850, 760, rebote((lt - d * .5) / .3)):
            poli(cr, [(-60, -30), (-20, -30), (34, -78), (34, 78), (-20, 30), (-60, 30)]); pinta(cr, BLANCO, 9)
            for a in (-1, 1): linea(cr, [(66, -32 * a), (128, 32 * a)], 26); linea(cr, [(66, -32 * a), (128, 32 * a)], 13, ROJO)

@e_
def aire(cr, t, lt, d):
    lunar(cr, t, con_tierra=False)
    with en(cr, 400, 930, 2.0): cara(cr, "grito", (1, .3), t)
    for i in range(16):
        f = (lt * 1.7 + i / 16) % 1; x = 440 + f * 640; y = 1040 + math.sin(i * 2.3) * 190 * f; r = 24 + 60 * f
        elipse(cr, x, y, r, r * .86); pinta(cr, BLANCO, 7, 1 - f * .8)

@e_
def aguanta(cr, t, lt, d):
    with camara(cr, lt, d, 1, 1.1, 540, 950):
        grad(cr, (240, 96, 74), (190, 48, 60)); dumi(cr, 540, 1850, 1.9, "mofletes", (.5 * math.sin(lt * 7), 0), t, traje="astro", mi=(-30, -330), md=(30, -330), color=(255, 160, 70))
    if lt > d * .55:
        for w, c in ((66, INK), (40, ROJO)):
            elipse(cr, 540, 960, 400, 400); col(cr, c); cr.set_line_width(w); cr.stroke(); linea(cr, [(265, 685), (815, 1235)], w, c)

@e_
def pulmon(cr, t, lt, d):
    grad(cr, (44, 34, 92), (84, 44, 120)); k = ramp(lt, 0, d * .62); b = lt > d * .66
    with camara(cr, lt, d, 1, 1.05, 540, 900, 8 * k):
        if b: rayos(cr, 540, 900, AMBAR, t, 430, 26, .7); estallido(cr, 540, 900, 520, rebote((lt - d * .66) / .22), ROJO, AMBAR, 13, .1)
        linea(cr, [(540, 560), (540, 800)], 66); linea(cr, [(540, 560), (540, 800)], 44, (244, 170, 170))
        for sg in (-1, 1):
            with en(cr, 540 + sg * (150 + 60 * k), 960, .85 + .5 * k + .02 * math.sin(lt * 40), 0, sg):
                cr.move_to(-70, -190); cr.curve_to(60, -260, 170, 40, 130, 190); cr.curve_to(60, 230, -60, 190, -80, 120); cr.close_path(); pinta(cr, (250, 120, 130), 11)
                elipse(cr, 40, -60, 20, 54); col(cr, BLANCO, .55); cr.fill()
                if b: linea(cr, [(-40, -120), (20, -50), (-20, 10), (50, 80), (10, 140)], 13)

@e_
def saliva(cr, t, lt, d):
    with camara(cr, lt, d, 1, 1.2, 540, 1050):
        lunar(cr, t, con_tierra=False)
        with en(cr, 540, 900, 2.7): cara(cr, "lengua", (0, .9), t, parpadea=False)
        burbujas(cr, 540, 1190, t, 18, 95, (214, 244, 255), 330)

@e_
def presion(cr, t, lt, d):
    grad(cr, (30, 110, 140), (16, 60, 100)); texto(cr, "SIN PRESIÓN", 540, 560, 84, AMBAR)
    caja(cr, 300, 700, 480, 480, 40); col(cr, BLANCO, .22); cr.fill_preserve(); col(cr, INK); cr.set_line_width(14); cr.stroke()
    cr.save(); caja(cr, 307, 707, 466, 466, 36); cr.clip(); mar(cr, 830, t * 3, 20, (90, 190, 240)); burbujas(cr, 540, 1150, t * 1.6, 26, 200, BLANCO, 380); cr.restore()
    with en(cr, 890, 1000, rebote((lt - .3) / .3), .1):
        caja(cr, -34, -220, 68, 300, 34); pinta(cr, BLANCO, 10); elipse(cr, 0, 92, 56, 56); pinta(cr, (90, 170, 250), 10); caja(cr, -13, 10, 26, 80, 10); col(cr, (90, 170, 250)); cr.fill()

def sala(cr, t):
    grad(cr, (150, 168, 176), (92, 106, 118))
    for x in range(-60, 1200, 210):
        linea(cr, [(x, 420), (x, 1420)], 8, (76, 88, 98)); [(elipse(cr, x + 24, y, 9, 9), col(cr, (76, 88, 98)), cr.fill()) for y in range(470, 1400, 130)]
    cr.rectangle(-300, 1420, 1700, 900); pinta(cr, (72, 80, 92), 9)

@e_
def manguera(cr, t, lt, d):
    k = rebote((lt - d * .3) / .4) if lt > d * .3 else 0; sala(cr, t)
    dumi(cr, 460, 1700, 1.55, "normal" if not k else "susto", (1, .4), t, traje="astro", casco=True)
    x, y = 640 + 210 * k, 1330 - 230 * k + 24 * math.sin(lt * 17) * k
    for w, c in ((52, INK), (32, AMBAR)):
        cr.move_to(1180, 760); cr.curve_to(1020, 1500, 860 + 60 * k, 1420, x, y); col(cr, c); cr.set_line_width(w); cr.stroke()
    if k:
        for i in range(12):
            f = (lt * 2.4 + i / 12) % 1; elipse(cr, x - 40 - f * 190, y - 20 + math.sin(i * 2.1) * 120 * f, 16 + 34 * f, 14 + 30 * f); pinta(cr, BLANCO, 6, 1 - f)
        estallido(cr, x, y, 90, min(1, k), ROJO)

@e_
def desmayo(cr, t, lt, d):
    sala(cr, t); k = ramp(lt, d * .5, d * .85)
    dumi(cr, 540 + 330 * k, 1700 - 60 * k, 1.55, "ko" if k > .15 else "lengua", (0, .8), t, traje="astro", casco=True, giro=-1.35 * k)
    if k < .15: burbujas(cr, 540, 1130, t, 10, 60, (214, 244, 255), 150)
    if k > .9:
        for i in range(3): a = t * 4 + i * TAU / 3; estallido(cr, 240 + 130 * math.cos(a), 1420 + 45 * math.sin(a) - 110, 34, 1, AMBAR, BLANCO, 5)

@e_
def vivo(cr, t, lt, d):
    sala(cr, t); rayos(cr, 540, 1050, (180, 255, 210), t * .3, 480, 20, .4)
    y = 1740 - 40 * abs(math.sin(lt * 5)); dumi(cr, 540, y, 1.55, "feliz", t=t, traje="astro", casco=True, mi=(-160, -470), md=(170, -520))
    with en(cr, 850, 880, rebote(lt / .35), .1): caja(cr, -110, -70, 220, 140, 26); pinta(cr, (84, 200, 130), 10); texto(cr, "AIRE", 0, 0, 66)

@e_
def hincha(cr, t, lt, d):
    with camara(cr, lt, d, 1, 1.05, 540, 1000):
        lunar(cr, t); k = ramp(lt, d * .45, d); dumi(cr, 540, 1670, 1.5, "duda" if lt < d * .5 else "susto", (.9, -.2) if lt < d * .5 else (0, .9), t, traje="verano", inf=.55 * k, mi=(-120 - 60 * k, -210 - 40 * k), md=(120 + 60 * k, -210 - 40 * k))

@e_
def doble(cr, t, lt, d):
    lunar(cr, t, con_tierra=False); k = rebote(lt / .5)
    dumi(cr, 540, 1760, 1.6 + .25 * k, "panico", (0, .6), t, traje="verano", inf=.6 + .6 * k, mi=(-230, -300), md=(230, -300))
    cartel(cr, "x2", 880, 640, lt - .2, 120, ROJO, BLANCO, .12)

@e_
def piel(cr, t, lt, d):
    lunar(cr, t, con_tierra=False); r = .06 * math.sin(lt * 8) * math.exp(-lt)
    dumi(cr, 540, 1760, 1.75, "chulo", (.4, 0), t, traje="verano", inf=1.0, mi=(-250, -240), md=(-100 + 40 * math.sin(lt * 12), -250), giro=r)
    cartel(cr, "NO EXPLOTAS", 540, 600, lt - .1, 80)

@e_
def hielo(cr, t, lt, d):
    k = lt > d * .55
    if not k:
        grad(cr, (150, 214, 246), (70, 130, 200)); dumi(cr, 540, 1740, 1.5, "frio", t=t, traje="verano", mi=(-60, -260), md=(60, -260), color=(160, 206, 240))
        caja(cr, 250, 700, 580, 1100, 50); col(cr, (200, 240, 255), .45); cr.fill_preserve(); col(cr, BLANCO); cr.set_line_width(16); cr.stroke()
        for x, y in ((320, 800), (700, 1150)): linea(cr, [(x, y), (x + 90, y - 80)], 16, BLANCO, .9)
    else:
        lunar(cr, t); dumi(cr, 540, 1740, 1.5, "duda", (.6, 0), t, traje="verano", inf=.7, md=(200, -330), mi=(-200, -330))
        f = lt - d * .55
        for i in range(9): a = TAU * i / 9; poli(cr, [(540 + math.cos(a) * (300 + 900 * f) + dx, 1050 + math.sin(a) * (400 + 900 * f) + dy + 900 * f * f) for dx, dy in ((-44, -30), (40, -46), (52, 34), (-20, 50))]); pinta(cr, (200, 240, 255), 8)

@e_
def termo(cr, t, lt, d):
    lunar(cr, t); k = ramp(lt, d * .58, d * .7)
    if k < .5: 
        dumi(cr, 540, 1680, 1.5, "duda", (0, -.6), t, traje="verano", inf=.7, mi=(-190, -260), md=(190, -260))
        for i in range(6): a = TAU * i / 6 + .5; r = 330 + 26 * math.sin(lt * 5 + i); halo(cr, 540 + r * math.cos(a), 1110 + r * math.sin(a), 90, (255, 130, 60), .8)
    else:
        s = rebote((lt - d * .62) / .35)
        with en(cr, 540, 1050, max(.2, s) * 1.25, .05 * math.sin(lt * 6)):
            caja(cr, -120, -170, 240, 470, 44); pinta(cr, (62, 104, 196), 12); caja(cr, -100, -290, 200, 130, 30); pinta(cr, GRIS, 12)
            caja(cr, -120, 40, 240, 40, 4); pinta(cr, AMBAR, 8)
            with en(cr, 0, -40, .62): cara(cr, "chulo", (0, 0), t)

def nave(cr, x, y, e=1.0, t=0, giro=0.0):
    with en(cr, x, y, e, giro):
        for q, c in ((1, (255, 120, 50)), (.6, (255, 220, 110))): poli(cr, [(-50 * q, 150), (50 * q, 150), (0, 150 + (150 + 40 * math.sin(t * 40)) * q)]); pinta(cr, c, 6 if q == 1 else 0)
        for sg in (-1, 1): linea(cr, [(sg * 90, 90), (sg * 170, 230)], 30); linea(cr, [(sg * 90, 90), (sg * 170, 230)], 14, GRIS); caja(cr, sg * 170 - 44, 222, 88, 24, 8); pinta(cr, GRIS, 7)
        caja(cr, -140, -130, 280, 270, 60); pinta(cr, (236, 238, 244), 11); elipse(cr, 0, -20, 66, 66); pinta(cr, CIAN, 11); caja(cr, -140, 80, 280, 26, 4); pinta(cr, AMBAR, 7)

@e_
def rescate(cr, t, lt, d):
    lunar(cr, t, con_tierra=False); k = ramp(lt, 0, d * .5); nave(cr, 760, lerp(300, 830, k), 1.35, t, .05 * math.sin(lt * 4))
    dumi(cr, 290, 1590, 1.25, "feliz" if k > .7 else "panico", (1, -1), t, traje="verano", inf=.7, md=(200, -520), mi=(-190, -480))
    cartel(cr, "90 SEGUNDOS", 540, 1640, lt - d * .42, 84)

@e_
def tarde(cr, t, lt, d):
    lunar(cr, t, con_tierra=False); dumi(cr, 880, 1600, 1.4, "ko", t=t, traje="verano", inf=.6, giro=-1.45); 
    import pj; pj.reloj(cr, 540, 800, 190, min(1, lt / d * 1.3), ROJO, "2'")

@e_
def causa(cr, t, lt, d):
    k = lt > d * .42; grad(cr, *(((120, 190, 236), (60, 120, 190)) if not k else ((240, 110, 70), (170, 40, 70))))
    if not k:
        with en(cr, 540, 900, 1.5, lt * .3):
            for i in range(6):
                with en(cr, 0, 0, 1, TAU * i / 6):
                    for w, c in ((34, INK), (18, BLANCO)): linea(cr, [(0, 0), (0, -210)], w, c); linea(cr, [(-50, -190), (0, -130), (50, -190)], w, c)
        for w, c in ((60, INK), (36, ROJO)): linea(cr, [(300, 660), (780, 1140)], w, c)
    else:
        f = 1 - ramp(lt, d * .45, d * .95); dumi(cr, 330, 1640, 1.4, "dolor" if f > .3 else "ko", (1, 0), t, traje="verano", inf=.6, mi=(-60, -390), md=(60, -390))
        caja(cr, 690, 660, 200, 560, 70); pinta(cr, BLANCO, 13); cr.save(); caja(cr, 704, 674, 172, 532, 58); cr.clip(); cr.rectangle(690, 1206 - 532 * f, 200, 560); col(cr, (70, 190, 240) if f > .35 else ROJO); cr.fill(); cr.restore()
        caja(cr, 750, 610, 80, 56, 12); pinta(cr, GRIS, 10); texto(cr, "O2", 790, 930, 110)

@e_
def final(cr, t, lt, d):
    with camara(cr, lt, d, 1.1, 1.0, 540, 1000):
        lunar(cr, t); dumi(cr, 540, 1720, 1.6, "chulo" if lt > d * .3 else "duda", (.5 * math.sin(lt * 3), .4), t, traje="astro", casco=True, mi=(-120, -190), md=(120 - 20 * math.sin(lt * 7), -345))
@e_
def _cam(cr, t, lt, d):
    sala(cr, t); 
    dumi(cr, 540, 1700, 1.5, "normal", (.6, 0), t, traje="astro", casco=True, md=(180, -480 + 30 * math.sin(lt * 9)))
    cartel(cr, "1966", 540, 610, lt, 130)
sc_camara = globals().pop("sc__cam")
