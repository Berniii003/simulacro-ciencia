"""Escenas del Short Y12: ¿y si un magnetar ocupara el lugar de la Luna? (estilo VIVO, ver ESTILO.md)
dumi lo vive desde la azotea de su edificio; la vecina del ático (rizos negros, gafas, jersey mostaza) y su gato reaccionan a su manera."""
import os, math
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["simulacro"]
from vivo_demo import tierra

NAME = "Y12_magnetar"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y12_magnetar_voz.json"
HOOK = "¿Y SI UN MAGNETAR OCUPARA EL LUGAR DE LA LUNA?"
ACCENT = ("BRÚJULA", "MAGNETAR", "IMÁN", "BILLONES", "ÁTOMOS", "NASA", "TARJETAS", "SOL", "CUATRO", "ARRIBA", "TRIZAS", "DOS", "MIL", "GALAXIA", "SEGUNDO", "ATMÓSFERA", "LUNA")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: LA PRÓXIMA SIMULACIÓN"
ROOT = 41.0
VIVO = True
SFX = dict(cielo="boom", que="whoosh", veces="pop", mil="hit", tarjeta="pop", giro="hit", peso="whoosh", tira="whoosh", arriba="boom", mares="whoosh",
           trizas="boom", aviso="pop", lejos="whoosh", flash="boom", aire="whoosh", final="pop")
e_ = esc(globals())
VEC = dict(pelo=(40, 26, 40), peinado="rizos", ropa=(240, 180, 40), gafas=True, piel=(200, 130, 90))
AZULM = (150, 230, 255)

# ---------- objetos de este vídeo ----------
def lineas_campo(cr, x, y, r, t, a=.6, n=5, inc=.35, c=AZULM, w=7):
    """Líneas de campo de dipolo (r = L·sen²θ) que giran con la estrella."""
    eje = inc * math.sin(t * 1.3) + .25
    for j in range(n):
        L = r * (2.2 + 1.5 * j)
        for s in (-1, 1):
            pts = []
            for i in range(41):
                th = .12 + (math.pi - .24) * i / 40; q = L * math.sin(th) ** 2
                px, py = s * q * math.sin(th), -q * math.cos(th)
                pts.append((x + px * math.cos(eje) - py * math.sin(eje), y + px * math.sin(eje) + py * math.cos(eje)))
            linea(cr, pts, w, c, a * (1 - .13 * j))
    return eje

def magnetar(cr, x, y, r, expr="enfado", t=0.0, mira=(0, 0), campo=True, haces=True, a=1.0):
    """El magnetar: bolita blanca azulada con cara de juguete, que gira, con líneas de campo y dos haces que barren el cielo."""
    eje = lineas_campo(cr, x, y, r, t, .55 * a) if campo else .25
    if haces:
        for s in (-1, 1):
            an = eje - math.pi / 2 + (0 if s > 0 else math.pi); L = r * 9
            poli(cr, [(x, y), (x + math.cos(an - .09) * L, y + math.sin(an - .09) * L), (x + math.cos(an + .09) * L, y + math.sin(an + .09) * L)]); col(cr, (200, 240, 255), .22 * a); cr.fill()
    halo(cr, x, y, r * 3.2, (140, 210, 255), .8 * a); halo(cr, x, y, r * 1.6, (230, 250, 255), .9 * a)
    elipse(cr, x, y, r, r); vol(cr, (205, 240, 255), max(5, r * .07), d=.16)
    cr.save(); elipse(cr, x, y, r * .95, r * .95); cr.clip()
    for i in range(3): an = t * 5 + i * TAU / 3; linea(cr, [(x + math.cos(an) * r * .2, y - r), (x + math.cos(an) * r * .5, y + r)], max(3, r * .06), (150, 200, 255), .5)
    cr.restore()
    ojos(cr, x, y - r * .12, r * .24, expr, mira, t, (205, 240, 255)); boca(cr, x, y + r * .36, r * .22, expr, t)

def movil(cr, x, y, e, t, loca=True, giro=0.0, pantalla=True):
    """Móvil con la brújula abierta. loca = la aguja da vueltas."""
    with en(cr, x, y, e, giro):
        caja(cr, -90, -170, 180, 340, 34); vol(cr, (50, 44, 80), 9); caja(cr, -74, -146, 148, 292, 18); plano(cr, (30, 40, 90), 5)
        if pantalla:
            elipse(cr, 0, -10, 62, 62); vol(cr, (240, 244, 255), 6, som=.2)
            for i in range(8): an = TAU * i / 8; linea(cr, [(math.sin(an) * 48, -10 - math.cos(an) * 48), (math.sin(an) * 56, -10 - math.cos(an) * 56)], 5)
            texto(cr, "N", 0, -90, 30, "simulacro", ROJO, fondo=.02)
            an = (t * 11 + 2.2 * math.sin(t * 3.1)) if loca else .05 * math.sin(t * 2)
            poli(cr, [(math.sin(an) * 50, -10 - math.cos(an) * 50), (math.cos(an) * 10, -10 + math.sin(an) * 10), (-math.cos(an) * 10, -10 - math.sin(an) * 10)]); vol(cr, ROJO, 4)
            poli(cr, [(-math.sin(an) * 50, -10 + math.cos(an) * 50), (math.cos(an) * 10, -10 + math.sin(an) * 10), (-math.cos(an) * 10, -10 - math.sin(an) * 10)]); vol(cr, BLANCO, 4)
            elipse(cr, 0, -10, 8, 8); plano(cr, INK)
            if loca: tiembla(cr, 0, -10, 90, -1.2, 1.2, 3, AMARILLO)

