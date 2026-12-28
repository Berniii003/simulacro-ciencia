"""GOLPE MAESTRO · Largo L3: Hatton Garden (Londres, Semana Santa de 2015). Estilo VIVO.
Hilos visuales propios: el `pastillero`, que abre una casilla por cada día del robo, y El Agujero (`agujero`), el boquete de tres círculos que se queda 38 horas solo esperando a que alguien lo vea."""
from contextlib import contextmanager
from vivo_fondos import *
from gl_amberes import S, C, GC, UP, JARRAS, cam, rot, quien, maestro, poli_, poli2, jefa, juez, destello, gema, lingote, gemas, bolsa, hoja, candado, llave, cajita, maleta, telefono, reloj, calendario, flexo, oscuro, rojo, autobus, patrulla, vuelan
import golpe as G
NAME = "L3_hatton"; GIRO = "h2"; CLAVE = {}; VIVO = True
CAPITULOS = {"f1": "No hace falta ir", "a1": "277 años", "b1": "Jueves: la peluca", "c1": "Viernes: el muro", "d1": "El agujero", "e1": "El armario", "g1": "Martes: la sorpresa", "h1": "El coche blanco", "i1": "El pódcast", "j1": "El cementerio", "k1": "Los otros jubilados", "m1": "La cuenta"}
MUSICA = {"f1": "tension", "f3": "misterio", "f4": "tension", "f6": "misterio", "a1": "misterio", "b1": "tension", "b8": "silencio", "b9": "misterio", "c6": "tension", "c13": "misterio", "d1": "silencio", "d2": "misterio", "d10": "tension", "e2": "fuga", "e6": "misterio", "e8": "fuga", "e10": "misterio", "g3": "silencio", "g4": "misterio", "h2": "tension", "h3": "misterio", "i4": "fuga", "i7": "misterio", "j3": "fuga", "j5": "misterio", "k1": "triste", "m1": "misterio", "m4": "triste", "m5": "misterio"}
# ---------- reparto: cada uno con su color de ropa ----------
CANA = (234, 234, 244); PV = (255, 208, 174)
reader = quien(piel=PV, pelo=CANA, bigote=True, gorro="boina", cg=(120, 90, 66), ropa=(176, 118, 64), pant=(96, 80, 90))
perkins = quien(piel=(250, 196, 160), pelo=(214, 214, 228), gafas=True, ropa=(196, 40, 70), pant=(70, 60, 110), ancho=1.12)
collins = quien(piel=PV, pelo=CANA, peinado="calvo", bigote=True, ropa=(40, 156, 110), pant=(80, 90, 80), ancho=1.2)
jones = quien(piel=(240, 184, 146), pelo=(130, 120, 130), barba=True, ropa=(44, 110, 226), pant=(50, 56, 90))
basil = quien(piel=(255, 214, 190), pelo=(244, 96, 30), peinado="largo", ropa=(56, 46, 84), pant=(40, 34, 64), gafas=True)
seed = quien(piel=(255, 214, 190), pelo=(150, 130, 120), ropa=(56, 46, 84), pant=(40, 34, 64))
wood = quien(piel=(255, 206, 170), pelo=(190, 180, 180), ropa=(240, 150, 40), pant=(110, 90, 80))
vigil = quien(gorro="gorra", cg=(40, 50, 90), ropa=(250, 214, 50), pant=(50, 54, 96), piel=(172, 112, 78), pelo=(40, 30, 34), bigote=True)
guar1 = quien(gorro="gorra", cg=(90, 50, 120), ropa=(130, 90, 190), pant=(60, 46, 100)); guar2 = quien(gorro="gorra", cg=(90, 50, 120), ropa=(130, 90, 190), pant=(60, 46, 100), piel=(150, 96, 70), pelo=(30, 24, 30), barba=True)
joyero = quien(piel=(240, 186, 140), pelo=(90, 80, 90), gafas=True, bigote=True, ropa=(120, 80, 160), pant=(60, 50, 90)); joyera = quien(peinado="moño", pelo=(236, 236, 244), gafas=True, ropa=(90, 150, 170), falda=(90, 150, 170), pant=PIEL)
BANDA = (reader, perkins, collins, jones); CASCO = dict(gorro="casco", cg=(255, 200, 30))
@contextmanager
def esc(cr, t, d, fn, *a, z=1.03, z1=1.09, x=960, y=560, blur=0, dx=0, dy=0):
    with cam(cr, t, d, z, z1, x, y): capa(cr, fn, *a, blur=blur, dx=dx, dy=dy); yield
# ---------- objetos ----------
def fez(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): poli(cr, [(-62, 0), (-46, -96), (46, -96), (62, 0)]); vol(cr, (206, 30, 50), 9); linea(cr, [(0, -98), (50, -84), (64, -30)], 7, INK, curva=True); elipse(cr, 64, -18, 10, 20); vol(cr, AMARILLO, 5)
def cucurucho(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): poli(cr, [(-52, 0), (52, 0), (0, -150)]); vol(cr, (255, 200, 40), 9); [(elipse(cr, a, b, 10, 10), vol(cr, ROSA, 4)) for a, b in ((-18, -26), (20, -40), (0, -86))]; elipse(cr, 0, -152, 18, 18); vol(cr, (110, 220, 255), 6)
def gorra_dormir(cr, x, y, e=1.0):
    with en(cr, x, y, e): suave(cr, [(-104, 4), (-80, -84), (10, -130), (120, -90), (170, 20), (130, 10), (60, -40), (104, 4)]); vol(cr, (110, 150, 240), 9); elipse(cr, 160, 34, 24, 24); vol(cr, BLANCO, 7)
def agujero(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, k=3.0, cara=True, luz=0.0):
    """El Agujero: tres círculos solapados, 25 × 45 cm, con ojos y boca en lo oscuro. k = círculos perforados (0-3)."""
    with en(cr, x, y, e):
        cs = [(q, clamp(k - i)) for i, q in enumerate((-118, 0, 118)) if k > i]
        for rad, c in ((150, INK), (138, (214, 210, 206)), (120, INK), (110, (46, 32, 84))): [(elipse(cr, q, 0, rad * (.3 + .7 * a), rad * (.3 + .7 * a)), plano(cr, c)) for q, a in cs]
        g = np.random.default_rng(6); [(elipse(cr, g.uniform(-230, 230), sg * g.uniform(118, 132), 6, 5), plano(cr, (150, 146, 156))) for sg in (-1, 1) for _ in range(9)] if k >= 3 else None
        if luz: halo(cr, 0, 20, 200, (255, 220, 120), luz)
        if not cara or k < 3: return
        if expr == "feliz": [(cr.new_path(), cr.arc(sg * 46, -14, 38, TAU / 2 + .15, TAU - .15), col(cr, (250, 240, 220)), cr.set_line_width(14), cr.stroke()) for sg in (-1, 1)]
        else: ojos(cr, mira[0] * 14, -28, 48, expr, mira, t, (46, 32, 84), ceja=(250, 240, 220))
        boca(cr, mira[0] * 18, 62, 38, expr, t) if expr in ("susto", "panico", "grito", "feliz", "sonrisa", "enfado", "habla") else linea(cr, [(-34, 58), (0, 70 if expr != "triste" else 46), (34, 58)], 11, (250, 240, 220), curva=True)
def cubo(cr, x, y, e=1.0, k=0.0, r=0.0, lleno=0.0, t=0.0, c=(50, 160, 90)):
    """Cubo de basura con ruedas. k = tapa abierta; lleno = 0-1 joyas asomando."""
    with en(cr, x, y, e, r):
        sombra(cr, 0, 4, 170)
        if k > .05:
            with en(cr, -142, -372, 1, -1.9 * k): caja(cr, 0, -22, 290, 36, 14); vol(cr, osc(c, .12), 9)
        if lleno: gemas(cr, 0, -372, 210, 7, 4, .75, t, 2); gemas(cr, 0, -410 - 20 * lleno, 120, 4, 6, .7, t, 1)
        poli(cr, [(-140, -360), (140, -360), (112, -16), (-112, -16)]); vol(cr, c, 11, d=.07); [linea(cr, [(-70 + 70 * i, -310), (-58 + 58 * i, -60)], 7, osc(c, .25)) for i in range(3)]; caja(cr, -154, -376, 308, 40, 12); vol(cr, cla(c, .1), 9)
        if k <= .05: caja(cr, -160, -408, 320, 40, 16); vol(cr, osc(c, .12), 9); caja(cr, -44, -430, 88, 26, 10); vol(cr, osc(c, .2), 7)
        [(elipse(cr, sg * 96, -20, 32, 32), vol(cr, (50, 40, 70), 8), elipse(cr, sg * 96, -20, 11, 11), vol(cr, METAL, 4)) for sg in (-1, 1)]
def bomba(cr, x, y, e=1.0, k=0.0, r=0.0, rota=False, t=0.0, c=(240, 60, 50)):
    """Bomba hidráulica tumbada que empuja hacia la derecha. k = pistón fuera (0-1)."""
    with en(cr, x, y, e, r):
        L = 60 + 190 * k; tubo(cr, [(-180, 10), (-280, 60), (-250, 170)], 22, (60, 50, 80), 6)
        if not rota: caja(cr, 100, -26, L, 52, 8); vol(cr, (214, 222, 240), 9); caja(cr, 96 + L, -74, 44, 148, 12); vol(cr, METAL, 10)
        else: poli(cr, [(100, -26), (170, -26), (150, -4), (184, 12), (160, 26), (100, 26)]); vol(cr, (214, 222, 240), 9)
        caja(cr, -190, -72, 300, 144, 26); vol(cr, c, 12); caja(cr, 74, -84, 46, 168, 10); vol(cr, AMARILLO, 9); caja(cr, -150, -40, 130, 40, 8); vol(cr, BLANCO, 6); texto(cr, "10 T", -85, -20, 36, "golpe", INK, borde=0, fondo=0)
        with en(cr, -60, -108): elipse(cr, 0, 0, 44, 44); vol(cr, BLANCO, 9); a = -2.4 + 3.4 * k + (.12 * S(t * 40) if k > .5 else 0); linea(cr, [(0, 0), (C(a) * 32, S(a) * 32)], 8, ROJO)
        if rota: grietas(cr, 20, 0, 120, 7, 3)
def armario(cr, x, y, e=1.0, r=0.0, expr="normal", mira=(0, 0), t=0.0, c=(110, 150, 150)):
    """El armario de acero que tapa el paso, con cara de portero de discoteca. (x, y) = centro de la base."""
    with en(cr, x, y, e, r):
        if abs(r) < .02: sombra(cr, 0, 4, 330)
        caja(cr, -260, -700, 520, 700, 16); vol(cr, c, 13, d=.05); [(caja(cr, -226 + 232 * i, -250, 220, 210, 8), vol(cr, cla(c, .1), 8), caja(cr, -150 + 232 * i, -160, 70, 20, 8), vol(cr, AMARILLO, 5)) for i in range(2)]; caja(cr, -226, -664, 452, 390, 10); vol(cr, cla(c, .12), 8)
        ojos(cr, 0, -530, 62, expr, mira, t, cla(c, .12)); boca(cr, 0, -372, 58, expr, t); [(elipse(cr, sg * 236, -24, 18, 18), vol(cr, METAL, 6), linea(cr, [(sg * 236 - 10, -24), (sg * 236 + 10, -24)], 5)) for sg in (-1, 1)]
def taladro(cr, x, y, e=1.0, k=0.0, t=0.0):
    """Taladro de corona de diamante sobre su soporte; la punta (hacia la derecha) avanza con k."""
    with en(cr, x, y, e):
        sombra(cr, -60, 304, 230); [(linea(cr, [(-60, 60), (q, 300)], 34), linea(cr, [(-60, 60), (q, 300)], 18, METAL)) for q in (-200, 80)]; caja(cr, -230, 60, 420, 34, 8); vol(cr, METAL, 9); q = 4 * S(t * 50)
        with en(cr, 90 * k, q):
            caja(cr, 90, -62, 230, 124, 8); vol(cr, (206, 214, 232), 10); [linea(cr, [(110 + i * 46 + (t * 150) % 46, -56), (90 + i * 46 + (t * 150) % 46, 56)], 8, (130, 140, 170)) for i in range(4)]; caja(cr, 306, -72, 34, 144, 6); vol(cr, (150, 240, 255), 9); [destello(cr, 324, -50 + 34 * i, 16, abs(S(t * 9 + i))) for i in range(4)]
            caja(cr, -210, -84, 310, 168, 34); vol(cr, (255, 150, 30), 12); caja(cr, -180, -50, 110, 44, 8); vol(cr, BLANCO, 6); [linea(cr, [(-40 + 30 * i, -46), (-40 + 30 * i, 46)], 9) for i in range(3)]
def sirena(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, on=False, ant=0.0, brazos=None, r=0.0):
    """La Alarma: caja blanca con sirena, antena y cara. ant = antena doblada (0-1)."""
    P = (244, 244, 252)
    with en(cr, x + (5 * S(t * 55) if on else 0), y, e, r):
        if on: halo(cr, 0, -230, 420, ROJO, .55 + .4 * S(t * 18))
        if brazos: [(tubo(cr, [(sg * 150, 0), ((sg * 150 + b[0]) / 2 + sg * 20, b[1] / 2 + 30), b], 26, P, 6), mano(cr, b[0], b[1], -TAU / 4, "abierta", BLANCO, .85, sg)) for sg, b in zip((-1, 1), brazos)]
        q = ((112, -160), (112, -270), (112, -380)) if ant < .05 else ((112, -160), (118, -250), (118 + 110 * ant, -260 + 60 * ant)); linea(cr, q, 22, curva=True); linea(cr, q, 11, METAL, curva=True); elipse(cr, q[2][0], q[2][1], 16, 16); vol(cr, (110, 220, 255), 6)
        cr.move_to(-84, -156); cr.curve_to(-84, -290, 84, -290, 84, -156); cr.close_path(); vol(cr, ROJO if on else (200, 60, 70), 11); caja(cr, -170, -166, 340, 320, 46); vol(cr, P, 12); ojos(cr, 0, -40, 54, expr, mira, t, P); boca(cr, 0, 74, 46, expr, t); [linea(cr, [(-40 + 26 * i, 128), (-28 + 26 * i, 128)], 8, (150, 150, 180)) for i in range(4)]
DIAS = ("J", "V", "S", "D", "L", "M"); CD = ((90, 190, 255), (255, 120, 110), (255, 200, 60), (120, 220, 130), (190, 150, 255), (255, 150, 210))
def _icono(cr, i, t):
    if i == 0: llave(cr, -26, 10, .3, -.4)
    elif i == 1: agujero(cr, 0, 6, .4, "normal", (S(t * 2), 0), t)
    elif i == 2: caja(cr, -56, 0, 112, 56, 10); vol(cr, ROSA, 6); caja(cr, -56, -8, 112, 22, 10); vol(cr, BLANCO, 5); caja(cr, -7, -46, 14, 40, 4); vol(cr, (110, 200, 255), 4); elipse(cr, 0, -58, 8, 13); vol(cr, NARANJA, 4)
    elif i == 3: cubo(cr, 0, 66, .32)
    elif i == 4: texto(cr, "ZZZ", 0, 0, 74, "golpe", BLANCO)
    else: caja(cr, -50, 26, 100, 28, 8); vol(cr, (60, 60, 100), 6); cr.new_path(); cr.move_to(-36, 26); cr.curve_to(-36, -60, 36, -60, 36, 26); cr.close_path(); vol(cr, ROJO if S(t * 14) > 0 else AZUL, 7)
def pastillero(cr, x, y, e=1.0, n=0, k=0.0, t=0.0, r=0.0):
    """El pastillero de la semana: n casillas ya abiertas; la siguiente se abre con k (0-1)."""
    with en(cr, x, y, e, r):
        sombra(cr, 0, 176, 700); caja(cr, -690, -150, 1380, 320, 50); vol(cr, (236, 240, 252), 14, d=.05)
        for i in range(6):
            q = -565 + 226 * i; a = 1.0 if i < n else k if i == n else 0.0; caja(cr, q - 100, -104, 200, 226, 22); vol(cr, osc(CD[i], .25), 9, brillo=False)
            if a > .3:
                with en(cr, q, 14, rebote((a - .3) / .7) if a < 1 else 1): _icono(cr, i, t)
            if a < .97 or i < n:
                h = max(.06, abs(C(a * 2.4))); up = a * 2.4 > TAU / 4
                with en(cr, q, -104): cr.scale(1, -h * .5 if up else h); caja(cr, -104, 0, 208, 230, 22); vol(cr, cla(CD[i], .2) if up else CD[i], 10); None if up else texto(cr, DIAS[i], 0, 116, 150, "golpe", BLANCO)
def merce(cr, x, y, e=1.0, t=0.0, flip=False, dentro=None): auto(cr, x, y, e, (248, 248, 255), t, flip, (44, 36, 62), dentro)
def mesa(cr, x, y, w, h=200, c=MADERA): caja(cr, x - w / 2 + 40, y, 40, h, 4); vol(cr, osc(c, .2), 8); caja(cr, x + w / 2 - 80, y, 40, h, 4); vol(cr, osc(c, .2), 8); caja(cr, x - w / 2, y - 20, w, 48, 12); vol(cr, c, 11)
def mostrador(cr, x, y, w, c=MADERA): caja(cr, x - w / 2 + 20, y, w - 40, 400, 6); vol(cr, osc(c, .2), 11, d=.05); caja(cr, x - w / 2, y - 24, w, 56, 12); vol(cr, c, 11)
def tfno(cr, x, y, e=1.0, t=0.0, suena=False):
    with en(cr, x + (5 * S(t * 60) if suena else 0), y, e): caja(cr, -110, -90, 220, 96, 26); vol(cr, ROJO, 10); elipse(cr, 0, -42, 34, 30); vol(cr, BLANCO, 7); tubo(cr, [(-104, -104 - (10 if suena else 0)), (0, -134), (104, -104 - (10 if suena else 0))], 36, ROJO, 9); [tiembla(cr, 0, -80, 170, a, a + .9, 3, AMARILLO) for a in (-1.1, 3.3)] if suena else None
def salida(cr, x, y, e=1.0, k=0.0, luz=(255, 236, 160)):
    """Puerta metálica de la salida de incendios; k = abierta."""
    with en(cr, x, y, e):
        caja(cr, -230, -720, 460, 726, 10); vol(cr, (90, 80, 130), 13); caja(cr, -196, -684, 392, 684, 4); vol(cr, (30, 22, 60), 8, brillo=False); halo(cr, 0, -330, 330 * k + 1, luz, .8 * k)
        cr.save(); cr.translate(-196, 0); cr.scale(max(.12, C(k * 1.5)), 1); caja(cr, 0, -684, 392, 684, 6); vol(cr, (40, 160, 110), 12, d=.05); caja(cr, 60, -340, 272, 40, 12); vol(cr, METAL, 9); caja(cr, 60, -600, 272, 150, 8); vol(cr, (60, 190, 130), 7); cr.restore()
        caja(cr, -170, -830, 340, 90, 12); vol(cr, (20, 130, 80), 10); texto(cr, "SALIDA", 0, -785, 68, "golpe", BLANCO, borde=0, fondo=0)
def micro(cr, x, y, e=1.0, r=0.0, t=0.0, expr=None, mira=(0, 0)):
    with en(cr, x, y, e, r):
        caja(cr, -26, 60, 52, 190, 14); vol(cr, (60, 50, 90), 9); elipse(cr, 0, 0, 90, 96); vol(cr, (180, 190, 214), 11); [linea(cr, [(-70 + 28 * i, -56), (-70 + 28 * i, 56)], 5, (120, 130, 160)) for i in range(6)] if not expr else (ojos(cr, 0, -14, 32, expr, mira, t, (180, 190, 214)), boca(cr, 0, 46, 24, expr, t)); caja(cr, -96, 60, 192, 36, 12); vol(cr, AMARILLO, 8)
def tele(cr, x, y, w, h, fn, c=(60, 54, 96)):
    """Pantalla con una escena dentro (coordenadas de la pantalla centradas en (x, y))."""
    caja(cr, x - w / 2 - 26, y - h / 2 - 26, w + 52, h + 52, 26); vol(cr, c, 12); cr.save(); caja(cr, x - w / 2, y - h / 2, w, h, 12); cr.clip(); fn(cr); cr.restore(); caja(cr, x - w / 2, y - h / 2, w, h, 12); plano_borde(cr, 9)
def calleja(cr, x, y, e=1.0, coche=None):
    """Trozo de calle vacía de noche para una pantalla."""
    with en(cr, x, y, e):
        cr.rectangle(-400, -300, 800, 600); plano(cr, (44, 46, 110)); [(caja(cr, -390 + 160 * i, -240 + 30 * (i % 2), 150, 340, 4), vol(cr, ((120, 60, 110), (90, 70, 140), (140, 80, 90))[i % 3], 7), [(caja(cr, -370 + 160 * i + 62 * a, -200 + 90 * b, 44, 56, 3), plano(cr, (255, 220, 120) if (a + b + i) % 4 == 0 else (50, 50, 110), 4)) for a in range(2) for b in range(2)]) for i in range(5)]
        cr.rectangle(-400, 100, 800, 300); plano(cr, (90, 86, 140), 7); linea(cr, [(250, 110), (250, -130), (190, -140)], 12, (40, 30, 60)); halo(cr, 190, -120, 150, (255, 240, 160), .8)
        if coche: coche(cr)
def rec(cr, t, s="SÁB 21:30"):
    """Aspecto de cámara de seguridad encima del plano."""
    cr.new_path(); cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, (20, 60, 90), .18); cr.fill()
    for i in range(0, 1080, 12): cr.rectangle(0, i, 1920, 3)
    col(cr, (10, 20, 50), .12); cr.fill(); [linea(cr, [(x, y + sy * 90), (x, y), (x + sx * 90, y)], 10, BLANCO, .9) for x, y, sx, sy in ((70, 100, 1, 1), (1850, 100, -1, 1), (70, 940, 1, -1), (1850, 940, -1, -1))]
    if S(t * 7) > -.3: elipse(cr, 130, 160, 18, 18); plano(cr, ROJO, 6)
    texto(cr, "REC", 215, 160, 64, "golpe", BLANCO); texto(cr, s, 1620, 180, 74, "golpe", BLANCO)
