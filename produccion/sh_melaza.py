"""Escenas del Short B5 (BILLETE SOLO IDA): ¿sobrevivirías a la ola de melaza de Boston? 15 de enero de 1919.
Estilo VIVO (ESTILO.md): tique vive la riada en el muelle; el depósito y la ola son los objetos protagonistas. Tragedia real: nadie se ríe de las víctimas."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B5_melaza"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B5_melaza_voz.json"
HOOK = "¿SOBREVIVIRÍAS A LA OLA DE MELAZA DE BOSTON?"
ACCENT = ("MELAZA", "BOSTON?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 43.0
SFX = {"ola": "boom", "tren": "hit", "giro": "hit", "frio": "whoosh", "balance": "hit", "pintura": "whoosh", "bucle": "hit"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
MEL = (124, 58, 22)

def escena(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc

def tanque(cr, x, y, e=1.0, t=0.0, roto=0.0, fugas=0.0, c=(120, 70, 40)):
    """El depósito de melaza: cilindro remachado, pintado de marrón. roto = 0–1 se abre; fugas = goteo."""
    with en(cr, x, y, e):
        sombra(cr, 0, 0, 330)
        caja(cr, -280, -620, 560, 620, 20); vol(cr, c, 11, d=.05)
        for q in range(1, 5): linea(cr, [(-280, -q * 124), (280, -q * 124)], 6, osc(c, .4)); [(elipse(cr, -250 + k * 50, -q * 124 - 14, 7, 7), plano(cr, METAL, 3)) for k in range(11)]
        elipse(cr, 0, -620, 280, 50); vol(cr, osc(c, .15), 9); poli(cr, [(-280, -620), (0, -700), (280, -620)]); vol(cr, cla(c, .1), 9)
        texto(cr, "MELAZA", 0, -330, 92, "billete", AMARILLO, fondo=.06)
        for i in range(4):
            if fugas > 0:
                fx = -180 + i * 120; f = (t * .8 + i * .27) % 1
                linea(cr, [(fx, -440 + i * 60), (fx + 4, -440 + i * 60 + 140 * fugas)], 14, MEL); elipse(cr, fx + 4, -440 + i * 60 + 140 * fugas + f * 200, 12, 16); plano(cr, MEL, 4)
        if roto > 0:
            grietas(cr, 0, -300, 320 * roto, 11, 3, 1)
            poli(cr, [(-40, -40), (40 * roto, -600 * roto), (120 * roto + 30, -40)]); plano(cr, MEL, 8)
def riada(cr, xf, y, h, t, c=MEL):
    """La ola de melaza: frente en xf, altura h, se rompe hacia la derecha. Brillos de jarabe."""
    pts = [(-W, y + 300), (-W, y - h * .7)]
    for i in range(9): q = i / 8; pts.append((lerp(-200, xf - h * .6, q), y - h * (.7 + .2 * math.sin(q * 6 + t * 3))))
    pts += [(xf - h * .3, y - h * 1.05), (xf + h * .15, y - h * .95), (xf + h * .3, y - h * .7), (xf + h * .1, y - h * .62), (xf + h * .4, y - h * .3), (xf + h * .5, y + 40), (xf, y + 300)]
    suave(cr, pts); vol(cr, c, 12, d=.03)
    for i in range(6): q = (i / 6 + t * .3) % 1; linea(cr, [(lerp(-100, xf - h * .5, q), y - h * .78), (lerp(-100, xf - h * .5, q) + 120, y - h * .82)], 12, cla(c, .55), .7)
    linea(cr, [(xf - h * .25, y - h * .98), (xf + h * .12, y - h * .9)], 14, cla(c, .7), .8)
    for i in range(7): f = (t * 1.6 + i / 7) % 1; elipse(cr, xf + h * .3 + f * 120 * math.cos(i), y - h * .9 - f * 140 + f * f * 260, 16 * (1 - f) + 6, 16 * (1 - f) + 6); vol(cr, c, 5)
def charco(cr, y, nivel, t, c=MEL):
    """Melaza que cubre la calle hasta 'nivel' px sobre el suelo."""
    cr.rectangle(-W, y - nivel, 3 * W, 2 * H); vol(cr, c, 10, som=.2, d=.02)
    for i in range(10): x = (i * 173 + t * 30) % 1200 - 60; linea(cr, [(x, y - nivel + 30 + (i % 3) * 40), (x + 90, y - nivel + 28 + (i % 3) * 40)], 10, cla(c, .5), .6)
def burbujas(cr, y, t, n=5, c=MEL):
    for i in range(n): f = (t * .7 + i / n) % 1; x = 120 + (i * 211) % 840; elipse(cr, x, y - 10 * f, 26 * f + 8, 20 * f + 6); vol(cr, cla(c, .2), 5)
def caballo(cr, x, y, e, t, c=(170, 110, 70), expr="panico"):
    with en(cr, x, y, e):
        suave(cr, [(-180, -60), (0, -100), (170, -80), (190, 10), (0, 30), (-180, 20)]); vol(cr, c, 9)
        with en(cr, 190, -110, 1, -.5 + .1 * math.sin(t * 4)):
            caja(cr, -40, -150, 90, 190, 40); vol(cr, c, 9); elipse(cr, 20, -170, 18, 30); vol(cr, c, 6); ojos(cr, 10, -100, 20, expr, (.5, 0), t, c)
        linea(cr, [(-180, -50), (-240, 40 + 10 * math.sin(t * 4))], 26, osc(c, .5))
def bombero(cr, x, y, e, t, expr="panico", **k):
    persona(cr, x, y, e, expr, (0, -.3), t, ropa=(40, 50, 90), gorro="casco", cg=(210, 40, 40), bigote=True, pelo=(80, 50, 30), **k)
def carrera(f):
    s, c = math.sin(f), math.cos(f)
    return dict(pi=(110 * s, -max(0, c) * 80), pd=(-110 * s, -max(0, -c) * 80), cad=(20, -205), mi=(-60 - 140 * s, -300 - 60 * s), md=(80 + 140 * s, -300 + 60 * s), incl=.3, api=.4 * max(0, c), apd=.4 * max(0, -c))

# ---------- escenas ----------
@escena
def deposito(cr, t, lt, d):
    k = ramp(lt, 2.4, 3.0); tem = 14 * k * math.exp(-max(0, lt - 3) * 1.5)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 950, 0, tem * math.sin(t * 60), tem * math.cos(t * 51)):
        capa(cr, calle_boston, SUELO, dx=-10 * lt)
        tanque(cr, 720, 1150, .95, t, roto=.18 + .82 * k, fugas=1.0)
        tique(cr, 300, 1420, 1.1, "susto" if lt < 2.4 else "panico", (1, -.4), t, mi=(-130, -240) if lt < 2.4 else (-190, -460), md=(130, -240) if lt < 2.4 else (190, -460), incl=-.05 * k)
        if lt > 2.4: gotas(cr, 260, 700, t, 3, 1.1); tiembla(cr, 720, 700, 330, -.6, .4)
    rotulo(cr, "1919", 540, 330, 140, "billete", -.03, (lt - 2.6) / .35)

@escena
def ola(cr, t, lt, d):
    xf = lerp(-300, 760, ease(lt / (d * .9)))
    with camara(cr, 1.06, 540, 1000, 0, 6 * math.sin(t * 40), 6 * math.cos(t * 33)):
        capa(cr, calle_boston, SUELO, dx=20 * lt)
        f = t * 14
        tique(cr, 820, 1420, 1.05, "panico", (-1, 0), t, flip=True, **carrera(f)); polvo(cr, 860, 1420, (f / math.pi) % 1, .5); gotas(cr, 820, 760, t, 3, 1)
        riada(cr, xf, 1330, 700, t)
    rotulo(cr, "MELAZA", 540, 300, 150, "billete", -.03, (lt - 1.4) / .35)

def tina(cr, x, y, e, g=0.0):
    with en(cr, x, y, e, g):
        for sg in (-1, 1): elipse(cr, sg * 110, 10, 18, 26); vol(cr, AMARILLO, 5)
        suave(cr, [(-170, -80), (170, -80), (160, 0), (110, 20), (-110, 20), (-160, 0)]); vol(cr, BLANCO, 8)
        elipse(cr, 0, -80, 170, 26); vol(cr, MEL, 7)
@escena
def banera(cr, t, lt, d):
    n = int(58000 * ease(lt / (d * .85)))
    with camara(cr, 1.0 + .1 * ease(lt / d), 540, 1100):
        capa(cr, calle_boston, SUELO, blur=3)
        for j in range(5):
            for i in range(6):
                k = j * 6 + i
                if k > lt * 9: continue
                tina(cr, 110 + i * 172 + (j % 2) * 60, 1450 - j * 120, .55 - j * .04, .05 * math.sin(t * 3 + k))
        tique(cr, 860, 1640, .95, "susto", (-1, -.4), t, mi=(-160, -300), md=(70, -470), gd="abierta")
    rotulo(cr, f"{n:,}".replace(",", ".") + " BAÑERAS", 540, 320, 110, "billete", -.03, (lt - .2) / .35, maxw=940)

@escena
def velocidad(cr, t, lt, d):
    f = t * 16; xf = lerp(-200, 420, ease(lt / d))
    with camara(cr, 1.08, 540, 1000):
        capa(cr, calle_boston, SUELO, dx=-120 * lt)
        for i in range(8): y = 700 + i * 90; x = (i * 263 - lt * 1400) % 1300 - 100; linea(cr, [(x, y), (x + 160, y)], 10, BLANCO, .7)
        persona(cr, 780, 1430, 1.0, "susto", (-1, 0), t, ropa=(240, 200, 40), flip=True, pelo=(40, 30, 30), **carrera(f))                     # un corredor rápido… y la ola le gana
        riada(cr, xf + 60 * math.sin(lt), 1330, 520, t)
        tique(cr, 300, 1520 - 60 * abs(math.sin(t * 5)), .75, "panico", (1, -.5), t, mi=(-180, -430), md=(180, -430), sombra_=False)
    rotulo(cr, "55 KM/H", 540, 320, 150, "billete", -.03, (lt - .3) / .35)

@escena
def tren(cr, t, lt, d):
    k = ramp(lt, .4, 1.4)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000, 0, 8 * k * math.sin(t * 45), 0):
        capa(cr, calle_boston, SUELO, blur=2)
        with en(cr, 540, 880, 1, 0):                                                     # vías del tren elevado que se doblan
            for sg in (-1, 1):
                pts = [(sg * -700, 0), (sg * -260, 0), (sg * -100, 120 * k), (0, 240 * k)]
                linea(cr, pts, 74); linea(cr, pts, 54, (90, 100, 130))
            for q in (-360, 360): cr.rectangle(q - 20, 30, 40, 400); vol(cr, (80, 90, 120), 7)
        with en(cr, 790, 1250 - 60 * k, 1, -.25 * k):                                     # el cuartel de bomberos arrancado
            caja(cr, -170, -330, 340, 330, 10); vol(cr, (200, 60, 50), 9); caja(cr, -110, -200, 220, 200, 20); plano(cr, (90, 40, 40), 6)
            texto(cr, "BOMBEROS", 0, -270, 50, "billete", AMARILLO, fondo=.05)
        charco(cr, SUELO + 40, 120 * k, t)
        tique(cr, 290, 1500, 1.0, "susto" if lt < .6 else "panico", (1, -.6), t, mi=(-140, -300), md=(170, -440))
    rotulo(cr, "¡CRAC!", 540, 320, 150, "billete", .04, (lt - .5) / .3)

@escena
def altura(cr, t, lt, d):
    with camara(cr, 1.04 + .04 * ease(lt / d), 540, 1000):
        capa(cr, calle_boston, SUELO)
        for x0, top, tx, k0 in ((300, 1230 - 640, "7,5 M", .2), (780, 1230 - 384, "4,5 M", 1.6)):          # dos alturas, dos fuentes
            k = ease((lt - k0) / .6)
            if k <= 0: continue
            hh = (1230 - top) * k; caja(cr, x0 - 90, 1230 - hh, 180, hh, 30); vol(cr, MEL, 9)
            linea(cr, [(x0 + 130, 1230), (x0 + 130, 1230 - hh)], 12); [linea(cr, [(x0 + 110, 1230 - hh * q / 5), (x0 + 150, 1230 - hh * q / 5)], 8) for q in range(6)]
            texto(cr, tx, x0, 1230 - hh - 70, 80, "billete", AMARILLO, fondo=.06)
        tique(cr, 540, 1520, .95, "duda", (-.5 if lt < 1.6 else .5, -.5), t, mi=(-160, -300), md=(140, -430), gd="señala", ad=-1.2)
    rotulo(cr, "¿CUÁNTO?", 540, 300, 130, "billete", -.03, (lt - .2) / .35)

@escena
def almibar(cr, t, lt, d):
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, calle_boston, SUELO)
        charco(cr, SUELO + 60, 40, t)
        f = t * 6
        tique(cr, 540, 1440, 1.15, "chulo", (.4, -.3), t, mi=(-200, -420 + 80 * math.sin(f)), md=(200, -420 - 80 * math.sin(f)), incl=.05 * math.sin(f))    # se prepara para nadar
        with en(cr, 820, 560, 1.0):                                                       # bocadillo: tortitas con sirope
            nube(cr, 0, 0, 1.2); elipse(cr, 0, 10, 110, 30); vol(cr, (240, 190, 110), 7); elipse(cr, 0, -16, 110, 30); vol(cr, (240, 190, 110), 7); suave(cr, [(-80, -30), (80, -30), (60, 10), (20, 20), (0, 50), (-20, 20), (-60, 10)]); vol(cr, MEL, 6)
        for i in range(3): elipse(cr, 700 - i * 50, 720 + i * 50, 18 - i * 4, 18 - i * 4); plano(cr, BLANCO, 5)
    rotulo(cr, "¿NADAR?", 300, 320, 130, "billete", -.03, (lt - .3) / .35)

@escena
def giro(cr, t, lt, d):
    with camara(cr, 1.3 - .1 * ease(lt / d), 540, 900, .03):
        capa(cr, calle_boston, SUELO)
        charco(cr, SUELO + 60, 140, t)
        tique(cr, 540, 1500, 1.2, "susto", (0, .6), t, mi=(-200, -300), md=(200, -300), cad=(0, -150))
    rotulo(cr, "ERROR", 540, 330, 160, "billete", -.04, (lt - .1) / .25)

@escena
def frio(cr, t, lt, d):
    k = ease(lt / (d * .8))
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, calle_boston, SUELO, blur=2)
        with en(cr, 280, 900, 1.0):                                                       # termómetro que baja
            caja(cr, -45, -380, 90, 420, 45); vol(cr, BLANCO, 9); elipse(cr, 0, 60, 80, 80); vol(cr, ROJO, 9)
            caja(cr, -18, -340 + 240 * k, 36, 400 - 240 * k, 18); plano(cr, ROJO)
            texto(cr, "5 °C", 0, -450, 80, "billete", CIELO, fondo=.06)
        for i in range(3):                                                                 # gotas que cada vez caen más despacio
            q = (lt * (1.6 - 1.2 * k) + i / 3) % 1
            linea(cr, [(640 + i * 130, 560), (640 + i * 130, 560 + 300 * q)], 40 + 30 * k, MEL); elipse(cr, 640 + i * 130, 560 + 300 * q, 30 + 18 * k, 34 + 18 * k); vol(cr, MEL, 7)
        caja(cr, 560, 500, 420, 70, 20); vol(cr, (120, 70, 40), 9)
        charco(cr, SUELO + 120, 60, t, mez(MEL, osc(MEL, .4), k))
        tique(cr, 800, 1540, .9, "susto", (-1, -.5), t, mi=(-150, -260), md=(150, -260), incl=.04 * math.sin(t * 20))
        for i in range(8): f = (t * .4 + i / 8) % 1; elipse(cr, (i * 137) % 1080, 400 + f * 1200, 8, 8); plano(cr, BLANCO, 0, .8)
    rotulo(cr, "x4 MÁS ESPESA", 540, 300, 110, "billete", -.03, (lt - .8) / .35, maxw=900)

@escena
def atrapado(cr, t, lt, d):
    f = t * 3; s = math.sin(f)
    with camara(cr, 1.12 + .05 * ease(lt / d), 540, 1050, .02 * s):
        capa(cr, calle_boston, SUELO, blur=2)
        hund = 40 * lt
        tique(cr, 540, 1560 + hund, 1.2, "panico", (s, -.5), t, pi=(-70, -120 * max(0, s)), pd=(70, -120 * max(0, -s)), mi=(-220, -470), md=(220, -480), incl=.1 * s, sombra_=False)
        charco(cr, 1560, 260, t)
        for sg in (-1, 1): elipse(cr, 540 + sg * 120, 1300, 60 + 10 * math.sin(t * 4 + sg), 22); vol(cr, cla(MEL, .1), 6)
        burbujas(cr, 1350, t)
    rotulo(cr, "SE TE TRAGA", 540, 320, 120, "billete", .03, (lt - .4) / .35, maxw=900)

@escena
def caballos(cr, t, lt, d):
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, calle_boston, SUELO)
        caballo(cr, 400, 1240 + 10 * math.sin(t * 3), 1.15, t, (235, 225, 214))
        charco(cr, SUELO + 60, 80, t)
        caja(cr, 690, 560, 70, 620, 8); vol(cr, (250, 220, 110), 7)                     # tira de papel matamoscas
        for i in range(4): yy = 640 + i * 140; elipse(cr, 725, yy, 26, 16); plano(cr, INK); [linea(cr, [(725, yy), (725 + sg * 40, yy - 20 + 6 * math.sin(t * 30 + i))], 5, (190, 230, 255)) for sg in (-1, 1)]
        tique(cr, 880, 1460, 1.0, "susto", (-1, 0), t, mi=(-200, -360), md=(150, -250), gi="abierta", ai=3.1)
    rotulo(cr, "PAPEL MATAMOSCAS", 540, 320, 100, "billete", -.03, (lt - .5) / .35, maxw=940)

@escena
def bombero(cr, t, lt, d):
    with camara(cr, 1.06 + .06 * ease(lt / d), 540, 1050):
        capa(cr, calle_boston, SUELO, blur=2)
        caja(cr, 120, 760, 820, 300, 8); vol(cr, (200, 60, 50), 9)                          # el cuartel hundido, de fondo
        for i in range(3): poli(cr, [(150 + i * 270, 760), (300 + i * 270, 650 + 30 * i), (380 + i * 270, 760)]); vol(cr, (150, 140, 140), 7)
        charco(cr, SUELO + 140, 220, t)
        persona(cr, 420, 1690, 1.0, "agotado", (0, -.8), t, ropa=(40, 50, 90), gorro="casco", cg=(210, 40, 40), bigote=True, mi=(-150, -420), md=(150, -420), sombra_=False)
        charco(cr, SUELO + 260, 140, t)
        x = 800; tique(cr, x, 1480, 1.0, "panico", (-1, 0), t, mi=(-200, -260), md=(-120, -280), gi="agarra", gd="agarra", incl=.25)
        linea(cr, [(x - 190, 1220), (560, 1180 + 10 * math.sin(t * 3)), (480, 1240)], 12, (220, 190, 130), curva=True)
        n = int(1 + 4 * ease(lt / d))
        texto(cr, f"{n} H", 560, 620, 90, "billete", AMARILLO, fondo=.06)
    rotulo(cr, "HORAS", 540, 320, 150, "billete", -.03, (lt - .3) / .35)

@escena
def balance(cr, t, lt, d):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, calle_boston, SUELO, blur=4)
        for i in range(21):                                                                   # 21 velas por los que murieron
            k = ramp(lt, i * .08, i * .08 + .3)
            if k <= 0: continue
            x = 140 + (i % 7) * 133; y = 1100 + (i // 7) * 120
            caja(cr, x - 18, y - 80, 36, 80, 8); vol(cr, BLANCO, 6); halo(cr, x, y - 100, 60, (255, 200, 90), .7 * k); elipse(cr, x, y - 100 + 3 * math.sin(t * 9 + i), 10, 18 * k); plano(cr, AMARILLO)
        tique(cr, 540, 1640, .85, "triste", (0, -.6), t, mi=(-60, -260), md=(60, -260), incl=.03)
    rotulo(cr, "21", 330, 330, 160, "billete", -.03, (lt - .4) / .35)
    rotulo(cr, "150 HERIDOS", 700, 560, 90, "billete", .04, (lt - 1.6) / .35)

@escena
def pintura(cr, t, lt, d):
    k = ramp(lt, 1.2, 3.2)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, calle_boston, SUELO)
        tanque(cr, 600, 1260, .9, t, fugas=1 - k, c=mez((150, 160, 170), (120, 70, 40), k))
        y = lerp(800, 1140, (lt * .8) % 1)
        persona(cr, 300, 1440, 1.0, "picaro", (1, 0), t, ropa=(90, 90, 110), gorro="chistera", cg=(40, 30, 40), bigote=True, md=(190, -1440 + y), gd="agarra", ad=0, mi=(-130, -240))
        with en(cr, 460, y, 1): caja(cr, 0, -14, 70, 28, 8); vol(cr, MADERA, 6); caja(cr, 60, -30, 40, 60, 8); vol(cr, (120, 70, 40), 6)
        tique(cr, 900, 1460, .85, "enfado", (-1, -.3), t, mi=(-180, -420), md=(140, -260), gi="señala", ai=-2.4)
    rotulo(cr, "MARRÓN", 540, 310, 150, "billete", -.03, (lt - .4) / .35)

@escena
def sabotaje(cr, t, lt, d):
    sp = lt > 1.5
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, calle_boston, SUELO)
        persona(cr, 340, 1440, 1.05, "picaro" if not sp else "susto", (1, 0), t, ropa=(90, 90, 110), gorro="chistera", cg=(40, 30, 40), bigote=True, md=(200, -380), gd="señala", ad=-.2, mi=(-130, -240))
        if not sp:
            with en(cr, 820, 1100, 1.0 + .05 * math.sin(t * 3)): suave(cr, [(-120, 230), (-140, -40), (-60, -200), (60, -200), (140, -40), (120, 230)]); col(cr, (60, 40, 80), .8); cr.fill(); texto(cr, "?", 0, -40, 160, "billete", BLANCO, fondo=.05)
        else:
            persona(cr, 790, 1440, 1.05, "enfado", (-1, 0), t, ropa=(40, 60, 140), gafas=True, pelo=(60, 40, 30), md=(-170, -400), gd="señala", ad=3.3, mi=(130, -240), flip=True)
            texto(cr, "!", 330, 720, 160, "billete", ROJO, fondo=.05)
        tique(cr, 560, 1640, .7, "duda" if not sp else "chulo", (1 if not sp else -1, -.5), t, sombra_=False)
    rotulo(cr, "¿SABOTAJE?" if not sp else "LA EMPRESA", 540, 320, 120, "billete", -.03, ((lt if not sp else lt - 1.5) - .2) / .35, maxw=900)

@escena
def mar(cr, t, lt, d):
    k = ramp(lt, .2, 1.6)
    with camara(cr, 1.05 + .04 * ease(lt / d), 540, 1000):
        capa(cr, cielo_mar, 1000, "dia")
        with en(cr, 300, 1040 + 10 * math.sin(t * 2)):                                        # barco bomberos
            poli(cr, [(-240, -40), (240, -40), (180, 60), (-200, 60)]); vol(cr, ROJO, 9); caja(cr, -120, -150, 200, 110, 12); vol(cr, BLANCO, 8); caja(cr, 60, -200, 40, 60, 8); vol(cr, METAL, 6)
        for i in range(12): q = (t * 1.2 + i / 12) % 1; elipse(cr, lerp(380, 900, q), 860 - 400 * q + 520 * q * q, 22 + 10 * q, 22 + 10 * q); vol(cr, (120, 200, 255), 5)
        cr.rectangle(-W, 1180, 3 * W, 2 * H); vol(cr, (150, 140, 140), 9, som=0)
        charco(cr, 1400, 120 * (1 - k), t)
        tique(cr, 780, 1500, .95, "feliz" if lt > 1 else "normal", (-1, -.3), t, mi=(-160, -300), md=(170, -420), gd="abierta")
    rotulo(cr, "AGUA DEL MAR", 540, 320, 120, "billete", -.03, (lt - .3) / .35, maxw=900)

@escena
def final(cr, t, lt, d):
    f = t * 15
    with camara(cr, 1.06, 540, 1000):
        capa(cr, calle_boston, SUELO, dx=-200 * lt)
        tique(cr, 640, 1420, 1.1, "panico", (1, 0), t, **carrera(f)); polvo(cr, 560, 1420, (f / math.pi) % 1, .6); gotas(cr, 640, 740, t, 3, 1)
        riada(cr, lerp(-500, 80, ease(lt / d)), 1330, 520, t)
    rotulo(cr, "¡CORRE!", 640, 320, 150, "billete", .03, (lt - .2) / .3)

@escena
def bucle(cr, t, lt, d):
    with camara(cr, 1.04 + .08 * ease(lt / d), 640, 1000):
        capa(cr, calle_boston, SUELO)
        tanque(cr, 720, 1150, .95, t, roto=.25 * ramp(lt, 1.0, 1.6))
        tique(cr, 300, 1420, 1.1, "duda" if lt < 1.2 else "susto", (1, -.4), t, mi=(-130, -240), md=(60, -480), gd="abierta")
        if lt > 1.0: tiembla(cr, 720, 800, 320, -.6, .2)
