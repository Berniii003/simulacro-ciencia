"""Largo CUERPO EN JAQUE L2 (SERIE): Scott Kelly, 340 días en el espacio y lo peor fue volver.
Estilo VIVO (ESTILO.md) con el rey (tú, en el papel de Scott) y su gemelo (el mismo rey, con mangas verdes y bigote), 1920x1080.
Mundos: comedor de casa, estación espacial, órbita, interior del cuerpo, estepa de Kazajistán, patio con piscina, pabellón, urgencias, Marte y alta mar."""
import os
import vivo_fondos as F
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES
from lg_extremos import termometro, globulo, gota, reloj_, calendario, burbujas

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "cuerpo"; C = CANALES[CANAL]; PREFIX = C["PREFIX"]
NAME = "L2_espacio"
VOZ = HERE + "/L2_espacio_voz.json"
ROOT = 43.0
VIVO = True
CAPITULOS = {"despegue": "Día 1: todo se te sube a la cabeza", "cuello": "Día 50: la sangre se para", "pies": "Día 100: pies y huesos", "encoge": "Medio año: tu corazón encoge",
             "telomeros": "¿Más joven que su gemelo?", "caida": "Día 340: la caída", "cena": "48 horas después", "genes": "Seis meses después", "poliakov": "¿Aguantarías hasta Marte?"}
SFX = {"alto": "whoosh", "gemelo": "whoosh", "mareo": "hit", "coagulo": "boom", "huesos": "hit", "medida": "whoosh", "radiacion": "hit", "joven": "boom", "mito": "hit", "regla": "whoosh",
       "piscina": "whoosh", "piernas": "boom", "urgencias": "hit", "cenicienta": "whoosh", "mente": "whoosh", "diez": "hit", "anda": "whoosh", "respuesta": "boom", "cierre": "whoosh"}
S = 800; P = (255, 128, 108); A = (40, 104, 226); VG = (40, 180, 110)          # suelo · piel del rey · mono azul de astronauta · mangas del gemelo
MONO = dict(manga=A, pant=A, zap=(255, 200, 20)); TRAJE = dict(manga=(240, 244, 252), pant=(226, 232, 246), zap=(255, 132, 20), guante=(255, 150, 40))

def esc3(fn):
    """La escena se dibuja frase a frase: fn(cr, t, i, u, du) con i = nº de frase, u = tiempo dentro de ella y du = lo que dura. Entre frases, un acercamiento corto."""
    def sc(t, lt, s):
        su, cr = lienzo(); q = s["cues"]; d = s["end"] - s["start"]; i = max(k for k, x in enumerate(q) if lt >= x - 1e-6 or k == 0)
        a = q[i]; b = q[i + 1] if i + 1 < len(q) else d; u = lt - a; z = 1 + (.05 * (1 - ease(u / .3)) if i else 0)
        with F.camara(cr, z, 960, 540): fn(cr, t, i, u, max(b - a, .5))
        return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
def cam(cr, u, du, x=960, y=580, z=1.03, k=.06, giro=0.0): return F.camara(cr, z + k * ease(u / du), x, y, giro)
def rot(cr, s, u, t0=.35, x=860, y=140, tam=100, g=-.03, maxw=1100): rotulo(cr, s, x, y, tam, "cuerpo", g, (u - t0) / .3, maxw)
def txt(cr, s, x, y, tam, c=BLANCO, g=0.0, k=1.0, maxw=None, f=.06):
    if k > 0:
        with en(cr, x, y, rebote(k), g): texto(cr, s, 0, 0, tam, "cuerpo", c, fondo=f, maxw=maxw)
def r_(u, a, n=.4): return clamp((u - a) / n)

# ---------- personajes ----------
def flota(cr, x, y, e, t, expr="normal", mira=(0, 0), giro=0.0, f=0.0, **k):
    """El rey sin gravedad: (x, y) = centro del cuerpo."""
    d = dict(pi=(-80, -50 + 16 * math.sin(t * 1.7 + f)), pd=(50, -10 + 18 * math.sin(t * 1.4 + 1 + f)), mi=(-185, -330 + 26 * math.sin(t * 1.6 + f)), md=(185, -350 + 26 * math.sin(t * 1.3 + 2 + f)), api=.5, apd=.3); d.update(MONO); d.update(k)
    with en(cr, x + 12 * math.sin(t * .9 + f), y + 16 * math.sin(t * 1.2 + f), 1, giro + .05 * math.sin(t * .8 + f)): rey(cr, 0, 340 * e, e, expr, mira, t, sombra_=False, **d)
def calendario(cr, x, y, e, n, t=0.0, c=ROJO):
    with en(cr, x, y, e, .04 * math.sin(t)):
        caja(cr, -120, -140, 240, 280, 18); vol(cr, BLANCO, 9); caja(cr, -120, -140, 240, 70, 18); vol(cr, c, 8)
        for q in (-60, 60): caja(cr, q - 10, -166, 20, 50, 8); vol(cr, METAL, 5)
        texto(cr, str(n), 0, 34, 150, "cuerpo", (60, 40, 110), borde=0, fondo=0)
def bigote(cr, x, y, e, mira=(0, 0), c=(110, 50, 40)):
    with en(cr, x + (8 + 15 * mira[0]) * e, y - 474 * e, e): suave(cr, [(0, -12), (36, -18), (70, 14), (30, 10), (0, 4), (-30, 10), (-70, 14), (-36, -18)]); vol(cr, c, 6)
def gemelo_(cr, x, y, e, t, expr="normal", mira=(0, 0), **k):
    """Mark: idéntico al rey, con mangas verdes y bigote. De pie y sin inclinar."""
    d = dict(manga=VG, pant=(120, 84, 190), zap=(90, 60, 50)); d.update(k); rey(cr, x, y, e, expr, mira, t, **d); bigote(cr, x, y, e, mira)
def cabezon(cr, x, y, e, k, expr, mira, t, **a):
    """El rey con la cabeza hinchada k veces (los brazos, por debajo del cuello)."""
    n = y - 415 * e; d = dict(MONO); d.update(a)
    cr.save(); cr.rectangle(-W, n, 3 * W, 3 * H); cr.clip(); rey(cr, x, y, e, expr, mira, t, **d); cr.restore()
    cr.save(); cr.translate(x, n); cr.scale(k, 1 + (k - 1) * .55); cr.translate(-x, -n); cr.rectangle(x - 150 * e, n - 3 * H, 300 * e, 3 * H + 6); cr.clip(); rey(cr, x, y, e, expr, mira, t, **{**d, "mi": (-120, -230), "md": (120, -230)}); cr.restore()
def sentado(cr, x, y, e, t, expr, mira=(0, 0), **k):
    """Sentado en una silla con el asiento a 210·e del suelo."""
    d = dict(cad=(0, -235), pi=(70, 0), pd=(130, 0), rod=(-1, -1)); d.update(MONO); d.update(k); rey(cr, x, y, e, expr, mira, t, sombra_=False, **d)
def globos_piernas(cr, x, y, e, k, sep=48):
    if k > 0: [(elipse(cr, x + sg * sep * e, y - 118 * e, (34 + 34 * k) * e, (62 + 22 * k) * e), vol(cr, mez(P, (255, 80, 100), .35 * k), 8)) for sg in (-1, 1)]
def gallina(cr, x, y, e, t):
    with en(cr, x, y, e):
        [(linea(cr, [(q, -110), (q + 4, 0)], 16), linea(cr, [(q, -110), (q + 4, 0)], 7, NARANJA), linea(cr, [(q - 22, 0), (q + 4, -6), (q + 34, 0)], 10, NARANJA)) for q in (-24, 26)]
        suave(cr, [(-130, -240), (-60, -180), (40, -260), (70, -330), (120, -300), (110, -190), (40, -100), (-60, -100), (-130, -170)]); vol(cr, BLANCO, 9)
        with en(cr, 90, -330 + 5 * math.sin(t * 7)): elipse(cr, 0, 0, 52, 52); vol(cr, BLANCO, 8); [(elipse(cr, -16 + 18 * i, -54, 14, 18), vol(cr, ROJO, 5)) for i in range(3)]; poli(cr, [(44, -8), (92, 8), (44, 22)]); vol(cr, NARANJA, 6); F.ojos(cr, 12, -8, 14, "duda", (1, 0), t)

# ---------- atrezo ----------
def silla(cr, x, y, e, c=(255, 170, 50), cara=None, t=0.0):
    with en(cr, x, y, e):
        sombra(cr, 20, 6, 190); caja(cr, -120, -470, 46, 470, 14); vol(cr, osc(c, .15), 8); caja(cr, -124, -480, 60, 250, 22); vol(cr, c, 9); [(caja(cr, q, -190, 30, 192, 8), vol(cr, osc(c, .15), 7)) for q in (-108, 118)]; caja(cr, -130, -222, 300, 48, 20); vol(cr, c, 9)
        if cara: F.ojos(cr, 20, -196, 17, cara, (0, -.8), t, c)
def calor(cr, x, y, t, n=4, w=60, c=(255, 90, 50)):
    for i in range(n): q = x + (i - (n - 1) / 2) * w; linea(cr, [(q, y), (q + 14 * math.sin(t * 6 + i), y - 40), (q - 14 * math.sin(t * 6 + i), y - 84), (q, y - 120)], 15, INK, .8, True); linea(cr, [(q, y), (q + 14 * math.sin(t * 6 + i), y - 40), (q - 14 * math.sin(t * 6 + i), y - 84), (q, y - 120)], 8, c, 1, True)
def cromosoma(cr, x, y, e, t, k=1.0, c=(120, 90, 240), expr="normal", cap=(255, 200, 20), giro=0.0):
    """Cromosoma en X con cara y capuchones (telómeros) de longitud k."""
    with en(cr, x, y, e, giro + .04 * math.sin(t * 1.6)):
        for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            p = (sx * 120, sy * 200); L = 70 * k; q = (p[0] + sx * L * .5, p[1] + sy * L * .87)
            tubo(cr, [(p[0] * .8, p[1] * .8), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), q], 86, cap, 9); tubo(cr, [(0, 0), (sx * 72, sy * 84), p], 84, c, 9)
        elipse(cr, 0, 0, 74, 64); vol(cr, cla(c, .2), 9); F.ojos(cr, 0, -10, 24, expr, (0, 0), t, c); boca(cr, 0, 30, 20, expr, t)
def iss(cr, x, y, e, t=0.0, g=0.0):
    with en(cr, x, y, e, g):
        caja(cr, -520, -14, 1040, 28, 8); vol(cr, METAL, 8)
        for q in (-500, -350, 350, 500):
            for sg in (-1, 1): caja(cr, q - 56, 24 if sg > 0 else -264, 112, 240, 8); vol(cr, (255, 170, 40), 8); [linea(cr, [(q - 50, (24 if sg > 0 else -264) + 48 * j), (q + 50, (24 if sg > 0 else -264) + 48 * j)], 5, osc((255, 170, 40), .4)) for j in range(1, 5)]
        for q, w in ((-230, 200), (-20, 230), (220, 180)): caja(cr, q - w / 2, -62, w, 124, 44); vol(cr, (240, 244, 252), 9); [(elipse(cr, q + (j - .5) * 60, -4, 20, 20), vol(cr, (90, 210, 255), 6)) for j in range(2)]
        caja(cr, -60, -190, 100, 140, 30); vol(cr, (230, 236, 248), 8); caja(cr, -70, 54, 110, 130, 30); vol(cr, (230, 236, 248), 8)
def capsula(cr, x, y, e, g=0.0, quemada=True):
    with en(cr, x, y, e, g):
        cr.move_to(-150, 0); cr.curve_to(-170, -150, -96, -290, 0, -292); cr.curve_to(96, -290, 170, -150, 150, 0); cr.close_path(); vol(cr, (150, 110, 90) if quemada else (236, 240, 250), 11); caja(cr, -160, -26, 320, 44, 18); vol(cr, (80, 60, 70), 9); elipse(cr, 60, -140, 34, 34); vol(cr, (90, 210, 255), 8); caja(cr, -100, -190, 96, 130, 20); vol(cr, (60, 40, 60), 8)
def hueso(cr, x, y, e, t, k=1.0, expr="normal", g=0.0):
    """Hueso con cara; k = lo que le queda (1 = entero). Los huecos crecen al perder masa."""
    with en(cr, x, y, e, g):
        w = 60 * (.62 + .38 * k); c = (255, 244, 220)
        for sy in (-1, 1): [(elipse(cr, sg * 56, sy * 230, 66, 60), vol(cr, c, 9)) for sg in (-1, 1)]
        caja(cr, -w, -230, 2 * w, 460, 40); vol(cr, c, 9); [(elipse(cr, sg * 40, sy * 222, 52, 40), plano(cr, cla(c, .4))) for sg in (-1, 1) for sy in (-1, 1)]
        g_ = np.random.default_rng(4); [(elipse(cr, g_.uniform(-.65, .65) * w, g_.choice([-1, 1]) * g_.uniform(80, 200), 15 * (1 - k) + 2, 17 * (1 - k) + 2), vol(cr, (210, 160, 130), 4, brillo=False)) for _ in range(12) if k < .96]
        F.ojos(cr, 0, -24, 23, expr, (0, 0), t, c); boca(cr, 0, 28, 20, expr, t)
def pie_(cr, x, y, e, c=P, callo=0.0, cara=None, t=0.0, ex=1):
    """Pie enorme de lado (dedos a la derecha) con la planta en y. callo = 0–1 durezas."""
    with en(cr, x, y, e, 0, ex):
        cr.move_to(-150, -420); cr.curve_to(-140, -240, -230, -160, -210, -50); cr.curve_to(-200, 10, -120, 4, -40, -12); cr.curve_to(40, -40, 90, 10, 190, 4); cr.curve_to(290, 0, 300, -90, 230, -130); cr.curve_to(110, -180, 40, -240, 30, -420); cr.close_path(); vol(cr, c, 11)
        [(elipse(cr, 280 - 34 * i, -26 - 24 * i + (10 if i == 0 else 0), 46 - 5 * i, 38 - 4 * i), vol(cr, c, 8), elipse(cr, 300 - 34 * i, -36 - 24 * i, 15 - i, 12 - i), plano(cr, (255, 220, 210), 4)) for i in range(4, -1, -1)]
        if callo > 0: [(elipse(cr, q, r, 46 * callo, 17 * callo), vol(cr, (232, 200, 130), 5)) for q, r in ((-150, -4), (150, 0), (-70, -12))]
        if cara: F.ojos(cr, -50, -190, 30, cara, (.5, .4), t, c); boca(cr, -40, -124, 26, cara, t)
