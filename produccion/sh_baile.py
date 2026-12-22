"""Escenas del Short B4 (BILLETE SOLO IDA): ¿sobrevivirías a la epidemia de baile de 1518? Estrasburgo, julio-septiembre de 1518.
Estilo VIVO (ESTILO.md): tique vive la plaga como vecino de la calle; la vecina que baila es persona(...) con falda verde y moño."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B4_baile"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B4_baile_voz.json"
HOOK = "¿SOBREVIVIRÍAS A LA EPIDEMIA DE BAILE DE 1518?"
ACCENT = ("BAILE", "1518?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 45.0
SFX = {"pies": "hit", "cuatrocientos": "boom", "peor": "hit", "quince": "hit", "pan": "whoosh", "miedo": "boom", "prohibe": "hit", "bucle": "whoosh"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
VEC = dict(peinado="moño", pelo=(150, 70, 40), ropa=(250, 120, 60), falda=(40, 160, 110), piel=(255, 204, 164))   # la vecina

def escena(fn):
    """Como esc() de vivo.py, pero la escena recibe también los tiempos de cada frase dentro del plano (cu)."""
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def cue(cu, i): return cu[i] if len(cu) > i else 99

def baila(f, amp=1.0):
    """Pose de baile frenético: pies que saltan, brazos arriba alternos, cadera que se mece."""
    s, c = math.sin(f), math.cos(f)
    return dict(pi=(-80 + 24 * s, -max(0, s) * 70 * amp), pd=(80 + 24 * s, -max(0, -s) * 70 * amp), cad=(14 * s * amp, -214 + 10 * abs(c)),
                mi=(-180 - 20 * c, -430 + 130 * s * amp), md=(180 + 20 * c, -430 - 130 * s * amp), incl=.14 * s * amp, gc=.12 * c * amp)
def vecina(cr, x, y, e, t, expr="agotado", f=None, amp=1.0, **k):
    persona(cr, x, y, e, expr, (math.sin(t * 2) * .5, -.2), t, **VEC, **baila(t * 9 if f is None else f, amp), **k)
def bailarin(cr, x, y, e, t, i):
    rng = np.random.default_rng(i); ropa = ((60, 120, 220), (220, 60, 90), (240, 180, 40), (120, 70, 180), (40, 170, 150))[i % 5]
    persona(cr, x, y, e, ("agotado", "susto", "panico", "agotado")[i % 4], (math.sin(t + i), 0), t, ropa=ropa, pelo=((90, 50, 30), (40, 30, 30), (200, 150, 60))[i % 3],
            peinado=("corto", "largo", "rizos", "calvo", "moño")[i % 5], falda=(ropa if i % 3 == 1 else None), gorro=("marinero" if i % 7 == 3 else None), barba=(i % 4 == 2), **baila(t * (8 + rng.random() * 3) + i * 1.7, .9))
def nota(cr, x, y, e=1.0, c=AMARILLO, g=0.0):
    with en(cr, x, y, e, g): elipse(cr, 0, 0, 34, 26); vol(cr, c, 7); linea(cr, [(30, -6), (30, -120), (80, -96)], 14); linea(cr, [(30, -6), (30, -120), (80, -96)], 6, c)
def tachon(cr, x, y, r, k=1.0, w=26):
    if k <= 0: return
    for a in (.8, -.8):
        q = r * k; linea(cr, [(x - math.cos(a) * q, y - math.sin(a) * q), (x + math.cos(a) * q, y + math.sin(a) * q)], w + 16); linea(cr, [(x - math.cos(a) * q, y - math.sin(a) * q), (x + math.cos(a) * q, y + math.sin(a) * q)], w, ROJO)
def pergamino(cr, x, y, e, g=0.0, txt=None):
    with en(cr, x, y, e, g):
        caja(cr, -170, -210, 340, 420, 20); vol(cr, (250, 232, 190), 9)
        for yy in (-220, 210): elipse(cr, 0, yy, 190, 30); vol(cr, (214, 180, 120), 8)
        for q in range(6): linea(cr, [(-120, -130 + q * 52), (120 - 40 * (q % 2), -130 + q * 52)], 9, (150, 110, 80), .8)
        if txt: texto(cr, txt, 0, -10, 120, "billete", ROJO, fondo=.05)
def caballo(cr, x, y, e, t, c=(160, 96, 52)):
    with en(cr, x, y, e):
        sombra(cr, 0, 0, 200)
        for q, ph in ((-120, 0), (-70, 1), (90, 2), (140, 3)): tubo(cr, [(q, -190), (q + 4, -100), (q + 10 * math.sin(t * 3 + ph), -10)], 30, osc(c, .1), 6)
        suave(cr, [(-180, -260), (0, -290), (170, -270), (190, -180), (0, -160), (-180, -170)]); vol(cr, c, 9)
        with en(cr, 190, -300, 1, -.5 + .06 * math.sin(t * 2)): caja(cr, -40, -150, 90, 190, 40); vol(cr, c, 9); elipse(cr, 20, -170, 18, 30); vol(cr, c, 6); elipse(cr, 30, -100, 13, 15); plano(cr, INK); elipse(cr, 26, -105, 5, 5); plano(cr, BLANCO)
        linea(cr, [(-180, -250), (-240, -160 + 10 * math.sin(t * 4))], 26, osc(c, .5))

# ---------- escenas ----------
@escena
def calle(cr, t, lt, d, cu):
    c1 = cue(cu, 1); p = lt > c1 - .1
    with camara(cr, (1.05 + .04 * ease(lt / c1)) if not p else 1.22 + .05 * ease((lt - c1) / 3), 540 if not p else 560, 1000):
        capa(cr, calle_medieval, SUELO, dx=-20 * lt)
        caja(cr, 170, 760, 220, 470, 8); vol(cr, (110, 64, 40), 9)                     # la puerta de tique
        tique(cr, 300, 1360, 1.1, "normal" if lt < 2.2 else "susto", (1, 0), t, mi=(-120, -230), md=(110, -380) if lt > 2.2 else (130, -240), gd="abierta", incl=-.05 * (lt > 2.2))
        vecina(cr, 690, 1380, 1.2, t, "agotado" if lt < c1 else "panico", amp=.6 + .5 * ramp(lt, 0, 2))
        polvo(cr, 690, 1380, (lt * 2.2) % 1, .8)
        if p:
            k = ramp(lt, c1, c1 + .4)
            for i in range(3): nota(cr, 330 + i * 150, 560 + 30 * math.sin(t * 3 + i), .9 * k, AMARILLO, -.2 + .2 * i)
            tachon(cr, 480, 520, 230, ramp(lt, c1 + .5, c1 + .9))
            gotas(cr, 690, 690, t, 3, 1.1)
    if p: rotulo(cr, "SIN MÚSICA", 540, 300, 120, "billete", -.03, (lt - c1 - .9) / .35)

@escena
def pies(cr, t, lt, d, cu):
    with camara(cr, 1.0 + .06 * ease(lt / d), 540, 1200, .02 * math.sin(t * 2)):
        capa(cr, calle_medieval, SUELO, "ocaso", dx=30 * math.sin(lt))
        with en(cr, 560, 510, 2.8, 0):                                               # plano de los pies: la vecina, muy cerca
            f = t * 10; s = math.sin(f)
            persona(cr, 0, 300, 1, "agotado", (0, 0), t, **VEC, pi=(-90, -max(0, s) * 60), pd=(90, -max(0, -s) * 60), mi=(-170, -250), md=(170, -250), zap=(230, 90, 100))
        for sg in (-1, 1): halo(cr, 560 + sg * 210, 1330, 140, ROJO, .45)
        tique(cr, 900, 1430, .9, "asco" if lt > 1 else "susto", (-1, .3), t, mi=(-130, -300), md=(120, -250), incl=.08); gotas(cr, 900, 960, t, 2, .9)
    rotulo(cr, "DÍA 2", 300, 330, 140, "billete", -.04, (lt - .3) / .35)

@escena
def contagio(cr, t, lt, d, cu):
    n = 1 + int(29 * ease(lt / (d * .8)))
    with camara(cr, 1.08 - .04 * ease(lt / d), 540, 1000):
        capa(cr, calle_medieval, SUELO, dx=-15 * lt)
        for i in range(min(n, 12)):
            j = i + 1; x = 120 + (j * 173) % 860; y = 1240 + (j * 37) % 70
            bailarin(cr, x, y, .5, t, j)
        vecina(cr, 540, 1440, .95, t)
        w = 5 * math.sin(t * 30) * (lt > 1.2)
        tique(cr, 880, 1500, .95, "panico" if lt > 1.2 else "susto", (-1, 0), t, mi=(-150, -300), md=(140, -320), pd=(70 + 40 * abs(math.sin(t * 10)) * (lt > 1.2), -30 * abs(math.sin(t * 10)) * (lt > 1.2)), incl=-.06, cc=(w, 0))
        if lt > 1.2: tiembla(cr, 950, 1470, 60, -1.2, -.2)
    rotulo(cr, f"+{n}", 540, 300, 150, "billete", -.03, (lt - .2) / .3)

@escena
def cuatrocientos(cr, t, lt, d, cu):
    with camara(cr, 1.0 + .08 * ease(lt / d), 540, 900):
        capa(cr, calle_medieval, 1000, "ocaso", blur=2)
        for row in range(4):
            for i in range(9):
                j = row * 9 + i; x = 60 + i * 120 + (row % 2) * 60; y = 1060 + row * 90
                if j * .09 > lt + .4: continue
                bailarin(cr, x, y, .28 + row * .05, t, j + 3)
        pergamino(cr, 820, 1520, .7, .12 + .03 * math.sin(t * 2), "400")
        tique(cr, 240, 1640, .85, "panico", (1, -.3), t, mi=(-160, -440), md=(160, -440), incl=.04 * math.sin(t * 6)); gotas(cr, 240, 1100, t, 3, .9)
    rotulo(cr, "EN UN MES", 540, 330, 120, "billete", .03, (lt - .4) / .35)

@escena
def medicos(cr, t, lt, d, cu):
    c1 = cue(cu, 1); p = lt > c1 - .1
    with camara(cr, 1.06 + .05 * ease(lt / d), 540 if not p else 400, 1000):
        capa(cr, calle_medieval, SUELO, dx=-10 * lt)
        persona(cr, 300, 1400, 1.15, "chulo" if not p else "feliz", (.6, 0), t, ropa=(40, 30, 60), pelo=(220, 220, 220), barba=True, gafas=True, gorro="chistera", cg=(30, 20, 40),
                md=(200, -470) if p else (150, -330), gd="señala" if p else "agarra", ad=-1.0 if p else -.4, mi=(-130, -230))
        if not p:                                                                       # la sangre "que hierve" en el matraz
            with en(cr, 470, 1040, 1, .1 * math.sin(t * 3)):
                poli(cr, [(-26, -170), (26, -170), (26, -90), (110, 60), (-110, 60), (-26, -90)]); vol(cr, (220, 240, 255), 9)
                cr.save(); poli(cr, [(-26, -170), (26, -170), (26, -90), (110, 60), (-110, 60), (-26, -90)]); cr.clip(); cr.rectangle(-120, -40 + 6 * math.sin(t * 8), 240, 120); plano(cr, ROJO); cr.restore()
                for i in range(5): f = (t * 1.5 + i / 5) % 1; elipse(cr, -40 + i * 20, -60 - f * 260, 14 + 20 * f, 14 + 20 * f); plano(cr, BLANCO, 4, 1 - f)
                for i in range(4): suave(cr, [(-80 + i * 50, 120), (-60 + i * 50, 80 - 30 * abs(math.sin(t * 9 + i))), (-40 + i * 50, 120)]); vol(cr, NARANJA, 5)
            tique(cr, 820, 1420, 1.0, "duda", (-1, 0), t, mi=(-140, -250), md=(60, -480), gd="abierta", incl=-.05)
        else:
            vecina(cr, 800, 1400, 1.05, t, "agotado", amp=1.2); gotas(cr, 800, 720, t, 4, 1.2); gotas(cr, 800, 720, t + .4, 3, 1.0)
    if not p: rotulo(cr, "SANGRE CALIENTE", 540, 330, 110, "billete", -.03, (lt - .6) / .35, maxw=900)
    else: rotulo(cr, "¡A SUDAR!", 600, 330, 140, "billete", .03, (lt - c1 - .3) / .35)

@escena
def tarima(cr, t, lt, d, cu):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, calle_medieval, 1180, dx=10 * lt)
        caballo(cr, 870, 1210, .6, t); caballo(cr, 150, 1190, .5, t + 1, (90, 60, 50))
        for i in range(5):                                                             # las tablas caen y rebotan
            k = rebote((lt - .2 - i * .25) / .4)
            if lt > .2 + i * .25: caja(cr, 220 + i * 130, 1250 - 600 * (1 - k), 120, 50, 8); vol(cr, MADERA, 8)
        if lt > 1.4: [(cr.rectangle(240 + i * 300, 1300, 30, 120), vol(cr, osc(MADERA, .2), 7)) for i in range(3)]
        f = t * 12; r = abs(math.sin(f))
        tique(cr, 540, 1500, 1.0, "feliz" if lt < 1.5 else "duda", (.4, -.3), t, md=(170, -360 + 100 * r), gd="agarra", ad=-1.6, mi=(-150, -240))
        with en(cr, 720, 1130 + 100 * r, 1, -1.6 + .8 * r): caja(cr, -10, -10, 150, 22, 8); vol(cr, MADERA, 6); caja(cr, 110, -40, 40, 80, 8); vol(cr, METAL, 6)   # martillo
        if r > .95: polvo(cr, 760, 1250, .5, .5)
    rotulo(cr, "TARIMA", 540, 320, 140, "billete", -.03, (lt - .4) / .35)

@escena
def musicos(cr, t, lt, d, cu):
    with camara(cr, 1.06 + .04 * math.sin(lt), 540, 1000):
        capa(cr, calle_medieval, 1150, dx=-12 * lt)
        cr.rectangle(-60, 1150, 1200, 70); vol(cr, MADERA, 9)
        for i in range(4): bailarin(cr, 160 + i * 250, 1170, .5, t, i + 10)
        b = abs(math.sin(t * 8))
        persona(cr, 220, 1560, .9, "feliz", (.5, 0), t, ropa=(200, 40, 60), gorro="marinero", mi=(-40, -260 - 60 * b), md=(150, -260 - 60 * (1 - b)), gi="puño", gd="puño")
        with en(cr, 270, 1360): caja(cr, -110, -90, 220, 180, 30); vol(cr, (230, 60, 60), 9); elipse(cr, 0, -90, 110, 28); vol(cr, (250, 236, 210), 7)
        persona(cr, 820, 1560, .9, "feliz", (-.5, -.2), t + 1, ropa=(60, 110, 220), barba=True, mi=(-150, -380), md=(-30, -390), gi="agarra", gd="agarra", incl=-.05)
        with en(cr, 760, 1190, 1, -.35): caja(cr, -180, -14, 230, 28, 12); vol(cr, (240, 200, 90), 6)
        for i in range(6): f = (t * .6 + i / 6) % 1; nota(cr, 300 + i * 90 + 60 * math.sin(f * 6), 1100 - f * 600, .7, (AMARILLO, ROSA, CIELO)[i % 3], .3 * math.sin(t + i))
        for i in range(5):
            f = (lt * .9 + i / 5) % 1
            with en(cr, 540 + (i - 2) * 80, 450 + f * 700, 1, f * 6): elipse(cr, 0, 0, 30, 30 * abs(math.cos(f * 6)) + 4); vol(cr, AMARILLO, 6)
    rotulo(cr, "PAGA LA CIUDAD", 540, 300, 110, "billete", .03, (lt - .3) / .35, maxw=900)

@escena
def peor(cr, t, lt, d, cu):
    tem = 10 * ramp(lt, .2, .5)
    with camara(cr, 1.12, 540, 1000, 0, tem * math.sin(t * 50), tem * math.cos(t * 43)):
        capa(cr, calle_medieval, SUELO, "ocaso")
        for j in range(14): bailarin(cr, (j * 151 + lt * 60 * (1 if j % 2 else -1)) % 1200 - 60, 1250 + (j % 3) * 60, .55 + .05 * (j % 3), t, j + 20)
        tique(cr, 540, 1560, 1.1, "panico", (0, 0), t, mi=(-200, -470), md=(200, -470), incl=.05 * math.sin(t * 9)); gotas(cr, 540, 900, t, 4, 1.1)
    rotulo(cr, "PEOR", 540, 320, 160, "billete", -.03, (lt - .2) / .3)

@escena
def quince(cr, t, lt, d, cu):
    c1 = 2.3
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, calle_medieval, SUELO, "tormenta", blur=3)
        pergamino(cr, 640, 880, 1.5, -.05 + .02 * math.sin(t * 2), "15")
        tique(cr, 250, 1450, 1.1, "duda" if lt < c1 else "picaro", (1, -.4), t, mi=(-130, -240), md=(150, -420), gd="señala", ad=-.8)
        k = rebote((lt - c1 - .3) / .3)
        if lt > c1 + .3:
            with en(cr, 640, 900, k, -.25):
                caja(cr, -330, -80, 660, 160, 20); col(cr, ROJO); cr.set_line_width(22); cr.stroke(); texto(cr, "SIN PRUEBAS", 0, 0, 92, "billete", ROJO, borde=10, fondo=0)
    rotulo(cr, "¿AL DÍA?", 540, 300, 130, "billete", .03, (lt - .4) / .35)

@escena
def pan(cr, t, lt, d, cu):
    sp = lt > 2.6
    with camara(cr, 1.06 + .04 * ease(lt / d), 540, 1000):
        capa(cr, calle_medieval, SUELO, dx=-10 * lt)
        if not sp:
            with en(cr, 600, 1000, 1.3, .05 * math.sin(t * 3)):
                suave(cr, [(-230, 40), (-200, -90), (-80, -150), (80, -150), (200, -90), (230, 40), (0, 90)]); vol(cr, (220, 150, 70), 10)
                for q in (-120, -40, 40, 120): linea(cr, [(q - 20, -110), (q + 20, -60)], 10, osc((220, 150, 70), .4))
                for q in (-150, 10, 150): poli(cr, [(q - 12, -100), (q + 6, -210), (q + 18, -96)]); vol(cr, (60, 30, 60), 6)   # el cornezuelo
                ojos(cr, 0, -40, 28, "picaro", (-.5, 0), t, (220, 150, 70)); boca(cr, 10, 20, 26, "picaro")
            tique(cr, 230, 1450, 1.05, "duda", (1, 0), t, mi=(-130, -240), md=(150, -380), gd="señala", ad=-.5)
            tachon(cr, 600, 980, 300, ramp(lt, 1.6, 2.0))
            rotulo(cr, "NO FUE EL PAN", 540, 300, 120, "billete", -.03, (lt - .4) / .35, maxw=900)
        else:
            q = lt - 2.6; f = t * 9
            tique(cr, 540, 1440, 1.25, "agotado", (0, .4), t, pi=(-70, 0), pd=(70, 0), mi=(-200, -420 + 40 * math.sin(f)), md=(200, -420 - 40 * math.sin(f)), incl=.03 * math.sin(f))
            for sg in (-1, 1):                                                          # la sangre que no llega a las piernas
                k = clamp(q / 1.5)
                linea(cr, [(540 + sg * 80, 1140), (540 + sg * 85, 1140 + 260 * (1 - k))], 26, ROJO, .85)
                elipse(cr, 540 + sg * 85, 1410, 90, 30); plano(cr, (120, 170, 255), 0, .5 * k)
            tachon(cr, 540, 1300, 150, ramp(q, 1.2, 1.6), 20)
            rotulo(cr, "PIERNAS DORMIDAS", 540, 300, 110, "billete", .03, (q - .2) / .35, maxw=900)

@escena
def miedo(cr, t, lt, d, cu):
    c1 = cue(cu, 1); p = lt > c1 - .1
    if not p:
        with camara(cr, 1.05 + .05 * ease(lt / c1), 540, 1000):
            capa(cr, calle_medieval, SUELO, "tormenta", dx=-10 * lt)
            with en(cr, 540, 480 + 20 * math.sin(t * 2), 1.4):                            # la nube de la maldición
                nube(cr, 0, 0, 1.4, (120, 100, 160)); ojos(cr, 10, -10, 30, "enfado", (0, .6), t, (150, 130, 190)); boca(cr, 10, 40, 30, "dientes")
            for i in range(3):
                with en(cr, 230 + i * 300, 1290): elipse(cr, 0, 0, 90, 30); vol(cr, (200, 140, 90), 7); elipse(cr, 0, -6, 70, 16); plano(cr, (110, 70, 50))   # cuencos vacíos
            persona(cr, 820, 1500, .9, "triste", (-.5, -.5), t, ropa=(120, 110, 100), peinado="largo", pelo=(110, 80, 50), falda=(110, 90, 80), mi=(-60, -260), md=(60, -260))
            tique(cr, 280, 1520, 1.0, "susto", (.7, -.8), t, mi=(-150, -260), md=(150, -260), incl=.04 * math.sin(t * 7))
        rotulo(cr, "SAN VITO", 540, 760, 110, "billete", -.03, (lt - 2.2) / .35)
    else:
        q = lt - c1
        with camara(cr, 1.1 + .06 * ease(q / 3), 540, 1000, .015 * math.sin(t * 3)):
            capa(cr, calle_medieval, SUELO, "tormenta")
            k = ease(q / 1.2)
            with en(cr, 540, 760, .6 + .7 * k):                                         # la sombra del miedo que mueve a los bailarines
                suave(cr, [(-260, 300), (-280, -80), (-160, -320), (0, -380), (160, -320), (280, -80), (260, 300), (130, 220), (0, 320), (-130, 220)]); col(cr, (60, 30, 90), .85); cr.fill()
                ojos(cr, 0, -150, 44, "enfado", (0, .5), t, (60, 30, 90)); boca(cr, 0, -40, 40, "dientes")
                for sg in (-1, 1):
                    for j in range(2): linea(cr, [(sg * 230, 150 + j * 60), (sg * (300 + 40 * j), 520)], 4, (150, 120, 190), .8)
            for i in range(4): bailarin(cr, 150 + i * 260, 1300 + (i % 2) * 40, .55, t, i + 30)
            tique(cr, 540, 1560, 1.0, "panico", (0, -.7), t, mi=(-200, -460), md=(200, -460)); gotas(cr, 540, 900, t, 3, 1.0)
        rotulo(cr, "MIEDO", 540, 300, 160, "billete", -.03, (q - 1.0) / .35)

@escena
def prohibe(cr, t, lt, d, cu):
    with camara(cr, 1.06 + .04 * ease(lt / d), 540, 1000):
        capa(cr, calle_medieval, SUELO)
        with en(cr, 640, 1000, 1.1, .1):                                               # tambor y flauta, prohibidos
            caja(cr, -150, -110, 300, 220, 36); vol(cr, (230, 60, 60), 9); elipse(cr, 0, -110, 150, 36); vol(cr, (250, 236, 210), 7)
        with en(cr, 640, 760, 1, -.4 + .2 * ramp(lt, .3, .6)): caja(cr, -200, -16, 400, 32, 14); vol(cr, (240, 200, 90), 7)
        k = rebote((lt - .4) / .35)
        with en(cr, 640, 900, k):
            elipse(cr, 0, 0, 300, 300); col(cr, INK); cr.set_line_width(70); cr.stroke(); elipse(cr, 0, 0, 300, 300); col(cr, ROJO); cr.set_line_width(46); cr.stroke()
            linea(cr, [(-210, -210), (210, 210)], 70); linea(cr, [(-210, -210), (210, 210)], 46, ROJO)
        tique(cr, 220, 1480, 1.05, "enfado", (1, 0), t, mi=(-120, -240), md=(40, -500), gd="señala", ad=-1.57)
    rotulo(cr, "PROHIBIDA", 540, 300, 140, "billete", -.03, (lt - .5) / .35)

def colina(cr, y=1230):
    grad(cr, 0, y, (60, 130, 240), (150, 210, 255), (255, 236, 190)); halo(cr, 820, 300, 300, (255, 246, 190), .8); elipse(cr, 820, 300, 70, 70); plano(cr, (255, 250, 214))
    [nube(cr, W * q, r, e) for q, r, e in ((.2, 260, 1.0), (.6, 420, .8))]
    suave(cr, [(-W, 2 * H), (-200, y - 120), (300, y - 420), (700, y - 470), (1200, y - 200), (2 * W, 2 * H)]); vol(cr, (90, 170, 80), 9, d=.03)
    with en(cr, 640, y - 470):                                                          # la capilla de San Vito en lo alto
        caja(cr, -90, -170, 180, 170, 6); vol(cr, (250, 236, 210), 8); poli(cr, [(-110, -165), (0, -260), (110, -165)]); vol(cr, (200, 60, 50), 8)
        caja(cr, -30, -90, 60, 90, 26); plano(cr, (110, 64, 40), 5); linea(cr, [(0, -260), (0, -330)], 12); linea(cr, [(-24, -305), (24, -305)], 12)
    suave(cr, [(-W, 2 * H), (-300, y + 40), (500, y - 60), (1400, y + 20), (2 * W, 2 * H)]); vol(cr, (120, 200, 90), 9, d=.03)
    linea(cr, [(-100, y + 260), (300, y + 40), (520, y - 260), (640, y - 470)], 46, (220, 190, 140), curva=True)
@escena
def santuario(cr, t, lt, d, cu):
    sp = lt > 2.4
    if not sp:
        with camara(cr, 1.04 + .05 * ease(lt / 2.4), 540, 1000):
            capa(cr, colina, SUELO)
            x = lerp(160, 420, ease(lt / 2.4)); y = lerp(1400, 1250, ease(lt / 2.4))
            with en(cr, x, y, .9):                                                      # el carro con los bailarines
                for sg in (-1, 1): elipse(cr, sg * 120, 0, 60, 60); vol(cr, (110, 64, 40), 9); elipse(cr, sg * 120, 0, 18, 18); vol(cr, METAL, 5)
                caja(cr, -200, -130, 400, 110, 14); vol(cr, MADERA, 9)
            vecina(cr, x - 40, y - 100, .45, t, "agotado", amp=.5)
            tique(cr, x + 150, y - 90, .5, "normal", (1, -.5), t, sombra_=False)
            caballo(cr, x + 340, y + 20, .55, t)
        rotulo(cr, "SAN VITO", 540, 320, 140, "billete", -.03, (lt - .3) / .35)
    else:
        q = lt - 2.4
        with camara(cr, 1.08 + .05 * ease(q / 2), 540, 1100):
            capa(cr, colina, SUELO, blur=4)
            for sg, ph in ((-1, 0), (1, 1.5)):
                with en(cr, 540 + sg * 170, 1220 + 10 * math.sin(t * 3 + ph), 2.4 * rebote(q / .4), 0, sg):    # zapatos rojos con cruz
                    zapato(cr, 0, 0, 0, ROJO, 1, (250, 236, 210)); linea(cr, [(10, -60), (10, -20)], 8, AMARILLO); linea(cr, [(-6, -44), (26, -44)], 8, AMARILLO)
            with en(cr, 540, 780 + 15 * math.sin(t * 2), 1.4 * rebote((q - .5) / .4)): linea(cr, [(0, -90), (0, 90)], 44); linea(cr, [(-55, -30), (55, -30)], 44); linea(cr, [(0, -90), (0, 90)], 24, AMARILLO); linea(cr, [(-55, -30), (55, -30)], 24, AMARILLO)
        rotulo(cr, "ZAPATOS ROJOS", 540, 320, 120, "billete", .03, (q - .2) / .35, maxw=900)

@escena
def final(cr, t, lt, d, cu):
    with camara(cr, 1.04 + .04 * ease(lt / d), 540, 1000):
        capa(cr, calle_medieval, SUELO, "ocaso", dx=-10 * lt)
        caja(cr, 520, 1240, 420, 60, 14); vol(cr, MADERA, 8); [(cr.rectangle(560 + i * 300, 1290, 30, 110), vol(cr, osc(MADERA, .2), 6)) for i in range(2)]
        persona(cr, 730, 1300, 1.0, "agotado", (0, .5), t, **VEC, mi=(-150, -200), md=(150, -200), incl=-.15, sombra_=False)
        for i in range(3): f = (t * .5 + i / 3) % 1; texto(cr, "z", 860 + 40 * f + i * 20, 640 - f * 200, 60 + 30 * f, "billete", BLANCO, fondo=.05)
        tique(cr, 250, 1420, 1.05, "feliz", (1, 0), t, mi=(-130, -240), md=(140, -260), incl=.02 * math.sin(t * 2))
    rotulo(cr, "SEPTIEMBRE", 540, 320, 130, "billete", -.03, (lt - .2) / .35)

@escena
def bucle(cr, t, lt, d, cu):
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, calle_medieval, SUELO, dx=-15 * lt)
        vecina(cr, 680, 1380, 1.1, t, "agotado", amp=.4 + .6 * ramp(lt, 0, 1.5))
        x = 1300
        if lt > 2.0:                                                                   # llega una orquesta… y tique la para
            x = lerp(1250, 930, ease((lt - 2.0) / .6))
            persona(cr, x, 1440, .8, "feliz", (-1, 0), t, ropa=(60, 110, 220), barba=True, mi=(-180, -380), md=(-60, -390), gi="agarra", gd="agarra")
            with en(cr, x - 90, 1090, .8, -.35): caja(cr, -180, -14, 230, 28, 12); vol(cr, (240, 200, 90), 6)
        tique(cr, 250, 1460, 1.1, "normal" if lt < 2.2 else "enfado", (1, 0), t, mi=(-130, -240), md=(200, -380) if lt > 2.2 else (130, -240), gd="abierta", ad=0)
        if lt > 2.6: tachon(cr, x - 160, 1060, 110, ramp(lt, 2.6, 2.9), 20)