def luna(cr, x, y, r, expr="normal", t=0.0, mira=(0, 0)):
    """La Luna de siempre: piedra gris con cara."""
    halo(cr, x, y, r * 1.5, (230, 230, 255), .45); elipse(cr, x, y, r, r); vol(cr, (214, 210, 230), max(6, r * .06), d=.2)
    for a, b, q in ((-.4, -.3, .22), (.35, .25, .16), (-.1, .5, .12), (.5, -.45, .1)): elipse(cr, x + a * r, y + b * r, q * r, q * r * .85); vol(cr, (170, 164, 196), 4, som=0)
    ojos(cr, x, y - r * .1, r * .22, expr, mira, t, (214, 210, 230)); boca(cr, x, y + r * .34, r * .2, expr, t)

def gato(cr, x, y, e=1.0, t=0.0, expr="normal", mira=(0, 0), flip=False, erizo=0.0):
    """El gato de la vecina: naranja, cola en interrogación. erizo = pelo de punta."""
    c = (250, 150, 60)
    with en(cr, x, y, e, 0, -1 if flip else 1):
        sombra(cr, 0, 4, 110)
        for q in (-60, -30, 40, 70): tubo(cr, [(q, -50), (q, 0)], 22, osc(c, .1), 6)
        a = .4 * math.sin(t * 3); linea(cr, [(-80, -70), (-130, -150 - 30 * erizo), (-110 + 20 * math.sin(a), -200 - 40 * erizo)], 34, curva=True); linea(cr, [(-80, -70), (-130, -150 - 30 * erizo), (-110 + 20 * math.sin(a), -200 - 40 * erizo)], 20, c, curva=True)
        caja(cr, -100, -110, 200, 70, 34); vol(cr, c, 8)
        if erizo > 0: [linea(cr, [(-80 + i * 26, -108), (-80 + i * 26 + 6, -108 - 30 * erizo)], 9, c) for i in range(7)]
        with en(cr, 100, -130, 1, .08 * math.sin(t * 2)):
            for s in (-1, 1): poli(cr, [(s * 20, -40), (s * 56, -90), (s * 60, -20)]); vol(cr, c, 7)
            elipse(cr, 0, 0, 62, 54); vol(cr, c, 9); ojos(cr, 6, -8, 16, expr, mira, t, c); elipse(cr, 10, 18, 9, 7); plano(cr, ROSA)
            for s in (-1, 1): linea(cr, [(10 + s * 20, 24), (10 + s * 70, 18)], 3)

def azotea(cr, y=1240):
    """Azotea de noche: tejados violeta, antena, depósito de agua y tendedero."""
    noche_ciudad(cr, y - 60)
    cr.rectangle(-W, y, 3 * W, H); vol(cr, (150, 90, 180), 10, som=0, brillo=False)
    for i in range(14): linea(cr, [(i * 100 - 60, y + 4), (i * 100 - 20, H)], 4, (110, 60, 150), .5)
    caja(cr, 820, y - 330, 200, 260, 30); vol(cr, (90, 180, 220), 9); caja(cr, 800, y - 360, 240, 50, 20); vol(cr, (60, 140, 190), 8)
    for q in (840, 990): caja(cr, q, y - 80, 22, 90, 6); vol(cr, METAL, 6)
    linea(cr, [(-20, y - 380), (760, y - 420)], 5, (240, 240, 255), .9)
    for i, cc in enumerate(((255, 90, 120), (90, 200, 255), (255, 220, 80))): px = 150 + i * 200; caja(cr, px, y - 405 + i * -5, 110, 140, 14); vol(cr, cc, 7)

def barandilla(cr, y):
    caja(cr, -40, y - 16, W + 80, 30, 12); vol(cr, (255, 110, 160), 8)
    for i in range(-1, 12): caja(cr, i * 104 + 30, y + 10, 20, 230, 8); vol(cr, (230, 90, 140), 6)

def cajero(cr, x, y, t, error=True):
    """Cajero automático en la fachada."""
    caja(cr, x - 200, y - 520, 400, 520, 30); vol(cr, (60, 150, 210), 10)
    caja(cr, x - 150, y - 470, 300, 210, 16); plano(cr, (20, 30, 70), 6)
    if error: k = .6 + .4 * abs(math.sin(t * 8)); caja(cr, x - 130, y - 450, 260, 170, 10); plano(cr, (255, 60, 80), 0, k); texto(cr, "ERROR", x, y - 365, 70, "simulacro", BLANCO, fondo=.03)
    else: texto(cr, "HOLA", x, y - 365, 60, "simulacro", (120, 255, 200), fondo=.03)
    for i in range(3):
        for j in range(4): caja(cr, x - 110 + j * 58, y - 230 + i * 50, 44, 36, 8); vol(cr, (220, 230, 245), 4)
    caja(cr, x + 70, y - 110, 100, 20, 8); plano(cr, INK)

def tarjeta(cr, x, y, e, giro, t, chispa=True):
    with en(cr, x, y, e, giro):
        caja(cr, -110, -70, 220, 140, 18); vol(cr, (255, 200, 40), 7); caja(cr, -110, -36, 220, 30, 0); plano(cr, (30, 26, 50))
        caja(cr, -84, 10, 50, 38, 8); vol(cr, (230, 200, 120), 4)
        if chispa: tiembla(cr, 0, -21, 140, -.6, .6, 3, (150, 230, 255)); [linea(cr, [(-100 + i * 50, -21), (-80 + i * 50, -40 - 20 * math.sin(t * 20 + i)), (-60 + i * 50, -21)], 5, (150, 230, 255)) for i in range(4)]

def sol(cr, x, y, r, expr="normal", t=0.0, mira=(0, 0)):
    halo(cr, x, y, r * 1.8, (255, 210, 80), .8)
    for i in range(14): an = TAU * i / 14 + t * .3; poli(cr, [(x + math.cos(an - .12) * r * 1.02, y + math.sin(an - .12) * r * 1.02), (x + math.cos(an) * r * 1.35, y + math.sin(an) * r * 1.35), (x + math.cos(an + .12) * r * 1.02, y + math.sin(an + .12) * r * 1.02)]); vol(cr, (255, 170, 40), 5)
    elipse(cr, x, y, r, r); vol(cr, (255, 214, 60), max(6, r * .06), d=.16)
    ojos(cr, x, y - r * .1, r * .22, expr, mira, t, (255, 214, 60)); boca(cr, x, y + r * .34, r * .2, expr, t)