def cinta(cr, x, y, e, t):
    with en(cr, x, y, e):
        sombra(cr, 0, 10, 380); caja(cr, -330, -50, 660, 60, 26); vol(cr, (70, 70, 110), 10); [linea(cr, [(-300 + (i * 80 - t * 420) % 620, -46), (-320 + (i * 80 - t * 420) % 620, -20)], 9, (150, 160, 200)) for i in range(8)]; linea(cr, [(300, -40), (350, -430)], 34); linea(cr, [(300, -40), (350, -430)], 18, METAL); caja(cr, 290, -490, 130, 86, 16); vol(cr, (60, 200, 190), 8)
def tuberia(cr, y0, amp=0.0, c=(230, 60, 90)):
    """Vena horizontal grande y translúcida que cruza la pantalla."""
    p = [(-100, y0), (500, y0 + amp), (1000, y0 - amp), (1500, y0 + amp), (2060, y0)]; tubo(cr, p, 330, mez(c, (120, 30, 110), .2), 14); suave(cr, p, False); col(cr, (255, 190, 190), .45); cr.set_line_width(250); cr.stroke()
def libro(cr, x, y, e, s, c=(40, 110, 220), g=0.0):
    with en(cr, x, y, e, g): caja(cr, -150, -190, 300, 380, 14); vol(cr, c, 10); caja(cr, -120, -190, 20, 380, 0); plano(cr, osc(c, .4)); texto(cr, s, 16, -60, 54, "cuerpo", BLANCO, maxw=220, fondo=.05); caja(cr, 130, -176, 24, 352, 6); vol(cr, (255, 246, 226), 5)
def panel(cr, x, y, w, h, c=(44, 60, 130), g=0.0):
    with en(cr, x, y, 1, g): caja(cr, -w / 2, -h / 2, w, h, 26); vol(cr, (240, 244, 252), 11); caja(cr, -w / 2 + 24, -h / 2 + 24, w - 48, h - 48, 16); vol(cr, c, 7, brillo=False)
def nota(cr, x, y, e, c, g=0.0):
    with en(cr, x, y, e, g): elipse(cr, 0, 0, 34, 26); vol(cr, c, 7); linea(cr, [(28, -4), (28, -110)], 14); linea(cr, [(28, -110), (72, -84)], 16)
def interruptor(cr, x, y, on, c=(90, 230, 130)):
    caja(cr, x - 40, y - 58, 80, 116, 18); vol(cr, (250, 250, 255), 7); caja(cr, x - 22, y - (40 if on else -4), 44, 44 if on else 40, 10); vol(cr, c if on else (150, 150, 180), 6); halo(cr, x, y - 20, 90, c, .35) if on else None
def humo(cr, x, y, k, e=1.0, c=(255, 226, 200)):
    """Nube baja que se abre a los dos lados. k = 0–1 (al final se deshace)."""
    for d, q, r in ((1.0, 0, 70), (.86, 26, 84), (.66, -34, 92), (.46, 14, 104), (.24, -40, 112), (.08, 10, 122)):
        for sg in (-1, 1): z = r * e * (.45 + .55 * ease(k)) * (1 - clamp((k - .8) / .2)); elipse(cr, x + sg * d * 430 * e * ease(k), y + q * e * .6, z, z * .86); vol(cr, c, 9) if z > 3 else cr.new_path()
def cohete(cr, x, y, e, t):
    with en(cr, x, y, e):
        halo(cr, 0, 160, 360, (255, 200, 90), .9); [(suave(cr, [(q - 40, 0), (q - 30, 150 + 40 * math.sin(t * 30 + q)), (q, 300 + 60 * math.sin(t * 24 + q)), (q + 30, 150 + 40 * math.sin(t * 27 + q)), (q + 40, 0)]), vol(cr, (255, 170, 30), 8)) for q in (-70, 70, 0)]
        for sg in (-1, 1): poli(cr, [(sg * 50, -260), (sg * 118, 0), (sg * 40, 0)]); vol(cr, (236, 240, 250), 9)
        cr.move_to(-56, 10); cr.line_to(-52, -430); cr.curve_to(-50, -540, -10, -600, 0, -640); cr.curve_to(10, -600, 50, -540, 52, -430); cr.line_to(56, 10); cr.close_path(); vol(cr, (240, 244, 252), 11); caja(cr, -54, -300, 108, 50, 4); vol(cr, NARANJA, 7); elipse(cr, 0, -430, 26, 26); vol(cr, (90, 210, 255), 7)
def cerebro(cr, x, y, e, t, expr="normal", mira=(0, 0), c=(255, 150, 180)):
    with en(cr, x, y, e):
        suave(cr, [(-150, 20), (-160, -70), (-90, -140), (0, -130), (90, -145), (160, -70), (150, 30), (90, 100), (-90, 100)]); vol(cr, c, 10); [linea(cr, p, 7, osc(c, .35), .9, True) for p in ([(-110, -80), (-70, -100), (-50, -60), (-90, -44)], [(30, -110), (60, -80), (100, -100), (110, -60)], [(-6, -126), (4, -90), (-8, -66)])]; F.ojos(cr, 0, -4, 28, expr, mira, t, c); boca(cr, 0, 50, 24, expr, t)
def medico(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(245, 250, 255), pelo=(70, 50, 90), peinado="moño", gafas=True, pant=(60, 170, 190), **k)
def reino(cr, u, n, y=880, e=.42, x0=130, dx=166, malos=0, t=0.0, expr2="asco"):
    pal = ((255, 110, 90), (60, 160, 240), (255, 190, 50), (150, 100, 220), (70, 190, 120))
    for i in range(n): persona(cr, x0 + i * dx, y - 10 * abs(math.sin(t * 3 + i)), e, expr2 if i < malos else "feliz", (0, 0), t + i, ropa=A, pelo=((80, 50, 30), (40, 30, 40), (210, 150, 70))[i % 3], peinado=("corto", "largo", "rizos", "moño", "calvo")[i % 5], piel=(PIEL, (190, 130, 90), (120, 80, 60))[i % 3] if i >= malos or expr2 != "asco" else (160, 214, 120), zap=pal[i % 5])
def adn(cr, x, y0, y1, t, w=110):
    n = 13
    for i in range(n):
        yy = lerp(y0, y1, i / (n - 1)); a = i * .62 + t * 1.6; xa, xb = x + math.cos(a) * w, x - math.cos(a) * w; linea(cr, [(xa, yy), (xb, yy)], 14); linea(cr, [(xa, yy), (xb, yy)], 7, ((255, 200, 60), (90, 220, 200))[i % 2]); elipse(cr, xa, yy, 24, 24); vol(cr, (255, 100, 120), 6); elipse(cr, xb, yy, 24, 24); vol(cr, (110, 130, 255), 6)

# =================== ARRANQUE ===================
@esc3
def silla_(cr, t, i, u, du):
    if i == 0:
        s = clamp((u - .95) / .28); y = 958 - (190 * math.sin(math.pi * clamp((u - 1.0) / .75)) if u > 1 else 0)
        with cam(cr, u, du, 900, 640, 1.06, .05):
            capa(cr, comedor, S); halo(cr, 880, 780, 330, (255, 80, 30), .35 + .55 * s); silla(cr, 860, 960, 1.05, mez((255, 170, 50), (255, 60, 40), s), "picaro" if s else None, t); calor(cr, 890, 742, t, 5, 56) if u > .5 else None
            sentado(cr, 890, y, .84, t, "panico" if s else "normal", (.2, .7) if s else (0, 0), organo="panico" if s else "normal", mi=(-190, -430 if s else -260), md=(190, -450 if s else -250))
            if s: gotas(cr, 890, y - 590, t, 4, 1.2); txt(cr, "¡AAAH!", 1290, 330, 130, AMARILLO, .1, s)
    else:
        with cam(cr, u, du, 960, 560, 1.03, .09, .03 * math.sin(t * .5)):
            capa(cr, orbita, 860, dx=-10 * u); iss(cr, 1420, 260, .5, t, .12); flota(cr, 780, 560, .9, t, "feliz", (0, 0), -.3 + .12 * u / du, organo="feliz", mi=(-190, -480), md=(190, -480))
            [txt(cr, "z", 1040 + 60 * k, 300 - 60 * k - 30 * ((t * .6 + k * .3) % 1), 60 + 20 * k) for k in range(3)]
        rot(cr, "SIN APOYARSE EN NADA", u, .8, 760, 140, 84)
sc_silla = sc_silla_
@esc3
def alto(cr, t, i, u, du):
    if i == 0:
        m = u > du * .42; k = ease(u / 1.4)
        with cam(cr, u, du, 900, 600 if not m else 700, 1.03, .1):
            capa(cr, dormitorio, S, False, (60, 170, 190))
            with en(cr, 1290, 960): caja(cr, -50, -760, 100, 760, 10); vol(cr, AMARILLO, 10); [linea(cr, [(-48, -40 - 48 * j), (-10 if j % 3 else 10, -40 - 48 * j)], 7) for j in range(15)]
            y = 960; e = .84 + .045 * k; rey(cr, 860, y, e, "susto" if m else "feliz", (.3, .8) if m else (.7, -.4), t, organo="susto" if m else "feliz", mi=(-180, -300), md=(180, -330), **MONO)
            linea(cr, [(860, y - 762 * e), (1330, y - 762 * e)], 10, ROJO); globos_piernas(cr, 860, y, e, ease((u - du * .5) / 1.6)) if m else None
        rot(cr, "+3,8 CM" if not m else "PIERNAS COMO GLOBOS", u - (du * .42 if m else 0), .3, 860, 140, 116 if not m else 84)
    else:
        with cam(cr, u, du, 960, 500, 1.02, .08):
            capa(cr, orbita, 800, dx=-14 * u); iss(cr, 1180 - 14 * u, 380, 1.05, t, -.1 + .02 * math.sin(t)); flota(cr, 430, 520, .74, t, "feliz", (.8, -.1), .1, md=(210, -500))
        rot(cr, "340 DÍAS", u, 1.6, 860, 140, 130)
@esc3
def gemelo(cr, t, i, u, du):
    if i == 0:
        m = ease((u - 2.0) / .5)
        with cam(cr, u, du, 960, 560, 1.02, .04):
            capa(cr, orbita, 850); iss(cr, 500, 210, .5, t, -.1); flota(cr, 480, 580, .84, t, "duda" if u < 2 else "feliz", (.8, 0), -.08)
            x0 = lerp(W + 200, 960, m); cr.save(); cr.rectangle(x0, -200, W, H + 400); cr.clip(); capa(cr, dormitorio, S, False, (255, 150, 70)); gemelo_(cr, 1440, 960, .84, t, "feliz", (-.8, 0), md=(120, -390), gd="agarra", ad=-.4)
            with en(cr, 1440 + 150 * .84, 960 - 420 * .84, .8): caja(cr, -34, -40, 68, 76, 12); vol(cr, ROJO, 7); calor(cr, 0, -44, t, 2, 30, BLANCO)
            cr.restore(); linea(cr, [(x0, -100), (x0, H + 100)], 26); linea(cr, [(x0, -100), (x0, H + 100)], 12, BLANCO)
        if u > 2.4: txt(cr, "SCOTT", 480, 980, 80, BLANCO, 0, r_(u, 2.4)); txt(cr, "MARK", 1240, 330, 80, BLANCO, 0, r_(u, 4.2))
    elif i == 1:
        k = u > du * .5
        with cam(cr, u, du, 960, 600, 1.03, .06):
            capa(cr, laboratorio, S); gemelo_(cr, 1330, 960, .84, t, "susto" if k else "normal", (-.9, 0), mi=(-150, -330)); rey(cr, 660, 960, .84, "feliz" if k else "duda", (.6, 0), t, mi=(-190, -480) if k else (-150, -260), md=(190, -480) if k else (150, -260), **MONO)
            medico(cr, 990, 980, .62, t, "susto" if k else "normal", (-.8, 0), md=(140, -430), gd="señala", ad=-.8)
            if k:                                                      # chupete: ¿más joven?
                rayos(cr, 660, 520, AMARILLO, .16, 14, t * .3, 330)
                with en(cr, 672, 960 - 448 * .84, rebote(r_(u, du * .5)) * .9): elipse(cr, 0, 0, 44, 32); vol(cr, (90, 200, 255), 7); elipse(cr, 0, 6, 17, 17); vol(cr, AMARILLO, 6)
        rot(cr, "¿MÁS JOVEN?", u, du * .55, 860, 140, 110)
    else:
        k = u > du * .42
        with cam(cr, u, du, 900, 620, 1.03, .1):
            if not k: capa(cr, orbita, 850); iss(cr, 1320, 330, .8, t); flota(cr, 640, 540, .84, t, "chulo", (.4, 0), -.15, organo="chulo")
            else: capa(cr, comedor, S); silla(cr, 1220, 960, 1.05, (255, 100, 60), "picaro", t); calor(cr, 1240, 730, t, 4, 60); rey(cr, 640, 960, .84, "susto", (.9, .2), t, organo="susto", incl=-.12, mi=(-170, -400), md=(180, -430), **MONO)
        rot(cr, "LO PEOR: VOLVER", u, .9, 860, 140, 100)

# =================== DÍA 1 ===================
@esc3
def despegue(cr, t, i, u, du):
    m = du * .55
    if u < m:
        k = ease(u / m)
        with F.camara(cr, 1.05 + .02 * math.sin(t * 31), 960, 540, .004 * math.sin(t * 47)):
            capa(cr, estepa, S, 72, True); cohete(cr, 1050, lerp(860, 330, k * k), .84, t); humo(cr, 1050, 930, clamp(.35 + u / m), 1.0)
            persona(cr, 330, 960, .7, "feliz", (.6, -.9), t, ropa=(255, 140, 60), gorro="boina", cg=(150, 60, 60), md=(150, -560 + 20 * math.sin(t * 9))); gemelo_(cr, 580, 970, .7, t, "susto", (.7, -.9), mi=(-150, -520))
        rot(cr, "DÍA 1", u, .4, 640, 140, 140)
    else:
        v = u - m
        with cam(cr, v, du - m, 960, 560, 1.05, .06, .03 * math.sin(t)):
            capa(cr, estacion); flota(cr, 800, 560, .92, t, "feliz" if v < 1.4 else "asco", (.8, 0) if v > 1.2 else (0, -.5), -.12 + .1 * v, organo="mareo" if v > 1.4 else "feliz")
            x, y = 1330 + 40 * math.sin(t), 480 - 60 * ease(v / 2)
            with en(cr, x, y, 1.15, .3 * math.sin(t * 1.3)): suave(cr, [(-60, -120), (-20, -130), (0, -60), (90, -60), (130, 30), (60, 110), (-60, 110), (-110, 30), (-60, -30)]); vol(cr, (255, 140, 160), 10); F.ojos(cr, 6, 6, 26, "susto" if v < 1.6 else "agotado", (0, 0), t, (255, 140, 160)); boca(cr, 10, 62, 22, "agotado", t)
            for j in range(5): a = j * 1.3 + t * .5; gota(cr, 960 + 640 * math.cos(a), 480 + 330 * math.sin(a), .34, t + j)
