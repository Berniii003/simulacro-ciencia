"""Escenas del Short B9 (BILLETE SOLO IDA): ¿sobrevivirías en la Armada Invencible?
Estilo VIVO (ESTILO.md): tique es el capitán Francisco de Cuéllar, de desastre en desastre; la tapa de la escotilla es el objeto protagonista.
Tragedia real: ningún muerto a la vista ni burla de las víctimas. Fuentes: carta de Cuéllar (Amberes, 4-10-1589, CELT, University College Cork); Spanish Armada y Spanish Armada in Ireland (Wikipedia, con Mattingly, Martin y Parker)."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B9_armada"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B9_armada_voz.json"
HOOK = "¿SOBREVIVIRÍAS EN LA ARMADA INVENCIBLE?"
ACCENT = ("ARMADA", "INVENCIBLE?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 42.0
SFX = {"fila": "whoosh", "anclas": "whoosh", "temporal": "boom", "hora": "hit", "ola": "boom", "castillo": "hit", "cuenta": "hit", "flandes": "boom", "bucle": "whoosh"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
GRIS = (54, 96, 150); VERDEM = (40, 150, 170)
def e_(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"]); return acabado(su)
    globals()["sc_" + fn.__name__.rstrip("_")] = sc; return fn

# ---------- personajes y objetos ----------
def oficial(cr, x, y, e, t, expr="enfado", mira=(0, 0), **k):
    persona(cr, x, y, e, expr, mira, t, ropa=(50, 40, 70), pelo=(120, 110, 120), barba=True, gorro="chistera", cg=(40, 34, 60), **k)
def juez_(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(120, 40, 60), pelo=(230, 226, 236), bigote=True, gorro="boina", cg=(120, 40, 60), **k)
def soldado(cr, x, y, e, t, i=0, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t + i, ropa=((210, 60, 50), (240, 180, 50), (60, 120, 190))[i % 3], pelo=((60, 36, 30), (120, 70, 40))[i % 2], barba=i % 3 == 0, gorro="casco", cg=METAL, **k)
def ingles(cr, x, y, e, t, i=0, expr="enfado", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t + i, ropa=(90, 110, 200), pelo=(200, 110, 50), bigote=i % 2 == 0, gorro="casco", cg=(120, 130, 160), **k)
def pica(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): linea(cr, [(0, 0), (0, -620)], 22); linea(cr, [(0, 0), (0, -620)], 11, MADERA); poli(cr, [(-16, -610), (0, -700), (16, -610)]); vol(cr, METAL, 6)
def pliego(cr, x, y, e=1.0, r=0.0, titulo="SENTENCIA", n=4):
    with en(cr, x, y, e, r):
        poli(cr, [(-120, -160), (120, -160), (112, 160), (-112, 160)]); vol(cr, (255, 240, 200), 8, som=.15); [(caja(cr, -136, q, 272, 34, 17), vol(cr, (240, 214, 160), 7)) for q in (-182, 148)]
        texto(cr, titulo, 0, -110, 40, "billete", ROJO, borde=0, fondo=0, maxw=210); [linea(cr, [(-86, -56 + i * 40), (86 - (i * 37) % 60, -56 + i * 40)], 9, (120, 80, 70)) for i in range(n)]
def soga(cr, x, y, t):
    g = .08 * math.sin(t * 2)
    with en(cr, x, 0, 1, g):
        for w, c in ((26, INK), (14, (226, 186, 120))): linea(cr, [(0, -100), (0, y)], w, c); elipse(cr, 0, y + 74, 52, 74); col(cr, c); cr.set_line_width(w); cr.stroke()
        caja(cr, -20, y - 60, 40, 70, 8); vol(cr, (226, 186, 120), 7)
def escotilla(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r):
        poli(cr, [(-250, -46), (250, -46), (310, 46), (-310, 46)]); vol(cr, (176, 104, 58), 11); [linea(cr, [(-200 + i * 80, -40), (-248 + i * 99, 40)], 12, (90, 48, 40)) for i in range(6)]; [linea(cr, [(-262 - q, q), (262 + q, q)], 12, (90, 48, 40)) for q in (-14, 16)]
        for sg in (-1, 1): elipse(cr, sg * 262, 4, 22, 18); vol(cr, METAL, 6)
def ancla(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r):
        for w, c in ((58, INK), (38, (110, 116, 150))):
            linea(cr, [(0, -200), (0, 150)], w, c); linea(cr, [(-90, -130), (90, -130)], w * .8, c); linea(cr, [(-150, 50), (-90, 130), (0, 160), (90, 130), (150, 50)], w, c, curva=True)
        elipse(cr, 0, -232, 38, 38); col(cr, INK); cr.set_line_width(30); cr.stroke_preserve(); col(cr, (110, 116, 150)); cr.set_line_width(14); cr.stroke()
def fuego(cr, x, y, e, t):
    with en(cr, x, y, e):
        halo(cr, 0, -90, 330, (255, 150, 40), .7)
        for i in range(7): h = 170 + 70 * math.sin(t * 11 + i * 1.7); q = -150 + i * 50; suave(cr, [(q - 48, 0), (q - 34, -h * .5), (q + 10, -h), (q + 40, -h * .45), (q + 48, 0)]); vol(cr, ((255, 90, 30), (255, 150, 30), (255, 210, 60))[i % 3], 6, som=0)
def tabla(cr, x, y, r, l=170, w=30): 
    with en(cr, x, y, 1, r): caja(cr, -l / 2, -w / 2, l, w, 6); vol(cr, (176, 104, 58), 7)
def lluvia(cr, t, n=70, a=.5):
    g = np.random.default_rng(8)
    for i in range(n): x = (g.random() * (W + 500) - t * 520) % (W + 500) - 100; y = (g.random() * H + t * 1700) % (H + 160) - 120; linea(cr, [(x, y), (x - 26, y + 90)], 5, (210, 230, 255), a)
def copos(cr, t, n=90):
    g = np.random.default_rng(9)
    for i in range(n): r = 5 + 12 * g.random(); v = 90 + 16 * r; x = (g.random() * W - t * v * .5) % (W + 80) - 40; y = (g.random() * H + t * v) % (H + 60) - 30; elipse(cr, x, y, r, r); plano(cr, BLANCO, 0, .9)
def relampago(cr, u, x=300):
    if 0 < u < .3:
        cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (230, 226, 255), 0, .45 * (1 - u / .3)); p = [(x, -20), (x - 70, 200), (x + 30, 240), (x - 60, 480), (x + 10, 500), (x - 70, 700)]; linea(cr, p, 30, INK); linea(cr, p, 16, (255, 244, 170))
def cielo_tormenta(cr, y=900):
    grad(cr, 0, y, (36, 26, 96), (84, 68, 156), (170, 130, 190)); g = np.random.default_rng(5)
    for i in range(20): nube(cr, g.uniform(-.1, 1.1) * W, g.uniform(-.02, .7) * y, g.uniform(1.2, 2.4), mez((76, 62, 140), (150, 126, 200), g.random()))
    cr.rectangle(-W, y, 3 * W, 3 * H); vol(cr, GRIS, 0, som=0, brillo=False)
def mapa(cr):
    """Mapa de pergamino: Gran Bretaña, Irlanda, y las costas de España, Francia y Flandes."""
    grad(cr, 0, H, (30, 110, 190), (60, 160, 220), (40, 130, 200)); g = np.random.default_rng(3)
    for i in range(50): x, y = g.random() * W, g.random() * H; linea(cr, [(x - 30, y), (x, y - 14), (x + 30, y)], 6, (150, 215, 245), .5, curva=True)
    T = (250, 216, 150)
    suave(cr, [(520, 480), (640, 430), (690, 500), (640, 570), (740, 620), (700, 720), (770, 830), (850, 910), (820, 1010), (700, 1050), (520, 1070), (600, 990), (560, 900), (640, 830), (600, 740), (540, 690), (560, 590)]); vol(cr, (130, 200, 100), 10)
    suave(cr, [(300, 730), (400, 690), (470, 760), (460, 880), (380, 960), (250, 960), (230, 860)]); vol(cr, (90, 190, 110), 10)
    suave(cr, [(1200, 960), (1000, 980), (880, 1090), (740, 1130), (620, 1190), (760, 1260), (740, 1400), (1200, 1420)]); vol(cr, T, 10); suave(cr, [(1200, 1400), (760, 1400), (420, 1400), (330, 1440), (340, 1700), (1200, 1800)]); vol(cr, (255, 190, 110), 10)

# ---------- escenas ----------
@e_
def horca(cr, t, lt, d):
    with camara(cr, 1.14 - .07 * ease(lt / d), 540, 1050):
        capa(cr, cielo_mar, 1010, "ocaso", dy=20 * math.sin(t * 1.5)); oleaje(cr, 1040, t, amp=12); capa(cr, cubierta, SUELO); caja(cr, -60, 560, 1200, 46, 20); vol(cr, (150, 86, 50), 9); soga(cr, 560, 800, t)
        for i in range(2): soldado(cr, 60 + i * 130, 1340, .75, t, i, "normal", (1, 0), sombra_=True)
        oficial(cr, 830, 1440, 1.15, t, "enfado", (-1, 0), mi=(-150, -390), md=(110, -250), gi="agarra"); pliego(cr, 650, 1080, .8, .06 * math.sin(t * 3))
        tique(cr, 320, 1480, 1.12, "panico", (.6, -.5), t, mi=(-30, -240), md=(40, -240), incl=-.06, cc=(4 * math.sin(t * 40), 0)); [linea(cr, [(296, 1200 + q), (356, 1206 + q)], 14, (226, 186, 120)) for q in (0, 18)]; gotas(cr, 320, 730, t, 4, 1.2)
@e_
def capitan(cr, t, lt, d):
    with camara(cr, 1.04 + .07 * ease(lt / d), 540, 1000):
        capa(cr, cielo_mar, 900, "dia"); 
        for i in range(7): nao(cr, 60 + i * 165, 900 + 60 * (i % 2) + 8 * math.sin(t * 2 + i), .34 + .06 * (i % 2), .02 * math.sin(t * 1.5 + i), t + i, ((130, 60, 60), (150, 84, 50))[i % 2])
        oleaje(cr, 1000, t, amp=16); capa(cr, cubierta, SUELO); soldado(cr, 120, 1370, .8, t, 0, "feliz", (1, 0), md=(110, -470)); soldado(cr, 960, 1370, .8, t, 4, "feliz", (-1, 0), mi=(-110, -470))
        tique(cr, 540, 1460, 1.25, "chulo", (0, 0), t, mi=(-120, -240), md=(150, -520), gd="puño", pi=(-90, 0), pd=(90, 0)); x, y = 540, 1460 - 565 * 1.25
        with en(cr, x, y - 40, 1.25): suave(cr, [(-150, 20), (-100, -50), (0, -90), (100, -50), (150, 20), (0, 0)]); vol(cr, (60, 50, 90), 9); suave(cr, [(40, -40), (120, -150 + 10 * math.sin(t * 4)), (180, -90), (90, -20)]); vol(cr, ROJO, 7)
    rotulo(cr, "1588", 540, 270, 140, "billete", -.03, (lt - .3) / .35)
@e_
def fila(cr, t, lt, d):
    k = ramp(lt, d * .4, d * .85)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 950):
        capa(cr, cielo_mar, 760, "dia"); oleaje(cr, 800, t, amp=10)
        for i in range(4): nao(cr, (i * 300 + 30 * lt) - 20, 900 + 8 * math.sin(t * 2 + i), .5, .02 * math.sin(t + i), t + i, (130, 60, 60))
        oleaje(cr, 930, t, amp=14, f=2); x, y = lerp(480, 640, k), lerp(1110, 1330, k); nao(cr, x, y, lerp(.7, .95, k), .10 * k + .04 * math.sin(t * 2), t)
        tique(cr, x - 10, y - 90 * lerp(.7, .95, k), lerp(.36, .5, k), "feliz" if k < .5 else "susto", (.5, 0), t, sombra_=False, md=(160, -480)); oleaje(cr, y + 30, t, amp=20, f=4); oleaje(cr, y + 200, t, (20, 112, 190), 24, 1, 480); oleaje(cr, y + 360, t, (18, 100, 180), 26, 3, 560)
        flecha(cr, 230, 1080, 440, 1240, -.3, 44, AMARILLO, ramp(lt, d * .5, d * .8))
    rotulo(cr, "FUERA DE LA FILA", 540, 300, 110, "billete", -.03, (lt - d * .45) / .35, maxw=940)
@e_
def juez(cr, t, lt, d):
    if lt < d * .5:
        k = ramp(lt, 1.0, 1.4)
        with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
            capa(cr, bodega_nao, SUELO, blur=2)
            juez_(cr, 740, 1450, 1.12, t, "normal" if k < .5 else "feliz", (-.8, 0), mi=(-150 - 40 * k, -400), md=(60 + 100 * k, -420), gi="agarra", gd="agarra")
            for sg in (-1, 1):
                cr.save(); ox = 590 + sg * 90 * k; cr.translate(ox, 1090); cr.rotate(sg * .35 * k); cr.rectangle(-300 if sg < 0 else 0, -300, 300, 700); cr.clip(); pliego(cr, 0, 0, .85); cr.restore()
            tique(cr, 290, 1470, 1.05, "panico" if k < .5 else "feliz", (1, 0), t, mi=(-120, -250 - 230 * k), md=(120, -250 - 230 * k))
        rotulo(cr, "SALVADO", 540, 300, 140, "billete", -.03, (lt - 1.1) / .35)
    else:
        u = lt - d * .5; L = d * .5; k = ease(u / (L * .9)); P = [(880, 1040), (900, 860), (820, 660), (760, 470), (600, 360), (400, 440), (190, 640), (130, 900), (180, 1150), (330, 1380)]
        with camara(cr, 1.04 + .05 * k, 540, 900):
            capa(cr, mapa); n = k * (len(P) - 1); i = min(int(n), len(P) - 2); f = n - i; q = P[:i + 1] + [tuple(lerp(a, b, f) for a, b in zip(P[i], P[i + 1]))]
            if len(q) > 1: cr.set_dash([30, 26]); linea(cr, q, 26); linea(cr, q, 15, AMARILLO); cr.set_dash([])
            nao(cr, q[-1][0], q[-1][1] + 20, .34, .06 * math.sin(t * 3), t, ex=-1); [texto(cr, s, a, b, z, "billete", BLANCO, fondo=.05) for s, a, b, z in (("ESCOCIA", 660, 590, 46), ("IRLANDA", 345, 840, 46), ("INGLATERRA", 690, 980, 40))]
            tique(cr, 900, 1690, .62, "susto", (-.7, -1), t, sombra_=False, mi=(-160, -430), md=(120, -260), gi="señala")
        rotulo(cr, "LA VUELTA LARGA", 540, 235, 105, "billete", .03, u / .3, maxw=940)
@e_
def anclas(cr, t, lt, d):
    k = ramp(lt, d * .5, d * .62); f = max(0, lt - d * .55); a = -.9 + 1.3 * abs(math.sin(lt * 4)) if k < 1 else .3
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000, .012 * math.sin(t * 2)):
        capa(cr, cielo_mar, 960, "noche")
        for x0, e, v in ((880, .62, 40), (420, .42, 24)): x = x0 - v * lt; nao(cr, x, 1000, e, .02 * math.sin(t), t, (70, 40, 50), -1); fuego(cr, x, 960, e * 1.3, t); fuego(cr, x + 40 * e, 700 + (.62 - e) * 500, e * .8, t + 2)
        oleaje(cr, 1050, t, (120, 70, 90), 14); capa(cr, cubierta, SUELO)
        q = [(500, 1370), (690, 1210), (880, 1060)] if k < 1 else [(500, 1370), (590, 1330 + 20 * math.sin(t * 9)), (640, 1390)]; barril(cr, 500, 1450, .7); linea(cr, q, 42, INK, 1, True); linea(cr, q, 28, (226, 186, 120), 1, True)
        ancla(cr, 880, 1290 + 900 * f * f, 1.0, .1 + f)
        tique(cr, 340, 1470, 1.12, "panico", (1, -.3), t, mi=(110, -400), md=(170, -430), gi="agarra", gd="agarra", incl=.12)
        with en(cr, 340 + 170 * 1.12, 1470 - 430 * 1.12, 1.1, a): linea(cr, [(0, 40), (0, -190)], 34); linea(cr, [(0, 40), (0, -190)], 20, MADERA); suave(cr, [(-10, -200), (90, -230), (110, -130), (-10, -140)]); vol(cr, METAL, 8)
    rotulo(cr, "SIN ANCLAS", 540, 300, 135, "billete", -.03, (lt - d * .55) / .3, maxw=900)
@e_
def temporal(cr, t, lt, d):
    k = ease(lt / d)
    with camara(cr, 1.08 + .05 * k, 540, 1000, .02 * math.sin(t * 2.3), 5 * math.sin(t * 31), 0):
        capa(cr, costa_irlanda, 1420); oleaje(cr, 1010, t * 1.4, GRIS, 30, a=.9)
        for i, (x, y, e) in enumerate(((250, 1030, .55), (850, 1050, .6))): nao(cr, x + 60 * k, y + 26 * math.sin(t * 2.6 + i), e, .16 * math.sin(t * 2.2 + i * 2), t * 2, (110, 60, 60))
        oleaje(cr, 1130, t * 1.4, GRIS, 36, 2, 420); x, y, r = 470 + 90 * k, 1280 + 34 * math.sin(t * 2.4), .18 * math.sin(t * 2 + 1)
        nao(cr, x, y, .95, r, t * 2)
        with en(cr, x, y, .95, r): tique(cr, 0, -90, .58, "panico", (.6, .4), t, sombra_=False, mi=(-190, -470), md=(190, -470))
        oleaje(cr, 1350, t * 1.4, GRIS, 40, 4, 520); lluvia(cr, t); relampago(cr, lt - d * .5)
    rotulo(cr, "IRLANDA", 540, 300, 140, "billete", -.03, (lt - .3) / .35)
@e_
def hora(cr, t, lt, d):
    k = ramp(lt, .2, 1.4); m = 60 * ease(lt / (d * .6))
    with camara(cr, 1.06 + .05 * ease(lt / d), 540, 1000, .015 * math.sin(t * 2), 6 * math.sin(t * 37) * (1 - k), 0):
        capa(cr, costa_irlanda, 1420); oleaje(cr, 1040, t * 1.3, GRIS, 26, a=.9)
        for sg in (-1, 1):                                                                # el barco partido en dos
            cr.save(); cr.translate(600 + sg * 130 * k, 1180 + 60 * k); cr.rotate(sg * -.42 * k); cr.rectangle(-900 if sg < 0 else -10, -900, 910, 1100); cr.clip(); nao(cr, 0, 0, .95, 0, t); cr.restore()
        for i in range(12): f = clamp((lt - .3 - i * .06) / 1.5); a = -2.7 + i * .2; tabla(cr, 600 + math.cos(a) * 560 * f, 1100 + math.sin(a) * 620 * f + 760 * f * f, i + t * 4 * (1 - f) + f, 110 + (i * 37) % 80) if f > 0 else None
        oleaje(cr, 1270, t * 1.3, GRIS, 32, 3); [barril(cr, 120 + i * 320 + 20 * math.sin(t + i), 1400 + 16 * math.sin(t * 2 + i), .62) for i in (0, 2)]; tique(cr, 250, 1560, .85, "panico", (.7, -.6), t, sombra_=False, mi=(-170, -440), md=(170, -450)); oleaje(cr, 1390, t * 1.3, GRIS, 30, 5, 480, .96)
        with en(cr, 860, 640, 1, .04 * math.sin(t * 9)):
            elipse(cr, 0, 0, 125, 125); vol(cr, (255, 204, 60), 11); elipse(cr, 0, 0, 98, 98); vol(cr, BLANCO, 7, som=.15); [linea(cr, [(82 * math.sin(TAU * i / 12), -82 * math.cos(TAU * i / 12)), (92 * math.sin(TAU * i / 12), -92 * math.cos(TAU * i / 12))], 7) for i in range(12)]
            q = TAU * m / 60; cr.move_to(0, 0); cr.arc(0, 0, 80, -TAU / 4, -TAU / 4 + q); cr.close_path(); plano(cr, ROJO, 0, .4); linea(cr, [(0, 0), (76 * math.sin(q), -76 * math.cos(q))], 13)
        lluvia(cr, t, 50)
    rotulo(cr, "1 HORA", 540, 300, 150, "billete", -.03, (lt - .3) / .35)
def flota(cr, t, lt, d, con_juez):
    amp = 26; y = 1240 + amp * math.sin(t * 2); r = .07 * math.sin(t * 1.7); capa(cr, cielo_tormenta, 900, dx=-20 * lt); oleaje(cr, 960, t, GRIS, 22); oleaje(cr, 1090, t, GRIS, 26, 2)
    return y, r
@e_
def escotilla_(cr, t, lt, d):
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 1080):
        y, r = flota(cr, t, lt, d, False); [tabla(cr, 120 + i * 230 + 24 * math.sin(t + i), 1110 + 18 * math.sin(t * 2 + i), .3 * math.sin(t + i), 130) for i in range(5)]
        escotilla(cr, 540, y, 1.15, r)
        with en(cr, 540, y, 1.15, r): tique(cr, 0, 0, 1, "panico", (.4 * math.sin(t * 3), .7), t, cad=(0, -120), pi=(-150, 6), pd=(150, 6), mi=(-230, -20), md=(230, -20), gi="agarra", gd="agarra", sombra_=False, rod=(-1, 1))
        oleaje(cr, 1330, t, GRIS, 30, 4, 460); gotas(cr, 540, y - 560, t, 5, 1.3); lluvia(cr, t, 40)
        oleaje(cr, 1480, t, GRIS, 30, 1, 520)
    rotulo(cr, "NO SABES NADAR", 540, 300, 115, "billete", -.03, (lt - .3) / .35, maxw=940)
@e_
def ola(cr, t, lt, d):
    k = ramp(lt, d * .4, d * .85); tapa = d * .66
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1080, 0, 6 * math.sin(t * 33) * k, 0):
        y, r = flota(cr, t, lt, d, True); y += 40 * k; escotilla(cr, 500, y, 1.3, r + .1 * k)
        with en(cr, 500, y, 1.1, r + .1 * k):
            tique(cr, -170, 0, .85, "susto" if k < .5 else "panico", (1, -.3), t, cad=(0, -130), pi=(-110, 6), pd=(110, 6), mi=(-190, -30), md=(150, -300), sombra_=False)
            if lt < tapa: juez_(cr, 170, 0, .85, t, "susto", (.8 if k > 0 else -.6, -.5), cad=(0, -130), pi=(-110, 6), pd=(110, 6), mi=(-150, -300), md=(190, -40), sombra_=False)
        x = lerp(1500, 860, k) - 260 * ramp(lt, tapa, d)                                   # la ola gigante entra por la derecha
        cr.move_to(x + 1200, 2200); cr.line_to(x + 1200, 420); cr.curve_to(x + 300, 380, x - 40, 440, x - 190, 760); cr.curve_to(x - 60, 690, x + 40, 760, x - 10, 900); cr.curve_to(x - 60, 1120, x - 160, 1260, x - 420, 1420); cr.line_to(x - 420, 2200); cr.close_path(); vol(cr, (60, 130, 190), 12, d=.05)
        for i in range(8): a = i / 7; elipse(cr, x - 190 + 330 * a + 10 * math.sin(t * 8 + i), 760 - 330 * a ** .6, 46, 40); vol(cr, (226, 244, 255), 7)
        for i in range(3): linea(cr, [(x + 120 + i * 110, 560 + i * 30), (x + 60 + i * 110, 900), (x - 60 + i * 110, 1240)], 12, (170, 220, 245), .7, curva=True)
        oleaje(cr, 1360, t, GRIS, 32, 4, 460)
        if lt > tapa:
            with en(cr, 520 - 60 * (lt - tapa), 1390 + 14 * math.sin(t * 3), .75, .1 * math.sin(t * 3)): cr.move_to(-112, 20); cr.curve_to(-150, -54, -40, -94, 40, -80); cr.curve_to(120, -70, 150, -14, 132, 22); cr.close_path(); vol(cr, (120, 40, 60), 9)
        oleaje(cr, 1450, t, GRIS, 26, 1, 520); lluvia(cr, t, 40)
def en_barril(cr, x, y, e, expr, mira, t, **k):
    """tique sin ropa: metido en un tonel con tirantes."""
    tique(cr, x, y, e, expr, mira, t, mochila=False, manga=(255, 226, 160), pant=(255, 226, 160), **k)
    with en(cr, x, y - 80 * e, e * 1.12): barril(cr, 0, 0, 1.36); [linea(cr, [(sg * 60, -250), (sg * 48, -310)], 16, (110, 62, 40)) for sg in (-1, 1)]
@e_
def camisa(cr, t, lt, d):
    k = ramp(lt, d * .45, d * .6); f = t * 11; x = 800 + 170 * max(0, lt - d * .62)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, costa_irlanda, SUELO); 
        if k < .5: tique(cr, 380, 1470, 1.1, "agotado", (0, .2), t, mi=(-130, -230), md=(130, -230), incl=.1 * math.sin(t * 2)); gotas(cr, 380, 740, t, 4, 1.1)
        else: en_barril(cr, 380, 1470, 1.1, "susto", (1, 0), t, mi=(-190, -380), md=(210, -420))
        polvo(cr, 400, 1380, k, 2.0)
        for i in range(2):
            xx = x + i * 190; persona(cr, xx, 1430 + 20 * i, .95, "picaro", (-.4 if k < 1 else .8, 0), t, ropa=((110, 90, 150), (150, 110, 70))[i], pelo=((160, 80, 40), (90, 60, 50))[i], barba=i == 1, falda=((80, 66, 120), (110, 80, 60))[i], **(paso(f + i, brazos=False) if lt > d * .62 else {}), md=(140, -520) if i else (110, -240), mi=(-120, -250) if i else (-190, -430), gi="agarra", gd="agarra")
            if k > .5:
                with en(cr, xx + (135 if i else -180), 1430 + 20 * i - (520 if i else 410), .8 if i else .72, .15 * math.sin(t * 7 + i)):
                    if i == 0: poli(cr, [(-60, 0), (60, 0), (150, 70), (110, 130), (70, 100), (76, 260), (-76, 260), (-70, 100), (-110, 130), (-150, 70)]); vol(cr, (30, 130, 96), 9); [(elipse(cr, 0, q, 8, 8), vol(cr, AMARILLO, 4)) for q in (60, 120, 180)]
                    else: [(elipse(cr, 70 * math.sin(q), 80 - 90 * math.cos(q), 18, 14), vol(cr, (255, 204, 50), 5)) for q in [TAU * j / 14 for j in range(14)]]
    rotulo(cr, "¡LADRONES!", 540, 300, 130, "billete", -.03, (lt - d * .5) / .3, maxw=900)
def helecho(cr, x, y, e=1.0, r=0.0, c=(60, 170, 80)):
    with en(cr, x, y, e, r):
        linea(cr, [(0, 0), (0, -250)], 13, osc(c, .4))
        for i in range(7): l = 84 - i * 9; [(suave(cr, [(0, -20 - i * 34), (sg * l * .5, -58 - i * 34), (sg * l, -50 - i * 34), (sg * l * .5, -22 - i * 34)]), vol(cr, c, 5)) for sg in (-1, 1)]
@e_
def helechos(cr, t, lt, d):
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, castillo_lago, SUELO, blur=4); [helecho(cr, 40 + i * 145, 1290 + 10 * (i % 2), 1.0, .08 * math.sin(t * 2 + i) + .2 * (-1) ** i) for i in range(8)]
        tique(cr, 450, 1470, 1.15, "asco" if lt > d * .5 else "duda", (.8, .1), t, mochila=False, manga=(255, 226, 160), pant=(255, 226, 160), mi=(-160, -250), md=(120, -440 + 10 * math.sin(t * 7)), gd="agarra", ad=-.9)
        [helecho(cr, 450 + q, 1330 + abs(q) * .1, 1.22, .012 * q / 4 + .05 * math.sin(t * 3 + q), ((60, 170, 80), (90, 190, 80))[i % 2]) for i, q in enumerate((-90, 90, -45, 45, 0))]
        for a, b in ((0, 0), (18, -16), (-14, -18), (4, -34)): elipse(cr, 610 + a, 960 + b + 10 * math.sin(t * 7), 17, 17); vol(cr, (90, 40, 130), 5)
        for bx, by, e in ((830, 1420, 1.0),):
            [(elipse(cr, bx + a, by + b, 80, 66), vol(cr, (50, 140, 70), 8)) for a, b in ((-90, 0), (80, 6), (0, -70), (-40, 20))]; [(elipse(cr, bx - 110 + (i * 53) % 220, by - 90 + (i * 37) % 120, 17, 17), vol(cr, (90, 40, 130), 5)) for i in range(11)]
    rotulo(cr, "MORAS Y BERROS", 540, 300, 115, "billete", .03, (lt - .3) / .35, maxw=940)
@e_
def castillo(cr, t, lt, d):
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, castillo_lago, 1000, False, 35, False)
        for j in range(4):                                                                  # los sitiadores, cabezas y picas
            for i in range(11 - j): x = -20 + i * (112 + 8 * j) + 36 * (j % 2); y = 1010 + j * 66 + 6 * abs(math.sin(t * 5 + i * 1.3 + j)); pica(cr, x + 24, y, .28 + .03 * j, .06 * math.sin(t * 3 + i)) if i % 2 else None; elipse(cr, x, y, 24 + 3 * j, 26 + 3 * j); vol(cr, PIEL, 5); cr.move_to(x - 32 - 3 * j, y - 2); cr.curve_to(x - 32, y - 52 - 4 * j, x + 32, y - 52 - 4 * j, x + 32 + 3 * j, y - 2); cr.close_path(); vol(cr, (110, 120, 170), 6)
        for i in range(4): x = (110, 300, 800, 980)[i]; soldado(cr, x, 1600, .9, t, i, ("enfado", "susto")[i % 2], (0, -.5), sombra_=False, md=(120, -430), gd="agarra"); pica(cr, x + 118, 1540, .8, .03 * math.sin(t * 4 + i))
        tique(cr, 545, 1620, 1.05, "panico" if lt < d * .5 else "enfado", (0, -.6), t, sombra_=False, mi=(-170, -470), md=(170, -500), gd="puño")
        P = (190, 180, 196)
        for i in range(-1, 6): caja(cr, i * 220 - 40, 1385, 130, 130, 6); vol(cr, P, 10)
        cr.rectangle(-W, 1460, 3 * W, 900); vol(cr, P, 11, som=.2); [(caja(cr, (i * 190 + (j % 2) * 90) - 60, 1590 + j * 90, 150, 60, 8), plano(cr, osc(P, .16), 0, .8)) for i in range(7) for j in range(4)]
    rotulo(cr, "9 CONTRA 1.800", 540, 300, 115, "billete", -.03, (lt - .5) / .35, maxw=940)
@e_
def nieve_(cr, t, lt, d):
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, castillo_lago, SUELO, True)
        for i in range(4): x = 480 + i * 170 + 90 * lt; ingles(cr, x, 1330 + 24 * (i % 2), .7, t, i, "agotado", (1, 0), **{**paso(t * 7 + i), "mi": (40, -300), "md": (-30, -290)}, cc=(4 * math.sin(t * 40 + i), 0))
        tique(cr, 290, 1480, 1.15, "feliz", (.6, 0), t, mi=(-190, -480 - 20 * math.sin(t * 8)), md=(190, -480 + 20 * math.sin(t * 8)), pi=(-70, -26 * abs(math.sin(t * 7))), pd=(70, -26 * abs(math.sin(t * 7)))); elipse(cr, 290, 748, 118, 24); vol(cr, BLANCO, 7)
        copos(cr, t)
    rotulo(cr, f"DÍA {1 + int(16 * ease(lt / (d * .5)))}", 540, 300, 150, "billete", -.03, (lt - .05) / .3)
@e_
def fuente(cr, t, lt, d):
    q = lt > d * .55
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1050):
        capa(cr, salon, SUELO, blur=2)
        tique(cr, 420, 1560, 1.2, "chulo" if not q else "picaro", (.7, .3) if not q else (.2, 0), t, sombra_=False, mi=(-170, -330), md=(190 + 14 * math.sin(t * 13), -330 + 5 * math.sin(t * 26)), gd="agarra", ad=.5)
        caja(cr, 60, 1230, 1000, 70, 14); vol(cr, MADERA, 11); [(caja(cr, a, 1290, 70, 420, 8), vol(cr, osc(MADERA, .2), 9)) for a in (110, 930)]
        poli(cr, [(560, 1225), (860, 1225), (820, 1130), (600, 1130)]); vol(cr, (255, 240, 200), 8, som=.1); [linea(cr, [(620, 1150 + i * 20), (620 + 190 * clamp(lt * 1.2 - i * .5), 1150 + i * 20)], 7, (110, 70, 80)) for i in range(4) if lt * 1.2 > i * .5]
        px, py = 420 + 216 * 1.2 + 16 * math.sin(t * 13), 1170 + 5 * math.sin(t * 26)
        with en(cr, px, py, 1, .5): suave(cr, [(0, 40), (-26, -60), (0, -230), (34, -80)]); vol(cr, BLANCO, 7); linea(cr, [(0, 50), (4, -170)], 6)
        caja(cr, 900, 1160, 70, 74, 16); vol(cr, (50, 50, 110), 8)
        bocadillo(cr, "¡ERAN 1.800!" if not q else "¿O MENOS?", 730, 640, 88, (lt - .4) / .3 if not q else (lt - d * .55) / .3, (-130, 170))
    rotulo(cr, "SOLO LO DICES TÚ", 540, 300, 105, "billete", -.03, (lt - .3) / .35, maxw=940)
@e_
def cuenta(cr, t, lt, d):
    u = lt - d * .585
    with camara(cr, 1.04 + .04 * ease(lt / d), 540, 950):
        capa(cr, costa_irlanda, SUELO, u < 0, blur=3) if u >= 0 else capa(cr, cielo_mar, 1000, "ocaso", blur=3); n = 5 if u < 0 else 24
        for i in range(n):
            k = ramp(lt, 1.3 + i * .35, 1.6 + i * .35) if u < 0 else ramp(u, .15 + i * .07, .4 + i * .07)
            if k > 0:
                x, y, e = ((190 + (i % 3) * 350 + (i // 3) * 175, 760 + (i // 3) * 270, .5) if u < 0 else (120 + (i % 6) * 168, 650 + (i // 6) * 165, .26)); nao(cr, x, y, e * rebote(k), .5 + .04 * math.sin(t * 2 + i), t + i, (120, 60, 60))
        if u < 0: oleaje(cr, 1180, t, (200, 110, 120), 18)
        tique(cr, 540, 1660, .85, "duda" if u < 0 else "panico", (0, -1), t, mi=(-160, -300 if u < 0 else -470), md=(160, -300 if u < 0 else -470), sombra_=u >= 0)
    rotulo(cr, "BATALLA: 5" if u < 0 else "IRLANDA: 24", 540, 300, 130, "billete", -.03 if u < 0 else .03, (lt - .4) / .35 if u < 0 else u / .3, maxw=920)
def molino(cr, x, y, e, t):
    with en(cr, x, y, e):
        poli(cr, [(-70, 0), (-46, -240), (46, -240), (70, 0)]); vol(cr, (240, 226, 210), 9); suave(cr, [(-62, -230), (-40, -310), (40, -310), (62, -230)]); vol(cr, (170, 70, 60), 8); caja(cr, -20, -70, 40, 74, 20); plano(cr, (110, 60, 50), 6)
        for i in range(4):
            with en(cr, 0, -260, 1, t * .9 + i * TAU / 4): linea(cr, [(0, 0), (0, -210)], 13); caja(cr, 0, -205, 50, 150, 4); vol(cr, (255, 246, 226), 6)
@e_
def flandes(cr, t, lt, d):
    k = ramp(lt, d * .48, d * .62)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000, 0, 5 * math.sin(t * 35) * k * (1 - ramp(lt, d * .7, d * .9)), 0):
        capa(cr, cielo_mar, 860, "dia"); cr.rectangle(-W, 820, 3 * W, 60); vol(cr, (110, 190, 90), 9); molino(cr, 200, 830, 1.0, t); molino(cr, 480, 830, .7, t + 1); molino(cr, 930, 830, 1.1, t + 2); oleaje(cr, 960, t, VERDEM, 14)
        if k < .5: nao(cr, 540, 1190 + 10 * math.sin(t * 2), 1.0, .03 * math.sin(t * 2), t, (70, 110, 90), cruz=False); tique(cr, 540, 1100 + 10 * math.sin(t * 2), .58, "feliz", (.5, 0), t, sombra_=False, mi=(-170, -470), md=(170, -470)); oleaje(cr, 1230, t, VERDEM, 20, 2)
        else:
            f = lt - d * .55
            for sg in (-1, 1):
                cr.save(); cr.translate(560 + sg * 200 * k, 1130 + 60 * f); cr.rotate(sg * -.5 * k); cr.rectangle(-900 if sg < 0 else -10, -900, 910, 1100); cr.clip(); nao(cr, 0, 0, .75, 0, t, (70, 110, 90), cruz=False); cr.restore()
            oleaje(cr, 1200, t, VERDEM, 22, 2); y = 1370 + 18 * math.sin(t * 2.4); tubo(cr, [(230, y), (540, y + 6), (850, y - 4)], 60, (176, 104, 58), 10)
            tique(cr, 540, y + 70, 1.0, "agotado", (0, 0), t, cad=(0, -140), pi=(-120, 30), pd=(120, 30), mi=(-170, -90), md=(170, -90), gi="agarra", gd="agarra", sombra_=False)
        oleaje(cr, 1420, t, VERDEM, 26, 4, 480)
    rotulo(cr, "OTRA VEZ", 540, 300, 140, "billete", -.03, (lt - d * .55) / .3)
@e_
def bucle(cr, t, lt, d):
    k = ramp(lt, d * .3, d * .55)
    with camara(cr, 1.04 + .08 * ease(lt / d), 540, 1050):
        capa(cr, puerto_sur, SUELO); 
        for i in range(5): soldado(cr, 110 + i * 215, 1330, .78, t, i, "normal" if k < .5 else "duda", (0, 0) if k < .5 else ((540 - 110 - i * 215) / 500, .3)); pica(cr, 190 + i * 215, 1320, .8)
        tique(cr, 540, lerp(1330, 1530, k), lerp(.78, 1.2, k), "normal" if k < .2 else "chulo", (0, 0), t, **{**(paso(t * 10, brazos=False) if 0 < k < 1 else {}), "mi": (-120, -240), "md": (140, -240 - 230 * k)})