def galaxia(cr, x, y, r, t):
    """Vía Láctea en espiral, de juguete."""
    halo(cr, x, y, r * 1.2, (200, 140, 255), .5); g = np.random.default_rng(5)
    for b in range(2):
        for i in range(160):
            u = i / 160; an = b * math.pi + u * 3.4 * math.pi + t * .05; q = r * (.12 + .88 * u)
            px, py = x + math.cos(an) * q + g.normal(0, r * .05), y + math.sin(an) * q * .55 + g.normal(0, r * .03)
            s = 3 + 7 * (1 - u) * g.random(); elipse(cr, px, py, s, s); plano(cr, ((255, 240, 220), (200, 190, 255), (255, 170, 220))[i % 3], 0, .85)
    halo(cr, x, y, r * .28, (255, 240, 200), 1); elipse(cr, x, y, r * .12, r * .07); plano(cr, (255, 250, 230))

def radio(cr, x, y, e, t, pico=0.0):
    """Radio de radioaficionado con antena y una gráfica que se dispara."""
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 200)
        linea(cr, [(110, -200), (180, -460)], 10, METAL); elipse(cr, 180, -460, 14, 14); vol(cr, ROJO, 5)
        caja(cr, -200, -210, 400, 210, 24); vol(cr, (220, 120, 60), 10)
        caja(cr, -170, -180, 220, 120, 12); plano(cr, (20, 40, 40), 5)
        linea(cr, [(-160 + i * 10, -120 - (50 * pico * math.sin(i * 1.3 + t * 30) * math.exp(-((i - 10) / 6) ** 2) + 6 * math.sin(i + t * 9))) for i in range(21)], 5, (120, 255, 160))
        for q in (110, 160): elipse(cr, q, -120, 26, 26); vol(cr, METAL, 6)
        if pico > .3: tiembla(cr, 180, -460, 70, -1.2, 1.2, 3, AMARILLO)

def arbol_navidad(cr, x, y, e, t):
    with en(cr, x, y, e):
        caja(cr, -24, -40, 48, 40, 6); vol(cr, MADERA, 6)
        for i, w in enumerate((170, 130, 90)): poli(cr, [(-w, -40 - i * 110), (w, -40 - i * 110), (0, -200 - i * 110)]); vol(cr, (40, 160, 80), 8)
        for i in range(9): px, py = (-110 + (i * 53) % 220) * (1 - (i % 3) * .25), -70 - (i % 3) * 110 - 20; elipse(cr, px, py, 13, 13); vol(cr, ((255, 70, 90), (255, 220, 60), (90, 200, 255))[i % 3] if (i + int(t * 4)) % 2 else (255, 250, 220), 4)
        poli(cr, [(0, -440), (16, -404), (54, -404), (24, -382), (36, -346), (0, -368), (-36, -346), (-24, -382), (-54, -404), (-16, -404)]); vol(cr, AMARILLO, 5)

def calendario(cr, x, y, txt, ano, e=1.0, a=0.0):
    with en(cr, x, y, e, a):
        caja(cr, -170, -150, 340, 300, 24); vol(cr, BLANCO, 10); caja(cr, -170, -150, 340, 90, 24); vol(cr, ROJO, 10)
        for s in (-1, 1): caja(cr, s * 90 - 12, -180, 24, 70, 12); vol(cr, METAL, 6)
        texto(cr, txt, 0, 10, 80, "simulacro", (60, 40, 120), fondo=.03); texto(cr, ano, 0, 100, 60, "simulacro", ROJO, fondo=.03)

def casita(cr, x, y, e, giro=0.0, c=(255, 200, 90)):
    with en(cr, x, y, e, giro):
        caja(cr, -80, -120, 160, 130, 8); vol(cr, c, 8); poli(cr, [(-100, -116), (0, -200), (100, -116)]); vol(cr, (220, 60, 80), 8)
        caja(cr, -20, -60, 40, 70, 6); vol(cr, (110, 60, 40), 6); caja(cr, 30, -100, 34, 30, 4); plano(cr, (120, 200, 255), 4)

def pez(cr, x, y, e, t, c=(255, 140, 60)):
    with en(cr, x, y, e, .2 * math.sin(t * 6)):
        poli(cr, [(-60, 0), (-100, -30), (-100, 30)]); vol(cr, c, 5); elipse(cr, 0, 0, 64, 36); vol(cr, c, 6); ojos(cr, 30, -6, 9, "susto", (1, 0), t, c)

# ---------- escenas ----------
@e_
def brujula(cr, t, lt, d):
    """Gancho: la consecuencia ya está pasando. En la azotea, la aguja del móvil de dumi da vueltas; arriba, donde estaba la Luna, brilla el magnetar."""
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 900, .01 * math.sin(lt * 3)):
        capa(cr, azotea, dx=-10 * lt)
        magnetar(cr, 760, 430, 46, "enfado", t, (-.5, .6))
        gato(cr, 860, 1400, .8, t, "susto" if lt > 1.2 else "normal", (-.4, -.9), True, erizo=ramp(lt, 1.2, 1.8))
        dumi(cr, 360, 1420, 1.15, "duda" if lt < 1.4 else "susto", (.5, -.3) if lt < 1.4 else (.5, -.9), t, mi=(-120, -330), md=(110, -380 + 12 * math.sin(lt * 22)), gd="agarra", gi="abierta")
        movil(cr, 360 + 1.15 * 130, 1420 - 1.15 * 420, .55, t, giro=.08 * math.sin(lt * 20))
    movil(cr, 820, 1020, 1.1, t + .3, giro=-.12)       # primer término: la brújula en grande

