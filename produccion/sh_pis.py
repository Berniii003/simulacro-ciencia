"""Short C4 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si te aguantas el pis? Estilo VIVO (ESTILO.md) con el rey.
Escenas: coche → vejiga que se llena → Tycho Brahe → lo que no se sabe → rotura rarísima → el cerebro deja de escuchar → músculo cansado → bacterias → por si acaso → coche."""
import os
from vivo_fondos import *
from vivo_thumb import cerebro as CEREBRO
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C4_pis"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C4_pis_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI TE AGUANTAS EL PIS?"
ACCENT = ("AGUANTAS", "PIS?")
ROOT = 46.0
SFX = {"vejiga": "whoosh", "tycho": "whoosh", "giro": "hit", "rotura": "hit", "cerebro": "boom", "estira": "whoosh", "bacterias": "whoosh", "porsiacaso": "whoosh", "final": "hit"}
VIVO = True
VEJ = (255, 150, 176); PIS_ = (255, 222, 60); SUELO = 1230

def e2(fn):
    """Como esc() pero la escena recibe también los inicios de cada frase dentro del plano (q)."""
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def q_(q, i): return q[i] if len(q) > i else 99

# ---------- piezas ----------
def vej(cr, x, y, r, expr="normal", t=0.0, nivel=.5, mira=(0, 0), c=VEJ, sq=1.0):
    """La vejiga con cara: globo rosa con el pis dentro (nivel 0–1). sq = estirada a lo ancho."""
    with en(cr, x, y):
        cr.scale(sq, 1 / sq ** .5)
        tubo(cr, [(0, r * .8), (0, r * 1.05), (r * .05, r * 1.3)], r * .2, c, 7)
        pts = [(math.cos(a) * r * (1 + .03 * math.sin(3 * a + t * 3)), math.sin(a) * r * (.92 if math.sin(a) < 0 else 1.0)) for a in [TAU * i / 18 for i in range(18)]]
        suave(cr, pts); vol(cr, c, 10, guarda=True); cr.save(); cr.clip()
        yl = r - 2 * r * clamp(nivel); cr.move_to(-r * 1.3, yl)
        for i in range(13): cr.line_to(-r * 1.3 + i * r * 2.6 / 12, yl + r * .04 * math.sin(i * 1.3 + t * 6))
        cr.line_to(r * 1.3, r * 1.3); cr.line_to(-r * 1.3, r * 1.3); cr.close_path(); col(cr, PIS_, .62); cr.fill()
        elipse(cr, -r * .42, -r * .5, r * .2, r * .12); col(cr, BLANCO, .6); cr.fill(); cr.restore()
        suave(cr, pts); plano_borde(cr, 10)
        ojos(cr, 0, -r * .22, r * .2, expr, mira, t, c); boca(cr, 0, r * .22, r * .2, expr, t); rubor(cr, 0, -r * .02, r * .55)
def vaso(cr, x, y, e=1.0, nivel=.8):
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 80); poli(cr, [(-56, -170), (56, -170), (44, 0), (-44, 0)]); col(cr, (210, 240, 255), .55); cr.fill()
        poli(cr, [(-56 + 12 * (1 - nivel), -170 * nivel), (56 - 12 * (1 - nivel), -170 * nivel), (44, 0), (-44, 0)]); col(cr, (90, 190, 255), .75); cr.fill()
        poli(cr, [(-56, -170), (56, -170), (44, 0), (-44, 0)]); plano_borde(cr, 8); linea(cr, [(-36, -150), (-30, -30)], 8, BLANCO, .7)
def lata(cr, x, y, e=1.0, c=ROJO, g=0.0):
    with en(cr, x, y, e, g):
        sombra(cr, 0, 4, 70); caja(cr, -50, -200, 100, 200, 24); vol(cr, c, 8); caja(cr, -50, -140, 100, 60, 4); vol(cr, BLANCO, 5, som=.1)
        elipse(cr, 0, -200, 46, 12); vol(cr, METAL, 6); elipse(cr, 8, -202, 12, 4); plano(cr, INK)
