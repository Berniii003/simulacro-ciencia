"""Escenas del Short B14 (BILLETE SOLO IDA): ¿sobrevivirías como obrero en el Valle de los Reyes? (Deir el-Medina, año 40 de Ramsés II, hacia 1250 a. C.)
Estilo VIVO (ESTILO.md): tique lleva faldellín y collar de obrero; el escorpión es el personaje que lo sigue todo el vídeo. El luto y el enfermo, con respeto y sin nada desagradable.
Fuentes: óstracon EA 5634 (Museo Británico; ficha de la Universidad de Hamburgo, CSMC); recuento de excusas, TheCollector; Anne Austin: Phys.org/Stanford (2014) y The Conversation (2017)."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B14_obrero"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B14_obrero_voz.json"
HOOK = "¿SOBREVIVIRÍAS COMO OBRERO EN EL VALLE DE LOS REYES?"
ACCENT = ("OBRERO", "REYES?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 52.0
SFX = {"valle": "whoosh", "baja": "hit", "piedra": "boom", "seba": "hit", "cerveza": "whoosh", "jonsu": "whoosh", "jefe": "hit", "recados": "boom", "dias": "whoosh", "giro": "boom", "cuesta": "whoosh", "everest": "boom", "huesos": "hit", "infeccion": "whoosh", "baja2": "whoosh", "bucle": "hit"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
e_ = esc(globals())

# ---------- personajes y objetos ----------
TRIGO = (196, 120, 74); NEGRO = (44, 32, 56); LINO = (255, 250, 236); CALIZA = (250, 232, 196); ROCA = (240, 184, 116)
def f_valle(cr): valle_reyes(cr, SUELO)
def f_ocaso(cr): valle_reyes(cr, SUELO, "ocaso")
def f_sin(cr): valle_reyes(cr, SUELO, "dia", None, 149)
def f_casa(cr): casa_obrero(cr, SUELO)
def f_pueblo(cr): poblado_deir(cr, SUELO)
def f_azotea(cr): poblado_deir(cr, SUELO, "ocaso", 147)
def f_tumba(cr): tumba_dentro(cr, SUELO)
def f_media(cr): tumba_dentro(cr, SUELO, media=True)
def _collar(cr):
    cr.new_path(); cr.arc(0, -430, 92, .35, TAU / 2 - .35); cr.arc_negative(0, -446, 46, TAU / 2 - .2, .2); cr.close_path(); vol(cr, AMARILLO, 8); cr.new_path(); cr.arc(0, -434, 70, .4, TAU / 2 - .4); col(cr, (30, 130, 190)); cr.set_line_width(13); cr.stroke()
def faldellin(cr):
    suave(cr, [(-74, -262), (-96, -170), (-116, -84), (0, -66), (116, -84), (96, -170), (74, -262)]); vol(cr, LINO, 9); poli(cr, [(-24, -256), (24, -256), (40, -84), (-40, -84)]); vol(cr, (255, 226, 150), 7); caja(cr, -84, -278, 168, 34, 12); vol(cr, (220, 70, 50), 8)
def ti(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): tique(cr, x, y, e, expr, mira, t, mochila=False, **{**dict(delante=faldellin), **k})
def obrero(cr, x, y, e, t, i=0, expr="normal", mira=(0, 0), **k):
    persona(cr, x, y, e, expr, mira, t + i, **{**dict(piel=(TRIGO, (170, 98, 62), (214, 142, 92))[i % 3], pelo=NEGRO, peinado=("corto", "rizos", "calvo", "corto")[i % 4], ropa=(TRIGO, (170, 98, 62), (214, 142, 92))[i % 3], falda=LINO, pant=(TRIGO, (170, 98, 62), (214, 142, 92))[i % 3], zap=(150, 84, 46)), **k})
def escriba(cr, x, y, e, t, expr="duda", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, **{**dict(piel=(206, 132, 84), pelo=NEGRO, peinado="calvo", ropa=LINO, falda=LINO, pant=(206, 132, 84), zap=(150, 84, 46), delante=_collar), **k})
def jefe(cr, x, y, e, t, expr="enfado", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, **{**dict(piel=(184, 106, 66), pelo=(30, 34, 84), peinado="largo", ropa=(184, 106, 66), falda=(255, 200, 70), pant=(184, 106, 66), zap=(150, 84, 46), ancho=1.25, delante=_collar), **k})
def alacran(cr, x, y, e, t, expr="picaro", mira=(0, 0), r=0.0, ex=1, duerme=False):
    """El escorpión: naranja, con pinzas grandes y cara de pillo. (x, y) = centro del cuerpo."""
    K = (255, 120, 30)
    with en(cr, x, y, e, r, ex):
        q = 10 * math.sin(t * 6); tubo(cr, [(-70, -10), (-190, -50), (-170, -190 + q), (-70, -236 + q)], 40, K, 7); [(elipse(cr, a, b + q * c, 27, 25), vol(cr, K, 7)) for a, b, c in ((-132, -48, 0), (-172, -104, .5), (-158, -172, .9))]
        suave(cr, [(-82, -262 + q), (-34, -270 + q), (-2, -206 + q), (-30, -222 + q), (-76, -206 + q)]); vol(cr, (190, 30, 70), 7)
        for sg in (0, 1):
            for i in range(3): a = -50 + i * 46; b = 9 * math.sin(t * 14 + i * 2 + sg) * (not duerme); linea(cr, [(a, 24), (a - 20 + b, 66), (a - 34 + b + sg * 20, 92)], 18); linea(cr, [(a, 24), (a - 20 + b, 66), (a - 34 + b + sg * 20, 92)], 8, K)
        for sg in (-1, 1):
            w = .16 * math.sin(t * 8 + sg) * (not duerme); tubo(cr, [(70, 10), (130, 40 + sg * 30), (176, 8 + sg * 44)], 24, K, 6)
            with en(cr, 190, 4 + sg * 48, 1, -.3 * sg): [(suave(cr, [(-26, 0), (4, s2 * 44), (64, s2 * (34 + 40 * w)), (84, s2 * (10 + 40 * w)), (30, s2 * 8)]), vol(cr, K, 7)) for s2 in (-1, 1)]
        elipse(cr, 0, 0, 108, 66); vol(cr, K, 10); [linea(cr, [(-70 + 30 * i, -44), (-78 + 30 * i, 0), (-70 + 30 * i, 42)], 7, osc(K, .3), curva=True) for i in range(3)]; ojos(cr, 50, -26, 26, expr, mira, t, K)
        boca(cr, 56, 26, 22, "feliz" if expr == "feliz" else "picaro" if expr == "picaro" else expr, t)
def dedo_gordo(cr, x, y, e, t):
    """El dedo hinchado que late."""
    p = 1 + .1 * math.sin(t * 9); halo(cr, x, y, 130 * e, (255, 60, 50), .6)
    with en(cr, x, y, e * p): suave(cr, [(-44, 62), (-62, -20), (-34, -84), (34, -84), (62, -20), (44, 62)]); vol(cr, (255, 86, 70), 10); [linea(cr, [(sg * 84, -40), (sg * 116, -62)], 10, AMARILLO) for sg in (-1, 1)]
def losa(cr, x, y, e=1.0, filas=0.0, r=0.0, marca=None, n=10):
    """La lista de faltas en su trozo de caliza. filas = renglones escritos (decimal: el último a medias). marca = renglón señalado. (x, y) = centro."""
    with en(cr, x, y, e, r):
        suave(cr, [(-300, 370), (-330, 60), (-280, -330), (-90, -392), (160, -370), (306, -310), (330, 20), (290, 350), (60, 396)]); vol(cr, CALIZA, 13, d=.05); g = np.random.default_rng(8)
        for i in range(n):
            f = clamp(filas - i); y0 = -290 + i * 580 / (n - 1)
            if marca == i: caja(cr, -272, y0 - 32, 544, 62, 18); plano(cr, (255, 210, 60), 6)
            if f <= 0: continue
            m = 1 + int(f * 9); [linea(cr, [(-246 + j * 27, y0 - 12 + 8 * g.random()), (-236 + j * 27, y0 + 10 - 12 * g.random()), (-228 + j * 27, y0 - 8 + 12 * g.random())], 8, INK) for j in range(min(m, 6))]; z = [g.random() for _ in range(8)]
            [(linea(cr, [(-50 + j * 76, y0 + 4), (-16 + j * 76, y0 + 4 - 6 * z[j])], 9, INK), linea(cr, [(-50 + j * 76, y0 - 15), (-30 + j * 76, y0 - 21), (-12 + j * 76, y0 - 14)], 7, (226, 40, 40))) for j in range(4) if z[j] > .25 and m > 5 + j]
def saco_(cr, x, y, e, s, t=0.0):
    with en(cr, x, y, e, .03 * math.sin(t * 5)): sombra(cr, 0, 2, 150); suave(cr, [(-130, 0), (-146, -130), (-70, -220), (70, -220), (146, -130), (130, 0)]); vol(cr, (226, 176, 104), 11); suave(cr, [(-64, -214), (-84, -284), (0, -262), (84, -284), (64, -214)]); vol(cr, (240, 196, 130), 9); linea(cr, [(-62, -214), (62, -214)], 18, ROJO); texto(cr, s, 0, -100, 56, "billete", (150, 70, 40), borde=0, fondo=0, maxw=210)
def cama(cr, x, y, e, t, expr="normal", mira=(0, 0), **k):
    """Tú en la cama de madera, con la manta hasta el pecho. (x, y) = pies de la cama."""
    with en(cr, x, y, e):
        caja(cr, -330, -500, 660, 400, 40); vol(cr, (176, 96, 50), 12); [(elipse(cr, q, -500, 34, 34), vol(cr, AMARILLO, 8)) for q in (-310, 310)]; caja(cr, -230, -470, 460, 190, 60); vol(cr, LINO, 10)
    ti(cr, x, y + 40 * e, 1.12 * e, t, expr, mira, sombra_=False, **{**dict(pi=(-62, -70), pd=(62, -70)), **k})
    with en(cr, x, y, e):
        suave(cr, [(-360, -230), (-200, -262), (0, -240), (200, -262), (360, -230), (372, -10), (-372, -10)]); vol(cr, (60, 160, 180), 12); [linea(cr, [(-356, -170 + 60 * i), (-120, -186 + 60 * i), (120, -164 + 60 * i), (358, -174 + 60 * i)], 18, (255, 206, 90), curva=True) for i in range(3)]; [(caja(cr, q - 26, -30, 52, 70, 10), vol(cr, (150, 80, 44), 10)) for q in (-320, 320)]
def pico(cr, x, y, e, r):
    with en(cr, x, y, e, r): linea(cr, [(0, 130), (0, -150)], 32); linea(cr, [(0, 130), (0, -150)], 18, MADERA); suave(cr, [(-130, -96), (-60, -150), (0, -164), (60, -150), (130, -96), (50, -124), (-50, -124)]); vol(cr, (214, 130, 60), 9)
def jarra(cr, x, y, e, r=0.0, espuma=True):
    with en(cr, x, y, e, r): suave(cr, [(-46, 60), (-60, -20), (-44, -70), (44, -70), (60, -20), (46, 60)]); vol(cr, (214, 110, 60), 9); [(elipse(cr, q, -74 - 8 * (i % 2), 27, 24), vol(cr, BLANCO, 6, som=.2)) for i, q in enumerate((-34, 0, 34))] if espuma else None
def everest(cr, x, y, e, t, expr="normal", mira=(0, 0), c=(110, 120, 210)):
    with en(cr, x, y, e): poli(cr, [(-250, 0), (-120, -190), (-60, -170), (0, -330), (80, -190), (120, -200), (250, 0)]); vol(cr, c, 12, d=.06); poli(cr, [(-64, -176), (0, -330), (74, -200), (40, -160), (8, -206), (-24, -156)]); vol(cr, BLANCO, 8); ojos(cr, 0, -86, 30, expr, mira, t, c); boca(cr, 0, -30, 24, expr, t)
def rodilla(cr, x, y, e, t, expr="agotado", mira=(0, 0), gasta=True):
    """Una pierna de hueso con la cara en la rodilla. gasta = rodilla y tobillo gastados."""
    B = (255, 244, 214)
    with en(cr, x, y, e):
        sombra(cr, 10, 4, 170); [(caja(cr, -44 + q, a, 88, b, 36), vol(cr, B, 11)) for a, b, q in ((-850, 360, 0), (-390, 330, 0))]; elipse(cr, -38, -850, 62, 56); vol(cr, B, 10); elipse(cr, 40, -850, 62, 56); vol(cr, B, 10)
        suave(cr, [(-70, -70), (60, -76), (150, -40), (190, 0), (-90, 0)]); vol(cr, B, 10)
        for yy, r in ((-440, 118), (-76, 62)):
            halo(cr, 0, yy, r * 2.1, (255, 50, 40), .6 + .3 * math.sin(t * 7)) if gasta else None; elipse(cr, 0, yy, r, r * .92); vol(cr, (255, 170, 140) if gasta else B, 11)
            if gasta: [linea(cr, [(r * .96 * math.cos(a), yy + r * .9 * math.sin(a)), (r * .66 * math.cos(a + .14), yy + r * .6 * math.sin(a + .14)), (r * .5 * math.cos(a - .1), yy + r * .44 * math.sin(a - .1))], 8) for a in (2.5, 3.9, 5.6, .5)]
        ojos(cr, 0, -466, 34, expr, mira, t, B); boca(cr, 0, -396, 28, expr, t)

# ---------- escenas ----------
@e_
def escorpion(cr, t, lt, d):
    c = d * .5; k = ease((lt - c) / .5); s = 5 * math.sin(t * 40) * (lt < c)
    with camara(cr, 1.14 - .09 * k, lerp(470, 560, k), lerp(1120, 1050, k), .006 * math.sin(t * 3)):
        capa(cr, f_valle, dx=-10 * lt); jefe(cr, 885, 1400, .8, t, "enfado", (-.8, .1), mi=(-190, -430 - 20 * math.sin(t * 9)) if k > .1 else (-100, -250), md=(110, -260), gi="señala" if k > .1 else "abierta", ai=3.1 if k > .1 else None, gd="puño", apd=-.25 * max(0, math.sin(t * 14)))
        ti(cr, 300 + s, 1560, 1.3, t, "panico" if lt < c else "susto", (.5, -.5) if lt < c else (.9, -.1), mi=(-170, -400), md=(190, -480), gd="puño", cc=(s * .5, 0)); gotas(cr, 290, 660, t, 4, 1.4)
        px, py = 300 + 205 * 1.3 + s, 1560 - 540 * 1.3; dedo_gordo(cr, px, py, 1.05, t); alacran(cr, px + 200, py - 70 + 12 * math.sin(t * 7), .95, t, "picaro" if lt > .5 else "feliz", (-.6, .3), .12 * math.sin(t * 6), -1)
@e_
def valle(cr, t, lt, d):
    with camara(cr, 1.05 + .12 * ease(lt / d), 620, 1080):
        capa(cr, f_valle, dx=-16 * lt)
        for i in range(3):
            x = 1180 - (lt * 190 + i * 330) % 1500; obrero(cr, x, 1290 + 26 * i, .74, t, i, ("normal", "agotado", "feliz")[i], (-1, 0), flip=False, **{**paso(t * 8 + i, 64, 34), "mi": (-90, -470), "md": (90, -470), "codos": (-1, 1)}); b = 1290 + 26 * i - 640 * .74; suave(cr, [(x - 96, b + 6), (x - 70, b - 50), (x, b - 74), (x + 70, b - 50), (x + 96, b + 6), (x, b + 40)]); vol(cr, (214, 150, 80), 9); [(elipse(cr, x + q, b - 46, 30, 24), vol(cr, CALIZA, 6)) for q in (-34, 20)]
        q = abs(math.sin(t * 4)); ti(cr, 300, 1610, 1.15, t, "feliz" if lt < d * .55 else "agotado", (.7, -.3), mi=(-130, -260), md=(190, -330 - 130 * q), gd="agarra", incl=.1 * (1 - q)); pico(cr, 300 + 212 * 1.15, 1610 - (380 + 130 * q) * 1.15, 1.15, 1.0 - 1.0 * q); polvo(cr, 640, 1600, (t * 1.3) % 1, .8, (255, 226, 170))
    rotulo(cr, "1250 A. C.", 540, 300, 135, "billete", -.03, (lt - .4) / .3)
@e_
def baja(cr, t, lt, d):
    c = d * .36; k = ease((lt - c) / .4)
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 1080):
        capa(cr, f_casa); cama(cr, 400, 1560, 1.12, t, "duda" if lt < c else "feliz", (.8, -.1), mi=(-170, -330), md=(185, -440), gd="puño"); dedo_gordo(cr, 400 + 205 * 1.25, 1605 - 500 * 1.25, .8, t)
        x = lerp(1400, 850, rebote(clamp((lt - c * .8) / .6))); obrero(cr, x, 1500, 1.02, t, 2, "feliz", (-.8, 0), mi=(-120, -300), md=(70, -300), gi="agarra", gd="agarra", **({} if k > .9 else {"api": .3})); saco_(cr, x - 60, 1500 - 150, .86, "SUELDO", t)
    rotulo(cr, "¡COBRAS IGUAL!", 540, 300, 120, "billete", -.03, (lt - d * .5) / .3, maxw=920)
@e_
def piedra(cr, t, lt, d):
    f = 10 * clamp(lt / (d * .8)); i = int(min(f, 9.9)); m = (f % 1)
    with camara(cr, 1.04 + .1 * ease(lt / d), 560, 1000):
        capa(cr, f_pueblo, blur=2, dx=8 * math.sin(t)); losa(cr, 660, 950, 1.02, f, -.02); ti(cr, 930, 1640, .92, t, "duda" if lt < d * .6 else "susto", (-.5, -.9), mi=(-110, -430), md=(110, -250))
        hx, hy = lerp(430, 900, m), 950 + 1.02 * (-290 + i * 64.4); escriba(cr, 230, 1560, 1.15, t, "duda", (.9, clamp((hy - 950) / 300, -1, 1)), mi=(-110, -260), md=(clamp((hx - 230) / 1.15, 120, 265), clamp((hy - 1560) / 1.15, -560, -330)), gd="agarra"); a, b = 230 + clamp((hx - 230) / 1.15, 120, 265) * 1.15, 1560 + clamp((hy - 1560) / 1.15, -560, -330) * 1.15; linea(cr, [(a - 20, b + 30), (a + 70, b - 70)], 20); linea(cr, [(a - 20, b + 30), (a + 70, b - 70)], 10, (226, 40, 40))
    rotulo(cr, "LA LISTA DE FALTAS", 540, 300, 100, "billete", -.03, (lt - .3) / .3, maxw=840)
@e_
def seba(cr, t, lt, d):
    c = d * .5; k = ease((lt - c) / .35)
    with camara(cr, 1.05 + .1 * ease(lt / d), 540, 1060):
        capa(cr, f_sin, blur=1); losa(cr, 330, 900, .92, 10, .03, 4)
        obrero(cr, 770, 1600 + 500 * (1 - k), 1.1, t, 1, "panico" if int(t * 2) % 2 else "susto", (.1, -1), mi=(-180, -470 - 16 * math.sin(t * 22)), md=(180, -470 + 16 * math.sin(t * 22)), cc=(4 * math.sin(t * 36), 0)) if k > 0 else None
        alacran(cr, 770 if k > 0 else 800, (1600 - 715 * 1.1 - 30 + 500 * (1 - k)) if k > 0 else 1400, 1.0, t, "picaro", (-.7, .2), .05 * math.sin(t * 9), -1)
        ti(cr, 240, 1640, .88, t, "sonrisa" if k < .5 else "susto", (.8, -.5), mi=(-110, -260), md=(160, -430), gd="señala")
    rotulo(cr, "SEBA", 540, 290, 140, "billete", .03, (lt - d * .72) / .25) if lt > d * .6 else rotulo(cr, "40 NOMBRES", 540, 300, 125, "billete", -.03, (lt - .2) / .3, maxw=760)
@e_
def cerveza(cr, t, lt, d):
    a, b = d * .33, d * .62
    if lt < a:
        with camara(cr, 1.06 + .08 * lt / a, 540, 1080):
            capa(cr, f_media); x = 560 + 26 * math.sin(t * 3); obrero(cr, x, 1540, 1.3, t, 0, "normal", (0, 0), mi=(-210, -420 + 20 * math.sin(t * 5)), md=(210, -420 - 20 * math.sin(t * 5)))
            with en(cr, x + 6, 1540 - 540 * 1.3, 1.3): caja(cr, -108, -42, 216, 66, 20); vol(cr, LINO, 9); [(elipse(cr, sg * 36, -8, 22, 15), plano(cr, (120, 200, 140), 5)) for sg in (-1, 1)]; poli(cr, [(100, -20), (170, -44 + 10 * math.sin(t * 7)), (160, 6), (100, 6)]); vol(cr, LINO, 7)
            ti(cr, 190, 1640, .85, t, "susto", (.8, -.5), mi=(-110, -260), md=(130, -330))
        rotulo(cr, "¿LOS OJOS?", 540, 300, 125, "billete", -.03, (lt - .1) / .25)
    elif lt < b:
        u = (lt - a) / (b - a)
        with camara(cr, 1.05 + .05 * u, 540, 1080):
            capa(cr, f_ocaso, dx=-20 * u); obrero(cr, 560, 1390, .95, t, 1, "triste", (0, .9), mi=(-40, -290), md=(40, -290), cc=(0, 10 + 4 * math.sin(t * 2))); cr.save(); caja(cr, 250, 1390, 580, 80, 16); vol(cr, MADERA, 11); cr.restore()
            suave(cr, [(290, 1390), (280, 1300), (370, 1260), (520, 1276), (700, 1300), (800, 1330), (806, 1390)]); vol(cr, (255, 190, 60), 11); [linea(cr, [(450 + 76 * i, 1282 + 8 * i), (446 + 76 * i, 1386)], 16, (30, 120, 190)) for i in range(4)]; elipse(cr, 352, 1318, 46, 42); vol(cr, TRIGO, 8); [linea(cr, [(336 + 26 * i, 1312), (350 + 26 * i, 1314)], 8) for i in range(2)]
            [obrero(cr, x, 1500, 1.02, t, i, "triste", (sg * .5, .9), mi=(-40, -290), md=(40, -290), gc=.12 * sg, cc=(0, 10 + 4 * math.sin(t * 2 + i))) for i, (x, sg) in enumerate(((930, -1),))]; ti(cr, 150, 1560, 1.02, t, "agotado", (.6, .7), mi=(-40, -290), md=(40, -290), gc=.06)
        rotulo(cr, "UN ENTIERRO", 540, 300, 115, "billete", .02, (lt - a - .05) / .25)
    else:
        u = (lt - b) / (d - b)
        with camara(cr, 1.06 + .1 * u, 540, 1100, .01 * math.sin(t * 8)):
            capa(cr, f_pueblo); g = math.sin(t * 7); ti(cr, 540, 1390, 1.2, t, "feliz", (0, .5), mi=(-50 + 50 * g, -310), md=(60 + 50 * g, -360), gi="agarra", gd="agarra", incl=.08 * g); linea(cr, [(545 + 60 * g, 800), (540 - 50 * g, 1290)], 42); linea(cr, [(545 + 60 * g, 800), (540 - 50 * g, 1290)], 26, MADERA); tinaja(cr, 540, 1660, 1.55); [(elipse(cr, 540 + 150 * math.cos(i * 1.3) * (.5 + .5 * ((i * 7) % 5) / 4), 1190 - 60 * u - 22 * abs(math.sin(t * 5 + i)) + 14 * (i % 3), 50, 44), vol(cr, BLANCO, 7, som=.22)) for i in range(12)]; [(elipse(cr, 300 + i * 90, 1120 - 260 * ((t * .8 + i * .23) % 1), 16, 16), vol(cr, (255, 236, 150), 5)) for i in range(6)]
            alacran(cr, 900, 1560, .8, t, "feliz", (-.8, -.2), 0, -1)
        rotulo(cr, "¡CERVEZA!", 540, 300, 140, "billete", -.04, (lt - b - .05) / .25)
@e_
def jonsu(cr, t, lt, d):
    c = math.sin(t * 5); z = max(0, c)
    with camara(cr, 1.05 + .1 * ease(lt / d), 540, 1080, .01 * math.sin(t * 2.5)):
        capa(cr, f_azotea, dx=14 * math.sin(t)); escriba(cr, 930, 1330, .82, t, "enfado", (-.9, .2), mi=(-100, -330), md=(110, -260), apd=-.25 * max(0, math.sin(t * 13))); losa(cr, 845, 1070, .2, 10, .1)
        obrero(cr, 270, 1560, 1.2, t, 1, "feliz", (.6, 0), md=(150 + 30 * z, -390 - 30 * z), mi=(-130, -250), gd="agarra", incl=.05 * c); obrero(cr, 740, 1560, 1.2, t, 0, "feliz", (-.6, 0), mi=(-150 - 30 * z, -390 - 30 * z), md=(140, -470), gi="agarra", incl=-.05 * c, peinado="largo")
        jarra(cr, 270 + (168 + 30 * z) * 1.2, 1560 - (396 + 30 * z) * 1.2, .95, .2 * z); jarra(cr, 740 - (168 + 30 * z) * 1.2, 1560 - (396 + 30 * z) * 1.2, .95, -.2 * z); [(elipse(cr, 505 + 120 * math.cos(a) * z, 1030 - 110 * z + 60 * math.sin(a), 13, 13), vol(cr, BLANCO, 5)) for a in (3.4, 4.0, 4.7, 5.4, 6.0)] if z > .5 else None
        caja(cr, 300, 1560, 420, 56, 14); vol(cr, MADERA, 10); [(caja(cr, q, 1610, 44, 130, 8), vol(cr, osc(MADERA, .2), 8)) for q in (340, 636)]; jarra(cr, 430, 1500, .8, 1.5, False); jarra(cr, 600, 1500, .8)
    bocadillo(cr, "¡JONSU!", 400, 560, 100, (lt - d * .55) / .25, (-90, 170))
def sc_jefe(t, lt, s): return sc_segunda(t, lt, s)
@e_
def segunda(cr, t, lt, d):
    c = d * .56; k = ease((lt - c) / .35); n1 = ease(lt / (d * .4)); H1, H2 = 504 * n1, 302 * n1
    with camara(cr, 1.04 + .07 * ease(lt / d), 540, 1080):
        capa(cr, f_sin, blur=2)
        for x, h, s, cc in ((270, H1, "ENFERMO", (60, 150, 210)), (790, H2, "MI JEFE" if k > .2 else "¿...?", (230, 80, 60))):
            m = int(h / 56 + .5); [(caja(cr, x - 150 + 8 * math.sin(i * 2.1), 1315 - 56 * (i + 1), 300, 58, 12), vol(cr, mez(cc, (255, 230, 180), .1 * (i % 3)), 9)) for i in range(m)]; caja(cr, x - 190, 1315, 380, 96, 16); vol(cr, CALIZA, 11); texto(cr, s, x, 1363, 66, "billete", cc, borde=0, fondo=0, maxw=340)
        obrero(cr, 270, 1315 - 56 * int(H1 / 56 + .5) + 6, .5, t, 2, "agotado", (.5, 0), mi=(-40, -430), md=(110, -250)); y = 1315 - 56 * int(H2 / 56 + .5) + 6
        if k > 0: jefe(cr, 790, y + 60 * (1 - k), .9 * max(k, .05), t, "picaro", (-.6, .1), mi=(-170, -400), md=(150, -260), gi="abierta")
        else: ti(cr, 790, y, .8, t, "duda", (-.6, .2), mi=(-60, -400), md=(110, -250))
    rotulo(cr, "EXCUSA N.º 2", 540, 290, 115, "billete", -.03, (lt - .15) / .3)
@e_
def recados(cr, t, lt, d):
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1080, 0, 0, 4 * abs(math.sin(t * 7))):
        capa(cr, f_pueblo, dx=-24 * lt); x = 830
        linea(cr, [(1000, 1500), (1000, 860)], 24); linea(cr, [(1000, 1500), (1000, 860)], 12, MADERA); suave(cr, [(700, 900), (800, 780), (980, 740), (1160, 780), (1240, 900), (1000, 870)]); vol(cr, (240, 90, 70), 11)
        jefe(cr, x, 1500, 1.08, t, "chulo" if lt < d * .6 else "feliz", (-.8, 0), mi=(-180, -430 + 16 * math.sin(t * 6)), md=(120, -330), gi="señala", ai=3.0, gd="agarra"); jarra(cr, x + 140, 1500 - 370, .8)
        X = lerp(120, 400, clamp(lt / d)); q = 5 * math.sin(t * 20); n = 3 + int(lt / d * 4.9); p = paso(t * 7, 50, 26); ti(cr, X, 1610, 1.08, t, "agotado" if n < 6 else "panico", (.7, -.5), **{**p, "mi": (-100, -560), "md": (100, -560), "codos": (-1, 1)}, cc=(0, 10)); by = 1610 - 700 * 1.08
        for i in range(n): f = rebote(clamp((lt / d * 4.9 + 3 - i) / .35)) if i >= 3 else 1; w = 250 - 16 * i; xx = X + q * (i + 1) * .7; yy = by - 74 * i - 160 * (1 - f); caja(cr, xx - w / 2, yy - 74, w, 78, 16); vol(cr, mez(CALIZA, ROCA, .3 * (i % 3)), 10)
        gotas(cr, X, 960, t, 4, 1.3); alacran(cr, 620, 1700, .6, t, "feliz", (-.5, -.6), 0, -1)
    bocadillo(cr, "¡OTRA!", 760, 660, 100, (lt - d * .45) / .25, (70, 150))
@e_
def dias(cr, t, lt, d):
    k = clamp((lt - d * .28) / (d * .4)); ap = int(k * 210)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, f_ocaso, blur=3); caja(cr, 90, 440, 900, 690, 30); vol(cr, (255, 236, 196), 14, d=.04)
        for i in range(280):
            x, y = 130 + (i % 20) * 43.3, 482 + (i // 20) * 46.4; on = i >= ap if i < 210 else True; r = 16 if on else 12
            elipse(cr, x, y, r, r); plano(cr, (255, 170, 30) if on else (206, 190, 214), 4)
        elipse(cr, 540, 1610, 400, 46); vol(cr, (70, 160, 170), 9); ti(cr, 400, 1620, 1.02, t, "feliz" if k > .3 else "sonrisa", (.3, -.6), incl=-.3, cad=(-60, -100), pi=(190, 0), pd=(250, -4), mi=(-210, -60), md=(60, -330 - 30 * math.sin(t * 4)), gd="agarra", delante=None, rod=(-1, -1)); jarra(cr, 400 + 74 * 1.02, 1620 - (336 + 30 * math.sin(t * 4)) * 1.02, .75)
        alacran(cr, 850, 1540, .9, t, "feliz", (-.6, -.3), 0, -1)
    rotulo(cr, "280 DÍAS" if k <= 0 else "70 DE TRABAJO", 540, 290, 120, "billete", -.03, (lt - .15) / .3 if k <= 0 else 1, maxw=900)
@e_
def giro(cr, t, lt, d):
    c = d * .42; k = ease((lt - c) / .4)
    with camara(cr, 1.06 + .95 * k, 540, lerp(1080, 1550, k), 0, 9 * math.sin(t * 44) * (k > .3), 0):
        capa(cr, f_sin, dx=10 * math.sin(t * 2)); E = 1.5; q = 4 * math.sin(t * 38) * k; ti(cr, 540, 1560, E, t, "feliz" if k < .2 else "panico", (0, 1) if k > .2 else (.2, 0), mi=(-170, -470 + 20 * math.sin(t * 8)) if k < .2 else (-190, -330), md=(170, -470 - 20 * math.sin(t * 8)) if k < .2 else (190, -330), delante=None, pi=(-70 + q, 0), pd=(70 - q, 0))
        for sg in (-1, 1):
            if k > 0: x, y = 540 + sg * 54 * E + q, 1560 - 122 * E; halo(cr, x, y, 170, (255, 40, 30), .8 * k); elipse(cr, x, y, 62 * k + 1, 58 * k + 1); vol(cr, (255, 96, 76), 7); ojos(cr, x, y - 10, 17, "agotado" if sg < 0 else "susto", (0, 0), t, (255, 96, 76)) if k > .6 else None; boca(cr, x, y + 28, 15, "agotado" if sg < 0 else "susto", t) if k > .6 else None
    rotulo(cr, "¿Y TUS RODILLAS?", 540, 300, 115, "billete", .03, (lt - d * .62) / .25, maxw=940)
@e_
def cuesta(cr, t, lt, d):
    h = d * .58
    if lt < h:
        u = lt / h
        with camara(cr, 1.07 + .05 * u, 540, 1000):
            capa(cr, ladera, dx=-30 * u); 
            for i, (o, e) in enumerate(((2.9, .8), (0, 1.1))):
                s = 1.2 + u * 3.2 + o; n = math.floor(s); f = ease(s - n); x = (n + f) * 110 + 55; y = 1560 - 86 * (n + f) - 30 * math.sin(math.pi * f) + 8
                if i: ti(cr, x, y, e, t, "agotado", (.6, -.6), incl=.22, mi=(-60, -250), md=(60, -190), pi=(-50, 40), pd=(50, -30)); gotas(cr, x + 40, y - 620 * e, t, 4, 1.2)
                else: obrero(cr, x, y, e, t, 0, "agotado", (.6, -.5), incl=.2, mi=(-70, -260), md=(70, -200), pi=(-50, 40), pd=(50, -30))
        rotulo(cr, f"{int(round(93 * clamp(u * 1.25)))} METROS", 540, 290, 135, "billete", -.03, (lt - .2) / .3, maxw=900)
    else:
        u = (lt - h) / (d - h); n = int(28 * clamp(u / .6)); ph = 31
        with camara(cr, 1.05 + .04 * u, 540, 1080):
            capa(cr, f_ocaso, blur=3); B = 1540
            if n: caja(cr, 500, B - n * ph, 420, n * ph + 20, 10); vol(cr, (80, 120, 220), 13, d=.05)
            for i in range(n): [(caja(cr, 528 + 76 * j, B - (i + 1) * ph + 9, 50, 15, 4), plano(cr, (255, 226, 120) if (i * 3 + j) % 4 else (150, 200, 255), 3)) for j in range(5)]
            ti(cr, 250, 1600, 1.05, t, "panico", (.7, -1), mi=(-150, -440), md=(160, -440)); alacran(cr, 710, B - n * ph - 62, .7, t, "picaro", (-.8, .5), 0, -1) if n > 3 else None
        rotulo(cr, f"{max(n, 1)} PISOS", 540, 290, 135, "billete", .03, (lt - h) / .2, maxw=900)
def sc_everest(t, lt, s): return sc_torre(t, lt, s)
@e_
def torre(cr, t, lt, d):
    k = ease(clamp((lt - d * .12) / (d * .62))); n = 1 + int(49 * k); v = 5.2 * k; P = 250                                                   # la torre crece y tú subes con ella
    with camara(cr, 1.05, 540, 1000):
        grad(cr, 0, H, *[mez(a, b, k) for a, b in (((40, 140, 240), (24, 14, 96)), ((130, 210, 255), (90, 60, 200)), ((255, 236, 200), (255, 150, 170)))]); [(elipse(cr, (i * 397) % 1080, (i * 211) % 1100, 4, 4), plano(cr, BLANCO, 0, k)) for i in range(40)]; rayos(cr, 540, 900, BLANCO, .12, 16, t * .1)
        [nube(cr, x, (y + v * 420 * f) % 2300 - 200, e) for x, y, e, f in ((120, 300, 1.2, .5), (900, 900, 1.5, .7), (260, 1500, 1.3, .6), (980, 1900, 1.0, .9))]; base = 1150 + 6 * math.sin(t * 6)
        for i in reversed(range(5)):
            y = base + (i + (v * 4 % 1)) * P * .82; a = 14 * math.sin(t * 3 + i * 1.4); everest(cr, 540 + a + (-1) ** (i + int(v * 4)) * 60, y + 260, 1.35, t + i, ("susto", "duda", "feliz", "agotado")[(i + int(v * 4)) % 4], (0, -.7), ((110, 120, 210), (150, 100, 210), (80, 150, 210))[(i + int(v * 4)) % 3])
        a = 14 * math.sin(t * 3); ti(cr, 540 + a, base + 20, 1.0, t, "agotado" if k < .7 else "panico", (0, .7), mi=(-190, -430 + 30 * math.sin(t * 9)), md=(190, -430 - 30 * math.sin(t * 9)), incl=.05 * math.sin(t * 4), sombra_=False)
    rotulo(cr, f"×{n} EVEREST", 540, 290, 130, "billete", -.03, (lt - .15) / .3, maxw=920)
@e_
def huesos(cr, t, lt, d):
    k = ease((lt - d * .3) / .4)
    with camara(cr, 1.04 + .08 * ease(lt / d), 540, 1080):
        capa(cr, f_tumba, blur=2); rodilla(cr, 300, 1325, .86, t + 1, "feliz", (.6, 0), False); rodilla(cr, 655, 1325, .96, t, "agotado" if k < .5 else "panico", (-.4, .2)); ti(cr, 920, 1535, .95, t, "duda" if k < .5 else "susto", (-.8, -.5), mi=(-170, -470), md=(110, -250), gi="agarra")
        x, y = 920 - 178, 1535 - 490; linea(cr, [(x, y + 20), (x - 36, y - 70)], 30); linea(cr, [(x, y + 20), (x - 36, y - 70)], 16, MADERA); elipse(cr, x - 66, y - 140, 84, 84); col(cr, (170, 230, 255), .12); cr.fill_preserve(); col(cr, INK); cr.set_line_width(30); cr.stroke_preserve(); col(cr, AMARILLO); cr.set_line_width(14); cr.stroke()
        for x, s, c in ((300, "ELLA", (40, 130, 190)), (655, "ÉL", (200, 50, 50))): caja(cr, x - 110, 1322, 220, 80, 14); vol(cr, CALIZA, 10); texto(cr, s, x, 1362, 62, "billete", c, borde=0, fondo=0)
    rotulo(cr, "GASTADAS", 540, 290, 135, "billete", -.03, (lt - d * .45) / .3)
@e_
def infeccion(cr, t, lt, d):
    k = ease((lt - d * .5) / .4); g = math.sin(t * 6)
    with camara(cr, 1.05 + .2 * k, lerp(540, 480, k), lerp(1080, 1060, k)):
        capa(cr, f_media); [linea(cr, [(880, 1230), (820, 560)], 30), linea(cr, [(880, 1230), (820, 560)], 16, MADERA), linea(cr, [(1040, 1230), (980, 560)], 30), linea(cr, [(1040, 1230), (980, 560)], 16, MADERA)]; [(linea(cr, [(826 + 11 * i, 640 + 120 * i), (1000 + 8 * i, 640 + 120 * i)], 26), linea(cr, [(826 + 11 * i, 640 + 120 * i), (1000 + 8 * i, 640 + 120 * i)], 13, MADERA)) for i in range(5)]
        obrero(cr, 480, 1510, 1.28, t, 0, "agotado", (.7, -.4), md=(190, -470 + 34 * g), mi=(-150, -250), gd="agarra", incl=.05 * g); mx, my = 480 + 205 * 1.28, 1510 + (-476 + 34 * g) * 1.28; linea(cr, [(mx - 20, my + 50), (mx + 46, my - 80)], 22); linea(cr, [(mx - 20, my + 50), (mx + 46, my - 80)], 11, MADERA); elipse(cr, mx + 54, my - 96, 20, 32); vol(cr, (40, 130, 210), 7); suave(cr, [(mx + 50, my - 130), (mx + 90, my - 170), (mx + 130, my - 90), (mx + 100, my - 60)]); vol(cr, (40, 130, 210), 6)
        x, y = 480 - 154 * 1.28, 1510 - 318 * 1.28; halo(cr, x, y, 190, (255, 60, 50), .5 + .3 * math.sin(t * 6)); caja(cr, x - 50, y - 52, 100, 80, 18); vol(cr, LINO, 9); [linea(cr, [(x - 46, y - 30 + 26 * i), (x + 46, y - 40 + 26 * i)], 6, (200, 180, 170)) for i in range(3)]; gotas(cr, 480, 690, t, 4, 1.3)
        if k > 0:
            with en(cr, x - 20, y - 190 - 10 * abs(math.sin(t * 7)), .85 * rebote(k)): [linea(cr, [(70 * math.cos(a), 70 * math.sin(a)), (104 * math.cos(a), 104 * math.sin(a))], 18, INK) for a in [TAU * i / 9 + t for i in range(9)]]; elipse(cr, 0, 0, 78, 74); vol(cr, (150, 210, 60), 10); ojos(cr, 0, -14, 24, "picaro", (.7, -.2), t, (150, 210, 60)); boca(cr, 0, 32, 24, "picaro", t)
        ti(cr, 900, 1650, .88, t, "susto", (-.8, -.3), mi=(-150, -400), md=(110, -300))
    rotulo(cr, "¡PARA YA!", 540, 290, 135, "billete", .03, (lt - d * .55) / .25)
@e_
def baja2(cr, t, lt, d):
    c = d * .58; k = ease((lt - c) / .35); x = lerp(260, 900, clamp(lt / c)) if lt < c else 900
    with camara(cr, 1.05 + .08 * ease(lt / d), 560, 1080):
        capa(cr, f_valle, dx=-14 * lt); ti(cr, 230, 1640, 1.1, t, "sonrisa" if lt < d * .3 else "duda" if k < .5 else "susto", (.8, -.2), mi=(-130, -260) if k < .5 else (-190, -350), md=(190, -430) if k < .5 else (190, -350), gd="agarra" if k < .5 else "abierta")
        if k < .5:
            with en(cr, 230 + 215 * 1.1, 1640 - 500 * 1.1, 1, .06 * math.sin(t * 8)): suave(cr, [(-130, 70), (-140, -60), (0, -86), (140, -60), (130, 70), (0, 90)]); vol(cr, CALIZA, 11); texto(cr, "BAJA", 0, 0, 84, "billete", (40, 150, 80), borde=0, fondo=0)
        y = 1400; obrero(cr, lerp(760, 900, clamp(lt / d)), y, lerp(1.0, .85, clamp(lt / d)), t, 0, "agotado", (.7, .2), **{**paso(t * 6, 60, 26), "md": (110, -380)}, gd="agarra"); q = lerp(1.0, .85, clamp(lt / d)); xx = lerp(760, 900, clamp(lt / d)); pico(cr, xx + 122 * q, y - 400 * q, .9 * q, .5)
        if k > 0: [texto(cr, "?", a, b - 20 * math.sin(t * 4 + a), 190 * rebote(clamp((lt - c) / .3 - i * .3)) + 1, "billete", AMARILLO, giro=g) for i, (a, b, g) in enumerate(((500, 700, -.15), (700, 600, .1), (920, 700, .2)))]
    rotulo(cr, "¿POR QUÉ?", 540, 290, 135, "billete", -.03, (lt - d * .7) / .25) if lt > d * .68 else None
@e_
def bucle(cr, t, lt, d):
    c = d * .52; k = ease((lt - c) / .35); z = clamp((lt - d * .8) / .3)
    if lt < c:
        with camara(cr, 1.1 + .2 * lt / c, 560, 1160):
            capa(cr, f_sin, blur=1); alacran(cr, lerp(1200, 690, ease(lt / (c * .6))), 1330, 1.5, t, "picaro", (-.8, .1), .04 * math.sin(t * 12), -1); ti(cr, 240, 1600, 1.15, t, "susto", (.9, -.2), mi=(-150, -420), md=(150 + 6 * math.sin(t * 30), -260), gd="señala")
    else:
        with camara(cr, 1.05 + .16 * ease((lt - c) / (d - c)), 500, 1120, 0, 6 * math.sin(t * 50) * (z > 0), 0):
            capa(cr, f_casa); cama(cr, 420, 1560, 1.15, t, "feliz" if z <= 0 else "panico", (.3, 0), mi=(-180, -360), md=(190, -430), gd="puño"); dedo_gordo(cr, 420 + 210 * 1.29, 1606 - 490 * 1.29, .8, t)
            alacran(cr, 810, 1420 if z <= 0 else 1420 - 260 * ease(z), 1.05, t, "feliz" if z <= 0 else "picaro", (-.7, -.3), 0, -1, z <= 0); caja(cr, 720, 1500, 290, 70, 18); vol(cr, (176, 96, 50), 10)