@e_
def cielo(cr, t, lt, d):
    """Cambio de sitio: la Luna se aparta despidiéndose y el magnetar ocupa su órbita; dumi, diminuto sobre la Tierra, mira hacia arriba."""
    k = ramp(lt, .1, 1.6)
    with camara(cr, 1.0 + .06 * ease(lt / d), 540, 900):
        capa(cr, espacio, dx=-20 * lt)
        tierra(cr, 300, 1560, 430, -t * .2)
        dumi(cr, 330, 1132, .5, "susto", (.6, -.8), t, mi=(-150, -330), md=(150, -380))
        lx, ly = lerp(760, 1250, k), lerp(560, 300, k); luna(cr, lx, ly, 120, "duda", t, (-1, .4))
        magnetar(cr, 760, 600, 70 * ramp(lt, .7, 1.6) + 1, "enfado", t, (-.7, .6), a=ramp(lt, .7, 1.4))
        cr.new_path(); cr.arc(300, 1560, 1130, -1.4, -.2); col(cr, BLANCO, .25); cr.set_dash([24, 22]); cr.set_line_width(6); cr.stroke(); cr.set_dash([])
    rotulo(cr, "MAGNETAR", 540, 300, 110, "simulacro", -.03, (lt - .9) / .35)

@e_
def que(cr, t, lt, d):
    """Qué es: primero, del tamaño de una ciudad (el magnetar flota sobre un plano de ciudad con una regla); después, dumi le acerca un imán de nevera y el imán sale disparado."""
    if lt < 2.4:
        with camara(cr, 1.02 + .05 * ease(lt / 2.4), 540, 900):
            capa(cr, espacio, (30, 14, 110), (110, 40, 190), (230, 100, 170), 6)
            for i in range(9):
                for j in range(6): caja(cr, 120 + i * 96, 900 + j * 48 - (i % 3) * 10, 80, 40, 8); vol(cr, ((255, 150, 120), (120, 200, 255), (255, 220, 100))[(i + j) % 3], 5, brillo=False)
            magnetar(cr, 560, 820, 230, "chulo", t, (.3, .5), haces=False)
            caja(cr, 330, 1300, 460, 46, 10); vol(cr, AMARILLO, 7); [linea(cr, [(350 + i * 42, 1300), (350 + i * 42, 1322 - 10 * (i % 5 == 0))], 4) for i in range(11)]
            texto(cr, "20 KM", 560, 1225, 60, "simulacro", BLANCO)
            with en(cr, 900, 1350 + 14 * math.sin(lt * 2), 1, .1 * math.sin(lt)):
                dumi(cr, 0, 0, .65, "susto", (-.8, -.6), t, traje="astro", casco=True, sombra_=False, mi=(-140, -380), md=(140, -380))
        rotulo(cr, "UNA CIUDAD", 540, 300, 100, "simulacro", .03, (lt - .4) / .35)
    else:
        q = lt - 2.4; f = ramp(q, .3, 1.0)
        with camara(cr, 1.06, 540, 1000, .01 * math.sin(q * 30) * (q > .3)):
            capa(cr, espacio, (40, 14, 120), (140, 50, 200), (255, 120, 170), 8, dx=-30 * q)
            magnetar(cr, 830, 640, 150, "picaro", t, (-.8, .4))
            dumi(cr, 330, 1420, 1.1, "feliz" if q < .3 else "panico", (.6, -.4), t, traje="astro", mi=(-150, -300), md=(170 + 60 * f, -430 - 40 * f), gd="agarra" if q < .3 else "abierta")
            ix, iy = lerp(330 + 1.1 * 190, 760, f), lerp(1420 - 1.1 * 440, 700, f)
            with en(cr, ix, iy, 1, f * 9):
                linea(cr, [(-40, 30), (-40, -20), (40, -20), (40, 30)], 46, curva=False); linea(cr, [(-40, 30), (-40, -20), (40, -20), (40, 30)], 30, ROJO, curva=False)
                for s in (-1, 1): caja(cr, s * 40 - 16, 24, 32, 22, 4); vol(cr, METAL, 4)
        if q > .5: texto(cr, "¡ZAS!", 700, 1000, 90, "simulacro", AMARILLO, giro=.15)

@e_
def veces(cr, t, lt, d):
    """La comparación: la Tierra sostiene su imancito sudando; enfrente, el magnetar con un imán de herradura gigante. dumi hace de árbitro."""
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 950):
        capa(cr, espacio, (34, 14, 110), (120, 40, 190), (240, 100, 170), 11)
        tierra(cr, 290, 860, 150, t * .2); ojos(cr, 290, 830, 30, "agotado" if lt > 1 else "normal", (1, 0), t, (30, 140, 240)); gotas(cr, 380, 760, lt, 2, .7)
        with en(cr, 380, 1030, .45, -.3): linea(cr, [(-40, 30), (-40, -20), (40, -20), (40, 30)], 46); linea(cr, [(-40, 30), (-40, -20), (40, -20), (40, 30)], 30, ROJO)
        magnetar(cr, 820, 760, 110, "chulo", t, (-1, .2), haces=False)
        b = 1 + .06 * math.sin(lt * 8)
        with en(cr, 820, 1100, 1.6 * b, .1):
            linea(cr, [(-70, 60), (-70, -40), (70, -40), (70, 60)], 66, curva=False); linea(cr, [(-70, 60), (-70, -40), (70, -40), (70, 60)], 44, ROJO, curva=False)
            for s in (-1, 1): caja(cr, s * 70 - 24, 50, 48, 34, 6); vol(cr, METAL, 5)
        dumi(cr, 540, 1440, .95, "susto", (.6, -.6), t, mi=(-160, -400), md=(170, -420 + 30 * math.sin(lt * 10)), gd="señala", ad=-.8)
    rotulo(cr, "×1.000 BILLONES", 540, 290, 92, "simulacro", -.03, (lt - .3) / .35, maxw=900)