def auto(cr, x, y, e, t, quien):
    """Descapotable rojo de lado; quien(cr) dibuja al conductor entre la carrocería de atrás y la de delante."""
    with en(cr, x, y, e):
        sombra(cr, 0, 10, 420); caja(cr, -380, -250, 90, 110, 30); vol(cr, (220, 40, 60), 9)
    quien(cr)
    with en(cr, x, y, e):
        cr.move_to(-400, -40); cr.curve_to(-410, -170, -360, -190, -260, -190); cr.line_to(160, -200); cr.curve_to(250, -200, 300, -150, 380, -140); cr.curve_to(440, -130, 450, -60, 430, -30); cr.line_to(-400, -30); cr.close_path(); vol(cr, (236, 44, 64), 11)
        caja(cr, -420, -60, 860, 44, 20); vol(cr, METAL, 8); elipse(cr, 410, -120, 30, 22); vol(cr, AMARILLO, 6); halo(cr, 440, -120, 120, (255, 240, 160), .4)
        linea(cr, [(150, -200), (60, -330)], 26); linea(cr, [(150, -200), (60, -330)], 12, (180, 230, 255))
        for q in (-250, 260):
            with en(cr, q, -10, 1, t * 9): elipse(cr, 0, 0, 86, 86); vol(cr, (50, 44, 70), 9); elipse(cr, 0, 0, 44, 44); vol(cr, METAL, 6); [linea(cr, [(0, 0), (math.cos(a) * 40, math.sin(a) * 40)], 7) for a in (0, TAU / 3, 2 * TAU / 3)]
def cartel(cr, x, y, e=1.0, km="40 KM"):
    with en(cr, x, y, e):
        sombra(cr, 0, 6, 120); [(caja(cr, q - 12, -520, 24, 520, 8), vol(cr, METAL, 7)) for q in (-110, 110)]
        caja(cr, -230, -700, 460, 270, 24); vol(cr, (30, 150, 90), 12); caja(cr, -210, -680, 420, 230, 18); col(cr, BLANCO); cr.set_line_width(8); cr.stroke()
        with en(cr, -130, -565, .9):                       # surtidor
            caja(cr, -50, -80, 100, 160, 14); vol(cr, BLANCO, 7); caja(cr, -30, -60, 60, 40, 8); vol(cr, (30, 150, 90), 5); linea(cr, [(50, -40), (86, -20), (80, 50)], 14, BLANCO, curva=True)
        texto(cr, km, 70, -565, 80, "cuerpo", BLANCO, fondo=.06)
def carretera_viva(cr, t, v=900):
    """Asfalto y postes que corren hacia la izquierda."""
    cr.rectangle(-W, SUELO - 20, 3 * W, 280); vol(cr, (90, 90, 120), 9, som=0, brillo=False)
    for i in range(-1, 8): x = (i * 260 - t * v) % (W + 520) - 260; caja(cr, x, SUELO + 120, 150, 22, 8); plano(cr, BLANCO)
    for i in range(-1, 5): x = (i * 420 - t * v * .8) % (W + 840) - 420; caja(cr, x, SUELO - 120, 22, 110, 6); vol(cr, BLANCO, 6); caja(cr, x, SUELO - 110, 22, 22, 4); plano(cr, ROJO)
    cr.rectangle(-W, SUELO + 260, 3 * W, 2 * H); vol(cr, (110, 200, 80), 9, som=0, brillo=False)
def conductor(lt, expr, organo, tiembla_=0.0):
    def f(cr):
        m = tiembla_ * math.sin(lt * 50); cr.save(); cr.rectangle(-W, -H, 3 * W, 1262 + H); cr.clip()      # sentado: lo de abajo queda dentro del coche
        rey(cr, 470 + m, 1490, .95, expr, (.6, .1), lt, organo=organo, mi=(120, -300 + 6 * math.sin(lt * 6)), md=(170, -330 + 6 * math.sin(lt * 6 + 1)), gi="agarra", gd="agarra", incl=.03 * math.sin(lt * 3), sombra_=False); cr.restore()
    return f
