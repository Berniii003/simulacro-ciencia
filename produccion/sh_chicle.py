"""Short C5 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si te tragas un chicle? Estilo VIVO (ESTILO.md) con el rey.
Viaje del chicle paso a paso: mito de los 7 años → esófago → estómago → caucho → giro → empujón → 2 días → endoscopias → los 3 niños de 1998 → monedas → final."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C5_chicle"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C5_chicle_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI TE TRAGAS UN CHICLE?"
ACCENT = ("TRAGAS", "CHICLE?")
ROOT = 50.0
SFX = {"traga": "whoosh", "estomago": "hit", "goma": "whoosh", "giro": "hit", "empuje": "whoosh", "tiempo": "whoosh", "medico": "whoosh", "ninos": "whoosh", "bola": "hit", "monedas": "hit", "final": "whoosh"}
VIVO = True
GUM = (255, 110, 190); ACIDO = (170, 230, 60)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def q_(q, i): return q[i] if len(q) > i else 99

# ---------- piezas ----------
def chicle(cr, x, y, r, expr="feliz", t=0.0, mira=(0, 0), sq=1.0, g=0.0, c=GUM):
    """El chicle con cara: bola rosa blandita. sq > 1 = aplastado."""
    with en(cr, x, y, 1, g):
        cr.scale(sq, 1 / sq)
        suave(cr, [(math.cos(TAU * i / 12) * r * (1 + .06 * math.sin(i * 2.3 + t * 4)), math.sin(TAU * i / 12) * r * (1 + .06 * math.cos(i * 1.7 + t * 4))) for i in range(12)]); vol(cr, c, max(6, r * .07))
        [(elipse(cr, a * r, b * r, r * .07, r * .07), plano(cr, cla(c, .4))) for a, b in ((-.5, .3), (.45, .45), (.2, -.6))]
        ojos(cr, 0, -r * .15, r * .25, expr, mira, t, c); boca(cr, 0, r * .3, r * .22, expr, t)
def calendario(cr, x, y, e, txt, t=0.0, tachado=0.0, c=ROJO):
    with en(cr, x, y, e, .04 * math.sin(t * 2)):
        caja(cr, -170, -200, 340, 380, 20); vol(cr, BLANCO, 10); caja(cr, -170, -200, 340, 110, 20); vol(cr, c, 9)
        [(elipse(cr, q, -200, 18, 30), vol(cr, METAL, 6)) for q in (-90, 90)]
        texto(cr, txt, 0, 40, 110, "cuerpo", INK, fondo=0, maxw=300)
        if tachado > 0:
            for a, b in (((-150, -60), (150, 160)), ((150, -60), (-150, 160))): k = clamp(tachado); linea(cr, [a, mez(a, b, k)], 34); linea(cr, [a, mez(a, b, k)], 20, ROJO)
def ESTOMAGO(cr, x, y, e, t, expr="normal", aprieta=0.0):
    """Estómago con cara (bolsa en forma de judía) con ácido verde dentro."""
    with en(cr, x, y, e):
        tubo(cr, [(-150, -330), (-120, -250), (-110, -180)], 70, (255, 140, 150), 8)
        tubo(cr, [(170, 120), (230, 160), (240, 260)], 70, (255, 140, 150), 8)
        a = 1 - .12 * aprieta
        pts = [(-170 * a, -190), (-60, -230), (90, -200 * a), (220 * a, -60), (230 * a, 90), (130, 180), (-40, 190), (-190 * a, 110), (-230 * a, -40)]
        suave(cr, pts); vol(cr, (255, 140, 150), 11, guarda=True); cr.save(); cr.clip()
        cr.move_to(-300, 30)
        for i in range(13): cr.line_to(-300 + i * 50, 30 + 12 * math.sin(i + t * 5))
        cr.line_to(300, 300); cr.line_to(-300, 300); cr.close_path(); col(cr, ACIDO, .8); cr.fill()
        for i in range(7): f = (t * .8 + i / 7) % 1; elipse(cr, -150 + i * 50, 170 - f * 150, 10 + 6 * (i % 2), 10 + 6 * (i % 2)); col(cr, cla(ACIDO, .5), 1 - f); cr.fill()
        cr.restore(); suave(cr, pts); plano_borde(cr, 11)
        ojos(cr, 10, -110, 32, expr, (0, .4), t, (255, 140, 150)); boca(cr, 14, -40, 28, expr, t)
def camara_bici(cr, x, y, e, t):
    with en(cr, x, y, e, t * .6):
        elipse(cr, 0, 0, 150, 150); col(cr, INK); cr.set_line_width(70); cr.stroke(); elipse(cr, 0, 0, 150, 150); col(cr, (60, 56, 80)); cr.set_line_width(48); cr.stroke(); elipse(cr, -8, -8, 150, 150); col(cr, (120, 116, 150)); cr.set_line_width(10); cr.stroke()
        caja(cr, 136, -14, 40, 28, 6); vol(cr, METAL, 5)
def llave(cr, x, y, e, g):
    with en(cr, x, y, e, g):
        caja(cr, -16, -10, 200, 32, 14); vol(cr, METAL, 7); elipse(cr, 200, 6, 44, 44); vol(cr, METAL, 8); caja(cr, 196, -12, 60, 36, 6); plano(cr, (250, 230, 200))
def reloj(cr, x, y, e, t, h=0.0):
    with en(cr, x, y, e):
        elipse(cr, 0, 0, 180, 180); vol(cr, (40, 140, 240), 12); elipse(cr, 0, 0, 146, 146); vol(cr, BLANCO, 8, som=.2)
        for i in range(12): a = TAU * i / 12; linea(cr, [(math.sin(a) * 118, -math.cos(a) * 118), (math.sin(a) * 134, -math.cos(a) * 134)], 9)
        linea(cr, [(0, 0), (math.sin(h * TAU / 12) * 70, -math.cos(h * TAU / 12) * 70)], 16); linea(cr, [(0, 0), (math.sin(h * TAU) * 110, -math.cos(h * TAU) * 110)], 10, ROJO); elipse(cr, 0, 0, 14, 14); vol(cr, INK, 0)
def maleta(cr, x, y, e):
    with en(cr, x, y, e):
        caja(cr, -70, -110, 140, 110, 14); vol(cr, (240, 150, 40), 8); caja(cr, -30, -136, 60, 30, 10); col(cr, INK); cr.set_line_width(10); cr.stroke(); linea(cr, [(-70, -60), (70, -60)], 8, osc((240, 150, 40), .4))
def moneda(cr, x, y, r, t, g=0.0, expr="susto"):
    with en(cr, x, y, 1, g):
        elipse(cr, 0, 0, r, r); vol(cr, (250, 196, 40), 9); elipse(cr, 0, 0, r * .78, r * .78); col(cr, osc((250, 196, 40), .3)); cr.set_line_width(6); cr.stroke()
        ojos(cr, 0, -r * .15, r * .24, expr, (0, 0), t, (250, 196, 40)); boca(cr, 0, r * .32, r * .2, expr, t)
def nino(cr, x, y, e, t, expr, ropa, pelo, peinado="corto", **k):
    persona(cr, x, y, e, expr, (0, 0), t, ropa=ropa, pelo=pelo, peinado=peinado, **k)

# ---------- escenas ----------
@e2
def mito(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .06 * ease(lt / d) + (.08 if lt > c1 else 0), 540, 980):
        capa(cr, cocina, 1230)
        calendario(cr, 760, 720, 1.0, "7 AÑOS", lt)
        for i in range(3 if lt > 2.5 else 0):                # hojas del calendario que salen volando (después del gancho)
            f = (lt * 1.2 + i / 3) % 1
            with en(cr, 760 + f * 300, 600 - f * 160, 1 - f * .4, f * 2): caja(cr, -80, -60, 160, 120, 10); vol(cr, BLANCO, 6)
        if lt < c1:
            rey(cr, 300, 1400, 1.08, "susto", (.8, -.2), lt, mi=(-140, -230), md=(180, -330), gd="señala", ad=-.4, incl=-.04)
            chicle(cr, 470 + 10 * math.sin(lt * 3), 1060, 70, "picaro", lt, (-.6, 0))
        else:
            u = lt - c1; rey(cr, 300, 1400, 1.08, "picaro", (.8, .2), lt, mi=(-140, -230), md=(200, -400), gd="agarra", ad=-1.0)
            with en(cr, 300 + 190 * 1.08, 1400 - 400 * 1.08, 1.08):         # lupa
                linea(cr, [(10, 10), (50, 80)], 30); linea(cr, [(10, 10), (50, 80)], 16, MADERA); elipse(cr, -30, -40, 60, 60); vol(cr, (200, 240, 255), 0); elipse(cr, -30, -40, 60, 60); col(cr, INK); cr.set_line_width(22); cr.stroke(); elipse(cr, -30, -40, 60, 60); col(cr, AMARILLO); cr.set_line_width(10); cr.stroke()
            chicle(cr, 640, 1100 - 60 * abs(math.sin(u * 6)), 70, "feliz", lt, (-.6, 0))
    if lt > c1: rotulo(cr, "¿VERDAD?", 540, 300, 130, "cuerpo", .03, (lt - c1 - .2) / .3)

@e2
def traga(cr, t, lt, d, q):
    k = ease((lt - .6) / 1.9)
    with camara(cr, 1.06 + .05 * ease(lt / d), 540, 1000):
        capa(cr, dentro_cuerpo, (200, 70, 120))
        tubo(cr, [(540, 220), (520, 900), (560, 1600)], 210, (255, 150, 160), 12)
        for i in range(6): f = (lt * 1.5 + i / 6) % 1; linea(cr, [(470, 300 + f * 1200), (610, 300 + f * 1200)], 8, cla((255, 150, 160), .3), .6)
        chicle(cr, 530, lerp(320, 1260, k), 80, "susto" if k < .6 else "feliz", lt, (0, .6), sq=.85)
        rey(cr, 860, 1420, .82, "susto", (-.7, -.3), lt, mi=(-170, -480), md=(140, -220), incl=.06)
        flecha(cr, 760, 620, 640, 900, .3, 40, k=ease((lt - .4) / .4))
    rotulo(cr, "ESÓFAGO", 540, 300, 130, "cuerpo", -.03, (lt - .3) / .3)

@e2
def estomago(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .05 * ease(lt / d) + (.1 if lt > c1 else 0), 540, 900 if lt > c1 else 1000):
        capa(cr, dentro_cuerpo, (120, 60, 170))
        ESTOMAGO(cr, 540, 900, 1.6, lt, "normal" if lt < c1 else "duda")
        if lt < c1:
            k = clamp(lt / .8); chicle(cr, 520, lerp(380, 940, rebote(k)), 60, "susto", lt)
        else:
            u = lt - c1
            for i, (x, c) in enumerate(((370, (255, 255, 255)), (720, (255, 200, 60)), (600, (120, 200, 255)))):
                s = clamp(1 - (u - .3 - i * .3) / 1.6)
                if s > 0: caja(cr, x - 40 * s, 1000 - 40 * s, 80 * s, 80 * s, 12 * s + 1); vol(cr, c, 6)
            chicle(cr, 520, 960 + 10 * math.sin(u * 4), 60, "chulo", lt)
        rey(cr, 230, 1460, .7, "susto" if lt < c1 else "duda", (.8, -.4), lt, mi=(-120, -300), md=(140, -420))
    rotulo(cr, "ÁCIDO" if lt < c1 else "LA GOMA, NO", 540, 300, 130, "cuerpo", .03, ((lt if lt < c1 else lt - c1) - .3) / .3, maxw=800)

@e2
def goma(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, cocina, 1230, (60, 190, 160))
        if lt < c1:
            rey(cr, 280, 1400, 1.02, "feliz", (.7, 0), lt, mi=(-140, -230), md=(150, -380), gd="agarra")
            camara_bici(cr, 300 + 150 * 1.02 + 120, 1400 - 380 * 1.02, .9, lt)
            chicle(cr, 800, 1200, 120, "feliz", lt, (-.7, 0), sq=1 + .25 * abs(math.sin(lt * 2)))
        else:
            u = lt - c1
            chicle(cr, 620, 1150, 130, "chulo", lt, (0, 0), sq=1 + .1 * abs(math.sin(u * 8)))
            for i in range(3):
                f = (u * 1.3 + i / 3) % 1
                llave(cr, lerp(200, 520, min(f * 2, 1)) + (f > .5) * (f - .5) * -500, 760 + i * 120 - (f > .5) * (f - .5) * 600, .9, f * 8 + i)
            rey(cr, 220, 1400, 1.0, "enfado" if u < 1.5 else "susto", (.7, 0), lt, mi=(-140, -230), md=(170, -300), gd="puño")
            rayos(cr, 520, 1150, AMARILLO, .25, 10, u, 140)
    rotulo(cr, "CAUCHO" if lt < c1 else "INDESTRUCTIBLE", 540, 300, 130, "cuerpo", -.03, ((lt if lt < c1 else lt - c1) - .3) / .3, maxw=860)

@e2
def giro(cr, t, lt, d, q):
    with camara(cr, 1.06 + .05 * ease(lt / d), 540, 980, .02 * math.sin(lt * 2)):
        capa(cr, cocina, 1230, (240, 100, 170))
        calendario(cr, 640, 780, 1.25, "7 AÑOS", lt, (lt - 1.6) / .5)
        rey(cr, 260, 1400, 1.08, "duda" if lt < 1.5 else "picaro", (.8, -.2), lt, mi=(-140, -230), md=(160 + 40 * math.sin(lt * 10) * (lt > 1.5), -460), gd="señala", ad=-1.5)
    rotulo(cr, "¿7 AÑOS?" if lt < 1.6 else "NO", 540, 300, 140, "cuerpo", .03, ((lt if lt < 1.6 else lt - 1.6) - .2) / .3)

@e2
def empuje(cr, t, lt, d, q):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 950):
        capa(cr, dentro_cuerpo, (240, 110, 80))
        ap = abs(math.sin(lt * 2.4))
        tubo(cr, [(-100, 1050), (400, 1000 + 40 * ap), (1200, 1080)], 240, (255, 160, 150), 12)
        for i in range(5): f = (lt * .7 + i / 5) % 1; x = -80 + f * 1300; linea(cr, [(x, 900 + 30 * ap), (x, 1160 - 30 * ap)], 12, osc((255, 160, 150), .25), .6)
        x0 = lerp(160, 760, ease(lt / d))
        chicle(cr, x0, 1030, 72, "feliz", lt, (1, 0), sq=1.1)
        for i, dx in enumerate((-190, 150, 260)):
            with en(cr, x0 + dx, 1050 + 20 * math.sin(lt * 3 + i), .8, lt + i): elipse(cr, 0, 0, 40, 30); vol(cr, AMARILLO, 7); elipse(cr, -10, -8, 14, 10); plano(cr, BLANCO, 0, .7)
        [flecha(cr, x0 - 330 + i * 70, 820, x0 - 200 + i * 70, 820, .0, 34, k=ease((lt - .3 - i * .2) / .3)) for i in range(1)]
        rey(cr, 540, 905, .62, "feliz", (.6, .3), lt, mi=(-140, -230), md=(150, -380), gd="señala")
    rotulo(cr, "LO EMPUJA", 540, 300, 130, "cuerpo", -.03, (lt - .3) / .3)

@e2
def tiempo(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, bano, 1230, (120, 220, 170))
        if lt < c1:
            reloj(cr, 700, 720, 1.1, lt, lt * 2 / max(c1, .1) * 2)
            chicle(cr, 330, 1200 - 40 * abs(math.sin(lt * 5)), 80, "feliz", lt, (.6, 0))
            rey(cr, 860, 1420, .82, "duda", (-.7, -.3), lt, mi=(-170, -300), md=(140, -240))
        else:
            u = lt - c1; x = lerp(300, 640, ease(u / 2.2)); f = u * 10
            calendario(cr, 280, 700, .9, "2 DÍAS", lt, 0, (40, 140, 240))
            with en(cr, x, 1360 - 30 * abs(math.sin(f)), 1):
                tubo(cr, [(-30, 60), (-30 + 20 * math.sin(f), 90), (-30 + 30 * math.sin(f), 130)], 22, GUM, 6); tubo(cr, [(30, 60), (30 - 20 * math.sin(f), 90), (30 - 30 * math.sin(f), 130)], 22, GUM, 6)
                maleta(cr, 110, 100, .8); chicle(cr, 0, 0, 80, "feliz", lt, (-.8, 0))
                mano(cr, -90, -40 + 15 * math.sin(u * 12), -1.9, "abierta", GUM, .9)
            rey(cr, 800, 1420, .86, "feliz", (-.8, 0), lt, mi=(-150, -460 + 30 * math.sin(u * 12)), md=(150, -300))
    rotulo(cr, "1-2 HORAS" if lt < c1 else "CASI INTACTO", 540, 300, 130, "cuerpo", .03, ((lt if lt < c1 else lt - c1) - .3) / .3, maxw=820)

@e2
def medico(cr, t, lt, d, q):
    with camara(cr, 1.04 + .06 * ease(lt / d), 540 if lt < 2.5 else 620, 1000):
        capa(cr, laboratorio, 1230, (150, 120, 240))
        with en(cr, 640, 760, 1.0):                         # pantalla de la endoscopia
            caja(cr, -220, -170, 440, 320, 20); vol(cr, (60, 60, 90), 11); caja(cr, -190, -140, 380, 260, 12); vol(cr, (255, 130, 150), 7, brillo=False)
            for i in range(4): r = 120 - i * 26; elipse(cr, 0, -10, r * 1.4, r); col(cr, osc((255, 130, 150), .1 + i * .08)); cr.set_line_width(10); cr.stroke()
            if lt > 1.5: texto(cr, "?", 0, -10, 150 * rebote((lt - 1.5) / .4), "cuerpo", AMARILLO, fondo=.1)
            caja(cr, -20, 150, 40, 90, 8); vol(cr, METAL, 7)
        persona(cr, 300, 1390, 1.08, "duda" if lt > 1.5 else "normal", (.6, -.3), lt, peinado="moño", pelo=(70, 40, 40), ropa=(245, 245, 255), gafas=True, mi=(-150, -240), md=(150, -330), gd="agarra")
        tubo(cr, [(300 + 160 * 1.08, 1390 - 330 * 1.08), (560, 1100), (640, 1000)], 22, (40, 40, 60), 6)
        rey(cr, 900, 1420, .86, "duda", (-.7, -.3), lt, mi=(-170, -300), md=(120, -260))
    rotulo(cr, "NI UNO", 540, 300, 140, "cuerpo", -.03, (lt - 2.0) / .3)

@e2
def ninos(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with camara(cr, 1.04 + .05 * ease(lt / d) + (.12 if lt > c1 else 0), 540, 1000):
        capa(cr, cocina, 1230, (120, 160, 255))
        kids = ((250, (255, 90, 90), (60, 40, 30), "corto"), (540, (90, 180, 255), (200, 120, 40), "largo"), (830, (120, 210, 90), (30, 20, 20), "rizos"))
        for i, (x, ropa, pelo, pein) in enumerate(kids):
            if lt > c1 and i == 1: continue
            nino(cr, x, 1400, .78, lt + i, "feliz", ropa, pelo, pein, mi=(-140, -230), md=(140, -380 + 20 * math.sin(lt * 4 + i)))
            if lt < c1:
                k = clamp((lt - .6 - i * .4) / .3)
                if k > 0:
                    with en(cr, x, 1400 - 520 * .78 - 140 * rebote(k), .9): poli(cr, [(math.cos(TAU * j / 10 - TAU / 4) * (70 if j % 2 == 0 else 32), math.sin(TAU * j / 10 - TAU / 4) * (70 if j % 2 == 0 else 32)) for j in range(10)]); vol(cr, AMARILLO, 7)
            else:
                u = lt - c1
                for j in range(int(u * 2.5) + 1): chicle(cr, x - 30 + (j % 3) * 30, 1400 - 260 * .78 - (j // 3) * 30, 18, "feliz", lt + j)
        rey(cr, 540, 1430, .72, "duda" if lt > c1 else "normal", (0, -.3), lt, mi=(-140, -230), md=(140, -230)) if lt > c1 else None
    rotulo(cr, "1998" if lt < c1 else "PREMIO", 540, 300, 140, "cuerpo", .03, ((lt if lt < c1 else lt - c1) - .3) / .3)

@e2
def bola(cr, t, lt, d, q):
    k = ease((lt - 1.2) / 1.6)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 980):
        capa(cr, dentro_cuerpo, (90, 160, 120))
        bx = lerp(560, 640, k); by = lerp(900, 760, k)
        chicle(cr, bx, by, 220, "panico" if k > 0 else "susto", lt, (0, 0), sq=1 + .05 * math.sin(lt * 6))
        for i in range(6): a = TAU * i / 6 + .3; chicle(cr, bx + math.cos(a) * 200, by + math.sin(a) * 180, 46, "agotado", lt + i, c=mez(GUM, (255, 160, 200), .4))
        with en(cr, bx + 260 + 40 * (1 - k), by - 40, 1.2, -.5):          # pinzas
            linea(cr, [(0, -20), (420, -60)], 34); linea(cr, [(0, -20), (420, -60)], 18, METAL); linea(cr, [(0, 20), (420, 60)], 34); linea(cr, [(0, 20), (420, 60)], 18, METAL)
        rey(cr, 200, 1460, .74, "susto", (.8, -.4), lt, mi=(-150, -430), md=(150, -430))
    rotulo(cr, "BOLA PEGAJOSA", 540, 300, 120, "cuerpo", -.03, (lt - .3) / .3, maxw=860)

@e2
def monedas(cr, t, lt, d, q):
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 950):
        capa(cr, laboratorio, 1230, (255, 160, 90))
        with en(cr, 600, 820, 1.0):                                       # caja de luz de radiografías
            caja(cr, -300, -260, 600, 500, 24); vol(cr, (60, 60, 90), 12); caja(cr, -270, -230, 540, 440, 14); vol(cr, (150, 220, 255), 6, brillo=False); halo(cr, 0, -10, 300, BLANCO, .5)
            chicle(cr, 0, -10, 130, "agotado", lt, c=mez(GUM, BLANCO, .2))
            for i in range(4):
                k = clamp((lt - .5 - i * .35) / .3); a = TAU * i / 4 + .6
                if k > 0: moneda(cr, math.cos(a) * 120 * rebote(k), -10 + math.sin(a) * 110 * rebote(k), 60, lt + i, .3 * i)
        rey(cr, 200, 1440, .82, "susto", (.8, -.3), lt, mi=(-150, -300), md=(160, -470), gd="señala", ad=-.8)
    rotulo(cr, "4 MONEDAS", 540, 300, 130, "cuerpo", .03, (lt - .3) / .3)

@e2
def final(cr, t, lt, d, q):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, cocina, 1230)
        dias = "LMXJVSD"
        for i, ch in enumerate(dias):
            x = 120 + i * 140; k = clamp((lt - .3 - i * .25) / .25)
            with en(cr, x, 620, .8): caja(cr, -70, -90, 140, 170, 12); vol(cr, BLANCO, 7); caja(cr, -70, -90, 140, 50, 12); vol(cr, ROJO, 6); texto(cr, ch, 0, -64, 40, "cuerpo", BLANCO, fondo=0)
            if k > 0: chicle(cr, x, 640, 40 * rebote(k), "feliz" if i < 5 else "susto", lt + i)
        rey(cr, 540, 1420, 1.0, "susto" if lt < 2.2 else "picaro", (0, -.4), lt, mi=(-170, -300), md=(170, -300) if lt < 2.2 else (180, -480 + 30 * math.sin(lt * 10)), gd="señala" if lt > 2.2 else "abierta", ad=-1.5)
    if 2.4 < lt < d - 1.9: rotulo(cr, "NI 7 DÍAS", 540, 300, 140, "cuerpo", -.03, (lt - 2.4) / .3)