@esc3
def mareo(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 1100, 560, 1.03, .09):
            capa(cr, dentro_cuerpo, (240, 120, 90)); g = .16 * math.sin(t * 1.4)
            with en(cr, 1120, 520, 1.0, g):
                caja(cr, -430, -110, 860, 220, 34); vol(cr, AMARILLO, 13); caja(cr, -190, -62, 380, 124, 60); vol(cr, (150, 240, 120), 9); [linea(cr, [(q, -60), (q, 60)], 8) for q in (-66, 66)]; bx = clamp(-g * 620, -110, 110); elipse(cr, bx, -6, 54, 44); vol(cr, (236, 255, 226), 7); F.ojos(cr, bx, -10, 14, "feliz" if abs(bx) < 60 else "susto", (0, 0), t); [(elipse(cr, q, 0, 30, 30), vol(cr, (255, 240, 160), 7)) for q in (-340, 340)]
            rey(cr, 380, 1010, .8, "duda", (.9, -.2), t, incl=g * .7, mi=(-170, -330), md=(190, -350), **MONO)
        rot(cr, "TU NIVEL", u, .5, 1120, 200, 100)
    elif i == 1:
        k = u > du * .72
        with cam(cr, u, du, 960, 540, 1.08, .08, .12 * math.sin(t * .9)):
            capa(cr, estacion, (150, 210, 180)); flota(cr, 960, 560, .92, t, "asco" if k else "mareo", (math.sin(t * 5), math.cos(t * 5)), lerp(.3, math.pi + .1, ease(u / 3.4)) if not k else 0, organo="asco" if k else "agotado")
            if not k:
                for q, s, r in ((-1, "¡ARRIBA!", .5), (1, "¡ABAJO!", 1.9)): F.bocadillo(cr, s, 960 + q * 600, 330 + 330 * (q > 0), 74, r_(u, r), (-q * 160, 60))
            else:
                with en(cr, 1000, 560 - 130 + 120, 1, .06): poli(cr, [(-70, -80), (70, -80), (86, 100), (-86, 100)]); vol(cr, (255, 240, 200), 9); texto(cr, "¡PUAJ!", 0, 20, 50, "cuerpo", VERDE, fondo=.04)
    else:
        with cam(cr, u, du, 960, 620, 1.03, .05, .02 * math.sin(t * 1.2)): capa(cr, estacion, (170, 170, 250)); reino(cr, u, 10, 900, .56, 150, 180, int(7 * clamp((u - .8) / 1.6)), t)
        rot(cr, "7 DE CADA 10", u, .8, 860, 170, 130)
@esc3
def cara(cr, t, i, u, du):
    if i == 0:
        k = ease((u - .3) / 1.6)
        with cam(cr, u, du, 900, 560, 1.04, .08):
            capa(cr, estacion, (120, 200, 200)); panel(cr, 1380, 440, 420, 560, (150, 220, 250), .03)
            cabezon(cr, 800, 1000, .9, 1 + .42 * k, "susto" if k > .5 else "duda", (.9, 0), t, mi=(-160, -330), md=(170, -330), organo="susto"); cr.save(); caja(cr, 1200, 190, 360, 500, 16); cr.clip(); cabezon(cr, 1390, 830, .62, 1 + .42 * k, "susto" if k > .5 else "duda", (-.7, 0), t); cr.restore()
            if u > du * .6: gallina(cr, lerp(-150, 330, ease((u - du * .6) / .7)), 990, 1.25, t)
        rot(cr, "CARA DE GLOBO" if u < du * .6 else "PATAS DE POLLO", u - (0 if u < du * .6 else du * .6), .3, 860, 130, 96)
    else:
        k = u > du * .45; f = -1 if k else 1
        with cam(cr, u, du, 960, 560, 1.03, .06):
            capa(cr, dentro_cuerpo, (60, 110, 220) if k else (240, 120, 90)); rey(cr, 960, 1000, .98, "panico" if k else "normal", (0, -.8 if k else .6), t, organo="susto" if k else "normal", sombra_=not k, mi=(-190, -300), md=(190, -300), **MONO)
            for j in range(12):
                p = (t * .42 + j / 12) % 1; p = 1 - p if k else p; globulo(cr, 960 + (-1) ** j * (290 + 60 * math.sin(j * 2.1)), lerp(160, 960, p), .62, t + j, "feliz" if not k else "susto")
            [flecha(cr, 960 + q * 600, 540 - f * 230, 960 + q * 600, 540 + f * 230, 0, 62, AMARILLO, r_(u, du * .47 if k else .3)) for q in (-1, 1)]
        rot(cr, "SIN GRAVEDAD: ARRIBA" if k else "GRAVEDAD: ABAJO", u - (du * .45 if k else 0), .2, 860, 120, 80)
@esc3
def pis(cr, t, i, u, du):
    k = ease((u - du * .3) / (du * .5))
    with cam(cr, u, du, 1000, 560, 1.03, .07):
        capa(cr, dentro_cuerpo, (40, 150, 170))
        with en(cr, 1250, 540):
            caja(cr, -210, -330, 420, 660, 50); vol(cr, (240, 250, 255), 13); cr.save(); caja(cr, -178, -298, 356, 596, 34); cr.clip(); yy = lerp(-262, -172, k); suave(cr, [(-260, 340), (-260, yy)] + [(-200 + q * 80, yy + 14 * math.sin(t * 4 + q)) for q in range(6)] + [(260, yy), (260, 340)]); vol(cr, (236, 50, 80), 7); [globulo(cr, -120 + 80 * j, 20 + 90 * math.sin(t + j), .5, t + j) for j in range(4)]; cr.restore()
            for q, s in ((-262, "100"), (-172, "85")): linea(cr, [(210, q), (280, q)], 12); texto(cr, s, 350, q, 66, "cuerpo", AMARILLO, fondo=.05)
            caja(cr, -330, 210, 130, 60, 14); vol(cr, METAL, 9); caja(cr, -340, 230, 56, 90, 12); vol(cr, METAL, 8); caja(cr, -292, 160, 60, 44, 12); vol(cr, ROJO, 7)
        for j in range(6): p = (t * .8 + j / 6) % 1; gota(cr, 940 - 30 * p, 880 + 260 * p * p, .4, t + j, "feliz", (255, 224, 70)) if k > .02 else None
        rey(cr, 480, 1000, .84, "chulo" if k < .6 else "duda", (.9, 0), t, md=(210, -440), gd="señala", ad=-.1, **MONO)
    rot(cr, "−15 %", u, du * .55, 760, 150, 140)
@esc3
def aire(cr, t, i, u, du):
    if i == 0:
        n = int(lerp(1, 24, clamp((u - 1.4) / 3))) if u > 1.4 else 1; g = np.random.default_rng(9)
        with cam(cr, u, du, 960, 540, 1.04, .06):
            capa(cr, estacion, (190, 170, 230)); flota(cr, 900, 580, .86, t, "agotado" if n > 8 else "duda", (0, -.5), 0, organo="agotado" if n > 8 else "normal")
            for j in range(n):
                x, y = g.uniform(100, 1800), g.uniform(230, 960); x += 380 * (1 if x > 900 else -1) * (abs(x - 900) < 240)
                with en(cr, x + 20 * math.sin(t * 1.3 + j), y + 20 * math.cos(t * 1.1 + j), .9): [(elipse(cr, q, 0, r, r), vol(cr, c, 7)) for q, r, c in ((-52, 36, (255, 90, 90)), (52, 36, (255, 90, 90)), (0, 46, (90, 90, 120)))]; F.ojos(cr, 0, -6, 15, "enfado", (0, 0), t, (90, 90, 120)); boca(cr, 0, 22, 12, "picaro")
        rot(cr, "CO2: ×10 A ×30", u, 1.5, 860, 140, 110)
    elif i == 1:
        with cam(cr, u, du, 900, 480, 1.18, .1):
            capa(cr, estacion, (190, 170, 230)); rey(cr, 860, 1040, 1.02, "agotado", (0, -.7), t, organo="agotado", mi=(-120, -560), md=(190, -300), sombra_=False, **MONO); X, Y = 1350, 500
            with en(cr, X, Y, 1.2): elipse(cr, 0, 0, 190, 190); vol(cr, (245, 248, 255), 12); [(cr.new_path(), cr.arc(0, 0, 140, math.pi * (1 + q / 4) + .06, math.pi * (1 + (q + 1) / 4) - .06), col(cr, c), cr.set_line_width(38), cr.stroke()) for q, c in enumerate((VERDE, AMARILLO, NARANJA, ROJO))]; a = math.pi * (1.08 + .8 * ease(u / 2)) + .05 * math.sin(t * 9); linea(cr, [(0, 0), (math.cos(a) * 140, math.sin(a) * 140)], 18); elipse(cr, 0, 0, 22, 22); vol(cr, INK, 4); texto(cr, "CO2", 0, 90, 70, "cuerpo", ROJO, fondo=.04)
            [linea(cr, [(860 + 190 + 40 * j, 420), (890 + 190 + 40 * j, 420 + 16 * math.sin(t * 9 + j))], 12, AMARILLO) for j in range(3)]
    else:
        k = u > du * .5
        with cam(cr, u, du, 960 if not k else 880, 560 if not k else 500, 1.05 if not k else 1.35, .1):
            capa(cr, estacion, (120, 190, 236)); flota(cr, 860, 600, .92, t, "feliz" if not k else "susto", (0, 0) if not k else (.2, .8), .0 if k else -.2, organo="feliz" if not k else "susto", mi=(-190, -470), md=(190, -470))
            if not k: calendario(cr, 1400, 470, 1.4, 1 + int(clamp(u / (du * .45)) * 42), t)
            else: halo(cr, 870, 520, 150, ROJO, .55 + .4 * math.sin(t * 7)); flecha(cr, 1300, 330, 950, 510, -.3, 50, AMARILLO, r_(u, du * .55))

# =================== DÍA 50 ===================
@esc3
def cuello(cr, t, i, u, du):
    if i == 0:
        k = u > du * .62
        with cam(cr, u, du, 960, 540, 1.04, .08):
            capa(cr, dentro_cuerpo, (90, 80, 210) if k else (240, 130, 80)); X = 1080
            tubo(cr, [(X, -80), (X + 20, 500), (X, 1160)], 300, (225, 60, 95), 14); suave(cr, [(X, -80), (X + 20, 500), (X, 1160)], False); col(cr, (255, 190, 190), .45); cr.set_line_width(220); cr.stroke()
            for j in range(9): p = ((t * .75 if not k else .02 * math.sin(t + j)) + j / 9) % 1; globulo(cr, X + 70 * math.sin(j * 2.4) + (14 * math.sin(t * 1.4 + j) if k else 0), lerp(-60, 1140, p), .95, t + j, "feliz" if not k else "duda")
            cerebro(cr, X + 20, 60, .9, t, "normal" if not k else "susto", (0, .6)); rey(cr, 420, 1010, .84, "normal" if not k else "duda", (.9, 0), t, md=(200, -420), gd="señala", ad=-.1, **MONO)
            if not k: flecha(cr, 1420, 250, 1420, 780, 0, 60, AMARILLO, r_(u, 2))
            else: txt(cr, "¿?", 1500, 500, 260, AMARILLO, .1 * math.sin(t * 3))
        rot(cr, "DÍA 50", u, .3, 560, 140, 140)
    else:
        m = du * .42
        if u < m:
            with cam(cr, u, m, 960, 620, 1.03, .04): capa(cr, estacion, (150, 190, 240)); reino(cr, u, 11, 900, .53, 130, 166, 0, t); [(halo(cr, 130 + 166 * j, 900 - 420 * .53, 60, ROJO, .9)) for j in range(6) if u > m * .6]
            rot(cr, "11 ASTRONAUTAS", u, .5, 860, 150, 110)
        else:
            v = u - m; w = v > (du - m) * .5
            with cam(cr, v, du - m, 960, 540, 1.04, .08):
                capa(cr, dentro_cuerpo, (70, 90, 220)); tuberia(cr, 560, 40); vel = -.16 if w else 0
                for j in range(9): p = (j / 9 + vel * v + .006 * math.sin(t * 2 + j)) % 1; globulo(cr, lerp(-120, 2040, p), 560 + 74 * math.sin(j * 2.2), 1.1, t + j, "susto" if w else "agotado")
                flecha(cr, 1300, 850, 640, 850, 0, 70, AMARILLO, r_(v, (du - m) * .52)) if w else [txt(cr, "z", 1100 + 60 * j, 330 - 50 * j, 70 + 14 * j) for j in range(3)]
            rot(cr, "6 DE 11" if not w else "¡HACIA ATRÁS!", v - (0 if not w else (du - m) * .5), .2, 860, 150, 130)
def coagulo_(cr, x, y, e, t, expr="picaro"):
    with en(cr, x, y, e): suave(cr, [(math.cos(TAU * j / 11) * (150 + 26 * math.sin(j * 5 + t * 2)), math.sin(TAU * j / 11) * (120 + 20 * math.cos(j * 3 + t * 2))) for j in range(11)]); vol(cr, (150, 20, 70), 12); F.ojos(cr, 0, -20, 36, expr, (0, 0), t, (150, 20, 70)); boca(cr, 0, 48, 30, expr, t)
