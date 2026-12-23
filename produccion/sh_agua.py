"""Short C7 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si te pasas horas en el agua? Estilo VIVO (ESTILO.md) con el rey.
Bañera → dedos de pasa → mito de la esponja → giro: orden de los nervios → vasos que se cierran → nervio cortado (años 30) → ¿para qué? → canicas (2013) → dibujo de rueda → el estudio que no lo confirma → por dentro: sangre al pecho → riñones → ×6 → bucle a la bañera."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C7_agua"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C7_agua_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI TE PASAS HORAS EN EL AGUA?"
ACCENT = ("HORAS", "AGUA?")
ROOT = 52.0
SFX = {"dedos": "whoosh", "mito": "whoosh", "giro": "hit", "vasos": "whoosh", "cortado": "hit", "para": "whoosh", "canicas": "whoosh", "rueda": "whoosh", "duda": "hit", "dentro": "whoosh", "sangre": "whoosh", "rinon": "whoosh", "seis": "boom", "final": "whoosh"}
VIVO = True
AGUA = (90, 200, 255); ESPUMA = (250, 252, 255); PIELR = (255, 128, 108); SANGRE = (236, 40, 70); PIS = (255, 230, 110)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def q_(q, i): return q[i] if len(q) > i else 99

# ---------- piezas ----------
def pato(cr, x, y, e, t, expr="feliz", g=0.0):
    with en(cr, x, y + 8 * math.sin(t * 3), e, g + .08 * math.sin(t * 2)):
        elipse(cr, 0, 0, 90, 60); vol(cr, AMARILLO, 8); elipse(cr, 40, -70, 50, 48); vol(cr, AMARILLO, 8)
        poli(cr, [(80, -70), (124, -60), (80, -50)]); vol(cr, NARANJA, 6); ojos(cr, 50, -82, 12, expr, (1, 0), t, AMARILLO)
def banera(cr, x, y, e, t, delante=True):
    """Bañera: si delante, dibuja el frente con espuma (tapa las piernas de quien está dentro)."""
    with en(cr, x, y, e):
        if not delante:
            caja(cr, -420, -170, 840, 40, 20); vol(cr, BLANCO, 9); return
        cr.move_to(-430, -160); cr.line_to(430, -160); cr.curve_to(430, 120, 330, 180, 0, 180); cr.curve_to(-330, 180, -430, 120, -430, -160); cr.close_path(); vol(cr, BLANCO, 11)
        for i in range(-1, 2, 2): caja(cr, i * 300 - 30, 160, 60, 70, 20); vol(cr, AMARILLO, 7)
        for i in range(11): elipse(cr, -400 + i * 80, -170 + 10 * math.sin(i * 2 + t * 2), 56, 44); vol(cr, ESPUMA, 6, som=.2)
        for i in range(5): f = (t * .4 + i / 5) % 1; elipse(cr, -300 + i * 150, -220 - f * 400, 18 + 10 * (i % 2), 18 + 10 * (i % 2)); col(cr, BLANCO, .7 * (1 - f)); cr.set_line_width(5); cr.stroke()
def dedo(cr, x, y, e, k, t, g=0.0, c=PIELR):
    """Dedo gigante (apunta hacia arriba) con la yema arrugándose: k 0–1."""
    with en(cr, x, y, e, g):
        caja(cr, -90, -360, 180, 560, 90); vol(cr, c, 11)
        caja(cr, -60, -330, 120, 120, 40); vol(cr, cla(c, .55), 6, som=.15)        # uña
        for i in range(2): linea(cr, [(-60, 40 + i * 40), (60, 40 + i * 40)], 6, osc(c, .3), curva=True)
        if k > 0:
            for i in range(6):
                yy = -250 + i * 40; a = 14 * k
                linea(cr, [(-80 + j * 20, yy + a * math.sin(j * 1.3 + i)) for j in range(9)], 6 + 3 * k, osc(c, .4), curva=True)
def esponja(cr, x, y, e, t, k=0.0, expr="feliz"):
    with en(cr, x, y, e * (1 + .15 * k), .05 * math.sin(t * 2)):
        caja(cr, -170, -120, 340, 240, 40); vol(cr, AMARILLO, 10)
        for i in range(9): elipse(cr, -120 + (i % 3) * 120 + 20 * (i // 3 % 2), -70 + (i // 3) * 70, 18, 14); plano(cr, osc(AMARILLO, .25))
        ojos(cr, 0, -20, 30, expr, (0, 0), t, AMARILLO); boca(cr, 0, 50, 26, expr, t)
def cable(cr, p, k, t, c=AMARILLO):
    """Un nervio como cable con un chispazo viajando (k = dónde va)."""
    linea(cr, p, 30); linea(cr, p, 16, c)
    if 0 < k < 1:
        n = len(p) - 1; i = min(int(k * n), n - 1); f = k * n - i; x = lerp(p[i][0], p[i + 1][0], f); y = lerp(p[i][1], p[i + 1][1], f)
        halo(cr, x, y, 90, AMARILLO, .9); rayos(cr, x, y, BLANCO, .4, 8, t, 20)
def cerebro(cr, x, y, e, t, expr="picaro"):
    with en(cr, x, y, e, .04 * math.sin(t * 2)):
        suave(cr, [(-150, 0), (-140, -90), (-60, -140), (40, -140), (130, -100), (160, -10), (120, 80), (-100, 80)]); vol(cr, (255, 150, 190), 10)
        for p in ([(-100, -60), (-40, -90), (0, -50)], [(20, -110), (60, -60), (110, -70)], [(-90, 20), (-20, 0), (60, 30), (110, 10)]): linea(cr, p, 7, osc((255, 150, 190), .35), curva=True)
        ojos(cr, 0, -30, 24, expr, (.4, .3), t, (255, 150, 190)); boca(cr, 10, 34, 20, expr, t)
def carta(cr, x, y, e, g=0.0):
    with en(cr, x, y, e, g): caja(cr, -60, -40, 120, 80, 8); vol(cr, BLANCO, 6); linea(cr, [(-60, -40), (0, 6), (60, -40)], 6); elipse(cr, 0, 10, 12, 12); vol(cr, ROJO, 4)
def corte_piel(cr, k, t):
    """Corte de la piel de la yema: arriba la superficie (que se hunde en surcos), debajo vasos rojos que se estrechan con k."""
    top = 760
    cr.move_to(-100, 1500); cr.line_to(-100, top)
    for i in range(24): x = -100 + i * 55; cr.line_to(x, top + 50 * k * (1 + math.sin(i * 1.1)) * .5 + 8 * math.sin(t * 2 + i))
    cr.line_to(1180, top); cr.line_to(1180, 1500); cr.close_path(); vol(cr, (255, 170, 150), 10, som=.2)
    for j, yy in enumerate((950, 1100, 1250)):
        w = 70 * (1 - .65 * k)
        tubo(cr, [(-100, yy), (300, yy + 30 * math.sin(j)), (700, yy - 20), (1180, yy + 10)], w, SANGRE, 7)
        for i in range(4): f = (t * (.5 - .3 * k) + i / 4 + j * .3) % 1; elipse(cr, -80 + f * 1260, yy + 10 * math.sin(f * 6), w * .3, w * .22); plano(cr, cla(SANGRE, .4))
def vaso(cr, x, y, e, nivel, c=AGUA, t=0.0, cara=None):
    with en(cr, x, y, e):
        cr.move_to(-80, -220); cr.line_to(-64, 0); cr.line_to(64, 0); cr.line_to(80, -220); cr.close_path(); vol(cr, (220, 240, 255), 8, som=.1)
        if nivel > 0:
            h = 210 * clamp(nivel); cr.move_to(-62 - 16 * h / 220, -h); cr.line_to(-64, -4); cr.line_to(64, -4); cr.line_to(62 + 16 * h / 220, -h); cr.close_path(); col(cr, c, .85); cr.fill()
        if cara: ojos(cr, 0, -120, 18, cara, (0, 0), t, (220, 240, 255)); boca(cr, 0, -70, 16, cara, t)
def canica(cr, x, y, r, c, mojada=True):
    elipse(cr, x, y, r, r); vol(cr, c, 5); elipse(cr, x - r * .35, y - r * .35, r * .25, r * .2); plano(cr, BLANCO, 0, .8)
    if mojada: gotas(cr, x + r, y - r * .2, 0, 1, .4)
def cuenco(cr, x, y, e, agua=True):
    with en(cr, x, y, e):
        cr.move_to(-150, -90); cr.curve_to(-150, 60, 150, 60, 150, -90); cr.close_path(); vol(cr, (255, 120, 170) if agua else (160, 140, 255), 9)
        elipse(cr, 0, -90, 150, 30); vol(cr, AGUA if agua else cla((160, 140, 255), .3), 6, som=.1)
def neumatico(cr, x, y, r, t):
    with en(cr, x, y, 1, t * 3):
        elipse(cr, 0, 0, r, r); vol(cr, (52, 44, 72), 10)
        for i in range(16): a = TAU * i / 16; linea(cr, [(math.cos(a) * r * .86, math.sin(a) * r * .86), (math.cos(a + .12) * r, math.sin(a + .12) * r)], 14, (110, 100, 140))
        elipse(cr, 0, 0, r * .55, r * .55); vol(cr, METAL, 8); [linea(cr, [(0, 0), (math.cos(a) * r * .5, math.sin(a) * r * .5)], 8) for a in (0, TAU / 5, 2 * TAU / 5, 3 * TAU / 5, 4 * TAU / 5)]
def rinon_(cr, x, y, e, t, expr="panico", sg=1):
    with en(cr, x, y, e, 0, sg):
        cr.move_to(0, -120); cr.curve_to(110, -130, 130, 120, 10, 120); cr.curve_to(-40, 120, -60, 60, -20, 20); cr.curve_to(10, -10, -60, -60, 0, -120); cr.close_path(); vol(cr, (200, 70, 90), 9)
        ojos(cr, 40, -20, 18, expr, (0, .3), t, (200, 70, 90)); boca(cr, 46, 40, 16, expr, t)
def revista(cr, x, y, e, t, txt, c):
    with en(cr, x, y, e, .04 * math.sin(t * 2)):
        caja(cr, -130, -170, 260, 340, 12); vol(cr, BLANCO, 8); caja(cr, -130, -170, 260, 80, 12); vol(cr, c, 7)
        texto(cr, txt, 0, -10, 70, "cuerpo", INK, fondo=0, maxw=220)
        for i in range(3): linea(cr, [(-100, 60 + i * 30), (100 - 40 * (i % 2), 60 + i * 30)], 9, (180, 180, 200))
def rey_banera(cr, t, lt, expr, mira=(0, 0), x=540, **k):
    """El rey sentado en la bañera del baño (con el patito)."""
    banera(cr, x, 1330, 1.05, lt, delante=False)
    rey(cr, x, 1430, 1.0, expr, mira, lt, sombra_=False, **k)
    banera(cr, x, 1330, 1.05, lt)
    pato(cr, x + 280, 1150, .8, lt)

# ---------- escenas ----------
@e2
def pregunta(cr, t, lt, d, q):
    """Gancho: el rey ya lleva horas en la bañera y mira horrorizado sus dedos de pasa."""
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 1000):
        capa(cr, bano, 1230)
        rey_banera(cr, t, lt, "susto", (.4, -.6), mi=(-120, -560), md=(170, -600 + 10 * math.sin(lt * 6)), gi="abierta", gd="abierta", ai=-1.6, ad=-1.4)
        reloj_x, reloj_y = 860, 560
        with en(cr, reloj_x, reloj_y, .7):
            elipse(cr, 0, 0, 150, 150); vol(cr, (40, 140, 240), 12); elipse(cr, 0, 0, 120, 120); vol(cr, BLANCO, 8, som=.2)
            linea(cr, [(0, 0), (math.sin(lt * 3) * 90, -math.cos(lt * 3) * 90)], 10, ROJO); linea(cr, [(0, 0), (math.sin(lt * .3) * 60, -math.cos(lt * .3) * 60)], 14)
        for sg, xx in ((-1, 540 - 120), (1, 540 + 170)): [linea(cr, [(xx - 30, 1430 - 600 - 70 + i * 16), (xx + 30, 1430 - 600 - 66 + i * 16)], 5, osc(PIELR, .4), curva=True) for i in range(3)]

@e2
def dedos(cr, t, lt, d, q):
    k = ease((lt - .4) / 2.4)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 980):
        capa(cr, bano, 1230, (60, 170, 230))
        dedo(cr, 600, 1050, 1.1, k, lt, .1 * math.sin(lt * 2))
        for i in range(3): uva = (lerp(900, 860, k), 650 + i * 90); elipse(cr, uva[0] + 20 * (i % 2), uva[1], 46, 50); vol(cr, (130, 60, 150), 7); linea(cr, [(uva[0] - 20 + 20 * (i % 2), uva[1] - 10), (uva[0] + 10 + 20 * (i % 2), uva[1] + 20)], 5, osc((130, 60, 150), .4), curva=True)
        rey(cr, 230, 1440, .82, "duda" if k < .5 else "asco", (.8, -.4), lt, mi=(-150, -300), md=(160, -440), gd="señala", ad=-.4)
    rotulo(cr, "PASAS", 540, 300, 140, "cuerpo", .03, (lt - .6) / .3)

@e2
def mito(cr, t, lt, d, q):
    k = ease(lt / 1.8)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, cocina, 1230, (60, 190, 200))
        esponja(cr, 640, 980, 1.1, lt, k, "feliz")
        for i in range(6): f = (lt * 1.5 + i / 6) % 1; gotas(cr, 520 + i * 45, 640 + f * 200, lt, 1, .9)
        rey(cr, 250, 1420, 1.0, "duda", (.8, -.2), lt, mi=(-140, -230), md=(160, -420), gd="señala", ad=-.3)
        if lt > 1.8:
            u = clamp((lt - 1.8) / .3)
            with en(cr, 640, 980, rebote(u)): linea(cr, [(-200, -160), (200, 160)], 50); linea(cr, [(-200, -160), (200, 160)], 30, ROJO); linea(cr, [(200, -160), (-200, 160)], 50); linea(cr, [(200, -160), (-200, 160)], 30, ROJO)
    rotulo(cr, "¿ESPONJA?", 540, 300, 130, "cuerpo", -.03, (lt - .3) / .3)

@e2
def giro(cr, t, lt, d, q):
    k = clamp(lt / (d * .85))
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 980):
        capa(cr, dentro_cuerpo, (120, 60, 200))
        cerebro(cr, 300, 620, 1.1, lt)
        p = [(380, 700), (520, 820), (560, 1000), (760, 1080), (820, 1200)]
        cable(cr, p, k, lt)
        carta(cr, lerp(380, 820, k), lerp(700, 1200, k) - 60, 1.0, .2 * math.sin(lt * 6))
        dedo(cr, 820, 1500, .7, ease((lt - 1.4) / .6), lt)
        rey(cr, 230, 1450, .7, "susto", (.8, -.2), lt, mi=(-140, -230), md=(150, -380))
    rotulo(cr, "ORDEN", 540, 300, 140, "cuerpo", .03, (lt - .3) / .3)

@e2
def vasos(cr, t, lt, d, q):
    k = ease((lt - .4) / 2.4)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, dentro_cuerpo, (214, 40, 84))
        corte_piel(cr, k, lt)
        for i in range(3): flecha(cr, 160 + i * 380, 930 + i * 150, 160 + i * 380, 1010 + i * 150, 0, 34, k=ease((lt - .6 - i * .2) / .3)) if k > .1 else None
        rey(cr, 860, 750, .56, "susto" if k > .5 else "normal", (-.6, .5), lt, mi=(-140, -230), md=(140, -230))
    rotulo(cr, "SURCOS", 540, 300, 140, "cuerpo", -.03, (lt - .3) / .3)

@e2
def cortado(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, hospital, 1260)
        if lt < c1:
            with en(cr, 220, 600, .85, .05 * math.sin(lt * 2)): caja(cr, -170, -190, 340, 360, 20); vol(cr, BLANCO, 10); caja(cr, -170, -190, 340, 100, 20); vol(cr, (40, 140, 240), 9); texto(cr, "1930", 0, 40, 110, "cuerpo", INK, fondo=0)
            dedo(cr, 560, 1260, .7, 1, lt, -.1); dedo(cr, 820, 1260, .7, 0, lt, .1)
            cable(cr, [(560, 1400), (560, 1560)], -1, lt); cable(cr, [(820, 1400), (820, 1480)], -1, lt); cable(cr, [(820, 1520), (820, 1600)], -1, lt)
            k = clamp((lt - 1.0) / .3)
            if k > 0: rayos(cr, 820, 1500, AMARILLO, .3, 10, lt, 30); bocadillo(cr, "¡CLIC!", 950, 1080, 64, k, (-100, 80))
            persona(cr, 220, 1440, .78, "duda", (.8, -.3), lt, peinado="moño", pelo=(60, 40, 30), ropa=(245, 245, 255), gafas=True, mi=(-150, -240), md=(150, -330))
        else:
            u = lt - c1
            with en(cr, 640, 1300, 1.3): vaso(cr, 0, 0, 1.6, .85, AGUA, lt)
            dedo(cr, 640, 1180 + 20 * math.sin(u * 3), .5, 0, lt)
            for i in range(5): f = (u * .8 + i / 5) % 1; elipse(cr, 560 + i * 40, 1280 - f * 280, 10, 10); col(cr, BLANCO, .7 * (1 - f)); cr.set_line_width(4); cr.stroke()
            rey(cr, 230, 1440, .9, "duda", (.8, -.2), lt, mi=(-140, -260), md=(160, -300 - 100 * abs(math.sin(u * 2))))
    rotulo(cr, "NERVIO CORTADO" if lt < c1 else "NI UNA ARRUGA", 540, 300, 120, "cuerpo", .03, ((lt if lt < c1 else lt - c1) - .3) / .3, maxw=860)

@e2
def para(cr, t, lt, d, q):
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, bano, 1230, (120, 120, 240))
        rey_banera(cr, t, lt, "duda", (.5, -.6), mi=(-150, -400), md=(150, -620), gd="señala", ad=-1.6)
        for i in range(3): k = clamp((lt - .3 - i * .3) / .3); texto(cr, "?", 700 + i * 110, 700 - i * 90 - 10 * math.sin(lt * 3 + i), 120 * rebote(k), "cuerpo", AMARILLO, fondo=.1) if k > 0 else None
    rotulo(cr, "¿PARA QUÉ?", 540, 300, 130, "cuerpo", -.03, (lt - .3) / .3)

@e2
def canicas(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .05 * ease(lt / d) + (.05 if lt > c1 else 0), 540, 1000):
        capa(cr, laboratorio, 1230, (60, 180, 200))
        caja(cr, -50, 1180, 1180, 50, 14); vol(cr, MADERA, 9)
        cuenco(cr, 270, 1180, 1.0, True); cuenco(cr, 810, 1180, 1.0, False)
        cols = ((255, 90, 120), (90, 200, 255), (120, 220, 90), (255, 200, 40))
        if lt < c1:
            for i in range(4):
                f = (lt * .6 + i / 4) % 1; x = lerp(270, 810, f); y = 1060 - 260 * math.sin(f * math.pi)
                canica(cr, x, y, 30, cols[i])
            for i in range(4): canica(cr, 780 + (i % 2) * 60, 1080 - (i // 2) * 30, 28, cols[(i + 1) % 4], False)
            persona(cr, 540, 1180, .55, "feliz", (0, -.3), lt, pelo=(200, 120, 40), peinado="largo", ropa=(255, 120, 170), mi=(-160, -360 + 40 * math.sin(lt * 4)), md=(160, -360 - 40 * math.sin(lt * 4)), sombra_=False)
            with en(cr, 220, 600, .8): caja(cr, -170, -190, 340, 360, 20); vol(cr, BLANCO, 10); caja(cr, -170, -190, 340, 100, 20); vol(cr, (120, 200, 90), 9); texto(cr, "2013", 0, 40, 110, "cuerpo", INK, fondo=0)
            rey(cr, 900, 1460, .66, "feliz", (-.7, -.3), lt, mi=(-150, -260), md=(140, -260))
        else:
            u = lt - c1
            for j, (txt, c, sec) in enumerate((("MOJADAS", AGUA, 1), ("SECAS", (200, 180, 255), 0))):
                with en(cr, 270 + j * 540, 700, .8):
                    elipse(cr, 0, 0, 150, 150); vol(cr, c, 12); elipse(cr, 0, 0, 120, 120); vol(cr, BLANCO, 8, som=.2)
                    linea(cr, [(0, 0), (math.sin(u * (6 if sec else 3)) * 90, -math.cos(u * (6 if sec else 3)) * 90)], 12, ROJO)
                    texto(cr, txt, 0, 200, 54, "cuerpo", BLANCO, maxw=300)
            texto(cr, "+", 270, 1000, 120 * rebote(clamp(u / .4)), "cuerpo", (120, 220, 90)); texto(cr, "=", 810, 1000, 120 * rebote(clamp((u - 1) / .4)), "cuerpo", AMARILLO)
            rey(cr, 540, 1460, .72, "feliz" if u < 1.2 else "duda", (0, -.3), lt, mi=(-150, -420), md=(150, -420))
    rotulo(cr, "CANICAS" if lt < c1 else "MÁS RÁPIDOS", 540, 300, 130, "cuerpo", -.03, ((lt if lt < c1 else lt - c1) - .3) / .3, maxw=860)

@e2
def rueda(cr, t, lt, d, q):
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, carretera, 1180)
        cr.rectangle(-200, 1180, 1500, 200); vol(cr, (80, 80, 100), 8, som=0, brillo=False)
        elipse(cr, 540, 1260, 360, 40); vol(cr, AGUA, 5, som=.1)
        rx = lerp(200, 760, ease(lt / d)); neumatico(cr, rx, 1080, 190, lt)
        for i in range(8): f = (lt * 2 + i / 8) % 1; a = math.pi + .3 + i * .25; gotas(cr, rx + math.cos(a) * 200 * f - 60, 1240 - math.sin(a) * -260 * f - 200 * f, lt, 1, 1.0)
        dedo(cr, 870, 900, .5, 1, lt, .3)
        rey(cr, 180, 1460, .7, "picaro", (.8, -.3), lt, mi=(-150, -260), md=(150, -440), gd="señala", ad=-.3)
    rotulo(cr, "DIBUJO", 540, 300, 140, "cuerpo", .03, (lt - .3) / .3)

@e2
def duda(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, laboratorio, 1230, (150, 120, 240))
        if lt < c1:
            g = np.random.default_rng(4)
            n = int(clamp(lt / 2.2) * 40)
            for i in range(n):
                x = 110 + (i % 10) * 95; y = 1000 + (i // 10) * 110
                persona(cr, x, y, .2, "duda" if lt > 2.5 else "normal", (0, 0), lt + i, pelo=tuple(int(v) for v in g.integers(20, 200, 3)), ropa=tuple(int(v) for v in g.integers(40, 255, 3)), sombra_=False)
            rey(cr, 960, 1480, .6, "susto" if lt > 2.5 else "duda", (-.6, -.4), lt, mi=(-150, -260), md=(140, -260))
            texto(cr, "40", 540, 760, 160 * rebote(clamp((lt - 1) / .4)), "cuerpo", AMARILLO)
        else:
            u = lt - c1
            with en(cr, 540, 900, 1, .12 * math.sin(u * 2)):
                linea(cr, [(-360, 0), (360, 0)], 30); linea(cr, [(-360, 0), (360, 0)], 16, METAL)
                for sg, txt, c in ((-1, "2013", (120, 200, 90)), (1, "2014", (255, 120, 90))):
                    linea(cr, [(sg * 340, 0), (sg * 340, 180)], 8); revista(cr, sg * 340, 320, .7, lt, txt, c)
            caja(cr, 520, 900, 40, 400, 10); vol(cr, MADERA, 7)
            rey(cr, 880, 1450, .7, "duda", (-.6, -.4), lt, mi=(-150, -260), md=(160, -400 + 30 * math.sin(u * 8)))
    rotulo(cr, "NINGUNA VENTAJA" if lt < c1 else "NO SE SABE", 540, 300, 120, "cuerpo", -.03, ((lt if lt < c1 else lt - c1) - .3) / .3, maxw=860)

@e2
def dentro(cr, t, lt, d, q):
    with camara(cr, 1.06 + .12 * ease(lt / d), 540, 1000):
        capa(cr, bano, 1230, (40, 80, 180))
        rey_banera(cr, t, lt, "susto", (0, .4), mi=(-150, -330), md=(150, -330), organo="susto")
        halo(cr, 540, 1430 - 300, 200, AMARILLO, .6 * abs(math.sin(lt * 4)))
    rotulo(cr, "POR DENTRO", 540, 300, 130, "cuerpo", .03, (lt - .3) / .3, maxw=800)

@e2
def sangre(cr, t, lt, d, q):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, fondo_marino, .2)
        rey(cr, 540, 1500, 1.15, "susto", (0, -.3), lt, mi=(-170, -380), md=(170, -380), organo="susto")
        cr.rectangle(-100, 1500 - 300 * 1.15, 1300, 700); col(cr, AGUA, .45); cr.fill()
        for i in range(12): linea(cr, [(-100 + i * 110, 1500 - 300 * 1.15 + 10 * math.sin(lt * 3 + i)), (-50 + i * 110, 1500 - 300 * 1.15 + 10 * math.sin(lt * 3 + i + 1))], 8, BLANCO, .8)
        for sg in (-1, 1):
            for i in range(3): flecha(cr, 540 + sg * 380, 1300 - i * 120, 540 + sg * 200, 1300 - i * 120, 0, 34, k=ease((lt - .3 - i * .2) / .3))
            for i in range(4): f = (lt * .8 + i / 4) % 1; elipse(cr, 540 + sg * 50, lerp(1460, 1500 - 600 * 1.15, f), 18, 22); vol(cr, SANGRE, 5)
    rotulo(cr, "AL PECHO", 540, 300, 140, "cuerpo", -.03, (lt - .3) / .3)

@e2
def rinon(cr, t, lt, d, q):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, dentro_cuerpo, (200, 60, 120))
        corazon(cr, 540, 640, 2.2, "susto" if lt < 1.4 else "picaro", lt)
        bocadillo(cr, "¡SOBRA!", 830, 470, 70, clamp((lt - .5) / .3), (-120, 90))
        rinon_(cr, 300, 1050, 1.1, lt, "panico", 1); rinon_(cr, 780, 1050, 1.1, lt, "panico", -1)
        vaso(cr, 540, 1400, 1.3, clamp((lt - .8) / (d - 1)), PIS, lt, "susto")
        for sg in (-1, 1):
            for i in range(3): f = (lt * 1.5 + i / 3) % 1; gotas(cr, lerp(540 + sg * 230, 540 + sg * 40, f), lerp(1120, 1150, f) + 60 * f, lt, 1, .8, PIS)
    rotulo(cr, "MÁS PIS", 540, 300, 140, "cuerpo", .03, (lt - 1.6) / .3)

@e2
def seis(cr, t, lt, d, q):
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, bano, 1230, (80, 200, 180))
        for i in range(6):
            k = clamp((lt - .4 - i * .45) / .4)
            vaso(cr, 160 + i * 152, 820, .75, k, PIS)
            if k > .9: texto(cr, str(i + 1), 160 + i * 152, 870, 56, "cuerpo", BLANCO)
        rey(cr, 540, 1490, .72, "susto" if lt < 2.6 else "panico", (0, -.6), lt, mi=(-170, -380), md=(170, -380))
    rotulo(cr, "×6", 540, 300, 170, "cuerpo", -.03, (lt - 2.8) / .3)

@e2
def final(cr, t, lt, d, q):
    with camara(cr, 1.04 + .08 * ease(lt / d), 560, 1000):
        capa(cr, bano, 1230)
        rey_banera(cr, t, lt, "picaro" if lt > 1.4 else "duda", (.9, -.2), x=440, mi=(-140, -560), md=(170, -480 + 20 * math.sin(lt * 6)), gi="abierta", ai=-1.6, gd="señala", ad=-.3)
    if lt < min(d - 1.9, 2.2): rotulo(cr, "SAL YA", 540, 300, 140, "cuerpo", .03, (lt - .5) / .3)
