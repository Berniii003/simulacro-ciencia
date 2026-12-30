"""Largo CUERPO EN JAQUE L3: Steven Callahan, 76 días náufrago con agua para 15. Cinco amenazas en orden: frío, sed, hambre, cabeza y tierra.
Estilo VIVO (ESTILO.md) con el rey (tú, en el papel de Callahan) y un secundario fijo: el dorado, el pez que alimenta, hunde y salva. 1920x1080.
Mundos: alta mar (tormenta, noche, día, ocaso, alba), agua abierta por debajo de la balsa, interior del cuerpo, playa del Caribe, hospital, plató y cocina."""
import os
import vivo_fondos as F
from vivo_fondos import *
import vert; vert.AMBER = SUBT["cuerpo"]
from canales import CANALES

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "cuerpo"; C = CANALES[CANAL]; PREFIX = C["PREFIX"]
NAME = "L3_naufrago"
VOZ = os.environ.get("VOZ_PRUEBA") or HERE + "/L3_naufrago_voz.json"
ROOT = 41.0
VIVO = True
CAPITULOS = {"golpe": "Primera amenaza: el frío", "vaso": "La sed: ¿y si bebes del mar?", "globo": "Una nube de bolsillo", "hambre": "El hambre", "piel": "Día 30: piel y cabeza",
             "pinchazo": "Día 43: el agujero", "luces": "Día 75: una luz", "tierra": "La amenaza de tierra firme"}
SFX = {"cinco": "hit", "pez": "whoosh", "bucea": "boom", "cabo": "whoosh", "tiritar": "hit", "rinon": "whoosh", "cuenta": "hit", "botes": "hit", "bombard": "whoosh", "dulce": "whoosh",
       "sombra": "whoosh", "pesca": "boom", "trampa": "hit", "antojo": "whoosh", "barcos": "whoosh", "capitan": "hit", "parche": "hit", "tenedor": "boom", "cielo": "whoosh",
       "pajaros": "whoosh", "piernas": "hit", "semanas": "whoosh", "respuesta": "boom", "poon": "whoosh", "cine": "whoosh", "cierre": "hit"}
S = 800; P = (255, 128, 108); GOMA = (255, 122, 36); LONA = (250, 84, 60); AGUA = (90, 200, 255); ORO = (255, 214, 70)
CAMI = dict(manga=P, pant=(30, 96, 170), zap=P)                               # en camiseta: brazos al aire y descalzo

def esc3(fn):
    """fn(cr, t, i, u, du): i = nº de frase dentro de la escena, u = segundos dentro de ella, du = lo que dura."""
    def sc(t, lt, s):
        su, cr = lienzo(); q = s["cues"]; d = s["end"] - s["start"]; i = max(k for k, x in enumerate(q) if lt >= x - 1e-6 or k == 0)
        a = q[i]; b = q[i + 1] if i + 1 < len(q) else d; u = lt - a; z = 1 + (.05 * (1 - ease(u / .3)) if i else 0)
        with F.camara(cr, z, 960, 540): fn(cr, t, i, u, max(b - a, .5))
        return acabado(su)
    globals()["sc_" + fn.__name__.rstrip("_")] = sc; return sc
def cam(cr, u, du, x=960, y=580, z=1.03, k=.06, g=0.0): return F.camara(cr, z + k * ease(u / du), x, y, g)
def rot(cr, s, u, t0=.35, x=840, y=135, tam=96, g=-.03, maxw=1150): rotulo(cr, s, x, y, tam, "cuerpo", g, (u - t0) / .3, maxw)
def r_(u, a, n=.4): return clamp((u - a) / n)
def txt(cr, s, x, y, tam, c=BLANCO, g=0.0, k=1.0, maxw=None):
    if k > 0:
        with en(cr, x, y, rebote(k), g): texto(cr, s, 0, 0, tam, "cuerpo", c, fondo=.06, maxw=maxw)

# =================== EL MAR ===================
MAR = dict(dia=(20, 140, 214), ocaso=(40, 104, 180), noche=(18, 62, 140), alba=(30, 150, 186), temporal=(30, 74, 130))
def cielo_temporal(cr, y):
    grad(cr, 0, y, (28, 22, 84), (66, 60, 150), (130, 120, 200)); g = np.random.default_rng(5)
    for i in range(18): nube(cr, g.uniform(-.05, 1.05) * W, g.uniform(-.02, .34) * H, g.uniform(1.3, 2.7), mez((64, 56, 130), (140, 130, 205), float(g.random())))
    cr.rectangle(-W, y, 3 * W, 3 * H); vol(cr, MAR["temporal"], 0, som=0, brillo=False)
def cielo_noche(cr, y):
    cielo_mar(cr, y, "noche"); halo(cr, 330, 190, 260, (255, 250, 210), .8); elipse(cr, 330, 190, 76, 76); vol(cr, (255, 246, 200), 8); [(elipse(cr, 330 + a, 190 + b, r, r * .85), plano(cr, (232, 216, 164))) for a, b, r in ((-24, -18, 14), (20, 22, 20), (28, -30, 9))]
def cielo(cr, m, y=520, dx=0.0):
    if m == "temporal": capa(cr, cielo_temporal, y, dx=dx)
    elif m == "noche": capa(cr, cielo_noche, y, dx=dx)
    elif m == "alba": capa(cr, F.orilla_mar, y, dx=dx)
    else: capa(cr, cielo_mar, y, m, dx=dx)
def ola(cr, y, t, m, amp=16, f=0.0, larga=400, a=1.0): F.oleaje(cr, y, t, MAR[m], amp, f, larga, a)
def lluvia(cr, t, n=70):
    g = np.random.default_rng(8)
    for i in range(n): x = (g.random() * (W + 500) - t * 520) % (W + 500) - 100; y = (g.random() * H + t * 1700) % (H + 160) - 120; linea(cr, [(x, y), (x - 24, y + 80)], 5, (206, 230, 255), .55)
def mar_abierto(cr, claro=1.0):
    """Agua abierta vista por debajo: superficie luminosa arriba, haces de luz y azul que se hunde sin fondo."""
    a, b, c = (110, 230, 240), (24, 130, 220), (18, 34, 120); grad(cr, 0, H, mez(b, a, claro), b, c); g = np.random.default_rng(7)
    for i in range(9): x = g.uniform(-.1, 1) * W; q = g.uniform(30, 90); poli(cr, [(x, -60), (x + q, -60), (x + q * 3 + 260, H * 1.1), (x + 160, H * 1.1)]); plano(cr, BLANCO, 0, .08)
    for i in range(70): r = 3 + 10 * g.random() ** 2; elipse(cr, g.random() * W, g.random() * H, r, r); col(cr, BLANCO, .3); cr.set_line_width(3); cr.stroke()
    for i in range(3): suave(cr, [(-W, 2 * H), (-.1 * W, H * (.86 + .05 * i)), (W * (.3 + .1 * i), H * (.8 + .06 * i)), (W * .7, H * (.9 + .04 * i)), (W * 1.1, H * (.84 + .05 * i)), (2 * W, 2 * H)]); plano(cr, (14, 24, 96), 0, .28)
def burbujas(cr, x, y, t, n=7, e=1.0):
    for i in range(n): k = (t * .6 + i / n) % 1; r = (8 + 14 * ((i * 7) % 5) / 5) * e; elipse(cr, x + 40 * e * math.sin(t * 2 + i * 1.7), y - 320 * e * k, r, r); col(cr, (214, 246, 255), .75 * (1 - k)); cr.fill_preserve(); col(cr, BLANCO, 1 - k); cr.set_line_width(4); cr.stroke()

# =================== LA BALSA ===================
def _toldo(cr):
    suave(cr, [(-400, -40), (-410, -330), (-250, -640), (0, -730), (250, -640), (410, -330), (400, -40), (0, -10)]); vol(cr, LONA, 12)
    suave(cr, [(-318, -40), (-320, -300), (-190, -560), (0, -640), (190, -560), (320, -300), (318, -40), (0, -20)]); vol(cr, (30, 60, 110), 9, brillo=False, luz=.2)
    for q in (-1, 1): linea(cr, [(q * 366, -90), (q * 372, -330), (q * 226, -600)], 8, (255, 214, 150), .8, True)
def _flotador(cr, abajo=True, k=1.0):
    h = 150 * k; caja(cr, -470, -h + 30, 940, h, h / 2); vol(cr, GOMA, 12); linea(cr, [(-420, -h + 58), (400, -h + 58)], 9, (255, 220, 160), .8)
    for q in (-300, -100, 100, 300): linea(cr, [(q, -h + 36), (q, 24)], 6, osc(GOMA, .4), .8)
    linea(cr, [(-430 + j * 86, -h * .42 + (18 if j % 2 else 0)) for j in range(11)], 13, INK, 1, True); linea(cr, [(-430 + j * 86, -h * .42 + (18 if j % 2 else 0)) for j in range(11)], 6, (255, 244, 200), 1, True)
def balsa(cr, x, y, e, t, r=None, toldo=True, dentro=None, inflada=1.0, delante=None):
    """La balsa vista de lado. (x, y) = línea de agua; dentro(cr) dibuja a quien va en ella, con los pies en (0, 30): el flotador le tapa las piernas."""
    r = .035 * math.sin(t * 1.3) if r is None else r
    with en(cr, x, y + 10 * math.sin(t * 1.7), e, r):
        if toldo: _toldo(cr)
        caja(cr, -430, -130 * inflada, 860, 90, 45); vol(cr, osc(GOMA, .3), 10)
        if dentro: cr.save(); cr.rectangle(-900, -1400, 1800, 1390); cr.clip(); dentro(cr); cr.restore()
        _flotador(cr, k=inflada)
        if delante: delante(cr)
def yo(cr, t, expr="normal", mira=(0, 0), x=0, y=40, e=.8, organo=None, **k):
    d = dict(CAMI); d.update(k); rey(cr, x, y, e, expr, mira, t, organo=organo or expr, sombra_=False, **d)
def plano_mar(cr, t, m, expr, mira=(0, 0), x=960, y=890, e=.95, hz=520, amp=16, toldo=True, detras=None, delante=None, inflada=1.0, r=None, dx=0.0, lx=0, **k):
    """Plano típico: cielo, dos olas, la balsa contigo dentro y la ola de delante."""
    cielo(cr, m, hz, dx); ola(cr, hz + 80, t, m, amp * .6, 0, 460)
    if detras: detras(cr)
    ola(cr, hz + 190, t, m, amp * .9, 2, 420); balsa(cr, x, y, e, t, r, toldo, lambda c: yo(c, t, expr, mira, x=lx, **k), inflada, delante); ola(cr, y + 62, t, m, amp, 4, 520); ola(cr, y + 160, t, m, amp * 1.2, 1, 640)

# =================== PECES Y COSAS ===================
def dorado(cr, x, y, e, t, expr="normal", r=0.0, ex=1, mira=(.4, 0)):
    """El dorado: frente alta, lomo azul verdoso, panza amarilla y aleta de punta a punta. Mira a la derecha."""
    c = (60, 196, 120); a = 16 * math.sin(t * 7)
    with en(cr, x, y, e, r + .03 * math.sin(t * 3), ex):
        poli(cr, [(-250, 0), (-400, -130 + a), (-350, 0 + a * .5), (-400, 130 + a)]); vol(cr, AMARILLO, 9)
        suave(cr, [(-240, -40), (-120, -150), (60, -210), (200, -190), (190, -90), (0, -80), (-200, -10)]); vol(cr, (36, 96, 226), 9)
        suave(cr, [(-290, 0), (-160, -84), (60, -136), (220, -130), (292, -40), (280, 60), (200, 100), (0, 96), (-170, 48)]); vol(cr, c, 11, guarda=True)
        cr.save(); cr.clip(); suave(cr, [(-300, 20), (-60, 40), (160, 50), (300, 40), (300, 200), (-300, 200)]); plano(cr, (255, 222, 60), 0, .95); [(elipse(cr, -170 + 48 * j, 8 + 34 * math.sin(j * 2.3), 9, 9), plano(cr, (24, 110, 214))) for j in range(8)]; cr.restore(); cr.new_path()
        suave(cr, [(-10, 40), (-110, 100 + a), (-60, 30)]); vol(cr, AMARILLO, 7)
        F.ojos(cr, 186, -34, 30, expr, mira, t, c, sep=.86); boca(cr, 232, 44, 28, expr, t)
def ballesta(cr, x, y, e, t, expr="susto", r=0.0, ex=1):
    c = (130, 150, 210)
    with en(cr, x, y, e, r, ex):
        poli(cr, [(-130, 0), (-210, -70), (-190, 0), (-210, 70)]); vol(cr, (90, 110, 190), 8); poli(cr, [(-60, -90), (-20, -170), (30, -100)]); vol(cr, (90, 110, 190), 8); poli(cr, [(-60, 90), (-20, 160), (30, 96)]); vol(cr, (90, 110, 190), 8)
        suave(cr, [(-150, 0), (-60, -110), (60, -110), (160, -10), (60, 104), (-60, 108)]); vol(cr, c, 10); [linea(cr, [(-70 + 40 * j, -60), (-86 + 40 * j, 50)], 9, (255, 220, 90)) for j in range(3)]; F.ojos(cr, 76, -26, 22, expr, (.3, 0), t, c, sep=.8); boca(cr, 122, 26, 15, expr, t)
def pececillo(cr, x, y, e, t, c=(255, 190, 60), ex=1):
    with en(cr, x, y + 6 * math.sin(t * 4 + x), e, 0, ex): poli(cr, [(-50, 0), (-92, -34), (-92, 34)]); vol(cr, c, 6); elipse(cr, 0, 0, 62, 36); vol(cr, c, 7); elipse(cr, 26, -8, 13, 14); vol(cr, BLANCO, 4); elipse(cr, 30, -7, 6, 7); plano(cr, INK)
def percebe(cr, x, y, e, t, i=0):
    with en(cr, x, y, e, .16 * math.sin(t * 2 + i)): tubo(cr, [(0, 0), (4, 34), (0, 66)], 22, (120, 84, 110), 6); suave(cr, [(-30, 70), (0, 54), (30, 70), (20, 116), (0, 134), (-20, 116)]); vol(cr, (226, 226, 240), 7)
def tiburon(cr, x, y, e, t, ex=1, expr="picaro"):
    c = (110, 130, 176); a = 18 * math.sin(t * 4)
    with en(cr, x, y + 10 * math.sin(t * 1.4), e, .03 * math.sin(t * 2), ex):
        poli(cr, [(-330, 0), (-470, -150 + a), (-410, 10 + a), (-460, 90 + a)]); vol(cr, c, 10); poli(cr, [(-60, -100), (0, -240), (80, -100)]); vol(cr, c, 10)
        suave(cr, [(-360, 0), (-150, -120), (120, -130), (330, -50), (380, 10), (300, 80), (80, 110), (-180, 70)]); vol(cr, c, 12); suave(cr, [(-260, 40), (0, 60), (330, 30), (280, 84), (80, 108), (-160, 70)]); plano(cr, (236, 240, 250)); poli(cr, [(20, 60), (-60, 190), (110, 80)]); vol(cr, c, 9)
        [linea(cr, [(90 + 28 * j, -50), (80 + 28 * j, 14)], 7) for j in range(3)]; F.ojos(cr, 256, -44, 24, expr, (.5, .2), t, c, sep=.8); linea(cr, [(210, 46), (280, 58), (350, 34)], 9, INK, 1, True); [(poli(cr, [(226 + 26 * j, 48), (240 + 26 * j, 74), (252 + 26 * j, 50)]), plano(cr, BLANCO, 4)) for j in range(4)]
def aleta(cr, x, y, e, t, ex=1):
    with en(cr, x, y, e, .05 * math.sin(t * 2), ex): cr.move_to(-90, 30); cr.curve_to(-50, -40, 0, -130, 60, -160); cr.curve_to(40, -80, 60, -10, 90, 30); cr.close_path(); vol(cr, (110, 130, 176), 10); linea(cr, [(-150, 30), (150, 30)], 9, BLANCO, .8)
def vaso(cr, x, y, e, nivel=.8, c=AGUA, cara=None, t=0.0, mira=(0, 0), g=0.0):
    """Vaso de cristal con la base en (x, y); nivel 0–1."""
    with en(cr, x, y, e, g):
        f = lambda q: [(-100, -300), (100, -300), (78, 0), (-78, 0)]; poli(cr, f(0)); col(cr, (226, 244, 255), .5); cr.fill(); cr.save(); poli(cr, f(0)); cr.clip(); yy = -270 * nivel - 8
        if nivel > .01: suave(cr, [(-160, 60), (-160, yy + 6 * math.sin(t * 4)), (-50, yy + 8 * math.sin(t * 4 + 1)), (50, yy - 8 * math.sin(t * 4 + 1)), (160, yy), (160, 60)]); vol(cr, c, 6)
        cr.restore(); poli(cr, f(0)); col(cr, INK); cr.set_line_width(13); cr.stroke(); linea(cr, [(-74, -270), (-60, -60)], 11, BLANCO, .85)
        if cara: F.ojos(cr, 0, -150, 26, cara, mira, t, c); boca(cr, 0, -92, 24, cara, t)
def grano(cr, x, y, e, t, expr="picaro", g=0.0):
    """Grano de sal: cubito blanco con mala idea."""
    with en(cr, x, y, e, g): caja(cr, -46, -46, 92, 92, 12); vol(cr, (250, 250, 255), 8, som=.25); F.ojos(cr, 0, -10, 16, expr, (0, 0), t); boca(cr, 0, 20, 13, expr, t)