@esc3
def coagulo(cr, t, i, u, du):
    if i == 0:
        m = du * .5
        if u < m:
            with cam(cr, u, m, 1000, 560, 1.05, .12): capa(cr, dentro_cuerpo, (70, 90, 220)); tuberia(cr, 560, 30); [globulo(cr, 260 + 130 * j, 540 + 60 * math.sin(j * 2), 1.0, t + j, "susto") for j in range(4)]; coagulo_(cr, 1160, 560, 1.3 * rebote(r_(u, .5, .5)), t)
            rot(cr, "UN COÁGULO", u, .7, 860, 150, 120)
        else:
            v = u - m
            with cam(cr, v, du - m, 960, 560, 1.05, .06):
                capa(cr, estacion, (150, 200, 220)); flota(cr, 720, 600, .9, t, "feliz" if v < 1.2 else "susto", (.9, 0), 0, mi=(-190, -470)); panel(cr, 1320, 480, 620, 460); cr.save(); caja(cr, 1040, 280, 560, 400, 12); cr.clip()
                for j in range(5): cr.new_path(); cr.arc(1320, 200, 160 + 80 * j + (t * 60) % 80, .5, math.pi - .5); col(cr, (120, 230, 255), .5); cr.set_line_width(12); cr.stroke()
                coagulo_(cr, 1320, 540, .72, t, "susto"); cr.restore(); flecha(cr, 1700, 230, 1450, 470, .3, 48, AMARILLO, r_(v, .5))
    elif i == 1:
        with cam(cr, u, du, 1000, 540, 1.03, .05):
            capa(cr, orbita, 840); iss(cr, 960, 230, .9, t); X = 960; [linea(cr, [(X, 340 + 56 * j), (X, 370 + 56 * j)], 14, AMARILLO) for j in range(9) if u > .4 + j * .12]
            with en(cr, X, 960, 1): caja(cr, -130, -130, 260, 150, 12); vol(cr, BLANCO, 10); caja(cr, -18, -118, 36, 96, 6); vol(cr, ROJO, 5); caja(cr, -48, -88, 96, 36, 6); vol(cr, ROJO, 5)
            flota(cr, 420, 560, .7, t, "duda", (.8, .6), .1, md=(200, -470)); 
            with en(cr, 610, 400 + 14 * math.sin(t * 2), 1, .1): caja(cr, -80, -60, 160, 120, 16); vol(cr, BLANCO, 9); caja(cr, -12, -40, 24, 80, 4); plano(cr, ROJO); caja(cr, -40, -12, 80, 24, 4); plano(cr, ROJO)
        rot(cr, "400 KM EN VERTICAL", u, du * .45, 1430, 560, 78)
    else:
        with cam(cr, u, du, 1000, 540, 1.05, .1):
            capa(cr, estacion, (110, 120, 200)); flota(cr, 560, 590, .86, t, "feliz", (0, 0), -.1)
            with en(cr, 1290, 520, 1.5, .03 * math.sin(t)): sombra(cr, 0, 150, 160); cr.move_to(-110, 90); cr.curve_to(-110, -190, 110, -190, 110, 90); cr.close_path(); vol(cr, (200, 60, 80), 11); caja(cr, -140, 80, 280, 60, 18); vol(cr, (70, 70, 110), 10); F.ojos(cr, 0, -20, 34, "feliz", (0, 0), t); boca(cr, 0, 40, 22, "agotado", t)
            [txt(cr, "z", 1480 + 70 * j, 330 - 70 * j - 30 * ((t * .6 + j * .3) % 1), 80 + 20 * j) for j in range(3)]
        rot(cr, "LA ALARMA DUERME", u, .6, 860, 140, 96)

# =================== DÍA 100 ===================
@esc3
def pies(cr, t, i, u, du):
    if i == 0:
        k = u > du * .4
        with cam(cr, u, du, 960, 600, 1.03, .1):
            capa(cr, estacion, (110, 200, 190)); pie_(cr, 900, 850 + 14 * math.sin(t * 2), 1.45, P, 1 if not k else 0, "panico" if k else "duda", t)
            if k:
                for j in range(9): a = j * .7; v = min(u - du * .4, 2.4); x = 640 + j * 72 + (j - 4) * 60 * v; y = 880 - 26 * v * abs(math.sin(a) + .3); elipse(cr, x, y, 50, 22); vol(cr, (232, 200, 130), 6)
            flota(cr, 1590, 520, .56, t, "susto" if k else "asco", (-.9, .2), .12)
        rot(cr, "DÍA 100", u, .3, 620, 130, 130)
    elif i == 1:
        with cam(cr, u, du, 960, 580, 1.04, .08):
            capa(cr, dormitorio, S, False, (255, 150, 180)); 
            with en(cr, 960, 900): caja(cr, -520, -60, 1040, 110, 50); vol(cr, (150, 220, 255), 11)
            pie_(cr, 780, 880, .95, (255, 190, 190), 0, "feliz", t); pie_(cr, 1190, 880, .95, (255, 190, 190), 0, "feliz", t + 1)
            for x in (690, 1100): poli(cr, [(x, 540), (x - 70, 500), (x - 70, 580)]); vol(cr, AZUL, 7); poli(cr, [(x, 540), (x + 70, 500), (x + 70, 580)]); vol(cr, AZUL, 7); elipse(cr, x, 540, 20, 20); vol(cr, AMARILLO, 6)
            for j in range(6): a = t * 1.2 + j; q = 14 + 8 * math.sin(t * 5 + j); x, y = 960 + 620 * math.cos(a * .4 + j), 420 + 170 * math.sin(j * 2); linea(cr, [(x - q, y), (x + q, y)], 9, BLANCO); linea(cr, [(x, y - q), (x, y + q)], 9, BLANCO)
        rot(cr, "PIES DE BEBÉ", u, .6, 960, 140, 120)
    else:
        with cam(cr, u, du, 960, 560, 1.04, .08):
            capa(cr, estacion, (150, 180, 240)); linea(cr, [(-60, 620), (W + 60, 620)], 62); linea(cr, [(-60, 620), (W + 60, 620)], 42, AMARILLO); linea(cr, [(-60, 610), (W + 60, 610)], 10, BLANCO, .7)
            pie_(cr, 640, 850 + 6 * math.sin(t * 2), 1.0, P, 0, "duda", t); g = np.random.default_rng(3)
            for j in range(9): q = j / 8; elipse(cr, 690 + 230 * q, 540 + 180 * q + (14 if j % 2 else -14), 34 * ease(u / 1.5), 24 * ease(u / 1.5)); vol(cr, (150, 190, 90), 6)
            flecha(cr, 1130, 330, 880, 560, -.3, 54, AMARILLO, r_(u, 1.4)); flota(cr, 1480, 500, .7, t, "susto", (-.9, .4), 3.0, organo="duda")
        rot(cr, "DEL REVÉS", u, du * .7, 860, 140, 120)
@esc3
def huesos(cr, t, i, u, du):
    if i == 0:
        k = ease((u - 1.8) / (du - 2))
        with cam(cr, u, du, 1000, 560, 1.03, .07):
            capa(cr, dentro_cuerpo, (60, 150, 190)); hueso(cr, 960, 560, 1.4, t, 1 - .8 * k, "normal" if k < .2 else "susto")
            for j, (x, y) in enumerate(((560, 760), (1380, 700), (1330, 330))):
                kk = r_(u, .5 + j * .4)
                if kk > 0:
                    with en(cr, x, y, 1.5 * rebote(kk), .08 * math.sin(t * 9 + j)):
                        globulo(cr, 0, 0, .9, t + j, "picaro"); cr.new_path(); cr.move_to(-52, -26); cr.curve_to(-50, -90, 50, -90, 52, -26); cr.close_path(); vol(cr, AMARILLO, 7)
                        with en(cr, 60 if x < 960 else -60, -10, 1, .7 * math.sin(t * 11 + j)): linea(cr, [(0, 30), (0, -60)], 16, MADERA); caja(cr, -34, -86, 68, 34, 8); vol(cr, METAL, 6)
            for j in range(7): p = (t * .5 + j / 7) % 1; caja(cr, 960 + (-1) ** j * (100 + 340 * p), 440 + 40 * j + 280 * p * p - 60 * p, 44, 34, 6); vol(cr, (255, 244, 220), 6)
        rot(cr, "OBRAS: DEMOLICIÓN", u, 1.4, 860, 130, 92)
    else:
        n = 1 + int(clamp(u / du) * 5.99)
        with cam(cr, u, du, 960, 560, 1.03, .06): capa(cr, estacion, (240, 170, 110)); calendario(cr, 470, 560, 1.5, n, t); hueso(cr, 1000, 570, 1.2, t, 1 - .14 * n, "agotado" if n > 2 else "duda", .08); flota(cr, 1530, 570, .74, t, "susto", (-.9, 0), .05, organo="susto"); txt(cr, "MES", 470, 850, 90, BLANCO)
        rot(cr, "−1 % CADA MES", u, .8, 900, 130, 110)
@esc3
def gimnasio(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 600, 1.03, .07):
            capa(cr, estacion, (120, 200, 160)); cinta(cr, 840, 1000, 1.15, t); y = 950 - 14 * abs(math.sin(t * 9)); pp = paso(t * 9, 100, 60)
            for sg in (-1, 1): p = [(840 + sg * 60, y - 250), (840 + sg * 180, 860), (840 + sg * 250, 980)]; tubo(cr, p, 20, (255, 70, 110), 6)
            rey(cr, 840, y, .84, "agotado", (.6, 0), t, organo="agotado", **{**MONO, **pp}); gotas(cr, 840, y - 600, t, 4, 1.1); caja(cr, 770, y - 290, 140, 40, 14); vol(cr, (255, 70, 110), 8)
            reloj_(cr, 1480, 480, 170, t, 5); txt(cr, "6 DÍAS", 1480, 740, 90, AMARILLO, 0, r_(u, 3))
        rot(cr, "2 HORAS AL DÍA", u, 2.4, 760, 130, 110)
    else:
        k = u > du * .4
        with cam(cr, u, du, 1100, 540, 1.04, .1):
            capa(cr, estacion, (120, 200, 160)); flota(cr, 560, 590, .84, t, "chulo" if not k else "duda", (.9, 0), 0, organo="picaro", mi=(-190, -520), gi="puño", md=(190, -520), gd="puño")
            if k: corazon(cr, 1290, 520, 3.2 * rebote(r_(u, du * .4)), "picaro", t, (-.8, 0)); [tubo(cr, [(1290 - 230, 300 + 60 * j), (1290, 260 + 100 * j + 20 * math.sin(t * 8)), (1290 + 240, 300 + 60 * j)], 18, (255, 200, 40), 6) for j in (0, 6)]
        rot(cr, "ESTE NO PICA", u, du * .5, 1000, 130, 110)

# =================== MEDIO AÑO ===================
@esc3
def encoge(cr, t, i, u, du):
    if i == 0:
        k = ease((u - .4) / max(du - .8, 1)); e = lerp(4.0, 2.7, k)
        with cam(cr, u, du, 960, 540, 1.03, .1):
            capa(cr, dentro_cuerpo, (50, 120, 200)); corazon(cr, 960, 540, 4.05, "normal", 0, c=(120, 60, 130)) if k > .05 else None; corazon(cr, 960, 540, e, "susto", t); [flecha(cr, 960 + q * 700, 540, 960 + q * lerp(400, 300, k), 540, 0, 60, AMARILLO, r_(u, .4)) for q in (-1, 1)]
        rot(cr, "MEDIO AÑO", u, .25, 860, 130, 120)
    elif i == 1:
        k = u > du * .6
        with cam(cr, u, du, 960, 560, 1.03, .06):
            capa(cr, carretera, 700); a = .34 if not k else -.3
            poli(cr, [(-100, 1200), (-100, 960 if not k else 460), (2020, 420 if not k else 1010), (2020, 1200)]); vol(cr, (90, 190, 90), 12)
            if not k: p = ease(u / (du * .6)); x = lerp(420, 1080, p); y = 960 - (x + 100) * .2547; corazon(cr, x, y - 120, 1.8, "agotado", t * 1.5, (.8, 0)); globulo(cr, x + 240, y - 190, 2.2, 0, "normal"); gotas(cr, x, y - 260, t, 4, 1.2)
            else: v = (u - du * .6) / (du * .4); x = lerp(300, 1500, v); y = 460 + (x + 100) * .2594; corazon(cr, x, y - 110, 1.6, "feliz", t, (.8, 0)); [linea(cr, [(x - 220 - 40 * j, y - 200 + 50 * j), (x - 400 - 40 * j, y - 250 + 50 * j)], 12, BLANCO) for j in range(3)]
        rot(cr, "EN CASA: CUESTA ARRIBA" if not k else "AQUÍ: CUESTA ABAJO", u - (du * .6 if k else 0), .3, 780, 130, 80)
    else:
        with cam(cr, u, du, 900, 560, 1.03, .08):
            capa(cr, laboratorio, S); k = ease((u - du * .5) / .8)
            with en(cr, 860, 520): 
                g = TAU * .27; [(cr.move_to(dx, dy), cr.arc(dx, dy, 300, a0, a1), cr.close_path(), vol(cr, c, 13)) for dx, dy, a0, a1, c in ((0, 0, 0, TAU - g, (236, 40, 70)), (90 * k, -90 * k, TAU - g, TAU, mez((236, 40, 70), (150, 150, 180), k)))]; F.ojos(cr, -40, 40, 52, "susto" if k > .3 else "duda", (.8, -.6), t, (236, 40, 70)); boca(cr, -40, 150, 40, "susto" if k > .3 else "normal", t)
            rey(cr, 1500, 970, .84, "susto" if k > .3 else "normal", (-.9, 0), t, organo="susto", mi=(-190, -430), **MONO)
        rot(cr, "−27 %", u, du * .55, 860, 130, 140)
@esc3
def medida(cr, t, i, u, du):
    m = du * .55
    if u < m:
        with cam(cr, u, m, 960, 580, 1.03, .06):
            capa(cr, hospital, S); medico(cr, 520, 960, .84, t, "feliz" if u > 2 else "duda", (.9, 0), md=(230, -400), gd="agarra", ad=0); medico(cr, 1500, 960, .84, t + 1, "feliz", (-.9, 0), mi=(-190, -480)); corazon(cr, 990, 600, 2.7, "chulo" if u > 2 else "normal", t)
            caja(cr, 820, 830, 340, 130, 20); vol(cr, (240, 244, 252), 10); linea(cr, [(700 - 10, 960 - 420 * .84), (760, 700), (850, 640)], 14, INK, 1, True)
            if u > 2: linea(cr, [(1240, 420), (1290, 480), (1400, 330)], 50); linea(cr, [(1240, 420), (1290, 480), (1400, 330)], 28, VERDE)
        rot(cr, "FUNCIONA", u, 2.0, 860, 130, 120)
    else:
        v = u - m
        with cam(cr, v, du - m, 960, 540, 1.05, .09):
            capa(cr, orbita, 850); x, y = 960, 540 + 18 * math.sin(t * 1.5); [(tubo(cr, [(x + q * 110, y + 30), (x + q * 220, y + 40 + 40 * math.sin(t * 2)), (x + q * 270, y - 50 + 40 * math.sin(t * 2))], 60, (240, 244, 252), 9), tubo(cr, [(x + q * 60, y + 150), (x + q * 80, y + 230), (x + q * 100, y + 300)], 66, (240, 244, 252), 9)) for q in (-1, 1)]
            corazon(cr, x, y, 2.5, "chulo", t); elipse(cr, x, y - 20, 250, 240); col(cr, (150, 230, 255), .18); cr.fill_preserve(); col(cr, INK); cr.set_line_width(34); cr.stroke_preserve(); col(cr, (236, 240, 250)); cr.set_line_width(16); cr.stroke(); iss(cr, 1600, 250, .5, t, .1); flota(cr, 340, 560, .6, t, "feliz", (.9, 0), .1, md=(190, -520))
        rot(cr, "A MEDIDA", v, .4, 860, 130, 130)