def aspa(cr, x, y, r, k=1.0, c=ROJO):
    k = ease(k)
    if k > .01: [(linea(cr, [(x - r, y - sg * r), (x - r + 2 * r * k, y - sg * r + sg * 2 * r * k)], w, q)) for w, q in ((66, INK), (40, c)) for sg in (-1, 1)]
def cartel(cr, x, y, s, tam=80, e=1.0, r=0.0, c=BLANCO, ct=ROJO, w=None):
    with en(cr, x, y, e, r): w = w or len(s) * tam * .5 + 70; caja(cr, -w / 2, -tam * .85, w, tam * 1.7, 14); vol(cr, c, 10, d=.06); texto(cr, s, 0, 0, tam, "golpe", ct, borde=0, fondo=0, maxw=w - 40)
def linterna(cr, x, y, a, L=700, ab=.22):
    poli(cr, [(x, y), (x + C(a - ab) * L, y + S(a - ab) * L), (x + C(a + ab) * L, y + S(a + ab) * L)]); col(cr, (255, 246, 180), .4); cr.fill()
    with en(cr, x, y, 1, a): caja(cr, -90, -20, 80, 40, 8); vol(cr, (60, 60, 100), 7); poli(cr, [(-16, -20), (24, -36), (24, 36), (-16, 20)]); vol(cr, AMARILLO, 7)
def prisma(cr, x, y, e=1.0, r=0.0):
    """Prismáticos vistos de frente."""
    with en(cr, x, y, e, r): caja(cr, -24, -30, 48, 40, 8); vol(cr, (60, 56, 90), 7); [(elipse(cr, sg * 56, 0, 56, 56), vol(cr, (60, 56, 90), 10), elipse(cr, sg * 56, 0, 38, 38), vol(cr, (140, 220, 255), 7)) for sg in (-1, 1)]
def zzz(cr, x, y, t, e=1.0): [texto(cr, "Z", x + 60 * i * e + 14 * S(t * 3 + i), y - 70 * i * e - 26 * ((t * .8) % 1), (60 + 22 * i) * e, "golpe", (170, 210, 255)) for i in range(3)]
def crono(cr, x, y, s, e=1.0, c=(255, 90, 60)):
    with en(cr, x, y, e): caja(cr, -230, -90, 460, 180, 22); vol(cr, (40, 30, 70), 12); texto(cr, s, 0, 4, 150, "golpe", c, borde=0, fondo=0)
def bus_r(cr, x, y, e, t):
    """El autobús con Reader en la ventanilla de arriba."""
    autobus(cr, x, y, e, t)
    with en(cr, x, y + 3 * S(t * 22), e): cr.save(); caja(cr, -90, -546, 140, 122, 12); cr.clip(); reader(cr, -20, -168, .6, "picaro", (S(t), 0), t, sombra_=False); cr.restore(); cr.new_path()
def fila(cr, gente, x0, dx, y, e, ex, mira, t, **k): [f(cr, x0 + dx * i, y, e, ex if isinstance(ex, str) else ex[i], mira, t + i * .7, **k) for i, f in enumerate(gente)]

# ---------- 0 · arranque en frío ----------
def f_cuela(cr, t, d):
    with esc(cr, t, d, sotano, None, (60, 90, 170)):
        for i, f in enumerate((collins, jones, perkins, reader)):
            q = t * 5 + i; x = lerp(-60, 330, t / d) + 350 * i; f(cr, x, 985, 1.0, "picaro", (.8, S(t * 3 + i) * .4), t + i, **{**paso(q, 70, 60), "mi": (-110, -330), "md": (190, -340)}, incl=.12); linterna(cr, x + 205, 640, .15 + .1 * S(t * 2 + i), 520)
def f_alarma(cr, t, d):
    with esc(cr, t, d, sotano, None, (60, 90, 170), z=1.06, z1=1.12): fila(cr, (reader, collins), 260, 330, 1010, 1.0, "panico", (.6, -.8), t, **UP); fila(cr, (perkins, jones), 1330, 330, 1010, 1.0, "panico", (-.6, -.8), t, **UP); sirena(cr, 960, 590, 1.35, "grito", (0, .3), t, True, 0, ((-260, -200), (260, -200)))
    rojo(cr, t)
def f_orgullo(cr, t, d):
    with esc(cr, t, d, museo, None, (60, 70, 180)): rayos(cr, 960, 560, AMARILLO, .3, 18, t * .2); caja(cr, 720, 830, 480, 170, 10); vol(cr, (244, 178, 30), 12); sirena(cr, 960, 660, 1.35, "feliz", (0, -.3), t, True, 0, ((-240, -30), (250, -260 + 20 * S(t * 9)))); elipse(cr, 1130, 820, 48, 48); vol(cr, AMARILLO, 8); texto(cr, "1", 1130, 822, 60, "golpe", BLANCO)
    maestro(cr, 330, 1010, 1.1, "enfado", (1, -.2), t, **JARRAS)
def f_cadena(cr, t, d):
    grad(cr, 0, H, (40, 30, 110), (90, 50, 160)); y = lambda x: 560 + 40 * S(x / 260 + t * 2); linea(cr, [(x, y(x)) for x in range(300, 1640, 60)], 24, INK, curva=True); linea(cr, [(x, y(x)) for x in range(300, 1640, 60)], 10, AMARILLO, curva=True)
    for i, (x, f, s) in enumerate(((960, jefa, "EMPRESA"), (1600, poli_, "POLICÍA"))):
        on = t > (.35, 1.5)[i]; elipse(cr, x, 560, 250, 250); vol(cr, (255, 170, 90) if i == 0 else (90, 160, 250), 13); cr.save(); elipse(cr, x, 560, 240, 240); cr.clip(); f(cr, x, 1080, 1.05, "susto" if on else "normal", (-.6, 0), t + i, mi=(-120, -540) if on else (-120, -240), md=(130, -250), sombra_=False); cr.restore(); cr.new_path(); telefono(cr, x - 126, 520, 1.2, -.2) if on else None; rot(cr, s, x, 860, 90, t, (.35, 1.5)[i])
    sirena(cr, 300, 600, 1.1, "grito", (1, 0), t, True); k = clamp((t - .1) / .4) if t < 1.3 else clamp((t - 1.3) / .4); x = lerp(400, 800, k) if t < 1.3 else lerp(1120, 1450, k); destello(cr, x, y(x), 60, 1 if k < 1 else 0)
def f_2121(cr, t, d):
    with esc(cr, t, d, noche_ciudad): halo(cr, 960, 560, 560, (255, 200, 120), .5); caja(cr, 480, 370, 960, 400, 60); vol(cr, (60, 50, 130), 18, d=.06); caja(cr, 540, 430, 840, 280, 26); vol(cr, (26, 18, 56), 12, brillo=False); texto(cr, "00:21" if S(t * 6) > -.6 else "00 21", 960, 575, 270, "golpe", (255, 90, 60), borde=0, fondo=0); [(caja(cr, 640 + 260 * i, 336, 120, 44, 16), vol(cr, ROSA, 9)) for i in range(3)]; maestro(cr, 230, 1040, .95, "agotado", (1, -.4), t, mi=(-110, -230), md=(120, -430))
def f_apunta(cr, t, d):
    with esc(cr, t, d, comisaria, z=1.05): poli_(cr, 700, 1080, 1.3, "normal" if t < 1.5 else "duda", (.7, .5), t, md=(260 + 10 * S(t * 20), -390), gd="agarra", ad=.6, mi=(-150, -330)); mostrador(cr, 960, 800, 1700, (70, 110, 200)); hoja(cr, 1120, 690, 380, 300, -.05, "ALARMA 00:21", 0, tam=56); [linea(cr, [(975, 670 + 44 * i), (975 + 280 * clamp((t - .35 * i) / .35), 662 + 44 * i)], 9, (70, 60, 140)) for i in range(3) if t > .35 * i]; tfno(cr, 1580, 780, 1.1, t)
def f_noir(cr, t, d):
    with esc(cr, t, d, comisaria, z=1.05): poli_(cr, 380, 1050, 1.15, "agotado", (.6, .2), t, incl=-.16, md=(150, -400), gd="agarra", mi=(-120, -230)); caja(cr, 500, 560, 80, 74, 10); vol(cr, BLANCO, 8); [linea(cr, [(520 + 20 * i, 540 - 50 * ((t * .8 + i * .3) % 1)), (528 + 20 * i, 500 - 50 * ((t * .8 + i * .3) % 1))], 8, BLANCO, .7) for i in range(3)]; hoja(cr, 1160, 560, 640, 720, .03, "ALARMA 00:21", 5, tam=84)
    k = rebote((t - .4) / .25)
    if t > .4:
        with en(cr, 1160, 620, lerp(2.0, 1.0, k), -.16): caja(cr, -350, -130, 700, 260, 24); col(cr, (255, 255, 255), .5); cr.fill_preserve(); col(cr, ROJO); cr.set_line_width(24); cr.stroke(); texto(cr, "NO IR", 0, 6, 220, "golpe", ROJO, borde=0, fondo=0)
def f_taladran(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.05): q = 4 * S(t * 60); cr.rectangle(1400, -100, 900, 960); vol(cr, (176, 180, 196), 15, som=0); [(elipse(cr, 1450 + (i * 137) % 470, 40 + (i * 211) % 780, 12, 9), plano(cr, (140, 144, 164))) for i in range(22)]; perkins(cr, 560, 1000, 1.12, "enfado", (1, .1), t, md=(210, -330 + q), mi=(60, -300 + q), gd="agarra", gi="agarra", incl=.14); taladro(cr, 1060, 700, 1.0, .2 * S(t * 2), t); reader(cr, 200, 1000, 1.05, "asco", (.7, 0), t, mi=(-112, -520), md=(112, -520)); [polvo(cr, 1380, 680, (t * 1.6 + i * .33) % 1, 1.6) for i in range(3)]; grietas(cr, 1490, 690, 190, 9, 2, clamp(t / 1.2))
def f_corte(cr, t, d):
    k = ease(t / (d * .9)); capa(cr, boveda, None, (150, 60, 140), True, 30, dx=0); cr.rectangle(-60, -60, 760, 1240); plano(cr, (70, 60, 120)); cr.rectangle(700, -60, 520, 1240); vol(cr, (176, 180, 196), 14, som=0); g = np.random.default_rng(7); [(elipse(cr, g.uniform(730, 1190), g.uniform(0, 1080), g.uniform(8, 24), g.uniform(6, 18)), plano(cr, (140, 144, 164))) for _ in range(60)]
    x = lerp(700, 1200, k); caja(cr, 690, 500, x - 690, 170, 0); plano(cr, (40, 30, 70), 10); caja(cr, 520, 515, x - 520, 140, 4); vol(cr, (206, 214, 232), 11); [linea(cr, [(540 + q, 522), (510 + q, 648)], 8, (130, 140, 170)) for q in range(int(t * 150) % 46, int(x - 540), 46)]; caja(cr, x - 14, 498, 34, 174, 6); vol(cr, (150, 240, 255), 9); taladro(cr, 330, 585, 1.05, 0, t); [polvo(cr, 690 - 50 * i, 690, (t * 1.8 + i * .4) % 1, 1.2) for i in range(3)]; gemas(cr, 1570, 960, 560, 22, 8, .9, t, 7)
    linea(cr, [(704, 230), (1216, 230)], 14, AMARILLO); [linea(cr, [(x_, 200), (x_, 260)], 14, AMARILLO) for x_ in (704, 1216)]; rot(cr, "50 CM", 960, 150, 130, t, .3)
def f_rompe(cr, t, d):
    q = d * .55; r = t > q
    with esc(cr, t, d, muro_camara, z=1.05): bomba(cr, 960, 690, 1.7, clamp(t / q) if not r else .5, .03 * S(t * 30) if not r else .1, r, t); fila(cr, (reader, perkins), 230, 330, 1010, 1.05, "susto" if r else "enfado", (1, 0), t, mi=(-120, -300), md=(170, -330)); jones(cr, 1640, 1010, 1.1, "panico" if r else "normal", (-1, 0), t, **(UP if r else {}))
    if r: destello(cr, 1190, 690, 260, max(0, 1 - (t - q) * 3)); rot(cr, "¡CRAC!", 1200, 330, 190, t, q); [(caja(cr, 1190 + 300 * (t - q) * C(i), 690 + 300 * (t - q) * S(i * 1.3) + 700 * (t - q) ** 2, 30, 24, 4), vol(cr, METAL, 5)) for i in range(6)]
def f_marchan(cr, t, d):
    with esc(cr, t, d, calle_londres, None, True, False):
        for i, f in enumerate((reader, perkins, jones)): x = lerp(620, 1050, t / d) + 330 * i; f(cr, x, 1000, 1.05, "triste", (.4, .8), t + i, **paso(t * 6 + i, 60, 34), incl=.14)
        cubo(cr, lerp(230, 660, t / d), 1010, .9, 0, .12)
    rot(cr, "0 JOYAS", 960, 150, 150, t, .4)
def f_agujero(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.03, z1=1.2, x=960, y=500): agujero(cr, 960, 500, 1.35, "normal" if t < 1.6 else "duda", (S(t * 2.4) if t > 1 else 0, 0), t + .7, 3, t > .7); [polvo(cr, 760 + 200 * i, 660, (t * .7 + i * .3) % 1, .8) for i in range(3)]; [(caja(cr, 560 + 130 * i, 980 - 20 * (i % 2), 70, 46, 8), vol(cr, (190, 190, 200), 7)) for i in range(7)]
def seccion(cr, t, expr="normal", mira=(0, 0)):
    """Corte de la calle: arriba Londres; abajo, el sótano con el Agujero."""
    cr.save(); cr.rectangle(-60, -60, 2040, 560); cr.clip(); cr.translate(0, -230); capa(cr, calle_londres); cr.restore(); cr.new_path(); cr.rectangle(-W, 500, 3 * W, 700); vol(cr, (150, 86, 56), 12, som=0, brillo=False, d=.02); g = np.random.default_rng(9); [(elipse(cr, g.uniform(-60, 1980), g.uniform(540, 1080), 18, 13), vol(cr, (190, 124, 84), 4)) for _ in range(50)]
    caja(cr, 470, 590, 980, 420, 12); vol(cr, (130, 150, 190), 16, d=.03); agujero(cr, 960, 790, .8, expr, mira, t); [(caja(cr, 520 + 62 * i, 650 + 60 * j, 52, 50, 4), vol(cr, (180, 196, 230), 4)) for i in range(3) for j in range(5)]; [(caja(cr, 1220 + 62 * i, 650 + 60 * j, 52, 50, 4), vol(cr, (180, 196, 230), 4)) for i in range(3) for j in range(5)]
def f_centro(cr, t, d): seccion(cr, t, "duda", (S(t), -1)); autobus(cr, lerp(-300, 900, t / d), 520, .55, t, ((1, "feliz"), (3, "feliz"))); joyera(cr, lerp(1700, 1500, t / d), 520, .5, "feliz", (-1, 0), t, **paso(t * 7, 60, 30))
def f_nadie(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.08, z1=1.16, y=500): agujero(cr, 960, 560, 1.3, "agotado", (S(t * 2), 0), t); [linea(cr, p, 5, BLANCO, .8) for p in ([(720, 440), (650, 340)], [(760, 420), (740, 330)], [(690, 400), (735, 385)], [(668, 366), (742, 350)])]
    crono(cr, 960, 220, f"{int(38 * clamp(t / 1.5))} H", 1.1)
def f_duda(cr, t, d):
    with esc(cr, t, d, laboratorio, None, (70, 60, 160)):
        caja(cr, 760, 170, 980, 640, 20); vol(cr, (30, 100, 90), 18, d=.03); texto(cr, "MAL", 1000, 340, 170, "golpe", (255, 110, 100), borde=0, fondo=0); texto(cr, "BIEN", 1480, 640, 170, "golpe", (150, 255, 150), borde=0, fondo=0); flecha(cr, 1090, 460, 1330, 600, -.4, 40, BLANCO, ease((t - .5) / .5)); texto(cr, "?", 1420, 340, 220, "golpe", AMARILLO, borde=0, fondo=0, giro=.1 * S(t * 4))
    maestro(cr, 420, 1010, 1.2, "duda", (1, -.3), t, md=(120, -430 + 10 * S(t * 7)), gd="señala", ad=-1.5, mi=(-84, -200))
def f_carcel(cr, t, d):
    with esc(cr, t, d, celda): fila(cr, (reader, perkins, collins, jones), 330, 420, 1010, 1.05, ("triste", "enfado", "agotado", "duda"), (S(t * 1.4), 0), t, mi=(-110, -400), md=(110, -400), gi="agarra", gd="agarra"); [(linea(cr, [(x, -40), (x, 1120)], 34), linea(cr, [(x, -40), (x, 1120)], 18, METAL)) for x in range(60, 1920, 150)]
    with en(cr, 960, lerp(1500, 620, rebote((t - .7) / .4)) if t > .7 else 1600, 1, .04 * S(t * 4)): caja(cr, -330, -150, 660, 300, 24); vol(cr, (92, 18, 60), 14); texto(cr, "AL FINAL...", 0, 0, 130, "golpe", AMARILLO)
# ---------- 1 · 277 años ----------
def a_pandilla(cr, t, d):
    with esc(cr, t, d, pub):
        for i, f in enumerate(BANDA):
            q = 270 + 460 * i; k = rebote((t - .12 * i) / .3) if t > .12 * i else 0; f(cr, q, 1000 + 700 * (1 - k), 1.12, ("chulo", "feliz", "picaro", "feliz")[i], (0, 0), t + i, **(JARRAS if i % 2 == 0 else dict(mi=(-110, -230), md=(150, -520 + 16 * S(t * 8)))))
    n = int(277 * ease((t - 1.6) / 1.6))
    if t > 1.6: rotulo(cr, f"{n} AÑOS", 960, 140, 170, "golpe", -.03, (t - 1.6) / .3)
def a_reader(cr, t, d):
    with esc(cr, t, d, pub, None, (90, 60, 130), blur=6): halo(cr, 960, 600, 620, AMARILLO, .45); reader(cr, 960, 1070, 1.45, "picaro", (S(t * 2) * .5, 0), t, mi=(-84, -200), codos=(1, -1), md=(230, -330), ad=-.4)
    rot(cr, "76", 1440, 330, 260, t, .6); rot(cr, "BRIAN READER", 470, 250, 110, t, .2)
def a_nuestro(cr, t, d):
    with esc(cr, t, d, pub, None, (90, 60, 130)): reader(cr, 1330, 1010, 1.2, "chulo", (-1, 0), t, **JARRAS); maestro(cr, 600, 1010, 1.25, "enfado", (1, 0), t, mi=(-84, -200), md=(230, -440 + 12 * S(t * 18)), gd="señala", ad=0, incl=.08); cartel(cr, 600, 210, "EL BUENO", 90, 1, -.03, AMARILLO, (92, 18, 60)); cartel(cr, 1330, 210, "EL MAESTRO", 90, 1, .03)
    aspa(cr, 1330, 210, 120, (t - .8) / .3)
def a_perkins(cr, t, d):
    with esc(cr, t, d, pub, None, (40, 120, 130), blur=6): perkins(cr, 800, 1050, 1.35, "feliz" if t > d * .55 else "normal", (.6, 0), t, md=(230, -470), gd="agarra", ad=-.3, mi=(-120, -230)); cucurucho(cr, 806, lerp(-200, 235, rebote((t - d * .55) / .3)) if t > d * .55 else -300, 1.2)
    with en(cr, 1130, 400, 1.2, -.5): caja(cr, -130, -34, 220, 68, 10); vol(cr, (190, 240, 255), 9); caja(cr, -126, -24, 120, 48, 4); vol(cr, (120, 200, 255), 5); caja(cr, 88, -14, 34, 28, 4); vol(cr, NARANJA, 6); linea(cr, [(122, 0), (200, 0)], 8, METAL); linea(cr, [(-130, 0), (-200, 0)], 18); caja(cr, -224, -36, 24, 72, 6); vol(cr, NARANJA, 7)
    rot(cr, "66", 1480, 640, 260, t, .6); rot(cr, "TERRY PERKINS", 420, 150, 100, t, .2)
def a_collins(cr, t, d):
    with esc(cr, t, d, calle_londres, blur=5): collins(cr, 860, 1060, 1.4, "normal", (0, 0), t, mi=(-110, -500), md=(110, -500), gi="agarra", gd="agarra", gc=.12 * S(t * 2)); prisma(cr, 866, 400, 1.25, .12 * S(t * 2))
    rot(cr, "74", 1420, 560, 260, t, .6); rot(cr, "KENNY COLLINS", 470, 170, 100, t, .2)
def a_merc(cr, t, d):
    with esc(cr, t, d, calle_londres): x = lerp(-300, 960, ease(t / 1.0)); merce(cr, x, 960, 2.3, t if t < 1 else 1); [destello(cr, 960 + 380 * C(i * 1.3), 620 + 220 * S(i * 1.7), 60, max(0, S(t * 4 + i))) for i in range(5)] if t > 1 else None
    if t > 1: flecha(cr, 1560, 230, 1040, 460, .25, 56, AMARILLO, ease((t - 1.1) / .4))
def a_guarda(cr, t, d):
    with esc(cr, t, d, museo, None, (40, 110, 140)):
        caja(cr, 1040, 430, 560, 520, 24); vol(cr, (120, 130, 180), 16, d=.05); caja(cr, 1090, 480, 460, 420, 12); vol(cr, (34, 24, 70), 10, brillo=False); halo(cr, 1320, 700, 230, AMARILLO, .7); k = ease(t / .8); merce(cr, lerp(780, 1320, k), lerp(560, 860, k), .8, 0); maestro(cr, 620, 1010, 1.2, "picaro", (1, .1), t, md=(lerp(160, 330, k), -400), ad=0, mi=(-120, -230)); texto(cr, "DATO", 1320, 530, 70, "golpe", AMARILLO)