def gota(cr, x, y, e, t, expr="feliz", c=AGUA, mira=(0, 0), maleta=False):
    with en(cr, x, y, e):
        cr.move_to(0, -96); cr.curve_to(34, -40, 66, 0, 66, 32); cr.curve_to(66, 72, 36, 92, 0, 92); cr.curve_to(-36, 92, -66, 72, -66, 32); cr.curve_to(-66, 0, -34, -40, 0, -96); cr.close_path(); vol(cr, c, 8); F.ojos(cr, 0, 22, 18, expr, mira, t, c); boca(cr, 0, 58, 15, expr, t)
        if maleta: caja(cr, 70, 30, 84, 62, 10); vol(cr, (190, 110, 60), 7); cr.new_path(); cr.arc(112, 28, 18, math.pi, 0); col(cr, INK); cr.set_line_width(8); cr.stroke()
def rinon(cr, x, y, e, t, expr="normal", sg=1, mira=(0, 0)):
    with en(cr, x, y, e, .03 * math.sin(t * 3 + sg)):
        cr.save(); cr.scale(sg, 1); tubo(cr, [(-40, 30), (-110, 120), (-90, 330)], 34, (255, 200, 90), 8); cr.move_to(20, -190); cr.curve_to(210, -200, 230, 190, 30, 190); cr.curve_to(-60, 190, -80, 90, -20, 30); cr.curve_to(10, 0, -70, -40, -60, -100); cr.curve_to(-50, -160, -20, -188, 20, -190); cr.close_path(); vol(cr, (206, 66, 96), 12); cr.restore()
        F.ojos(cr, sg * 66, -50, 32, expr, mira, t, (206, 66, 96)); boca(cr, sg * 70, 40, 30, expr, t)
def cerebro(cr, x, y, e, t, expr="normal", mira=(0, 0), c=(255, 150, 180)):
    with en(cr, x, y, e): suave(cr, [(-150, 20), (-160, -70), (-90, -140), (0, -130), (90, -145), (160, -70), (150, 30), (90, 100), (-90, 100)]); vol(cr, c, 10); [linea(cr, p, 7, osc(c, .35), .9, True) for p in ([(-110, -80), (-70, -100), (-50, -60), (-90, -44)], [(30, -110), (60, -80), (100, -100), (110, -60)], [(-6, -126), (4, -90), (-8, -66)])]; F.ojos(cr, 0, -4, 28, expr, mira, t, c); boca(cr, 0, 50, 24, expr, t)
def estomago(cr, x, y, e, t, expr="normal", mira=(0, 0), c=(255, 140, 160)):
    with en(cr, x, y, e, .04 * math.sin(t * 2.4)): tubo(cr, [(-50, -250), (-46, -180), (-20, -110)], 52, c, 9); suave(cr, [(-60, -130), (40, -150), (170, -90), (190, 60), (90, 170), (-70, 170), (-190, 110), (-170, 60), (-60, 70), (-40, -20)]); vol(cr, c, 12); F.ojos(cr, 60, -30, 32, expr, mira, t, c); boca(cr, 60, 60, 30, expr, t)
def destilador(cr, x, y, e, t, k=1.0, agua=.5, sal=False):
    """Destilador solar: globo transparente con cono negro dentro, gotas que resbalan y bolsa abajo. k = hinchado."""
    with en(cr, x, y, e, .03 * math.sin(t * 1.5)):
        cr.save(); cr.scale(1, .3 + .7 * k); elipse(cr, 0, -230, 250, 236); col(cr, (200, 240, 255), .5); cr.fill(); poli(cr, [(-150, -60), (150, -60), (0, -360)]); vol(cr, (60, 50, 80), 9)
        for j in range(9): a = -1.1 + 2.2 * j / 8; q = (t * .28 + j * .37) % 1; b = -TAU / 4 + a * q; elipse(cr, 226 * math.cos(b), -230 + 212 * math.sin(b), 12, 15); vol(cr, AGUA, 4)
        elipse(cr, 0, -230, 250, 236); col(cr, INK); cr.set_line_width(13); cr.stroke(); cr.new_path(); cr.arc(0, -230, 205, TAU * .55, TAU * .68); col(cr, BLANCO, .9); cr.set_line_width(16); cr.stroke(); cr.restore()
        caja(cr, -270, -40, 540, 58, 29); vol(cr, (255, 190, 40), 10); tubo(cr, [(0, 10), (6, 50), (0, 80)], 18, BLANCO, 5); caja(cr, -80, 80, 160, 190, 34); col(cr, (226, 244, 255), .8); cr.fill_preserve(); col(cr, INK); cr.set_line_width(9); cr.stroke()
        cr.save(); caja(cr, -76, 84, 152, 182, 30); cr.clip(); cr.rectangle(-90, 266 - 180 * agua, 180, 220); plano(cr, (170, 200, 190) if sal else AGUA); cr.restore()
        if sal: grano(cr, 0, 200, .6, t)
def velero(cr, x, y, e, r=0.0, velas=True):
    with en(cr, x, y, e, r):
        tubo(cr, [(10, -100), (10, -400), (10, -720)], 20, (230, 236, 250), 7)
        if velas: cr.move_to(-14, -680); cr.curve_to(-120, -460, -220, -300, -330, -170); cr.line_to(-14, -170); cr.close_path(); vol(cr, BLANCO, 10); cr.move_to(36, -640); cr.curve_to(140, -460, 260, -280, 350, -140); cr.line_to(36, -190); cr.close_path(); vol(cr, (255, 226, 190), 10)
        cr.move_to(-390, -110); cr.line_to(430, -130); cr.curve_to(380, 0, 300, 80, 200, 90); cr.line_to(-300, 90); cr.curve_to(-360, 40, -380, -30, -390, -110); cr.close_path(); vol(cr, (40, 110, 200), 12); linea(cr, [(-376, -70), (404, -88)], 14, BLANCO); caja(cr, -150, -190, 230, 84, 20); vol(cr, (250, 246, 236), 9); [(elipse(cr, q, -148, 20, 18), vol(cr, (90, 210, 255), 6)) for q in (-90, -20, 48)]
def carguero(cr, x, y, e, t, ex=1):
    with en(cr, x, y, e, .008 * math.sin(t), ex):
        for j in range(6): caja(cr, -330 + j * 92, -210, 86, 96, 4); vol(cr, ((240, 90, 70), (60, 160, 230), (255, 190, 50), (110, 200, 120))[j % 4], 7); caja(cr, -284 + j * 92, -300, 86, 90, 4) if j < 5 else None; vol(cr, ((255, 190, 50), (110, 200, 120), (240, 90, 70), (60, 160, 230))[j % 4], 7) if j < 5 else None
        caja(cr, -520, -360, 150, 250, 10); vol(cr, BLANCO, 9); [(caja(cr, -500 + 40 * q, -330, 28, 30, 5), plano(cr, (60, 120, 190), 4)) for q in range(3)]; caja(cr, -480, -430, 60, 72, 6); vol(cr, ROJO, 7)
        cr.move_to(-560, -120); cr.line_to(420, -120); cr.line_to(500, -160); cr.line_to(420, 60); cr.line_to(-520, 60); cr.close_path(); vol(cr, (70, 60, 120), 12); linea(cr, [(-530, 20), (430, 20)], 16, ROJO)
def pajaro(cr, x, y, t, e=1.0, c=BLANCO):
    a = 46 * math.sin(t * 8 + x)
    with en(cr, x, y + 8 * math.sin(t * 2 + x), e): [(suave(cr, [(0, -8), (sg * 60, -40 - a), (sg * 130, -10 - a), (sg * 60, 8 - a * .3), (0, 16)]), vol(cr, c, 7)) for sg in (-1, 1)]; elipse(cr, 0, 6, 34, 22); vol(cr, c, 7); elipse(cr, 32, -4, 18, 17); vol(cr, c, 6); poli(cr, [(46, -8), (78, 0), (46, 6)]); vol(cr, NARANJA, 5); elipse(cr, 36, -8, 4, 5); plano(cr, INK)
def ballena(cr, x, y, e, t, expr="duda"):
    c = (70, 96, 176)
    with en(cr, x, y, e, .03 * math.sin(t)): tubo(cr, [(-380, 0), (-560, -40), (-680, -150)], 90, c, 12); poli(cr, [(-660, -150), (-820, -240), (-720, -120)]); vol(cr, c, 10); poli(cr, [(-660, -150), (-600, -290), (-630, -130)]); vol(cr, c, 10); suave(cr, [(-460, 0), (-300, -190), (100, -240), (420, -150), (500, 20), (380, 150), (0, 190), (-300, 130)]); vol(cr, c, 14); suave(cr, [(-160, 120), (120, 90), (480, 50), (400, 146), (60, 186)]); plano(cr, (226, 236, 250)); [linea(cr, [(60 + 70 * j, 104 - 8 * j), (30 + 70 * j, 164 - 8 * j)], 7, (120, 140, 200)) for j in range(5)]; F.ojos(cr, 300, -40, 34, expr, (.3, -.6), t, c, sep=.9)
def calendario(cr, x, y, e, n, t=0.0, c=ROJO, pie=None):
    with en(cr, x, y, e, .04 * math.sin(t)):
        caja(cr, -120, -140, 240, 280, 18); vol(cr, BLANCO, 9); caja(cr, -120, -140, 240, 70, 18); vol(cr, c, 8); texto(cr, pie or "DÍA", 0, -104, 46, "cuerpo", BLANCO, borde=0, fondo=0, maxw=200); [(caja(cr, q - 10, -166, 20, 46, 8), vol(cr, METAL, 5)) for q in (-70, 70)]; texto(cr, str(n), 0, 34, 150, "cuerpo", (60, 40, 110), borde=0, fondo=0, maxw=200)
def arpon(cr, x, y, e, r=0.0, roto=False):
    with en(cr, x, y, e, r):
        if roto: linea(cr, [(-260, 0), (20, 0)], 22); linea(cr, [(-260, 0), (20, 0)], 11, METAL); [linea(cr, [(20, 0), (44, q)], 9) for q in (-14, 10)]
        else: linea(cr, [(-260, 0), (260, 0)], 22); linea(cr, [(-260, 0), (260, 0)], 11, METAL); poli(cr, [(250, -26), (340, 0), (250, 26)]); vol(cr, ROJO, 7)
        caja(cr, -300, -20, 110, 40, 12); vol(cr, (60, 60, 100), 7)
def tenedor(cr, x, y, e, t, expr=None, r=0.0):
    with en(cr, x, y, e, r):
        caja(cr, -26, 0, 52, 360, 26); vol(cr, (214, 224, 244), 10); [(caja(cr, q - 13, -230, 26, 150, 13), vol(cr, (214, 224, 244), 8)) for q in (-66, -22, 22, 66)]; suave(cr, [(-84, -110), (84, -110), (80, -10), (26, 40), (-26, 40), (-80, -10)]); vol(cr, (214, 224, 244), 10)
        if expr: F.ojos(cr, 0, -56, 24, expr, (0, 0), t, (214, 224, 244)); boca(cr, 0, -8, 20, expr, t)
def fruta(cr, k, x, y, e, t=0.0):
    with en(cr, x, y, e, .1 * math.sin(t * 2 + k)):
        if k == 0: elipse(cr, 0, 0, 74, 70); vol(cr, ROJO, 9); linea(cr, [(0, -64), (10, -100)], 10, (110, 60, 40)); suave(cr, [(10, -90), (60, -120), (70, -80)]); vol(cr, VERDE, 6)
        elif k == 1: elipse(cr, 0, 0, 72, 72); vol(cr, NARANJA, 9); suave(cr, [(0, -70), (50, -104), (54, -66)]); vol(cr, VERDE, 6)
        elif k == 2: suave(cr, [(-130, 30), (-120, -40), (0, -70), (120, -40), (130, 30), (0, 54)]); vol(cr, (224, 150, 70), 9); [linea(cr, [(-60 + 56 * j, -44), (-40 + 56 * j, -4)], 9, (255, 220, 150)) for j in range(3)]
        else: suave(cr, [(-90, -60), (-30, 30), (90, 40), (60, 76), (-50, 66), (-110, -30)]); vol(cr, AMARILLO, 9)
def clemence(cr, x, y, e, t, gente=("susto", "feliz", "duda"), ex=1, mira=(-.7, .2), brazo=False):
    """La barca de los pescadores: blanca con una raya verde y tres hombres."""
    with en(cr, x, y + 8 * math.sin(t * 1.6), e, .025 * math.sin(t * 1.4), ex):
        for j, q in enumerate((-190, 20, 230)): persona(cr, q, 60, .74, gente[j], (mira[0] * ex, mira[1]), t + j, piel=((110, 70, 50), (130, 84, 60), (92, 58, 44))[j], pelo=(40, 26, 30), peinado=("corto", "rizos", "corto")[j], gorro=(None, None, "gorra")[j], cg=ROJO, bigote=j == 0, ropa=((255, 200, 60), (240, 80, 90), (60, 170, 220))[j], sombra_=False, **(dict(mi=(-190, -430), gi="señala") if j == 0 and brazo else {}))
        cr.move_to(-440, -130); cr.curve_to(-200, -90, 200, -90, 420, -150); cr.curve_to(400, 0, 330, 80, 260, 90); cr.line_to(-300, 90); cr.curve_to(-380, 40, -420, -40, -440, -130); cr.close_path(); vol(cr, BLANCO, 13); linea(cr, [(-416, -70), (0, -38), (398, -86)], 26, (40, 170, 90), 1, True); texto(cr, "CLEMENCE", 0, 26, 56, "cuerpo", (40, 90, 160), borde=0, fondo=0)
def libro(cr, x, y, e, s, c=(40, 110, 220), g=0.0):
    with en(cr, x, y, e, g): caja(cr, -150, -190, 300, 380, 14); vol(cr, c, 10); caja(cr, -120, -190, 20, 380, 0); plano(cr, osc(c, .4)); texto(cr, s, 16, -70, 54, "cuerpo", BLANCO, maxw=220, fondo=.05); balsita(cr, 14, 90, .2); caja(cr, 130, -176, 24, 352, 6); vol(cr, (255, 246, 226), 5)
def balsita(cr, x, y, e):
    with en(cr, x, y, e): _toldo(cr); _flotador(cr)
def panel(cr, x, y, w, h, c=(44, 60, 130), g=0.0):
    with en(cr, x, y, 1, g): caja(cr, -w / 2, -h / 2, w, h, 26); vol(cr, (240, 244, 252), 11); caja(cr, -w / 2 + 22, -h / 2 + 22, w - 44, h - 44, 16); vol(cr, c, 7, brillo=False)
def sol(cr, x, y, r, t, expr="chulo"): rayos(cr, x, y, (255, 244, 160), .28, 18, t * .3, r * .9); halo(cr, x, y, r * 2.2, (255, 220, 120), .6); elipse(cr, x, y, r, r); vol(cr, (255, 200, 40), 10); F.ojos(cr, x, y - r * .1, r * .22, expr, (0, .4), t, (255, 200, 40)); boca(cr, x, y + r * .38, r * .22, expr, t)
def nadando(cr, x, y, e, t, expr, mira=(0, 0), r=1.1, **k):
    """El rey buceando. (x, y) = centro del cuerpo."""
    d = dict(pi=(-70, -30 + 40 * math.sin(t * 9)), pd=(50, -30 - 40 * math.sin(t * 9)), mi=(-90, -560), md=(120, -590), sombra_=False); d.update(CAMI); d.update(k)
    with en(cr, x, y, 1, r): rey(cr, 0, 330 * e, e, expr, mira, t, organo=expr, **d)

# =================== ARRANQUE ===================
@esc3
def quince(cr, t, i, u, du):
    if i == 0:
        k = u > du * .46; n = 15 if not k else int(round(lerp(15, 76, ease((u - du * .46) / 1.1))))
        with cam(cr, u, du, 800, 620, 1.04, .08): plano_mar(cr, t, "dia", "susto" if k else "duda", (.9, -.1), x=720, y=900, organo="panico" if k else "normal", md=(180, -390), mi=(-150, -230)); vaso(cr, 720 + 220 * .95 * .8 + 6, 900 - 330 * .8, .34, .5, AGUA, None, t); calendario(cr, 1440, 420 + 8 * math.sin(t * 2), 1.7 + (.25 * math.exp(-4 * max(u - du * .46 - 1.1, 0)) if k and u > du * .46 + 1.1 else 0), n, t, ROJO if k else (40, 150, 210), "DÍAS")
        rot(cr, "AGUA PARA" if not k else "EN EL MAR", u - (0 if not k else du * .46), .25, 800, 130, 96)
    else:
        k = u > du * .52
        if not k:
            with cam(cr, u, du, 960, 560, 1.12, -.09):                         # la cámara se aleja: agua por todas partes
                z = 1 - .55 * ease(u / (du * .52)); cielo(cr, "dia", 420); [ola(cr, 470 + 70 * j, t, "dia", 8 + 3 * j, j, 420) for j in range(3)]; balsa(cr, 960, 760, .9 * z, t, None, True, lambda c: yo(c, t, "agotado", (0, 0), md=(230, -470), mi=(-230, -470))); [ola(cr, 760 + 60 * z + 80 * j, t, "dia", 16, j * 2, 520) for j in range(4)]
            rot(cr, "TODA LA QUE QUIERAS", u, .8, 820, 130, 84)
        else:
            v = u - du * .52
            with cam(cr, v, du * .48, 1000, 620, 1.05, .08):
                cielo(cr, "dia", 560); ola(cr, 640, t, "dia", 12); vaso(cr, 1260, 1010, 2.3, .82, (40, 170, 190), "picaro", t, (-.8, 0)); [grano(cr, 1160 + 95 * j, 900 - 60 * (j % 2) + 10 * math.sin(t * 3 + j), .6, t + j) for j in range(3)]; rey(cr, 560, 1060, 1.05, "duda" if v < 1.4 else "asco", (.9, 0), t, organo="susto", sombra_=False, md=(220, -400), **CAMI)
                ola(cr, 1010, t, "dia", 14, 3)
            rot(cr, "+ SED", v, 1.1, 820, 140, 130)