@e_
def mil(cr, t, lt, d):
    """A mil kilómetros: dumi astronauta se acerca flotando y sus átomos (dibujados alrededor) se estiran como puros; él se deforma con ellos."""
    k = ramp(lt, .3, d * .8)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 900):
        capa(cr, espacio, (30, 10, 90), (90, 30, 170), (200, 80, 170), 14, dx=-15 * lt)
        magnetar(cr, 180, 560, 110, "enfado", t, (1, .4))
        caja(cr, 240, 720, 360, 16, 8); plano(cr, BLANCO, 0, .5); texto(cr, "1.000 KM", 400, 670, 60, "simulacro", BLANCO)
        with en(cr, 720 - 40 * k, 1330, 1, .1 * math.sin(lt * 1.5)):
            cr.save(); cr.scale(1 - .25 * k, 1 + .25 * k)
            dumi(cr, 0, 0, .95, "susto" if k < .4 else "panico", (-.8, -.3), t, traje="astro", casco=True, sombra_=False, mi=(-200, -380), md=(160, -300))
            cr.restore()
        for i in range(6):
            ax, ay = 420 + (i % 3) * 230, 1000 + (i // 3) * 520 - 260 * (i // 3) + 40 * math.sin(lt * 2 + i)
            elipse(cr, ax, ay, 14, 14); vol(cr, (255, 120, 90), 4)
            for an in (0, TAU / 3, 2 * TAU / 3):
                with en(cr, ax, ay, 1, an * (1 - k) + .7 * k): elipse(cr, 0, 0, 54 + 30 * k, 22 * (1 - .75 * k) + 4); col(cr, (150, 230, 255), .8); cr.set_line_width(5); cr.stroke()
    rotulo(cr, "ÁTOMOS", 540, 300, 110, "simulacro", .03, (lt - .5) / .35)

@e_
def tarjeta_(cr, t, lt, d):
    """Las tarjetas: dumi mete la suya en el cajero y salta «ERROR»; la vecina, con el datáfono de la frutería, igual. Luego, la distancia: medio camino a la Luna."""
    if lt < 2.6:
        with camara(cr, 1.04 + .04 * ease(lt / 2.6), 540, 1050):
            capa(cr, noche_ciudad, 1240, dx=-8 * lt)
            cr.rectangle(-W, 1240, 3 * W, H); vol(cr, (100, 80, 150), 9, som=0, brillo=False)
            caja(cr, -20, 600, 1120, 650, 0); vol(cr, (255, 150, 110), 10, brillo=False)
            cajero(cr, 300, 1230, t, lt > .6)
            dumi(cr, 560, 1440, 1.05, "normal" if lt < .6 else "enfado", (-.7, -.2), t, mi=(-200, -420), md=(160, -300), gi="agarra", flip=False)
            tarjeta(cr, lerp(390, 420, ramp(lt, 0, .6)), 1440 - 1.05 * 420 - 30, .55, -.2, t, lt > .6)
            persona(cr, 880, 1440, .95, "normal" if lt < 1.2 else "susto", (-.3, -.3), t, mi=(-150, -330), md=(150, -300), **VEC)
            with en(cr, 880 - .95 * 160, 1440 - .95 * 340, .5, .2): caja(cr, -60, -100, 120, 200, 20); vol(cr, (60, 60, 80), 7); caja(cr, -44, -80, 88, 60, 8); plano(cr, (255, 60, 80) if lt > 1.2 else (120, 255, 200), 4)
    else:
        q = lt - 2.6; k = ramp(q, .1, 1.2)
        with camara(cr, 1.05, 540, 900):
            capa(cr, espacio, dx=-20 * q)
            tierra(cr, 180, 1000, 130, t * .2); luna(cr, 940, 1000, 60, "duda", t, (-1, 0))
            cr.new_path(); cr.move_to(320, 1000); cr.line_to(870, 1000); col(cr, BLANCO, .6); cr.set_dash([22, 18]); cr.set_line_width(7); cr.stroke(); cr.set_dash([])
            magnetar(cr, 560, 1000, 44, "picaro", t, (-1, 0), haces=False)
            for i in range(5): tarjeta(cr, 180 + math.cos(i * 1.3 + q) * 230, 1000 + math.sin(i * 1.3 + q) * 230, .35, i, t)
            dumi(cr, 180, 860, .32, "panico", (1, -.3), t, mi=(-150, -330), md=(150, -330))
        rotulo(cr, "½ CAMINO", 540, 300, 110, "simulacro", -.03, (q - .2) / .35)
sc_tarjeta = globals().pop("sc_tarjeta_")

@e_
def giro(cr, t, lt, d):
    """El giro: dumi tacha el imán en una pizarra… y una pesa gigantesca baja del cielo y le tapa con su sombra."""
    k = ramp(lt, .5, 1.8)
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 1000, .012 * math.sin(lt * 20) * k):
        capa(cr, azotea, dx=-8 * lt)
        caja(cr, 160, 700, 400, 320, 20); vol(cr, (50, 120, 90), 10)
        with en(cr, 360, 860, 1.1): linea(cr, [(-70, 60), (-70, -40), (70, -40), (70, 60)], 66, curva=False); linea(cr, [(-70, 60), (-70, -40), (70, -40), (70, 60)], 44, ROJO, curva=False)
        x1 = ramp(lt, 0, .6); linea(cr, [(200, 740), (200 + 320 * x1, 740 + 240 * x1)], 22, BLANCO, .9); linea(cr, [(520, 740), (520 - 320 * x1, 740 + 240 * x1)], 22, BLANCO, .9 * (x1 > .5))
        sombra(cr, 760, 1420, 260 * k + 20, .4 * k)
        dumi(cr, 700, 1420, 1.1, "chulo" if lt < .8 else "susto", (-.4, -.2) if lt < .8 else (.1, -1), t, mi=(-260, -480 + 20 * math.sin(lt * 9)), md=(150, -300), gi="señala", ai=-2.6)
        py = lerp(-300, 360, k)
        with en(cr, 760, py, 1):
            linea(cr, [(0, -200), (0, -900)], 12, METAL)
            poli(cr, [(-150, -200), (150, -200), (220, 140), (-220, 140)]); vol(cr, (70, 60, 90), 10); caja(cr, -50, -260, 100, 70, 30); vol(cr, (70, 60, 90), 8)
            texto(cr, "PESO", 0, -10, 80, "simulacro", AMARILLO)