def a_jones(cr, t, d):
    with esc(cr, t, d, pub, None, (170, 90, 40), blur=6): jones(cr, 960, 1060, 1.4, "chulo", (.3, 0), t, **JARRAS)
    rot(cr, "60", 1420, 400, 260, t, .5); rot(cr, "DANNY JONES", 500, 230, 110, t, .15)
def a_bata(cr, t, d):
    from vivo import _tronco
    def bata(c, m): _tronco(c, 92, 84, 60); vol(c, (255, 150, 190)); [(elipse(c, a, b, 11, 11), vol(c, BLANCO, 4)) for a, b in ((-50, -140), (44, -90), (-40, -40), (50, 0), (-10, 30))]; linea(c, [(-20, -200), (10, -60), (0, 40)], 7); caja(c, -84, -62, 168, 26, 8); vol(c, (220, 90, 150), 6)
    with esc(cr, t, d, dormitorio): halo(cr, 960, 560, 500, (255, 230, 170), .5); jones(cr, 960, 1030, 1.3, "feliz" if t > 1.8 else "agotado", (0, 0), t, torso=bata, manga=(255, 150, 190), mi=(-180, -430 - 20 * S(t * 5)), md=(180, -430 + 20 * S(t * 5)), gc=.06 * S(t * 5)); fez(cr, 966, 262, 1.35, .06 * S(t * 5))
    rot(cr, "EN EL JUICIO", 400, 180, 100, t, .5)
def a_comedia(cr, t, d):
    with esc(cr, t, d, museo, None, (150, 30, 66)): fila(cr, BANDA, 390, 380, 1000, 1.0, "feliz", (0, .4), t, incl=.3 * max(0, S(t * 3)), mi=(-170, -330), md=(170, -330)); [(poli(cr, [(x, -40), (x + sg * 300, -40), (x + sg * 190, 600), (x + sg * 120, 1120), (x, 1120)]), vol(cr, (210, 30, 60), 13, d=.08)) for sg, x in ((1, -30), (-1, 1950))]; [(elipse(cr, 300 + (i * 173) % 1320, -40 + (t * 500 + i * 211) % 1100, 14, 14), plano(cr, GC[i % 5], 5)) for i in range(16)]