@esc3
def cinco(cr, t, i, u, du):
    L = (("FRÍO", (120, 210, 255)), ("SED", (255, 200, 60)), ("HAMBRE", (255, 130, 90)), ("TU CABEZA", (255, 150, 200)), ("¿...?", (150, 130, 220)))
    with cam(cr, u, du, 960, 600, 1.03, .05):
        cielo(cr, "temporal" if i == 0 else "ocaso", 560); ola(cr, 640, t, "temporal" if i == 0 else "ocaso", 16)
        for j, (s, c) in enumerate(L):
            k = 1 if i else r_(u, .5 + .35 * j); on = i == 1 and u > (.0, .7, 1.4, 2.2, 3.6)[j]; X = 260 + 350 * j; y = (640 if i else 500) + 10 * math.sin(t * 2 + j) - (50 if on else 0)
            if k <= 0: continue
            with en(cr, X, y, rebote(k)):
                caja(cr, -145, -250, 290, 460, 30); vol(cr, c if on or i == 0 else osc(c, .45), 12)
                if i == 0: texto(cr, str(j + 1), 0, -20, 230, "cuerpo", BLANCO, fondo=.06)
                else:
                    if j == 0: [linea(cr, [(-80 * math.cos(a), -70 - 80 * math.sin(a)), (80 * math.cos(a), -70 + 80 * math.sin(a))], 17, BLANCO) for a in (0, 1.05, 2.1)]; F.ojos(cr, 0, -70, 28, "picaro", (0, .3), t, c)
                    elif j == 1: vaso(cr, 0, 60, .85, .12, AGUA, "agotado", t)
                    elif j == 2: estomago(cr, -10, -60, .6, t, "enfado")
                    elif j == 3: cerebro(cr, 0, -70, .74, t, "panico")
                    else: palmera(cr, 0, 70, .42); F.ojos(cr, 0, 6, 24, "picaro", (0, 0), t)
                    texto(cr, s, 0, 150, 62, "cuerpo", BLANCO, maxw=250, fondo=.06)
        ola(cr, 930, t, "temporal" if i == 0 else "ocaso", 22, 2)
        if i == 0: yo(cr, t, "susto", (.6 * math.sin(t * 2), -.4), 960, 1330, .85, mi=(-190, -470), md=(190, -470)); ola(cr, 1010, t, "temporal", 18, 4)
    if i == 0: rot(cr, "POR ORDEN", u, 2.4, 840, 130, 90)
@esc3
def pez(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 1000, 540, 1.04, .1):
            capa(cr, mar_abierto); nadando(cr, 330, 600, .62, t, "duda", (.9, 0), .35, mi=(-160, -300), md=(170, -330)); dorado(cr, lerp(1900, 1130, ease(u / .9)), 580, 1.4, t, "chulo" if u < du * .4 else "picaro" if u < du * .7 else "feliz", 0, -1, (-.5, 0)); burbujas(cr, 330, 330, t); [pececillo(cr, (200 + 260 * j + 60 * t) % 2100 - 80, 930 - 40 * (j % 3), .6, t, ex=1) for j in range(6)]
        for j, (s, a) in enumerate((("TE ALIMENTA", .24), ("TE HUNDE", .46), ("TE SALVA", .74))): rot(cr, s, u if u < du * (.46, .74, 2)[j] else -1, du * a, 840, 135, 100)
    else:
        k = u > du * .72
        with cam(cr, u, du, 960, 600, 1.03, .08):
            if not k: capa(cr, cielo_mar, 500, "ocaso", dx=-10 * u); ola(cr, 590, t, "ocaso", 10); velero(cr, 1240 + 20 * u, 850 + 8 * math.sin(t * 1.4), .92, .03 * math.sin(t * 1.2)); persona(cr, 480, 1140, 1.05, "normal", (.7, -.1), t, pelo=(120, 74, 44), barba=True, ropa=(90, 150, 210), md=(170, -420), sombra_=False); ola(cr, 930, t, "ocaso", 18, 2)
            else: plano_mar(cr, t, "ocaso", "susto", (0, .2), organo="panico", mi=(-170, -330), md=(170, -330))
        rot(cr, "STEVEN CALLAHAN · 1982" if not k else "AHORA ERES TÚ", u - (0 if not k else du * .72), .5 if not k else .15, 820, 130, 80)

# =================== 1 · FRÍO ===================
@esc3
def golpe(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 600, 1.04, .1):
            cielo(cr, "noche", 520, -10 * u); ola(cr, 610, t, "noche", 16); velero(cr, 760 + 26 * u, 850 + 14 * math.sin(t * 1.5), .98, .05 * math.sin(t * 1.2))
            if u > du * .3: [txt(cr, "z", 860 + 60 * j + 26 * u, 520 - 60 * j - 26 * ((t * .7 + j * .3) % 1), 54 + 18 * j) for j in range(3)]
            ola(cr, 890, t, "noche", 22, 2); lluvia(cr, t, 30)
        rot(cr, "4 DE FEBRERO", u, .5, 820, 130, 92)
    else:
        k = clamp((u - .7) / .25); b = math.exp(-3 * max(u - .95, 0)) if u > .95 else 0
        with F.camara(cr, 1.05 + .03 * b * math.sin(t * 60), 960, 540, .012 * b * math.sin(t * 50)):
            capa(cr, mar_abierto, .15); ballena(cr, lerp(620, 700, k) - 60 * ease((u - 1.4) / 3), 720 - 40 * k, .92, t, "duda" if u < 1 else "susto")
            with en(cr, 1160, 330 - 50 * b, 1.15, .05 * math.sin(t * 1.3) - .12 * b): cr.move_to(-560, -150); cr.line_to(520, -150); cr.curve_to(500, 40, 300, 150, 80, 150); cr.line_to(-80, 150); cr.curve_to(-380, 130, -520, 20, -560, -150); cr.close_path(); vol(cr, (40, 110, 200), 13); poli(cr, [(-60, 146), (80, 146), (50, 300), (-60, 300)]); vol(cr, (30, 80, 160), 11); (grietas(cr, -250, 40, 150, 9, 3), burbujas(cr, -250, 60, t, 9, 1.0)) if u > .95 else None
            cr.rectangle(-W, -H, 3 * W, H + 130); plano(cr, (150, 220, 250), 0, .5); F.oleaje(cr, 150, t, (110, 210, 240), 12, 0, 400, .25)
        if .95 < u < 2.3: txt(cr, "¡PUM!", 700, 330, 190, AMARILLO, -.12, r_(u, .95, .2))
        rot(cr, "¿UNA BALLENA?", u, 2.6, 1180, 900, 92)
@esc3
def bucea(cr, t, i, u, du):
    if i == 0:
        k = u > du * .5
        if not k:
            q = ease(u / (du * .45))
            with cam(cr, u, du * .5, 900, 560, 1.05, .08, .05 * math.sin(t * 1.4)):
                capa(cr, camarote); [caja(cr, a + 20 * math.sin(t * 2 + a), lerp(1100, 660, q) - 30 + 8 * math.sin(t * 4 + a), 90, 60, 10) or vol(cr, c, 8) for a, c in ((260, (255, 190, 60)), (1380, (240, 90, 90)), (1600, (90, 200, 160)))]; rey(cr, 880, 1000, 1.0, "panico", (0, .8), t, organo="panico", mi=(-200, -470), md=(200, -480), **CAMI); F.oleaje(cr, lerp(1060, 720, q), t * 1.8, (40, 150, 200), 16, 0, 340, .82)
            rot(cr, "SEGUNDOS", u, .4, 820, 130, 110)
        else:
            v = u - du * .5; q = clamp(v / .9); X = lerp(420, 1220, q); Y = lerp(640, 800, q) - 330 * math.sin(math.pi * q)
            with cam(cr, v, du * .5, 1000, 600, 1.03, .07):
                cielo(cr, "temporal", 500); ola(cr, 590, t, "temporal", 20); velero(cr, 360, 830 + 14 * v, .95, -.34 + .02 * math.sin(t), False); ola(cr, 760, t, "temporal", 26, 2)
                if q < 1: balsa(cr, 1300, 900, .85, t); rey(cr, X, Y + 260, .72, "panico", (.6, .4), t, sombra_=False, mi=(-190, -500), md=(200, -500), pi=(-120, -60), pd=(90, -110), **CAMI)
                else: balsa(cr, 1300, 900 + 20 * math.exp(-4 * (v - .9)), .85, t, None, True, lambda c: yo(c, t, "susto", (-.7, 0), organo="panico", mi=(-60, -300), md=(60, -290)))
                ola(cr, 960, t, "temporal", 28, 4); lluvia(cr, t, 60)
            rot(cr, "EN CAMISETA", v, 1.4, 820, 130, 100)
    elif i == 1:
        with cam(cr, u, du, 900, 560, 1.04, .1):
            capa(cr, mar_abierto, .2); velero(cr, 1330, 760 + 14 * u, 1.05, .5, False); burbujas(cr, 1200, 560, t, 9, 1.2); nadando(cr, lerp(330, 760, ease(u / du)), lerp(300, 470, ease(u / du)), .8, t, "enfado", (.6, 0), 1.45, mi=(-200, -430), md=(190, -470)); burbujas(cr, 700, 330, t + .5, 6)
        rot(cr, "¿¡VUELVES!?", u, .5, 760, 140, 110)
    else:
        k = u > du * .62
        with cam(cr, u, du, 960, 600, 1.03, .06):
            plano_mar(cr, t, "noche", "chulo" if k else "agotado", (.6, 0), x=600, e=.88, y=900, md=(200, -420), mi=(-150, -250), gd="agarra", detras=lambda c: rayos(c, 1330, 620, AMARILLO, .22, 16, t * .3, 100) if k else None)
            if not k:
                for j, a in enumerate((.1, 1.0, 1.9)):
                    q = r_(u, a); X = 1150 + 270 * j; y = 560 + 12 * math.sin(t * 2 + j)
                    if q > 0:
                        with en(cr, X, y, rebote(q)):
                            elipse(cr, 0, 0, 140, 140); vol(cr, (255, 240, 200), 10)
                            if j == 0: caja(cr, -92, -46, 184, 92, 46); vol(cr, (110, 90, 210), 9); [linea(cr, [(-50 + 34 * z, -42), (-50 + 34 * z, 42)], 6, osc((110, 90, 210), .4)) for z in range(4)]
                            elif j == 1: arpon(cr, -6, 0, .36, -.6)
                            else: bolsa(cr, 0, 70, .7, t)
            else: bolsa(cr, 1330, 830, 2.1, t, "chulo"); ola(cr, 1000, t, "noche", 16, 3)
        rot(cr, "SACO, ARPÓN, BOLSA" if not k else "VALE MÁS QUE EL BARCO", u - (0 if not k else du * .62), .3, 820, 130, 80)
def camarote(cr):
    grad(cr, 0, H, (120, 66, 50), (196, 116, 66), (170, 96, 60)); [linea(cr, [(-200, 60 + 120 * j), (W + 200, 60 + 120 * j)], 7, osc((196, 116, 66), .45), .8) for j in range(9)]
    for x in (420, 1480): elipse(cr, x, 330, 130, 130); vol(cr, (250, 200, 70), 12); elipse(cr, x, 330, 96, 96); vol(cr, (24, 40, 120), 8); suave(cr, [(x - 92, 350), (x - 40, 330), (x + 30, 356), (x + 92, 336), (x + 60, 410), (x - 60, 410)]); plano(cr, (40, 120, 190))
    caja(cr, 720, 170, 480, 300, 14); vol(cr, (240, 214, 160), 10); poli(cr, [(740, 400), (860, 300), (1000, 340), (1180, 220)], False); col(cr, ROJO); cr.set_line_width(10); cr.stroke(); caja(cr, -80, 700, 620, 400, 20); vol(cr, (60, 130, 190), 11); caja(cr, 1330, 720, 700, 400, 20); vol(cr, (150, 84, 50), 11); halo(cr, 960, 90, 420, (255, 226, 150), .7); caja(cr, 900, -30, 120, 110, 20); vol(cr, AMARILLO, 9)
def bolsa(cr, x, y, e, t, expr=None):
    with en(cr, x, y, e, .04 * math.sin(t * 2)): suave(cr, [(-90, -110), (-70, -130), (70, -130), (90, -110), (104, 0), (0, 16), (-104, 0)]); vol(cr, (255, 206, 40), 9); caja(cr, -84, -148, 168, 36, 16); vol(cr, ROJO, 7); cr.new_path(); cr.arc(0, -146, 40, math.pi, 0); col(cr, INK); cr.set_line_width(12); cr.stroke(); (F.ojos(cr, 0, -66, 22, expr, (-.6, 0), t, (255, 206, 40)), boca(cr, 0, -24, 18, expr, t)) if expr else texto(cr, "SOS", 0, -60, 52, "cuerpo", ROJO, borde=0, fondo=0)
@esc3
def cabo_(cr, t, i, u, du):
    k = u > du * .6
    with cam(cr, u, du, 960, 600, 1.04, .06):
        if not k:
            s = ease((u - .8) / (du * .5)); x0 = 1500 + 420 * s
            def det(c): velero(c, x0, 740 - 60 * s, .7 - .25 * s, -.3, False); linea(c, [(900, 800), (1130, 860 if s <= 0 else 940), (1130 + 60 * s if s > 0 else x0 - 220, 790 + 170 * s)], 16, INK, 1, True); linea(c, [(900, 800), (1130, 860 if s <= 0 else 940), (1130 + 60 * s if s > 0 else x0 - 220, 790 + 170 * s)], 8, (240, 210, 140), 1, True)
            plano_mar(cr, t, "temporal", "susto", (.9, 0), x=600, e=.85, amp=26, detras=det, md=(230, -440), organo="panico"); lluvia(cr, t, 40)
        else: v = u - du * .6; cielo(cr, "alba", 460); ola(cr, 540, t, "alba", 10); ola(cr, 640, t, "alba", 12, 2); balsa(cr, 960, 800, .42, t, None, True, lambda c: yo(c, t, "agotado", (0, 0))); ola(cr, 826, t, "alba", 14, 4); ola(cr, 930, t, "alba", 18, 1)
    rot(cr, "ADIÓS, BARCO" if not k else "TIERRA: A 700 KM", u - (0 if not k else du * .6), .6 if not k else .3, 820, 130, 92)
@esc3
def tiritar(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 580, 1.04, .06):
            capa(cr, dentro_cuerpo, (60, 120, 220)); rey(cr, 960, 1010, 1.0, "susto", (0, .4), t, organo="agotado", mi=(-120, -300), md=(120, -300), sombra_=False, **CAMI)
            for q, c, n, s in ((-1, (190, 236, 255), 3, "AIRE"), (1, (40, 130, 230), 13, "AGUA")):
                panel(cr, 960 + q * 620, 560, 460, 620, c, 0); txt(cr, s, 960 + q * 620, 320, 92)
                for j in range(n): p = (t * (.35 if q < 0 else .8) + j / n) % 1; X = 960 + q * (440 + 330 * p); Y = 470 + 330 * ((j * .37) % 1); halo(cr, X, Y, 60, (255, 170, 60), .6); suave(cr, [(X - 22, Y + 24), (X - 26, Y - 6), (X, Y - 44), (X + 26, Y - 6), (X + 22, Y + 24)]); vol(cr, (255, 120, 40), 6)
        rot(cr, "×4 O ×5", u, 1.4, 960, 140, 120)
    elif i == 1:
        k = u > du * .5; j = 7 * math.sin(t * 46)
        with cam(cr, u, du, 960, 600, 1.05, .07):
            if not k: plano_mar(cr, t, "noche", "agotado", (0, 0), lx=j, mi=(40, -330 + j), md=(-40, -300 - j), codos=(-1, 1), organo="susto"); [F.tiembla(cr, 960, 620, 330, -.4 + b, .4 + b, 2) for b in (0, math.pi)]
            else:
                capa(cr, dentro_cuerpo, (240, 110, 80))
                for a, X in ((0, 640), (1, 1240)): q = 26 * math.sin(t * 34 + a); suave(cr, [(X - 230, 560), (X - 120, 420 + q), (X, 380 - q), (X + 120, 420 + q), (X + 230, 560), (X + 120, 700 - q), (X, 740 + q), (X - 120, 700 - q)]); vol(cr, (230, 60, 80), 12); [linea(cr, [(X - 170, 520 + 40 * z), (X, 500 + 46 * z), (X + 170, 520 + 40 * z)], 7, (255, 170, 160), .8, True) for z in range(3)]; F.ojos(cr, X, 520, 30, "enfado", (0, 0), t, (230, 60, 80)); boca(cr, X, 610, 28, "dientes")
                fruta(cr, 2, 960, 900 - 40 * ((t * .7) % 1), 1.1 * (1 - .8 * ((t * .7) % 1)), t); [calorcito(cr, 960 + q, 330, t) for q in (-120, 0, 120)]
        rot(cr, "CALEFACCIÓN" if not k else "GASTA COMIDA", u - (0 if not k else du * .5), .4, 840, 130, 100)
    else:
        k = u > du * .45
        with cam(cr, u, du, 960, 640, 1.05, .1):
            if not k:
                def saco(c): caja(c, -120, -330, 240, 380, 90); vol(c, (110, 90, 210), 11); [linea(c, [(-112, -240 + 70 * z), (112, -240 + 70 * z)], 7, osc((110, 90, 210), .4)) for z in range(4)]
                cielo(cr, "noche", 520); ola(cr, 600, t, "noche", 10); balsa(cr, 960, 890, 1.0, t, None, True, lambda c: (yo(c, t, "agotado", (0, 0), 3 * math.sin(t * 40), mi=(-60, -250), md=(60, -250)), saco(c), gotas(c, 0, -560, t, 3, .8))); ola(cr, 955, t, "noche", 16, 3)
            else: v = u - du * .45; plano_mar(cr, t, "alba", "agotado" if v < 1.2 else "susto", (.2, .9) if v > 1.2 else (0, 0), md=(60, -400), organo="agotado")
        rot(cr, "SED", u, du * .74, 840, 140, 150)