@e_
def peso(cr, t, lt, d):
    """La báscula: en un plato, el magnetar diminuto; en el otro, un Sol y medio. Y la balanza, equilibrada. dumi no se lo cree."""
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 900):
        capa(cr, espacio, (40, 14, 100), (130, 40, 180), (255, 120, 150), 15, dx=-12 * lt)
        osc_ = .05 * math.sin(lt * 4) * math.exp(-lt * .6)
        caja(cr, 520, 760, 40, 520, 10); vol(cr, (255, 196, 20), 8); poli(cr, [(420, 1300), (660, 1300), (540, 1230)]); vol(cr, (255, 196, 20), 8)
        with en(cr, 540, 770, 1, osc_):
            caja(cr, -420, -14, 840, 28, 12); vol(cr, (255, 196, 20), 7)
            for s in (-1, 1):
                linea(cr, [(s * 400, 0), (s * 400 - 120, 260)], 5, METAL); linea(cr, [(s * 400, 0), (s * 400 + 120, 260)], 5, METAL)
                elipse(cr, s * 400, 270, 170, 34); vol(cr, METAL, 7)
        a, b = 770 + 400 * math.sin(osc_) + 270, 770 - 400 * math.sin(osc_) + 270
        magnetar(cr, 140, a - 70, 50, "chulo", t, (1, .3), haces=False, campo=False)
        sol(cr, 860, b - 150, 115, "susto", t, (-1, .3)); sol(cr, 980, b - 310, 65, "duda", t, (-1, .3))
        dumi(cr, 540, 1520, .85, "susto", (.0, -.9), t, mi=(-200, -420), md=(200, -420))
    rotulo(cr, "1,4 SOLES", 540, 290, 110, "simulacro", .03, (lt - .4) / .35)

@e_
def tira(cr, t, lt, d):
    """El tirón: la Tierra se estira hacia el magnetar; dumi, de pie en la cara que lo mira, con dos flechas: la Tierra tira poco, el magnetar cuatro veces más."""
    k = ramp(lt, .2, d)
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 950):
        capa(cr, espacio, (30, 12, 100), (110, 40, 180), (240, 100, 160), 16)
        magnetar(cr, 540, 300, 70, "enfado", t, (0, 1))
        cr.save(); cr.translate(540, 1500); cr.scale(1 - .05 * k, 1 + .12 * k); tierra(cr, 0, 0, 520, t * .1); cr.restore()
        dumi(cr, 540, 1500 - 520 * (1 + .12 * k) + 8, .7, "duda" if lt < 1.2 else "panico", (0, -1), t, mi=(-150, -450 - 40 * k), md=(150, -450 - 40 * k), incl=0)
        flecha(cr, 760, 1050, 760, 1150, 0, 26, (120, 220, 255), ramp(lt, .3, .8)); texto(cr, "×1", 860, 1100, 60, "simulacro", (120, 220, 255))
        flecha(cr, 320, 1000, 320, 640, 0, 50, ROJO, ramp(lt, .8, 1.5)); texto(cr, "×4", 190, 820, 90, "simulacro", ROJO)

@e_
def arriba(cr, t, lt, d):
    """Caes hacia arriba: dumi se despega de la azotea con el móvil, el gato y la ropa del tendedero; la vecina se agarra a la antena. Luego, la cámara sube con él."""
    if lt < 2.4:
        k = ramp(lt, .4, 2.4)
        with camara(cr, 1.05, 540, 1000, .015 * math.sin(lt * 25)):
            capa(cr, azotea, dx=-6 * lt)
            magnetar(cr, 760, 260, 60, "enfado", t, (-.4, .8))
            persona(cr, 900, 1420 - 30 * k, .95, "panico", (-.3, -.9), t, mi=(-130, -560), md=(-60, -580), incl=-.15, **VEC)
            caja(cr, 760, 700, 22, 740, 8); vol(cr, METAL, 6)
            dumi(cr, 380, 1420 - 380 * k, 1.1, "susto" if k < .3 else "panico", (.2, -1), t, mi=(-200, -540), md=(200, -540), pi=(-80, 40 * k), pd=(70, 60 * k), sombra_=k < .1)
            sombra(cr, 380, 1424, 140 * (1 - .6 * k), .5)
            gato(cr, 560, 1400 - 520 * k, .6, t, "panico", (0, -1), False, erizo=1)
            for i, cc in enumerate(((255, 90, 120), (90, 200, 255), (255, 220, 80))): caja(cr, 150 + i * 200 + 20 * math.sin(lt * 3 + i), 835 - 500 * ramp(lt, .2 + i * .2, 2.2), 110, 140, 14); vol(cr, cc, 7)
    else:
        q = lt - 2.4
        with camara(cr, 1.0 + .08 * ease(q / 2), 540, 900):
            capa(cr, noche_ciudad, 1700 + 500 * q, dy=0)
            magnetar(cr, 600, 230, 80 + 20 * q, "enfado", t, (0, 1))
            dumi(cr, 520, 1100 - 60 * q, 1.0, "panico", (0, -1), t, mi=(-220, -520), md=(220, -520), pi=(-100, 30), pd=(90, -20), sombra_=False, incl=.1 * math.sin(lt * 4))
            movil(cr, 830, 900 - 80 * q, .5, t, giro=q * 4)
            casita(cr, 200, 1500 - 160 * q, .8, .3 * q)
    texto(cr, "¡ARRIBA!", 540, 360, 100, "simulacro", AMARILLO, giro=-.05) if 1.2 < lt < 2.4 else None

