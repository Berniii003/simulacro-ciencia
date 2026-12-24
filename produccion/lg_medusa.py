"""Largo BILLETE SOLO IDA L3 (SERIE): la balsa de la Medusa (1816). Hilo visual propio: la tabla que cuenta cuántos quedan vivos.
Estilo VIVO (ESTILO.md) con tique, 1920x1080. Mundos: puerto, fragata, banco de arena en corte, balsa de día, de noche y con temporal, desierto de agua, tribunal y Louvre."""
import os, functools
from vivo_fondos import *
import vert; vert.AMBER = SUBT["billete"]
from canales import CANALES

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "billete"; C = CANALES[CANAL]; PREFIX = C["PREFIX"]
NAME = "L3_medusa"
VOZ = HERE + "/L3_medusa_voz.json"
ROOT = 43.0
VIVO = True
CAPITULOS = {"puerto": "Cuatro barcos", "nube": "La trampa", "seis": "Seis botes", "metro": "La Máquina", "noche1": "147",
             "cuentas": "Las cuentas", "hambre": "El cuarto día", "limon": "Quince", "argus": "Una vela", "locos": "Los diecisiete", "cuadro": "El puntito"}
SFX = {"cifras": "hit", "capitan": "hit", "encalla": "boom", "temporal": "boom", "suelta": "boom", "noche2": "boom", "sesenta": "hit", "treinta": "hit",
       "decision": "hit", "vuelve": "hit", "juicio": "hit", "version": "hit", "respuesta": "whoosh", "final": "boom"}
MAD = (206, 132, 70); AZ = (40, 80, 180); RJ = (214, 60, 60); NEGRA = (120, 74, 50)

def esc_(fn):
    """La escena recibe: i = frase que suena, u = segundos dentro de ella, k = avance 0-1 de la frase."""
    def sc(t, lt, s):
        q = s["cues"] + [s["end"] - s["start"]]; i = max(j for j in range(len(q) - 1) if j == 0 or lt >= q[j] - .12); u = max(lt - q[i], 0)
        su, cr = lienzo(); fn(cr, t, i, u, clamp(u / max(q[i + 1] - q[i], .5))); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
_fl = flecha
def flecha(cr, x0, y0, x1, y1, comba=.3, g=44, c=AMARILLO, k=1.0): _fl(cr, x0, y0, x1, y1, comba, g, c, clamp(k)) if k > 0 else None
def cam(cr, k, z=1.03, x=960, y=600, dz=.06, g=0.0): return camara(cr, z + dz * ease(k), x, y, g)
def rot(cr, s, u, t0=.35, x=800, y=140, tam=92, g=-.03, maxw=None): rotulo(cr, s, x, y, tam, "billete", g, (u - t0) / .3, maxw) if u > t0 else None
def vivos(cr, n, u=9, de=None):
    """La tabla de los vivos, siempre arriba a la izquierda. Con de=N baja de N a n a la vista."""
    if de is not None: n = int(round(lerp(de, n, ease((u - .4) / 1.4))))
    cae = 1 + (.18 * math.exp(-3 * (u - 1.8)) if de is not None and u > 1.8 else 0)
    linea(cr, [(150, -20), (170, 60)], 9, (240, 214, 160)); linea(cr, [(390, -20), (370, 60)], 9, (240, 214, 160))
    with en(cr, 270, 116, cae, .02 * math.sin(u * 2)): rotulo(cr, f"{n} VIVOS", 0, 0, 74, "billete", 0, 1, 400)

# ---------- piezas en caché (sprites) ----------
@functools.lru_cache(400)
def _spr(fn, args, w, h, ox, oy, e):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * e), int(h * e)); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.scale(e, e); c.translate(ox, oy); fn(c, *args); s.flush(); return s
def spr(cr, fn, args, x, y, e=1.0, r=0.0, ex=1, caja_=(620, 900, 310, 830), q=.7):
    """Pega un dibujo hecho una sola vez, con su origen en (x, y)."""
    w, h, ox, oy = caja_; s = _spr(fn, args, w, h, ox, oy, q)
    with en(cr, x, y, e, r, ex): cr.translate(-ox, -oy); cr.scale(1 / q, 1 / q); cr.set_source_surface(s, 0, 0); cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint()
TIPOS = [dict(ropa=AZ, gorro="gorra", cg=(40, 40, 90), bigote=True, pelo=(60, 40, 30)), dict(ropa=RJ, pelo=(120, 70, 40), barba=True), dict(ropa=(240, 236, 220), gorro="marinero", pelo=(90, 50, 30)),
         dict(ropa=AZ, piel=NEGRA, pelo=(40, 26, 30), peinado="rizos"), dict(ropa=(120, 90, 60), pelo=(200, 140, 60)), dict(ropa=AZ, pelo=(150, 80, 40), bigote=True), dict(ropa=RJ, gorro="gorra", cg=(50, 40, 60), pelo=(50, 40, 40)),
         dict(ropa=(60, 150, 140), pelo=(70, 60, 70), peinado="calvo", barba=True), dict(ropa=(250, 200, 90), pelo=(110, 60, 30), peinado="largo", falda=(236, 120, 150))]
POSES = dict(normal=dict(mi=(-110, -230), md=(110, -230)), alto=dict(mi=(-150, -560), md=(160, -570)), saluda=dict(mi=(-110, -230), md=(170, -560)), abraza=dict(mi=(40, -330), md=(-30, -300)),
             rema=dict(mi=(120, -330), md=(170, -330), gi="puño", gd="puño"), empuja=dict(mi=(180, -380), md=(210, -340)), caido=dict(mi=(-120, -120), md=(130, -130), cad=(0, -110), pi=(-110, 0), pd=(120, 0), incl=.12, cc=(10, 30)),
             señala=dict(mi=(-110, -230), md=(200, -420), gd="señala", ad=-.2), sable=dict(mi=(-140, -280), md=(180, -470), gd="puño"))
def _per(cr, tipo, expr, pose, mx): persona(cr, 0, 0, 1, expr, (mx / 10, 0), 0.0, sombra_=False, **TIPOS[tipo], **POSES[pose])
def per(cr, tipo, x, y, e, expr="normal", pose="normal", mx=0, r=0.0, ex=1): spr(cr, _per, (tipo, expr, pose, mx), x, y, e, r, ex)
def masa(cr, x0, x1, y, e, t, n, exprs=("susto",), poses=("normal",), s=1, fila=26, v=2.0, mx=0):
    """Gente apretada: n personas de x0 a x1, cada una con su balanceo."""
    g = np.random.default_rng(s); o = sorted((float(g.uniform(-fila, fila)), i) for i in range(n))
    for dy, i in o: per(cr, (i * 5 + s) % 8, lerp(x0, x1, (i + .5) / n) + 5 * math.sin(t * v + i * 1.7), y + dy + 5 * math.sin(t * v * 1.3 + i), e, exprs[(i + s) % len(exprs)], poses[(i * 3 + s) % len(poses)], mx, .035 * math.sin(t * v + i * 2.1))

def _balsa(cr, vela):
    g = np.random.default_rng(3)
    for i in range(7): y = -110 + i * 34; a = 700 + i * 26; c = mez(MAD, (150, 90, 60), float(g.random()) * .7); tubo(cr, [(-a + g.uniform(-40, 40), y), (0, y + 4), (a + g.uniform(-40, 40), y)], 34, c, 7)
    for q in (-520, -170, 190, 540): tubo(cr, [(q * .94, -130), (q, -10), (q * 1.08, 112)], 26, osc(MAD, .15), 7); [linea(cr, [(q * (.96 + .022 * i) - 26, -96 + i * 34), (q * (.96 + .022 * i) + 26, -84 + i * 34)], 9, (244, 220, 160)) for i in range(6)]
    if vela:
        tubo(cr, [(60, -100), (60, -420), (60, -760)], 30, MAD, 8); linea(cr, [(60, -740), (-640, -90)], 7, (244, 220, 160)); linea(cr, [(60, -740), (660, -90)], 7, (244, 220, 160))
        cr.move_to(-170, -700); cr.curve_to(-60, -660, 200, -660, 300, -710); cr.curve_to(380, -560, 370, -430, 300, -330); cr.curve_to(160, -380, -20, -380, -180, -320); cr.curve_to(-120, -460, -120, -580, -170, -700); cr.close_path(); vol(cr, (255, 240, 206), 10); tubo(cr, [(-190, -700), (60, -712), (320, -712)], 20, MAD, 6)
        poli(cr, [(0, -470), (90, -480), (84, -400), (6, -392)]); vol(cr, (236, 190, 130), 5)
def balsa(cr, x, y, e=1.0, r=0.0, vela=True): spr(cr, _balsa, (vela,), x, y, e, r, 1, (1960, 1000, 980, 830), .8)

def _fragata(cr, velas, bandera):
    for mx, mh, w in ((-330, 520, 120), (0, 640, 150), (320, 560, 125)):
        tubo(cr, [(mx, -120), (mx, -120 - mh / 2), (mx, -120 - mh)], 22, (150, 90, 50), 7)
        for j in range(3):
            y = -120 - mh + 30 + j * mh * .3; h = mh * .25; q = w * (.72 + j * .2)
            if velas: cr.move_to(mx - q, y); cr.curve_to(mx - q * .3, y + 14, mx + q * .3, y + 14, mx + q, y); cr.curve_to(mx + q * 1.3, y + h * .5, mx + q * 1.2, y + h * .8, mx + q * 1.02, y + h); cr.curve_to(mx, y + h * .8, mx, y + h * .8, mx - q * 1.0, y + h); cr.curve_to(mx - q * .8, y + h * .6, mx - q * .8, y + h * .3, mx - q, y); cr.close_path(); vol(cr, (255, 246, 222), 8)
            else: caja(cr, mx - q, y, 2 * q, 26, 13); vol(cr, (240, 226, 196), 6)
    tubo(cr, [(560, -120), (680, -190), (800, -260)], 20, (150, 90, 50), 7)
    if velas: poli(cr, [(330, -640), (780, -250), (430, -200)]); vol(cr, (255, 240, 206), 8)
    cr.move_to(-620, -190); cr.line_to(-560, -120); cr.line_to(560, -120); cr.line_to(640, -160); cr.curve_to(610, -20, 540, 90, 440, 110); cr.line_to(-500, 110); cr.curve_to(-580, 60, -600, -60, -620, -190); cr.close_path(); vol(cr, (92, 56, 96), 11)
    cr.move_to(-598, -76); cr.line_to(596, -76); cr.line_to(566, -16); cr.line_to(-584, -16); cr.close_path(); vol(cr, (255, 214, 120), 8)
    for i in range(13): caja(cr, -540 + i * 82, -66, 40, 40, 5); vol(cr, (60, 34, 60), 6)
    linea(cr, [(-600, -124), (600, -124)], 16, (255, 190, 60)); elipse(cr, 612, -130, 26, 34); vol(cr, AMARILLO, 7)
    if bandera: caja(cr, -640, -330, 8, 150, 3); plano(cr, INK); suave(cr, [(-640, -330), (-700, -346), (-770, -322), (-770, -240), (-700, -262), (-640, -246)]); vol(cr, BLANCO, 7); elipse(cr, -706, -292, 16, 18); vol(cr, AMARILLO, 5)
def fragata(cr, x, y, e=1.0, r=0.0, ex=1, velas=True): spr(cr, _fragata, (velas, True), x, y, e, r, ex, (1700, 960, 850, 800), .8)

def _bote(cr, c): cr.move_to(-330, -70); cr.curve_to(-200, -40, 200, -40, 340, -86); cr.curve_to(300, 40, 200, 74, 120, 76); cr.line_to(-220, 76); cr.curve_to(-290, 50, -320, 0, -330, -70); cr.close_path(); vol(cr, c, 10); linea(cr, [(-318, -40), (0, -14), (322, -52)], 12, cla(c, .5), curva=True); linea(cr, [(-300, 6), (0, 26), (290, 0)], 6, osc(c, .4), curva=True)
def bote(cr, x, y, e, t, n=5, exprs=("normal",), c=(226, 90, 60), ex=1, rema=True, s=2, jefe=False):
    y += 7 * math.sin(t * 1.8 + x)
    with en(cr, x, y, e, .03 * math.sin(t * 1.5 + x), ex):
        cr.save(); cr.rectangle(-420, -900, 840, 930); cr.clip()
        for i in range(n):
            q = lerp(-230, 230, i / max(n - 1, 1)); per(cr, (i * 3 + s) % 8, q, 130 + 4 * math.sin(t * 3 + i), .52, exprs[i % len(exprs)], "rema" if rema else "normal", 0, .06 * math.sin(t * 2.4) if rema else 0)
        if jefe: capitan(cr, 0, 130, .56, "normal", (-.4, 0), t)
        cr.restore(); spr(cr, _bote, (c,), 0, 0, 1, 0, 1, (760, 240, 380, 130), .9)
        if rema:
            for i in range(3): q = -170 + i * 150; a = .5 * math.sin(t * 2.4); linea(cr, [(q, -40), (q - 90 + 90 * a, 110 - 20 * math.cos(t * 2.4))], 16); linea(cr, [(q, -40), (q - 90 + 90 * a, 110 - 20 * math.cos(t * 2.4))], 9, (240, 190, 120))

MARES = dict(dia=((20, 150, 220), (180, 236, 255)), ocaso=((44, 104, 180), (255, 200, 150)), noche=((16, 58, 134), (120, 190, 240)), tormenta=((26, 66, 110), (180, 220, 236)), verde=((50, 180, 170), (220, 255, 220)))
def ola(cr, y, t, m="dia", amp=16, f=0.0, larga=330, a=1.0, v=1.4):
    """Banda de mar que tapa todo lo que queda debajo de y, con la cresta clara."""
    c, l = MARES[m]; p = [(x, y + amp * math.sin(x / larga * TAU + t * v + f) + amp * .4 * math.sin(x / larga * 2.6 * TAU - t * v * 1.4 + f)) for x in range(-120, W + 160, 40)]
    cr.move_to(-120, H * 1.3); [cr.line_to(*q) for q in p]; cr.line_to(W + 160, H * 1.3); cr.close_path(); g = cairo.LinearGradient(0, y - amp, 0, y + 260); A, B = mez(c, l, .22), osc(c, .3)
    g.add_color_stop_rgba(0, *[z / 255 for z in A], a); g.add_color_stop_rgba(1, *[z / 255 for z in B], a); cr.set_source(g); cr.fill(); linea(cr, p, 9, l, .85); linea(cr, [(x, yy + 18) for x, yy in p], 4, l, .3)
def f_tormenta(cr, y=430):
    grad(cr, 0, y, (30, 22, 84), (74, 56, 140), (140, 110, 180)); g = np.random.default_rng(5)
    for i in range(16): nube(cr, g.uniform(-.05, 1.05) * W, g.uniform(-.02, .3) * H, g.uniform(1.4, 2.8), mez((70, 56, 130), (130, 110, 190), float(g.random())))
    cr.rectangle(-W, y, 3 * W, 3 * H); vol(cr, (26, 66, 110), 0, som=0, brillo=False)