@esc3
def vista(cr, t, i, u, du):
    m = du * .6
    if u < m:
        k = ease((u - 1.4) / 2)
        with cam(cr, u, m, 960, 540, 1.03, .08):
            capa(cr, dentro_cuerpo, (240, 150, 90)); sq = 1 - .2 * k; X = 1010
            for j in range(4): gota(cr, 360 + 60 * k + 40 * math.sin(t * 5 + j), 260 + 170 * j, 1.0, t + j, "enfado", mira=(1, 0))
            with en(cr, X, 540): cr.scale(sq, 1.04); elipse(cr, 0, 0, 320, 310); vol(cr, BLANCO, 15); [linea(cr, [(-300 * math.cos(a), 290 * math.sin(a)), (-210 * math.cos(a + .1), 200 * math.sin(a + .1)), (-170 * math.cos(a - .1), 170 * math.sin(a - .1))], 8, ROJO, .7, True) for a in (-.6, -.2, .2, .6)]; elipse(cr, 150, 0, 130, 150); vol(cr, (40, 170, 200), 11); elipse(cr, 176, 0, 66, 84); plano(cr, INK); elipse(cr, 150, -46, 24, 24); plano(cr, BLANCO)
            [flecha(cr, 470, 380 + 160 * j, 690 + 20 * k, 400 + 140 * j, 0, 40, AMARILLO, r_(u, 1.4)) for j in range(3)]
        rot(cr, "EL OJO SE APLASTA", u, 1.6, 860, 130, 90)
    else:
        v = u - m; k = v > (du - m) * .45
        with cam(cr, v, du - m, 900, 480, 1.1, .1):
            capa(cr, estacion, (170, 190, 240)); rey(cr, 760, 1030, .98, "duda" if not k else "feliz", (.6, .5), t, sombra_=False, md=(230, -330), gd="agarra", ad=0, **MONO); e = 1.0 if not k else 1.7; y = 1030 - 528 * .98
            [(elipse(cr, 770 + q * 36 * e, y, 40 * e, 44 * e), col(cr, (190, 240, 255), .4), cr.fill_preserve(), plano_borde(cr, 13 * e)) for q in (-1, 1)]; libro(cr, 1200, 690, 1.1, "abc" if not k else "ABC", (240, 90, 100), .08)
        rot(cr, "MÁS GAFAS", v, .5, 860, 130, 120)
@esc3
def radiacion(cr, t, i, u, du):
    def balas(n, a=.9):
        for j in range(n): p = (t * 1.5 + j * .37) % 1; x0 = -300 + (j * 331) % 2300; linea(cr, [(x0 + 900 * p, -80 + 1250 * p), (x0 + 900 * p + 90, 45 + 1250 * p)], 20, INK, a); linea(cr, [(x0 + 900 * p, -80 + 1250 * p), (x0 + 900 * p + 90, 45 + 1250 * p)], 10, (150, 255, 90), a)
    if i == 0:
        with cam(cr, u, du, 960, 560, 1.04, .07):
            capa(cr, estacion, (90, 90, 190)); X, Y = 900, 580
            with en(cr, X, Y, 1, .05 * math.sin(t)): rey(cr, 0, 330, .9, "agotado" if u > 2.5 else "feliz", (0, 0), t, sombra_=False, mi=(-60, -260), md=(60, -260)); caja(cr, -130, -60, 260, 420, 90); vol(cr, (255, 170, 60), 12); linea(cr, [(0, -40), (0, 320)], 10, INK); [linea(cr, [(-126, q), (126, q)], 16, (70, 60, 130)) for q in (60, 200)]
            balas(9)
        rot(cr, "146 mSv", u, du * .55, 860, 130, 130)
    elif i == 1:
        n = int(lerp(0, 60, clamp((u - 1) / max(du - 2, 1))))
        with cam(cr, u, du, 960, 600, 1.03, .05):
            capa(cr, patio, S); gemelo_(cr, 420, 970, .84, t, "duda" if n < 40 else "agotado", (.9, -.1), md=(200, -460), gd="señala", ad=-.2, organo="normal")
            with en(cr, 1180, 940): sombra(cr, 0, 6, 420); [(caja(cr, -w / 2, y, w, 150, 26), vol(cr, c, 11)) for w, y, c in ((760, -150, (255, 130, 160)), (560, -290, (255, 240, 220)), (360, -430, (255, 170, 60)))]
            for j in range(min(n, 60)):
                f = 0 if j < 30 else 1 if j < 50 else 2; q = j - (0, 30, 50)[f]; tot = (30, 20, 10)[f]; w = (700, 500, 300)[f]; yb = (790, 650, 510)[f]; x = 1180 - w / 2 + w * (q + .5) / tot
                if f == 0 and abs(x - 1180) < 280 or f == 1 and abs(x - 1180) < 180: continue
                caja(cr, x - 6, yb - 56, 12, 58, 4); vol(cr, (90, 200, 255), 4); elipse(cr, x, yb - 68, 8, 13 + 3 * math.sin(t * 20 + j)); vol(cr, AMARILLO, 3)
        rot(cr, f"{n} AÑOS", u, 1.0, 1180, 140, 150)
    else:
        with cam(cr, u, du, 960, 580, 1.03, .1):
            capa(cr, laboratorio, S); k = u > du * .6
            if not k: rey(cr, 640, 960, .84, "susto", (.9, 0), t, **MONO); bx, by = 640, 960; [linea(cr, [(bx - 60 + 20 * j, by - 390), (bx - 54 + 20 * j, by - 420)], 5) for j in range(5)]; gemelo_(cr, 1290, 960, .84, t, "chulo", (-.9, 0)); txt(cr, "¿MÁS VIEJO?", 960, 190, 120, AMARILLO, 0, r_(u, 1.4)); flecha(cr, 860, 420, 720, 520, .2, 44, AMARILLO, r_(u, 1.8))
            else:
                rey(cr, 480, 990, .86, "duda", (.8, .2), t, incl=.12, md=(200, -400), gd="agarra", ad=0, **MONO); X, Y = 1180, 520; elipse(cr, X, Y, 340, 340); vol(cr, (90, 70, 190), 24); cr.save(); elipse(cr, X, Y, 316, 316); cr.clip(); [(elipse(cr, X + 150 * math.cos(j * 1.3 + t * .3), Y + 150 * math.sin(j * 1.9 + t * .2), 100, 92), vol(cr, (255, 170, 190), 8), elipse(cr, X + 150 * math.cos(j * 1.3 + t * .3), Y + 150 * math.sin(j * 1.9 + t * .2), 38, 36), vol(cr, (150, 80, 210), 6)) for j in range(6)]; cr.restore(); linea(cr, [(X - 260, Y + 250), (X - 500, Y + 420)], 60); linea(cr, [(X - 260, Y + 250), (X - 500, Y + 420)], 38, MADERA)

# =================== EL GIRO ===================
@esc3
def telomeros(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 540, 1.03, .08):
            capa(cr, dentro_cuerpo, (30, 150, 160)); cromosoma(cr, 690, 540, 1.25, t, 1.0, expr="feliz")
            flecha(cr, 250, 180, 430, 250, -.3, 48, AMARILLO, r_(u, 1.0))
            k = r_(u, du * .4, .5)
            if k > 0:
                with en(cr, 1390, 540, rebote(k)): tubo(cr, [(-60, 420), (150, 150), (-60, -40), (60, -180)], 62, ROJO, 10); tubo(cr, [(60, -180), (72, -240), (84, -300)], 66, (180, 240, 255), 10); flecha(cr, 330, -120, 150, -240, .3, 44, AMARILLO, r_(u, du * .55))
        rot(cr, "TELÓMEROS", u, du * .7, 1130, 130, 110)
    else:
        k = ease((u - .4) / (du - 1.2))
        with cam(cr, u, du, 960, 560, 1.03, .06):
            capa(cr, dentro_cuerpo, (30, 150, 160)); cromosoma(cr, 760, 540, 1.3, t, 1.25 - 1.0 * k, mez((120, 90, 240), (150, 140, 170), k), "feliz" if k < .4 else "agotado")
            if k > .5: suave(cr, [(690, 590), (760, 620), (830, 590), (820, 700), (760, 780), (700, 700)]); vol(cr, (240, 240, 250), 8)
            for q, y0 in ((0, -1), (1, 1)): poli(cr, [(1290, 540 + y0 * 200), (1490, 540 + y0 * 200), (1390, 540)]); vol(cr, (255, 230, 160) if (y0 > 0) == (k > .5) else (190, 236, 255), 10)
            [(caja(cr, 1260, 540 + q * 200 - 22, 260, 44, 14), vol(cr, MADERA, 9)) for q in (-1, 1)]; linea(cr, [(1390, 540), (1390, 700)], 9, (255, 210, 90))
        rot(cr, "SE GASTAN", u, .8, 1330, 200, 100)
@esc3
def joven(cr, t, i, u, du):
    if i == 0:
        k = ease((u - 2.6) / 1.6)
        with cam(cr, u, du, 960, 560, 1.03, .08):
            capa(cr, estacion, (150, 110, 230)); cromosoma(cr, 900, 560, 1.22, t, .8 + .8 * k, expr="duda" if k < .3 else "susto"); rayos(cr, 900, 560, AMARILLO, .2 * k, 16, t * .3, 420); medico(cr, 1560, 1010, .84, t, "duda" if k < .3 else "panico", (-.9, -.2), mi=(-190, -480)); flota(cr, 330, 560, .6, t, "feliz", (.9, 0), -.1)
        rot(cr, "+14 %", u, 3.4, 1380, 270, 140)
    elif i == 1:
        with cam(cr, u, du, 960, 580, 1.05, .06): capa(cr, laboratorio, S); cromosoma(cr, 1290, 520, 1.0, t, .8, (70, 180, 130), "normal"); gemelo_(cr, 680, 960, .84, t, "duda", (.9, 0), md=(190, -300)); txt(cr, "=", 1650, 520, 220, AMARILLO, 0, r_(u, .6))
    else:
        k = u > du * .45
        with cam(cr, u, du, 960, 600, 1.03, .08):
            capa(cr, estacion, (110, 210, 200))
            with en(cr, 1240, 960):
                halo(cr, 0, -330, 420, (150, 255, 240), .8); [(elipse(cr, 0, y, w, 42), vol(cr, (240, 244, 252), 10), elipse(cr, 0, y - 8, w - 34, 26), vol(cr, (60, 210, 240), 6)) for y, w in ((-40, 330), (-250, 210), (-420, 110))]; caja(cr, -34, -240, 68, 190, 10); vol(cr, (220, 230, 246), 8); caja(cr, -24, -410, 48, 150, 10); vol(cr, (220, 230, 246), 8)
                for j in range(14): p = (t * .8 + j / 14) % 1; q = (-1) ** j; gota(cr, q * 220 * p, -440 - 200 * p + 560 * p * p, .3, t + j)
            rey(cr, 660, 970, .84, "feliz" if not k else "duda", (.8, -.1), t, md=(200, -470), manga=P, pant=BLANCO, zap=P)
            with en(cr, 670, 970 - 445 * .84, .8): elipse(cr, 0, 0, 44, 32); vol(cr, (90, 200, 255), 7); elipse(cr, 0, 6, 17, 17); vol(cr, AMARILLO, 6)
        rot(cr, "¿REJUVENECE?" if not k else "GUARDA LA PREGUNTA", u - (du * .45 if k else 0), .3, 860, 130, 120 if not k else 84)
@esc3
def mito(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 560, 1.03, .06):
            capa(cr, dormitorio, S, False, (255, 180, 60)); k = rebote(r_(u, 1.2, .4))
            with en(cr, 960, 500, max(k, .01), -.04): caja(cr, -330, -270, 660, 540, 10); vol(cr, (250, 244, 226), 11); texto(cr, "¡YA NO SON", 0, -190, 80, "cuerpo", INK, fondo=0, borde=0, maxw=590); texto(cr, "GEMELOS!", 0, -100, 100, "cuerpo", INK, fondo=0, borde=0, maxw=590); [linea(cr, [(-290, 130 + 34 * j), (-20, 130 + 34 * j)], 10, (170, 160, 150)) for j in range(4)]; caja(cr, 20, -20, 270, 250, 6); vol(cr, (150, 210, 240), 7); texto(cr, "7 %", 156, 100, 110, "cuerpo", ROJO, fondo=.05)
            rey(cr, 330, 980, .8, "susto", (.9, -.2), t, mi=(-170, -480), **MONO); gemelo_(cr, 1580, 980, .8, t, "susto", (-.9, -.2), md=(170, -480))
            if u > du * .72:
                with en(cr, 960, 520, 1 + .8 * (1 - ease((u - du * .72) / .2)), -.2): caja(cr, -270, -90, 540, 180, 20); col(cr, ROJO); cr.set_line_width(24); cr.stroke(); texto(cr, "BULO", 0, 0, 170, "cuerpo", ROJO, fondo=0, borde=0)
    elif i == 1:
        k = u > du * .42
        with cam(cr, u, du, 960, 560, 1.03, .06):
            capa(cr, laboratorio, S); adn(cr, 420, 200, 930, t); panel(cr, 1070, 510, 780, 560, (60, 44, 130))
            for f in range(3):
                for j in range(6): on = ((j * 7 + f * 5) % 3 > 0) if not k else ((j * 5 + f * 3 + int(t * 2.2)) % 3 > 0); interruptor(cr, 790 + 112 * j, 350 + 160 * f, on)
            rey(cr, 1650, 990, .78, "feliz" if not k else "duda", (-.9, -.1), t, mi=(-190, -430), gi="señala", ai=math.pi, **MONO)
        rot(cr, "MISMO ADN" if not k else "OTROS ENCENDIDOS", u - (du * .42 if k else 0), .3, 860, 130, 110 if not k else 84)
    else:
        k = u > du * .6
        with cam(cr, u, du, 960, 600, 1.03, .07):
            capa(cr, comedor, S); X = 1080
            with en(cr, X, 960): sombra(cr, 0, 6, 420); caja(cr, -330, -470, 660, 460, 20); vol(cr, (120, 50, 60), 12); caja(cr, -300, -430, 600, 130, 12); vol(cr, (160, 70, 70), 8); caja(cr, -370, -250, 740, 70, 10); vol(cr, (90, 36, 50), 10); [(caja(cr, -350 + 50 * j, -262, 48, 54, 6), vol(cr, BLANCO, 5)) for j in range(14)]; [(caja(cr, -320 + 50 * j, -262, 28, 32, 4), vol(cr, INK, 3)) for j in range(13) if j % 7 not in (2, 6)]; F.ojos(cr, 0, -374, 36, "feliz" if k else "normal", (-.6, 0), t); 
            rey(cr, 520, 970, .84, "feliz", (.8, .2), t, mi=(170, -300 + 30 * abs(math.sin(t * 7))), md=(250, -300 + 30 * abs(math.cos(t * 7))), codos=(-1, -1), **MONO)
            for j in range(7): p = (t * .45 + j / 7) % 1; nota(cr, 700 + 130 * j + 40 * math.sin(p * 6 + j), 460 - 360 * p, 1.0, (AMARILLO, ROSA, (90, 220, 255))[j % 3] if not k else ((90, 230, 130), NARANJA, (190, 120, 255))[j % 3], .3 * math.sin(t * 3 + j))
        rot(cr, "OTRA CANCIÓN", u, du * .62, 860, 130, 110)

