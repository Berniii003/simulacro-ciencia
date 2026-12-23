"""Largo SIMULACRO L2 (5 ESCENARIOS): 5 formas en que el universo podría borrar la Tierra.
Estilo VIVO (ESTILO.md) con dumi y su vecina Marga, 1920x1080. Mundos: cocina violeta, Chelyabinsk nevada de día, selva prehistórica,
espacio violeta y rosa (DART, la rotonda de estrellas, la nube de Oort, el faro de rayos gamma), playa quemada, mar del Ordovícico,
la ladera del vacío, oficina de telégrafos de 1859, Quebec a oscuras y un pueblo blanco con aurora."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["simulacro"]
from canales import CANALES

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "simulacro"; C = CANALES[CANAL]; PREFIX = C["PREFIX"]
NAME = "L2_cinco_fines"
VOZ = HERE + "/L2_cinco_fines_voz.json"
ROOT = 43.0
VIVO = True
CAPITULOS = {"roca": "Una roca del espacio", "rotonda": "Una estrella que se cuela", "faro": "Un disparo de rayos gamma",
             "pelota": "El propio vacío", "interruptor": "Nuestra propia estrella", "ventana": "La que hay que vigilar"}
SFX = {"lista": "whoosh", "destello": "boom", "cristal": "hit", "dino": "boom", "dart": "whoosh", "scholz": "whoosh", "nueces": "hit",
       "gliese": "whoosh", "orbita": "hit", "boat": "boom", "ozono": "hit", "hipotesis": "whoosh", "burbuja": "boom", "aviso": "hit",
       "vuelta": "boom", "telegrafo": "whoosh", "quebec": "hit", "julio": "whoosh", "apagon": "boom", "riesgo": "hit"}
S = 800            # suelo
import vivo as _v
vcam = _v.camara

def e2(fn):
    """La escena recibe también los inicios de cada frase dentro del plano (q)."""
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"], s["cues"]); return acabado(su)
    g = globals(); g["sc_" + fn.__name__] = sc; return g.get(fn.__name__, sc)     # el nombre de la escena no pisa la pieza del mismo nombre (roca, dino, tostada…)
def q_(q, i): return q[i] if len(q) > i else 99
def rot(cr, s, lt, t0=.3, x=W * .42, y=150, tam=96, g=-.03, maxw=None): rotulo(cr, s, x, y, tam, "simulacro", g, (lt - t0) / .3, maxw=maxw)
def tramo(lt, q):
    """Número de frase que se está diciendo en el plano."""
    n = 0
    for i, x in enumerate(q):
        if lt >= x: n = i
    return n
def zoom(lt, d, a=1.03, b=.06): return a + b * ease(lt / max(d, .1))

# ---------- personajes y piezas ----------
MARGA = dict(pelo=(250, 250, 255), peinado="moño", ropa=(40, 190, 140), falda=(255, 90, 140), gafas=True, piel=(255, 190, 150))
def marga(cr, x, y, e, expr="normal", mira=(0, 0), t=0.0, **k): persona(cr, x, y, e, expr, mira, t, **{**MARGA, **k})
def cara(cr, x, y, r, expr, t, piel, mira=(0, 0)): ojos(cr, x, y - r * .12, r * .22, expr, mira, t, piel); boca(cr, x, y + r * .32, r * .22, expr, t)
def asteroide(cr, x, y, r, t, expr="enfado", fuego=1.0, ang=2.4, c=(150, 120, 110), semilla=3):
    if fuego > 0:
        dx, dy = math.cos(ang), math.sin(ang)
        for i in range(7):
            f = i / 6; rr = r * (1 - .7 * f) * (1 + .08 * math.sin(t * 20 + i))
            elipse(cr, x + dx * r * (.6 + 2.6 * f), y + dy * r * (.6 + 2.6 * f), rr, rr); plano(cr, mez((255, 240, 120), (255, 70, 40), f), 0, .75 * fuego * (1 - f * .6))
        halo(cr, x, y, r * 2.6, (255, 160, 60), .5 * fuego)
    roca(cr, x, y, r, c, semilla); cara(cr, x, y, r, expr, t, c)
def estrella_c(cr, x, y, r, c, t, expr="normal", rayos_=True, mira=(0, 0)):
    if rayos_: rayos(cr, x, y, cla(c, .5), .18, 14, t * .2, r * .9)
    halo(cr, x, y, r * 2.4, c, .55); elipse(cr, x, y, r, r); vol(cr, c, max(5, r * .06), d=.18); cara(cr, x, y, r, expr, t, c, mira)
def tierra_c(cr, x, y, r, t, expr="feliz", mira=(0, 0), atm=0.0):
    if atm: elipse(cr, x, y, r * (1.18 + .03 * math.sin(t * 9)), r * (1.18 + .03 * math.cos(t * 7))); col(cr, (120, 220, 255), .35 * atm); cr.set_line_width(r * .1); cr.stroke()
    planeta(cr, x, y, r, (40, 130, 240)); cr.save(); elipse(cr, x, y, r * .96, r * .96); cr.clip()
    for a, b, s in ((-.45, -.3, .42), (.35, .1, .36), (-.1, .55, .3), (.6, -.5, .2)): suave(cr, [(x + r * (a + s * math.cos(i * TAU / 7)) , y + r * (b + s * .7 * math.sin(i * TAU / 7) * (1 + .3 * (i % 2)))) for i in range(7)]); plano(cr, (90, 200, 90), 4)
    cr.restore(); cara(cr, x, y, r, expr, t, (40, 130, 240), mira)
def nave_dart(cr, x, y, e=1.0, ang=0.0):
    with en(cr, x, y, e, ang):
        for sg in (-1, 1): caja(cr, -30, sg * 70 - (0 if sg > 0 else 40), 60, 40, 4); vol(cr, METAL, 5); caja(cr, -40, sg * 110 - (0 if sg > 0 else 170), 80, 170, 6); vol(cr, (50, 80, 200), 6, brillo=False); [linea(cr, [(-40, sg * 110 - (0 if sg > 0 else 170) + 34 * i), (40, sg * 110 - (0 if sg > 0 else 170) + 34 * i)], 3, (150, 200, 255)) for i in range(1, 5)]
        caja(cr, -60, -60, 120, 120, 12); vol(cr, (255, 200, 60), 8); elipse(cr, 70, 0, 26, 36); vol(cr, METAL, 6); caja(cr, -40, -14, 60, 28, 6); plano(cr, INK)
        texto(cr, "DART", -10, 0, 26, "simulacro", BLANCO, fondo=0, borde=0)
def cometa(cr, x, y, e=1.0, ang=0.0, t=0.0, expr="feliz"):
    with en(cr, x, y, e, ang):
        for i in range(5): f = i / 4; elipse(cr, -40 - 80 * f, 0, 40 * (1 - f * .6), 26 * (1 - f * .5)); plano(cr, (150, 230, 255), 0, .5 * (1 - f))
        elipse(cr, 0, 0, 40, 38); vol(cr, (200, 240, 255), 7); ojos(cr, 4, -6, 10, expr, (.5, 0), t, (200, 240, 255)); boca(cr, 6, 14, 10, expr, t)
def cartel(cr, s, x, y, tam=70, c=(255, 252, 240), tc=INK, g=0.0, k=1.0, maxw=None):
    if k <= 0: return
    cr.select_font_face("Archivo Black"); cr.set_font_size(tam); w = min(cr.text_extents(s)[2], maxw or 9e9) + tam * 1.0
    with en(cr, x, y, rebote(k), g): caja(cr, -w / 2, -tam * .9, w, tam * 1.8, 18); vol(cr, c, 8); texto(cr, s, 0, 0, tam, "simulacro", tc, borde=0, fondo=0, maxw=maxw)
def led(cr, s, x, y, tam=80, g=0.0, k=1.0, c=(255, 90, 60)):
    if k <= 0: return
    cr.select_font_face("Archivo Black"); cr.set_font_size(tam); w = cr.text_extents(s)[2] + tam * .9
    with en(cr, x, y, rebote(k), g): caja(cr, -w / 2, -tam * .85, w, tam * 1.7, 16); vol(cr, (40, 30, 60), 9); halo(cr, 0, 0, w * .5, c, .25); texto(cr, s, 0, 0, tam, "simulacro", c, borde=4, fondo=0)
def trozos(cr, x, y, k, n=16, semilla=5, c=(190, 236, 255)):
    if k <= 0: return
    g = np.random.default_rng(semilla)
    for i in range(n):
        a = g.uniform(-1.2, 1.2) + math.pi; v = 300 + 600 * g.random(); px = x + math.cos(a) * v * k; py = y + math.sin(a) * v * k + 400 * k * k; s = 18 + 30 * g.random()
        with en(cr, px, py, 1, k * 8 * g.uniform(-1, 1)): poli(cr, [(-s, -s * .4), (s * .8, -s), (s * .2, s)]); vol(cr, c, 4, som=.1)
def ventana_int(cr, x, y, w, h, fn=None):
    """Ventana vista desde dentro: fn(cr) dibuja lo de fuera (recortado)."""
    caja(cr, x - w / 2 - 26, y - h / 2 - 26, w + 52, h + 52, 14); vol(cr, (255, 236, 214), 10)
    cr.save(); caja(cr, x - w / 2, y - h / 2, w, h, 8); cr.clip(); fn(cr) if fn else None; cr.restore()
    for a, b in (((x, y - h / 2), (x, y + h / 2)), ((x - w / 2, y), (x + w / 2, y))): linea(cr, [a, b], 22); linea(cr, [a, b], 10, (255, 236, 214))
def dino(cr, x, y, e, t, expr="feliz"):
    with en(cr, x, y, e):
        sombra(cr, 0, 6, 220); tubo(cr, [(-60, -60), (-40, -10), (-40, 0)], 50, (120, 200, 90)); tubo(cr, [(60, -60), (80, -10), (80, 0)], 50, (120, 200, 90))
        tubo(cr, [(-120, -110), (-240, -90), (-330, -40 + 10 * math.sin(t * 3))], 50, (120, 200, 90)); elipse(cr, 0, -120, 150, 90); vol(cr, (120, 200, 90), 9)
        tubo(cr, [(100, -160), (170, -300), (190, -420)], 56, (120, 200, 90)); elipse(cr, 220, -440, 70, 50); vol(cr, (120, 200, 90), 8); ojos(cr, 230, -456, 16, expr, (.6, -.4), t, (120, 200, 90)); boca(cr, 250, -420, 18, expr, t)
def satelite(cr, x, y, e, t, expr="normal", g=0.0):
    with en(cr, x, y, e, g):
        for sg in (-1, 1): caja(cr, sg * 90 - (0 if sg > 0 else 200), -40, 200, 80, 6); vol(cr, (50, 80, 200), 6, brillo=False); [linea(cr, [(sg * 90 - (0 if sg > 0 else 200) + 40 * i, -40), (sg * 90 - (0 if sg > 0 else 200) + 40 * i, 40)], 3, (150, 200, 255)) for i in range(1, 5)]
        caja(cr, -80, -80, 160, 160, 20); vol(cr, (240, 240, 250), 8); linea(cr, [(0, -80), (0, -150)], 8); elipse(cr, 0, -160, 30, 14); vol(cr, METAL, 5); ojos(cr, 0, -16, 24, expr, (0, 0), t, (240, 240, 250)); boca(cr, 0, 34, 20, expr, t)
def trilobites(cr, x, y, e, t, expr="feliz", c=(200, 150, 90), g=0.0):
    with en(cr, x, y, e, g):
        elipse(cr, 0, 0, 70, 90); vol(cr, c, 7); [linea(cr, [(-60, -50 + 22 * i), (60, -50 + 22 * i)], 4, osc(c, .4)) for i in range(5)]; elipse(cr, 0, -70, 54, 30); vol(cr, cla(c, .2), 6); ojos(cr, 0, -76, 12, expr, (0, -.4), t, cla(c, .2))
def atomo(cr, x, y, r, t, expr="feliz", k=0.0):
    if k >= 1: return
    for i in range(3):
        with en(cr, x, y, 1, i * TAU / 3 + t): elipse(cr, 0, 0, r * (1 + k), r * .36 * (1 - k)); col(cr, (150, 230, 255), .8 * (1 - k)); cr.set_line_width(6); cr.stroke(); elipse(cr, r * (1 + k) * math.cos(t * 3 + i), r * .36 * math.sin(t * 3 + i), 10, 10); plano(cr, (150, 230, 255))
    elipse(cr, x, y + k * 80, r * .45, r * .45 * (1 - .5 * k)); vol(cr, (255, 110, 130), 6); cara(cr, x, y + k * 80, r * .45, expr, t, (255, 110, 130))
def poste(cr, x, y, e=1.0, chispa=0.0, t=0.0):
    with en(cr, x, y, e):
        caja(cr, -16, -460, 32, 460, 6); vol(cr, MADERA, 7); caja(cr, -110, -440, 220, 26, 6); vol(cr, MADERA, 6); [(elipse(cr, q, -452, 12, 14), vol(cr, (120, 200, 255), 4)) for q in (-90, -30, 30, 90)]
        if chispa > 0:
            for i in range(10): a = i * TAU / 10 + t * 7; linea(cr, [(90, -452), (90 + math.cos(a) * 60 * chispa, -452 + math.sin(a) * 60 * chispa)], 6, AMARILLO)
            halo(cr, 90, -452, 120 * chispa, (255, 230, 120), .7)
def bombilla(cr, x, y, e=1.0, on=1.0):
    with en(cr, x, y, e):
        linea(cr, [(0, -400), (0, -70)], 8)
        if on > 0: halo(cr, 0, 0, 260, (255, 240, 160), .6 * on)
        elipse(cr, 0, 0, 56, 62); vol(cr, mez((150, 140, 170), (255, 240, 150), on), 7); caja(cr, -26, -80, 52, 30, 6); vol(cr, METAL, 5)
def interruptor(cr, x, y, e=1.0, on=1):
    with en(cr, x, y, e): caja(cr, -50, -80, 100, 160, 16); vol(cr, BLANCO, 8); caja(cr, -20, -40 if on else 0, 40, 40, 8); vol(cr, (255, 196, 20), 6)
def congelador(cr, x, y, e=1.0, t=0.0, gotea=1.0):
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 160); caja(cr, -130, -420, 260, 420, 26); vol(cr, (240, 244, 255), 10); linea(cr, [(-130, -250), (130, -250)], 8); caja(cr, 90, -380, 18, 90, 8); plano(cr, METAL, 5)
        ojos(cr, 0, -140, 26, "panico", (0, 0), t, (240, 244, 255)); boca(cr, 0, -80, 26, "panico", t)
        if gotea: gotas(cr, 0, -10, t, 3, 1.2); elipse(cr, 40, 10, 200 * gotea, 26 * gotea); plano(cr, (120, 200, 255), 0, .7)
def transformador(cr, x, y, e=1.0, t=0.0, quema=1.0):
    with en(cr, x, y, e):
        caja(cr, -90, -200, 180, 200, 14); vol(cr, (140, 150, 170), 9); [caja(cr, -110, -180 + 40 * i, 220, 18, 8) for i in range(4)]; vol(cr, (110, 120, 140), 6)
        if quema > 0:
            for i in range(6): elipse(cr, 20 * math.sin(i + t), -240 - 60 * i - 40 * ((t * 1.4) % 1), 40 + 16 * i, 32 + 12 * i); plano(cr, (90, 80, 110), 0, .5 * quema)
            for i in range(8): an = i * TAU / 8 + t * 5; linea(cr, [(0, -210), (math.cos(an) * 70, -210 + math.sin(an) * 70)], 7, AMARILLO, .5 + .5 * math.sin(t * 30 + i))
def tostada(cr, x, y, e, t, expr="feliz", g=0.0):
    with en(cr, x, y, e, g):
        caja(cr, -70, -80, 140, 160, 40); vol(cr, (240, 170, 80), 8); caja(cr, -54, -64, 108, 128, 30); plano(cr, (255, 220, 150)); ojos(cr, 0, -14, 16, expr, (0, -.3), t, (255, 220, 150)); boca(cr, 0, 22, 16, expr, t)
def taza(cr, x, y, e, t):
    with en(cr, x, y, e):
        caja(cr, -50, -90, 100, 90, 18); vol(cr, (255, 90, 120), 8); elipse(cr, 60, -48, 26, 30); col(cr, INK); cr.set_line_width(20); cr.stroke(); elipse(cr, 60, -48, 26, 30); col(cr, (255, 90, 120)); cr.set_line_width(9); cr.stroke()
        for i in range(3): linea(cr, [(-26 + 26 * i, -110), (-26 + 26 * i + 14 * math.sin(t * 3 + i), -150), (-26 + 26 * i, -190)], 8, BLANCO, .6, curva=True)
def mesa(cr, x, y, w=700):
    caja(cr, x - w / 2, y - 26, w, 30, 10); vol(cr, (255, 160, 90), 8); [(caja(cr, x + q - 14, y, 28, 170, 8), vol(cr, (220, 120, 70), 6)) for q in (-w / 2 + 50, w / 2 - 80)]
def icono(cr, i, x, y, r, t, k=1.0):
    """Las cinco formas en pequeño: 0 roca, 1 estrella, 2 rayo, 3 burbuja, 4 sol."""
    if k <= 0: return
    with en(cr, x, y, rebote(k)):
        elipse(cr, 0, 0, r, r); vol(cr, ((255, 140, 60), (255, 90, 90), (130, 110, 255), (60, 210, 230), (255, 200, 40))[i], 8)
        if i == 0: roca(cr, 0, 0, r * .55, (150, 120, 110), 2)
        if i == 1: estrella_c(cr, 0, 0, r * .45, (255, 120, 100), t, "picaro", False)
        if i == 2: poli(cr, [(-r * .2, -r * .7), (r * .3, -r * .1), (0, -r * .05), (r * .2, r * .7), (-r * .3, 0), (0, -.05 * r)]); vol(cr, AMARILLO, 5)
        if i == 3: elipse(cr, 0, 0, r * .55, r * .55); col(cr, BLANCO, .9); cr.set_line_width(8); cr.stroke(); elipse(cr, -r * .2, -r * .2, r * .12, r * .12); plano(cr, BLANCO)
        if i == 4: estrella_c(cr, 0, 0, r * .48, (255, 220, 60), t, "chulo", False)
NUM = ["1", "2", "3", "4", "5"]

# =================== intro ===================
@e2
def tostada(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vcam(cr, zoom(lt, d, 1.02, .07), 900, 620):
        capa(cr, cocina_sim, S, dx=-6 * lt)
        # por la ventana asoman las cinco amenazas
        for i in range(5):
            k = clamp((lt - 1.5 - i * .35) / .4)
            if k > 0: icono(cr, i, 520 + i * 125 + 6 * math.sin(lt * 2 + i), 300 + 30 * math.sin(lt * 1.5 + i), 52, lt, k)
        mesa(cr, 1300, 860, 760)
        taza(cr, 1500, 834, 1.0, lt)
        # la tostadora y la tostada que salta
        with en(cr, 1180, 834): caja(cr, -110, -150, 220, 150, 30); vol(cr, (200, 210, 230), 9); [caja(cr, q - 30, -160, 60, 20, 8) for q in (-50, 50)]; plano(cr, INK)
        sy = 834 - 150 - 260 * max(0, math.sin(min(lt, 1.0) * math.pi)) if lt < 1.0 else 834 - 150
        tostada(cr, 1130, sy - 40, .9, lt, "susto" if lt > c1 else "feliz", .2 * math.sin(lt * 3)); tostada(cr, 1235, 834 - 190, .8, lt, "feliz")
        dumi(cr, 760, 980, .82, "susto" if lt > c1 else "feliz", (-.6, -.6) if lt > c1 else (.6, 0), lt, mi=(-170, -330), md=(220, -420 + 20 * math.sin(lt * 4)), incl=-.05 * math.sin(lt))
    if lt > c1: rot(cr, "5 FORMAS", lt, c1 + .2, 640, 150, 110)

@e2
def lista(cr, t, lt, d, q):
    c1 = q_(q, 1); u = lt - c1
    with vcam(cr, zoom(lt, d), 960, 560):
        capa(cr, espacio, blur=2, dx=-8 * lt)
        tierra_c(cr, 1520, 920, 340, lt, "susto" if lt > c1 else "normal", (-.5, -.4))
        # cinco cartas boca abajo
        for i in range(5):
            x = 260 + i * 250; y = 380 + 16 * math.sin(lt * 2 + i); k = clamp((lt - i * .2) / .4)
            luz = lt > c1 and i == 4
            with en(cr, x, y, rebote(k) * (1 + (.12 * math.sin(lt * 6) if luz else 0)), .06 * math.sin(lt + i)):
                if luz: halo(cr, 0, 0, 220, (255, 240, 150), .8)
                caja(cr, -90, -130, 180, 260, 20); vol(cr, (255, 200, 40) if luz else (120, 80, 220), 9); texto(cr, "?" if not luz else "!", 0, 0, 130, "simulacro", BLANCO if not luz else ROJO, fondo=.08)
        dumi(cr, 640, 1010, .7, "susto" if lt > c1 else "picaro", (.2, -.6), lt, traje="astro", casco=True, mi=(-180, -440), md=(200, -480), sombra_=False)
        marga(cr, 1010, 1010, .66, "duda" if lt < c1 else "susto", (-.3, -.5), lt, md=(160, -480), gd="señala", ad=-1.0, sombra_=False)
    rot(cr, "UNA ES PROBABLE" if lt > c1 else "TÚ Y MARGA", lt, (c1 + .2) if lt > c1 else .3, 960, 140, 92)

# =================== 1 · roca ===================
@e2
def roca(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .08), 960, 600, .004 * math.sin(lt)):
        capa(cr, ciudad_nieve, S + 20, dx=-10 * lt)
        if n < 2:
            k = clamp(lt / max(c1 + 2, 1)); asteroide(cr, lerp(1900, 1250, k), lerp(-60, 260, k), 70, lt, "enfado", 1, 2.6)
            led(cr, "15·02·2013  9:20", 1260, 520, 64, k=clamp((lt - c1) / .3)) if n == 1 else None
            x = 300 + 60 * lt; dumi(cr, x, 980, .8, "feliz" if n == 0 else "duda", (.7, -.5 if n else 0), lt, **paso(lt * 8)); marga(cr, x - 260, 980, .74, "feliz", (.7, 0), lt, **paso(lt * 8 + 1))
        else:
            u = lt - c2
            # el edificio de seis plantas junto a la roca
            with en(cr, 640, 960): caja(cr, -150, -560, 300, 560, 8); vol(cr, (255, 140, 120), 9); [(caja(cr, -110 + 80 * a, -520 + 90 * b, 50, 56, 6), plano(cr, (200, 236, 255), 4)) for a in range(3) for b in range(6)]
            linea(cr, [(860, 960), (860, 400)], 10, BLANCO); texto(cr, "20 M", 960, 680, 80, "simulacro", AMARILLO, giro=-1.57)
            asteroide(cr, 1280, 670 + 10 * math.sin(u * 3), 270, lt, "chulo", .6, 2.5)
            dumi(cr, 1700, 980, .7, "susto", (-.7, -.5), lt, mi=(-180, -460), md=(180, -460))
    if n == 0: rot(cr, "1 · LA ROCA", lt, .3, 700, 150, 100)
    if n >= 2: rot(cr, "COMO UN EDIFICIO", lt, c2 + .3, 900, 150, 84)

@e2
def destello(cr, t, lt, d, q):
    c1 = q_(q, 1)
    if lt < c1:
        with vcam(cr, zoom(lt, c1, 1.02, .1), 1100, 400, .01 * math.sin(lt * 9)):
            capa(cr, ciudad_nieve, S + 20)
            k = ease(lt / .5); halo(cr, 1300, 230, 1400 * k, (255, 250, 210), .95); rayos(cr, 1300, 230, (255, 250, 220), .35 * k, 18, lt * .5, 60)
            asteroide(cr, 1300, 230, 60 * (1 - k * .6), lt, "panico", 1)
            dumi(cr, 700, 980, .8, "panico", (.6, -.7), lt, md=(70, -540), mi=(-70, -540), ad=-2.2, ai=-.9, incl=-.08)
        rot(cr, "30 HIROSHIMAS", lt, .5, 760, 150, 96)
    else:
        u = lt - c1
        with vcam(cr, zoom(u, d - c1, 1.03, .06), 960, 560):
            capa(cr, cocina_sim, S, (90, 110, 230))
            def fuera(cr): grad(cr, 150, 750, (255, 250, 210), (255, 220, 140)); halo(cr, 960, 300, 600, BLANCO, .9)
            ventana_int(cr, 960, 450, 900, 560, fuera)
            for i, (x, f) in enumerate(((560, "dumi"), (960, "marga"), (1360, "p"))):
                xx = x + (0 if u > .8 else lerp(-300 if i == 0 else 300, 0, ease(u / .8)))
                if f == "dumi": dumi(cr, xx, 1060, .82, "feliz", (0, -.8), lt, mi=(-200, -400), md=(200, -400))
                elif f == "marga": marga(cr, xx, 1060, .78, "feliz", (0, -.8), lt, mi=(-200, -400), md=(200, -400))
                else: persona(cr, xx, 1060, .8, "feliz", (0, -.8), lt, pelo=(40, 30, 30), ropa=(255, 140, 40), gorro="gorra", cg=ROJO, mi=(-200, -400), md=(200, -400))
        rot(cr, "¡A LA VENTANA!", lt, c1 + .3, 960, 140, 92)

@e2
def cristal(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2, c3 = q_(q, 1), q_(q, 2), q_(q, 3)
    with vcam(cr, zoom(lt, d, 1.03, .05), 960, 560, (.012 * math.sin(lt * 40) if c2 < lt < c2 + .8 else 0)):
        capa(cr, cocina_sim, S, (90, 110, 230))
        rota = lt > c2
        def fuera(cr): grad(cr, 150, 750, (150, 200, 255), (230, 240, 255)); nube(cr, 800, 300, .8); nube(cr, 1200, 400, .6)
        if not rota: ventana_int(cr, 960, 450, 900, 560, fuera)
        else:
            caja(cr, 960 - 476, 450 - 306, 952, 612, 14); vol(cr, (255, 236, 214), 10); cr.save(); caja(cr, 510, 170, 900, 560, 8); cr.clip(); fuera(cr); cr.restore()
            trozos(cr, 960, 450, clamp((lt - c2) / 1.4), 26); grietas(cr, 960, 450, 300, 12, 3, 1)
        if n < 2:
            s = min(87, int(87 * clamp(lt / max(c2 - .2, 1))))
            led(cr, f"{s} s", 960, 220, 90)
            dumi(cr, 640, 1060, .82, "feliz", (0, -.8), lt, mi=(-200, -400), md=(200, -400)); marga(cr, 1240, 1060, .78, "feliz", (0, -.8), lt, mi=(-200, -400), md=(200, -400))
            if n == 1: cartel(cr, "30 km ÷ 343 m/s ≈ 87 s", 960, 860, 58, k=clamp((lt - c1) / .3))
        elif n == 2:
            u = lt - c2; b = ease(u / .5)
            dumi(cr, 640 - 260 * b, 1060, .82, "panico", (.4, -.3), lt, incl=-.3 * b, mi=(-260, -400), md=(60, -560), sombra_=True)
            marga(cr, 1240 + 260 * b, 1060, .78, "panico", (-.4, -.3), lt, incl=.3 * b, mi=(-60, -560), md=(260, -400))
            texto(cr, "¡CRASH!", 960, 200, 130, "simulacro", AMARILLO, giro=-.08) if u < 1.2 else None
        else:
            u = lt - c3
            dumi(cr, 640, 1060, .82, "agotado", (.3, 0), lt, mi=(-170, -330), md=(170, -330)); marga(cr, 1260, 1060, .78, "agotado", (-.3, 0), lt)
            for i, (x, y) in enumerate(((610, 640), (1240, 650))): caja(cr, x - 40, y, 80, 26, 8); vol(cr, BLANCO, 5)
    if n >= 3: rot(cr, "1.500 HERIDOS", lt, c3 + .2, 620, 150, 90); cartel(cr, "7.200 EDIFICIOS", 1380, 860, 60, (255, 200, 40), k=clamp((lt - c3 - .8) / .3))
    elif n == 0: rot(cr, "AÚN NO", lt, .3, 1500, 380, 80)

@e2
def dino(cr, t, lt, d, q):
    with vcam(cr, zoom(lt, d, 1.0, .12), 960, 500):
        capa(cr, selva, S + 30, dx=-8 * lt)
        k = ease(lt / max(d, 1)); asteroide(cr, 1350, lerp(-160, 120, k), 380, lt, "enfado", 1, 2.2, (140, 110, 130), 7)
        dino(cr, 900, 960, .9, lt, "susto" if lt > .8 else "feliz")
        asteroide(cr, 380, 560, 30, lt, "feliz", 0); texto(cr, "20 M", 380, 470, 46, "simulacro", BLANCO)
        dumi(cr, 1450, 990, .7, "panico", (-.4, -.8), lt, mi=(-240, -520), md=(240, -420))
    rot(cr, "10 KM", lt, .3, 560, 150, 130)

@e2
def dart(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2, c3, c4 = (q_(q, i) for i in (1, 2, 3, 4))
    with vcam(cr, zoom(lt, d, 1.02, .05), 960, 540):
        capa(cr, espacio, dx=-10 * lt)
        if n == 0:
            dumi(cr, 820, 900 + 20 * math.sin(lt * 2), .78, "chulo", (.5, -.3), lt, traje="astro", casco=True, md=(200, -540), gd="señala", ad=-1.2, sombra_=False, incl=.1)
            roca(cr, 1400, 460, 110, (150, 120, 110), 4); cara(cr, 1400, 460, 110, "susto", lt, (150, 120, 110))
            rot(cr, "LA ÚNICA QUE PARAMOS", lt, .3, 960, 140, 84)
        elif n == 1:
            u = lt - c1; k = clamp(u / 3.0)
            roca(cr, 1300, 540, 230, (160, 140, 130), 6); cara(cr, 1300, 540, 230, "normal", lt, (160, 140, 130)); texto(cr, "DÍDIMO", 1300, 840, 50, "simulacro", BLANCO)
            a = u * .6; mx, my = 1300 + 420 * math.cos(a), 540 + 160 * math.sin(a); roca(cr, mx, my, 70, (190, 160, 150), 9); cara(cr, mx, my, 70, "susto" if k > .7 else "normal", lt, (190, 160, 150))
            if k < 1: nave_dart(cr, lerp(200, mx - 90, k), lerp(300, my, k), .7, math.atan2(my - 300, mx - 200))
            else: halo(cr, mx, my, 300, (255, 240, 170), .9 * clamp(1 - (u - 3) / .8)); texto(cr, "¡PUM!", mx, my - 160, 90, "simulacro", AMARILLO)
            dumi(cr, 420, 1000, .6, "feliz" if k < 1 else "susto", (.6, -.4), lt, traje="astro", casco=True, sombra_=False)
            rot(cr, "DART · 2022", lt, c1 + .3, 700, 150, 90)
        elif n == 2:
            u = lt - c2; k = ease(u / 2.0)
            elipse(cr, 1200, 560, lerp(460, 400, k), lerp(200, 170, k)); col(cr, BLANCO, .6); cr.set_line_width(8); cr.set_dash([24, 18]); cr.stroke(); cr.set_dash([])
            roca(cr, 1200, 560, 150, (160, 140, 130), 6); a = u * 1.2; roca(cr, 1200 + lerp(460, 400, k) * math.cos(a), 560 + lerp(200, 170, k) * math.sin(a), 50, (190, 160, 150), 9)
            led(cr, "11:55", 520, 400, 90, k=1); led(cr, "11:23", 520, 640, 90, c=(120, 255, 160), k=clamp((u - .8) / .3))
            dumi(cr, 260, 1010, .55, "feliz", (.6, -.5), lt, traje="astro", casco=True, sombra_=False)
        elif n == 3:
            u = lt - c3
            dumi(cr, 960, 980 + 30 * abs(math.sin(u * 5)), .8, "feliz", (0, -.4), lt, traje="astro", casco=True, mi=(-160, -620), md=(160, -620), gi="puño", gd="puño", sombra_=False)
            for i in range(14): a = i * TAU / 14 + u; elipse(cr, 960 + math.cos(a) * (300 + 80 * u), 500 + math.sin(a) * (200 + 60 * u), 12, 12); plano(cr, ((255, 90, 120), AMARILLO, (90, 220, 255))[i % 3])
            rot(cr, "−32 MIN", lt, c3 + .2, 960, 150, 130)
        else:
            u = lt - c4
            dumi(cr, 700, 980, .8, "susto", (.8, -.4), lt, traje="astro", casco=True, mi=(-230, -400), md=(230, -420), sombra_=False, incl=-.1)
            for i in range(10): x = 1300 + 600 * ((i * .37 + u * .4) % 1); linea(cr, [(x, 200 + 70 * i), (x + 160, 200 + 70 * i)], 6, BLANCO, .5)
            estrella_c(cr, 1500 - 60 * u, 500, 120, (255, 120, 100), lt, "picaro")

# =================== 2 · estrella errante ===================
def galaxia(cr, x, y, r, t, n=4):
    for b in range(n):
        for i in range(36):
            f = i / 35; a = b * TAU / n + f * 4.2 - t * .1; rr = r * (.1 + .9 * f)
            elipse(cr, x + math.cos(a) * rr, y + math.sin(a) * rr * .45, 30 * (1 - f * .6), 20 * (1 - f * .6)); plano(cr, ((255, 160, 220), (190, 160, 255), (255, 230, 160))[(i + b) % 3], 0, .35 * (1 - f * .5))
    halo(cr, x, y, r * .35, (255, 240, 200), .9)
@e2
def rotonda(cr, t, lt, d, q):
    n = tramo(lt, q)
    with vcam(cr, zoom(lt, d, 1.02, .08), 960, 560):
        capa(cr, espacio, (20, 10, 80), (90, 30, 160), (200, 70, 170), 5, blur=2)
        galaxia(cr, 960, 560, 820, lt)
        # coches-estrella en la rotonda
        for i in range(7):
            a = lt * .35 + i * TAU / 7; x = 960 + 600 * math.cos(a); y = 560 + 260 * math.sin(a)
            estrella_c(cr, x, y, 38 + 6 * (i % 3), ((255, 200, 60), (255, 120, 100), (150, 200, 255))[i % 3], lt, "feliz", False)
        a = lt * .35 + .45; x, y = 960 + 600 * math.cos(a), 560 + 260 * math.sin(a)
        auto(cr, x, y + 40, .45, NARANJA, lt, techo=(255, 200, 40), dentro=lambda cr: (elipse(cr, -40, -160, 40, 38), vol(cr, (255, 196, 20), 6)))
        if n >= 2:
            u = lt - q_(q, 2); k = ease(u / 1.5); estrella_c(cr, lerp(1700, 1150, k), lerp(200, 520, k), 70, (255, 90, 90), lt, "picaro")
        dumi(cr, 300, 1010, .62, "feliz" if n < 2 else "susto", (.6, -.3), lt, traje="astro", casco=True, sombra_=False)
    rot(cr, "2 · LA ESTRELLA" if n == 0 else ("¡DEMASIADO CERCA!" if n == 2 else "UNA ROTONDA"), lt, .3 if n == 0 else q_(q, n) + .2, 960, 140, 90)

def nube_oort(cr, x, y, r, t, k=1.0):
    g = np.random.default_rng(8)
    for i in range(110):
        a = g.random() * TAU; rr = r * (.75 + .3 * g.random()); elipse(cr, x + math.cos(a + t * .02) * rr, y + math.sin(a + t * .02) * rr * .8, 9 + 6 * g.random(), 8); plano(cr, (220, 250, 255), 2, .9 * k)
    elipse(cr, x, y, r * 1.05, r * .84); col(cr, (200, 240, 255), .25 * k); cr.set_line_width(r * .3); cr.stroke()
    estrella_c(cr, x, y, 40, (255, 220, 60), t, "feliz", False)
@e2
def scholz(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2, c3 = q_(q, 1), q_(q, 2), q_(q, 3)
    if n == 0:
        with vcam(cr, zoom(lt, c1, 1.02, .06), 960, 560):
            capa(cr, cumbre, S + 30)
            halo(cr, 960, 860, 260, (255, 160, 60), .8)
            for i in range(5): poli(cr, [(960 - 50 + 25 * i, 900), (960 - 20 + 10 * i + 20 * math.sin(lt * 8 + i), 780 - 40 * (i % 2)), (960 - 10 + 25 * i, 900)]); plano(cr, (255, 140 + 20 * i, 40))
            persona(cr, 640, 990, .74, "feliz", (.4, -.8), lt, piel=(230, 170, 130), pelo=(70, 40, 30), peinado="rizos", ropa=(170, 110, 60), barba=True, md=(130, -560), gd="señala", ad=-1.6)
            dumi(cr, 1320, 990, .74, "normal", (-.2, -.8), lt, traje="mono")
            estrella_c(cr, 1560, 230, 14, (255, 100, 90), lt, "normal", False)
        rot(cr, "HACE 70.000 AÑOS", lt, .3, 820, 150, 90)
    elif n < 3:
        with vcam(cr, zoom(lt, d, 1.03, .05), 960, 540):
            capa(cr, espacio, dx=-6 * lt)
            nube_oort(cr, 760, 560, 420, lt)
            u = lt - c1; k = clamp(u / max(c3 - c1, 1)); sx, sy = lerp(1900, 900, k), lerp(-80, 980, k)
            estrella_c(cr, sx, sy, 70, (255, 90, 80), lt, "picaro"); estrella_c(cr, sx + 120, sy - 60, 28, (190, 90, 120), lt, "feliz", False)
            if n == 1: cartel(cr, "0,8 AÑOS LUZ", 1450, 860, 60, k=clamp((u - .5) / .3))
            else: rot(cr, "NUBE DE OORT", lt, c2 + .2, 760, 150, 90)
            dumi(cr, 220, 1010, .5, "susto", (.6, -.3), lt, traje="astro", casco=True, sombra_=False)
    else:
        u = lt - c3
        with vcam(cr, zoom(u, d - c3, 1.03, .06), 960, 560):
            capa(cr, cumbre, S + 30)
            fl = (u % 3) < .5
            estrella_c(cr, 1400, 260, 10 + (60 if fl else 0), (255, 100, 90), lt, "picaro", fl)
            persona(cr, 560, 990, .74, "duda", (.6, -.8), lt, piel=(230, 170, 130), pelo=(70, 40, 30), peinado="rizos", ropa=(170, 110, 60), barba=True)
            with en(cr, 1250, 700, 1, -.7): caja(cr, -20, -30, 260, 60, 20); vol(cr, (60, 90, 200), 7); linea(cr, [(40, 30), (-60, 260)], 10); linea(cr, [(40, 30), (120, 260)], 10)
            dumi(cr, 1000, 990, .78, "susto" if fl else "duda", (.8, -.8), lt, mi=(-200, -380), md=(230, -400), gd="agarra")
        rot(cr, "50 VECES MÁS DÉBIL", lt, c3 + .3, 760, 150, 84)

@e2
def nueces(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .06), 960, 560, (.01 * math.sin(lt * 30) if c1 + .6 < lt < c1 + 1.4 else 0)):
        capa(cr, espacio, (30, 20, 100), (90, 50, 180), (230, 100, 170), 9)
        suave(cr, [(-W, 2 * H), (0, 900), (W * .5, 860), (W, 900), (2 * W, 2 * H)]); vol(cr, (150, 120, 220), 9, d=.03)
        # el nogal con cometas por nueces
        tubo(cr, [(1100, 900), (1110, 650), (1090, 450)], 70, MADERA)
        for x, y, r in ((1000, 380, 200), (1240, 360, 190), (1110, 230, 210)): elipse(cr, x, y, r, r * .8); vol(cr, (60, 170, 100), 9)
        g = np.random.default_rng(4); sac = lt > c1 + .6
        for i in range(9):
            x0, y0 = 900 + 400 * g.random(), 200 + 260 * g.random()
            if sac and i % 2 == 0:
                u = lt - c1 - .6; cometa(cr, x0 - 500 * u, y0 + 300 * u * u, .7, 2.6, lt, "susto")
            else: elipse(cr, x0, y0, 26, 24); vol(cr, (200, 240, 255), 6)
        if n >= 1:
            u = lt - c1; k = ease(u / .6)
            estrella_c(cr, lerp(1900, 1340, k), 760, 90, (255, 100, 90), lt, "enfado")
        dumi(cr, 420, 990, .78, "duda" if n == 0 else "panico", (.6, -.6), lt, md=(200, -520), gd="señala", ad=-.7, **(dict(mi=(-150, -560), gi="agarra") if n == 2 else {}))
        if n == 2:
            with en(cr, 303, 330): cr.move_to(-160, 0); cr.curve_to(-160, -160, 160, -160, 160, 0); cr.close_path(); vol(cr, ROJO, 9); linea(cr, [(0, 0), (0, 230)], 10)
    if n == 0: rot(cr, "MITO", lt, .3, 640, 150, 130)
    else: rot(cr, "BASTA UNA PATADA", lt, c1 + .3, 640, 150, 86)

@e2
def gliese(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    if n < 2:
        with vcam(cr, zoom(lt, c2, 1.02, .06), 960, 540):
            capa(cr, espacio, dx=-8 * lt)
            nube_oort(cr, 760, 560, 420, lt)
            k = clamp(lt / max(c2, 1)); estrella_c(cr, lerp(1640, 1300, k), lerp(300, 480, k), 150, (255, 150, 60), lt, "chulo")
            texto(cr, "GLIESE 710", lerp(1640, 1300, k), lerp(300, 480, k) + 220, 54, "simulacro", BLANCO)
            if n == 1: led(cr, "+1.300.000 AÑOS", 760, 880, 66, k=clamp((lt - c1) / .3))
            dumi(cr, 200, 1010, .5, "susto", (.6, -.3), lt, traje="astro", casco=True, sombra_=False)
        if n == 1: rot(cr, "16.000 VECES TIERRA-SOL", lt, c1 + .4, 960, 140, 76)
    else:
        u = lt - c2
        with vcam(cr, zoom(u, d - c2, 1.03, .05), 960, 560):
            capa(cr, noche_ciudad, S - 40)
            halo(cr, 1300 - 40 * u, 230, 360, (255, 220, 160), .9); rayos(cr, 1300 - 40 * u, 230, (255, 240, 190), .3, 12, lt, 30); elipse(cr, 1300 - 40 * u, 230, 34, 34); plano(cr, BLANCO)
            dumi(cr, 700, 1000, .8, "feliz", (.6, -.8), lt, md=(160, -560), gd="señala", ad=-1.4); marga(cr, 1000, 1000, .76, "susto", (.6, -.8), lt)
        rot(cr, "LO MÁS BRILLANTE", lt, c2 + .3, 760, 150, 90)

@e2
def orbita(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2, c3 = (q_(q, i) for i in (1, 2, 3))
    with vcam(cr, zoom(lt, d, 1.02, .05), 960, 540):
        capa(cr, espacio, (30, 14, 100), (120, 40, 180), (240, 100, 170), 11)
        if n < 2:
            estrella_c(cr, 760, 560, 70, (255, 210, 50), lt, "normal", False)
            wob = .12 * math.sin(lt * 2) if n == 1 else 0
            elipse(cr, 760, 560, 300 * (1 + wob), 200 * (1 - wob)); col(cr, (120, 220, 255), .7); cr.set_line_width(6); cr.stroke()
            a = lt * .8; tierra_c(cr, 760 + 300 * (1 + wob) * math.cos(a), 560 + 200 * (1 - wob) * math.sin(a), 46, lt, "susto" if n == 1 else "normal")
            planeta(cr, 760 + 600 * math.cos(lt * .3 + 2), 560 + 380 * math.sin(lt * .3 + 2), 80, (230, 170, 110), bandas=((-.4, .2, (200, 120, 80)), (.1, .2, (255, 220, 170))))
            u = lt; k = clamp(u / max(c2, 1)); estrella_c(cr, lerp(1900, 1450, k), lerp(150, 330, k), 90, (255, 100, 90), lt, "picaro")
            texto(cr, "HACE 2,8 M AÑOS", 1480, 520, 50, "simulacro", BLANCO)
            if n == 0: rot(cr, "KAIB Y RAYMOND · 2024", lt, .4, 960, 140, 76)
            else: rot(cr, "LA ÓRBITA CAMBIA", lt, c1 + .3, 960, 140, 90)
        elif n == 2:
            u = lt - c2
            estrella_c(cr, 860, 560, 120, (255, 210, 50), lt, "susto"); estrella_c(cr, 1080 + 30 * math.sin(u), 520, 110, (255, 100, 90), lt, "picaro")
            dumi(cr, 1500, 1000, .7, "chulo", (-.5, -.3), lt, traje="astro", casco=True, sombra_=False, md=(160, -300))
            rot(cr, "RARÍSIMO", lt, c2 + .3, 960, 150, 120)
        else:
            u = lt - c3
            galaxia(cr, 1500, 360, 300, lt); halo(cr, 1500, 360, 300 * (1 + .3 * math.sin(u * 4)), (190, 160, 255), .5)
            dumi(cr, 700, 1000, .8, "susto", (.8, -.6), lt, traje="astro", casco=True, sombra_=False, mi=(-220, -380), md=(230, -400))

# =================== 3 · rayos gamma ===================
def chorros(cr, x, y, l, ang, t, k=1.0):
    for sg in (-1, 1):
        a = ang + (0 if sg > 0 else math.pi); dx, dy = math.cos(a), math.sin(a); px, py = -dy, dx
        poli(cr, [(x, y), (x + dx * l + px * l * .08, y + dy * l + py * l * .08), (x + dx * l - px * l * .08, y + dy * l - py * l * .08)]); col(cr, (200, 180, 255), .55 * k); cr.fill()
        poli(cr, [(x, y), (x + dx * l + px * l * .03, y + dy * l + py * l * .03), (x + dx * l - px * l * .03, y + dy * l - py * l * .03)]); col(cr, (255, 255, 240), .8 * k); cr.fill()
@e2
def faro(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .06), 960, 540, (.008 * math.sin(lt * 33) if n == 1 else 0)):
        capa(cr, espacio, (16, 10, 70), (80, 30, 160), (190, 60, 170), 13)
        if n == 0:
            galaxia(cr, 1350, 480, 380, lt)
            dumi(cr, 600, 1000, .8, "duda", (.7, -.5), lt, traje="astro", casco=True, sombra_=False, md=(250, -420), gd="señala", ad=-.6)
            rot(cr, "3 · EL RAYO", lt, .3, 700, 150, 100)
        elif n == 1:
            u = lt - c1
            for i, x in enumerate((600, 1100, 1550)):
                satelite(cr, x, 520 + 30 * math.sin(u * 2 + i), .8, lt, "panico", .2 * math.sin(u * 5 + i))
                for j in range(5): a = u * 3 + j * TAU / 5; elipse(cr, x + 130 * math.cos(a), 360 + 30 * math.sin(a), 12, 12); plano(cr, AMARILLO)
            halo(cr, 960, 540, 1500, (255, 255, 240), .5 * (1 - clamp(u / 2)))
            rot(cr, "9·10·2022", lt, c1 + .3, 960, 150, 100)
        else:
            u = lt - c2; k = ease(u / 1.2)
            estrella_c(cr, 1100, 540, lerp(220, 60, k), (150, 150, 255), lt, "panico" if k < 1 else "enfado", k < .5)
            if k >= .3: chorros(cr, 1100, 540, 1400, -.5 + .15 * math.sin(u), lt, clamp((k - .3) / .4))
            dumi(cr, 400, 1000, .7, "panico", (.7, -.4), lt, traje="astro", casco=True, sombra_=False, mi=(-230, -560), md=(230, -560))
            rot(cr, "COMO UN FARO", lt, c2 + .3, 700, 150, 96)

@e2
def boat(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .06), 960, 560):
        capa(cr, espacio, (20, 10, 80), (110, 40, 170), (240, 110, 160), 15)
        if n == 0:
            with en(cr, 1200, 640, 1 + .03 * math.sin(lt * 4)):
                halo(cr, 0, -100, 420, (255, 230, 120), .7); caja(cr, -160, 180, 320, 90, 14); vol(cr, (120, 70, 200), 9)
                cr.move_to(-200, -260); cr.line_to(200, -260); cr.curve_to(200, 0, 100, 80, 0, 90); cr.curve_to(-100, 80, -200, 0, -200, -260); cr.close_path(); vol(cr, (255, 200, 40), 10); caja(cr, -40, 90, 80, 90, 10); vol(cr, (255, 200, 40), 8)
                texto(cr, "BOAT", 0, -110, 110, "simulacro", BLANCO, fondo=.06)
            dumi(cr, 560, 1000, .8, "feliz", (.6, -.4), lt, traje="astro", casco=True, sombra_=False, mi=(-170, -600), md=(170, -600))
            rot(cr, "EL MÁS BRILLANTE", lt, .3, 700, 150, 90)
        elif n == 1:
            u = lt - c1
            linea(cr, [(200, 500), (1720, 500)], 14, BLANCO, .8); [linea(cr, [(200 + i * 190, 480), (200 + i * 190, 520)], 8, BLANCO) for i in range(9)]
            chorros(cr, 200, 500, 1700 * ease(u / 2), 0, lt); galaxia(cr, 200, 500, 140, lt)
            tierra_c(cr, 1720, 500, 90, lt, "normal")
            with en(cr, 1300, 820, 1 + .05 * math.sin(u * 3)): elipse(cr, 0, 0, 110, 90); vol(cr, (120, 230, 160), 8); elipse(cr, 10, 10, 40, 36); vol(cr, (60, 160, 110), 5); ojos(cr, -10, -30, 18, "feliz", (0, 0), lt, (120, 230, 160))
            cartel(cr, "2.000 MILLONES DE AÑOS LUZ", 900, 300, 56, k=clamp(u / .3))
        else:
            u = lt - c2
            tierra_c(cr, 960, 1200, 620, lt, "susto", (0, -.6), atm=1.0)
            for i in range(6): a = -2.6 + i * .3; elipse(cr, 960 + 700 * math.cos(a), 1200 + 700 * math.sin(a), 40, 16); plano(cr, (150, 230, 255), 0, .6 + .3 * math.sin(u * 8 + i))
            dumi(cr, 960, 600, .55, "susto", (0, -.6), lt, traje="astro", casco=True, sombra_=False, mi=(-160, -480), md=(160, -480))
            rot(cr, "HORAS DE TEMBLOR", lt, c2 + .3, 960, 150, 90)

@e2
def ozono(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2, c3 = (q_(q, i) for i in (1, 2, 3))
    if n < 2:
        with vcam(cr, zoom(lt, c2, 1.02, .06), 960, 540):
            capa(cr, espacio, dx=-6 * lt)
            tierra_c(cr, 1400, 560, 220, lt, "panico" if n == 1 else "susto")
            hole = clamp((lt - c1) / 2.0) if n == 1 else 0
            cr.new_sub_path(); cr.arc(1400, 560, 290, 0, TAU); col(cr, (120, 220, 255), .45 * (1 - hole * .6)); cr.set_line_width(26); cr.stroke()
            if n == 1:
                for i in range(6): a = -1.2 + i * .5; elipse(cr, 1400 + 290 * math.cos(a), 560 + 290 * math.sin(a), 30 * hole, 30 * hole); plano(cr, (20, 10, 60))
            chorros(cr, 0, 560, 1250 * ease(lt / 1.5), 0, lt)
            dumi(cr, 1000, 1010, .5, "panico" if n == 1 else "susto", (.7, -.3), lt, traje="astro", casco=True, sombra_=False)
            if n == 0: cartel(cr, "< 6.000 AÑOS LUZ", 560, 860, 60, k=clamp((lt - .6) / .3))
            else: led(cr, "10 s", 560, 860, 90, k=clamp((lt - c1) / .3))
        rot(cr, "OZONO A LA MITAD" if n == 1 else "ACÉRCALO", lt, (c1 + .5) if n == 1 else .3, 760, 150, 90)
    elif n == 2:
        u = lt - c2
        with vcam(cr, zoom(u, c3 - c2, 1.03, .06), 960, 560):
            capa(cr, cielo_mar, 640, "dia")
            caja(cr, -50, 860, 2100, 300, 0); vol(cr, (255, 220, 140), 0, som=0)
            with en(cr, 1350, 980): linea(cr, [(0, 0), (0, -420)], 12); cr.move_to(-230, -400); cr.curve_to(-230, -560, 230, -560, 230, -400); cr.close_path(); vol(cr, mez((255, 90, 140), (90, 50, 50), clamp(u / 3)), 9)
            for i in range(4): elipse(cr, 1350 - 120 + 80 * i, 560 - 40 * ((u * 2 + i) % 1) * 3, 20, 26); plano(cr, NARANJA, 0, .7)
            r = clamp(u / 2.5); dumi(cr, 820, 1010, .82, "panico" if r > .4 else "feliz", (.4, -.7), lt, mi=(-200, -500), md=(200, -500), manga=mez((255, 104, 30), (255, 40, 40), r))
            halo(cr, 820, 700, 300 * r, (255, 60, 60), .4)
        rot(cr, "EL SOL QUEMA", lt, c2 + .3, 760, 150, 96)
    else:
        u = lt - c3
        with vcam(cr, zoom(u, d - c3, 1.03, .05), 960, 560):
            capa(cr, cielo_mar, 640, "dia")
            with en(cr, 1200, 520): caja(cr, -260, -200, 520, 400, 20); vol(cr, BLANCO, 9); caja(cr, -260, -200, 520, 90, 20); vol(cr, ROJO, 9)
            texto(cr, "5 AÑOS", 1200, 560, 120, "simulacro", ROJO)
            dumi(cr, 600, 1010, .82, "agotado", (.6, -.3), lt)
        rot(cr, "MÍNIMO", lt, c3 + .3, 1200, 250, 80)

@e2
def hipotesis(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    if n < 2:
        with vcam(cr, zoom(lt, c2, 1.02, .06), 960, 560):
            capa(cr, fondo_marino, .35)
            for i in range(10):
                muere = i < 6 and lt > 1.2 + i * .25
                x = 220 + i * 160; y = 860 + 20 * math.sin(lt * 2 + i)
                trilobites(cr, x, y + (60 if muere else 0), .9, lt, "agotado" if muere else "feliz", mez((200, 150, 90), (120, 120, 140), .7 if muere else 0), 3.14 if muere else .1 * math.sin(lt + i))
            if n == 1:
                with en(cr, 960, 480, rebote((lt - c1) / .4), -.12): caja(cr, -420, -90, 840, 180, 20); col(cr, ROJO); cr.set_line_width(18); cr.stroke(); texto(cr, "HIPÓTESIS", 0, 0, 110, "simulacro", ROJO, borde=0, fondo=0)
                for i in range(8): elipse(cr, 120 + i * 240, 150, 120, 60); plano(cr, BLANCO, 0, .3)
            dumi(cr, 1700, 1010, .66, "duda" if n == 1 else "susto", (-.6, 0), lt, traje="astro", casco=True)
        if n == 0: rot(cr, "6 DE CADA 10", lt, .5, 760, 150, 100)
    else:
        u = lt - c2; z = 1 + .5 * ease(u / 3)
        with vcam(cr, 1.05 / z + .0, 960, 540):
            capa(cr, espacio, (10, 6, 50), (60, 20, 130), (160, 50, 150), 17)
            galaxia(cr, 960, 540, 700, lt, 5)
            for i in range(6): galaxia(cr, 960 + 900 * math.cos(i), 540 + 500 * math.sin(i), 160, lt, 3)
            dumi(cr, 960, 900, .5, "susto", (0, -.6), lt, traje="astro", casco=True, sombra_=False, mi=(-160, -440), md=(160, -440))
        rot(cr, "ALGO MÁS GRANDE", lt, c2 + .3, 960, 150, 96)

# =================== 4 · vacío ===================
def ladera(cr, k=0.0):
    poli(cr, [(-200, 300), (300, 360), (560, 470), (700, 430), (840, 470), (1100, 620), (1380, 800), (1520, 760), (1660, 800), (2100, 900), (2100, 1300), (-200, 1300)]); vol(cr, (120, 90, 220), 10, d=.03)
    texto(cr, "AQUÍ", 700, 560, 50, "simulacro", BLANCO); texto(cr, "¿MÁS ABAJO?", 1520, 900, 50, "simulacro", BLANCO, maxw=360)
@e2
def pelota(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .06), 960, 540):
        capa(cr, espacio, (30, 20, 110), (120, 60, 200), (255, 130, 170), 19, blur=1)
        if n == 0:
            dumi(cr, 960, 920 + 20 * math.sin(lt * 2), .8, "duda", (0, -.4), lt, traje="astro", casco=True, sombra_=False, incl=.1 * math.sin(lt), mi=(-200, -360), md=(200, -360))
            for i in range(30): elipse(cr, (i * 173 + lt * 30) % W, (i * 97) % H, 4, 4); plano(cr, BLANCO, 0, .5)
            rot(cr, "4 · EL VACÍO", lt, .3, 960, 150, 100)
        else:
            ladera(cr)
            wob = 10 * math.sin(lt * 5)
            elipse(cr, 700 + wob, 380, 54, 54); vol(cr, (255, 200, 40), 8); cara(cr, 700 + wob, 380, 54, "susto" if n == 2 else "normal", lt, (255, 200, 40))
            if n == 2: cartel(cr, "BOSÓN DE HIGGS · CERN 2012", 960, 200, 52, k=clamp((lt - c2) / .3)); texto(cr, "NUESTRO UNIVERSO", 700, 290, 40, "simulacro", BLANCO)
            dumi(cr, 300, 400, .4, "duda", (.6, .4), lt, traje="astro", casco=True, sombra_=False)

@e2
def burbuja(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .06), 960, 540, .004 * math.sin(lt * 3)):
        capa(cr, espacio, (30, 20, 110), (120, 60, 200), (255, 130, 170), 19)
        if n == 0:
            ladera(cr); k = ease(lt / 1.6)
            x = lerp(700, 1520, k); y = lerp(380, 700, k) - 120 * math.sin(k * math.pi)
            elipse(cr, x, y, 54, 54); vol(cr, (255, 200, 40), 8); cara(cr, x, y, 54, "panico", lt, (255, 200, 40))
            if lt > 1.6: halo(cr, 1520, 700, 400 * ease((lt - 1.6) / .6), (120, 255, 220), .8)
        else:
            u = lt - c1; R = 120 + 700 * ease(u / max(d - c1, 1))
            for i in range(14): estrella_c(cr, (i * 260 + 80) % W, (i * 157 + 90) % H, 16, (255, 240, 200), lt, "feliz", False)
            cr.new_sub_path(); cr.arc(960, 560, R, 0, TAU); col(cr, (20, 240, 200), .9); cr.fill_preserve(); col(cr, BLANCO); cr.set_line_width(14); cr.stroke()
            halo(cr, 960, 560, R * 1.2, (150, 255, 230), .4)
            if n == 2:
                for i in range(5): a = i * TAU / 5 + u * .3; atomo(cr, 960 + R * .5 * math.cos(a), 560 + R * .42 * math.sin(a), 120, lt, "panico", clamp((u - (c2 - c1) - i * .3) / 1.2))
            dumi(cr, 1700, 1010, .6, "panico", (-.7, -.3), lt, traje="astro", casco=True, sombra_=False, mi=(-220, -420), md=(60, -520))
    rot(cr, "A LA VELOCIDAD DE LA LUZ" if n == 1 else ("LOS ÁTOMOS SE DESHACEN" if n == 2 else "UNA BURBUJA"), lt, q_(q, n) + .3, 900, 150, 80)

@e2
def aviso(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    corte = c1 + 2.2
    if lt < corte:
        with vcam(cr, zoom(lt, corte, 1.03, .05), 960, 600):
            capa(cr, cocina_sim, S)
            mesa(cr, 1100, 860, 900); taza(cr, 950, 834, .9, lt); tostada(cr, 1200, 800, .7, lt, "feliz")
            dumi(cr, 700, 1010, .8, "feliz", (.5, 0), lt, md=(230, -340 + 20 * math.sin(lt * 6)))
            marga(cr, 1500, 1010, .76, "feliz", (-.5, 0), lt, mi=(-230, -340))
            # el borde de la burbuja (solo lo ve el espectador)
            bx = lerp(2600, 1200, clamp((lt - c1) / 2.2)) if lt > c1 else 2600
            cr.new_sub_path(); cr.arc(bx + 900, 540, 900, 0, TAU); col(cr, (20, 240, 200), .85); cr.fill_preserve(); col(cr, BLANCO); cr.set_line_width(16); cr.stroke()
        if n == 0: rot(cr, "NO LA VERÍAS", lt, .3, 760, 150, 100)
    else:
        u = lt - corte
        grad(cr, 0, H, (20, 200, 190), (60, 240, 210), (190, 255, 240))
        for i in range(20): a = i * 1.3 + u * .2; poli(cr, [(960 + 900 * math.cos(a), 540 + 600 * math.sin(a)), (960 + 960 * math.cos(a + .1), 540 + 640 * math.sin(a + .1)), (960 + 840 * math.cos(a + .2), 540 + 560 * math.sin(a + .2))]); plano(cr, BLANCO, 0, .25)
        for i in range(8): elipse(cr, 960 + 300 * math.cos(u + i), 540 + 200 * math.sin(u * 1.3 + i), 12, 12); plano(cr, BLANCO, 0, .6)
        rot(cr, "SIN DOLOR", lt, corte + .3, 960, 500, 130)

@e2
def vuelta(cr, t, lt, d, q):
    n = tramo(lt, q); c = [q_(q, i) for i in range(6)]
    with vcam(cr, zoom(lt, d, 1.02, .05), 960, 560):
        capa(cr, laboratorio, S, (120, 70, 210))
        if n < 2:
            # pizarra con las cinco ordenadas; al darle la vuelta se invierte
            fl = clamp((lt - c[1] - .2) / .8) if n == 1 else 0; sx = math.cos(fl * math.pi)
            with en(cr, 1150, 470):
                cr.save(); cr.scale(max(abs(sx), .02), 1)
                caja(cr, -560, -300, 1120, 600, 24); vol(cr, (40, 90, 70), 12)
                orden = [0, 1, 2, 3, 4] if fl < .5 else [3, 2, 1, 0, 4]
                for j, i in enumerate(orden):
                    h = (60 + 50 * j) if fl < .5 else (60 + 50 * (4 - j) if i != 4 else 300)
                    if fl >= .5: h = (40, 60, 90, 200, 300)[j] if True else h
                    x = -420 + j * 210; caja(cr, x - 60, 240 - h, 120, h, 12); vol(cr, ((255, 140, 60), (255, 90, 90), (130, 110, 255), (60, 210, 230), (255, 200, 40))[i], 7)
                    icono(cr, i, x, 200 - h - 70, 56, lt)
                texto(cr, "DESTRUCCIÓN" if fl < .5 else "PROBABILIDAD", 0, -250, 60, "simulacro", BLANCO, fondo=.04)
                cr.restore()
            dumi(cr, 380, 1000, .8, "picaro" if n == 0 else "susto", (.7, -.3), lt, md=(200, -520), gd="señala", ad=-.6)
            if n == 1: rot(cr, "¡SE DA LA VUELTA!", lt, c[1] + .9, 960, 120, 84)
        elif n == 2:
            u = lt - c[2]
            # la tira de ceros que no se acaba
            linea(cr, [(300, 520), (1920 + 200, 520)], 120, (255, 252, 240)); linea(cr, [(300, 460), (2120, 460)], 6); linea(cr, [(300, 580), (2120, 580)], 6)
            texto(cr, "1" + "0" * 26, 1200 - 200 * u, 520, 90, "simulacro", INK, borde=0, fondo=0)
            dumi(cr, 260, 1000, .78, "agotado", (.7, -.4), lt, md=(220, -380), gd="agarra")
            cartel(cr, "790 CEROS", 1300, 820, 80, (255, 200, 40), k=clamp((u - .5) / .3))
        elif n == 3:
            u = lt - c[3]
            with en(cr, 1240, 520, 1, .04): caja(cr, -300, -380, 600, 760, 14); vol(cr, BLANCO, 9); texto(cr, "EXAMEN", 0, -280, 80, "simulacro", INK, borde=0, fondo=0); [linea(cr, [(-220, -150 + 70 * i), (220, -150 + 70 * i)], 6, (150, 170, 220)) for i in range(6)]; texto(cr, "EN 10^790 AÑOS", 0, 300, 50, "simulacro", ROJO, borde=0, fondo=0)
            dumi(cr, 560, 1000, .8, "chulo", (.6, 0), lt, mi=(-170, -300), md=(170, -300), gi="puño", gd="puño", incl=-.05)
            rot(cr, "14.000 MILLONES", lt, c[3] + .3, 600, 150, 90)
        elif n == 4:
            u = lt - c[4]
            elipse(cr, 1200, 760, 360, 90); plano(cr, (40, 20, 70)); texto(cr, "?", 1200, 600 + 20 * math.sin(u * 3), 260, "simulacro", AMARILLO)
            dumi(cr, 560, 1000, .8, "duda", (.7, .3), lt, md=(230, -360), gd="señala", ad=.4)
            rot(cr, "¿EXISTE?", lt, c[4] + .3, 760, 150, 110)
        else:
            u = lt - c[5]
            estrella_c(cr, 1250, 480, 220 * (1 + .05 * math.sin(u * 5)), (255, 210, 50), lt, "chulo")
            dumi(cr, 520, 1000, .8, "susto", (.8, -.5), lt, mi=(-220, -420), md=(220, -420))
            rot(cr, "JUSTO AL REVÉS", lt, c[5] + .3, 760, 150, 96)

# =================== 5 · tormenta solar ===================
@e2
def interruptor(cr, t, lt, d, q):
    c1 = q_(q, 1)
    if lt < c1:
        with vcam(cr, zoom(lt, c1, 1.02, .08), 960, 540):
            capa(cr, espacio, (60, 20, 120), (200, 60, 120), (255, 160, 90), 21)
            estrella_c(cr, 1100, 560, 330 + 10 * math.sin(lt * 3), (255, 200, 40), lt, "picaro")
            dumi(cr, 400, 1010, .6, "duda", (.7, -.3), lt, traje="astro", casco=True, sombra_=False)
        rot(cr, "5 · EL SOL", lt, .3, 760, 150, 100)
    else:
        u = lt - c1; on = 1 if u > .8 else 0
        with vcam(cr, zoom(u, d - c1, 1.03, .05), 960, 560):
            capa(cr, cocina_sim, S, (110, 50, 180), True)
            bombilla(cr, 1150, 360, 1, on); interruptor(cr, 1500, 560, 1, on)
            dumi(cr, 1260, 1010, .82, "feliz" if on else "normal", (.6, -.3), lt, md=(340, -470 + (20 if not on else 0)), gd="señala", ad=0)
        rot(cr, "¡CLIC!", lt, c1 + .8, 1500, 330, 90)

@e2
def telegrafo(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .05), 960, 560):
        if n < 2:
            capa(cr, nieve, S) if n == 0 else capa(cr, cielo_mar, 700, "noche")
            if n == 1:
                for k in range(3): suave(cr, [(-100, 200 + 60 * k), (500, 120 + 60 * k + 30 * math.sin(lt + k)), (1100, 260 + 60 * k), (2000, 140 + 60 * k), (2000, 220 + 60 * k), (1100, 340 + 60 * k), (500, 200 + 60 * k), (-100, 280 + 60 * k)]); plano(cr, ((80, 255, 170), (255, 90, 190), (120, 220, 255))[k], 0, .35)
                palmera(cr, 1500, 760, 1.2); palmera(cr, 300, 760, 1.0)
            for i, x in enumerate((300, 900, 1500)): poste(cr, x, S + 60, .9, (.6 + .4 * math.sin(lt * 9 + i)) if n == 0 else 0, lt)
            linea(cr, [(300 + 81, S + 60 - 407), (900 + 81, S + 60 - 407), (1500 + 81, S + 60 - 407)], 5, INK)
            persona(cr, 720, 1010, .78, "panico", (.5, -.6), lt, pelo=(60, 40, 30), bigote=True, ropa=(110, 70, 160), gorro="chistera", cg=(40, 30, 60), mi=(-200, -560), md=(200, -560))
            dumi(cr, 1200, 1010, .78, "susto" if n == 0 else "feliz", (-.3, -.7), lt)
            rot(cr, "1859" if n == 0 else "AURORAS EN CUBA", lt, .3 if n == 0 else c1 + .3, 760, 150, 100 if n == 0 else 90)
        else:
            u = lt - c2
            capa(cr, cocina_sim, S, (150, 70, 220))
            for i, (x, y) in enumerate(((300, 300), (700, 260), (1150, 280), (1600, 320))): linea(cr, [(x, y), (x + 60, 700), (960, 800)], 8, (40, 40, 60), curva=True)
            congelador(cr, 1550, 960, .9, lt, 0); satelite(cr, 400, 420, .5, lt, "feliz"); bombilla(cr, 1000, 330, .7, 1)
            with en(cr, 700, 620, .9): caja(cr, -50, -90, 100, 180, 16); vol(cr, (40, 40, 60), 7); caja(cr, -40, -76, 80, 140, 8); plano(cr, (120, 220, 255))
            dumi(cr, 1150, 1010, .8, "duda", (.5, -.4), lt, md=(200, -480), gd="señala")
            rot(cr, "HOY: TODO ENCHUFADO", lt, c2 + .3, 960, 150, 90)

@e2
def quebec(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .05), 960, 560):
        if n < 2:
            capa(cr, noche_ciudad, S - 20)
            apag = clamp((lt - .8) / 1.2); cr.rectangle(0, 0, W, H); col(cr, (10, 6, 40), .55 * apag); cr.fill()
            for i in range(3): estrella_c(cr, 300 + 600 * i, 1060, 0, (255, 255, 255), lt, "normal", False) if False else None
            persona(cr, 760, 1010, .76, "susto", (.4, -.5), lt, pelo=(150, 80, 40), ropa=(220, 60, 60), gorro="boina", cg=(40, 80, 160))
            dumi(cr, 1150, 1010, .78, "panico" if apag > .5 else "feliz", (-.4, -.4), lt, mi=(-220, -420), md=(220, -420))
            if n == 0: rot(cr, "QUEBEC · 1989", lt, .3, 760, 150, 100)
            else: rot(cr, "6 MILLONES A OSCURAS", lt, c1 + .2, 960, 150, 86); cartel(cr, "9–12 HORAS", 760, 840, 60, (255, 200, 40), k=clamp((lt - c1 - .6) / .3))
        else:
            u = lt - c2
            capa(cr, pueblo_blanco, S)
            dumi(cr, 760, 1010, .8, "feliz", (.4, -.8), lt, md=(160, -560), gd="señala", ad=-1.5)
            marga(cr, 1080, 1010, .76, "feliz", (.2, -.8), lt, mi=(-210, -400), md=(210, -400))
            rot(cr, "MAYO 2024 · ESPAÑA", lt, c2 + .3, 960, 150, 86)

@e2
def julio(cr, t, lt, d, q):
    n = tramo(lt, q); c1, c2 = q_(q, 1), q_(q, 2)
    with vcam(cr, zoom(lt, d, 1.02, .05), 960, 540):
        capa(cr, espacio, (30, 14, 100), (120, 40, 180), (255, 120, 140), 23)
        estrella_c(cr, 260, 540, 200, (255, 200, 40), lt, "enfado")
        cr.new_sub_path(); cr.arc(260, 540, 1100, -.55, .55); col(cr, BLANCO, .5); cr.set_line_width(6); cr.set_dash([20, 16]); cr.stroke(); cr.set_dash([])
        u = max(0, lt - c1 + .5) if n >= 1 else 0; k = clamp(u / 2.5)
        for i in range(8): elipse(cr, 460 + 900 * k + 60 * math.sin(i * 2), 540 + 120 * math.cos(i * 1.7), 90 * (.5 + k), 70 * (.5 + k)); plano(cr, (255, 120, 60), 0, .45)
        a_t = .24 + .004 * lt; tierra_c(cr, 260 + 1100 * math.cos(a_t), 540 + 1100 * math.sin(a_t), 70, lt, "susto" if n >= 1 else "normal")
        if n == 2:
            g = -.0; cr.save(); elipse(cr, 260 + 1100, 540, 70, 70); col(cr, BLANCO, .5); cr.set_line_width(8); cr.set_dash([14, 10]); cr.stroke(); cr.set_dash([]); cr.restore(); flecha(cr, 260 + 1100 * math.cos(a_t) + 40, 540 + 1100 * math.sin(a_t) - 90, 1420, 450, .4, 40, k=clamp((lt - c2) / .3))
            cartel(cr, "1 SEMANA ANTES", 1500, 300, 56, k=clamp((lt - c2) / .3))
        dumi(cr, 1700, 1010, .55, "susto", (-.6, -.3), lt, traje="astro", casco=True, sombra_=False)
    rot(cr, "23·07·2012", lt, .3, 760, 150, 100) if n == 0 else (rot(cr, "UNA NUBE DE PLASMA", lt, c1 + .3, 900, 150, 84) if n == 1 else None)

@e2
def apagon(cr, t, lt, d, q):
    c1 = q_(q, 1)
    with vcam(cr, zoom(lt, d, 1.03, .05), 960, 560, .003 * math.sin(lt * 2)):
        capa(cr, cocina_sim, S, (90, 40, 150), True)
        cr.rectangle(0, 0, W, H); col(cr, (10, 6, 40), .55); cr.fill()
        transformador(cr, 520, 640, .7, lt); congelador(cr, 1550, 960, .9, lt, 1)
        halo(cr, 1000, 560, 380, (255, 220, 140), .6)
        dumi(cr, 1000, 1010, .82, "panico", (.5, -.2), lt, md=(160, -440), gd="agarra")
        with en(cr, 1180, 560): caja(cr, -12, -60, 24, 70, 6); vol(cr, BLANCO, 5); elipse(cr, 0, -76, 12, 20 + 3 * math.sin(lt * 20)); plano(cr, NARANJA)
        with en(cr, 770, 560, .8, -.2): caja(cr, -50, -90, 100, 180, 16); vol(cr, (40, 40, 60), 7); caja(cr, -40, -76, 80, 140, 8); plano(cr, (70, 60, 90)); texto(cr, "X", 0, 0, 60, "simulacro", ROJO, fondo=0)
    if lt < c1: rot(cr, "SIN LUZ · SIN COBERTURA", lt, .3, 960, 150, 84)
    else: rot(cr, "+2 BILLONES $", lt, c1 + .3, 960, 150, 110)

@e2
def riesgo(cr, t, lt, d, q):
    n = tramo(lt, q); c = [q_(q, i) for i in range(5)]
    if n < 4:
        with vcam(cr, zoom(lt, c[4] if c[4] < 99 else d, 1.02, .05), 960, 560):
            capa(cr, laboratorio, S, (110, 60, 200))
            if n == 0:
                for i in range(5): icono(cr, i, 360 + i * 300, 420 + 20 * math.sin(lt * 2 + i), 90, lt)
                texto(cr, "?", 1500, 700, 200, "simulacro", AMARILLO)
                dumi(cr, 960, 1010, .82, "duda", (0, -.5), lt, md=(230, -380))
            elif n in (1, 2):
                for j, (x, p, tit) in enumerate(((700, .12, "RILEY"), (1300, .03, "OTROS"))):
                    if j == 1 and n < 2: continue
                    with en(cr, x, 500): elipse(cr, 0, 0, 220, 220); vol(cr, (240, 240, 255), 10); cr.move_to(0, 0); cr.arc(0, 0, 210, -math.pi / 2, -math.pi / 2 + TAU * p * clamp((lt - c[j + 1]) / .8)); cr.close_path(); plano(cr, ROJO, 6)
                    texto(cr, tit, x, 790, 60, "simulacro", BLANCO)
                    texto(cr, "12 %" if j == 0 else "¿MENOS?", x, 500, 80, "simulacro", AMARILLO if j == 0 else (60, 200, 150))
                dumi(cr, 1700 if n == 1 else 1000, 1010, .6, "susto" if n == 1 else "duda", (-.5, -.4), lt)
            else:
                linea(cr, [(200, 600), (1720, 600)], 16, BLANCO)
                cartel(cr, "DÉCADAS", 500, 480, 70, (255, 200, 40)); icono(cr, 4, 500, 700, 70, lt)
                cartel(cr, "MILLONES DE AÑOS", 1350, 480, 64, (200, 210, 255)); [icono(cr, i, 1100 + i * 170, 700, 56, lt) for i in range(4)]
                dumi(cr, 960, 1040, .55, "chulo", (0, -.4), lt)
        if n == 1: rot(cr, "POR DÉCADA", lt, c[1] + .3, 960, 120, 70)
        if n == 2: rot(cr, "NO DAMOS CIFRA", lt, c[2] + 1.0, 960, 120, 80)
    else:
        u = lt - c[4]
        with vcam(cr, zoom(u, d - c[4], 1.03, .05), 960, 560):
            capa(cr, pueblo_blanco, S)
            cr.rectangle(0, 560, W, H); col(cr, (10, 6, 40), .35); cr.fill()
            dumi(cr, 760, 1010, .8, "feliz", (.3, -.8), lt, mi=(-170, -330), md=(220, -560))
            marga(cr, 1100, 1010, .76, "feliz", (0, -.8), lt)
            with en(cr, 980, 640): caja(cr, -12, -60, 24, 70, 6); vol(cr, BLANCO, 5); elipse(cr, 0, -76, 12, 20 + 3 * math.sin(lt * 20)); plano(cr, NARANJA)
        rot(cr, "A OSCURAS, PERO VIVOS", lt, c[4] + .3, 960, 150, 84)

@e2
def ventana(cr, t, lt, d, q):
    c1 = q_(q, 1)
    if lt < c1:
        with vcam(cr, zoom(lt, c1, 1.02, .08), 960, 600):
            capa(cr, cocina_sim, S)
            def fuera(cr): grad(cr, 150, 750, (255, 150, 120), (255, 220, 150)); estrella_c(cr, 1000, 560 - 60 * ease(lt / 4), 110, (255, 200, 40), lt, "picaro")
            ventana_int(cr, 960, 450, 900, 560, fuera)
            dumi(cr, 560, 1060, .82, "duda", (.6, -.6), lt, md=(200, -480)); tostada(cr, 560 + 240, 1060 - 480 * .82, .6, lt, "feliz")
            marga(cr, 1400, 1060, .78, "feliz", (-.5, -.6), lt, mi=(-200, -560))
        rot(cr, "VIGILA AL SOL", lt, .5, 960, 140, 96)
    else:
        u = lt - c1
        with vcam(cr, zoom(u, d - c1, 1.03, .06), 960, 560):
            capa(cr, espacio, (40, 20, 120), (160, 50, 200), (255, 130, 170), 29)
            halo(cr, 960, 1500, 900, (150, 200, 255), .6); elipse(cr, 960, 1500, 760, 760); vol(cr, (190, 200, 240), 10)
            dumi(cr, 960, 790 + 4 * math.sin(u * 30), .8, "panico", (0, .5), lt, traje="astro", casco=True, mi=(-220, -260), md=(220, -260), incl=0)
            with en(cr, 1350, 760): roca(cr, 0, 0, 40, (210, 220, 250), 3); texto(cr, "= MONTAÑA", 0, -90, 46, "simulacro", BLANCO)
        rot(cr, "EL MARTES", lt, c1 + .3, 760, 150, 110)