def calorcito(cr, x, y, t): [linea(cr, [(x, y), (x + 14 * math.sin(t * 6 + x), y - 40), (x - 14 * math.sin(t * 6 + x), y - 84), (x, y - 120)], w, c, 1, True) for w, c in ((17, INK), (9, (255, 200, 80)))]

# =================== 2 · SED ===================
@esc3
def vaso_(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 1000, 620, 1.04, .1): plano_mar(cr, t, "dia", "duda", (.9, .1), x=600, e=.9, mi=(-150, -260), md=(190, -350), detras=lambda c: sol(c, 1560, 230, 100, t)); caja(cr, 1130, 860, 420, 46, 14); vol(cr, (190, 116, 60), 10); vaso(cr, 1340, 862, 1.5 * rebote(r_(u, .5)), .8, AGUA, "normal", t, (-.8, 0)); ola(cr, 960, t, "dia", 18, 5)
        rot(cr, "1 VASO AL DÍA", u, du * .5, 820, 130, 100)
    else:
        k = u > du * .5
        with cam(cr, u, du, 960, 640, 1.05, .12):
            plano_mar(cr, t, "dia", "agotado" if not k else "duda", (.8, .9), x=780, y=880, organo="agotado", md=(270, -210 + 40 * k), ad=1.2, incl=.16); vaso(cr, 1290, 1000, .9, .8, (40, 170, 190), "picaro", t, (-.8, -.5)); [gotas(cr, 1300, 640, t + z, 3, 1.1) for z in (0, .4)] if k else None
            ola(cr, 1000, t, "dia", 16, 5, a=.75)
        rot(cr, "¿UN TRAGO?", u, .7, 820, 130, 120)