@e_
def mares(cr, t, lt, d):
    """Detrás de ti: una columna de mar sube con peces, rocas y una casa; dumi, de espaldas a todo, sube delante."""
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 900, .01 * math.sin(lt * 2)):
        capa(cr, espacio, (30, 12, 100), (100, 40, 170), (220, 100, 170), 18, dy=60 * lt)
        cr.move_to(200, H + 50); cr.curve_to(260, 1200, 380, 700 - 100 * lt, 540, 300 - 60 * lt); cr.curve_to(700, 700 - 100 * lt, 820, 1200, 880, H + 50); cr.close_path(); vol(cr, (40, 150, 240), 10, d=.1)
        for i in range(10): f = (lt * .6 + i / 10) % 1; linea(cr, [(300 + i * 50, 1800 - 1400 * f), (330 + i * 50, 1760 - 1400 * f)], 8, (180, 240, 255), .7)
        for i in range(4): pez(cr, 380 + (i % 2) * 300, 1500 - i * 260 - 120 * lt, .8, t + i, ((255, 140, 60), (255, 220, 60), (255, 100, 160), (120, 255, 180))[i])
        roca(cr, 220, 900 - 150 * lt, 70, (150, 110, 200), 3); roca(cr, 890, 1200 - 130 * lt, 90, (170, 130, 210), 4)
        casita(cr, 760, 700 - 120 * lt, .9, .5 + .3 * lt)
        dumi(cr, 540, 1650 - 120 * lt, 1.0, "panico", (0, -1), t, mi=(-220, -520), md=(220, -520), sombra_=False, incl=.1 * math.sin(lt * 3))
    rotulo(cr, "MARES", 540, 300, 110, "simulacro", -.03, (lt - .4) / .35)

@e_
def trizas(cr, t, lt, d):
    """Hecha trizas: la Tierra se deshace en un chorro de pedazos que gira hacia el magnetar; dumi flota abrazado a su casita."""
    k = ramp(lt, .1, d)
    with camara(cr, 1.06 - .04 * ease(lt / d), 540, 900):
        capa(cr, espacio, (24, 10, 80), (90, 30, 160), (210, 80, 160), 19)
        magnetar(cr, 820, 520, 70, "chulo", t, (-1, .6))
        g = np.random.default_rng(8)
        for i in range(70):
            u = g.random(); an = -2.6 + u * 2.4 * k + .3 * g.normal(); q = 400 + 300 * u * k
            px, py = 820 + math.cos(an) * q * 1.1, 520 + math.sin(an) * q * .6 + 500 * (1 - u * k)
            r = 12 + 28 * g.random(); roca(cr, px, py, r, (84, 200, 70) if i % 4 == 0 else (30, 140, 240) if i % 4 == 1 else (170, 120, 90), i)
        cr.save(); cr.translate(320, 1250); cr.rotate(-.5); cr.scale(1 + .5 * k, 1 - .3 * k); tierra(cr, 0, 0, 260 * (1 - .4 * k), t * .3); cr.restore()
        grietas(cr, 320, 1250, 220, 9, 2, k)
        with en(cr, 640, 1400 + 20 * math.sin(lt * 2), 1, .2 * math.sin(lt)):
            casita(cr, 60, 0, .9, .2)
            dumi(cr, -100, 60, .8, "panico", (1, -.4), t, mi=(-150, -330), md=(90, -260), sombra_=False)
    rotulo(cr, "TRIZAS", 540, 300, 110, "simulacro", .03, (lt - .4) / .35)

@e_
def aviso(cr, t, lt, d):
    """27 de diciembre de 2004: salón con el árbol de Navidad; dumi con jersey y polvorón ve un fogonazo por la ventana. Después, el calendario."""
    fl = math.exp(-max(0, lt - 1.4) * 6) * (lt > 1.4)
    with camara(cr, 1.04 + .04 * ease(lt / d), 540, 1000, .01 * fl):
        grad(cr, 0, 1240, (180, 60, 110), (230, 100, 120), (255, 160, 130))
        for i in range(-1, 12): cr.rectangle(i * 110, 0, 48, 1240); plano(cr, BLANCO, 0, .06)
        caja(cr, 520, 380, 440, 420, 16); vol(cr, (255, 236, 214), 9); caja(cr, 544, 404, 392, 372, 8); plano(cr, mez((40, 24, 110), (255, 255, 255), fl), 6)
        if fl < .5: [(elipse(cr, 580 + (i * 71) % 330, 440 + (i * 43) % 300, 3, 3), plano(cr, BLANCO)) for i in range(14)]
        cr.rectangle(-W, 1240, 3 * W, H); vol(cr, (120, 60, 90), 9, som=0, brillo=False)
        arbol_navidad(cr, 220, 1300, 1.1, t)
        dumi(cr, 640, 1460, 1.05, "feliz" if lt < 1.4 else "susto", (.3, -.4), t, mi=(-160, -300), md=(140, -380 + 20 * math.sin(lt * 4)), gd="agarra")
        elipse(cr, 640 + 1.05 * 160, 1460 - 1.05 * 400, 26, 20); vol(cr, (240, 210, 150), 5)
        if fl > 0: halo(cr, 740, 590, 700, (220, 240, 255), .9 * fl)
        calendario(cr, 760, 1100, "27 DIC", "2004", .65 * ramp(lt, 2.4, 2.9) + .001, .06)
    rotulo(cr, "2004", 540, 260, 110, "simulacro", -.03, (lt - .4) / .35)

