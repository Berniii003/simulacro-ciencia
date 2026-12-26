"""Short C10 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si te quitas el casco en el espacio? Estilo VIVO (ESTILO.md) con el rey.
Por qué hierve la saliva (19 km bastan) → pulmones que trabajan al revés → caso real: la mano de Joe Kittinger, 16 de agosto de 1960, que se recuperó.
Ángulo distinto del Short de la Luna de SIMULACRO: aquí no salen el accidente de 1966 ni el frío; mandan los pulmones y la mano."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]; LABEL = C["LABEL"]; ENDCARD = C["ENDCARD"]
NAME = "C10_casco"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C10_casco_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI TE QUITAS EL CASCO EN EL ESPACIO?"
ACCENT = ("CASCO", "ESPACIO")
ROOT = 46.0
SFX = {"saliva": "whoosh", "altura": "whoosh", "tapa": "boom", "sangre": "whoosh", "pulmon": "hit", "robo": "whoosh", "viaje": "whoosh", "hincha": "whoosh", "globo": "whoosh", "guante": "hit", "mano": "whoosh", "salto": "boom", "normal": "whoosh", "piel": "whoosh", "final": "hit"}
VIVO = True
PIELR = (255, 128, 108); TRAJE = (240, 244, 252); SESO = (255, 150, 180); PULMON = (255, 140, 160); OXI = (90, 220, 255); LENGUA = (255, 104, 130); KIT = (240, 130, 40)

def e2(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def q_(q, i): return q[i] if len(q) > i else 99

# ---------- piezas ----------
def casco(cr, x, y, e=1.0, g=0.0, atras=False):
    """Casco de cristal con aro naranja. (x, y) = centro de la esfera."""
    with en(cr, x, y, e, g):
        elipse(cr, 0, 0, 205, 214); col(cr, (170, 236, 255), .24); cr.fill_preserve(); col(cr, INK); cr.set_line_width(26); cr.stroke_preserve(); col(cr, (232, 240, 252)); cr.set_line_width(12); cr.stroke()
        for a, b in ((.54, .67), (.70, .72)): cr.new_path(); cr.arc(0, 0, 168, TAU * a, TAU * b); col(cr, BLANCO, .9); cr.set_line_width(18); cr.stroke()
        caja(cr, -120, 178, 240, 50, 22); vol(cr, NARANJA, 9)
def astro(cr, x, y, e, expr, mira, t, con=False, **k):
    """El rey con traje espacial (la ventana de la barriga sigue ahí). con = casco puesto."""
    def cuello(cr): [linea(cr, [(sg * 58, -400), (sg * 64, -250)], 15, NARANJA) for sg in (-1, 1)]; caja(cr, -100, -426, 200, 44, 20); vol(cr, NARANJA, 8)
    d = dict(manga=TRAJE, pant=(206, 220, 244), zap=NARANJA, guante=(255, 150, 60), delante=cuello, sombra_=False); d.update(k); rey(cr, x, y, e, expr, mira, t, **d)
    if con: casco(cr, x, y - 596 * e, e)
def panza(k, t, expr="panico"):
    """Para delante=: la barriga del traje inflada como un balón, con su ventana. k 0–1."""
    def f(cr):
        elipse(cr, 0, -290, lerp(82, 178, k), lerp(108, 158, k)); vol(cr, TRAJE, 10); elipse(cr, 0, -290, 62, 66); vol(cr, AMARILLO, 8); elipse(cr, 0, -290, 49, 53); vol(cr, (120, 16, 48), 6, brillo=False); corazon(cr, 0, -292, .56, expr, t); caja(cr, -104, -436, 208, 44, 20); vol(cr, NARANJA, 8)
    return f
def hierve(cr, x, y, t, e=1.0):
    """Burbujas a los dos lados de la boca: no tapan los ojos."""
    for sg in (-1, 1): burbujas(cr, x + sg * 135 * e, y, t + sg * .3, 6, 34, 330 * e, 27 * e, v=1.5, semilla=5 + sg)
def flotando(t, f=1.0):
    """Postura de ingravidez que patalea."""
    s = math.sin(t * 5 * f); return dict(pi=(-86 + 26 * s, -26 + 16 * s), pd=(92 + 26 * s, -8 - 16 * s), codos=(-1, 1))
def burbujas(cr, x, y, t, n=8, ancho=120, alto=300, r=26, c=(214, 248, 255), v=1.0, semilla=2):
    """Burbujas que nacen en (x, y), suben, crecen y revientan."""
    g = np.random.default_rng(semilla)
    for i in range(n):
        a, b, z = g.random(), g.random(), g.uniform(.6, 1.2); f = (t * v * z + a) % 1; q = r * (.35 + f) * z; xx, yy = x + (b - .5) * ancho * 2 + 12 * math.sin(t * 6 + i), y - alto * f
        if f < .88: elipse(cr, xx, yy, q, q); vol(cr, c, 6, som=.18); elipse(cr, xx - q * .35, yy - q * .4, q * .24, q * .18); plano(cr, BLANCO)
        else: [linea(cr, [(xx + math.cos(w) * q * .8, yy + math.sin(w) * q * .8), (xx + math.cos(w) * q * 1.3, yy + math.sin(w) * q * 1.3)], 7, BLANCO) for w in [TAU * j / 6 for j in range(6)]]
def glob(cr, x, y, r, t, expr="feliz", c=(240, 46, 66), mira=(0, 0), g=0.0):
    """Glóbulo rojo con cara."""
    with en(cr, x, y, r / 100, g): elipse(cr, 0, 0, 112, 98); vol(cr, c, 11); elipse(cr, 0, 6, 78, 64); plano(cr, osc(c, .22), 0, .55); ojos(cr, 0, -14, 28, expr, mira, t, c); boca(cr, 0, 40, 27, expr, t)
def oxi(cr, x, y, r):
    elipse(cr, x, y, r, r); vol(cr, OXI, 8); texto(cr, "O2", x, y, r * .95, "cuerpo", BLANCO, borde=r * .16, fondo=0)
def pulmones(cr, x, y, e, t, expr="normal", mira=(0, 0), k=.5, antifaz=False, sombrero=False):
    """Los dos pulmones como un solo personaje con tráquea. k = 0–1 hinchado."""
    with en(cr, x, y, e):
        linea(cr, [(0, -420), (0, -190)], 84); linea(cr, [(0, -420), (0, -190)], 62, (255, 206, 196)); [linea(cr, [(-26, -390 + 48 * i), (26, -390 + 48 * i)], 9, osc((255, 200, 190), .3)) for i in range(4)]
        for sg in (-1, 1):
            linea(cr, [(0, -200), (sg * 90, -110)], 66); linea(cr, [(0, -200), (sg * 90, -110)], 46, (255, 206, 196))
            with en(cr, sg * 24, 0, lerp(.92, 1.08, k), 0, sg): suave(cr, [(0, -240), (90, -290), (200, -170), (262, 60), (250, 230), (120, 236), (10, 180), (-10, 0)]); vol(cr, PULMON, 12); [linea(cr, [(70 + 30 * i, -90 + 70 * i), (130 + 26 * i, -60 + 74 * i), (176 + 20 * i, -6 + 74 * i)], 8, osc(PULMON, .3), .55, True) for i in range(3)]
        if antifaz: suave(cr, [(-160, -40), (-90, -82), (0, -56), (90, -82), (160, -40), (110, 44), (0, 14), (-110, 44)]); vol(cr, INK, 8)
        ojos(cr, 0, -16, 52, expr, mira, t, PULMON); boca(cr, 0, 96, 50, expr, t)
def seso(cr, x, y, e, t, expr="feliz", c=SESO, mira=(0, 0)):
    with en(cr, x, y, e):
        B = ((-118, -24, 80), (-50, -88, 86), (56, -92, 88), (124, -20, 80), (92, 62, 72), (0, 74, 84), (-92, 56, 74), (0, 0, 112))
        for a, b, r in B: elipse(cr, a, b, r + 10, r + 10); plano(cr, INK)
        for a, b, r in B: elipse(cr, a, b, r, r); plano(cr, c)
        elipse(cr, -70, -104, 40, 20); plano(cr, cla(c, .6), 0, .8)
        for l in ([(-164, -30), (-130, -62), (-98, -40)], [(150, -48), (116, -72), (96, -36)], [(-140, 66), (-106, 42), (-86, 76)], [(-24, -150), (4, -118), (-8, -78)], [(130, 70), (104, 44), (84, 74)]): linea(cr, l, 9, osc(c, .4), .75, True)
        ojos(cr, 0, -4, 38, expr, mira, t, c); boca(cr, 0, 72, 32, expr, t)
def kit(cr, x, y, e, expr, mira, t, **k):
    """Joe Kittinger (dibujo genérico, con respeto): traje de presión naranja y casco blanco."""
    d = dict(pelo=(110, 60, 36), ropa=KIT, gorro="casco", cg=(236, 240, 250), guante=(90, 100, 130), zap=(70, 60, 80), pant=osc(KIT, .2)); d.update(k); persona(cr, x, y, e, expr, mira, t, **d)
def aerostato(cr, x, y, e, t):
    """Globo de helio plateado y alargado; (x, y) = donde cuelgan los cabos."""
    with en(cr, x, y, e, .02 * math.sin(t * 1.7)):
        for sg in (-1, 1): linea(cr, [(sg * 30, -230), (sg * 120, 0)], 8)
        cr.move_to(0, -200); cr.curve_to(-90, -360, -330, -520, -330, -760); cr.curve_to(-330, -1010, 330, -1010, 330, -760); cr.curve_to(330, -520, 90, -360, 0, -200); cr.close_path(); vol(cr, (226, 240, 255), 12, guarda=True); cr.save(); cr.clip()
        for q in (-190, -70, 70, 190): linea(cr, [(0, -200), (q * 1.25, -560), (q * 1.1, -960)], 7, (130, 160, 220), .7, True)
        cr.restore(); cr.new_path(); caja(cr, -40, -240, 80, 48, 12); vol(cr, ROJO, 8)
def barquilla(cr, x, y, e, dentro=None):
    """Góndola abierta con escalón; dentro(cr) dibuja al que va dentro (por detrás del panel)."""
    with en(cr, x, y, e):
        for sg in (-1, 1): linea(cr, [(sg * 170, -40), (sg * 120, -640)], 26); linea(cr, [(sg * 170, -40), (sg * 120, -640)], 12, METAL)
        linea(cr, [(-122, -640), (122, -640)], 28); linea(cr, [(-122, -640), (122, -640)], 13, METAL)
    if dentro: dentro(cr)
    with en(cr, x, y, e): caja(cr, -210, -190, 420, 210, 30); vol(cr, (60, 180, 190), 12); [(caja(cr, -180 + 130 * i, -150, 100, 100, 16), vol(cr, (BLANCO, AMARILLO, BLANCO)[i], 7, som=.2)) for i in range(3)]; caja(cr, -240, 6, 480, 36, 16); vol(cr, METAL, 9)
def manota(cr, x, y, e, k, t, expr="feliz", g=0.0, brazo=True):
    """Mano-personaje que se hincha como un globo; k 0–1. Dedos gordos, cada vez más cortos y redondos."""
    c = mez(PIEL, (255, 130, 130), k); a = lerp(1, 1.75, k)
    with en(cr, x, y, e, g):
        (caja(cr, -96, 150, 192, 900, 40), vol(cr, KIT, 12)) if brazo else None; caja(cr, -124, 150, 248, 84, 30); vol(cr, (90, 100, 130), 11)
        for i, (r, l) in enumerate(((-.42, 210), (-.14, 250), (.13, 240), (.4, 200))):
            with en(cr, (i - 1.5) * 74 * lerp(1, 1.42, k), -60 * lerp(1, 1.5, k), 1, r * lerp(1, 1.25, k) + .03 * math.sin(t * 20 + i) * k): w = 76 * a; caja(cr, -w / 2, -l, w, l + 60, w / 2); vol(cr, c, 11); caja(cr, -w * .24, -l + 14, w * .48, 44, 18); vol(cr, cla(c, .5), 5, som=.1)
        with en(cr, 130 * lerp(1, 1.35, k), 50, 1, 1.05): w = 80 * a; caja(cr, -w / 2, -190, w, 230, w / 2); vol(cr, c, 11)
        elipse(cr, 0, 40, 160 * lerp(1, 1.5, k), 150 * lerp(1, 1.36, k)); vol(cr, c, 12); ojos(cr, 0, 14, 44, expr, (0, 0), t, c); boca(cr, 0, 106, 42, expr, t); rubor(cr, 0, 70, 110 * lerp(1, 1.3, k))
def chorro(cr, x, y, a, L, t, n=6, c=BLANCO):
    """Fuga de aire a presión en la dirección a."""
    for i in range(n): f = (t * 2.6 + i / n) % 1; b = a + .22 * math.sin(i * 2.3); elipse(cr, x + math.cos(b) * L * f, y + math.sin(b) * L * f, 16 + 44 * f, 14 + 36 * f); plano(cr, c, 0, .85 * (1 - f))

# ---------- escenas ----------
@e2
def casco_(cr, t, lt, d, q):
    """Gancho: el casco ya ha salido volando y la lengua ya burbujea."""
    with camara(cr, 1.07 + .13 * ease(lt / d), 520, 1000, .02 * math.sin(lt * 1.6)):
        capa(cr, orbita, dx=-14 * lt); x, y, e = 480, 1450 + 14 * math.sin(lt * 3), 1.24
        astro(cr, x, y, e, "panico", (.5, -.4), lt, organo="panico", incl=.07 * math.sin(lt * 2), mi=(-196, -470 + 30 * math.sin(lt * 14)), md=(200, -500 - 24 * math.sin(lt * 14)), **flotando(lt))
        bx, by = x + 14 * e, y - 440 * e; suave(cr, [(bx - 34, by), (bx + 34, by), (bx + 44, by + 90), (bx + 8, by + 128 + 6 * math.sin(lt * 20)), (bx - 36, by + 92)]); vol(cr, LENGUA, 9); [(elipse(cr, bx + a, by + b + 5 * math.sin(lt * 18 + a), z, z), vol(cr, (214, 248, 255), 5, som=.15)) for a, b, z in ((-26, 40, 15), (20, 66, 18), (-8, 100, 13), (30, 24, 11))]; hierve(cr, bx, by + 60, lt + .5, 1.1)
        k = .25 + lt / d; casco(cr, lerp(760, 960, k), lerp(840, 420, k), lerp(.82, .62, k), .5 + 1.6 * k)
        for i in range(6): f = (lt * 1.6 + i / 6) % 1; elipse(cr, x + 130 + 260 * f, y - 560 * e + 60 * math.sin(i * 2) - 160 * f, 18 + 34 * f, 16 + 28 * f); plano(cr, BLANCO, 0, .8 * (1 - f))
globals()["sc_casco"] = globals()["sc_casco_"]

@e2
def saliva(cr, t, lt, d, q):
    c = d * .48
    if lt < c:                                                                 # primer plano: la lengua es una sartén con burbujas
        with camara(cr, 1.05 + .1 * ease(lt / c), 540, 1000, .008 * math.sin(lt * 30)):
            capa(cr, dentro_cuerpo, (200, 50, 90))
            for i in range(6): caja(cr, 90 + 154 * i, 430, 140, 190 - 26 * abs(i - 2.5), 40); vol(cr, BLANCO, 11, som=.2)
            suave(cr, [(170, 2100), (120, 1300), (250, 960), (540, 900), (830, 960), (960, 1300), (910, 2100)]); vol(cr, LENGUA, 14, d=.06); linea(cr, [(540, 1420), (540, 1900)], 12, osc(LENGUA, .3), .6)
            ojos(cr, 540, 1130, 78, "panico", (.5 * math.sin(lt * 9), -.5), lt, LENGUA); boca(cr, 540, 1300, 74, "panico", lt)
            burbujas(cr, 540, 1010, lt + .4, 15, 340, 430, 50, v=1.1)
        rotulo(cr, "¡HIERVE!", 540, 300, 150, "cuerpo", -.04, (lt - .1) / .3)
    else:
        u = lt - c                                                             # el termómetro no se entera
        with camara(cr, 1.05 + .07 * ease(u / (d - c)), 540, 980):
            capa(cr, orbita, 1500); x, y, e = 350, 1460 + 10 * math.sin(u * 3), 1.12; astro(cr, x, y, e, "duda", (.8, -.1), u, organo="susto", mi=(-160, -250), md=(180, -430), gd="señala", ad=-.3, **flotando(u, .6)); hierve(cr, x + 14, y - 400 * e, u + .3)
            with en(cr, 820, 1010, 1.25, .05 * math.sin(u * 3)):
                caja(cr, -58, -400, 116, 500, 58); vol(cr, BLANCO, 12); elipse(cr, 0, 150, 116, 116); vol(cr, BLANCO, 12); elipse(cr, 0, 150, 88, 88); vol(cr, (255, 130, 110), 7); caja(cr, -22, -110, 44, 230, 20); plano(cr, (255, 130, 110)); [linea(cr, [(26, 40 - i * 46), (50, 40 - i * 46)], 7) for i in range(9)]
                ojos(cr, 0, 138, 30, "chulo", (-.7, 0), u, (255, 130, 110)); boca(cr, 0, 192, 26, "chulo", u)
        rotulo(cr, "SOLO 37 °C", 540, 300, 140, "cuerpo", .03, (u - .1) / .3, maxw=880)

@e2
def altura(cr, t, lt, d, q):
    c = q_(q, 1)
    if lt < c:                                                                 # metro de costurera desde el tejado hasta el espacio
        k = ease((lt - .3) / (c * .7)); yy = lerp(1130, 640, k)
        with camara(cr, 1.05 + .06 * ease(lt / c), 540, 1000):
            grad(cr, 0, H, (10, 24, 100), (40, 120, 230), (150, 226, 255)); g = np.random.default_rng(3)
            for i in range(50): elipse(cr, g.random() * W, g.random() * 560, 3, 3); plano(cr, BLANCO, 0, .8)
            for i, (x, y, z) in enumerate(((150, 900, 1.0), (920, 1010, 1.1), (180, 1180, .8))): nube(cr, x + 22 * math.sin(lt + i), y, z)
            cr.rectangle(-W, 1400, 3 * W, 900); vol(cr, (90, 200, 90), 10, som=0, brillo=False)
            for x, w, h, cc in ((90, 220, 190, (255, 120, 110)), (980, 230, 210, (60, 190, 200))): caja(cr, x - w / 2, 1420 - h, w, h, 8); vol(cr, cc, 9); poli(cr, [(x - w * .62, 1420 - h), (x, 1420 - h - 120), (x + w * .62, 1420 - h)]); vol(cr, (190, 70, 70), 9); caja(cr, x - 30, 1420 - h + 50, 60, 60, 8); vol(cr, AMARILLO, 7)
            caja(cr, 590, yy, 120, 1420 - yy, 14); vol(cr, AMARILLO, 11)
            for i in range(int((1400 - yy) / 40)): linea(cr, [(596, 1390 - 40 * i), (596 + (56 if i % 5 == 0 else 32), 1390 - 40 * i)], 8)
            with en(cr, 650, yy, 1, .06 * math.sin(lt * 14)): caja(cr, -92, -52, 184, 64, 16); vol(cr, METAL, 10); ojos(cr, 0, -100, 40, "susto" if k < .95 else "feliz", (0, -.6), lt, METAL)
            rey(cr, 330, 1430, .98, "normal" if k < .7 else "susto", (.5, -1), lt, mi=(-150, -250), md=(176, -430 + 8 * math.sin(lt * 20)), gd="agarra", ad=0, organo="normal")
        rotulo(cr, "19 KM", 540, 310, 165, "cuerpo", -.03, (lt - c * .6) / .3)
    else:
        u = lt - c; k = ease(u / (d - c))                                      # corre la media maratón por una carretera vertical
        with camara(cr, 1.06 + .05 * k, 540, 980):
            grad(cr, 0, H, (20, 50, 150), (60, 170, 240), (170, 234, 255)); v = u * 700
            for i in range(6): nube(cr, (120, 960, 60, 1000, 180, 900)[i], (i * 390 + v * .6) % 2300 - 200, .9 + .2 * (i % 3))
            cr.rectangle(290, -300, 500, 2600); vol(cr, (96, 100, 130), 12, som=.1, brillo=False); [(caja(cr, 524, (i * 260 + v) % 2340 - 260, 32, 140, 8), plano(cr, BLANCO)) for i in range(9)]
            for sg in (-1, 1): [(caja(cr, 540 + sg * 238 - 12, (i * 130 + v) % 2340 - 200, 24, 66, 6), plano(cr, ROJO if i % 2 else BLANCO)) for i in range(18)]
            yy = lerp(330, 450, k); [(caja(cr, x, yy, 50, 200, 10), vol(cr, ROJO, 10)) for x in (250, 780)]; caja(cr, 230, yy - 60, 620, 150, 20); vol(cr, BLANCO, 11); texto(cr, "META 21 KM", 540, yy + 14, 96, "cuerpo", ROJO, borde=0, fondo=0, maxw=560)
            with en(cr, 540 + 14 * math.sin(u * 5), 1400, 1.05, .04 * math.sin(u * 14)): rey(cr, 0, 0, 1, "agotado", (0, -.8), u, sombra_=False, organo="panico", **paso(u * 15, 80, 90)); gotas(cr, 0, -640, u, 4, 1.2)
            for i in range(3): f = (u * 2 + i / 3) % 1; polvo(cr, 540, 1420 + 40 * i, f, .8, (220, 236, 255))
        

@e2
def tapa(cr, t, lt, d, q):
    c = d * .47; fuera = lt > c; u = lt - c
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 980, .012 * math.sin(lt * 46) * (0 < u < .4)):
        capa(cr, cocina, 1230, (60, 190, 200)); caja(cr, -100, 1300, 1300, 90, 10); vol(cr, (240, 120, 100), 11); caja(cr, -100, 1380, 1300, 900, 0); vol(cr, (30, 120, 150), 11, som=.1)
        burbujas(cr, 560, 860, u + .4, 16, 250, 520, 50, v=1.3) if fuera else None
        caja(cr, 300, 850, 520, 440, 60); vol(cr, (90, 130, 240), 13); [(caja(cr, x, 960, 90, 60, 24), vol(cr, INK, 8)) for x in (222, 808)]; ojos(cr, 560, 1040, 56, "panico" if fuera else "normal", (0, -.7), lt, (90, 130, 240)); boca(cr, 560, 1160, 50, "panico" if fuera else "normal", lt)
        elipse(cr, 560, 856, 256, 44); vol(cr, (150, 226, 255), 11, som=.2)
        ty = 850 if not fuera else 850 - 900 * u; ap = 14 * abs(math.sin(lt * 5)) if not fuera else 0
        with en(cr, 560 + (260 * u if fuera else 0), ty, 1, 2.4 * u if fuera else 0): elipse(cr, 0, 0, 276, 48); vol(cr, METAL, 11); elipse(cr, 0, -56, 34, 28); vol(cr, ROJO, 8)
        ax, ay = (560, 660 + ap) if not fuera else (560 + 900 * ease(u / 1.1), 640 - 300 * ease(u / 1.1))          # el aire: una nube gorda sentada en la tapa
        with en(cr, ax, ay, 1.55, .3 * ease(u) if fuera else 0): nube(cr, 0, 40, 1.0, (226, 244, 255), 9); ojos(cr, 0, 6, 30, "chulo" if not fuera else "feliz", (0, .5), lt, (226, 244, 255)); boca(cr, 0, 56, 28, "chulo" if not fuera else "feliz", lt)
        rey(cr, 160, 1690, .92, "feliz" if not fuera else "susto", (.7, -.7), lt, sombra_=False, mi=(-130, -300), md=(160, -420 if fuera else -330), organo="susto" if fuera else "feliz")
    rotulo(cr, "SIN AIRE" if fuera else "EL AIRE APRIETA", 540, 300, 140 if fuera else 116, "cuerpo", .03 if fuera else -.03, (u - .1 if fuera else lt - .2) / .3, maxw=880)

@e2
def sangre(cr, t, lt, d, q):
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 980):
        capa(cr, dentro_cuerpo, (240, 110, 80)); p = [(-200, 1080), (260, 980 + 14 * math.sin(lt * 5)), (760, 1090 - 14 * math.sin(lt * 5)), (1300, 960)]
        for w, cc in ((430, INK), (400, (190, 30, 70)), (330, (255, 170, 150))): linea(cr, p, w, cc, 1, True)
        for i in range(5):                                                     # glóbulos tumbados en flotador, tan tranquilos
            f = (lt * .16 + i / 5) % 1; x = lerp(-160, 1240, f); y = 1040 + 30 * math.sin(f * 9) + 10 * math.sin(lt * 5 + i); elipse(cr, x, y + 40, 128, 56); vol(cr, (AMARILLO, OXI)[i % 2], 9); glob(cr, x, y - 10, 88, lt + i, "feliz" if i % 2 else "chulo", g=.08 * math.sin(lt * 4 + i))
        for x in (230, 850):                                                   # abrazaderas: la pared aprieta
            z = 10 * math.sin(lt * 6); caja(cr, x - 34, 800 + z, 68, 470 - 2 * z, 26); vol(cr, METAL, 11); elipse(cr, x, 800 + z, 46, 40); vol(cr, ROJO, 9)
        with en(cr, 540, 640, 1.0): elipse(cr, 0, 0, 150, 150); vol(cr, BLANCO, 12); cr.new_path(); cr.arc(0, 0, 108, TAU * .5, TAU); col(cr, VERDE); cr.set_line_width(26); cr.stroke(); a = -TAU * .25 + .12 * math.sin(lt * 11); linea(cr, [(0, 10), (100 * math.cos(a), 100 * math.sin(a))], 15); elipse(cr, 0, 10, 20, 20); plano(cr, ROJO, 6)
        rey(cr, 900, 1580, .72, "feliz", (-.7, -.6), lt, sombra_=False, mi=(-160, -430), md=(140, -250), organo="feliz")
    rotulo(cr, "A PRESIÓN", 540, 300, 145, "cuerpo", -.03, (lt - d * .45) / .3, maxw=880)

@e2
def pulmon(cr, t, lt, d, q):
    c = d * .42; k = .5 + .5 * math.sin(lt * 5); rev = lt > c; u = lt - c
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 960, .012 * math.sin(lt * 40) * (0 < u < .35)):
        capa(cr, dentro_cuerpo, (70, 130, 230)); pulmones(cr, 540, 1010, 1.3, lt, "picaro" if rev else "normal", (.5 * math.sin(lt * 3), 0), k)
        for i in range(6): f = (lt * 1.1 + i / 6) % 1; f = 1 - f if not rev else f; s = 1 if i % 2 else -1; oxi(cr, 540 + s * (215 if f < .5 else 14), lerp(1000, 420, f) if f > .5 else lerp(1180, 720, f), 40)
        flecha(cr, 150, 640 if not rev else 1190, 150, 1190 if not rev else 640, .12, 62, VERDE if not rev else ROJO, ease((lt - .1) / .4) if not rev else ease(u / .35)); flecha(cr, 930, 640 if not rev else 1190, 930, 1190 if not rev else 640, -.12, 62, VERDE if not rev else ROJO, ease((lt - .2) / .4) if not rev else ease((u - .1) / .35))
        rey(cr, 540, 1650, .62, "susto" if rev else "feliz", (0, -1), lt, sombra_=False, mi=(-150, -440 if rev else -250), md=(150, -440 if rev else -250), organo="panico" if rev else "feliz")
    rotulo(cr, "¡AL REVÉS!", 540, 300, 150, "cuerpo", .04, (u - .05) / .3, maxw=880)

@e2
def robo(cr, t, lt, d, q):
    c = d * .5; k = ease((lt - c) / .5)
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 980):
        capa(cr, dentro_cuerpo, (120, 60, 190)); gx, gy = 760, 1230
        for i, (x, y) in enumerate(((950, 860), (980, 1500))): glob(cr, x, y + 8 * math.sin(lt * 6 + i), 82, lt + i, "susto" if lt > c else "normal", mez((240, 46, 66), (150, 110, 190), k), (-.8, 0))
        glob(cr, gx, gy + 6 * math.sin(lt * 9), 168, lt, "feliz" if lt < c else "panico", mez((240, 46, 66), (140, 110, 200), k), (-.7, -.4))
        pulmones(cr, 330, 930, 1.08, lt, "picaro", (.8, .4), .5 + .3 * math.sin(lt * 6), antifaz=True)
        ox, oy = lerp(gx - 40, 420, k), lerp(gy - 220, 1330, k) - 160 * math.sin(math.pi * k); tubo(cr, [(470, 1120), (lerp(620, 420, k), lerp(1180, 1320, k) + 60), (ox - 60, oy + 40)], 58, PULMON, 10); oxi(cr, ox, oy, 82); mano(cr, ox - 58, oy + 40, -.4, "agarra", BLANCO, 1.4)
        with en(cr, 180, 1390, .9, .05 * math.sin(lt * 8)): suave(cr, [(-120, 110), (-150, 0), (-70, -120), (70, -120), (150, 0), (120, 110)]); vol(cr, (190, 130, 70), 12); linea(cr, [(-64, -110), (64, -110)], 22, ROJO); texto(cr, "O2", 0, 10, 100, "cuerpo", BLANCO)
    rotulo(cr, "¡LADRONES!", 540, 300, 145, "cuerpo", -.04, (lt - c) / .3, maxw=880)

@e2
def viaje(cr, t, lt, d, q):
    c = d * .72; off = lt > c; n = max(0, 10 - int(10.6 * lt / c)); k = ease(lt / c)
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 960):
        capa(cr, dentro_cuerpo, (60, 110, 220) if not off else (40, 40, 110)); p = [(150, 1900), (170, 1400), (720, 1330), (800, 1080), (560, 900)]
        for w, cc in ((220, INK), (196, (150, 40, 100)), (150, (240, 150, 170))): linea(cr, p, w, cc, 1, True)
        P = lambda f: (lerp(150, 200, f * 3), lerp(1800, 1400, f * 3)) if f < .33 else (lerp(200, 740, (f - .33) * 3), lerp(1400, 1310, (f - .33) * 3)) if f < .66 else (lerp(740, 600, (f - .66) * 3), lerp(1310, 960, (f - .66) * 3))
        for i in range(4): f = clamp(k * 1.25 - .15 * i, 0, 1); x, y = P(f); glob(cr, x, y + 8 * math.sin(lt * 12 + i), 72, lt + i, "agotado", (150, 120, 200)) if 0 < f < .97 else None
        if not off: halo(cr, 540, 720, 460, (255, 240, 140), .9)
        seso(cr, 540, 720, 1.55, lt, ("feliz" if k < .5 else "susto") if not off else "agotado", SESO if not off else (130, 110, 180), (0, .8))
        linea(cr, [(540, 380), (540, 470)], 10); elipse(cr, 540, 500, 46, 52); vol(cr, AMARILLO if not off else (100, 100, 130), 8)           # la bombilla del cerebro
        with en(cr, 890, 560, 1.0, .05 * math.sin(lt * 18)): elipse(cr, 0, 0, 128, 128); vol(cr, ROJO, 12); elipse(cr, 0, 0, 98, 98); vol(cr, BLANCO, 7, som=.12); texto(cr, str(n), 0, 4, 124, "cuerpo", ROJO, borde=0, fondo=0)
        if off: [texto(cr, "Z", 230 - 60 * f, 860 - 260 * f, 60 + 50 * f, "cuerpo", BLANCO) for f in [((lt - c) * .8 + i / 3) % 1 for i in range(3)]]
        rey(cr, 900, 1500, .66, "susto" if not off else "agotado", (-.5, -.8), lt, sombra_=False, mi=(-150, -430 if not off else -230), md=(150, -430 if not off else -230), gc=.16 * off, organo="panico" if not off else "agotado")
    rotulo(cr, "¡CLIC!" if off else "10 SEGUNDOS", 540, 290, 150 if off else 125, "cuerpo", .03, (lt - c if off else lt - .3) / .3, maxw=700)

@e2
def hincha(cr, t, lt, d, q):
    k = ease(lt / (d * .6)); b = .03 * math.sin(lt * 22) * k
    with camara(cr, 1.05 + .1 * ease(lt / d), 540, 1000, .012 * math.sin(lt * 34) * k):
        capa(cr, orbita, 1480, dx=8 * math.sin(lt)); x, y = 540, 1500 + 10 * math.sin(lt * 3)
        cr.save(); cr.translate(x, y); cr.scale(lerp(1.1, 1.36, k) + b, lerp(1.1, 1.2, k) - b); astro(cr, 0, 0, 1, "susto" if k < .5 else "panico", (.5 * math.sin(lt * 7), .4), lt, organo="panico", delante=panza(k, lt), mi=(-lerp(190, 240, k), -330 - 50 * k), md=(lerp(190, 240, k), -330 - 50 * k), pi=(-100, -10), pd=(100, -10), codos=(-1, 1), pies=0); cr.restore()
        with en(cr, 900, 640 + 10 * math.sin(lt * 5), 1.0): linea(cr, [(0, 0), (-150, 130)], 24); linea(cr, [(0, 0), (-150, 130)], 10, METAL); elipse(cr, 20, -20, 70, 70); vol(cr, MORADO, 10); ojos(cr, 16, -28, 24, "picaro", (-.8, .6), lt, MORADO); boca(cr, 14, 12, 22, "picaro", lt)
    rotulo(cr, "¿¡PUM!?", 540, 300, 160, "cuerpo", -.04, (lt - d * .5) / .3)

@e2
def globo(cr, t, lt, d, q):
    c = d * .36
    if lt < c:
        with camara(cr, 1.06 + .06 * ease(lt / c), 480, 1050):
            capa(cr, desierto, 1230); aerostato(cr, 640, 850, .62, lt); kit(cr, 330, 1420, 1.16, "feliz", (.4, -.1), lt, mi=(-140, -240), md=(180, -470 + 18 * math.sin(lt * 11)), sombra_=True)
            barquilla(cr, 780, 1370, .82); rey(cr, 900, 1520, .68, "feliz", (-.7, -.5), lt, organo="feliz", mi=(-170, -450 + 16 * math.sin(lt * 9)), md=(140, -250))
        rotulo(cr, "JOE KITTINGER", 540, 300, 118, "cuerpo", -.03, (lt - .3) / .3, maxw=880)
    else:
        u = lt - c; k = ease(u / (d - c)); km = int(31 * ease(u / ((d - c) * .72)))
        with camara(cr, 1.05 + .05 * k, 540, 960):
            capa(cr, estratosfera, dy=lerp(-90, 60, k)); y = lerp(1330, 1180, k) + 12 * math.sin(u * 2); aerostato(cr, 560, y - 480, .72, u)
            barquilla(cr, 560, y, .78, lambda c_: kit(c_, 560, y - 20, .82, "susto" if k > .5 else "normal", (.6, .6), u, sombra_=False, mi=(-130, -260), md=(140, -250)))
            for i in range(4): nube(cr, (80, 980, 200, 900)[i], (300 * i + u * 520) % 2200 - 160, (.8, 1.1, .6, .9)[i], (250, 252, 255))
            with en(cr, 190, 900, 1.0): caja(cr, -130, -90, 260, 180, 30); vol(cr, INK, 10); texto(cr, f"{km}", 0, -18, 120, "cuerpo", AMARILLO, borde=0, fondo=0); texto(cr, "KM", 0, 56, 50, "cuerpo", BLANCO, borde=0, fondo=0)
        rotulo(cr, "1960", 540, 300, 160, "cuerpo", .03, (u - .1) / .3)

@e2
def guante(cr, t, lt, d, q):
    with camara(cr, 1.06 + .1 * ease(lt / d), 560, 960, .01 * math.sin(lt * 40)):
        capa(cr, estratosfera, dy=20); 
        with en(cr, 560, 1060, 1.35, .1 * math.sin(lt * 16) * (lt > .5)):         # el guante, con parche que salta
            caja(cr, -96, 150, 192, 900, 30); vol(cr, KIT, 12); G = (90, 100, 130)
            for i, (r, l) in enumerate(((-.4, 200), (-.13, 240), (.13, 232), (.4, 190))):
                with en(cr, (i - 1.5) * 76, -60, 1, r): caja(cr, -40, -l, 80, l + 60, 38); vol(cr, G, 11)
            with en(cr, 132, 50, 1, 1.05): caja(cr, -42, -190, 84, 230, 40); vol(cr, G, 11)
            caja(cr, -166, -90, 332, 260, 90); vol(cr, G, 12); caja(cr, -130, 140, 260, 70, 24); vol(cr, METAL, 10); ojos(cr, 0, 0, 46, "panico" if lt > .4 else "normal", (.5, .7), lt, G); boca(cr, 0, 92, 42, "panico" if lt > .4 else "normal", lt)
        chorro(cr, 740, 1290, -.25, 420, lt, 9); f = clamp((lt - .3) / .9)
        with en(cr, 760 + 260 * f, 1280 - 420 * f + 300 * f * f, 1.4, 5 * f): caja(cr, -60, -24, 120, 48, 22); vol(cr, (255, 200, 150), 8); caja(cr, -22, -20, 44, 40, 6); plano(cr, BLANCO, 5)
        rey(cr, 180, 1560, .8, "susto", (.8, -.5), lt, sombra_=False, mi=(-150, -420), md=(150, -440), organo="panico")
    rotulo(cr, "¡PSSSSS!", 540, 300, 150, "cuerpo", .04, (lt - .35) / .3)

@e2
def mano_(cr, t, lt, d, q):
    c = d * .46
    if lt < c:
        k = ease((lt - .2) / (c * .8))
        with camara(cr, 1.05 + .08 * ease(lt / c), 560, 960, .008 * math.sin(lt * 40) * k):
            capa(cr, estratosfera, dy=-20); manota(cr, 660, 1060, 1.08, k, lt, "susto" if k < .6 else "panico", .04 * math.sin(lt * 5)); kit(cr, 200, 1580, .84, "susto", (.8, -.6), lt, sombra_=False, mi=(-90, -300), md=(130, -300))
        rotulo(cr, "×2", 540, 300, 190, "cuerpo", -.04, (lt - c * .6) / .3)
    else:
        u = lt - c                                                             # «¿todo bien?» — se calla
        with camara(cr, 1.05 + .07 * ease(u / (d - c)), 540, 1000):
            capa(cr, estratosfera, dy=30); aerostato(cr, 420, 800, .5, u)
            barquilla(cr, 420, 1470, 1.1, lambda c_: kit(c_, 420, 1450, 1.12, "picaro", (.8, 0), u, sombra_=False, mi=(-170, -300), md=(40, -400), gd="señala", ad=-1.5, codos=(1, 1)))
            with en(cr, 420 - 170 * 1.12 - 20, 1450 - 330 * 1.12, .62, -.5 + .05 * math.sin(u * 9)):
                for i, r in enumerate((-.9, -.45, 0, .45, 1.1)):
                    with en(cr, 90 * math.sin(r), -90 * math.cos(r), 1, r): caja(cr, -56, -130, 112, 180, 56); vol(cr, (255, 130, 130), 13)
                elipse(cr, 0, 0, 150, 140); vol(cr, (255, 130, 130), 14)
            bocadillo(cr, "¿TODO BIEN?", 740, 560, 84, (u - .1) / .25, (90, 170)); bocadillo(cr, "SÍ, SÍ…", 800, 900, 96, (u - .75) / .25, (-190, 90), AZUL)
            with en(cr, 900, 1290, .9): caja(cr, -100, -140, 200, 280, 26); vol(cr, (70, 90, 150), 11); [linea(cr, [(-60, -90 + 26 * i), (60, -90 + 26 * i)], 9) for i in range(3)]; elipse(cr, 0, 50, 46, 46); vol(cr, ROJO, 8); linea(cr, [(60, -140), (84, -270)], 14); tiembla(cr, 84, -270, 40, -1.2, .3, 2)
        rotulo(cr, "CHSSS…", 540, 300, 150, "cuerpo", .03, (u - 1.0) / .3)
globals()["sc_mano"] = globals()["sc_mano_"]

@e2
def salto(cr, t, lt, d, q):
    c = d * .42; k = clamp((lt - c) / (d - c))
    with camara(cr, 1.08 + .1 * k, 540, 1000, .1 * k):
        capa(cr, estratosfera, dy=-80 * k, z=1 + .12 * k); aerostato(cr, 300, 560 - 260 * k, .6, lt); barquilla(cr, 300, 1010 - 260 * k, .8)
        if k <= 0: kit(cr, 420, 990, .86, "normal", (.4, .9), lt, sombra_=False, incl=.12, mi=(-150, -330), md=(150, -330))
        else:
            for i in range(9): x = 90 + 110 * i; f = (lt * 3 + i * .37) % 1; linea(cr, [(x, 1900 - 2100 * f), (x, 1640 - 2100 * f)], 11, BLANCO, .7)
            with en(cr, lerp(500, 600, k), lerp(1000, 1230, k), lerp(.95, 1.35, k), .5 + .9 * k): kit(cr, 0, 300, 1, "grito" if k < .5 else "susto", (.3, .5), lt, sombra_=False, mi=(-200, -470), md=(200, -470), codos=(-1, 1), pi=(-110, -30), pd=(110, -20), pies=0)
    rotulo(cr, "¡AL VACÍO!", 540, 300, 145, "cuerpo", -.04, (lt - c) / .25, maxw=880)

@e2
def normal(cr, t, lt, d, q):
    k = 1 - ease((lt - d * .3) / (d * .4)); h = 3 * ease(lt / (d * .7))
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 1000):
        capa(cr, desierto, 1230); suave(cr, [(560, 1330), (640, 1180), (860, 1140), (1060, 1200), (1180, 1340), (900, 1380)]); vol(cr, (255, 110, 100), 11); [linea(cr, [(x, 1190), (x + 40, 1360)], 10, BLANCO) for x in (720, 880, 1010)]    # paracaídas en el suelo
        kit(cr, 380, 1420, 1.2, "duda" if k > .5 else "feliz", (.7, -.3), lt, mi=(-150, -240), md=(150, -350), gd="puño")
        sombra(cr, 650, 1300, 150); manota(cr, 650, 1160 - 26 * abs(math.sin(lt * 7)) * (k < .3), .6, k, lt, "agotado" if k > .5 else "feliz", .05 * math.sin(lt * 7) * (k < .3), brazo=False)
        with en(cr, 880, 620, .95, .04 * math.sin(lt * 9)):
            elipse(cr, 0, 0, 150, 150); vol(cr, (60, 190, 200), 12); elipse(cr, 0, 0, 118, 118); vol(cr, BLANCO, 8, som=.12); [linea(cr, [(92 * math.cos(TAU * i / 12), 92 * math.sin(TAU * i / 12)), (108 * math.cos(TAU * i / 12), 108 * math.sin(TAU * i / 12))], 8) for i in range(12)]
            for a, l, w in ((-TAU / 4 + TAU * h / 12, 58, 18), (-TAU / 4 + TAU * h, 88, 11)): linea(cr, [(0, 0), (l * math.cos(a), l * math.sin(a))], w)
        rey(cr, 900, 1560, .72, "feliz", (-.7, -.6), lt, organo="feliz", mi=(-160, -440 + 12 * math.sin(lt * 8)), md=(140, -250))
    rotulo(cr, "3 HORAS", 440, 300, 145, "cuerpo", -.03, (lt - d * .15) / .3)

@e2
def piel(cr, t, lt, d, q):
    k = .5 - .5 * math.cos(lt * 4.2); c = PIELR
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 980):
        capa(cr, dentro_cuerpo, (40, 170, 180)); top = lerp(1010, 720, k)
        for i in range(7): burbujas(cr, 330 + 70 * i, 1440, lt + i * .3, 2, 30, lerp(180, 440, k) - 16 * abs(i - 3), 40, semilla=i)
        cr.move_to(-60, 1130); cr.curve_to(250, 1130, 260, top, 540, top); cr.curve_to(820, top, 830, 1130, 1140, 1130); cr.line_to(1140, 1260); cr.curve_to(880, 1260, 830, top + 230, 540, top + 230); cr.curve_to(250, top + 230, 200, 1260, -60, 1260); cr.close_path(); vol(cr, c, 13, d=.2)
        ojos(cr, 540, top + 72, 58, "chulo" if k < .6 else "enfado", (0, .4), lt, c); boca(cr, 540, top + 172, 40, "chulo" if k < .6 else "dientes", lt)
        for sg in (-1, 1): X = 540 + sg * 470; [(elipse(cr, X, 1195, 58, 58), vol(cr, METAL, 11)), linea(cr, [(X - 24, 1195), (X + 24, 1195)], 12)]
        rey(cr, 170, 1650, .82, "susto" if k > .6 else "feliz", (.7, -.8), lt, sombra_=False, mi=(-140, -260), md=(160, -440), gd="señala", ad=-.8, organo="feliz")
    rotulo(cr, "NO REVIENTA", 540, 300, 132, "cuerpo", .03, (lt - d * .6) / .3, maxw=880)

@e2
def final(cr, t, lt, d, q):
    """No explota; los pulmones apagan la luz; y el rey, otra vez con el casco puesto y la mano en el cierre (bucle)."""
    D = d - 1.6; a, b = D * .24, D * .56
    if lt < a:
        with camara(cr, 1.06 + .06 * lt / a, 540, 1000):
            capa(cr, orbita, 1480); k = 1 - ease(lt / a); cr.save(); cr.translate(540, 1480); cr.scale(lerp(1.15, 1.36, k), 1.15); astro(cr, 0, 0, 1, "duda", (0, .8), lt, delante=panza(k, lt, "normal"), organo="normal", mi=(-150, -330), md=(150, -330), pies=0, pi=(-80, -10), pd=(80, -10)); cr.restore()
        rotulo(cr, "SIN ¡PUM!", 540, 300, 145, "cuerpo", -.03, (lt - .1) / .3)
    elif lt < b:
        u = lt - a; off = u > (b - a) * .55
        with camara(cr, 1.05 + .08 * u / (b - a), 540, 960):
            capa(cr, dentro_cuerpo, (240, 150, 70) if not off else (50, 40, 120)); seso(cr, 760, 720, 1.15, u, "susto" if not off else "agotado", SESO if not off else (130, 110, 180), (-.7, .4)); pulmones(cr, 330, 1000, 1.12, u, "picaro", (.8, -.2), .5 + .4 * math.sin(u * 6), antifaz=True)
            caja(cr, 690, 1090, 200, 280, 30); vol(cr, BLANCO, 12); s = 1 if off else -1; caja(cr, 740, 1130 + (90 if off else 0), 100, 110, 20); vol(cr, ROJO if off else VERDE, 9); tubo(cr, [(480, 1150), (600, 1300), (720, 1200 + 60 * off)], 58, PULMON, 10); mano(cr, 726, 1196 + 60 * off, -.1, "señala", BLANCO, 1.3)
        rotulo(cr, "¡CLIC!", 540, 300, 150, "cuerpo", .04, (u - (b - a) * .55) / .2)
    else:
        u = lt - b; k = ease((u - 1.4) / 1.6)
        with camara(cr, 1.05 + .12 * ease(u / (d - b)), 500, 1000):
            capa(cr, orbita, dx=8 * math.sin(u)); x, y, e = 480, 1560 + 12 * math.sin(u * 3), 1.12
            astro(cr, x, y, e, "duda" if u < 1.5 else "picaro", (.6, .3) if u < 1.5 else (.3, .5), u, con=False, organo="susto", mi=(-168, -400 - 24 * k), md=(168, -400 - 24 * k), gi="agarra", gd="agarra", ai=-.5, ad=-2.64, codos=(-1, 1), pi=(-80, -20), pd=(90, -6)); casco(cr, x, y - 596 * e - 60 * k * abs(math.sin(u * 5)), e)
            with en(cr, 900, 760 + 14 * math.sin(u * 2.4), .9, .4 * math.sin(u * 1.3)):                # el guante, flotando
                G = (90, 100, 130)
                for i, r in enumerate((-.4, -.13, .13, .4)):
                    with en(cr, (i - 1.5) * 42, -30, 1, r): caja(cr, -22, -120, 44, 150, 21); vol(cr, G, 8)
                with en(cr, 72, 24, 1, 1.05): caja(cr, -23, -100, 46, 120, 22); vol(cr, G, 8)
                caja(cr, -92, -50, 184, 150, 50); vol(cr, G, 9); caja(cr, -78, 84, 156, 50, 16); vol(cr, METAL, 8); ojos(cr, 0, 6, 27, "susto", (-.8, .3), u, G); boca(cr, 0, 60, 22, "susto", u)