# =================== DÍA 340 ===================
@esc3
def caida(cr, t, i, u, du):
    if i == 0:
        m = du * .6
        with F.camara(cr, 1.05 + .06 * ease(u / du) + (.01 * math.sin(t * 37) if u > m else 0), 960, 540, .006 * math.sin(t * 41) * (u > m)):
            if u < m: capa(cr, orbita, 800); iss(cr, 1300, 300, .7, t); a = u * 2.4; flota(cr, 560, 500, .7, t, "feliz", (.8, 0), 0, md=(190, -560)); [txt(cr, f"{int(5440 * ease(u / (m * .8))):,}".replace(",", ".") + " VUELTAS", 960, 900, 130, AMARILLO)]
            else:
                capa(cr, estratosfera, 860); k = ease((u - m) / (du - m)); x, y = lerp(1500, 860, k), lerp(200, 640, k)
                for j in range(9): q = 60 + 74 * j; elipse(cr, x + q * .82 + 16 * math.sin(t * 20 + j), y - 120 - q * .56 + 16 * math.cos(t * 23 + j), 170 - 13 * j, 130 - 10 * j); plano(cr, ((255, 90, 40), (255, 170, 40), (255, 230, 120))[j % 3], 0, .8)
                capsula(cr, x, y, 1.3, .6 + .05 * math.sin(t * 30))
        rot(cr, "DÍA 340", u, .3, 860, 130, 140)
    else:
        k = clamp(u / .16); y = lerp(300, 960, k)
        with F.camara(cr, 1.05 + .06 * ease(u / du), 960, 600, .02 * math.sin(t * 40) * (1 - clamp(u / .7))):
            capa(cr, estepa, S); capsula(cr, 560, y, 1.5, -.16 * k); humo(cr, 560, 965, clamp((u - .15) / 1.0), 1.1, (240, 210, 160)) if .15 < u < 2 else None; poli(cr, [(-200, 760), (160, 700), (330, 860), (60, 960), (-200, 930)]); vol(cr, (255, 140, 60), 10)
            if u > 1.2:
                kk = ease((u - 1.8) / .6); xx = 1240; cabezon(cr, xx, 980, .84, 1 + .18 * kk, "panico" if kk > .5 else "duda", (0, .8 * kk), t, mi=(-190, -250), md=(190, -250), organo="susto"); yy = lerp(-200, 980 - 790 * .84, kk)
                with en(cr, xx, yy): poli(cr, [(-120, 0), (120, 0), (84, -150), (-84, -150)]); vol(cr, (90, 90, 130), 12); cr.new_path(); cr.arc(0, -160, 36, math.pi, TAU); plano_borde(cr, 24); texto(cr, "1 G", 0, -70, 90, "cuerpo", AMARILLO, fondo=.05)
@esc3
def regla(cr, t, i, u, du):
    def cinta_(x, y0, y1): caja(cr, x - 40, y0, 80, y1 - y0, 8); vol(cr, AMARILLO, 10); [linea(cr, [(x - 38, y1 - 36 - 44 * j), (x - (0 if j % 2 else -10), y1 - 36 - 44 * j)], 6) for j in range(int((y1 - y0) / 44) - 1)]
    if i == 0:
        k = u > du * .55; es = 1 + .05 * math.sin(t * 5)
        with cam(cr, u, du, 960, 600, 1.03, .06):
            capa(cr, hospital, S); cinta_(1000, 280, 960); rey(cr, 720, 960, .84 * (1.02 + .015 * math.sin(t * 6)), "feliz", (.7, -.5), t, ventana=k, organo="feliz", mi=(-180, -330), **MONO)
            if not k:                                                 # la columna, un muelle
                cr.save(); elipse(cr, 720, 960 - 300 * .84, 100, 130); vol(cr, (30, 60, 130), 9); elipse(cr, 720, 960 - 300 * .84, 94, 124); cr.clip(); n = 9; [linea(cr, [(680 if j % 2 else 760, 600 + (190 / n) * j * es), (760 if j % 2 else 680, 600 + (190 / n) * (j + 1) * es)], 24) for j in range(n + 2)]; [linea(cr, [(680 if j % 2 else 760, 600 + (190 / n) * j * es), (760 if j % 2 else 680, 600 + (190 / n) * (j + 1) * es)], 12, (150, 230, 255)) for j in range(n + 2)]; cr.restore()
            medico(cr, 1420, 960, .84, t, "duda", (-.9, -.2), mi=(-230, -470), gi="señala", ai=math.pi)
            if k:
                txt(cr, "5 CM", 1180, 300, 130, BLANCO, -.05, r_(u, du * .56)); linea(cr, [(1040, 340), (1320, 260)], 24, ROJO) if u > du * .72 else None
        rot(cr, "UN MUELLE" if not k else "3,8 CM", u - (0 if not k else du * .74), .3, 860, 130, 100)
    else:
        k = ease((u - du * .55) / 1.0)
        with cam(cr, u, du, 960, 600, 1.03, .06):
            capa(cr, dormitorio, S, False, (60, 170, 190)); e = lerp(.885, .84, k); rey(cr, 760, 960, e, "feliz" if k < .2 else "duda", (.4, -.6), t, **MONO); gemelo_(cr, 1180, 960, .84, t, "feliz", (-.9, 0), mi=(-170, -430)); linea(cr, [(560, 960 - 768 * .84), (1400, 960 - 768 * .84)], 11, ROJO); medico(cr, 330, 990, .62, t, "feliz", (.8, -.4), md=(180, -460))
            mano(cr, 760, 960 - 768 * e - 60, TAU / 4, "abierta", BLANCO, 1.6) if u > du * .5 else None
        rot(cr, "UN DÍA", u, du * .6, 860, 120, 110)
@esc3
def piscina(cr, t, i, u, du):
    a, b = du * .3, du * .62
    with cam(cr, u, du, 1060, 640, 1.03, .06):
        capa(cr, patio, S); w = u > b
        if u < a: f = u / a; rey(cr, lerp(330, 760, f), 950, .8, "feliz", (.8, 0), t, **{**MONO, **paso(t * 10)})
        elif u < b: f = (u - a) / (b - a); x = lerp(760, 1290, f); y = 950 - 620 * f * (1 - f) + 60 * f; cr.save(); cr.rectangle(-W, -H, 3 * W, H + 960); cr.clip(); flota(cr, x, y - 270, .8, t, "feliz", (.6, .2), 1.5 * f, mi=(-190, -560), md=(190, -560)); cr.restore()
        else:
            v = u - b; f = clamp(v / 1.1)
            if f < 1:
                for j in range(20): an = -math.pi * (j + .5) / 20; r = (180 + 330 * f) * (.7 + .3 * ((j * 7) % 5) / 4); gota(cr, 1300 + math.cos(an) * r, 930 + math.sin(an) * r + 420 * f * f, .6 * (1.2 - f), t + j)
            cr.save(); cr.rectangle(-W, -H, 3 * W, H + 950); cr.clip(); rey(cr, 1300, 1270 + 14 * math.sin(t * 2), .84, "feliz", (0, 0), t, sombra_=False, mi=(-220, -480), md=(220, -480), **MONO); cr.restore(); [(elipse(cr, 1300, 955, 200 + 90 * j + 30 * math.sin(t * 2), 22 + 10 * j), col(cr, BLANCO, .7), cr.set_line_width(9), cr.stroke()) for j in range(3)]
    rot(cr, "YA ESTÁ… ¿NO?", u, b + .7, 860, 130, 110)
def aro(cr, x, y):
    caja(cr, x + 30, y - 210, 40, 700, 8); vol(cr, METAL, 9); caja(cr, x - 26, y - 220, 60, 250, 10); vol(cr, BLANCO, 10); elipse(cr, x - 100, y, 84, 24); col(cr, INK); cr.set_line_width(26); cr.stroke(); elipse(cr, x - 100, y, 84, 24); col(cr, ROJO); cr.set_line_width(13); cr.stroke(); [linea(cr, [(x - 180 + 32 * j, y + 14), (x - 156 + 22 * j, y + 130)], 7, BLANCO) for j in range(6)]; [linea(cr, [(x - 176 + 4 * j, y + 40 * j), (x - 24 - 6 * j, y + 40 * j)], 6, BLANCO) for j in (1, 2, 3)]
def balon(cr, x, y, r, g=0.0):
    with en(cr, x, y, 1, g): elipse(cr, 0, 0, r, r); vol(cr, NARANJA, 9); linea(cr, [(-r, 0), (r, 0)], 7); linea(cr, [(0, -r), (0, r)], 7); [(cr.new_path(), cr.arc(q * r * 1.25, 0, r * .85, math.pi / 2 + .9 if q > 0 else -.65, 1.5 * math.pi - .9 if q > 0 else .65), plano_borde(cr, 7)) for q in (-1, 1)]
@esc3
def canasta(cr, t, i, u, du):
    if i == 0:
        T = du / 3; n = min(int(u / T), 2); f = (u - n * T) / T; X, Y = 1560, 420
        with cam(cr, u, du, 1000, 600, 1.03, .05):
            capa(cr, cancha, S); aro(cr, X, Y); g = clamp((f - .15) / .7); fin = ((1260, 900), (1780, 330), (1130, 960))[n]; bx = lerp(620, fin[0], g); by = lerp(480, fin[1], g) - 900 * g * (1 - g)
            rey(cr, 520, 960, .84, ("feliz", "duda", "panico")[n], (.9, -.5), t, mi=(60, -600), md=(150, -620), organo=("feliz", "duda", "susto")[n], **MONO); balon(cr, bx, by, 62, g * 9)
            [txt(cr, "X", 860 + 130 * j, 300, 130, ROJO, .08, r_(u, T * j + T * .8, .2)) for j in range(3)]
        rot(cr, "0 DE 3", u, du - .9, 760, 130, 130)
    elif i == 1:
        k = u > du * .55
        with cam(cr, u, du, 960, 560, 1.03, .07):
            capa(cr, dentro_cuerpo, (90, 90, 210)); panel(cr, 1230, 500, 900, 600, (40, 110, 90)); p = [(880, 660), (1100, 520), (1320, 380), (1580, 260)] if not k else [(880, 660), (1080, 380), (1300, 400), (1500, 720)]
            n = int(lerp(1, 20, clamp((u - (du * .55 if k else .6)) / 1.6)))
            for j in range(n): f = j / 19; q = (1 - f) ** 3, 3 * f * (1 - f) ** 2, 3 * f * f * (1 - f), f ** 3; elipse(cr, sum(a * b[0] for a, b in zip(q, p)), sum(a * b[1] for a, b in zip(q, p)), 13, 13); plano(cr, AMARILLO if not k else (255, 130, 130))
            balon(cr, 880, 660, 46); cerebro(cr, 440, 600, 1.9, t, "chulo" if not k else "panico", (.9, -.2))
        rot(cr, "EN EL ESPACIO" if not k else "EN CASA", u - (du * .55 if k else 0), .2, 1230, 130, 100)
    else:
        with cam(cr, u, du, 900, 620, 1.04, .08):
            capa(cr, patio, S); sombra(cr, 640, 960, 200); balon(cr, 640, 890, 74); rey(cr, 640, 930, .8, "chulo" if u < 1.6 else "duda", (.7, -.6), t, cad=(0, -230), pi=(-90, 40), pd=(110, 40), sombra_=False, **MONO)
            x = lerp(2300, 1330, ease(u / 2)); [nube(cr, x + q, 330 + r, e, (90, 80, 150)) for q, r, e in ((-190, 30, 1.6), (0, -20, 2.0), (200, 30, 1.6))]; txt(cr, "48 H", x, 330, 170, AMARILLO); [linea(cr, [(x - 160 + 110 * j, 470), (x - 200 + 110 * j, 560), (x - 150 + 110 * j, 560), (x - 190 + 110 * j, 660)], 16, AMARILLO) for j in range(4) if int(t * 5 + j) % 3 == 0]

# =================== 48 HORAS DESPUÉS ===================
def mesa(cr, x=1090, y=960):
    with en(cr, x, y): sombra(cr, 0, 6, 440); [(caja(cr, q, -230, 40, 230, 8), vol(cr, (150, 80, 50), 8)) for q in (-360, 320)]; caja(cr, -420, -280, 840, 60, 20); vol(cr, (250, 240, 226), 11); [(elipse(cr, q, -292, 74, 20), vol(cr, c, 7)) for q, c in ((-250, BLANCO), (250, BLANCO))]; elipse(cr, 0, -330, 110, 60); vol(cr, (220, 130, 60), 9); elipse(cr, 0, -288, 150, 26); vol(cr, (150, 210, 240), 8); caja(cr, -120, -420, 26, 120, 8); vol(cr, (255, 100, 120), 6); caja(cr, 120, -400, 40, 110, 10); vol(cr, (90, 200, 120), 6)
@esc3
def cena(cr, t, i, u, du):
    if i == 0:
        k = u > du * .62; s = .5 + .5 * math.sin(t * 9)
        with cam(cr, u, du, 940, 620, 1.03, .08):
            capa(cr, comedor, S); persona(cr, 1240, 890, .7, "feliz" if not k else "susto", (-.9, 0), t, peinado="largo", pelo=(130, 60, 40), ropa=(255, 120, 150), sombra_=False); persona(cr, 1470, 900, .56, "feliz" if not k else "susto", (-.9, 0), t + 1, peinado="moño", pelo=(200, 140, 60), ropa=(90, 210, 160), sombra_=False)
            silla(cr, 500, 960, 1.05, (255, 100, 60), "picaro" if k else "normal", t); sentado(cr, 530, 958 - (30 * s if k else 0), .84, t, "agotado" if not k else "panico", (.8, 0), organo="agotado", mi=(150, -330), md=(250, -330), codos=(-1, -1)); mesa(cr)
        rot(cr, "48 HORAS DESPUÉS", u, .3, 960, 130, 96)
    else:
        with cam(cr, u, du, 900, 600, 1.06, .1, .006 * math.sin(t * 30)):
            capa(cr, comedor, S); x, y, e = 860, 960, .9
            for q in (-1, 1): [(elipse(cr, x + q * 250, y - 40 - 0 * j, 90, 80), vol(cr, (80, 80, 120), 10)) for j in range(1)]; tubo(cr, [(x + q * 70, y - 330), (x + q * 200, y - 200), (x + q * 250, y - 110)], 18, METAL, 6); txt(cr, "KG", x + q * 250, y - 40, 60, AMARILLO)
            rey(cr, x, y, e, "panico" if u > 1.6 else "agotado", (0, -.3), t, organo="panico", incl=.04 * math.sin(t * 8), mi=(-150, -260), md=(150, -260), cad=(0, -190), **MONO)
            for j, (a, b) in enumerate(((-58, -380), (58, -380), (-120, -300), (120, -300), (-50, -110), (50, -110), (0, -200))):
                p = .5 + .5 * math.sin(t * 7 + j); halo(cr, x + a * e, y + b * e, 60 + 40 * p, (255, 60, 40), .9)
        rot(cr, "TODO DUELE", u, 1.4, 860, 130, 120)