@e_
def lejos(cr, t, lt, d):
    """La otra punta de la galaxia: «TÚ» en un brazo de la Vía Láctea y el magnetar al otro lado; dumi recorre la línea con el dedo."""
    with camara(cr, 1.02 + .06 * ease(lt / d), 540, 900):
        capa(cr, espacio, (20, 8, 70), (70, 24, 140), (170, 60, 150), 20)
        galaxia(cr, 540, 760, 470, t)
        k = ramp(lt, .2, 1.4); x0, y0, x1, y1 = 260, 900, 820, 600
        cr.new_path(); cr.move_to(x0, y0); cr.line_to(lerp(x0, x1, k), lerp(y0, y1, k)); col(cr, AMARILLO); cr.set_dash([22, 16]); cr.set_line_width(8); cr.stroke(); cr.set_dash([])
        elipse(cr, x0, y0, 16, 16); vol(cr, (120, 220, 255), 5); texto(cr, "TÚ", x0, y0 + 60, 56, "simulacro", (120, 220, 255))
        magnetar(cr, x1, y1, 22, "enfado", t, (-1, .4), haces=False, campo=False)
        dumi(cr, 820, 1480, .72, "duda", (-.4, -.8), t, mi=(-190, -470), md=(150, -330), gi="señala", ai=-2.2)
    rotulo(cr, "OTRA PUNTA", 540, 300, 100, "simulacro", .03, (lt - .3) / .35)

@e_
def flash(cr, t, lt, d):
    """El fogonazo: el magnetar revienta en un destello; luego el Sol, agotado, empuja una carretilla con 150.000 años de energía y aun así pierde."""
    if lt < 2.2:
        f = math.exp(-lt * 1.6)
        with camara(cr, 1.06 + .04 * ease(lt / 2.2), 540, 800, 0, 14 * f * math.sin(lt * 60), 10 * f * math.cos(lt * 50)):
            capa(cr, espacio, (40, 14, 120), (150, 50, 200), (255, 120, 180), 21)
            rayos(cr, 540, 760, (230, 245, 255), .25 * (.4 + f), 20, lt * .4, 60)
            halo(cr, 540, 760, 900 * (.5 + f), (200, 235, 255), .9); magnetar(cr, 540, 760, 90, "enfado", t, (0, 0))
            with en(cr, 820, 1380, 1, -.2): dumi(cr, 0, 0, .9, "panico", (-.6, -.6), t, traje="astro", casco=True, sombra_=False, mi=(-200, -420), md=(-80, -440), incl=-.25)
        rotulo(cr, "< 1 SEGUNDO", 540, 300, 100, "simulacro", -.03, (lt - .3) / .35)
    else:
        q = lt - 2.2
        with camara(cr, 1.04, 540, 950):
            capa(cr, espacio, (40, 14, 110), (140, 50, 190), (255, 130, 160), 22, dx=-20 * q)
            sol(cr, 300, 900, 170, "agotado", t, (1, 0)); gotas(cr, 420, 760, q, 3, .8, (255, 220, 120))
            with en(cr, 560, 1180, 1, .05 * math.sin(q * 3)):
                poli(cr, [(-140, -120), (140, -120), (100, 20), (-100, 20)]); vol(cr, (230, 80, 80), 8); elipse(cr, 0, 60, 40, 40); vol(cr, INK, 5)
                for i in range(5): elipse(cr, -90 + i * 45, -140 - (i % 2) * 20, 40, 34); vol(cr, (255, 200, 60), 5)
            magnetar(cr, 860, 780, 60, "picaro", t, (-1, .3))
            dumi(cr, 820, 1480, .85, "duda", (-.6, -.6), t, mi=(-150, -300), md=(160, -300))
        rotulo(cr, "150.000 AÑOS", 540, 290, 100, "simulacro", .03, (q - .2) / .35, maxw=880)

@e_
def aire(cr, t, lt, d):
    """La atmósfera tiembla: en un monte, la radio de un radioaficionado se dispara; dumi y la vecina miran la gráfica. Arriba, el cielo ondula."""
    p = ramp(lt, .4, .9) * math.exp(-max(0, lt - .9) * .8)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        grad(cr, 0, 1240, (30, 16, 100), (110, 40, 170), (240, 110, 160))
        for j in range(5): linea(cr, [(-40 + i * 60, 260 + j * 90 + 30 * p * math.sin(i * .5 + lt * 8 + j)) for i in range(21)], 10, ((120, 255, 200), (180, 140, 255), (255, 140, 200))[j % 3], .55)
        for i in range(120): elipse(cr, (i * 97) % W, 700 + (i * 53) % 400, 2.5, 2.5); plano(cr, BLANCO, 0, .7)
        suave(cr, [(-W, H * 2), (-100, 1220), (300, 1120), (700, 1180), (1200, 1250), (2 * W, H * 2)]); vol(cr, (80, 160, 110), 10, som=0, brillo=False)
        radio(cr, 540, 1400, 1.0, t, p)
        dumi(cr, 230, 1460, .95, "susto" if p > .3 else "normal", (.8, -.3), t, mi=(-150, -300), md=(170, -380), gd="señala")
        persona(cr, 860, 1460, .9, "susto" if p > .3 else "normal", (-.8, -.6), t, mi=(-170, -330), md=(140, -300), **VEC)
    rotulo(cr, "ATMÓSFERA", 540, 210, 96, "simulacro", -.03, (lt - .3) / .35)

@e_
def final(cr, t, lt, d):
    """Cierre que enlaza con el gancho: la misma azotea, pero con la Luna de siempre; dumi mira la brújula, quieta… y el gato le guiña."""
    with camara(cr, 1.02 + .05 * ease(lt / d), 540, 900):
        capa(cr, azotea, dx=-6 * lt)
        luna(cr, 760, 430, 90, "feliz", t, (-.5, .6))
        gato(cr, 860, 1400, .8, t, "feliz" if lt < d * .7 else "picaro", (-.4, -.4), True)
        dumi(cr, 360, 1420, 1.15, "normal" if lt < 1.5 else "feliz", (.5, .3), t, mi=(-120, -330), md=(110, -380), gd="agarra")
        movil(cr, 360 + 1.15 * 130, 1420 - 1.15 * 420, .55, t, loca=False)
    movil(cr, 820, 1020, 1.1, t, loca=False, giro=-.12)