def campana(cr, x, y, e, t, k=1.0):
    with en(cr, x, y, e, .35 * math.sin(t * 26) * k):
        cr.move_to(-90, 40); cr.curve_to(-90, -110, -60, -140, 0, -140); cr.curve_to(60, -140, 90, -110, 90, 40); cr.curve_to(110, 50, 110, 70, 0, 70); cr.curve_to(-110, 70, -110, 50, -90, 40); cr.close_path(); vol(cr, AMARILLO, 10)
        elipse(cr, 0, 82, 24, 24); vol(cr, NARANJA, 7); caja(cr, -14, -176, 28, 40, 8); vol(cr, NARANJA, 6)
    if k > .1: tiembla(cr, x, y - 20 * e, 150 * e, -.9, -.2); tiembla(cr, x, y - 20 * e, 150 * e, TAU / 2 + .2, TAU / 2 + .9)
def orejeras(cr, x, y, e):
    with en(cr, x, y, e):
        cr.new_path(); cr.arc(0, -10, 150, TAU / 2 + .2, TAU - .2); col(cr, INK); cr.set_line_width(34); cr.stroke(); cr.arc(0, -10, 150, TAU / 2 + .2, TAU - .2); col(cr, ROSA); cr.set_line_width(18); cr.stroke()
        for sg in (-1, 1): elipse(cr, sg * 140, 10, 54, 64); vol(cr, (255, 90, 140), 9); [elipse(cr, sg * 140 + a, 10 + b, 18, 18) for a, b in ((-20, -26), (22, -22), (0, 6), (-22, 30), (22, 30))]; plano(cr, (255, 170, 200))
def bacteria(cr, x, y, e, t, c=(120, 220, 80), expr="feliz", flota=True, s=0):
    with en(cr, x, y + 10 * math.sin(t * 3 + s), e, .1 * math.sin(t * 2 + s)):
        if flota: elipse(cr, 0, 50, 110, 40); col(cr, INK); cr.set_line_width(44); cr.stroke(); elipse(cr, 0, 50, 110, 40); col(cr, (255, 120, 60) if s % 2 else (255, 80, 160)); cr.set_line_width(26); cr.stroke()
        for i in range(8): a = TAU * i / 8 + t; linea(cr, [(math.cos(a) * 70, math.sin(a) * 60 - 20), (math.cos(a) * 100, math.sin(a) * 86 - 20)], 9, osc(c, .3))
        suave(cr, [(math.cos(TAU * i / 10) * (72 + 8 * (i % 2)), math.sin(TAU * i / 10) * (62 + 6 * (i % 2)) - 20) for i in range(10)]); vol(cr, c, 9)
        ojos(cr, 0, -34, 20, expr, (math.sin(t + s), 0), t + s, c); boca(cr, 0, 2, 18, expr, t)
def piscina(cr, x, y, rx, ry, t):
    with en(cr, x, y):
        elipse(cr, 0, 0, rx + 40, ry + 26); vol(cr, VEJ, 12); elipse(cr, 0, 0, rx, ry); vol(cr, PIS_, 8, brillo=False)
        for i in range(10): a = TAU * i / 10 + t * .4; linea(cr, [(math.cos(a) * rx * .6, math.sin(a) * ry * .6), (math.cos(a) * rx * .6 + 50, math.sin(a) * ry * .6)], 7, BLANCO, .55)
        for sg in (-1, 1): linea(cr, [(sg * rx * .7, -ry - 140), (sg * rx * .7, -ry + 30)], 26); linea(cr, [(sg * rx * .7, -ry - 140), (sg * rx * .7, -ry + 30)], 12, METAL)
        cr.new_path(); cr.arc(0, -ry - 140, rx * .7, TAU / 2, TAU); col(cr, INK); cr.set_line_width(26); cr.stroke(); cr.arc(0, -ry - 140, rx * .7, TAU / 2, TAU); col(cr, METAL); cr.set_line_width(12); cr.stroke()
def libro(cr, x, y, e, t, k):
    with en(cr, x, y, e, -.04):
        sombra(cr, 0, 30, 380); caja(cr, -380, -260, 760, 300, 18); vol(cr, (150, 50, 50), 10)
        for sg in (-1, 1): cr.move_to(0, -250); cr.curve_to(sg * 120, -290, sg * 260, -280, sg * 360, -250); cr.line_to(sg * 360, 20); cr.curve_to(sg * 260, -10, sg * 120, -10, 0, 30); cr.close_path(); vol(cr, (255, 240, 200), 8, som=.2)
        linea(cr, [(0, -250), (0, 30)], 8, osc((255, 240, 200), .4))
        for i in range(5): linea(cr, [(40, -200 + i * 40), (300, -205 + i * 40)], 6, (180, 150, 120), .7)
        p = rebote(k); vej(cr, -180, -110, 90 * (1 + .3 * p), "panico", t, .9)
        if k > .55: rayos(cr, -180, -110, AMARILLO, .7, 14, t, 120); texto(cr, "¡PUM!", -180, -110, 110, "cuerpo", AMARILLO, giro=-.12)