def f_noche(cr, y=430): cielo_mar(cr, y, "noche"); halo(cr, 1500, 190, 260, (255, 250, 210), .8); elipse(cr, 1500, 190, 74, 74); vol(cr, (255, 246, 200), 8); elipse(cr, 1478, 170, 14, 12); plano(cr, (230, 214, 160)); elipse(cr, 1520, 214, 20, 16); plano(cr, (230, 214, 160))
def cielo(cr, m, y=430, dx=0.0):
    if m == "tormenta": capa(cr, f_tormenta, y, dx=dx)
    elif m == "noche": capa(cr, f_noche, y, dx=dx)
    else: capa(cr, cielo_mar, y, "dia" if m == "verde" else m, dx=dx)
def lluvia(cr, t, n=80, a=.55):
    g = np.random.default_rng(8)
    for i in range(n): x = (g.random() * (W + 500) - t * 520) % (W + 500) - 100; y = (g.random() * H + t * 1700) % (H + 160) - 120; linea(cr, [(x, y), (x - 26, y + 84)], 5, (200, 226, 255), a)
def rayo(cr, t, u, x=1300, t0=1.0):
    if t0 < u < t0 + .35: cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (230, 226, 255), 0, .5 * (1 - (u - t0) / .35)); p = [(x, -20), (x - 60, 120), (x + 20, 170), (x - 50, 330), (x - 10, 340), (x - 90, 470)]; linea(cr, p, 26, INK); linea(cr, p, 14, (255, 244, 170))
def espuma(cr, x, y, u, e=1.0):
    k = clamp(u / .9)
    if 0 < k < 1: [(elipse(cr, x + math.cos(a) * 150 * e * k, y - abs(math.sin(a)) * 210 * e * k + 170 * e * k * k, 20 * e * (1 - k * .6), 20 * e * (1 - k * .6)), vol(cr, (220, 246, 255), 5)) for a in [TAU / 2 * i / 9 for i in range(1, 9)]]
def cabo(cr, a, b, cae=60, w=16, t=0.0):
    p = [(lerp(a[0], b[0], q), lerp(a[1], b[1], q) + cae * 4 * q * (1 - q) + 5 * math.sin(t * 3 + q * 9)) for q in [i / 14 for i in range(15)]]
    linea(cr, p, w + 10); linea(cr, p, w, (236, 196, 120)); [linea(cr, [(x - w * .4, y - w * .3), (x + w * .4, y + w * .3)], 4, (170, 110, 50)) for x, y in p]

def capitan(cr, x, y, e, expr="chulo", mira=(0, 0), t=0.0, **k):
    persona(cr, x, y, e, expr, mira, t, pelo=(236, 230, 236), peinado="rizos", ropa=(36, 50, 130), ancho=1.16, **k)
    with en(cr, x + math.sin(k.get("incl", 0)) * 300 * e, y, e, 0, -1 if k.get("flip") else 1):
        cr.move_to(-170, -566); cr.curve_to(-120, -720, 120, -720, 170, -566); cr.curve_to(90, -606, -90, -606, -170, -566); cr.close_path(); vol(cr, (34, 36, 80), 10); linea(cr, [(-150, -580), (0, -616), (150, -580)], 9, AMARILLO, curva=True); elipse(cr, 40, -640, 22, 22); vol(cr, BLANCO, 6); elipse(cr, 40, -640, 9, 9); plano(cr, ROJO)
        for sg in (-1, 1): caja(cr, sg * 74 - 34, -420, 68, 24, 12); vol(cr, AMARILLO, 6); [linea(cr, [(sg * 74 - 26 + i * 13, -398), (sg * 74 - 28 + i * 13, -376)], 5, AMARILLO) for i in range(5)]
def gobernador(cr, x, y, e, expr="enfado", mira=(0, 0), t=0.0, **k): persona(cr, x, y, e, expr, mira, t, pelo=(90, 50, 40), gorro="chistera", cg=(70, 36, 90), ropa=(140, 50, 110), bigote=True, ancho=1.3, **k)
def tabla_txt(cr, s, x, y, w, h, tam, r=0.0, k=1.0):
    if k <= 0: return
    with en(cr, x, y, rebote(k), r): caja(cr, -w / 2, -h / 2, w, h, 12); vol(cr, (255, 238, 200), 9); [texto(cr, z, 0, (j - (len(s) - 1) / 2) * tam * 1.25, tam, "billete", INK, borde=0, fondo=0, maxw=w * .88) for j, z in enumerate(s)]
def barrilito(cr, x, y, e, txt, c=(150, 40, 80), r=0.0):
    with en(cr, x, y, e, r): barril(cr, 0, 0, 1, c); texto(cr, txt, 0, -98, 46, "billete", BLANCO, fondo=.05, maxw=140)
def bandada(cr, x, y, t, n=4):
    for i in range(n): a = 18 * math.sin(t * 7 + i); linea(cr, [(x + i * 70 - 28, y + i % 2 * 34 - a), (x + i * 70, y + i % 2 * 34), (x + i * 70 + 28, y + i % 2 * 34 - a)], 8, BLANCO, curva=True)

def mar_adentro(cr, t, m, k, gente, exprs, poses=("normal",), yo=None, x=960, y=800, e=.95, amp=16, vela=True, hz=430, s=1, eg=.62, hund=70, extra=None, antes=None, x0=-560, x1=560, r=None):
    """Plano de la balsa: cielo, olas detrás, balsa, gente, tú y la ola de delante que os llega a las piernas."""
    cielo(cr, m, hz, dx=-30 * k); ola(cr, hz + 110, t, m, amp * .6, 0, 420); ola(cr, hz + 210, t, m, amp * .9, 2, 380)
    if antes: antes(cr)
    rr = (.012 if amp < 25 else .05) * math.sin(t * 1.1) if r is None else r; yy = y + amp * .6 * math.sin(t * 1.4)
    balsa(cr, x, yy, e, rr, vela)
    with en(cr, x, yy, e, rr):
        if gente: masa(cr, x0, x1, 10, eg, t, gente, exprs, poses, s)
        if yo: yo(cr)
    if extra: extra(cr)
    ola(cr, y + hund, t, m, amp, 4, 520); ola(cr, y + hund + 110, t, m, amp * 1.2, 1, 640)

# =================== INTRO ===================
@esc_
def cuerda(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.05, 960, 620, .16):
            cielo(cr, "tormenta"); ola(cr, 560, t, "tormenta", 24); cabo(cr, (1980, 330), (1010, 560), 90, 46, t)
            with en(cr, 760, 1010, 1.25, .04 * math.sin(t * 2)): tique(cr, 0, 0, 1, "susto" if k > .3 else "normal", (.8, -.2), t, mi=(150, -330), md=(200, -365), gi="agarra", gd="agarra", sombra_=False)
            ola(cr, 900, t, "tormenta", 26, 3); lluvia(cr, t, 40)
        if u < 2.2: flecha(cr, 1330, 220, 1220, 470, .3, 40, k=(u - .5) / .5)
    elif i == 1:
        with cam(cr, k, 1.0, 960, 620, .05):
            def det(c): [bote(c, 1860 - j * 190, 575 + j * 16, .3 + j * .03, t, 4, ("normal",), ((226, 90, 60), (60, 150, 190), (250, 190, 60))[j]) for j in range(3)]; bote(c, 1300, 620, .5, t, 3, ("normal",), jefe=True); cabo(c, (1180, 620), (900, 770), 50, 14, t)
            mar_adentro(cr, t, "ocaso", k, 13, ("susto", "normal", "duda"), ("normal", "abraza"), lambda c: tique(c, 440, 40, .74, "susto", (.7, -.4), t, mi=(-150, -330), md=(180, -480), gd="señala", ad=-.4, sombra_=False), x=560, y=850, e=.82, antes=det)
        if u > 1.0: vivos(cr, 147, u)
    else:
        with cam(cr, k, 1.06, 1000, 520, .12):
            cielo(cr, "ocaso"); ola(cr, 620, t, "ocaso", 18); capitan(cr, 1460, 1060, 1.25, "picaro", (-.8, .2), t, flip=True, mi=(-120, -240), md=(200, -330 - 14 * math.sin(t * 5)), gd="agarra")
            cabo(cr, (1180, 640), (-60, 760), 60, 40, t); ola(cr, 960, t, "ocaso", 20, 2)
            for j in range(3): gotas(cr, 1180, 560, t + j, 3, 1.0)

@esc_
def cifras(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 900, 640, .1):
            mar_adentro(cr, t, "dia", k, 7, ("agotado",), ("caido", "saluda", "caido"), lambda c: tique(c, 60, 30, .74, "agotado", (.8, -.3), t, md=(170, -540 + 20 * math.sin(t * 6)), sombra_=False), x=820, x0=-420, x1=420, antes=lambda c: fragata(c, 1650, 520, .26, 0, -1))
        vivos(cr, 15, u, 147)
    elif i == 1:
        with cam(cr, k, 1.03, 960, 600):
            cielo(cr, "ocaso"); ola(cr, 700, t, "ocaso", 14)
            for j, (s_, x, c) in enumerate((("HAMBRE", 500, (240, 150, 60)), ("SED", 1420, (90, 180, 240)))):
                y = 470 + 14 * math.sin(t * 2 + j)
                with en(cr, x, y, rebote((u - .5 - j * .5) / .4) if u > .5 + j * .5 else 0, .04 * math.sin(t * 2 + j)):
                    suave(cr, [(-190, 170), (-200, -120), (-90, -230), (90, -230), (200, -120), (190, 170), (100, 120), (0, 180), (-100, 120)]); vol(cr, c, 12); ojos(cr, 0, -70, 44, "chulo", (0, .3), t, c); boca(cr, 0, 30, 46, "picaro", t); texto(cr, s_, 0, 260, 90, "billete", BLANCO)
            tique(cr, 960, 1060, .8, "duda", (.3 * math.sin(t * 2), -.6), t, mi=(-120, -300), md=(70, -470), sombra_=False); ola(cr, 990, t, "ocaso", 14, 2)
    else:
        with cam(cr, k, 1.04, 1000, 560, .08):
            capa(cr, cielo_mar, 470, "dia", blur=3); capa(cr, cubierta, 760)
            with en(cr, 1240, 470, 1, .02): caja(cr, -470, -330, 940, 640, 20); vol(cr, (50, 90, 80), 14)
            for j in range(13):
                a = clamp((u - .3 - j * .12) / .25); h = (40, 130, 24, 20, 40, 16, 12, 24, 0, 0, 0, 0, 0)[j]
                if a > 0: caja(cr, 830 + j * 62, 720 - 70 - h * 2.6 * a, 44, h * 2.6 * a + 8, 6); vol(cr, ROJO if j < 2 else (255, 206, 90), 6)
            texto(cr, "NOCHE A NOCHE", 1240, 230, 72, "billete", BLANCO, fondo=.06)
            tique(cr, 480, 1000, 1.0, "enfado" if k > .5 else "normal", (.7, -.2), t, md=(230, -440 + 14 * math.sin(t * 4)), gd="señala", ad=-.2)

# =================== EL VIAJE ===================
def f_puerto(cr):
    cielo_mar(cr, 560, "dia")
    for j in range(8): x = -60 + j * 270; h = 230 + (j * 71) % 130; caja(cr, x, 560 - h, 240, h + 40, 6); vol(cr, ((255, 214, 150), (250, 170, 130), (240, 236, 220), (190, 214, 236))[j % 4], 8); poli(cr, [(x - 14, 560 - h), (x + 120, 560 - h - 90), (x + 254, 560 - h)]); vol(cr, (90, 100, 160), 8); [(caja(cr, x + 36 + a * 100, 590 - h + b * 90, 56, 62, 6), vol(cr, (120, 190, 230), 6)) for a in range(2) for b in range(2)]
    cr.rectangle(-W, 590, 3 * W, 3 * H); vol(cr, (20, 150, 220), 0, som=0, brillo=False)
def muelle(cr):
    cr.rectangle(-W, 860, 3 * W, H); vol(cr, (220, 170, 120), 10, som=.1, brillo=False); [linea(cr, [(-200 + j * 190, 866), (-400 + j * 230, H * 1.2)], 6, osc((220, 170, 120), .4), .7) for j in range(13)]
@esc_
def puerto(cr, t, i, u, k):
    if i < 2:
        with cam(cr, k, 1.02, 1000 if i == 0 else 700, 560, .07):
            capa(cr, f_puerto, dx=-10 * k); fragata(cr, 1230, 760 + 8 * math.sin(t * 1.3), .95, .008 * math.sin(t)); ola(cr, 830, t, "dia", 10); capa(cr, muelle)
            if i == 0:
                tique(cr, 330 + 230 * ease(k), 1010, .95, "feliz", (.6, -.5), t, **(paso(t * 7) if k < .8 else {})); per(cr, 8, 1640, 1000, .8, "feliz", "saluda", -6); barril(cr, 1420, 960, .8)
                for j in range(2): caja(cr, 60 + j * 40, 900 - j * 70, 170, 90, 10); vol(cr, (180, 110, 60), 8)
            else:
                for j in range(6): x = -140 + (u * 150 + j * 210) % 1500; per(cr, (0, 2, 4, 8, 6, 1)[j], x, 1000 + 12 * abs(math.sin(t * 7 + j)) * -1, .72, "normal", "normal", 7)
                gobernador(cr, 1560, 1020, .95, "enfado", (-.6, -.2), t, md=(170, -380 + 30 * math.sin(t * 9)), gd="señala", ad=-.8, mi=(-140, -250)); bocadillo(cr, "¡VAMOS, VAMOS!", 1420, 260, 64, (u - 2.2) / .3, (100, 130))
        if i == 0: rot(cr, "1816", u, .5, 500, 170, 130)
        else: rot(cr, "400 PERSONAS", u, .5, 560, 160, 90)
    else:
        with cam(cr, k, 1.02, 960, 600):
            cielo(cr, "dia", 470, dx=-20 * k)
            for j, (x, y, e) in enumerate(((1640, 610, .3), (1180, 640, .36), (700, 700, .46))): fragata(cr, x + 60 * k, y + 5 * math.sin(t * 1.3 + j), e, .01 * math.sin(t + j))
            ola(cr, 740, t, "dia", 14); fragata(cr, 420 + 90 * k, 960 + 8 * math.sin(t), .72, .012 * math.sin(t * 1.1)); ola(cr, 1000, t, "dia", 20, 2); bandada(cr, 900 + 80 * k, 230, t)
        rot(cr, "4 BARCOS", u, .4, 1330, 170, 100)

