"""Escenas del Short B7 (BILLETE SOLO IDA): ¿sobrevivirías en las minas de plata de Potosí?
Estilo VIVO (ESTILO.md): tique es el mitayo que sube sacos por una escalera de palos; el saco de 45 kg y el Cerro Rico son los objetos protagonistas.
Tragedia real: tique sufre y se cansa, nadie se ríe. Fuentes: Gil Montero, IRSH 2011; ANU Press («Mining: Zacatecas to Potosí»); Biblioteca del Congreso (2022)."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B7_potosi"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B7_potosi_voz.json"
HOOK = "¿SOBREVIVIRÍAS EN LAS MINAS DE PLATA DE POTOSÍ?"
ACCENT = ("MINAS", "POTOSÍ?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 41.0
SFX = {"tonelada": "hit", "ciudad": "boom", "mita": "hit", "giro": "hit", "cifras": "whoosh", "muertos": "whoosh", "bucle": "hit"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
PLATA = (220, 230, 250)
PONCHOS = ((230, 70, 60), (60, 150, 220), (250, 180, 40), (150, 70, 170), (60, 170, 110))

def escena(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc

# ---------- objetos ----------
def escala(cr, x, y0, y1, w=200, c=(170, 110, 60)):
    for sg in (-1, 1): linea(cr, [(x + sg * w / 2, y0), (x + sg * w / 2, y1)], 26, c)
    n = int(abs(y0 - y1) / 90)
    for i in range(n + 1): yy = y0 - i * 90 * (1 if y0 > y1 else -1); linea(cr, [(x - w / 2, yy), (x + w / 2, yy)], 18, cla(c, .15))
def costal(cr, x, y, e=1.0, r=0.0, c=(200, 150, 100)):
    """Saco de mineral a la espalda, con piedras de plata asomando."""
    with en(cr, x, y, e, r):
        suave(cr, [(-80, 0), (-100, -80), (-70, -170), (70, -170), (100, -80), (80, 0), (0, 12)]); vol(cr, c, 9)
        for i in range(4): elipse(cr, -45 + i * 30, -172, 22, 18); vol(cr, (150, 80, 70) if i % 2 else PLATA, 5)
        linea(cr, [(-60, -130), (0, -120), (60, -130)], 9, osc(c, .3), curva=True)
def minero(cr, x, y, e, t, i=0, expr="agotado", **k):
    persona(cr, x, y, e, expr, k.pop("mira", (0, 0)), t, piel=(200, 140, 100), pelo=(30, 20, 30), ropa=PONCHOS[i % 5], gorro=k.pop("gorro", None), **k)
def llama_(cr, x, y, e, t, flip=False):
    with en(cr, x, y, e, 0, -1 if flip else 1):
        sombra(cr, 0, 0, 120)
        for q in (-80, -40, 50, 90): linea(cr, [(q, -150), (q + 6 * math.sin(t * 6 + q), 0)], 24, (240, 230, 210))
        suave(cr, [(-120, -230), (100, -240), (130, -150), (-110, -140)]); vol(cr, (245, 236, 220), 9)
        caja(cr, 90, -420, 60, 230, 30); vol(cr, (245, 236, 220), 9); elipse(cr, 140, -420, 60, 40); vol(cr, (245, 236, 220), 8)
        for sg in (-1, 1): elipse(cr, 110 + sg * 14, -470, 10, 26); vol(cr, (245, 236, 220), 5)
        elipse(cr, 150, -428, 9, 10); plano(cr, INK); caja(cr, -60, -270, 120, 50, 16); vol(cr, ROJO, 6)
def frasco(cr, x, y, e=1.0, t=0.0):
    with en(cr, x, y, e):
        caja(cr, -30, -200, 60, 60, 10); vol(cr, (150, 100, 60), 7)
        suave(cr, [(-40, -150), (40, -150), (110, -40), (90, 20), (-90, 20), (-110, -40)]); vol(cr, (190, 230, 255), 9, som=.1)
        suave(cr, [(-96, -30), (96, -30), (90, 16), (-90, 16)]); vol(cr, PLATA, 6)
        for i in range(3): elipse(cr, -50 + i * 50, -30 + 4 * math.sin(t * 5 + i), 14, 8); plano(cr, BLANCO, 0, .8)
        texto(cr, "Hg", 0, -80, 60, "billete", BLANCO, fondo=.04)
def moneda(cr, x, y, r=30, g=0.0):
    with en(cr, x, y, 1, 0, max(.15, abs(math.cos(g)))): elipse(cr, 0, 0, r, r); vol(cr, PLATA, 6); elipse(cr, 0, 0, r * .6, r * .6); plano_borde(cr, 4)
def sube(cr, x, y, e, t, expr="agotado", cuerda=True):
    """tique de espaldas a la pared subiendo la escalera con el saco."""
    f = t * 3; s = math.sin(f)
    tique(cr, x, y, e, expr, (0, -.6), t, mochila=False, pi=(-60, -60 * max(0, s)), pd=(60, -60 * max(0, -s)), mi=(-230, -500 - 40 * s), md=(230, -500 + 40 * s), gi="agarra", gd="agarra", incl=.05 * s, sombra_=False,
          detras=lambda cr: costal(cr, -80, -250, 1.0, -.1))

# ---------- escenas ----------
@escena
def escalera(cr, t, lt, d):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000, 0, 0, -30 * lt):
        capa(cr, socavon, SUELO)
        escala(cr, 540, 2200, -200, 500)
        halo(cr, 540, -100, 400, (255, 240, 180), .6)
        sube(cr, 540, 1520 - 40 * lt, 1.1, t)
        gotas(cr, 640, 780 - 40 * lt, t, 3, 1.1)
@escena
def sacos(cr, t, lt, d):
    with camara(cr, 1.06 + .05 * ease(lt / d), 540, 1000):
        capa(cr, socavon, SUELO, blur=2)
        for i in range(24):                                                              # los 24 sacos que faltan
            k = ramp(lt, i * .05, i * .05 + .25)
            if k <= 0: continue
            costal(cr, 160 + (i % 6) * 150, 1300 - (i // 6) * 110, .55 * rebote(k), .1 * math.sin(i))
        tique(cr, 800, 1580, .8, "panico", (-1, -.4), t, md=(-150, -460), gd="abierta", mi=(-150, -260), detras=lambda cr: costal(cr, -80, -250, 1.0, -.1))
    rotulo(cr, "24 SACOS", 540, 300, 140, "billete", -.03, (lt - .3) / .35)
@escena
def tonelada(cr, t, lt, d):
    k = ramp(lt, .3, 1.4)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, cerro_rico, SUELO, blur=3)
        with en(cr, 540, 1180, 1, -.14 * (1 - k) + .0):                                  # balanza: coche contra sacos
            linea(cr, [(0, 0), (0, 160)], 30, (110, 70, 40)); poli(cr, [(-80, 200), (80, 200), (0, 140)]); vol(cr, (110, 70, 40), 7)
            linea(cr, [(-420, 0), (420, 0)], 26, MADERA)
            auto(cr, -300, -10, .9, AZUL, t)
            for i in range(10): costal(cr, 200 + (i % 4) * 70, -10 - (i // 4) * 70, .45)
        tique(cr, 540, 1620, .75, "susto", (0, -.7), t, mi=(-150, -300), md=(150, -300), sombra_=False)
    rotulo(cr, "+1.000 KG AL DÍA", 540, 300, 110, "billete", -.03, (lt - .3) / .35, maxw=940)
@escena
def ciudad(cr, t, lt, d):
    with camara(cr, 1.12 - .08 * ease(lt / d), 540, 900):
        capa(cr, cerro_rico, SUELO, dx=-10 * lt)
        with en(cr, 900, 1330):                                                          # el Teide, más bajo, como comparación
            poli(cr, [(-160, 0), (-30, -260), (30, -260), (160, 0)]); vol(cr, (130, 100, 90), 8); poli(cr, [(-30, -260), (0, -290), (30, -260), (12, -230), (-12, -230)]); vol(cr, BLANCO, 5)
            texto(cr, "TEIDE", 0, 50, 50, "billete", BLANCO, fondo=.04)
        tique(cr, 380, 1450, 1.05, "agotado", (.6, -.5), t, mi=(-120, -300 + 20 * math.sin(t * 6)), md=(120, -300 - 20 * math.sin(t * 6)), incl=.08 * math.sin(t * 2))
        for i in range(4): f = (t * .8 + i / 4) % 1; elipse(cr, 470 + 20 * i, 720 - 60 * f, 14 + 14 * f, 12 + 12 * f); plano(cr, BLANCO, 0, .6 * (1 - f))   # vaho
    rotulo(cr, "4.100 M", 540, 300, 140, "billete", -.03, (lt - .4) / .35)
@escena
def cerro(cr, t, lt, d):
    with camara(cr, 1.0 + .12 * ease(lt / d), 590, 800):
        capa(cr, cerro_rico, SUELO)
        for i in range(10): q = (t * .3 + i / 10) % 1; x = 400 + (i * 97) % 400; y = 700 - q * 200; elipse(cr, x, y, 16, 16); vol(cr, PLATA, 4); halo(cr, x, y, 40, BLANCO, .4 * (1 - q))
        llama_(cr, 250, 1400, .9, t)
        tique(cr, 760, 1460, 1.0, "susto", (-.4, -1), t, mi=(-150, -260), md=(160, -470), gd="señala", ad=-1.9)
    rotulo(cr, "CERRO RICO", 540, 300, 120, "billete", .03, (lt - .3) / .35, maxw=900)
@escena
def madrid(cr, t, lt, d):
    k = ease(lt / (d * .8))
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, cerro_rico, SUELO, blur=4)
        for x, h, tx in ((330, 640 * k, "POTOSÍ"), (750, 320 * k, "MADRID")):            # dos torres de gente
            n = int(h / 70)
            for j in range(n):
                for i in range(3): elipse(cr, x - 70 + i * 70, 1250 - j * 70, 30, 30); vol(cr, PONCHOS[(i + j) % 5] if tx == "POTOSÍ" else (200, 180, 160), 5)
            texto(cr, tx, x, 1340, 60, "billete", BLANCO, fondo=.04)
        texto(cr, "160.000", 330, 1250 - 640 * k - 80, 70, "billete", AMARILLO, fondo=.05)
        tique(cr, 540, 1700, .5, "susto", (1, -.6), t, sombra_=False)
    rotulo(cr, "EL DOBLE", 540, 300, 140, "billete", -.03, (lt - .4) / .35)
@escena
def mita(cr, t, lt, d):
    sel = lt > 1.4
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, cerro_rico, SUELO, blur=2)
        for i in range(5): minero(cr, 90 + i * 130 + (i > 2) * 130, 1380 - (i % 2) * 40, .6, t, i, "normal" if not sel else "triste", sombra_=True)
        x = 480; tique(cr, x, 1440 - (40 if sel else 0), .75, "normal" if not sel else "susto", (0, -.5), t, mi=(-120, -260), md=(120, -260))
        if sel: halo(cr, x, 1100, 260, AMARILLO, .5); flecha(cr, 820, 640, 560, 900, .3, 44, AMARILLO, ramp(lt, 1.4, 1.8))
        persona(cr, 930, 1420, .8, "enfado", (-1, 0), t, ropa=(40, 40, 60), gorro="chistera", cg=(40, 30, 40), bigote=True, sombra_=False, md=(-150, -380), gd="señala", ad=3.6, flip=False)
    rotulo(cr, "1 DE CADA 7", 540, 300, 130, "billete", -.03, (lt - .3) / .35, maxw=900)
@escena
def camino(cr, t, lt, d):
    f = t * 7
    with camara(cr, 1.06, 540, 1000):
        capa(cr, cerro_rico, SUELO, dx=-60 * lt, blur=2)
        caja(cr, -200, 1260, 1500, 60, 20); plano(cr, (220, 180, 140))
        llama_(cr, 760, 1400, .8, t, flip=False)
        tique(cr, 420, 1430, 1.0, "agotado", (1, 0), t, **paso(f))
        for i in range(2): minero(cr, 160 - i * 140, 1440, .8, t, i + 2, "agotado", **paso(f + i), sombra_=True)
        n = 1 + int(60 * ease(lt / d)); texto(cr, f"DÍA {n}", 800, 720, 80, "billete", AMARILLO, fondo=.05)
    rotulo(cr, "2 MESES", 540, 300, 140, "billete", -.03, (lt - .3) / .35)
@escena
def mercurio(cr, t, lt, d):
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, socavon, SUELO, blur=2)
        frasco(cr, 720, 1260, 1.2 + .03 * math.sin(t * 3), t)
        for i in range(5): q = (t * .5 + i / 5) % 1; elipse(cr, 700 + 60 * math.sin(i + q * 4), 980 - q * 400, 22 + 30 * q, 18 + 24 * q); plano(cr, (200, 220, 200), 0, .5 * (1 - q))
        tique(cr, 330, 1460, 1.0, "asco", (1, 0), t, mi=(-120, -280), md=(30, -440), gd="abierta", ad=-2.4, incl=-.12)
        texto(cr, "HUANCAVELICA", 720, 840, 60, "billete", BLANCO, fondo=.04)
    rotulo(cr, "MERCURIO", 540, 300, 130, "billete", .03, (lt - .3) / .35)
@escena
def giro(cr, t, lt, d):
    a = .8 * math.sin(lt * 2.5)
    with camara(cr, 1.2 - .12 * ease(lt / d), 540, 1000, .02 * math.sin(lt * 2)):
        capa(cr, cerro_rico, SUELO)
        for i in range(5): minero(cr, 120 + i * 210, 1300, .55, t, i, "feliz", md=(120, -300), gd="agarra", sombra_=True); moneda(cr, 120 + i * 210 + 80, 1300 - 180, 20, t * 4 + i)
        tique(cr, 540, 1520, 1.05, "duda", (a, -.4), t, mochila=False, detras=lambda cr: costal(cr, -80, -250, 1.0, -.1), mi=(-150, -260), md=(150, -260))
    rotulo(cr, "¿Y LOS DEMÁS?", 540, 300, 120, "billete", -.03, (lt - .2) / .3, maxw=900)
@escena
def cifras(cr, t, lt, d):
    k = ease(lt / (d * .7))
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, cerro_rico, SUELO, blur=4)
        caja(cr, 90, 1220 - 600 * k, 300, 600 * k, 20); vol(cr, (90, 200, 120), 9)
        caja(cr, 480, 1220 - 52 * k, 300, 52 * k, 20); vol(cr, ROJO, 9)
        texto(cr, "58.800", 240, 1220 - 600 * k - 70, 80, "billete", AMARILLO, fondo=.05); texto(cr, "5.100", 630, 1220 - 52 * k - 70, 80, "billete", AMARILLO, fondo=.05)
        texto(cr, "TODOS", 240, 1290, 50, "billete", BLANCO, fondo=.03); texto(cr, "MITA", 630, 1290, 50, "billete", BLANCO, fondo=.03)
        tique(cr, 900, 1420, .75, "susto", (-1, -.3), t, md=(-150, -420), gd="señala", ad=3.3, mi=(-130, -240))
    rotulo(cr, "1603", 540, 300, 140, "billete", -.03, (lt - .3) / .35)
@escena
def sueldo(cr, t, lt, d):
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, cerro_rico, SUELO, blur=2)
        minero(cr, 300, 1440, 1.0, t, 1, "feliz", mira=(1, 0), md=(170, -440), gd="agarra", mi=(-130, -260))
        with en(cr, 300 + 190, 1440 - 470, 1.0, .1 * math.sin(t * 4)): suave(cr, [(-60, 0), (-70, -80), (-30, -110), (30, -110), (70, -80), (60, 0)]); vol(cr, (200, 160, 110), 8); texto(cr, "$", 0, -50, 60, "billete", AMARILLO, fondo=.04)
        for i in range(6): q = (lt * .9 + i / 6) % 1; moneda(cr, 620 + 240 * q, 700 + 500 * q * q, 26, t * 6 + i)
        tique(cr, 800, 1460, .95, "duda", (-1, -.3), t, mi=(-150, -260), md=(-110, -280), detras=lambda cr: costal(cr, -80, -250, 1.0, -.1), mochila=False)
    rotulo(cr, "SUELDO", 540, 300, 140, "billete", -.03, (lt - .3) / .35)
@escena
def peor(cr, t, lt, d):
    with camara(cr, 1.06 + .05 * ease(lt / d), 540, 1000):
        capa(cr, socavon, SUELO, blur=2)
        minero(cr, 230, 1420, .8, t, 3, "normal", md=(130, -260), mi=(-130, -260))
        tique(cr, 650, 1480, 1.05, "agotado", (0, .3), t, mochila=False, incl=.18, cad=(0, -190), mi=(-150, -200), md=(150, -200),
              detras=lambda cr: (costal(cr, -90, -240, 1.0, -.1), costal(cr, -100, -380, .85, .2)))
        for i in range(2): elipse(cr, 880 + i * 40, 1390, 26, 18); plano(cr, (120, 200, 255), 0, .7)
        moneda(cr, 860, 900, 22 + 2 * math.sin(t * 3), 0)
    rotulo(cr, "MENOS DINERO", 540, 300, 120, "billete", .03, (lt - .3) / .35, maxw=900)
@escena
def muertos(cr, t, lt, d):
    sw = int(lt / .8) % 2
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, museo, SUELO, blur=2)
        persona(cr, 280, 1440, 1.0, "enfado" if sw else "duda", (1, 0), t, ropa=(60, 90, 160), gafas=True, pelo=(120, 110, 110), md=(170, -420), gd="señala", ad=-.3, mi=(-130, -240))
        persona(cr, 800, 1440, 1.0, "duda" if sw else "enfado", (-1, 0), t, ropa=(170, 80, 60), peinado="moño", pelo=(60, 40, 30), md=(170, -420), gd="señala", ad=-.3, mi=(-130, -240), flip=True)
        with en(cr, 540, 760, 1.0 + .06 * math.sin(t * 4)): texto(cr, "?", 0, 0, 260, "billete", AMARILLO, fondo=.06)
        tique(cr, 540, 1640, .6, "triste", (0, -.8), t, sombra_=False)
    rotulo(cr, "SE DISCUTE", 540, 300, 130, "billete", -.03, (lt - .3) / .35, maxw=900)
@escena
def siglos(cr, t, lt, d):
    k = ease(lt / (d * .85)); a = int(lerp(1573, 1825, k))
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, cerro_rico, SUELO, blur=3)
        with en(cr, 540, 860, 1.0):
            caja(cr, -260, -200, 520, 380, 24); vol(cr, BLANCO, 10); caja(cr, -260, -200, 520, 110, 24); vol(cr, ROJO, 8)
            texto(cr, str(a), 0, 60, 150, "billete", INK, borde=0, fondo=0)
        for i in range(3): q = (lt * 2 + i / 3) % 1; caja(cr, 540 + 260 * q - 120, 760 - 280 * q + 600 * q * q, 240, 180, 16); plano(cr, BLANCO, 5, 1 - q)
        sube(cr, 220, 1520, .7, t)
    rotulo(cr, "250 AÑOS", 540, 300, 140, "billete", -.03, (lt - .3) / .35)
@escena
def bucle(cr, t, lt, d):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000, 0, 0, -30 * lt):
        capa(cr, socavon, SUELO)
        escala(cr, 540, 2200, -200, 500)
        halo(cr, 540, -100, 400, (255, 240, 180), .6)
        sube(cr, 540, 1520 - 40 * lt, 1.1, t, "agotado" if lt < 1.5 else "susto")
        gotas(cr, 640, 780 - 40 * lt, t, 3, 1.1)