@esc3
def piernas(cr, t, i, u, du):
    if i == 0:
        k = ease((u - 1.0) / 3)
        with cam(cr, u, du, 960, 660, 1.05, .14):
            capa(cr, comedor, S); x, y, e = 940, 970, .96; rey(cr, x, y, e, "panico", (.2, .9), t, organo="panico", mi=(-190, -420), md=(190, -420), pi=(-90, 0), pd=(90, 0), **MONO); globos_piernas(cr, x, y, e, k * 1.5, 72)
            for j in range(8): p = (t * .8 + j / 8) % 1; globulo(cr, x + (-1) ** j * (250 + 30 * math.sin(j)), lerp(330, 940, p * p), .6, t + j, "feliz")
            [flecha(cr, x + q * 420, 420, x + q * 420, 880, 0, 56, AMARILLO, r_(u, .6)) for q in (-1, 1)]
        rot(cr, "SE HINCHAN", u, 1.6, 860, 130, 120)
    else:
        k = u > du * .5
        with cam(cr, u, du, 960, 580, 1.03, .06):
            if not k:
                capa(cr, dentro_cuerpo, (240, 120, 90)); X = 960; w = 250 + 60 * math.sin(t * 5); tubo(cr, [(X, 1180), (X, 540), (X, -100)], w, (70, 100, 230), 14); [globulo(cr, X + 50 * math.sin(j * 2), 1140 - ((t * 380 + j * 170) % 1240), 1.0, t + j) for j in range(7)]; [flecha(cr, X + q * 500, 560, X + q * 240, 560, 0, 60, AMARILLO, .55 + .45 * math.sin(t * 5)) for q in (-1, 1)]; rey(cr, 330, 1010, .74, "feliz", (.9, 0), t, **MONO)
            else:
                capa(cr, F.playa_tropical, 760); [(caja(cr, q, 420, 34, 560, 10), vol(cr, MADERA, 9)) for q in (420, 1470)]; b = 14 * math.sin(t * 1.6); suave(cr, [(440, 500), (700, 800 + b), (960, 850 + b), (1220, 800 + b), (1480, 500), (1220, 720 + b), (960, 760 + b), (700, 720 + b)]); vol(cr, (255, 200, 60), 10); tubo(cr, [(640, 660 + b), (960, 760 + b), (1300, 650 + b)], 110, (70, 100, 230), 12)
                with en(cr, 720, 640 + b, 1.1, -.1): elipse(cr, 0, 0, 100, 90); vol(cr, (70, 100, 230), 11); boca(cr, 6, 40, 28, "chulo"); [(caja(cr, q, -36, 78, 50, 18), vol(cr, INK, 6), linea(cr, [(q + 14, -24), (q + 34, -24)], 7, BLANCO, .8)) for q in (-84, 10)]; linea(cr, [(-12, -16), (14, -16)], 12)
        rot(cr, "ANTES: APRIETAN" if not k else "VENAS DE VACACIONES", u - (du * .5 if k else 0), .3, 860, 130, 92)
@esc3
def sarpullido(cr, t, i, u, du):
    with cam(cr, u, du, 940, 620, 1.05, .1):
        capa(cr, dormitorio, S, True, (90, 80, 210)); x, y, e = 820, 965, .94; rey(cr, x, y, e, "asco" if u < 1.4 else "panico", (.6, .4), t, organo="asco", mi=(-190, -470 + 30 * math.sin(t * 13)), md=(60 + 14 * math.sin(t * 15), -330), manga=P, pant=P, zap=(90, 200, 220))
        ps = ((-128, -400), (-150, -440), (-98, -370), (-60, -150), (-40, -110), (-70, -90), (60, -140), (40, -100), (70, -80), (30, -190), (-30, -200), (120, -330), (136, -300))
        for j, (a, b) in enumerate(ps):
            k = r_(u, .6 + j * .16, .3)
            if k > 0: elipse(cr, x + a * e, y + b * e, 15 * rebote(k), 13 * rebote(k)); vol(cr, (232, 30, 60), 5)
        silla(cr, 1330, 965, 1.0, (255, 100, 60), "picaro", t); calor(cr, 1350, 745, t, 4)
    rot(cr, "RONCHAS", u, 1.0, 860, 130, 130)
@esc3
def urgencias(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 600, 1.03, .06):
            capa(cr, hospital, S); rey(cr, 520, 970, .84, "agotado", (.9, 0), t, organo="agotado", md=(170, -430), **MONO); globos_piernas(cr, 520, 970, .84, .9)
            medico(cr, 1300, 900, .84, t, "normal" if u < du * .75 else "panico", (-.9, 0), sombra_=False, mi=(-170, -330)); caja(cr, 1020, 700, 640, 300, 20); vol(cr, (255, 190, 60), 11); caja(cr, 990, 670, 700, 50, 18); vol(cr, BLANCO, 9); caja(cr, 1240, 800, 36, 120, 6); vol(cr, ROJO, 6); caja(cr, 1198, 842, 120, 36, 6); vol(cr, ROJO, 6)
            F.bocadillo(cr, "HOLA, VENGO DEL ESPACIO", 780, 250, 84, r_(u, du * .68), (-140, 150))
    else:
        with cam(cr, u, du, 1000, 560, 1.05, .08):
            capa(cr, hospital, S); medico(cr, 620, 970, .9, t, "panico" if u > 1.5 else "duda", (.7, .5), md=(200, -350), gd="agarra", ad=0); libro(cr, 860, 640, 1.0, "SÍNTOMAS", (150, 80, 210), .08 * math.sin(t * 7)); [txt(cr, "?", 560 + 110 * j, 190 - 20 * math.sin(t * 4 + j), 130, AMARILLO, .2 * (j - 1), r_(u, 1 + .2 * j)) for j in range(3)]
            planeta(cr, 1420, 560, 250, (50, 150, 236), None, ((-.5, .3, (90, 210, 120)), (.1, .34, (90, 210, 120)))); [(elipse(cr, 1420 + a, 560 + b, 17, 17), vol(cr, ROJO, 6)) for a, b in ((-90, -60), (60, 40), (110, -90))]
        rot(cr, "CASI NADIE", u, du * .5, 1420, 200, 90)
@esc3
def cenicienta(cr, t, i, u, du):
    def carroza(x, y, e, k):
        with en(cr, x, y, e):
            c = mez((255, 200, 60), (255, 130, 30), k); sombra(cr, 0, 96, 330); [(elipse(cr, q, 40, 66, 66), vol(cr, (150, 90, 60), 9), elipse(cr, q, 40, 28, 28), vol(cr, AMARILLO, 6)) for q in (-170, 170)] if k < .7 else None
            [(elipse(cr, q, -110, 120 - abs(q) * .16, 160), vol(cr, c, 9)) for q in (-150, 150, -78, 78, 0)]; tubo(cr, [(0, -260), (10, -300), (44, -330)], 30, (90, 160, 70), 8)
            if k < .5: caja(cr, -64, -190, 128, 130, 26); vol(cr, (150, 230, 255), 9)
            else: F.ojos(cr, 0, -130, 34, "panico", (0, 0), t, c); boca(cr, 0, -58, 30, "panico", t)
    if i == 0:
        k = ease((u - du * .55) / 1.0)
        with cam(cr, u, du, 960, 560, 1.03, .06): capa(cr, dentro_cuerpo, (30, 150, 160)); cromosoma(cr, 720, 540, 1.25, t, 1.6 - .85 * k, expr="feliz" if k < .3 else "panico"); reloj_(cr, 1420, 500, 230, t, 7)
        rot(cr, "48 HORAS", u, du * .55, 1420, 850, 110)
    elif i == 1:
        k = ease((u - 1.4) / .5); m = u > du * .48
        with cam(cr, u, du, 960, 580, 1.03, .07):
            if not m:
                capa(cr, F.noche_ciudad, 820); caja(cr, -200, 880, 2400, 400, 0); vol(cr, (110, 80, 180), 10); carroza(1080, 880, 1.25, k); rey(cr, 480, 970, .8, "feliz" if k < .5 else "susto", (.9, 0), t, md=(190, -430), **MONO); rayos(cr, 1080, 740, AMARILLO, .4 * math.sin(math.pi * clamp((u - 1.2) / .9)), 18, t, 200)
            else: capa(cr, dentro_cuerpo, (30, 150, 160)); [cromosoma(cr, 390 + 380 * j, 560 + 40 * (j % 2), .82, t + j, (.8, .12, .8, .1)[j], expr=("normal", "susto", "normal", "panico")[j]) for j in range(4)]
        rot(cr, "¡SE ACABÓ!" if not m else "MÁS CORTOS QUE ANTES", u - (du * .48 if m else 0), .3 if m else 1.6, 860, 130, 110 if not m else 84)
    else:
        with cam(cr, u, du, 960, 600, 1.03, .08):
            capa(cr, laboratorio, S); medico(cr, 520, 965, .84, t, "duda", (.8, -.2), mi=(-120, -470)); 
            with en(cr, 1160, 960): [(elipse(cr, 0, y, w, 42), vol(cr, (240, 244, 252), 10), elipse(cr, 0, y - 8, w - 34, 26), vol(cr, (150, 140, 170), 6)) for y, w in ((-40, 330), (-250, 210), (-420, 110))]; caja(cr, -34, -240, 68, 190, 10); vol(cr, (220, 230, 246), 8); caja(cr, -24, -410, 48, 150, 10); vol(cr, (220, 230, 246), 8); k = .06 * math.sin(t * 3); [linea(cr, [(0, -470), (q, -330)], 8) for q in (-150, 150)]
            with en(cr, 1160, 650, 1, k): caja(cr, -230, -80, 460, 160, 14); vol(cr, MADERA, 11); texto(cr, "CERRADA", 0, 0, 90, "cuerpo", BLANCO, fondo=.05)
            txt(cr, "¿POR QUÉ?", 520, 230, 90, AMARILLO, -.05, r_(u, .5)); rey(cr, 1650, 985, .72, "duda", (-.9, 0), t, manga=P, pant=BLANCO, zap=P)

# =================== SEIS MESES DESPUÉS ===================
@esc3
def genes(cr, t, i, u, du):
    k = clamp((u - 1.6) / max(du - 3.4, 1))
    with cam(cr, u, du, 960, 560, 1.03, .06):
        capa(cr, comedor, S); panel(cr, 1130, 500, 1020, 600, (60, 44, 130))
        for f in range(3):
            for j in range(8): n = f * 8 + j; ok = n / 24 < k * .92; interruptor(cr, 740 + 112 * j, 330 + 165 * f, ok or (int(t * 6) + n) % 2 == 0 and n < 22, (90, 230, 130) if ok else (255, 140, 60))
        rey(cr, 380, 975, .84, "duda" if k < .4 else "feliz", (.9, -.1), t, organo="feliz", mi=(-190, -500) if k > .6 else (-150, -260), md=(190, -480) if k > .6 else (160, -300), **MONO); [nota(cr, 560 + 60 * j, 330 - 50 * ((t * .8 + j * .3) % 1) * 3, .8, (AMARILLO, ROSA, (90, 220, 255))[j]) for j in range(3)] if k > .5 else None
    rot(cr, "SEIS MESES DESPUÉS" if k < .75 else "+90 % DE VUELTA", u if k < .75 else r_(u, 0) , .3, 900, 130, 92)
@esc3
def mente(cr, t, i, u, du):
    def caracol(x, y, e):
        with en(cr, x, y, e): suave(cr, [(-170, 0), (-140, -46), (60, -50), (110, -150), (170, -140), (160, -30), (190, 0)]); vol(cr, (150, 220, 120), 9); elipse(cr, -40, -110, 104, 98); vol(cr, (255, 160, 60), 10); cr.new_path(); [cr.line_to(-40 + math.cos(a / 4) * a * 2.2, -110 + math.sin(a / 4) * a * 2.2) for a in range(4, 34)]; plano_borde(cr, 9); F.ojos(cr, 140, -160, 20, "agotado", (.4, 0), t, (150, 220, 120))
    if i == 0:
        with cam(cr, u, du, 960, 600, 1.03, .07):
            capa(cr, laboratorio, S); cerebro(cr, 960, 390, 1.5, t, "agotado", (.3, .2)); caracol(lerp(560, 760, u / du) + 0, 960, 1.35); reloj_(cr, 1500, 430, 170, t, 6); rey(cr, 330, 985, .78, "duda", (.8, -.4), t, mi=(-130, -480), **MONO); [txt(cr, "X", 1330 + 130 * j, 780, 130, ROJO, .1, r_(u, 2 + .5 * j)) for j in range(3)]
        rot(cr, "MÁS LENTO", u, 1.0, 960, 130, 110)
    elif i == 1:
        k = u > du * .42
        with cam(cr, u, du, 960, 600, 1.03, .06):
            capa(cr, hospital, S)
            if not k: libro(cr, 1100, 560, 2.0, "ESTUDIO", (40, 110, 220), -.04); medico(cr, 520, 965, .88, t, "chulo", (.9, -.1), md=(220, -430), gd="señala", ad=-.1); txt(cr, "ES UN CAMBIO", 1120, 640, 80, AMARILLO, -.04, r_(u, 1.6), 420)
            else:
                rey(cr, 1000, 940, .84, "agotado", (-.5, -.1), t, organo="agotado", sombra_=False, mi=(-190, -330), md=(120, -560), manga=P); caja(cr, 640, 700, 780, 230, 60); vol(cr, (90, 150, 240), 12); caja(cr, 620, 900, 820, 60, 16); vol(cr, (240, 244, 252), 10); [(elipse(cr, 720 + 110 * j, 780 + 60 * (j % 2), 24, 24), plano(cr, (190, 220, 255))) for j in range(6)]; termometro(cr, 520, 930, 1.05, .9, ROJO, "agotado", t); gotas(cr, 1000, 400, t, 3, 1.1); F.bocadillo(cr, "¡ESTABA FATAL!", 1420, 330, 84, r_(u, du * .55), (-230, 130))
        rot(cr, "EL ESTUDIO" if not k else "KELLY", u - (du * .42 if k else 0), .3, 860 if not k else 640, 130, 110)
    else:
        with cam(cr, u, du, 960, 600, 1.03, .07):
            capa(cr, laboratorio, S); a = .1 * math.sin(t * 1.4); caja(cr, 936, 420, 48, 520, 12); vol(cr, (255, 190, 60), 10); caja(cr, 780, 920, 360, 50, 18); vol(cr, (255, 190, 60), 10)
            with en(cr, 960, 420, 1, a): caja(cr, -520, -22, 1040, 44, 18); vol(cr, (255, 190, 60), 10)
            for q in (-1, 1): x, y = 960 + q * 490 * math.cos(a), 420 + q * 490 * math.sin(a); [linea(cr, [(x, y), (x + s * 130, y + 300)], 9) for s in (-1, 1)]; elipse(cr, x, y + 310, 190, 40); vol(cr, METAL, 9); (libro(cr, x, y + 160, .74, "ESTUDIO") if q < 0 else rey(cr, x, y + 304, .46, "duda", (-.8, 0), t, sombra_=False, **MONO))
            txt(cr, "?", 960, 270, 190, AMARILLO, .1 * math.sin(t * 3))
        rot(cr, "UNA SOLA PERSONA", u, .4, 960, 120, 90)