@esc_
def capitan_(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 520, .14):
            capa(cr, cielo_mar, 470, "dia", blur=3, dx=-14 * k); capa(cr, cubierta, 760); capitan(cr, 1080, 1010, 1.15, "chulo", (-.3, 0), t, mi=(-90, -300), md=(100, -290), gi="puño", gd="puño"); tique(cr, 470, 1000, .85, "duda", (.8, -.2), t)
            with en(cr, 1640, 900, .9): barril(cr, 0, 60, 1)
        rot(cr, "CHAUMAREYS", u, .7, 700, 130, 80)
    elif i == 1:
        with cam(cr, k, 1.03, 960, 560):   # el timón cubierto de telarañas y un cangrejo encima
            capa(cr, cielo_mar, 470, "dia", blur=3); capa(cr, cubierta, 760); X, Y = 760, 560
            with en(cr, X, Y, 1.15, .25 * math.sin(t * .9)):
                for j in range(8): a = j * TAU / 8; tubo(cr, [(0, 0), (math.cos(a) * 150, math.sin(a) * 150), (math.cos(a) * 300, math.sin(a) * 300)], 26, MAD, 7)
                elipse(cr, 0, 0, 220, 220); col(cr, INK); cr.set_line_width(54); cr.stroke(); elipse(cr, 0, 0, 220, 220); col(cr, MAD); cr.set_line_width(36); cr.stroke(); elipse(cr, 0, 0, 50, 50); vol(cr, AMARILLO, 9)
                for r in (110, 150, 185): linea(cr, [(math.cos(a) * r, math.sin(a) * r) for a in [q * TAU / 16 for q in range(-1, 6)]], 5, BLANCO, .8)
                [linea(cr, [(0, 0), (math.cos(a) * 200, math.sin(a) * 200)], 4, BLANCO, .8) for a in [q * TAU / 16 for q in range(-1, 6)]]
            capitan(cr, 1370, 1020, 1.05, "duda" if k < .5 else "susto", (-.8, 0), t, flip=True, md=(210, -400 + 20 * math.sin(t * 5)), gd="señala", ad=-.1)
            polvo(cr, 760, 850, (u * .5) % 1, 1.6)
        rot(cr, "20 AÑOS SIN NAVEGAR", u, 1.6, 860, 130, 76)
    else:
        with cam(cr, k, 1.03, 960, 560, .08):
            capa(cr, salon, 780, (60, 70, 170)); persona(cr, 640, 990, 1.0, "feliz", (.7, 0), t, pelo=(240, 236, 240), peinado="rizos", ropa=(70, 100, 210), ancho=1.5, md=(210, -380 + 10 * math.sin(t * 3)), gd="agarra")
            poli(cr, [(560, 410), (550, 310), (600, 360), (640, 290), (680, 360), (730, 310), (720, 410)]); vol(cr, AMARILLO, 8)
            with en(cr, 930, 600 + 8 * math.sin(t * 3), .28, .1): fragata(cr, 0, 0, 1)
            capitan(cr, 1340, 990, 1.0, "feliz", (-.8, 0), t, flip=True, md=(230, -390), mi=(-140, -250)); [(elipse(cr, 300 + j * 230 + 30 * math.sin(t + j), (u * 180 + j * 190) % 900, 14, 14), vol(cr, (ROJO, AMARILLO, BLANCO)[j % 3], 5)) for j in range(8)]
        rot(cr, "ENCHUFADO", u, 1.8, 960, 150, 100)
sc_capitan = sc_capitan_

@esc_
def richefort(cr, t, i, u, k):
    if i < 2:
        with cam(cr, k, 1.04, 960, 580, .08):
            capa(cr, cielo_mar, 470, "dia", blur=3); capa(cr, cubierta, 760)
            with en(cr, 960, 860, 1, .01 * math.sin(t)):
                sombra(cr, 0, 130, 380); [(caja(cr, q, -10, 34, 150, 6), vol(cr, osc(MAD, .2), 7)) for q in (-270, 236)]; poli(cr, [(-330, -60), (330, -60), (380, 20), (-380, 20)]); vol(cr, MAD, 9); poli(cr, [(-280, -52), (280, -52), (320, 8), (-320, 8)]); vol(cr, (255, 236, 190), 6); suave(cr, [(-60, -46), (60, -48), (110, -20), (40, 2), (-80, 0)]); vol(cr, (170, 210, 120), 5)
                linea(cr, [(-250, -10), (-120, -36), (lerp(-120, 40, k), lerp(-36, -20, k))], 9, ROJO)
            persona(cr, 620, 990, .92, "chulo" if i == 0 else "feliz", (.6, .1), t, pelo=(170, 90, 40), peinado="largo", ropa=(110, 170, 80), gafas=True, md=(200, -330 + 16 * math.sin(t * 4)), gd="señala", ad=.5, mi=(-130, -300))
            capitan(cr, 1310, 990, .92, "feliz", (-.8, 0), t, flip=True, mi=(-120, -260), md=(130, -300))
            if i == 1:
                per(cr, 5, 1660, 1010, .85, "enfado", "alto" if int(u * 2) % 2 else "saluda", -7); per(cr, 0, 240, 1010, .85, "enfado", "saluda", 7); bocadillo(cr, "¡MÁS AL OESTE!", 1560, 230, 60, (u - .4) / .3, (90, 130)); bocadillo(cr, "¡QUE NO!", 320, 260, 60, (u - 1.0) / .3, (-40, 130))
            else: tique(cr, 220, 1010, .75, "duda", (.8, 0), t)
        if i == 0: rot(cr, "UN PASAJERO", u, .8, 760, 140, 90)
    else:
        with cam(cr, k, 1.02, 1100, 600, .06):
            cielo(cr, "ocaso", 480, dx=-50 * k); [fragata(cr, 700 - 160 * k - j * 170, 600 - j * 14, .22 - j * .03, 0) for j in range(3)]; ola(cr, 650, t, "ocaso", 14)
            fragata(cr, 1080 + 260 * k, 910, .82, -.03 + .015 * math.sin(t * 1.3)); [espuma(cr, 1560 + 260 * k, 960, (u + j * .45) % .9, .8) for j in range(2)]; ola(cr, 960, t, "ocaso", 24, 2, v=3)
            tique(cr, 260, 1200, .75, "susto", (-.6, -.4), t, mi=(-190, -520 + 14 * math.sin(t * 6)), sombra_=False)
        if u > 1.8: bocadillo(cr, "¡ADIÓS!", 560, 330, 60, (u - 1.8) / .3, (-120, 180))

# =================== LA TRAMPA ===================
def f_banco(cr):
    cielo_mar(cr, 330, "dia"); g = np.random.default_rng(4); gr = cairo.LinearGradient(0, 330, 0, H); [gr.add_color_stop_rgb(q, *[z / 255 for z in c]) for q, c in ((0, (90, 220, 230)), (1, (16, 90, 170)))]; cr.rectangle(-W, 330, 3 * W, 2 * H); cr.set_source(gr); cr.fill()
    suave(cr, [(-300, 1400), (-300, 1010), (200, 1000), (620, 940), (880, 660), (1040, 440), (1300, 402), (1800, 412), (2300, 390), (2300, 1400)]); vol(cr, (246, 206, 124), 12, som=.25)
    for j in range(60): x = g.uniform(1000, 1950); y = g.uniform(620, 1060); elipse(cr, x, y, 9, 6); plano(cr, (214, 160, 80), 0, .7)
    for j in range(9): x = 60 + j * 90; tubo(cr, [(x, 1010), (x + 20, 950), (x - 6, 900)], 12, (60, 180, 100), 5)
@esc_
def nube_(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 960, 560, .06):
            capa(cr, f_banco); fragata(cr, 300 + 260 * ease(k), 336 + 6 * math.sin(t * 1.5), .4, .01 * math.sin(t)); ola(cr, 352, t, "dia", 7, a=.12)
            ojos(cr, 1450, 620, 46, "picaro", (-.9, -.6), t, (246, 206, 124)); boca(cr, 1450, 730, 60, "picaro", t)
            for j in range(5): x = 200 + (u * 60 + j * 170) % 800; y = 560 + 60 * math.sin(j * 2) + 10 * math.sin(t * 3 + j); suave(cr, [(x - 40, y), (x, y - 22), (x + 40, y), (x, y + 22)]); vol(cr, (255, 150, 80), 6); poli(cr, [(x - 34, y), (x - 66, y - 20), (x - 66, y + 20)]); vol(cr, (255, 120, 60), 5)
        rot(cr, "BANCO DE ARGUIN", u, 1.6, 1380, 200, 84); flecha(cr, 1180, 270, 1240, 460, -.3, 38, k=(u - 2) / .5)
    else:
        with cam(cr, k, 1.03, 1100, 480, .1):
            cielo(cr, "dia", 560); a = ease((u - 2.6) / .8)
            with en(cr, 1330 + 10 * math.sin(t), 440, 1.0):
                nube(cr, 0, 10, 2.0); nube(cr, -160, 60, 1.3); nube(cr, 200, 70, 1.4)
                if a < 1: cr.push_group(); suave(cr, [(-330, 130), (-250, -20), (-120, -120), (60, -150), (240, -60), (340, 130)]); vol(cr, (190, 150, 110), 10); suave(cr, [(-130, -112), (60, -150), (150, -100), (0, -80)]); vol(cr, (120, 190, 90), 7); cr.pop_group_to_source(); cr.paint_with_alpha(1 - a)
                else: ojos(cr, 10, 0, 34, "picaro", (-.7, .3), t, BLANCO); boca(cr, 10, 70, 36, "picaro", t)
            ola(cr, 640, t, "dia", 12); capa(cr, cubierta, 860)
            persona(cr, 640, 1080, .95, "chulo" if a < .5 else "susto", (.8, -.4), t, pelo=(170, 90, 40), peinado="largo", ropa=(110, 170, 80), gafas=True, md=(210, -470), gd="señala", ad=-.3, sombra_=False); tique(cr, 280, 1080, .8, "duda" if a < .5 else "susto", (.8, -.4), t, sombra_=False)
        if u < 2.6: rot(cr, "EL CABO", u, .5, 1330, 170, 90)
        else: rot(cr, "¡UNA NUBE!", u, 3.2, 1330, 170, 90)
sc_nube = sc_nube_

@esc_
def sonda(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 640, .08):
            cielo(cr, "verde", 380); ola(cr, 470, t, "verde", 14)
            for j in range(7): x = (120 + j * 290 - u * 50) % 2050 - 60; y = 560 + (j % 3) * 110 + 8 * math.sin(t * 2 + j); suave(cr, [(x - 90, y), (x - 30, y - 26), (x + 40, y - 6), (x + 100, y - 22), (x + 60, y + 24), (x - 40, y + 20)]); vol(cr, (50, 140, 70), 7)
            for j in range(3): q = (u * .7 + j * .33) % 1; x = 700 + j * 330; y = 700 - 220 * math.sin(q * TAU / 2); (suave(cr, [(x - 44, y), (x, y - 26), (x + 44, y), (x, y + 26)]), vol(cr, (255, 160, 70), 7), poli(cr, [(x - 36, y), (x - 74, y - 24), (x - 74, y + 24)]), vol(cr, (255, 120, 60), 6), ojos(cr, x + 16, y - 6, 9, "susto", (0, 0), t, (255, 160, 70)))
            ola(cr, 780, t, "verde", 18, 2); capa(cr, borda); tique(cr, 1500, 1190, 1.0, "susto", (-.7, .5), t, flip=False, mi=(-170, -360), md=(-60, -350), sombra_=False)
        rot(cr, "2 DE JULIO", u, .4, 620, 150, 96)
    elif i == 1:
        with cam(cr, k, 1.02, 900, 600, .08, 0):
            capa(cr, f_banco); fragata(cr, 760, 336 + 6 * math.sin(t * 1.5), .5); y = lerp(360, 760, ease((u - .6) / 1.8)); cabo(cr, (560, 300), (560, y), 0, 10, t)
            with en(cr, 560, y + 30): poli(cr, [(-18, -36), (18, -36), (34, 40), (-34, 40)]); vol(cr, METAL, 7)
            for j in range(6): yy = 400 + j * 70; linea(cr, [(480, yy), (520, yy)], 8, BLANCO)
            ola(cr, 352, t, "dia", 7, a=.12); per(cr, 5, 560, 280, .22, "susto", "alto"); ojos(cr, 1450, 620, 46, "chulo", (-.9, -.2), t, (246, 206, 124)); boca(cr, 1450, 730, 60, "picaro", t)
        rot(cr, "¡33 METROS!", u, 4.2 if k < 2 else 0, 440, 900, 76)
    else:
        with cam(cr, k, 1.08, 960, 600, .06, .05 * math.sin(t * 2)):
            capa(cr, cielo_mar, 470, "dia", blur=2, dx=-60 * k); capa(cr, cubierta, 760)
            with en(cr, 860, 640, .9, -3 * u): [tubo(cr, [(0, 0), (math.cos(a) * 130, math.sin(a) * 130), (math.cos(a) * 270, math.sin(a) * 270)], 26, MAD, 7) for a in [j * TAU / 8 for j in range(8)]]; elipse(cr, 0, 0, 190, 190); col(cr, INK); cr.set_line_width(50); cr.stroke(); elipse(cr, 0, 0, 190, 190); col(cr, MAD); cr.set_line_width(32); cr.stroke()
            capitan(cr, 1330, 1000, 1.05, "panico", (-.7, 0), t, mi=(-190, -480 + 40 * math.sin(t * 12)), md=(190, -480 - 40 * math.sin(t * 12))); tique(cr, 380, 1000, .9, "panico", (.7, 0), t, mi=(-160, -450), md=(160, -450), incl=.1); gotas(cr, 1330, 380, t, 4, 1.4)
        rot(cr, "¡GIRAD!", u, .1, 900, 150, 120)
def borda(cr):
    for j in range(-1, 21): caja(cr, j * 100 + 20, 900, 34, 260, 12); vol(cr, osc(MAD, .12), 7)
    cr.rectangle(-W, 870, 3 * W, 46); vol(cr, cla(MAD, .1), 9, som=.2)

@esc_
def encalla(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 1050, 460, .1):
            capa(cr, f_banco); c = 3.2; s_ = clamp((u - c) / .3); x = lerp(300, 1240, clamp(u / c)); fragata(cr, x + (10 * math.sin(u * 60) * math.exp(-3 * (u - c)) if u > c else 0), lerp(340, 350, s_), .55, -.1 * s_, velas=True); ola(cr, 356, t, "dia", 7, a=.12)
            if u > c: polvo(cr, 1260, 420, clamp((u - c) / .9), 3.0, (255, 226, 160)); texto(cr, "¡CRAAAC!", 560, 200, 130, "billete", AMARILLO, giro=-.08) if u < c + 2.4 else None
            ojos(cr, 1480, 640, 46, "feliz" if u > c else "picaro", (-.9, -.5), t, (246, 206, 124)); boca(cr, 1480, 750, 60, "feliz", t)
    else:
        with cam(cr, k, 1.02, 960, 560, .05):
            capa(cr, f_banco); y = lerp(0, 60, ease((u - 2.5) / 3)); cr.rectangle(-W, 330, 3 * W, y); plano(cr, (150, 214, 245)); fragata(cr, 1240, 350, .55, -.1); ola(cr, 340 + y, t, "dia", 8, a=.1)
            with en(cr, 330, 640, 1): caja(cr, -70, -300, 140, 600, 20); vol(cr, (255, 240, 206), 10); [linea(cr, [(-70, -250 + j * 90), (-20, -250 + j * 90)], 8) for j in range(7)]; q = lerp(-210, 170, ease((u - 2.5) / 3)); poli(cr, [(90, q), (170, q - 40), (170, q + 40)]); vol(cr, ROJO, 8); linea(cr, [(-70, q), (80, q)], 12, ROJO)
            texto(cr, "MAREA", 330, 280, 70, "billete", BLANCO); tique(cr, 700, 1050, .7, "panico", (.7, -.6), t, mi=(-150, -470), md=(150, -480), sombra_=True)

