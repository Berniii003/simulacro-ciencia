"""GOLPE MAESTRO · Largo L2: el robo del Centro del Diamante de Amberes (15-16 de febrero de 2003). Estilo VIVO.
Hilo visual propio: el `tablero` de diez candados que se van abriendo y Salami, el medio bocadillo que lo ve todo y carga con la culpa."""
from vivo_fondos import *
import golpe as G
NAME = "L2_amberes"; GIRO = "h1"; CLAVE = {}; VIVO = True
CAPITULOS = {"f1": "La basura", "a1": "El inquilino", "b1": "Diez barreras", "c1": "La Escuela de Turín", "d1": "Laca para el pelo", "e1": "La noche", "g1": "109 cajas", "h1": "Sacar la basura", "i1": "El chivato", "j1": "La vuelta", "m1": "El último cuento"}
MUSICA = {"f1": "misterio", "f4": "tension", "f6": "misterio", "b1": "tension", "b7": "misterio", "d1": "misterio", "d8": "tension", "e5": "misterio", "e7": "tension", "e10": "silencio", "e11": "misterio", "g1": "fuga", "g4": "misterio", "g6": "fuga", "h1": "misterio", "h3": "fuga", "h6": "misterio", "i5": "silencio", "i6": "misterio", "j1": "tension", "j4": "misterio", "k1": "triste", "m1": "misterio", "m5": "triste", "m6": "misterio"}
S = math.sin; C = math.cos
# ---------- reparto: cada uno con su color de ropa ----------
def _brazos(k):
    """Si el dibujo no dice hacia dónde doblan los codos: hacia fuera, también con las manos en alto (así no tapan la cara). El paso es suave para que no salten."""
    if "codos" in k: return k
    f = lambda m, sg: 1 if m[0] * sg < -30 else 1 - 2 * ease((-m[1] - 385) / 60)
    return {**k, "codos": (f(k.get("mi", (-150, -250)), -1), -f(k.get("md", (150, -250)), 1))}
def quien(**b): return lambda cr, x, y, e=1.1, expr="normal", mira=(0, 0), t=0.0, **k: persona(cr, x, y, e, expr, mira, t, **_brazos({**b, **k}))
_maestro = maestro
def maestro(cr, x, y, e=1.0, expr="picaro", mira=(0, 0), t=0.0, **k): _maestro(cr, x, y, e, expr, mira, t, **_brazos(k))
noto = quien(pelo=(120, 116, 134), ropa=(24, 160, 110), pant=(40, 60, 90))
genio = quien(pelo=(60, 40, 40), peinado="rizos", gafas=True, ropa=(40, 120, 240))
monstruo = quien(pelo=(70, 40, 34), barba=True, ropa=(240, 110, 30), ancho=1.35, piel=(240, 176, 130))
rapido = quien(pelo=(240, 200, 90), ropa=(255, 206, 40), pant=(90, 90, 160))
guardia = quien(gorro="policia", cg=(120, 74, 50), ropa=(176, 116, 70), bigote=True, pelo=(60, 40, 40))
poli_ = quien(gorro="policia", ropa=(40, 100, 220), cg=(30, 70, 190))
poli2 = quien(gorro="policia", ropa=(40, 100, 220), cg=(30, 70, 190), piel=(150, 96, 70), pelo=(30, 20, 24), bigote=True)
august = quien(gorro="gorra", cg=(60, 140, 70), pelo=(236, 236, 240), barba=True, ropa=(170, 110, 60), pant=(70, 90, 70))
jefa = quien(peinado="moño", pelo=(180, 60, 50), ropa=(230, 70, 140), falda=(230, 70, 140), gafas=True, pant=PIEL)
juez = quien(peinado="rizos", pelo=(244, 244, 250), ropa=(60, 36, 90), pant=(60, 36, 90))
comer = quien(gorro="chistera", cg=(50, 40, 80), ropa=(130, 60, 150), bigote=True, pelo=(40, 30, 40))
abu = [quien(pelo=(236, 236, 240), peinado="calvo", bigote=True, ropa=(150, 60, 70)), quien(pelo=(220, 220, 230), barba=True, gorro="boina", cg=(110, 90, 70), ropa=(90, 130, 70)), quien(pelo=(240, 240, 246), gafas=True, ropa=(70, 90, 170))]
def rey_(cr, x, y, e=1.1, t=0.0, **k):
    """El Rey de las Llaves: nadie sabe quién es, así que es una sombra con boina, dos ojos y un signo de interrogación."""
    persona(cr, x, y, e, "picaro", (S(t * 1.4) * .6, 0), t, **{**dict(piel=(70, 50, 110), pelo=(50, 34, 84), gorro="boina", cg=(50, 34, 84), ropa=(60, 42, 98), pant=(44, 30, 78), zap=(30, 20, 56)), **k}); texto(cr, "?", x, y - 215 * e, 110 * e, "golpe")
UP = dict(mi=(-200, -560), md=(200, -560)); JARRAS = dict(mi=(-84, -200), md=(84, -200), codos=(1, -1))
def cam(cr, t, d, z=1.03, z1=1.09, x=960, y=560, giro=0.0): return camara(cr, lerp(z, z1, ease(t / d)), x, y, giro)
def rot(cr, s, x, y, tam, t, t0=.2, g=-.03, maxw=None): rotulo(cr, s, x, y, tam, "golpe", g, (t - t0) / .3, maxw)
# ---------- objetos ----------
GC = ((120, 235, 255), (255, 130, 200), (130, 255, 170), (255, 220, 90), (190, 150, 255))
def destello(cr, x, y, r, k=1.0):
    if k <= .02: return
    poli(cr, [(x + math.cos(i * TAU / 8) * r * k * (1 if i % 2 == 0 else .22), y + math.sin(i * TAU / 8) * r * k * (1 if i % 2 == 0 else .22)) for i in range(8)]); plano(cr, BLANCO, 0, .95)
def gema(cr, x, y, e=1.0, c=GC[0], r=0.0, t=None, w=8):
    with en(cr, x, y, e, r):
        poli(cr, [(-60, -20), (-34, -54), (34, -54), (60, -20), (0, 58)]); vol(cr, c, w); [linea(cr, p, 4, osc(c, .35), .8) for p in ([(-58, -20), (58, -20)], [(-34, -52), (-18, -20), (0, 54)], [(34, -52), (18, -20), (0, 54)], [(-18, -20), (0, -52), (18, -20)])]
        if t is not None: destello(cr, 30, -44, 34, max(0, S(t * 3.4 + x)))
def lingote(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): poli(cr, [(-70, 24), (-50, -24), (50, -24), (70, 24)]); vol(cr, (255, 196, 30), 7); poli(cr, [(-44, 10), (-34, -10), (34, -10), (44, 10)]); plano(cr, (255, 232, 130), 3)
def gemas(cr, x, y, w, n, seed=1, e=.5, t=0.0, oro=0):
    g = np.random.default_rng(seed)
    for i in range(n): a, b, r = x + g.uniform(-.5, .5) * w, y + g.uniform(-22, 22), g.uniform(-.7, .7); (lingote(cr, a, b, e, r) if i < oro else gema(cr, a, b, e * g.uniform(.7, 1.15), GC[i % 5], r, t + i, 6))
def salami(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, r=0.0, brazos=None, mord=True, sombra_=True):
    """Salami, el medio bocadillo. (x, y) = base. brazos = ((xi, yi), (xd, yd)) relativos a la base."""
    P = (240, 172, 84); by = 3 * S(t * 5)
    with en(cr, x, y, e, r):
        if sombra_: sombra(cr, 0, 0, 190)
        if brazos: [(tubo(cr, [(sg * 130, -90), ((sg * 130 + b[0]) / 2 + sg * 20, (b[1] - 90) / 2 + 20), b], 24, P, 6), mano(cr, b[0], b[1], -TAU / 4, "abierta", BLANCO, .8, sg)) for sg, b in zip((-1, 1), brazos)]
        caja(cr, -160, -58, 310, 58, 26); vol(cr, P, 9)
        suave(cr, [(-168, -62), (-120, -46), (-70, -66), (-20, -46), (40, -66), (90, -46), (160, -64), (150, -86), (-160, -86)]); vol(cr, (90, 200, 80), 7)
        [(elipse(cr, -116 + 66 * i, -84, 46, 22), vol(cr, (214, 56, 66), 7), [(elipse(cr, -116 + 66 * i + q, -84 + p, 6, 4), plano(cr, (255, 220, 210))) for q, p in ((-20, -3), (4, 6), (22, -5))]) for i in range(5)]
        cr.move_to(-172, -94 + by); cr.curve_to(-184, -270 + by, 150, -270 + by, 158, -170 + by)
        if mord: cr.curve_to(110, -176 + by, 104, -140 + by, 134, -132 + by); cr.curve_to(100, -120 + by, 112, -96 + by, 140, -94 + by)
        else: cr.curve_to(166, -130 + by, 164, -110 + by, 156, -94 + by)
        cr.close_path(); vol(cr, P, 10); [linea(cr, [(q, p + by), (q + 22, p - 9 + by)], 6, cla(P, .6)) for q, p in ((-120, -186), (-60, -212), (10, -216), (70, -200))]
        ojos(cr, -22, -152 + by, 27, expr, mira, t, P); boca(cr, -20, -106 + by, 22, expr, t)
def bolsa(cr, x, y, e=1.0, r=0.0, t=0.0, expr=None, mira=(0, 0), c=(70, 60, 110)):
    """Bolsa de basura; (x, y) = base."""
    k = 1 + .025 * S(t * 4)
    with en(cr, x, y, e, r):
        cr.scale(1 / k, k); suave(cr, [(-40, -330), (-70, -262), (-170, -200), (-196, -90), (-150, 0), (0, 10), (150, 0), (196, -90), (170, -200), (70, -262), (40, -330)]); vol(cr, c, 11); suave(cr, [(-30, -300), (-84, -386), (-10, -350), (40, -400), (34, -300)]); vol(cr, c, 9); caja(cr, -46, -304, 92, 26, 12); vol(cr, ROJO, 7)
        [linea(cr, p, 7, cla(c, .45), .8, True) for p in ([(-130, -170), (-146, -110), (-128, -60)], [(-60, -240), (-80, -200), (-76, -170)], [(110, -190), (134, -130), (120, -80)])]
        if expr: ojos(cr, 0, -150, 32, expr, mira, t, c); boca(cr, 0, -84, 28, expr, t)
def hoja(cr, x, y, w, h, r=0.0, tit=None, n=5, c=BLANCO, e=1.0, ct=ROJO, tam=44):
    with en(cr, x, y, e, r):
        cr.save(); cr.translate(8, 14); caja(cr, -w / 2, -h / 2, w, h, 8); col(cr, INK, .3); cr.fill(); cr.restore(); caja(cr, -w / 2, -h / 2, w, h, 8); vol(cr, c, 8, som=.1, d=.05); y0 = -h / 2 + 30
        if tit: texto(cr, tit, 0, -h / 2 + tam * .95, tam, "golpe", ct, borde=0, fondo=0, maxw=w * .86); y0 = -h / 2 + tam * 1.9
        for i in range(n): yy = y0 + i * (h / 2 - 24 - y0) / max(n, 1); linea(cr, [(-w * .38, yy), (w * (.38 if i % 3 else .16), yy)], 6, (150, 146, 180))
def candado(cr, x, y, e=1.0, k=0.0, c=(255, 196, 30), t=0.0):
    """k = 0 cerrado, 1 abierto."""
    with en(cr, x, y, e):
        with en(cr, 34, -20 - 16 * k, 1, .75 * k):
            for w, q in ((34, INK), (18, METAL)): cr.new_path(); cr.move_to(-68, 10); cr.line_to(-68, -34); cr.arc(-34, -34, 34, TAU / 2, 0); cr.line_to(0, 10); col(cr, q); cr.set_line_width(w); cr.stroke()
        c = mez(c, (90, 210, 110), k); caja(cr, -58, -16, 116, 92, 16); vol(cr, c, 8); elipse(cr, 0, 22, 13, 13); plano(cr, INK); linea(cr, [(0, 24), (0, 50)], 12)
def tablero(cr, n, t=9.0, x=900, y=120, e=1.0):
    """Los diez candados: n abiertos (el último se está abriendo)."""
    with en(cr, x, y, e):
        caja(cr, -560, -84, 1120, 172, 26); vol(cr, (120, 40, 90), 12, d=.05); caja(cr, -544, -68, 1088, 140, 18); vol(cr, (74, 26, 74), 6, d=.05); [candado(cr, -486 + 108 * i, -4 + (6 * S(t * 26) * (1 - clamp(t / .5)) if i == n - 1 else 0), .72, 1.0 if i < n - 1 else rebote((t - .15) / .3) if i == n - 1 and t > .15 else 0.0) for i in range(10)]
def dial(cr, x, y, e=1.0, a=0.0, num=True):
    with en(cr, x, y, e):
        elipse(cr, 0, 0, 130, 130); vol(cr, (190, 200, 230), 11)
        with en(cr, 0, 0, 1, a):
            [linea(cr, [(C(i * TAU / 40) * (100 if i % 4 else 90), S(i * TAU / 40) * (100 if i % 4 else 90)), (C(i * TAU / 40) * 116, S(i * TAU / 40) * 116)], 5) for i in range(40)]
            if num: [texto(cr, str(i * 10), C(i * TAU / 10 - TAU / 4) * 74, S(i * TAU / 10 - TAU / 4) * 74, 24, "golpe", INK, borde=0, fondo=0) for i in range(10)]
            elipse(cr, 0, 0, 50, 50); vol(cr, (60, 50, 90), 8); caja(cr, -12, -46, 24, 92, 10); vol(cr, AMARILLO, 6)
        poli(cr, [(-14, -150), (14, -150), (0, -122)]); vol(cr, ROJO, 5)
def llave(cr, x, y, e=1.0, r=0.0, c=(255, 196, 30), larga=360):
    with en(cr, x, y, e, r):
        for w, q in ((40, INK), (24, c)): linea(cr, [(0, 0), (larga, 0)], w, q)
        [(caja(cr, larga - 100 + 44 * i, 6, 26, 44 + 14 * (i % 2), 5), vol(cr, c, 7)) for i in range(3)]; caja(cr, 60, -24, 26, 48, 8); vol(cr, c, 7); elipse(cr, -40, 0, 66, 60); vol(cr, c, 9); elipse(cr, -40, 0, 30, 26); plano(cr, (90, 40, 90), 7)
def puerta(cr, x, y, e=1.0, k=0.0, giro=0.0, dentro=True):
    """Puerta acorazada: 560×680 con la base en (x, y). k = 0 cerrada, 1 abierta del todo (gira hacia la izquierda)."""
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 420); caja(cr, -360, -760, 720, 764, 22); vol(cr, (120, 130, 180), 13, d=.05); [(elipse(cr, sg * 326, -700 + 105 * i, 14, 14), vol(cr, AMARILLO, 5)) for sg in (-1, 1) for i in range(7)]
        caja(cr, -290, -690, 580, 690, 10); vol(cr, (30, 24, 70), 10, brillo=False)
        if k > .02:
            cr.save(); caja(cr, -286, -686, 572, 686, 10); cr.clip(); halo(cr, 0, -340, 460, (120, 230, 255), .95); [(caja(cr, -270 + 94 * i, -640 + 92 * j, 84, 80, 6), vol(cr, (150, 176, 226), 5), elipse(cr, -206 + 94 * i, -600 + 92 * j, 7, 7), plano(cr, AMARILLO)) for i in range(6) for j in range(6)]; cr.restore(); cr.new_path()
        a = k * 1.9; cr.save(); cr.translate(-290, 0); f = C(a); cr.scale(f if abs(f) > .05 else .05, 1); caja(cr, 0, -690, 580, 690, 14); vol(cr, (170, 184, 226), 12, d=.05); caja(cr, 34, -654, 512, 616, 12); vol(cr, (140, 154, 206), 8, d=.04)
        [(elipse(cr, 60 + 460 * a_, -626 + 560 * b_, 13, 13), vol(cr, AMARILLO, 5)) for a_ in (0, 1) for b_ in (0, .33, .66, 1)]; dial(cr, 290, -500, .74, giro)
        with en(cr, 290, -240, 1, giro * .6): [linea(cr, [(0, 0), (C(q) * 150, S(q) * 150)], w, c) for w, c in ((38, INK), (22, AMARILLO)) for q in [TAU * i / 5 for i in range(5)]]; [(elipse(cr, C(TAU * i / 5) * 150, S(TAU * i / 5) * 150, 24, 24), vol(cr, ROJO, 7)) for i in range(5)]; elipse(cr, 0, 0, 52, 52); vol(cr, AMARILLO, 9)
        elipse(cr, 470, -240, 26, 26); vol(cr, (60, 50, 90), 6); caja(cr, 463, -244, 14, 34, 4); plano(cr, INK); cr.restore()
def sensor(cr, x, y, e=1.0, tipo="calor", expr="normal", mira=(0, 0), t=0.0, r=0.0, alarma=False):
    """Un sensor con cara: calor (rojo), luz (amarillo), golpes (morado), imán, movimiento (azul)."""
    c = dict(calor=(250, 90, 60), luz=(255, 210, 50), golpes=(170, 100, 230), movimiento=(60, 170, 250))[tipo]
    with en(cr, x + (6 * S(t * 60) if alarma else 0), y, e, r):
        if alarma: halo(cr, 0, 0, 330, ROJO, .5 + .4 * S(t * 20)); [tiembla(cr, 0, 0, 160, a, a + 1.0, 2, AMARILLO) for a in (-.5, 2.64)]
        caja(cr, -28, -170, 56, 70, 8); vol(cr, METAL, 7); caja(cr, -116, -110, 232, 210, 44); vol(cr, (240, 242, 252), 11); caja(cr, -94, -88, 188, 166, 34); vol(cr, c, 8); ojos(cr, 0, -24, 32, expr, mira, t, c); boca(cr, 0, 40, 26, expr, t)
        with en(cr, 0, -122): (elipse(cr, 0, 0, 20, 20), vol(cr, ROJO if alarma or S(t * 6) > 0 else (120, 40, 60), 6))
def laca(cr, x, y, e=1.0, r=0.0, k=0.0, t=0.0):
    """Bote de laca; k = intensidad del chorro (sale hacia la derecha)."""
    with en(cr, x, y, e, r):
        if k > 0:
            g = np.random.default_rng(3)
            for i in range(16): f = (t * 1.7 + i / 16) % 1; elipse(cr, 60 + 330 * f, -176 + g.uniform(-.5, .5) * 210 * f, 14 + 46 * f, 12 + 40 * f); plano(cr, (255, 240, 255), 0, .75 * k * (1 - f))
        caja(cr, -46, -130, 92, 250, 20); vol(cr, (255, 90, 170), 10); caja(cr, -46, -40, 92, 80, 4); vol(cr, BLANCO, 6); texto(cr, "LACA", 0, 0, 40, "golpe", (200, 40, 130), borde=0, fondo=0); caja(cr, -34, -164, 68, 40, 10); vol(cr, METAL, 8); caja(cr, -22, -196, 52, 38, 10); vol(cr, (255, 210, 60), 8); elipse(cr, 30, -178, 7, 7); plano(cr, INK)