@esc3
def rinon_(cr, t, i, u, du):
    with cam(cr, u, du, 960, 560, 1.04, .08):
        capa(cr, dentro_cuerpo, (236, 110, 90) if i == 0 else (240, 150, 60))
        if i == 0:
            n = int(clamp((u - .8) / (du * .55)) * 35); [rinon(cr, 960 + q * 560, 560, 1.15, t, "normal" if n < 18 else "susto", q, (-q * .8, -.2)) for q in (-1, 1)]; g = np.random.default_rng(3)
            for z in range(n): f = (u - .8 - z * du * .55 / 35); y0 = 850 - 62 * (z // 7) + 6 * math.sin(z); grano(cr, 960 + (z % 7 - 3) * 74 + 20 * (z // 7 % 2), lerp(-100, y0, clamp(f / .45) ** 2), .72, t + z, "picaro", .3 * math.sin(z))
        else:
            q = ease((u - .5) / 1.5); X = 1240; caja(cr, X - 190, 230, 380, 660, 60); vol(cr, (240, 250, 255), 13); cr.save(); caja(cr, X - 160, 260, 320, 600, 44); cr.clip(); yy = lerp(860, 520, q); suave(cr, [(X - 260, 940), (X - 260, yy)] + [(X - 200 + z * 80, yy + 10 * math.sin(t * 4 + z)) for z in range(6)] + [(X + 260, yy), (X + 260, 940)]); vol(cr, (255, 214, 60), 7); cr.restore()
            linea(cr, [(X - 230, 520), (X + 230, 520)], 22); linea(cr, [(X - 230, 520), (X + 230, 520)], 12, ROJO); txt(cr, "TOPE", X, 440, 84, ROJO, 0, r_(u, 1.6)); rinon(cr, 560, 520, 1.5, t, "enfado" if u < 2 else "agotado", -1, (.8, 0)); gotas(cr, 480, 330, t, 3, 1.2)
            if u > 2.2: [grano(cr, X + 330 + 90 * (z % 2), 860 - 90 * (z // 2), .8, t + z, "chulo") for z in range(5)]
    rot(cr, "35 G DE SAL" if i == 0 else "MÁXIMO: 20 G", u, 1.6, 840, 135, 104)
@esc3
def cuenta(cr, t, i, u, du):
    if i == 0:
        a, b = ease((u - .6) / .7), clamp((u - du * .5) / 1.6)
        with cam(cr, u, du, 960, 620, 1.03, .06):
            capa(cr, laboratorio, S); caja(cr, 380, 850, 1320, 60, 16); vol(cr, (190, 116, 60), 11); vaso(cr, 660, 852, 1.45, .92 * a, (40, 170, 190), "picaro" if a > .9 else None, t, (.6, 0)); txt(cr, "ENTRA", 660, 960, 76)
            flecha(cr, 850, 620, 1060, 620, 0, 56, AMARILLO, r_(u, du * .42)); vaso(cr, 1230, 852, 1.45, .92 * clamp(b * 1.75), ORO, "susto" if b > .6 else None, t); vaso(cr, 1540, 852, 1.45, .92 * clamp(b * 1.75 - 1), ORO, "susto" if b > .95 else None, t); txt(cr, "SALE", 1385, 960, 76, ORO); rey(cr, 230, 1010, .84, "duda" if b < .6 else "susto", (.9, -.1), t, **CAMI)
        rot(cr, "CASI 2 VASOS", u, du * .72, 840, 130, 110)
    else:
        k = ease(u / du)
        with cam(cr, u, du, 960, 580, 1.04, .08):
            capa(cr, dentro_cuerpo, (240, 130, 90)); rey(cr, 500, 1010, 1.0, "agotado" if u > 1.2 else "duda", (.8, .2), t, organo="agotado", mi=(-150, -250), md=(150, -260), ancho=1 if False else 1, **CAMI) if False else rey(cr, 500, 1010, 1.0, "agotado" if u > 1.2 else "duda", (.8, .2), t, organo="agotado", mi=(-150, -250), md=(150, -260), **CAMI)
            for j in range(7): X = 680 + (u * 170 + j * 190) % 1330; gota(cr, X, 900 - 26 * abs(math.sin(t * 6 + j)), .95, t + j, "chulo", AGUA, (.8, 0), True)
            for j, (s, a) in enumerate((("SANGRE", .36), ("MÚSCULO", .55), ("CEREBRO", .74))):
                q = r_(u, du * a)
                if q > 0:
                    X = 920 + 330 * j; Y = 470 + 12 * math.sin(t * 2 + j)
                    if j == 0: corazon(cr, X, Y - 10, 1.7 * rebote(q), "agotado", t)
                    elif j == 1:
                        with en(cr, X, Y, .5 * rebote(q)): suave(cr, [(-230, 0), (-120, -140), (0, -180), (120, -140), (230, 0), (120, 140), (0, 180), (-120, 140)]); vol(cr, (230, 60, 80), 16); F.ojos(cr, 0, -30, 50, "agotado", (0, 0), t, (230, 60, 80)); boca(cr, 0, 70, 44, "agotado")
                    else: cerebro(cr, X, Y, .8 * rebote(q), t, "agotado")
                    txt(cr, s, X, Y + 170, 62, BLANCO, 0, q)
        rot(cr, "DE TI", u, 1.3, 840, 135, 130)
@esc3
def botes(cr, t, i, u, du):
    def grupo(cr, X, malos, k):
        panel(cr, X, 590, 640, 640, (40, 90, 170))
        for z in range(100): m = z < malos * k; x, y = X - 256 + 57 * (z % 10), 332 + 57 * (z // 10); elipse(cr, x, y, 23, 23); vol(cr, (96, 96, 140) if m else (255, 206, 80), 5); [(elipse(cr, x + q, y - 4, 3.4, 4.5), plano(cr, INK)) for q in (-8, 8)]; linea(cr, [(x - 8, y + 10), (x, y + (6 if m else 14)), (x + 8, y + 10)], 4, INK, 1, True)
    if i == 0:
        a, b = clamp((u - du * .34) / 1.3), clamp((u - du * .82) / .4)
        with cam(cr, u, du, 960, 600, 1.02, .04):
            capa(cr, cielo_mar, 420, "dia", blur=3); ola(cr, 500, t, "dia", 14)
            if u < du * .3:
                for z in range(9): X = 200 + 380 * (z % 5) - 60 * (z // 5) + 60 * (z // 5) * 4; balsa(cr, X, 660 + 230 * (z // 5), .34, t + z, None, True, lambda c: persona(c, 0, 40, .8, ("agotado", "duda", "normal")[z % 3], (0, 0), t + z, ropa=((240, 90, 90), (90, 180, 230), (250, 200, 70))[z % 3], sombra_=False)); ola(cr, 690 + 230 * (z // 5), t, "dia", 10, z) if z in (4, 8) else None
            else: grupo(cr, 520, 39, a); grupo(cr, 1400, 3, b); txt(cr, "BEBIERON MAR", 520, 955, 62); txt(cr, "NO BEBIERON", 1400, 955, 62)
        if u < du * .3: rot(cr, "163 VIAJES", u, .5, 840, 130, 110)
        else: txt(cr, "39 %", 520, 200, 150, ROJO, -.04, a); txt(cr, "3 %", 1400, 200, 150, (120, 230, 130), .03, b)
    else:
        with cam(cr, u, du, 960, 600, 1.03, .07):
            capa(cr, laboratorio, S); q = .1 * math.sin(t * 1.1) + .16 * ease((u - du * .45) / 1.2)
            with en(cr, 1160, 960): caja(cr, -26, -560, 52, 560, 14); vol(cr, AMARILLO, 10); caja(cr, -160, -30, 320, 44, 18); vol(cr, AMARILLO, 10)
            with en(cr, 1160, 410, 1, -q): linea(cr, [(-360, 0), (360, 0)], 38); linea(cr, [(-360, 0), (360, 0)], 22, AMARILLO)
            for sg, s in ((-1, 0), (1, 1)):
                X = 1160 + sg * 360 * math.cos(q); Y = 410 - sg * 360 * math.sin(q); [linea(cr, [(X, Y), (X + z, Y + 210)], 8) for z in (-120, 120)]; suave(cr, [(X - 150, Y + 205), (X + 150, Y + 205), (X + 90, Y + 270), (X - 90, Y + 270)]); vol(cr, AMARILLO, 9)
                if s == 0: grano(cr, X, Y + 158, 1.0, t, "chulo"); grano(cr, X - 84, Y + 168, .75, t); grano(cr, X + 84, Y + 168, .75, t)
                else: txt(cr, "?", X, Y + 130, 150, (150, 120, 240))
            rey(cr, 400, 1000, .95, "duda", (.8, -.4), t, mi=(-150, -260), md=(60, -430), gd="puño", **CAMI)
        rot(cr, "OJO CON EL DATO", u, .4, 760, 130, 90)
@esc3
def bombard(cr, t, i, u, du):
    def goma(c, vela=True):
        if vela: tubo(c, [(0, -60), (0, -330), (0, -560)], 18, (190, 116, 60), 6); poli(c, [(16, -540), (16, -150), (330, -170)]); vol(c, (255, 206, 90), 10)
    def flota(c): caja(c, -400, -100, 800, 130, 64); vol(c, (90, 100, 130), 12); linea(c, [(-340, -74), (330, -74)], 9, (200, 210, 240), .8)
    if i < 2:
        k = i == 1 and u > du * .42
        with cam(cr, u, du, 960, 600, 1.03, .07):
            cielo(cr, "ocaso" if i else "dia", 520, -12 * u); m = "ocaso" if i else "dia"; ola(cr, 600, t, m, 12)
            with en(cr, 720 if i == 0 else 560, 900 + 10 * math.sin(t * 1.5), 1.05, .03 * math.sin(t * 1.3)): goma(cr); cr.save(); cr.rectangle(-900, -1400, 1800, 1370); cr.clip(); persona(cr, -150, 50, .9, "chulo" if i == 0 else "agotado", (.6, 0), t, pelo=(60, 40, 40), barba=True, gorro="boina", cg=(40, 50, 120), ropa=(240, 240, 250), md=(115, -300), gd="agarra", sombra_=False, ancho=1.1 if i == 0 else .82); vaso(cr, -34, -226, .34, .35, (40, 170, 190), None, t); cr.restore(); flota(cr)
            if i == 0: calendario(cr, 1440, 400, 1.35, 1952, t, (40, 110, 200), "AÑO")
            if k:
                with en(cr, 1380, 930 + 9 * math.sin(t * 1.6 + 1), 1, .02 * math.sin(t * 1.5)): persona(cr, 0, 40, .92, "enfado", (-.8, 0), t, pelo=(210, 170, 90), gafas=True, ropa=(60, 150, 130), mi=(-190, -420), gi="señala", md=(120, -260), sombra_=False); cr.move_to(-420, -90); cr.curve_to(-200, -60, 200, -60, 420, -90); cr.curve_to(300, 40, 200, 60, 0, 60); cr.curve_to(-200, 60, -300, 40, -420, -90); cr.close_path(); vol(cr, (240, 80, 80), 12)
                bocadillo(cr, "¡TE DIERON AGUA!", 1290, 270, 74, r_(u, du * .6), (60, 130))
            ola(cr, 950, t, m, 18, 3)
        rot(cr, "ALAIN BOMBARD" if i == 0 else "−25 KILOS" if not k else "HANNES LINDEMANN", u - (du * .42 if k else 0), .4, 780, 130, 88)
    else:
        with cam(cr, u, du, 960, 580, 1.05, .1): capa(cr, juzgado, S); [rinon(cr, 960 + q * 270, 520, 1.25, t, "chulo", q, (0, 0)) for q in (-1, 1)]; caja(cr, 420, 760, 1080, 330, 20); vol(cr, (150, 84, 50), 13); caja(cr, 380, 730, 1160, 56, 18); vol(cr, (190, 116, 60), 11); rey(cr, 200, 1010, .74, "feliz", (.8, -.2), t, **CAMI)
        rot(cr, "CASO CERRADO", u, .5, 840, 130, 100)

# =================== EL DESTILADOR ===================
@esc3
def globo(cr, t, i, u, du):
    if i == 0:
        k = ease((u - 1.5) / 1.6)
        with cam(cr, u, du, 1000, 620, 1.04, .08): plano_mar(cr, t, "dia", "agotado" if u < 1.6 else "susto", (.9, 0), x=580, e=.9, md=(200, -340)); destilador(cr, 1360, 860, 1.12, t, .15 + .85 * k, .05); ola(cr, 990, t, "dia", 18, 5, a=.8)
        rot(cr, "DESTILADOR SOLAR", u, du * .55, 820, 130, 88)
    else:
        with cam(cr, u, du, 960, 560, 1.03, .1):
            cielo(cr, "dia", 640); ola(cr, 720, t, "dia", 10); sol(cr, 330, 250, 130, t, "feliz"); destilador(cr, 1030, 790, 1.35, t, 1, .1 + .5 * u / du)
            for j in range(5): p = (t * .5 + j / 5) % 1; gota(cr, 1030 - 120 + 60 * j, lerp(600, 180, p), .32, t + j, "feliz", (200, 240, 255)) if u > .4 else None
            if u > du * .24: [grano(cr, 1030 + 104 * (z - 1.5), 716, .8, t + z, "enfado") for z in range(4)]
            nube(cr, 1560, 330, 1.3, BLANCO) if u > du * .68 else None; (F.ojos(cr, 1560, 310, 30, "feliz", (0, 0), t), boca(cr, 1560, 356, 24, "feliz", t)) if u > du * .68 else None; ola(cr, 1000, t, "dia", 16, 3)
        rot(cr, "LA SAL SE QUEDA" if u < du * .68 else "NUBE DE BOLSILLO", u - (0 if u < du * .68 else du * .68), du * .24 if u < du * .68 else .3, 820, 130, 88)
@esc3
def dulce(cr, t, i, u, du):
    if i == 0:
        k = u > du * .7
        with cam(cr, u, du, 940, 600, 1.05, .08):
            plano_mar(cr, t, "ocaso" if not k else "dia", "feliz" if k else "asco" if u < du * .3 or u > du * .5 else "enfado", (.7, 0), x=660, e=.95, organo="feliz" if k else "asco", mi=(-190, -470) if k else (-150, -260), md=(190, -470) if k else (110, -400), detras=lambda c: rayos(c, 1430, 700, AMARILLO, .22, 14, t * .3, 100) if k else None); destilador(cr, 1430, 850, .95, t, 1, .5, sal=not k); ola(cr, 990, t, "dia" if k else "ocaso", 16, 5, a=.8); gotas(cr, 660, 330, t, 5, 1.6) if not k and u < du * .3 else None
        rot(cr, "SALADA" if not k else "¡DULCE!", u - (0 if not k else du * .7), .3, 820, 130, 130)
    elif i == 1:
        with cam(cr, u, du, 960, 620, 1.04, .08):
            plano_mar(cr, t, "dia", "normal" if u < 2.4 else "agotado", (.8, .2), x=560, e=.9, md=(190, -360))
            with en(cr, 1330, 900, 1.6): caja(cr, -80, -330, 160, 330, 40); col(cr, (226, 244, 255), .6); cr.fill(); cr.save(); caja(cr, -80, -330, 160, 330, 40); cr.clip(); q = 165 * ease(u / 1.6); cr.rectangle(-90, -q, 180, q + 20); vol(cr, AGUA, 6); cr.restore(); caja(cr, -80, -330, 160, 330, 40); col(cr, INK); cr.set_line_width(11); cr.stroke(); caja(cr, -50, -380, 100, 56, 12); vol(cr, (40, 110, 220), 8); [linea(cr, [(50, -66 * z), (78, -66 * z)], 7) for z in range(1, 5)]; F.ojos(cr, 0, -96, 22, "chulo", (-.6, 0), t, AGUA); boca(cr, 0, -48, 17, "chulo")
            ola(cr, 985, t, "dia", 16, 5, a=.7)
        rot(cr, "½ LITRO AL DÍA", u, .5, 820, 130, 100)
    else:
        with cam(cr, u, du, 960, 600, 1.06, .14):
            capa(cr, dentro_cuerpo, (240, 130, 70)); j = 9 * math.sin(t * 24) * (u > .8); estomago(cr, 940 + j, 600, 1.75, t, "enfado" if u > .8 else "normal", (0, -.3)); gota(cr, 420, 760, 1.4, t, "feliz", AGUA, (.8, 0)); [F.tiembla(cr, 960, 600, 420, -.4 + b, .4 + b, 3) for b in (0, math.pi)] if u > .8 else None
        if u > .8: txt(cr, "¡GRRRR!", 1480, 300, 150, AMARILLO, .1, r_(u, .8))

# =================== 3 · HAMBRE ===================
@esc3
def hambre(cr, t, i, u, du):
    if i == 0:
        k = u > du * .3; n = 1 + int(12 * clamp((u - du * .3) / 1.6)) if k else 1
        with cam(cr, u, du, 960, 600, 1.03, .06):
            plano_mar(cr, t, "ocaso", "agotado", (.8, 0), x=580, e=.92, mi=(40, -240), md=(-40, -230), codos=(-1, 1), organo="agotado"); calendario(cr, 1240, 370, 1.25, n, t)
            q = r_(u, du * .62)
            if q > 0:
                with en(cr, 1500, 800, rebote(q)): caja(cr, -200, -20, 400, 130, 24); vol(cr, (240, 90, 90), 12); elipse(cr, 0, 44, 50, 50); vol(cr, BLANCO, 7); linea(cr, [(0, 44), (-24, 16)], 9, ROJO); caja(cr, -230, -50, 460, 36, 18); vol(cr, METAL, 9); elipse(cr, -90, -84, 46, 36); vol(cr, (255, 244, 220), 7); elipse(cr, 10, -90, 54, 50); vol(cr, (130, 210, 110), 7); caja(cr, 74, -120, 74, 70, 10); vol(cr, (60, 150, 230), 7)
        rot(cr, "HAMBRE" if u < du * .62 else "1,3 KILOS EN 13 DÍAS", u - (0 if u < du * .62 else du * .62), .3, 820, 130, 110 if u < du * .62 else 84)
    else:
        k = u > du * .42
        with cam(cr, u, du, 960, 580, 1.04, .08):
            capa(cr, dentro_cuerpo, (250, 170, 60) if not k else (220, 60, 90))
            if not k:
                s = 1 - .6 * ease(u / (du * .4))
                for z in range(3): X = 560 + 400 * z; F.fuego(cr, X, 860, 220, 240, t, z); suave(cr, [(X - 150 * s, 640), (X - 120 * s, 640 - 130 * s), (X, 640 - 160 * s), (X + 130 * s, 640 - 120 * s), (X + 150 * s, 640), (X, 640 + 60 * s)]); vol(cr, (255, 232, 130), 11); F.ojos(cr, X, 640 - 70 * s, 26 * s + 6, "susto", (0, .4), t, (255, 232, 130)); boca(cr, X, 640 - 10 * s, 20 * s + 4, "susto", t)
            else:
                v = u - du * .42; s = 1 - .45 * ease(v / (du * .5)); X = 1180
                with en(cr, X, 600): cr.scale(1, s); suave(cr, [(-430, 0), (-230, -210), (0, -260), (230, -210), (430, 0), (230, 210), (0, 260), (-230, 210)]); vol(cr, (230, 60, 80), 14); [linea(cr, [(-330, -60 + 60 * z), (0, -90 + 90 * z), (330, -60 + 60 * z)], 8, (255, 170, 160), .8, True) for z in range(3)]
                F.ojos(cr, X, 570, 40, "panico", (-.8, 0), t, (230, 60, 80)); boca(cr, X, 660, 32, "susto", t); rey(cr, 470, 1010, .95, "duda", (.9, 0), t, organo="enfado", md=(230, -420), gd="agarra", **CAMI); tenedor(cr, 470 + 250, 1010 - 480, .7, t, None, 1.3)
        rot(cr, "GRASA" if not k else "Y MÚSCULO", u - (0 if not k else du * .42), .3, 820, 130, 120)
@esc3
def sombra_(cr, t, i, u, du):
    def fondo_balsa(cr, y, e=1.5):
        with en(cr, 960, y, e, .02 * math.sin(t * 1.3)): caja(cr, -470, -130, 940, 170, 80); vol(cr, osc(GOMA, .1), 12); caja(cr, -400, 10, 800, 44, 20); vol(cr, (60, 60, 100), 8)
    with cam(cr, u, du, 960, 540, 1.04, .1 if i == 0 else -.03):
        capa(cr, mar_abierto)
        if i == 0:
            fondo_balsa(cr, 110); F.oleaje(cr, -40, t, (150, 230, 245), 10, 0, 400, .0)
            for z in range(13): k = r_(u, 1.2 + z * .08); percebe(cr, 380 + 96 * z, 184, .95 * rebote(k), t, z) if k > 0 else None
            for z in range(12): k = ease((u - du * .33 - z * .05) / .8); pececillo(cr, lerp(-200 - 60 * z, 420 + 100 * z, k) + 30 * math.sin(t + z), 420 + 60 * (z % 3), .72, t, ((255, 190, 60), (255, 120, 110), (150, 230, 255))[z % 3]) if k > 0 else None
            for z, (x, y, e) in enumerate(((700, 760, 1.05), (1290, 660, .8), (1440, 900, .7))): k = ease((u - du * .58 - z * .3) / .9); dorado(cr, lerp(2300, x, k), y, e, t + z, ("chulo", "normal", "picaro")[z], 0, -1, (-.4, 0)) if k > 0 else None
        else:
            F.oleaje(cr, 420, t, (60, 180, 225), 12, 0, 460, .0); cr.rectangle(-W, -H, 3 * W, H + 420); plano(cr, (130, 210, 250)); nube(cr, 330, 150, 1.0); nube(cr, 1560, 120, 1.3); suave(cr, [(420, 420), (560, 560), (760, 640), (960, 670), (1160, 640), (1360, 560), (1500, 420)]); vol(cr, (150, 104, 70), 12); balsa(cr, 960, 440, .56, t, None, True, lambda c: yo(c, t, "feliz", (0, 0), mi=(-230, -480), md=(230, -480))); palmera(cr, 620, 420, .6); F.oleaje(cr, 440, t, (30, 150, 220), 12, 2, 460, .55)
            for z in range(9): a = t * .5 + z * TAU / 9; pececillo(cr, 960 + 640 * math.cos(a), 800 + 130 * math.sin(a), .7, t, ((255, 190, 60), (255, 120, 110), (150, 230, 255))[z % 3], -1 if math.sin(a) > 0 else 1)
            dorado(cr, 960, 850, .8, t, "feliz")
    if i == 0: rot(cr, "PERCEBES" if u < du * .33 else "PECECILLOS" if u < du * .58 else "DORADOS", u - (0 if u < du * .33 else du * .33 if u < du * .58 else du * .58), 1.2 if u < du * .33 else .3, 840, 135, 96)
    else: rot(cr, "ERES UNA ISLA", u, .5, 860, 960, 100)
@esc3
def pesca(cr, t, i, u, du):
    a, b = du * .45, du * .72
    with cam(cr, u if u < a else u - a, a if u < a else du - a, 960, 600, 1.05, .1):
        if u < a:
            q = clamp((u - a * .55) / .25)
            capa(cr, mar_abierto); cr.rectangle(-W, -H, 3 * W, H + 300); plano(cr, (130, 210, 250)); balsa(cr, 560, 320, .78, t, None, True, lambda c: yo(c, t, "enfado", (.7, .9), organo="enfado", md=(230, -330), incl=.2)); F.oleaje(cr, 330, t, (30, 150, 220), 12, 2, 460, .5); arpon(cr, lerp(800, 1120, q), lerp(300, 610, q), .95, .75); ballesta(cr, 1330 + 30 * q, 740 + 20 * q, 1.35, t, "susto" if q > .1 else "chulo", .1, -1); burbujas(cr, 1250, 660, t, 7) if q else None
        else: plano_mar(cr, t, "ocaso", "agotado" if u < b else "agotado", (.5, .8), x=860, y=900, e=1.08, organo="feliz", md=(120, -330), mi=(40, -300)); ballesta(cr, 960, 660, .82, t, "agotado", -.1); [gota(cr, 860 + sg * 34 + 10, 470 + 260 * ((t * .8 + z * .5) % 1), .2, t, "feliz") for sg in (-1, 1) for z in range(2)] if u > b else None
    rot(cr, "DÍA 13", u, .3, 840, 130, 130) if u < a else None
@esc3
def trampa(cr, t, i, u, du):
    if i == 0:
        k = u > du * .52
        with cam(cr, u, du, 960, 580, 1.04, .07):
            capa(cr, dentro_cuerpo, (240, 130, 90) if not k else (250, 170, 70))
            if not k: q = clamp(u / 1.0); estomago(cr, 1180, 600, 1.6, t, "feliz", (-.6, 0)); ballesta(cr, lerp(200, 1080, ease(u / (du * .45))), 380 + 60 * math.sin(u * 2), .9 * (1 - .5 * ease(u / (du * .45))), t, "susto", .2); [gota(cr, 540 + 130 * z, 800 + 14 * math.sin(t * 4 + z), 1.0 * (1 - ease((u - 1.4 - .4 * z) / .5)) + .02, t + z, "susto", AGUA, (.8, 0)) for z in range(4)]
            else: v = u - du * .52; s = 1 - .32 * ease(v / 1.6); cr.save(); cr.translate(960, 1010); cr.scale(s, 1); rey(cr, 0, 0, 1.0, "agotado", (0, 0), t, organo="agotado", sombra_=False, mi=(-130, -230), md=(130, -230), **CAMI); cr.restore(); [ballesta(cr, 960 + sg * (430 + 90 * z), 880 - 150 * z, .7, t + z, "chulo", 0, -sg) for sg in (-1, 1) for z in range(3)]; vaso(cr, 960, 330 if False else 1010, .01, 0)
        rot(cr, "GASTA AGUA" if not k else "TE SECA", u - (0 if not k else du * .52), 1.2 if not k else .3, 840, 130, 110)
    else:
        with cam(cr, u, du, 960, 600, 1.04, .09): capa(cr, dentro_cuerpo, (90, 110, 220)); estomago(cr, 560, 640, 1.35, t, "enfado" if u < 1.6 else "agotado", (.8, -.2)); gota(cr, 1240, 560, 3.0, t, "chulo", AGUA, (-.7, 0)); poli(cr, [(1130, 330), (1110, 170), (1180, 230), (1240, 140), (1300, 230), (1370, 170), (1350, 330)]); vol(cr, (255, 200, 20), 11)
        rot(cr, "MANDA LA SED", u, .9, 760, 130, 105)
@esc3
def antojo(cr, t, i, u, du):
    if i == 0:
        k = u > du * .58
        with cam(cr, u, du, 960, 600, 1.04, .07):
            plano_mar(cr, t, "noche", "feliz" if not k else "asco", (0, 0) if not k else (.8, .1), x=640, e=.95, mi=(-150, -240), md=(160, -260) if not k else (170, -420), gd="abierta")
            if not k: [(elipse(cr, 830 + 80 * z, 420 - 40 * z, 18 + 9 * z, 16 + 8 * z), vol(cr, BLANCO, 7)) for z in range(3)]; suave(cr, [(1040, 330), (1100, 150), (1330, 110), (1600, 150), (1760, 330), (1700, 520), (1400, 580), (1120, 520)]); vol(cr, BLANCO, 11); [fruta(cr, z, 1190 + 145 * z, 340 + 22 * math.sin(t * 2 + z), 1.0, t) for z in range(4)]; [txt(cr, "z", 700 + 40 * z, 300 - 50 * z, 44 + 14 * z) for z in range(0)]
            else: caja(cr, 1080, 700, 520, 44, 22); vol(cr, BLANCO, 10); [(suave(cr, [(1130 + 150 * z, 690), (1150 + 150 * z, 600), (1230 + 150 * z, 600), (1260 + 150 * z, 690)]), vol(cr, (255, 180, 170), 9), linea(cr, [(1160 + 150 * z, 670), (1230 + 150 * z, 616)], 7, BLANCO)) for z in range(3)]; flecha(cr, 1340, 300, 1340, 560, .1, 50, ROJO, r_(u, du * .64))
        rot(cr, "FRUTA Y PAN" if not k else "¿FILETE? NO", u - (0 if not k else du * .58), .5 if not k else .25, 780, 130, 100)
    else:
        with cam(cr, u, du, 1000, 580, 1.04, .12):
            plano_mar(cr, t, "ocaso", "duda" if u < 1.1 else "feliz", (.9, 0), x=520, e=.92, organo="feliz" if u > 1.1 else "asco", md=(210, -400), gd="agarra"); dorado(cr, 1370, 600, 1.5, t, "susto", 0, -1, (-.8, 0)); flecha(cr, 1330, 230, 1130, 490, .3, 52, AMARILLO, r_(u, .5)); ola(cr, 960, t, "ocaso", 16, 5)
            if u > du * .3:
                with en(cr, 1560, 850, 1.1 * rebote(r_(u, du * .3))): suave(cr, [(-150, 30), (-110, -80), (40, -110), (150, -40), (110, 60), (-40, 80)]); vol(cr, (170, 50, 70), 11); F.ojos(cr, 10, -30, 24, "susto", (-.6, -.3), t, (170, 50, 70)); boca(cr, 10, 24, 20, "susto", t)
        rot(cr, "OJOS E HÍGADO", u, .8, 760, 130, 100)
@esc3
def escorbuto(cr, t, i, u, du):
    if i == 0:
        with cam(cr, u, du, 960, 580, 1.04, .07):
            capa(cr, dentro_cuerpo, (250, 160, 60)); q = r_(u, 1.4)
            caja(cr, 900, 400, 640, 480, 24); vol(cr, (130, 130, 180), 13); [(caja(cr, 960 + 200 * z, 250 + 40 * z, 100, 190, 10), vol(cr, (150, 150, 200), 10)) for z in range(3)]; caja(cr, 960, 560, 520, 220, 16); vol(cr, (250, 250, 255), 9); texto(cr, "FÁBRICA C", 1220, 625, 76, "cuerpo", (90, 90, 140), borde=0, fondo=0, maxw=470); texto(cr, "CERRADA", 1220, 715, 90, "cuerpo", ROJO, borde=0, fondo=0) if q > 0 else None
            rey(cr, 460, 1000, .95, "duda", (.9, 0), t, md=(210, -430), gd="señala", **CAMI)
            if u > du * .62: suave(cr, [(620, 430), (660, 320), (790, 290), (880, 350), (850, 460), (730, 480)]); vol(cr, (170, 50, 70), 11); texto(cr, "C", 755, 385, 120, "cuerpo", AMARILLO, fondo=.06)
        rot(cr, "VITAMINA C", u, .6, 840, 130, 110)
    elif i == 1:
        k = u > du * .62
        with cam(cr, u, du, 960, 600, 1.03, .07):
            if not k:
                capa(cr, cielo_mar, 470, "dia", blur=3); capa(cr, cubierta, 760)
                for z, (x, c) in enumerate(((560, (240, 240, 250)), (960, (220, 90, 80)), (1360, (240, 240, 250)))): persona(cr, x, 990, .92, "agotado", (0, .3), t + z, piel=(196, 214, 140), pelo=((120, 60, 40), (50, 40, 50), (200, 140, 70))[z], gorro=("marinero", None, "marinero")[z], barba=z == 1, ropa=c, md=(130, -330), gd="agarra"); elipse(cr, x + 130 * .92 + 14, 990 - 340 * .92, 48, 48); vol(cr, (224, 176, 110), 8); [(elipse(cr, x + 134 + 18 * a, 677 + 14 * b, 4, 4), plano(cr, INK)) for a in (-1, 0, 1) for b in (-1, 1)]
                barril(cr, 230, 960, 1.1)
            else: plano_mar(cr, t, "dia", "chulo", (.7, 0), x=760, e=1.05, organo="chulo", md=(190, -440), gd="agarra", mi=(-150, -260)); elipse(cr, 960, 480, 46, 46); vol(cr, BLANCO, 9); elipse(cr, 966, 484, 22, 24); plano(cr, INK); elipse(cr, 958, 474, 8, 8); plano(cr, BLANCO); dorado(cr, 1500, 760, .7, t, "enfado", 0, -1, (-.8, 0)); ola(cr, 960, t, "dia", 16, 5)
        rot(cr, "ESCORBUTO" if not k else "TÚ, NO", u - (0 if not k else du * .62), .8 if not k else .3, 820, 130, 110)
    else:
        with cam(cr, u, du, 960, 560, 1.06, .22): plano_mar(cr, t, "ocaso", "feliz" if u < du * .5 else "susto", (0, 0) if u < du * .5 else (-.8, .8), e=1.05, organo="feliz", mi=(-230, -330), md=(130, -250)); [(elipse(cr, x, y, 17, 13), vol(cr, (255, 70, 80), 6)) for x, y in ((836, 610), (806, 650), (862, 655), (1078, 590), (1092, 650))] if u > du * .5 else None

# =================== 4 · PIEL Y CABEZA ===================
@esc3
def piel(cr, t, i, u, du):
    if i == 0:
        k = u > du * .32
        with cam(cr, u, du, 960, 600, 1.03, .08):
            if not k: plano_mar(cr, t, "dia", "agotado", (.3, .7), x=640, e=.95, mi=(-150, -330), md=(150, -330)); calendario(cr, 1370, 420, 1.6, 1 + int(29 * clamp(u / 1.2)), t)
            else:
                v = u - du * .32; w = ease(v / 2); cielo(cr, "dia", 200); cr.rectangle(-W, 210, 3 * W, 2 * H); plano(cr, (40, 160, 220)); F.oleaje(cr, 230, t, (70, 190, 235), 12, 0, 420)
                for z, (c, y0) in enumerate(((P, 460), ((255, 160, 140), 640), ((255, 200, 120), 850))): suave(cr, [(-300, 1500)] + [(-200 + 130 * q, y0 + (26 * w * (1 if q % 2 else -1) if z == 0 else 14 * math.sin(q * 1.4)) + (60 * w * math.exp(-((q - 9) / 1.2) ** 2) if z == 0 else 0)) for q in range(19)] + [(2300, 1500)]); vol(cr, c, 12, d=.03)
                if v > 1.8: s = r_(v, 1.8, 1.0); elipse(cr, 970, 520, 170 * s, 54 * s); vol(cr, (240, 70, 90), 9); [grano(cr, 820 + 100 * z, 440 - 26 * abs(math.sin(t * 5 + z)), .95, t + z, "picaro", .1 * math.sin(t * 3 + z)) for z in range(4)]
                F.ojos(cr, 420, 620, 46, "agotado" if v < 1.8 else "panico", (.8, -.4), t, P); boca(cr, 420, 730, 40, "agotado" if v < 1.8 else "susto", t); gotas(cr, 300, 430, t, 3, 1.6)
        rot(cr, "UN MES MOJADA" if not k else "LLAGAS" if u > du * .62 else "SE ABLANDA", u - (0 if not k else du * .62 if u > du * .62 else du * .32), .4, 820, 130, 98)
    else:
        k = u > du * .38
        with cam(cr, u, du, 960, 620, 1.04, .06):
            if not k: s = abs(math.sin(u * 4)); plano_mar(cr, t, "dia", "panico" if s > .3 else "agotado", (0, .7), y=900, mi=(-190, -400), md=(190, -400), organo="susto") if True else None; [linea(cr, [(960 + q * 250, 640), (960 + q * 320, 600)], 14, AMARILLO) for q in (-1, 1)]
            else:                                                             # la balsa vista desde arriba, con la medida
                capa(cr, mar_arriba); r = 330; [(elipse(cr, 960, 590, r + q, (r + q)), col(cr, (210, 240, 255), .5), cr.set_line_width(8), cr.stroke()) for q in (40 + 20 * math.sin(t * 2), 90 + 20 * math.sin(t * 2 + 1))]; elipse(cr, 960, 590, r, r); vol(cr, GOMA, 14); elipse(cr, 960, 590, r - 90, r - 90); vol(cr, (40, 70, 120), 10, brillo=False)
                with en(cr, 960, 590, 1, .5 + .06 * math.sin(t * 1.6)): rey(cr, 0, 200, .52, "agotado", (0, 0), t, organo="agotado", sombra_=False, pi=(-100, -60), pd=(100, -60), **CAMI)
                linea(cr, [(960 - r, 980), (960 + r, 980)], 16); linea(cr, [(960 - r, 980), (960 + r, 980)], 8, AMARILLO); [linea(cr, [(960 + q * r, 950), (960 + q * r, 1010)], 12, AMARILLO) for q in (-1, 1)]; aleta(cr, 960 + 700 * math.cos(t * .6), 590 + 330 * math.sin(t * .6), .8, t, 1 if math.sin(t * .6) < 0 else -1)
        rot(cr, "¡AY!" if not k else "1,7 METROS", u - (0 if not k else du * .38), .3, 840, 120, 120)
def mar_arriba(cr):
    grad(cr, 0, H, (30, 150, 220), (20, 120, 200), (18, 96, 180)); g = np.random.default_rng(4)
    for z in range(90): x, y = g.uniform(-.1, 1.1) * W, g.uniform(-.1, 1.1) * H; l = g.uniform(30, 110); linea(cr, [(x, y), (x + l / 2, y - 14), (x + l, y)], 7, (130, 214, 245), .55, True)
@esc3
def barcos(cr, t, i, u, du):
    if i == 0:
        k = u > du * .45; n = 1 + int(8 * clamp(u / (du * .4)))
        def det(c):
            if not k: [carguero(c, 200 + 210 * z, 590 - 16 * (z % 2), .16, t + z, 1 if z % 2 else -1) for z in range(n)]
            else: carguero(c, lerp(1900, 1250, u / du), 620, .62, t, -1)
        with cam(cr, u, du, 960, 600, 1.03, .06):
            plano_mar(cr, t, "ocaso", "feliz" if not k else "panico", (.6, -.2), x=700, e=.92, detras=det, organo="feliz", mi=(-200, -480 + 40 * math.sin(t * 10)), md=(200, -480 - 40 * math.sin(t * 10)))
            if k:
                for z in range(3):
                    v = u - du * .5 - z * .8
                    if v > 0: q = clamp(v / .9); X = 860 + 260 * q + 90 * z; Y = 480 - 330 * math.sin(q * 1.6); halo(cr, X, Y, 170, (255, 90, 60), .9); elipse(cr, X, Y, 22, 22); vol(cr, (255, 230, 160), 6); linea(cr, [(860, 520), ((860 + X) / 2, (520 + Y) / 2 - 60), (X, Y)], 7, (255, 200, 160), .6, True)
        rot(cr, "9 BARCOS" if not k else "¡EEEH!", u - (0 if not k else du * .45), .4, 800, 130, 110)
    else:
        with cam(cr, u, du, 960, 600, 1.02, .04): plano_mar(cr, t, "noche", "agotado", (.9, 0), x=640, e=.9, organo="agotado", detras=lambda c: carguero(c, 1500 + 90 * u, 610, .3 - .04 * u, t)); 
@esc3
def capitan(cr, t, i, u, du):
    def cap(c, x, expr, mira, **k): yo(c, t, expr, mira, x, 40, .72, manga=(36, 56, 140), **k); [(caja(c, x + sg * 46 - 26, 40 - 402 * .72, 52, 18, 8), vol(c, AMARILLO, 5)) for sg in (-1, 1)]; gorra(c, x, 40 - 668 * .72, .74)
    def mar_(c, x, expr, mira, **k): yo(c, t, expr, mira, x, 40, .72, manga=(230, 70, 80), **k)
    if i == 0:
        q = ease((u - du * .55) / .7)
        with cam(cr, u, du, 960, 540, 1.05, .12):
            if u < du * .5: plano_mar(cr, t, "noche", "duda", (0, -.8), e=1.05, organo="susto", mi=(-60, -520), md=(60, -520)); cerebro(cr, 960, 210, .9 + .06 * math.sin(t * 5), t, "panico", (math.sin(t * 3), 0))
            else: cielo(cr, "noche", 520); ola(cr, 600, t, "noche", 10); balsa(cr, 960, 890, 1.1, t, None, True, lambda c: (cap(c, -170 * q, "enfado", (.8, 0)), mar_(c, 170 * q, "susto", (-.8, 0)))); ola(cr, 960, t, "noche", 16, 3)
        rot(cr, "TU CABEZA" if u < du * .5 else "SOIS DOS", u - (0 if u < du * .5 else du * .5), .4, 330 if u < du * .5 else 800, 330 if u < du * .5 else 130, 92)
    elif i == 1:
        with cam(cr, u, du, 960, 600, 1.04, .06):
            cielo(cr, "dia", 520); ola(cr, 600, t, "dia", 10); s = u > du * .42; balsa(cr, 960, 900, 1.15, t, None, True, lambda c: (cap(c, -180, "enfado", (.8, 0), md=(150, -400), gd="agarra", organo="enfado"), mar_(c, 180, "agotado" if not s else "panico", (-.8, 0), mi=(-120, -360), md=(-60, -330), organo="agotado"), vaso(c, -50, -240, .3, .4, AGUA, None, t))); ola(cr, 970, t, "dia", 16, 3)
        bocadillo(cr, "MEDIO VASO", 420, 300, 84, r_(u, .6), (170, 150)); bocadillo(cr, "¡UN TRAGO MÁS!", 1480, 330, 84, r_(u, du * .45), (-170, 150))
    else:
        k = u > du * .42
        with cam(cr, u, du, 960, 600, 1.04, .08):
            if not k:
                plano_mar(cr, t, "ocaso", "normal", (.6, .5), x=560, e=.92, md=(200, -330), gd="agarra")
                with en(cr, 1370, 560, 1.1, .04): caja(cr, -300, -260, 600, 520, 18); vol(cr, (255, 246, 220), 12); linea(cr, [(0, -250), (0, 250)], 9, (200, 170, 130)); [linea(cr, [(-260 + 300 * a, -190 + 62 * z), (-260 + 300 * a + 220 * clamp((u - .3 - .12 * (z + 6 * a)) / .3) + .1, -190 + 62 * z)], 9, (90, 90, 160)) for a in range(2) for z in range(6) if u > .3 + .12 * (z + 6 * a)]
                ola(cr, 980, t, "ocaso", 16, 5)
            else: v = u - du * .42; rq = 60 + 260 * (.5 - .5 * math.cos(min(v * 1.6, TAU))); cielo(cr, "alba", 520); ola(cr, 600, t, "alba", 10); balsa(cr, 960, 890, 1.1, t, None, True, lambda c: (cap(c, -rq * .6, "chulo", (.8, 0), md=(100, -400)), mar_(c, rq * .6, "feliz", (-.8, 0), mi=(-100, -400)))); ola(cr, 960, t, "alba", 16, 3); corazon(cr, 960, 250, 1.4 * rebote(r_(v, 1.6)), "feliz", t) if v > 1.6 else None
        rot(cr, "EL DIARIO" if not k else "DOS PARA NO ROMPERSE", u - (0 if not k else du * .42), .4, 800, 130, 84) if not k or u < du * .42 + 1.55 or True and not k else None
def gorra(cr, x, y, e):
    with en(cr, x, y, e): suave(cr, [(-130, -10), (-140, -90), (0, -130), (140, -90), (130, -10), (0, 6)]); vol(cr, BLANCO, 10); caja(cr, -112, -24, 224, 44, 14); vol(cr, (36, 40, 90), 8); suave(cr, [(-90, 16), (0, 8), (90, 16), (60, 44), (-60, 44)]); vol(cr, (30, 26, 50), 7); elipse(cr, 0, -56, 24, 24); vol(cr, AMARILLO, 6)

# =================== DÍA 43 ===================
@esc3
def pinchazo(cr, t, i, u, du):
    if i == 0:
        a, b = du * .3, du * .72
        if u < a:
            with cam(cr, u, a, 960, 600, 1.03, .06): plano_mar(cr, t, "dia", "enfado", (.7, .6), x=640, e=.95, md=(210, -430), gd="agarra", organo="enfado"); arpon(cr, 960, 560, .9, .5); dorado(cr, 1400, 860, .95, t, "chulo", 0, -1, (-.6, 0)); ola(cr, 930, t, "dia", 16, 5, a=.6); calendario(cr, 1480, 330, 1.2, 43, t)
        else:
            v = u - a; z = u > b; g = .3 * math.sin(t * 13) * (1 if not z else .3)
            with F.camara(cr, 1.06 + .01 * math.sin(t * 30), 960, 560, .012 * math.sin(t * 17)):
                capa(cr, mar_abierto); cr.rectangle(-W, -H, 3 * W, H + 250); plano(cr, (130, 210, 250)); balsa(cr, 960, 290, 1.1, t, .05 * math.sin(t * 7), True, lambda c: yo(c, t, "panico", (.2, .9), organo="panico", mi=(-190, -470), md=(190, -470)), 1 - .25 * ease((u - b) / 1)); F.oleaje(cr, 260, t, (30, 150, 220), 16, 2, 460, .45)
                dorado(cr, 1000 + 60 * math.sin(t * 5), 760, 1.25, t, "enfado", -.5 + g, 1); arpon(cr, 1040 + 40 * math.sin(t * 5), 640, .7, -1.9 + g, True)
                if z: X = 760; elipse(cr, X, 316, 60, 24); plano(cr, INK); burbujas(cr, X, 480, t * 1.6, 12, 1.0); [linea(cr, [(X + 60 * math.cos(q), 320 + 60 * math.sin(q)), (X + 120 * math.cos(q), 320 + 120 * math.sin(q))], 14, AMARILLO) for q in (.4, 1.2, 2.0, 2.8)]
            if z: txt(cr, "¡RAS!", 460, 560, 170, AMARILLO, -.12, r_(u, b, .2))
        rot(cr, "DÍA 43", u, .3, 760, 130, 120) if u < a else None
    else:
        k = u > du * .52
        with cam(cr, u, du, 960, 560, 1.04, .1):
            capa(cr, mar_abierto, .5)
            with en(cr, 960, 130, 1.6, .02 * math.sin(t)): caja(cr, -560, -150, 1120, 220, 100); vol(cr, osc(GOMA, .08), 13); cr.save(); cr.translate(0, 0); suave(cr, [(-110, -6), (-40, -26), (60, -18), (112, 4), (40, 24), (-50, 20)]); vol(cr, (30, 20, 50), 9, brillo=False); cr.restore()
            burbujas(cr, 960, 480, t * 1.5, 12, 1.3)
            if not k: linea(cr, [(780, 260), (1140, 260)], 18); linea(cr, [(780, 260), (1140, 260)], 9, AMARILLO); [linea(cr, [(x, 232), (x, 288)], 13, AMARILLO) for x in (780, 1140)]; nadando(cr, 430, 640, .72, t, "susto", (.8, -.7), .3, mi=(-140, -320), md=(190, -520), gd="señala")
            else: v = u - du * .52; tiburon(cr, lerp(2300, 1160, ease(v / 1.6)), 700, 1.25, t, -1); nadando(cr, 400, 590, .66, t, "panico", (.9, .2), .2, mi=(-200, -480), md=(200, -480)); tiburon(cr, 1500 - 40 * v, 930, .5, t + 1, -1, "chulo")
        rot(cr, "10 CENTÍMETROS" if not k else "Y NO ESTÁS SOLO", u - (0 if not k else du * .52), .4, 1130 if not k else 840, 430, 90) if not k else rot(cr, "Y NO ESTÁS SOLO", u - du * .52, .4, 840, 440, 84)
@esc3
def parche(cr, t, i, u, du):
    if i == 0:
        c1 = du * .5
        with cam(cr, u, du, 960, 600, 1.04, .06):
            if u < c1:
                fase = (u / (c1 / 2)) % 1; suelto = fase > .62; q = (fase - .62) / .38 if suelto else 0; cielo(cr, "dia", 460); cr.rectangle(-300, 260, 2600, 640); caja(cr, -300, 330, 2600, 520, 250); vol(cr, GOMA, 16); linea(cr, [(-200, 420), (2100, 420)], 16, (255, 220, 160), .8); suave(cr, [(860, 590), (930, 560), (1040, 566), (1110, 600), (1030, 630), (920, 626)]); vol(cr, (40, 20, 50), 9, brillo=False)
                with en(cr, 985 + 420 * q, 595 - 300 * math.sin(q * 2.4), 1, 3 * q): elipse(cr, 0, 0, 190, 130); vol(cr, (90, 170, 230), 12); F.ojos(cr, 0, -14, 32, "chulo" if not suelto else "panico", (0, 0), t, (90, 170, 230)); boca(cr, 0, 60, 26, "picaro" if not suelto else "susto", t)
                [halo(cr, 985, 600, 160, BLANCO, .5), gotas(cr, 985, 580, t, 5, 2)] if suelto else None; rey(cr, 330, 1130, 1.0, "enfado" if not suelto else "susto", (.8, -.1), t, md=(250, -430), organo="enfado", sombra_=False, **CAMI); ola(cr, 980, t, "dia", 18, 3)
            else: v = u - c1; b = abs(math.sin(t * 6)); plano_mar(cr, t, "ocaso", "agotado", (.8, .3), x=760, e=1.0, inflada=.62 + .16 * b, mi=(130, -330 + 60 * b), md=(180, -330 + 60 * b), gi="puño", gd="puño", organo="agotado", delante=lambda c: (caja(c, 100, -330, 80, 210, 14), vol(c, (60, 170, 90), 10), linea(c, [(140, -330), (140, -390 + 60 * b * .8)], 16, METAL), caja(c, 80, -404 + 48 * b, 120, 28, 12), vol(c, ROJO, 7))); calendario(cr, 1480, 400, 1.35, 43 + int(10 * clamp(v / (du * .4))), t)
        if u < c1: txt(cr, "¡PLOP!", 1330, 260, 140, AMARILLO, .1, r_((u / (c1 / 2)) % 1, .62, .12))
        else: rot(cr, "10 DÍAS INFLANDO", u - c1, .4, 760, 130, 90)
    else:
        with cam(cr, u, du, 960, 620, 1.05, .14): plano_mar(cr, t, "noche", "agotado", (0, .9), y=930, organo="agotado", inflada=.62, mi=(-110, -180), md=(110, -180), cc=(0, 20)); lluvia(cr, t, 40)
        rot(cr, "¿RENDIRTE?", u, 1.2, 840, 130, 110)
@esc3
def tenedor_(cr, t, i, u, du):
    if i == 0:
        k = u > du * .62
        with cam(cr, u, du, 960, 580, 1.04, .1):
            if not k: plano_mar(cr, t, "alba", "duda" if u < 1.2 else "susto", (.9, 0), x=560, e=.92, organo="feliz", md=(200, -380), detras=lambda c: rayos(c, 1340, 560, AMARILLO, .3, 18, t * .3, 60)); halo(cr, 1340, 560, 420, (255, 240, 170), .8); tenedor(cr, 1340, 560, 1.35 * rebote(r_(u, .3)), t, "chulo", .16 + .05 * math.sin(t * 2)); [linea(cr, [(1160 + 8 * z, 860 + 12 * z), (1330, 900 + 14 * z), (1530 - 8 * z, 850 + 12 * z)], 9, (230, 240, 255), 1, True) for z in range(4)] if u > 1.7 else None
            else:
                v = u - du * .62; cielo(cr, "alba", 460); caja(cr, -300, 330, 2600, 520, 250); vol(cr, GOMA, 16); linea(cr, [(-200, 420), (2100, 420)], 16, (255, 220, 160), .8); elipse(cr, 985, 600, 230, 170); vol(cr, (90, 170, 230), 13); [linea(cr, [(985 - 250, 500 + 50 * z), (985 + 250, 520 + 50 * z)], 11, (240, 246, 255)) for z in range(5) if v > .1 * z]; tenedor(cr, 985 - 60, 600, .95, t, "feliz", -TAU / 4 + .1); rey(cr, 330, 1130, 1.0, "feliz", (.8, -.1), t, organo="feliz", sombra_=False, mi=(-200, -480), md=(200, -480), **CAMI); ola(cr, 980, t, "alba", 18, 3)
        rot(cr, "UN TENEDOR" if not k else "¡AGUANTA!", u - (0 if not k else du * .62), .5 if not k else .3, 800, 130, 110)
    else:
        with cam(cr, u, du, 960, 580, 1.05, .1):
            capa(cr, dentro_cuerpo, (120, 90, 220)); k = u > du * .5; rayos(cr, 1240, 540, AMARILLO, .25, 16, t * .3, 200) if k else None; suave(cr, [(330, 700), (420, 560), (560, 520), (700, 580), (760, 720), (560, 800)]); vol(cr, (230, 60, 80), 12); F.ojos(cr, 550, 650, 30, "agotado", (.8, 0), t, (230, 60, 80)); boca(cr, 550, 720, 26, "agotado"); cerebro(cr, 1240, 560, 2.0 + .06 * math.sin(t * 5), t, "chulo" if k else "agotado", (-.4, 0))
            with en(cr, 1240, 890): caja(cr, -210, -60, 420, 110, 20); vol(cr, (240, 244, 252), 11); caja(cr, 210, -30, 28, 50, 6); vol(cr, METAL, 7); caja(cr, -194, -44, 60, 78, 10); vol(cr, ROJO, 7) if math.sin(t * 8) > -.5 else plano(cr, (120, 60, 80))
        rot(cr, "NO FUE UN MÚSCULO", u, .5, 800, 130, 84)
def cielo_estrellas(cr, y):
    grad(cr, 0, y + 60, (14, 12, 80), (60, 40, 150), (150, 90, 200)); g = np.random.default_rng(12)
    for z in range(26): q = z / 25; halo(cr, lerp(-100, W + 100, q), lerp(560, 60, q) + 60 * math.sin(q * 9), 210, ((190, 150, 255), (120, 200, 255), (255, 170, 220))[z % 3], .3)
    for z in range(480): r = 1.4 + 5 * g.random() ** 5; elipse(cr, g.uniform(-.1, 1.1) * W, g.random() * y, r, r); plano(cr, (255, 250, 226), 0, .5 + .5 * g.random())
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (24, 50, 130), 0, som=0, brillo=False); [(linea(cr, [(x, yy), (x + 60, yy)], 5, (200, 180, 255), .5)) for x, yy in ((g.uniform(0, W), g.uniform(y + 10, H)) for _ in range(60))]
@esc3
def cielo_(cr, t, i, u, du):
    with F.camara(cr, 1.14 - .1 * ease(u / du), 960, 400):
        capa(cr, cielo_estrellas, 700); balsa(cr, 960, 900, .74, t, None, False, lambda c: yo(c, t, "susto" if u < 1.4 else "feliz", (0, -1), organo="feliz", mi=(-170, -250), md=(170, -250))); ola(cr, 945, t, "noche", 10, 3)
        q = (u - 1.8) / .9
        if 0 < q < 1: X, Y = lerp(300, 1100, q), lerp(100, 330, q); linea(cr, [(X, Y), (X - 220, Y - 64)], 9, BLANCO, .8); elipse(cr, X, Y, 11, 11); plano(cr, BLANCO)
    if u > du * .4: txt(cr, "UN ASIENTO EN EL INFIERNO", 960, 180, 78, (255, 226, 150), 0, r_(u, du * .66), 1300)

# =================== DÍA 75 ===================
@esc3
def luces(cr, t, i, u, du):
    if i == 0:
        def det(c):
            k = ease(u / 2); halo(c, 1450, 590, 520, (255, 200, 120), .8 * k); suave(c, [(1000, 660), (1150, 560), (1350, 500), (1560, 530), (1760, 470), (2100, 640), (2100, 700), (1000, 700)]); vol(c, (36, 40, 100), 10)
            if u > du * .34:
                a = t * 1.1; X, Y = 1560, 400
                for q in (a, a + math.pi): w = abs(math.cos(q)); dx = math.cos(q) * 1700; poli(c, [(X, Y), (X + dx, Y - 130 * (.4 + w)), (X + dx, Y + 130 * (.4 + w))]); col(c, (255, 246, 170), .4); c.fill()
                poli(c, [(1530, 540), (1590, 540), (1580, 420), (1540, 420)]); vol(c, BLANCO, 8); caja(c, 1534, 376, 52, 48, 8); vol(c, AMARILLO, 7); poli(c, [(1524, 378), (1560, 340), (1596, 378)]); vol(c, ROJO, 7); halo(c, 1560, 400, 130, (255, 250, 200), 1)
            [(elipse(c, 1180 + 70 * z, 610 - 20 * (z % 3), 6, 6), plano(c, (255, 226, 130))) for z in range(9)] if u > .8 else None
        with cam(cr, u, du, 1100, 560, 1.03, .1): plano_mar(cr, t, "noche", "duda" if u < du * .4 else "susto" if u < du * .7 else "feliz", (.9, -.1), x=560, e=.9, detras=det, organo="feliz", md=(180, -450) if u > du * .4 else (150, -260), mi=(-190, -450) if u > du * .7 else (-150, -260))
        rot(cr, "DÍA 75" if u < du * .62 else "¡TIERRA!", u - (0 if u < du * .62 else du * .62), .3, 760, 130, 130)
    else:
        k = ease((u - .3) / (du * .7))
        with cam(cr, u, du, 960, 560, 1.03, .05):
            capa(cr, mapa_atl); q0, q1 = (1500, 400), (420, 610); pts = [(lerp(q0[0], q1[0], z / 40), lerp(q0[1], q1[1], z / 40) + 70 * math.sin(z / 40 * math.pi)) for z in range(41)]; m = int(40 * k); [linea(cr, [pts[z], pts[z + 1]], 14, ROJO) for z in range(0, m, 2)]; balsita(cr, pts[m][0], pts[m][1] + 16 * math.sin(t * 4) * .3, .24); txt(cr, "CANARIAS", 1450, 300, 64); txt(cr, "CARIBE", 380, 760, 64, BLANCO, 0, r_(u, du * .6))
            yo(cr, t, "chulo", (.4, -.6), 1000, 1130, .62, organo="chulo", mi=(-200, -300), md=(200, -300))
        rot(cr, "+3.000 KM", u, .8, 840, 130, 120)
def mapa_atl(cr):
    grad(cr, 0, H, (50, 160, 220), (36, 140, 210), (26, 116, 190)); [linea(cr, [(-W, 90 + 180 * z), (2 * W, 90 + 180 * z)], 4, (150, 220, 250), .4) for z in range(7)]; [linea(cr, [(120 + 240 * z, -H), (120 + 240 * z, 2 * H)], 4, (150, 220, 250), .4) for z in range(9)]
    suave(cr, [(1700, -200), (1660, 60), (1740, 220), (1640, 420), (1600, 620), (1720, 800), (1860, 860), (2300, 900), (2300, -200)]); vol(cr, (250, 206, 120), 12); suave(cr, [(-300, 1300), (-300, 800), (60, 800), (300, 880), (560, 940), (760, 1040), (800, 1300)]); vol(cr, (110, 200, 110), 12)
    [(elipse(cr, x, y, r, r * .7), vol(cr, (250, 206, 120), 7)) for x, y, r in ((1500, 390, 24), (1550, 402, 20), (1450, 380, 17))]; [(elipse(cr, x, y, r, r), vol(cr, (110, 200, 110), 7)) for x, y, r in ((390, 520, 18), (404, 570, 20), (410, 625, 24), (396, 680, 18))]; suave(cr, [(-60, 470), (120, 430), (260, 470), (120, 510)]); vol(cr, (110, 200, 110), 9)
@esc3
def pajaros(cr, t, i, u, du):
    def aves(c, x, y, n=9, r=250): [pajaro(c, x + r * math.cos(t * .9 + z * TAU / n), y + r * .34 * math.sin(t * .9 + z * TAU / n), t + z, .55 + .2 * (z % 3) / 2) for z in range(n)]
    if i == 0:
        k = u > du * .5
        with cam(cr, u, du, 960, 580, 1.03, .08):
            cielo(cr, "dia", 520); ola(cr, 600, t, "dia", 10)
            if k: aves(cr, 1500, 260, 9, 230)
            elif u > .2: aves(cr, 1560, 290, 5, 120)
            clemence(cr, 700, 890, 1.15, t, ("susto", "duda", "susto") if k else ("feliz", "normal", "feliz"), 1, (.8, -.6) if k else (.2, 0)); ola(cr, 970, t, "dia", 18, 3)
        rot(cr, "TRES PESCADORES" if not k else "¿Y ESOS PÁJAROS?", u - (0 if not k else du * .5), .5 if not k else .3, 760, 130, 86)
    elif i == 1:
        k = u > du * .66
        with cam(cr, u, du, 960, 580, 1.03, .06):
            if not k:                                                          # corte: arriba pájaros, abajo peces
                capa(cr, mar_abierto); cr.rectangle(-W, -H, 3 * W, H + 470); plano(cr, (130, 210, 250)); nube(cr, 300, 160, 1.0); aves(cr, 1180, 200, 9, 300); clemence(cr, lerp(-300, 380, ease(u / (du * .6))), 450, .62, t, ("feliz", "susto", "feliz"), 1, (.8, -.3)); balsa(cr, 1330, 450, .5, t); F.oleaje(cr, 480, t, (30, 150, 220), 12, 2, 460, .5); [dorado(cr, 1180 + 260 * (z - 1), 720 + 100 * (z % 2), .72, t + z, ("feliz", "chulo", "normal")[z], 0, -1, (-.4, 0)) for z in range(3)]; flecha(cr, 760, 300, 760, 660, 0, 52, AMARILLO, r_(u, .8))
            else: v = u - du * .66; plano_mar(cr, t, "dia", "susto" if v < 1 else "feliz", (-.9, 0), x=1230, e=1.0, organo="feliz", mi=(-200, -480 + 40 * math.sin(t * 9)), md=(200, -480 - 40 * math.sin(t * 9)), detras=lambda c: (clemence(c, 420, 790, .8, t, ("susto", "susto", "susto"), 1, (.8, 0)), aves(c, 1230, 170, 7, 260)))
        rot(cr, "PÁJAROS = PECES" if not k else "¡Y TÚ!", u - (0 if not k else du * .66), .6 if not k else .3, 760, 130 if k else 900, 88 if not k else 130)
    else:
        with cam(cr, u, du, 960, 580, 1.03, .1): 
            cielo(cr, "alba", 500); rayos(cr, 960, 500, AMARILLO, .2, 18, t * .25, 200); ola(cr, 590, t, "alba", 10); clemence(cr, 360, 880, .72, t, ("feliz", "feliz", "feliz"), 1, (.8, 0)); balsa(cr, 1560, 880, .72, t, None, True, lambda c: yo(c, t, "feliz", (-.8, 0), mi=(-200, -470), md=(190, -460))); y = 640 - 260 * abs(math.sin(u * 1.25)); dorado(cr, 960, y, 1.35, t, "chulo", -.35 * math.cos(u * 1.25), 1, (.2, 0)); gotas(cr, 960, y + 180, t, 5, 1.8); ola(cr, 940, t, "alba", 20, 3)
            for z, s in enumerate(("TE DIO DE COMER", "TE RAJÓ LA BALSA", "TE TRAE UN BARCO")): q = r_(u, du * (.1 + .3 * z)); rotulo(cr, s, 380 + 580 * z, 975 - 22, 50, "cuerpo", 0, q, 520)

# =================== 5 · TIERRA ===================
@esc3
def tierra(cr, t, i, u, du):
    with cam(cr, u, du, 960, 600, 1.03, .07):
        capa(cr, playa_tropical, 720)
        if i == 0:
            w = math.sin(t * 3); s = .8; X = 760; cr.save(); cr.translate(X, 980); cr.scale(s, 1); rey(cr, 0, 0, 1.0, "feliz" if u < du * .62 else "duda", (.4, 0), t, organo="feliz" if u < du * .62 else "agotado", incl=.05 * w, mi=(-160, -330 + 30 * w), md=(160, -330 - 30 * w), **CAMI); cr.restore(); n = int(20 * clamp((u - .4) / 1.4))
            with en(cr, 1380, 940): caja(cr, -210, -70, 420, 110, 26); vol(cr, (240, 90, 90), 12); caja(cr, -230, -96, 460, 40, 18); vol(cr, METAL, 9); caja(cr, -90, -56, 180, 76, 12); vol(cr, (30, 40, 70), 7); texto(cr, f"−{n} KG", 0, -18, 60, "cuerpo", (150, 255, 170), borde=0, fondo=0)
            [(suave(cr, [(1240 + 140 * z, 830), (1230 + 140 * z, 700), (1290 + 140 * z, 650), (1350 + 140 * z, 700), (1340 + 140 * z, 830)]), vol(cr, (190, 116, 80), 9), texto(cr, "10", 1290 + 140 * z, 760, 60, "cuerpo", BLANCO, fondo=.04)) for z in range(2) if n >= 10 * (z + 1)]
        else:
            k = u > du * .4; rey(cr, 480, 990, .95, "susto" if not k else "feliz", (.9, 0), t, organo="feliz", mi=(-160, -300), md=(210, -400), **CAMI)
            caja(cr, 900, 760, 860, 50, 14); vol(cr, (190, 116, 60), 12); [(caja(cr, x, 806, 40, 210, 8), vol(cr, (150, 84, 50), 9)) for x in (940, 1680)]
            vaso(cr, 1060, 762, 1.05, .9, AGUA, "picaro", t, (-.8, 0)); fruta(cr, 2, 1300, 700, 1.3, t); [fruta(cr, z, 1480 + 90 * z, 690, 1.0, t) for z in (0, 1)]; F.ojos(cr, 1300, 690, 22, "picaro", (-.8, 0), t); [rotulo(cr, s, 1060 + 380 * z, 900, 62, "cuerpo", 0, r_(u, du * (.7 + .12 * z))) for z, s in enumerate(("BEBER", "COMER"))]
    rot(cr, "UN TERCIO DE TI" if i == 0 else "QUINTA AMENAZA", u, 1.8 if i == 0 else .4, 820, 130, 92)
@esc3
def piernas(cr, t, i, u, du):
    if i == 0:
        k = ease((u - 1.2) / 2.4); w = math.sin(t * 4)
        with cam(cr, u, du, 960, 640, 1.04, .1):
            capa(cr, F.hospital, S); X = 860; e = 1.05; rey(cr, X, 985, e, "susto" if k > .3 else "feliz", (.1, .9), t, organo="susto" if k > .4 else "feliz", mi=(-210, -330 + 30 * w), md=(210, -330 - 30 * w), pi=(-62 - 50 * k, 0), pd=(62 + 50 * k, 0), incl=.05 * w * k, **CAMI)
            for sg in (-1, 1): (elipse(cr, X + sg * (56 + 40 * k) * e, 985 - 112 * e, (36 + 52 * k) * e, (76 + 34 * k) * e), vol(cr, mez((30, 96, 170), AGUA, .5 * k), 10)) if k > .02 else None
            for j in range(6): p = (t * .7 + j / 6) % 1; gota(cr, lerp(1500, X + 60, p), 420 + 440 * p * p, .5 * (1 - .4 * p), t + j) if u > .5 else None
            vaso(cr, 1530, 420, .8, .8, AGUA, None, t, g=-1.1)
        rot(cr, "PIERNAS DE GLOBO", u, 2.2, 780, 130, 90)
    else:
        k = u > du * .42
        with cam(cr, u, du, 960, 600, 1.04, .07):
            if not k:
                capa(cr, F.comedor, S); rey(cr, 480, 990, .95, "feliz", (.9, 0), t, organo="feliz", md=(220, -420 + 40 * math.sin(t * 9)), gd="agarra", **CAMI); caja(cr, 800, 760, 980, 54, 14); vol(cr, (240, 90, 80), 12); [fruta(cr, z % 4, 920 + 105 * z, 690 - 60 * (z % 2), 1.0, t) for z in range(8)]; tenedor(cr, 480 + 235, 990 - 470 + 38 * math.sin(t * 9), .6, t, None, .5)
            else:
                capa(cr, dentro_cuerpo, (230, 60, 90)); g = np.random.default_rng(6); v = u - du * .42
                for z, (s, c) in enumerate((("Na", (255, 200, 60)), ("K", (150, 120, 240)), ("P", (90, 210, 150)), ("Mg", (90, 190, 255))) * 2): a = z * TAU / 8 + t * (.3 + .9 * ease(v)); R = 300 + 110 * math.sin(t * 3 + z * 2) * ease(v); X, Y = 960 + 1.7 * R * math.cos(a), 600 + R * math.sin(a); elipse(cr, X, Y, 76, 76); vol(cr, c, 10); texto(cr, s, X, Y + 24, 78, "cuerpo", BLANCO, fondo=.05)
                corazon(cr, 960, 610, 2.4, "susto", t * 1.5)
        rot(cr, "NI DE GOLPE" if not k else "SALES REVUELTAS", u - (0 if not k else du * .42), .5 if not k else .3, 780, 130, 92)
@esc3
def semanas(cr, t, i, u, du):
    if i == 0:
        k = u > du * .52
        with cam(cr, u, du, 960, 600, 1.04, .07):
            capa(cr, F.hospital, S)
            if not k:
                with en(cr, 1240, 540, 1, .02 * math.sin(t)): caja(cr, -400, -270, 800, 520, 28); vol(cr, (60, 60, 90), 14); caja(cr, -360, -230, 720, 440, 12); vol(cr, BLANCO, 8); caja(cr, -330, -200, 660, 60, 28); vol(cr, (230, 234, 246), 6); texto(cr, "6 SEMANAS", 0, 0, 130, "cuerpo", ROJO, fondo=.04, maxw=620); texto(cr, "EN EL HOSPITAL", 0, 120, 66, "cuerpo", (90, 90, 140), borde=0, fondo=0)
                rey(cr, 480, 990, .92, "duda", (.9, 0), t, **CAMI)
            else: libro(cr, 1240, 560, 1.75, "ADRIFT", (30, 130, 200), .06 + .03 * math.sin(t * 2)); rey(cr, 560, 990, .92, "feliz", (.9, -.1), t, md=(220, -420), gd="señala", **CAMI)
        rot(cr, "¿SEGURO?" if not k else "UNA TARDE", u - (0 if not k else du * .52), 1.4 if not k else .7, 780, 130, 110)
    else:
        k = u > du * .3; z2 = u > du * .68
        with cam(cr, u, du, 960, 600, 1.03, .06):
            capa(cr, playa_tropical, 720)
            if not z2: X = 420 + 90 * u; w = math.sin(t * 5); rey(cr, X, 985, .95, "agotado" if u < du * .5 else "feliz", (.6, 0), t, organo="feliz", incl=.08 * w, **{**paso(t * 5, 50, 24), **CAMI, "mi": (-180, -330 + 30 * w), "md": (170, -270)}); linea(cr, [(X + 190, 720), (X + 200, 985)], 26); linea(cr, [(X + 190, 720), (X + 200, 985)], 14, (190, 116, 60)); calendario(cr, 1480, 420, 1.4, 6, t, (40, 150, 210), "SEMANAS")
            else: v = u - du * .68; y = 985 - 130 * abs(math.sin(v * 5)); sombra(cr, 760, 985, 130); rey(cr, 760, y, 1.0, "feliz", (0, 0), t, organo="feliz", sombra_=False, mi=(-220, -480), md=(220, -480), **CAMI); calendario(cr, 1400, 440, 1.6, 6, t, (70, 180, 90), "MESES")

# =================== PAGO ===================
@esc3
def respuesta(cr, t, i, u, du):
    if i == 0:
        k = u > du * .62; s = 1 - .8 * ease((u - du * .62) / .5)
        with cam(cr, u, du, 960, 580, 1.04, .1):
            plano_mar(cr, t, "ocaso", "chulo" if not k else "susto", (0, 0), e=1.1, y=900, organo="chulo" if not k else "duda", mi=(-230, -470), md=(230, -470), gi="puño", gd="puño"); b = 900 + 44 - 0
            for sg in (-1, 1): elipse(cr, 960 + sg * 176, 600, 70 * s + 6, 62 * s + 6); vol(cr, P, 10)
        rot(cr, "¿LA FUERZA?" if not k else "NO", u - (0 if not k else du * .62), .5 if not k else .2, 840, 130, 110 if not k else 150)
    elif i == 1:
        with cam(cr, u, du, 960, 600, 1.03, .06):
            capa(cr, dentro_cuerpo, (110, 100, 220))
            for X, s, s2, c, a, v in ((560, "SIN COMER", "SEMANAS", (255, 160, 60), 0.0, .1), (1360, "SIN BEBER", "DÍAS", AGUA, du * .4, .42)):
                q = r_(u, a + .2)
                if q <= 0: continue
                f = clamp((u - a) * v); X += 0
                with en(cr, X, 580, 1.25 * rebote(q)):
                    [(caja(cr, -170, y, 340, 46, 14), vol(cr, (190, 116, 60), 10)) for y in (-270, 224)]
                    for w_ in (0, 1):
                        cr.move_to(-130, -226); cr.line_to(130, -226); cr.curve_to(130, -90, 20, -60, 20, 0); cr.curve_to(20, 60, 130, 90, 130, 224); cr.line_to(-130, 224); cr.curve_to(-130, 90, -20, 60, -20, 0); cr.curve_to(-20, -60, -130, -90, -130, -226); cr.close_path()
                        if w_ == 0: cr.save(); cr.clip(); cr.rectangle(-140, -226, 280, 460); plano(cr, (226, 244, 255), 0, .9); cr.rectangle(-140, lerp(-200, -10, f), 280, 200 - 190 * f); plano(cr, c); cr.rectangle(-140, lerp(224, 60, f), 280, 200); plano(cr, c); cr.rectangle(-6, -20, 12, 240); plano(cr, c); cr.restore()
                        else: col(cr, INK); cr.set_line_width(12); cr.stroke()
                txt(cr, s, X, 970, 74); txt(cr, s2, X, 200, 110, c, -.04, r_(u, a + .9))
            gota(cr, 960, 640, 1.7, t, "chulo" if u > du * .4 else "normal", AGUA, (.8, 0))
    else:
        n = 1 + int(75 * clamp((u - du * .5) / (du * .42))); d = u > du * .5; dia = "dia" if (n // 2) % 2 or not d else "noche"
        with cam(cr, u, du, 960, 600, 1.03, .1):
            plano_mar(cr, t, "alba" if not d else "dia" if n % 8 < 4 else "ocaso", "agotado" if not d else "chulo", (.8, .1), x=640, e=1.0, organo="chulo", md=(200, -400), gd="agarra"); vaso(cr, 640 + 200 * .8 + 22, 900 - 352, .42, .5 + .4 * math.sin(t * 3) * d, AGUA, None, t); destilador(cr, 1330, 900, .72, t, 1, .5); ola(cr, 1000, t, "alba" if not d else "dia" if n % 8 < 4 else "ocaso", 16, 5); calendario(cr, 1590, 390, 1.35, n, t)
        rot(cr, "½ LITRO" if not d else "Y OTRO. Y OTRO.", u - (0 if not d else du * .5), .8 if not d else .2, 760, 130, 110)
@esc3
def poon(cr, t, i, u, du):
    k = u > du * .74; LIM = dict(piel=(244, 200, 150), pelo=(30, 24, 36), ropa=(240, 244, 252))
    with cam(cr, u, du, 960, 600, 1.03, .07):
        if not k:
            cielo(cr, "ocaso", 520, -8 * u); ola(cr, 600, t, "ocaso", 12)
            with en(cr, 760, 900 + 10 * math.sin(t * 1.5), 1.1, .03 * math.sin(t * 1.2)): [linea(cr, [(q, -40), (q, -520)], 24) or linea(cr, [(q, -40), (q, -520)], 12, (190, 116, 60)) for q in (-330, 330)]; suave(cr, [(-390, -500), (0, -590), (390, -500), (340, -450), (0, -520), (-340, -450)]); vol(cr, (240, 226, 190), 11); persona(cr, 0, 10, .74, "normal", (.5, -.2), t, md=(170, -330), gd="agarra", sombra_=False, **LIM); [(caja(cr, -420 + 140 * z, -40, 134, 90, 14), vol(cr, (190, 116, 60), 10)) for z in range(6)]
            ola(cr, 965, t, "ocaso", 18, 3); calendario(cr, 1430, 430, 1.7, int(lerp(1, 133, ease((u - 1) / (du * .4)))), t, (70, 60, 160), "DÍAS")
        else: v = u - du * .74; capa(cr, playa_tropical, 720); persona(cr, 500 + 210 * v, 985, .98, "feliz", (.6, 0), t, **{**LIM, **paso(t * 8)}); rey(cr, 1480, 985, .85, "susto", (-.9, 0), t, organo="feliz", mi=(-180, -470), md=(180, -470), **CAMI)
    rot(cr, "POON LIM · 1942" if not k else "¡ANDANDO!", u - (0 if not k else du * .74), .5 if not k else .3, 760, 130, 96)
def plato(cr):
    grad(cr, 0, 800, (40, 24, 90), (90, 50, 150), (150, 90, 190)); cr.rectangle(-W, 800, 3 * W, H); vol(cr, (90, 84, 130), 9, som=0, brillo=False); caja(cr, 480, 210, 1000, 470, 10); vol(cr, (90, 200, 250), 13, som=.1); nube(cr, 700, 330, .9); nube(cr, 1240, 400, 1.1)
    for x, g in ((260, .5), (1690, -.5)):
        linea(cr, [(x, 230), (x, 830)], 26); linea(cr, [(x, 230), (x, 830)], 12, METAL)
        with en(cr, x, 210, 1, g): poli(cr, [(60, 40), (700, 420), (300, 660), (-40, 60)]) if g > 0 else poli(cr, [(-60, 40), (-700, 420), (-300, 660), (40, 60)]); col(cr, (255, 246, 180), .22); cr.fill(); caja(cr, -80, -70, 160, 130, 18); vol(cr, (60, 60, 90), 11); elipse(cr, 0, 60, 74, 24); vol(cr, (255, 246, 190), 8)
@esc3
def cine(cr, t, i, u, du):
    with cam(cr, u, du, 960, 600, 1.03, .1):
        capa(cr, plato); caja(cr, 520, 640, 920, 260, 30); vol(cr, (60, 70, 120), 13); F.oleaje(cr, 680, t, (30, 160, 220), 10, 0, 300, 0); cr.save(); caja(cr, 540, 200, 880, 680, 20); cr.clip(); balsa(cr, 980, 760, .5, t); F.oleaje(cr, 780, t, (30, 160, 220), 12, 2, 300); cr.restore()
        rey(cr, 420, 1010, .84, "chulo", (.8, 0), t, organo="chulo", md=(220, -430 + 14 * math.sin(t * 4)), gd="señala", ad=-.1, **CAMI); persona(cr, 1530, 1010, .84, "feliz" if u > 1.6 else "duda", (-.8, 0), t, pelo=(60, 50, 60), gafas=True, ropa=(60, 60, 100), gorro="gorra", cg=(40, 40, 60), mi=(-130, -330), md=(140, -260)); q = r_(u, du * .6)
        if q > 0:
            with en(cr, 980, 360, 1.15 * rebote(q), -.04): caja(cr, -290, -80, 580, 230, 16); vol(cr, (50, 44, 80), 11); texto(cr, "LA VIDA DE PI", 0, 36, 78, "cuerpo", BLANCO, fondo=.05, maxw=520)
            with en(cr, 690, 270, 1.15 * rebote(q), -.04 - .35 * abs(math.sin(clamp((u - du * .6) / 1.0) * math.pi))): caja(cr, 0, -56, 580, 60, 10); vol(cr, BLANCO, 10); [(poli(cr, [(40 + 110 * z, -52), (90 + 110 * z, -52), (60 + 110 * z, 0), (10 + 110 * z, 0)]), plano(cr, INK)) for z in range(5)]
@esc3
def cierre(cr, t, i, u, du):
    if i == 0:
        a = ease((u - du * .58) / .7)
        with cam(cr, u, du, 1000, 600, 1.04, .12):
            capa(cr, cocina, S); rey(cr, 500, 990, .98, "normal", (.9, .1), t, md=(210, -380)); caja(cr, 860, 800, 900, 60, 14); vol(cr, (190, 116, 60), 12); caja(cr, 920, 856, 50, 260, 8); vol(cr, (150, 84, 50), 9); caja(cr, 1650, 856, 50, 260, 8); vol(cr, (150, 84, 50), 9); vaso(cr, 1290, 802, 1.7, .8, AGUA, "feliz", t, (-.7, 0))
            if a > 0:
                x0 = lerp(2100, 960, a); cr.save(); cr.rectangle(x0, -200, W, H + 500); cr.clip(); cielo(cr, "ocaso", 520); ola(cr, 600, t, "ocaso", 12); balsa(cr, 1470, 880, .8, t, None, True, lambda c: yo(c, t, "agotado", (-.6, .2), mi=(-110, -360), gi="agarra")); vaso(cr, 1470 - 100 * .64, 880 - 350 * .62, .3, .7, AGUA, None, t); ola(cr, 950, t, "ocaso", 18, 3); cr.restore(); linea(cr, [(x0, -200), (x0, H + 200)], 26); linea(cr, [(x0, -200), (x0, H + 200)], 12, BLANCO)
        rot(cr, "1 VASO" if a < .5 else "1 DÍA", u - (0 if a < .5 else du * .58 + .35), .5 if a < .5 else .1, 480 if a >= .5 else 800, 130, 120)
    else:
        f = max(du - 6.0, 2.5); k = 0 if u < f * .36 else 1 if u < f * .5 else 2 if u < f * .72 else 3
        with cam(cr, u, du, 960, 600, 1.03, .06):
            capa(cr, dormitorio, S, False, (60, 170, 190)); X = 900
            if k == 0: q = ease((u - .8) / .8); rey(cr, X, 990, 1.0, "grito" if q > .3 else "agotado", (0, -.4), t, organo="feliz", mi=(-200, -470) if q > .3 else (-150, -250), md=(60, -440) if q > .3 else (150, -250), **CAMI)
            elif k == 1: y = 990 - 110 * abs(math.sin(u * 9)); sombra(cr, X, 990, 120); rey(cr, X, y, 1.0, "susto", (0, -.3), t, organo="susto", sombra_=False, **CAMI); bocadillo(cr, "¡HIP!", 1330, 330, 130, r_(u, f * .36, .2), (-170, 140))
            elif k == 2: rey(cr, X + 5 * math.sin(t * 44), 990, 1.0, "susto", (.8, .2), t, organo="susto", mi=(-200, -350), md=(220, -350), **CAMI); [linea(cr, [(X + sg * (95 + 24 * z), 640 + 14 * z), (X + sg * (100 + 26 * z), 600 + 12 * z)], 8, (120, 30, 60)) for sg in (-1, 1) for z in range(5)]
            else: q = math.sin(t * 2); rey(cr, X, 990, .95, "duda", (.8, -.4), t, organo="chulo", mi=(-150, -260), md=(80, -440), gd="puño", **CAMI); cerebro(cr, 1370, 520, 1.1, t, "picaro", (-.7, 0)); poli(cr, [(1290, 420), (1270, 300), (1330, 350), (1370, 280), (1410, 350), (1470, 300), (1450, 420)]); vol(cr, (255, 200, 20), 10)
        if u < f + .4: rot(cr, ("BOSTEZO", "HIPO", "PIEL DE GALLINA", "¿QUIÉN MANDA?")[k], u - f * (0, .36, .5, .72)[k], 1.0 if k == 0 else .25, 760, 130, 100)
