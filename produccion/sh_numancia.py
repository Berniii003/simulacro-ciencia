"""Escenas del Short B10 (BILLETE SOLO IDA): ¿sobrevivirías al asedio de Numancia? (134-133 a. C.)
Estilo VIVO (ESTILO.md): tique es un numantino más; el muro de Escipión es el objeto protagonista. Tragedia real: ni muertos ni heridas a la vista.
Fuentes: Apiano, Iberiké 83-98 (Livius, Perseus); Floro I.34 (LacusCurtius); Plutarco, Tiberio Graco 5; Revista Española de Defensa 345 (2017)."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B10_numancia"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B10_numancia_voz.json"
HOOK = "¿SOBREVIVIRÍAS AL ASEDIO DE NUMANCIA?"
ACCENT = ("ASEDIO", "NUMANCIA?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 46.0
SFX = {"quince": "hit", "esperan": "whoosh", "trato": "boom", "general": "whoosh", "escipion": "boom", "muro": "boom", "metro": "hit", "rio": "whoosh", "puente": "whoosh", "ayuda": "hit", "cuero": "whoosh", "rendicion": "boom", "versiones": "hit", "polibio": "whoosh", "bucle": "boom"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
BRONCE = (222, 160, 60); GRANA = (206, 40, 50)
e_ = esc(globals())

# ---------- personajes ----------
def cresta(cr, x, y, e, c=ROJO):
    with en(cr, x, y - 660 * e, e): suave(cr, [(-104, 24), (-96, -50), (-30, -92), (50, -88), (112, -40), (104, 24), (40, -16), (-40, -16)]); vol(cr, c, 8)
def romano(cr, x, y, e, t, i=0, expr="normal", mira=(0, 0), escudo=True, lanza=True, **k):
    k = {"mi": (-120, -250), "md": (128, -330), "gd": "agarra", "sombra_": True, **k}
    if lanza: mx, my = x + k["md"][0] * e + 12 * e, y + k["md"][1] * e; linea(cr, [(mx, my + 250 * e), (mx, my - 430 * e)], 20 * e + 4); linea(cr, [(mx, my + 250 * e), (mx, my - 430 * e)], 11 * e, MADERA); poli(cr, [(mx - 18 * e, my - 420 * e), (mx, my - 520 * e), (mx + 18 * e, my - 420 * e)]); vol(cr, METAL, 6)
    persona(cr, x, y, e, expr, mira, t + i, ropa=GRANA, pelo=((60, 36, 30), (120, 70, 40), (40, 30, 34))[i % 3], gorro="casco", cg=METAL, falda=(150, 90, 50), pant=PIEL, **k); cresta(cr, x, y, e)
    if escudo:
        with en(cr, x - 96 * e, y - 190 * e, e, .03 * math.sin(t * 3 + i)): caja(cr, -78, -140, 156, 280, 34); vol(cr, ROJO, 10); caja(cr, -60, -122, 120, 244, 24); plano_oro(cr); elipse(cr, 0, 0, 32, 32); vol(cr, BRONCE, 7)
def plano_oro(cr): col(cr, AMARILLO); cr.set_line_width(8); cr.stroke()
def numantino(cr, x, y, e, t, i=0, expr="normal", mira=(0, 0), **k):
    persona(cr, x, y, e, expr, mira, t + i, ropa=((60, 120, 90), (150, 90, 50), (110, 70, 130), (190, 130, 50))[i % 4], pelo=((90, 50, 30), (50, 30, 30), (180, 100, 40))[i % 3], peinado=("largo", "corto", "rizos")[i % 3], barba=i % 2 == 0, pant=(120, 84, 60), **k)
def escip(cr, x, y, e, t, expr="chulo", mira=(0, 0), **k):
    """Escipión Emiliano: coraza dorada, capa grana y laurel."""
    def capa_(c): suave(c, [(-70, -400), (70, -400), (130, -200), (170 + 14 * math.sin(t * 3), -20), (0, 10), (-170 + 14 * math.sin(t * 3), -20), (-130, -200)]); vol(c, GRANA, 10)
    persona(cr, x, y, e, expr, mira, t, ropa=BRONCE, pelo=(70, 44, 36), falda=(240, 236, 240), pant=PIEL, detras=capa_, **k)
    with en(cr, x + 12 * mira[0] * e, y - 575 * e, e): [(elipse(cr, 100 * math.cos(q), -10 + 50 * math.sin(q), 22, 12), vol(cr, (80, 180, 70), 5)) for q in [math.pi * (1.02 + .137 * j) for j in range(8)]]
def rodela(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): elipse(cr, 0, 0, 92, 92); vol(cr, (196, 110, 50), 10); elipse(cr, 0, 0, 62, 62); col(cr, AMARILLO); cr.set_line_width(9); cr.stroke(); elipse(cr, 0, 0, 26, 26); vol(cr, BRONCE, 7)
def horda(cr, y, filas, e0=.34, de=.07, dy=52, semilla=6):
    """Filas de cascos, escudos y lanzas romanas hasta donde alcanza la vista (fondo fijo)."""
    g = np.random.default_rng(semilla)
    for j in range(filas):
        e = e0 + de * j; p = 150 * e; yy = y + dy * j * (1 + .1 * j)
        for i in range(-2, int(W * 1.2 / p) + 2):
            x = i * p + (j % 2) * p / 2; h = 8 * g.random()
            with en(cr, x, yy + h, e):
                linea(cr, [(64, 100), (64, -300)], 18); linea(cr, [(64, 100), (64, -300)], 8, MADERA); poli(cr, [(50, -296), (64, -360), (78, -296)]); vol(cr, METAL, 5, som=.2)
                elipse(cr, 0, 0, 58, 62); vol(cr, PIEL, 8); [(elipse(cr, sg * 20, 2, 13, 17), plano(cr, BLANCO, 5), elipse(cr, sg * 20, 4, 6, 8), plano(cr, INK)) for sg in (-1, 1)]
                cr.move_to(-66, -8); cr.curve_to(-70, -96, 70, -96, 66, -8); cr.close_path(); vol(cr, METAL, 8); suave(cr, [(-44, -72), (-30, -118), (34, -116), (50, -70), (0, -84)]); vol(cr, ROJO, 6)
                caja(cr, -62, 54, 124, 190, 24); vol(cr, ROJO, 9); elipse(cr, 0, 140, 24, 24); vol(cr, AMARILLO, 6)
def f_horda(cr, momento, y=760, filas=6): meseta(cr, y, momento); horda(cr, y + 40, filas)
def almena(cr, y, c=(196, 186, 184)):
    """Muralla de Numancia en primer término, de piedra sin labrar."""
    for i in range(-1, 6): caja(cr, i * 230 - 60, y - 96, 140, 150, 12); vol(cr, c, 11)
    cr.rectangle(-W, y, 3 * W, 1200); vol(cr, c, 11, som=.2)
    for j in range(6):
        for i in range(-1, 9): elipse(cr, i * 150 + (j % 2) * 75, y + 60 + j * 88, 68, 36); vol(cr, mez(c, (150, 130, 150), ((i * 5 + j * 3) % 4) / 5), 6, som=.25)
def estandarte(cr, x, y, e, t):
    with en(cr, x, y, e, .03 * math.sin(t * 2 + x)): linea(cr, [(0, 0), (0, -560)], 24); linea(cr, [(0, 0), (0, -560)], 12, BRONCE); suave(cr, [(-70, -520), (70, -520), (74 + 8 * math.sin(t * 5), -340), (0, -320), (-74 + 8 * math.sin(t * 5), -340)]); vol(cr, GRANA, 9); texto(cr, "SPQR", 0, -430, 46, "billete", AMARILLO, fondo=.05); suave(cr, [(-90, -600), (-30, -580), (0, -640), (30, -580), (90, -600), (20, -540), (-20, -540)]); vol(cr, AMARILLO, 7)

# ---------- escenas ----------
@e_
def cerco(cr, t, lt, d):
    with camara(cr, 1.16 - .12 * ease(lt / d), 540, 1050, .006 * math.sin(t * 2)):
        capa(cr, f_horda, "dia", dx=8 * math.sin(t * 2.4), dy=5 * math.sin(t * 5)); estandarte(cr, 170, 1130, .8, t); estandarte(cr, 920, 1130, .8, t + 1)
        tique(cr, 540, 1640, 1.3, "susto" if lt < d * .55 else "panico", (.9 * math.sin(t * 2.6), -.1), t, sombra_=False, mi=(-200, -330), md=(200, -330), gi="agarra", gd="agarra", cc=(3 * math.sin(t * 38), 0)); gotas(cr, 540, 770, t, 4, 1.3)
        capa(cr, almena, 1400)
@e_
def quince(cr, t, lt, d):
    k = ramp(lt, d * .5, d * .62)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1050):
        capa(cr, meseta, SUELO, "dia", 1.0)
        n = int(15 * ramp(lt, d * .45, d * .8) + .01)
        for i in range(n): f = i // 5; romano(cr, 560 + (i % 5) * 116 - 30 * (f % 2), 1215 + f * 110, .56 + .05 * f, t, i, "enfado", (-1, 0), lanza=f == 0, mi=(-110, -240), md=(110, -300))
        if k < .5: [numantino(cr, 610 + j * 230, 1370 + 24 * (j % 2), .95, t, j, "enfado", (-.3, 0), md=(195, -480 - 20 * math.sin(t * 6 + j)), gd="puño") for j in range(2)]
        tique(cr, 270, 1470, 1.12, "chulo" if k < .5 else "panico", (1, 0) if k > .5 else (.2, 0), t, mi=(-140, -260), md=(130, -300), pi=(-80, 0), pd=(80, 0)); rodela(cr, 270 + 140, 1470 - 330, 1.0, .05 * math.sin(t * 4))
    rotulo(cr, "15 CONTRA 1", 540, 300, 130, "billete", -.03, (lt - d * .55) / .3, maxw=920) if k > 0 else rotulo(cr, "4.000", 540, 300, 140, "billete", .03, (lt - .4) / .3)
@e_
def esperan(cr, t, lt, d):
    k = ramp(lt, d * .35, d * .5)
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1080):
        capa(cr, cerco_atras, blur=2)
        romano(cr, 270, 1440, 1.05, t, 0, "feliz" if k > .5 else "normal", (.6, .3), escudo=False, lanza=False, md=(150, -330 - 60 * abs(math.sin(t * 3))), mi=(-120, -250), gd="agarra")
        romano(cr, 830, 1440, 1.05, t, 1, "picaro", (-.6, .3), escudo=False, lanza=False, mi=(-150, -340), md=(130, -250), gi="agarra")
        with en(cr, 540, 1440): 
            caja(cr, -230, -190, 460, 50, 12); vol(cr, MADERA, 10); [(caja(cr, q, -146, 40, 150, 8), vol(cr, osc(MADERA, .2), 8)) for q in (-190, 150)]
            suave(cr, [(-120, -190), (-130, -260), (-40, -300), (60, -296), (130, -250), (120, -190)]); vol(cr, (220, 130, 50), 9); [linea(cr, [(-60 + i * 50, -276), (-40 + i * 50, -230)], 9, (150, 80, 40)) for i in range(3)]
        px, py = 270 + 158, 1440 - (346 + 60 * abs(math.sin(t * 3))) * 1.05
        with en(cr, px, py, .9, .4): suave(cr, [(-46, 20), (-64, -50), (0, -90), (64, -50), (46, 20)]); vol(cr, (186, 90, 50), 8); caja(cr, -12, 10, 24, 70, 10); vol(cr, BLANCO, 6)
        if k > 0:                                                                                                    # tú, desde lejos, con hambre
            with en(cr, 540, 960, rebote(k)): elipse(cr, 0, 0, 215, 190); vol(cr, (120, 190, 240), 12, brillo=False); cr.save(); elipse(cr, 0, 0, 205, 180); cr.clip(); tique(cr, 0, 330, .74, "agotado", (0, .6), t, sombra_=False, mi=(-40, -260), md=(40, -260)); cr.restore()
            [(elipse(cr, 540 + a, 1160 + b, r, r * .8), vol(cr, BLANCO, 6)) for a, b, r in ((-120, 0, 24), (-150, 44, 15))]
    rotulo(cr, "HAMBRE", 540, 300, 150, "billete", -.03, (lt - d * .55) / .3)
def cerco_atras(cr): meseta(cr, SUELO, "ocaso"); cerco_romano(cr, SUELO, 230, (.08, .92))
def barranco(cr):
    meseta(cr, 1010, "dia"); c = (214, 130, 80)
    for sg, x in ((-1, 0), (1, W)):
        suave(cr, [(x - sg * -300, 2 * H), (x - sg * 330, 1500), (x - sg * 250, 1230), (x - sg * 300, 1000), (x - sg * 170, 820), (x + sg * 300, 760), (x + sg * 500, 2 * H)]); vol(cr, c, 11, d=.06)
        for i in range(4): linea(cr, [(x + sg * 40, 900 + i * 130), (x - sg * 120, 930 + i * 130), (x - sg * 230, 910 + i * 130)], 9, osc(c, .3), .7, curva=True)
@e_
def trato(cr, t, lt, d):
    if lt < d * .56:
        u = lt / (d * .56)
        with camara(cr, 1.05 + .06 * u, 540, 1050):
            capa(cr, barranco); [numantino(cr, x, y, .62, t, i, "feliz" if i % 2 else "enfado", (sg, .8), flip=sg < 0, md=(195, -480 - 20 * math.sin(t * 8 + i)), gd="puño") for i, (x, y, sg) in enumerate(((150, 870, 1), (930, 870, -1)))]
            for i in range(7): x = (330 + i * 145) if i < 4 else (340 + (i - 4) * 205); romano(cr, x + 8 * math.sin(t * 9 + i), 1290 + (i // 4) * 170, .66 + .1 * (i // 4), t, i, ("panico", "susto")[i % 2], ((-1) ** i, -.8), lanza=False, escudo=i > 3, mi=(-110, -240), md=(90, -250), gd="abierta")
        rotulo(cr, "20.000 ATRAPADOS", 540, 300, 110, "billete", -.03, (lt - 1.0) / .3, maxw=940)
    else:
        u = lt - d * .56; L = d * .44
        with camara(cr, 1.06 + .06 * u / L, 540, 1050):
            capa(cr, meseta, SUELO, "dia", 1.0); romano(cr, 800, 1450, 1.12, t, 0, "agotado", (-1, .2), escudo=False, lanza=False, mi=(-190, -330), md=(110, -240), gi="agarra"); tique(cr, 300, 1450, 1.12, "chulo", (.8, 0), t, md=(200, -330), mi=(-120, -240), gd="agarra")
            with en(cr, 556, 1060, rebote(u / .3), .05 * math.sin(t * 4)):
                poli(cr, [(-130, -150), (130, -150), (122, 150), (-122, 150)]); vol(cr, (255, 238, 196), 9, som=.15); [(caja(cr, -148, q, 296, 34, 17), vol(cr, (240, 210, 150), 7)) for q in (-172, 138)]; texto(cr, "PAZ", 0, -76, 84, "billete", (60, 150, 80), borde=0, fondo=0); [linea(cr, [(-90, 0 + i * 34), (80 - 40 * (i % 2), i * 34)], 9, (130, 90, 80)) for i in range(2)]; elipse(cr, 74, 96, 34, 34); vol(cr, ROJO, 7)
@e_
def general(cr, t, lt, d):
    a = d * .3; b = d * .62
    if lt < a:
        u = lt / a
        with camara(cr, 1.08 + .08 * u, 540, 1050):
            capa(cr, coliseo_senado, blur=3); escip_ = 0
            persona(cr, 540, 1470, 1.3, "enfado", (0, 0), t, ropa=(246, 242, 236), pelo=(210, 206, 214), peinado="corto", falda=(246, 242, 236), pant=PIEL, mi=(-170, -420), md=(170, -420), gi="puño", gd="puño"); k = ramp(lt, .25, .5)
            for sg in (-1, 1):
                with en(cr, 540 + sg * (150 + 120 * k), 960 + 60 * k, .95, sg * (.1 + .5 * k)): poli(cr, [(-70, -140), (60, -140), (30, -60), (66, 10), (26, 80), (60, 150), (-70, 150)] if sg < 0 else [(-60, -140), (70, -140), (70, 150), (-26, 150), (6, 80), (-34, 10), (0, -60)]); vol(cr, (255, 238, 196), 9, som=.15); [linea(cr, [(-40, q), (20, q)], 8, (130, 90, 80)) for q in (-90, -40, 40)]
    else:
        vuelve = lt > b; k = ramp(lt, a, a + .6) if not vuelve else 1 - ramp(lt, b + .5, d); x = lerp(1240, 700, k)
        with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1050):
            capa(cr, calle_numancia, SUELO, "dia"); anda = 0 < k < 1
            persona(cr, x, 1450, 1.12, "panico" if not vuelve else "susto", (-1, 0) if not vuelve else (-.6, .2), t, ropa=(246, 240, 230), falda=(246, 240, 230), pant=PIEL, pelo=(90, 60, 44), **{**(paso(t * 11, brazos=False) if anda else {}), "mi": (-24, -250), "md": (34, -250), "gi": "puño", "gd": "puño"}); [linea(cr, [(x - 34, 1174 + q), (x + 44, 1180 + q)], 15, (230, 190, 120)) for q in (0, 20)]
            numantino(cr, 110, 1360, .9, t, 1, "duda", (1, 0)); tique(cr, 330, 1470, 1.12, "duda" if not vuelve else "picaro", (1, 0), t, mi=(-130, -240), md=(200, -400 + 14 * math.sin(t * 12)) if vuelve else (90, -330), gd="abierta")
            if vuelve: bocadillo(cr, "NO, GRACIAS", 520, 560, 96, (lt - b) / .3, (-90, 150))
        rotulo(cr, "¡DEVUELTO!", 540, 300, 135, "billete", -.03, (lt - b - .3) / .3, maxw=900)
def coliseo_senado(cr):
    grad(cr, 0, SUELO, (120, 40, 60), (180, 70, 70), (240, 160, 110))
    for i in range(5): x = 60 + i * 240; caja(cr, x - 52, 420, 104, 830, 10); vol(cr, (246, 232, 214), 10); [linea(cr, [(x + q, 470), (x + q, 1220)], 7, (210, 180, 170)) for q in (-24, 0, 24)]; caja(cr, x - 76, 380, 152, 54, 8); vol(cr, (246, 232, 214), 9)
    caja(cr, -200, 300, 1500, 86, 4); vol(cr, (246, 232, 214), 10); cr.rectangle(-W, SUELO, 3 * W, 900); vol(cr, (220, 190, 180), 9, som=0, brillo=False); [linea(cr, [(540 + i * 150, SUELO), (540 + i * 420, 1920)], 6, (180, 140, 150)) for i in range(-4, 5)]
@e_
def escipion(cr, t, lt, d):
    k = ramp(lt, 0, .5); q = lt > d * .45
    with camara(cr, 1.04 + .1 * ease(lt / d), 540, 1050):
        capa(cr, f_cartago if q else f_horda_o)
        if q: [(suave(cr, [(x - 60, 1180), (x - 40, 1000 - 60 * h), (x, 900 - 130 * h), (x + 44, 1010 - 50 * h), (x + 60, 1180)]), vol(cr, ((255, 100, 30), (255, 160, 30), (255, 210, 60))[i % 3], 7, som=0)) for i, x in enumerate(range(60, 1080, 120)) for h in [.5 + .5 * math.sin(t * 10 + i * 1.7)]]
        else: estandarte(cr, 190, 1330, 1.0, t); estandarte(cr, 890, 1330, 1.0, t + 1)
        escip(cr, 540, 1470 + 260 * (1 - k), 1.35, t, "enfado" if q else "chulo", (0, 0), mi=(-150, -260), md=(140, -260), gi="puño", gd="puño", pi=(-80, 0), pd=(80, 0)); [polvo(cr, 540, 1460, (lt - .35) / .6, 1.8)]
        tique(cr, 130, 1560, .72, "susto", (1, -.7), t, mi=(-100, -400), md=(110, -400)) if not q else None
    rotulo(cr, "ESCIPIÓN" if not q else "ARRASÓ CARTAGO", 540, 290, 135 if not q else 110, "billete", -.03, (lt - .4) / .3 if not q else (lt - d * .47) / .3, maxw=940)
def f_horda_o(cr): f_horda(cr, "ocaso", 860, 5)
def f_cartago(cr):
    grad(cr, 0, 1100, (60, 20, 80), (200, 50, 50), (255, 160, 60)); g = np.random.default_rng(4); [nube(cr, g.random() * W, 200 + g.random() * 500, 1.5 + g.random(), (110, 50, 90)) for _ in range(8)]
    for i in range(8): h = 240 + 260 * g.random(); x = i * 150; caja(cr, x - 70, 1110 - h, 140, h, 4); vol(cr, (150, 80, 90), 9); [(caja(cr, x - 40 + q * 50, 1150 - h + j * 90, 30, 46, 8), plano(cr, (255, 200, 80), 5)) for q in (0, 1) for j in range(2)]
    cr.rectangle(-W, 1100, 3 * W, 1200); vol(cr, (150, 70, 70), 9, som=0, brillo=False)
@e_
def muro(cr, t, lt, d):
    k = ease(lt / (d * .75)); n = 16; cx, cy, rx, ry = 540, 1010, 420, 330
    with camara(cr, 1.12 - .08 * ease(lt / d), 540, 1000):
        capa(cr, plano_cerco); P = [(cx + rx * math.sin(TAU * i / n), cy + ry * math.cos(TAU * i / n)) for i in range(n + 1)]; f = k * n; tr = [i for i in range(n) if f > i]
        def tramo(i):
            q = min(f - i, 1); a, b = P[i], tuple(lerp(u, v, q) for u, v in zip(P[i], P[i + 1])); poli(cr, [(a[0], a[1]), (b[0], b[1]), (b[0], b[1] - 76), (a[0], a[1] - 76)]); vol(cr, (206, 190, 180), 9, d=.1); linea(cr, [(a[0], a[1] - 80), (b[0], b[1] - 80)], 16, (150, 86, 50))
        def torre(i):
            with en(cr, *P[i], .9 * rebote((f - i) / .8)): caja(cr, -34, -170, 68, 180, 6); vol(cr, (190, 116, 62), 8); poli(cr, [(-48, -166), (0, -224), (48, -166)]); vol(cr, ROJO, 7)
        atras_ = sorted(tr, key=lambda i: P[i][1] + P[i + 1][1]); medio = [i for i in atras_ if P[i][1] + P[i + 1][1] < 2 * cy]; [(tramo(i), torre(i)) for i in medio]
        numancia(cr, cx, cy + 100, .62); tique(cr, cx, cy - 80, .5, "susto" if k < .6 else "panico", (math.sin(t * 3), .2), t, sombra_=False, mi=(-150, -470), md=(150, -470)); [(tramo(i), torre(i)) for i in atras_ if i not in medio]
        if k < 1: i = min(int(f), n - 1); q = f - i; x, y = lerp(P[i][0], P[i + 1][0], q), lerp(P[i][1], P[i + 1][1], q); romano(cr, x, y + 40, .34, t, 0, "normal", (0, 0), escudo=False, lanza=False, md=(120, -420 + 60 * math.sin(t * 16))); polvo(cr, x, y + 20, (t * 2) % 1, .6)
    rotulo(cr, f"{9 * k:.0f} KM", 540, 300, 150, "billete", -.03, (lt - .2) / .3)
def plano_cerco(cr):
    grad(cr, 0, H, (190, 200, 90), (222, 200, 96), (240, 190, 90)); g = np.random.default_rng(8)
    for i in range(9): suave(cr, [(g.random() * W + a, g.random() * 60 + i * 210 + b) for a, b in ((-160, 0), (-60, -60), (90, -50), (170, 10), (60, 60), (-90, 50))]); vol(cr, ((206, 210, 90), (160, 190, 80), (250, 206, 110))[i % 3], 7, som=.15)
    for w, c in ((130, INK), (110, (50, 150, 220))): linea(cr, [(-100, 1500), (260, 1440), (560, 1500), (860, 1420), (1240, 1470)], w, c, curva=True)
    for i in range(16): x, y = g.random() * W, (g.random() * 560 if i % 2 else 1560 + g.random() * 300); elipse(cr, x, y, 46, 40); vol(cr, (70, 140, 60), 7)
@e_
def metro(cr, t, lt, d):
    n = max(1, sum(lt > .1 + i * d * .2 for i in range(3)))
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050):
        capa(cr, muro_cerca)
        for i in range(3): k = rebote((lt - .1 - i * d * .2) / .3) if lt > .1 + i * d * .2 else 0; romano(cr, 330 + i * 210, 960 + 400 * (1 - k), .72, t, i, ("enfado", "normal", "picaro")[i], (0, .7), sombra_=False, escudo=False) if k > 0 else None
        capa(cr, muro_frente)
        for x in (225, 855): linea(cr, [(x, 960), (x, 1060)], 22); linea(cr, [(x, 960), (x, 1060)], 10, AMARILLO)
        linea(cr, [(225, 1010), (855, 1010)], 22); linea(cr, [(225, 1010), (855, 1010)], 10, AMARILLO); texto(cr, "1 METRO", 540, 1075, 74, "billete", AMARILLO)
        tique(cr, 190, 1650, .95, "susto", (.8, -1), t, mi=(-130, -440), md=(130, -440), sombra_=False)
    rotulo(cr, "3 GUARDIAS" if n > 2 else str(n), 540, 300, 140, "billete", -.03, 1, maxw=900)
def muro_cerca(cr): meseta(cr, 900, "ocaso"); cerco_romano(cr, 1000, 40, (.06, .94))
def muro_frente(cr):
    c = (206, 190, 180); cr.rectangle(-W, 880, 3 * W, 470); vol(cr, c, 11, d=.04)
    for j in range(5): [(caja(cr, i * 190 + (j % 2) * 95 - 180, 892 + j * 92, 180, 82, 12), vol(cr, mez(c, (170, 150, 160), ((i * 5 + j * 3) % 4) / 5), 6, som=.2)) for i in range(8)]
    cr.rectangle(-W, 1345, 3 * W, 900); vol(cr, (232, 176, 96), 9, som=0, brillo=False)
@e_
def rio(cr, t, lt, d):
    k = ramp(lt, d * .3, d * .5); g = t * 3.2
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1080, .01 * math.sin(t * 2)):
        capa(cr, orilla_duero, 900); oleaje(cr, 930, t, (40, 80, 180), 14)
        for a, b in (((140, 880), (320, 1120)), ((940, 880), (770, 1120))): linea(cr, [a, ((a[0] + b[0]) / 2, 1080), b], 26, INK, curva=True); linea(cr, [a, ((a[0] + b[0]) / 2, 1080), b], 14, (226, 186, 120), curva=True)
        oleaje(cr, 1050, t, (36, 90, 190), 18, 2, 420)
        with en(cr, 545, 1130 + 10 * math.sin(t * 3), 1.1, .03 * math.sin(t * 2)):
            for i in range(7):
                x = -210 + i * 70; s = math.sin(g + i * 1.1); L = 215 * s; c = cla(METAL, .5 * max(0, math.cos(g + i * 1.1))); poli(cr, [(x - 20, 0), (x + 20, 0), (x + 4, -L - 46 * (1 if s > 0 else -1)), (x - 4, -L - 46 * (1 if s > 0 else -1))]); vol(cr, c, 7, som=.2)
            caja(cr, -270, -44, 540, 88, 44); vol(cr, (170, 100, 56), 11); [linea(cr, [(-220 + i * 10, -16 + i * 18), (200 - i * 30, -14 + i * 18)], 6, (110, 62, 40)) for i in range(3)]; elipse(cr, 262, 0, 30, 42); vol(cr, (226, 170, 110), 8)
        oleaje(cr, 1200, t, (32, 96, 200), 20, 3, 460)
        tique(cr, 300 - 80 * k, 1760, .95, "feliz" if k < .4 else "panico", (.8, -.6), t, sombra_=False, mi=(-190, -430 + 40 * math.sin(t * 7)), md=(190, -450 + 40 * math.cos(t * 7))); oleaje(cr, 1430, t, (28, 90, 200), 22, 5, 520)
        gotas(cr, 300 - 80 * k, 1130, t, 4, 1.1) if k > .4 else None
    rotulo(cr, "NI POR EL RÍO", 540, 300, 125, "billete", -.03, (lt - d * .5) / .3, maxw=920)
@e_
def puente(cr, t, lt, d):
    k = ramp(lt, .1, .8)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050):
        capa(cr, noche_muro); [nube(cr, (i * 420 + t * 40) % 1500 - 200, 330 + 90 * (i % 2), 1.7, (70, 66, 140)) for i in range(4)]
        romano(cr, 960, 790, .5, t, 0, "duda" if lt < d * .6 else "susto", (1, 0) if lt < d * .6 else (-1, .4), sombra_=False, escudo=False)
        with en(cr, 120, 1360, 1, -.86 + .5 * (1 - k) * -1):                                                          # la pasarela de madera sobre el muro
            L = 780; [(linea(cr, [(0, q), (L * lerp(.5, 1, k), q)], 30), linea(cr, [(0, q), (L * lerp(.5, 1, k), q)], 17, (176, 104, 58))) for q in (-26, 26)]; [(caja(cr, i * 62 * lerp(.5, 1, k), -34, 26, 68, 6), vol(cr, (206, 130, 70), 6)) for i in range(1, 13)]
        for i in range(5):
            u = clamp((lt - .7 - i * .32) / (d * .62)) * .86; x, y = lerp(120, 628, u), lerp(1360, 770, u)
            if u > 0: numantino(cr, x - 10, y - 20, .5, t, i + 1, "picaro", (1, -.4), sombra_=False, **paso(t * 10 + i, 60, 30))
        tique(cr, 850, 1510, 1.0, "normal" if lt < d * .5 else "feliz", (-.8, -.8), t, mi=(-120, -240), md=(-30, -460), gd="señala", ad=-1.57)
    rotulo(cr, "¡AHORA!", 540, 300, 135, "billete", -.03, (lt - .5) / .3)
def noche_muro(cr): meseta(cr, SUELO, "noche"); cerco_romano(cr, SUELO, 430, (.9,), (120, 112, 160))
@e_
def ayuda(cr, t, lt, d):
    k = lt > d * .5
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050):
        capa(cr, calle_numancia, SUELO, "dia" if not k else "ocaso", 77)
        if not k:
            for i, x in enumerate((640, 810, 980)): numantino(cr, x, 1350 + 40 * (i % 2), .85, t, i + 1, "feliz", (-1, 0), md=(170, -520 - 24 * math.sin(t * 8 + i)), gd="puño")
            tique(cr, 280, 1470, 1.12, "feliz", (1, 0), t, mi=(-120, -240), md=(180, -330)); linea(cr, [(480, 1190), (520, 960)], 14, (120, 90, 50)); [(elipse(cr, 484 + i * 7 + (-1) ** i * 24, 1150 - i * 36, 24, 11), vol(cr, (110, 180, 80), 5)) for i in range(6)]
        else:
            u = ramp(lt, d * .5, d * .62); [numantino(cr, x, 1330, .8, t, i + 1, "panico", (-1, -.4), mi=(-100, -440), md=(100, -440)) for i, x in enumerate((640, 800, 960))]
            capa(cr, sombra_grande); escip(cr, lerp(-200, 300, u), 1500, 1.35, t, "enfado", (1, 0), md=(230, -400), mi=(-120, -250), gd="señala"); [romano(cr, 900 + i * 130, 1500, 1.0, t, i, "enfado", (-1, 0)) for i in range(1)]
    rotulo(cr, "UN SOLO PUEBLO" if not k else "CASTIGADO", 540, 300, 115 if not k else 135, "billete", -.03, (lt - .4) / .3 if not k else (lt - d * .54) / .3, maxw=940)
def sombra_grande(cr): cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (60, 10, 70), 0, .22)
@e_
def cuero(cr, t, lt, d):
    a, b = d * .33, d * .72
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1080):
        capa(cr, calle_numancia, SUELO, "ocaso", 60)
        if lt < a:
            tique(cr, 540, 1460, 1.25, "susto", (0, .8), t, mi=(-120, -330), md=(120, -330), gi="agarra", gd="agarra")
            with en(cr, 540, 1050, 1, .04 * math.sin(t * 5)): cr.move_to(-190, -60); cr.curve_to(-150, 90, 150, 90, 190, -60); cr.close_path(); vol(cr, (190, 110, 60), 11); elipse(cr, 0, -60, 190, 40); vol(cr, (110, 60, 50), 10, brillo=False); [(elipse(cr, q, -56 + r, 8, 5), plano(cr, (240, 196, 120), 3)) for q, r in ((-50, 0), (20, 12), (70, -6))]
        else:
            k = lt > b; numantino(cr, 900, 1370, .9, t, 0, "agotado", (-1, .4), mi=(-60, -250), md=(60, -250)); tique(cr, 260, 1450, 1.12, "asco" if not k else "panico", (.9, .3) if not k else (0, 0), t, md=(200, -420 + 14 * math.sin(t * 5)) if not k else (90, -430), mi=(-120, -240) if not k else (-90, -430), gd="agarra" if not k else "abierta")
            with en(cr, 640, 1470):
                [(suave(cr, [(q - 40, 10), (q - 24, -50 - 30 * abs(math.sin(t * 9 + q))), (q, -110 - 30 * math.sin(t * 11 + q)), (q + 28, -50), (q + 40, 10)]), vol(cr, ((255, 110, 30), (255, 180, 40))[int(q / 50) % 2], 6, som=0)) for q in (-100, -50, 0, 50, 100)]
                cr.move_to(-190, -290); cr.curve_to(-220, -40, 220, -40, 190, -290); cr.close_path(); vol(cr, (90, 90, 120), 12); elipse(cr, 0, -290, 194, 44); vol(cr, (150, 110, 70), 10, brillo=False); [(elipse(cr, -110 + (i * 67) % 220, -290 + 10 * math.sin(t * 6 + i), 16, 11), vol(cr, (190, 150, 100), 4)) for i in range(5)]
                if not k:
                    with en(cr, -150, -420 + 14 * math.sin(t * 5), 1.25, .3 * math.sin(t * 3)):                         # una bota de cuero sale del caldero
                        poli(cr, [(-34, -90), (34, -90), (36, 10), (110, 30), (112, 66), (-36, 66)]); vol(cr, (150, 80, 40), 9); [linea(cr, [(-14, -60 + q), (24, -56 + q)], 7, (250, 210, 140)) for q in (0, 26, 52)]
                [(elipse(cr, -80 + i * 80 + 20 * math.sin(t * 2 + i), -400 - 60 * ((t * .8 + i * .37) % 1), 34, 28), plano(cr, BLANCO, 0, .35)) for i in range(3)]
            if k: capa(cr, sombra_grande)
    rotulo(cr, "SIN PAN" if lt < a else "SOPA DE CUERO", 540, 300, 140 if lt < a else 118, "billete", -.03, (lt - .3) / .3 if lt < a else (lt - a - .2) / .3, maxw=940) if lt < b else None
@e_
def rendicion(cr, t, lt, d):
    k = lt > d * .5
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050):
        if not k:
            capa(cr, puerta_ocaso); u = ramp(lt, .2, d * .4)
            for i in range(4): numantino(cr, 300 + i * 160, 1370 + 30 * (i % 2), .92, t, i, "agotado", (0, .6), mi=(-60, -240), md=(60, -240))
            for i in range(6): f = clamp((lt - .3 - i * .12) / .35); rodela(cr, 200 + i * 135, lerp(900, 1425 + 14 * (i % 2), f * f), .78, i + f * 3) if f > 0 else None
        else:
            capa(cr, meseta, SUELO, "ocaso", 1.0)
            for i in range(5): h = math.sin(t * 9 + i); suave(cr, [(330 + i * 90, 960), (344 + i * 90, 890 - 20 * h), (375 + i * 90, 800 - 40 * h), (404 + i * 90, 890), (420 + i * 90, 960)]); vol(cr, ((255, 110, 30), (255, 190, 50))[i % 2], 7, som=0)
            [nube(cr, 420 + 90 * i + 30 * math.sin(t + i), 640 - 110 * i, 1.0 + .3 * i, (120, 70, 110)) for i in range(4)]
            tique(cr, 540, 1480, 1.2, "agotado", (0, .4), t, mi=(-40, -290), md=(40, -290)); [numantino(cr, x, 1420, .9, t, i, "agotado", (0, .7), mi=(-50, -270), md=(50, -270)) for i, x in ((0, 190), (3, 890))]
    rotulo(cr, "11 MESES", 540, 300, 145, "billete", -.03, (lt - .4) / .3) if not k else None
def puerta_ocaso(cr): meseta(cr, 1000, "ocaso"); cr.save(); cr.translate(0, 880); almena(cr, 0); cr.restore(); caja(cr, 380, 930, 320, 330, 20); vol(cr, (110, 62, 50), 13); [linea(cr, [(420 + i * 60, 940), (420 + i * 60, 1230)], 8, INK) for i in range(5)]; cr.rectangle(-W, SUELO, 3 * W, 900); vol(cr, (226, 150, 90), 9, som=0, brillo=False)
def rollo(cr, x, y, e, r, nombre, cifra, c):
    with en(cr, x, y, e, r):
        poli(cr, [(-170, -230), (170, -230), (162, 230), (-162, 230)]); vol(cr, (255, 238, 196), 10, som=.15); [(caja(cr, -194, q, 388, 44, 22), vol(cr, (240, 206, 150), 9)) for q in (-262, 218)]
        texto(cr, nombre, 0, -160, 66, "billete", (110, 60, 60), borde=0, fondo=0, maxw=280); texto(cr, cifra, 0, 20, 210, "billete", c, maxw=280); [linea(cr, [(-110, 150 + i * 30), (110 - 50 * i, 150 + i * 30)], 9, (150, 110, 90)) for i in range(2)]
@e_
def versiones(cr, t, lt, d):
    a = d * .2; b = d * .48
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1050):
        capa(cr, coliseo_senado)
        if lt > d * .72:                                                                                              # el desfile en Roma
            for i in range(4): x = 820 - 260 * (lt - d * .72) + i * 170; numantino(cr, x, 1390, .5, t, i, "agotado", (-1, .4), **{**paso(t * 8 + i, 50, 26, False), "mi": (-20, -250), "md": (26, -250), "gi": "puño", "gd": "puño"})
        if lt > a: rollo(cr, 250, 740, 1.0 * rebote((lt - a) / .35), -.05 + .02 * math.sin(t * 2), "FLORO", "0", ROJO)
        if lt > b: rollo(cr, 830, 740, 1.0 * rebote((lt - b) / .35), .05 + .02 * math.sin(t * 2 + 1), "APIANO", "50", AMARILLO)
        tique(cr, 540, 1640, .95, "duda" if lt < d * .72 else "susto", (-1, -.7) if a < lt < b else (1, -.7) if lt >= b else (0, 0), t, mi=(-170, -300), md=(170, -300))
@e_
def polibio(cr, t, lt, d):
    k = ramp(lt, d * .35, d * .5)
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1080):
        capa(cr, tienda_general, blur=2); escip(cr, 820, 1440, 1.1, t, "feliz" if k > .5 else "chulo", (-.8, 0), mi=(-190 if k > .5 else -120, -390 if k > .5 else -250), md=(120, -250))
        persona(cr, 480, 1450, 1.1, "feliz" if k > .5 else "normal", (.8, 0) if k > .5 else (-.3, .5), t, ropa=(70, 130, 200), falda=(240, 236, 226), pant=PIEL, pelo=(200, 196, 206), barba=True, mi=(-120, -340), md=(190 if k > .5 else 40, -330 + (0 if k > .5 else 10 * math.sin(t * 14))), gd="agarra")
        with en(cr, 340, 1090, .62, -.12): poli(cr, [(-120, -150), (120, -150), (112, 150), (-112, 150)]); vol(cr, (255, 238, 196), 9, som=.15); [linea(cr, [(-80, -90 + i * 46), (-80 + 160 * clamp(lt * 1.4 - i * .4), -90 + i * 46)], 10, (120, 80, 80)) for i in range(5) if lt * 1.4 > i * .4]
        tique(cr, 150, 1530, .8, "picaro", (1, -.3), t, md=(110, -400), gd="señala", ad=-.4)
        texto(cr, "POLIBIO", 480, 720, 62, "billete", BLANCO); texto(cr, "ESCIPIÓN", 830, 720, 62, "billete", BLANCO)
    rotulo(cr, "ESTABA CERCA", 540, 300, 120, "billete", .03, (lt - d * .45) / .3, maxw=920)
def tienda_general(cr):
    grad(cr, 0, SUELO, (150, 40, 60), (206, 70, 70), (240, 130, 90)); [(poli(cr, [(540, -200), (i * 190 - 200, SUELO), (i * 190 - 100, SUELO)]), plano(cr, (255, 206, 120), 0, .35)) for i in range(9)]
    for x in (120, 960): caja(cr, x - 18, 300, 36, 940, 8); vol(cr, MADERA, 9)
    with en(cr, 540, 640): halo(cr, 0, 0, 260, (255, 220, 120), .8); linea(cr, [(0, -800), (0, -60)], 9); suave(cr, [(-60, 0), (-30, 50), (30, 50), (60, 0), (0, -30)]); vol(cr, BRONCE, 8); suave(cr, [(-18, -20), (0, -86), (18, -20)]); vol(cr, (255, 190, 50), 5)
    cr.rectangle(-W, SUELO, 3 * W, 900); vol(cr, (196, 120, 80), 9, som=0, brillo=False); suave(cr, [(-80, 1400), (300, 1290), (780, 1290), (1160, 1400), (900, 1640), (180, 1640)]); vol(cr, (120, 40, 90), 10, som=.2)
@e_
def bucle(cr, t, lt, d):
    k = ramp(lt, d * .3, d * .45); h = 1.0 + .05 * math.sin(t * 2)
    with camara(cr, 1.0 + .14 * ease(lt / d), 540, 1080, .005 * math.sin(t * 2)):
        capa(cr, f_horda, "dia", dx=(8 + 10 * k) * math.sin(t * (2.4 + 20 * (k > .1))), dy=5 * math.sin(t * 5)); estandarte(cr, 120, 1130, .8, t); estandarte(cr, 970, 1130, .8, t + 1)
        for i, x in enumerate((205, 875)): romano(cr, x, 1380, .84, t, i, "normal" if k < .4 else "panico", (.8 if x < 540 else -.8, .2), sombra_=False, cc=(5 * math.sin(t * 44 + i) * k, 0)); gotas(cr, x, 790, t + i, 3, .9) if k > .4 else None
        tique(cr, 540, 1640, 1.3, "duda" if k < .4 else "chulo", (0, 0), t, sombra_=False, mi=(-200, -330), md=(200, -330 - 240 * k), gi="agarra", gd="agarra" if k < .3 else "puño"); capa(cr, almena, 1400)
        if k > .3: rodela(cr, 540 - 250, 1240, 1.1, .05 * math.sin(t * 5))