def cinta(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): elipse(cr, 0, 0, 90, 90); vol(cr, (190, 196, 214), 10); elipse(cr, 0, 0, 52, 52); vol(cr, (240, 190, 120), 8); elipse(cr, 0, 0, 36, 36); plano(cr, (70, 40, 90), 6); caja(cr, 40, 58, 130, 32, 4); vol(cr, (200, 206, 224), 7)
def escoba(cr, x, y, e=1.0, r=0.0):
    """Palo de escoba con un bloque de corcho blanco en la punta (hacia arriba)."""
    with en(cr, x, y, e, r): [linea(cr, [(0, 0), (0, -470)], w, c) for w, c in ((34, INK), (20, (220, 150, 80)))]; caja(cr, -120, -640, 240, 190, 18); vol(cr, (250, 252, 255), 10); [(elipse(cr, -90 + 30 * (i % 7), -610 + 34 * (i // 7), 7, 7), plano(cr, (206, 214, 236))) for i in range(28)]
def extintor(cr, x, y, e=1.0, k=0.0, t=0.0):
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 150); caja(cr, -100, -400, 200, 400, 60); vol(cr, ROJO, 11); caja(cr, -34, -450, 68, 62, 10); vol(cr, METAL, 8); linea(cr, [(20, -440), (110, -470)], 26); linea(cr, [(20, -440), (110, -470)], 13, METAL); tubo(cr, [(-30, -430), (-170, -420), (-150, -240)], 22, (50, 40, 70), 6)
        if k > .02: caja(cr, -78, -330, 156, 250 * k, 14); vol(cr, (40, 26, 66), 8, brillo=False)
        if k > .8:
            for sg in (-1, 1):
                with en(cr, sg * 36, -256, 1, t * 5): elipse(cr, 0, 0, 32, 32); vol(cr, (230, 230, 244), 6); [linea(cr, [(0, 0), (C(q) * 26, S(q) * 26)], 6) for q in (0, 2.1, 4.2)]
            caja(cr, -54, -190, 108, 80, 6); vol(cr, (100, 230, 255), 6); dial(cr, 0, -150, .24, t, False)
        else: caja(cr, -70, -260, 140, 110, 8); vol(cr, BLANCO, 6); texto(cr, "FUEGO", 0, -206, 46, "golpe", ROJO, borde=0, fondo=0)
def iman(cr, x, y, e=1.0, r=0.0, expr=None, t=0.0):
    with en(cr, x, y, e, r):
        for w, c in ((92, INK), (72, ROJO)): cr.new_path(); cr.move_to(-90, 110); cr.line_to(-90, 0); cr.arc(0, 0, 90, TAU / 2, 0); cr.line_to(90, 110); cr.set_line_cap(cairo.LINE_CAP_BUTT); col(cr, c); cr.set_line_width(w); cr.stroke()
        cr.set_line_cap(cairo.LINE_CAP_ROUND); [(caja(cr, sg * 90 - 42, 90, 84, 62, 6), vol(cr, (240, 244, 255), 9)) for sg in (-1, 1)]
        if expr: ojos(cr, 0, -88, 24, expr, (0, 0), t, ROJO)
def manivela(cr, x, y, e=1.0, r=0.0, t=0.0):
    """El aparato casero para reventar cerraduras: cuerpo, punta y manivela."""
    with en(cr, x, y, e, r):
        [linea(cr, [(-160, 0), (-330, 0)], w, c) for w, c in ((34, INK), (20, METAL))]; caja(cr, -170, -80, 250, 160, 24); vol(cr, (60, 190, 170), 11); [(elipse(cr, -140 + 190 * a, -52 + 104 * b, 11, 11), vol(cr, AMARILLO, 4)) for a in (0, 1) for b in (0, 1)]
        with en(cr, -46, 0, 1, t * 7): [linea(cr, [(0, 0), (0, -150)], w, c) for w, c in ((38, INK), (22, METAL))]; elipse(cr, 0, 0, 34, 34); vol(cr, METAL, 8); caja(cr, -30, -190, 60, 60, 18); vol(cr, ROJO, 8)
def cajita(cr, x, y, e=1.0, k=0.0, let="ABC", dentro=None):
    """Caja de seguridad en primer plano, 520×340; k = abierta."""
    with en(cr, x, y, e):
        caja(cr, -280, -190, 560, 380, 20); vol(cr, (110, 124, 176), 13, d=.05); caja(cr, -256, -166, 512, 332, 12); vol(cr, (30, 22, 66), 8, brillo=False)
        if k > .02 and dentro: cr.save(); caja(cr, -250, -160, 500, 320, 10); cr.clip(); halo(cr, 0, 40, 260, AMARILLO, .8); dentro(cr); cr.restore(); cr.new_path()
        cr.save(); cr.translate(-256, 0); f = C(k * 1.95); cr.scale(f if abs(f) > .05 else .05, 1); caja(cr, 0, -166, 512, 332, 12); vol(cr, (180, 194, 232), 10, d=.05); elipse(cr, 110, 0, 50, 50); vol(cr, AMARILLO, 8); elipse(cr, 110, -10, 13, 13); plano(cr, INK); caja(cr, 103, -8, 14, 36, 4); plano(cr, INK)
        if f > .3: [(caja(cr, 210 + 88 * i, -56, 78, 112, 10), vol(cr, BLANCO, 7), texto(cr, q, 249 + 88 * i, 0, 78, "golpe", (60, 40, 110), borde=0, fondo=0)) for i, q in enumerate(let)]
        cr.restore()
def maleta(cr, x, y, e=1.0, r=0.0, c=(255, 120, 60)):
    with en(cr, x, y, e, r):
        cr.new_sub_path(); cr.arc(0, -290, 50, TAU / 2, 0); col(cr, INK); cr.set_line_width(32); cr.stroke_preserve(); col(cr, (120, 60, 50)); cr.set_line_width(16); cr.stroke(); caja(cr, -200, -290, 400, 280, 36); vol(cr, c, 11); [linea(cr, [(-120 + 80 * i, -276), (-120 + 80 * i, -26)], 6, osc(c, .35)) for i in range(4)]
        elipse(cr, -90, -170, 46, 46); vol(cr, AMARILLO, 6); suave(cr, [(30, -120), (90, -190), (150, -130), (90, -70)]); vol(cr, (80, 210, 200), 6); [(elipse(cr, sg * 150, 0, 22, 22), vol(cr, (50, 40, 70), 6)) for sg in (-1, 1)]
def telefono(cr, x, y, e=1.0, r=0.0): 
    with en(cr, x, y, e, r): caja(cr, -24, -62, 48, 124, 14); vol(cr, (50, 44, 80), 7); caja(cr, -16, -50, 32, 44, 5); vol(cr, (140, 240, 170), 4); caja(cr, 8, -86, 12, 30, 5); vol(cr, (50, 44, 80), 5)
def sobre(cr, x, y, e=1.0, r=0.0, s=None):
    with en(cr, x, y, e, r): caja(cr, -150, -95, 300, 190, 8); vol(cr, (255, 236, 190), 8, som=.15); linea(cr, [(-146, -90), (0, 20), (146, -90)], 6); (gema(cr, -90, 56, .4), texto(cr, s, 24, 58, 34, "golpe", (60, 40, 130), borde=0, fondo=0, maxw=200)) if s else gema(cr, 0, -10, .6)
def rollo(cr, pts, t=0.0, w=22): linea(cr, pts, w + 10, INK, curva=True); linea(cr, pts, w, (90, 60, 80), curva=True); linea(cr, pts, 5, (200, 150, 170), .8, curva=True)
def comadreja(cr, x, y, e=1.0, t=0.0, c=(200, 120, 60), ex=1, expr="feliz"):
    b = 10 * S(t * 7)
    with en(cr, x, y, e, 0, ex):
        sombra(cr, 0, 4, 150); tubo(cr, [(-120, -60), (-210, -90 - b), (-260, -40 - 2 * b)], 30, osc(c, .15), 7); [tubo(cr, [(q, -50), (q + 6, -26), (q + 10 * S(t * 9 + q), -8)], 22, c, 6) for q in (-110, -70, 50, 90)]; tubo(cr, [(-120, -70), (0, -104 - b), (110, -80)], 78, c, 9); tubo(cr, [(100, -90), (130, -140), (140, -170)], 56, c, 8)
        [(elipse(cr, 150 + sg * 42, -238, 18, 18), vol(cr, c, 6)) for sg in (-1, 1)]; elipse(cr, 152, -196, 66, 54); vol(cr, c, 9); elipse(cr, 176, -172, 38, 26); vol(cr, BLANCO, 6); elipse(cr, 196, -186, 10, 8); plano(cr, INK); ojos(cr, 156, -206, 17, expr, (.4, 0), t, c); boca(cr, 178, -162, 13, expr, t)
def edificio(cr, x, y, e=1.0, noche=False, plantas=6, corte=False):
    """Centro del Diamante por fuera: bloque de oficinas con una gema en la azotea; base en (x, y)."""
    with en(cr, x, y, e):
        h = plantas * 92 + 130; caja(cr, -270, -h, 540, h, 8); vol(cr, (150, 160, 214) if not noche else (90, 90, 160), 12, d=.05)
        for j in range(plantas):
            for i in range(5): caja(cr, -240 + 98 * i, -h + 30 + 92 * j, 82, 62, 6); vol(cr, (255, 226, 120) if noche and (i * 3 + j * 5) % 11 == 0 else (60, 60, 130) if noche else (130, 220, 255), 6)
        caja(cr, -80, -108, 160, 108, 6); vol(cr, (50, 40, 90), 8); linea(cr, [(0, -104), (0, -2)], 6, METAL); caja(cr, -170, -156, 340, 50, 8); vol(cr, (92, 18, 60), 7); texto(cr, "DIAMANTE", 0, -131, 40, "golpe", AMARILLO, borde=0, fondo=0); gema(cr, 0, -h - 60, 1.3)
def reloj(cr, x, y, r, h, c=BLANCO):
    with en(cr, x, y, r / 100):
        elipse(cr, 0, 0, 112, 112); vol(cr, (244, 178, 30), 10); elipse(cr, 0, 0, 92, 92); vol(cr, c, 7, som=.12); [linea(cr, [(C(i * TAU / 12) * 74, S(i * TAU / 12) * 74), (C(i * TAU / 12) * 84, S(i * TAU / 12) * 84)], 7) for i in range(12)]
        a = h / 12 * TAU - TAU / 4; b = (h % 1) * TAU - TAU / 4; linea(cr, [(0, 0), (C(a) * 46, S(a) * 46)], 13); linea(cr, [(0, 0), (C(b) * 70, S(b) * 70)], 8, ROJO); elipse(cr, 0, 0, 9, 9); plano(cr, INK)
def calendario(cr, x, y, e, mes, dia, r=0.0, c=ROJO):
    with en(cr, x, y, e, r): caja(cr, -190, -220, 380, 440, 20); vol(cr, BLANCO, 11, som=.12); caja(cr, -190, -220, 380, 120, 20); vol(cr, c, 10); texto(cr, mes, 0, -158, 76, "golpe", BLANCO, maxw=330); texto(cr, dia, 0, 60, 240, "golpe", (60, 40, 110), borde=0, fondo=0, maxw=340); [(caja(cr, q - 12, -256, 24, 66, 10), vol(cr, METAL, 7)) for q in (-100, 100)]
def flexo(cr, x, y, x1, y1):
    """Foco de interrogatorio desde (x, y) hacia (x1, y1)."""
    a = math.atan2(y1 - y, x1 - x); L = math.hypot(x1 - x, y1 - y) * 1.35; poli(cr, [(x + C(a + 1.57) * 50, y + S(a + 1.57) * 50), (x + C(a - 1.57) * 50, y + S(a - 1.57) * 50), (x + C(a - .33) * L, y + S(a - .33) * L), (x + C(a + .33) * L, y + S(a + .33) * L)]); col(cr, (255, 244, 170), .42); cr.fill()
    linea(cr, [(x, y), (x + 10, -40)], 14)
    with en(cr, x, y, 1, a): poli(cr, [(-60, -34), (50, -78), (50, 78), (-60, 34)]); vol(cr, (40, 170, 160), 9); elipse(cr, 52, 0, 18, 74); vol(cr, (255, 250, 200), 7)
def oscuro(cr, a, x=None, y=None, r=400):
    """Oscurece el plano; si hay (x, y), deja un hueco de luz."""
    cr.new_path(); cr.rectangle(-W, -H, 3 * W, 3 * H)
    if x is None: col(cr, (16, 8, 50), a); cr.fill(); return
    g = cairo.RadialGradient(x, y, r * .55, x, y, r); g.add_color_stop_rgba(0, .06, .03, .2, 0); g.add_color_stop_rgba(1, .06, .03, .2, a); cr.set_source(g); cr.fill()
def rojo(cr, t): cr.new_path(); cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, ROJO, .16 + .16 * S(t * 16)); cr.fill()
def autobus(cr, x, y, e=1.0, t=0.0, gente=()):
    """Autobús rojo de dos pisos."""
    with en(cr, x, y + 3 * S(t * 22), e):
        sombra(cr, 0, 10, 520); caja(cr, -470, -590, 940, 540, 50); vol(cr, (230, 36, 50), 13, d=.06)
        for j in (0, 1):
            for i in range(5): caja(cr, -430 + 168 * i, -550 + 250 * j, 148, 130, 14); vol(cr, (150, 225, 255), 8, som=.15)
        for i, (n, ex) in enumerate(gente): cr.save(); caja(cr, -426 + 168 * n, -546, 140, 122, 12); cr.clip(); abu[i % 3](cr, -356 + 168 * n, -170, .62, ex, (.5, 0), t + i, sombra_=False); cr.restore(); cr.new_path()
        caja(cr, -470, -400, 940, 60, 0); vol(cr, (250, 214, 120), 8, som=0); caja(cr, 300, -290, 110, 230, 10); vol(cr, (60, 60, 120), 8); elipse(cr, 460, -110, 16, 22); vol(cr, (255, 246, 170), 6)
        for q in (-290, 220):
            elipse(cr, q, -44, 70, 70); vol(cr, (50, 40, 70), 10)
            with en(cr, q, -44, 1, t * 8): elipse(cr, 0, 0, 32, 32); vol(cr, METAL, 7); linea(cr, [(-26, 0), (26, 0)], 6); linea(cr, [(0, -26), (0, 26)], 6)
def patrulla(cr, x, y, e, t, flip=False):
    k = S(t * 18) > 0; halo(cr, x, y - 250 * e, 260 * e, ROJO if k else AZUL, .7); auto(cr, x, y, e, (40, 100, 220), t, flip, BLANCO)
    with en(cr, x, y, e): [(caja(cr, q, -236, 44, 32, 8), vol(cr, c, 6)) for q, c in ((-54, ROJO if k else (120, 30, 40)), (-6, (40, 70, 140) if k else (90, 190, 255)))]
def hojas_caen(cr, t, n=12, c=((230, 130, 40), (240, 180, 60), (214, 80, 50))):
    for i in range(n): f = (t * .12 + i * .137) % 1; x = (i * 211 + 90 * S(t * 1.6 + i)) % 1920; y = -60 + 1200 * f; k = 14 * S(t * 3 + i); suave(cr, [(x - 24, y), (x, y - 13 - k * .4), (x + 26, y), (x, y + 13)]); plano(cr, c[i % 3], 4)
def vuelan(cr, t, n=9, seed=2, c=BLANCO):
    g = np.random.default_rng(seed)
    for i in range(n): x0, y0, v, s = g.uniform(0, 1920), g.uniform(100, 900), g.uniform(60, 190), g.uniform(.5, 1); hoja(cr, (x0 + v * t) % 2100 - 90, y0 + 50 * S(t * 2 + i), 120, 150, .5 * S(t * 2.2 + i), None, 4, c, s)

# ---------- 0 · arranque en frío: la basura ----------
BOL = (200, 184, 255)
def f_bosque(cr, t, d):
    with cam(cr, t, d, 1.02, 1.12, 960, 700): capa(cr, bosque); bolsa(cr, 960, 900, 1.05, .35, t); [hoja(cr, x, y, 110, 140, r + .06 * S(t * 3 + x), None, 4) for x, y, r in ((620, 900, .4), (1240, 880, -.5), (1420, 960, .2))]; salami(cr, 720, 1000, .62, "normal", (S(t * 2), 0), t, -.1)
    hojas_caen(cr, t)
def f_medio(cr, t, d):
    with cam(cr, t, d, 1.03, 1.12, 960, 760): capa(cr, bosque, blur=14); elipse(cr, 960, 960, 760, 90); plano(cr, (110, 66, 50), 8); salami(cr, 960, 950, 2.3, "susto" if t > d * .55 else "picaro", (S(t * 3), -.2), t, .03 * S(t * 2)); gotas(cr, 900, 470, t, 3, 1.4)
    hojas_caen(cr, t, 6)
def f_sobres(cr, t, d):
    with cam(cr, t, d): capa(cr, bosque); [sobre(cr, x, y, 1.1, r + .05 * S(t * 4 + x), s) for x, y, r, s in ((420, 880, -.2, None), (860, 960, .1, None), (1380, 890, .25, None))]; vuelan(cr, t, 8); salami(cr, 1120, 800, .7, "duda", (-1, .4), t)
def f_piedras(cr, t, d):
    capa(cr, bosque, blur=16); elipse(cr, 960, 950, 820, 130); plano(cr, (118, 72, 52), 8); gemas(cr, 1150, 930, 900, 13, 4, 1.0, t); q = 60 * S(t * 2); maestro(cr, 420 + q * .4, 1010, 1.25, "susto" if t > .7 else "duda", (1, .5), t, incl=.18, md=(330 + q, -330), mi=(-120, -190), gd="agarra", ad=0)
    x, y = 830 + q * 1.6, 640; linea(cr, [(x, y + 130), (x - 20, y + 210)], 40); linea(cr, [(x, y + 130), (x - 20, y + 210)], 24, MADERA); elipse(cr, x, y, 140, 140); col(cr, (200, 245, 255), .4); cr.fill_preserve(); col(cr, INK); cr.set_line_width(36); cr.stroke_preserve(); col(cr, AMARILLO); cr.set_line_width(20); cr.stroke(); gema(cr, x, y, 1.6, GC[2], .1 * S(t * 3), t)
def f_harto(cr, t, d):
    with cam(cr, t, d): capa(cr, bosque); [(caja(cr, x - 26, 860 + y, 52, 78, 8), vol(cr, c, 6)) for x, y, c in ((1180, 60, (230, 60, 60)), (1260, 10, (60, 150, 230)), (1560, 70, (90, 190, 90)))]; bolsa(cr, 1420, 950, 1.1, .1, t); august(cr, 700, 960, 1.22, "enfado", (1, .3), t, mi=(-84, -200), md=(230, -330 + 14 * S(t * 14)), gd="señala", codos=(1, -1), incl=.06); tiembla(cr, 700, 270, 190, -2.4, -.8, 2, ROJO)
def f_llama(cr, t, d):
    with cam(cr, t, d, 1.06, 1.14, 800, 500): capa(cr, bosque, blur=8); august(cr, 760, 1090, 1.5, "enfado" if S(t * 9) > -.3 else "grito", (.5, 0), t, md=(120, -520), gd="agarra", ad=-1.4, mi=(-230, -430 + 30 * S(t * 12))); telefono(cr, 948, 330, 1.3, .2)
    bocadillo(cr, "¡OTRA VEZ BASURA!", 1390, 260, 100, (t - .2) / .3, (-240, 150))
def f_corren(cr, t, d):
    with cam(cr, t, d, 1.05, 1.05): capa(cr, calle_amberes, dx=lerp(110, -110, t / d)); patrulla(cr, lerp(-500, 1500, t / d), 950, 1.6, t); patrulla(cr, lerp(-1100, 700, t / d), 1010, 1.7, t); [polvo(cr, lerp(-900, 1100, t / d) - 200 * i, 1000, (t * 2 + i * .3) % 1, .9) for i in range(3)]
def f_reventada(cr, t, d):
    with cam(cr, t, d, 1.04, 1.12): capa(cr, boveda, None, (40, 120, 140), True, 70); gemas(cr, 1000, 960, 1500, 16, 3, .6, t, 4); guardia(cr, 960, 960, 1.2, "panico", (S(t * 4), 0), t, mi=(-120, -540), md=(120, -540)); gotas(cr, 960, 190, t, 4, 1.4)
def f_diez(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 960, 980, .98, rebote(t / .5), t); maestro(cr, 380, 980, 1.1, "susto", (.8, -.4), t, mi=(-190, -300), md=(200, -520)); poli_(cr, 1560, 980, 1.08, "susto", (-.8, -.2), t, mi=(-100, -520), md=(100, -520))
    tablero(cr, min(10, int(t * 7)), t, 900, 130, .95)
def f_cien(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, (150, 60, 140), True, 60); gemas(cr, 960, 930, 1700, 40, 8, .8, t, 10); maestro(cr, 960, 1010, 1.05, "susto" if t < 1.2 else "feliz", (0, -.5), t, mi=(-240, -480 + 16 * S(t * 7)), md=(240, -480 - 16 * S(t * 7)))
    rot(cr, "100 MILLONES", 960, 130, 130, t, .25)
def f_lluvia(cr, t, d):
    capa(cr, boveda, None, (150, 60, 140), True, 60); g = np.random.default_rng(6)
    for i in range(34): f = (t * .9 + g.uniform(0, 1)) % 1; x, r = g.uniform(0, 1920), g.uniform(-2, 2); (lingote if i % 4 == 0 else lambda c, a, b, e, q, i=i: gema(c, a, b, e, GC[i % 5], q))(cr, x, -100 + 1250 * f * f, .95, r + t * 2)
    maestro(cr, 960, 1000, 1.25, "feliz", (S(t * 3), -.6), t, **UP)
def f_foco(cr, t, d):
    with cam(cr, t, d): capa(cr, comisaria, None, (70, 60, 150)); oscuro(cr, .75, 960, 640, 760); flexo(cr, 960, 90, 960, 700); caja(cr, 560, 850, 800, 60, 12); vol(cr, MADERA, 11); caja(cr, 620, 900, 680, 200, 6); vol(cr, osc(MADERA, .2), 9); salami(cr, 960, 850, 1.5, "panico", (S(t * 5), 0), t); gotas(cr, 940, 540, t, 4, 1.3)
    poli_(cr, 300, 1010, 1.2, "enfado", (1, .1), t, md=(260, -390 + 10 * S(t * 16)), gd="señala", ad=0, incl=.1); poli2(cr, 1620, 1010, 1.2, "enfado", (-1, .1), t, mi=(-260, -390 + 10 * S(t * 16 + 1)), gi="señala", ai=TAU / 2, incl=-.1)
def f_inocente(cr, t, d):
    with cam(cr, t, d, 1.05, 1.13, 960, 640): capa(cr, comisaria, None, (150, 60, 140), blur=8); rayos(cr, 960, 640, AMARILLO, .3, 18, t * .2); sube = 14 * S(t * 6); salami(cr, 960, 930, 2.1, "triste" if t < .9 else "feliz", (0, -.5), t, .03 * S(t * 3), ((-300, -230 + sube), (300, -230 + sube)))
    rot(cr, "¿INOCENTE?", 960, 170, 130, t, .5)
def f_abrir(cr, t, d):
    with cam(cr, t, d): capa(cr, salon); halo(cr, 1160, 560, 620, AMARILLO, .5 + .2 * S(t * 4)); caja(cr, 820, 840, 680, 160, 10); vol(cr, (244, 178, 30), 12); caja(cr, 790, 810, 740, 50, 8); vol(cr, (255, 210, 60), 9); bolsa(cr, 1160, 815, 1.5, .02 * S(t * 9), t); maestro(cr, 520, 1000, 1.25, "picaro", (1, -.1), t, md=(330, -480 + 10 * S(t * 8)), gd="agarra", ad=-.2, incl=.1); [destello(cr, 1160 + 420 * C(i * 1.1), 480 + 300 * S(i * 1.1), 50, max(0, S(t * 4 + i * 1.7))) for i in range(6)]
def f_chivato(cr, t, d):
    grad(cr, 0, H, (50, 34, 100), (96, 60, 160)); [linea(cr, [(-60 + 330 * i, -40), (60 + 300 * i, 540), (-20 + 330 * i, 1130)], 26, (70, 48, 130), .8, True) for i in range(7)]; halo(cr, 960, 60, 760, (255, 244, 180), .8)
    [hoja(cr, x, y, 230, 290, r + .04 * S(t * 2 + x), None, 6) for x, y, r in ((300, 860, .3), (620, 960, -.2), (1500, 900, -.35), (1740, 760, .5))]; rollo(cr, [(-60, 700), (300, 620), (520, 760), (800, 660), (1100, 800), (1500, 640), (2000, 760)], t); salami(cr, 520, 780, 1.1, "duda", (1, .2), t); gemas(cr, 1150, 950, 700, 9, 3, .8, t)
    k = rebote((t - 1.1) / .5)
    if t > 1.1:
        hoja(cr, 1120, lerp(1100, 560, k), 420, 520, .06 * S(t * 3), None, 0, (255, 250, 230)); y = lerp(1100, 560, k); ojos(cr, 1120, y - 60, 52, "picaro", (S(t * 2), 0), t); boca(cr, 1120, y + 70, 48, "picaro", t); texto(cr, "¿?", 1120, y - 190, 100, "golpe", ROJO)
# ---------- 1 · el inquilino ----------
def a_mapa(cr, t, d):
    k = ease(t / 1.2); v = (lerp(8, 4.6, k), lerp(47, 51, k), lerp(28, 150, k)); G.mapa(cr, v, ("Belgium",), (255, 214, 130), (60, 170, 230), (255, 90, 80)); x, y = G.proj(4.4, 51.22, v); gema(cr, x, y - 90 - 200 * (1 - rebote((t - .6) / .3)) if t > .6 else -200, 1.7, GC[0], 0, t); rot(cr, "AMBERES", x + 380, y - 110, 120, t, .75); rot(cr, "2000", 330, 200, 170, t, .15, .03)
def a_calles(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); [(gema(cr, (i * 330 + t * 190) % 2300 - 150, 800 - 40 * abs(S(t * 7 + i)), 1.3, GC[i % 5], .12 * S(t * 7 + i), t), ojos(cr, (i * 330 + t * 190) % 2300 - 150, 800 - 40 * abs(S(t * 7 + i)), 15, "feliz", (0, 0), t)) for i in range(7)]; comer(cr, 960, 1010, 1.05, "feliz", (S(t), .3), t, mi=(-190, -330), md=(190, -330 + 20 * S(t * 6)))
def a_ocho(cr, t, d):
    capa(cr, calle_amberes, blur=16); [gema(cr, 420 + 270 * (i % 5), 420 + 290 * (i // 5), 1.75 * rebote((t - .08 * i) / .25) if t > .08 * i else .01, (120, 235, 255) if i < 8 else (150, 150, 176), .06 * S(t * 3 + i), t if i < 8 else None, 10) for i in range(10)]; rot(cr, "8 DE CADA 10", 960, 160, 130, t, .7); maestro(cr, 190, 1010, .95, "susto", (1, -.3), t, md=(180, -450), gd="señala", ad=-.4)
def a_camaras(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); [camaravig(cr, x, y, e, .25 * S(t * 2 + i) + .2, True, t + i, ex) for i, (x, y, e, ex) in enumerate(((180, 330, 1.2, 1), (560, 240, 1.0, 1), (1330, 260, 1.05, -1), (1730, 360, 1.25, -1)))]; maestro(cr, 960, 1000, 1.15, "agotado" if t > 1 else "normal", (S(t * 5), -.6), t, mi=(-110, -330), md=(110, -330)); gotas(cr, 960, 240, t, 3)
def a_bolardos(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); k = rebote(t / .35); x = min(lerp(-200, 720, t / .7), 720) - 40 * max(0, S((t - .7) * 9)) * (1 if .7 < t < 1.05 else 0); auto(cr, x, 960, 1.5, (255, 140, 40), t if t < .7 else 0)
    for i in range(4): q = 1130 + 170 * i; elipse(cr, q, 960, 66, 18); vol(cr, (60, 50, 90), 7); h = 270 * k; caja(cr, q - 44, 960 - h, 88, h, 22); vol(cr, METAL, 10); caja(cr, q - 44, 960 - h + 50, 88, 34, 2); vol(cr, ROJO, 6)
    if t > .7: bocadillo(cr, "¡CLONC!", 960, 400, 120, (t - .7) / .2, (30, 200), ROJO)
def a_comisaria(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); caja(cr, 480, 230, 960, 640, 10); vol(cr, (60, 120, 220), 13, d=.05); caja(cr, 620, 150, 680, 130, 14); vol(cr, (20, 40, 120), 10); texto(cr, "POLICÍA", 960, 215, 100, "golpe", BLANCO); [(caja(cr, x, 380, 240, 260, 10), vol(cr, (255, 226, 130), 10)) for x in (540, 1140)]
    for i, (x, f) in enumerate(((660, poli_), (1260, poli2))): cr.save(); caja(cr, x - 116, 384, 232, 252, 8); cr.clip(); f(cr, x, 1010, .95, "duda", (S(t * 2 + i), .3), t, sombra_=False); cr.restore(); cr.new_path()
    caja(cr, 850, 560, 220, 310, 8); vol(cr, (30, 40, 90), 10); patrulla(cr, 1500, 1010, 1.15, t); patrulla(cr, 380, 1010, 1.15, t + .3, True)
def a_edificio(cr, t, d):
    with cam(cr, t, d, 1.02, 1.1, 960, 400): capa(cr, calle_amberes); edificio(cr, 960, 860, 1.12); guardia(cr, 660, 980, .8, "normal", (1, 0), t, **JARRAS); jefa(cr, 1300, 980, .8, "feliz", (-1, 0), t, mi=(-200, -470 + 20 * S(t * 8)))
def corte(cr, t, cy, luz=1.0):
    """Corte del Centro del Diamante: trece plantas de despachos y dos sótanos. cy = altura (en px del plano) que se ve en el centro."""
    grad(cr, 0, H, (120, 200, 250), (190, 230, 255)); cr.save(); cr.translate(0, 540 - cy); cr.rectangle(-W, 0, 3 * W, 1400); vol(cr, (150, 86, 56), 10, som=0, brillo=False, d=.01); g = np.random.default_rng(9)
    for i in range(60): elipse(cr, g.uniform(-60, 1980), g.uniform(40, 1300), 18, 13); vol(cr, (190, 124, 84), 4)
    cr.rectangle(-W, -14, 3 * W, 40); vol(cr, (150, 144, 180), 8, som=0); caja(cr, 440, -13 * 170 - 30, 1040, 13 * 170 + 30, 10); vol(cr, (190, 196, 230), 13, d=.02)
    for p in range(13):
        y = -170 * (p + 1)
        if abs(y - cy) > 760: continue
        for j in range(4):
            x = 470 + 210 * j if j < 2 else 640 + 210 * j - 60; c = ((255, 180, 90), (110, 210, 200), (250, 140, 170), (160, 190, 255), (190, 220, 110))[(p * 3 + j) % 5]; caja(cr, x, y + 14, 196, 142, 6); vol(cr, c, 7, d=.05); quien(ropa=GC[(p + j) % 5], pelo=((60, 40, 40), (200, 140, 60), (230, 230, 240))[(p + j) % 3], peinado=("corto", "moño", "rizos")[(p * 2 + j) % 3])(cr, x + 60, y + 154, .19, "feliz", (1, .3), t + j, sombra_=False); caja(cr, x + 96, y + 104, 84, 12, 3); vol(cr, MADERA, 4); gema(cr, x + 140, y + 86, .3, GC[(p + j) % 5], 0, t + j, 5)
    for i, (y, h, c) in enumerate(((60, 200, (90, 110, 170)), (300, 330, (40, 80, 150)))):
        caja(cr, 440, y, 1040, h, 12); vol(cr, c, 13, d=.04)
    texto(cr, "-1", 540, 160, 110, "golpe"); [auto(cr, 800 + 330 * i, 250, .55, ((255, 90, 80), (90, 200, 120))[i]) for i in range(2)]; halo(cr, 1080, 470, 420, (150, 240, 255), .5 * luz); texto(cr, "-2", 540, 460, 110, "golpe"); puerta(cr, 760, 622, .36, 0, t)
    [(caja(cr, 930 + 58 * i, 340 + 46 * j, 50, 38, 4), vol(cr, (170, 190, 236), 4)) for i in range(9) for j in range(6)]; gemas(cr, 1190, 606, 420, 9, 2, .4, t, 3); caja(cr, 900, -2200, 120, 2840, 0); vol(cr, (70, 60, 110), 9, d=.02); cr.restore()
def a_trece(cr, t, d): corte(cr, t, lerp(-1950, -500, ease(t / d)))
def a_sotano(cr, t, d): corte(cr, t, lerp(-500, 330, ease(t / (d * .7)))); caja(cr, 910, 300 + 160 * ease(t / (d * .7)), 100, 130, 8); vol(cr, AMARILLO, 8); flecha(cr, 1720, 200, 1420, 560, .25, 50, k=ease((t - 1.0) / .4))
def a_alquila(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (60, 180, 200)); x = lerp(300, 860, ease(t / 1.4)); f = t * 8 if t < 1.4 else 0; noto(cr, x, 980, 1.18, "feliz", (1, 0), t, **({**paso(f, 80, 40, False), "mi": (-90, -190), "md": (110, -200)} if t < 1.4 else dict(mi=(-230, -480), md=(230, -480)))); maleta(cr, x + 210, 1000, .72, 0, (120, 70, 50)); caja(cr, 1290, 620, 480, 34, 8); vol(cr, MADERA, 10); [(caja(cr, q, 650, 34, 320, 4), vol(cr, osc(MADERA, .2), 8)) for q in (1310, 1716)]
    rot(cr, "SE ALQUILA", 1530, 560, 80, t, -.4)
    if t > 1.7: linea(cr, [(1290, 500), (1780, 620)], 26, ROJO)
def a_joyas(cr, t, d):
    with cam(cr, t, d, 1.05, 1.13, 960, 500): capa(cr, oficina, None, (60, 180, 200), blur=6); noto(cr, 860, 1090, 1.5, "picaro" if t > 1.1 else "feliz", (.6, 0), t, md=(230, -470), gd="agarra", ad=-.6, mi=(-130, -260)); gema(cr, 1240, 330, 2.0, GC[1], .1 * S(t * 3), t, 11); [gema(cr, 1500 + 130 * (i % 2), 800 + 90 * (i // 2), 1.0, GC[i], .2, t + i) for i in range(4)]
def a_nombre(cr, t, d):
    with cam(cr, t, d): capa(cr, museo, None, (30, 110, 110)); halo(cr, 960, 500, 640, AMARILLO, .5); noto(cr, 960, 1020, 1.15, "chulo", (.4, 0), t, **JARRAS)
    rot(cr, "LEONARDO NOTARBARTOLO", 960, 110, 100, t, .3, -.02, 1250)
def a_turin(cr, t, d):
    with cam(cr, t, d): capa(cr, comisaria); hoja(cr, 1180, 480, 480, 660, .03, "SE BUSCA", 0, (255, 240, 200), tam=90); cr.save(); caja(cr, 990, 300, 380, 380, 6); cr.clip(); capa(cr, calle_amberes, blur=10); noto(cr, 1180, 1100, 1.25, "picaro", (-.6, 0), t, sombra_=False); cr.restore(); cr.new_path(); poli_(cr, 560, 1000, 1.2, "duda", (1, -.1), t, md=(300, -470), gd="señala", ad=-.05, mi=(-84, -200)); texto(cr, "TURÍN", 1180, 748, 90, "golpe", ROJO, borde=0, fondo=0)
def a_nadie(cr, t, d):
    with cam(cr, t, d, 1.08, 1.12): capa(cr, oficina, None, (240, 130, 160)); jefa(cr, 640, 1010, 1.25, "feliz", (-1, -.3), t, md=(330, -300 + 60 * abs(S(t * 9))), gd="puño", ad=0); caja(cr, 860, 760, 900, 60, 10); vol(cr, MADERA, 11); hoja(cr, 1240, 600, 460, 300, -.04, "¿ANTECEDENTES?", 2, tam=66); linea(cr, [(1010, 460), (1180, 580), (1020, 700)], 5, BLANCO); [(cr.new_path(), cr.arc(1010, 450, r, .1, 1.4), col(cr, BLANCO, .9), cr.set_line_width(5), cr.stroke()) for r in (60, 110, 160)]; caja(cr, 1540, 660, 120, 90, 8); vol(cr, ROJO, 8); caja(cr, 1575, 600, 50, 70, 10); vol(cr, MADERA, 8)
def a_acceso(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (60, 180, 200)); jefa(cr, 560, 990, 1.18, "feliz", (1, 0), t, md=(270, -390)); noto(cr, 1360, 990, 1.18, "feliz", (-1, 0), t, mi=(-270, -390), **{"md": (150, -240)}); llave(cr, 900, 540 + 14 * S(t * 4), .75, -.2)
    with en(cr, 960, 330, rebote((t - .4) / .3) if t > .4 else .01, -.06): caja(cr, -190, -110, 380, 220, 18); vol(cr, BLANCO, 10); caja(cr, -190, -110, 380, 56, 14); vol(cr, (92, 18, 60), 8); texto(cr, "ACCESO", 0, -82, 44, "golpe", AMARILLO, borde=0, fondo=0); elipse(cr, -100, 30, 56, 60); vol(cr, (120, 210, 230), 7); elipse(cr, -100, 26, 32, 36); vol(cr, PIEL, 5); [linea(cr, [(0, 0 + 30 * i), (150 - 40 * (i % 2), 30 * i)], 9, (150, 146, 180)) for i in range(3)]
def a_caja(cr, t, d):
    with cam(cr, t, d, 1.05, 1.13): capa(cr, boveda, None, (40, 120, 140)); cajita(cr, 1190, 560, .95, ease(t / .7), "LEO"); noto(cr, 620, 1000, 1.25, "picaro", (S(t * 3), 0), t, md=(300, -420), mi=(-120, -330)); candado(cr, 1560, 800, 1.6, 0)
    rot(cr, "SU CAJA", 1190, 230, 110, t, .4)
def a_colarse(cr, t, d):
    with cam(cr, t, d): capa(cr, noche_ciudad); caja(cr, 1080, 200, 1000, 800, 0); vol(cr, (150, 160, 214), 13, d=.03); caja(cr, 1240, 380, 260, 260, 10); vol(cr, (40, 40, 100), 11); linea(cr, [(1370, -40), (1370 - 30 * S(t * 2), 1100)], 16, (240, 200, 120)); maestro(cr, 1340 - 20 * S(t * 2), 860, .95, "agotado", (.6, -.6), t, mi=(20, -640), md=(60, -520), gi="puño", gd="puño", pi=(-10, -90), pd=(70, -40), sombra_=False); gotas(cr, 1300, 220, t, 3)
    linea(cr, [(260, 260), (820, 820)], 70, INK); linea(cr, [(820, 260), (260, 820)], 70, INK); linea(cr, [(260, 260), (820, 820)], 44, ROJO); linea(cr, [(820, 260), (260, 820)], 44, ROJO)
def a_bienvenido(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); edificio(cr, 960, 800, 1.05); poli(cr, [(870, 800), (1050, 800), (1420, 1140), (500, 1140)]); vol(cr, (214, 24, 54), 10); guardia(cr, 420, 980, 1.1, "feliz", (1, .2), t, incl=.35, md=(190, -250), mi=(-60, -200)); jefa(cr, 1520, 980, 1.1, "feliz", (-1, .2), t, incl=-.3, mi=(-190, -250), md=(60, -200)); noto(cr, 960, lerp(1100, 950, ease(t / d)), lerp(1.2, .9, ease(t / d)), "chulo", (0, 0), t, **paso(t * 7, 40, 30))
    rot(cr, "BIENVENIDO", 960, 110, 110, t, .15)
def a_dosanos(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (150, 110, 230)); guardia(cr, 1380, 990, 1.18, "feliz", (-1, 0), t, mi=(-190, -560 + 24 * S(t * 11)), md=(90, -230)); x = lerp(250, 1000, t / d); noto(cr, x, 990, 1.18, "feliz", (1, 0), t, **{**paso(t * 8, 90, 44), "md": (200, -540 + 20 * S(t * 10))})
    n = int(t * 5) % 3; calendario(cr, 960, 230, .72, str(2000 + min(2, int(t / d * 3))), str(1 + int(t * 23) % 28), .05 * S(t * 9)); [hoja(cr, 960 + 300 * ((t * 1.3 + i * .33) % 1) * (-1) ** i, 260 + 620 * ((t * 1.3 + i * .33) % 1), 130, 160, t * 3 + i, None, 3) for i in range(3)]
# ---------- 2 · diez barreras ----------
def b_baja(cr, t, d):
    capa(cr, antesala, None, (60, 90, 190), dy=-60 * ((t * 1.4) % 1)); [(cr.rectangle(-W, ((i * 420 - t * 900) % 1680) - 300, 3 * W, 60), vol(cr, (60, 50, 110), 9, som=0)) for i in range(4)]
    caja(cr, 480, 60, 960, 1010, 24); vol(cr, (200, 150, 70), 14, d=.04); caja(cr, 520, 200, 880, 850, 12); vol(cr, (250, 220, 150), 10, d=.03); maestro(cr, 800, 1020, 1.1, "normal" if t < 1.4 else "susto", (0, -.6), t, md=(120, -260)); salami(cr, 1160, 1020, .95, "duda", (-.4, -1), t); caja(cr, 800, 84, 320, 110, 16); vol(cr, (30, 24, 60), 9); texto(cr, "0" if t < .9 else "-1" if t < 1.9 else "-2", 960, 140, 92, "golpe", (255, 120, 60), borde=0, fondo=0)
def b_puerta(cr, t, d):
    k = ease(t / .7); capa(cr, antesala); puerta(cr, 960, 1000, 1.12, 0, t * .5); maestro(cr, 420, 1010, .9, "susto", (1, -.7), t, mi=(-120, -240), md=(130, -520)); salami(cr, 1540, 1010, .7, "panico", (-1, -1), t)
    for sg in (-1, 1): cr.rectangle(960 if sg > 0 else -200 - 1000 * k, -60, 1160, 1240) if sg < 0 else cr.rectangle(960 + 1000 * k, -60, 1160, 1240); vol(cr, (200, 150, 70), 13, som=0)
def b_toneladas(cr, t, d):
    with cam(cr, t, d): capa(cr, nave); q = 9 * S(t * 30) * max(0, 1 - t); caja(cr, 560, 860, 800, 90, 14); vol(cr, (240, 90, 60), 12); caja(cr, 820, 868, 280, 74, 10); vol(cr, (30, 24, 60), 8); texto(cr, f"{min(3000, int(t * 3200))} KG", 960, 906, 58, "golpe", (140, 255, 160), borde=0, fondo=0); puerta(cr, 960, lerp(-100, 866, clamp(t / .25)) + q, .86); maestro(cr, 330, 1000, 1.05, "susto", (1, -.4), t, **UP); polvo(cr, 960, 960, (t - .25) / .5, 3)
    rot(cr, "3 TONELADAS", 1610, 330, 86, t, .7)
def b_regla(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); caja(cr, 560, 210, 700, 560, 16); vol(cr, (160, 176, 224), 14, d=.05); [(cr.rectangle(560 + 140 * i, 216, 34, 548), plano(cr, (120, 134, 190), 5)) for i in (1, 2, 3, 4)]; [(caja(cr, 1240, 280 + 140 * i, 150, 70, 14), vol(cr, METAL, 10)) for i in range(3)]; k = ease((t - .4) / .8); caja(cr, 560, 800, 700 * k + 2, 96, 8); vol(cr, (255, 214, 70), 9, d=.06); [linea(cr, [(560 + 23.3 * i, 804), (560 + 23.3 * i, 836 if i % 5 else 856)], 5) for i in range(1, int(30 * k))]; [texto(cr, str(q), 560 + 23.3 * q, 876, 34, "golpe", INK, borde=0, fondo=0) for q in (10, 20) if 30 * k > q + 1]; maestro(cr, 300, 1010, 1.1, "susto", (1, 0), t, md=(250, -200), gd="agarra", ad=0)
    rot(cr, "30 CM", 1600, 830, 120, t, 1.2)
def b_llave(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); x = lerp(260, 700, t / d); q = .05 * S(t * 7); puerta(cr, 1530, 990, 1.0); llave(cr, x - 60, 560, 1.7, q, larga=480); maestro(cr, x, 1000, 1.15, "agotado", (1, -.2), t, **{**paso(t * 8, 70, 30, False), "mi": (-110, -390), "md": (170, -390)}, gi="agarra", gd="agarra", ai=-1.5, ad=-1.5); gotas(cr, x, 230, t, 4)
def b_dial(cr, t, d):
    capa(cr, antesala, blur=10); dial(cr, 640, 560, 2.5, 3 * S(t * 1.7)); n = [int(abs(S(t * (3 + i) + i)) * 99) if t < 1.3 + .4 * i else (99, 7, 42, 0)[i] for i in range(4)]
    for i in range(4): caja(cr, 1080 + 190 * i, 330, 172, 240, 18); vol(cr, (40, 30, 70), 11); texto(cr, f"{n[i]:02d}", 1166 + 190 * i, 455, 130, "golpe", AMARILLO, borde=0, fondo=0)
    maestro(cr, 1460, 1130, .68, "duda", (-.6, -1), t, mi=(-90, -480)); mano(cr, 900, 700, -2.6, "señala", BLANCO, 2.0)
def b_combis(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala, None, (180, 60, 140)); rayos(cr, 960, 420, AMARILLO, .22, 20, t * .3); caja(cr, 300, 130, 1320, 330, 40); vol(cr, (220, 40, 60), 16, d=.06); s = "100.000.000"
    k = clamp(t / 1.2)
    for i, c in enumerate(s): x = 390 + 114 * i; (texto(cr, ".", x, 340, 130, "golpe") if c == "." else (caja(cr, x - 52, 180, 104, 230, 12), vol(cr, BLANCO, 8), texto(cr, c if k >= (i + 1) / 12 else str(int(t * 31 + i * 3) % 10), x, 296, 130, "golpe", (60, 30, 100), borde=0, fondo=0)))
    maestro(cr, 960, 1030, .85, "susto", (0, -1), t, **UP)
def b_treinta(cr, t, d):
    k = clamp((t - .3) / (d * .7)); capa(cr, antesala); puerta(cr, 1180, 1000, 1.05, 0, S(t * 9)); maestro(cr, 640, 1010, 1.2, "agotado" if k > .3 else "normal", (1, 0), t, md=(330, -500), gd="agarra", ad=-.3, incl=.05 + .15 * k)
    if k > .1: suave(cr, [(560, 440), (740, 440), (730, 520 + 330 * k), (650, 560 + 420 * k), (570, 520 + 330 * k)]); vol(cr, (244, 244, 250), 9); [linea(cr, [(600 + 30 * i, 480), (604 + 26 * i, 520 + 260 * k)], 5, (190, 190, 210)) for i in range(4)]; boca(cr, 650, 470, 24, "agotado", t)
    [(cr.new_path(), cr.arc(1580, 250, r, .3, 1.9), col(cr, BLANCO, k), cr.set_line_width(5), cr.stroke()) for r in (50, 100, 150, 200)]; [linea(cr, [(1580, 250), (1580 + 210 * C(a), 250 + 210 * S(a))], 5, BLANCO, k) for a in (.3, .85, 1.4, 1.9)]; rot(cr, f"{int(32 * k)} AÑOS", 330, 210, 130, t, .3)
def b_iman(cr, t, d):
    sep = ease((t - 1.5) / .25); a = t > 1.6
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 700, 1000, 1.0, .16 * sep); iman(cr, 1180 + 130 * sep, 420, 1.1, TAU / 4 * -1, "panico" if a else "feliz", t); caja(cr, 960, 350, 70, 150, 8); vol(cr, METAL, 9); [tiembla(cr, 1010, 425, 40 + 10 * i, -.6, .6, 1, (120, 220, 255)) for i in range(2) if not a]; maestro(cr, 1620, 1000, 1.1, "panico" if a else "duda", (-1, -.3), t, mi=(-170, -560 if a else -350), md=(150, -560 if a else -240))
    if a: rojo(cr, t); bocadillo(cr, "¡NIIINO!", 1180, 180, 120, (t - 1.6) / .2, (-60, 130), ROJO)
def b_golpes(cr, t, d):
    k = (t * 1.6) % 1; g = -1.0 + 1.5 * ease(k / .3) - 1.5 * ease((k - .5) / .5)
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 1180, 1000, 1.02); sensor(cr, 1700, 420, 1.15, "golpes", "panico", (-.6, 0), t, alarma=t > .5); maestro(cr, 480, 1000, 1.2, "enfado", (1, 0), t, md=(230, -430), gd="puño", ad=g)
    with en(cr, 750, 480, 1, g): linea(cr, [(-60, 0), (120, 0)], 34); linea(cr, [(-60, 0), (120, 0)], 20, MADERA); caja(cr, 110, -90, 96, 180, 14); vol(cr, METAL, 10)
    rojo(cr, t) if t > .5 else None
def b_reja(cr, t, d):
    with cam(cr, t, d, 1.03, 1.1): capa(cr, boveda, None, (40, 120, 140)); gemas(cr, 960, 900, 900, 12, 3, .7, t, 3); maestro(cr, 960, 1040, 1.2, "triste", (S(t * 2), 0), t, mi=(-190, -430), md=(190, -430), gi="puño", gd="puño")
    [(linea(cr, [(x, -60), (x, 1140)], 50), linea(cr, [(x, -60), (x, 1140)], 32, METAL), linea(cr, [(x - 8, -60), (x - 8, 1140)], 7, BLANCO, .8)) for x in range(90, 1920, 190)]; [(linea(cr, [(-60, y), (1980, y)], 46), linea(cr, [(-60, y), (1980, y)], 28, METAL)) for y in (190, 860)]; candado(cr, 1420, 520, 2.3)
def b_dentro(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, (40, 120, 140)); maestro(cr, 960, 1020, 1.08, "feliz", (0, -.4), t, mi=(-220, -560 + 20 * S(t * 12)), md=(220, -560 - 20 * S(t * 12)))
    g = np.random.default_rng(4); [(cr.save(), cr.translate(g.uniform(0, 1920), (g.uniform(0, 1100) + t * 330) % 1150), cr.rotate(t * 4 + i), cr.rectangle(-13, -8, 26, 16), plano(cr, GC[i % 5], 3), cr.restore()) for i in range(50)]; rot(cr, "¡ENHORABUENA!", 960, 110, 120, t, .1)
def b_sensores(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, (90, 50, 150)); [sensor(cr, 420 + 540 * i, 330 - 60 * (1 - rebote((t - .7 * i) / .25)), 1.2, tp, "enfado", (0, .8), t + i) if t > .7 * i else None for i, tp in enumerate(("luz", "movimiento", "calor"))]; maestro(cr, 960, 1040, .82, "panico", (S(t * 6), -1), t, mi=(-120, -490), md=(120, -490)); gotas(cr, 960, 500, t, 4)
def b_cuerpo(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, (50, 40, 130)); oscuro(cr, .62); x = lerp(500, 900, t / d); a = t > 1.6; halo(cr, x, 640, 430, (255, 120, 40), .9 if a else .4); f = t * 5; maestro(cr, x, 990, 1.2, "panico" if a else "picaro", (1, -.4), t, **({**paso(f, 70, 80, False), "mi": (-90, -430), "md": (120, -430)} if not a else dict(mi=(-140, -500), md=(140, -500)))); sensor(cr, 1510, 420, 1.5, "calor", "enfado" if a else "duda", (-1, .5), t, alarma=a)
    if a: poli(cr, [(1370, 400), (x + 40, 300), (x + 40, 900)]); col(cr, ROJO, .28); cr.fill(); rojo(cr, t)
    [linea(cr, [(x + 90 * i, 330 + 20 * S(t * 6 + i)), (x + 90 * i + 24, 260), (x + 90 * i - 10, 190)], 12, (255, 170, 60), .8, True) for i in (-1, 0, 1)]
def b_tablero(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 960, 1010, .82, 0, t); maestro(cr, 420, 1010, 1.05, "susto", (.6, -.8), t, md=(170, -520), gd="señala", ad=-1.1); camaravig(cr, 1500, 480, 1.1, .3 * S(t * 2), True, t, -1); caja(cr, 1560, 700, 200, 250, 16); vol(cr, (230, 236, 250), 10); [(caja(cr, 1586 + 52 * (i % 3), 760 + 52 * (i // 3), 42, 40, 8), vol(cr, (120, 200, 255), 5)) for i in range(9)]
    tablero(cr, 0, t, 900, 130, .98)
def b_encasa(cr, t, d):
    with cam(cr, t, d): capa(cr, bano); caja(cr, 480, 730, 1200, 50, 10); vol(cr, MADERA, 11); [f() for f in (lambda: laca(cr, 660, 604, 1.0), lambda: cinta(cr, 930, 640, .95), lambda: (caja(cr, 1090, 540, 250, 190, 16), vol(cr, (250, 252, 255), 10)), lambda: escoba(cr, 1530, 1060, 1.0, .06))]; [destello(cr, x, y, 54, max(0, S(t * 4 + x))) for x, y in ((720, 440), (1010, 560), (1310, 560), (1630, 420))]; maestro(cr, 260, 1010, 1.15, "picaro", (1, -.2), t, md=(220, -430), gd="señala", ad=0)
# ---------- 3 · la Escuela de Turín ----------
def c_banda(cr, t, d):
    with cam(cr, t, d): capa(cr, salon, None, (60, 40, 130)); halo(cr, 960, 420, 800, (255, 230, 150), .5)
    for i, (f, x) in enumerate(((genio, 360), (monstruo, 680), (noto, 960), (rapido, 1240))): k = rebote((t - .25 * i) / .3); f(cr, x, 990 + 500 * (1 - k), 1.12, ("feliz", "enfado", "chulo", "panico")[i], (0, 0), t + i, **JARRAS) if t > .25 * i else None
    rey_(cr, 1560, 990, 1.12, t, **JARRAS) if t > 1.1 else None
def c_escuela(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (250, 170, 70)); caja(cr, 620, 150, 900, 440, 12); vol(cr, (30, 110, 80), 18, d=.03); texto(cr, "ESCUELA DE TURÍN", 1070, 240, 84, "golpe", BLANCO, borde=0, fondo=0); candado(cr, 790, 420, 1.3, .5 + .5 * S(t * 3)); texto(cr, "+", 960, 430, 130, "golpe", BLANCO, borde=0, fondo=0); llave(cr, 1080, 430, .6); noto(cr, 420, 1000, 1.15, "chulo", (1, -.1), t, md=(300, -520), gd="señala", ad=-.2); [(f(cr, x, 1230, .9, e, (-.5, -.5), t + x, md=(120, -520 + 20 * S(t * 7 + x)) if i != 1 else (80, -250)), caja(cr, x - 170, 1010, 340, 60, 8), vol(cr, MADERA, 9)) for i, (f, x, e) in enumerate(((genio, 860, "feliz"), (monstruo, 1260, "duda"), (rapido, 1650, "susto")))]
def c_genio(cr, t, d):
    with cam(cr, t, d): capa(cr, laboratorio, None, (40, 120, 200)); caja(cr, 1050, 220, 620, 560, 20); vol(cr, (70, 80, 130), 13, d=.05); [tubo(cr, [(1090, 300 + 90 * i), (1330, 270 + 100 * i + 20 * S(t * 3 + i)), (1630, 320 + 90 * i)], 24, (ROJO, AMARILLO, VERDE, CIELO, ROSA)[i], 6) for i in range(5)]; genio(cr, 780, 1000, 1.25, "feliz", (1, 0), t, md=(330, -420), gd="agarra", ad=-.1, mi=(-150, -240)); [destello(cr, 1200, 500, 90, abs(S(t * 17))), halo(cr, 1200, 500, 200, AMARILLO, .5 * abs(S(t * 17)))]
    rot(cr, "EL GENIO", 440, 170, 120, t)
def ficha(cr, t, f, nombre, expr, c, x=960):
    capa(cr, comisaria, blur=8); hoja(cr, x, 520, 780, 860, .02 * S(t * 2), None, 0, (255, 250, 236)); cr.save(); caja(cr, x - 350, 130, 700, 580, 10); cr.clip(); grad(cr, 0, 800, osc(c, .2), c, cla(c, .4)); rayos(cr, x, 500, BLANCO, .2, 16, t * .2); f(cr, x, 1080, 1.45, expr, (S(t * 1.6), 0), t, sombra_=False); cr.restore(); caja(cr, x - 350, 130, 700, 580, 10); plano_borde(cr, 9); texto(cr, nombre, x, 830, 110, "golpe", (60, 40, 120), borde=0, fondo=0, maxw=680); elipse(cr, x, 96, 26, 26); vol(cr, ROJO, 8)
def c_donorio(cr, t, d): ficha(cr, t, genio, "ELIO D'ONORIO", "duda", (60, 160, 220))
def c_monstruo(cr, t, d):
    with cam(cr, t, d): capa(cr, nave); monstruo(cr, 700, 1010, 1.3, "enfado", (0, .2), t, mi=(-190, -640), md=(190, -640), ai=-1.57, ad=-1.57)
    with en(cr, 700, 215 + 8 * S(t * 8), 1, .02 * S(t * 8)): caja(cr, -420, -150, 840, 170, 16); vol(cr, (160, 176, 224), 13); dial(cr, -200, -66, .5, t); dial(cr, 200, -66, .5, -t)
    auto(cr, 1480, 1000, 1.35, (240, 60, 70), t); rot(cr, "EL MONSTRUO", 1450, 400, 110, t); 
def c_finotto(cr, t, d): ficha(cr, t, monstruo, "FERDINANDO FINOTTO", "chulo", (240, 170, 60), 960)
def c_rapido(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); noto(cr, 740, 1000, 1.2, "feliz", (1, 0), t, md=(230, -430), mi=(-110, -240)); q = 5 * S(t * 38); rapido(cr, 1110 + q, 1000, 1.2, "susto", (-.8, 0), t, mi=(-150, -330), md=(140, -500 + 3 * q)); gotas(cr, 1110, 230, t, 4, 1.2)
    rot(cr, "EL RÁPIDO", 960, 140, 120, t)
def c_nervios(cr, t, d):
    q = 6 * S(t * 45); capa(cr, calle_amberes, blur=14); rayos(cr, 960, 480, AMARILLO, .3, 18, t * .4); rapido(cr, 960 + q, 1560, 2.4, "panico", (S(t * 7), S(t * 5)), t, mi=(-120, -440 + q), md=(120, -440 - q), sombra_=False); gotas(cr, 960, 170, t, 5, 2.0); flecha(cr, 1640, 260, 1300, 470, .3, 54, k=ease((t - .4) / .3))
def c_rey(cr, t, d):
    with cam(cr, t, d): capa(cr, noche_ciudad); halo(cr, 960, 560, 700, (190, 150, 255), .6); rey_(cr, 960, 1010, 1.3, t, mi=(-280, -430), md=(280, -430)); [llave(cr, 960 + sg * 370, 470 + 24 * S(t * 3 + sg), .85, sg * .5 + (TAU / 2 if sg < 0 else 0)) for sg in (-1, 1)]; [llave(cr, 330 + 420 * i, 180 + 20 * S(t * 2 + i), .45, .3 * S(t + i)) for i in range(4)]
    rot(cr, "EL REY DE LAS LLAVES", 960, 930, 96, t, .1)
def c_sinnombre(cr, t, d):
    capa(cr, comisaria, blur=8); hoja(cr, 960, 520, 780, 860, .02 * S(t * 2), None, 0, (255, 250, 236)); cr.save(); caja(cr, 610, 130, 700, 580, 10); cr.clip(); grad(cr, 0, 800, (90, 70, 150), (150, 120, 210)); rey_(cr, 960, 1080, 1.45, t, sombra_=False); cr.restore(); caja(cr, 610, 130, 700, 580, 10); plano_borde(cr, 9); texto(cr, "¿¿¿???", 960, 830, 130, "golpe", ROJO, borde=0, fondo=0); poli2(cr, 1660, 1030, 1.05, "agotado", (-1, -.2), t, mi=(-120, -470)); [linea(cr, [(620, 140), (620 + 200 * C(a), 140 + 200 * S(a))], 5, BLANCO) for a in (.1, .5, .9, 1.4)]; [(cr.new_path(), cr.arc(620, 140, r, .1, 1.4), col(cr, BLANCO), cr.set_line_width(5), cr.stroke()) for r in (70, 130, 190)]
def c_encargo(cr, t, d):
    with cam(cr, t, d): capa(cr, salon); [comer(cr, 700, 1000, 1.2, "picaro", (1, 0), t, md=(180, -480), piel=(80, 60, 110), pelo=(50, 36, 80), ropa=(70, 50, 110), incl=.1)]; noto(cr, 1180, 1000, 1.2, "duda" if t < 2 else "feliz", (-1, 0), t, mi=(-120, -300)); bocadillo(cr, "¿TE ATREVES?", 760, 130, 90, (t - .3) / .3, (-20, 110)); saco(cr, 940, 980, .9, 0, (214, 180, 90), False)
def c_copia(cr, t, d):
    with cam(cr, t, d): capa(cr, nave); caja(cr, 660, 200, 620, 740, 8); vol(cr, (222, 170, 104), 13, d=.04); [linea(cr, [(660, 200 + 148 * i), (1280, 200 + 148 * i)], 6, (150, 96, 50)) for i in range(1, 5)]; caja(cr, 740, 290, 460, 650, 6); vol(cr, (236, 192, 130), 10, d=.04); elipse(cr, 970, 480, 90, 90); vol(cr, BLANCO, 8); [linea(cr, [(970, 720), (970 + 110 * C(a), 720 + 110 * S(a))], 16, (120, 70, 40)) for a in [TAU * i / 5 + t for i in range(5)]]; texto(cr, "CARTÓN", 970, 260, 50, "golpe", (150, 90, 40), borde=0, fondo=0); genio(cr, 420, 1000, 1.05, "feliz", (1, 0), t, md=(230, -470 + 20 * S(t * 9)), gd="señala"); monstruo(cr, 1500, 1000, 1.05, "enfado", (-1, 0), t, mi=(-200, -430)); [linea(cr, [(1120, 700), (1290, 620)], w, c) for w, c in ((30, INK), (16, METAL))]
    rot(cr, "ENSAYO", 1590, 230, 110, t, .4)
def c_nada(cr, t, d):
    with cam(cr, t, d): capa(cr, nave); q = 160 * S(t * 1.3); poli_(cr, 640 + q, 1000, 1.15, "duda", (S(t * 4), .5), t, incl=.15, md=(230, -290), gd="agarra"); x, y = 640 + q + 330, 690; linea(cr, [(x - 60, y + 40), (x - 30, y + 20)], 30); elipse(cr, x + 40, y - 40, 86, 86); col(cr, (200, 245, 255), .5); cr.fill_preserve(); col(cr, INK); cr.set_line_width(26); cr.stroke(); poli2(cr, 1420, 1000, 1.1, "agotado", (0, .3), t, mi=(-200, -300), md=(200, -300)); rata(cr, 1130, 960, .7, t, "feliz") if t > 1 else None
    rot(cr, "0 PRUEBAS", 960, 160, 130, t, .8)
def c_nota(cr, t, d):
    with cam(cr, t, d, 1.05, 1.1): capa(cr, museo, None, (90, 40, 150)); maestro(cr, 820, 1010, 1.3, "picaro", (.7, .4), t, md=(150 + 24 * S(t * 14), -330), gd="agarra", mi=(-60, -260))
    with en(cr, 1090, 640, 1.3, .1): caja(cr, -120, -160, 240, 320, 10); vol(cr, (255, 230, 120), 10); [linea(cr, [(-86, -110 + 46 * i), (-86 + 170 * clamp(t * 1.6 - i * .5), -110 + 46 * i)], 8, (90, 60, 140)) for i in range(6) if t * 1.6 > i * .5]; [(caja(cr, -90 + 44 * i, -180, 14, 40, 6), vol(cr, METAL, 5)) for i in range(5)]
def c_cuentos(cr, t, d):
    with cam(cr, t, d): capa(cr, camping); halo(cr, 960, 860, 520, (255, 150, 40), .8); [suave(cr, [(900 + 0 * i, 940), (930 + 20 * i, 800 - 60 * abs(S(t * 9 + i))), (960 + 16 * i, 720 - 70 * abs(S(t * 7 + i))), (1010, 830), (1030, 940)]) or vol(cr, ((255, 110, 30), (255, 200, 40))[i], 8) for i in range(2)]; noto(cr, 480, 1000, 1.2, "feliz", (1, 0), t, mi=(-90, -300), md=(230, -510 + 30 * S(t * 6)))
    with en(cr, 560, 720, 1, .05): caja(cr, -120, -80, 240, 160, 8); vol(cr, (190, 40, 80), 9); texto(cr, "CUENTOS", 0, 0, 52, "golpe", AMARILLO, borde=0, fondo=0)
    salami(cr, 1330, 990, .9, "susto", (-1, -.2), t); sensor(cr, 1650, 860, .85, "luz", "susto", (-1, 0), t)
# ---------- 4 · laca para el pelo ----------
def d_tapa(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 1080, 1000, 1.08, 0, S(t * 4)); guardia(cr, 1010, 1010, 1.2, "duda" if S(t * 2.4) > 0 else "normal", (-1, 0), t, mi=(-130, -260), md=(150, -500), gd="agarra", ad=-.6); maestro(cr, 420, 1010, 1.1, "picaro", (1, -.2), t, incl=.3, md=(120, -430), mi=(-90, -200)); [linea(cr, [(600, 330), (860, 380)], 6, AMARILLO, .5 + .5 * S(t * 9))]
def d_camarita(cr, t, d):
    with cam(cr, t, d, 1.04, 1.16, 960, 330): capa(cr, antesala); puerta(cr, 960, 1180, 1.12, 0, S(t * 3)); caja(cr, 760, 130, 400, 90, 30); vol(cr, (255, 246, 190), 11); halo(cr, 960, 200, 360, (255, 246, 180), .6); elipse(cr, 960, 230, 52, 52); vol(cr, (50, 44, 80), 9); elipse(cr, 960, 234, 34, 34); vol(cr, (120, 230, 255), 6); elipse(cr, 960 + 12 * S(t * 3), 240, 14, 16); plano(cr, INK); poli(cr, [(930, 270), (990, 270), (1130, 620), (780, 620)]); col(cr, (120, 230, 255), .25); cr.fill()
    flecha(cr, 1480, 420, 1040, 240, .3, 56, k=ease((t - .5) / .4)); noto(cr, 330, 1060, 1.05, "chulo", (1, -.7), t, md=(150, -480), gd="señala", ad=-.9)
def d_extintor(cr, t, d):
    with cam(cr, t, d): capa(cr, sotano); extintor(cr, 1060, 1010, 1.7, ease((t - .5) / .6), t); maestro(cr, 500, 1010, 1.15, "susto" if t > .9 else "duda", (1, 0), t, md=(230, -400), mi=(-150, -300)); [halo(cr, 1060, 550, 420, (120, 230, 255), .4 * ease((t - 1) / .4))]; [tiembla(cr, 1060, 300, 200 + 30 * i, -2.0, -1.1, 1, (120, 230, 255)) for i in range(2) if S(t * 8) > 0]
def d_selby(cr, t, d):
    sel = quien(pelo=(120, 70, 40), gafas=True, ropa=(90, 70, 190), barba=True)
    with cam(cr, t, d): capa(cr, oficina, None, (60, 160, 130)); sel(cr, 700, 1010, 1.25, "duda", (.4, 0), t, gc=.12 * S(t * 7), md=(210, -330), mi=(-150, -300))
    with en(cr, 1240, 560, 1.4, .05): caja(cr, -160, -210, 320, 420, 10); vol(cr, (40, 60, 160), 11); caja(cr, -160, -210, 40, 420, 8); vol(cr, (24, 36, 110), 7); gema(cr, 16, -30, 1.6, GC[0], 0, t); texto(cr, "EL LIBRO", 20, 130, 60, "golpe", AMARILLO, borde=0, fondo=0); 
    bocadillo(cr, "NO ME LO CREO", 600, 130, 84, (t - 1.0) / .3, (40, 110))
def d_lupa(cr, t, d):
    capa(cr, antesala, blur=12); dial(cr, 1240, 560, 2.7, .5 * S(t * 1.5), False); k = ease(t / .7); x = lerp(300, 1010, k); elipse(cr, 1180, 560, 210, 210); col(cr, (210, 246, 255), .75); cr.fill_preserve(); col(cr, INK); cr.set_line_width(50); cr.stroke_preserve(); col(cr, METAL); cr.set_line_width(30); cr.stroke(); texto(cr, "42", 1180 + 20 * S(t * 2), 560, 200, "golpe", (60, 40, 120), borde=0, fondo=0)
    maestro(cr, 560, 1330, 1.9, "duda", (1, -.3), t, incl=.16, mi=(-200, -300), md=(260, -420)); [linea(cr, [(800, 400), (980, 500)], 8, AMARILLO, .6)]
def d_versiones(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 960, 990, .95, ease((t - 1.4) / .7), t); hoja(cr, 330, 480, 380, 460, -.06, "SU VERSIÓN", 0, tam=60); hoja(cr, 1590, 480, 380, 460, .06, "EL LIBRO", 0, tam=60); extintor(cr, 330, 670, .62, 1, t); dial(cr, 1590, 500, .9, t); flecha(cr, 540, 760, 740, 640, -.3, 40, k=ease((t - .4) / .4)); flecha(cr, 1380, 760, 1180, 640, .3, 40, k=ease((t - .7) / .4))
def d_valentin(cr, t, d):
    capa(cr, calle_amberes, blur=6); rayos(cr, 960, 500, ROSA, .3, 18, t * .2); calendario(cr, 960, 580, 1.55, "FEBRERO", "14", .04 * S(t * 3), (240, 60, 120)); [corazon(cr, 260 + 1400 * ((i * .37) % 1), 1100 - ((t * 260 + i * 190) % 1200), .7 + .3 * (i % 3), "feliz", t + i) for i in range(9) if not 560 < 260 + 1400 * ((i * .37) % 1) < 1360]
def d_baja(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 1500, 1000, 1.0, .8); guardia(cr, 1060, 1000, 1.12, "feliz", (-1, 0), t, mi=(-170, -540 + 20 * S(t * 11)), md=(90, -220)); x = lerp(200, 720, t / d); noto(cr, x, 1000, 1.15, "chulo", (1, 0), t, **{**paso(t * 7, 80, 40), "mi": (-80, -230)}); 
    texto(cr, "♪", x + 120, 210 - 30 * S(t * 4), 90, "DejaVu Sans", AMARILLO)
def d_saca(cr, t, d):
    with cam(cr, t, d, 1.05, 1.12): capa(cr, boveda, None, (40, 120, 140)); k = rebote((t - .5) / .3); noto(cr, 860, 1010, 1.3, "picaro", (S(t * 6), 0), t, md=(180, lerp(-260, -520, k)), gd="agarra", ad=-1.5, mi=(-120, -230)); laca(cr, 1100, lerp(760, 300, k), 1.05, .05 * S(t * 12)); rayos(cr, 1100, 300, (255, 160, 210), .3, 14, t) if t > .7 else None; sensor(cr, 1580, 380, 1.1, "calor", "duda", (-1, .2), t)
def d_rocia(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, (40, 120, 140)); e = "enfado" if t < .5 else "asco" if t < 1.6 else "mareo"; sensor(cr, 1360, 470, 1.9, "calor", "asco" if e == "asco" else "agotado" if e == "mareo" else e, (-.5, 0), t, .04 * S(t * 20) if t < 1.6 else 0); noto(cr, 500, 1010, 1.25, "picaro", (1, -.2), t, md=(270, -470), gd="agarra", ad=-1.4, mi=(-120, -230)); laca(cr, 850, 460, 1.15, 0, 1, t)
    [(elipse(cr, 1220 + 95 * i, 270 - 20 * (i % 2), 50, 40), vol(cr, (255, 190, 230), 8), linea(cr, [(1200 + 95 * i, 270 - 20 * (i % 2)), (1240 + 95 * i, 270 - 20 * (i % 2))], 6)) for i in range(4) if t > 1.6 + .15 * i]
def d_marcador(cr, t, d):
    with cam(cr, t, d): capa(cr, coliseo); caja(cr, 380, 150, 1160, 480, 24); vol(cr, (30, 34, 70), 16, d=.04)
    [texto(cr, s, x, 250, 70, "golpe", BLANCO, borde=0, fondo=0, maxw=520) for s, x in (("ALTA SEGURIDAD", 670), ("PELUQUERÍA", 1260))]; texto(cr, "0", 670, 450, 240, "golpe", (255, 120, 90)); texto(cr, "1" if t > 1.5 else "0", 1260, 450, 240 * (1 + .3 * max(0, 1 - abs(t - 1.6) * 4)), "golpe", (130, 255, 150)); sensor(cr, 670, 900, .95, "calor", "agotado", (0, .5), t); laca(cr, 1260, 910, 1.1, .1 * S(t * 9)); [destello(cr, 1260 + 230 * C(i), 830 + 150 * S(i), 46, max(0, S(t * 7 + i))) for i in range(6)]
def d_vacio(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes, None, True); edificio(cr, 960, 880, 1.15, True); guardia(cr, 1380, 1000, 1.0, "agotado", (0, .4), t, mi=(-80, -200), md=(80, -200), gc=.12 * S(t * 1.5)); [texto(cr, "Z", 1470 + 50 * i + 10 * S(t * 3), 330 - 70 * i - 20 * ((t + i * .3) % 1), 50 + 20 * i, "golpe", BLANCO) for i in range(3)]; calendario(cr, 380, 560, .8, "SÁBADO", "15", -.04)
def d_noche(cr, t, d):
    capa(cr, noche_ciudad); elipse(cr, 960, 470, 400, 400); vol(cr, (255, 246, 190), 14); [f(cr, x, 1040, .95, e, (S(t * 2 + i), 0), t + i, piel=(70, 50, 120), pelo=(40, 28, 80), ropa=(56, 40, 100), pant=(44, 30, 84), zap=(30, 20, 60)) for i, (f, x, e) in enumerate(((monstruo, 560, "enfado"), (genio, 830, "picaro"), (noto, 1100, "picaro"), (rapido, 1370, "panico")))]
# ---------- 5 · la noche ----------
def e_medianoche(cr, t, d):
    with cam(cr, t, d, 1.05, 1.05): capa(cr, calle_amberes, None, True, dx=lerp(40, -40, t / d)); [f(cr, lerp(-60, 420, t / d) + 300 * i, 1000 - 30 * abs(S(t * 7 + i)), 1.0, e, (1 if S(t * 3 + i) > 0 else -1, 0), t + i, **{**paso(t * 7 + i, 60, 60, False), "mi": (-90, -400), "md": (110, -400)}) for i, (f, e) in enumerate(((rapido, "panico"), (monstruo, "enfado"), (genio, "picaro"), (noto, "picaro")))]
    reloj(cr, 1600, 330, 190, .15 + t * .04)
def e_balcon(cr, t, d):
    with cam(cr, t, d): capa(cr, noche_ciudad); caja(cr, 860, -60, 1200, 1100, 0); vol(cr, (110, 110, 180), 13, d=.03); caja(cr, 1140, 190, 420, 420, 8); vol(cr, (40, 40, 100), 12); caja(cr, 1060, 610, 580, 60, 8); vol(cr, (190, 190, 230), 11); [(caja(cr, 1080 + 90 * i, 440, 26, 180, 8), vol(cr, METAL, 8)) for i in range(7)]; [linea(cr, [(x, 1100), (x + 110, 560)], w, c) for x in (720, 860) for w, c in ((34, INK), (20, (230, 170, 80)))]; [linea(cr, [(760 + 23 * i, 1000 - 100 * i), (884 + 23 * i, 1000 - 100 * i)], 18, (230, 170, 80)) for i in range(5)]; noto(cr, 830, lerp(1100, 900, t / d), .95, "agotado", (.6, -.8), t, mi=(-20, -540 + 40 * S(t * 7)), md=(100, -540 - 40 * S(t * 7)), gi="puño", gd="puño", sombra_=False)
    rot(cr, "SU VERSIÓN", 380, 220, 96, t, .2)
def e_garaje(cr, t, d):
    k = ease((t - .9) / .9)
    with cam(cr, t, d): capa(cr, calle_amberes, None, True); caja(cr, 620, 230, 900, 640, 8); vol(cr, (110, 110, 180), 14, d=.03); caja(cr, 700, 330, 740, 540, 6); vol(cr, (28, 20, 60), 10, brillo=False); halo(cr, 1070, 760, 340, AMARILLO, .5 * k); cr.save(); cr.rectangle(700, 326, 740, 546); cr.clip(); [(caja(cr, 704, 330 + 90 * i - 500 * k, 732, 84, 4), vol(cr, (190, 196, 230), 7)) for i in range(6)]; cr.restore(); monstruo(cr, 500, 1000, 1.12, "picaro", (1, 0), t, md=(230, -430), gd="agarra", ad=0); llave(cr, 800, 540, .55, .1 * S(t * 7))
    texto(cr, "GARAJE", 1070, 282, 70, "golpe"); rot(cr, "LA POLICÍA", 380, 200, 96, t, .1)
def e_tapan(cr, t, d):
    k = rebote((t - .5) / .3)
    with cam(cr, t, d): capa(cr, sotano); camaravig(cr, 1130, 380, 1.9, .1, t < .6, t, 1)
    if t > .5: suave(cr, [(900, 210), (1130, 160), (1400, 220), (1420, 520 * k), (1150, 560 * k), (880, 520 * k)]); vol(cr, (60, 50, 100), 11); linea(cr, [(900, 470 * k), (1400, 470 * k)], 18, ROJO)
    monstruo(cr, 560, 1010, 1.25, "picaro", (1, -.5), t, md=(330, -560), gd="agarra", ad=-.6, incl=.1); rapido(cr, 1560, 1010, 1.1, "panico", (S(t * 7), 0), t, mi=(-110, -450), md=(110, -450)); tablero(cr, 1, max(0, t - .7), 900, 1500)
def e_iman(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 560, 1000, 1.05); caja(cr, 860, 340, 80, 160, 8); vol(cr, METAL, 9); iman(cr, 1090, 420, 1.2, -TAU / 4, "duda", t); genio(cr, 1500, 1000, 1.2, "duda", (-1, -.2), t, mi=(-190, -460), md=(110, -240)); [tiembla(cr, 900, 420, 60 + 24 * i, -.5, .5, 1, (120, 230, 255)) for i in range(2)]
def e_placa(cr, t, d):
    k = ease(t / .8); mv = 26 * S(t * 2.4) * (t > 2)
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 560, 1000, 1.05, .14 * ease((t - 2.4) / .6)); caja(cr, 890 + mv, lerp(-300, 290, k), 360, 260, 12); vol(cr, (214, 224, 244), 12, d=.05); [(elipse(cr, 920 + mv + 300 * a, lerp(-300, 290, k) + 30 + 200 * b, 11, 11), vol(cr, METAL, 4)) for a in (0, 1) for b in (0, 1)]; caja(cr, 910 + mv, 350, 70, 140, 8); vol(cr, METAL, 8); iman(cr, 1130 + mv, 420, .72, -TAU / 4, "feliz" if t > 1.4 else "duda", t); genio(cr, 1540, 1000, 1.2, "feliz", (-1, -.2), t, mi=(-250, -450), gi="agarra", md=(120, -240))
    texto(cr, "ALUMINIO", 1070 + mv, lerp(-300, 290, k) + 228, 44, "golpe", (90, 90, 140), borde=0, fondo=0); [texto(cr, "Z", 1240 + 50 * i, 250 - 50 * i - 20 * S(t * 3 + i), 50 + 14 * i, "golpe", BLANCO) for i in range(3) if t > 2]
def e_clic(cr, t, d):
    with cam(cr, t, d, 1.02, 1.1): capa(cr, antesala, blur=8); dial(cr, 820, 560, 2.6, 2.2 * ease(t / .9)); mano(cr, 1130, 760, -2.5, "señala", BLANCO, 2.2); bocadillo(cr, "¡CLIC!", 1450, 300, 140, (t - .9) / .2, (-180, 130), ROJO); [destello(cr, 820 + 400 * C(i), 560 + 390 * S(i), 60, max(0, S(t * 6 + i))) for i in range(7) if t > .9]
def e_falta(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala, None, (200, 60, 120)); halo(cr, 960, 520, 760, AMARILLO, .4); q = 24 * S(t * 16); maestro(cr, 820, 1020, 1.35, "feliz" if t > 1.2 else "picaro", (.5, 0), t, mi=(-34, -330 + q), md=(40, -330 - q)); salami(cr, 1400, 1010, 1.1, "duda", (-1, -.4), t); elipse(cr, 1400, 440, 150, 150); vol(cr, BLANCO, 10); llave(cr, 1330, 440, .5, 0, (170, 170, 200)); texto(cr, "?", 1400, 330, 110, "golpe")
def e_cuartito(cr, t, d):
    k = ease((t - .5) / .7)
    with cam(cr, t, d): capa(cr, sotano); caja(cr, 900, 210, 460, 700, 8); vol(cr, (40, 30, 70), 12, brillo=False); halo(cr, 1130, 480, 380 * k + 1, AMARILLO, .8); [linea(cr, [(1010 + 60 * i, 900), (1000 + 64 * i, 560)], 18, ((220, 150, 80), (90, 170, 220), (230, 90, 80))[i]) for i in range(3)]; caja(cr, 1240, 800, 90, 104, 10); vol(cr, (70, 150, 230), 8); cr.save(); cr.translate(900, 0); cr.scale(max(.06, 1 - .9 * k), 1); caja(cr, 0, 210, 460, 700, 8); vol(cr, (230, 150, 80), 11, d=.05); elipse(cr, 400, 570, 20, 20); vol(cr, AMARILLO, 7); texto(cr, "LIMPIEZA", 230, 330, 70, "golpe", BLANCO); cr.restore(); noto(cr, 560, 1000, 1.2, "picaro", (1, 0), t, md=(280, -340), mi=(-120, -230))
def e_gancho(cr, t, d):
    capa(cr, sotano, blur=8); rayos(cr, 960, 470, AMARILLO, .35, 20, t * .3); halo(cr, 960, 470, 560, (255, 240, 150), .7); caja(cr, 860, 130, 200, 90, 14); vol(cr, MADERA, 10); [(cr.new_path(), cr.arc(960, 250, 34, -1.57, 2.6), col(cr, c), cr.set_line_width(w), cr.stroke()) for w, c in ((30, INK), (16, METAL))]; llave(cr, 960, 340, 1.5, TAU / 4 + .08 * S(t * 3), larga=330); [destello(cr, 960 + 330 * C(i * 1.2), 520 + 270 * S(i * 1.2), 60, max(0, S(t * 5 + i))) for i in range(5)]
    [f(cr, x, 1080, 1.0, "susto", (sg, -.6), t + x, md=(90, -470), mi=(-90, -470)) for f, x, sg in ((monstruo, 330, 1), (genio, 1590, -1))]
def e_contraste(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 660, 1000, 1.18); maestro(cr, 1200, 1010, 1.0, "agotado", (S(t * 1.5), 0), t, mi=(-200, -330), md=(200, -330), gc=.1 * S(t * 6)); caja(cr, 1470, 420, 150, 60, 10); vol(cr, MADERA, 8); llave(cr, 1545, 520, .6, TAU / 4 + .1 * S(t * 3)); rot(cr, "3.000 KG", 660, 130, 90, t, .1); rot(cr, "UN GANCHO", 1550, 320, 80, t, 1.3, .03)
def e_apagan(cr, t, d):
    with cam(cr, t, d): capa(cr, sotano); caja(cr, 1060, 380, 170, 250, 20); vol(cr, BLANCO, 11); on = t < .5; caja(cr, 1110, 430 + (0 if on else 76), 70, 76, 10); vol(cr, AMARILLO if on else (120, 110, 160), 8); mano(cr, 1010, 560 + (0 if on else 30), -.2, "señala", PIEL, 1.8); rapido(cr, 640, 1010, 1.2, "panico", (1, -.2), t, md=(260, -380), mi=(-120, -470))
    if not on: oscuro(cr, .8, 640, 340, 420)
def e_abre(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 960, 1010, 1.12, ease(t / 1.3), t * 2); oscuro(cr, .5, 960, 640, 900); monstruo(cr, 420, 1020, 1.15, "enfado", (1, 0), t, md=(240, -380), gd="agarra", ad=0, incl=-.12); genio(cr, 1560, 1020, 1.1, "susto", (-1, 0), t, mi=(-110, -500), md=(110, -500))
def e_reja(cr, t, d):
    q = .12 * S(t * 11); k = ease((t - .8) / .3)
    with cam(cr, t, d): capa(cr, boveda, None, (50, 40, 130)); [(linea(cr, [(1000 + 110 * i + 260 * k, -60), (1000 + 110 * i + 330 * k, 1140)], w, c)) for i in range(8) for w, c in ((42, INK), (26, METAL))]; monstruo(cr, 640, 1010, 1.3, "enfado", (1, 0), t, md=(210, -400), mi=(100, -300), gi="puño", gd="puño", incl=-.1 + q); [linea(cr, [(740, 690), (1080 + 160 * k, 470)], w, c) for w, c in ((38, INK), (22, ROJO))]
    if t > .8: bocadillo(cr, "¡CRAC!", 1130, 200, 130, (t - .8) / .2, (-30, 150), ROJO)
def e_ciegas(cr, t, d):
    x = lerp(400, 960, t / d)
    with cam(cr, t, d): capa(cr, boveda, None, (50, 40, 130)); oscuro(cr, .72, x + 60, 600, 620); monstruo(cr, x, 1000, 1.2, "susto", (0, 0), t, **{**paso(t * 4, 60, 50, False), "mi": (140, -380 + 20 * S(t * 5)), "md": (250, -430 - 20 * S(t * 5))}); caja(cr, x - 120, 292, 246, 60, 14); vol(cr, (60, 50, 90), 8)
    [ojos(cr, a, b, 22, "picaro", (S(t * 2 + a), 0), t) for a, b in ((1500, 330), (1660, 620), (220, 380))]
def e_escoba(cr, t, d):
    k = ease(t / .9)
    with cam(cr, t, d): capa(cr, boveda, None, (50, 40, 130)); oscuro(cr, .35); sensor(cr, 1480, 390, 1.5, "calor", "duda", (-1, .3), t); escoba(cr, lerp(560, 860, k), lerp(980, 900, k), 1.0, lerp(.25, .62, k)); monstruo(cr, 560, 1010, 1.25, "picaro", (1, -.3), t, md=(230, -350), mi=(170, -250), gi="agarra", gd="agarra", codos=(-1, -1), incl=.1)
    texto(cr, "?", 1700, 220, 150 * (t > 1.2), "golpe") if t > 1.2 else None
def e_cinta(cr, t, d):
    k = ease((t - .5) / .3); capa(cr, boveda, None, (50, 40, 130), blur=8); sensor(cr, 960, 560, 3.0, "luz", "susto" if t < .6 else "agotado", (S(t * 6), 0), t)
    if t > .5: 
        with en(cr, 960, 490, 1, -.05): caja(cr, -420, -80, 840 * k, 170, 6); vol(cr, (200, 206, 226), 11, d=.06); [linea(cr, [(-400 + 80 * i, -66), (-400 + 80 * i, 74)], 4, (150, 156, 190)) for i in range(int(10 * k))]
    cinta(cr, 1520, 560, 1.5, t * 2); mano(cr, 1400, 740, -2.2, "agarra", PIEL, 1.8)
def e_encienden(cr, t, d):
    with cam(cr, t, d, 1.02, 1.05): capa(cr, boveda, None, (60, 130, 170)); [f(cr, x, 1000, 1.08, "susto", (0, -1), t + i, mi=(-110, -420), md=(110, -420)) for i, (f, x) in enumerate(((genio, 380), (monstruo, 760), (noto, 1160), (rapido, 1540)))]; sensor(cr, 960, 170, .8, "luz", "agotado", (0, 0), t); caja(cr, 860, 120, 200, 56, 5); vol(cr, (200, 206, 226), 8); comadreja(cr, -400, 0, .1); gotas(cr, 1540, 270, t, 4)
def e_suscribe(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); caja(cr, 760, 130, 480, 770, 12); vol(cr, (240, 80, 70), 14, d=.05); caja(cr, 810, 190, 170, 280, 8); vol(cr, (255, 150, 120), 8); caja(cr, 1020, 190, 170, 280, 8); vol(cr, (255, 150, 120), 8); elipse(cr, 1180, 560, 26, 26); vol(cr, AMARILLO, 8); caja(cr, 1290, 440, 110, 50, 8); vol(cr, MADERA, 7); llave(cr, 1345, 520, .55, TAU / 4 + .1 * S(t * 4)); maestro(cr, 520, 1000, 1.15, "picaro", (1, 0), t, md=(230, -450), gd="señala", ad=-.1)
    k = rebote((t - 2.4) / .3)
    if t > 2.4:
        p = 1 - .07 * (3.2 < t < 3.45); 
        with en(cr, 1420, 860, k * p): caja(cr, -330, -70, 660, 140, 70); vol(cr, (230, 20, 40), 12); texto(cr, "SUSCRÍBETE", -20, 2, 84, "golpe", BLANCO, borde=0, fondo=0)
        mano(cr, lerp(1900, 1620, ease((t - 2.6) / .5)), 930, -2.4, "señala", BLANCO, 1.7)
def e_abuelos(cr, t, d):
    with cam(cr, t, d): capa(cr, sotano, None, (150, 90, 170)); puerta(cr, 1470, 1000, .95); [f(cr, x, 1000, 1.08, e, (1, 0), t + i, mi=(-150, -240), md=(150 if i < 2 else 220, -330)) for i, (f, x, e) in enumerate(((abu[0], 330, "feliz"), (abu[1], 640, "picaro"), (abu[2], 950, "enfado")))]; q = 5 * S(t * 40); caja(cr, 1080, 590 + q, 190, 130, 20); vol(cr, ROJO, 10); poli(cr, [(1270, 620 + q), (1270, 690 + q), (1370, 655 + q)]); vol(cr, METAL, 8)
    rot(cr, "PRÓXIMO GOLPE", 900, 130, 100, t, .2)
def e_mejor(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, (60, 130, 170)); [f(cr, x, 1010, 1.0, "feliz", (0, -.3), t + i, **UP) for i, (f, x) in enumerate(((genio, 360), (monstruo, 720), (noto, 1120), (rapido, 1500)))]
    tablero(cr, 10, t, 900, 130, .98)
# ---------- 6 · 109 cajas ----------
BV = (46, 120, 150)
def g_muro(cr, t, d):
    with cam(cr, t, d, 1.0, 1.12): capa(cr, boveda, None, BV); [f(cr, x, 1090, .85, "susto", (0, -.8), t + i, mi=(-140, -470), md=(140, -470)) for i, (f, x) in enumerate(((monstruo, 480), (noto, 960), (genio, 1440)))]
    rot(cr, "189 CAJAS", 960, 170, 140, t, .5)
def g_clave(cr, t, d):
    capa(cr, boveda, None, BV, blur=12); L = "ABCDEFGHJKLMNOPRSTUV"; s = "".join(L[int(t * (9 + 4 * i) + i * 7) % 20] for i in range(3)); cajita(cr, 960, 540, 1.9, 0, s); llave(cr, lerp(-600, 60, ease(t / .8)), 540, 1.4, .02 * S(t * 9), larga=440); maestro(cr, 1700, 1090, .9, "duda", (-1, -.3), t, mi=(-120, -500))
def g_aparato(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, BV); cajita(cr, 430, 520, .95); manivela(cr, 1030, 520, 1.15, .02 * S(t * 30), t); monstruo(cr, 1480, 1010, 1.25, "enfado", (-1, 0), t, mi=(-330 + 40 * C(t * 7), -470 + 60 * S(t * 7)), gi="puño", md=(-100, -330), gd="puño"); [destello(cr, 640 + 30 * S(i * 9 + t * 40), 520 + 40 * C(i * 5 + t * 30), 34, abs(S(t * 20 + i))) for i in range(4)]
def g_revienta(cr, t, d):
    k = ease((t - .7) / .15); capa(cr, boveda, None, BV, blur=12); q = 9 * S(t * 60) * (t < .7); cajita(cr, 960 + q, 560, 1.7, k * .85, "GEM", lambda c: gemas(c, 60, 110, 380, 16, 3, .8, t, 2))
    if t > .7: [linea(cr, [(960 + 300 * C(a) * (1 + (t - .7) * 1.5), 520 + 260 * S(a) * (1 + (t - .7) * 1.5)), (960 + 420 * C(a) * (1 + (t - .7) * 1.5), 520 + 360 * S(a) * (1 + (t - .7) * 1.5))], 18, AMARILLO, max(0, 1.4 - t * .5)) for a in [TAU * i / 12 for i in range(12)]]; bocadillo(cr, "¡CRAC!", 1540, 230, 140, (t - .7) / .2, (-200, 130), ROJO)
    else: manivela(cr, 1330 + q, 580, 1.2, 0, t * 2)
def g_tres(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, BV, True, 30); reloj(cr, 1160, 500, 300, 3 * t / d * 4); maestro(cr, 480, 1010, 1.2, "agotado", (1, -.2), t, md=(210, -430), gd="señala", ad=-.2); rot(cr, "3 MINUTOS", 1160, 900, 110, t, .3)
def g_109(cr, t, d):
    with cam(cr, t, d, 1.0, 1.1): capa(cr, boveda, None, BV, True, min(75, 15 * int(t * 6))); [f(cr, x, 1010, 1.05, "feliz", (0, -.5), t, **UP) for f, x in ((noto, 330), (monstruo, 1590))]
    rotulo(cr, "109", 960, 480, 420, "golpe", -.04, (t - .1) / .3)
def g_calcu(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (130, 90, 220)); caja(cr, 560, 80, 800, 940, 50); vol(cr, (60, 60, 110), 16, d=.04); caja(cr, 620, 140, 680, 230, 16); vol(cr, (170, 240, 180), 12, som=.2); s = "109 x 3" if t < 2.2 else "327 MIN" if t < 3.4 else "5 H 27 MIN"; texto(cr, s, 960, 255, 140, "golpe", (30, 80, 60), borde=0, fondo=0, maxw=620); p = int(t * 5) % 16; [(caja(cr, 630 + 172 * (i % 4), 420 + 142 * (i // 4) + (10 if i == p else 0), 150, 118, 20), vol(cr, (255, 140, 60) if i % 4 == 3 else (230, 234, 250), 9), texto(cr, "789÷456×123-0,=+"[i], 705 + 172 * (i % 4), 480 + 142 * (i // 4) + (10 if i == p else 0), 70, "Anton", (60, 40, 110), borde=0, fondo=0)) for i in range(16)]; maestro(cr, 290, 1020, 1.1, "duda", (1, -.1), t, md=(270 + 20 * S(t * 15), -430), gd="señala", ad=-.05); salami(cr, 1640, 1010, .95, "susto", (-1, -.4), t)
def g_horas(cr, t, d):
    with cam(cr, t, d): capa(cr, noche_ciudad); reloj(cr, 1180, 500, 330, lerp(.2, 5.5, ease(t / (d * .7)))); noto(cr, 480, 1010, 1.25, "feliz", (1, 0), t, md=(240, -470 + 24 * S(t * 6)), mi=(-150, -330)); rot(cr, "5:30", 1180, 930, 110, t, d * .7)
def g_estornudo(cr, t, d):
    e = t > d - .75
    with cam(cr, t, d, 1.04, 1.1): capa(cr, boveda, None, BV, True, 45); monstruo(cr, 960, 1030, 1.35, "grito" if e else "asco", (0, -.8 if not e else 0), t, incl=(.25 if e else -.12 * ease(t / 1.2)), mi=(-120, -470), md=(60 if not e else 160, -520), gd="señala", ad=-1.4); [f(cr, x, 1010, 1.05, "panico", (sg, 0), t + x, mi=(-150, -480), md=(150, -480)) for f, x, sg in ((genio, 360, 1), (rapido, 1560, -1))]
    if e: bocadillo(cr, "¡ACHÍS!", 1310, 230, 130, (t - d + .75) / .15, (-160, 130), ROJO); [elipse(cr, 1080 + 500 * (t - d + .75) * (1 + i * .3), 420 + 36 * (i % 5 - 2) * (1 + 2 * (t - d + .75)), 12, 9) or plano(cr, (190, 240, 255), 4) for i in range(12)]
def g_herramientas(cr, t, d):
    with cam(cr, t, d): capa(cr, boveda, None, BV, True, 45); [manivela(cr, 330 + 420 * i, 480 + 130 * (i % 2), .95, 0, t + i) if t > .25 * i else None for i in range(3)]; maestro(cr, 1600, 1010, 1.1, "duda", (-1, .2 * S(t * 3)), t, mi=(-190, -420), md=(190, -420)); rot(cr, "¿MÁS DE UNA?", 760, 160, 110, t, .5)
def g_adorno(cr, t, d):
    with cam(cr, t, d): capa(cr, salon, None, (150, 50, 110)); noto(cr, 640, 1000, 1.25, "picaro", (1, .2), t, md=(260 + 30 * S(t * 9), -400 + 40 * C(t * 9)), gd="agarra", mi=(100, -300)); hoja(cr, 1200, 560, 520, 640, .03, "MI RELATO", 5, (255, 246, 214), tam=80); [(corazon(cr, 1200 + 300 * C(i * TAU / 8), 560 + 350 * S(i * TAU / 8), .5, "feliz", t + i, c=GC[i % 5]) if i % 2 else gema(cr, 1200 + 300 * C(i * TAU / 8), 560 + 350 * S(i * TAU / 8), .8, GC[i % 5], 0, t + i)) for i in range(8) if t > .15 * i]
def g_detodo(cr, t, d):
    capa(cr, boveda, None, (130, 60, 150), blur=10); [cajita(cr, 350 + 610 * i, 350, .98, .85 * rebote((t - .3 * i) / .3) if t > .3 * i else 0, "XYZ", (lambda c: gemas(c, 30, 90, 380, 14, 5, .8, t), lambda c: [lingote(c, -120 + 110 * (j % 3) + 40 * (j // 3), 120 - 50 * (j // 3), .8) for j in range(6)], lambda c: monton(c, 20, 160, 400, 200, 3, .8))[i]) for i in range(3)]; maestro(cr, 960, 1050, .72, "susto" if t < 1.5 else "feliz", (S(t * 4), -.8), t, **UP)
def g_quilate(cr, t, d):
    with cam(cr, t, d, 1.02, 1.12): capa(cr, salon, None, (40, 60, 150)); halo(cr, 1080, 480, 620, (150, 240, 255), .6); gema(cr, 1080, 480, 4.2, GC[0], .05 * S(t * 2), t, 4); ojos(cr, 1080, 420, 46, "chulo", (S(t), 0), t); boca(cr, 1080, 530, 40, "picaro"); maestro(cr, 420, 1010, 1.15, "susto", (1, -.3), t, md=(200, -470), mi=(-130, -330)); rot(cr, "1.000 $", 1080, 860, 130, t, .8)
def g_maleta(cr, t, d):
    with cam(cr, t, d): capa(cr, aeropuerto); caja(cr, 700, 860, 520, 110, 20); vol(cr, (60, 60, 110), 12); caja(cr, 820, 880, 280, 70, 8); vol(cr, (30, 24, 50), 7); texto(cr, f"{min(20, int(t * 14))} KG", 960, 916, 62, "golpe", (140, 255, 160), borde=0, fondo=0); maleta(cr, 960, 866 - 14 * abs(S(t * 5)) * (t < 1), 1.5); noto(cr, 420, 1000, 1.15, "chulo", (1, 0), t, mi=(-84, -200), md=(200, -420)); maestro(cr, 1520, 1000, 1.1, "susto", (-1, 0), t, mi=(-110, -470), md=(110, -470))
def g_dejan(cr, t, d):
    x = lerp(900, 1250, t / d)
    with cam(cr, t, d): capa(cr, boveda, None, BV, True, 75); gemas(cr, 800, 960, 1700, 44, 12, .7, t, 12); [f(cr, x + q, 1010, 1.1, "agotado", (1, .3), t + q, **{**paso(t * 5 + q, 50, 24, False), "mi": (-60, -330), "md": (120, -330)}, detras=lambda c: saco(c, -90, -190, 1.6, -.2, (214, 180, 90), False)) for f, q in ((monstruo, 0), (noto, 380))]; [gema(cr, x - 130 - 60 * i, 700 + 300 * ((t * 1.6 + i * .3) % 1), .7, GC[i], t * 4, t) for i in range(4)]
def g_cintas(cr, t, d):
    with cam(cr, t, d): capa(cr, comisaria, None, (110, 60, 170)); caja(cr, 980, 170, 760, 640, 14); vol(cr, (70, 70, 120), 14, d=.04); [(caja(cr, 1020 + 236 * (i % 3), 210 + 190 * (i // 3), 210, 150, 12), vol(cr, (120, 230, 255) if t < 1.0 + .1 * i else (40, 36, 70), 8), linea(cr, [(1036 + 236 * (i % 3), 240 + 190 * (i // 3)), (1210 + 236 * (i % 3), 330 + 190 * (i // 3))], 6, BLANCO, .5)) for i in range(9)]; genio(cr, 620, 1010, 1.2, "picaro", (1, 0), t, md=(230, -430), gd="agarra", mi=(-190, -250)); bolsa(cr, 330, 1010, .9, 0, t); [en_cinta(cr, 850 - 520 * ((t * .8 + i * .33) % 1), 560 - 330 * S(math.pi * ((t * .8 + i * .33) % 1)) + 120 * ((t * .8 + i * .33) % 1), t * 3 + i) for i in range(3)]
def en_cinta(cr, x, y, r):
    with en(cr, x, y, 1, r): caja(cr, -80, -46, 160, 92, 8); vol(cr, (50, 44, 70), 8); [(elipse(cr, sg * 34, 0, 20, 20), vol(cr, BLANCO, 5)) for sg in (-1, 1)]
def g_amanece(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); halo(cr, 1560, 380, 620, (255, 220, 120), .9); edificio(cr, 960, 870, 1.12); guardia(cr, 1430, 1000, 1.0, "feliz", (0, 0), t, mi=(-190, -480 + 10 * S(t * 3)), md=(190, -480 - 10 * S(t * 3))); caja(cr, 350, 480, 60, 420, 6); vol(cr, METAL, 8); sensor(cr, 380, 400, 1.15, "golpes", "agotado", (0, .4), t); bocadillo(cr, "ZZZ…", 620, 230, 90, (t - .4) / .3, (-140, 110))
# ---------- 7 · sacar la basura ----------
def h_brindis(cr, t, d):
    with cam(cr, t, d): capa(cr, cocina, None, (255, 150, 90)); [f(cr, x, 1000, 1.1, "feliz", (S(t * 2 + i), 0), t + i, mi=(-150, -260), md=(120, -560 + 14 * S(t * 8 + i)), gd="puño") for i, (f, x) in enumerate(((genio, 330), (monstruo, 720), (noto, 1130), (rapido, 1540)))]; [(poli(cr, [(x + 104, 290), (x + 176, 290), (x + 150, 390), (x + 130, 390)]), vol(cr, (255, 230, 130), 7)) for x in (330, 720, 1130, 1540)]; hojas_caen(cr, t, 14, GC[:3])
def h_bolsa(cr, t, d):
    k = clamp(t / .22); capa(cr, cocina, None, (120, 90, 200)); y = lerp(-100, 1000, k); [f(cr, x, 1000, .95, "susto", (sg, 0), t, mi=(-120, -480), md=(120, -480)) for f, x, sg in ((noto, 330, 1), (rapido, 1600, -1))]; bolsa(cr, 960, y, 1.75 * (1 + .08 * S(t * 30) * max(0, 1 - t * 1.5)), 0, t, "picaro", (S(t * 2), 0)); polvo(cr, 960, 1000, (t - .22) / .5, 3.2)
def h_coche(cr, t, d):
    capa(cr, autopista, dx=lerp(120, -120, t / d)); [(caja(cr, (i * 420 - t * 1500) % 2520 - 300, 960, 240, 22, 6), plano(cr, BLANCO)) for i in range(6)]
    def den(c): noto(c, 30, -28, .23, "normal", (1, 0), t, sombra_=False); rapido(c, 84, -28, .23, "panico", (-1, 0), t, sombra_=False)
    y = 930 + 4 * S(t * 24); auto(cr, 960, y, 2.4, (90, 60, 180), t, False, None, None)
    for x, f, e in ((810, bolsa, 0), (1010, noto, 1), (1110, rapido, 2)):
        cr.save(); caja(cr, 720, y - 470, 230, 160, 10) if e == 0 else caja(cr, 984, y - 470, 200, 160, 10); cr.clip(); bolsa(cr, 860, y - 296, .5, 0, t, "picaro", (1, 0)) if e == 0 else f(cr, x + 20 * (e == 1), y - 90, .5, "normal" if e == 1 else "panico", (1 if e == 1 else -1, 0), t, sombra_=False); cr.restore(); cr.new_path()
    reloj(cr, 260, 240, 120, 9.6)
def h_francia(cr, t, d):
    v = (3.6, 49.9, 210); G.mapa(cr, v, ("France",), (255, 214, 130), (60, 170, 230), (120, 220, 130)); a, b = G.proj(4.4, 51.22, v), G.proj(3.2, 48.7, v); gema(cr, a[0], a[1], 1.3, GC[0], 0, t); flecha(cr, a[0] - 50, a[1] + 50, b[0] + 60, b[1] - 110, .25, 54, k=ease((t - .3) / .8)); 
    if t > 1.0:
        x, y = b; [suave(cr, [(x - w, y + 60), (x - w * .8, y - 60 * q - 20 * S(t * 9 + w)), (x, y - 170 * q - 30 * S(t * 11 + w)), (x + w * .8, y - 60 * q + 20 * S(t * 8 + w)), (x + w, y + 60)]) or vol(cr, c, 10) for w, q, c in ((130, 1.2, (255, 100, 30)), (76, .7, (255, 206, 50)))]; bolsa(cr, x, y + 90, .55, 0, t, "panico")
    texto(cr, "FRANCIA", b[0] + 380, b[1], 130, "golpe"); rot(cr, "AMBERES", a[0] + 330, a[1] - 40, 96, t, .1)
def h_panico(cr, t, d):
    q = 7 * S(t * 47)
    capa(cr, autopista, blur=10, dx=40 * S(t * 2)); caja(cr, -200, -100, 2320, 240, 0); vol(cr, (90, 60, 180), 14, d=.03); caja(cr, -200, 860, 2320, 400, 60); vol(cr, (70, 46, 150), 14, d=.04); bolsa(cr, 480, 900, 1.35, .04 * S(t * 5), t, "picaro", (1, 0)); caja(cr, 1080, 560, 420, 620, 60); vol(cr, (230, 80, 90), 12); rapido(cr, 1200 + q, 1300, 1.75, "panico", (-1, S(t * 6) * .4), t, mi=(-190, -560 + q), md=(150, -560 - q), sombra_=False); gotas(cr, 1200, 210, t, 5, 1.7)
def h_aguanta(cr, t, d):
    k = ease(t / d); q = 6 * S(t * 47); capa(cr, autopista, blur=10); oscuro(cr, .35); bolsa(cr, 1330 - 60 * k, 1330, 2.5 + .45 * k, -.12, t, "chulo", (-1, .3)); rapido(cr, 470 + q, 1360, 1.8, "panico", (1, -.3), t, mi=(-120, -520), md=(110, -530), incl=-.15, sombra_=False); gotas(cr, 420, 300, t, 5, 1.7); bocadillo(cr, "¡FUERA!", 560, 150, 130, (t - 1.2) / .25, (-60, 130), ROJO)
def h_desvian(cr, t, d):
    k = t / d; capa(cr, bosque, None, True, dx=lerp(70, -70, k)); x, y = lerp(-250, 1250, ease(k)), 960 + 10 * abs(S(t * 13)); poli(cr, [(x + 330, y - 130), (x + 1200, y - 330), (x + 1200, y + 120)]); col(cr, (255, 246, 170), .4); cr.fill(); 
    with en(cr, x, y, 1, .05 * S(t * 13)): auto(cr, 0, 0, 1.75, (90, 60, 180), t)
    [polvo(cr, x - 330 - 120 * i, 980, (t * 2.2 + i * .4) % 1, 1.0, (150, 100, 130)) for i in range(3)]
def h_vuela(cr, t, d):
    k = clamp(t / 1.1); capa(cr, bosque, None, True); auto(cr, 330, 960, 1.45, (90, 60, 180), 0); rapido(cr, 640, 1000, 1.12, "panico", (1, -.3), t, md=(230, -540 + 60 * k), mi=(120, -560 + 60 * k), incl=.2 * k); x, y = lerp(860, 1430, k), 500 - 420 * S(math.pi * k * .9) + 330 * k; bolsa(cr, x, y + 200 * (1 - k) + 100 * k, .95, TAU * k + .3 * k, t, "susto" if k < 1 else "enfado"); [hoja(cr, x - 90 * i, y + 60 * S(i * 2 + t * 5) + 40, 90, 120, t * 3 + i, None, 3) for i in range(1, 5) if k > .25 * i]
def h_esparce(cr, t, d):
    capa(cr, bosque); rollo(cr, [(-60, 420), (240, 560), (480, 330), (800, 610), (1080, 360), (1420, 590), (1700, 380), (2000, 520)], t); rollo(cr, [(100, 1100), (320, 820), (620, 900), (980, 800), (1240, 960), (1600, 840), (2000, 980)], t); [hoja(cr, 260 + 230 * i, 820 + 60 * (i % 3), 130, 160, .5 * S(i * 2.3) + .05 * S(t * 4 + i), None, 4) for i in range(7)]; vuelan(cr, t, 7, 5); hojas_caen(cr, t, 8); comadreja(cr, lerp(2050, 1250, ease(t / d)), 960, .8, t, ex=-1, expr="susto")
def h_medio(cr, t, d):
    k = clamp(t / .35); y = lerp(100, 950, k * k); capa(cr, bosque, blur=10); elipse(cr, 960, 960, 560, 80); plano(cr, (110, 66, 50), 8); salami(cr, 960, y, 1.9, "susto" if t < .9 else "triste", (0, -.6), t, .5 * (1 - k)); polvo(cr, 960, 960, (t - .33) / .5, 3, (150, 96, 70)); gotas(cr, 900, 560, t, 2, 1.2)
def h_equivocado(cr, t, d):
    with cam(cr, t, d): capa(cr, bosque); caja(cr, 930, 560, 60, 420, 6); vol(cr, MADERA, 10); poli(cr, [(560, 300), (1360, 280), (1380, 600), (570, 590)]); vol(cr, (220, 150, 80), 14, d=.05); texto(cr, "PROPIEDAD", 965, 385, 110, "golpe", BLANCO); texto(cr, "DE AUGUST", 965, 510, 110, "golpe", BLANCO); august(cr, 1600, 1000, 1.05, "enfado", (-1, 0), t, **JARRAS); bolsa(cr, 420, 980, .8, .5, t, "duda", (1, -.5)); flecha(cr, 230, 420, 390, 700, .2, 46, ROJO, ease((t - .5) / .4))
def h_august(cr, t, d):
    with cam(cr, t, d): capa(cr, bosque); halo(cr, 960, 480, 640, AMARILLO, .45); august(cr, 960, 1010, 1.15, "chulo" if t > 1 else "normal", (.4, 0), t, mi=(-84, -200), md=(226, -360), gd="puño"); [(linea(cr, [(1220, 1000), (1220, 560)], w, c)) for w, c in ((38, INK), (22, MADERA))]
    rot(cr, "AUGUST VAN CAMP", 960, 110, 100, t, .3)
def h_comadrejas(cr, t, d):
    capa(cr, bosque); hx = lerp(1350, 1900, t / d); elipse(cr, hx, 900, 70, 50); vol(cr, (236, 226, 220), 9); elipse(cr, hx + 70, 850, 42, 38); vol(cr, (236, 226, 220), 8); [(elipse(cr, hx + 56 + 26 * i, 780, 12, 46), vol(cr, (246, 200, 205), 6)) for i in range(2)]; ojos(cr, hx + 82, 845, 12, "panico", (-.6, 0), t); [(comadreja(cr, lerp(330, 1330, t / d) + q, 980 - 40 * abs(S(t * 8 + q)), 1.25, t + q, c), rot(cr, s, lerp(330, 1330, t / d) + q, 610, 76, t, .5)) for q, c, s in ((0, (200, 120, 60), "MICKEY"), (-520, (240, 214, 170), "MINNIE"))]; august(cr, lerp(-900, 90, t / d) - 60, 1000, 1.0, "feliz", (1, 0), t, **paso(t * 10, 100, 50))
def h_doscportres(cr, t, d):
    with cam(cr, t, d): capa(cr, comisaria); cr.save(); poli(cr, [(-200, -200), (1010, -200), (890, 1300), (-200, 1300)]); cr.clip(); capa(cr, bosque); august(cr, 440, 1010, 1.2, "enfado" if S(t * 8) > 0 else "grito", (1, 0), t, md=(110, -520), gd="agarra", mi=(-190, -430 + 20 * S(t * 12))); telefono(cr, 582, 372, 1.0, .2); cr.restore(); cr.new_path(); linea(cr, [(1010, -60), (890, 1140)], 26, BLANCO); poli_(cr, 1400, 1010, 1.2, "agotado", (0, .3), t, mi=(-130, -500), md=(180, -260), gi="agarra", gc=.08 * S(t * 2)); telefono(cr, 1262, 390, 1.0, -.2); texto(cr, "BLA BLA BLA", 1180, 130, 90, "golpe", BLANCO)
def h_ve(cr, t, d):
    with cam(cr, t, d): capa(cr, bosque); bolsa(cr, 1240, 960, 1.15, .4, t); [hoja(cr, x, 950, 120, 150, r, None, 4) for x, r in ((980, .4), (1480, -.3), (1660, .5))]; salami(cr, 1530, 890, .6, "picaro", (-1, 0), t); august(cr, 640, 990, 1.2, "enfado" if t < 1.2 else "susto", (1, .4), t, md=(270, -270), gd="agarra", incl=.2); [linea(cr, [(900, 660), (1130, 850)], w, c) for w, c in ((30, INK), (16, MADERA))]
def h_sobre(cr, t, d):
    capa(cr, bosque, blur=14); k = rebote(t / .35); 
    with en(cr, 960, 520, k, -.03 + .02 * S(t * 2)): caja(cr, -640, -330, 1280, 660, 16); vol(cr, (255, 236, 190), 16, som=.15); linea(cr, [(-630, -320), (0, 60), (630, -320)], 9, (190, 160, 110)); gema(cr, -430, 190, 1.3, GC[0], 0, t); texto(cr, "CENTRO DEL DIAMANTE", 110, 140, 90, "golpe", (60, 40, 130), borde=0, fondo=0, maxw=840); texto(cr, "AMBERES", 110, 240, 90, "golpe", ROJO, borde=0, fondo=0)
    [mano(cr, x, 760, a, "agarra", PIEL, 2.0, ex) for x, a, ex in ((330, .2, 1), (1590, TAU / 2 - .2, -1))]
def h_interesa(cr, t, d):
    with cam(cr, t, d): capa(cr, bosque); [patrulla(cr, x, 860, 1.05, t + x, f) for x, f in ((330, False), (1590, True))]; bolsa(cr, 960, 960, 1.15, 0, t, "panico", (S(t * 7), 0)); poli_(cr, 560, 1010, 1.05, "susto", (1, .1), t, incl=.18, md=(210, -330), gd="señala", ad=.1); poli2(cr, 1360, 1010, 1.05, "susto", (-1, .1), t, incl=-.18, mi=(-210, -330), gi="señala", ai=TAU / 2 - .1); august(cr, 1720, 1020, .95, "feliz", (-1, 0), t, **JARRAS)
    a = max(0, S(t * 9)) ** 8; cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, BLANCO, .35 * a); cr.fill()
# ---------- 8 · el chivato ----------
def i_recogen(cr, t, d):
    with cam(cr, t, d): capa(cr, bosque); poli2(cr, 560, 1000, 1.18, "duda", (1, .6), t, incl=.22, md=(280, -260 - 60 * abs(S(t * 2))), gd="agarra", ad=.6); poli_(cr, 1400, 1000, 1.15, "normal", (-1, .4), t, mi=(-210, -400)); hoja(cr, 910, 700 - 70 * abs(S(t * 2)), 100, 130, .1 * S(t * 4), None, 3); [(caja(cr, 1080 + 90 * i, 850, 78, 120, 8), col(cr, (200, 240, 255), .6), cr.fill_preserve(), plano_borde(cr, 7), hoja(cr, 1119 + 90 * i, 915, 40, 56, .1, None, 2)) for i in range(3)]; caja(cr, 1130, 520, 150, 110, 12); vol(cr, (60, 60, 110), 9); elipse(cr, 1205, 580, 36, 36); vol(cr, (130, 220, 255), 7)
def i_hora(cr, t, d):
    with cam(cr, t, d): capa(cr, comisaria, None, (60, 50, 130)); oscuro(cr, .7, 960, 700, 900); flexo(cr, 960, 100, 960, 760); caja(cr, 520, 880, 880, 60, 12); vol(cr, MADERA, 11); bolsa(cr, 700, 880, .8, 0, t, "duda", (1, 0)); salami(cr, 1010, 880, .85, "susto", (S(t * 4), 0), t); hoja(cr, 1270, 740, 170, 230, .05, None, 5)
    poli_(cr, 240, 1030, 1.15, "enfado", (1, 0), t, md=(180, -340), mi=(-84, -200), incl=.1)
def i_sospechoso(cr, t, d):
    with cam(cr, t, d): grad(cr, 0, 800, (190, 196, 224), (226, 230, 246)); [(linea(cr, [(-60, 150 + 130 * i), (1980, 150 + 130 * i)], 6, (130, 136, 176)), texto(cr, str(180 - 20 * i), 120, 118 + 130 * i, 54, "golpe", (110, 116, 160), borde=0, fondo=0)) for i in range(5)]; damas(cr, 800, (160, 160, 200), (110, 110, 160)); salami(cr, 960, 900, 1.7, "panico", (S(t * 5), 0), t, 0, ((-190, -40), (190, -40))); caja(cr, 770, 880, 380, 130, 8); vol(cr, (40, 36, 70), 10); texto(cr, "SALAMI", 960, 944, 80, "golpe", BLANCO, borde=0, fondo=0); gotas(cr, 940, 480, t, 4, 1.3)
    a = max(0, S(t * 5)) ** 14; cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, BLANCO, .7 * a); cr.fill()
def adn(cr, x, y, h, t, e=1.0):
    p = [(x + S(i * .55 + t * 2) * 60 * e, y + i * h / 16) for i in range(17)]; q = [(2 * x - a, b) for a, b in p]; [linea(cr, [a, b], 9, GC[i % 5]) for i, (a, b) in enumerate(zip(p, q))]; [(linea(cr, z, 24 * e, INK, curva=True), linea(cr, z, 13 * e, c, curva=True)) for z, c in ((p, (255, 110, 150)), (q, (110, 190, 255)))]
def i_dequien(cr, t, d):
    with cam(cr, t, d): capa(cr, laboratorio); salami(cr, 960, 640, 1.15, "duda", (S(t * 2.4), 0), t); adn(cr, 960, 660, 320, t); noto(cr, 380, 1000, 1.18, "enfado" if t < d * .5 else "feliz", (1, 0), t, mi=(-190, -470), md=(190, -470)); monstruo(cr, 1540, 1000, 1.15, "feliz" if t < d * .5 else "enfado", (-1, 0), t, mi=(-190, -470), md=(190, -470)); flecha(cr, 800, 300, 520, 230, -.3, 46, k=ease(t / .4)); flecha(cr, 1120, 300, 1400, 230, .3, 46, k=ease((t - d * .5) / .4)); 
    [texto(cr, "?", x, 140, 150, "golpe") for x, z in ((380, 0), (1540, d * .5)) if t > z]
def i_reportaje(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (80, 170, 220)); maestro(cr, 420, 1010, 1.15, "duda", (1, 0), t, md=(230, -450), gd="agarra", ad=0)
    with en(cr, 1160, 540, 1, .02 * S(t * 2)): [(caja(cr, -470 if sg < 0 else 0, -330, 470, 660, 10), vol(cr, (255, 252, 244), 12, som=.12, d=.04)) for sg in (-1, 1)]; texto(cr, "EL GOLPE", -235, -260, 76, "golpe", ROJO, borde=0, fondo=0); gema(cr, -235, -90, 1.7, GC[0], 0, t); [linea(cr, [(-420, 70 + 40 * i), (-60 - 60 * (i % 2), 70 + 40 * i)], 9, (150, 146, 180)) for i in range(6)]; [linea(cr, [(50, -270 + 46 * i), (420 - 70 * (i % 3), -270 + 46 * i)], 9, (150, 146, 180)) for i in range(13)]
    x, y = 1370 + 40 * S(t * 2), 430 + 230 * S(t * 1.4); elipse(cr, x, y, 120, 120); col(cr, (200, 244, 255), .55); cr.fill_preserve(); col(cr, INK); cr.set_line_width(34); cr.stroke_preserve(); col(cr, AMARILLO); cr.set_line_width(19); cr.stroke(); texto(cr, "¿SALAMI?", x, y, 50, "golpe", ROJO, borde=0, fondo=0)
def i_cinta(cr, t, d):
    with cam(cr, t, d): capa(cr, laboratorio, None, (130, 80, 200)); cinta(cr, 760, 500, 2.4, .1 * S(t)); adn(cr, 1200, 230, 520, t, 1.3); flecha(cr, 960, 700, 1100, 520, -.3, 46, k=ease(t / .4)); genio(cr, 1610, 1000, 1.18, "susto" if t > 1 else "normal", (-1, 0), t, mi=(-110, -480), md=(110, -480)); poli_(cr, 260, 1000, 1.1, "picaro", (1, 0), t, md=(200, -430), gd="señala", ad=0)
def i_roma(cr, t, d):
    with cam(cr, t, d): capa(cr, juzgado); juez(cr, 960, 900, 1.2, "enfado", (0, .2), t, md=(230, -420 - 90 * abs(S(t * 5))), gd="puño", mi=(-230, -330)); caja(cr, 520, 720, 880, 330, 14); vol(cr, (170, 96, 56), 14, d=.05); texto(cr, "ROMA", 960, 880, 130, "golpe"); cinta(cr, 330, 780, 1.1, .2); 
    if t > 1.2: [linea(cr, p, w, c) for w, c in ((60, INK), (36, ROJO)) for p in ([(200, 650), (460, 910)], [(460, 650), (200, 910)])]
    genio(cr, 1640, 1010, 1.05, "feliz", (-1, -.2), t, **UP)
def i_sobran(cr, t, d):
    with cam(cr, t, d): capa(cr, juzgado, None, (70, 80, 150)); [juez(cr, 420 + 300 * i, 880, 1.0, ("enfado", "chulo", "enfado")[i], (1, 0), t + i, mi=(-120, -230), md=(120, -230)) for i in range(3)]; caja(cr, 180, 740, 1000, 320, 14); vol(cr, (150, 90, 60), 14, d=.05); texto(cr, "AMBERES", 680, 890, 130, "golpe"); n = int(clamp(t / 1.6) * 16); [hoja(cr, 1520 + 14 * S(i * 3), 1000 - 46 * i, 400, 60, .04 * S(i * 5), None, 0, ((255, 252, 244), (255, 230, 170), (200, 230, 255))[i % 3]) for i in range(n)]
    rot(cr, "PRUEBAS", 1500, 180, 96, t, 1.7)
def i_quien(cr, t, d):
    capa(cr, comisaria, None, (60, 50, 130), blur=8); oscuro(cr, .72, 960, 560, 900); [salami(cr, 480, 900, 1.15, "susto", (1, 0), t), bolsa(cr, 960, 900, 1.1, 0, t, "susto", (0, 0)), cinta(cr, 1400, 760, 1.4)]; [texto(cr, "?", x, 330 + 14 * S(t * 5 + x), 200, "golpe") for x in (480, 960, 1400)]
def i_papel(cr, t, d):
    k = rebote((t - .2) / .5) if t > .2 else 0; capa(cr, comisaria, None, (150, 50, 90)); rayos(cr, 960, 520, AMARILLO, .4, 20, t * .3); bolsa(cr, 960, 1080, 1.35, 0, t); y = lerp(900, 440, k); hoja(cr, 960, y, 500, 620, .03 * S(t * 4), "FACTURA", 0, (255, 250, 230), tam=100); ojos(cr, 960, y, 56, "feliz" if t > 1.6 else "picaro", (0, 0), t); boca(cr, 960, y + 140, 54, "feliz", t); [f(cr, x, 1030, 1.1, "susto", (sg, -.4), t, mi=(-130, -470), md=(130, -470)) for f, x, sg in ((poli_, 330, 1), (poli2, 1590, -1))]
def i_factura(cr, t, d):
    capa(cr, comisaria, None, (150, 50, 90), blur=12)
    with en(cr, 960, 530, 1 + .05 * ease(t / d), -.02):
        caja(cr, -620, -450, 1240, 900, 12); vol(cr, (255, 252, 240), 14, som=.1, d=.03); texto(cr, "FACTURA", -330, -360, 110, "golpe", ROJO, borde=0, fondo=0); texto(cr, "1 x EQUIPO DE VIDEOVIGILANCIA", 0, -210, 70, "golpe", (60, 40, 120), borde=0, fondo=0, maxw=1100); [linea(cr, [(-540, -120 + 50 * i), (540 - 200 * (i % 2), -120 + 50 * i)], 9, (190, 186, 214)) for i in range(2)]; k = ease((t - .5) / .6); caja(cr, -540, 40, 1080 * k + 2, 130, 10); plano(cr, (255, 230, 90)); texto(cr, "LEONARDO NOTARBARTOLO", 0, 106, 100, "golpe", INK, borde=0, fondo=0, maxw=1020); camaravig(cr, 0, 330, .9, 0, True, t); texto(cr, "CLIENTE", -400, 0, 48, "golpe", (150, 146, 180), borde=0, fondo=0)
    if t > 1.1: flecha(cr, 1720, 860, 1420, 690, -.3, 54, ROJO, ease((t - 1.1) / .3))
def i_compra(cr, t, d):
    ven = quien(peinado="rizos", pelo=(240, 130, 50), ropa=(80, 170, 240), gafas=True)
    with cam(cr, t, d): capa(cr, supermercado); ven(cr, 1360, 900, 1.15, "feliz", (-1, 0), t, mi=(-260, -430), md=(150, -300)); caja(cr, 860, 720, 900, 340, 14); vol(cr, (255, 160, 70), 13, d=.05); camaravig(cr, 1500, 690, .85, .1, True, t); noto(cr, 480, 1010, 1.2, "feliz", (1, 0), t, md=(300, -420), mi=(-120, -230)); hoja(cr, 960, 500, 170, 220, .1 * S(t * 6), "FACTURA", 4, tam=40)
    bocadillo(cr, "CON FACTURA, POR FAVOR", 620, 130, 74, (t - 1.4) / .3, (-110, 110))
def i_tarjeta(cr, t, d):
    with cam(cr, t, d): capa(cr, comisaria); genio(cr, 1560, 1010, 1.2, "agotado", (-.5, .6), t, mi=(-60, -500), md=(150, -240), gc=.1); hoja(cr, 860, 520, 820, 480, -.03, None, 0, (255, 250, 236)); caja(cr, 500, 330, 200, 240, 10); vol(cr, (120, 200, 240), 8); cr.save(); caja(cr, 504, 334, 192, 232, 8); cr.clip(); genio(cr, 600, 790, .62, "feliz", (0, 0), t, sombra_=False); cr.restore(); cr.new_path(); texto(cr, "E. D'ONORIO", 970, 390, 88, "golpe", (60, 40, 120), borde=0, fondo=0, maxw=460); [linea(cr, [(760, 480 + 56 * i), (1180 - 90 * i, 480 + 56 * i)], 11, (150, 146, 180)) for i in range(2)]; telefono(cr, 800, 650, .9, -.2); [linea(cr, [(860 + 60 * i, 650), (890 + 60 * i, 650)], 13, (60, 40, 120)) for i in range(5) if t > 1.2 + .2 * i]
def i_tique(cr, t, d):
    with cam(cr, t, d): capa(cr, cocina); caja(cr, 480, 720, 1000, 60, 10); vol(cr, MADERA, 12); [(caja(cr, x, 776, 50, 300, 4), vol(cr, osc(MADERA, .2), 9)) for x in (540, 1370)]; salami(cr, 720, 724, .85, "duda", (1, -.3), t); k = ease(t / 1.2); caja(cr, 1000, 720 - 460 * k, 240, 460 * k + 6, 4); vol(cr, BLANCO, 9, som=.12); texto(cr, "SALAMI", 1120, 330, 64, "golpe", ROJO, borde=0, fondo=0) if k > .95 else None; [linea(cr, [(1030, 400 + 44 * i), (1200 - 40 * (i % 2), 400 + 44 * i)], 7, (150, 146, 180)) for i in range(6) if k > .95]; poli2(cr, 300, 1010, 1.1, "duda", (1, -.1), t, md=(210, -430)); poli_(cr, 1650, 1010, 1.1, "susto", (-1, -.2), t, mi=(-260, -470), gi="señala", ai=TAU / 2)
def i_monitor(cr, t, d):
    capa(cr, comisaria, None, (60, 60, 150)); caja(cr, 430, 90, 1060, 740, 30); vol(cr, (60, 60, 100), 16, d=.04); cr.save(); caja(cr, 480, 140, 960, 640, 16); cr.clip(); cr.save(); cr.translate(480, 100); cr.scale(.52, .64); capa(cr, supermercado); monstruo(cr, lerp(200, 960, t / d), 1010, 1.2, "feliz", (1, 0), t, **paso(t * 7, 80, 30)); cr.restore(); [linea(cr, [(460, 150 + 22 * i), (1460, 150 + 22 * i)], 4, (20, 60, 60), .28) for i in range(29)]; cr.restore(); cr.new_path(); texto(cr, "REC", 1330, 190, 56, "golpe", ROJO); elipse(cr, 1250, 190, 14, 14); plano(cr, ROJO if S(t * 8) > 0 else (90, 30, 50), 4)
    [f(cr, x, 1230, 1.0, "susto", (0, -1), t, mi=(-120, -460), md=(120, -460)) for f, x in ((poli_, 680), (poli2, 1240))]
def i_embutido(cr, t, d):
    with cam(cr, t, d, 1.03, 1.12, 960, 400): capa(cr, supermercado); monstruo(cr, 900, 1020, 1.35, "feliz", (.6, -.4), t, md=(170, -500), gd="agarra", ad=-1.4, mi=(-190, -300))
    with en(cr, 1150, 300, 1, .3 + .05 * S(t * 4)): caja(cr, -56, -210, 112, 430, 56); vol(cr, (196, 50, 60), 12); [linea(cr, [(-50, -150 + 70 * i), (50, -120 + 70 * i)], 8, (255, 226, 200)) for i in range(5)]; ojos(cr, 0, -60, 22, "feliz", (0, 0), t); boca(cr, 0, 0, 20, "feliz", t)
    camaravig(cr, 1660, 330, 1.35, .3, True, t, -1); poli(cr, [(1540, 330), (1000, 160), (1000, 900)]); col(cr, (120, 230, 255), .22); cr.fill(); rot(cr, "SONRÍE", 500, 200, 110, t, 1.0)
def i_esquivan(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); [camaravig(cr, 300 + 440 * i, 260, 1.1, .7, True, t + i) for i in range(4)]; [poli(cr, [(370 + 440 * i, 280), (300 + 440 * i, 620), (620 + 440 * i, 620)]) or (col(cr, (120, 230, 255), .22), cr.fill()) for i in range(4)]; [f(cr, lerp(100, 700, t / d) + 330 * i, 1010, .82, e, (1, -.6), t + i, **{**paso(t * 6 + i, 60, 24, False), "cad": (0, -140), "incl": .5, "mi": (60, -200), "md": (190, -240)}) for i, (f, e) in enumerate(((rapido, "panico"), (genio, "picaro"), (noto, "picaro")))]
def i_super(cr, t, d):
    with cam(cr, t, d, 1.04, 1.14): capa(cr, supermercado); rayos(cr, 960, 460, AMARILLO, .35, 20, t * .4); camaravig(cr, 940, 560, 3.2, .1 * S(t * 3), True, t); elipse(cr, 900, 760, 90, 90); vol(cr, AMARILLO, 11); texto(cr, "1", 900, 760, 110, "golpe", BLANCO); [poli(cr, [(900 + sg * 10, 690), (900 + sg * 80, 690), (900 + sg * 110, 600), (900 + sg * 50, 600)]) or vol(cr, ROJO, 7) for sg in (-1, 1)]; [f(cr, x, 1050, .95, "feliz", (sg, -.7), t, mi=(-50, -330 + 24 * S(t * 16)), md=(50, -330 - 24 * S(t * 16))) for f, x, sg in ((poli_, 330, 1), (poli2, 1590, -1))]
def i_complice(cr, t, d):
    with cam(cr, t, d, 1.03, 1.12, 960, 640): capa(cr, celda); salami(cr, 960, 930, 2.0, "triste" if t < 1.5 else "picaro", (0, .3) if t < 1.5 else (.6, 0), t)
    [(linea(cr, [(x, -60), (x, 1140)], 44), linea(cr, [(x, -60), (x, 1140)], 27, METAL)) for x in (90, 330, 1590, 1830)]; rot(cr, "CÓMPLICE", 960, 170, 130, t, 1.6)
# ---------- 9 · la vuelta ----------
def j_viernes(cr, t, d):
    capa(cr, calle_amberes, blur=6); k = min(4, int(t * 2.4)); D_ = (("LUNES", "17"), ("MARTES", "18"), ("MIÉRCOLES", "19"), ("JUEVES", "20"), ("VIERNES", "21"))[k]; calendario(cr, 960, 570, 1.5, *D_, .04 * S(t * 12) * (k < 4)); maestro(cr, 330, 1020, 1.05, "susto", (1, -.2), t, mi=(-110, -480), md=(110, -480)); salami(cr, 1620, 1010, .95, "susto", (-1, -.3), t)
def j_vuelve(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); edificio(cr, 1240, 870, 1.2); [patrulla(cr, 1700, 960, 1.0, t, True)]; noto(cr, lerp(200, 900, t / d), 1010, 1.15, "chulo", (1, 0), t, **{**paso(t * 7, 84, 44), "mi": (-84, -210)}); rot(cr, "¿PERO QUÉ HACES?", 640, 140, 90, t, .8)
def j_correo(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (150, 110, 230)); [(caja(cr, 960 + 190 * (i % 4), 250 + 150 * (i // 4), 176, 136, 8), vol(cr, (190, 200, 230), 8), caja(cr, 990 + 190 * (i % 4), 290 + 150 * (i // 4), 116, 22, 6), plano(cr, INK)) for i in range(16)]; [sobre(cr, 830, 560 - 60 * i, .6, .1 * S(t * 3 + i)) for i in range(3)]; noto(cr, 560, 1010, 1.2, "feliz", (S(t * 3), 0), t, md=(240, -330), mi=(-200, -560 + 26 * S(t * 11))); gotas(cr, 560, 240, t, 2) if t > 1.8 else None
def j_reconoce(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (150, 110, 230)); jefa(cr, 560, 1010, 1.22, "picaro" if t > .7 else "susto", (1, 0), t, md=(250, -420 + 14 * S(t * 8)), mi=(-110, -230)); noto(cr, 1300, 1010, 1.2, "duda", (-1, 0), t, mi=(-120, -300)); bocadillo(cr, "¿UN CAFÉ?", 640, 130, 96, (t - .8) / .3, (-60, 110)); caja(cr, 836, 480, 74, 80, 14); vol(cr, BLANCO, 8); [linea(cr, [(856 + 20 * i, 462), (850 + 20 * i + 8 * S(t * 5 + i), 420)], 7, BLANCO, .8) for i in range(2)]
def j_policia(cr, t, d):
    with cam(cr, t, d): capa(cr, oficina, None, (150, 110, 230)); k = ease(t / .4); noto(cr, 960, 1010, 1.2, "panico", (S(t * 9), 0), t, **UP); poli_(cr, lerp(-200, 520, k), 1010, 1.2, "enfado", (1, 0), t, md=(250, -400), gd="señala", ad=-.1, incl=.12); poli2(cr, lerp(2120, 1400, k), 1010, 1.2, "enfado", (-1, 0), t, mi=(-250, -400), gi="señala", ai=TAU / 2, incl=-.12); gotas(cr, 960, 210, t, 4)
    rojo(cr, t)
def j_diez(cr, t, d):
    with cam(cr, t, d): capa(cr, juzgado); juez(cr, 1300, 900, 1.15, "enfado", (-1, .2), t, md=(210, -400 - 90 * abs(S(t * 5))), gd="puño", mi=(-200, -300)); caja(cr, 940, 740, 740, 320, 14); vol(cr, (170, 96, 56), 14, d=.05); noto(cr, 480, 1010, 1.18, "triste", (1, .2), t, mi=(-30, -230), md=(30, -230)); caja(cr, 420, 750, 120, 34, 14); vol(cr, METAL, 8)
    rot(cr, "10 AÑOS", 480, 160, 120, t, 1.2)
def j_cinco(cr, t, d):
    capa(cr, celda); [f(cr, x, 1010, 1.12, e, (S(t + i), 0), t + i, mi=(-150, -400), md=(150, -400), gi="puño", gd="puño") for i, (f, x, e) in enumerate(((genio, 400, "triste"), (monstruo, 960, "enfado"), (rapido, 1520, "panico")))]; [(linea(cr, [(x, -60), (x, 1140)], 40), linea(cr, [(x, -60), (x, 1140)], 24, METAL)) for x in (100, 250, 550, 680, 810, 1110, 1240, 1370, 1670, 1820)]
    [rot(cr, "5", x, 130, 130, t, .3 + .3 * i) for i, x in enumerate((400, 960, 1520))]
def j_sale(cr, t, d):
    with cam(cr, t, d): capa(cr, carretera); caja(cr, -100, 160, 760, 760, 6); vol(cr, (150, 150, 180), 14, d=.03); caja(cr, 380, 470, 220, 450, 6); vol(cr, (50, 44, 80), 10); [linea(cr, [(40 + 90 * i, 250), (40 + 90 * i, 390)], 16) for i in range(3)]; poli_(cr, 760, 1000, 1.05, "enfado", (1, 0), t, md=(230, -400)); hoja(cr, 1060, 540, 250, 330, .06 * S(t * 4), "A PAGAR", 4, (255, 240, 200), tam=60); noto(cr, 1400, 1010, 1.18, "picaro", (1, -.2), t, **paso(t * 6, 60, 30))
    rot(cr, "2009", 1660, 190, 110, t, .2)
def j_paris(cr, t, d):
    with cam(cr, t, d): capa(cr, aeropuerto); q = t > 1.3; maleta(cr, 700, 1000, .9, 0, (70, 160, 230)); noto(cr, 940, 1010, 1.18, "panico" if q else "feliz", (1, 0), t, **(UP if q else dict(mi=(-190, -250), md=(120, -240)))); poli2(cr, 1420, 1010, 1.18, "enfado", (-1, 0), t, mi=(-220, -480), gi="abierta", ai=-2.2); poli_(cr, 330, 1010, 1.05, "enfado", (1, 0), t, md=(200, -400), gd="señala", ad=0); rot(cr, "PARÍS 2013", 960, 140, 110, t, .2)
def j_celda(cr, t, d):
    capa(cr, celda); noto(cr, 960, 1010, 1.25, "triste", (0, .3), t, mi=(-190, -420), md=(190, -420), gi="puño", gd="puño"); [(linea(cr, [(x, y), (x, y + 60)], 9, BLANCO)) for x in range(1400, 1700, 40) for y in (300, 400)]; x0 = lerp(-1300, 0, clamp(t / .25)); [(linea(cr, [(x + x0, -60), (x + x0, 1140)], 44), linea(cr, [(x + x0, -60), (x + x0, 1140)], 27, METAL)) for x in range(110, 1900, 200)]
def vict(i): return (quien(peinado="moño", pelo=(200, 200, 214), ropa=(90, 120, 170), falda=(90, 120, 170)), quien(pelo=(70, 50, 40), barba=True, ropa=(120, 100, 90), gorro="chistera", cg=(40, 36, 60)), quien(pelo=(120, 70, 40), ropa=(150, 90, 100), gafas=True))[i]
def k_vacia(cr, t, d):
    with cam(cr, t, d, 1.02, 1.08): capa(cr, boveda, None, (80, 90, 140), True, 60); cajita(cr, 1150, 560, .95, .85, "ABC"); vict(0)(cr, 620, 1010, 1.2, "triste", (1, .2), t, md=(210, -330), mi=(-60, -440))
def k_sinseguro(cr, t, d):
    with cam(cr, t, d, 1.02, 1.08): capa(cr, calle_amberes); oscuro(cr, .28); [vict(i)(cr, 430 + 530 * i, 1010, (1.12, .95, 1.12)[i], "triste", (0, .4), t + i, mi=(-40, -260), md=(40, -260)) for i in range(3)]
    k = ease((t - .5) / .4); hoja(cr, 960, 160, 640, 220, -.02, "SEGURO", 1, tam=100); [linea(cr, [(700, 116), (700 + 520 * k, 130)], w, c) for w, c in ((26, INK), (13, ROJO)) if k > .05]
def k_balanza(cr, t, d):
    a = .16 * ease(t / .8)
    with cam(cr, t, d, 1.02, 1.06): capa(cr, juzgado, None, (90, 80, 140)); [linea(cr, [(960, 940), (960, 240)], w, c) for w, c in ((50, INK), (32, AMARILLO))]; caja(cr, 800, 930, 320, 50, 14); vol(cr, AMARILLO, 10)
    P = [(960 + sg * 520 * C(a), 250 + sg * 520 * S(a)) for sg in (-1, 1)]; linea(cr, P, 50); linea(cr, P, 32, AMARILLO)
    for (x, y), n in zip(P, (0, 1)):
        linea(cr, [(x - 190, y + 330), (x, y), (x + 190, y + 330)], 9); (monton(cr, x, y + 334, 330, 260, 4, .9), None) if n else (gema(cr, x, y + 280, .6), lingote(cr, x - 70, y + 310, .6)); cr.new_sub_path(); cr.arc(x, y + 326, 210, .0, TAU / 2); cr.close_path(); vol(cr, AMARILLO, 10)
    texto(cr, "4,5 M", P[0][0], P[0][1] + 640, 110, "golpe"); texto(cr, "100 M", P[1][0], P[1][1] + 625, 110, "golpe")
def k_callan(cr, t, d):
    with cam(cr, t, d): capa(cr, comisaria, None, (90, 80, 140)); poli_(cr, 1360, 1010, 1.15, "duda", (-1, 0), t, mi=(-190, -350), md=(60, -330)); hoja(cr, 1130, 640, 210, 280, .05, "FALTA", 3, tam=54); vict(1)(cr, 620, 1010, 1.15, "asco", (S(t * 2.2), .2), t, mi=(-120, -230), md=(90, -480), gd="señala", ad=-1.57)
def k_cifra(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes, blur=10); caja(cr, 400, 200, 1120, 380, 30); vol(cr, (60, 40, 110), 16, d=.05); [(caja(cr, 450 + 172 * i, 260, 154, 260, 14), vol(cr, BLANCO, 9), texto(cr, "?" if i > 2 or S(t * 3 + i) > .3 else str(int(t * 9 + i * 3) % 10), 527 + 172 * i, 390, 170, "golpe", (60, 40, 120), borde=0, fondo=0)) for i in range(6)]; maestro(cr, 960, 1070, .6, "duda", (0, -1), t, mi=(-200, -330), md=(200, -330))
# ---------- 10 · el último cuento ----------
def m_tele(cr, t, d):
    with cam(cr, t, d): capa(cr, salon, None, (60, 50, 140)); caja(cr, 420, 130, 1080, 730, 40); vol(cr, (170, 100, 60), 16, d=.05); cr.save(); caja(cr, 480, 190, 960, 610, 30); cr.clip(); grad(cr, 0, 900, (60, 150, 200), (150, 220, 230)); noto(cr, 960, 1000, 1.3, "chulo" if S(t) > 0 else "feliz", (.2, 0), t, mi=(-220, -400 + 20 * S(t * 5)), md=(220, -430 + 20 * S(t * 6)), sombra_=False); cr.restore(); cr.new_path(); caja(cr, 480, 190, 960, 610, 30); plano_borde(cr, 12); salami(cr, 960, 1080, .8, "duda", (0, -1), t)
    rot(cr, "2009", 660, 720, 110, t, .3)
def m_vacias(cr, t, d):
    capa(cr, boveda, None, (120, 90, 190), blur=10); [cajita(cr, 380 + 580 * i, 470, 1.0, .85, "XYZ") for i in range(3)]; [(elipse(cr, 440 + 580 * i + 60 * S(t * 3 + i), 470 + 40 * S(t * 5 + i) - (10 * abs(S(t * 20)) + 8), 22, 12), vol(cr, (220, 214, 190), 5), elipse(cr, 440 + 580 * i + 60 * S(t * 3 + i), 470 + 40 * S(t * 5 + i), 8, 18), plano(cr, (120, 100, 90), 4)) for i in range(3)]; noto(cr, 960, 1100, 1.0, "triste" if t < 1.2 else "picaro", (0, -.7), t, mi=(-230, -400), md=(230, -400))
def m_seguro(cr, t, d):
    with cam(cr, t, d): capa(cr, noche_ciudad); [comer(cr, x, 1010, 1.05, "feliz", (sg, 0), t + x, mi=(-70, -330 + 20 * S(t * 14)), md=(70, -330 - 20 * S(t * 14))) for x, sg in ((560, 1), (1360, -1))]; [linea(cr, [(960, 940), (960, 230)], w, c) for w, c in ((34, INK), (18, METAL))]; cr.move_to(470, 400); cr.curve_to(560, 60, 1360, 60, 1450, 400); [cr.curve_to(1450 - 245 * i - 60, 350, 1450 - 245 * i - 185, 350, 1450 - 245 * (i + 1), 400) for i in range(4)]; cr.close_path(); vol(cr, (240, 60, 90), 13); texto(cr, "SEGURO", 960, 270, 120, "golpe", BLANCO); [fajo_(cr, 560 + 200 * i, 420 + 520 * ((t * .8 + i * .23) % 1), t + i, .8) for i in range(5)]
def m_cine(cr, t, d):
    with cam(cr, t, d): capa(cr, salon, None, (110, 30, 60)); caja(cr, 640, 200, 900, 560, 16); vol(cr, (40, 36, 60), 16, d=.04); [(poli(cr, [(640 + 150 * i, 200), (715 + 150 * i, 200), (675 + 150 * i, 300), (600 + 150 * i, 300)]), plano(cr, BLANCO, 5)) for i in range(6)]; k = abs(S(t * 2.4)); 
    with en(cr, 640, 200, 1, -.35 * k): caja(cr, 0, -100, 900, 96, 10); vol(cr, (60, 54, 90), 12); [(poli(cr, [(40 + 150 * i, -98), (115 + 150 * i, -98), (155 + 150 * i, -6), (80 + 150 * i, -6)]), plano(cr, BLANCO, 5)) for i in range(6)]
    texto(cr, "EL CUENTO", 1090, 470, 130, "golpe"); texto(cr, "TOMA 1", 1090, 640, 90, "golpe", BLANCO); maestro(cr, 340, 1010, 1.15, "agotado", (1, 0), t, md=(150, -260))
def m_sinseguro(cr, t, d):
    seg = quien(pelo=(90, 60, 40), ropa=(60, 90, 200), gafas=True); x = lerp(900, 330, ease((t - 1.6) / 1.6)); huye = t > 1.6
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 1380, 1000, 1.05); [(cr.new_path(), cr.arc(x_, y_, r_ * (1 + .06 * S(t * 7 + i)), 0, TAU), col(cr, INK), cr.set_line_width(26), cr.stroke_preserve(), col(cr, ROJO), cr.set_line_width(14), cr.stroke()) for i, (x_, y_, r_) in enumerate(((1380, 470, 130), (1610, 760, 70), (1170, 380, 60))) if t > .5 + .35 * i]; seg(cr, x, 1010, 1.15, "panico" if huye else "duda", (-1 if huye else 1, 0), t, **({**paso(t * 13, 110, 60), "flip": False} if huye else dict(md=(210, -430), gd="señala", mi=(-120, -240)))); hoja(cr, x - 170, 620, 190, 250, .1 * S(t * 8), "PÓLIZA", 3, tam=50)
    rot(cr, "SIN ASEGURAR", 960, 150, 110, t, 2.0)
def m_nocompro(cr, t, d):
    with cam(cr, t, d): capa(cr, museo, None, (90, 40, 150)); noto(cr, 1420, 1010, 1.15, "feliz", (-1, 0), t, mi=(-250, -430), gi="agarra", ai=TAU / 2, md=(130, -260)); maestro(cr, 560, 1010, 1.25, "chulo", (1, 0), t, md=(230, -450), ad=-1.2, mi=(-84, -200), gc=.12 * S(t * 7))
    with en(cr, 1060, 520, 1.1, .06 * S(t * 5)): caja(cr, -120, -150, 240, 300, 8); vol(cr, (190, 40, 80), 10); texto(cr, "CUENTO", 0, -30, 60, "golpe", AMARILLO, borde=0, fondo=0); texto(cr, "9,99 $", 0, 70, 50, "golpe", BLANCO, borde=0, fondo=0)
def m_bolsillos(cr, t, d):
    with cam(cr, t, d): capa(cr, juzgado); noto(cr, 960, 1020, 1.15, "feliz", (S(t * 4), -.2), t, mi=(-220, -430), md=(220, -430), torso=lambda c, m: (_tr(c, m), [gema(c, sg * (64 + 12 * j), -60 + 26 * j, .55, GC[(j + (sg > 0)) % 5], .4 * sg, t + j, 6) for sg in (-1, 1) for j in range(3)])); gotas(cr, 960, 160, t, 3, 1.2); [gema(cr, 960 + sg * (150 + 40 * i), 700 + 300 * ((t * 1.2 + i * .4) % 1), .8, GC[i], t * 3, t) for sg in (-1, 1) for i in range(2)]; flecha(cr, 1560, 480, 1100, 720, .25, 52, k=ease((t - .8) / .4)); rot(cr, "¿NO HABÍA NADA?", 960, 110, 100, t, 1.2)
from vivo import _torso as _tr
def m_diecisiete(cr, t, d):
    with cam(cr, t, d): capa(cr, cocina, None, (90, 170, 220)); caja(cr, 660, 250, 860, 700, 30); vol(cr, (100, 110, 160), 16, d=.05); caja(cr, 730, 320, 720, 560, 14); vol(cr, (40, 28, 76), 11, brillo=False); halo(cr, 1090, 600, 460, (150, 240, 255), .6); [gema(cr, 810 + 112 * (i % 6), 440 + 170 * (i // 6), .85 * rebote((t - .06 * i) / .2) if t > .06 * i else .01, GC[i % 5], 0, t + i) for i in range(17)]; poli_(cr, 370, 1010, 1.15, "susto", (1, 0), t, md=(230, -430), gd="señala", ad=0)
    rot(cr, "17", 1660, 260, 170, t, .8)
def m_rastro(cr, t, d):
    with cam(cr, t, d): capa(cr, desierto); maestro(cr, 640, 1000, 1.1, "duda", (S(t * 2), -.1), t, md=(120, -560), ad=-.3, mi=(-84, -200)); x = lerp(900, 1900, t / d); [cr.new_path() or (cr.arc(x, 880, 34 + 22 * i, t * 5 + i, t * 5 + i + 4.6), col(cr, (170, 100, 50)), cr.set_line_width(9), cr.stroke()) for i in range(3)]; gema(cr, 1500, 950, .5, GC[0], .3, t); texto(cr, "?", 1250, 400, 260, "golpe")
def m_campo(cr, t, d):
    with cam(cr, t, d): capa(cr, carretera); caja(cr, 1130, 420, 560, 440, 8); vol(cr, (255, 214, 150), 13, d=.05); poli(cr, [(1070, 440), (1410, 210), (1750, 440)]); vol(cr, (214, 80, 60), 13); caja(cr, 1340, 610, 140, 250, 8); vol(cr, (110, 70, 50), 9); caja(cr, 1540, 200, 60, 130, 4); vol(cr, (180, 90, 70), 9); [(elipse(cr, 1570 + 30 * S(t + i), 170 - 80 * i - 40 * ((t * .6) % 1), 34 + 12 * i, 28 + 8 * i), plano(cr, BLANCO, 0, .8)) for i in range(3)]; noto(cr, 520, 1000, 1.15, "feliz", (1, 0), t, md=(190, -350), pelo=(214, 214, 224)); [saco(cr, 830 + 130 * (i % 2) + 60 * (i // 2), 1000 - 170 * (i // 2), 1.0, 0, (190, 130, 80)) for i in range(3)]
    rot(cr, "LEÑA PRENSADA", 560, 150, 96, t, .6)
def m_sinnombre(cr, t, d):
    capa(cr, calle_amberes, None, True); q = clamp((t - 1.2) / 1.4); cr.push_group(); rey_(cr, lerp(760, 1300, t / d), 1010, 1.2, t, **paso(t * 6, 80, 40)); cr.pop_group_to_source(); cr.paint_with_alpha(1 - .85 * q); llave(cr, 1240, 900, .9, .1); flecha(cr, 1650, 560, 1350, 830, .25, 48, k=ease((t - 1.6) / .4))
def m_alas(cr, t, d):
    with cam(cr, t, d): capa(cr, carretera)
    for i in range(9):
        x, y = 160 + 200 * i + 40 * S(t * 2 + i), 760 - 60 * (i % 3) - t * 170 + 40 * S(t * 3 + i * 2); a = .5 * S(t * 16 + i)
        for sg in (-1, 1):
            with en(cr, x + sg * 40, y - 14, 1, sg * (-.3 + a), sg): suave(cr, [(0, 0), (50, -60), (120, -50), (96, -10), (40, 22)]); vol(cr, BLANCO, 7)
        gema(cr, x, y, 1.0, GC[i % 5], 0, t + i); ojos(cr, x, y - 12, 12, "picaro" if i % 2 else "feliz", (0, 0), t)
    maestro(cr, 960, 1040, 1.0, "triste", (S(t), -1), t, md=(150, -560 + 24 * S(t * 7)))
def m_barreras(cr, t, d):
    with cam(cr, t, d): capa(cr, antesala); puerta(cr, 960, 1000, .9, .7); [f(cr, x, 1010, 1.0, "chulo", (sg, 0), t + x, **JARRAS) for f, x, sg in ((noto, 330, 1), (monstruo, 1590, -1))]
    tablero(cr, 10, t, 900, 130, .98)
def m_aplasta(cr, t, d):
    k = clamp(t / .3); capa(cr, bosque); [f(cr, x, 1040, .9, "panico", (0, -1), t + x, mi=(-150, -520), md=(150, -520)) for f, x in ((genio, 250), (noto, 640), (monstruo, 1290), (rapido, 1680))]; bolsa(cr, 960, lerp(-200, 960, k * k), 2.6 * (1 + .04 * S(t * 26) * max(0, 1 - t)), 0, t, "chulo", (0, .4)); polvo(cr, 960, 980, (t - .28) / .6, 4)
def m_pereza(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_amberes); puerta(cr, 660, 1000, 1.0); [camaravig(cr, x, 250, .9, .3 * S(t * 2 + x), True, t) for x in (230, 1080)]; caja(cr, 1240, 330, 420, 460, 10); vol(cr, (30, 24, 70), 12, brillo=False); halo(cr, 1450, 560, 300, AMARILLO, .7); a = .5 + .2 * S(t * 1.6)
    with en(cr, 1240, 330): cr.scale(a * .5, 1); caja(cr, 0, 0, 420, 460, 6); col(cr, (150, 225, 255), .7); cr.fill_preserve(); plano_borde(cr, 13)
    maestro(cr, 1180, 1020, 1.0, "picaro", (1, -.3), t, md=(200, -450), gd="señala", ad=-.4, mi=(-84, -200)); salami(cr, 1500, 800, .7, "feliz", (-1, 0), t); flecha(cr, 1800, 160, 1640, 330, .2, 46, k=ease((t - 1.2) / .4))
def m_papelito(cr, t, d):
    k = clamp(t / .5); capa(cr, comisaria, None, (150, 50, 90)); [f(cr, x, 1060, .95, "susto", (0, -1), t + x, mi=(-130, -500), md=(130, -500)) for f, x in ((genio, 420), (noto, 780), (monstruo, 1180), (rapido, 1540))]; hoja(cr, 960, lerp(-200, 260, ease(k)) + 14 * S(t * 3), 300, 380, .1 * S(t * 3), "FACTURA", 0, (255, 250, 230), tam=62); y = lerp(-200, 260, ease(k)) + 14 * S(t * 3); ojos(cr, 960, y, 34, "picaro", (0, .5), t); boca(cr, 960, y + 90, 32, "picaro", t)
def m_jubilados(cr, t, d):
    with cam(cr, t, d): capa(cr, calle_londres); [f(cr, 420 + 540 * i, 1010, 1.18, e, (S(t * 2 + i), 0), t + i, mi=(-150, -240), md=(170, -360)) for i, (f, e) in enumerate(zip(abu, ("feliz", "picaro", "enfado")))]; [(linea(cr, [(610, 1010), (610, 600)], w, c)) for w, c in ((30, INK), (16, MADERA))]; q = 5 * S(t * 40); caja(cr, 1640, 540 + q, 170, 120, 20); vol(cr, ROJO, 10); poli(cr, [(1810, 565 + q), (1810, 635 + q), (1900, 600 + q)]); vol(cr, METAL, 8)
def m_bus(cr, t, d):
    q = min(t, 3.4); x = lerp(-700, 900, ease(q / 3.0)); capa(cr, calle_londres, dx=lerp(60, -60, ease(q / 3.4))); autobus(cr, x, 990, 1.12, q if t < 3 else 3, ((1, "feliz"),)); 
    if t > .8: caja(cr, 1700, 430, 26, 560, 6); vol(cr, METAL, 8); elipse(cr, 1713, 390, 84, 84); vol(cr, ROJO, 10); caja(cr, 1600, 356, 226, 66, 6); vol(cr, (40, 60, 160), 8); texto(cr, "BUS", 1713, 390, 54, "golpe", BLANCO, borde=0, fondo=0)

w = "whoosh"
PLANOS = {
    "f1": [(None, f_bosque, "nada"), ("medio", f_medio, "boing")], "f2": [(None, f_sobres, "papel papel@.3"), ("piedrecitas", f_piedras, "ding")], "f3": [(None, f_harto, w), ("Llama", f_llama, "clac pop@.2")],
    "f4": [(None, f_corren, "boom whoosh@.4"), ("aparecido", f_reventada, "boom"), ("diez", f_diez, "clac clac@.4 clac@.8 clac@1.2")], "f5": [(None, f_cien, "boom sello@.25"), ("diamantes", f_lluvia, "ding ding@.6")],
    "f6": [(None, f_foco, "clac"), ("Pues", f_inocente, "boing pop@.5")], "f7": [(None, f_abrir, "riser"), ("Dentro", f_chivato, "papel papel@.4 pop@1.1")],
    "a1": [(None, a_mapa, "whoosh pop@.6 sello@.75")], "a2": [(None, a_calles, "whoosh"), ("ocho", a_ocho, "pop pop@.2 pop@.4 pop@.6")], "a3": [(None, a_camaras, w), ("bolardos", a_bolardos, "whoosh boom@.7"), ("comisaría", a_comisaria, w)],
    "a4": [(None, a_edificio, w), ("Trece", a_trece, "riser"), ("dos", a_sotano, "whoosh ding@1")], "a5": [(None, a_alquila, "whoosh toc@.3 clac@1.7"), ("Dice", a_joyas, "ding")], "a6": [(None, a_nombre, "whoosh sello@.3"), ("Turín", a_turin, "papel boom@.3")], "a7": [(None, a_nadie, "toc")],
    "a8": [(None, a_acceso, "whoosh pop@.4"), ("propia", a_caja, "clac ding@.4")], "a9": [(None, a_colarse, "whoosh sello@.2"), ("bienvenida", a_bienvenido, "ding")], "a10": [(None, a_dosanos, "papel papel@.5 papel@1 papel@1.6")],
    "b1": [(None, b_baja, "riser ding@.9 ding@1.9"), ("Ahí", b_puerta, "boom")], "b2": [(None, b_toneladas, "boom@.2"), ("Treinta", b_regla, "whoosh pop@1.2")], "b3": [(None, b_llave, w), ("combinación", b_dial, "clac clac@1.3 clac@1.7 clac@2.1")], "b4": [(None, b_combis, "riser ding@1.2"), ("Probando", b_treinta, "tictac tictac@1 tictac@2")],
    "b5": [(None, b_iman, "clac boom@1.6")], "b6": [(None, b_golpes, "toc toc@.6 toc@1.2"), ("detrás", b_reja, "clac boom@.1")], "b7": [(None, b_dentro, "ding pop@.3"), ("sensor", b_sensores, "clac clac@.7 clac@1.4")], "b8": [(None, b_cuerpo, "nada boom@1.6")], "b9": [(None, b_tablero, "clac clac@.3 clac@.6"), ("varias", b_encasa, "ding ding@.7")],
    "c1": [(None, c_banda, "pop pop@.25 pop@.5 pop@.75 boom@1.1"), ("prensa", c_escuela, w)], "c2": [(None, c_genio, "whoosh sello@.2"), ("Según", c_donorio, "papel")], "c3": [(None, c_monstruo, "boom sello@.2"), ("Ferdinando", c_finotto, "papel")], "c4": [(None, c_rapido, "whoosh sello@.2"), ("Quédate", c_nervios, "boing")],
    "c5": [(None, c_rey, "whoosh ding@.2"), ("Hoy", c_sinnombre, "papel")], "c6": [(None, c_encargo, "whoosh pop@.3"), ("copia", c_copia, "toc toc@.6 toc@1.2")], "c7": [(None, c_nada, "whoosh pop@1")], "c8": [(None, c_nota, "papel papel@.5"), ("abre", c_cuentos, "whoosh")],
    "d1": [(None, d_tapa, "clac")], "d2": [(None, d_camarita, "whoosh ding@.5"), ("grabación", d_extintor, "clac pop@.6")], "d3": [(None, d_selby, "whoosh pop@1"), ("aquellos", d_lupa, w)], "d4": [(None, d_versiones, "papel papel@.3 clac@1.4")], "d5": [(None, d_valentin, "ding"), ("Notarbartolo", d_baja, w)],
    "d6": [(None, d_saca, "whoosh ding@.5"), ("rocía", d_rocia, "flash flash@.4 flash@.8 boing@1.6")], "d7": [(None, d_marcador, "whoosh ding@1.5")], "d8": [(None, d_vacio, w), ("noche", d_noche, "boom")],
    "e1": [(None, e_medianoche, "whoosh tictac@.5")], "e2": [(None, e_balcon, "whoosh toc@.6"), ("policía", e_garaje, "clac whoosh@.9")], "e3": [(None, e_tapan, "whoosh pop@.5"), ("imán", e_iman, "clac"), ("placa", e_placa, "whoosh clac@.8")], "e4": [(None, e_clic, "clac clac@.9"), ("Falta", e_falta, "pop")],
    "e5": [(None, e_cuartito, "whoosh toc@.4"), ("original", e_gancho, "ding ding@.6")], "e6": [(None, e_contraste, "boom pop@1.3")], "e7": [(None, e_apagan, "clac@.4"), ("puerta", e_abre, "riser"), ("reja", e_reja, "toc boom@.8")], "e8": [(None, e_ciegas, "nada"), ("planta", e_escoba, "whoosh boing@1.2")],
    "e9": [(None, e_cinta, "papel@.5")], "e10": [(None, e_encienden, "clac tictac@1.2")], "e11": [(None, e_suscribe, "whoosh pop@2.4 clac@3.2 ding@3.3"), ("próximo", e_abuelos, "boom"), ("Pero", e_mejor, "clac clac@.2")],
    "g1": [(None, g_muro, "boom sello@.5"), ("Cada", g_clave, "clac clac@.4 clac@.8")], "g2": [(None, g_aparato, "toc toc@.5 toc@1"), ("cerradura", g_revienta, "toc boom@.7 ding@.8"), ("Unos", g_tres, "tictac")], "g3": [(None, g_109, "boom sello@.1")], "g4": [(None, g_calcu, "pop pop@.3 pop@.6 ding@2.2 ding@3.4"), ("Él", g_horas, "tictac tictac@1 tictac@2")],
    "g5": [(None, g_estornudo, "riser@.6 boom@1.7"), ("herramienta", g_herramientas, "pop pop@.25 pop@.5"), ("alguien", g_adorno, "nota")], "g6": [(None, g_detodo, "clac clac@.3 clac@.6 ding@1")], "g7": [(None, g_quilate, "ding sello@.8"), ("veinte", g_maleta, "whoosh boom@.2")], "g8": [(None, g_dejan, "whoosh ding@1")], "g9": [(None, g_cintas, "whoosh clac@.5"), ("amanece", g_amanece, "ding")],
    "h1": [(None, h_brindis, "ding ding@.4"), ("Pero", h_bolsa, "boom@.2")], "h2": [(None, h_coche, w), ("plan", h_francia, "whoosh pop@1")], "h3": [(None, h_panico, "boing"), ("Dice", h_aguanta, "boom pop@1.2")], "h4": [(None, h_desvian, "riser"), ("bolsa", h_vuela, "whoosh boom@1.1")], "h5": [(None, h_esparce, "papel papel@.4 papel@.8"), ("medio", h_medio, "boom@.3")],
    "h6": [(None, h_equivocado, "toc")], "h7": [(None, h_august, "whoosh sello@.3"), ("cazaba", h_comadrejas, "boing boing@.8")], "h8": [(None, h_doscportres, "clac")], "h9": [(None, h_ve, w), ("mira", h_sobre, "papel ding@1.2")], "h10": [(None, h_interesa, "boom flash@.4 flash@1.1 flash@1.8")],
    "i1": [(None, i_recogen, "papel flash@.8"), ("Hora", i_hora, "clac")], "i2": [(None, i_sospechoso, "flash flash@1.2"), ("Unos", i_dequien, w)], "i3": [(None, i_reportaje, "papel"), ("Habla", i_cinta, "ding")], "i4": [(None, i_roma, "toc sello@1.2"), ("jueces", i_sobran, "papel papel@.4 papel@.8 papel@1.2 sello@1.7")], "i5": [(None, i_quien, "boom")],
    "i6": [(None, i_papel, "whoosh ding@.5"), ("factura", i_factura, "papel sello@.6")], "i7": [(None, i_compra, "whoosh ding@1.4")], "i8": [(None, i_tarjeta, "papel")], "i9": [(None, i_tique, "papel papel@.5"), ("vídeo", i_monitor, "clac"), ("Comprando", i_embutido, "ding")], "i10": [(None, i_esquivan, w), ("grabó", i_super, "flash ding@.2")], "i11": [(None, i_complice, "clac boing@1.5")],
    "j1": [(None, j_viernes, "papel papel@.4 papel@.8 papel@1.2 sello@1.7"), ("Notarbartolo", j_vuelve, "whoosh boom@.8")], "j2": [(None, j_correo, w)], "j3": [(None, j_reconoce, "boing pop@.8"), ("hasta", j_policia, "boom")], "j4": [(None, j_diez, "toc sello@1.2"), ("DOnorio", j_cinco, "clac pop@.3 pop@.6 pop@.9")], "j5": [(None, j_sale, w), ("trece", j_paris, "whoosh boom@1.3"), ("vuelta", j_celda, "clac@.2")],
    "k1": [(None, k_vacia, "nada"), ("Muchos", k_sinseguro, "nada")], "k2": [(None, k_balanza, "nada")], "k3": [(None, k_callan, "nada"), ("cifra", k_cifra, "nada")],
    "m1": [(None, m_tele, "clac"), ("vacías", m_vacias, w), ("estafa", m_seguro, "nota")], "m2": [(None, m_cine, "clac"), ("aseguradoras", m_sinseguro, "toc whoosh@1.6")], "m3": [(None, m_nocompro, w), ("Quien", m_bolsillos, "pop ding@.8")], "m4": [(None, m_diecisiete, "clac sello@.8"), ("demás", m_rastro, w)], "m5": [(None, m_campo, w), ("Rey", m_sinnombre, "nada"), ("diamantes", m_alas, "ding")],
    "m6": [(None, m_barreras, "clac clac@.2"), ("bolsa", m_aplasta, "boom@.25"), ("Ningún", m_pereza, w)], "m7": [(None, m_papelito, "papel"), ("jubilados", m_jubilados, "boom"), ("Uno", m_bus, "riser")],
}
