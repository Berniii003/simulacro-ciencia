"""Short C8 de CUERPO EN JAQUE: ¿qué pasa si comes el chile que tumbó a su creador? Estilo VIVO (ESTILO.md) con el rey.
Contado con reloj: segundo 1 → minuto 1 → horas después. Mordisco → ×500 → fuego que no existe → alarma de 43 °C → sudor → nariz → leche → tripas → el creador (3 h 30 y el muro bajo la lluvia) → el caso de 2018 → el pájaro → cartel «TÚ NO» → bucle.
El Pepper X real es mostaza verdoso y arrugado; el Carolina Reaper, rojo con cola: por eso son dos chiles distintos."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C8_chile"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C8_chile_voz.json"
HOOK = "¿QUÉ PASA SI COMES EL CHILE QUE TUMBÓ A SU CREADOR?"
ACCENT = ("CHILE", "TUMBÓ")
ROOT = 52.0
SFX = {"numero": "hit", "fuego": "boom", "termo": "whoosh", "alarma": "hit", "sudor": "whoosh", "nariz": "whoosh", "leche": "whoosh", "horas": "whoosh", "creador": "hit", "muro": "whoosh", "trueno": "boom", "arterias": "whoosh", "pajaro": "whoosh", "semillas": "whoosh", "final": "hit"}
VIVO = True
PX = (222, 184, 36); REAPER = (232, 34, 38); JALA = (60, 160, 60); LECHE = (246, 250, 255); AGUA = (110, 206, 255); SESO = (255, 150, 180)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def q_(q, i): return q[i] if len(q) > i else 99

# ---------- piezas ----------
def chile(cr, x, y, e=1.0, g=0.0, t=0.0, c=PX, expr=None, mira=(0, 0), cola=False, mordido=0.0, liso=False):
    """Chile de ~260 px de alto con cara opcional. PX = Pepper X (arrugado) · REAPER con cola=True · liso = jalapeño."""
    with en(cr, x, y, e, g):
        if cola: linea(cr, [(0, 120), (14, 170), (52, 190)], 26, INK, curva=True); linea(cr, [(0, 120), (14, 170), (52, 190)], 14, c, curva=True)
        w = 0 if liso else 1
        P = [(-70, -110), (-104 - 6 * w, -70), (-90 + 12 * w, -30), (-104 * (1 if w else .8), 10), (-70, 50), (-62 - 8 * w, 86), (-10, 150), (34, 120), (66 + 8 * w, 70), (72, 40), (108 * (1 if w else .8), 0), (88 - 8 * w, -40), (104, -74), (68, -112), (0, -96)]
        suave(cr, P); vol(cr, c, 10, guarda=True); cr.save(); cr.clip()
        if w: [linea(cr, l, 7, osc(c, .35), .7, True) for l in ([(-80, -60), (-50, -36), (-74, -4)], [(84, -56), (58, -30), (80, 6)], [(-44, 70), (-16, 88), (-24, 116)], [(50, 60), (26, 80), (30, 104)])]
        if mordido > 0:
            for a, b, r in ((92, 60, 46), (60, 118, 46), (108, 6, 34), (14, 150, 40)): elipse(cr, a, b, r * mordido, r * mordido); plano(cr, (255, 244, 200), 8)
        cr.restore(); cr.new_path()
        suave(cr, [(-60, -104), (-84, -84), (-40, -92), (-14, -74), (14, -92), (44, -76), (84, -88), (50, -122), (0, -132)]); vol(cr, (70, 170, 70), 8); linea(cr, [(0, -124), (6, -160), (30, -186)], 30, INK, curva=True); linea(cr, [(0, -124), (6, -160), (30, -186)], 16, (70, 170, 70), curva=True)
        if expr: ojos(cr, 0, -30, 26, expr, mira, t, c); boca(cr, 2, 36, 26, expr, t)
def llama(cr, x, y, h, t=0.0, g=0.0, a=.42):
    """Llama con cuatro capas; base en (x, y), alto h."""
    for k, (c, q) in enumerate(((ROJO, 1), (NARANJA, .76), (AMARILLO, .5), ((255, 250, 214), .26))):
        with en(cr, x, y, 1, g):
            hh = h * q * (1 + .08 * math.sin(t * 17 + k)); w = h * a * q; s = math.sin(t * 13 + k * 1.3) * w * .35
            cr.move_to(0, 0); cr.curve_to(-w * 1.25, -hh * .06, -w * 1.1, -hh * .5, -w * .35 + s * .4, -hh * .66); cr.curve_to(-w * .3 + s, -hh * .8, s * .8, -hh * .9, s, -hh); cr.curve_to(w * .35 + s, -hh * .8, w * .3, -hh * .72, w * .5, -hh * .58); cr.curve_to(w * 1.2, -hh * .44, w * 1.2, -hh * .04, 0, 0); cr.close_path()
            if k == 0: vol(cr, c, 10, som=.2)
            else: plano(cr, c)
def fogonazo(cr, x, y, L, t, g=0.0):
    """Chorro de fuego que sale de una boca en la dirección g (0 = derecha)."""
    halo(cr, x + math.cos(g) * L * .5, y + math.sin(g) * L * .5, L * .8, (255, 170, 40), .55)
    for k, (c, q) in enumerate(((ROJO, 1), (NARANJA, .78), (AMARILLO, .54), ((255, 250, 214), .28))):
        with en(cr, x, y, 1, g):
            l = L * q; w = L * .3 * q; j = lambda i: math.sin(t * 19 + i * 2.1 + k) * w * .22
            cr.move_to(0, -14 * q); cr.curve_to(l * .3, -w * .5, l * .5, -w * 1.1 + j(0), l * .84, -w * 1.15 + j(1)); cr.curve_to(l * .74, -w * .7, l * .8, -w * .4, l * 1.02 + j(2), -w * .25); cr.curve_to(l * .86, 0, l * .9, w * .3, l * .96 + j(3), w * .7); cr.curve_to(l * .7, w * .7, l * .6, w * 1.2 + j(4), l * .56, w * 1.05); cr.curve_to(l * .4, w * .7, l * .2, w * .3, 0, 14 * q); cr.close_path()
            if k == 0: vol(cr, c, 10, som=.2)
            else: plano(cr, c)
def bola(cr, ps, c, w=9):
    """Une círculos (x, y, r) en una sola silueta con contorno (nubes, seso)."""
    for x, y, r in ps: elipse(cr, x, y, r + w, r + w); plano(cr, INK)
    for x, y, r in ps: elipse(cr, x, y, r, r); plano(cr, osc(c, .22))
    for x, y, r in ps: elipse(cr, x - r * .07, y - r * .1, r * .9, r * .88); plano(cr, c)
    for x, y, r in ps[:3]: elipse(cr, x - r * .3, y - r * .42, r * .36, r * .24); plano(cr, cla(c, .6), 0, .8)
def cerebro(cr, x, y, e, t, expr="panico", casco=True):
    with en(cr, x, y, e, .03 * math.sin(t * 9)):
        bola(cr, [(-110, -30, 80), (-40, -90, 84), (60, -90, 84), (120, -20, 78), (90, 60, 70), (0, 70, 84), (-90, 50, 74), (0, 0, 110)], SESO, 10)
        [linea(cr, l, 9, osc(SESO, .4), .75, True) for l in ([(-150, -40), (-120, -70), (-90, -50), (-110, -20)], [(140, -50), (110, -70), (90, -40)], [(-130, 60), (-100, 40), (-80, 70)], [(130, 50), (100, 40), (90, 74)], [(-30, 130), (0, 110), (30, 130)])]
        ojos(cr, 0, -4, 38, expr, (0, 0), t, SESO); boca(cr, 0, 74, 34, expr, t)
        if casco: cr.move_to(-150, -84); cr.curve_to(-130, -230, 130, -230, 150, -84); cr.close_path(); vol(cr, ROJO, 10); caja(cr, -190, -100, 380, 34, 17); vol(cr, osc(ROJO, .12), 9); poli(cr, [(-34, -110), (-40, -176), (0, -198), (40, -176), (34, -110)]); vol(cr, AMARILLO, 7)
def alarma(cr, x, y, e, t, on=0.0):
    """Alarma de incendios de pared: campana y palanca. on = 0–1 cuánto se ha tirado."""
    with en(cr, x, y, e, .035 * math.sin(t * 46) * (on > .9)):
        if on > .9: tiembla(cr, 0, -230, 190, -.9, .4, 3); tiembla(cr, 0, -230, 190, math.pi - .4, math.pi + .9, 3)
        elipse(cr, 0, -230, 160, 150); vol(cr, AMARILLO, 11); elipse(cr, 0, -230, 46, 44); vol(cr, METAL, 8)
        caja(cr, -210, -90, 420, 360, 30); vol(cr, ROJO, 12); caja(cr, -170, -52, 340, 110, 16); vol(cr, BLANCO, 8, som=.15); texto(cr, "43 °C", 0, 2, 84, "cuerpo", ROJO, borde=0, fondo=0)
        caja(cr, -120, 84, 240, 160, 14); vol(cr, (110, 14, 40), 8, brillo=False)
        a = lerp(0, 74, ease(on)); caja(cr, -96, 100 + a, 192, 44, 20); vol(cr, BLANCO, 8)
def termometro(cr, x, y, e, k, t, g=0.0):
    with en(cr, x, y, e, g):
        caja(cr, -44, -330, 88, 420, 44); vol(cr, BLANCO, 10); elipse(cr, 0, 130, 84, 84); vol(cr, BLANCO, 10); elipse(cr, 0, 130, 58, 58); vol(cr, ROJO, 6); hh = 90 + 270 * k; caja(cr, -17, 110 - hh, 34, hh, 14); plano(cr, ROJO)
        for i in range(8): linea(cr, [(20, 30 - i * 44), (40, 30 - i * 44)], 6)
        ojos(cr, 0, 122, 20, "chulo", (0, 0), t, ROJO)
def carton(cr, x, y, e, t, expr="chulo"):
    """Cartón de leche con cara."""
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 130); poli(cr, [(-100, -300), (-70, -380), (70, -380), (100, -300)]); vol(cr, (70, 150, 250), 9); caja(cr, -78, -410, 156, 40, 8); vol(cr, (90, 170, 255), 8); caja(cr, -100, -304, 200, 304, 10); vol(cr, LECHE, 10); suave(cr, [(-94, -6), (-94, -70), (-50, -100), (0, -66), (50, -100), (94, -60), (94, -6)]); vol(cr, (70, 150, 250), 6)
        ojos(cr, 0, -220, 30, expr, (0, 0), t, LECHE); boca(cr, 0, -150, 30, "picaro" if expr == "chulo" else expr, t)
def vaso(cr, x, y, e, t, c=AGUA, expr="agotado"):
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 120); poli(cr, [(-96, -260), (96, -260), (74, 0), (-74, 0)]); vol(cr, (224, 246, 255), 10, som=.12); poli(cr, [(-86, -190 + 8 * math.sin(t * 5)), (86, -190 - 8 * math.sin(t * 5)), (68, -10), (-68, -10)]); vol(cr, c, 5, som=.2); ojos(cr, 0, -130, 28, expr, (0, 0), t, c); boca(cr, 0, -66, 26, "triste", t)
def creador_(cr, x, y, e, t, expr, **k):
    """El cultivador (dibujo genérico): gorra naranja, barba y peto verde."""
    persona(cr, x, y, e, expr, k.pop("mira", (0, 0)), t, pelo=(150, 96, 60), barba=True, gorro="gorra", cg=(255, 130, 30), ropa=(60, 150, 90), **k)
def reaper_hombre(cr, x, y, e, t, expr, **k):
    persona(cr, x, y, e, expr, k.pop("mira", (0, 0)), t, pelo=(50, 34, 30), peinado="rizos", ropa=(250, 196, 40), **k)
def lagrimas(cr, x, y, t, e=1.0):
    for sg in (-1, 1):
        for i in range(3): f = (t * 1.8 + i / 3) % 1; elipse(cr, x + sg * (40 + 60 * f) * e, y + (10 + 160 * f * f) * e, 13 * e, 17 * e); vol(cr, AGUA, 5)
def boca_xy(x, y, e, m=0.0): return x + (6 + 12 * m) * e, y - 448 * e
def pajaro(cr, x, y, e, t, expr="feliz", vuela=False, pico=0.0, ex=1):
    """Cuitlacoche: pájaro marrón de pico curvo y ojos amarillos. pico = 0–1 abierto."""
    B = (190, 140, 96)
    with en(cr, x, y, e, 0, ex):
        poli(cr, [(-120, 10), (-300, 60), (-290, 100), (-90, 70)]); vol(cr, osc(B, .2), 9)
        if not vuela: [linea(cr, [(q, 110), (q + 6, 190), (q + 34, 196)], 12, NARANJA) for q in (-20, 34)]
        elipse(cr, 0, 20, 160, 120); vol(cr, B, 10); elipse(cr, 40, 60, 90, 64); vol(cr, (246, 222, 184), 0, som=.15); [(elipse(cr, 10 + 34 * i, 60 + 18 * (i % 2), 9, 7), plano(cr, osc(B, .3))) for i in range(4)]
        for s, dy, c in ((1, 26 * pico, osc((90, 80, 90), .2)), (-1, -20 * pico, (90, 80, 90))): cr.move_to(190, -110 + dy); cr.curve_to(260, -130 + dy, 310, -100 + dy, 330, -50 + dy * 1.6); cr.curve_to(280, -80 + dy, 240, -76 + dy, 190, -80 + dy); cr.close_path(); vol(cr, c, 7)
        elipse(cr, 130, -100, 96, 90); vol(cr, B, 10); ojos(cr, 146, -118, 27, expr, (.4, 0), t, B)
        a = -.5 + .9 * math.sin(t * 16) if vuela else .05 * math.sin(t * 5)
        with en(cr, -20, -10, 1, a): suave(cr, [(40, -10), (0, -60), (-120, -50), (-230, 10), (-150, 50), (-20, 50)]); vol(cr, osc(B, .15), 9); [linea(cr, [(-60 - 44 * i, 20), (-100 - 44 * i, 34)], 7, osc(B, .5)) for i in range(3)]
def raton(cr, x, y, e, t, ex=1):
    G = (170, 166, 196)
    with en(cr, x, y, e, 0, ex):
        sombra(cr, 0, 4, 130); linea(cr, [(-100, -20), (-190, -40), (-220, -130 + 20 * math.sin(t * 6))], 20, INK, curva=True); linea(cr, [(-100, -20), (-190, -40), (-220, -130 + 20 * math.sin(t * 6))], 9, ROSA, curva=True)
        elipse(cr, 0, -80, 120, 84); vol(cr, G, 9); [(elipse(cr, 60 + q, -210, 50, 52), vol(cr, G, 8), elipse(cr, 60 + q, -206, 28, 30), plano(cr, ROSA)) for q in (-54, 56)]
        elipse(cr, 80, -140, 88, 74); vol(cr, G, 9); ojos(cr, 84, -156, 23, "picaro", (.4, .3), t, G); elipse(cr, 160, -126, 15, 13); vol(cr, ROSA, 5)
        k = abs(math.sin(t * 16)); caja(cr, 96, -108, 40, 16 + 22 * k, 6); vol(cr, BOCA, 5, brillo=False); caja(cr, 104, -108, 24, 16, 4); plano(cr, BLANCO, 4)
        for i in range(5): f = (t * 2.4 + i / 5) % 1; elipse(cr, 130 + f * 90 * math.cos(i * 1.4), -70 + 80 * f, 8, 6); plano(cr, (250, 236, 190), 4)
def semilla(cr, x, y, e=1.0, g=0.0, brota=0.0):
    with en(cr, x, y, e, g):
        if brota > 0: linea(cr, [(0, 0), (4, -40 * brota), (0, -84 * brota)], 16, INK, curva=True); linea(cr, [(0, 0), (4, -40 * brota), (0, -84 * brota)], 8, (70, 170, 70), curva=True); [(elipse(cr, sg * 26 * brota, -88 * brota, 27 * brota, 14 * brota), vol(cr, (90, 200, 90), 5)) for sg in (-1, 1)]
        else: elipse(cr, 0, 0, 24, 20); vol(cr, (255, 236, 180), 6); linea(cr, [(-8, 4), (8, -6)], 4, osc((255, 236, 180), .4))
def cartel(cr, x, y, e, t, k=1.0, alto=0):
    """El cartel de la planta: «TÚ NO» con la cara del rey tachada."""
    with en(cr, x, y, e, .03 * math.sin(t * 3)):
        linea(cr, [(0, 0), (0, -260 - alto)], 44); linea(cr, [(0, 0), (0, -260 - alto)], 26, MADERA)
        with en(cr, 0, -420 - alto, rebote(k)): elipse(cr, 0, 0, 200, 200); vol(cr, ROJO, 12); elipse(cr, 0, 0, 158, 158); vol(cr, BLANCO, 8, som=.12); texto(cr, "TÚ NO", 0, 0, 120, "cuerpo", ROJO, borde=0, fondo=0, maxw=280)

# ---------- escenas ----------
@e2
def muerde(cr, t, lt, d, q):
    """Gancho: el rey ya está echando fuego en el primer fotograma; detrás, el creador cae de espaldas."""
    f = 1 + .12 * math.sin(lt * 9); k = ease((lt - 1.7) / .5)
    with camara(cr, 1.06 + .07 * ease(lt / d), 460, 1000, .008 * math.sin(lt * 34)):
        capa(cr, huerto, 1230)
        with en(cr, lerp(880, 1030, k), 1330 + 30 * k, 1, -k * TAU / 4 * .98): creador_(cr, 0, 0, .74, lt, "susto" if k < .1 else "agotado", mi=(-150, -330), md=(150, -330), sombra_=k < .5)
        polvo(cr, 760, 1390, (lt - 2.15) / .7, 1.4)
        x, y, e = 330, 1420, 1.2; bx, by = boca_xy(x, y, e, .3)
        rey(cr, x, y, e, "panico", (.3, -.2), lt, organo="panico", incl=-.06, mi=(-150, -300 + 14 * math.sin(lt * 16)), md=(176, -250), gd="agarra", ad=-.6)
        chile(cr, x + 226 * e, y - 330 * e, .95, .35 + .05 * math.sin(lt * 14), lt, mordido=1, expr="picaro", mira=(-.7, -.4))
        fogonazo(cr, bx, by + 6, 430 * f, lt, -.2)

@e2
def numero(cr, t, lt, d, q):
    k = ease(lt / 1.0); a = lerp(.0, -.2, rebote(k)) + .015 * math.sin(lt * 7)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 980):
        capa(cr, laboratorio, 1230, (150, 120, 240))
        poli(cr, [(540, 980), (450, 1330), (630, 1330)]); vol(cr, METAL, 11)
        with en(cr, 540, 985, 1, a):
            caja(cr, -420, -18, 840, 40, 16); vol(cr, AMARILLO, 10)
            g = np.random.default_rng(5); n = 9
            for fila in range(6):
                for i in range(n - fila - 2): chile(cr, 90 + fila * 26 + i * 54, -50 - fila * 46, .34, 1.4 + .5 * g.random(), c=JALA, liso=True)
            chile(cr, -330, -128, .8, 0, lt, expr="chulo", mira=(.6, 0))
        rey(cr, 880, 1460, .6, "susto", (-.4, -.9), lt, mi=(-150, -420), md=(150, -420))
    rotulo(cr, "×500", 540, 310, 170, "cuerpo", -.03, (lt - .3) / .3)

@e2
def fuego(cr, t, lt, d, q):
    f = ease(lt / .35)
    with camara(cr, 1.06 + .1 * ease(lt / d), 540, 900, .014 * math.sin(lt * 37)):
        capa(cr, cocina, 1230, (240, 90, 70))
        rayos(cr, 540, 1010, AMARILLO, .22, 14, lt * .5, 200)
        for i in range(7): llama(cr, 60 + i * 160, 1500 + 40 * (i % 2), 330 + 80 * (i % 3), lt + i)
        x, y, e = 480, 1960, 2.05; rey(cr, x, y, e, "panico", (.1, .1), lt, mi=(-150, -330), md=(150, -330), sombra_=False)
        bx, by = boca_xy(x, y, e, .1); fogonazo(cr, bx + 10, by + 20, 520 * f, lt, -.32)
    rotulo(cr, "SEGUNDO 1", 540, 310, 140, "cuerpo", .03, (lt - .1) / .3)

@e2
def termo(cr, t, lt, d, q):
    with camara(cr, 1.04 + .06 * ease(lt / d), 560, 980):
        capa(cr, cocina, 1230, (70, 170, 240))
        x, y, e = 330, 1410, 1.15
        rey(cr, x, y, e, "duda", (.8, -.2), lt, mi=(-140, -230), md=(180, -420), gd="agarra", ad=-.5)
        with en(cr, *boca_xy(x, y, e, .8), 1, .12 + .03 * math.sin(lt * 5)): caja(cr, 0, -13, 190, 26, 13); vol(cr, BLANCO, 7); caja(cr, 60, -5, 110, 10, 5); plano(cr, ROJO)
        termometro(cr, 800, 1050, 1.25, .34 + .008 * math.sin(lt * 4), lt, .03 * math.sin(lt * 2))
        for i in range(3): f = (lt * .7 + i / 3) % 1; llama(cr, 560 + i * 60, 960 - 260 * f, 90 * (1 - f), lt + i) if f < .95 else None
    rotulo(cr, "NI UN GRADO", 540, 310, 130, "cuerpo", -.03, (lt - 1.2) / .3, maxw=860)

@e2
def alarma_(cr, t, lt, d, q):
    c1 = q_(q, 1)
    if lt < c1:
        on = clamp((lt - 1.5) / .3)
        with camara(cr, 1.05 + .06 * ease(lt / c1), 540, 960, .012 * math.sin(lt * 40) * (on > .9)):
            capa(cr, dentro_cuerpo, (250, 90, 90))
            if on > .9: rayos(cr, 640, 760, AMARILLO, .25, 14, lt * 2, 230)
            alarma(cr, 640, 940, 1.15, lt, on)
            sube = 26 * math.sin(lt * 6) * (1 - on)
            chile(cr, 300, 1130 + sube + 60 * on, 1.15, .5 - .2 * on, lt, expr="picaro", mira=(.7, -.2)); tubo(cr, [(400, 1120 + sube + 60 * on), (480, 1190 + 40 * on), (560, 1080 + 86 * on)], 36, PX, 8); mano(cr, 572, 1080 + 86 * on, -.3, "agarra", PX)
            rey(cr, 900, 1470, .66, "duda" if on < .5 else "susto", (-.8, -.4), lt, mi=(-150, -260 - 180 * on), md=(150, -260 - 180 * on))
        rotulo(cr, "FALSA ALARMA", 540, 310, 130, "cuerpo", .03, (lt - 2.4) / .3, maxw=880)
    else:
        u = lt - c1
        with camara(cr, 1.05 + .07 * ease(u / (d - c1)), 540, 950):
            capa(cr, dentro_cuerpo, (120, 70, 220))
            cx = 500 + 60 * math.sin(u * 5); cerebro(cr, cx, 860 - 30 * abs(math.sin(u * 10)), 1.45, lt)
            for sg in (-1, 1): p = u * 10 + sg; tubo(cr, [(cx + sg * 70, 1040), (cx + sg * 90, 1120), (cx + sg * 70 + 50 * math.sin(p) * sg, 1230 - 30 * max(0, math.cos(p)))], 40, SESO, 8); zapato(cr, cx + sg * 70 + 50 * math.sin(p) * sg, 1250 - 30 * max(0, math.cos(p)), 0, ROJO)
            for sg in (-1, 1): tubo(cr, [(cx + sg * 190, 880), (cx + sg * 290, 840), (cx + sg * 300, 700 + 30 * math.sin(u * 18 + sg))], 36, SESO, 8); mano(cr, cx + sg * 300, 690 + 30 * math.sin(u * 18 + sg), -TAU / 4, "abierta", SESO, 1, sg)
            bocadillo(cr, "¡FUEGO!", 800, 520, 100, (u - .2) / .25, (-130, 120), ROJO)
            for i in range(4): f = (u * 1.2 + i / 4) % 1; linea(cr, [(120 + i * 240, 1380 - 20 * f), (190 + i * 240, 1380 - 20 * f)], 10, BLANCO, 1 - f)
globals()["sc_alarma"] = globals()["sc_alarma_"]

@e2
def sudor(cr, t, lt, d, q):
    k = ease(lt / d)
    with camara(cr, 1.04 + .06 * k, 540, 980):
        capa(cr, bano, 1230)
        x, y, e = 470, 1410, 1.2
        rey(cr, x, y, e, "agotado", (0, .2), lt, organo="panico", incl=.04 * math.sin(lt * 5), mi=(-170, -210), md=(170, -210), cc=(0, 6 * math.sin(lt * 5)))
        for i in range(12):                                                  # aspersores de sudor
            sg = -1 if i % 2 else 1; f = (lt * 1.1 + i / 12) % 1; vx = 120 + 40 * (i % 5); xx = x + sg * (110 + vx * f * 1.5); yy = y - 590 * e - 260 * f + 900 * f * f
            with en(cr, xx, yy, 1.1, sg * (.9 - 1.6 * f)): cr.move_to(0, -26); cr.curve_to(20, 4, 14, 20, 0, 20); cr.curve_to(-14, 20, -20, 4, 0, -26); cr.close_path(); vol(cr, AGUA, 5)
        elipse(cr, x, 1430, 240 + 240 * k, 34 + 26 * k); vol(cr, AGUA, 8, som=.15)
        with en(cr, 850, 1440, 1, .1 * math.sin(lt * 4)):                    # patito con casco de bombero en el charco
            elipse(cr, 0, -40, 84, 56); vol(cr, AMARILLO, 9); elipse(cr, 46, -120, 50, 48); vol(cr, AMARILLO, 9); poli(cr, [(86, -124), (130, -110), (86, -98)]); vol(cr, NARANJA, 6); elipse(cr, 56, -130, 8, 10); plano(cr, INK); cr.move_to(-8, -146); cr.curve_to(0, -206, 90, -206, 100, -146); cr.close_path(); vol(cr, ROJO, 7)
    rotulo(cr, "MINUTO 1", 540, 310, 145, "cuerpo", -.03, (lt - .1) / .3)

@e2
def nariz(cr, t, lt, d, q):
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 900):
        capa(cr, bano, 1230, (255, 170, 80))
        x, y, e = 430, 1990, 2.05; rey(cr, x, y, e, "asco", (.3, .2), lt, mi=(-150, -300), md=(150, -300), sombra_=False)
        nx, ny = x + 11 * e, y - 488 * e
        for sg in (-1, 1):
            L = 150 + 50 * math.sin(lt * 5 + sg); P = [(nx + sg * 16, ny + 14), (nx + sg * 26, ny + L * .5), (nx + sg * 30, ny + L)]
            linea(cr, P, 40, INK, curva=True); linea(cr, P, 24, (170, 240, 200), curva=True); elipse(cr, *P[-1], 22, 26); vol(cr, (170, 240, 200), 7)
        for i in range(3):
            f = (lt * .85 + i / 3) % 1; cx, cy = nx + 50 + 620 * f, ny + 60 - 260 * f + 620 * f * f
            if f > .06: chile(cr, cx, cy, .34 + .22 * f, lt * 7 + i, lt, expr="panico")
        lagrimas(cr, x + 8, y - 520 * e, lt, 1.7)
    rotulo(cr, "¡FUERA!", 540, 310, 150, "cuerpo", .03, (lt - .4) / .3)

@e2
def leche(cr, t, lt, d, q):
    k = ease((lt - 1.5) / .5)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 980):
        capa(cr, cocina, 1230, (120, 200, 120))
        for x, h, c, n in ((620, 90, (180, 196, 220), "2"), (870, 90 + 170 * k, AMARILLO, "1")): caja(cr, x - 115, 1380 - h, 230, h + 20, 10); vol(cr, c, 10); texto(cr, n, x, 1380 - h * .5 + 6, 70, "cuerpo", INK, borde=0, fondo=0)
        vaso(cr, 620, 1290, .86, lt, expr="feliz" if k < .3 else "agotado")
        carton(cr, 870, 1290 - 170 * k, .84, lt)
        if k > .5: rayos(cr, 870, 860, AMARILLO, .16, 14, lt * .6, 230)
        run = clamp(lt / 1.2); kw = paso(lt * 14) if run < 1 else dict(mi=(-140, -230), md=(176, -430 + 14 * math.sin(lt * 9)), gd="señala", ad=-.5)
        x = lerp(-60, 260, ease(run)); rey(cr, x, 1420, 1.0, "panico" if run < 1 else "duda" if k < .5 else "feliz", (.8, -.1), lt, **kw)
        if k < .5: bx, by = boca_xy(x, 1420, 1.0, .8); fogonazo(cr, bx, by, 170, lt, -.5)
    rotulo(cr, "GANA LA LECHE", 540, 310, 125, "cuerpo", -.03, (lt - 2.3) / .3, maxw=880)

@e2
def horas(cr, t, lt, d, q):
    """Corte del cuerpo: el rey tumbado en la gloria y el chile bajando por el tobogán de tripas."""
    k = clamp(lt / d)
    with camara(cr, 1.05 + .05 * k, 540, 960):
        capa(cr, dentro_cuerpo, (240, 110, 100))
        P = [(150, 500), (500, 520), (930, 600), (880, 800), (500, 780), (170, 860), (200, 1050), (560, 1050), (960, 1090)]
        linea(cr, P, 190, INK, curva=True); linea(cr, P, 168, (255, 150, 160), curva=True); linea(cr, [(a - 8, b - 14) for a, b in P], 110, (255, 184, 186), curva=True)
        for i in range(1, 8): a, b = P[i]; on = k * 8.2 > i; halo(cr, a, b - 130, 90, AMARILLO, .8) if on else None; caja(cr, a - 40, b - 150, 80, 62, 14); vol(cr, ROJO if on else (150, 60, 90), 7); elipse(cr, a, b - 154, 26, 22); vol(cr, AMARILLO if on else METAL, 6)
        s = k * (len(P) - 1.02); i = int(s); f = s - i; x, y = mez(P[i], P[i + 1], f); chile(cr, x, y - 10, .78, .5 * math.sin(lt * 5), lt, expr="picaro", mira=(.5, .5)); llama(cr, x - 60, y - 60, 110, lt, -.7)
        rey(cr, 540, 1510, .48, "feliz" if lt < 1.7 else "duda", (.5, -.6), lt, organo="feliz" if lt < 1.7 else "panico", mi=(-120, -400), md=(140, -260))
    rotulo(cr, "HORAS DESPUÉS", 540, 310, 125, "cuerpo", .03, (lt - .1) / .3, maxw=880)

@e2
def creador(cr, t, lt, d, q):
    k = ease((lt - 2.9) / .4)
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 980, .01 * math.sin(lt * 30) * k):
        capa(cr, huerto, 1230)
        x, y, e = 640, 1410, 1.15
        creador_(cr, x, y + 10 * k, e, lt, "agotado" if k < .5 else "panico", incl=-.2 * k, cad=(0, -215 + 34 * k), mi=(-150 + 110 * k, -240 - 30 * k), md=(150 - 110 * k, -240 - 20 * k), mira=(-.4, .3))
        if k < .5: llama(cr, x, y - 250 * e, 170 + 30 * math.sin(lt * 8), lt); fogonazo(cr, x - 8, y - 440 * e, 210, lt, 2.95)
        else: [linea(cr, [(x + sg * 190, y - 330 + j * 60), (x + sg * 230, y - 350 + j * 60), (x + sg * 250, y - 310 + j * 60), (x + sg * 300, y - 330 + j * 60)], 13, ROJO) for sg in (-1, 1) for j in range(3)]
        with en(cr, 220, 640, .85, .04 * math.sin(lt * 20)):                 # cronómetro
            caja(cr, -26, -230, 52, 60, 10); vol(cr, METAL, 8); elipse(cr, 0, 0, 180, 180); vol(cr, METAL, 12); elipse(cr, 0, 0, 146, 146); vol(cr, BLANCO, 7, som=.12); m = 210 * ease(lt / 2.4); a = -TAU / 4 + m / 60 * TAU; cr.move_to(0, 0); cr.arc(0, 0, 130, -TAU / 4, -TAU / 4 + clamp(m / 210) * TAU * .999); cr.close_path(); plano(cr, (255, 170, 120), 0, .8)
            linea(cr, [(0, 0), (math.cos(a) * 118, math.sin(a) * 118)], 14); texto(cr, f"{int(m // 60)}:{int(m % 60):02d}", 0, 66, 76, "cuerpo", ROJO, borde=0, fondo=0)
        rey(cr, 210, 1460, .74, "susto", (.8, -.3), lt, mi=(-150, -300), md=(150, -420))
    rotulo(cr, "CALAMBRES" if lt > 2.9 else "3 HORAS Y MEDIA", 540, 310, 125, "cuerpo", -.03, ((lt - 2.9) if lt > 2.9 else (lt - .4)) / .3, maxw=880)

@e2
def muro(cr, t, lt, d, q):
    with camara(cr, 1.05 + .07 * ease(lt / d), 560, 1040):
        capa(cr, lluvia_noche, 1230)
        for i in range(-1, 6): caja(cr, 330 + i * 160 - 20 + 0, 1130, 156, 110, 8); vol(cr, (226, 226, 240), 8); caja(cr, 250 + i * 160, 1240, 156, 120, 8); vol(cr, (206, 208, 230), 8)
        caja(cr, 130, 1080, 1100, 64, 14); vol(cr, (244, 244, 252), 10); [linea(cr, [(250 + i * 200, 1100), (300 + i * 200, 1120), (340 + i * 200, 1108)], 5, (170, 172, 200), curva=True) for i in range(5)]
        with en(cr, 330, 1052 + 4 * math.sin(lt * 7), 1, TAU / 4): creador_(cr, 0, 0, .92, lt, "agotado", sombra_=False, mi=(60, -270), md=(80, -180), pi=(-34, 0), pd=(40, 0), codos=(1, 1))
        bocadillo(cr, "¡AAAY!", 800, 730, 90, (lt - .7) / .25, (40, 130))
        rey(cr, 190, 1480, .84, "duda", (.7, -.3), lt, mi=(-140, -240), md=(176, -340), gd="puño", ad=-1.4)
        with en(cr, 190 + 178 * .84, 1480 - 356 * .84, 1, .05 * math.sin(lt * 3)):   # paraguas
            linea(cr, [(0, 40), (0, -420)], 24); linea(cr, [(0, 40), (0, -420)], 12, METAL); cr.move_to(-250, -330); cr.curve_to(-220, -560, 220, -560, 250, -330); [cr.curve_to(250 - 125 * i - 30, -372, 250 - 125 * i - 95, -372, 250 - 125 * (i + 1), -330) for i in range(4)]; cr.close_path(); vol(cr, (255, 90, 110), 10)
        g = np.random.default_rng(3)
        for i in range(80): a, b, v = g.random(), g.random(), g.uniform(1.3, 1.9); yy = ((b + lt * v) % 1) * 2000 - 40; xx = a * 1200 - 60 - yy * .06; linea(cr, [(xx, yy), (xx - 7, yy + 54)], 6, (190, 226, 255), .75)
    rotulo(cr, "1 HORA ASÍ", 540, 310, 135, "cuerpo", .03, (lt - .5) / .3, maxw=880)

@e2
def trueno(cr, t, lt, d, q):
    fl = lt > .9 and (lt * 1.7) % 1 < .35
    with camara(cr, 1.05 + .08 * ease(lt / d), 560, 960, .014 * math.sin(lt * 36) * fl):
        capa(cr, hospital, 1260)
        x, y, e = 600, 1410, 1.15
        if lt < 1.2: chile(cr, 860, 830, 1.0, .2 + .05 * math.sin(lt * 9), lt, c=REAPER, cola=True, expr="picaro", mira=(-.7, .3))
        reaper_hombre(cr, x, y, e, lt, "susto" if lt < .9 else "panico", mi=(-190, -520), md=(190, -520), ai=-1.2, ad=-1.94, codos=(1, -1), cc=(0, 10 * fl))
        with en(cr, x, 560 + 8 * math.sin(lt * 4), 1.15): bola(cr, [(-60, -30, 84), (50, -50, 92), (-150, 14, 66), (150, 10, 70), (0, 30, 80), (80, 30, 66), (-80, 34, 66)], (96, 84, 160), 10); ojos(cr, 0, 0, 34, "enfado", (0, .5), lt, (96, 84, 160)); boca(cr, 0, 62, 26, "enfado", lt)
        if fl:
            for dx, s in ((-150, 1), (150, -1)): p = [(x + dx, 660), (x + dx * .7 - 34, 740), (x + dx * .7 + 14, 744), (x + dx * .36, 850), (x + dx * .7 + 50, 716), (x + dx * .7 + 4, 716), (x + dx + 40, 660)]; poli(cr, p); vol(cr, AMARILLO, 10, som=.1)
            halo(cr, x, 800, 420, (255, 246, 170), .5)
        rey(cr, 180, 1470, .72, "susto", (.8, -.4), lt, mi=(-150, -420), md=(150, -420))
    rotulo(cr, "OTRO CASO REAL", 540, 310, 120, "cuerpo", -.03, (lt - .2) / .3, maxw=880)

@e2
def arterias(cr, t, lt, d, q):
    c1 = q_(q, 1); c2 = c1 + (d - c1) * .4
    if lt < c2:
        ap = ease(lt / 1.0) * (1 - ease((lt - c1) / 1.4))                     # 1 = estrechada
        with camara(cr, 1.05 + .06 * ease(lt / c2), 540, 900):
            capa(cr, dentro_cuerpo, (150, 80, 210))
            X = range(-80, 1200, 40); an = lambda x: 190 - 128 * ap * math.exp(-((x - 560) / 190) ** 2) + 6 * math.sin(lt * 6 + x / 90)
            sup = [(x, 860 - an(x)) for x in X]; inf = [(x, 860 + an(x)) for x in X][::-1]
            poli(cr, [(x, y - 44) for x, y in sup] + [(x, y + 44) for x, y in inf]); vol(cr, (244, 84, 104), 12, d=.05); poli(cr, sup + inf); vol(cr, (150, 20, 56), 9, brillo=False, som=.2)
            for i in range(9):
                f = ((lt * lerp(.32, .09, ap) + i / 9) % 1); x = -60 + 1240 * f; a = an(x); r = min(50, a * .62); y = 860 + (a - r) * .55 * math.sin(i * 2.4)
                elipse(cr, x, y, r * 1.12, r); vol(cr, (255, 70, 70), 7); ojos(cr, x, y - r * .1, r * .28, "panico" if ap > .5 else "feliz", (.5, 0), lt + i, (255, 70, 70)); boca(cr, x, y + r * .42, r * .24, "panico" if ap > .5 else "feliz", lt)
            if ap > .4: [flecha(cr, 560, 860 + sg * 400, 560, 860 + sg * (150 + 20 * math.sin(lt * 12)), 0, 50, AMARILLO, 1) for sg in (-1, 1)]
            rey(cr, 860, 1480, .74, "susto" if lt < c1 + .8 else "feliz", (-.5, -.7), lt, mi=(-170, -420 if lt < c1 + .8 else -500), md=(170, -300 if lt < c1 + .8 else -500))
        if lt < c1: rotulo(cr, "MÁS ESTRECHAS", 540, 310, 125, "cuerpo", .03, (lt - .4) / .3, maxw=880)
        else: rotulo(cr, "5 SEMANAS", 540, 310, 140, "cuerpo", -.03, (lt - c1 - .1) / .3, maxw=880)
    else:
        u = lt - c2                                                          # rueda de reconocimiento: el chile, sospechoso
        with camara(cr, 1.05 + .07 * ease(u / (d - c2)), 560, 960):
            capa(cr, laboratorio, 1230, (250, 170, 70))
            caja(cr, 390, 470, 620, 850, 10); vol(cr, (244, 246, 255), 10)
            for i in range(9): linea(cr, [(400, 560 + i * 90), (1000, 560 + i * 90)], 6 if i % 2 else 11, (150, 160, 200))
            sombra(cr, 700, 1320, 200); chile(cr, 700, 980, 1.75, .03 * math.sin(u * 3), lt, c=REAPER, cola=False, expr="duda", mira=(-.8 * math.cos(u * 2.4), 0))
            with en(cr, 700, 1225, 1, .02 * math.sin(u * 3)): caja(cr, -285, -62, 570, 124, 12); vol(cr, (44, 40, 66), 10); texto(cr, "SOSPECHOSO", 0, 0, 84, "cuerpo", BLANCO, borde=0, fondo=0, maxw=450); [mano(cr, sg * 290, 6, TAU / 2 if sg > 0 else 0, "agarra", REAPER, 1.0) for sg in (-1, 1)]
            rey(cr, 210, 1450, .92, "duda", (.8, -.2), lt, mi=(-140, -230), md=(170, -430), gd="agarra", ad=-.9)
            with en(cr, 210 + 196 * .92, 1450 - 452 * .92, 1, .5): linea(cr, [(0, 40), (0, 96)], 30); linea(cr, [(0, 40), (0, 96)], 16, MADERA); elipse(cr, 0, -26, 66, 66); col(cr, (200, 240, 255), .45); cr.fill(); elipse(cr, 0, -26, 66, 66); col(cr, INK); cr.set_line_width(24); cr.stroke(); elipse(cr, 0, -26, 66, 66); col(cr, AMARILLO); cr.set_line_width(11); cr.stroke()
        rotulo(cr, "PRIMER CASO", 540, 310, 135, "cuerpo", .03, (u - .1) / .3, maxw=880)

@e2
def pajaro_(cr, t, lt, d, q):
    k = clamp((lt - 1.3) / .3); m = (lt * 1.6) % 1
    with camara(cr, 1.04 + .08 * ease(lt / d), 600, 960):
        capa(cr, desierto, 1230)
        matachile(cr, 830, 1390, 1.35, REAPER, 7, 5)
        linea(cr, [(1120, 1010), (820, 990), (520, 1016)], 46, INK, curva=True); linea(cr, [(1120, 1010), (820, 990), (520, 1016)], 28, MADERA, curva=True)
        pajaro(cr, 760, 800 + 12 * abs(math.sin(lt * 10)), 1.15, lt, "chulo" if lt < 1.3 else "feliz", pico=abs(math.sin(lt * 10)), ex=-1)
        if m < .6: chile(cr, 760 - 330 * 1.15 - 40 + 90 * m, 770 - 8 * m, .42, 1.5, lt, c=REAPER)
        x, y, e = 220, 1440, .95; rey(cr, x, y, e, "duda" if lt < 1.3 else "susto", (.8, -.5), lt, mi=(-150, -250 - 170 * k), md=(150, -250 - 170 * k)); 
        for i in range(3): f = (lt * 1.1 + i / 3) % 1; bx, by = boca_xy(x, y, e, .8); elipse(cr, bx + 110 + 70 * f, by - 160 * f, 16 + 26 * f, 14 + 22 * f); col(cr, (120, 110, 140), .7 * (1 - f)); cr.fill()
    rotulo(cr, "NO LE PICA", 540, 310, 140, "cuerpo", -.03, (lt - 1.6) / .3, maxw=880)
globals()["sc_pajaro"] = globals()["sc_pajaro_"]

@e2
def semillas(cr, t, lt, d, q):
    m = clamp((lt - .55 * d) / .3)                                            # segunda parte: los ratones
    with camara(cr, 1.05 + .06 * ease(lt / d), lerp(400, 700, ease(m)), 1000):
        capa(cr, desierto, 1230)
        px = -80 + 940 * clamp(lt / (d * .75)); pajaro(cr, px, 720 + 40 * math.sin(lt * 4), .95, lt, "feliz", vuela=True)
        for i in range(4):
            x = 300 + i * 112; t0 = (x + 80) / 940 * d * .75; f = clamp((lt - t0) / .5)
            if lt > t0: semilla(cr, x, lerp(800, 1350, f * f), 1.2, lt * 6 * (1 - f)) if f < 1 else semilla(cr, x, 1350, 1.5, 0, rebote((lt - t0 - .5) / .4) if lt > t0 + .5 else .01)
        raton(cr, 850, 1390, 1.1, lt, -1)
        if m > 0: raton(cr, lerp(1300, 1010, ease(m)), 1470, .8, lt + .4, -1)
        for i in range(4): semilla(cr, 700 + i * 40, 1440 + 14 * (i % 2), .8, i)
        rey(cr, 130, 1480, .74, "feliz" if m < .5 else "asco", (.6, -.5 if m < .5 else 0), lt, mi=(-140, -250), md=(170, -440), gd="señala", ad=-.7 if m < .5 else 0)
    rotulo(cr, "ENTERAS" if m < .5 else "DESTROZADAS", 540, 310, 135, "cuerpo", .03, ((lt - .4) if m < .5 else (lt - .55 * d - .15)) / .3, maxw=880)

@e2
def final(cr, t, lt, d, q):
    """Cierra el bucle: mismo huerto y mismo mordisco del primer fotograma."""
    k = ease((lt - .5 * d) / .5); b = clamp((lt - .66 * d) / .3)
    with camara(cr, 1.04 + .09 * ease(lt / d), 460, 1000, .008 * math.sin(lt * 34) * (b > .5)):
        capa(cr, huerto, 1230)
        matachile(cr, 960, 1350, 1.1, PX, 6, 4); cartel(cr, 830, 1390, 1.0, lt, clamp((lt - .5) / .35), 235)
        x, y, e = 330, 1420, 1.2; ch = lerp(0, 1, k)
        rey(cr, x, y, e, "panico" if b > .3 else "picaro" if lt > .4 * d else "duda", (.6 if b < .3 else .3, -.2), lt, organo="panico" if b > .3 else "feliz", mi=(-150, -260 - 40 * b), md=(176, lerp(-250, -300, ch)), gd="agarra", ad=-.6)
        hx, hy = x + 226 * e - 60 * ch * (1 - b), y - (330 + 50 * ch * (1 - b)) * e; chile(cr, hx, hy, .95, .35, lt, mordido=1.0 if b > 0 else 0, expr="picaro", mira=(-.7, -.4))
        if b > 0: bx, by = boca_xy(x, y, e, .3); fogonazo(cr, bx, by + 6, 430 * rebote(b), lt, -.2)