# ---------- escenas ----------
@e2
def coche(cr, t, lt, d, q):
    c2 = q_(q, 1); cerca = lt > 2.6
    with camara(cr, (1.28 if cerca else 1.02) + .04 * ease(lt / d), 600 if cerca else 540, 860 if cerca else 1000, .01 * math.sin(lt * 2)):
        capa(cr, carretera, 1090, dx=-30 * lt, blur=2); carretera_viva(cr, lt)
        cartel(cr, lerp(1180, 780, ease(lt / 2.4)), SUELO - 20, .85)
        auto(cr, 520, 1440, .95, lt, conductor(lt, "agotado" if lt < c2 else "panico", "panico" if lt > c2 else "agotado", 3 if lt > c2 else 0))
        if lt > c2: gotas(cr, 470, 640, lt, 3, 1.2)
        polvo(cr, 80, 1440, (lt * 2) % 1, .8)
    if lt > 2.6: rotulo(cr, "40 KM", 540, 300, 140, "cuerpo", -.03, (lt - 2.6) / .3)

@e2
def vejiga(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    if lt < c1:                                           # 200 ml: menos que un vaso
        with camara(cr, 1.04 + .05 * ease(lt / c1), 540, 1000):
            capa(cr, dentro_cuerpo); halo(cr, 600, 760, 500, (255, 230, 160), .4)
            vej(cr, 640, 760, 170, "normal", lt, .3, (-.6, .2))
            vaso(cr, 330, 1180, 1.25, .75); rey(cr, 300, 1460, .78, "duda", (.5, -.4), lt, mi=(-140, -200), md=(150, -380 + 20 * math.sin(lt * 5)), gd="señala", ad=-.6)
        rotulo(cr, "200 ML", 540, 300, 140, "cuerpo", .03, (lt - .3) / .3)
    elif lt < c2:                                         # se estira hasta 600 ml: casi dos latas
        k = ease((lt - c1) / 2.6)
        with camara(cr, 1.1 - .06 * k, 540, 900):
            capa(cr, dentro_cuerpo, dx=20 * lt); vej(cr, 560, 680, lerp(170, 260, k), "susto" if k > .6 else "normal", lt, lerp(.3, .9, k), (0, 0), sq=lerp(1, 1.08, k))
            for i, x in enumerate((120, 960)):
                kk = clamp((lt - c1 - .4 - i * .5) / .35)
                if kk > 0: lata(cr, x, lerp(-300, 1380, rebote(kk)), 1.3, (ROJO, (40, 120, 230))[i], .1 * (i * 2 - 1))
            rey(cr, 330, 1480, .66, "susto" if k > .6 else "normal", (.5, -.6), lt, mi=(-150, -420), md=(150, -420), sombra_=True)
        rotulo(cr, "600 ML", 540, 300, 150, "cuerpo", -.03, (lt - c1 - .2) / .3)
    else:                                                 # grita
        u = lt - c2
        with camara(cr, 1.18 + .05 * math.sin(u * 30) * .1, 540, 900, .02 * math.sin(u * 20)):
            capa(cr, dentro_cuerpo, blur=3); rayos(cr, 540, 760, (255, 240, 170), .3, 18, u)
            vej(cr, 500 + 6 * math.sin(u * 40), 700, 270 * (1 + .03 * math.sin(u * 16)), "panico", lt, .95, (0, 0), sq=1.08)
            tiembla(cr, 500, 700, 330, -.9, -.2, 4); tiembla(cr, 500, 700, 330, TAU / 2 + .2, TAU / 2 + .9, 4)
            rey(cr, 770, 1500, .7, "panico", (-.6, -.7), lt, mi=(-180, -520), md=(180, -520), cc=(0, 6 * math.sin(u * 30)))

@e2
def tycho(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .06 * ease(lt / d) + (.12 if lt > c1 else 0), 540, 1000 if lt < c1 else 880):
        capa(cr, salon, 1190, dx=-15 * lt)
        persona(cr, 200, 1360, 1.02, "feliz", (.6, 0), lt, peinado="moño", pelo=(150, 70, 40), ropa=(40, 120, 200), falda=(40, 120, 200), mi=(-130, -300), md=(110, -420 + 30 * math.sin(lt * 4)), gd="agarra", ad=-1.4)
        apuro = lt > 1.2
        persona(cr, 540 + (4 * math.sin(lt * 40) if apuro else 0), 1380, 1.12, "agotado" if apuro else "normal", (-.3 if apuro else .6, .3), lt, peinado="calvo", pelo=(200, 120, 60), bigote=True, ropa=(50, 40, 70), mi=(-140, -230), md=(140, -230), incl=.04 * math.sin(lt * 7) * apuro)
        rey(cr, 880, 1380, .98, "duda" if lt < c1 else "susto", (-.8, .1), lt, mi=(-170, -300), md=(120, -260))
        caja(cr, -60, 1180, 1200, 70, 16); vol(cr, BLANCO, 10); caja(cr, -60, 1240, 1200, 260, 6); vol(cr, (130, 70, 40), 10)
        for x in (150, 700): elipse(cr, x, 1180, 110, 30); vol(cr, METAL, 7)
        with en(cr, 400, 1150, .9): elipse(cr, 0, 0, 110, 70); vol(cr, (220, 140, 60), 10); [linea(cr, [(sg * 70, -20), (sg * 130, -80)], 22, BLANCO) for sg in (-1, 1)]
        for x in (310, 760, 980): caja(cr, x - 22, 1060, 44, 100, 10); vol(cr, (230, 180, 60), 7); elipse(cr, x, 1062, 30, 10); vol(cr, (150, 20, 60), 5)
        [(elipse(cr, 610 + a, 1150 + b, 20, 20), vol(cr, MORADO, 5)) for a, b in ((0, 0), (36, 4), (18, -26), (-18, -20), (52, -22))]
        if apuro and lt < c1: gotas(cr, 540, 620, lt, 3, 1.1)
        if lt > c1: libro(cr, 540, 860, 1.0, lt, (lt - c1 - .3) / .5)
    if lt < c1: rotulo(cr, "1601", 540, 300, 150, "cuerpo", -.03, (lt - .3) / .3)
    else: rotulo(cr, "LEYENDA", 540, 300, 130, "cuerpo", .03, (lt - c1 - .2) / .3)

@e2
def giro(cr, t, lt, d, q):
    with camara(cr, 1.05 + .07 * ease(lt / d), 540 if lt < 2.2 else 620, 1000):
        capa(cr, laboratorio, 1230)
        with en(cr, 640, 1260, 1.1):                          # caja del archivo con el retrato de Tycho
            sombra(cr, 0, 6, 260); caja(cr, -230, -260, 460, 260, 14); vol(cr, (200, 150, 90), 10); caja(cr, -250, -300, 500, 60, 12); vol(cr, (220, 170, 100), 9)
            with en(cr, 0, -150, .8): caja(cr, -110, -80, 220, 150, 8); vol(cr, BLANCO, 7); texto(cr, "1601", 0, -10, 70, "cuerpo", ROJO, fondo=0)
        o = 20 * math.sin(lt * 2.3)
        persona(cr, 860 + o, 1380, 1.08, "duda", (-.8, .4), lt, peinado="rizos", pelo=(60, 40, 40), ropa=(245, 245, 255), gafas=True, mi=(-200, -300), md=(120, -260), gi="señala", ai=TAU / 2 + .4)
        rey(cr, 230, 1390, 1.06, "duda" if lt < 2.4 else "susto", (.8, -.2), lt, mi=(-130, -220), md=(110, -470 + 20 * math.sin(lt * 4)), gd="abierta", incl=-.05)
        k = rebote((lt - 2.4) / .4)
        if lt > 2.4:
            with en(cr, 640, 680, k, .1 * math.sin(lt * 3)): texto(cr, "?", 0, 0, 340, "cuerpo", AMARILLO, fondo=.12)
    rotulo(cr, "¿VEJIGA?", 540, 290, 130, "cuerpo", -.03, (lt - .4) / .3)

@e2
def rotura(cr, t, lt, d, q):
    k = clamp((lt - .8) / 1.8)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 950):
        capa(cr, dentro_cuerpo, (60, 150, 220))
        b = abs(math.sin(lt * 5)) * (1 - k)
        vej(cr, 560, 820 - 40 * b, 250, "chulo" if lt < 2.6 else "picaro", lt, .85, (-.5, 0), sq=1 + .06 * b)
        x = lerp(-200, 220, ease(k)) + 30 * math.sin(lt * 6)
        with en(cr, x, 900, 1.6, .2 * math.sin(lt * 5)): linea(cr, [(-260, 0), (-40, 0)], 50); linea(cr, [(-260, 0), (-40, 0)], 30, ROJO); elipse(cr, 20, 0, 80, 70); vol(cr, ROJO, 10); elipse(cr, -10, -44, 40, 26); vol(cr, ROJO, 7)
        rey(cr, 860, 1430, .9, "feliz" if lt < 2.6 else "susto", (-.6, -.4), lt, mi=(-150, -300), md=(170, -420), gd="señala", ad=-1.0)
    rotulo(cr, "RARÍSIMO", 540, 300, 130, "cuerpo", .03, (lt - .4) / .3)