@esc3
def diez(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 640, 1.03, .05):
            capa(cr, estepa, S); [persona(cr, 170 + 210 * j - 6 * u, 850, .42, "normal", (.6, 0), t + j, ropa=A, pelo=((80, 50, 30), (40, 30, 40), (210, 150, 70))[j % 3], peinado=("corto", "largo", "rizos")[j % 3], piel=(PIEL, (190, 130, 90), (120, 80, 60))[(j + 1) % 3], **paso(t * 6 + j)) for j in range(8)]; [persona(cr, 90 + 215 * j + 6 * u, 990, .52, "feliz", (.6, 0), t + j * 1.3, ropa=A, pelo=((210, 150, 70), (80, 50, 30), (40, 30, 40))[j % 3], peinado=("moño", "corto", "calvo")[j % 3], piel=((190, 130, 90), PIEL, (120, 80, 60))[j % 3], **paso(t * 6 + j * 1.3)) for j in range(9)]
        rot(cr, "17 ASTRONAUTAS", u, .8, 860, 150, 120)
    else:
        k = u > du * .5; n = int(10 * clamp((u - du * .5) / (du * .35)))
        with cam(cr, u, du, 960, 580, 1.03, .06):
            capa(cr, hospital, S)
            if not k: panel(cr, 1040, 520, 760, 660, (30, 44, 100)); hueso(cr, 1040, 520, 1.1, t, .55, "duda", .05); flecha(cr, 1560, 300, 1190, 420, -.3, 54, AMARILLO, r_(u, .8)); rey(cr, 440, 975, .84, "duda", (.9, 0), t, **MONO)
            else:
                hueso(cr, 600, 600, 1.2, t, .5, "agotado", -.05); suave(cr, [(540, 632), (600, 650), (660, 632), (650, 730), (600, 800), (550, 730)]); vol(cr, (240, 240, 250), 8)
                with en(cr, 1230, 950): sombra(cr, 0, 6, 380); caja(cr, -310, -220, 620, 220, 34); vol(cr, (255, 130, 160), 12); caja(cr, -310, -230, 620, 70, 30); vol(cr, (255, 244, 230), 10); [(caja(cr, -270 + 58 * j, -330, 22, 104, 6), vol(cr, (90, 200, 255), 5), elipse(cr, -259 + 58 * j, -350, 13, 22 + 4 * math.sin(t * 20 + j)), vol(cr, AMARILLO, 4)) for j in range(n)]
        rot(cr, "9 DE 17" if not k else "+10 AÑOS", u - (du * .5 if k else 0), .3, 860, 130, 140)

# =================== ¿Y MARTE? ===================
def ruso(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, **{**dict(ropa=(236, 240, 250), pelo=(90, 70, 60), pant=(60, 90, 170), manga=(60, 90, 170), guante=PIEL), **k})
@esc3
def poliakov(cr, t, i, u, du):
    def mir(x, y, e):
        with en(cr, x, y, e, -.12 + .02 * math.sin(t)):
            for a, b in ((-300, -1), (300, 1)): caja(cr, a - 170, -230, 340, 90, 8); vol(cr, (60, 90, 220), 9); caja(cr, a - 170, 140, 340, 90, 8); vol(cr, (60, 90, 220), 9); linea(cr, [(a, -160), (a, 160)], 16)
            caja(cr, -420, -70, 840, 140, 50); vol(cr, (240, 230, 210), 11); [(caja(cr, q, -230, 100, 180, 36), vol(cr, (230, 220, 200), 9), caja(cr, q, 60, 100, 170, 36), vol(cr, (230, 220, 200), 9)) for q in (-50,)]; [(elipse(cr, q, 0, 24, 24), vol(cr, (90, 210, 255), 6)) for q in (-280, -160, 160, 280)]; texto(cr, "MIR", 0, 0, 76, "cuerpo", ROJO, fondo=.03, borde=0)
    if i == 0:
        with cam(cr, u, du, 1000, 560, 1.03, .08):
            capa(cr, espacio, (14, 20, 80), (60, 50, 160), (230, 100, 120), 77); planeta(cr, 1440, 420, 220 + 30 * u / du, (236, 100, 60), None, ((-.5, .2, (200, 70, 50)), (.1, .3, (255, 150, 100)))); iss(cr, 1000, 900, .4, t); flota(cr, 470, 620, .84, t, "duda", (.9, -.2), 0); [linea(cr, [(720 + 70 * j, 560 - 14 * j), (750 + 70 * j, 554 - 14 * j)], 16, AMARILLO) for j in range(6) if u > .4 + .15 * j]
            if u > du * .55:
                with en(cr, 1010, 560, rebote(r_(u, du * .55)) * .8): ruso(cr, 0, 330, .9, t, "chulo", (-.5, 0), sombra_=False, md=(180, -480)); caja(cr, -14, 330 - 330 * .9, 28, 70, 5); plano(cr, ROJO, 4); caja(cr, -35, 351 - 330 * .9, 70, 28, 5); plano(cr, ROJO, 4)
        rot(cr, "¿Y MARTE?", u, .8, 860, 130, 130)
    else:
        with cam(cr, u, du, 960, 540, 1.03, .08):
            capa(cr, orbita, 860); mir(1080, 420, 1.0); 
            with en(cr, 400, 560 + 14 * math.sin(t * 1.3), 1, .08 * math.sin(t)): ruso(cr, 0, 260, .8, t, "feliz", (.8, -.1), sombra_=False, pi=(-80, -40), pd=(40, -10), md=(180, -430))
            txt(cr, f"{int(437 * ease(u / (du * .55)))} DÍAS", 1080, 880, 170, AMARILLO)
        rot(cr, "RÉCORD", u, du * .62, 760, 130, 120)
@esc3
def anda(cr, t, i, u, du):
    if i == 0:
        f = ease((u - du * .5) / (du * .42)); x = lerp(560, 1230, f)
        with cam(cr, u, du, 960, 620, 1.03, .06):
            capa(cr, estepa, S); capsula(cr, 360, 930, 1.35, -.08); silla(cr, 1440, 960, .84, (90, 200, 170), "feliz" if f > .5 else "normal", t)
            [persona(cr, q, 900, .58, "normal" if u < du * .5 else "susto", (-.9 if q > x else .9, 0), t + j, ropa=(255, 140, 50), gorro="gorra", cg=(60, 90, 170), sombra_=True, mi=(-170, -440) if u > du * .5 else (-120, -260)) for j, q in enumerate((760, 1000, 1700))]
            ruso(cr, x, 975, .84, t, "duda" if f < .1 else "chulo", (.8, 0), **(paso((x - 560) * .03) if 0 < f < 1 else {}))
        rot(cr, "¡ANDA SOLO!", u, du * .55, 860, 130, 120)
    else:
        with cam(cr, u, du, 960, 600, 1.03, .08):
            capa(cr, marte_suelo, S); cabeza_y = 970 - 528 * .84; rey(cr, 640, 970, .84, "duda" if u < 1.6 else "susto", (math.sin(t * 2.4), 0), t, organo="susto", **{**TRAJE, **paso(t * 4, 40, 16)}); elipse(cr, 644, cabeza_y - 30, 172, 186); col(cr, (150, 230, 255), .16); cr.fill_preserve(); col(cr, INK); cr.set_line_width(24); cr.stroke_preserve(); col(cr, BLANCO); cr.set_line_width(11); cr.stroke()
            cr.push_group(); silla(cr, 1240, 960, 1.0, (180, 230, 255), None, t); cr.pop_group_to_source(); cr.paint_with_alpha(.35 + .2 * math.sin(t * 4)); txt(cr, "?", 1250, 480, 220, AMARILLO, .1 * math.sin(t * 3))
        rot(cr, "SIN SILLA", u, 1.4, 860, 130, 120)
@esc3
def respuesta(cr, t, i, u, du):
    if i == 0:
        k = u > du * .5
        with cam(cr, u, du, 960, 560, 1.03, .1):
            capa(cr, dentro_cuerpo, (60, 90, 210)) if not k else capa(cr, orbita, 860)
            if not k: rey(cr, 960, 1000, .94, "chulo", (0, 0), t, organo="chulo", mi=(-120, -270), md=(120, -270), **MONO); [linea(cr, [(1200, 480), (1260, 550), (1400, 370)], w, c) for w, c in ((56, INK), (32, VERDE))]
            else: rayos(cr, 960, 540, (120, 200, 255), .22, 20, t * .2, 380); flota(cr, 960, 570, 1.0, t, "feliz", (0, 0), .1 * math.sin(t), organo="chulo", mi=(-210, -500), md=(210, -500)); iss(cr, 1560, 230, .5, t)
        rot(cr, "NO SE ROMPE" if not k else "CUERPO DE ESPACIO", u - (du * .5 if k else 0), .3, 860, 130, 120 if not k else 92)
    elif i == 1:
        m = du * .55
        with cam(cr, u, du, 960, 580, 1.03, .06):
            if u < m:
                capa(cr, orbita, 860); flota(cr, 560, 540, .84, t, "feliz", (.8, .1), -.1, md=(210, -430)); hueso(cr, 1000 + 60 * u, 420 - 14 * u, .6, t, .7, "susto", .4 + .3 * u); corazon(cr, 1290 + 40 * u, 620, 1.1, "susto", t) if u > 1 else None
                if u > 2:
                    with en(cr, 1500 + 30 * u, 330, 1, .3 * math.sin(t)): caja(cr, -190, -24, 380, 48, 8); vol(cr, (196, 110, 70), 9); [linea(cr, [(-120 + 80 * j, -22), (-120 + 80 * j, 22)], 5) for j in range(4)]; texto(cr, "SUELO", 0, 70, 50, "cuerpo", BLANCO, fondo=.04)
            else:
                v = u - m; capa(cr, comedor, S); rey(cr, 600, 965, .84, "panico", (.9, 0), t, organo="panico", incl=-.08, mi=(-180, -440), md=(180, -440), **MONO); silla(cr, 1050, 960, 1.1, (255, 100, 60), "picaro", t)
                with en(cr, 1480, 560, rebote(r_(v, .3)), .04 * math.sin(t * 6)): poli(cr, [(0, -210), (230, 180), (-230, 180)]); vol(cr, AMARILLO, 16); texto(cr, "!", 0, 50, 250, "cuerpo", INK, fondo=0, borde=0)
        rot(cr, "FUERA LO QUE SOBRA" if u < m else "PELIGRO: TU CASA", u - (m if u >= m else 0), .3, 860, 130, 88)
    else:
        with cam(cr, u, du, 940, 640, 1.06, .2): capa(cr, comedor, S); halo(cr, 940, 700, 520, (255, 90, 40), .6); silla(cr, 920, 970, 1.5, (255, 80, 50), "picaro", t); calor(cr, 950, 630, t, 6, 70); rey(cr, 330, 1000, .66, "susto", (.9, 0), t, **MONO)
        rot(cr, "LO PEOR", u, du * .4, 940, 130, 140)
@esc3
def cierre(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 600, 1.03, .07):
            capa(cr, marte_suelo, S); capsula(cr, 1450, 940, 1.3, .06, False); rey(cr, 700, 970, .86, "feliz", (.6, -.2), t, md=(250, -560 + 14 * math.sin(t * 6)), gd="agarra", ad=-.5, mi=(-150, -270), **MONO)
            with en(cr, 700 + 440 * .86, 970 - 690 * .86, 1.1 * rebote(r_(u, du * .5)) + .01, .08 * math.sin(t * 3)): caja(cr, -210, -90, 420, 180, 18); vol(cr, (255, 236, 180), 11); caja(cr, -186, -66, 372, 132, 10); plano(cr, (255, 246, 214), 5); texto(cr, "IDA Y VUELTA", 0, 0, 66, "cuerpo", ROJO, fondo=.03, borde=0, maxw=340)
    elif i == 1:
        k = ease((u - .5) / .7)
        with cam(cr, u, du, 940, 620, 1.05, .1):
            capa(cr, comedor, S); silla(cr, 780, 960, 1.05, (90, 200, 170), "feliz", t); y = 958
            sentado(cr, 810, y, .84, t, "feliz", (.2, 0)) if k < .5 else rey(cr, 900, y, .86, "chulo", (0, 0), t, organo="chulo", mi=(-240, -470), gi="puño", md=(240, -470), gd="puño", **MONO)
            if k >= .5: corazon(cr, 1420, 520, 2.5 * rebote(r_(u, 1.1)), "chulo", t * 1.4, (-.6, 0)); rayos(cr, 1420, 520, AMARILLO, .25, 16, t * .3, 260)
    else:
        with cam(cr, u, du, 960, 600, 1.03, .05):
            capa(cr, orilla_mar, 640); b = 16 * math.sin(t * 1.7); F.oleaje(cr, 720, t, (30, 150, 190), 22, 0, 420)
            with en(cr, 900, 880 + b, 1, .03 * math.sin(t * 1.3)): [(caja(cr, -420 + 140 * j, -40, 130, 90, 40), vol(cr, (190, 116, 60), 10)) for j in range(6)]; linea(cr, [(-400, 4), (400, 4)], 22, (240, 210, 140)); rey(cr, -90, -30, .8, "agotado" if u < 3 else "duda", (.8, .2), t, md=(210, -400), gd="agarra", ad=0); caja(cr, 84, -430, 100, 130, 14); vol(cr, (190, 240, 255), 9); caja(cr, 98, -380, 72, 72, 8); plano(cr, (60, 180, 220)); gotas(cr, -90, -600, t, 3, 1.0)
            F.oleaje(cr, 950, t * 1.2, (24, 120, 176), 26, 2, 380)
        rot(cr, "¿UN TRAGO?", u, 3.4, 860, 130, 120) if u < du - 6.2 else None
