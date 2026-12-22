"""Largo CUERPO EN JAQUE L1 (5 ESCENARIOS): 5 situaciones extremas, ¿cuánto aguantaría tu cuerpo?
Estilo VIVO (ESTILO.md) con el rey, 1920x1080. Mundos: pueblo nevado de noche, urgencias, cocina/horno, salón calentado de 1775,
laboratorio con cámara climática, fondo marino que se oscurece, cumbre sobre las nubes, globo Zénith, celda de sótano e interior del cuerpo."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "cuerpo"; C = CANALES[CANAL]; PREFIX = C["PREFIX"]
NAME = "L1_extremos"
VOZ = HERE + "/L1_extremos_voz.json"
ROOT = 45.0
VIVO = True
CAPITULOS = {"puerta": "−40 °C", "horno": "50 °C", "bajada": "100 metros bajo el mar", "cumbre": "La cima del Everest",
             "celda": "Tres días sin agua", "cierre": "Lo que te salva"}
SFX = {"plan": "whoosh", "torpe": "hit", "hilliard": "whoosh", "tabla": "hit", "blagden": "whoosh", "camara": "hit", "treinta": "boom",
       "coche": "boom", "reflejo": "whoosh", "subida": "hit", "globo": "whoosh", "traicion": "hit", "tissandier": "boom",
       "aclimata": "whoosh", "andreas": "whoosh", "olvido": "hit", "gotas": "boom"}
S = 800            # suelo
import vivo as _v, vivo_fondos as _vf
vivo_camara = _v.camara
P = (255, 128, 108)

def e2(fn):
    """La escena recibe también los inicios de cada frase dentro del plano (q)."""
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def q_(q, i): return q[i] if len(q) > i else 99
def rot(cr, s, lt, t0=.3, x=W * .42, y=150, tam=96, g=-.03): rotulo(cr, s, x, y, tam, "cuerpo", g, (lt - t0) / .3)

# ---------- piezas ----------
def termometro(cr, x, y, e=1.0, nivel=.5, c=ROJO, cara="normal", t=0.0):
    with en(cr, x, y, e, .04 * math.sin(t * 2)):
        caja(cr, -46, -420, 92, 420, 46); vol(cr, BLANCO, 10); caja(cr, -20, -390, 40, 380, 20); plano(cr, (230, 236, 250))
        hh = 380 * clamp(nivel); caja(cr, -20, -10 - hh, 40, hh + 10, 20); plano(cr, c)
        elipse(cr, 0, 20, 74, 74); vol(cr, c, 10); [linea(cr, [(24, -60 - i * 50), (40, -60 - i * 50)], 6) for i in range(7)]
        ojos(cr, 0, 6, 20, cara, (0, 0), t, c); boca(cr, 0, 40, 18, cara, t)
def cubo_hielo(cr, x, y, e, t, expr="feliz", g=0.0):
    with en(cr, x, y, e, g):
        caja(cr, -70, -70, 140, 140, 26); vol(cr, (190, 235, 255), 9); caja(cr, -50, -54, 40, 30, 12); plano(cr, BLANCO, 0, .7)
        ojos(cr, 0, -6, 20, expr, (0, 0), t, (190, 235, 255)); boca(cr, 0, 30, 18, expr, t)
def copo(cr, x, y, r, a=.9):
    for k in range(3):
        an = k * TAU / 6; linea(cr, [(x - math.cos(an) * r, y - math.sin(an) * r), (x + math.cos(an) * r, y + math.sin(an) * r)], max(2, r * .25), BLANCO, a)
def nevada(cr, t, n=60, v=90, s=7):
    g = np.random.default_rng(s)
    for i in range(n):
        x0, ph, r = g.random() * W, g.random() * H, 4 + 8 * g.random() ** 2
        copo(cr, (x0 + 40 * math.sin(t * .8 + i)) % W, (ph + t * v * (.6 + r / 12)) % (H + 40) - 20, r)
def gota(cr, x, y, e, t, expr="feliz", c=(90, 200, 255), mira=(0, 0)):
    with en(cr, x, y, e):
        cr.move_to(0, -90); cr.curve_to(30, -40, 64, 0, 64, 30); cr.curve_to(64, 70, 34, 92, 0, 92); cr.curve_to(-34, 92, -64, 70, -64, 30); cr.curve_to(-64, 0, -30, -40, 0, -90); cr.close_path(); vol(cr, c, 8)
        ojos(cr, 0, 26, 18, expr, mira, t, c); boca(cr, 0, 58, 15, expr, t)
def sol_cara(cr, x, y, r, t, expr="chulo"):
    rayos(cr, x, y, (255, 240, 150), .3, 18, t, r * .9); halo(cr, x, y, r * 2.2, (255, 220, 120), .6)
    elipse(cr, x, y, r, r); vol(cr, (255, 196, 30), 10); ojos(cr, x, y - r * .15, r * .2, expr, (0, .2), t, (255, 196, 30)); boca(cr, x, y + r * .3, r * .2, expr, t)
def pulmones(cr, x, y, e, t, sq=1.0, expr="normal", c=(255, 140, 170)):
    with en(cr, x, y, e):
        tubo(cr, [(0, -230), (0, -150)], 34, (240, 230, 240), 7); tubo(cr, [(0, -150), (-60, -110)], 26, (240, 230, 240), 7); tubo(cr, [(0, -150), (60, -110)], 26, (240, 230, 240), 7)
        for sg in (-1, 1):
            with en(cr, sg * 100, 0, sq):
                cr.move_to(-sg * 30, -150); cr.curve_to(sg * 120, -190, sg * 130, 80, sg * 60, 150); cr.curve_to(0, 170, -sg * 40, 120, -sg * 40, 60); cr.close_path(); vol(cr, c, 9)
                ojos(cr, sg * 30, -10, 18, expr, (0, 0), t, c); boca(cr, sg * 30, 30, 15, expr, t)
def bazo_(cr, x, y, e, t, k=0.0, expr="normal"):
    """Bazo con cara: esponja morada que se exprime (k 0–1) y suelta glóbulos rojos."""
    with en(cr, x, y, e):
        cr.save(); cr.scale(1 - .3 * k, 1 + .1 * k); suave(cr, [(-130, -40), (-60, -100), (60, -90), (140, -20), (110, 70), (0, 90), (-110, 60)]); vol(cr, (150, 60, 160), 10); cr.restore()
        ojos(cr, 0, -16, 22, expr, (0, 0), t, (150, 60, 160)); boca(cr, 0, 30, 20, expr, t)
    for i in range(int(10 * k)):
        a = i * 2.1 + t; d = 160 + 60 * ((t * 1.5 + i * .37) % 1) * 3
        globulo(cr, x + math.cos(a) * d * e, y + math.sin(a) * d * e * .7, .5 * e, t + i)
def globulo(cr, x, y, e, t, expr="feliz"):
    with en(cr, x, y, e, .3 * math.sin(t)):
        elipse(cr, 0, 0, 60, 50); vol(cr, (236, 40, 60), 8); elipse(cr, 0, 2, 30, 22); plano(cr, (190, 20, 50)); ojos(cr, 0, -6, 12, expr, (0, 0), t, (236, 40, 60))
def huevo(cr, x, y, e, t, expr="feliz", frito=0.0):
    with en(cr, x, y, e):
        if frito > 0: suave(cr, [(-90, 10), (-60, -40), (20, -50), (90, -10), (70, 40), (-40, 50)]); vol(cr, BLANCO, 8); elipse(cr, 0, 0, 36, 36); vol(cr, AMARILLO, 7); ojos(cr, 0, -6, 10, expr, (0, 0), t, AMARILLO); return
        cr.move_to(0, -80); cr.curve_to(50, -80, 64, 10, 60, 30); cr.curve_to(56, 70, 30, 84, 0, 84); cr.curve_to(-30, 84, -56, 70, -60, 30); cr.curve_to(-64, 10, -50, -80, 0, -80); cr.close_path(); vol(cr, (255, 246, 226), 8)
        ojos(cr, 0, 10, 16, expr, (0, 0), t, (255, 246, 226)); boca(cr, 0, 44, 14, expr, t)
def filete_p(cr, x, y, e, t, k=0.0, expr="feliz"):
    c = mez((240, 90, 100), (150, 70, 40), k)
    with en(cr, x, y, e):
        suave(cr, [(-130, -10), (-90, -60), (30, -70), (130, -30), (120, 40), (10, 60), (-110, 40)]); vol(cr, c, 9); linea(cr, [(-60, -20), (60, 10)], 14, cla(c, .5))
        if k > .3: [linea(cr, [(-80 + i * 50, -40), (-40 + i * 50, 30)], 9, osc(c, .4)) for i in range(4)]
        ojos(cr, 10, -18, 16, expr, (0, 0), t, c); boca(cr, 10, 16, 14, expr, t)
def puerta_casa(cr, x, y, e, cerrada=1.0, c=(240, 70, 90)):
    with en(cr, x, y, e):
        caja(cr, -150, -520, 300, 530, 10); vol(cr, (255, 240, 214), 10); caja(cr, -120, -490, 240, 490, 6); plano(cr, (255, 210, 120))
        w = 240 * lerp(.2, 1, cerrada); caja(cr, -120, -490, w, 490, 8); vol(cr, c, 9); elipse(cr, -120 + w - 30, -240, 14, 14); vol(cr, AMARILLO, 5)
        caja(cr, -90, -430, 50, 70, 8); plano(cr, (200, 240, 255)); poli(cr, [(-190, -520), (0, -640), (190, -520)]); vol(cr, (250, 252, 255), 9)
def periodico(cr, x, y, e, g=0.0):
    with en(cr, x, y, e, g):
        caja(cr, -90, -60, 180, 120, 6); vol(cr, (245, 240, 225), 6); caja(cr, -76, -48, 152, 26, 4); plano(cr, INK); [linea(cr, [(-76, -8 + i * 18), (76, -8 + i * 18)], 5, (150, 150, 160)) for i in range(4)]
def pijama(k):
    return dict(manga=(120, 170, 255), pant=(120, 170, 255), zap=(255, 120, 150))
def burbujas(cr, x, y, t, n=6, e=1.0):
    for i in range(n):
        f = (t * .7 + i / n) % 1; r = (6 + 10 * (i % 3)) * e
        elipse(cr, x + 20 * math.sin(t * 3 + i) * e, y - f * 300 * e, r, r); col(cr, BLANCO, .8 * (1 - f)); cr.set_line_width(4); cr.stroke()
def buzo(cr, x, y, e, t, expr="normal", **k):
    """El rey en apnea: aletas y gafas de buceo (dibujado de pie en el agua)."""
    k.pop("sombra_", None); rey(cr, x, y, e, expr, k.pop("mira", (0, 0)), t, sombra_=False, zap=(255, 200, 20), pant=(20, 40, 90), **k)
    with en(cr, x + 6 * e, y - 530 * e, e): caja(cr, -78, -26, 156, 52, 22); vol(cr, (255, 200, 20), 7); caja(cr, -64, -16, 128, 32, 14); plano(cr, (170, 230, 255), 0, .55)
def globo_zenith(cr, x, y, e, t, gente=3, caras=("feliz", "feliz", "feliz")):
    """Globo de 1875: esfera de rayas amarillas y rojas, red, cuerdas y barquilla de mimbre con los tres aeronautas."""
    with en(cr, x, y, e, .03 * math.sin(t * .8)):
        for sg in (-1, 1): linea(cr, [(sg * 230, -380), (sg * 90, 0)], 6)
        elipse(cr, 0, -620, 300, 320); vol(cr, (255, 200, 40), 12); cr.save(); elipse(cr, 0, -620, 296, 316); cr.clip()
        for i in range(-3, 4): elipse(cr, 0, -620, abs(i) * 90 + 20, 330); col(cr, ROJO if i % 2 else (255, 200, 40), .9); cr.set_line_width(30); cr.stroke()
        cr.restore(); elipse(cr, 0, -620, 300, 320); plano_borde(cr, 10); texto(cr, "ZÉNITH", 0, -560, 90, "cuerpo", BLANCO, fondo=.08)
        quien = [(-80, (90, 60, 40), False), (0, (60, 40, 30), True), (80, (150, 90, 50), True)][:gente]
        for (qx, pelo, bg), cara in zip(quien, caras):
            with en(cr, qx, -40, .32): persona(cr, 0, 200, 1, cara, (0, -.4), t, pelo=pelo, bigote=bg, ropa=(60, 60, 110), sombra_=False, mi=(-150, -330), md=(150, -330))
        caja(cr, -130, -20, 260, 150, 20); vol(cr, (200, 130, 60), 10); [linea(cr, [(-120 + i * 30, -14), (-120 + i * 30, 124)], 4, osc((200, 130, 60), .4)) for i in range(9)]
        for i, sx in enumerate((-160, -175)): caja(cr, sx - 20, 20 + i * 50, 40, 40, 10); vol(cr, (150, 120, 90), 6)
def bolsa_o2(cr, x, y, e, k=1.0, t=0.0):
    with en(cr, x, y, e, .1 * math.sin(t * 2)):
        elipse(cr, 0, 0, 70 * (.4 + .6 * k), 56 * (.5 + .5 * k)); vol(cr, (240, 120, 90), 8); caja(cr, -10, -76 * (.5 + .5 * k), 20, 30, 6); vol(cr, METAL, 5); texto(cr, "O2", 0, 4, 40 * (.6 + .4 * k), "cuerpo", BLANCO, fondo=.05)
def calendario(cr, x, y, e, n, t=0.0, c=ROJO):
    with en(cr, x, y, e, .04 * math.sin(t)):
        caja(cr, -120, -140, 240, 280, 18); vol(cr, BLANCO, 9); caja(cr, -120, -140, 240, 70, 18); vol(cr, c, 8)
        for q in (-60, 60): caja(cr, q - 10, -166, 20, 50, 8); vol(cr, METAL, 5)
        texto(cr, str(n), 0, 30, 130, "cuerpo", INK, fondo=.04)
def reja(cr, x0, x1, y0, y1, n=7):
    for i in range(n):
        x = lerp(x0, x1, i / (n - 1)); linea(cr, [(x, y0), (x, y1)], 30); linea(cr, [(x, y0), (x, y1)], 16, (120, 130, 160)); linea(cr, [(x - 4, y0), (x - 4, y1)], 4, BLANCO, .5)
    for y in (y0 + 40, y1 - 40): linea(cr, [(x0 - 20, y), (x1 + 20, y)], 34); linea(cr, [(x0 - 20, y), (x1 + 20, y)], 18, (120, 130, 160))
def catre(cr, x, y, e):
    with en(cr, x, y, e):
        sombra(cr, 0, 8, 260); caja(cr, -250, -110, 500, 40, 10); vol(cr, (120, 120, 140), 7); caja(cr, -240, -150, 480, 50, 20); vol(cr, (240, 230, 200), 7)
        for q in (-230, 220): caja(cr, q, -80, 16, 80, 4); vol(cr, (100, 100, 120), 4)
def reloj_(cr, x, y, r, t, v=1.0, c=AMARILLO):
    with en(cr, x, y):
        for sg in (-1, 1): elipse(cr, sg * r * .7, -r * .95, r * .3, r * .3); vol(cr, c, 7)
        elipse(cr, 0, 0, r, r); vol(cr, c, 10); elipse(cr, 0, 0, r * .8, r * .8); vol(cr, BLANCO, 6, som=.1)
        a = t * v; linea(cr, [(0, 0), (math.sin(a) * r * .62, -math.cos(a) * r * .62)], r * .08); linea(cr, [(0, 0), (math.sin(a / 12) * r * .42, -math.cos(a / 12) * r * .42)], r * .11)
        for i in range(12): b = i * TAU / 12; elipse(cr, math.sin(b) * r * .68, -math.cos(b) * r * .68, r * .04, r * .04); plano(cr, INK)
def coche_mini(cr, x, y, e, t=0.0, c=(40, 170, 220), g=0.0):
    with en(cr, x, y, e, g):
        cr.move_to(-220, -40); cr.curve_to(-220, -110, -150, -120, -110, -120); cr.line_to(-70, -200); cr.line_to(90, -200); cr.line_to(140, -120); cr.curve_to(200, -118, 230, -90, 230, -40); cr.line_to(-220, -40); cr.close_path(); vol(cr, c, 10)
        poli(cr, [(-50, -180), (60, -180), (100, -124), (-80, -124)]); plano(cr, (190, 235, 255), 6)
        for q in (-130, 140): elipse(cr, q, -30, 50, 50); vol(cr, (50, 44, 70), 8); elipse(cr, q, -30, 22, 22); vol(cr, METAL, 5)
def onda_calor(cr, y0, t, a=.35):
    for j in range(6):
        y = y0 + j * 60; pts = [(x, y + 10 * math.sin(x / 70 + t * 4 + j)) for x in range(-40, W + 80, 80)]
        linea(cr, pts, 6, BLANCO, a, curva=True)
def mano_suelo(cr, x, y, e):
    with en(cr, x, y, e): elipse(cr, 0, 0, 130, 110); vol(cr, P, 9); [(caja(cr, -110 + i * 52, -200, 44, 120, 22), vol(cr, P, 7)) for i in range(4)]; caja(cr, 100, -60, 110, 46, 23); vol(cr, P, 7)

# =================== INTRO ===================
@e2
def cinco(cr, t, lt, d, q):
    c1 = q_(q, 1); iconos = [("−40°", (120, 200, 255)), ("50°", (255, 140, 40)), ("−100 M", (40, 120, 230)), ("8.849 M", (190, 200, 245)), ("0 AGUA", (255, 90, 110))]
    with vivo_camara(cr, 1.03 + .05 * ease(lt / d), 960, 560):
        capa(cr, dentro_cuerpo, (40, 120, 200)); halo(cr, 960, 450, 700, (255, 250, 220), .3)
        n = 0 if lt < c1 else 5
        if lt >= c1:
            for i in range(5):
                k = rebote((lt - q_(q, 1) - .1 - i * (d - c1 - .6) / 6) / .4)
                if k <= 0: continue
                x = 300 + i * 330; yy = 360 + 20 * math.sin(lt * 2 + i)
                with en(cr, x, yy, k, .05 * math.sin(lt + i)):
                    elipse(cr, 0, 0, 140, 140); vol(cr, iconos[i][1], 10); texto(cr, iconos[i][0], 0, 0, 60, "cuerpo", BLANCO, maxw=230, fondo=.06)
        # el rey llega volando y aterriza asustado
        k = ease(lt / 1.2); y0 = lerp(-200, 960, k) if lt < 1.2 else 960
        rey(cr, 960 + 40 * math.sin(lt * 1.3), y0, .62, "susto" if lt > 1.2 else "feliz", (0, -.6), lt, organo="susto", mi=(-180, -560), md=(180, -560), sombra_=lt > 1.0)
        if lt < 1.2: [linea(cr, [(930 + i * 30, y0 - 600 - 60), (930 + i * 30, y0 - 600 - 200)], 8, BLANCO, .6) for i in range(3)]
        else: polvo(cr, 960, 965, clamp((lt - 1.2) / .5), 1.3)
    if lt < c1: rot(cr, "5 SITIOS", lt, .5, 960, 160, 110)

@e2
def plan(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.04 + .06 * ease(lt / d), 960 if lt < c1 else 1200, 600):
        capa(cr, laboratorio, S)
        if lt < c1:
            # pizarra con el plan secreto del cuerpo
            with en(cr, 1240, 460, 1):
                caja(cr, -360, -260, 720, 440, 20); vol(cr, (40, 90, 70), 12); caja(cr, -330, -230, 660, 380, 10); plano(cr, (50, 120, 90))
                texto(cr, "PLAN SECRETO", 0, -170, 60, "cuerpo", BLANCO, fondo=.04)
                for i, s in enumerate(("1. AGUANTAR", "2. ADAPTARSE", "3. ...")):
                    k = clamp((lt - .6 - i * .8) / .4)
                    if k > 0: texto(cr, s, -60, -70 + i * 90, 54, "cuerpo", AMARILLO if i < 2 else ROJO, fondo=.04)
            corazon(cr, 1600, 700, 1.1, "chulo", lt); rey(cr, 520, 960, .78, "picaro", (.8, -.3), lt, md=(200, -500 + 20 * math.sin(lt * 5)), gd="señala", ad=-.4, organo="chulo")
        else:
            u = lt - c1
            # libro de los récords con un número que crece
            with en(cr, 1180, 640, 1, -.04):
                sombra(cr, 0, 160, 420); caja(cr, -380, -240, 760, 380, 18); vol(cr, (40, 90, 200), 10)
                for sg in (-1, 1): cr.move_to(0, -230); cr.curve_to(sg * 120, -270, sg * 260, -260, sg * 360, -230); cr.line_to(sg * 360, 120); cr.curve_to(sg * 260, 90, sg * 120, 90, 0, 130); cr.close_path(); vol(cr, (255, 240, 200), 8, som=.2)
                texto(cr, "×6", 180, -60, 160 * rebote(u / .5), "cuerpo", ROJO, fondo=.1); texto(cr, "?", -180, -60, 200, "cuerpo", AMARILLO, giro=.1 * math.sin(u * 3))
            rey(cr, 440, 960, .8, "susto" if u > .8 else "duda", (.7, -.2), lt, mi=(-170, -420), md=(170, -420), organo="susto" if u > .8 else "normal")
            if u > .8: rayos(cr, 1180, 560, (255, 240, 170), .25, 16, lt, 200)
    if lt > c1: rot(cr, "¿QUIÉN?", lt, c1 + .3, 1180, 150, 100)

# =================== 1 · −40 °C ===================
@e2
def puerta(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, (1.03 if lt < c1 else 1.18) + .04 * ease(lt / d), 960 if lt < c1 else 760, 620, .005 * math.sin(lt)):
        capa(cr, nieve, S, dx=-12 * lt)
        cerr = 1.0 if lt > 1.6 else clamp(1 - (1.6 - lt) / .4) if lt > 1.2 else .2
        puerta_casa(cr, 1380, S + 10, 1.0, cerr)
        if 1.5 < lt < 2.0: texto(cr, "¡PLAM!", 1380, 260, 110, "cuerpo", AMARILLO, giro=-.1)
        x = 760 + (60 * ease(lt / 1.2) if lt < c1 else 0)
        frio = lt > c1
        rey(cr, x + (4 * math.sin(lt * 50) if frio else 0), 960, .78, "panico" if frio else ("susto" if lt > 1.6 else "feliz"), (.8 if lt < c1 else -.2, 0), lt,
            organo="susto" if lt > 1.6 else "feliz", mi=(-110, -300), md=(120, -300), **pijama(0))
        periodico(cr, x + 150, 960 - 300 * .78, .7, .2)
        if frio:
            for i in range(12): a = i * .52; r = 12 + 4 * (i % 3); linea(cr, [(x - 70 + 140 * (i / 11), 960 - 400 + 30 * math.sin(a)), (x - 70 + 140 * (i / 11), 960 - 420 + 30 * math.sin(a))], 5, BLANCO, .9)
            gato_x = 1040
            with en(cr, gato_x, 960, .9):        # gato asustado con el pelo de punta
                sombra(cr, 0, 4, 120); elipse(cr, 0, -90, 120, 80); vol(cr, (255, 150, 40), 9)
                for i in range(14): a = TAU / 2 + i * TAU / 2 / 13; linea(cr, [(math.cos(a) * 110, -90 + math.sin(a) * 70), (math.cos(a) * 150, -90 + math.sin(a) * 100)], 12, (255, 150, 40))
                elipse(cr, 110, -150, 56, 50); vol(cr, (255, 150, 40), 8); [poli(cr, [(110 + sg * 40, -180), (110 + sg * 50, -230), (110 + sg * 10, -195)]) for sg in (-1, 1)]; plano(cr, (255, 150, 40), 6)
                ojos(cr, 116, -156, 14, "susto", (-.5, 0), lt, (255, 150, 40)); linea(cr, [(-110, -100), (-190, -200)], 22, (255, 150, 40))
        nevada(cr, lt, 50)
    if lt < c1: rot(cr, "−40 °C", lt, .4, 900, 150, 110)
    else: rot(cr, "PIEL DE GALLINA", lt, c1 + .3, 820, 150, 84)

@e2
def venas(cr, t, lt, d, q):
    c1 = q_(q, 1); k = ease(lt / max(c1, .5))
    with vivo_camara(cr, 1.03 + .05 * ease(lt / d), 960, 540):
        capa(cr, dentro_cuerpo, (60, 110, 220))
        # silueta grande de un brazo con la vena que se estrecha y un grifo que se cierra
        tubo(cr, [(120, 820), (620, 640), (1100, 560)], lerp(70, 26, k), (60, 120, 255), 10)
        tubo(cr, [(1100, 560), (1500, 470)], 110, (236, 40, 60), 10)
        for i in range(8):
            f = (lt * lerp(.8, .2, k) + i / 8) % 1; xx = lerp(1500, 120, f); yy = lerp(470, 820, f) if xx < 1100 else lerp(470, 560, (1500 - xx) / 400)
            if xx > 1100 or i % 3 == 0 or k < .5: globulo(cr, xx, yy, .45, lt + i)
        with en(cr, 640, 560, 1.0):   # grifo
            caja(cr, -40, -60, 80, 80, 12); vol(cr, METAL, 8); caja(cr, -16, -140, 32, 90, 10); vol(cr, METAL, 7)
            with en(cr, 0, -150, 1, -k * 1.6): caja(cr, -90, -20, 180, 40, 20); vol(cr, ROJO, 8)
        if lt > c1:
            corazon(cr, 1500, 470, 1.4, "chulo", lt); halo(cr, 1500, 470, 300, (255, 180, 120), .4)
            mano_suelo(cr, 250, 950, .7)
        rey(cr, 1700, 1010, .62, "duda" if lt < c1 else "susto", (-.8, -.3), lt, mi=(-170, -380), md=(150, -300), gi="señala", ai=TAU / 2 + .2, sombra_=False)
    rot(cr, "MANOS BLANCAS" if lt > c1 else "GRIFO CERRADO", lt, .3 if lt < c1 else c1 + .3, 900, 150, 86)

@e2
def tiritar(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.05 + .05 * ease(lt / d), 960, 600, .006 * math.sin(lt * 40)):
        capa(cr, nieve, S, blur=3)
        m = 8 * math.sin(lt * 55)
        rey(cr, 760 + m, 960, .8, "panico", (.5, -.3), lt, organo="agotado", mi=(-60 + m, -330), md=(60 - m, -320), incl=.02 * math.sin(lt * 50), **pijama(0))
        tiembla(cr, 760, 560, 260, -.9, -.2, 4); tiembla(cr, 760, 560, 260, TAU / 2 + .2, TAU / 2 + .9, 4)
        # músculos-pila que se gastan y dan calor
        for i in range(3):
            x = 1240 + i * 180; yy = 520 + 14 * math.sin(lt * 30 + i)
            with en(cr, x, yy, .9):
                caja(cr, -60, -120, 120, 240, 30); vol(cr, (255, 100, 110), 9); caja(cr, -24, -150, 48, 36, 10); vol(cr, METAL, 6)
                lvl = clamp(1 - lt / d * (1 + i * .3)); caja(cr, -40, 100 - 200 * lvl, 80, 200 * lvl, 16); plano(cr, AMARILLO, 0, .8)
                ojos(cr, 0, -40, 16, "agotado", (0, 0), lt, (255, 100, 110))
            halo(cr, x, yy - 160, 90, (255, 160, 60), .5); [linea(cr, [(x - 20 + j * 20, yy - 170), (x - 10 + j * 20, yy - 230)], 6, NARANJA, .7, curva=True) for j in range(3)]
        if lt > c1: termometro(cr, 300, 900, 1.0, .62, ROJO, "normal", lt); texto(cr, "32°", 300, 440, 80, "cuerpo", AMARILLO)
        nevada(cr, lt, 40, s=9)
    rot(cr, "TIRITAS", lt, .4, 1000, 150, 100)

@e2
def torpe(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    with vivo_camara(cr, 1.04 + .06 * ease(lt / d), 960 if lt < c2 else 1100, 600):
        capa(cr, nieve, S, dx=10 * lt)
        if lt < c1:   # deja de tiritar: el termómetro baja
            termometro(cr, 1350, 930, 1.1, lerp(.62, .45, ease(lt / c1)), (90, 160, 255), "susto", lt)
            rey(cr, 760, 960, .8, "duda", (.6, 0), lt, organo="agotado", mi=(-120, -280), md=(120, -280), **pijama(0))
            if lt > .6: texto(cr, "¿?", 760, 260, 100, "cuerpo", AMARILLO, giro=.1 * math.sin(lt * 3))
        elif lt < c2:  # torpe: intenta meter la llave en la cerradura y se le cae
            u = lt - c1
            puerta_casa(cr, 1300, S + 10, 1.0, 1.0)
            rey(cr, 900 + 10 * math.sin(u * 3), 960, .8, "agotado", (.5, .2), lt, organo="agotado", incl=.12 * math.sin(u * 2.5), md=(170, -320), gd="agarra", **pijama(0))
            ky = 960 - 320 * .8 + (min(1, max(0, u - 1.2)) ** 2) * 320 * .8
            with en(cr, 900 + 140, ky, .8, u * 4 if u > 1.2 else 0): elipse(cr, 0, 0, 22, 22); vol(cr, AMARILLO, 5); caja(cr, 0, -6, 60, 12, 4); vol(cr, AMARILLO, 4)
            [copo(cr, 900 + 60 * math.cos(u * 2 + i * 2), 300 + 30 * math.sin(u * 2 + i * 2), 14) for i in range(3)]
        else:          # el corazón, lento y frágil
            u = lt - c2
            capa(cr, dentro_cuerpo, (70, 110, 210), blur=4)
            b = 1 + .04 * max(0, math.sin(u * 2.2)) ** 8
            with en(cr, 960, 520, b): corazon(cr, 0, 0, 3.2, "agotado", u * .4, (0, 0), (200, 60, 110))
            [cubo_hielo(cr, 960 + 380 * math.cos(u * .5 + i * 2.1), 520 + 260 * math.sin(u * .5 + i * 2.1), .7, u + i, "picaro") for i in range(3)]
            if u > 1.5: texto(cr, "¡CUIDADO!", 960, 900, 90, "cuerpo", AMARILLO, giro=-.04)
    if lt < c1: rot(cr, "YA NO TIRITAS", lt, .3, 960, 150, 90)
    elif lt > c2: rot(cr, "28 °C", lt, c2 + .3, 960, 150, 110)

@e2
def hilliard(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    with vivo_camara(cr, 1.03 + .05 * ease(lt / d), 960, 600):
        capa(cr, nieve, S, dx=-40 * lt, blur=2)
        if lt < c1:
            with en(cr, 960, 520, 1.0):   # postal: Minnesota, 1980
                caja(cr, -420, -260, 840, 460, 16); vol(cr, BLANCO, 10); caja(cr, -380, -220, 760, 300, 8); plano(cr, (90, 130, 220))
                suave(cr, [(-380, 80), (-200, -60), (-60, 10), (100, -100), (380, 40), (380, 80)]); plano(cr, (240, 246, 255))
                texto(cr, "MINNESOTA · 1980", 0, 150, 66, "cuerpo", ROJO, fondo=.05)
            rey(cr, 300, 960, .7, "normal", (.8, -.2), lt, md=(160, -460), gd="señala", ad=-.5, **pijama(0))
        else:
            u = lt - c1
            coche_mini(cr, 360, S + 120, 1.0, u, (240, 90, 110), -.3)     # en la cuneta
            if lt < c2:
                x = 700 + u * 120
                persona(cr, x, 960, .78, "agotado", (.8, .2), lt, peinado="largo", pelo=(120, 70, 40), ropa=(150, 90, 200), **paso(u * 6))
            else:
                persona(cr, 1330, 930, .78, "agotado", (0, .3), lt, peinado="largo", pelo=(120, 70, 40), ropa=(150, 90, 200), incl=1.3, cad=(0, -60), pi=(-160, -20), pd=(-60, -10), mi=(260, -40), md=(300, -80))
            puerta_casa(cr, 1700, S + 10, .7, 1.0, (40, 170, 190))
            [polvo(cr, 600 + i * 260, 965, (u * .8 + i * .3) % 1, .8, (240, 246, 255)) for i in range(4)]
        nevada(cr, lt, 70, 120)
    if lt > c1: rot(cr, "3 KM A −30 °C", lt, c1 + .3, 960, 150, 90)

@e2
def tabla(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    if lt < c1:
        with vivo_camara(cr, 1.05 + .06 * ease(lt / c1), 960, 620):
            capa(cr, nieve, S, blur=2)
            puerta_casa(cr, 1550, S + 10, .7, .3, (40, 170, 190))
            persona(cr, 1200, 960, .8, "susto", (-.8, .3), lt, peinado="corto", pelo=(70, 50, 40), ropa=(200, 60, 50), barba=True, mi=(-200, -260), md=(-60, -380), gi="abierta", gd="abierta")
            with en(cr, 640, 900, 1.0, 0):   # Jean, rígida como una tabla, cubierta de escarcha
                persona(cr, 0, 0, .78, "agotado", (0, 0), lt, peinado="largo", pelo=(150, 160, 200), ropa=(170, 170, 230), piel=(210, 220, 250), incl=1.57, cad=(0, -60), pi=(-400, -40), pd=(-400, -10), mi=(250, -60), md=(250, -20), sombra_=True)
                burbujas(cr, 330, -110, lt, 4, .6)
            [copo(cr, 640 + 300 * math.cos(i * 1.7), 760 + 60 * math.sin(i * 2.3), 10) for i in range(8)]
        rot(cr, "DURA COMO UNA TABLA", lt, .4, 860, 150, 80)
    elif lt < c2:
        u = lt - c1
        with vivo_camara(cr, 1.04 + .05 * ease(u / (c2 - c1)), 960, 600):
            capa(cr, hospital, S)
            with en(cr, 960, 850, 1.0): caja(cr, -420, -60, 840, 70, 20); vol(cr, BLANCO, 9); [caja(cr, q, 0, 20, 120, 6) for q in (-380, 360)]; plano(cr, METAL, 6)
            persona(cr, 900, 800, .7, "agotado" if u < 1.6 else "feliz", (0, -1), lt, peinado="largo", pelo=(120, 70, 40), ropa=(255, 200, 220), incl=1.5, cad=(0, -60), pi=(-380, -40), pd=(-380, -10), mi=(240, -60), md=(240, -10), sombra_=False)
            persona(cr, 1450, 960, .82, "duda" if u < 1.6 else "susto", (-.8, 0), lt, peinado="calvo", pelo=(90, 60, 40), ropa=(60, 200, 170), gafas=True, md=(-60, -420), gd="señala", ad=TAU / 2 + .6)
            if u > 1.6: texto(cr, "¡HOLA!", 760, 470, 90, "cuerpo", AMARILLO, giro=-.08)
            reloj_(cr, 420, 330, 110, u * 4)
        rot(cr, "12:00", lt, c1 + .3, 960, 150, 110)
    else:
        u = lt - c2
        with vivo_camara(cr, 1.08 + .04 * math.sin(u), 960, 640):
            capa(cr, hospital, S, blur=2)
            persona(cr, 760, 960, .8, "feliz", (.6, 0), lt, peinado="largo", pelo=(120, 70, 40), ropa=(150, 90, 200), **paso(u * 6))
            for i in range(5): elipse(cr, 1200 + i * 70, 880 - (i % 2) * 20, 30, 28); vol(cr, (255, 200, 170), 6); elipse(cr, 1200 + i * 70, 868 - (i % 2) * 20, 18, 12); plano(cr, (255, 240, 230), 0, .9)
            flecha(cr, 1500, 560, 1360, 820, .3, 40, AMARILLO, clamp((u - .3) / .4))
            rey(cr, 1680, 960, .7, "feliz", (-.8, 0), lt, mi=(-170, -440), md=(170, -440), organo="feliz")
        rot(cr, "SOLO AMPOLLAS", lt, c2 + .3, 960, 150, 96)

@e2
def hiberna(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    if lt < c2:
        with vivo_camara(cr, 1.04 + .05 * ease(lt / d), 960, 560):
            capa(cr, dentro_cuerpo, (70, 120, 220))
            sp = .2 if lt < c1 else .2
            corazon(cr, 700, 520, 2.4, "agotado", lt * sp, (0, 0), (210, 70, 120))
            with en(cr, 700, 260, 1): [texto(cr, "z", 120 + i * 60, -i * 60 - 40 * ((lt * .5 + i * .3) % 1), 60 + i * 20, "cuerpo", BLANCO, fondo=.04) for i in range(3)]
            with en(cr, 1350, 560, 1.0):   # gorro de dormir y oso
                elipse(cr, 0, 0, 220, 200); vol(cr, (160, 100, 60), 10); [elipse(cr, sg * 150, -170, 60, 60) for sg in (-1, 1)]; vol(cr, (160, 100, 60), 8)
                ojos(cr, 0, -20, 26, "agotado", (0, 0), lt, (160, 100, 60)); elipse(cr, 0, 60, 70, 50); vol(cr, (220, 170, 120), 7); boca(cr, 0, 80, 24, "agotado", lt)
            rey(cr, 1760, 1010, .5, "agotado", (-.8, -.3), lt, organo="agotado", sombra_=False)
            if lt > c1:
                with en(cr, 960, 790, 1.0):
                    caja(cr, -620, -80, 1240, 150, 30); vol(cr, BLANCO, 10)
                    texto(cr, "NADIE ESTÁ MUERTO HASTA QUE ESTÁ", 0, -20, 52, "cuerpo", INK, fondo=.02); texto(cr, "CALIENTE Y MUERTO", 0, 42, 60, "cuerpo", ROJO, fondo=.03)
        rot(cr, "HIBERNACIÓN", lt, .3, 960, 150, 100)
    else:
        u = lt - c2
        with vivo_camara(cr, 1.05 + .08 * ease(u / (d - c2)), 960, 600):
            capa(cr, cocina, S, (255, 120, 60))
            # el horno se abre y sale un fogonazo
            with en(cr, 1250, S + 20, 1.0):
                caja(cr, -260, -460, 520, 470, 24); vol(cr, (240, 240, 250), 10); caja(cr, -220, -360, 440, 300, 16); vol(cr, (50, 40, 60), 8)
                halo(cr, 0, -210, 300, (255, 120, 40), .9 * clamp(u / .6)); [linea(cr, [(-150 + i * 75, -230), (-130 + i * 75 + 30 * math.sin(u * 8 + i), -330)], 22, NARANJA, .9, curva=True) for i in range(5)]
            rey(cr, 640, 960, .8, "susto", (.8, 0), lt, organo="panico", mi=(-170, -440), md=(170, -440), incl=-.1)
            _v.gotas(cr, 600, 330, u, 3, 1.2)
        rot(cr, "TE COCINA", lt, c2 + .3, 960, 150, 110)

# =================== 2 · 50 °C ===================
@e2
def horno(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.03 + .05 * ease(lt / d), 960, 580):
        capa(cr, desierto, S, dx=-10 * lt)
        sol_cara(cr, 1500, 260, 130, lt, "chulo")
        onda_calor(cr, 300, lt, .25)
        sudor = lt > c1
        x = 700
        rey(cr, x, 960, .82, "agotado" if not sudor else "duda", (.7, -.4), lt, organo="agotado", mi=(-170, -300), md=(160, -560 + 20 * math.sin(lt * 4)), gd="abierta")
        termometro(cr, 300, 930, 1.0, .9, ROJO, "panico", lt)
        if sudor:
            for i in range(6):
                f = (lt * .8 + i / 6) % 1; gx = x - 120 + i * 48; gy = 960 - 600 * .82 + f * 300
                gota(cr, gx, gy - f * 60, .22, lt + i, "feliz")
                if f > .7: [linea(cr, [(gx - 10 + j * 10, gy - 80), (gx - 5 + j * 10, gy - 140)], 5, BLANCO, .6, curva=True) for j in range(2)]
    rot(cr, "50 °C", lt, .4, 960, 150, 120)

@e2
def vapor(cr, t, lt, d, q):
    h = ease(lt / d)
    with vivo_camara(cr, 1.04 + .05 * h, 960, 560):
        capa(cr, bano, S, (90, 170, 220))
        for i in range(18):   # niebla de humedad que llena el cuarto
            a = .12 + .3 * h; elipse(cr, (i * 160 + lt * 30) % (W + 300) - 150, 260 + 90 * (i % 4), 200, 90); plano(cr, BLANCO, 0, a)
        x = 760
        rey(cr, x, 960, .82, "agotado", (.5, -.3), lt, organo="agotado", mi=(-170, -300), md=(170, -300))
        for i in range(5):
            f = (lt * .6 + i / 5) % 1; gota(cr, x - 80 + i * 40, 960 - 420 + f * 420, .2, lt + i, "agotado")
        with en(cr, x + 10, 975, 1): elipse(cr, 0, 0, 220 * (.5 + .5 * h), 26 * (.5 + .5 * h)); vol(cr, (110, 200, 255), 6)
        with en(cr, 1400, 520, 1.0):   # higrómetro al 100 %
            elipse(cr, 0, 0, 170, 170); vol(cr, BLANCO, 10); cr.new_path(); cr.arc(0, 0, 130, TAU * .6, TAU * .9); col(cr, (90, 200, 255)); cr.set_line_width(26); cr.stroke()
            a = lerp(TAU * .62, TAU * .9, h); linea(cr, [(0, 0), (math.cos(a) * 110, math.sin(a) * 110)], 14, ROJO); elipse(cr, 0, 0, 18, 18); vol(cr, INK, 4)
            texto(cr, f"{int(lerp(40, 100, h))} %", 0, 70, 60, "cuerpo", AZUL, fondo=.04)
    rot(cr, "EL SUDOR NO SE SECA", lt, .4, 900, 150, 80)

@e2
def blagden(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.04 + .06 * ease(lt / d) + (.08 if lt > c1 else 0), 960, 600):
        capa(cr, salon, S, (190, 80, 40))
        halo(cr, 960, 500, 900, (255, 120, 40), .35 + .1 * math.sin(lt * 3))
        with en(cr, 1550, S + 10, 1.0):   # estufa de hierro al rojo
            caja(cr, -130, -360, 260, 370, 30); vol(cr, (90, 70, 80), 10); caja(cr, -90, -250, 180, 150, 16); vol(cr, (255, 120, 30), 7); halo(cr, 0, -180, 220, (255, 150, 40), .8)
            caja(cr, -30, -520, 60, 170, 8); vol(cr, (90, 70, 80), 7)
        persona(cr, 900, 960, .82, "chulo" if lt < c1 else "susto", (.6, -.2), lt, peinado="corto", pelo=(220, 220, 220), ropa=(120, 40, 60), mi=(-150, -260), md=(170, -380), gd="agarra", ad=-.6)
        termometro(cr, 900 + 190 * .82 + 40, 960 - 380 * .82, .5, .98, ROJO, "panico", lt)
        rey(cr, 380, 960, .7, "susto", (.8, -.2), lt, organo="susto", mi=(-170, -440), md=(170, -440))
        if lt > c1:
            with en(cr, 1250, 520, 1): elipse(cr, 0, 0, 120, 70); vol(cr, (255, 255, 255), 8); [linea(cr, [(-40 + i * 40, -60), (-30 + i * 40 + 10 * math.sin(lt * 6 + i), -170)], 12, BLANCO, .8, curva=True) for i in range(3)]
            texto(cr, "100 °C", 1250, 680, 60, "cuerpo", (90, 200, 255))
    rot(cr, "127 °C" if lt < c1 else "> AGUA HIRVIENDO", lt, .4 if lt < c1 else c1 + .3, 960, 150, 110 if lt < c1 else 80)
    if lt < c1: texto(cr, "LONDRES · 1775", 960, 990 - 60, 50, "cuerpo", BLANCO, fondo=.04)

@e2
def filete(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    with vivo_camara(cr, 1.05 + .06 * ease(lt / d), 960 if lt < c2 else 800, 600):
        capa(cr, salon, S, (190, 80, 40), blur=2 if lt < c2 else 0)
        if lt < c2:
            with en(cr, 960, 760, 1.0): caja(cr, -520, -40, 1040, 70, 18); vol(cr, (200, 130, 60), 10); [caja(cr, q, 20, 30, 220, 8) for q in (-480, 450)]; vol(cr, (180, 110, 50), 6)
            k = clamp(lt / max(c1, 1))
            [huevo(cr, 640 + i * 150, 690, .8, lt + i, "susto" if k > .6 else "feliz") for i in range(3)]
            filete_ = clamp((lt - c1) / max(c2 - c1, 1)) if lt > c1 else 0
            filete_p(cr, 1300, 690, 1.2, lt, filete_, "panico" if filete_ > .5 else "susto")
            reloj_(cr, 300, 350, 110, lt * 3)
            texto(cr, "20 MIN" if lt < c1 else "HECHO", 300, 520, 64, "cuerpo", AMARILLO)
        else:   # sale vivo y entiende el sudor
            u = lt - c2
            persona(cr, 700, 960, .82, "feliz", (.7, -.2), lt, peinado="corto", pelo=(220, 220, 220), ropa=(120, 40, 60), mi=(-170, -440), md=(170, -440))
            for i in range(6):
                f = (u * .9 + i / 6) % 1; gx = 640 + i * 24; gota(cr, gx, 400 + f * 200, .2, u + i, "feliz")
                linea(cr, [(gx, 380 - f * 40), (gx + 10, 300 - f * 80)], 6, BLANCO, .6 * f, curva=True)
            with en(cr, 1300, 520, 1.0):   # lámina: gota que se evapora y se lleva el calor
                caja(cr, -300, -240, 600, 440, 20); vol(cr, BLANCO, 10); gota(cr, -120, 20, .9, u, "chulo")
                flecha(cr, -60, -40, 160, -150, .3, 36, NARANJA, clamp(u / .5)); texto(cr, "CALOR", 170, 80, 60, "cuerpo", NARANJA)
    if lt < c2: rot(cr, "HUEVOS DUROS", lt, .4, 960, 150, 96)
    else: rot(cr, "SUDAR ENFRÍA", lt, c2 + .3, 960, 150, 96)

def _jovenes(cr, lt, caras, base=520, e=.5):
    cols = [(255, 120, 60), (60, 160, 255), (120, 210, 90), (200, 90, 220), (255, 200, 40), (40, 200, 190)]
    for i in range(6):
        persona(cr, base + i * 180, 900, e, caras[i % len(caras)], (0, -.2), lt + i, peinado=("corto", "largo", "rizos", "moño", "corto", "largo")[i], pelo=((90, 50, 30), (40, 30, 30), (200, 120, 50))[i % 3], ropa=cols[i], piel=(PIEL, (210, 150, 110), (150, 100, 70))[i % 3], mi=(-120, -280), md=(120, -280 + 20 * math.sin(lt * 4 + i)))

@e2
def camara(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    cam = vivo_camara
    with cam(cr, 1.03 + .05 * ease(lt / d) + (.15 if c1 < lt < c2 else 0), 960, 560 if not (c1 < lt < c2) else 500):
        capa(cr, laboratorio, S)
        with en(cr, 960, S + 20, 1.0):   # cámara climática de cristal
            caja(cr, -620, -620, 1240, 630, 30); vol(cr, (200, 230, 255), 10); caja(cr, -590, -590, 1180, 570, 20); plano(cr, (220, 245, 255), 0, .55)
            texto(cr, "CÁMARA", 0, -560, 50, "cuerpo", AZUL, fondo=.04)
        _jovenes(cr, lt, ["feliz", "normal"] if lt < c2 else ["duda", "agotado"])
        if c1 < lt < c2:
            u = lt - c1
            with en(cr, 960, 420, 1.0 + .2 * rebote(u / .5)):   # la cápsula con sensor
                caja(cr, -120, -46, 240, 92, 46); vol(cr, (255, 200, 40), 9); caja(cr, 0, -46, 120, 92, 0); cr.save(); caja(cr, -120, -46, 240, 92, 46); cr.clip(); caja(cr, 0, -50, 130, 100, 0); vol(cr, (60, 200, 190), 7); cr.restore()
                [cr.new_path() or cr.arc(140, 0, 30 + j * 26, -.6, .6) or (col(cr, ROJO, .8), cr.set_line_width(8), cr.stroke()) for j in range(3)]
        if lt > c2:
            u = lt - c2
            for i, (s, c) in enumerate((("°C", ROJO), ("%", AZUL))):
                with en(cr, 300 + i * 1320, 330, 1.0):
                    caja(cr, -110, -150, 220, 300, 20); vol(cr, (60, 60, 80), 9); flecha(cr, 0, 80, 0, -100, 0, 40, c, clamp(u / .6)); texto(cr, s, 0, 110, 50, "cuerpo", c, fondo=.04)
        rey(cr, 1790, 1000, .5, "duda", (-.8, -.4), lt, md=(-60, -420), gd="señala", ad=TAU / 2 + .5, sombra_=False)
    rot(cr, "PENSILVANIA · 2022" if lt < c1 else ("SENSOR" if lt < c2 else "+ CALOR + HUMEDAD"), lt, .3 if lt < c1 else (c1 + .3 if lt < c2 else c2 + .3), 960, 150, 80)

@e2
def treinta(cr, t, lt, d, q):
    c1 = q_(q, 1)
    cam = vivo_camara
    with cam(cr, 1.04 + .05 * ease(lt / d), 960, 560, .004 * math.sin(lt * 20)):
        capa(cr, laboratorio, S, blur=3)
        for i in range(16): elipse(cr, (i * 160 + lt * 40) % (W + 300) - 150, 220 + 80 * (i % 5), 220, 90); plano(cr, BLANCO, 0, .35)
        if lt < c1:
            _jovenes(cr, lt, ["agotado", "panico"])
            termometro(cr, 1700, 920, 1.0, .78, ROJO, "panico", lt)
        else:
            u = lt - c1
            with en(cr, 960, 520, 1.0 + .03 * math.sin(u * 6)):
                texto(cr, "31 °C", 0, -40, 260, "cuerpo", ROJO, fondo=.14)
                texto(cr, "CON EL AIRE EMPAPADO", 0, 150, 60, "cuerpo", BLANCO, fondo=.05)
            rey(cr, 300, 960, .75, "susto", (.8, -.4), lt, organo="panico", mi=(-170, -440), md=(170, -440))
            sol_cara(cr, 1650, 300, 110, u, "picaro")
            for i in range(8):
                f = (u * .7 + i / 8) % 1; gota(cr, 1450 + (i % 4) * 80, 450 + f * 450, .3, u + i, "agotado")
    if lt < c1: rot(cr, "SIN CONTROL", lt, .4, 960, 150, 100)

@e2
def golpe(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    cam = vivo_camara
    if lt < c1:
        with cam(cr, 1.05 + .05 * ease(lt / c1), 960, 560, .01 * math.sin(lt * 3)):
            capa(cr, desierto, S, blur=2)
            onda_calor(cr, 200, lt, .35)
            rey(cr, 860, 960, .82, "agotado", (math.sin(lt * 2) * .6, -.2), lt, organo="panico", incl=.15 * math.sin(lt * 1.8), mi=(-200, -200), md=(200, -220))
            for i in range(5): a = lt * 3 + i * TAU / 5; elipse(cr, 860 + 120 * math.cos(a), 300 + 30 * math.sin(a), 18, 18); vol(cr, AMARILLO, 5)
            termometro(cr, 1450, 930, 1.1, .97, ROJO, "panico", lt); texto(cr, "40 °C", 1450, 400, 90, "cuerpo", ROJO)
        rot(cr, "GOLPE DE CALOR", lt, .4, 960, 150, 96)
    elif lt < c2:
        u = lt - c1
        with cam(cr, 1.04 + .04 * ease(u / (c2 - c1)), 960, 560):
            capa(cr, desierto, S)
            # balanza: termómetro contra gota de humedad
            with en(cr, 960, 700, 1.0, -.12 * ease(u / 1.0)):
                linea(cr, [(-500, -200), (500, -200)], 30); linea(cr, [(-500, -200), (500, -200)], 16, (200, 140, 60))
                termometro(cr, -430, -220, .5, .9, ROJO, "duda", u); gota(cr, 430, -300, 1.0, u, "picaro")
            caja(cr, 930, 500, 60, 320, 10); vol(cr, (200, 140, 60), 8); poli(cr, [(880, S + 20), (1040, S + 20), (960, 780)]); vol(cr, (200, 140, 60), 8)
            rey(cr, 340, 960, .75, "duda", (.8, -.3), lt, md=(170, -460), gd="señala", ad=-.3)
        rot(cr, "EL AGUA DEL AIRE", lt, c1 + .3, 960, 150, 90)
    else:
        u = lt - c2
        with cam(cr, 1.04 + .1 * ease(u / (d - c2)), 960, 700):
            capa(cr, fondo_marino, .2)
            for i in range(5): onda = 40 * math.sin(u * 2 + i); linea(cr, [(-40, 200 + i * 6 + onda), (W + 40, 200 + i * 6 - onda)], 10, BLANCO, .4)
            rey(cr, 960, 1000 + 40 * math.sin(u * 2), .75, "susto", (0, -.8), lt, organo="susto", sombra_=False, mi=(-200, -560), md=(200, -560))
            burbujas(cr, 960, 400, u, 6)
            flecha(cr, 1500, 200, 1150, 420, -.3, 40, AMARILLO, clamp(u / .5))
        rot(cr, "TODA ENCIMA", lt, c2 + .3, 960, 150, 100)

# =================== 3 · 100 m bajo el mar ===================
@e2
def bajada(cr, t, lt, d, q):
    c1 = q_(q, 1); k = ease(lt / d)
    with vivo_camara(cr, 1.04, 960, 540):
        capa(cr, fondo_marino, round(.2 + .6 * k, 1), dy=0)
        # regla de profundidad que sube a medida que bajas
        off = -lt * 140
        for i in range(12):
            y = 200 + i * 220 + off % 220 - 220; m = int((i - 1) * 10 + (lt * 140 // 220) * 10)
            linea(cr, [(1700, y), (1800, y)], 10, BLANCO, .8); texto(cr, f"{max(m, 0)} M", 1640, y, 40, "cuerpo", BLANCO, fondo=.03)
        buzo(cr, 900, 980 + 20 * math.sin(lt * 2), .66, lt, "normal" if lt < c1 else "duda", mira=(0, .6), mi=(-120, -560 + 40 * math.sin(lt * 3)), md=(120, -560 + 40 * math.sin(lt * 3 + 1)), incl=.04 * math.sin(lt))
        burbujas(cr, 920, 500, lt, 5)
        if lt > c1:
            for i in range(int(clamp((lt - c1) / (d - c1)) * 10) + 1):
                with en(cr, 300 + (i % 2) * 160, 160 + i * 75, .5): caja(cr, -90, -30, 180, 60, 14); vol(cr, (150, 160, 200), 7); texto(cr, "1 ATM", 0, 0, 40, "cuerpo", BLANCO, fondo=.03)
    rot(cr, "UNA BOCANADA" if lt < c1 else "×11 PRESIÓN", lt, .4 if lt < c1 else q_(q, 1) + .3, 960, 150, 96)

@e2
def coche(cr, t, lt, d, q):
    k = rebote((lt - .6) / .6)
    with vivo_camara(cr, 1.05 + .06 * ease(lt / d), 960, 600, .006 * math.sin(lt * 25) * (lt > 1.2)):
        capa(cr, fondo_marino, .8)
        with en(cr, 960, 900, 1.0):
            elipse(cr, 0, 40, 440, 90); vol(cr, (220, 200, 180), 8)
        mano_suelo(cr, 960, 960, 1.6)
        if k > 0: coche_mini(cr, 960, lerp(-200, 800, min(k, 1)) if lt < 1.2 else 800 - 10 * k, 1.3, lt, (255, 200, 40))
        if lt > 1.2: rayos(cr, 960, 820, BLANCO, .3, 14, lt, 200); texto(cr, "¡CRAC!", 1500, 500, 100, "cuerpo", AMARILLO, giro=.1)
        rey(cr, 360, 1000, .62, "susto" if lt > 1.2 else "duda", (.8, .2), lt, sombra_=False, organo="susto", mi=(-170, -380), md=(170, -380))
        burbujas(cr, 360, 500, lt, 4)
    rot(cr, "+1.000 KG", lt, .4, 960, 150, 110)

@e2
def pulmon(cr, t, lt, d, q):
    c1 = q_(q, 1); k = ease(clamp((lt - .3) / max(c1 + 1.5, 1)))
    with vivo_camara(cr, 1.04 + .05 * ease(lt / d), 960, 560):
        capa(cr, dentro_cuerpo, (40, 100, 210))
        sq = lerp(1.0, .45, k)
        pulmones(cr, 760, 560, 1.4, lt, sq, "normal" if k < .5 else "panico")
        for i in range(8): a = i * TAU / 8 + lt; flecha(cr, 760 + math.cos(a) * 520, 560 + math.sin(a) * 380, 760 + math.cos(a) * 340, 560 + math.sin(a) * 250, 0, 30, (90, 200, 255), .8)
        if lt > c1:
            u = lt - c1
            with en(cr, 1450, 620, 1.0):
                # 6 litros → botellita de medio litro
                caja(cr, -230, -280, 200, 300, 30); vol(cr, (190, 230, 255), 9); texto(cr, "6 L", -130, -130, 70, "cuerpo", AZUL, fondo=.04)
                flecha(cr, -10, -130, 90, -130, 0, 34, AMARILLO, clamp(u / .4))
                k2 = rebote((u - .3) / .4)
                if k2 > 0:
                    with en(cr, 180, -60, k2): caja(cr, -40, -140, 80, 160, 20); vol(cr, (150, 220, 255), 7); caja(cr, -20, -176, 40, 40, 8); vol(cr, AZUL, 5); texto(cr, "½ L", 0, -60, 40, "cuerpo", AZUL, fondo=.03)
        rey(cr, 1750, 1040, .5, "susto", (-.8, -.3), lt, sombra_=False, mi=(-170, -440), md=(170, -440))
    rot(cr, "GLOBOS APLASTADOS" if lt < c1 else "½ LITRO", lt, .3 if lt < c1 else c1 + .3, 900, 150, 86)

@e2
def reflejo(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.04 + .06 * ease(lt / d), 960, 560):
        if lt < c1:
            capa(cr, fondo_marino, .5)
            buzo(cr, 760, 1000 + 20 * math.sin(lt * 2), .66, lt, "picaro", mira=(.6, 0), mi=(-120, -560), md=(160, -420), gd="señala", ad=0)
            with en(cr, 1350, 520, 1.0 * rebote(lt / .5)):
                caja(cr, -300, -170, 600, 340, 40); vol(cr, (255, 200, 40), 10); texto(cr, "MODO", 0, -60, 80, "cuerpo", INK, fondo=.03); texto(cr, "BUCEO", 0, 50, 110, "cuerpo", ROJO, fondo=.06)
            burbujas(cr, 780, 380, lt, 4)
        else:
            u = lt - c1
            capa(cr, dentro_cuerpo, (40, 90, 200))
            b = 1 + .08 * max(0, math.sin(u * 2.0)) ** 10
            with en(cr, 700, 540, b): corazon(cr, 0, 0, 2.8, "agotado", u * .3)
            with en(cr, 1350, 520, 1.0):   # monitor de latidos: de 70 a 25
                caja(cr, -330, -220, 660, 440, 30); vol(cr, (60, 60, 90), 10); caja(cr, -290, -180, 580, 260, 14); plano(cr, (20, 30, 40))
                pts = []
                for i in range(60):
                    x = -280 + i * 9.5; ph = (i * .1 + u * .8) % 1.6
                    pts.append((x, -50 - (120 if ph < .06 else 0)))
                linea(cr, pts, 8, (90, 255, 140))
                bpm = int(lerp(70, 25, ease(u / 2.5))); texto(cr, f"{bpm} LPM", 0, 150, 70, "cuerpo", (90, 255, 140), fondo=.04)
    rot(cr, "REFLEJO DE BUCEO" if lt < c1 else "20–30 LATIDOS", lt, .3 if lt < c1 else c1 + .3, 900, 150, 86)

@e2
def bazo(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.04 + .05 * ease(lt / d), 960, 560):
        capa(cr, dentro_cuerpo, (60, 80, 200))
        if lt < c1:
            k = .5 + .5 * math.sin(lt * 3); bazo_(cr, 900, 560, 1.6, lt, k, "agotado" if k > .7 else "normal")
            # dos manos que lo exprimen
            for sg in (-1, 1): mano(cr, 900 + sg * (300 - 60 * k), 560, 0 if sg < 0 else TAU / 2, "agarra", P, 2.2, 1 if sg < 0 else -1)
        else:
            u = lt - c1
            pulmones(cr, 960, 600, 1.1, lt, .55, "susto")
            for i in range(12):
                f = (u * .6 + i / 12) % 1; a = i * 2.4
                globulo(cr, lerp(100 + (i % 4) * 80, 960 + math.cos(a) * 120, ease(f)), lerp(1000, 600 + math.sin(a) * 120, ease(f)), .5, u + i)
            flecha(cr, 360, 980, 760, 700, -.3, 50, AMARILLO, clamp(u / .5))
        rey(cr, 1700, 1040, .5, "susto" if lt > c1 else "feliz", (-.8, -.3), lt, sombra_=False, mi=(-170, -440), md=(170, -440))
    rot(cr, "EL BAZO SE EXPRIME" if lt < c1 else "SANGRE AL PECHO", lt, .3 if lt < c1 else c1 + .3, 900, 150, 86)

@e2
def record(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.03 + .04 * ease(lt / d), 960, 540):
        capa(cr, fondo_marino, .7)
        # cuerda vertical con dos marcas: 100 m (1976) y 214 m (2007)
        linea(cr, [(960, -40), (960, H + 40)], 12, (255, 220, 120))
        prof = lerp(0, 1, ease(lt / d))
        for m, yy, nombre, cc in ((100, 360, "MAYOL · 1976", (60, 160, 255)), (214, 820, "NITSCH · 2007", (255, 90, 110))):
            if (m == 100) or lt > c1:
                with en(cr, 960, yy, 1.0): caja(cr, -120, -40, 240, 80, 20); vol(cr, cc, 8); texto(cr, f"{m} M", 0, 0, 52, "cuerpo", BLANCO, fondo=.04)
                texto(cr, nombre, 960 + (420 if m == 100 else -420), yy, 54, "cuerpo", BLANCO, fondo=.04)
        yb = lerp(200, 330, ease(lt / max(c1, 1))) if lt < c1 else lerp(330, 790, ease((lt - c1) / max(d - c1, 1)))
        persona(cr, 900, yb + 560 * .55, .55, "chulo", (.6, .8), lt, peinado="corto", pelo=(40, 30, 30), ropa=(20, 40, 90), sombra_=False, incl=3.14, mi=(-60, 120), md=(60, 120))
        burbujas(cr, 900, yb, lt, 4, .7)
        rey(cr, 1650, 1040, .55, "susto", (-.8, -.3), lt, sombra_=False, mi=(-170, -440), md=(170, -440))
    rot(cr, "A PULMÓN", lt, .3, 560, 150, 90)

@e2
def subida(cr, t, lt, d, q):
    c1, c2, c3 = q_(q, 1), q_(q, 2), q_(q, 3)
    if lt < c2:
        k = ease(clamp(lt / max(c2, 1)))
        with vivo_camara(cr, 1.04 + .04 * k, 960, 560):
            capa(cr, fondo_marino, round(.7 - .5 * k, 1))
            yb = lerp(1000, 640, k)
            buzo(cr, 900, yb + 60, .5, lt, "normal" if lt < c1 else ("agotado" if k < .8 else "panico"), mira=(0, -.8), mi=(-140, -560), md=(140, -560), sombra_=False)
            linea(cr, [(-40, 230), (W + 40, 230)], 16, (170, 230, 255), .8)
            with en(cr, 1450, 560, 1.0):   # dos marcas: la zona de peligro en los últimos 10 m
                caja(cr, -80, -330, 160, 660, 30); vol(cr, (60, 60, 90), 9); caja(cr, -60, -310, 120, 120, 16); plano(cr, ROJO, 0, .9); texto(cr, "10 M", 0, -250, 44, "cuerpo", BLANCO, fondo=.03)
                elipse(cr, 0, lerp(280, -250, k), 34, 34); vol(cr, AMARILLO, 6)
            if lt > c1: pulmones(cr, 420, 640, .7, lt, lerp(.5, 1.0, k), "agotado")
        rot(cr, "EL PELIGRO: ARRIBA" if lt < c1 else "ÚLTIMOS 10 M", lt, .3 if lt < c1 else c1 + .3, 960, 150, 90)
    elif lt < c3:
        u = lt - c2
        with vivo_camara(cr, 1.05 + .04 * ease(u / max(c3 - c2, 1)), 960, 600):
            capa(cr, fondo_marino, .2)
            linea(cr, [(-40, 200), (W + 40, 200)], 16, (170, 230, 255), .8)
            buzo(cr, 800, 900, .55, lt, "agotado", mira=(0, -.8), mi=(-140, -560), md=(140, -560), sombra_=False)
            for i, x in enumerate((1250, 1550)):
                persona(cr, x, 860 + 20 * math.sin(lt * 2 + i), .5, "normal", (-.8, 0), lt, peinado="corto", ropa=(255, 120, 40), sombra_=False, mi=(-170, -300), md=(-200, -200))
                burbujas(cr, x, 500, lt + i, 3, .6)
        rot(cr, "SEGURIDAD", lt, c2 + .3, 960, 150, 100)
    else:
        u = lt - c3
        with vivo_camara(cr, 1.05 + .08 * ease(u / max(d - c3, 1)), 960, 560):
            capa(cr, _vf.cumbre, S, blur=3)
            rey(cr, 960, 960, .8, "duda", (0, -.5), lt, organo="normal", mi=(-200, -560), md=(200, -560))
            flecha(cr, 1400, 760, 1400, 220, 0, 50, AMARILLO, clamp(u / .5))
            [texto(cr, "↑", 400 + i * 80, 600 - ((u * 200 + i * 80) % 400), 70, "cuerpo", BLANCO, fondo=.03) for i in range(3)]
        rot(cr, "TE FALTA", lt, c3 + .3, 960, 150, 110)

# =================== 4 · Everest ===================
@e2
def cumbre(cr, t, lt, d, q):
    c1 = q_(q, 1)
    cam = vivo_camara
    with cam(cr, 1.03 + .05 * ease(lt / d), 960, 600):
        capa(cr, _vf.cumbre, S, dx=-8 * lt)
        if lt < c1:   # helicóptero que lo deja caer
            hx = lerp(1500, 1000, ease(lt / 1.6)); hy = 340 + 10 * math.sin(lt * 3)
            with en(cr, hx, hy, .8):
                elipse(cr, 0, 0, 200, 110); vol(cr, ROJO, 10); elipse(cr, -60, -10, 80, 60); vol(cr, (190, 235, 255), 7); caja(cr, 150, -20, 260, 40, 20); vol(cr, ROJO, 8)
                linea(cr, [(-300 * math.cos(lt * 30), -130), (300 * math.cos(lt * 30), -130)], 14); caja(cr, -10, -130, 20, 30, 6); vol(cr, METAL, 5)
                [linea(cr, [(q, 110), (q, 150)], 10) for q in (-100, 100)]; linea(cr, [(-150, 150), (150, 150)], 12)
            ry = min(960, 900 + max(0, lt - 1.4) ** 2 * 900) if lt > 1.4 else 900
            rey(cr, hx if lt < 1.4 else 1000, ry, .7, "susto" if lt > 1.4 else "feliz", (0, .5), lt, organo="susto", mi=(-180, -520), md=(180, -520), sombra_=ry >= 960)
            if ry >= 960: polvo(cr, 1000, 965, clamp((lt - 2.0) / .5), 1.2, BLANCO)
        else:
            u = lt - c1
            rey(cr, 860, 960, .82, "agotado", (.6, -.2), lt, organo="agotado", mi=(-170, -300), md=(140, -280), incl=.05 * math.sin(lt * 4))
            # tres bocanadas: solo una tiene oxígeno
            for i in range(3):
                k = rebote((u - .3 - i * .3) / .4)
                if k <= 0: continue
                with en(cr, 1250 + i * 190, 420, k):
                    elipse(cr, 0, 0, 80, 80); vol(cr, (120, 200, 255) if i == 0 else (230, 236, 250), 8)
                    texto(cr, "O2" if i == 0 else "·", 0, 0, 56, "cuerpo", BLANCO if i == 0 else (180, 190, 210), fondo=.04)
            texto(cr, "1/3", 1440, 600, 120, "cuerpo", AMARILLO)
    rot(cr, "8.849 M" if lt < c1 else "1/3 DE OXÍGENO", lt, .4 if lt < c1 else c1 + .3, 480, 150, 100)

@e2
def globo(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    y = lerp(1000, 840, ease(lt / d))
    with vivo_camara(cr, 1.03 + .05 * ease(lt / d), 960, 540):
        capa(cr, carretera, 760 + int(200 * ease(lt / d) // 40) * 40, blur=2 if lt > c2 else 0)
        nubes_y = lerp(1200, 500, ease(lt / d))
        [nube(cr, (200 + i * 420 + lt * 30) % (W + 400) - 200, nubes_y + 60 * (i % 2), 1.4) for i in range(6)]
        caras = ("feliz", "feliz", "chulo") if lt < c2 else ("agotado", "agotado", "duda")
        globo_zenith(cr, 1100, y, .72, lt, 3, caras)
        if c1 < lt:
            for i in range(3): bolsa_o2(cr, 1100 - 200 - i * 30, y - 20 + i * 50, .45, 1.0 if lt < c2 else .5, lt + i)
        rey(cr, 360, 1000, .62, "feliz" if lt < c2 else "susto", (.8, -.6), lt, sombra_=False, mi=(-170, -460), md=(170, -460))
        if lt < c1: texto(cr, "PARÍS · 1875", 1500, 900, 60, "cuerpo", BLANCO, fondo=.04)
    rot(cr, "ZÉNITH" if lt < c1 else ("1 HORA DE OXÍGENO" if lt < c2 else "8.000 M"), lt, .4 if lt < c1 else (c1 + .3 if lt < c2 else c2 + .3), 480, 150, 100)

@e2
def traicion(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.05 + .05 * ease(lt / d), 960, 520, .02 * math.sin(lt * .8)):
        capa(cr, espacio, (30, 40, 120), (70, 110, 220), (170, 210, 255), blur=2)
        [nube(cr, (200 + i * 420 + lt * 20) % (W + 400) - 200, 960 + 40 * (i % 2), 1.6) for i in range(6)]
        caras = ("feliz", "picaro", "feliz") if lt < c1 else ("agotado", "agotado", "agotado")
        globo_zenith(cr, 960, 1000, .78, lt * (.3 if lt > c1 else 1), 3, caras)
        if lt < c1:
            [texto(cr, s, 960 + 520 * math.cos(lt * .6 + i * 2.1), 500 + 260 * math.sin(lt * .6 + i * 2.1), 56, "cuerpo", BLANCO, giro=.1 * math.sin(lt + i), fondo=.04) for i, s in enumerate(("LENTO", "TORPE", "¿Y QUÉ?"))]
        else:
            u = lt - c1; [texto(cr, "z", 1200 + i * 60, 400 - i * 60 - 40 * ((u * .6 + i * .3) % 1), 60 + i * 20, "cuerpo", BLANCO, fondo=.04) for i in range(3)]
            halo(cr, 960, 540, 900, (20, 10, 60), .5 * clamp(u / .6))
    rot(cr, "NO DUELE" if lt < c1 else "SE DESMAYAN", lt, .4 if lt < c1 else c1 + .3, 460, 150, 100)

@e2
def tissandier(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.04 + .05 * ease(lt / d), 960, 560):
        if lt < c1:
            capa(cr, carretera, 760)
            yy = lerp(640, 860, ease(lt / max(c1, 1)))
            globo_zenith(cr, 1050, yy, .6, lt, 3, ("agotado", "susto", "agotado"))
            persona(cr, 400, 960, .7, "susto", (.8, -.5), lt, peinado="corto", ropa=(90, 140, 60), gorro="casco", cg=(160, 100, 50), mi=(-160, -440), md=(170, -460))
            [linea(cr, [(1000 + i * 40, yy - 1000), (1000 + i * 40, yy - 1150)], 8, BLANCO, .6) for i in range(-1, 2)]
            rot(cr, "BAJA", lt, .4, 760, 150, 110)
        else:
            u = lt - c1
            capa(cr, carretera, 760, blur=3)
            with en(cr, 960, 620, 1.0):   # dos retratos en marco con lazo negro y Tissandier con una oreja vendada
                for i, (nm, pelo) in enumerate((("SIVEL", (60, 40, 30)), ("CROCÉ-SPINELLI", (150, 90, 50)))):
                    x = -380 + i * 360
                    caja(cr, x - 140, -260, 280, 340, 16); vol(cr, (200, 150, 70), 9); caja(cr, x - 110, -230, 220, 230, 8); plano(cr, (240, 230, 210))
                    with en(cr, x, -60, .3): persona(cr, 0, 160, 1, "normal", (0, 0), 0, pelo=pelo, bigote=True, ropa=(60, 60, 110), sombra_=False)
                    texto(cr, nm, x, 40, 34 if i else 44, "cuerpo", INK, fondo=.02, maxw=240); poli(cr, [(x + 60, -260), (x + 140, -260), (x + 140, -180)]); plano(cr, INK)
                persona(cr, 400, 320, .75, "agotado", (-.6, 0), u, peinado="corto", pelo=(90, 60, 40), bigote=True, ropa=(60, 60, 110), mi=(-120, -560), md=(120, -260))
                with en(cr, 400 - 70, 320 - 560 * .75 - 10, .75): elipse(cr, 0, 0, 40, 50); vol(cr, BLANCO, 7)
            rot(cr, "SOLO UNO VIVE", lt, c1 + .3, 960, 150, 96)

@e2
def aclimata(cr, t, lt, d, q):
    c1, c2, c3 = q_(q, 1), q_(q, 2), q_(q, 3)
    if lt < c2:
        with vivo_camara(cr, 1.03 + .05 * ease(lt / max(c2, 1)), 960, 560):
            capa(cr, _vf.cumbre, S)
            # escalera de campamentos: sube poco a poco
            for i in range(4):
                x = 300 + i * 420; y = 860 - i * 140
                with en(cr, x, y, .7): poli(cr, [(-140, 0), (0, -170), (140, 0)]); vol(cr, (255, 140, 40) if i % 2 else (40, 170, 190), 9); poli(cr, [(-30, 0), (0, -60), (30, 0)]); plano(cr, INK)
                texto(cr, f"SEMANA {i + 1}", x, y + 50, 40, "cuerpo", BLANCO, fondo=.03)
            f = ease(clamp(lt / max(c2, 1)))
            seg = min(3, int(f * 3.999)); fr = f * 3.999 - seg
            rx = lerp(300 + seg * 420, 300 + min(seg + 1, 3) * 420, ease(fr)) if seg < 3 else 1560; ry = lerp(860 - seg * 140, 860 - min(seg + 1, 3) * 140, ease(fr)) - 80
            rey(cr, rx, ry + 40, .5, "feliz" if lt < c1 else "chulo", (.8, -.2), lt, organo="feliz", **paso(lt * 7))
            if lt > c1:
                for i in range(6): globulo(cr, rx - 150 + i * 60, ry - 400 - 30 * math.sin(lt * 3 + i), .45, lt + i)
        rot(cr, "POCO A POCO" if lt < c1 else "+ GLÓBULOS ROJOS", lt, .3 if lt < c1 else c1 + .3, 760, 150, 90)
    elif lt < c3:
        u = lt - c2
        with vivo_camara(cr, 1.04 + .05 * ease(u / max(c3 - c2, 1)), 960, 600):
            capa(cr, _vf.cumbre, S, blur=2)
            # dos reyes: el que sube despacio (bien) y el que llega en helicóptero (mal)
            rey(cr, 600, 960, .72, "chulo", (.8, 0), lt, organo="chulo", mi=(-170, -440), md=(170, -440))
            rey(cr, 1350, 960, .72, "agotado", (-.8, .3), lt, organo="agotado", incl=.1 * math.sin(lt * 2))
            reloj_(cr, 1350, 260, 90, u * 20, c=ROJO); texto(cr, "PRISA", 1350, 420, 60, "cuerpo", ROJO)
            with en(cr, 600, 260, 1): [poli(cr, [(-60 + i * 40, 60), (-40 + i * 40, 20), (-20 + i * 40, 60)]) for i in range(3)]; plano(cr, (255, 140, 40), 5); texto(cr, "SEMANAS", 0, 140, 50, "cuerpo", (40, 200, 190), fondo=.03)
        rot(cr, "LO QUE MATA: LA PRISA", lt, c2 + .3, 960, 150, 84)
    else:
        u = lt - c3
        with vivo_camara(cr, 1.04 + .06 * ease(u / max(d - c3, 1)), 960, 560):
            capa(cr, _vf.celda, S, blur=3)
            rey(cr, 960, 960, .8, "duda", (0, -.3), lt, mi=(-200, -300), md=(200, -300))
            with en(cr, 1450, 700, 1.0 * rebote(u / .5)): caja(cr, -80, -120, 160, 240, 30); vol(cr, (190, 230, 255), 8); caja(cr, -66, 40, 132, 66, 20); plano(cr, (190, 230, 255)); linea(cr, [(-120, 120), (120, -120)], 22, ROJO)
        rot(cr, "SIN AGUA", lt, c3 + .3, 960, 150, 110)

# =================== 5 · tres días sin agua ===================
@e2
def celda(cr, t, lt, d, q):
    with vivo_camara(cr, 1.03 + .05 * ease(lt / d), 960, 560):
        capa(cr, _vf.celda, S)
        catre(cr, 1350, S + 120, 1.0)
        rey(cr, 760, 960, .8, "normal" if lt < 1.5 else "duda", (.6, -.2), lt, mi=(-170, -300), md=(180, -460), gd="abierta")
        for i in range(3):
            k = rebote((lt - .5 - i * .5) / .4)
            if k > 0: calendario(cr, 300, 380, .7 * k, i + 1, lt + i, (40, 170, 190) if i < 2 else ROJO)
        vaso_y = 960
        with en(cr, 1100, vaso_y, .8): caja(cr, -60, -180, 120, 180, 14); vol(cr, (210, 240, 255), 8); ojos(cr, 0, -100, 16, "susto", (-.6, 0), lt, (210, 240, 255))
        reja(cr, -40, 380, -40, H + 40, 4)
    rot(cr, "3 DÍAS", lt, .4, 960, 150, 120)

@e2
def sed(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    with vivo_camara(cr, 1.04 + .05 * ease(lt / d), 960, 560):
        capa(cr, dentro_cuerpo, (200, 90, 60))
        if lt < c1:
            # riñones ahorradores y un vaso de pis que se oscurece
            for sg in (-1, 1):
                with en(cr, 760 + sg * 220, 560, 1.2): elipse(cr, 0, 0, 120, 170); vol(cr, (200, 70, 90), 9); elipse(cr, -sg * 70, 0, 40, 60); plano(cr, (255, 180, 170)); ojos(cr, 0, -30, 20, "picaro", (0, 0), lt, (200, 70, 90)); boca(cr, 0, 20, 18, "picaro", lt)
            k = ease(lt / max(c1, 1))
            with en(cr, 1450, 820, 1.0): caja(cr, -80, -220, 160, 220, 18); vol(cr, (220, 240, 255), 8); caja(cr, -70, -150, 140, 140, 14); plano(cr, mez((255, 240, 120), (220, 140, 40), k))
            with en(cr, 300, 520, 1.0): elipse(cr, 0, 0, 120, 120); vol(cr, (255, 200, 40), 9); texto(cr, "−2 %", 0, 0, 64, "cuerpo", INK, fondo=.03)
        elif lt < c2:
            u = lt - c1
            # la sangre como miel: un tubo por el que los glóbulos van despacio y el corazón acelera
            tubo(cr, [(-40, 760), (700, 700), (1300, 760), (1960, 700)], 160, (200, 40, 70), 10)
            for i in range(10):
                f = (u * .12 + i / 10) % 1; globulo(cr, lerp(-40, 1960, f), lerp(760, 700, math.sin(f * 3)), .6, u + i, "agotado")
            b = 1 + .12 * abs(math.sin(u * 9))
            with en(cr, 960, 360, b): corazon(cr, 0, 0, 1.8, "panico", u * 2)
            tiembla(cr, 960, 360, 180, -.9, -.2, 3); tiembla(cr, 960, 360, 180, TAU / 2 + .2, TAU / 2 + .9, 3)
        else:
            u = lt - c2
            capa(cr, dormitorio, S, False, (180, 90, 60), blur=2)
            rey(cr, 760, 960, .8, "agotado" if u < 2 else "panico", (.5, .2), lt, organo="agotado", incl=.06 * math.sin(lt * 2), mi=(-200, -200), md=(200, -220))
            with en(cr, 760, 960 - 610 * .8, 1): [elipse(cr, 120 * math.cos(lt * 2 + i * 2.1), 30 * math.sin(lt * 2 + i * 2.1), 22, 22) or vol(cr, AMARILLO, 5) for i in range(3)]
            for i, (s, c) in enumerate((("5 %", (255, 200, 40)), ("7 %", ROJO))):
                k = rebote((u - .3 - i * 1.6) / .4)
                if k > 0:
                    with en(cr, 1300 + i * 320, 520, k): elipse(cr, 0, 0, 130, 130); vol(cr, c, 10); texto(cr, s, 0, 0, 72, "cuerpo", INK if i == 0 else BLANCO, fondo=.03)
    rot(cr, "SED" if lt < c1 else ("SANGRE ESPESA" if lt < c2 else "SALES Y RIÑONES"), lt, .3 if lt < c1 else (c1 + .3 if lt < c2 else c2 + .3), 960, 150, 96)

@e2
def reloj(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.04 + .05 * ease(lt / d), 960, 560):
        if lt < c1:
            capa(cr, desierto, S)
            # pantalla partida: al sol y sudando contra tumbado a la sombra
            cr.rectangle(W / 2, 0, W / 2, H); plano(cr, (40, 120, 200), 0, .35)
            linea(cr, [(W / 2, -20), (W / 2, H + 20)], 16, BLANCO)
            rey(cr, 480, 960, .7, "agotado", (.6, -.4), lt, organo="agotado", **paso(lt * 8))
            for i in range(4):
                f = (lt * 1.2 + i / 4) % 1; gota(cr, 420 + i * 40, 520 + f * 400, .2, lt + i, "agotado")
            with en(cr, 1440, 990, 1): caja(cr, -320, -60, 640, 60, 20); vol(cr, (255, 120, 150), 8)
            with en(cr, 1440, 300, 1): poli(cr, [(-360, 120), (0, -60), (360, 120)]); vol(cr, (255, 90, 110), 9); linea(cr, [(0, 120), (0, 700)], 18, BLANCO)
            rey(cr, 1440, 940, .62, "feliz", (0, -1), lt, incl=1.45, cad=(0, -60), pi=(-380, -30), pd=(-380, 0), mi=(240, -40), md=(260, -10), sombra_=False)
            reloj_(cr, 480, 220, 70, lt * 12, c=ROJO); reloj_(cr, 1440, 160, 60, lt * 2, c=(40, 200, 190))
        else:
            u = lt - c1
            capa(cr, laboratorio, S, blur=2)
            with en(cr, 960, 560, 1.0):   # una «ley» de piedra que se resquebraja en una media
                caja(cr, -380, -280, 760, 520, 40); vol(cr, (190, 180, 200), 10)
                texto(cr, "REGLA DE", 0, -150, 70, "cuerpo", INK, fondo=.03); texto(cr, "3 DÍAS", 0, -30, 130, "cuerpo", ROJO, fondo=.06)
                if u > .6: grietas(cr, 0, 0, 380, 9, 3, clamp((u - .6) / .6))
                if u > 1.2: texto(cr, "≈ MEDIA", 0, 150, 90, "cuerpo", AMARILLO, giro=-.05)
            rey(cr, 300, 960, .72, "picaro", (.8, -.3), lt, md=(170, -460), gd="señala", ad=-.3)
    rot(cr, "DEPENDE DEL CALOR" if lt < c1 else "NO ES UNA LEY", lt, .3 if lt < c1 else c1 + .3, 960, 150, 90)

@e2
def andreas(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    if lt < c1:
        with vivo_camara(cr, 1.05 + .05 * ease(lt / max(c1, 1)), 960, 560):
            capa(cr, dentro_cuerpo, (120, 60, 200))
            rey(cr, 960, 960, .82, "picaro", (0, -.2), lt, mi=(-200, -560), md=(200, -560), organo="chulo")
            rayos(cr, 960, 400, (255, 240, 170), .3, 16, lt, 200)
        rot(cr, "LA PROMESA", lt, .2, 960, 150, 110)
    elif lt < c2:
        u = lt - c1
        with vivo_camara(cr, 1.04 + .05 * ease(u / max(c2 - c1, 1)), 960, 600):
            capa(cr, carretera, S, dx=-20 * u)
            coche_mini(cr, 900, S + 140, 1.1, u, (240, 200, 40), -.12 * ease(u / 2))
            if u > 1.2: rayos(cr, 1150, 820, BLANCO, .25, 12, u, 100); texto(cr, "¡CATAPLÁN!", 1200, 420, 80, "cuerpo", AMARILLO, giro=.1)
            persona(cr, 1600, 960, .75, "susto", (-.8, 0), lt, peinado="rizos", pelo=(70, 50, 40), ropa=(60, 120, 200), mi=(-170, -440), md=(170, -440))
            texto(cr, "AUSTRIA · 1979", 500, 960, 54, "cuerpo", BLANCO, fondo=.04)
        rot(cr, "ANDREAS, 18 AÑOS", lt, c1 + .3, 960, 150, 90)
    else:
        u = lt - c2
        with vivo_camara(cr, 1.04 + .05 * ease(u / max(d - c2, 1)), 960, 560):
            capa(cr, _vf.celda, S)
            persona(cr, 700, 960, .78, "duda", (.8, 0), lt, peinado="rizos", pelo=(70, 50, 40), ropa=(60, 120, 200), mi=(-170, -300), md=(170, -300))
            reja(cr, 1000, 1500, -40, H + 40, 6)
            for i in range(3):   # tres policías que se señalan entre sí
                x = 1600 + i * 120 - 120; g = ((-1, 1, -1)[i])
                persona(cr, x + 60, 980, .55, "duda", (g * .8, 0), lt + i, gorro="policia", ropa=(36, 60, 150), md=(g * 200, -380), gd="señala", ad=0 if g > 0 else TAU / 2, flip=False)
        rot(cr, "«YA LO HA SOLTADO OTRO»", lt, c2 + .3, 960, 150, 76)

@e2
def olvido(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vivo_camara(cr, 1.04 + .05 * ease(lt / d), 960, 560, .004 * math.sin(lt * 7) * (lt < c1)):
        capa(cr, _vf.celda, S)
        reja(cr, 1180, 1700, -40, H + 40, 6)
        if lt < c1:
            persona(cr, 900, 960, .78, "panico", (.6, -.4), lt, peinado="rizos", pelo=(70, 50, 40), ropa=(60, 120, 200), mi=(-200, -560), md=(260, -420), gd="abierta")
            for i in range(3): r = 140 + ((lt * 200 + i * 90) % 280); cr.new_path(); cr.arc(980, 420, r, -.6, .6); col(cr, BLANCO, max(0, 1 - r / 420)); cr.set_line_width(10); cr.stroke()
            texto(cr, "¡EH!", 1050, 300, 90, "cuerpo", AMARILLO, giro=.1)
            with en(cr, 1500, 220, 1): texto(cr, "SÓTANO", 0, 0, 50, "cuerpo", BLANCO, fondo=.04)
        else:
            u = lt - c1
            persona(cr, 900, 960, .78, "agotado", (0, .4), lt, peinado="rizos", pelo=(70, 50, 40), ropa=(60, 120, 200), ancho=.7, incl=.08 * math.sin(lt), mi=(-120, -240), md=(120, -240))
            n = 1 + int(17 * ease(u / max(d - c1 - .5, 1)))
            calendario(cr, 380, 400, .8, n, lt, ROJO)
            with en(cr, 1500, 420, 1): caja(cr, -150, -80, 300, 160, 20); vol(cr, (255, 200, 40), 9); texto(cr, "−24 KG", 0, 0, 70, "cuerpo", INK, fondo=.03)
    rot(cr, "NADIE VUELVE" if lt < c1 else "18 DÍAS", lt, .3 if lt < c1 else c1 + .3, 960, 150, 100)

@e2
def gotas(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    if lt < c1:
        with vivo_camara(cr, 1.06 + .08 * ease(lt / max(c1, 1)), 1100, 500):
            capa(cr, _vf.celda, S)
            for i in range(10):
                x = 900 + (i % 5) * 160; y = 260 + (i // 5) * 180 + ((lt * 30 + i * 13) % 40)
                gota(cr, x, y, .28, lt + i, "feliz" if i % 2 else "picaro")
                halo(cr, x, y, 60, (200, 240, 255), .3)
            persona(cr, 640, 960, .78, "duda", (.8, -.6), lt, peinado="rizos", pelo=(70, 50, 40), ropa=(60, 120, 200), md=(260, -560), gd="señala", ad=-.8, mi=(-150, -260))
        rot(cr, "AGUA DE LAS PAREDES", lt, .3, 900, 150, 86)
    elif lt < c2:
        u = lt - c1
        with vivo_camara(cr, 1.04 + .05 * ease(u / max(c2 - c1, 1)), 960, 560):
            capa(cr, salon, S, (40, 60, 160))
            with en(cr, 960, 560, 1.0):   # libro de récords dorado
                caja(cr, -380, -280, 760, 520, 30); vol(cr, (255, 200, 40), 12); caja(cr, -340, -240, 680, 440, 20); vol(cr, (40, 60, 160), 8)
                texto(cr, "RÉCORD", 0, -130, 90, "cuerpo", AMARILLO, fondo=.05); texto(cr, "18 DÍAS", 0, 10, 140, "cuerpo", BLANCO, fondo=.08)
                texto(cr, "= 6 × 3", 0, 140, 80, "cuerpo", AMARILLO, fondo=.04)
            rey(cr, 300, 960, .72, "susto", (.8, -.3), lt, organo="susto", mi=(-170, -440), md=(170, -440))
            rayos(cr, 960, 560, (255, 240, 170), .2, 18, u, 400)
        rot(cr, "×6", lt, c1 + .3, 960, 150, 120)
    else:
        u = lt - c2
        with vivo_camara(cr, 1.04 + .06 * ease(u / max(d - c2, 1)), 960, 560):
            capa(cr, hospital, S)
            gota(cr, 1300, 480 + 20 * math.sin(u * 2), 2.0, u, "chulo")
            texto(cr, "LO SALVÓ", 1300, 800, 70, "cuerpo", AZUL, fondo=.04)
            persona(cr, 640, 960, .78, "feliz", (.8, -.2), lt, peinado="rizos", pelo=(70, 50, 40), ropa=(255, 200, 220), mi=(-170, -300), md=(170, -440))
        rot(cr, "SEMANAS PARA RECUPERARSE", lt, c2 + .3, 960, 150, 76)

# =================== CIERRE ===================
@e2
def cierre(cr, t, lt, d, q):
    c1 = q_(q, 1)
    if lt < c1:
        with vivo_camara(cr, 1.03 + .05 * ease(lt / max(c1, 1)), 960, 560):
            capa(cr, dentro_cuerpo, (40, 160, 160))
            iconos = [("−40°", (120, 200, 255)), ("50°", (255, 140, 40)), ("−100 M", (40, 120, 230)), ("8.849 M", (190, 200, 245)), ("0 AGUA", (255, 90, 110))]
            for i in range(5):
                a = lt * .5 + i * TAU / 5; x = 960 + 640 * math.cos(a); y = 590 + 250 * math.sin(a)
                with en(cr, x, y, .8): elipse(cr, 0, 0, 120, 120); vol(cr, iconos[i][1], 10); texto(cr, iconos[i][0], 0, 0, 52, "cuerpo", BLANCO, maxw=200, fondo=.06)
            reloj_(cr, 960, 470, 150, lt * 3)
            rey(cr, 960, 1000, .5, "chulo", (0, -.3), lt, organo="chulo", mi=(-170, -440), md=(170, -440), sombra_=False)
        rot(cr, "TIEMPO + SALIDA", lt, .5, 960, 150, 96)
    else:
        u = lt - c1
        with vivo_camara(cr, 1.04 + .06 * ease(u / max(d - c1, 1)), 960, 560, .01 * math.sin(u)):
            capa(cr, cielo_mar, 620, "dia")
            # balsa en mitad del océano
            with en(cr, 1000, 820 + 14 * math.sin(u * 1.5), 1.0, .04 * math.sin(u * 1.2)):
                caja(cr, -340, -40, 680, 70, 30); vol(cr, (255, 140, 40), 10); [caja(cr, -320 + i * 130, -50, 30, 90, 10) for i in range(6)]; vol(cr, (200, 110, 40), 6)
            rey(cr, 1000, 800 + 14 * math.sin(u * 1.5), .62, "susto", (.6, .4), lt, organo="panico", mi=(-170, -300), md=(200, -460), gd="abierta")
            for i in range(8): x = (i * 260 + u * 60) % (W + 200) - 100; linea(cr, [(x, 900 + (i % 3) * 50), (x + 120, 900 + (i % 3) * 50)], 10, BLANCO, .7)
            gota(cr, 1500, 420, .9, u, "picaro"); linea(cr, [(1420, 340), (1580, 500)], 18, ROJO)
        rot(cr, "EL LUNES: NAUFRAGIO", lt, c1 + .3, 900, 150, 90)