def canon(cr, x, y, e, r=0.0, expr="normal", t=0.0):
    with en(cr, x, y, e, r):
        sombra(cr, 0, 6, 170); poli(cr, [(-150, -30), (-130, -110), (90, -90), (120, -30)]); vol(cr, (170, 60, 50), 8); cr.move_to(-170, -170); cr.line_to(190, -150); cr.line_to(190, -86); cr.line_to(-170, -76); cr.curve_to(-210, -90, -210, -156, -170, -170); cr.close_path(); vol(cr, (70, 70, 100), 10); caja(cr, 172, -160, 36, 84, 10); vol(cr, (90, 90, 124), 8); elipse(cr, -212, -122, 20, 20); vol(cr, (90, 90, 124), 7)
        [(elipse(cr, q, -20, 34, 34), vol(cr, MAD, 8)) for q in (-100, 80)]; ojos(cr, -50, -134, 16, expr, (.4, 0), t, (70, 70, 100))
@esc_
def canones(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 620, .05):
            capa(cr, cielo_mar, 470, "ocaso", blur=2); capa(cr, cubierta, 760); [canon(cr, 300 + j * 420, 860 + (j % 2) * 120, .95, 0, "normal", t + j) for j in range(4)]
            tique(cr, 1120, 1040, .82, "agotado", (-.7, .2), t, mi=(-190, -300), md=(-150, -260), incl=-.16 + .03 * math.sin(t * 5)); gotas(cr, 1090, 560, t, 3)
        rot(cr, "14 × 3 TONELADAS", u, 1.4, 860, 150, 88)
    elif i == 1:
        with cam(cr, k, 1.04, 960, 600, .08):
            capa(cr, cielo_mar, 470, "ocaso", blur=2); capa(cr, cubierta, 760); canon(cr, 1060, 960, 1.5, 0, "feliz", t); capitan(cr, 1200, 940, 1.0, "enfado", (-.6, 0), t, mi=(-190, -200), md=(-40, -190), incl=-.12); per(cr, 2, 480, 1010, .95, "enfado", "empuja", 7, .03 * math.sin(t * 6)); per(cr, 0, 300, 1030, .95, "enfado", "empuja", 7, .03 * math.sin(t * 6 + 1))
        if u > 2.6: bocadillo(cr, "¡SON MÍOS!", 1560, 270, 74, (u - 2.6) / .3, (-140, 130))
        rot(cr, "42 TONELADAS", u, .7, 700, 140, 88)
    else:
        with cam(cr, k, 1.12, 1240, 420, .2): capa(cr, f_banco); fragata(cr, 1240, 350 + 26 * ease(k), .55, -.1 - .04 * k); ola(cr, 352, t, "dia", 7, a=.12); linea(cr, [(1000, 440), (1120, 406), (1400, 398), (1580, 412)], 9, curva=True); ojos(cr, 1360, 560, 36, "feliz", (0, 0), t, (246, 206, 124)); boca(cr, 1360, 640, 44, "feliz", t); polvo(cr, 1080, 430, (u * .6) % 1, .8, (255, 226, 160))