@e2
def cerebro(cr, t, lt, d, q):
    c1, c2 = q_(q, 1), q_(q, 2)
    with camara(cr, 1.04 + .05 * ease(lt / d) + (.1 if c1 < lt < c2 else 0), 540, 900):
        capa(cr, dormitorio, 1230, False, (110, 70, 220))
        rey(cr, 300, 1400, 1.05, "normal" if lt < c1 else ("picaro" if lt < c2 else "susto"), (.6, -.5), lt, mi=(-140, -220), md=(150, -260), incl=.03 * math.sin(lt * 2))
        bx, by = 700, 720 + 18 * math.sin(lt * 2)
        CEREBRO(cr, bx, by, 1.7, "normal" if lt < c1 else ("picaro" if lt < c2 else "agotado"), lt)
        if lt > c1: orejeras(cr, bx, by - 10, 1.7 * rebote((lt - c1) / .4))
        campana(cr, 860, 330 + 20 * math.sin(lt * 9), .85, lt, 1.0 if lt < c1 else .6)
        if lt < c1: [linea(cr, [(860 - 60 * i, 420 + 50 * i), (790 - 60 * i, 480 + 50 * i)], 10, AMARILLO, .7) for i in range(3)]
        if lt > c2:
            u = lt - c2; a = lerp(-2.2, .4, ease(u / 1.6))
            with en(cr, 760, 1240, 1.0):
                sombra(cr, 0, 200, 220); caja(cr, -20, 80, 40, 120, 8); vol(cr, METAL, 7); elipse(cr, 0, 0, 190, 190); vol(cr, (90, 90, 130), 11); elipse(cr, 0, 0, 160, 160); vol(cr, BLANCO, 8, som=.15)
                for i in range(9): aa = -2.4 + i * .6; linea(cr, [(math.cos(aa) * 130, math.sin(aa) * 130), (math.cos(aa) * 150, math.sin(aa) * 150)], 8)
                texto(cr, "200", -90, 70, 44, "cuerpo", AZUL, fondo=0); texto(cr, "400", 90, 70, 44, "cuerpo", ROJO, fondo=0)
                linea(cr, [(0, 0), (math.cos(a - TAU / 4) * 120, math.sin(a - TAU / 4) * 120)], 16, ROJO); elipse(cr, 0, 0, 20, 20); vol(cr, INK, 0)
    if lt > c2: rotulo(cr, "400 ML", 540, 290, 140, "cuerpo", -.03, (lt - c2 - .2) / .3)
    elif lt < c1: rotulo(cr, "AVISO", 400, 290, 120, "cuerpo", .03, (lt - .3) / .3)