def a_22(cr, t, d):
    with esc(cr, t, d, celda): perkins(cr, 520, 1010, 1.2, "enfado", (.6, 0), t, pelo=(90, 60, 50), **JARRAS); n = int(22 * clamp(t / 1.8)); [linea(cr, [(1000 + 170 * (i // 5) + 28 * (i % 5) if i % 5 < 4 else 985 + 170 * (i // 5), 400 if i % 5 < 4 else 510), (1000 + 170 * (i // 5) + 28 * (i % 5) if i % 5 < 4 else 1105 + 170 * (i // 5), 520 if i % 5 < 4 else 410)], 13, BLANCO) for i in range(n)]
    rot(cr, "22 AÑOS", 1390, 220, 160, t, 1.0)
def a_noeran(cr, t, d):
    with esc(cr, t, d, salon, None, (60, 130, 130)): reader(cr, 620, 1000, 1.15, "feliz", (.5, .3), t, mi=(-70, -330 + 12 * S(t * 10)), md=(80, -330 - 12 * S(t * 10))); [linea(cr, [(620 + sg * 80, 640), (620 - sg * 40, 560)], 12, (255, 200, 60)) for sg in (-1, 1)]; caja(cr, 560, 640, 120, 140, 14); vol(cr, (240, 110, 160), 8); perkins(cr, 1300, 1000, 1.15, "sonrisa", (-.4, .3), t, md=(150, -340), mi=(-150, -400), gd="agarra"); caja(cr, 1430, 560, 100, 80, 12); vol(cr, BLANCO, 8)
    aspa(cr, 960, 520, 260, (t - d * .5) / .3)
def a_eran(cr, t, d):
    q = lerp(-60, 1980, ease((t - .6) / 1.0))
    with esc(cr, t, d, pub):
        for i, f in enumerate(BANDA):
            x = 300 + 440 * i; v = q > x; f(cr, x, 1000, 1.12, "agotado" if v else "picaro", (.4, 0), t + i, incl=.12 if v else 0, mi=(-110, -230), md=(150, -260), **({} if v else dict(pelo=(70, 44, 40), peinado="corto", gorro=None, bigote=False, barba=False, piel=(255, 200, 160))))
            if not v: caja(cr, x - 108, 392, 224, 54, 24); vol(cr, INK, 6); [(elipse(cr, x + 4 + sg * 34, 420, 22, 20), plano(cr, BLANCO), elipse(cr, x + 8 + sg * 34, 420, 9, 10), plano(cr, INK)) for sg in (-1, 1)]
    if 0 < q < 1920: linea(cr, [(q, -20), (q, 1100)], 26, BLANCO, .9); halo(cr, q, 540, 300, BLANCO, .6)
def a_pub(cr, t, d):
    with esc(cr, t, d, pub):
        fila(cr, (reader, perkins, collins, jones), 330, 420, 1000, 1.05, ("habla", "feliz", "duda", "picaro"), (S(t * 2), .1), t, mi=(-110, -240), md=(130, -400), gd="agarra")
        for i in range(4): x = 330 + 420 * i + 150; caja(cr, x - 40, 520, 84, 110, 12); vol(cr, (240, 160, 40), 8); caja(cr, x - 44, 506, 92, 34, 14); vol(cr, BLANCO, 7)
        mostrador(cr, 960, 850, 1840); hoja(cr, 960, 840, 420, 60, 0, None, 1, (190, 220, 255))
def a_fecha(cr, t, d):
    with esc(cr, t, d, calle_londres, blur=9):
        for i, (s, n) in enumerate((("VIERNES", "3"), ("SÁBADO", "4"), ("DOMINGO", "5"), ("LUNES", "6"))):
            k = rebote((t - .25 * i) / .25) if t > .25 * i else .01; calendario(cr, 330 + 420 * i, 520, .98 * k, s, n, .03 * S(t * 3 + i), CD[(i + 1) % 6]); cartel(cr, 330 + 420 * i, 740, "CERRADO", 66, rebote((t - 1.2 - .2 * i) / .25) if t > 1.2 + .2 * i else .01, -.08)
    maestro(cr, 960, 1420, .95, "feliz", (0, -1), t, mi=(-190, -430), md=(190, -430), sombra_=False)
def a_mapa(cr, t, d):
    k = ease(t / 1.1); v = (lerp(6, -1.6, k), lerp(47, 52.4, k), lerp(26, 120, k)); G.mapa(cr, v, ("United Kingdom",), (255, 214, 130), (60, 170, 230), (255, 110, 90)); x, y = G.proj(-.11, 51.52, v); G.pin(cr, x, y, t - .4, 1.6, AMARILLO); rot(cr, "LONDRES", x + 330, y - 130, 130, t, .7); rot(cr, "2015", 330, 200, 170, t, .15, .03)
def a_calle(cr, t, d):
    with esc(cr, t, d, calle_londres, None, True, False, dx=lerp(70, -70, t / d)): [(gema(cr, 140 + 330 * i, 500 - 24 * abs(S(t * 4 + i)), 1.1, GC[i % 5], .1 * S(t * 3 + i), t)) for i in range(6)]; joyero(cr, 560, 1000, 1.1, "feliz", (1, 0), t, mi=(-120, -230), md=(210, -430 + 18 * S(t * 8))); joyera(cr, 1330, 1000, 1.1, "feliz", (-1, 0), t, mi=(-210, -430 + 18 * S(t * 8)), md=(120, -230))
def a_cajas(cr, t, d):
    with esc(cr, t, d, boveda, None, (50, 90, 190), z=1.25, z1=1.02): maestro(cr, 960, 1010, 1.05, "susto", (S(t * 3), -.6), t, **UP)
    rotulo(cr, f"{min(999, int(t * 700))} CAJAS", 960, 150, 160, "golpe", -.02, t / .3)
def a_pasti(cr, t, d):
    with esc(cr, t, d, salon, None, (50, 100, 170)): halo(cr, 960, 600, 700, AMARILLO, .4); mesa(cr, 1160, 850, 1460, 260); pastillero(cr, 1160, lerp(-250, 660, rebote(t / .5)), .98, 0, ease((t - d * .72) / .7), t); maestro(cr, 200, 1060, 1.1, "feliz", (1, 0), t, md=(150, -470), gd="señala", ad=0, mi=(-84, -200))
    rot(cr, "PASTILLERO", 1160, 230, 150, t, .6)
# ---------- 2 · jueves ----------
def b_puente(cr, t, d):
    with esc(cr, t, d, calle_londres):
        salida(cr, 330, 860, .9, 0); candado(cr, 480, 640, 1.2, 0); x = lerp(620, 1000, t / d)
        for i, f in enumerate((guar1, guar2)): q = x + 470 * i; f(cr, q, 1000, 1.12, "feliz", (1, 0), t + i, **{**paso(t * 7 + i, 80, 40), "md": (190, -540 + 20 * S(t * 9))}); maleta(cr, q - 190, 1010, .62, 0, ((255, 120, 60), (60, 170, 230))[i]); caja(cr, q - 60, 400, 140, 44, 16); vol(cr, (40, 30, 70), 8)
    reloj(cr, 1660, 250, 130, 18); rot(cr, "JUEVES", 960, 140, 150, t, .1)
def b_bus(cr, t, d): capa(cr, calle_londres, dx=lerp(100, -100, t / d)); bus_r(cr, lerp(500, 1080, t / d), 1000, 1.2, t); rot(cr, "FUGA EN BUS", 960, 130, 130, t, .5)
def b_abono(cr, t, d):
    with esc(cr, t, d, calle_londres, blur=12): reader(cr, 330, 1060, 1.25, "picaro", (1, 0), t, md=(260, -430), gd="agarra", ad=0, mi=(-84, -200))
    with en(cr, 1180, 560, 1.15, -.04 + .02 * S(t * 3)):
        caja(cr, -520, -320, 1040, 640, 44); vol(cr, (70, 180, 200), 18, d=.05); caja(cr, -520, -320, 1040, 130, 44); vol(cr, (240, 90, 130), 14); texto(cr, "ABONO MAYORES", 0, -254, 100, "golpe", BLANCO); caja(cr, -460, -150, 340, 420, 14); vol(cr, (255, 236, 180), 10); cr.save(); caja(cr, -454, -144, 328, 408, 10); cr.clip(); quien(piel=(150, 96, 70), pelo=(240, 240, 246), peinado="rizos", barba=True, ropa=(120, 200, 90))(cr, -290, 560, 1.15, "sonrisa", (0, 0), t, sombra_=False); cr.restore(); cr.new_path()
        texto(cr, "SR. OTRO", 210, -70, 110, "golpe", (60, 40, 110), borde=0, fondo=0); texto(cr, "GRATIS", 210, 120, 170, "golpe", ROJO, giro=-.06)
def b_joyero(cr, t, d):
    with esc(cr, t, d, calle_londres): salida(cr, 1450, 870, .85, 0); x = lerp(1250, 560, t / d); joyero(cr, x, 1000, 1.15, "agotado", (-1, 0), t, **{**paso(t * 6, 80, 40), "mi": (-190, -540 + 18 * S(t * 9))}); maleta(cr, x + 190, 1005, .5, 0, (110, 70, 60))
    reloj(cr, 230, 250, 130, 21.35)
def b_incendios(cr, t, d):
    with esc(cr, t, d, calle_londres, z=1.04, z1=1.16, x=960, y=560): k = ease((t - .9) / .7); salida(cr, 960, 960, 1.05, k); cr.save(); caja(cr, 756, 244, 410, 716, 4); cr.clip(); basil(cr, lerp(1300, 990, k), 965, .98, "picaro", (0, 0), t, md=(130, -400), sombra_=False) if t > .9 else None; cr.restore(); cr.new_path(); llave(cr, 1060, 560, .5, -.6) if k > .8 else None
    if t > 1.7: rot(cr, "¿DESDE DENTRO?", 960, 130, 120, t, 1.7)
def b_basil(cr, t, d):
    with esc(cr, t, d, sotano, None, (110, 70, 150)): halo(cr, 960, 560, 600, (255, 170, 90), .5); basil(cr, 960, 1040, 1.35, "picaro", (S(t * 2), 0), t, mi=(-116, -530 + (8 * S(t * 12) if t < 1.4 else 0)), gi="agarra", md=(210, -430), gd="agarra"); [llave(cr, 1240, 460, .4, 1.2 + .3 * i + .1 * S(t * 9 + i), GC[i]) for i in range(4)]
    rot(cr, "«BASIL»", 400, 300, 160, t, d * .6)
def b_tres(cr, t, d):
    with esc(cr, t, d, comisaria):
        with en(cr, 1200, 520, 1, .03): caja(cr, -230, -300, 460, 600, 10); vol(cr, BLANCO, 14, d=.05); caja(cr, -196, -266, 392, 400, 6); vol(cr, (110, 150, 220), 8); cr.save(); caja(cr, -192, -262, 384, 392, 4); cr.clip(); quien(piel=(60, 50, 100), pelo=(244, 96, 30), peinado="largo", ropa=(50, 40, 90))(cr, 0, 560, 1.15, "normal", (0, 0), 0, sombra_=False); elipse(cr, 0, -40, 96, 110); plano(cr, (60, 50, 100)); texto(cr, "?", 0, -40, 190, "golpe"); cr.restore(); cr.new_path(); texto(cr, "BASIL", 0, 215, 100, "golpe", ROJO, borde=0, fondo=0)
        poli_(cr, 560, 1010, 1.2, "duda", (1, 0), t, md=(110, -440 + 8 * S(t * 5)), ad=-1.4, mi=(-84, -200))
    calendario(cr, 1680, 330, .72, "AÑO", str(2015 + min(3, int(t / d * 4.4))), .05 * S(t * 8))
def b_obreros(cr, t, d):
    with esc(cr, t, d, calle_londres):
        for i, f in enumerate((wood, perkins, jones)): x = lerp(-60, 420, t / d) + 480 * i; f(cr, x, 1000, 1.05, "picaro", (S(t * 3 + i), 0), t + i, **{**paso(t * 6 + i, 70, 36), "md": (170, -330)}, **CASCO); cubo(cr, x + 250, 1015, .82, 0, .1)
    rot(cr, "OBREROS", 960, 140, 150, t, .4)
def b_vigia(cr, t, d):
    with esc(cr, t, d, calle_londres, z=1.04, z1=1.2, x=1000, y=520):
        caja(cr, 520, -80, 960, 1300, 8); vol(cr, (200, 96, 70), 16, d=.03); [linea(cr, [(560 + (k * 197) % 800, 40 + 70 * k), (640 + (k * 197) % 800, 40 + 70 * k)], 8, (150, 60, 60)) for k in range(15)]; caja(cr, 660, 230, 680, 600, 12); vol(cr, (255, 226, 130), 18, brillo=False); cr.save(); caja(cr, 670, 240, 660, 580, 8); cr.clip(); collins(cr, 1000, 1150, 1.35, "normal", (0, 0), t, mi=(-110, -500), md=(110, -500), gi="agarra", gd="agarra", gc=.14 * S(t * 2), sombra_=False); prisma(cr, 1006, 510, 1.2, .14 * S(t * 2)); cr.restore(); cr.new_path(); caja(cr, 620, 820, 760, 50, 8); vol(cr, BLANCO, 11); caja(cr, 720, 90, 560, 100, 10); vol(cr, (40, 60, 150), 10); texto(cr, "OFICINA", 1000, 140, 80, "golpe", BLANCO)
def b_ascensor(cr, t, d):
    with esc(cr, t, d, oficina, None, (110, 100, 200)):
        caja(cr, 660, 190, 620, 760, 10); vol(cr, METAL, 16); k = .55 + .03 * S(t * 12); cr.save(); caja(cr, 700, 230, 540, 720, 4); cr.clip(); cr.rectangle(700, 230, 540, 720); plano(cr, (250, 220, 150)); [(cr.rectangle(970 - 270 - 200 * k if sg < 0 else 970 + 200 * k, 230, 270, 720), vol(cr, (190, 200, 226), 10, som=.2)) for sg in (-1, 1)]; cr.restore(); cr.new_path(); caja(cr, 860, 760, 220, 190, 10); vol(cr, (240, 170, 60), 11); caja(cr, 830, 110, 280, 70, 12); vol(cr, (40, 30, 70), 9); texto(cr, "2", 970, 146, 70, "golpe", (255, 100, 60), borde=0, fondo=0)
        perkins(cr, 420, 1000, 1.15, "feliz", (1, 0), t, md=(290, -300), ad=0, mi=(-120, -230)); jones(cr, 1560, 1000, 1.15, "picaro", (-1, 0), t, mi=(-130, -520), gi="señala", ai=-1.5, md=(110, -230))
def b_hueco(cr, t, d):
    q = t * 260; capa(cr, hueco_ascensor, dy=-(q % 150)); [linea(cr, [(x, -40), (x, 1120)], 18, (240, 200, 110)) for x in (700, 1220)]
    for x, y, f, e in ((700, 760, jones, "enfado"), (1220, 900, perkins, "panico")): y += 26 * S(t * 3 + x); f(cr, x, y, .98, e, (0, 1), t + x, **CASCO, mi=(-10, -640), md=(14, -540), gi="puño", gd="puño", pi=(-50, -70 + 20 * S(t * 7)), pd=(70, -40 - 20 * S(t * 7)), sombra_=False); gotas(cr, x, y - 680, t + x, 3)
    flecha(cr, 960, 240, 960, 860, 0, 60, AMARILLO, ease((t - .4) / .5)); rot(cr, "-1", 330, 260, 200, t, .8)
def b_corta(cr, t, d):
    k = t > .55
    with esc(cr, t, d, sotano, None, (60, 110, 160), z=1.05): caja(cr, 1180, 300, 420, 520, 14); vol(cr, (150, 160, 190), 14); texto(cr, "TEL.", 1390, 390, 100, "golpe", BLANCO); y = 640; [(linea(cr, [(1180, y + 50 * i), (1000 + (0 if k else -500), y + 50 * i + (60 if k else 0))], w, c, curva=True), linea(cr, [(300, y + 50 * i), (800 + (0 if k else 60), y + 50 * i + (50 if k else 0))], w, c, curva=True)) for i, q in enumerate((ROJO, AMARILLO, AZUL)) for w, c in ((30, INK), (15, q))]; jones(cr, 620, 1020, 1.2, "picaro", (1, .2), t, md=(290, -400), gd="agarra", ad=0, mi=(-120, -230))
    a = 0 if k else .45
    with en(cr, 930, 690, 1.3): [(linea(cr, [(0, 0), (120 * C(sg * a), 120 * S(sg * a))], w, c), linea(cr, [(0, 0), (-90 * C(sg * a), -90 * S(sg * a))], w + 6, INK if c == INK else ROJO)) for sg in (-1, 1) for w, c in ((34, INK), (18, METAL))]
def b_antena(cr, t, d):
    a = clamp((t - .35) / .15)
    with esc(cr, t, d, sotano, None, (60, 110, 160), z=1.05, z1=1.12): sirena(cr, 960, 700, 1.6, "susto" if t < .6 else "agotado", (0, -.6), t, False, a, None, .05 * S(t * 30) * max(0, 1 - t)); perkins(cr, 330, 1020, 1.15, "enfado", (1, -.4), t, md=(290, -600 + 150 * a), gd="puño", mi=(-120, -230), incl=.1); [destello(cr, 960 + 210 * C(t * 4 + i * 2.1), 330 + 60 * S(t * 4 + i * 2.1), 38, 1) for i in range(3)] if a >= 1 else None
def b_hilito(cr, t, d):
    q = d * .5
    if t < q:
        with esc(cr, t, d, sotano, None, (50, 60, 130), z=1.1, z1=1.2, y=600): sirena(cr, 960, 700, 1.7, "duda", (.8, -.8), t, False, .9); [(caja(cr, 1240 + 60 * i, 420 - 40 * i, 40, 60 + 40 * i, 6), vol(cr, (90, 240, 130) if i == 0 and S(t * 9) > 0 else (80, 80, 120), 7)) for i in range(4)]
    else:
        q = t - q; capa(cr, noche_ciudad); sirena(cr, 420, 760, 1.15, "grito", (1, -.6), t, False, .9, ((-200, -200), (220, -280))); y = lambda x: 480 + 60 * S(x / 60 - t * 9) * (1 - (x - 640) / 1300); X = lerp(640, 1900, clamp(q / 1.2)); p = [(x, y(x)) for x in range(640, int(X) + 1, 14)]; (linea(cr, p, 20, INK), linea(cr, p, 9, (120, 255, 150))) if len(p) > 1 else None; rot(cr, "SOCORRO", 1230, 260, 170, q, .3)
# ---------- 3 · viernes: el muro ----------
def c_casilla(cr, t, d):
    with esc(cr, t, d, salon, None, (150, 50, 70)): mesa(cr, 960, 850, 1640, 260); pastillero(cr, 960, 660, 1.1, 1, ease((t - .3) / .6), t)
    rot(cr, "VIERNES", 960, 230, 190, t, .3)
def c_llamada(cr, t, d):
    with esc(cr, t, d, comisaria): hoja(cr, 1250, 400, 380, 440, .05, "NO IR", 3, tam=130); mostrador(cr, 960, 800, 1700, (70, 110, 200)); tfno(cr, 1240, 780, 1.7, t, True); poli_(cr, 560, 1120, 1.25, "feliz", (0, 0), t, mi=(-160, -480), md=(160, -480)); mostrador(cr, 960, 840, 1700, (70, 110, 200)); [texto(cr, "♪", 330 + 70 * i, 330 - 50 * i - 20 * S(t * 6 + i), 90, "DejaVu Sans", AMARILLO, borde=14, fondo=0) for i in range(2)]
def c_vigilante(cr, t, d):
    with esc(cr, t, d, calle_londres): x = lerp(500, 860, t / d); vigil(cr, x, 1000, 1.2, "duda", (.8, 0), t, **{**paso(t * 6, 70, 36), "md": (190, -340)}); linterna(cr, x + 240, 590, .06 + .15 * S(t * 2.4), 900)
    reloj(cr, 1600, 240, 130, 1.25); rot(cr, "SOLO", 420, 200, 150, t, .8)
def c_puerta(cr, t, d):
    with esc(cr, t, d, calle_londres): caja(cr, 1000, 130, 640, 740, 10); vol(cr, (120, 60, 70), 15); [(caja(cr, 1040 + 290 * i, 180, 270, 690, 6), vol(cr, (150, 78, 60), 11, d=.05), caja(cr, 1080 + 290 * i, 230, 190, 260, 6), vol(cr, (130, 200, 230), 8)) for i in range(2)]; candado(cr, 1320, 640, 1.7, 0); vigil(cr, 620, 1000, 1.2, "normal", (1, 0), t, md=(400, -440 + 8 * S(t * 26)), ad=0, mi=(-120, -230)); tiembla(cr, 1320, 640, 190, -.6, .6, 3, AMARILLO)
def c_salida(cr, t, d):
    with esc(cr, t, d, calle_londres, None, True, False): salida(cr, 1300, 930, 1.05, 0); candado(cr, 1300, 610, 1.7, 0); vigil(cr, 700, 1000, 1.2, "feliz", (1, 0), t, md=(230, -470), ad=-1.2, gd="puño", mi=(-120, -230)); [(linea(cr, [(1040, 300), (1090, 360), (1200, 220)], w, c)) for w, c in ((56, INK), (32, (110, 240, 120)))] if t > .5 else None
def c_orden(cr, t, d):
    with esc(cr, t, d, calle_londres): vigil(cr, 480, 1000, 1.2, "duda", (1, -.2), t, md=(120, -440), ad=-1.4, mi=(-84, -200)); hoja(cr, 1200, 520, 760, 680, .02, "ÓRDENES", 0, tam=110)
    texto(cr, "NO ENTRAR", 1200, 450, 130, "golpe", INK, borde=0, fondo=0); texto(cr, "SIN POLICÍA", 1200, 620, 130, "golpe", (40, 90, 210), borde=0, fondo=0); linea(cr, [(930, 530), (930 + 540 * clamp((t - .4) / .4), 520)], 14, ROJO) if t > .4 else None
def c_dormir(cr, t, d):
    with esc(cr, t, d, dormitorio): caja(cr, 560, 640, 1100, 330, 40); vol(cr, (90, 110, 220), 15); caja(cr, 600, 560, 260, 160, 50); vol(cr, BLANCO, 11)
    with en(cr, 770, 640, 1.25, -1.45): vigil(cr, 0, 560, 1.0, "feliz", (0, 0), t, gorro=None, sombra_=False); gorra_dormir(cr, 4, -14, 1.05)
    suave(cr, [(930, 640), (1100, 560 - 12 * S(t * 2)), (1400, 590), (1690, 640), (1690, 900), (930, 900)]); vol(cr, (240, 120, 90), 13); zzz(cr, 900, 400, t, 1.3)
def c_pinguno(cr, t, d):
    cr.rectangle(-60, -60, 1020, 1240); cr.save(); cr.clip(); capa(cr, comisaria); cr.restore(); cr.new_path(); cr.save(); cr.rectangle(960, -60, 1020, 1240); cr.clip(); capa(cr, calle_londres); cr.restore(); cr.new_path(); a = 10 * S(t * 9); k = t > d * .5
    poli_(cr, 480, 1010, 1.25, "normal" if not k else "duda", (1, 0), t, md=(270, -400 + (a if not k else 0)), gd="señala", ad=0, mi=(-84, -200)); vigil(cr, 1440, 1010, 1.25, "duda" if not k else "normal", (-1, 0), t, mi=(-270, -400 + (a if k else 0)), gi="señala", ai=TAU / 2, md=(84, -200)); linea(cr, [(960, -40), (960, 1120)], 22, INK)
    bocadillo(cr, "YA MIRA ÉL", 480, 130, 96, (t - .3) / .3, (60, 150)); bocadillo(cr, "YA MIRA ÉL", 1440, 130, 96, (t - d * .5) / .3, (-60, 150))
def c_fortaleza(cr, t, d):
    from gl_amberes import puerta
    with esc(cr, t, d, sotano, None, (70, 80, 160)): puerta(cr, 1180, 990, 1.12); reader(cr, 300, 1010, 1.12, "asco", (1, -.2), t, mi=(-84, -200), md=(190, -330), ad=-1.4); jones(cr, 660, 1010, 1.05, "susto", (1, -.5), t, mi=(-120, -230), md=(110, -520))
    aspa(cr, 1180, 560, 230, (t - d * .55) / .3)
def c_pared(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.05, z1=1.13, x=1100): halo(cr, 1200, 470, 430, AMARILLO, .5 + .2 * S(t * 4)); reader(cr, 420, 1010, 1.2, "picaro", (1, 0), t, md=(330, -480 + 26 * abs(S(t * 8))), gd="puño", ad=0, mi=(-84, -200)); perkins(cr, 1660, 1010, 1.1, "feliz", (-1, -.2), t, mi=(-150, -520), md=(120, -230)); tiembla(cr, 840, 440, 90, -.8, .8, 3, AMARILLO)
    rot(cr, "SOLO PARED", 1200, 470, 170, t, .6)
def c_tres(cr, t, d):
    k = 3 * clamp(t / (d * .85))
    with esc(cr, t, d, muro_camara, z=1.04, z1=1.12, y=500):
        agujero(cr, 960, 480, 1.7, "normal", (0, 0), t, k, False); i = min(2, int(k)); f = k - i; x = 960 + 1.7 * (-118 + 118 * i)
        with en(cr, x, 480, 1.55, t * 9): elipse(cr, 0, 0, 112, 112); col(cr, (150, 240, 255)); cr.set_line_width(24); cr.stroke(); [destello(cr, 112 * C(q), 112 * S(q), 30, 1) for q in (0, 1.57, 3.14, 4.7)]
        [polvo(cr, x + 60 * q, 720, (t * 1.8 + .3 * q) % 1, 1.2) for q in (-1, 0, 1)]; perkins(cr, 280, 1020, 1.05, "enfado", (1, -.3), t, md=(230, -440 + 5 * S(t * 50)), mi=(60, -330), gd="agarra", gi="agarra", **CASCO); jones(cr, 1650, 1020, 1.05, "susto", (-1, -.2), t, mi=(-110, -520), md=(110, -520), **CASCO)
    rot(cr, str(min(3, int(k) + 1)), 960, 120, 150, t, .1)
def c_medida(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.05, z1=1.1, y=500): agujero(cr, 960, 500, 1.9, "normal", (0, 0), t, 3, t > 99); q = ease(t / .5); [linea(cr, [(960 - 440 * q, 830), (960 + 440 * q, 830)], w, c) for w, c in ((26, INK), (12, AMARILLO))]; q = ease((t - .4) / .5); [linea(cr, [(1480, 500 - 230 * q), (1480, 500 + 230 * q)], w, c) for w, c in ((26, INK), (12, AMARILLO))]
    rot(cr, "45 CM", 960, 900, 110, t, .4, 0); rot(cr, "25 CM", 1690, 500, 110, t, .8, 0)
def c_regla(cr, t, d):
    with esc(cr, t, d, salon, None, (80, 60, 150)): maestro(cr, 960, 1040, 1.3, "duda", (S(t * 3), .5), t, mi=(-250, -330), md=(250, -330), gi="agarra", gd="agarra"); caja(cr, 610, 560, 700, 90, 8); vol(cr, (255, 210, 90), 11); [linea(cr, [(640 + 32 * i, 566), (640 + 32 * i, 566 + (44 if i % 5 == 0 else 24))], 6) for i in range(21)]
def c_maleta(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.06, y=500): agujero(cr, 1100, 480, 1.5, "susto", (-1, .3), t); k = ease(t / 1.1); maleta(cr, lerp(250, 1100, k), lerp(930, 640, k), lerp(1.1, .95, k), -.2 * S(k * 3.1))
    rot(cr, "CABE", 1600, 250, 180, t, 1.0)
def c_tripa(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.06, z1=1.12, x=960, y=500):
        agujero(cr, 960, 500, 1.9, "normal", (0, 0), t, 3, False); q = 16 * S(t * 9)
        with en(cr, 960 + q, 540, 1.0, 1.57): jones(cr, 0, 240, 1.0, "panico", (0, 0), t, mi=(-120, -560), md=(120, -560), sombra_=False)
        cr.save(); cr.rectangle(520, 200, 215 + 0, 700); cr.clip(); capa(cr, muro_camara); agujero(cr, 960, 500, 1.9, "normal", (0, 0), t, 3, False); cr.restore(); cr.new_path(); perkins(cr, 260, 1020, 1.1, "enfado", (1, -.2), t, md=(300, -480 + q), gd="puño", ad=0, mi=(-120, -230), incl=.12); gotas(cr, 1480, 330, t, 4, 1.3)
def c_insulina(cr, t, d):
    with esc(cr, t, d, sotano, None, (60, 150, 140)): perkins(cr, 560, 1010, 1.2, "feliz", (1, .2), t, md=(260, -390), mi=(-120, -230)); caja(cr, 860, 480, 860, 460, 26); vol(cr, BLANCO, 14, d=.05); caja(cr, 1210, 400, 160, 90, 20); vol(cr, (220, 60, 80), 10); [(caja(cr, 1250, 440 + 0, 80, 26, 6), plano(cr, BLANCO))]
    for i in range(3):
        k = rebote((t - .5 - .35 * i) / .3) if t > .5 + .35 * i else .01
        with en(cr, 1010 + 280 * i, 720, 1.15 * k): caja(cr, -60, -90, 120, 190, 20); vol(cr, (150, 220, 255), 9); caja(cr, -44, -126, 88, 44, 8); vol(cr, (240, 90, 100), 8); caja(cr, -60, -40, 120, 90, 2); plano(cr, BLANCO, 6); texto(cr, f"DÍA {i + 1}", 0, 6, 46, "golpe", (60, 60, 140), borde=0, fondo=0)
def c_cubo(cr, t, d):
    with esc(cr, t, d, sotano, None, (60, 150, 140)): x = 1010 + 14 * S(t * 3); cubo(cr, x, 1000, 1.45, 1); cr.save(); cr.rectangle(x - 500, -60, 1000, 900); cr.clip(); perkins(cr, x, 930, 1.15, "feliz", (S(t * 2), 0), t, sombra_=False, mi=(-190, -560 + 20 * S(t * 7)), md=(190, -560 - 20 * S(t * 7))); cr.restore(); cr.new_path(); poli(cr, [(x - 203, 478), (x + 203, 478), (x + 162, 977), (x - 162, 977)]); vol(cr, (50, 160, 90), 15, d=.07); caja(cr, x - 223, 455, 446, 58, 16); vol(cr, (80, 180, 110), 12); collins(cr, 1590, 1010, 1.1, "duda", (-1, 0), t, mi=(-120, -230), md=(110, -520)); maestro(cr, 400, 1010, 1.1, "feliz", (1, 0), t, mi=(-120, -230), md=(180, -420))
def c_mano(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.08, z1=1.2, x=1000, y=500): agujero(cr, 1060, 500, 1.9, "normal", (0, 0), t, 3, False); k = ease(t / .7); q = 10 * S(t * 34) if t > .8 else 0; x = lerp(300, 990, k) + q; cr.save(); elipse(cr, 1060, 500, 390, 200); cr.clip(); caja(cr, 1010, 260, 500, 480, 6); vol(cr, (110, 150, 150), 12); [(elipse(cr, 1060, y, 14, 14), vol(cr, METAL, 5)) for y in (360, 640)]; cr.restore(); cr.new_path(); tubo(cr, [(-60, 640), (x * .4, 600), (x - 50, 520)], 96, (44, 110, 226), 13); mano(cr, x, 510, -.1, "puño" if t > .8 else "abierta", (240, 184, 146), 2.3)
    if t > .8: rot(cr, "¡CLONC!", 390, 260, 160, t, .8)
def c_armario(cr, t, d):
    with esc(cr, t, d, boveda, None, (60, 80, 150)): armario(cr, 1000, 990, 1.12, 0, "enfado" if t < 1.6 else "chulo", (S(t * 1.6), 0), t); jones(cr, 360, 1010, 1.05, "susto", (1, -.5), t, **UP); perkins(cr, 1640, 1010, 1.05, "enfado", (-1, -.4), t, mi=(-120, -240), md=(110, -520))
    rot(cr, "ACERO", 1000, 120, 140, t, .6)
def c_bomba(cr, t, d):
    k = clamp((t - .7) / (d - .8)); q = 5 * S(t * 44) * k
    with esc(cr, t, d, boveda, None, (60, 80, 150), z=1.04, z1=1.16, x=1050, y=600): armario(cr, 1430, 990, 1.12, 0, "chulo", (-1, 0), t); bomba(cr, 850 + q, 700, 1.35, .55 * k, 0, False, t); perkins(cr, 380, 1010, 1.15, "enfado", (1, 0), t, md=(240, -330 + 60 * S(t * 9)), mi=(80, -300 + 60 * S(t * 9)), gd="agarra", gi="agarra", incl=.12); gotas(cr, 380, 270, t, 4, 1.2)
    if t > 1.4: bocadillo(cr, "¡MÁS!", 800, 200, 120 + 40 * k, (t - 1.4) / .3, (-210, 170), ROJO)
def c_crac(cr, t, d):
    with esc(cr, t, d, boveda, None, (60, 80, 150), z=1.12, z1=1.16, x=1100, y=600): armario(cr, 1430, 990, 1.12, 0, "agotado", (-1, .3), t); bomba(cr, 850, 760 + 40 * ease(t / .3), 1.35, .3, .16, True, t); destello(cr, 1040, 700, 330, max(0, 1 - t * 3)); perkins(cr, 380, 1010, 1.15, "panico", (1, 0), t, **UP); [(caja(cr, 1040 + 420 * t * C(i * 1.1), 700 + 420 * t * S(i * 1.7) + 700 * t * t, 34, 28, 4), vol(cr, METAL, 5)) for i in range(7)]
    rot(cr, "¡CRAC!", 900, 170, 190, t, .02)
def c_salen(cr, t, d):
    with esc(cr, t, d, calle_londres, None, True, False): halo(cr, 1700, 140, 700, (255, 210, 130), .7); salida(cr, 330, 890, .95, .9); [f(cr, lerp(420, 700, t / d) + 340 * i, 1000, 1.05, "agotado", (0, .8), t + i, **paso(t * 4 + i, 46, 22), incl=.2) for i, f in enumerate((jones, perkins, reader))]
    reloj(cr, 1660, 240, 130, 8)
def c_retira(cr, t, d):
    with esc(cr, t, d, calle_londres, None, True, False): halo(cr, 1700, 140, 700, (255, 210, 130), .6); [f(cr, x, 1000, 1.05, "susto", (1, 0), t + x, mi=(-120, -230), md=(180, -430)) for f, x in ((jones, 260), (perkins, 620))]; reader(cr, lerp(1050, 1500, t / d), 1000, 1.15, "enfado", (1, 0), t, **{**paso(t * 6, 70, 40), "mi": (-190, -470), "gi": "abierta"}); caja(cr, 1700, 420, 26, 560, 6); vol(cr, METAL, 8); elipse(cr, 1713, 380, 84, 84); vol(cr, ROJO, 10); caja(cr, 1600, 346, 226, 66, 6); vol(cr, (40, 60, 160), 8); texto(cr, "BUS", 1713, 380, 54, "golpe", BLANCO, borde=0, fondo=0)
    bocadillo(cr, "YO ME VOY", lerp(780, 1140, t / d), 160, 100, (t - .3) / .3, (150, 160))
def c_fracaso(cr, t, d):
    with esc(cr, t, d, museo, None, (92, 18, 60)): halo(cr, 960, 520, 700, AMARILLO, .4); texto(cr, "FIN", 960, 290, 340 * rebote(t / .4) + 1, "golpe"); maestro(cr, 960, 1040, .82, "triste" if t < 1.5 else "duda", (0, 0) if t < 1.5 else (1, .4), t, mi=(-200, -380), md=(200, -380)); [(poli(cr, [(x, -40), (x + sg * 330, -40), (x + sg * 210, 600), (x + sg * 140, 1120), (x, 1120)]), vol(cr, (210, 30, 60), 13, d=.08)) for sg, x in ((1, -30), (-1, 1950))]
    if t > 1.4: k = rebote((t - 1.4) / .3); agujero(cr, 1560, lerp(1200, 860, k), .62, "picaro", (-1, -.4), t)
# ---------- 4 · el agujero ----------
def d_el(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.0, z1=1.3, y=500): agujero(cr, 960, 500, 1.5, "normal" if t > .9 else "agotado", (0, 0), t, 3, t > .5)
    oscuro(cr, .82, 960, 520, 720)
def d_nace(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.05, z1=1.12, y=500):
        agujero(cr, 960, 560, 1.7, "feliz" if t > 1.8 else "susto", (S(t * 2), -.2), t)
        suave(cr, [(650, 430), (760, 270), (960, 210), (1160, 270), (1270, 430), (1120, 360), (960, 335), (800, 360)]); vol(cr, (150, 220, 255), 13); [(elipse(cr, 680 + 80 * i, 420 - 62 * S(i * .45), 34, 30), vol(cr, BLANCO, 7)) for i in range(8)]; elipse(cr, 960, 200, 34, 34); vol(cr, BLANCO, 8)
        [(linea(cr, [(1480 + 90 * i, -40), (1480 + 90 * i, 170 + 60 * (i % 2) + 14 * S(t * 3 + i))], 8), gema(cr, 1480 + 90 * i, 210 + 60 * (i % 2) + 14 * S(t * 3 + i), .7, GC[i], 0, t)) for i in range(4)]
    rot(cr, "RECIÉN NACIDO", 380, 170, 100, t, .5)
def d_pov(cr, t, d):
    capa(cr, sotano, None, (70, 80, 150), dx=40 * S(t * 1.4)); caja(cr, 1240 + 60 * S(t * 1.4), 300, 330, 400, 6); vol(cr, (50, 46, 90), 12, brillo=False); texto(cr, "SALIDA", 1405 + 60 * S(t * 1.4), 250, 60, "golpe", (120, 255, 150)); cr.new_path(); cr.set_fill_rule(cairo.FILL_RULE_WINDING); cr.push_group(); cr.rectangle(-60, -60, 2040, 1240); col(cr, (30, 20, 60)); cr.fill()
    cr.set_operator(cairo.OPERATOR_CLEAR); [(elipse(cr, 960 + 430 * q, 540, 460, 440), cr.fill()) for q in (-1, 0, 1)]; cr.set_operator(cairo.OPERATOR_OVER); cr.pop_group_to_source(); cr.paint(); k = .5 + .5 * S(t * 1.4); b = max(0, 1 - abs((t % 2.2) - .2) * 9) if t > .4 else 0; [(cr.rectangle(-60, -60 if sg < 0 else 1140 - 560 * b, 2040, 600 * b), col(cr, (30, 20, 60)), cr.fill()) for sg in (-1, 1)] if b > .01 else None
    texto(cr, "¿HOLA?", 960, 470, 190 + 10 * S(t * 5), "golpe", BLANCO)
def d_pasa(cr, t, d):
    f = t / d; c = mez((255, 230, 150), (255, 130, 80), clamp(f * 2)) if f < .5 else mez((255, 130, 80), (60, 60, 190), clamp(f * 2 - 1))
    with esc(cr, t, d, muro_camara, z=1.05, y=500): agujero(cr, 960, 540, 1.6, "duda" if f < .45 else "agotado", (lerp(-1, 1, f), -.7), t); poli(cr, [(lerp(200, 1300, f), -40), (lerp(500, 1600, f), -40), (lerp(100, 1500, f) + 400, 1100), (lerp(100, 1500, f), 1100)]); col(cr, c, .35); cr.fill()
    reloj(cr, 320, 230, 150, 8 + 22 * f); texto(cr, ("MAÑANA", "TARDE", "NOCHE")[min(2, int(f * 3))], 1540, 220, 170, "golpe")
def d_cuenta(cr, t, d):
    with esc(cr, t, d, laboratorio, None, (50, 120, 150)):
        caja(cr, 720, 150, 1080, 680, 20); vol(cr, (30, 100, 90), 18, d=.03); [texto(cr, s, x, y, 100, "golpe", c, borde=0, fondo=0) for s, x, y, c, q in (("VIE  8:00", 1040, 290, BLANCO, .2), ("SÁB 22:00", 1040, 430, BLANCO, .9), ("38 HORAS", 1240, 690, AMARILLO, d * .55)) if t > q]; linea(cr, [(820, 550), (820 + 860 * clamp((t - 1.5) / .4), 550)], 10, BLANCO) if t > 1.5 else None
    maestro(cr, 400, 1010, 1.2, "picaro" if t < d * .55 else "susto", (1, -.2), t, md=(260, -470 + 10 * S(t * 9)), gd="señala", ad=0, mi=(-84, -200))
def d_nobajo(cr, t, d):
    with esc(cr, t, d, sotano, None, (70, 80, 150)): [(caja(cr, 1050 + 130 * i, 880 - 110 * i, 900, 120, 4), vol(cr, (130, 130, 170), 10, d=.04)) for i in range(6)]; x = lerp(1500, 200, t / d); [linea(cr, [(x + 60 * C(q + t * 5), 930 + 60 * S(q + t * 5)), (x - 60 * C(q * 1.7 + t * 5), 930 - 60 * S(q * 1.7 + t * 5))], 8, (220, 170, 90), curva=True) for q in range(9)]; agujero(cr, 480, 520, .95, "triste", (1, -.2), t)
def d_tienda(cr, t, d):
    with esc(cr, t, d, ferreteria): x = min(1, t / 1.4); collins(cr, lerp(-200, 420, x), 1010, 1.12, "feliz", (1, 0), t, **(paso(t * 7, 70, 36) if x < 1 else dict(mi=(-120, -230), md=(170, -400)))); jones(cr, lerp(100, 860, x), 1010, 1.12, "picaro", (1, 0), t, **(paso(t * 7 + 1, 70, 36) if x < 1 else dict(mi=(-120, -230), md=(290, -400)))); mostrador(cr, 1480, 800, 760, (230, 110, 60)); bomba(cr, 1420, 700, .85, 0); cartel(cr, 1650, 640, "£96", 90, rebote((t - 2.2) / .3) if t > 2.2 else .01, .08, AMARILLO, INK, 260)
    destello(cr, 1300, 600, 90, max(0, S(t * 4)))
def d_caja(cr, t, d):
    with esc(cr, t, d, ferreteria): quien(peinado="rizos", pelo=(210, 110, 50), ropa=(255, 170, 40))(cr, 1400, 1060, 1.15, "habla", (-1, 0), t, mi=(-180, -430), gi="agarra"); mostrador(cr, 1300, 810, 1000, (230, 110, 60)); caja(cr, 1580, 640, 240, 160, 14); vol(cr, (90, 100, 160), 10); jones(cr, 520, 1010, 1.2, "normal", (1, 0), t, mi=(-120, -230), md=(150, -260))
    bocadillo(cr, "¿SU NOMBRE?", 1250, 200, 120, (t - .3) / .3, (100, 170))
def d_piensa(cr, t, d):
    with esc(cr, t, d, ferreteria, blur=9): jones(cr, 960, 1100, 1.4, "duda", (S(t * 3), -.6), t, md=(120, -430), ad=-1.4, mi=(-84, -200)); gotas(cr, 960, 230, t, 4, 1.4)
    [(bocadillo(cr, s, x, y, 100, (t - q) / .3, (cx, 130), piensa=True), aspa(cr, x, y, 90, (t - q - .7) / .2)) for s, x, y, q, cx in (("¿SMITH?", 420, 300, .1, 230), ("¿BROWN?", 1510, 300, .9, -230))]
def d_jones(cr, t, d):
    with esc(cr, t, d, ferreteria, blur=9): jones(cr, 420, 1050, 1.25, "feliz", (1, 0), t, md=(180, -430), ad=-1.3, gd="puño", mi=(-84, -200))
    hoja(cr, 1240, 560, 700, 860, .03, "RECIBO", 0, (255, 250, 230), rebote(t / .3), tam=110); texto(cr, "V. JONES", 1240, 480, 190, "golpe", (60, 40, 140), borde=0, fondo=0) if t > .15 else None; texto(cr, "SU CASA, S/N", 1240, 680, 90, "golpe", (60, 40, 140), borde=0, fondo=0) if t > .9 else None; [linea(cr, [(960, 800 + 60 * i), (1500 - 120 * i, 800 + 60 * i)], 8, (170, 166, 190)) for i in range(2)]
def d_sabado(cr, t, d):
    with esc(cr, t, d, salon, None, (190, 130, 40)): mesa(cr, 960, 850, 1640, 260); pastillero(cr, 960, 660, 1.1, 2, ease((t - .2) / .5), t)
    rot(cr, "SÁBADO", 960, 230, 190, t, .1)
def d_67(cr, t, d):
    with esc(cr, t, d, sotano, None, (150, 80, 150)): perkins(cr, 960, 1010, 1.2, "feliz", (0, .2), t, mi=(-200, -540 + 20 * S(t * 8)), md=(200, -540 - 20 * S(t * 8))); cucurucho(cr, 966, 282, 1.05); [f(cr, x, 1010, 1.05, "feliz", (sg, 0), t + x, mi=(-150, -420), md=(150, -420)) for f, x, sg in ((jones, 400, 1), (collins, 1540, -1))]; caja(cr, 760, 860, 400, 170, 24); vol(cr, (255, 150, 190), 13); caja(cr, 750, 840, 420, 60, 24); vol(cr, BLANCO, 10); texto(cr, "67", 960, 945, 110, "golpe", AMARILLO); [(caja(cr, 860 + 90 * i, 776, 20, 66, 6), vol(cr, (110, 200, 255), 5), elipse(cr, 870 + 90 * i, 756 + 3 * S(t * 20 + i), 13, 20), vol(cr, NARANJA, 5)) for i in range(3)]
    [(elipse(cr, (i * 173) % 1900, -40 + (t * 400 + i * 211) % 1100, 14, 14), plano(cr, GC[i % 5], 5)) for i in range(18)]
def d_cerrada(cr, t, d):
    with esc(cr, t, d, calle_londres, z=1.04, z1=1.12): salida(cr, 1150, 930, 1.05, .8 * (1 - ease((t - .6) / .2)) if t < .9 else 0); candado(cr, 1150, 600, 1.7 * rebote((t - .9) / .25), 0) if t > .9 else None; e = "panico" if t > .8 else "normal"; perkins(cr, 330, 1010, 1.1, e, (1, 0), t, **(UP if t > .8 else {})); jones(cr, 690, 1010, 1.1, e, (1, 0), t, mi=(-110, -520 if t > .8 else -230), md=(110, -520 if t > .8 else -230)); wood(cr, 1640, 1010, 1.1, "susto", (-1, 0), t, mi=(-120, -240), md=(120, -240))
    if t > .9: rot(cr, "¿QUIÉN HA SIDO?", 520, 130, 110, t, 1.0)
def d_wood(cr, t, d):
    q = d * .55
    with esc(cr, t, d, calle_londres): x = 960 if t < q else lerp(960, 2300, (t - q) / (d - q)); wood(cr, x, 1010, 1.25, "duda" if t < q else "panico", (-1 if t < q else 1, 0), t, **(dict(mi=(-84, -200), md=(120, -430), ad=-1.4) if t < q else {**paso(t * 14, 110, 70), "mi": (-160, -520), "md": (160, -520)})); [polvo(cr, x - 160 - 90 * i, 1010, (t * 2 + i * .3) % 1, 1.1) for i in range(3)] if t > q else None; perkins(cr, 330, 1010, 1.1, "normal" if t < q else "enfado", (1, 0), t, md=(200, -400) if t > q else (120, -240), mi=(-120, -230))
    bocadillo(cr, "TRAMPA", 1330, 230, 150, (t - .4) / .3 if t < q else 0, (-190, 170), ROJO, True)
def d_bajan(cr, t, d):
    with esc(cr, t, d, sotano, None, (70, 80, 150)): [(caja(cr, -300, 880 - 110 * i, 1500 - 130 * i - 300, 120, 4), vol(cr, (130, 130, 170), 10, d=.04)) for i in range(6)]; [(lambda u: f(cr, lerp(250, 1350, u), min(1000, lerp(330, 1000, u * 1.25)), 1.0, "picaro", (1, .3), t + i, **{**paso(t * 7 + i, 60, 40), "md": (170, -340)}, **CASCO))(clamp(t / d * 1.0 - .22 * i + .25)) for i, f in enumerate((jones, perkins, basil))]
def d_reencuentro(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.04, z1=1.12, y=520): agujero(cr, 1180, 480, 1.55, "feliz", (-1, 0), t, luz=.3); [corazon(cr, 1180 + 330 * C(i * 1.3), 300 + 60 * S(i * 2) - 60 * ((t + i * .3) % 1), .28, "feliz", t) for i in range(4)]; jones(cr, 330, 1010, 1.12, "feliz", (1, -.2), t, md=(210, -470 + 16 * S(t * 9)), mi=(-120, -230)); perkins(cr, 700, 1030, 1.05, "feliz", (1, -.3), t, mi=(-120, -230), md=(240, -500))
# ---------- 5 · el armario ----------
def e_vs(cr, t, d):
    grad(cr, 0, H, (200, 30, 60), (110, 20, 90)); poli(cr, [(1040, -40), (1980, -40), (1980, 1120), (880, 1120)]); plano(cr, (30, 90, 190), 14); rayos(cr, 960, 540, AMARILLO, .22, 20, t); bomba(cr, 470, 640, 1.35, .2 * abs(S(t * 8)), -.08, False, t, (60, 180, 90)); ojos(cr, 430, 640, 40, "enfado", (1, 0), t, (60, 180, 90)); armario(cr, 1470, 960, 1.0, 0, "chulo", (-1, 0), t); texto(cr, "VS", 960, 520, 330 * rebote(t / .25) + 1, "golpe")
def e_cae(cr, t, d):
    a = .1 * clamp(t / .9) + .06 * S(t * 30) * clamp(t / .5) * (t < 1.4) if t < 1.4 else lerp(.1, 1.52, clamp((t - 1.4) / .45) ** 2); q = t > 1.85
    with esc(cr, t, d, boveda, None, (60, 80, 150), z=1.04 + (.02 * S(t * 60) if 1.85 < t < 2.1 else 0)):
        with en(cr, 1130, 990, 1, a): armario(cr, -290, 0, 1.0, .021, "duda" if t < 1.2 else "panico", (1, .5), t)
        if not q: bomba(cr, 420, 640, 1.1, clamp(t / 1.2), 0, False, t, (60, 180, 90))
        jones(cr, 200, 1010, 1.0, "enfado" if not q else "feliz", (1, 0), t, **(dict(md=(200, -400), mi=(60, -330)) if not q else UP)); [polvo(cr, 1100 + 170 * i, 990, (t - 1.8) / .8, 2.4) for i in range(5)] if q else None
    if q: bocadillo(cr, "¡ESTAMOS DENTRO!", 640, 180, 120, (t - 2.0) / .3, (-200, 170), ROJO)
def e_cuelan(cr, t, d):
    k = ease(t / (d * .55))
    with esc(cr, t, d, boveda, None, (50, 90, 190)):
        agujero(cr, 960, 420, 1.35, "normal", (0, 0), t, 3, False); cr.save(); cr.rectangle(-60, 420, 2040, 760); cr.clip(); 
        with en(cr, 960, lerp(420, 640, k), 1, 3.14): jones(cr, 0, 260, .9, "susto", (0, 0), t, mi=(-150, -560), md=(150, -560), sombra_=False) if k < 1 else None
        cr.restore(); cr.new_path()
        if k >= 1: jones(cr, 960, 1010, 1.05, "feliz", (0, -.4), t, **UP)
        basil(cr, 460, 1010, 1.05, "picaro", (1, 0), t, md=(190, -400), mi=(-110, -230)); [mano(cr, 1130 - 90 * i, 440 + 12 * S(t * 7 + i), 1.4, "abierta", PV, 1.3) for i in range(1)] if t > d * .6 else None
def e_recogen(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.05, y=520):
        agujero(cr, 1380, 480, 1.35, "susto", (-1, .2), t, 3, True, .6); f = (t * 1.3) % 1
        for i in range(3): q = (f + i) / 3; (lingote if i == 1 else lambda c, a, b, e, r, i=i: gema(c, a, b, e, GC[i], r, t))(cr, lerp(1280, 420, q), 560 - 150 * S(q * 3.14) + 170 * q, 1.0, t * 5 + i)
        perkins(cr, 420, 1010, 1.15, "feliz", (1, -.2), t, mi=(-120, -240), md=(180, -430)); cubo(cr, 850, 1010, .95, 1, 0, 1, t)
def e_73(cr, t, d):
    n = int(73 * clamp(t / (d * .75)))
    with cam(cr, t, d): capa(cr, boveda, None, (50, 90, 190), True, 8 * (n // 8)); jones(cr, 560, 1010, 1.1, "enfado", (S(t * 6), -.3), t, mi=(-190, -480 + 60 * S(t * 11)), md=(190, -480 - 60 * S(t * 11)), gd="puño", gi="puño"); basil(cr, 1340, 1010, 1.1, "enfado", (S(t * 5), -.3), t, mi=(-190, -480 - 60 * S(t * 11)), md=(190, -480 + 60 * S(t * 11)), gd="puño", gi="puño"); [(caja(cr, (i * 257 + 100) % 1800, -100 + (t * 900 + i * 173) % 1200, 108, 80, 8), vol(cr, (190, 204, 232), 7)) for i in range(7)]
    rotulo(cr, f"{n} CAJAS", 960, 150, 170, "golpe", -.03, t / .25)
def e_vacia(cr, t, d):
    with esc(cr, t, d, boveda, None, (50, 90, 190), blur=8): cajita(cr, 1130, 560, 1.35, ease(t / .4), "73", lambda c: [cr.rectangle(-256, -166, 512, 332), plano(cr, (40, 30, 80))] + [linea(c, p, 4, BLANCO, .7) for p in ([(-250, -160), (-90, 0)], [(-250, -60), (-100, -90)], [(-190, -160), (-160, -40)])]); a = t * 3; x, y = 1130 + 200 * C(a), 470 + 110 * S(a * 1.6); [_ala(cr, x, y, sg, t) for sg in (-1, 1)]; elipse(cr, x, y, 10, 20); plano(cr, INK); jones(cr, 420, 1060, 1.25, "triste", (1, 0), t, mi=(-190, -330), md=(190, -330))
def _ala(cr, x, y, sg, t):
    with en(cr, x, y, 1, 0, sg): cr.scale(.4 + .6 * abs(S(t * 16)), 1); suave(cr, [(4, 0), (50, -44), (70, -6), (40, 30)]); vol(cr, (230, 210, 180), 6)
def e_44(cr, t, d):
    with esc(cr, t, d, boveda, None, (50, 90, 190), blur=8): cajita(cr, 960, 560, 1.35, ease(t / .35), "44", lambda c: gemas(c, 0, 90, 420, 18, 5, .9, t, 5)); [gema(cr, 960 + (500 * C(i * .9)) * ((t * .8 + i * .13) % 1), 560 + (430 * S(i * .9)) * ((t * .8 + i * .13) % 1), .8, GC[i % 5], t * 3, t) for i in range(9)]; jones(cr, 260, 1060, 1.15, "feliz", (1, 0), t, **UP); basil(cr, 1660, 1060, 1.15, "feliz", (-1, 0), t, **UP)
    rot(cr, "44 CON PREMIO", 960, 130, 130, t, .3)
def e_botin(cr, t, d):
    with esc(cr, t, d, boveda, None, (150, 60, 140), True, 50):
        monton(cr, 1480, 1010, 620, 330, 3, 1.1, clamp(t / 1.6)); gemas(cr, 480, 960, 760, 30, 4, 1.0, t, 6); [reloj(cr, 240 + 190 * i, 860 - 30 * abs(S(t * 5 + i)), 66, (t * 3 + i * 2) % 12) for i in range(3)]; [lingote(cr, 800 + 130 * (i % 4) + 65 * (i // 4), 1000 - 56 * (i // 4), .95) for i in range(7)]; basil(cr, 960, 900, .95, "feliz", (S(t * 3), .3), t, sombra_=False, **UP)
def e_oro(cr, t, d):
    with esc(cr, t, d, boveda, None, (50, 90, 190), blur=8): cajita(cr, 960, 600, 1.35, ease(t / .5), "ORO", lambda c: [lingote(c, -170 + 113 * (i % 4) + 56 * (i // 4 % 2), 130 - 52 * (i // 4), .85) for i in range(20)]); halo(cr, 960, 600, 700, AMARILLO, .35 + .15 * S(t * 5)); jones(cr, 230, 1060, 1.15, "susto", (1, 0), t, mi=(-110, -520), md=(110, -520))
    rot(cr, "£1.600.000", 960, 160, 170, t, 1.4)
def e_ronca(cr, t, d):
    with esc(cr, t, d, calle_londres, z=1.04, z1=1.14, x=1000, y=520):
        caja(cr, 420, -80, 1160, 1300, 8); vol(cr, (200, 96, 70), 16, d=.03); caja(cr, 560, 200, 880, 660, 12); vol(cr, (255, 226, 130), 18, brillo=False); cr.save(); caja(cr, 570, 210, 860, 640, 8); cr.clip(); caja(cr, 760, 420, 480, 520, 60); vol(cr, (150, 60, 70), 13); collins(cr, 1000, 1130, 1.25, "feliz", (0, .4), t, incl=.08 + .05 * S(t * 2), gc=.25, mi=(-130, -260), md=(130, -260), sombra_=False); elipse(cr, 1068, 580, 34 + 22 * S(t * 2.4), 34 + 22 * S(t * 2.4)); plano(cr, (190, 240, 255), 6, .8); cr.restore(); cr.new_path(); caja(cr, 520, 850, 960, 50, 8); vol(cr, BLANCO, 11); prisma(cr, 700, 800, .9, .3); zzz(cr, 1200, 420, t, 1.2)
def e_periodico(cr, t, d):
    with esc(cr, t, d, cocina): collins(cr, 420, 1040, 1.2, "enfado", (1, -.1), t, md=(210, -430), gd="señala", ad=0, mi=(-84, -200)); hoja(cr, 1200, 540, 820, 780, -.04, "THE NEWS", 0, (250, 244, 226), tam=130, ct=INK)
    with en(cr, 1200, 540, 1, -.04): texto(cr, "«NO ME DORMÍ»", 0, -110, 120, "golpe", ROJO, borde=0, fondo=0); caja(cr, -340, -20, 300, 320, 4); vol(cr, (150, 170, 200), 8); [linea(cr, [(0, 10 + 50 * i), (330 - 80 * (i % 3 == 2), 10 + 50 * i)], 9, (150, 146, 170)) for i in range(6)]; cr.save(); caja(cr, -336, -16, 292, 312, 3); cr.clip(); collins(cr, -190, 700, 1.1, "enfado", (0, 0), 0, sombra_=False); cr.restore(); cr.new_path()
def e_vacio(cr, t, d):
    with esc(cr, t, d, calle_londres, z=1.02, z1=1.12): x = lerp(-100, 2000, t / d); [linea(cr, [(x + 66 * C(q + t * 6), 930 + 66 * S(q + t * 6)), (x - 66 * C(q * 1.7 + t * 6), 930 - 66 * S(q * 1.7 + t * 6))], 8, (220, 170, 90), curva=True) for q in range(9)]
    rot(cr, "NADIE", 960, 230, 220, t, .4)
def e_domingo(cr, t, d):
    with esc(cr, t, d, salon, None, (60, 150, 90)): mesa(cr, 960, 850, 1640, 260); pastillero(cr, 960, 660, 1.1, 3, ease((t - .3) / .5), t)
    rot(cr, "DOMINGO", 960, 230, 190, t, .15)
def e_cubos(cr, t, d):
    with esc(cr, t, d, calle_londres, None, True, False):
        halo(cr, 200, 200, 700, (255, 210, 130), .5); [(lambda x: (cubo(cr, x + 240, 1015, .9, 0, .1, 0, t), f(cr, x, 1000, 1.08, "feliz", (1, 0), t + i, **{**paso(t * 7 + i, 80, 40), "md": (170, -330)}, **CASCO), destello(cr, x + 260 + 60 * S(t * 3 + i), 640, 40, max(0, S(t * 5 + i)))))(lerp(-80, 460, t / d) + 500 * i) for i, f in enumerate((jones, perkins, basil))]
    reloj(cr, 960, 210, 120, 6.75)
def e_14(cr, t, d):
    with esc(cr, t, d, calle_londres, None, True, False, blur=10): halo(cr, 960, 560, 700, AMARILLO, .5); cubo(cr, 960, 1000, 1.5, 1, .02 * S(t * 8), 1, t); [(gema(cr, 960 + 560 * C(i * .8 + t * .5), 520 + 330 * S(i * .8 + t * .5), .9, GC[i % 5], t, t)) for i in range(8)]
    rot(cr, "£14 MILLONES", 1010, 130, 140, t, .15)
def e_suscribe(cr, t, d):
    with esc(cr, t, d, recibidor): caja(cr, 1130, 180, 460, 780, 12); vol(cr, (190, 90, 60), 16, d=.05); [(caja(cr, 1180, 230 + 360 * i, 360, 310, 10), vol(cr, (210, 110, 70), 9)) for i in range(2)]; elipse(cr, 1200, 590, 28, 28); vol(cr, AMARILLO, 8); candado(cr, 1360, 640, 1.5, 0); maestro(cr, 700, 1010, 1.25, "duda" if t < 2.4 else "feliz", (1, 0), t, md=(330, -390 + 10 * S(t * 30) * (t < 2.4)), ad=0, gd="agarra", mi=(-84, -200))
    if t > 2.6:
        with en(cr, 1330, 110, rebote((t - 2.6) / .3), -.03): p = t > 3.3; caja(cr, -380, -84, 760, 168, 40); vol(cr, (150, 150, 170) if p else ROJO, 13); texto(cr, "SUSCRITO" if p else "SUSCRÍBETE", 0, 0, 120, "golpe", BLANCO)
        k = ease((t - 2.9) / .4); mano(cr, lerp(1800, 1600, k), lerp(700, 210, k), -1.9, "señala", BLANCO, 1.6) if t > 2.9 else None
def cesped(cr, x, y, e=1.0):
    """La tienda de césped de Fortaleza."""
    with en(cr, x, y, e): caja(cr, -330, -470, 660, 474, 8); vol(cr, (255, 226, 140), 13, d=.04); poli(cr, [(-370, -440), (370, -440), (330, -340), (-330, -340)]); vol(cr, (50, 180, 90), 11); caja(cr, -270, -580, 540, 116, 14); vol(cr, (30, 130, 70), 11); texto(cr, "CÉSPED", 0, -522, 92, "golpe", BLANCO); caja(cr, -270, -290, 270, 220, 8); vol(cr, (130, 220, 255), 9); [(elipse(cr, -210 + 76 * i, -100, 34, 34), vol(cr, (90, 200, 80), 7), elipse(cr, -210 + 76 * i, -100, 13, 13), vol(cr, (130, 80, 50), 5)) for i in range(3)]; caja(cr, 60, -300, 190, 304, 6); vol(cr, (120, 70, 50), 10)
def e_horno(cr, t, d):
    grad(cr, 0, H, (110, 210, 255), (200, 240, 255)); cr.rectangle(-60, 560, 2040, 700); vol(cr, (150, 86, 56), 13, som=0, brillo=False, d=.02); g = np.random.default_rng(3); [(elipse(cr, g.uniform(0, 1920), g.uniform(620, 1080), 18, 12), vol(cr, (190, 124, 84), 4)) for _ in range(40)]; cr.rectangle(-60, 548, 2040, 26); vol(cr, (90, 190, 90), 8, som=0); cesped(cr, 470, 560, .95); L = 1000 * ease((t - .5) / 1.6); tubo(cr, [(470, 580), (470, 800), (470 + L * .5, 830), (470 + max(L, 40), 820)], 150, (90, 50, 50), 12); caja(cr, 1240, 90, 520, 470, 8); vol(cr, (190, 196, 230), 13, d=.04); poli(cr, [(1200, 110), (1500, -20), (1800, 110)]); vol(cr, (150, 156, 200), 12); texto(cr, "BANCO", 1500, 170, 110, "golpe"); [(caja(cr, 1290 + 130 * i, 240, 60, 320, 6), vol(cr, BLANCO, 9)) for i in range(4)]
    maestro(cr, 470 + max(0, L - 60), 890, .28, "picaro", (1, 0), t, md=(190, -360), sombra_=False) if t > .7 else None; saco(cr, 860, 560, .6)
def e_callar(cr, t, d):
    q = d * .62; k = ease((t - q) / .5)
    with esc(cr, t, d, pub): fila(cr, BANDA, 330, 420, 1010, 1.1, "feliz" if t < q else "susto", (S(t * 3), 0), t, mi=(-150, -420 + 30 * S(t * 9)), md=(150, -420 - 30 * S(t * 9)))
    if t < q: [bocadillo(cr, s, x, y, 80, (t - .2 - .4 * i) / .3, (30, 130)) for i, (s, x, y) in enumerate((("BLA", 330, 170), ("BLA BLA", 760, 130), ("¡BLA!", 1190, 190), ("BLA BLA", 1590, 140)))]
    else:
        for i in range(4): x = 336 + 420 * i; y = 1010 - 1.1 * 448; linea(cr, [(x - 60, y), (x - 60 + 120 * k, y)], 34); linea(cr, [(x - 60, y), (x - 60 + 120 * k, y)], 18, METAL); [linea(cr, [(x - 52 + 15 * j, y - 12), (x - 52 + 15 * j, y + 12)], 5) for j in range(int(8 * k))]; caja(cr, x - 60 + 120 * k - 12, y - 6, 24, 44, 6); vol(cr, AMARILLO, 6)
        rot(cr, "CALLARSE", 960, 120, 160, t, q + .1)
# ---------- 6 · martes ----------
def g_martes(cr, t, d):
    with esc(cr, t, d, salon, None, (60, 80, 180)): mesa(cr, 960, 850, 1640, 260); pastillero(cr, 960, 660, 1.1, 4 if t < .5 else 5, ease(t / .45) if t < .5 else ease((t - .7) / .5), t)
    rot(cr, "MARTES", 960, 230, 190, t, .7)
def g_vuelven(cr, t, d):
    with esc(cr, t, d, sotano, None, (110, 100, 170)): [(f(cr, lerp(250, 660, t / d) + 480 * i, 1000, 1.12, "feliz", (1, 0), t + i, **{**paso(t * 6 + i, 70, 36), "md": (190, -430)}, piel=((255, 150, 120), (190, 110, 80))[i]), caja(cr, lerp(250, 660, t / d) + 480 * i + 180, 480, 76, 100, 12), vol(cr, BLANCO, 8)) for i, f in enumerate((guar1, guar2))]; maleta(cr, lerp(60, 470, t / d), 1010, .6, 0, (60, 170, 230))
    rot(cr, "QUÉ PUENTE", 960, 150, 130, t, .3)
def g_conocen(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.04, z1=1.14, y=520): agujero(cr, 960, 470, 1.6, "feliz" if t > .7 else "duda", (S(t), 0), t); guar1(cr, 280, 1020, 1.1, "panico", (1, -.2), t, piel=(255, 150, 120), **UP); guar2(cr, 1640, 1020, 1.1, "panico", (-1, -.2), t, piel=(190, 110, 80), **UP); gotas(cr, 280, 270, t, 4, 1.2); gotas(cr, 1640, 270, t, 4, 1.2)
    bocadillo(cr, "BUENOS DÍAS", 960, 130, 110, (t - .8) / .3, (0, 150))
def g_poli(cr, t, d):
    with esc(cr, t, d, comisaria): poli_(cr, 960, 1040, 1.3, "triste", (S(t * 2), .8), t, mi=(-60, -300), md=(170, -330), gd="agarra", gc=.1); hoja(cr, 1330, 640, 330, 400, .2 + .04 * S(t * 4), "NO IR", 3, tam=110); gotas(cr, 960, 210, t, 3, 1.4)
def g_huella(cr, t, d):
    with esc(cr, t, d, boveda, None, (50, 90, 190), True, 60): poli2(cr, 520, 1010, 1.2, "duda", (1, .3), t, md=(300 + 40 * S(t * 2), -400), gd="agarra", ad=0, mi=(-84, -200), incl=.1); x = 1040 + 110 * S(t * 2); y = 540; linea(cr, [(x - 100, y + 90), (x - 230, y + 160)], 44); linea(cr, [(x - 100, y + 90), (x - 230, y + 160)], 26, MADERA); elipse(cr, x, y, 150, 150); col(cr, (200, 245, 255), .55); cr.fill_preserve(); col(cr, INK); cr.set_line_width(38); cr.stroke_preserve(); col(cr, AMARILLO); cr.set_line_width(20); cr.stroke(); texto(cr, "?", x, y, 200, "golpe")
    rot(cr, "0 HUELLAS", 1420, 220, 140, t, .5)
def g_video(cr, t, d):
    def nieve_(c): g = np.random.default_rng(int(t * 20)); c.rectangle(560, 150, 800, 560); plano(c, (120, 120, 150)); [(c.rectangle(g.uniform(560, 1360), g.uniform(150, 710), 46, 10), plano(c, BLANCO if g.random() > .5 else (40, 36, 70))) for _ in range(260)]
    with esc(cr, t, d, comisaria): tele(cr, 960, 430, 780, 540, nieve_); texto(cr, "SIN VÍDEO", 960, 430, 170, "golpe", ROJO); poli_(cr, 250, 1010, 1.1, "enfado", (1, 0), t, md=(180, -430 + 40 * abs(S(t * 9))), gd="puño", mi=(-84, -200)); telefono(cr, 1560, 620, 2.2, .1); aspa(cr, 1560, 600, 130, (t - .9) / .3)
def g_impecable(cr, t, d):
    with esc(cr, t, d, museo, None, (40, 60, 150)): maestro(cr, 960, 1040, 1.12, "feliz", (0, 0), t, mi=(-150, -400 + 26 * abs(S(t * 12))), md=(150, -400 + 26 * abs(S(t * 12)))); [(poli(cr, [(x + 60 * C(i * TAU / 10 - 1.57) * (1 if i % 2 == 0 else .45), 460 + 60 * S(i * TAU / 10 - 1.57) * (1 if i % 2 == 0 else .45)) for i in range(10)]), vol(cr, AMARILLO, 9)) for j, x in enumerate((250, 420, 590, 1330, 1500)) if t > .15 * j]
    rot(cr, "IMPECABLE", 960, 130, 140, t, .8)
def g_rueda(cr, t, d):
    k = ease(t / 1.6); x = lerp(-300, 1220, k)
    with esc(cr, t, d, museo, None, (40, 60, 150)):
        maestro(cr, 420, 1010, 1.15, "feliz" if t < .5 else "susto", (1, .2), t, mi=(-84, -200), md=(150, -430))
        elipse(cr, x, 700, 270, 270); vol(cr, (52, 44, 72), 18)
        with en(cr, x, 700, 1, k * 6): elipse(cr, 0, 0, 150, 150); vol(cr, METAL, 13); [linea(cr, [(-120 * C(q), -120 * S(q)), (120 * C(q), 120 * S(q))], 14) for q in (0, 1.05, 2.1)]; elipse(cr, 0, 0, 40, 40); vol(cr, BLANCO, 9)
        if t > 1.3: ojos(cr, x, 640, 40, "picaro", (-1, 0), t, METAL)
# ---------- 7 · el coche blanco ----------
def h_tele(cr, t, d):
    with esc(cr, t, d, comisaria, None, (60, 60, 130), z=1.02, z1=1.1):
        [tele(cr, 330 + 420 * i, 200 + 300 * j, 350, 230, lambda c, i=i, j=j: calleja(c, 330 + 420 * i, 200 + 300 * j, .5)) for i in range(4) for j in range(2)]
        for f, x, e in ((poli_, 560, "agotado"), (jefa, 960, "normal"), (poli2, 1360, "agotado")): caja(cr, x - 180, 780, 360, 400, 50); vol(cr, (150, 60, 80), 12); f(cr, x, 1270, 1.05, e, (S(t * 1.4 + x), -.5), t + x, sombra_=False, mi=(-100, -250), md=(110, -330 - 60 * abs(S(t * 3 + x))))
        poli(cr, [(860, 930), (1060, 930), (1030, 1100), (890, 1100)]); vol(cr, ROJO, 10); [(elipse(cr, 880 + 40 * i, 920 - 16 * (i % 2), 28, 24), vol(cr, (255, 246, 200), 6)) for i in range(5)]
    rot(cr, "150 CÁMARAS", 960, 110, 130, t, 1.8)
def h_noche(cr, t, d):
    with cam(cr, t, d, 1.02, 1.08): capa(cr, calle_londres); elipse(cr, lerp(200, 700, t / d), 960, 70, 26); plano(cr, INK, 0, .3); q = lerp(200, 700, t / d); suave(cr, [(q - 90, 930), (q - 60, 880), (q + 50, 880), (q + 80, 930), (q, 950)]); vol(cr, (80, 70, 110), 8); elipse(cr, q + 90, 870, 38, 34); vol(cr, (80, 70, 110), 8); [poli(cr, [(q + 90 + s * 30, 850), (q + 90 + s * 26, 806), (q + 90 + s * 4, 838)]) or vol(cr, (80, 70, 110), 6) for s in (-1, 1)]; linea(cr, [(q - 90, 910), (q - 160, 850 + 20 * S(t * 7)), (q - 150, 790)], 16, (60, 50, 90), curva=True)
    rec(cr, t)
def h_coche(cr, t, d):
    with cam(cr, t, d, 1.04, 1.12): capa(cr, calle_londres); x = lerp(-500, 1000, ease(t / 1.3)); merce(cr, x, 970, 2.1, min(t, 1.3)); poli(cr, [(x + 460, 800), (x + 1400, 700), (x + 1400, 1040)]); col(cr, (255, 246, 170), .4); cr.fill()
    rec(cr, t)
    if t > 1.4: k = rebote((t - 1.4) / .3); caja(cr, 960 - 530 * k, 700 - 270 * k, 1060 * k, 560 * k, 10); col(cr, ROJO); cr.set_line_width(18); cr.stroke()
def h_suyo(cr, t, d):
    with esc(cr, t, d, calle_londres):
        def dentro(c): c.save(); poli(c, [(8, -122), (8, -188), (56, -188), (106, -122)]); c.clip(); collins(c, 46, 16, .34, "feliz", (.4, 0), t, sombra_=False); c.restore(); c.new_path()
        merce(cr, 1160 + 6 * S(t * 20), 980, 2.5, 0, False, dentro); maestro(cr, 330, 1010, 1.15, "enfado", (1, 0), t, mi=(-110, -540), md=(110, -540), gc=.12 * S(t * 9))
    bocadillo(cr, "¡HOLA!", 1560, 330, 120, (t - 1.2) / .3, (-190, 170))
def h_matri(cr, t, d):
    with esc(cr, t, d, calle_londres): camaravig(cr, 420, 420, 2.0, .35 + .1 * S(t * 2), True, t); poli(cr, [(600, 480), (1420, 760), (1300, 1000)]); col(cr, (120, 255, 170), .3); cr.fill(); merce(cr, 1230, 980, 1.7, 0)
    with en(cr, 1240, 370, rebote((t - .8) / .3) if t > .8 else .01, -.03): caja(cr, -330, -100, 660, 200, 20); vol(cr, (255, 226, 60), 14); texto(cr, "ESA M1SMA", 0, 4, 140, "golpe", INK, borde=0, fondo=0)
PARADAS = ((640, 330), (930, 640), (1240, 420), (1480, 760))
def plano_londres(cr):
    cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (250, 236, 200)); g = np.random.default_rng(12); [(caja(cr, 40 + 190 * i, 30 + 170 * j, 160, 140, 12), vol(cr, ((240, 200, 150), (200, 220, 170), (230, 180, 170), (190, 210, 230))[int(g.integers(4))], 6, d=.04)) for i in range(-1, 11) for j in range(-1, 7)]
    suave(cr, [(-60, 900), (400, 850), (760, 960), (1100, 880), (1500, 960), (1990, 880), (1990, 1010), (1500, 1080), (1100, 1000), (760, 1080), (400, 970), (-60, 1020)]); vol(cr, (70, 170, 240), 10, som=.1)
def h_mapa(cr, t, d):
    with cam(cr, t, d, 1.0, 1.12, 930, 640):
        capa(cr, plano_londres); p = [(160, 760), *PARADAS, (930, 640)]; k = clamp(t / (d * .7)) * (len(p) - 1); i = min(int(k), len(p) - 2); f = k - i; q = p[:i + 1] + [(lerp(p[i][0], p[i + 1][0], f), lerp(p[i][1], p[i + 1][1], f))]; linea(cr, q, 24, INK); linea(cr, q, 12, ROJO); merce(cr, q[-1][0], q[-1][1] + 40, .62, t)
        [G.pin(cr, x, y, t - .7 * j - .4, 1.2, AMARILLO) for j, (x, y) in enumerate(PARADAS)]
    rot(cr, "HATTON GARDEN", 930, 130, 120, t, d * .5); rot(cr, "OTRA VEZ", 1560, 260, 120, t, d * .75, .05)
def h_recibo(cr, t, d):
    with esc(cr, t, d, ferreteria, blur=6): poli2(cr, 420, 1040, 1.2, "susto" if t > 1.2 else "duda", (1, 0), t, md=(230, -430), gd="agarra", ad=0, mi=(-84, -200)); hoja(cr, 1180, 560, 640, 820, -.03, "RECIBO", 5, (255, 250, 230), tam=110)
    with en(cr, 1180, 560, 1, -.03): caja(cr, -290, -130, 580, 190, 10); vol(cr, (255, 240, 130), 6, som=0); texto(cr, "V. JONES", 0, -34, 160, "golpe", (60, 40, 140), borde=0, fondo=0)
    flecha(cr, 1780, 240, 1500, 480, .25, 56, AMARILLO, ease((t - .8) / .4))
def h_analog(cr, t, d):
    with esc(cr, t, d, laboratorio, None, (30, 60, 130)):
        for i in range(9): x = 1000 + 100 * i; [texto(cr, str((i * 7 + int(t * 6) + j * 3) % 2), x, (j * 120 + t * 160 + i * 60) % 1000, 70, "golpe", (120, 255, 170), borde=0, fondo=0) for j in range(8)]
        fila(cr, (reader, perkins, collins), 230, 280, 1010, 1.0, ("duda", "susto", "duda"), (1, -.2), t, mi=(-110, -230), md=(120, -400))
        caja(cr, 1130, 330, 560, 420, 26); vol(cr, (60, 56, 100), 15); caja(cr, 1170, 370, 480, 340, 12); vol(cr, (30, 200, 160), 10); camaravig(cr, 1440, 560, 1.7, .3 * S(t * 2), True, t, -1)
    rot(cr, "ANALÓGICOS", 440, 160, 130, t, d * .45); rot(cr, "DIGITAL", 1410, 200, 150, t, d * .68, .03)
def h_jefe(cr, t, d):
    with esc(cr, t, d, oficina, None, (60, 120, 190)): quien(gorro="policia", ropa=(50, 60, 120), cg=(40, 50, 100), pelo=(230, 230, 240), bigote=True)(cr, 960, 1060, 1.35, "habla", (0, 0), t, mi=(-150, -330), md=(160, -420 + 16 * S(t * 7)), gd="señala", ad=-1.3); [micro(cr, x, 900, .7, r, t) for x, r in ((560, .35), (1380, -.35))]
# ---------- 8 · el pódcast ----------
def i_ya(cr, t, d):
    with esc(cr, t, d, pub): fila(cr, (perkins, collins), 1180, 420, 1010, 1.1, "feliz", (0, 0), t, mi=(-120, -230), md=(140, -400)); poli_(cr, 420, 1010, 1.2, "enfado" if t < d * .5 else "duda", (1, 0), t, md=(300, -420), ad=0, gd="agarra", mi=(-84, -200)); [(elipse(cr, 760 + 90 * i, 540 + 20 * S(t * 6), 44, 44), col(cr, INK), cr.set_line_width(26), cr.stroke_preserve(), col(cr, METAL), cr.set_line_width(12), cr.stroke()) for i in range(2)]
    rot(cr, "¿Y LAS JOYAS?", 960, 150, 130, t, d * .5)
def i_cruel(cr, t, d):
    with esc(cr, t, d, comisaria, None, (70, 40, 130)): poli2(cr, 520, 1010, 1.2, "picaro", (1, 0), t, mi=(-84, -200), md=(230, -400), gd="agarra"); caja(cr, 950, 700, 740, 60, 12); vol(cr, MADERA, 11); mostrador(cr, 1320, 790, 900, (90, 70, 170)); caja(cr, 1010, 440, 620, 330, 30); vol(cr, (60, 56, 100), 14); [(elipse(cr, 1170 + 300 * i, 590, 96, 96), vol(cr, (230, 230, 244), 10), [linea(cr, [(1170 + 300 * i, 590), (1170 + 300 * i + 80 * C(t * 3 + q), 590 + 80 * S(t * 3 + q))], 10) for q in (0, 2.1, 4.2)]) for i in range(2)]
    rot(cr, "HABLAD, HABLAD", 1300, 220, 120, t, .6)
def i_mic1(cr, t, d):
    k = ease(t / .7)
    with esc(cr, t, d, calle_londres): merce(cr, 1080, 980, 2.5, 0); poli_(cr, lerp(200, 420, k), 1040, 1.0, "picaro", (1, .2), t, incl=.3, md=(330, -300), gd="agarra", ad=0, mi=(-110, -230)); halo(cr, 1080, 590, 200, AMARILLO, .6); micro(cr, 1080, lerp(100, 560, rebote(t / .5)), .8, .1 * S(t * 5), t, "picaro", (S(t * 2), 0))
    if t > d * .5:
        with en(cr, 1600, 330, rebote((t - d * .5) / .3)): elipse(cr, 0, 0, 300, 260); vol(cr, (255, 240, 190), 14); auto(cr, 0, 120, 1.05, (70, 130, 220), 0); micro(cr, 0, -150, .5, .1 * S(t * 5 + 1), t, "feliz")
def _coche_int(cr):
    grad(cr, 0, H, (70, 60, 120), (110, 90, 160)); caja(cr, 120, 60, 1680, 480, 60); vol(cr, (120, 200, 250), 20, brillo=False); [(caja(cr, 180 + 260 * i, 220 + 40 * (i % 2), 200, 310, 4), vol(cr, ((220, 130, 90), (200, 90, 90), (240, 190, 110))[i % 3], 6)) for i in range(6)]; caja(cr, 860, 40, 260, 90, 20); vol(cr, (50, 44, 80), 11)
    caja(cr, -60, 830, 2040, 400, 40); vol(cr, (60, 50, 90), 14)
def en_coche(cr, t, d, ex1, ex2, m1=None, m2=None):
    with cam(cr, t, d, 1.03, 1.08): capa(cr, _coche_int); b = 5 * abs(S(t * 8)); [(caja(cr, x - 210, 480, 420, 600, 60), vol(cr, (150, 60, 70), 13)) for x in (560, 1360)]; perkins(cr, 560, 1180 + b, 1.25, ex1, (.8, 0), t, sombra_=False, **(m1 or dict(mi=(-120, -300), md=(170, -430)))); collins(cr, 1360, 1180 + b, 1.25, ex2, (-.8, 0), t, sombra_=False, **(m2 or dict(mi=(-150, -330), md=(150, -330)))); caja(cr, -60, 910, 2040, 300, 40); vol(cr, (60, 50, 90), 14); micro(cr, 960, 850, .7, .06 * S(t * 4), t, "picaro", (S(t * 2), -.4))
def i_mayor(cr, t, d):
    en_coche(cr, t, d, "habla", "feliz", dict(mi=(-200, -480), md=(200, -480 + 20 * S(t * 8)))); bocadillo(cr, "¡EL MÁS GRANDE!", 700, 150, 120, (t - .3) / .3, (-90, 160))
def i_bang(cr, t, d):
    q = d * .62; en_coche(cr, t, d, "habla" if t < q else "grito", "duda" if t < q else "susto", dict(mi=(-150, -330), md=(190, -420)) if t < q else UP, None if t < q else dict(mi=(-110, -520), md=(110, -520)))
    if t < q: [texto(cr, "♪", 760 + 90 * i, 300 - 40 * i - 26 * S(t * 7 + i), 110, "DejaVu Sans", BLANCO, borde=16, fondo=0) for i in range(3)]
    else: k = rebote((t - q) / .2); poli(cr, [(960 + (430 if i % 2 == 0 else 280) * k * C(i * TAU / 24), 250 + (230 if i % 2 == 0 else 150) * k * S(i * TAU / 24)) for i in range(24)]); vol(cr, AMARILLO, 14); texto(cr, "¡BANG!", 960, 250, 190 * k + 1, "golpe", ROJO)
def i_durmio(cr, t, d):
    en_coche(cr, t, d, "picaro", "enfado", dict(mi=(-120, -300), md=(270, -430), gd="señala", ad=0), dict(mi=(-84, -250), md=(84, -250))); zzz(cr, 860, 330, t, 1.3)
def i_oculta(cr, t, d):
    with esc(cr, t, d, pub): fila(cr, (perkins, collins), 1130, 420, 1000, 1.05, "habla", (.2, 0), t, mi=(-130, -400), md=(130, -400)); mostrador(cr, 1350, 820, 940); poli_(cr, 420, 1020, 1.2, "picaro", (1, 0), t, gorro="gorra", cg=(120, 90, 70), ropa=(120, 150, 90), bigote=True, mi=(-84, -200), md=(130, -300)); caja(cr, 250, 640, 340, 250, 8); vol(cr, (244, 240, 226), 10); texto(cr, "THE NEWS", 420, 684, 60, "golpe", INK, borde=0, fondo=0); elipse(cr, 420, 780, 50, 50); vol(cr, (60, 56, 90), 9); elipse(cr, 420, 780, 28, 28); vol(cr, (130, 220, 255), 6); (elipse(cr, 555, 670, 12, 12), plano(cr, ROJO)) if S(t * 8) > 0 else None
def _labios(cr, x, i, t):
    """Primerísimo plano de una boca que habla; i = 1 lleva bigote."""
    p = ((250, 196, 160), PV)[i]; cr.rectangle(x - 330, 180, 660, 600); vol(cr, p, 0, brillo=False); elipse(cr, x, 250, 110, 84); vol(cr, mez(p, (255, 90, 80), .35), 14); [(elipse(cr, x + sg * 270, 380, 70, 40), plano(cr, (255, 90, 110), 0, .4)) for sg in (-1, 1)]
    k = 46 + 74 * abs(S(t * 9 + i)); elipse(cr, x, 560, 190, k + 26); vol(cr, (226, 110, 110), 13); elipse(cr, x, 560, 156, k); vol(cr, (120, 16, 40), 9, brillo=False); cr.save(); elipse(cr, x, 560, 150, k - 4); cr.clip(); caja(cr, x - 120, 560 - k - 20, 240, 58, 14); plano(cr, BLANCO, 6); elipse(cr, x, 560 + k, 96, 44); plano(cr, ROSA, 6); cr.restore(); cr.new_path()
    if i: suave(cr, [(x, 380), (x + 150, 370), (x + 270, 470), (x + 110, 450), (x, 426), (x - 110, 450), (x - 270, 470), (x - 150, 370)]); vol(cr, CANA, 12)
def i_labios(cr, t, d):
    grad(cr, 0, H, (50, 30, 110), (110, 50, 150)); [tele(cr, x, 470, 640, 560, lambda c, x=x, i=i: _labios(c, x, i, t)) for i, x in enumerate((500, 1420))]
    texto(cr, ("BLA BLA...", "LA PARED...", "SE CAYÓ")[min(2, int(t / d * 3))], 960, 880, 130, "golpe", BLANCO)
def i_bum(cr, t, d):
    q = d * .7
    with esc(cr, t, d, pub, z=1.04, z1=1.12): perkins(cr, 960, 1040, 1.1, "habla" if t < q else "grito", (0, 0), t, mi=(-110 - 130 * ease((t - q) / .15), -430), md=(110 + 130 * ease((t - q) / .15), -430), gi="puño" if t < q else "abierta", gd="puño" if t < q else "abierta"); collins(cr, 320, 1010, 1.05, "feliz", (1, 0), t, mi=(-120, -230), md=(150, -400)); jones(cr, 1600, 1010, 1.05, "feliz", (-1, 0), t, mi=(-150, -400), md=(120, -230))
    if t > q: rot(cr, "¡BUM!", 960, 150, 180, t, q)
def i_podcast(cr, t, d):
    with esc(cr, t, d, salon, None, (100, 40, 130)): [(f(cr, x, 1060, 1.12, "habla" if S(t * 5 + x) > 0 else "feliz", (0, 0), t + x, mi=(-150, -330), md=(150, -330)), cr.new_path(), cr.arc(x, 1060 - 1.12 * 530, 128, TAU / 2, 0), col(cr, INK), cr.set_line_width(30), cr.stroke(), [(caja(cr, x + sg * 124 - 26, 440, 52, 84, 20), vol(cr, ROJO, 9)) for sg in (-1, 1)]) for f, x in ((perkins, 420), (collins, 960), (jones, 1500))]; mostrador(cr, 960, 860, 1700, (80, 50, 140)); [micro(cr, x + 150, 700, .7, -.2, t) for x in (420, 960, 1500)]; caja(cr, 660, 60, 600, 190, 26); vol(cr, (240, 50, 60) if S(t * 6) > -.2 else (150, 40, 60), 14); texto(cr, "EN EL AIRE", 960, 156, 120, "golpe", BLANCO)
# ---------- 9 · el cementerio ----------
def j_bolsas(cr, t, d):
    with esc(cr, t, d, calle_londres, None, False, False):
        auto(cr, 340, 980, 1.6, (50, 44, 70), 0); caja(cr, 290, 590, 110, 44, 10); vol(cr, AMARILLO, 8); texto(cr, "TAXI", 345, 613, 36, "golpe", INK, borde=0, fondo=0); merce(cr, 1560, 980, 1.6, 0); perkins(cr, 760, 1010, 1.0, "picaro", (1, 0), t, mi=(-130, -330), md=(190, -360)); collins(cr, 1170, 1010, 1.0, "feliz", (-1, 0), t, mi=(-190, -360), md=(130, -330))
        for i in range(3):
            f = clamp((t - d * .3 - .85 * i) / .9)
            if 0 < f < 1:
                x, y = lerp(560, 1420, f), 760 - 330 * S(f * 3.14)
                with en(cr, x, y, .9, .3 * S(t * 5)): caja(cr, -110, -60, 220, 120, 36); vol(cr, ((230, 60, 60), (60, 140, 230), (60, 180, 110))[i], 11); cr.new_sub_path(); cr.arc(0, -60, 50, TAU / 2, 0); col(cr, INK); cr.set_line_width(16); cr.stroke(); destello(cr, 60, -50, 30, S(t * 8))
    rot(cr, "19 DE MAYO", 960, 150, 140, t, .2)
def j_casa(cr, t, d):
    with esc(cr, t, d, recibidor): caja(cr, 1200, 170, 440, 790, 12); vol(cr, (60, 130, 200), 16); elipse(cr, 1260, 590, 26, 26); vol(cr, AMARILLO, 8); [(f(cr, lerp(-60, 420, t / d) + 400 * i, 1010, 1.1, "picaro", (1, 0), t + i, **{**paso(t * 6 + i, 70, 36), "md": (150, -260)}), bolsa(cr, lerp(-60, 420, t / d) + 400 * i + 170, 1010, .62, .08 * S(t * 6), t, None, (0, 0), ((230, 60, 60), (60, 140, 230))[i])) for i, f in enumerate((perkins, jones))]
def j_horno(cr, t, d):
    with esc(cr, t, d, comedor): perkins(cr, 330, 1000, 1.05, "feliz", (1, 0), t, mi=(-120, -230), md=(200, -400)); jones(cr, 1620, 1000, 1.05, "susto", (-1, 0), t, mi=(-120, -520), md=(110, -230)); mesa(cr, 960, 860, 1160, 230); halo(cr, 960, 640, 460, NARANJA, .5 + .2 * S(t * 9)); caja(cr, 700, 430, 520, 410, 30); vol(cr, (210, 90, 70), 15); caja(cr, 760, 500, 400, 230, 26); vol(cr, (70, 24, 40), 11, brillo=False); [(suave(cr, [(800 + 80 * i, 725), (790 + 80 * i, 660), (820 + 80 * i, 590 + 26 * S(t * 11 + i)), (850 + 80 * i, 660), (846 + 80 * i, 725)]), vol(cr, (NARANJA, AMARILLO)[i % 2], 7)) for i in range(5)]; lingote(cr, 960, 690, 1.0); [(elipse(cr, 780 + 90 * i, 788, 22, 22), vol(cr, METAL, 7)) for i in range(3)]
    rot(cr, "FUNDIR ORO", 960, 230, 150, t, .6)
def j_redada(cr, t, d):
    q = d * .55
    if t < q:
        grad(cr, 0, H, (30, 20, 90), (90, 40, 150))
        for i in range(12):
            x, y = 250 + 475 * (i % 4), 190 + 330 * (i // 4); k = clamp((t - .5) / .15); caja(cr, x - 200, y - 150, 400, 300, 14); vol(cr, ((255, 170, 90), (110, 210, 200), (250, 140, 170), (160, 190, 255))[(i * 3 + i // 4) % 4], 10); caja(cr, x + 40, y - 120, 130, 262, 6); vol(cr, (30, 22, 60), 7, brillo=False)
            if k > 0: cr.save(); caja(cr, x - 194, y - 144, 388, 288, 12); cr.clip(); (poli_ if i % 2 else poli2)(cr, x + 90 - 40 * k, y + 170, .42, "grito", (-1, 0), t + i, mi=(-160, -400), md=(110, -300), sombra_=False); (perkins, collins, jones, wood)[i % 4](cr, x - 110, y + 180, .4, "panico", (1, 0), t + i, **UP, sombra_=False); cr.restore(); cr.new_path()
        rot(cr, "12 CASAS", 960, 520, 220, t, .7)
    else:
        q = t - q; capa(cr, calle_londres, None, False); [patrulla(cr, lerp(-600, 2300, clamp(q / 1.5 - .16 * i)), 960 + 24 * i, 1.4, t + i) for i in range(3)]; poli_(cr, 960, 1060, 1.25, "feliz", (0, 0), t, mi=(-84, -200), md=(150, -430), ad=-1.4); hoja(cr, 1330, 560, 360, 420, .08, "SÍ IR", 2, tam=130, ct=(40, 160, 80))
def j_carta(cr, t, d):
    with esc(cr, t, d, celda): jones(cr, 560, 1040, 1.25, "triste" if S(t * 1.3) > -.7 else "picaro", (.8, .4), t, md=(290 + 14 * S(t * 16), -330), gd="agarra", ad=.5, mi=(-110, -300)); mesa(cr, 1130, 800, 980, 260); hoja(cr, 1180, 640, 520, 330, -.04, "PERDÓN", 0, tam=100); [linea(cr, [(980, 640 + 50 * i), (980 + 380 * clamp((t - .6 - .5 * i) / .5), 630 + 50 * i)], 9, (70, 60, 140)) for i in range(3) if t > .6 + .5 * i]; elipse(cr, 560, 1040 - 1.25 * 660, 100, 24); col(cr, AMARILLO); cr.set_line_width(16); cr.stroke()
def j_devolver(cr, t, d):
    with esc(cr, t, d, celda, blur=8): jones(cr, 420, 1060, 1.2, "feliz", (1, -.3), t, mi=(-60, -330), md=(60, -330)); [(elipse(cr, x, y, r, r * .8), vol(cr, BLANCO, 8)) for x, y, r in ((640, 420, 26), (740, 400, 40))]; suave(cr, [(800, 620), (780, 300), (1000, 130), (1450, 110), (1780, 240), (1820, 560), (1600, 800), (1050, 800)]); vol(cr, BLANCO, 13, som=.08); lapida(cr, 1300, 690, 1.5, "R.I.P."); bolsa(cr, 1590, 710, .55, .1, t); gemas(cr, 1590, 500, 110, 4, 2, .6, t)
def j_escolta(cr, t, d):
    with esc(cr, t, d, cementerio):
        [f(cr, lerp(150, 520, t / d) + 330 * i, 1000, 1.08, e, (.8, 0), t + i, **{**paso(t * 5 + i, 60, 30), **k}) for i, (f, e, k) in enumerate(((poli_, "normal", {}), (jones, "triste", dict(mi=(40, -260), md=(80, -260))), (poli2, "normal", {})))]; lapida(cr, 1560, 960, 1.2)
def j_tumba(cr, t, d):
    k = ease((t - 1.0) / .6)
    with esc(cr, t, d, cementerio): lapida(cr, 1130, 860, 1.6); elipse(cr, 1130, 930, 330, 60); vol(cr, (110, 70, 56), 11, brillo=False); [(suave(cr, [(1440, 960), (1500, 860), (1600, 830), (1700, 960)]), vol(cr, (140, 90, 64), 10))]; bolsa(cr, 1130, lerp(1180, 940, k), .8, .05 * S(t * 4), t, None, (0, 0), (60, 140, 230)) if k > 0 else None; gemas(cr, 1130, lerp(1000, 630, k), 170, 6, 3, .7, t, 2) if k > .6 else None; jones(cr, 480, 1010, 1.15, "feliz", (1, .2), t, md=(260, -330), gd="señala", ad=.2, mi=(-84, -200))
def j_yaestuvo(cr, t, d):
    with esc(cr, t, d, cementerio): lapida(cr, 960, 850, 1.3); poli_(cr, 560, 1000, 1.15, "picaro", (1, 0), t, mi=(-84, -200), md=(150, -340)); [(linea(cr, [(760, 1000), (720, 560)], w, c)) for w, c in ((32, INK), (16, MADERA))]; poli(cr, [(720, 980), (800, 980), (790, 1070), (760, 1090), (730, 1070)]); vol(cr, METAL, 9); jones(cr, 1450, 1000, 1.15, "susto", (-1, 0), t, mi=(-110, -520), md=(110, -520)); gotas(cr, 1450, 240, t, 4, 1.3)
    bocadillo(cr, "YA ESTUVIMOS", 640, 180, 100, (t - .5) / .3, (-50, 150))
def j_dos(cr, t, d):
    with esc(cr, t, d, cementerio): lapida(cr, 700, 800, 1.9, "ABUELO"); [(bolsa(cr, x, lerp(1300, 990, rebote((t - .5 - .3 * i) / .4) if t > .5 + .3 * i else 0), 1.25, .04 * S(t * 4 + i), t, "chulo", (0, 0), c), gemas(cr, x, 560, 190, 7, 3 + i, .8, t + i, 2) if t > .95 + .3 * i else None) for i, (x, c) in enumerate(((1060, (230, 60, 60)), (1520, (60, 180, 110))))]
    rot(cr, "MÁS GRANDES", 1290, 160, 140, t, 1.6)
def j_palabra(cr, t, d):
    q = d * .5
    with esc(cr, t, d, juzgado): jones(cr, 560, 1010, 1.2, "triste" if t < q else "picaro", (S(t * 3), -.6), t, mi=(-120, -230), md=(110, -440 if t < q else -230)); quien(peinado="moño", pelo=(60, 40, 50), gafas=True, ropa=(50, 44, 80), falda=(50, 44, 80), pant=PIEL)(cr, 1450, 1010, 1.15, "enfado", (-1, 0), t, mi=(-280, -430 + 10 * S(t * 14)), gi="señala", ai=TAU / 2, md=(84, -200)); [bolsa(cr, 860 + 190 * i, 1010, .75, 0, t, "duda", (S(t), 0), c) for i, c in enumerate(((230, 60, 60), (60, 180, 110)))]
    bocadillo(cr, "¿ESAS? UF...", 660, 180, 100, (t - .4) / .3 if t < q else 0, (-60, 150)); rot(cr, "PARA LUEGO", 960, 170, 150, t, q)
# ---------- 10 · los otros jubilados ----------
def k_apaga(cr, t, d):
    with esc(cr, t, d, boveda, None, (50, 60, 120), True, 60): maestro(cr, 960, 1010, 1.15, "triste", (0, .7), t, mi=(-120, -230), md=(120, -230))
    oscuro(cr, .8 * ease(t / .8), 960, 620, 720)
def k_joyeros(cr, t, d):
    with esc(cr, t, d, boveda, None, (60, 70, 130), True, 60, z=1.02): joyero(cr, 560, 1010, 1.1, "triste", (.6, .6), t, mi=(-110, -230), md=(150, -300)); joyera(cr, 960, 1010, 1.05, "triste", (0, .6), t, mi=(-60, -330), md=(60, -330)); quien(peinado="calvo", barba=True, pelo=(120, 110, 120), ropa=(110, 100, 80))(cr, 1360, 1010, 1.1, "triste", (-.6, .6), t, mi=(-110, -520), md=(110, -230))
    if t > d * .55: cartel(cr, 960, 190, "SIN SEGURO", 110, ease((t - d * .55) / .5), 0, (226, 226, 240), (90, 80, 130))
def k_uno(cr, t, d):
    with esc(cr, t, d, boveda, None, (60, 70, 130), blur=8, z=1.02): cajita(cr, 1180, 580, 1.3, 1, "30", lambda c: [c.rectangle(-256, -166, 512, 332), plano(c, (40, 34, 76))]); joyero(cr, 480, 1060, 1.25, "triste", (.8, .3), t, mi=(-120, -240), md=(200, -380))
    for i, (x, f) in enumerate(((1040, lambda c: fajo_(c, 0, 0, 0, 1.4)), (1190, lambda c: lingote(c, 0, 0, 1.2)), (1340, lambda c: gema(c, 0, 0, 1.1, GC[0])))): k = clamp((t - d * .45 - .55 * i) / .7); cr.push_group(); cr.save(); cr.translate(x, 640 - 200 * k); f(cr); cr.restore(); cr.pop_group_to_source(); cr.paint_with_alpha(1 - k)
def k_retiro(cr, t, d):
    with esc(cr, t, d, oficina, None, (90, 100, 150), z=1.02):
        mesa(cr, 1080, 830, 1100, 260); q = ease((t - 3.2) / 1.4); x = 1180 + 560 * q; joyera(cr, 480, 1010, 1.15, "sonrisa" if t < 3.0 else "triste", (1, .2), t, mi=(-110, -230), md=(210, -360))
        if t > 2.9: k = ease((t - 2.9) / .5); hx = lerp(2050, x + 230, k); tubo(cr, [(2100, 700), ((hx + 2100) / 2, 660), (hx, 660)], 90, (196, 40, 70), 12); mano(cr, hx, 660, TAU / 2, "agarra", PV, 2.0)
        caja(cr, x - 230, 520, 460, 290, 16); vol(cr, (214, 160, 80), 14); caja(cr, x - 246, 500, 492, 60, 14); vol(cr, (236, 186, 100), 11); texto(cr, "JUBILACIÓN", x, 680, 92, "golpe", (92, 30, 60), borde=0, fondo=0)
def k_robo(cr, t, d):
    with camara(cr, 1.14, 1250, 640): k_retiro(cr, t + 2.7, d)
# ---------- 11 · la cuenta ----------
def m_7(cr, t, d):
    with esc(cr, t, d, juzgado): juez(cr, 960, 860, .95, "enfado", (0, .4), t, md=(170, -430 + 130 * abs(S(t * 5))), gd="agarra", mi=(-120, -240), sombra_=False); mostrador(cr, 960, 640, 640, (120, 60, 40)); [f(cr, x, 1040, .95, "triste", (0, .4), t + x, mi=(-110, -230), md=(110, -230)) for f, x in ((perkins, 250), (collins, 560), (jones, 1360), (reader, 1670))]; [cartel(cr, x, 330, s, 90, rebote((t - q) / .25) if t > q else .01, .04, BLANCO, ROJO, 220) for x, s, q in ((250, "7", .9), (560, "7", 1.2), (1360, "7", 1.5), (1670, "6+", 2.4))]
def m_cuenta(cr, t, d):
    with esc(cr, t, d, juzgado, blur=7): fila(cr, (perkins, collins, jones), 250, 230, 1050, .95, "panico", (1, -.3), t, mi=(-110, -520), md=(110, -520)); h = 200 + 800 * ease(t / 1.2); caja(cr, 1000, -40, 520, h, 6); vol(cr, (255, 252, 240), 12, d=.03); [linea(cr, [(1050, 60 + 62 * i), (1330 - 60 * (i % 3), 60 + 62 * i)], 9, (150, 146, 180)) or linea(cr, [(1400, 60 + 62 * i), (1470, 60 + 62 * i)], 9, ROJO) for i in range(int((h - 130) / 62))]
    rot(cr, "LA CUENTA", 1260, 520, 150, t, .9)
def m_27(cr, t, d):
    k = ease((t - d * .55) / .6)
    with esc(cr, t, d, juzgado): cubo(cr, 480, 1000, 1.25, 1, 0, 1, t); [(monton(cr, 1350, 1000, 700, 60 + 480 * k, 5, 1.1, 1) if k > .02 else None)]; juez(cr, 960, 1010, 1.0, "enfado", (1 if k else -1, 0), t, mi=(-84, -200), md=(250, -430), gd="señala", ad=0)
    rot(cr, "ROBADO: 14", 480, 180, 130, t, .3); rot(cr, "DEBEN: 27,5", 1380, 180, 140, t, d * .6)
def m_facturas(cr, t, d):
    q = d * .62
    with esc(cr, t, d, comisaria if t < q else celda):
        if t < q: [(f(cr, 300 + 440 * i, 1010, 1.05, "susto", (0, -.6), t + i, mi=(-120, -400), md=(120, -400)), hoja(cr, 300 + 440 * i, lerp(-200, 200 - 24 * (i % 2), rebote((t - .3 * i) / .3) if t > .3 * i else 0), 250, 230, .06 * S(t * 3 + i), "PAGA", 3, tam=90)) for i, f in enumerate((perkins, collins, jones, reader))]
        else: collins(cr, 960, 1010, 1.0, "agotado", (0, 0), t, mi=(-120, -400), md=(120, -400), gi="agarra", gd="agarra"); k = ease((t - q - .1) / .25); [(linea(cr, [(x, -60 + 1200 * (k - 1)), (x, 1140 * k)], w, c)) for x in range(60, 1920, 150) for w, c in ((34, INK), (18, METAL))]; rot(cr, "O PAGAS", 960, 160, 160, t, q + .3)
def m_perkins(cr, t, d):
    with esc(cr, t, d, celda, z=1.02): halo(cr, 960, 700, 460, (255, 240, 200), .45); caja(cr, 520, 760, 880, 60, 14); vol(cr, (150, 150, 180), 11); [(caja(cr, x, 810, 40, 200, 4), vol(cr, (110, 110, 140), 8)) for x in (560, 1320)]; caja(cr, 540, 700, 840, 70, 24); vol(cr, (200, 210, 230), 10); [(elipse(cr, 930 + sg * 62, 672, 48, 46), plano_borde(cr, 11)) for sg in (-1, 1)]; linea(cr, [(916, 668), (944, 668)], 10); hoja(cr, 1180, 660, 150, 110, .1, None, 3)
    oscuro(cr, .45, 960, 660, 900)
def m_reader(cr, t, d):
    with esc(cr, t, d, calle_londres, None, False, z=1.02): caja(cr, 640, 800, 700, 44, 10); vol(cr, MADERA, 11); caja(cr, 640, 660, 700, 60, 10); vol(cr, MADERA, 11); [(caja(cr, x, 660, 34, 330, 4), vol(cr, (70, 66, 100), 8)) for x in (690, 1256)]; caja(cr, 1500, 380, 26, 610, 6); vol(cr, METAL, 8); elipse(cr, 1513, 340, 84, 84); vol(cr, ROJO, 10); caja(cr, 1400, 306, 226, 66, 6); vol(cr, (40, 60, 160), 8); texto(cr, "BUS", 1513, 340, 54, "golpe", BLANCO, borde=0, fondo=0)
    with en(cr, 960, 800, 1.3): cr.move_to(-112, 0); cr.curve_to(-150, -74, -40, -114, 40, -100); cr.curve_to(120, -90, 150, -34, 132, 2); cr.curve_to(60, -14, -50, -14, -112, 0); cr.close_path(); vol(cr, (120, 90, 66), 10)
    oscuro(cr, .4, 960, 700, 900)
def m_basil(cr, t, d):
    k = ease((t - d * .55) / .5)
    with esc(cr, t, d, salon, None, (60, 110, 140)):
        gemas(cr, 1400, 980, 520, 16, 5, .8, t, 5); [poli_(cr, 330, 1010, 1.15, "enfado", (1, 0), t, md=(260, -520), gd="agarra", ad=-.3, mi=(-84, -200))]; (basil if k < .05 else seed)(cr, 960, 1010, 1.2, "susto" if k else "duda", (-1 if k else S(t * 3), 0), t, mi=(-190, -480), md=(190, -480))
        if k < .05: return
        with en(cr, 960 - 330 * k, 380 - 160 * S(k * 3.14), 1.2, -1.2 * k): suave(cr, [(-110, 40), (-104, -60), (0, -110), (104, -60), (110, 40), (90, 150), (60, 20), (0, -30), (-60, 20), (-90, 150)]); vol(cr, (244, 96, 30), 10)
    rot(cr, "MICHAEL SEED", 1500, 330, 120, t, d * .7)
def m_error(cr, t, d):
    q = d * .5
    with esc(cr, t, d, celda if t < q else calle_londres):
        if t < q: salida(cr, 1200, 960, 1.0, ease(t / .6)); seed(cr, lerp(760, 1080, t / q), 1000, 1.1, "duda", (1, 0), t, **paso(t * 6, 70, 36)); poli_(cr, 360, 1010, 1.15, "feliz", (1, 0), t, mi=(-84, -200), md=(180, -540 + 20 * S(t * 9)))
        else: poli_(cr, 420, 1010, 1.15, "panico", (1, 0), t, **UP); seed(cr, 1350, 1010, 1.15, "chulo", (-1, 0), t, **JARRAS)
    rot(cr, "¡UY!", 1650 if t < q else 420, 230, 170, t, 1.2) if t < q else calendario(cr, 890, 380, .85, "MES", str(1 + min(5, int((t - q) / (d - q) * 7))), .05 * S(t * 9))
def m_navidad(cr, t, d):
    with esc(cr, t, d, noche_ciudad): caja(cr, 960, 150, 900, 860, 6); vol(cr, (130, 130, 170), 15, d=.03); caja(cr, 1130, 480, 330, 530, 8); vol(cr, (255, 230, 160), 13, brillo=False); caja(cr, 1060, 270, 470, 130, 12); vol(cr, (50, 60, 120), 11); texto(cr, "PRISIÓN", 1295, 335, 96, "golpe", BLANCO); [(caja(cr, 1580, 480 + 210 * j, 170, 130, 6), vol(cr, (40, 40, 90), 10), [linea(cr, [(1620 + 44 * i, 484 + 210 * j), (1620 + 44 * i, 606 + 210 * j)], 9, METAL) for i in range(3)]) for j in range(2)]; seed(cr, 1295, 1010, .78, "feliz", (-1, 0), t, mi=(-150, -240), md=(150, -520 + 20 * S(t * 8))); poli(cr, [(420, 330), (560, 560), (500, 560), (620, 760), (540, 760), (680, 960), (160, 960), (300, 760), (220, 760), (340, 560), (280, 560)]); vol(cr, (30, 140, 90), 14); [(elipse(cr, x, y, 22, 22), vol(cr, GC[(i + int(t * 3)) % 5], 6)) for i, (x, y) in enumerate(((420, 480), (360, 640), (490, 680), (300, 860), (430, 850), (570, 890)))]; destello(cr, 420, 320, 80, .8 + .2 * S(t * 5)); caja(cr, 380, 950, 80, 70, 6); vol(cr, MADERA, 9)
    [(elipse(cr, (i * 173 + 30 * S(t + i)) % 1920, (t * 130 + i * 97) % 1080, 9, 9), plano(cr, BLANCO)) for i in range(36)]
def m_ultimo(cr, t, d):
    grad(cr, 0, H, (40, 40, 90), (60, 60, 120)); n = int(t / d * 6); cr.rectangle(-60, 860, 2040, 300); vol(cr, (80, 80, 120), 12, som=0, brillo=False)
    for i in range(4):
        x = 270 + 460 * i; on = i == 3 and t < d * .72; caja(cr, x - 190, 240, 380, 620, 10); vol(cr, (255, 226, 150) if on else (34, 28, 66), 14, brillo=False)
        if on: seed(cr, x, 850, .85, "duda", (-1, 0), t, mi=(-110, -400), md=(110, -400), sombra_=False)
        [(linea(cr, [(x - 160 + 64 * j, 246), (x - 160 + 64 * j, 854)], w, c)) for j in range(6) for w, c in ((26, INK), (13, METAL))]; cartel(cr, x, 160, "LIBRE", 70, 1 if i < 3 or not on else .01, 0, (120, 230, 140), INK)
def m_tercio(cr, t, d):
    with esc(cr, t, d, boveda, None, (50, 90, 190), True, 60, blur=5):
        for i in range(3): x = 480 + 480 * i; on = i == 0; cr.push_group(); bolsa(cr, x, 960, 1.35, .03 * S(t * 4 + i), t, "feliz" if on else "picaro", (0, 0), (60, 180, 110) if on else (70, 60, 110)); cr.pop_group_to_source(); cr.paint_with_alpha(1 if on else 1 - .82 * ease((t - 1.6) / .8)); texto(cr, "?", x, 760, 260 * ease((t - 2.0) / .4) + 1, "golpe") if not on and t > 2 else None
    rot(cr, "1/3", 480, 230, 220, t, .5); rot(cr, "£9 MILLONES", 1200, 230, 150, t, d * .55)
def m_genios(cr, t, d):
    with esc(cr, t, d, museo, None, (150, 110, 40)): [(caja(cr, x - 160, 830, 320, 200, 8), vol(cr, (240, 236, 250), 12), f(cr, x, 835, .8, "chulo", (0, 0), t + x, sombra_=False, **JARRAS), destello(cr, x + 130, 300, 50, max(0, S(t * 4 + x)))) for f, x in ((reader, 330), (perkins, 750), (collins, 1170), (jones, 1590))]
    rot(cr, "¿GENIOS?", 960, 130, 170, t, .1)
def m_tres(cr, t, d):
    grad(cr, 0, H, (92, 18, 60), (150, 40, 100)); [(caja(cr, 60 + 620 * i, 90, 560, 800, 30), vol(cr, c, 15, d=.04)) for i, c in enumerate(((255, 190, 90), (110, 200, 210), (170, 150, 240)))]; q = (0, d * .3, d * .6)
    if t > q[0]: sirena(cr, 340, 520, 1.15, "grito", (0, 0), t, True)
    if t > q[1]: salida(cr, 960, 850, .82 * rebote((t - q[1]) / .3), 0); ojos(cr, 960, 470, 34, "agotado", (S(t * 2), 0), t, (40, 160, 110))
    if t > q[2]: agujero(cr, 1580, 480, 1.0 * rebote((t - q[2]) / .3), "triste", (S(t * 2), 0), t); crono(cr, 1580, 760, "38 H", .8)
def m_circulo(cr, t, d):
    grad(cr, 0, H, (40, 90, 170), (110, 180, 220)); rayos(cr, 960, 560, BLANCO, .16, 20, t * .15); a = 8 * S(t * 9)
    for i, f in enumerate((jefa, poli_, vigil, guar1, poli2)):
        x = 250 + 355 * i; k = rebote((t - .35 * i) / .3) if t > .35 * i else 0; f(cr, x, 1000 + 700 * (1 - k), 1.0, "duda", (1 if i < 4 else -1, 0), t + i, **(dict(md=(210, -400 + a), gd="señala", ad=0, mi=(-84, -200)) if i < 4 else dict(mi=(-210, -400 + a), gi="señala", ai=TAU / 2, md=(84, -200))))
    rot(cr, "YA MIRARÁ OTRO", 960, 170, 150, t, d * .55)
def m_coche(cr, t, d):
    with esc(cr, t, d, calle_londres): merce(cr, 1180, 980, 2.4, 0); [f(cr, x, 1030, 1.0, "duda", (-1, -.3), t + x, mi=(-120, -230), md=(110, -440)) for f, x in ((reader, 180), (perkins, 440), (jones, 700))]
    if t > 1.2: texto(cr, "!", 1180, 300 + 14 * S(t * 7), 240 * rebote((t - 1.2) / .3) + 1, "golpe", ROJO)
    if t > 2.4: maestro(cr, 1700, 1050, .95, "agotado", (-1, .2), t, mi=(-60, -540), md=(120, -230))
def m_muro(cr, t, d):
    with esc(cr, t, d, muro_camara, z=1.05, y=500): agujero(cr, 1180, 480, 1.4, "picaro", (-.6, 0), t); maestro(cr, 480, 1010, 1.2, "duda", (1, -.2), t, md=(230, -430), mi=(-84, -200))
    rot(cr, "MEDIO METRO", 1180, 860, 110, t, .4)
def m_cesped(cr, t, d):
    with esc(cr, t, d, calle_brasil): cesped(cr, 960, 960, 1.35); [f(cr, x, 1010, 1.05, "feliz", (sg, 0), t + x, gorro="gorra", cg=(40, 150, 80), mi=(-150, -430 + 20 * S(t * 7 + x)), md=(150, -230)) for f, x, sg in ((quien(piel=(170, 110, 76), ropa=(255, 206, 40)), 290, 1), (quien(piel=(220, 160, 120), ropa=(60, 180, 90), barba=True), 1640, -1))]
    rot(cr, "BRASIL", 330, 190, 150, t, .4)
def m_tunel(cr, t, d):
    capa(cr, galeria); x = lerp(300, 2300, clamp((t - .2) / 1.5)); maestro(cr, x, 1000, 1.1, "feliz", (1, 0), t, **{**paso(t * 13, 110, 60), "md": (190, -540)}); [saco(cr, q, 1010, .9) for q in (240, 1620, 1740)]
    [fajo_(cr, (i * 251 + 60 * S(t + i)) % 1900, (t * 120 + i * 157) % 1150 - 40, t + i, .8) for i in range(12)]

w = "whoosh"
PLANOS = {
    "f1": [(None, f_cuela, "toc toc@.5 toc@1 toc@1.5"), ("salta", f_alarma, "boom flash@.4 flash@.8")], "f2": [(None, f_orgullo, "ding"), ("Avisa", f_cadena, "clac ding@.4 ding@1.6")], "f3": [(None, f_2121, "tictac"), ("policía", f_apunta, "papel papel@.5 papel@.9"), ("decide", f_noir, "whoosh sello@.45")],
    "f4": [(None, f_taladran, "riser"), ("medio", f_corte, "whoosh toc@.5 toc@1")], "f5": [(None, f_rompe, "tictac boom@1.9"), ("marchan", f_marchan, "whoosh")], "f6": [(None, f_agujero, "nada pop@.7"), ("pleno", f_centro, "whoosh")], "f7": [(None, f_nadie, "tictac tictac@.8")], "f8": [(None, f_duda, "whoosh pop@.6"), ("respuesta", f_carcel, "clac boom@.75")],
    "a1": [(None, a_pandilla, "pop pop@.12 pop@.24 pop@.36 sello@1.6")], "a2": [(None, a_reader, "whoosh sello@.2 ding@.6"), ("nuestro", a_nuestro, "boing sello@.8")], "a3": [(None, a_perkins, "whoosh sello@.2 ding@.6 boing@2.7")], "a4": [(None, a_collins, "whoosh sello@.2 ding@.6"), ("Mercedes", a_merc, "whoosh ding@1"), ("Guárdate", a_guarda, "clac@.7")],
    "a5": [(None, a_jones, "whoosh sello@.2"), ("amigo", a_bata, "boing ding@.5")], "a6": [(None, a_comedia, "nota pop@.3"), ("Perkins", a_22, "boom toc@.4 toc@.8 toc@1.2")], "a7": [(None, a_noeran, "whoosh boing@1.1"), ("ladrones", a_eran, "riser")],
    "a8": [(None, a_pub, "ding clac@.4"), ("eligen", a_fecha, "papel papel@.25 papel@.5 papel@.75 sello@1.2 sello@1.6")], "a9": [(None, a_mapa, "whoosh pop@.5"), ("calle", a_calle, "ding"), ("sótano", a_cajas, "riser sello@1")], "a11": [(None, a_pasti, "whoosh pop@.5 clac@4.6")],
    "b1": [(None, b_puente, "clac ding@.6")], "b2": [(None, b_bus, w), ("Gratis", b_abono, "papel ding@.4")], "b3": [(None, b_joyero, "toc toc@.5 toc@1"), ("alguien", b_incendios, "tictac clac@.9 boom@1.6")], "b4": [(None, b_basil, "whoosh ding@.8 sello@2.3"), ("policía", b_tres, "papel papel@.8 papel@1.6")],
    "b5": [(None, b_obreros, "toc toc@.4 toc@.8"), ("Collins", b_vigia, w)], "b7": [(None, b_ascensor, "ding clac@.4"), ("descuelga", b_hueco, "whoosh whoosh@.8")], "b8": [(None, b_corta, "clac@.5"), ("Rompen", b_antena, "clac boing@.4")], "b9": [(None, b_hilito, "nada ding@.5 riser@2.1")],
    "c1": [(None, c_casilla, "clac@.4"), ("llega", c_llamada, "tictac nota@.8")], "c3": [(None, c_vigilante, "toc toc@.6 toc@1.2")], "c4": [(None, c_puerta, "clac clac@.4"), ("salida", c_salida, "toc ding@.5"), ("orden", c_orden, "papel toc@.5"), ("Falsa", c_dormir, "whoosh")], "c5": [(None, c_pinguno, "pop@.3 pop@2.6")],
    "c6": [(None, c_fortaleza, "boom sello@2"), ("lado", c_pared, "toc toc@.4 toc@.8")], "c7": [(None, c_tres, "riser"), ("Queda", c_medida, "whoosh whoosh@.4")], "c8": [(None, c_regla, "toc"), ("cabe", c_maleta, "whoosh ding@1"), ("ladrón", c_tripa, "boing")], "c9": [(None, c_insulina, "pop@.5 pop@.85 pop@1.2"), ("bromeó", c_cubo, "boing")],
    "c10": [(None, c_mano, "whoosh boom@.75"), ("armario", c_armario, "boom")], "c11": [(None, c_bomba, "clac riser@1")], "c12": [(None, c_crac, "boom")], "c13": [(None, c_salen, "whoosh ding@.4"), ("Maestro", c_retira, w), ("fracasado", c_fracaso, "nota")],
    "d1": [(None, d_el, "nada pop@.9")], "d2": [(None, d_nace, "whoosh ding@.5 ding@1.8"), ("normal", d_pov, "pop")], "d3": [(None, d_pasa, "tictac tictac@1 tictac@2")], "d4": [(None, d_cuenta, "toc toc@.9 ding@3"), ("bajó", d_nobajo, w)], "d6": [(None, d_tienda, "ding sello@2.2")], "d7": [(None, d_caja, "pop@.3"), ("ladrón", d_piensa, "pop toc@.7 pop@.9 toc@1.6")], "d8": [(None, d_jones, "papel sello@.15 sello@.9")],
    "d9": [(None, d_sabado, "clac@.3"), ("Perkins", d_67, "nota ding@.6")], "d10": [(None, d_cerrada, "whoosh boom@.75")], "d11": [(None, d_wood, "pop@.4 whoosh@2.7")], "d12": [(None, d_bajan, "toc toc@.4 toc@.8"), ("agujero", d_reencuentro, "ding ding@.4")],
    "e1": [(None, e_vs, "boom")], "e2": [(None, e_cae, "riser boom@1.85")], "e3": [(None, e_cuelan, "whoosh boing@1.2"), ("demás", e_recogen, "ding ding@.4 ding@.8")], "e4": [(None, e_73, "clac clac@.2 clac@.4 clac@.6 clac@.8"), ("Muchas", e_vacia, "clac"), ("cuarenta", e_44, "ding ding@.3")],
    "e5": [(None, e_botin, "ding ding@.4 ding@.8 papel@1.2"), ("sola", e_oro, "clac ding@.5 sello@1.4")], "e6": [(None, e_ronca, w), ("negó", e_periodico, "papel sello@.4"), ("Despierto", e_vacio, "whoosh sello@.4")], "e8": [(None, e_domingo, "clac@.4"), ("Antes", e_cubos, "toc toc@.4 toc@.8"), ("casi", e_14, "ding sello@.15")],
    "e10": [(None, e_suscribe, "clac clac@.4 pop@2.6 clac@3.3 ding@3.4"), ("horno", e_horno, "whoosh riser@.4"), ("Pero", e_callar, "pop pop@.4 pop@.8 clac@2.6")],
    "g1": [(None, g_martes, "clac clac@.8"), ("guardias", g_vuelven, "toc toc@.4"), ("conocen", g_conocen, "boom pop@.8")], "g3": [(None, g_poli, "nada")], "g4": [(None, g_huella, "whoosh sello@.5"), ("vídeo", g_video, "flash sello@.9"), ("trabajo", g_impecable, "ding ding@.15 ding@.3 ding@.45 sello@.8")], "g6": [(None, g_rueda, "whoosh boing@1.4")],
    "h1": [(None, h_tele, "clac sello@1.8")], "h2": [(None, h_noche, "tictac"), ("coche", h_coche, "whoosh sello@1.4")], "h3": [(None, h_suyo, "boing pop@1.2")], "h4": [(None, h_matri, "flash sello@.8"), ("Teclean", h_mapa, "whoosh pop@.4 pop@1.1 pop@1.8 pop@2.5")], "h5": [(None, h_recibo, "papel ding@.8")], "h6": [(None, h_jefe, w), ("delincuentes", h_analog, "clac sello@1.6")],
    "i1": [(None, i_ya, "clac"), ("policía", i_cruel, "clac ding@.6")], "i2": [(None, i_mic1, "pop pop@2")], "i4": [(None, i_mayor, "pop"), ("bomba", i_bang, "nota boom@1.5"), ("vigía", i_durmio, "boing")], "i6": [(None, i_oculta, "whoosh ding@.5"), ("leen", i_labios, "clac"), ("Perkins", i_bum, "whoosh boom@2.3")], "i7": [(None, i_podcast, "ding")],
    "j1": [(None, j_bolsas, "whoosh whoosh@2 whoosh@2.9 whoosh@3.7")], "j2": [(None, j_casa, "toc toc@.5"), ("mesa", j_horno, "riser@.3")], "j3": [(None, j_redada, "whoosh boom@.5 boom@.6 sello@.7")], "j5": [(None, j_carta, "papel papel@.6 papel@1.1"), ("Quiere", j_devolver, "pop")], "j6": [(None, j_escolta, "toc toc@.5"), ("Señala", j_tumba, "whoosh pop@1.1")],
    "j7": [(None, j_yaestuvo, "ding boing@1.3"), ("lápida", j_dos, "boom@.5 boom@.8 sello@1.6")], "j8": [(None, j_palabra, "pop sello@2.6")],
    "k1": [(None, k_apaga, "nada")], "k2": [(None, k_joyeros, "nada")], "k3": [(None, k_uno, "nada")], "k4": [(None, k_retiro, "nada")], "k5": [(None, k_robo, "nada")],
    "m1": [(None, m_7, "toc toc@.4 pop@.9 pop@1.2 pop@1.5"), ("después", m_cuenta, "papel papel@.4 sello@.9")], "m2": [(None, m_27, "whoosh sello@3.6")], "m3": [(None, m_facturas, "papel papel@.3 papel@.6 papel@.9 boom@3.4")], "m4": [(None, m_perkins, "nada"), ("Reader", m_reader, "nada")], "m5": [(None, m_basil, "whoosh boing@2.8")], "m6": [(None, m_error, "clac sello@1.2 papel@3")],
    "m7": [(None, m_navidad, "ding"), ("último", m_ultimo, "clac")], "m8": [(None, m_tercio, "sello@.5 pop@2 sello@3")], "m10": [(None, m_genios, "boing"), ("alarma", m_tres, "boom clac@1.8 pop@3.4"), ("salió", m_circulo, "pop pop@.35 pop@.7 pop@1 pop@1.4")], "m11": [(None, m_coche, "whoosh boom@1.2")],
    "m12": [(None, m_muro, w), ("montaron", m_cesped, "whoosh ding@.4"), ("debajo", m_tunel, "riser")],
}
