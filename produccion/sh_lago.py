"""Short C9 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si caes a un lago helado? Estilo VIVO (ESTILO.md) con el rey.
Cuenta 1-10-1 (un minuto, diez, una hora) y un caso real contado con respeto: Anna Bågenholm, Noruega, 1999, que sobrevivió.
Balón → el hielo cede → trago de aire → jadeo ×40 → el frío llega el último → 1·10·1 → manos que no obedecen → sangre dentro → una hora → el cronómetro discutido → bajo el hielo → corazón parado → relevos → médica → el frío protector y el balón (bucle)."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C9_lago"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C9_lago_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI CAES A UN LAGO HELADO?"
ACCENT = ("LAGO", "HELADO")
ROOT = 49.0
SFX = {"crujido": "whoosh", "trago": "boom", "jadeo": "whoosh", "giro": "hit", "reloj": "hit", "minuto": "whoosh", "manos": "whoosh", "sangre": "whoosh", "hora": "hit", "duda": "whoosh", "anna": "whoosh", "corazon": "boom", "equipo": "whoosh", "medica": "whoosh", "final": "hit"}
VIVO = True
HIELO = (200, 242, 255); AGUA = (30, 130, 200); AZULADO = (130, 170, 240); PIELR = (255, 128, 108); SESO = (255, 150, 180); MADERA2 = (206, 140, 78)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def q_(q, i): return q[i] if len(q) > i else 99

# ---------- piezas ----------
def balon(cr, x, y, e=1.0, g=0.0, t=0.0, expr=None, mira=(0, 0)):
    """Balón rojo y blanco con cara opcional (la cara no gira)."""
    with en(cr, x, y, e):
        elipse(cr, 0, 0, 92, 92); vol(cr, BLANCO, 10, guarda=True); cr.save(); cr.clip()
        with en(cr, 0, 0, 1, g): [(cr.move_to(0, 0), cr.arc(0, 0, 100, TAU * i / 6, TAU * i / 6 + TAU / 12), cr.close_path(), plano(cr, ROJO, 6)) for i in range(6)]
        cr.restore(); elipse(cr, 0, 0, 92, 92); col(cr, INK); cr.set_line_width(10); cr.stroke(); elipse(cr, -32, -44, 26, 15); plano(cr, BLANCO, 0, .7)
        if expr: ojos(cr, 0, -14, 28, expr, mira, t, BLANCO); boca(cr, 0, 40, 27, expr, t)
def hoyo(cr, x, y, rx, t, dentro=None, ry=None):
    """Agujero en el hielo con agua. dentro(cr) dibuja a quien flota: se recorta por la línea del agua."""
    ry = ry or rx * .3; g = np.random.default_rng(6); n = 15; A = [(TAU * i / n, g.uniform(.94, 1.12)) for i in range(n)]
    borde = [(x + math.cos(a) * rx * 1.1 * r, y + math.sin(a) * ry * 1.16 * r) for a, r in A]
    for i in range(0, n, 2): a, r = A[i]; linea(cr, [(x + math.cos(a) * rx * 1.05, y + math.sin(a) * ry * 1.05), (x + math.cos(a + .1) * rx * 1.42, y + math.sin(a + .1) * ry * 1.42), (x + math.cos(a - .05) * rx * 1.75, y + math.sin(a - .05) * ry * 1.7)], 7, (60, 120, 190))
    poli(cr, borde); vol(cr, (236, 252, 255), 10, d=.04); elipse(cr, x, y + 8, rx, ry); vol(cr, AGUA, 8, som=.3, brillo=False)
    for k in (.55, .8): elipse(cr, x, y + 14, rx * (k + .05 * math.sin(t * 5 + k * 9)), ry * k); col(cr, (150, 226, 255), .75); cr.set_line_width(7); cr.stroke()
    if dentro:
        cr.save(); cr.rectangle(-3000, -3000, 7000, 3000 + y + 6); elipse(cr, x, y + 8, rx * .98, ry * .92, 0, TAU / 2); cr.close_path(); cr.clip(); dentro(cr); cr.restore()
def flota(x, y, e, t, expr, mira=(0, 0), hunde=0.0, **k):
    """Rey metido en el agua hasta el pecho; (x, y) = centro del hoyo. Devuelve la función para hoyo(dentro=…)."""
    return lambda cr: (rey(cr, x, y + (262 + hunde + 9 * math.sin(t * 4)) * e, e, expr, mira, t, sombra_=False, **k), [(elipse(cr, x, y + (50 + 26 * i) * .5, (130 + 46 * i + 8 * math.sin(t * 6 + i)) * e, (26 + 11 * i) * e, 0, TAU / 2), col(cr, (190, 240, 255), .9), cr.set_line_width(9), cr.stroke()) for i in range(2)])
def salpica(cr, x, y, k, e=1.0, n=13):
    """Corona de agua y trozos de hielo; k 0–1."""
    if not 0 < k < 1: return
    for i in range(n):
        a = -math.pi * (i + .5) / n; r = (1 + .35 * ((i * 7) % 5) / 4) * e; px = x + math.cos(a) * 520 * k * r; py = y + math.sin(a) * 620 * k * r + 760 * k * k * e
        if i % 3: 
            with en(cr, px, py, 1.7 * e * (1 - .4 * k), a + TAU / 4): cr.move_to(0, -26); cr.curve_to(20, 4, 14, 20, 0, 20); cr.curve_to(-14, 20, -20, 4, 0, -26); cr.close_path(); vol(cr, (110, 210, 255), 5)
        else:
            with en(cr, px, py, 1.2 * e, k * 7 + i): poli(cr, [(-50, 10), (-10, -36), (46, -14), (30, 30), (-24, 34)]); vol(cr, HIELO, 8)
def vaho(cr, x, y, f, e=1.0):
    """Nube de aliento; f 0–1."""
    for i, (a, b, r) in enumerate(((0, 0, 34), (40, -16, 42), (84, 2, 30))): elipse(cr, x + (a + 170 * f) * e, y + (b - 60 * f) * e, r * (.6 + .9 * f) * e, r * (.5 + .8 * f) * e); plano(cr, BLANCO, 0, .85 * (1 - f))
def cubito(cr, x, y, e, t, expr="chulo", mira=(0, 0), anda=0.0):
    """El frío: cubito de hielo con bufanda y patas cortas. anda = fase del paso."""
    with en(cr, x, y, e, .05 * math.sin(anda)):
        sombra(cr, 0, 4, 170)
        for sg in (-1, 1): p = anda + (sg > 0) * math.pi; fx, fy = sg * 56 + 30 * math.sin(p), -max(0, math.cos(p)) * 22; linea(cr, [(sg * 56, -90), (fx, fy - 30)], 40); linea(cr, [(sg * 56, -90), (fx, fy - 30)], 24, (120, 200, 246)); zapato(cr, fx, fy, 0, MORADO)
        caja(cr, -150, -370, 300, 300, 44); vol(cr, (150, 224, 255), 12); caja(cr, -112, -336, 90, 60, 24); plano(cr, BLANCO, 0, .75); caja(cr, -112, -262, 26, 60, 13); plano(cr, BLANCO, 0, .6)
        ojos(cr, 6, -236, 42, expr, mira, t, (150, 224, 255)); boca(cr, 10, -156, 38, expr, t)
        caja(cr, -166, -118, 332, 54, 26); vol(cr, MORADO, 9); v = 14 * math.sin(t * 4); poli(cr, [(-120, -80), (-190, 0 + v), (-140, 24 + v), (-76, -72)]); vol(cr, MORADO, 8)
def crono(cr, x, y, e, t, f, cifra=None, c=(255, 150, 110), roto=0.0):
    """Cronómetro con sector que se llena (f 0–1)."""
    with en(cr, x, y, e, .05 * math.sin(t * 16) * (1 - roto)):
        caja(cr, -28, -250, 56, 70, 12); vol(cr, METAL, 8); elipse(cr, 0, 0, 194, 194); vol(cr, AMARILLO, 12); elipse(cr, 0, 0, 154, 154); vol(cr, BLANCO, 8, som=.12)
        if f > 0: cr.move_to(0, 0); cr.arc(0, 0, 138, -TAU / 4, -TAU / 4 + clamp(f) * TAU * .999); cr.close_path(); plano(cr, c, 0, .85)
        for i in range(12): a = TAU * i / 12; linea(cr, [(118 * math.cos(a), 118 * math.sin(a)), (138 * math.cos(a), 138 * math.sin(a))], 8)
        a = -TAU / 4 + f * TAU; linea(cr, [(0, 0), (math.cos(a) * 108, math.sin(a) * 108)], 16); elipse(cr, 0, 0, 16, 16); plano(cr, ROJO, 5)
        if cifra: texto(cr, cifra, 0, 62, 92, "cuerpo", ROJO, borde=0, fondo=0)
        if roto > 0:
            for i in range(3): L = 210 * rebote(roto); a = -.9 + .9 * i - .7; p = [(math.cos(a) * L * j / 7 + (18 if j % 2 else -18) * math.sin(a), math.sin(a) * L * j / 7 + (18 if j % 2 else -18) * math.cos(a)) for j in range(8)]; linea(cr, p, 18); linea(cr, p, 9, METAL)
            linea(cr, [(-90, -90), (-30, -20), (-60, 40), (20, 110)], 8)
def pulmon(cr, x, y, e, k, t, ex=1, expr="panico"):
    """Pulmón-globo con cara; k 0–1 cuánto está hinchado."""
    with en(cr, x, y, e * lerp(.78, 1.1, k), 0, ex): suave(cr, [(30, -330), (120, -290), (200, -120), (226, 90), (190, 230), (80, 236), (20, 170), (0, 20), (4, -200)]); vol(cr, (255, 140, 160), 12)
    ojos(cr, x + ex * 110 * e, y - 30 * e, 34 * e, expr, (0, 0), t, (255, 140, 160)); boca(cr, x + ex * 110 * e, y + 60 * e, 34 * e, expr, t)
def manaza(cr, x, y, e, k, t, g=0.0, expr="feliz", dedos=0.0):
    """Mano gigante con cara; k 0–1 = de coral a azul de frío; dedos = cuánto se mueven."""
    c = mez(PIELR, AZULADO, k)
    with en(cr, x, y, e, g):
        tubo(cr, [(0, 1200), (0, 700), (0, 160)], 170, BLANCO, 12)
        for i, (a, l) in enumerate(((-.34, 300), (-.11, 350), (.12, 330), (.36, 270))):
            with en(cr, 90 * (i - 1.5) * 1.05, -60, 1, a + dedos * .16 * math.sin(t * 9 + i)): caja(cr, -46, -l, 92, l + 60, 46); vol(cr, c, 11); caja(cr, -24, -l + 18, 48, 50, 20); vol(cr, cla(c, .5), 5, som=.1)
        with en(cr, 170, 90, 1, 1.0 + dedos * .12 * math.sin(t * 8)): caja(cr, -44, -230, 88, 260, 44); vol(cr, c, 11)
        caja(cr, -200, -90, 400, 330, 120); vol(cr, c, 12); ojos(cr, 0, 40, 46, expr, (0, 0), t, c); boca(cr, 0, 140, 44, expr, t)
        if k > .3:
            for i in range(6): cr.move_to(-150 + 56 * i, 222); cr.line_to(-116 + 56 * i, 222); cr.line_to(-133 + 56 * i, 222 + (60 + 34 * (i % 3)) * k); cr.close_path(); vol(cr, HIELO, 6)
def termo(cr, x, y, e, k, t, cifra):
    """Termómetro grande con cara; k 0–1 nivel."""
    with en(cr, x, y, e, .03 * math.sin(t * 9)):
        caja(cr, -58, -470, 116, 560, 58); vol(cr, BLANCO, 12); elipse(cr, 0, 130, 112, 112); vol(cr, BLANCO, 12); c = mez((40, 120, 255), ROJO, k); elipse(cr, 0, 130, 82, 82); vol(cr, c, 7); h = 70 + 400 * k; caja(cr, -24, 100 - h, 48, h, 20); plano(cr, c)
        for i in range(10): linea(cr, [(30, 10 - i * 46), (52, 10 - i * 46)], 7)
        ojos(cr, 0, 118, 28, "susto", (0, 0), t, c); boca(cr, 0, 170, 20, "susto", t)
        caja(cr, 84, -250, 300, 130, 30); vol(cr, INK, 8); texto(cr, cifra, 234, -186, 84, "cuerpo", (150, 230, 255), borde=0, fondo=0, maxw=270)
def anna_(cr, x, y, e, t, expr="normal", bata=False, **k):
    """La esquiadora (dibujo genérico): melena rubia, anorak violeta; de médica, bata blanca."""
    persona(cr, x, y, e, expr, k.pop("mira", (0, 0)), t, pelo=(255, 206, 90), peinado="largo", ropa=(246, 250, 255) if bata else (150, 80, 220), **k)
def sanitario(cr, x, y, e, t, i, expr="normal", **k):
    persona(cr, x, y, e, expr, k.pop("mira", (0, 0)), t, pelo=((60, 40, 30), (240, 170, 70), (150, 60, 40), (40, 40, 60))[i % 4], piel=(PIEL, (150, 94, 66), (230, 170, 120), (255, 210, 180))[i % 4], peinado=("corto", "moño", "rizos", "largo")[i % 4], ropa=((40, 190, 170), (60, 150, 240), (255, 120, 140), (120, 200, 90))[i % 4], gafas=i % 4 == 2, **k)
def placa(cr, s, x, y, tam, t, c=ROJO, k=1.0):
    """Bloque de hielo con una cifra dentro."""
    w = tam * (.62 * len(s) + .7)
    with en(cr, x, y, rebote(k)): caja(cr, -w / 2, -tam * .85, w, tam * 1.7, 40); vol(cr, (150, 224, 255), 12); caja(cr, -w / 2 + 26, -tam * .85 + 24, w * .34, 30, 15); plano(cr, BLANCO, 0, .8); texto(cr, s, 0, 6, tam, "cuerpo", c, fondo=.08)
def copos(cr, t, n=26, a=.9):
    g = np.random.default_rng(8)
    for i in range(n): u, v, r, s = g.random(), g.random(), g.uniform(5, 13), g.uniform(.05, .13); elipse(cr, u * W + 40 * math.sin(t + i), ((v + t * s) % 1) * H, r, r); plano(cr, BLANCO, 0, a)

# ---------- escenas ----------
@e2
def pregunta(cr, t, lt, d, q):
    """Gancho: en el primer fotograma ya se está hundiendo, con el agua saltando y el balón al lado."""
    k = clamp(.2 + lt / 1.5)
    with camara(cr, 1.06 + .1 * ease(lt / d), 540, 1080, .01 * math.sin(lt * 30) * (1 - ease(lt / 1.2))):
        capa(cr, lago_helado)
        hoyo(cr, 500, 1320, 350, lt, flota(500, 1320, 1.22, lt, "panico", (.5, -.1), hunde=lerp(0, 50, ease(lt / d)), organo="panico", mi=(-190, -470 + 26 * math.sin(lt * 15)), md=(190, -480 - 26 * math.sin(lt * 15)), codos=(-1, 1), cc=(0, 6 * math.sin(lt * 26))))
        balon(cr, 930, 1250 - 40 * abs(math.sin(lt * 4)), .82, lt * 1.4, lt, "susto", (-.8, .3)); salpica(cr, 500, 1290, k, 1.0); copos(cr, t)

@e2
def crujido(cr, t, lt, d, q):
    c = d * .66; k = clamp(lt / c)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1080, .012 * math.sin(lt * 38) * (lt > c * .7)):
        capa(cr, lago_helado, dx=-20 * k)
        x = lerp(250, 520, k); balon(cr, 850, 1300, .95, .3 * math.sin(lt * 2), lt, "picaro" if lt < c else "susto", (-.8, 0))
        if lt < c:
            grietas(cr, x, 1410, 460, 11, 3, ease((lt - .6 * c) / (c * .4))); rey(cr, x, 1400, 1.15, "feliz" if k < .7 else "susto", (.7, .1) if k < .7 else (.1, 1), lt, **{**paso(lt * 7, 56, 40, False), "mi": (-150, -250 - 170 * (k > .7)), "md": (190, -300 - 130 * (k > .7))}, organo="feliz" if k < .7 else "susto")
        else:
            u = (lt - c) / (d - c); y0 = 1390; dy = 0 if u < .3 else 1500 * (u - .3) ** 2                       # se queda un instante en el aire
            hoyo(cr, x, 1380, 330, lt, lambda c_: rey(c_, x, 1330 + dy, 1.15, "panico", (0, .8), lt, sombra_=False, organo="panico", mi=(-190, -480 + 20 * math.sin(lt * 30)), md=(190, -480 - 20 * math.sin(lt * 30)), codos=(-1, 1), pi=(-60 + 50 * math.sin(lt * 30), -20), pd=(60 - 50 * math.sin(lt * 30), -20)))
            salpica(cr, x, 1360, (u - .55) / .7, .9)
        copos(cr, t)
    rotulo(cr, "¡CRAC!", 540, 310, 170, "cuerpo", -.05, (lt - c * .74) / .25)

@e2
def trago(cr, t, lt, d, q):
    c1 = q_(q, 1)
    if lt < c1:
        with camara(cr, 1.05 + .09 * ease(lt / c1), 500, 1000, .008 * math.sin(lt * 30)):
            capa(cr, lago_helado); x, y, e = 430, 1500, 1.75; hin = ease(lt / 1.6)
            hoyo(cr, x, y, 470, lt, flota(x, y, e, lt, "panico", (.3, -.1), organo="panico", mi=(-170, -330), md=(170, -330), cc=(0, -14 * hin)), ry=120)
            bx, by = x + 12 * e, y + 262 * e - 448 * e
            for i in range(3):                                                 # tres litros de aire de camino a la boca
                f = clamp((lt - .5 - i * .55) / .75); px, py = lerp(980, bx + 30, ease(f)), lerp(560 + 230 * i, by, ease(f))
                if f < 1:
                    with en(cr, px, py, lerp(1.0, .3, f), .2 * math.sin(lt * 6 + i)): caja(cr, -34, -170, 68, 50, 10); vol(cr, AZUL, 8); suave(cr, [(-40, -124), (40, -124), (84, -60), (84, 130), (-84, 130), (-84, -60)]); vol(cr, (214, 246, 255), 10); caja(cr, -84, -20, 168, 90, 6); vol(cr, BLANCO, 7); texto(cr, "1 L", 0, 26, 76, "cuerpo", ROJO, borde=0, fondo=0)
            for i in range(4): f = (lt * 1.8 + i / 4) % 1; a = -.7 + .45 * i; linea(cr, [(bx + (120 + 260 * (1 - f)) * math.cos(a), by + (120 + 260 * (1 - f)) * math.sin(a)), (bx + (90 + 180 * (1 - f)) * math.cos(a), by + (90 + 180 * (1 - f)) * math.sin(a))], 12, BLANCO, f)
        rotulo(cr, "2–3 LITROS", 540, 310, 145, "cuerpo", -.03, (lt - .9) / .3, maxw=880)
    else:
        u = lt - c1
        with camara(cr, 1.05 + .08 * ease(u / (d - c1)), 540, 960, .01 * math.sin(u * 7)):
            capa(cr, bajo_hielo, dy=10 * math.sin(u * 2)); x, y, e = 520, 1440 + 20 * math.sin(u * 3), 1.2
            rey(cr, x, y, e, "panico", (.2, -.6), u, organo="panico", sombra_=False, incl=.1 * math.sin(u * 4), mi=(-190, -460 + 40 * math.sin(u * 8)), md=(190, -460 - 40 * math.sin(u * 8)), codos=(-1, 1), pi=(-70 + 34 * math.sin(u * 8), -10), pd=(70 - 34 * math.sin(u * 8), -30))
            bx, by = x + 12, y - 448 * e
            for i in range(9): f = (u * .8 + i / 9) % 1; elipse(cr, bx + 60 + 80 * math.sin(i * 2 + u * 3), by - 40 - 520 * f, 14 + 26 * f, 14 + 26 * f); vol(cr, (200, 246, 255), 6, som=.1)
            flecha(cr, 960, 1130, bx + 60, by + 20, .25, 54, (80, 200, 255), ease((u - .2) / .4))
        rotulo(cr, "¡AGUA!", 540, 310, 165, "cuerpo", .04, (u - .5) / .3)

@e2
def jadeo(cr, t, lt, d, q):
    k = .5 + .5 * math.sin(lt * TAU * 1.9); n = int(lerp(15, 40, ease((lt - .4) / (d * .55))))
    with camara(cr, 1.05 + .06 * ease(lt / d) + .012 * k, 540, 950):
        capa(cr, dentro_cuerpo, (70, 120, 230))
        linea(cr, [(540, 380), (540, 700)], 100); linea(cr, [(540, 380), (540, 700)], 78, (255, 200, 190)); [linea(cr, [(506, 460 + 56 * i), (574, 460 + 56 * i)], 10, osc((255, 200, 190), .3)) for i in range(5)]
        for sg in (-1, 1): linea(cr, [(540, 690), (540 + sg * 130, 800)], 74); linea(cr, [(540, 690), (540 + sg * 130, 800)], 54, (255, 200, 190)); pulmon(cr, 540 + sg * 50, 930, 1.25, k, lt, sg)
        for i in range(5): f = (lt * 1.9 + i / 5) % 1; f = f if math.cos(lt * TAU * 1.9) > 0 else 1 - f; elipse(cr, 540 + 14 * math.sin(i * 3), 390 + 300 * f, 14, 14); plano(cr, BLANCO, 5)
        with en(cr, 880, 1320, .72): caja(cr, -180, -110, 360, 220, 30); vol(cr, INK, 9); texto(cr, str(n), 0, -8, 190, "cuerpo", ROJO if n > 30 else AMARILLO, borde=0, fondo=0)
        rey(cr, 190, 1500, .72, "susto", (.7, -.6), lt, mi=(-150, -420), md=(150, -300 - 60 * k), organo="panico")
    rotulo(cr, "40 POR MINUTO", 540, 290, 122, "cuerpo", .03, (lt - d * .5) / .3, maxw=880)

@e2
def giro(cr, t, lt, d, q):
    c = d * .46
    if lt < c:
        with camara(cr, 1.05 + .08 * ease(lt / c), 540, 980):
            capa(cr, lago_helado); x, y = 540 + 5 * math.sin(lt * 40), 1420; sombra(cr, x, y + 6, 380); rey(cr, x, y - 30, 1.08, "panico", (.6 * math.sin(lt * 5), 0), lt, organo="panico", mi=(-140, -420), md=(140, -200), sombra_=False)
            caja(cr, x - 300, y - 990, 600, 990, 60); col(cr, (150, 226, 255), .42); cr.fill_preserve(); col(cr, INK); cr.set_line_width(14); cr.stroke(); caja(cr, x - 284, y - 974, 568, 958, 50); col(cr, BLANCO, .7); cr.set_line_width(9); cr.stroke()
            for a, b, l in ((-230, -880, 190), (-190, -900, 90), (150, -200, 150)): linea(cr, [(x + a, y + b + l), (x + a + l * .5, y + b)], 22, BLANCO, .8)
            for i in range(9): poli(cr, [(x - 270 + 62 * i, y - 4), (x - 226 + 62 * i, y - 4), (x - 248 + 62 * i, y + 40 + 20 * (i % 3))]); vol(cr, HIELO, 6)
            copos(cr, t)
        rotulo(cr, "¿CONGELADO?", 540, 310, 130, "cuerpo", -.03, (lt - .1) / .3, maxw=880)
    else:
        u = lt - c                                                            # la carrera: el frío llega el último, andando
        with camara(cr, 1.05 + .06 * ease(u / (d - c)), 540, 1040):
            capa(cr, lago_helado, dx=10)
            for xx in (150, 700): linea(cr, [(xx, 1330), (xx, 640)], 40); linea(cr, [(xx, 1330), (xx, 640)], 24, ROJO)
            caja(cr, 120, 560, 610, 140, 16); vol(cr, BLANCO, 11); [(cr.rectangle(134 + 58 * i, 574 + 56 * j, 58, 56), plano(cr, INK)) for i in range(10) for j in range(2) if (i + j) % 2]
            cubito(cr, lerp(1010, 800, u / (d - c)), 1360, 1.15, u, "chulo", (-.6, 0), u * 7); rey(cr, 330, 1410, 1.0, "duda", (.8, .1), u, mi=(-150, -240), md=(90, -330), gd="señala", ad=0, organo="normal")
        rotulo(cr, "EL ÚLTIMO", 540, 310, 145, "cuerpo", .03, (u - .15) / .3, maxw=880)

@e2
def reloj(cr, t, lt, d, q):
    T0 = (d * .6, d * .74, d * .87); on = sum(lt > a for a in T0); b = min([lt - a for a in T0 if lt > a] + [9])
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 980, .014 * math.sin(lt * 50) * (b < .25)):
        capa(cr, lago_helado)
        for i, (s, x, y, tam) in enumerate((("1", 180, 520, 170), ("10", 540, 520, 170), ("1", 900, 520, 170))):
            f = clamp((lt - T0[i]) / .22); yy = lerp(-200, y, f * f)
            if lt > T0[i]: placa(cr, s, x, yy, tam, lt, (ROJO, NARANJA, MORADO)[i])
            else: caja(cr, x - 112, y - 145, 224, 290, 40); col(cr, BLANCO, .35); cr.fill()
            if lt > T0[i]: texto(cr, ("MINUTO", "MINUTOS", "HORA")[i], x, yy + 205, 62, "cuerpo", BLANCO)
        rey(cr, 540, 1430, .84, "susto" if on else "duda", (0, -.8), lt, mi=(-150, -260 - 170 * (on > 0)), md=(150, -260 - 170 * (on > 0)), organo="susto", sombra_=True)
        copos(cr, t)

@e2
def minuto(cr, t, lt, d, q):
    k = ease(lt / d)
    with camara(cr, 1.05 + .07 * k, 520, 1040):
        capa(cr, lago_helado); x, y, e = 400, 1360, 1.2
        hoyo(cr, x, y, 340, lt, flota(x, y, e, lt * lerp(1.6, 1, k), "panico" if k < .35 else "agotado", (.4, 0), organo="panico" if k < .35 else "normal", mi=(-190, -300), md=(190, -300)))
        for i in range(3): f = (lt * 1.0 + i / 3) % 1; vaho(cr, x + 40, y - 190 * e, f, 1.2)
        crono(cr, 830, 900, 1.05, lt, k, "1:00" if k > .97 else f"0:{int(60 * k):02d}"); copos(cr, t)
    rotulo(cr, "1 MINUTO", 540, 310, 150, "cuerpo", -.03, (lt - .1) / .3)

@e2
def manos(cr, t, lt, d, q):
    k = ease((lt - .5) / (d * .5)); no = lt > d * .55
    with camara(cr, 1.05 + .07 * ease(lt / d), 560, 980):
        capa(cr, lago_helado)
        manaza(cr, 690, 1090, .95, k, lt, .05 * math.sin(lt * 3), "feliz" if k < .3 else "chulo" if no else "agotado", 1 - k)
        hoyo(cr, 230, 1420, 230, lt, flota(230, 1420, .84, lt, "enfado" if no else "susto", (.8, -.5), organo="panico", mi=(-150, -330), md=(180, -430), gd="señala", ad=-.5))
        bocadillo(cr, "¡AGARRA!", 280, 740, 92, (lt - .35) / .25, (-50, 150)) if not no else None; bocadillo(cr, "NO.", 300, 720, 130, (lt - d * .55) / .25, (190, 150), AZUL); copos(cr, t)
    rotulo(cr, "10 MINUTOS", 540, 310, 145, "cuerpo", .03, (lt - .1) / .3, maxw=880)

@e2
def sangre(cr, t, lt, d, q):
    c = d * .52
    if lt < c:
        with camara(cr, 1.05 + .07 * ease(lt / c), 540, 960):
            capa(cr, dentro_cuerpo, (240, 90, 70)); halo(cr, 540, 1060, 560, (255, 190, 60), .8)
            corazon(cr, 540, 760, 3.4, "feliz", lt)
            for i, (x, y) in enumerate(((150, 1130), (330, 1240), (760, 1240), (930, 1130), (165, 850), (915, 850))):    # los glóbulos se arriman a la estufa
                f = ease((lt - .12 * i) / .6); xx = lerp(x + (-500 if x < 540 else 500), x, f); r = 84; elipse(cr, xx, y + 8 * math.sin(lt * 6 + i), r * 1.1, r); vol(cr, (240, 50, 70), 10); ojos(cr, xx, y - 12, 24, "feliz", (0, 0), lt + i, ROJO); boca(cr, xx, y + 34, 22, "feliz", lt)
            for i, g in enumerate((-.5, .5)): 
                with en(cr, 540, 1360, 1, g): caja(cr, -170, -30, 340, 60, 26); vol(cr, MADERA2, 10)
            for i, (h, a) in enumerate(((300, ROJO), (220, NARANJA), (130, AMARILLO))): s = 20 * math.sin(lt * 14 + i); cr.move_to(540 - h * .4, 1330); cr.curve_to(540 - h * .5, 1330 - h * .5, 540 - h * .1 + s, 1330 - h * .6, 540 + s, 1330 - h); cr.curve_to(540 + h * .2 + s, 1330 - h * .6, 540 + h * .5, 1330 - h * .5, 540 + h * .4, 1330); cr.close_path(); vol(cr, a, 9 if i == 0 else 0, som=.2)
        rotulo(cr, "CALOR DENTRO", 540, 300, 122, "cuerpo", -.03, (lt - .2) / .3, maxw=880)
    else:
        u = lt - c; k = ease(u / .7)
        with camara(cr, 1.05 + .07 * ease(u / (d - c)), 540, 1000):
            capa(cr, lago_helado); x, y, e = 540, 1960, 1.9
            rey(cr, x, y, e, "susto", (-.5, .5), u, sombra_=False, mi=(-188, -330), md=(188, -330), gi="puño", gd="puño", guante=mez(PIELR, MADERA2, k), organo="panico")
            for sg in (-1, 1):                                                # dedos de tronco, con vetas y un brote
                for i in range(4):
                    with en(cr, x + sg * (188 * e + 10) + (i - 1.5) * 44, y - 365 * e, 1, (i - 1.5) * .17 + .03 * math.sin(u * 30 + i)): caja(cr, -25, -190 + 16 * abs(i - 1.5), 50, 210, 14); vol(cr, mez(PIELR, MADERA2, k), 9); linea(cr, [(-8, -130), (-4, -60), (-10, 0)], 5, osc(MADERA2, .5), k); elipse(cr, 0, -186 + 16 * abs(i - 1.5), 24, 11); vol(cr, (255, 214, 150), 6)
            copos(cr, t)
        rotulo(cr, "DE MADERA", 540, 310, 145, "cuerpo", .03, (u - .15) / .3, maxw=880)

@e2
def hora(cr, t, lt, d, q):
    k = ease(lt / d)
    with camara(cr, 1.05 + .08 * k, 480, 1060):
        capa(cr, lago_helado); col(cr, (50, 30, 130), .34 * k); cr.rectangle(-W, -H, 3 * W, 3 * H); cr.fill()
        x, y = 360, 1380; hoyo(cr, x, y, 320, lt, flota(x, y, 1.12, lt * .5, "agotado", (0, .5), hunde=26 * k, organo="agotado", mi=(-200, -270), md=(200, -270), gc=.16 * k + .03 * math.sin(lt * 2), cc=(10 * k, 14 * k)))
        cubito(cr, lerp(1040, 850, ease(lt / 1.2)), 1330, .95, lt, "picaro", (-.8, .1), lt * 7 if lt < 1.2 else 0); crono(cr, 800, 720, .8, lt, k, None, (190, 140, 255))
        for i in range(3): f = (lt * .5 + i / 3) % 1; texto(cr, "Z", x + 150 + 90 * f, y - 330 - 230 * f, 60 + 50 * f, "cuerpo", BLANCO)
        copos(cr, t, 40)
    rotulo(cr, "1 HORA", 540, 310, 160, "cuerpo", -.03, (lt - .1) / .3)

@e2
def duda(cr, t, lt, d, q):
    r = clamp((lt - d * .42) / .3)
    with camara(cr, 1.04 + .07 * ease(lt / d), 540, 980, .012 * math.sin(lt * 44) * (0 < r < 1)):
        capa(cr, laboratorio, 1230, (60, 190, 200))
        crono(cr, 540, 820, 1.15, lt, .25 + .1 * lt, None, roto=r); polvo(cr, 540, 880, r * .99, 1.6, BLANCO)
        sanitario(cr, 220, 1420, 1.05, lt, 2, "feliz" if r < .5 else "susto", mira=(.6, -.6), mi=(-150, -240), md=(150, -430)); persona(cr, 860, 1420, 1.05, "enfado", (-.7, -.4), lt, pelo=(230, 230, 240), bigote=True, ropa=(250, 160, 50), mi=(-160, -440 - 60 * ease(r) + 16 * math.sin(lt * 12)), md=(150, -240), gi="señala", ai=-2.4)
        rey(cr, 540, 1560, .66, "duda" if r < .5 else "susto", (0, -.8), lt, mi=(-140, -250), md=(140, -420))
    rotulo(cr, "NO ES EXACTO", 540, 310, 128, "cuerpo", .03, (lt - d * .45) / .3, maxw=880)

@e2
def anna(cr, t, lt, d, q):
    c1, c2 = d * .36, d * .66
    if lt < c1:
        k = lt / c1
        with camara(cr, 1.08, 540, 1000, -.03):
            capa(cr, cumbre, 1180); x, y = lerp(120, 640, k), lerp(980, 1300, k) + 8 * math.sin(lt * 14)
            for i in range(7): f = (lt * 2.6 + i / 7) % 1; elipse(cr, x - 120 - 230 * f, y - 20 - 90 * f * math.sin(i), 30 + 34 * f, 26 + 28 * f); plano(cr, BLANCO, 0, .9 * (1 - f))
            with en(cr, x, y, 1, .3):
                for dy in (0, 26): linea(cr, [(-210, 6 + dy), (190, 6 + dy), (240, -26 + dy)], 24, INK, curva=True); linea(cr, [(-210, 6 + dy), (190, 6 + dy), (240, -26 + dy)], 11, ROJO, curva=True)
                anna_(cr, 0, 0, .98, lt, "feliz", incl=.18, sombra_=False, mi=(-140, -190), md=(150, -190), cad=(-20, -180), mira=(.5, .2))
                for a in (-140, 150): linea(cr, [(a * .98, -200), (a - 150, 40)], 14); linea(cr, [(a * .98, -200), (a - 150, 40)], 6, METAL)
        rotulo(cr, "NORUEGA, 1999", 540, 310, 124, "cuerpo", -.03, (lt - .1) / .3, maxw=880)
    else:
        u = lt - c1; m = int(80 * ease((lt - c2) / (d - c2 - .3)))
        with camara(cr, 1.05 + .09 * ease(u / (d - c1)), 540, 900):
            capa(cr, bajo_hielo, 42, .3, dy=8 * math.sin(u * 1.6)); x, y, e = 540, 1430 + 12 * math.sin(u * 2), 1.12
            suave(cr, [(330, 590), (420, 700), (560, 740), (720, 700), (770, 590), (560, 560)]); vol(cr, (232, 252, 255), 9, d=.05)        # bolsa de aire bajo el hielo
            anna_(cr, x, y, e, u, "susto" if lt < c2 else "agotado", mira=(0, -.7), sombra_=False, mi=(-170, -600 + 8 * math.sin(u * 3)), md=(170, -600 - 8 * math.sin(u * 3)), codos=(-1, 1), pi=(-60 + 16 * math.sin(u * 3), -10), pd=(60 - 16 * math.sin(u * 3), -20))
            for i in range(6): f = (u * .4 + i / 6) % 1; elipse(cr, 200 + 130 * i, 1400 - 700 * f, 10 + 12 * f, 10 + 12 * f); col(cr, BLANCO, .8 * (1 - f)); cr.set_line_width(5); cr.stroke()
            rey(cr, 190, 1500, .62, "susto", (.8, -.5), u, sombra_=False, mi=(-150, -420), md=(150, -430))
        if lt < c2: rotulo(cr, "ATRAPADA", 540, 310, 145, "cuerpo", .03, (u - .1) / .3)
        else: rotulo(cr, f"{m} MINUTOS", 540, 310, 145, "cuerpo", -.03, (lt - c2) / .3, maxw=880)

@e2
def corazon_(cr, t, lt, d, q):
    p = lt > d * .3; k = 1 - ease((lt - d * .3) / (d * .5)); g = lerp(13.7, 37, k)
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 960):
        capa(cr, dentro_cuerpo, (60, 90, 210))
        corazon(cr, 300, 900, 3.5, "susto" if not p else "agotado", 0 if p else lt * 1.4, c=mez(AZULADO, (236, 30, 60), k))
        if p:
            for i in range(7): x = 120 + 60 * i; h = (50 + 34 * (i % 3)) * (1 - k); poli(cr, [(x - 22, 1010 + 60 * (1 - abs(i - 3) / 3) - 40), (x + 22, 1010 + 60 * (1 - abs(i - 3) / 3) - 40), (x, 980 + 60 * (1 - abs(i - 3) / 3) + h)]); vol(cr, HIELO, 6)
        P = [(-40, 1290)] + ([(100, 1290), (150, 1180), (200, 1390), (250, 1290)] if not p else []) + [(1120, 1290)]; linea(cr, P, 26); linea(cr, P, 13, (110, 255, 170))
        termo(cr, 625, 960, 1.0, (g - 10) / 28, lt, f"{g:.1f}°".replace(".", ",")); copos(cr, t, 20, .7)
    rotulo(cr, "SE PARÓ" if g > 14 else "13,7 °C", 540, 310, 150, "cuerpo", .03, (lt - d * .28) / .3)
globals()["sc_corazon"] = globals()["sc_corazon_"]

@e2
def equipo(cr, t, lt, d, q):
    c = d * .82; v = lt > c
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 980):
        capa(cr, hospital, 1230)
        for j, (yy, e, n, vel) in enumerate(((1250, .7, 7, 120), (1390, .92, 5, -150))):          # dos filas de relevos cruzándose
            for i in range(n):
                paso_ = 1500 / n; x = (i * paso_ + (lt if not v else c) * vel) % 1500 - 210; s = 1 if vel > 0 else -1; sanitario(cr, x, yy, e, lt, i + 2 * j, "feliz" if v else ("normal", "agotado", "enfado")[i % 3], mira=(s * .6, 0), flip=s < 0, **(dict(mi=(-140, -470 + 14 * math.sin(lt * 14 + i)), md=(140, -470), codos=(-1, 1)) if v else paso(lt * 8 + i, 60, 34)))
        with en(cr, 540, 660, 1.0):                                            # monitor
            caja(cr, -330, -190, 660, 370, 34); vol(cr, (70, 80, 130), 12); caja(cr, -296, -158, 592, 306, 20); vol(cr, (14, 40, 60), 8, brillo=False); cr.save(); caja(cr, -290, -152, 580, 294, 18); cr.clip(); f = (lt * .9) % 1
            P = [(-300, 60), (300, 60)] if not v else [(-300, 0), (-170, 0), (-130, -100), (-80, 90), (-40, 0), (90, 0), (130, -100), (180, 90), (220, 0), (300, 0)]; linea(cr, P, 14, (110, 255, 170))
            if not v: texto(cr, f"{min(9, 1 + int(9 * lt / c))} H", 0, -50, 130, "cuerpo", BLANCO, fondo=0, borde=0); elipse(cr, -290 + 580 * f, 60, 16, 16); plano(cr, BLANCO)
            cr.restore()
            if v: corazon(cr, 290, 130, 1.5 * rebote((lt - c) / .3), "feliz", lt)
        if v: rayos(cr, 540, 660, AMARILLO, .16, 14, lt * .4, 380)
        rey(cr, 540, 1520, .7, "feliz" if v else "duda", (0, -.7), lt, mi=(-150, -470 if v else -240), md=(150, -470 if v else -240), codos=(-1, 1) if v else (1, -1), organo="feliz" if v else "susto")
    rotulo(cr, "¡VOLVIÓ!" if v else "+100 PERSONAS", 540, 300, 150 if v else 122, "cuerpo", -.03, (lt - c if v else lt - .2) / .3, maxw=880)

@e2
def medica(cr, t, lt, d, q):
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 980):
        capa(cr, hospital, 1230)
        with en(cr, 760, 850, 1, .02 * math.sin(lt * 2)):                      # radiografía en la pantalla de luz
            caja(cr, -250, -300, 500, 580, 24); vol(cr, METAL, 12); caja(cr, -214, -264, 428, 508, 14); vol(cr, (30, 60, 130), 8, brillo=False); halo(cr, 0, -10, 260, (120, 210, 255), .6)
            linea(cr, [(0, -220), (0, 200)], 34, (226, 246, 255)); [linea(cr, [(0, -170 + 62 * i), (sg * 110, -190 + 62 * i), (sg * 150, -130 + 62 * i)], 20, (226, 246, 255), .95, True) for i in range(5) for sg in (-1, 1)]; corazon(cr, 46, -20, .95, "feliz", lt)
        anna_(cr, 400, 1410, 1.18, lt, "feliz", bata=True, mira=(.6, -.2), mi=(-140, -240), md=(196, -440 + 10 * math.sin(lt * 5)), gd="señala", ad=-.4)
        with en(cr, 400, 1410, 1.18): linea(cr, [(-40, -396), (-34, -300), (10, -280), (44, -310), (44, -396)], 16, INK, curva=True); linea(cr, [(-40, -396), (-34, -300), (10, -280), (44, -310), (44, -396)], 8, (60, 200, 200), curva=True); elipse(cr, 6, -272, 18, 18); vol(cr, METAL, 5)
        rey(cr, 860, 1480, .74, "feliz", (-.6, -.3), lt, organo="feliz", mi=(-170, -470 + 14 * math.sin(lt * 9)), md=(150, -250), codos=(-1, -1))
    rotulo(cr, "DRA. ANNA", 540, 310, 145, "cuerpo", .03, (lt - .3) / .3, maxw=880)

@e2
def final(cr, t, lt, d, q):
    """El frío, de villano a manta del cerebro; y vuelta al lago: el balón sigue ahí."""
    c = (d - 1.75) * .62
    if lt < c:
        k = ease((lt - .9) / .5)
        with camara(cr, 1.05 + .08 * ease(lt / c), 540, 960):
            capa(cr, dentro_cuerpo, (90, 110, 230)); halo(cr, 540, 900, 520, (190, 240, 255), .8)
            with en(cr, lerp(620, 660, k), 940 + 8 * math.sin(lt * 5), 1.45):
                for a, b, r in ((-110, -30, 80), (-40, -90, 84), (60, -90, 84), (120, -20, 78), (90, 60, 70), (0, 70, 84), (-90, 50, 74), (0, 0, 110)): elipse(cr, a, b, r + 9, r + 9); plano(cr, INK)
                for a, b, r in ((-110, -30, 80), (-40, -90, 84), (60, -90, 84), (120, -20, 78), (90, 60, 70), (0, 70, 84), (-90, 50, 74), (0, 0, 110)): elipse(cr, a, b, r, r); plano(cr, SESO)
                for l in ([(-150, -40), (-120, -70), (-90, -50), (-110, -20)], [(140, -50), (110, -70), (90, -40)], [(-130, 60), (-100, 40), (-80, 70)], [(-30, -140), (0, -110), (-10, -70)]): linea(cr, l, 9, osc(SESO, .4), .75, True)
                ojos(cr, 0, 0, 38, "feliz" if k > .5 else "susto", (0, 0), lt, SESO); boca(cr, 0, 74, 32, "feliz" if k > .5 else "susto", lt)
            cubito(cr, lerp(60, 270, k), 1330, 1.25, lt, "feliz" if k > .5 else "chulo", (.6, -.4), lt * 8 * (1 - k))
            if k > 0: x = lerp(300, 880, k); tubo(cr, [(400, 1080), (lerp(420, 640, k), 1200), (x, 1080)], 60, (120, 200, 246), 10); mano(cr, x, 1066, -.9, "abierta", (150, 224, 255), 1.3)
        rotulo(cr, "PROTECTOR", 540, 310, 145, "cuerpo", -.03, (lt - 1.6) / .3, maxw=880)
    else:
        u = lt - c; s = u > .9
        with camara(cr, 1.05 + .1 * ease(u / (d + 1.6 - c)), 620, 1100):
            capa(cr, lago_helado); balon(cr, 790, 1240 + 6 * math.sin(u * 4), 1.0, .25 * math.sin(u * 2), u, "picaro", (-.8, 0)); elipse(cr, 790, 1338, 100, 14); col(cr, (60, 120, 190), .4); cr.fill()
            suave(cr, [(-400, 2300), (-300, 1330), (100, 1350), (380, 1410), (560, 1600), (640, 2300)]); vol(cr, (250, 252, 255), 10, d=.02)       # orilla de nieve: esta vez no la pisa
            rey(cr, 270, 1460, 1.05, "duda" if s else "asco", (.9, 0), u, organo="susto", mi=(-100, -300), md=(100, -300), codos=(1, -1), cc=(4 * math.sin(u * 30), 0), gi="puño", gd="puño")
            with en(cr, 270, 1460, 1.05): cr.move_to(-130, -330); cr.curve_to(-60, -440, 60, -440, 130, -330); cr.line_to(150, -120); cr.curve_to(60, -96, -60, -96, -150, -120); cr.close_path(); vol(cr, (255, 170, 50), 10); [linea(cr, [(-140 + 6 * i, -290 + 60 * i), (140 - 6 * i, -290 + 60 * i)], 9, ROJO) for i in range(3)]          # manta
            copos(cr, t)