@e2
def estira(cr, t, lt, d, q):
    k = ease(lt / 2.2); g = lt > 2.4
    with camara(cr, 1.04 + .06 * ease(lt / d), 540 if not g else 620, 1000):
        capa(cr, dentro_cuerpo, (200, 90, 200))
        vej(cr, 560, 760 + 20 * k, lerp(230, 260, k), "agotado", lt, .55 if not g else .45 - .04 * math.sin(lt * 2), (0, .4), sq=lerp(1, 1.25, k), c=mez(VEJ, (230, 200, 210), .3 * k))
        with en(cr, 560, 1060): caja(cr, -30, 0, 60, 70, 10); vol(cr, METAL, 8); caja(cr, -70, 20, 140, 30, 10); vol(cr, ROJO, 7)
        if g: [(elipse(cr, 560, 1170 + ((lt * 1.5 + i * .5) % 1) * 140, 14, 20), vol(cr, PIS_, 5)) for i in range(2)]
        hx = lerp(160, 60, k); tir = 1 - k * .7
        rey(cr, 300, 1460, .86, "enfado" if not g else "agotado", (.5, 0), lt, mi=(-hx, -300), md=(hx + 60, -300), gi="agarra", gd="agarra", incl=-.05)
        linea(cr, [(300 - hx * .86 + 10, 1460 - 300 * .86), (300, 1460 - 300 * .86 + 80 * (1 - tir)), (300 + (hx + 60) * .86 - 10, 1460 - 300 * .86)], 16, (255, 120, 60), curva=True)
    rotulo(cr, "CANSADO", 540, 300, 130, "cuerpo", -.03, (lt - .5) / .3)