@esc_
def seis(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 960, 600):
            cielo(cr, "dia", 400); ola(cr, 480, t, "dia", 12); CC = ((226, 90, 60), (60, 150, 190), (250, 190, 60), (120, 190, 90), (190, 90, 170), (240, 140, 70))
            for j in range(6):
                if u > .7 + j * .3: bote(cr, 380 + (j % 3) * 560, 610 + (j // 3) * 250, .62 * rebote((u - .7 - j * .3) / .4), t, 0, c=CC[j], rema=False); texto(cr, str(j + 1), 380 + (j % 3) * 560, 610 + (j // 3) * 250, 70, "billete", BLANCO)
            ola(cr, 960, t, "dia", 16, 2)
        if u > 3.2: rot(cr, "250 DE 400", u, 3.2, 900, 170, 110)
    else:
        with cam(cr, k, 1.03, 960, 620):
            cielo(cr, "dia", 470); suave(cr, [(1500, 640), (1560, 500), (1760, 440), (2100, 430), (2300, 640)]); vol(cr, (246, 200, 120), 10); palmera(cr, 1760, 520, .5); fragata(cr, 190, 640, .42, -.08); ola(cr, 610, t, "dia", 12)
            f = u * .45 % 2; q = f if f < 1 else 2 - f; bote(cr, lerp(480, 1440, ease(q)), 700, .55, t, 4 if f < 1 else 1, ("feliz",), ex=1 if f < 1 else -1); [linea(cr, [(520 + j * 100, 800 + 16 * math.sin(j)), (570 + j * 100, 800 + 16 * math.sin(j + .5))], 12, BLANCO, .9) for j in range(10)]; ola(cr, 860, t, "dia", 16, 2); tique(cr, 960, 1230, .66, "feliz", (.4 * math.sin(t), -.7), t, md=(150, -520), gd="señala", ad=-1.2, sombra_=False)
        rot(cr, "2 VIAJES", u, 2.4, 960, 160, 110)

@esc_
def maquina(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 640):
            cielo(cr, "dia", 430); fragata(cr, 1420, 560, .7, -.08); ola(cr, 620, t, "dia", 10); balsa(cr, 860, 860 + 5 * math.sin(t * 1.3), 1.0, 0, False)
            for j, x in enumerate((360, 760, 1300)):
                a = abs(math.sin(t * 5 + j)); per(cr, (2, 7, 4)[j], x, 880, .7, "enfado", "sable" if a > .5 else "empuja", 3)
                with en(cr, x + 130, 880 - 330 + 160 * (1 - a), .8, .5 - 1.3 * a): caja(cr, -8, -10, 16, 130, 5); vol(cr, MAD, 6); caja(cr, -44, -46, 88, 44, 8); vol(cr, METAL, 7)
                if a < .15: polvo(cr, x + 150, 800, .4, .6)
            ola(cr, 960, t, "dia", 14, 2)
    else:
        with cam(cr, k, 1.02, 960, 640):
            cielo(cr, "ocaso", 400); ola(cr, 520, t, "ocaso", 10); balsa(cr, 960, 760, 1.06, 0, True); ola(cr, 890, t, "ocaso", 12, 2); flecha(cr, 960, 1000, 200, 1000, 0, 26, k=(u - .3) / .5); flecha(cr, 960, 1000, 1720, 1000, 0, 26, k=(u - .3) / .5)
            tique(cr, 520, 780, .7, "susto", (.6, -.6), t, md=(160, -430), sombra_=False)
        rot(cr, "20 × 7 METROS", u, .8, 600, 150, 96); u > 3 and bocadillo(cr, "«LA MÁQUINA»", 1500, 250, 66, (u - 3) / .3, (-200, 170))

@esc_
def temporal(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.08, 960, 560, .06, .03 * math.sin(t * 1.7)):
            cielo(cr, "tormenta", 430); ola(cr, 520, t, "tormenta", 40, 0, 500, v=2.4); fragata(cr, 960, 700, .95, -.14 + .05 * math.sin(t * 1.6), velas=False); grietas(cr, 1010, 690, 170, 9, 3, clamp((u - 2.5) / .6)); ola(cr, 800, t, "tormenta", 50, 2, 600, v=2.6); [espuma(cr, 500 + j * 420, 800, (u * .8 + j * .3) % 1, 1.6) for j in range(3)]; lluvia(cr, t); rayo(cr, t, u % 2.6, 420 if u < 2.6 else 1500)
        if u > 3: texto(cr, "¡CREC!", 1420, 300, 130, "billete", AMARILLO, giro=.08)
    else:
        with cam(cr, k, 1.09, 960, 600, .05, .035 * math.sin(t * 2)):
            capa(cr, f_tormenta, 470); capa(cr, cubierta, 760)
            for j in range(6): d_ = 1 if j % 2 else -1; x = ((u * 330 + j * 370) % 2300 - 180); x = x if d_ > 0 else W - x; per(cr, (0, 2, 8, 6, 4, 5)[j], x, 960 + 30 * (j % 3) - 24 * abs(math.sin(t * 9 + j)), .85, "panico", "alto", 7, .08 * math.sin(t * 9 + j), d_)
            tique(cr, 960, 1040, .95, "panico", (.7 * math.sin(t * 3), 0), t, mi=(-150, -470), md=(150, -470)); lluvia(cr, t); rayo(cr, t, u, 1500, 1.4)
        rot(cr, "¡TODOS FUERA!", u, .5, 900, 150, 104)

@esc_
def reparto(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 1000, 640):
            cielo(cr, "tormenta", 430); ola(cr, 560, t, "tormenta", 20); bote(cr, 1040, 800, 1.35, t, 3, ("normal", "chulo"), rema=False, s=5); gobernador(cr, 960, 850, .72, "chulo", (-.6, 0), t, sombra_=False); per(cr, 8, 1240, 860, .64, "normal", "normal", -4); spr(cr, _bote, ((226, 90, 60),), 1040, 800 + 7 * math.sin(t * 1.8 + 1040), 1.35, .03 * math.sin(t * 1.5 + 1040), 1, (760, 240, 380, 130), .9)
            for j in range(3): caja(cr, 1250 + j * 40, 640 - j * 50, 120, 70, 10); vol(cr, (180, 110, 60), 7)
            ola(cr, 900, t, "tormenta", 20, 2); tique(cr, 260, 1130, .9, "duda", (.8, -.4), t, md=(170, -520), sombra_=False)
        rot(cr, "BOTES", u, .4, 980, 150, 110)
    elif i == 1:
        with cam(cr, k, 1.02, 960, 640): mar_adentro(cr, t, "tormenta", k, 17, ("susto", "duda", "normal"), ("normal", "abraza"), lambda c: (per(c, 8, 250, 34, .62, "susto", "abraza"), tique(c, -40, 60, .72, "susto", (0, .4), t, mi=(-120, -330), md=(120, -330), sombra_=False)), amp=18)
        vivos(cr, 147, u)
    else:
        with cam(cr, k, 1.04, 960, 520, .1):
            cielo(cr, "tormenta", 470); ola(cr, 560, t, "tormenta", 18); capa(cr, borda, dy=-60)
            for j in range(6): per(cr, (1, 7, 2, 4, 6, 3)[j], 330 + j * 250, 1090, .8, ("chulo", "normal", "feliz")[j % 3], ("saluda", "normal", "abraza")[j % 3], 0, .03 * math.sin(t * 2 + j))
            capa(cr, borda, dy=60); lluvia(cr, t, 40, .4)
        rot(cr, "SE QUEDAN 17", u, .5, 900, 150, 104)

# =================== LA BALSA ===================
@esc_
def metro(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.08, 960, 780, .12):
            cielo(cr, "dia", 330); ola(cr, 420, t, "dia", 12); h = 60 * rebote(clamp((u - 1.0) / .5)); balsa(cr, 960, 800 + h, 1.25, .02 * math.sin(t * 3), False); tique(cr, 960, 850 + h, 1.05, "susto" if u > 1.1 else "duda", (0, .7), t, pd=(80, 0 if u > .8 else -90), mi=(-190, -420), md=(190, -420), sombra_=False); espuma(cr, 960, 900, u - 1.0, 2); ola(cr, 890, t, "dia", 14, 2)
        if .9 < u < 2.6: texto(cr, "¡GLUP!", 1350, 280, 120, "billete", AMARILLO, giro=.06)
    elif i == 1:
        with cam(cr, k, 1.02, 960, 640, .08): mar_adentro(cr, t, "dia", k, 15, ("susto", "panico", "duda"), ("abraza", "alto", "normal"), lambda c: tique(c, 0, 90, .82, "susto", (0, .6), t, mi=(-170, -400), md=(170, -400), sombra_=False), hund=-40, amp=14)
        rot(cr, "HASTA LA CINTURA", u, 2.0, 1000, 140, 80)
    else:
        with cam(cr, k, 1.03, 960, 560):   # vista desde arriba: la rejilla de la balsa con una cabeza por casilla
            cr.rectangle(-W, -H, 3 * W, 3 * H); vol(cr, (20, 150, 220), 0, som=0, brillo=False); [linea(cr, [(x, y + 10 * math.sin(t * 2 + x)), (x + 90, y + 10 * math.sin(t * 2 + x + 1))], 8, BLANCO, .35) for x in range(0, W, 210) for y in range(60, H, 150)]
            [(caja(cr, 200, 330 + j * 74, 1520, 66, 20), vol(cr, mez(MAD, (160, 90, 60), j % 3 * .3), 8)) for j in range(7)]; n = int(147 * clamp(u / 2.6)); cs = [AZ, RJ, (240, 236, 220), (120, 90, 60), (60, 150, 140)]; pl = [(90, 50, 30), (50, 36, 40), (190, 130, 60), (120, 70, 40)]
            for j in range(n):
                x = 236 + (j % 21) * 72; y = 366 + (j // 21) * 74 + 3 * math.sin(t * 4 + j); elipse(cr, x, y + 6, 34, 24); vol(cr, cs[j * 7 % 5], 5); elipse(cr, x, y - 4, 20, 20); vol(cr, pl[j * 3 % 4] if j != 73 else (255, 226, 160), 5)
            if n > 73: flecha(cr, 1180, 190, 260 + (73 % 21) * 72, 366 + 3 * 74 - 40, .2, 30, k=(u - 2.2) / .5); texto(cr, "TÚ", 1250, 190, 80, "billete", AMARILLO)
        rot(cr, "MENOS DE 1 m²", u, 3.4, 620, 160, 92)

@esc_
def despensa(cr, t, i, u, k):
    with cam(cr, k, 1.03, 960, 640, .08):
        cielo(cr, "dia" if i == 0 else "ocaso", 400); m = "dia" if i == 0 else "ocaso"; ola(cr, 500, t, m, 12); balsa(cr, 960, 830, 1.2, .01 * math.sin(t), False)
        if i == 0:
            with en(cr, 1100, 800 + 6 * math.sin(t * 2), 1.3): suave(cr, [(-150, 0), (-170, -120), (-60, -190), (60, -190), (170, -110), (150, 0)]); vol(cr, (214, 170, 110), 10); suave(cr, [(-90, -170), (0, -215), (90, -170), (40, -140), (-50, -140)]); vol(cr, (150, 120, 70), 7); ojos(cr, 0, -90, 22, "asco", (0, 0), t, (214, 170, 110)); boca(cr, 0, -44, 24, "asco", t); [(elipse(cr, q, 10 + (u * 60 + q * 2) % 60, 9, 13), vol(cr, (190, 160, 90), 4)) for q in (-120, -40, 60, 130)]
            tique(cr, 560, 900, .8, "asco", (.8, .1), t, md=(230, -330 + 10 * math.sin(t * 6)), mi=(-130, -300), sombra_=False)
        else:
            for j in range(6): u > .3 + j * .15 and barrilito(cr, 460 + j * 150, 850, .95 * rebote((u - .3 - j * .15) / .3), "VINO")
            for j in range(2): u > 1.8 + j * .2 and barrilito(cr, 1420 + j * 130, 850, .7 * rebote((u - 1.8 - j * .2) / .3), "AGUA", (50, 130, 210))
            tique(cr, 230, 950, .8, "panico" if u > 3 else "susto", (.8, 0), t, mi=(-150, -420), md=(150, -420), sombra_=False)
            if u > 3.0: [(texto(cr, s_, 520 + j * 440, 330, 74, "billete", BLANCO), linea(cr, [(400 + j * 440, 370), (640 + j * 440, 290)], 16, ROJO)) for j, s_ in enumerate(("REMOS", "MAPA", "ANCLA")) if u > 3.0 + j * .5]
        ola(cr, 930, t, m, 16, 2)
    if i == 0: rot(cr, "11 KILOS DE PASTA", u, 1.6, 860, 140, 82)

@esc_
def remolque(cr, t, i, u, k):
    CC = ((226, 90, 60), (60, 150, 190), (250, 190, 60), (120, 190, 90), (190, 90, 170), (240, 140, 70))
    def fila(c, dy=0, ex=("normal",)):
        for j in range(5, -1, -1): bote(c, 760 + j * 215, 640 - j * 14 + dy, .42 - j * .035, t + j, 4, ex, CC[j], s=j)
        cabo(c, (640, 640 + dy), (430, 760), 24, 12, t)
    if i == 0:
        with cam(cr, k, 1.04, 1200, 600, .08):
            cielo(cr, "dia", 420); ola(cr, 540, t, "dia", 12); bote(cr, 1200, 760, 1.25, t, 5, ("feliz", "chulo"), s=5); cabo(cr, (800, 730), (420, 830), 40, 20, t); ola(cr, 850, t, "dia", 16, 2); tique(cr, 330, 1100, .95, "feliz", (.8, -.2), t, md=(170, -540 + 16 * math.sin(t * 6)), sombra_=False); bocadillo(cr, "¡TRANQUILOS!", 1420, 260, 70, (u - .3) / .3, (-90, 170))
    elif i == 1:
        with cam(cr, k, 1.0, 960, 620, .05): mar_adentro(cr, t, "dia", k, 12, ("feliz",), ("alto", "saluda"), lambda c: tique(c, 380, 50, .8, "feliz", (.7, -.4), t, mi=(-150, -540), md=(150, -560), sombra_=False), x=470, y=860, e=.7, antes=fila, vela=False)
        if u > 2.6: bocadillo(cr, "¡VIVA EL REY!", 560, 230, 76, (u - 2.6) / .3, (-40, 150))
    else:
        with cam(cr, k, 1.05, 1050, 600, .1):
            cielo(cr, "ocaso", 420, dx=30 * k); ola(cr, 540, t, "ocaso", 18); bote(cr, 1240, 780, 1.4, t, 5, ("agotado", "duda", "enfado"), s=3); cabo(cr, (800, 750), (-40, 800 + 10 * math.sin(t * 9)), 4, 22, t); ola(cr, 890, t, "ocaso", 20, 2); gotas(cr, 1240, 470, t, 4, 1.2); gotas(cr, 980, 480, t + .4, 3, 1.2)
            if u > 1: flecha(cr, 620, 940, 160, 960, .1, 36, (90, 200, 255), (u - 1) / .6)

@esc_
def suelta(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.12, 1000, 600, .14):
            cielo(cr, "ocaso", 330); ola(cr, 470, t, "ocaso", 14); q = clamp((u - .5) / .7) ** 2; y = lerp(430, 830, q)
            capitan(cr, 1480, 1080, 1.2, "normal", (-.7, .4), t, flip=True, md=(210, -400), mi=(-130, -260)); cabo(cr, (1210, y) if u > .5 else (1230, 600), (-60, 700), 60 + 60 * q, 40, t); ola(cr, 900, t, "ocaso", 18, 2); espuma(cr, 1190, 900, u - 1.15, 1.6)
    elif i == 1:
        with cam(cr, k, 1.02, 1100, 560, .1): mar_adentro(cr, t, "ocaso", k, 11, ("susto", "duda", "panico"), ("saluda", "normal", "alto"), lambda c: tique(c, 420, 60, .82, "duda" if k < .4 else "panico", (.8, -.3), t, md=(190, -480), sombra_=False), x=520, y=870, e=.85, vela=False,
            antes=lambda c: [bote(c, 1180 + j * 130 + 260 * k, 590 - j * 10 - 30 * k, (.34 - j * .03) * (1 - .75 * ease(k)), t + j, 4, ("normal",), s=j) for j in range(5)])
    else:
        with cam(cr, k, 1.03, 960, 600):
            cielo(cr, "ocaso", 400); ola(cr, 520, t, "ocaso", 12); bote(cr, 1240, 760, 1.35, t, 4, ("normal",), rema=False, s=5); ola(cr, 860, t, "ocaso", 14, 2)
            for j in range(3):
                if u > 4.4: rotulo(cr, "LIBRE", 960 + j * 250, 420 + 10 * math.sin(t * 3 + j), 50, "billete", .05 * (-1) ** j, (u - 4.4 - j * .2) / .3)
            with en(cr, 420, 640, 1.1, -.06 + .02 * math.sin(t)): caja(cr, -230, -280, 460, 560, 16); vol(cr, (130, 50, 50), 11); caja(cr, -200, -260, 410, 520, 10); vol(cr, (255, 238, 200), 7); texto(cr, "SAVIGNY", 0, -150, 64, "billete", INK, borde=0, fondo=0); texto(cr, "Y CORRÉARD", 0, -76, 52, "billete", INK, borde=0, fondo=0); [linea(cr, [(-140, 0 + j * 50), (140 - (j % 2) * 60, j * 50)], 8, (150, 110, 80)) for j in range(5)]
        rot(cr, "A PROPÓSITO", u, 1.9, 1240, 150, 96)

@esc_
def noche1(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.06, 960, 640, .08, .04 * math.sin(t * 1.5)): mar_adentro(cr, t, "tormenta", k, 13, ("panico", "susto"), ("abraza", "normal"), lambda c: tique(c, 60, 80, .82, "panico", (-.7, -.3), t, mi=(40, -360), md=(90, -420), gi="agarra", gd="agarra", sombra_=False), amp=48, hund=40)
        lluvia(cr, t); rayo(cr, t, u, 1450, 1.2); vivos(cr, 147, u)
    elif i == 1:
        with cam(cr, k, 1.05, 960, 640, .1):   # primer plano: troncos que se abren y se cierran como una boca
            cr.rectangle(-W, -H, 3 * W, 3 * H); vol(cr, (20, 60, 120), 0, som=0, brillo=False); g = 60 + 60 * math.sin(t * 2.4)
            for y, c, sg in ((330, MAD, -1), (200, osc(MAD, .15), -1), (780, MAD, 1), (930, osc(MAD, .15), 1)): tubo(cr, [(-80, y + sg * g), (960, y + sg * g + 10), (2000, y + sg * g)], 150, c, 12)
            ola(cr, 560 - g * .3, t, "tormenta", 14, a=.6); [(poli(cr, [(300 + j * 190, 410 - g), (350 + j * 190, 470 - g), (400 + j * 190, 410 - g)]), vol(cr, cla(MAD, .5), 7), poli(cr, [(300 + j * 190, 700 + g), (350 + j * 190, 640 + g), (400 + j * 190, 700 + g)]), vol(cr, cla(MAD, .5), 7)) for j in range(8)]
            yy = -90 + 24 * math.sin(t * 2.4); tubo(cr, [(1000, yy - 60), (1010, 260 + yy), (1000, 560 + yy)], 120, (92, 70, 120), 10); zapato_g = 610 + yy
            with en(cr, 1000, zapato_g, 2.0): zapato(cr, 0, 0, 0, (130, 70, 36))
            gotas(cr, 1160, 260, t, 4, 1.6)
        rot(cr, "TRAMPA", u, .8, 500, 160, 110)
    else:
        with cam(cr, k, 1.02, 960, 640): mar_adentro(cr, t, "ocaso", k, 11, ("agotado", "susto"), ("normal", "caido"), lambda c: tique(c, 40, 60, .82, "susto", (.6 * math.sin(t * 2), .2), t, sombra_=False), amp=16)
        vivos(cr, 127, u, 147); rot(cr, "−20", u, 1.8, 1000, 160, 150)

@esc_
def noche2(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.07, 960, 640, .06, .05 * math.sin(t * 1.6)): mar_adentro(cr, t, "tormenta", k, 15, ("panico",), ("empuja", "abraza", "alto"), lambda c: tique(c, 0, 90, .8, "panico", (0, -.4), t, mi=(-150, -440), md=(150, -440), sombra_=False), amp=60, hund=40, x0=-330, x1=330, s=4)
        lluvia(cr, t, 110); rayo(cr, t, u, 400, 1.5); vivos(cr, 127, u)
    elif i == 1:
        with cam(cr, k, 1.08, 900, 640, .06, .04 * math.sin(t * 1.6)):
            cielo(cr, "tormenta", 380); ola(cr, 480, t, "tormenta", 36); balsa(cr, 960, 870, 1.3, 0, False)
            with en(cr, 1010, 860, 1.7, .06 * math.sin(t * 3)): barril(cr, 0, 0, 1, (150, 40, 80)); texto(cr, "VINO", 0, -98, 56, "billete", BLANCO, fondo=.05); ojos(cr, 0, -150, 14, "picaro", (0, 0), t, (150, 40, 80))
            for j in range(3): a = (u * 1.3 + j * .33) % 1; elipse(cr, 1010 + 170 * a, 640 + 230 * a * a, 13, 18); vol(cr, (190, 40, 90), 5)
            for j, x in enumerate((560, 740, 1310, 1500)): per(cr, (0, 6, 1, 5)[j], x, 950 + 8 * math.sin(t * 3 + j), .95, ("agotado", "feliz", "enfado", "agotado")[j], ("normal", "saluda", "alto", "abraza")[j], 5 if x < 1000 else -5, .12 * math.sin(t * 2 + j))
            ola(cr, 950, t, "tormenta", 30, 2); lluvia(cr, t, 60)
    else:
        with cam(cr, k, 1.08, 960, 640, .1, .05 * math.sin(t * 2)):
            def pelea(c):
                for j, x in enumerate((-470, -150, 230, 540)):
                    a = math.sin(t * 6 + j * 2); per(c, (5, 0, 2, 6)[j], x, 40, .72, "enfado", "sable", (6, -6)[j % 2], .1 * a, (1, -1)[j % 2])
                    with en(c, x + (1, -1)[j % 2] * 135, -300, .8, (1, -1)[j % 2] * (.4 + .5 * a)): caja(c, -10, -210, 20, 210, 9); vol(c, (220, 230, 250) if j < 2 else MAD, 6); caja(c, -34, -10, 68, 18, 8); vol(c, AMARILLO, 5)
                tique(c, 40, 90, .8, "panico", (.6 * math.sin(t * 4), -.2), t, mi=(-60, -520), md=(60, -520), sombra_=False)
            mar_adentro(cr, t, "tormenta", k, 7, ("panico", "enfado"), ("alto", "empuja"), pelea, amp=44, hund=10, vela=False, s=2)
            for j in range(2): u > 1 + j and halo(cr, 700 + j * 500, 560, 120 * abs(math.sin(t * 6 + j)), (255, 240, 180), .8)
        lluvia(cr, t, 100); rayo(cr, t, u % 3.2, 1200, 1.0)
        if .5 < u < 2.6: rot(cr, "CORTAN LAS CUERDAS", u, .5, 1040, 140, 74)

@esc_
def mujer(cr, t, i, u, k):
    with cam(cr, k, 1.05, 960, 640, .1, .03 * math.sin(t * 1.8)):
        cielo(cr, "tormenta", 380); ola(cr, 480, t, "tormenta", 40, v=2)
        if i == 0:
            balsa(cr, 400, 830, 1.0, -.05, False); masa(cr, 60, 700, 830, .72, t, 5, ("enfado", "panico"), ("empuja",), 3); q = clamp(u / 1.3)
            for j, tp in enumerate((8, 4)): per(cr, tp, lerp(800, 1130 + j * 280, q), 800 - 330 * math.sin(q * TAU / 2) + 230 * q, .75, "panico", "alto", 0, (.9 + j * .4) * q)
            ola(cr, 900, t, "tormenta", 40, 2); espuma(cr, 1150, 900, u - 1.2, 1.8); espuma(cr, 1420, 900, u - 1.35, 1.6)
        elif i == 1:
            balsa(cr, 280, 850, 1.0, -.03, False); tique(cr, 330, 900, .95, "enfado", (.8, 0), t, mi=(130, -340), md=(190, -350), gi="agarra", gd="agarra", incl=-.14 + .05 * math.sin(t * 4), sombra_=False); cabo(cr, (520, 570), (980, 780), 50 * (1 - k), 20, t)
            persona(cr, 1120, 1130, .95, "enfado", (.7, 0), t, pelo=(70, 46, 40), ropa=(240, 236, 220), barba=True, mi=(-160, -360), md=(210, -420), sombra_=False); per(cr, 8, 1420, 1150 + 14 * math.sin(t * 3), .92, "susto", "alto", -5); ola(cr, 850, t, "tormenta", 34, 2)
        else:
            balsa(cr, 960, 850, 1.3, .02 * math.sin(t), False); per(cr, 8, 1080, 930, 1.0, "agotado", "abraza", -3); per(cr, 4, 1300, 940, 1.0, "agotado", "normal", -5); persona(cr, 820, 930, 1.0, "agotado", (.6, 0), t, pelo=(70, 46, 40), ropa=(240, 236, 220), barba=True, md=(190, -350), sombra_=False); tique(cr, 520, 950, .95, "feliz", (.7, 0), t, mi=(-120, -300), md=(140, -360), sombra_=False); halo(cr, 960, 500, 600, (255, 220, 150), .35); ola(cr, 960, t, "tormenta", 30, 2)
        lluvia(cr, t, 70)
    if i == 1: rot(cr, "CORRÉARD", u, .8, 1240, 150, 92)

@esc_
def sesenta(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 960, 620): mar_adentro(cr, t, "ocaso", k, 6, ("agotado", "susto"), ("caido", "normal"), lambda c: tique(c, 30, 60, .82, "susto", (.7 * math.sin(t * 1.5), 0), t, mi=(-110, -300), md=(80, -460), sombra_=False), amp=12, s=6)
        vivos(cr, 62, u, 127)
    else:
        with cam(cr, k, 1.03, 960, 600):
            gr = cairo.LinearGradient(0, 0, 0, H); [gr.add_color_stop_rgb(q, *[z / 255 for z in c]) for q, c in ((0, (80, 210, 230)), (1, (12, 60, 140)))]; cr.rectangle(-W, -H, 3 * W, 3 * H); cr.set_source(gr); cr.fill(); balsa(cr, 960, 130, 1.0, 0, False)
            suave(cr, [(-200, 1300), (-200, 960), (300, 930), (900, 980), (1500, 930), (2200, 970), (2200, 1300)]); vol(cr, (230, 190, 130), 10)
            for j in range(2): q = ease(clamp(u / 2.2 - j * .15)); barrilito(cr, 560 + j * 300 + 30 * math.sin(t + j), lerp(260, 950, q), 1.2, "AGUA", (50, 130, 210), .3 * (j - .5) * 2 * q); [(elipse(cr, 560 + j * 300 + 24 * math.sin(t * 3 + b), lerp(200, 700, q) - ((t * 160 + b * 90) % 420), 12, 12), col(cr, BLANCO, .7), cr.set_line_width(5), cr.stroke()) for b in range(4)]
            barrilito(cr, 1330, 150 + 6 * math.sin(t * 2), 1.0, "VINO"); suave(cr, [(1500, 640), (1600, 580), (1720, 640), (1600, 690)]); vol(cr, (120, 140, 190), 8); poli(cr, [(1590, 590), (1640, 520), (1650, 600)]); vol(cr, (120, 140, 190), 7); poli(cr, [(1710, 640), (1790, 580), (1790, 700)]); vol(cr, (120, 140, 190), 7); ojos(cr, 1548, 626, 12, "picaro", (-.5, 0), t, (120, 140, 190))
        rot(cr, "QUEDA 1 BARRIL", u, 2.6, 1330, 420, 76)

@esc_
def cuentas(cr, t, i, u, k):
    if i < 3:
        with cam(cr, k, 1.02, 1000, 560, .05):   # la cuenta se hace sobre la vela
            cielo(cr, "dia", 640); ola(cr, 760, t, "dia", 12); balsa(cr, 960, 990, 1.3, 0, False)
            with en(cr, 1180, 430, 1, .008 * math.sin(t * 1.5)): cr.move_to(-560, -360); cr.curve_to(-200, -330, 200, -330, 560, -360); cr.curve_to(590, -100, 590, 120, 560, 330); cr.curve_to(200, 300, -200, 300, -560, 330); cr.curve_to(-590, 120, -590, -100, -560, -360); cr.close_path(); vol(cr, (255, 242, 212), 12); tubo(cr, [(-600, -366), (0, -346), (600, -366)], 26, MAD, 7)
            if i == 0: [(elipse(cr, 960 + j * 440, 420, 140, 140), vol(cr, (50, 60, 150), 10), elipse(cr, 1010 + j * 440, 380, 90, 90), plano(cr, (255, 242, 212))) for j in range(2) if u > .8 + j * .5]; u > 1.8 and texto(cr, "2 NOCHES", 1180, 660, 80, "billete", ROJO)
            else:
                g = clamp((u - .3) / 1.4) if i == 1 else 1; texto(cr, f"{int(85 * g)}", 940, 350, 210, "billete", ROJO); texto(cr, "2 NOCHES", 940, 520, 58, "billete", INK, borde=0, fondo=0)
                if i == 2 or u > 2.6: linea(cr, [(1130, 540), (1240, 220)], 18, INK); texto(cr, "132", 1450, 350, 210, "billete", (60, 90, 170)); texto(cr, "EN TOTAL", 1450, 520, 58, "billete", INK, borde=0, fondo=0)
                if i == 2: [(elipse(cr, 880 + j * 300, 660, 60, 60), vol(cr, ROJO if j < 2 else (160, 190, 220), 9), ojos(cr, 880 + j * 300, 650, 18, "susto" if j < 2 else "normal", (0, 0), t, ROJO if j < 2 else (160, 190, 220))) for j in range(3) if u > .3 + j * .3]
            tique(cr, 360, 1040, .98, ("normal", "duda", "susto")[i], (.8, -.3), t, md=(220, -450 + 14 * math.sin(t * 4)), gd="señala", ad=-.3, sombra_=False); ola(cr, 1010, t, "dia", 12, 2)
    else:
        with cam(cr, k, 1.03, 960, 580):
            cielo(cr, "tormenta", 470); ola(cr, 600, t, "tormenta", 20)
            for j, (s_, c) in enumerate((("SIN SITIO", MAD), ("MIEDO", (150, 90, 210)), ("VINO", (190, 40, 90)), ("OSCURIDAD", (50, 60, 150)))):
                if u < .3 + j * .75: continue
                x = 330 + j * 420; y = 470 + 14 * math.sin(t * 2.4 + j)
                with en(cr, x, y, rebote((u - .3 - j * .75) / .35), .05 * math.sin(t * 2 + j)): suave(cr, [(-150, 150), (-165, -90), (-80, -185), (80, -185), (165, -90), (150, 150), (75, 105), (0, 155), (-75, 105)]); vol(cr, c, 11); ojos(cr, 0, -60, 36, "enfado", (0, .3), t, c); boca(cr, 0, 26, 36, "enfado", t); texto(cr, s_, 0, 230, 62, "billete", BLANCO)
            tique(cr, 960, 1250, .7, "susto", (.8 * math.sin(t * 1.6), -.6), t, mi=(-130, -330), md=(130, -330), sombra_=False); ola(cr, 1000, t, "tormenta", 18, 2)

# =================== HAMBRE ===================
def sol_malo(cr, x, y, r, t): halo(cr, x, y, r * 2.4, (255, 214, 110), .7); rayos(cr, x, y, (255, 240, 160), .3, 18, t, r); elipse(cr, x, y, r, r); vol(cr, (255, 190, 40), 10); ojos(cr, x, y - 10, r * .24, "chulo", (-.3, .5), t, (255, 190, 40)); boca(cr, x, y + r * .42, r * .3, "picaro", t)
@esc_
def hambre(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.05, 900, 640, .1):
            cielo(cr, "dia", 420); sol_malo(cr, 1500, 210, 110, t); ola(cr, 540, t, "dia", 10); balsa(cr, 960, 880, 1.35, 0, False); tique(cr, 780, 960, 1.1, "asco", (.5, .2), t, mi=(-20, -400), md=(110, -405 + 8 * math.sin(t * 8)), gi="agarra", gd="agarra", sombra_=False); m_ = 8 * math.sin(t * 8); tubo(cr, [(790, 545), (880, 535 + m_), (1010, 560 + m_)], 30, (150, 84, 40), 7); caja(cr, 1000, 536 + m_, 50, 50, 8); vol(cr, AMARILLO, 7)
            per(cr, 0, 1330, 960, 1.0, "agotado", "caido", -5); ola(cr, 970, t, "dia", 12, 2)
        rot(cr, "DÍA 4", u, .3, 1130, 170, 120)
    elif i == 1:
        with cam(cr, k, 1.04, 960, 640, .1): mar_adentro(cr, t, "noche", k, 6, ("agotado", "asco"), ("abraza", "caido"), lambda c: tique(c, 330, 70, .86, "asco", (.8, .1), t, mi=(-60, -300), md=(60, -300), incl=.06, sombra_=False), amp=10, s=7, x0=-560, x1=140)
    else:
        with cam(cr, k, 1.12, 960, 560, .14):
            cielo(cr, "noche", 480); ola(cr, 600, t, "noche", 10); tique(cr, 960, 1210, 1.5, "agotado", (0, 0), t, mi=(-130, -260), md=(130, -260), sombra_=False); ola(cr, 1000, t, "noche", 12, 2)

def pez(cr, x, y, e, r, t, expr="susto"):
    with en(cr, x, y, e, r): a = .5 * math.sin(t * 16); [(poli(cr, [(-10, -8 * sg), (-60, -100 * sg * (1 + .3 * a)), (40, -60 * sg * (1 + .3 * a))]), vol(cr, (190, 236, 255), 6)) for sg in (1,)]; suave(cr, [(-80, 0), (-20, -30), (60, -20), (86, 4), (40, 26), (-30, 24)]); vol(cr, (70, 150, 230), 7); poli(cr, [(-70, 0), (-116, -36), (-104, 0), (-116, 36)]); vol(cr, (70, 150, 230), 6); ojos(cr, 50, -4, 9, expr, (.4, 0), t, (70, 150, 230))
@esc_
def peces(cr, t, i, u, k):
    if i == 0:
        def banco(cr):
            for j in range(12): q = (u * .55 + j * .083) % 1; pez(cr, lerp(-100, 1500 + j * 30, q), 880 - (430 + 30 * (j % 4)) * math.sin(q * TAU / 2) ** .8, .9, lerp(-.7, .8, q), t + j)
        with cam(cr, k, 1.03, 960, 620):
            mar_adentro(cr, t, "ocaso", k, 5, ("feliz", "susto"), ("alto", "saluda"), lambda c: tique(c, 60, 60, .84, "susto" if u < 1.5 else "feliz", (-.6, -.4), t, mi=(-170, -520), md=(170, -520), sombra_=False), amp=12, s=3, antes=banco)
        rot(cr, "200 PECES", u, 2.4, 960, 150, 104)
    else:
        with cam(cr, k, 1.06, 960, 640, .1):
            cielo(cr, "noche", 420); ola(cr, 540, t, "noche", 8); balsa(cr, 960, 900, 1.35, 0, False); halo(cr, 960, 760, 420, (255, 170, 80), .6)
            barril(cr, 960, 940, 1.0); [(suave(cr, [(960 - w, 756), (960 - w, 700), (960 + 10 * math.sin(t * 8 + w), 700 - 2.1 * w - 14 * math.sin(t * 9 + w)), (960 + w, 700), (960 + w, 756)]), vol(cr, c, 6)) for w, c in ((58, NARANJA), (32, AMARILLO))]
            tique(cr, 560, 970, 1.0, "feliz", (.6, .2), t, md=(190, -400), gd="agarra", sombra_=False); pez(cr, 760, 560, .55, -.3, 0, "agotado"); per(cr, 3, 1330, 970, 1.0, "feliz", "alto", -5); per(cr, 2, 1600, 990, 1.0, "feliz", "caido", -5); ola(cr, 990, t, "noche", 10, 2)

@esc_
def treinta(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 640): mar_adentro(cr, t, "ocaso", k, 5, ("agotado",), ("caido",), lambda c: tique(c, 20, 60, .84, "agotado", (0, .4), t, mi=(-110, -250), md=(110, -250), sombra_=False), amp=10, s=5)
        vivos(cr, 30, u, 62)
    else:
        with cam(cr, k, 1.06, 960, 700, .1):
            cielo(cr, "dia", 380); sol_malo(cr, 420, 200, 110, t); ola(cr, 500, t, "dia", 10); balsa(cr, 960, 890, 1.35, 0, False); w = 10 * math.sin(t * 9); tique(cr, 900 + w * .4, 960, 1.15, "agotado", (-.2, .6), t, mi=(-90, -190), md=(90, -190), incl=.12 + .02 * math.sin(t * 5), pant=(236, 90, 80), pi=(-90, 0), pd=(90, 0), sombra_=False)
            [linea(cr, [(820 + j * 50, 770 + 8 * math.sin(t * 5 + j)), (835 + j * 50, 730), (820 + j * 50, 690)], 8, (255, 220, 120), .9, curva=True) for j in range(4)]; per(cr, 1, 1380, 960, 1.05, "agotado", "caido", -4); ola(cr, 985, t, "dia", 12, 2)
        rot(cr, "¡ESCUECE!", u, .6, 1400, 170, 100)

@esc_
def decision(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 620, .1): mar_adentro(cr, t, "ocaso", k, 7, ("agotado", "duda"), ("caido", "abraza"), lambda c: tique(c, 40, 60, .84, "duda", (.6 * math.sin(t), .2), t, sombra_=False), amp=10, s=9)
        vivos(cr, 27, u, 30)
    elif i == 1:
        with cam(cr, k, 1.04, 960, 620, .06):
            cielo(cr, "ocaso", 400); ola(cr, 520, t, "ocaso", 10); balsa(cr, 960, 900, 1.35, 0, False); barrilito(cr, 960, 930, 1.5, "VINO"); y = 930 - 270 * lerp(.8, .3, ease(k)); linea(cr, [(1130, 660), (1130, 910)], 12); poli(cr, [(1140, y), (1200, y - 26), (1200, y + 26)]); vol(cr, ROJO, 7)
            for j, (x, e_) in enumerate(((420, 1), (650, 1), (1370, -1))): persona(cr, x, 980, .95, "duda", (.6 * e_, .1), t, sombra_=False, mi=(-110, -240), md=(60, -440), **TIPOS[(5, 4, 1)[j]])
            tique(cr, 1640, 990, .92, "duda", (-.8, 0), t, sombra_=False); ola(cr, 985, t, "ocaso", 12, 2)
        rot(cr, "¿PARA CUÁNTOS?", u, 1.4, 960, 160, 88)
    elif i == 2:   # se cuenta con respeto: espaldas, silencio y doce faroles que se alejan
        with cam(cr, k, 1.02, 960, 560, .06):
            cielo(cr, "noche", 430); ola(cr, 540, t, "noche", 8)
            for j in range(12): q = clamp(u / 4 - j * .05); x = 960 + (j - 5.5) * 130 * (.4 + .6 * q); y = lerp(860, 580 + (j % 3) * 46, ease(q)) + 5 * math.sin(t * 2 + j); halo(cr, x, y - 20, 90, (255, 200, 110), .7); caja(cr, x - 16, y - 44, 32, 46, 8); vol(cr, (255, 214, 120), 6); linea(cr, [(x - 24, y + 6), (x + 24, y + 6)], 10, (150, 84, 40))
            ola(cr, 780, t, "noche", 8, 1, a=.35); balsa(cr, 960, 990, 1.2, 0, False); tique(cr, 960, 1070, .95, "agotado", (0, -.2), t, mi=(-70, -250), md=(70, -250), cc=(0, 14), sombra_=False); per(cr, 5, 640, 1070, .9, "agotado", "abraza", 2); per(cr, 7, 1290, 1070, .9, "agotado", "abraza", -2); ola(cr, 1040, t, "noche", 10, 2)
        vivos(cr, 15, u, 27)
    else:
        with cam(cr, k, 1.03, 960, 620, .07):
            cielo(cr, "dia", 420); ola(cr, 540, t, "dia", 10); balsa(cr, 600, 880, 1.1, 0, False); tique(cr, 640, 950, .95, "enfado", (.7, .2), t, mi=(-120, -300), md=(210, -430 + 20 * math.sin(t * 3)), sombra_=False); per(cr, 5, 300, 950, .9, "agotado", "sable", 5)
            with en(cr, 436, 530, .8, .4): caja(cr, -10, -210, 20, 210, 9); vol(cr, (220, 230, 250), 6); caja(cr, -34, -10, 68, 18, 8); vol(cr, AMARILLO, 5)
            for j in range(5):
                q = clamp((u - 2.0 - j * .35) / 1.1)
                if 0 < q < 1:
                    with en(cr, lerp(850, 1250 + j * 120, q), 560 - 300 * math.sin(q * TAU / 2) + 380 * q, .8, q * 9): caja(cr, -10, -110, 20, 210, 9); vol(cr, (220, 230, 250) if j % 2 else (150, 90, 50), 6); caja(cr, -34, 80, 68, 18, 8); vol(cr, AMARILLO, 5)
                espuma(cr, 1250 + j * 120, 930, u - 3.05 - j * .35, .9)
            ola(cr, 950, t, "dia", 14, 2)
        vivos(cr, 15, u); u < 3.4 and rot(cr, "+6 DÍAS DE VINO", u, .4, 1200, 160, 80)

@esc_
def limon(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.0, 960, 560, .02):
            cielo(cr, "dia", 330); ola(cr, 420, t, "dia", 6); e_ = lerp(.62, .26, ease(k)); balsa(cr, 960, 700, e_, .01 * math.sin(t))
            with en(cr, 960, 700, e_): masa(cr, -460, 460, 10, .6, t, 6, ("agotado",), ("caido",), 4); tique(cr, 60, 40, .8, "agotado", (0, -.5), t, sombra_=False)
            ola(cr, 700 + 70 * e_, t, "dia", 6, 2); ola(cr, 900, t, "dia", 14, 1)
    else:
        with cam(cr, k, 1.05, 960, 600, .07):
            cielo(cr, "ocaso", 430); ola(cr, 560, t, "ocaso", 10); j = 0 if u < 3.3 else 1 if u < 5.6 else 2
            with en(cr, 960, 470, (2.0, 1.7, 1.7)[j], .06 * math.sin(t * 2.5)):
                halo(cr, 0, 0, 230, (255, 246, 190), .9); rayos(cr, 0, 0, BLANCO, .35, 14, t, 80)
                if j == 0: suave(cr, [(-96, 0), (-60, -58), (30, -62), (84, -18), (104, 0), (84, 18), (30, 62), (-60, 58)]); vol(cr, (255, 226, 40), 9); ojos(cr, 0, -8, 18, "susto", (0, 0), t, (255, 226, 40)); boca(cr, 0, 24, 14, "susto", t); suave(cr, [(-90, -10), (-130, -50), (-90, -66), (-66, -30)]); vol(cr, (90, 190, 80), 6)
                elif j == 1: [(suave(cr, [(q - 26, 40), (q - 30, -10), (q, -64), (q + 30, -10), (q + 26, 40)]), vol(cr, (255, 246, 236), 8), ojos(cr, q, 6, 9, "normal", (0, 0), t, BLANCO)) for q in (-74, 0, 74)]
                else: caja(cr, -44, -50, 88, 130, 18); vol(cr, (130, 220, 200), 9); caja(cr, -20, -92, 40, 48, 8); vol(cr, (200, 130, 70), 7); caja(cr, -36, -6, 72, 50, 6); vol(cr, BLANCO, 6); y = 96 + (u * 140 % 130); elipse(cr, 0, y, 9, 13); vol(cr, (130, 220, 200), 5)
            tique(cr, 420, 1080, 1.05, ("susto", "feliz", "feliz")[j], (.8, -.5), t, md=(240, -450), mi=(-120, -300), sombra_=False); per(cr, 5, 1480, 1080, 1.0, ("enfado", "feliz", "feliz")[j], ("alto", "saluda", "saluda")[j], -7); per(cr, 3, 1740, 1090, .95, ("enfado", "feliz", "feliz")[j], "normal", -7); ola(cr, 1010, t, "ocaso", 12, 2)

def mariposa_(cr, x, y, e, t, posada=False):
    a = .75 + .25 * math.sin(t * (4 if posada else 18))
    with en(cr, x, y, e, .12 * math.sin(t * 2)):
        for sg in (-1, 1): cr.save(); cr.scale(sg * a, 1); suave(cr, [(4, 0), (30, -80), (110, -100), (120, -30), (60, 6)]); vol(cr, BLANCO, 7); suave(cr, [(4, 4), (60, 6), (90, 50), (50, 84), (14, 50)]); vol(cr, (244, 246, 255), 7); elipse(cr, 80, -56, 11, 11); plano(cr, (90, 90, 130)); cr.restore()
        caja(cr, -9, -44, 18, 96, 9); vol(cr, (90, 70, 110), 5); [linea(cr, [(0, -40), (sg * 26, -84)], 5, INK, curva=False) for sg in (-1, 1)]; ojos(cr, 0, -34, 9, "feliz", (0, 0), t, (90, 70, 110))
@esc_
def mariposa(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.08, 1000, 460, .2):
            cielo(cr, "dia", 700); cr.move_to(480, 60); cr.curve_to(900, 130, 1300, 120, 1700, 50); cr.curve_to(1760, 360, 1740, 620, 1690, 820); cr.curve_to(1300, 760, 900, 760, 460, 840); cr.curve_to(520, 600, 540, 300, 480, 60); cr.close_path(); vol(cr, (255, 240, 206), 12); tubo(cr, [(420, 60), (1080, 100), (1760, 50)], 34, MAD, 8)
            q = ease(u / 2.2); mariposa_(cr, lerp(100, 1100, q) + 40 * math.sin(u * 5) * (1 - q), lerp(120, 470, q) + 60 * math.sin(u * 7) * (1 - q), 1.9, t, q >= 1); halo(cr, 1100, 470, 300, (255, 255, 230), .5 * q); tique(cr, 330, 1230, 1.15, "susto", (.8, -.7), t, sombra_=False)
    else:
        with cam(cr, k, 1.04, 960, 580, .08):
            cielo(cr, "dia", 470); ola(cr, 600, t, "dia", 10); balsa(cr, 960, 930, 1.35, 0, False); mariposa_(cr, 740 + 50 * math.sin(t * 1.3), 210 + 24 * math.sin(t * 2.2), 1.3, t); persona(cr, 480, 1010, 1.0, "picaro" if u < 2.6 else "susto", (.8, -.5), t, sombra_=False, mi=(-110, -230), md=(200, -470), gd="agarra", **TIPOS[1])
            tique(cr, 1000, 1030, 1.0, "enfado" if 1.4 < u < 4 else "feliz", (-.8, 0) if u < 4 else (0, -.7), t, mi=(-190, -400), md=(150, -480), sombra_=False); per(cr, 5, 1440, 1020, .98, "feliz", "señala" if u > 3.5 else "alto", 5); ola(cr, 1030, t, "dia", 12, 2)
            if u > 4: bocadillo(cr, "¡TIERRA!", 1500, 220, 74, (u - 4) / .3, (-60, 150))

# =================== EL ARGUS ===================
@esc_
def argus(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 1200, 520, .16):
            cielo(cr, "dia", 520); fragata(cr, 1500, 512, .085); ola(cr, 560, t, "dia", 8); balsa(cr, 520, 930, 1.2, 0, False); persona(cr, 720, 1000, 1.05, "susto", (.9, -.2), t, sombra_=False, mi=(-120, -260), md=(230, -430), gd="señala", ad=-.15, **TIPOS[5]); tique(cr, 420, 1010, .95, "susto", (.9, -.2), t, sombra_=False); ola(cr, 1010, t, "dia", 14, 2)
        u > 1.6 and flecha(cr, 1250, 260, 1470, 460, -.3, 34, k=(u - 1.6) / .5)
    elif i == 1:
        with cam(cr, k, 1.0, 900, 560, .06):
            cielo(cr, "dia", 520); fragata(cr, 1640, 512, .085); ola(cr, 560, t, "dia", 10); balsa(cr, 760, 960, 1.05, .01 * math.sin(t))
            for x, y, tp in ((560, 960, 0), (760, 960, 2), (960, 960, 5), (650, 720, 1), (860, 720, 7)): per(cr, tp, x + 5 * math.sin(t * 5 + x), y, .66, "enfado" if y > 800 else "susto", "alto", 4, .03 * math.sin(t * 5 + x))
            w = .06 * math.sin(t * 5); per(cr, 3, 755, 480, .62, "panico", "alto", 5, w); a = 40 * math.sin(t * 10); cr.move_to(855, 130); cr.curve_to(920, 90 + a, 990, 160 - a, 1070, 110 + a); cr.line_to(1064, 190 + a); cr.curve_to(990, 240 - a, 920, 170 + a, 860, 214); cr.close_path(); vol(cr, ROJO, 8)
            tique(cr, 330, 990, .85, "panico", (.8, -.3), t, mi=(-160, -540 + 20 * math.sin(t * 8)), md=(160, -540 - 20 * math.sin(t * 8)), sombra_=False); ola(cr, 1010, t, "dia", 14, 2)
        u > 3 and bocadillo(cr, "¡AQUÍ! ¡AQUÍ!", 1360, 250, 70, (u - 3) / .3, (-200, 130))
    else:
        with cam(cr, k, 1.06, 1300, 480, .1):
            cielo(cr, "ocaso", 520); e_ = .075 * (1 - ease(k)); e_ > .004 and fragata(cr, 1560 + 90 * k, 514, e_); ola(cr, 560, t, "ocaso", 8); tique(cr, 760, 1150, 1.25, "susto" if k < .5 else "agotado", (.9, -.2), t, md=(170, -440 + 200 * ease(k)), sombra_=False); per(cr, 3, 380, 1150, 1.1, "agotado", "normal", 6); ola(cr, 1010, t, "ocaso", 14, 2)

@esc_
def vuelve(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 640, .08):
            cielo(cr, "ocaso", 420); ola(cr, 540, t, "ocaso", 8); balsa(cr, 960, 900, 1.35, 0, False); poli(cr, [(420, 900), (960, 420), (1520, 900)]); vol(cr, (255, 240, 206), 12); poli(cr, [(560, 890), (960, 520), (1390, 890)]); plano(cr, (120, 80, 110), 8); per(cr, 5, 760, 930, .62, "agotado", "caido", 3); per(cr, 7, 1200, 930, .62, "agotado", "caido", -3)
            tique(cr, 960, 960, .72, "agotado", (.2, .3), t, mi=(-100, -240), md=(80, -240), cad=(0, -120), pi=(-100, 0), pd=(100, 0), sombra_=False)
            if u > 2.6:
                with en(cr, 1640, 620, 1.0, .05): caja(cr, -160, -230, 320, 440, 12); vol(cr, MAD, 10); [linea(cr, [(-110, -170 + j * 40), (lerp(-110, 60 + 50 * (j % 2), clamp((u - 2.8 - j * .18) / .3)), -170 + j * 40)], 10, (90, 46, 30)) for j in range(9) if u > 2.8 + j * .18]
            ola(cr, 985, t, "ocaso", 10, 2)
    elif i == 1:
        with cam(cr, k, 1.03, 1050, 560, .08):
            cielo(cr, "dia", 480); q = ease((u - 2.6) / 1.4); fragata(cr, lerp(2700, 1400, q), 760, 1.0, .01 * math.sin(t), -1); ola(cr, 800, t, "dia", 14); balsa(cr, 420, 960, 1.0, 0, False); v = 6 * math.sin(t * 40)
            persona(cr, 460 + v, 1030, 1.05, "panico" if u < 4.2 else "feliz", (.9, -.2), t, sombra_=False, mi=(-160, -400), md=(210, -440), gd="señala", ad=0, **TIPOS[4]); tiembla(cr, 460, 560, 230, -.8, -.2, 3); tiembla(cr, 460, 560, 230, TAU / 2 + .2, TAU / 2 + .8, 3); ola(cr, 1020, t, "dia", 14, 2)
        1.6 < u < 3.6 and bocadillo(cr, "¡B-B-BA...!", 760, 260, 74, (u - 1.6) / .3, (-140, 150))
    else:
        with cam(cr, k, 1.02, 960, 600, .06):
            cielo(cr, "dia", 460); fragata(cr, 1400, 780, 1.05, .01 * math.sin(t), -1); ola(cr, 830, t, "dia", 12); balsa(cr, 440, 950, .95, 0, False); masa(cr, 60, 700, 980, .8, t, 5, ("feliz", "agotado"), ("alto", "saluda"), 2); tique(cr, 760, 1000, .92, "feliz", (.7, -.6), t, mi=(-140, -540), md=(160, -550 + 20 * math.sin(t * 7)), sombra_=False)
            for j in range(3): linea(cr, [(960, 700 + j * 90), (1040, 700 + j * 90)], 14, (244, 220, 160))
            cabo(cr, (960, 640), (960, 980), 0, 10, t); cabo(cr, (1040, 640), (1040, 980), 0, 10, t + 1); ola(cr, 1010, t, "dia", 14, 2)
        if u < 4.4: vivos(cr, 15, u); rot(cr, "EL ARGUS", u, .3, 1260, 150, 96)
        else: vivos(cr, 10, u - 4.4, 15)

# =================== EL GIRO ===================
@esc_
def locos(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.05, 960, 520, .12):
            cielo(cr, "dia", 470); ola(cr, 580, t, "dia", 10); capa(cr, borda, dy=-60)
            for j in range(5): per(cr, (1, 7, 2, 4, 3)[j], 380 + j * 290, 1100, .85, ("chulo", "duda", "feliz")[j % 3], ("saluda", "normal")[j % 2], 0, .03 * math.sin(t * 2 + j))
            capa(cr, borda, dy=60)
        rot(cr, "¿Y LOS 17?", u, .4, 960, 160, 110)
    elif i == 1:
        with cam(cr, k, 1.03, 1000, 500, .1): capa(cr, f_banco); fragata(cr, 1290, 350, .62, -.2, velas=False); ola(cr, 356, t, "dia", 7, a=.12); bandada(cr, 700, 150, t); ojos(cr, 1530, 660, 46, "agotado", (-.9, -.5), t, (246, 206, 124)); boca(cr, 1530, 760, 50, "normal", t); tique(cr, 330, 1050, .85, "susto", (.8, -.7), t, md=(180, -480), gd="señala", ad=-.5)
        rot(cr, "¡NO SE HUNDIÓ!", u, .7, 700, 170, 92)
    else:
        with cam(cr, k, 1.04, 960, 580, .07):
            capa(cr, cielo_mar, 470, "ocaso", blur=2); capa(cr, cubierta, 760)
            if u < 3.2: 
                for j in range(6): tabla_txt(cr, (str((j + 1) * 10 if j < 5 else 52),), 420 + (j % 3) * 400, 330 + (j // 3) * 260, 260, 200, 110, .04 * (-1) ** j, (u - .3 - j * .3) / .3)
                tique(cr, 1680, 1010, .9, "susto", (-.8, -.2), t)
            elif u < 6.0:
                cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (40, 100, 180)); cielo(cr, "ocaso", 470); ola(cr, 600, t, "ocaso", 12); q = (u - 3.2) / 2.8; balsa(cr, 760 + 420 * q, 800 - 200 * q, .7 * (1 - .75 * q), 0)
                with en(cr, 760 + 420 * q, 800 - 200 * q, .7 * (1 - .75 * q)): masa(cr, -500, 500, 10, .6, t, 9, ("normal",), ("saluda", "normal"), 5)
                ola(cr, 880 - 200 * q, t, "ocaso", 10, 2); ola(cr, 950, t, "ocaso", 16, 1)
            else: [per(cr, tp, 560 + j * 380, 1000, 1.05, "agotado", ("saluda", "normal", "abraza")[j], 0, .03 * math.sin(t * 2 + j)) for j, tp in enumerate((1, 7, 2))]
        if 3.4 < u < 6: rot(cr, "12", u, 3.4, 500, 170, 130)
        elif u > 6: rot(cr, "3 VIVOS", u, 6.1, 960, 160, 120)

@esc_
def comparo(cr, t, i, u, k):
    if i < 2:
        with cam(cr, k, 1.02, 960, 560, .05):
            cielo(cr, "dia", 640); ola(cr, 760, t, "dia", 12); a = lerp(.0, .03, ease(u)) if i == 0 else lerp(.03, .16, ease((u - .8) / 1)); X, Y = 1060, 300
            tubo(cr, [(X, Y), (X, 640), (X, 1010)], 44, MAD, 9)
            with en(cr, X, Y, 1, a): tubo(cr, [(-520, 0), (0, -30), (520, 0)], 34, AMARILLO, 9); elipse(cr, 0, -10, 40, 40); vol(cr, ROJO, 8)
            for sg, s_ in ((-1, "10 %"), (1, "18 %")):
                x = X + sg * 520 * math.cos(a); y = Y + sg * 520 * math.sin(a); [linea(cr, [(x, y), (x + q, y + 320)], 7, INK) for q in (-170, 170)]; cr.move_to(x - 200, y + 316); cr.curve_to(x - 150, y + 410, x + 150, y + 410, x + 200, y + 316); cr.close_path(); vol(cr, (255, 196, 70), 9)
                if sg < 0: balsa(cr, x, y + 300, .26, 0); texto(cr, s_, x, y + 470, 90, "billete", BLANCO)
                elif i == 1 and u > .6: fragata(cr, x, y + 296, .26, -.1); texto(cr, s_, x, y + 470, 90, "billete", AMARILLO)
            tique(cr, 210, 1060, .82, "duda" if i == 0 else "susto", (.8, -.4), t, sombra_=False); ola(cr, 1000, t, "dia", 12, 2)
    else:
        with cam(cr, k, 1.03, 960, 600, .07):
            cielo(cr, "ocaso", 440); suave(cr, [(1480, 640), (1540, 500), (1760, 440), (2100, 430), (2300, 640)]); vol(cr, (246, 200, 120), 10); palmera(cr, 1760, 520, .5); ola(cr, 600, t, "ocaso", 12)
            if u < 3.0: [bote(cr, 520 + j * 330 + 60 * u, 690 + (j % 2) * 50, .5, t + j, 4, ("feliz",), s=j) for j in range(3)]; ola(cr, 830, t, "ocaso", 14, 2)
            else:
                v = u - 3.0; rj = clamp((v - 1.6) / .3)
                for sg in (-1, 1):
                    with en(cr, 900 + sg * (150 + 90 * rj), 520 + 60 * rj, 1.3, sg * .16 * rj): caja(cr, -190, -150, 380, 300, 14); vol(cr, (255, 238, 200), 10); texto(cr, "2" if sg < 0 else "VIAJES", 0, 0, 150 if sg < 0 else 84, "billete", ROJO, fondo=.06)
                rj > 0 and polvo(cr, 900, 560, clamp((v - 1.6) / .8), 2); ola(cr, 830, t, "ocaso", 14, 2); tique(cr, 330, 1100, .95, "enfado", (.7, -.4), t, md=(180, -470), gd="señala", ad=-.4, sombra_=False)

@esc_
def juicio(cr, t, i, u, k):
    with cam(cr, k, 1.04, 960, 560, .08):
        capa(cr, salon, 780, (110, 40, 70))
        for j, x in enumerate((900, 1200, 1500)): persona(cr, x, 900, .8, "enfado", (-.7, .2), t + j, pelo=(240, 236, 240), peinado="rizos", ropa=(170, 36, 50), sombra_=False)
        caja(cr, 730, 690, 950, 260, 14); vol(cr, (150, 84, 46), 11); caja(cr, 710, 664, 990, 44, 10); vol(cr, (190, 112, 60), 9)
        b = abs(math.sin(t * 3)); 
        with en(cr, 1200, 650, 1.0, -.9 * b): caja(cr, -120, -14, 130, 26, 8); vol(cr, MAD, 7); caja(cr, -170, -50, 66, 100, 10); vol(cr, osc(MAD, .1), 8)
        capitan(cr, 420, 1010, 1.05, "susto" if i == 0 else "agotado" if u < 4.5 else "picaro", (.8, -.2), t, mi=(-60, -230), md=(60, -230), incl=-.03)
        if i == 1 and u > 5.0: [(caja(cr, 200 + j * 76, 260, 22, 800, 8), vol(cr, (110, 120, 150), 7)) for j in range(7)]
    if i == 0: rot(cr, "1817", u, .3, 820, 150, 120)
    else:
        if u < 4.6: rot(cr, "CULPABLE", u, .4, 1200, 160, 100)
        elif u > 5.4: rot(cr, "3 AÑOS", u, 5.4, 1200, 160, 120)

@esc_
def version(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.05, 960, 580, .08):
            capa(cr, oficina, 780, (90, 150, 160)); [persona(cr, x, 1000, 1.05, "chulo", (sg * .5, .3), t, sombra_=False, mi=(-110, -300), md=(110 * sg, -330 + 8 * math.sin(t * 9 + x)), gd="agarra", **tp) for x, sg, tp in ((640, 1, dict(ropa=(60, 60, 110), pelo=(80, 50, 40))), (1280, -1, dict(ropa=(240, 236, 220), pelo=(70, 46, 40), barba=True)))]
            poli(cr, [(420, 800), (1500, 800), (1600, 1100), (320, 1100)]); vol(cr, MAD, 11)
            with en(cr, 960, 800, 1.2): [(cr.move_to(0, -30), cr.curve_to(sg * 100, -80, sg * 220, -70, sg * 300, -30), cr.line_to(sg * 330, 90), cr.curve_to(sg * 220, 60, sg * 100, 60, 0, 100), cr.close_path(), vol(cr, (255, 240, 206), 9)) for sg in (-1, 1)]; [linea(cr, [(-260, j * 24 - 14), (lerp(-260, -50, clamp(u * 1.2 - j * .5)), j * 24 - 8)], 6, (110, 80, 90)) for j in range(4) if u * 1.2 > j * .5]
    else:
        with cam(cr, k, 1.03, 960, 600, .08):
            cielo(cr, "noche", 470); ola(cr, 600, t, "noche", 10); [(per(cr, (0, 6, 5)[j], 520 + j * 400, 1090 + 8 * math.sin(t * 1.5 + j), 1.05, ("susto", "agotado", "duda")[j], ("normal", "abraza", "saluda")[j], 0), bocadillo(cr, "...", 600 + j * 400, 330 + 20 * (j % 2), 90, (u - .4 - j * .35) / .3, (-60, 120))) for j in range(3)]; ola(cr, 960, t, "noche", 12, 2)
        rot(cr, "SIN VOZ", u, 2.4, 960, 160, 100)

def lienzo_g(cr, x, y, e, t=0.0, k=1.0):
    """Homenaje dibujado con nuestras piezas (no copia el cuadro): marco dorado, balsa en diagonal y un punto en el horizonte."""
    with en(cr, x, y, e):
        caja(cr, -640, -440, 1280, 880, 10); vol(cr, (240, 180, 50), 16); caja(cr, -580, -380, 1160, 760, 4); cr.save(); cr.clip_preserve(); g = cairo.LinearGradient(0, -380, 0, 380); [g.add_color_stop_rgb(q, *[z / 255 for z in c]) for q, c in ((0, (90, 80, 140)), (.45, (250, 190, 110)), (.55, (70, 120, 130)), (1, (20, 50, 80)))]; cr.set_source(g); cr.fill()
        nube(cr, -300, -250, 1.6, (170, 130, 150)); nube(cr, 260, -290, 1.3, (190, 150, 150)); balsa(cr, -80, 210, .62, -.1)
        for j, (px, py, tp, ps) in enumerate(((-440, 250, 1, "caido"), (-300, 220, 7, "caido"), (-130, 180, 5, "abraza"), (40, 150, 2, "empuja"), (180, 110, 0, "alto"), (290, 60, 3, "alto"))): per(cr, tp, px, py, .42, "agotado" if j < 3 else "susto", ps, 5) if k > j / 6 else None
        fragata(cr, 505, -8, .03); cr.restore(); caja(cr, -580, -380, 1160, 760, 4); plano_borde(cr, 10)
@esc_
def cuadro(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 580, .08):
            capa(cr, oficina, 780, (240, 170, 90)); persona(cr, 1180, 1010, 1.1, "susto" if u < 3 else "enfado", (-.6, .3), t, pelo=(120, 60, 30), peinado="rizos", ropa=(250, 246, 236), md=(-40, -400), mi=(-170, -390), gi="agarra", gd="agarra")
            with en(cr, 1080, 600, .8, -.1 + .02 * math.sin(t * 3)): caja(cr, -160, -110, 320, 220, 12); vol(cr, (130, 50, 50), 10); texto(cr, "MEDUSA", 0, 0, 66, "billete", AMARILLO, fondo=.05)
            for j in range(5): q = (u * .3 + j * .2) % 1; per(cr, (0, 2, 5, 7, 3)[j], 240 + j * 110, 1050, .55, "susto", "alto", 6) if u > 2.6 + j * .2 else None
            tique(cr, 1640, 1020, .85, "duda", (-.8, 0), t)
        rot(cr, "GÉRICAULT", u, 2.6, 800, 150, 96)
    elif i == 1:
        with cam(cr, k, 1.02, 1000, 560, .06):
            capa(cr, museo, 800, (60, 90, 170)); lienzo_g(cr, 1120, 420, .84, t, clamp(u / 4)); persona(cr, 420, 1020, 1.0, "enfado", (.8, -.3), t, pelo=(120, 60, 30), peinado="rizos", ropa=(250, 246, 236), md=(200, -430 + 60 * math.sin(t * 5)), gd="agarra", mi=(-150, -300)); my = 1020 - 430 + 60 * math.sin(t * 5); linea(cr, [(600, my), (700, my - 40)], 18, INK); linea(cr, [(600, my), (690, my - 36)], 10, MAD); elipse(cr, 706, my - 42, 16, 12); vol(cr, ROJO, 5)
        rot(cr, "5 × 7 METROS", u, 5.0, 460, 160, 84)
    else:
        z = (1.0, 2.6)[1] if i == 3 else lerp(1.02, 3.2, ease((u - 2.6) / 2.6))
        with camara(cr, z + (.1 * k if i == 3 else 0), 1440, 400):
            capa(cr, museo, 800, (150, 40, 60)); lienzo_g(cr, 960, 420, .92, t); tique(cr, 420 if i == 2 else 420, 1040, .85, "susto", (.8, -.6), t); per(cr, 8, 1650, 1040, .8, "feliz", "normal", -6)
        if i == 2 and u > 4.4: flecha(cr, 1000, 780, 1340, 490, .3, 40, k=(u - 4.4) / .5)
        if i == 3: rot(cr, "¿NOS HAN VISTO?", u, .6, 960, 960, 92)

@esc_
def respuesta(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 620, .06):
            m = "noche"; cielo(cr, m, 420); ola(cr, 540, t, m, 14); balsa(cr, 960, 890, 1.3, .01 * math.sin(t), True); tique(cr, 960, 970, 1.0, "normal" if u < 6 else "feliz", (0, .2), t, mi=(-120, -330), md=(130, -330), sombra_=False); u > 6 and (per(cr, 8, 1240, 980, .95, "normal", "abraza", -5), per(cr, 5, 690, 980, .95, "normal", "abraza", 5)); ola(cr, 985, t, m, 14, 2)
            for j, (s_, x, t0) in enumerate((("CENTRO", 420, 3.0), ("SIN VINO", 1500, 5.0), ("ALGUIEN AL LADO", 960, 6.6))): u > t0 and rotulo(cr, s_, x, (340, 340, 170)[j], 76, "billete", .03 * (-1) ** j, (u - t0) / .3)
    else:
        with cam(cr, k, 1.05, 960, 540, .08):
            cielo(cr, "dia", 470); ola(cr, 580, t, "dia", 10); capa(cr, borda, dy=-60); per(cr, 1, 520, 1100, .9, "feliz", "saluda", 3); tique(cr, 960, 1130, 1.0, "feliz", (0, 0), t, mi=(-140, -480), md=(160, -540 + 16 * math.sin(t * 6)), sombra_=False); per(cr, 7, 1400, 1100, .9, "chulo", "saluda", -3); capa(cr, borda, dy=60); bandada(cr, 1100 + 30 * u, 240, t)

@esc_
def final(cr, t, i, u, k):
    u2 = u if i else 0
    with cam(cr, min(k, 1), 1.04, 960, 580, .06):
        capa(cr, espacio); COL = ((236, 90, 70), (250, 180, 60), (90, 190, 110), (70, 150, 230), (170, 90, 210))
        for j in range(5):
            if i == 0 and u < .5 + j * .3: continue
            x = 330 + j * 315; y = 520 + 16 * math.sin(t * 1.8 + j); g = rebote((u - .5 - j * .3) / .4) if i == 0 else (1 if j != 2 else 1 + .12 * ease((u2 - 1.5) / .5))
            with en(cr, x, y, g, .03 * math.sin(t * 1.5 + j)):   # cinco puertas del tiempo
                caja(cr, -120, -230, 240, 450, 110); vol(cr, (150, 90, 50), 12); caja(cr, -92, -200, 184, 412, 90); vol(cr, COL[j], 8); halo(cr, 0, 0, 160, (255, 246, 200), .7); texto(cr, str(j + 1), 0, -10, 150, "billete", BLANCO)
        if i == 1 and u2 > 1.6:
            q = rebote((u2 - 1.6) / .4)
            with en(cr, 960, 470, q * 1.5, .05 * math.sin(t * 4)): poli(cr, [(-80, -120), (80, -120), (60, 110), (-60, 110)]); vol(cr, (226, 246, 255), 10); poli(cr, [(-68, -50), (68, -50), (54, 100), (-54, 100)]); plano(cr, (120, 190, 150)); ojos(cr, 0, 0, 22, "picaro", (0, .3), t, (120, 190, 150)); boca(cr, 0, 50, 24, "picaro", t)
        tique(cr, 960 if i == 0 else 420, 1220, .74, "duda" if i == 0 else "susto", (.7 * math.sin(t * 1.5), -.5) if i == 0 else (.8, -.4), t, mi=(-150, -400), md=(150, -400), sombra_=False)
    if i == 0: rot(cr, "¿CUÁL ELIGES?", u, 2.6, 960, 150, 100)