@e2
def bacterias(cr, t, lt, d, q):
    with camara(cr, 1.08 + .07 * ease(lt / d), 520, 1000, .01 * math.sin(lt * 2)):
        capa(cr, dentro_cuerpo, (240, 120, 70), blur=2)
        piscina(cr, 560, 1050, 420, 170, lt)
        for i, (x, y, e) in enumerate(((380, 1040, .9), (620, 1110, 1.0), (790, 1010, .8), (500, 960, .7))):
            k = clamp((lt - .3 - i * .45) / .3)
            if k > 0: bacteria(cr, x, lerp(400, y, rebote(k)), e, lt, ((120, 220, 80), (90, 210, 200), (190, 230, 60), (150, 110, 255))[i], "feliz" if i % 2 else "picaro", True, i)
        rey(cr, 900, 1470, .86, "asco", (-.7, .3), lt, mi=(-120, -470), md=(110, -250), incl=.08, cc=(10, 0))
    rotulo(cr, "INFECCIONES", 540, 300, 120, "cuerpo", .03, (lt - 1.2) / .3, maxw=760)

@e2
def porsiacaso(cr, t, lt, d, q):
    f = lt * 9; ida = (lt % 1.6) < .8; x = 260 + 360 * (ease((lt % .8) / .8) if ida else 1 - ease((lt % .8) / .8))
    w = paso(f, 80, 50, False)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, bano, 1230)
        rey(cr, x, 1410, 1.0, "duda" if lt < 1.6 else "agotado", (1 if ida else -1, 0), lt, flip=not ida, mi=(-160, -300), md=(160, -300), **w); polvo(cr, x - 100, 1410, (f / math.pi) % 1, .5)
        vej(cr, 860, 530 + 14 * math.sin(lt * 3), 100, "duda", lt, .12, (-.6, .2))
        elipse(cr, 980, 640, 16, 22); vol(cr, PIS_, 5)
    rotulo(cr, "¿POR SI ACASO?", 540, 300, 110, "cuerpo", -.03, (lt - .3) / .3, maxw=820)

@e2
def final(cr, t, lt, d, q):
    with camara(cr, 1.2 + .1 * ease(lt / 3), 600, 900, .015 * math.sin(lt * 3)):
        capa(cr, carretera, 1090, dx=-30 * lt, blur=2); carretera_viva(cr, lt, 700)
        cartel(cr, lerp(940, 790, ease(lt / 2)), SUELO - 20, .85)
        auto(cr, 520, 1440, .95, lt, conductor(lt, "panico", "panico", 4))
        gotas(cr, 470, 640, lt, 3, 1.2)
        if lt > 1.4: vej(cr, 250, 860, 90 * rebote((lt - 1.4) / .4), "panico", lt, .95); tiembla(cr, 250, 860, 120, -.9, -.2)

