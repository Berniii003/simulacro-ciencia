"""Largo BILLETE SOLO IDA L4 (5 ESCENARIOS): cinco billetes, ¿en cuál morirías hoy? Hilo visual propio: el panel de la estación, que se va rellenando con la probabilidad de cada día.
Estilo VIVO (ESTILO.md) con tique, 1920x1080. Mundos: estación, Londres 1666, Roma 64, Leningrado 1941, Tenochtitlan 1520 y el Somme 1916."""
import os, functools
from vivo_fondos import *
import vert; vert.AMBER = SUBT["billete"]
from canales import CANALES

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "billete"; C = CANALES[CANAL]; PREFIX = C["PREFIX"]
NAME = "L4_cinco_dias"
VOZ = HERE + "/L4_cinco_dias_voz.json"
ROOT = 46.0
VIVO = True
CAPITULOS = {"pudding": "Londres, 1666", "circo": "Roma, año 64", "pan": "Leningrado, 1941", "lago": "Tenochtitlan, 1520", "amanecer": "El Somme, 1916", "cuentas": "Las cuentas"}
SFX = {"puertas": "whoosh", "carro": "hit", "plomo": "boom", "diez": "hit", "antorchas": "boom", "neron": "hit", "dado": "hit", "viruela": "boom", "acueducto": "boom", "vaso": "hit",
       "bombas": "boom", "silbato": "boom", "terranova": "boom", "seis": "hit", "salida": "whoosh", "final": "boom"}
MAD = (200, 124, 66); KAKI = (170, 140, 80); GRIS = (110, 130, 130); PAPEL = (255, 238, 200); MORENA = (196, 120, 76)
COL = ((240, 96, 50), (190, 60, 110), (80, 150, 230), (30, 170, 160), (110, 170, 60))
DEST = ("LONDRES 1666", "ROMA 64", "LENINGRADO 1941", "TENOCHTITLAN 1520", "EL SOMME 1916")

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

# ---------- piezas en caché ----------
@functools.lru_cache(500)
def _spr(fn, args, w, h, ox, oy, e):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * e), int(h * e)); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.scale(e, e); c.translate(ox, oy); fn(c, *args); s.flush(); return s
def spr(cr, fn, args, x, y, e=1.0, r=0.0, ex=1, caja_=(620, 900, 310, 830), q=.8):
    w, h, ox, oy = caja_; s = _spr(fn, args, w, h, ox, oy, q)
    with en(cr, x, y, e, r, ex): cr.translate(-ox, -oy); cr.scale(1 / q, 1 / q); cr.set_source_surface(s, 0, 0); cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint()
P1, P2, P3 = (96, 48, 30), (190, 120, 50), (50, 36, 44)
GENTE = dict(
    lon=[dict(ropa=(150, 60, 60), pelo=P1, gorro="chistera", cg=(60, 50, 70), bigote=True), dict(ropa=(240, 232, 214), pelo=P2, peinado="moño", falda=(90, 120, 190)), dict(ropa=(70, 110, 140), pelo=P1, peinado="largo", barba=True), dict(ropa=(200, 140, 70), pelo=(210, 200, 210), peinado="calvo", barba=True), dict(ropa=(110, 90, 160), pelo=P3, peinado="largo", falda=(150, 70, 110))],
    rom=[dict(ropa=(255, 244, 220), falda=(255, 244, 220), pelo=P1), dict(ropa=(220, 70, 60), falda=(220, 70, 60), pelo=P3, barba=True), dict(ropa=(90, 160, 210), falda=(90, 160, 210), pelo=P1, peinado="moño"), dict(ropa=(250, 200, 90), falda=(250, 200, 90), pelo=(220, 214, 220), peinado="calvo"), dict(ropa=(150, 190, 110), falda=(150, 190, 110), pelo=P2, peinado="rizos", piel=(224, 160, 110))],
    len=[dict(ropa=(110, 80, 70), gorro="gorra", cg=(90, 70, 70), pelo=P1, bigote=True), dict(ropa=(70, 100, 150), pelo=P2, peinado="moño", falda=(80, 70, 110)), dict(ropa=(130, 60, 80), gorro="boina", cg=(200, 60, 70), pelo=P1), dict(ropa=(90, 120, 100), pelo=(220, 214, 220), peinado="largo", gafas=True), dict(ropa=(240, 240, 250), pelo=P3, gafas=True, barba=True)],
    mex=[dict(piel=MORENA, ropa=(255, 246, 226), pelo=P3, falda=(230, 70, 60)), dict(piel=(180, 104, 66), ropa=(40, 170, 160), pelo=P3, peinado="largo", falda=(255, 240, 210)), dict(piel=MORENA, ropa=(250, 190, 60), pelo=P3, falda=(60, 110, 190)), dict(piel=(206, 134, 90), ropa=(230, 90, 120), pelo=P3, peinado="moño", falda=(250, 226, 180)), dict(piel=MORENA, ropa=(255, 246, 226), pelo=(200, 196, 206), peinado="largo", falda=(40, 150, 120))],
    bri=[dict(ropa=KAKI, gorro="casco", cg=(130, 120, 80), pelo=P1), dict(ropa=(180, 148, 88), gorro="casco", cg=(120, 112, 76), pelo=P2, bigote=True), dict(ropa=KAKI, gorro="casco", cg=(140, 126, 84), pelo=P3), dict(ropa=(160, 130, 76), gorro="casco", cg=(126, 116, 80), pelo=(200, 90, 50))],
    ale=[dict(ropa=GRIS, gorro="casco", cg=(90, 104, 110), pelo=P2, bigote=True), dict(ropa=(120, 140, 140), gorro="gorra", cg=(100, 116, 120), pelo=P1), dict(ropa=GRIS, gorro="casco", cg=(84, 98, 104), pelo=P3, barba=True)],
    fra=[dict(ropa=(110, 160, 220), gorro="casco", cg=(80, 130, 200), pelo=P1, bigote=True), dict(ropa=(120, 168, 226), gorro="casco", cg=(84, 134, 204), pelo=P3, barba=True), dict(ropa=(110, 160, 220), gorro="casco", cg=(80, 130, 200), pelo=P2)],
    esp=[dict(ropa=(150, 160, 180), gorro="casco", cg=METAL, pelo=P1, barba=True), dict(ropa=(180, 60, 60), gorro="casco", cg=METAL, pelo=P3, barba=True, bigote=True)])
POSES = dict(normal=dict(mi=(-110, -230), md=(110, -230)), alto=dict(mi=(-150, -560), md=(160, -570)), saluda=dict(mi=(-110, -230), md=(170, -560)), abraza=dict(mi=(40, -330), md=(-30, -300)), empuja=dict(mi=(180, -380), md=(210, -340)),
             lleva=dict(mi=(-90, -620), md=(90, -620)), corre=dict(paso(1.1)), corre2=dict(paso(4.2)), señala=dict(mi=(-110, -230), md=(200, -420), gd="señala", ad=-.2), para=dict(mi=(-160, -400), md=(190, -420), ad=-.9), agarra=dict(mi=(-120, -260), md=(190, -400), gd="agarra"), fusil=dict(mi=(60, -300), md=(150, -360), gi="puño", gd="puño"), rifle=dict(mi=(60, -300), md=(150, -360), gi="puño", gd="puño"))
def _fusil(cr): poli(cr, [(-60, -270), (-40, -296), (60, -330), (260, -400), (266, -386), (70, -310), (-20, -246)]); vol(cr, (150, 90, 50), 7); linea(cr, [(200, -384), (330, -430)], 12); linea(cr, [(200, -384), (326, -428)], 6, METAL)
def _per(cr, g, tipo, expr, pose, mx):
    persona(cr, 0, 0, 1, expr, (mx / 10, 0), 0.0, sombra_=False, **GENTE[g][tipo % len(GENTE[g])], **POSES[pose])
    if pose in ("fusil", "rifle"): _fusil(cr)
def per(cr, g, tipo, x, y, e, expr="normal", pose="normal", mx=0, r=0.0, ex=1): spr(cr, _per, (g, tipo, expr, pose, mx), x, y, e, r, ex)
def masa(cr, g, x0, x1, y, e, t, n, exprs=("susto",), poses=("normal",), s=1, fila=26, v=2.0, mx=0, dx=0.0, ex=1):
    """Gente apretada; con dx se desplazan en bucle."""
    rg = np.random.default_rng(s); o = sorted((float(rg.uniform(-fila, fila)), i) for i in range(n)); an = x1 - x0
    for dy, i in o:
        x = x0 + ((i + .5) / n * an + dx) % an if dx else lerp(x0, x1, (i + .5) / n)
        ps = ("corre", "corre2")[int(t * 5 + i) % 2] if poses == "corre" else poses[(i * 3 + s) % len(poses)]
        per(cr, g, i * 3 + s, x + 5 * math.sin(t * v + i * 1.7), y + dy - (abs(math.sin(t * 9 + i)) * 16 if poses == "corre" else 5 * math.sin(t * v * 1.3 + i)), e, exprs[(i + s) % len(exprs)], ps, mx, .035 * math.sin(t * v + i * 2.1), ex)
def corre(t, v=8): return paso(t * v)

# ---------- objetos ----------
def billete(cr, x, y, e=1.0, n=1, r=0.0, sello=None, marca=None, t=0.0, quemado=False):
    """Billete de tren grande. sello = texto del sello; marca = color."""
    with en(cr, x, y, e, r):
        cr.move_to(-230, -110); cr.line_to(230, -110); cr.line_to(230, -28); cr.arc_negative(230, 0, 28, -TAU / 4, TAU / 4); cr.line_to(230, 110); cr.line_to(-230, 110); cr.line_to(-230, 28); cr.arc_negative(-230, 0, 28, TAU / 4, -TAU / 4); cr.close_path(); vol(cr, PAPEL, 10)
        caja(cr, -196, -92, 392, 40, 6); vol(cr, COL[n - 1], 5); texto(cr, DEST[n - 1], 0, -72, 30, "billete", BLANCO, borde=5, fondo=0, maxw=370); texto(cr, str(n), -140, 26, 120, "billete", COL[n - 1], fondo=.06); [linea(cr, [(-50, -14 + j * 34), (180 - (j % 2) * 50, -14 + j * 34)], 8, (214, 180, 130)) for j in range(3)]
        if quemado: [(suave(cr, [(a, 118), (a + 20, 70), (a + 46, 96), (a + 70, 60), (a + 90, 118)]), vol(cr, (90, 50, 50), 6)) for a in (-60, 70)]
        if sello:
            with en(cr, 70, 20, 1, -.16): caja(cr, -120, -44, 240, 88, 12); col(cr, marca or ROJO); cr.set_line_width(11); cr.stroke(); texto(cr, sello, 0, 0, 58, "billete", marca or ROJO, borde=0, fondo=0, maxw=216)
def tablero(cr, x, y, e=1.0, val=(), t=0.0, foco=None, visto=()):
    """Panel de salidas: cinco destinos y su casilla. val = textos ya revelados (None = apagada); visto = filas ya hechas."""
    with en(cr, x, y, e):
        [linea(cr, [(sg * 380, -760), (sg * 380, -340)], 18, (90, 60, 70)) for sg in (-1, 1)]; caja(cr, -640, -350, 1280, 700, 26); vol(cr, (120, 66, 50), 13); caja(cr, -604, -314, 1208, 628, 14); vol(cr, (40, 34, 62), 9, brillo=False)
        for j in range(5):
            yy = -248 + j * 124; caja(cr, -580, yy - 52, 1160, 104, 10); vol(cr, (84, 70, 120) if foco == j else (58, 50, 88), 6, som=.15); caja(cr, -566, yy - 38, 78, 76, 10); vol(cr, COL[j], 6); texto(cr, str(j + 1), -527, yy, 54, "billete", BLANCO, fondo=.05)
            texto(cr, DEST[j], -160, yy, 56, "billete", (255, 226, 150), fondo=.04, maxw=590); v = val[j] if j < len(val) else None
            caja(cr, 190, yy - 40, 370, 80, 8); vol(cr, (26, 20, 44), 5, brillo=False)
            if v: texto(cr, v, 375, yy, 50, "billete", AMARILLO if j != 4 else (255, 110, 90), fondo=.04, maxw=340)
            elif j in visto: linea(cr, [(340, yy), (366, yy + 24), (416, yy - 26)], 16, (110, 230, 120))
            else: [(elipse(cr, 310 + q * 44, yy, 9, 9), plano(cr, (120, 110, 160), 0, .5 + .5 * math.sin(t * 6 - q + j))) for q in range(4)]
def vagon(cr, x, y, n, t):
    """Vagón del tren: cada ventana es una época."""
    with en(cr, x, y + 4 * math.sin(t * 14 + n)):
        caja(cr, -290, -470, 580, 420, 40); vol(cr, COL[n], 13); caja(cr, -310, -492, 620, 50, 22); vol(cr, osc(COL[n], .35), 10); caja(cr, -210, -400, 420, 250, 30); vol(cr, (30, 26, 60), 10, brillo=False); cr.save(); caja(cr, -204, -394, 408, 238, 26); cr.clip()
        if n == 0: [fuego(cr, -140 + j * 140, -150, 190, 230, t, j) for j in range(3)]
        elif n == 1: cr.rectangle(-210, -400, 420, 260); plano(cr, (240, 120, 80)); [(caja(cr, -170 + j * 100, -340, 40, 200, 8), vol(cr, PAPEL, 7)) for j in range(4)]; humo(cr, 0, -150, t, 4, .5)
        elif n == 2: cr.rectangle(-210, -400, 420, 260); plano(cr, (110, 160, 240)); [(elipse(cr, -200 + (j * 67 + 20 * math.sin(t + j)) % 410, -400 + (t * 90 + j * 53) % 260, 10, 10), plano(cr, BLANCO)) for j in range(16)]; suave(cr, [(-260, -120), (-120, -210), (40, -180), (260, -210), (260, -100)]); vol(cr, BLANCO, 8)
        elif n == 3: cr.rectangle(-210, -400, 420, 260); plano(cr, (40, 190, 200)); vaso(cr, 0, -160, .5, "picaro", t)
        else: cr.rectangle(-210, -400, 420, 260); plano(cr, (150, 200, 90)); reloj(cr, 0, -275, .55, t)
        cr.restore(); caja(cr, -210, -400, 420, 250, 30); plano_borde(cr, 10); caja(cr, -62, -138, 124, 70, 10); vol(cr, PAPEL, 7); texto(cr, str(n + 1), 0, -103, 58, "billete", COL[n], fondo=.05)
        for q in (-190, 190): elipse(cr, q, -30, 48, 48); vol(cr, (80, 76, 110), 10); a = t * 9; linea(cr, [(q - 30 * math.cos(a), -30 - 30 * math.sin(a)), (q + 30 * math.cos(a), -30 + 30 * math.sin(a))], 10, METAL)
def vaso(cr, x, y, e=1.0, expr="picaro", t=0.0, mira=(0, 0), nivel=1.0, c=(96, 190, 160)):
    with en(cr, x, y, e):
        poli(cr, [(-190, -460), (190, -460), (150, 0), (-150, 0)]); vol(cr, (224, 246, 255), 12, som=.12); q = 390 * nivel; w1 = 150 + 40 * q / 460; ys = [(-w1 + j * w1 / 4, -q + 9 * math.sin(t * 4 + j)) for j in range(9)]
        if nivel > .03: poli(cr, [(-140, -14)] + [(a * .95, b) for a, b in ys] + [(140, -14)]); vol(cr, c, 8, som=.2)
        [(elipse(cr, -90 + j * 44, -40 - (t * 90 + j * 73) % max(q - 50, 40), 9, 9), plano(cr, BLANCO, 0, .6)) for j in range(5)]; linea(cr, [(-160, -420), (-134, -110)], 16, BLANCO, .8)
        if expr: ojos(cr, 0, -240, 54, expr, mira, t, c); boca(cr, 0, -120, 58, expr, t)
def reloj(cr, x, y, e=1.0, t=0.0, hora=7.5, c=(230, 70, 60)):
    with en(cr, x, y, e):
        elipse(cr, 0, 0, 210, 210); vol(cr, c, 13); elipse(cr, 0, 0, 172, 172); vol(cr, (255, 250, 232), 9, som=.18)
        [linea(cr, [(math.cos(a) * 138, math.sin(a) * 138), (math.cos(a) * 158, math.sin(a) * 158)], 11) for a in [TAU * j / 12 for j in range(12)]]
        for a, l, w in ((TAU * hora / 12 - TAU / 4, 88, 20), (TAU * (hora % 1) - TAU / 4, 132, 14)): linea(cr, [(0, 0), (math.cos(a) * l, math.sin(a) * l)], w)
        elipse(cr, 0, 0, 16, 16); vol(cr, AMARILLO, 5)
def casco_t(cr, x, y, e, incl=0.0, flip=1, c=(130, 120, 80)):
    """Casco Brodie para la cabeza de tique (mismos x, y, e que el muñeco)."""
    with en(cr, x + math.sin(incl) * 330 * e * flip, y - 640 * e, e, incl * 1.3 * flip): cr.move_to(-112, 16); cr.curve_to(-104, -92, 104, -92, 112, 16); cr.close_path(); vol(cr, c, 10); cr.move_to(-164, 26); cr.curve_to(-120, 0, 120, 0, 164, 26); cr.curve_to(120, 50, -120, 50, -164, 26); cr.close_path(); vol(cr, cla(c, .08), 9)
def cubo(cr, x, y, e=1.0, r=0.0, c=(60, 190, 230)):
    with en(cr, x, y, e, r): cr.new_path(); cr.arc(0, -96, 60, TAU / 2, TAU); col(cr, INK); cr.set_line_width(9); cr.stroke(); poli(cr, [(-62, -100), (62, -100), (46, 0), (-46, 0)]); vol(cr, METAL, 9); elipse(cr, 0, -100, 60, 15); vol(cr, c, 7)
def _carreta(cr, x, y, e, t, carga=3, c=(190, 110, 60), ex=1):
    with en(cr, x, y, e, .015 * math.sin(t * 9 + x), ex):
        sombra(cr, 0, 4, 330)
        for j in range(carga): q = [(-150, -190, 130, 150, (220, 90, 80)), (10, -200, 170, 160, (250, 190, 80)), (-90, -330, 160, 130, (90, 150, 210)), (90, -340, 110, 120, (160, 110, 190))][j]; caja(cr, q[0] - 20, q[1] - 10, q[2], q[3], 12); vol(cr, q[4], 8); linea(cr, [(q[0] - 10, q[1] + 50), (q[0] + q[2] - 30, q[1] + 50)], 7, osc(q[4], .4))
        poli(cr, [(-250, -110), (230, -110), (210, -36), (-230, -36)]); vol(cr, c, 10); linea(cr, [(220, -76), (400, -110)], 26); linea(cr, [(220, -76), (398, -110)], 13, c)
        for q in (-140, 130): elipse(cr, q, -52, 62, 62); vol(cr, osc(c, .2), 10); elipse(cr, q, -52, 40, 40); vol(cr, (240, 200, 130), 6); [linea(cr, [(q, -52), (q + 44 * math.cos(a + t * 2), -52 + 44 * math.sin(a + t * 2))], 8, osc(c, .3)) for a in [TAU * j / 6 for j in range(6)]]
def dado(cr, x, y, e=1.0, r=0.0, n=6, expr=None, t=0.0, c=(255, 250, 240), rojo=False):
    P_ = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}
    with en(cr, x, y, e, r):
        poli(cr, [(-150, -150), (-90, -214), (214, -214), (150, -150)]); vol(cr, cla(c, .5), 11); poli(cr, [(150, -150), (214, -214), (214, 90), (150, 150)]); vol(cr, osc(c, .25), 11); caja(cr, -150, -150, 300, 300, 34); vol(cr, (240, 60, 60) if rojo else c, 12)
        if expr: ojos(cr, 0, -30, 50, expr, (0, 0), t, c); boca(cr, 0, 74, 50, expr, t)
        else: [(elipse(cr, a * 78, b * 78, 30, 30), vol(cr, BLANCO if rojo else (60, 30, 80), 6)) for a, b in P_[n]]
def pan(cr, x, y, e=1.0, expr="agotado", t=0.0, r=0.0):
    with en(cr, x, y, e, r): suave(cr, [(-150, 90), (-170, -40), (-130, -120), (0, -140), (130, -120), (170, -40), (150, 90), (0, 104)]); vol(cr, (150, 88, 48), 12); suave(cr, [(-120, 66), (-134, -30), (-100, -88), (0, -104), (100, -88), (134, -30), (120, 66), (0, 78)]); vol(cr, (214, 160, 96), 7); [(elipse(cr, a, b, 8, 6), plano(cr, (150, 100, 60))) for a, b in ((-80, 40), (70, 50), (-96, -40), (92, -46), (0, -84))]; (ojos(cr, 0, -24, 34, expr, (0, 0), t, (214, 160, 96)), boca(cr, 0, 38, 32, expr, t)) if expr else None
def nieva(cr, t, n=70, s=3):
    g = np.random.default_rng(s)
    for i in range(n): x = (g.random() * 2100 + 60 * math.sin(t + i) - t * 40) % 2100 - 80; y = (g.random() * 1200 + t * (70 + 90 * g.random())) % 1200 - 60; r = 4 + 7 * g.random(); elipse(cr, x, y, r, r); plano(cr, BLANCO, 0, .9)
def chispas(cr, t, n=34):
    g = np.random.default_rng(9)
    for i in range(n): x = (g.random() * 2000 + t * 80 + 40 * math.sin(t * 2 + i)) % 2000 - 40; y = 1100 - (g.random() * 1200 + t * (120 + 120 * g.random())) % 1200; r = 4 + 6 * g.random(); elipse(cr, x, y, r, r); plano(cr, ((255, 200, 70), (255, 130, 40))[i % 2], 0, .9)
def canoa(cr, x, y, e, t, tipo=0, c=(170, 96, 56), carga=True, ex=1):
    y += 6 * math.sin(t * 1.8 + x)
    with en(cr, x, y, e, .02 * math.sin(t * 1.5 + x), ex):
        per(cr, "mex", tipo, -60, 60, .62, "normal", "agarra", 5); linea(cr, [(70, -230), (130 + 20 * math.sin(t * 3), 70)], 18); linea(cr, [(70, -230), (130 + 20 * math.sin(t * 3), 70)], 10, (230, 170, 100))
        if carga: [(elipse(cr, 150 + (j % 3) * 46, -44 - (j // 3) * 36, 28, 24), vol(cr, ((250, 200, 50), (230, 70, 60), (90, 190, 80))[j % 3], 6)) for j in range(6)]
        cr.move_to(-340, -70); cr.curve_to(-200, -20, 200, -20, 340, -70); cr.curve_to(300, 50, 220, 60, 120, 60); cr.line_to(-160, 60); cr.curve_to(-260, 60, -310, 40, -340, -70); cr.close_path(); vol(cr, c, 10)
def penacho(cr, x, y, e, t=0.0):
    with en(cr, x, y, e):
        for j in range(11): a = -TAU / 4 + (j - 5) * .2 + .02 * math.sin(t * 3 + j); q = (math.cos(a), math.sin(a)); suave(cr, [(q[0] * 60 - q[1] * 14, q[1] * 60 + q[0] * 14), (q[0] * 200 - q[1] * 30, q[1] * 200 + q[0] * 30), (q[0] * 270, q[1] * 270), (q[0] * 200 + q[1] * 30, q[1] * 200 - q[0] * 30), (q[0] * 60 + q[1] * 14, q[1] * 60 - q[0] * 14)]); vol(cr, ((20, 170, 110), (40, 200, 150))[j % 2], 7); elipse(cr, q[0] * 214, q[1] * 214, 13, 13); vol(cr, (60, 120, 230), 4)
def cuitla(cr, x, y, e, expr, t, mira=(0, 0), **k): penacho(cr, x, y - 520 * e, e, t); persona(cr, x, y, e, expr, mira, t, piel=MORENA, pelo=P3, ropa=(40, 160, 170), falda=(250, 200, 70), **k); caja(cr, x - 104 * e, y - 566 * e, 208 * e, 34 * e, 8); vol(cr, AMARILLO, 6)
def explo(cr, x, y, k, e=1.0):
    """Explosión de tierra (sin personas)."""
    if not 0 < k < 1: return
    q = ease(min(k * 2.4, 1)); a = 1 - ramp(k, .6, 1); halo(cr, x, y - 60 * e, 260 * e * q, (255, 210, 90), .9 * a)
    for i in range(9): an = -math.pi * (i + .5) / 9; r = 250 * e * q; s_ = (46 - 30 * k) * e; elipse(cr, x + math.cos(an) * r * .7, y + math.sin(an) * r + 240 * e * k * k, s_, s_); vol(cr, ((130, 80, 60), (255, 170, 60), (170, 110, 80))[i % 3], 6)
def granos(cr, x, y, e, r=0.0, flip=1):
    """Granos de la viruela sobre la cara de tique (dibujo suave, sin detalle)."""
    with en(cr, x, y - 544 * e, e, r, flip): [(elipse(cr, a, b, q, q), vol(cr, (240, 110, 100), 4)) for a, b, q in ((-74, 34, 11), (-60, 66, 8), (74, 30, 10), (62, 70, 8), (-30, -60, 8), (34, -64, 9), (0, 84, 8), (-84, -30, 8), (84, -4, 7))]
def tiq(cr, x, y, e, expr, mira, t, **k): tique(cr, x, y, e, expr, mira, t, **k)

# =================== INTRO ===================
@esc_
def panel(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 560, .08):
            capa(cr, estacion, 780); [vagon(cr, 1760 - j * 620 - 90 * k, 830, (4 - j) % 5, t) for j in range(-1, 4)]; humo(cr, 1500, 260, t, 5, 1.0, (230, 200, 190))
            x = lerp(200, 760, ease(clamp(u / 1.7))); tiq(cr, x, 1020, 1.05, "feliz" if u > 1.7 else "susto", (.5, .1), t, **(corre(t, 9) if u < 1.7 else dict(md=(150, -420), mi=(-130, -260), gd="agarra")))
            for j in range(5):
                if u > 1.6 + j * .16: billete(cr, x + 190 + j * 46, 600 - 18 * j + 6 * math.sin(t * 3 + j), .62 * rebote((u - 1.6 - j * .16) / .3), j + 1, -.5 + j * .24)
    else:
        with cam(cr, k, 1.0, 960, 500, .05):
            capa(cr, estacion, 780); tablero(cr, 1080, 440, .98, (), t, int(t * 2) % 5); tiq(cr, 260, 1030, 1.0, "duda" if u < 4 else "picaro", (.8, -.5), t, md=(170, -470 + 12 * math.sin(t * 4)), gd="señala", ad=-.4)
        if u > 1.0:
            v = u - 4.2; rotulo(cr, "¿NI UN DÍA?", 1080, 930, 110, "billete", -.03, (u - 1.0) / .3)
            if v > 0: q = 1 + .7 * (1 - clamp(v / .2)); linea(cr, [(1080 - 420 * q, 980), (1080 - 420 * q + 840 * q * clamp(v / .25), 880)], 40); linea(cr, [(1080 - 420 * q, 980), (1080 - 420 * q + 840 * q * clamp(v / .25), 880)], 24, ROJO)

@esc_
def puertas(cr, t, i, u, k):
    if i == 0:
        a = u < 3.6; n = 0 if a else 3; v = u if a else u - 3.6
        with cam(cr, clamp(v / 3.6), 1.05, 900, 620, .1):
            capa(cr, estacion, 780, dx=-20 * v); vagon(cr, 1140, 830, n, t); vagon(cr, 500, 830, (n + 4) % 5, t); vagon(cr, 1780, 830, n + 1, t); tiq(cr, 470, 1040, 1.12, "susto", (.8, -.3), t, md=(200, -430), gd="señala", ad=-.2)
            if a: chispas(cr, t, 20)
            else: tiembla(cr, 1140, 600, 330, -.5, .5, 2)
        rot(cr, "¿VUELVES?" if a else "¿AGUA?", v, .5, 1140, 190, 104)
    elif i == 1:
        with cam(cr, k, 1.04, 1100, 440, .12):
            capa(cr, estacion, 780); reloj(cr, 1120, 440, 1.6 + .05 * math.sin(t * 12) * (u > 2.4), t); tiq(cr, 420, 1040, 1.1, "susto" if u < 2.4 else "panico", (.8, -.5), t, mi=(-150, -470), md=(150, -500)); u > 2.4 and [tiembla(cr, 1120, 440, 380, a - .3, a + .3, 2) for a in (0, TAU / 2)]
        rot(cr, "7:30", u, 2.4, 1120, 900, 150)
    else:
        with cam(cr, k, 1.03, 960, 600, .07):
            capa(cr, estacion, 780); tiq(cr, 960, 1060, 1.1, "picaro", (0, 0), t, mi=(-190, -470), md=(190, -470), gi="agarra", gd="agarra")
            for j in range(5): a = -1.0 + j * .5; billete(cr, 960 + 640 * math.sin(a), 640 - 400 * math.cos(a) + 12 * math.sin(t * 3 + j), .8 + (.12 if int(u * 2.2) % 5 == j else 0), j + 1, a * .5)
        rot(cr, "ELIGE UNO", u, .3, 960, 960, 100)

# =================== 1 · LONDRES 1666 ===================
def panaderia(cr, y=780):
    londres1666(cr, y, 0); caja(cr, 620, 180, 760, 620, 6); vol(cr, (250, 214, 150), 11, d=.03); poli(cr, [(560, 190), (1000, 20), (1440, 190)]); vol(cr, (170, 70, 60), 11); [linea(cr, [(q, 190), (q, 780)], 18, (92, 48, 40)) for q in (630, 1000, 1370)]; linea(cr, [(620, 470), (1380, 470)], 20, (92, 48, 40))
    for q in (720, 1130): caja(cr, q, 240, 150, 190, 8); vol(cr, (255, 206, 90), 9)
    caja(cr, 690, 540, 250, 170, 10); vol(cr, (90, 50, 60), 10); [(elipse(cr, 740 + j * 74, 680, 34, 24), vol(cr, (230, 160, 80), 7)) for j in range(3)]; caja(cr, 1100, 530, 190, 260, 10); vol(cr, (150, 84, 50), 11); caja(cr, 800, 484, 400, 60, 8); vol(cr, (110, 60, 46), 8); texto(cr, "PUDDING LANE", 1000, 514, 42, "billete", (255, 226, 150), fondo=.05)
@esc_
def pudding(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 1000, 560, .1):
            capa(cr, panaderia); h = clamp((u - 3.5) / 3); halo(cr, 815, 620, 300 + 200 * h, (255, 150, 50), .5 + .3 * h); fuego(cr, 815, 712, 150 + 70 * h, 90 + 150 * h, t); humo(cr, 820, 540, t, 6, .8 + .4 * h)
            tiq(cr, 380, 1020, 1.05, "normal" if u < 4.5 else "asco" if u < 6.4 else "susto", (.7, -.2), t, md=(80, -480) if 4.5 < u < 6.4 else (130, -260)); [(elipse(cr, 1560 + 60 * j, 1010 - 18 * j, 40, 24), vol(cr, (130, 120, 150), 7)) for j in range(1)]
        rot(cr, "2 SEPT · 1666", u, .8, 420, 170, 80)
    else:
        with cam(cr, k, 1.06, 1080, 420, .12):
            capa(cr, panaderia); [fuego(cr, x, 800, 240, h, t, x) for x, h in ((740, 330), (930, 420), (1190, 340))]; humo(cr, 1000, 220, t, 6, 1.4); chispas(cr, t)
            fam = clamp((u - 1.6) / 3.2); cr.save(); cr.rectangle(1290, -200, 900, 1300); cr.clip(); cr.restore()
            for j in range(2): q = clamp(fam * 1.5 - j * .5); per(cr, "lon", (3, 1)[j], lerp(1210, 1610 + j * 130, q), lerp(560, 608, q) - 90 * math.sin(q * math.pi), .56, "panico", "alto", 5, .3 * math.sin(q * math.pi)) if 0 < q else None
            caja(cr, 1440, 618, 560, 40, 6); vol(cr, (150, 84, 50), 9)
            cr.save(); caja(cr, 720, 240, 150, 190, 8); cr.clip(); per(cr, "lon", 1, 795, 640, .58, "susto", "abraza", 4, .02 * math.sin(t * 9)); cr.restore(); caja(cr, 720, 240, 150, 190, 8); plano_borde(cr, 10)
            tiq(cr, 330, 1060, .95, "panico", (.6, -.7), t, mi=(-130, -480), md=(170, -520))

def balcon(cr, y=780): londres1666(cr, y, 1); caja(cr, 980, -40, 760, 860, 6); vol(cr, (214, 160, 120), 11, d=.03); caja(cr, 1130, 150, 460, 460, 200); vol(cr, (80, 40, 70), 11)
def alcoba(cr, y=780):
    grad(cr, 0, y, (90, 40, 90), (170, 70, 100)); [(caja(cr, i * 170, -40, 84, y + 40, 0), plano(cr, BLANCO, 0, .07)) for i in range(12)]; caja(cr, 220, 130, 400, 460, 20); vol(cr, (150, 84, 50), 11); caja(cr, 250, 160, 340, 400, 10); vol(cr, (255, 140, 50), 8, brillo=False); linea(cr, [(420, 160), (420, 560)], 14, (150, 84, 50)); damas(cr, y, (190, 120, 80), (150, 86, 66)); caja(cr, 860, 180, 60, 720, 10); vol(cr, (150, 84, 50), 10); caja(cr, 1680, 380, 60, 520, 10); vol(cr, (150, 84, 50), 10)
@esc_
def alcalde(cr, t, i, u, k):
    if i == 0 and u < 5.3:
        with cam(cr, k, 1.03, 1200, 460, .12):
            capa(cr, balcon); [fuego(cr, x, 860, 260, h, t, x) for x, h in ((120, 420), (420, 300))]; cr.save(); cr.rectangle(1000, -200, 800, 760); cr.clip()
            persona(cr, 1360, 830, 1.05, "asco" if u < 2.6 else "chulo", (-.7, .3), t, pelo=(230, 226, 234), peinado="rizos", ropa=(250, 246, 236), ancho=1.3, bigote=True, mi=(-190, -420), md=(120, -300 + 20 * math.sin(t * 6)), sombra_=False); cr.restore()
            poli(cr, [(1290, 240), (1430, 240), (1500, 90 + 8 * math.sin(t * 3))]); vol(cr, (220, 60, 70), 9); elipse(cr, 1500, 92 + 8 * math.sin(t * 3), 22, 22); vol(cr, BLANCO, 6)
            caja(cr, 1080, 540, 560, 60, 8); vol(cr, (240, 200, 150), 10); [(caja(cr, 1100 + j * 68, 596, 34, 120, 14), vol(cr, (240, 200, 150), 8)) for j in range(8)]; caja(cr, 1080, 706, 560, 40, 8); vol(cr, (240, 200, 150), 10)
            tiq(cr, 640, 1050, .95, "susto", (.8, -.6), t, mi=(-190, -430), md=(180, -520 + 20 * math.sin(t * 8)))
        if u > 2.8: bocadillo(cr, "¡BAH! ¡UN PIS Y LISTO!", 700, 210, 74, (u - 2.8) / .3, (330, 100))
    elif i == 0:
        v = u - 5.3
        with cam(cr, clamp(v / 2), 1.04, 1200, 600, .08):
            capa(cr, alcoba); [fuego(cr, x, 566, 130, 200, t, x) for x in (330, 500)]; caja(cr, 900, 600, 800, 160, 30); vol(cr, (250, 246, 236), 10); elipse(cr, 1060, 590, 130, 60); vol(cr, BLANCO, 9)
            with en(cr, 1100, 640, .9, -TAU / 4 + .1): persona(cr, 0, 330, 1, "agotado", (0, 0), t, pelo=(230, 226, 234), peinado="rizos", ropa=(250, 246, 236), bigote=True, sombra_=False)
            suave(cr, [(1180, 560), (1400, 500 + 14 * math.sin(t * 2)), (1690, 560), (1710, 820), (1180, 830)]); vol(cr, (60, 110, 190), 11); [texto(cr, "Z", 1180 + j * 90, 420 - j * 90 + 10 * math.sin(t * 2 + j), 80 + j * 24, "billete", BLANCO) for j in range(3) if v > .3 + j * .3]
    else:
        with cam(cr, k, 1.03, 960, 600, .08):
            capa(cr, londres1666, 780); [fuego(cr, x, y, w, h, t, x) for x, y, w, h in ((110, 340, 240, 220), (420, 390, 260, 240), (700, 330, 240, 210), (1500, 330, 260, 240), (1790, 320, 240, 220))]; [fuego(cr, 60 + j * 300, 800, 300, 300 + 60 * (j % 2), t, j) for j in range(7)]; humo(cr, 960, 300, t, 7, 1.9); chispas(cr, t, 60)
            masa(cr, "lon", -200, 2100, 1000, .72, t, 7, ("panico", "susto"), "corre", 2, 20, dx=-u * 260 % 2300 + 1, ex=-1)
        n = int(13200 * ease(clamp((u - .8) / 1.6))); rot(cr, f"{n:,} CASAS".replace(",", "."), u, .6, 700, 150, 104); rot(cr, "87 IGLESIAS", u, 4.4, 1240, 320, 90, .03)

@esc_
def carro(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 640, .08):
            capa(cr, londres1666, 780); [fuego(cr, x, 800, 300, 340, t, x) for x in (80, 1840)]; [_carreta(cr, 260 + j * 520 + 8 * math.sin(t * 5 + j), 860, .85, t + j, 4 - j % 2, ((190, 110, 60), (160, 90, 70))[j % 2]) for j in range(4)]
            masa(cr, "lon", 120, 1820, 990, .74, t, 8, ("enfado", "panico", "susto"), ("lleva", "alto", "empuja"), 4, 30, 7); tiq(cr, 960, 1070, .9, "agotado", (0, -.4), t, mi=(-80, -640), md=(80, -640)); caja(cr, 850, 280 + 6 * math.sin(t * 9), 220, 120, 14); vol(cr, (150, 90, 60), 10); elipse(cr, 960, 340 + 6 * math.sin(t * 9), 20, 20); vol(cr, AMARILLO, 6); chispas(cr, t)
    else:
        with cam(cr, k, 1.03, 960, 600, .06):
            capa(cr, londres1666, 780); [fuego(cr, x, 800, 280, 320, t, x) for x in (60, 1860)]; _carreta(cr, 1300, 930, 1.25, 0, 1); persona(cr, 960, 1010, 1.0, "chulo", (-.7, 0), t, pelo=P1, gorro="chistera", cg=(60, 50, 70), ropa=(150, 60, 60), bigote=True, ancho=1.3, mi=(-210, -340 + 10 * math.sin(t * 5)), md=(130, -260), gi="abierta", ai=math.pi)
            tiq(cr, 440, 1030, 1.0, "normal" if u < 2.4 else "panico", (.8, -.1), t, md=(150, -330) if u < 2.4 else (150, -480), mi=(-130, -260) if u < 2.4 else (-150, -480)); [(elipse(cr, 640 + 26 * j, 660 - 200 * abs(math.sin(t * 3 + j)), 24, 24), vol(cr, AMARILLO, 7)) for j in range(3) if u > 2.4]
        rot(cr, "2 CHELINES", u, .4, 560, 170, 92)
        rot(cr, "40 LIBRAS", u, 2.8, 1250, 190, 110, .03); rot(cr, "×400", u, 5.6, 1520, 420, 170, -.04)

def catedral(cr, y=780):
    londres1666(cr, y, 1); P = (190, 150, 180); caja(cr, 500, 330, 1000, 480, 6); vol(cr, P, 11, d=.03); caja(cr, 880, 120, 240, 280, 4); vol(cr, cla(P, .1), 11); [(caja(cr, 550 + i * 128, 440, 76, 240, 38), vol(cr, (255, 160, 60), 9)) for i in range(7)]; caja(cr, 930, 580, 140, 220, 60); vol(cr, (110, 60, 60), 10)
@esc_
def plomo(cr, t, i, u, k):
    with cam(cr, k, 1.03, 980, 560, .1):
        capa(cr, catedral); [fuego(cr, x, 330, 260, 210, t, x) for x in (620, 1380)]; fuego(cr, 1000, 130, 220, 170, t, 3); PL = (170, 184, 214); q = clamp(u / 2.4)
        p = [(480, 316), (1520, 316)]; xs = [1520 - j * 80 for j in range(14)]; poli(cr, p + [(x, 350 + (150 + 90 * math.sin(j * 2.3)) * q * (.8 + .2 * math.sin(t * 3 + j)) if j % 2 else 356) for j, x in enumerate(xs)]); vol(cr, PL, 10)
        a = ease(clamp((u - 2.2) / 2.2)); xf = lerp(940, -200, a)
        if a > 0: suave(cr, [(1000, 790), (1100, 830), (1160, 900), (lerp(1100, 700, a), 960 + 10 * math.sin(t * 4)), (lerp(1000, 300, a), 990), (xf, 1020 + 10 * math.sin(t * 5)), (xf, 900 + 10 * math.sin(t * 4)), (lerp(980, 320, a), 870), (lerp(960, 640, a), 840), (900, 800)]); vol(cr, PL, 11); [linea(cr, [(lerp(1000, xf + 150, z), 900 + 26 * math.sin(z * 9 + t * 3)), (lerp(1000, xf + 150, z) - 90, 904 + 26 * math.sin(z * 9 + t * 3))], 8, BLANCO, .8) for z in (.1, .3, .5, .7, .9)]
        barril(cr, 360, 1010, 1.0); tiq(cr, 360, 830, .8, "susto" if a < .4 else "panico", (.6, .5), t, mi=(-150, -470), md=(150, -470), pi=(-46, 0), pd=(46, 0), sombra_=False); chispas(cr, t, 40)
    rot(cr, "PLOMO DERRETIDO", u, 2.6, 640, 130, 84)

def mapa_lon(cr):
    cr.rectangle(-W, -H, 3 * W, 3 * H); vol(cr, (236, 206, 150), 0, som=0, brillo=False); g = np.random.default_rng(4); cr.rectangle(-W, 860, 3 * W, 500); vol(cr, (70, 150, 210), 11, som=0); [linea(cr, [(x, 920 + (x * 7) % 120), (x + 100, 920 + (x * 7) % 120)], 7, BLANCO, .4) for x in range(0, W, 170)]
    [(caja(cr, 130 + i * 118 + g.uniform(-8, 8), 250 + j * 100 + g.uniform(-6, 6), 96, 74, 8), vol(cr, ((250, 170, 110), (240, 140, 100), (255, 200, 130))[int(g.integers(3))], 6)) for i in range(14) for j in range(6)]; caja(cr, 760, 442, 220, 180, 10); vol(cr, (170, 130, 180), 9)
@esc_
def diez(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 1050, 560, .08):
            capa(cr, londres1666, 780); h = 640 * ease(clamp((u - 1.4) / 1.2)); [fuego(cr, x, 800, 260, 260, t, x) for x in (60, 1860)]
            caja(cr, 890, 180, 560, 40 + h, 8); vol(cr, PAPEL, 11, som=.1); caja(cr, 860, 150, 620, 64, 30); vol(cr, MAD, 10); caja(cr, 860, 190 + h, 620, 56, 28); vol(cr, MAD, 10)
            if h > 500: texto(cr, "MUERTOS", 1170, 280, 84, "billete", ROJO, fondo=.05); [linea(cr, [(960, 390 + j * 52), (960 + 330 - (j % 3) * 60, 390 + j * 52)], 14, (130, 80, 80)) for j in range(6) if u > 2.8 + j * .15]
            tiq(cr, 480, 1040, 1.1, "agotado" if u < 1.6 else "susto" if u < 4.2 else "duda", (.8, -.4), t, mi=(-120, -300), md=(140, -480) if u > 4 else (130, -260))
        rot(cr, "MENOS DE 10", u, 4.2, 1170, 900, 110)
    elif i == 1:
        with cam(cr, k, 1.0, 960, 560, .04):
            capa(cr, mapa_lon); q = clamp((u - .8) / 6); X = lerp(1560, 420, q)
            [fuego(cr, X + 90 + a * 150, 380 + b * 190, 190, 200, t, a * 3 + b) for b in range(3) for a in range(int((1700 - X) / 150)) if X + 90 + a * 150 < 1800]
            xt = lerp(1500, -160, ease(clamp((u - 3.4) / 2.6))) if u > 3.4 else 1500; tiq(cr, xt, 860, .62, "feliz", (-.6, 0), t, flip=True, **(corre(t, 9) if u > 3.4 else {}))
        rot(cr, "FUEGO: 4 DÍAS", u, 1.0, 560, 140, 84); rot(cr, "TÚ: 30 MINUTOS", u, 4.2, 1250, 960, 84, .02)
    elif i == 2:
        with cam(cr, k, 1.03, 960, 580, .07):
            capa(cr, oficina, 780, (120, 90, 170)); persona(cr, 1330, 1010, 1.05, "duda" if u < 4.6 else "normal", (-.6, 0), t, pelo=(210, 206, 216), peinado="largo", ropa=(150, 90, 60), gafas=True, md=(-40, -270), mi=(-190, -280), gi="agarra", gd="agarra")
            with en(cr, 1190, 730, 1, -.05 + .02 * math.sin(t * 2)): caja(cr, -170, -120, 340, 240, 12); vol(cr, (60, 110, 160), 11); caja(cr, -150, -104, 300, 208, 6); vol(cr, PAPEL, 6); texto(cr, "1666", 0, 0, 110, "billete", (240, 96, 50), fondo=.05)
            tiq(cr, 460, 1030, 1.05, "duda", (.8, -.1), t, md=(80, -470)); [texto(cr, "?", 660 + j * 130, 330 - (j % 2) * 90 + 14 * math.sin(t * 3 + j), 160, "billete", (AMARILLO, NARANJA, ROSA)[j]) for j in range(3) if .8 + j * .7 < u]
        rot(cr, "¿CIENTOS? ¿MILES?" if u < 5.0 else "DE 80.000", u if u < 5.0 else u - 5.0, 1.4 if u < 5.0 else 0, 800, 130, 88)
    else:
        with cam(cr, k, 1.04, 960, 600, .06):
            capa(cr, campo_lon); humo(cr, 1400, 560, t, 7, 1.3); fuego(cr, 1480, 640, 200, 120, t); fuego(cr, 1250, 640, 160, 90, t, 2); masa(cr, "lon", 1200, 1900, 960, .6, t, 4, ("agotado", "normal"), ("normal", "abraza"), 6)
            tiq(cr, 640, 1030, 1.12, "agotado" if u < 2.6 else "feliz", (.2, 0), t, **(dict(md=(170, -520), gd="agarra") if u > 2.6 else corre(t, 6))); [(elipse(cr, 640 + a, 1030 - b, q, q * .7), plano(cr, (70, 50, 70), 0, .5)) for a, b, q in ((-60, 590, 26), (50, 690, 22), (-30, 330, 34), (60, 240, 26))]; humo(cr, 640, 330, t, 3, .4)
            if u > 2.6: billete(cr, 1000, 420, 1.0 * rebote((u - 2.6) / .3), 1, .08 + .02 * math.sin(t * 3), "VUELVES", (40, 150, 80), t, True)
def campo_lon(cr, y=700):
    grad(cr, 0, y, (90, 120, 210), (240, 170, 150), (255, 220, 150)); g = np.random.default_rng(3); [(poli(cr, [(1000 + i * 90, y), (1000 + i * 90, y - 130 - g.uniform(0, 70)), (1030 + i * 90, y - 90 - g.uniform(0, 60)), (1064 + i * 90, y - 150 - g.uniform(0, 40)), (1080 + i * 90, y)]), vol(cr, (120, 80, 100), 8)) for i in range(11)]
    suave(cr, [(-W, 2 * H), (-300, y), (400, y - 50), (1100, y + 10), (1700, y - 14), (2300, y), (2 * W, 2 * H)]); vol(cr, (130, 180, 90), 10, d=.02); [(poli(cr, [(q, 800), (q + 110, 660), (q + 220, 800)]), vol(cr, c, 9), poli(cr, [(q + 80, 800), (q + 110, 720), (q + 140, 800)]), plano(cr, (70, 50, 80), 6)) for q, c in ((60, (240, 226, 196)), (1000, (230, 190, 150)), (1560, (240, 226, 196)))]

# =================== 2 · ROMA 64 ===================
def escalera_r(cr):
    grad(cr, 0, H, (90, 40, 70), (170, 80, 70), (120, 50, 60)); [(caja(cr, i * 150 + (j % 2) * 75 - 100, j * 70, 138, 58, 6), plano(cr, (200, 100, 80), 0, .25)) for i in range(15) for j in range(16)]; caja(cr, 180, 120, 260, 330, 120); vol(cr, (255, 150, 50), 12, brillo=False)
    for j in range(9): poli(cr, [(2100 - j * 240, 260 + j * 110), (1860 - j * 240, 260 + j * 110), (1860 - j * 240, 370 + j * 110), (1860 - j * 240, 1300), (2100 - j * 240, 1300)]); vol(cr, mez((230, 160, 110), (180, 100, 90), j / 9), 9, d=.03, som=.15)
@esc_
def circo(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 1000, 580, .09):
            capa(cr, roma64, 780); q = clamp((u - 3.0) / 3); [fuego(cr, x, 790, 200 + 80 * q, (150 + 280 * q) * (1 if u > 2.6 + j * .5 else 0) + 4, t, j) for j, x in enumerate((1300, 1500, 1700, 1130, 860)) if u > 2.6 + j * .5]
            [linea(cr, [((u * 900 + j * 330) % 2300 - 200, 300 + j * 80), ((u * 900 + j * 330) % 2300 - 20, 286 + j * 80), ((u * 900 + j * 330) % 2300 + 40, 316 + j * 80)], 10, BLANCO, .6, True) for j in range(5) if u > 5.4]
            per(cr, "rom", 1, 1000, 960, .8, "normal" if u < 3.2 else "susto", "normal" if u < 3.2 else "alto", 6); tiq(cr, 470, 1030, 1.08, "feliz" if u < 3.2 else "susto", (.8, -.2), t, md=(170, -480) if u > 3.2 else (120, -250)); chispas(cr, t, int(60 * q))
        rot(cr, "ROMA · AÑO 64", u, .8, 560, 150, 92)
    else:
        with cam(cr, k, 1.06, 960, 560, .08, .012 * math.sin(t * 5)):
            capa(cr, escalera_r); halo(cr, 310, 300, 420, (255, 170, 60), .6); fuego(cr, 310, 450, 210, 260, t); q = (u * .55) % 1
            for j in range(6): z = j + q; per(cr, "rom", j * 2 + 1, 1980 - z * 240, 260 + z * 110 - 20 * abs(math.sin(t * 8 + j)), .72, ("panico", "susto")[j % 2], ("empuja", "alto")[j % 2], 0, 0, -1) if j != 3 else tiq(cr, 1980 - z * 240, 262 + z * 110 - 14 * abs(math.sin(t * 8)), .78, "panico", (-.7, .2), t, flip=True, mi=(-150, -430), md=(170, -440), sombra_=False)
        rot(cr, "SIN LUZ", u, 2.6, 960, 960, 100)

@esc_
def multitud(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.06, 960, 620, .08, .01 * math.sin(t * 7)):
            capa(cr, roma64, 780, dx=-60 * k); c = ease(clamp((u - 3.2) / 2.5)); [fuego(cr, x, 800, 260, 320, t, x) for x in (300, 700, 1200, 1600)]
            masa(cr, "rom", -100, 2050, 930, .72, t, 7, ("panico", "susto"), "corre", 3, 24, dx=u * 300 % 2150 + 1); tiq(cr, 960, 1040, 1.05, "susto" if c < .3 else "panico", (-.9 if u < 4.4 else .9, -.1), t, **corre(t, 10))
            fuego(cr, lerp(-260, 170, c), 1090, 480, 780, t, 1, "enfado", (.8, 0)); fuego(cr, lerp(2180, 1750, c), 1090, 480, 780, t, 4, "enfado", (-.8, 0)); chispas(cr, t, 60)
        rot(cr, "RODEADO", u, 5.4, 960, 160, 110)
    else:
        with cam(cr, k, 1.12, 960, 600, .14, .014 * math.sin(t * 6)):
            capa(cr, roma64, 780); [fuego(cr, x, 700, 300, 420, t, x) for x in (200, 700, 1200, 1700)]; a = 40 * ease(k)
            masa(cr, "rom", 100 + a, 1820 - a, 880, .82, t, 11, ("panico", "susto", "agotado"), ("empuja", "alto", "abraza"), 2, 20, 5); tiq(cr, 960, 950 + 6 * math.sin(t * 6), 1.05, "agotado", (0, -.7), t, mi=(-170, -600), md=(170, -600)); masa(cr, "rom", 40 + a, 1880 - a, 1270, .95, t, 8, ("panico", "agotado", "susto"), ("empuja", "abraza"), 5, 20, 5) if u > 1.2 else None
        rot(cr, "SIN AIRE", u, 2.6, 960, 140, 104)

@esc_
def antorchas(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 1000, 600, .08):
            capa(cr, roma64, 780); fuego(cr, 1650, 830, 420, 520, t); fuego(cr, 1400, 820, 260, 300, t, 3); q = ease(clamp(u / 2)); st = u > 2.6
            tiq(cr, lerp(200, 520, q), 1030, 1.02, "enfado" if not st else "susto", (.8, 0), t, md=(180, -300), mi=(-130, -280), gd="agarra"); cubo(cr, lerp(200, 520, q) + 196, 830, .9, .1 * math.sin(t * 5))
            [persona(cr, 930 + j * 300, 1000 + 20 * (j % 2), 1.05, "enfado", (-.8, 0), t + j, pelo=(P3, P1, P3)[j], barba=j != 1, ropa=c, falda=c, ancho=1.25, mi=(-210, -430 + 10 * math.sin(t * 4 + j)), md=(130, -260), gi="abierta", ai=-1.9) for j, c in enumerate(((120, 60, 110), (90, 70, 120), (140, 70, 80)))]
        if u > 3.2: bocadillo(cr, "¡QUIETO!", 1050, 190, 90, (u - 3.2) / .3, (-40, 130))
    elif u < 4.2:
        with cam(cr, k, 1.04, 960, 580, .1):
            capa(cr, roma64, 780); fuego(cr, 1500, 640, 300, 330, t)
            for j, x in enumerate((420, 860)):
                persona(cr, x, 1010, 1.05, "enfado", (.7, -.3), t + j, pelo=(P3, P1)[j], barba=True, ropa=((120, 60, 110), (140, 70, 80))[j], falda=((120, 60, 110), (140, 70, 80))[j], ancho=1.2, md=(170, -560 + 30 * math.sin(t * 7 + j)), gd="puño", mi=(-130, -260))
                f = (u * .8 + j * .5) % 1; X, Y = x + 180 + f * 700, 420 - 330 * math.sin(f * math.pi) + 120 * f
                with en(cr, X, Y, 1, f * 9): caja(cr, -12, -20, 24, 130, 8); vol(cr, MAD, 7); fuego(cr, 0, -10, 90, 110, t, j)
            chispas(cr, t, 40)
        if u > .8: bocadillo(cr, "¡TENEMOS PERMISO!", 640, 180, 76, (u - .8) / .3, (-60, 140))
    else:
        v = u - 4.2
        with cam(cr, clamp(v / 5), 1.04, 960, 600, .08):
            capa(cr, roma64, 780); [fuego(cr, x, 800, 260, 260, t, x) for x in (120, 1820)]; x = lerp(700, 1200, clamp(v / 5)); persona(cr, x, 1010, 1.05, "picaro", (.6, 0), t, pelo=P3, barba=True, ropa=(120, 60, 110), falda=(120, 60, 110), ancho=1.2, **dict(corre(t, 5), md=(-90, -330), mi=(-170, -350)))
            with en(cr, x - 250, 700, 1.3, .1 * math.sin(t * 5)): suave(cr, [(-110, 60), (-130, -40), (-50, -120), (50, -120), (130, -40), (110, 60), (0, 90)]); vol(cr, (190, 130, 80), 10); [(elipse(cr, -50 + j * 34, -120 - 10 * (j % 2), 20, 20), vol(cr, AMARILLO, 6)) for j in range(4)]
            tiq(cr, 360, 1040, 1.0, "duda", (.8, -.1), t, md=(80, -470)); [texto(cr, "?", 1500 + j * 110, 380 + 20 * math.sin(t * 3 + j), 170, "billete", AMARILLO) for j in range(2) if v > .5 + j * .4]

def neronp(cr, x, y, e, expr, t, mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, pelo=(200, 110, 50), peinado="rizos", ropa=(130, 50, 160), falda=(130, 50, 160), ancho=1.35, **k); [(elipse(cr, x + sg * (40 + j * 26) * e, y - (560 - j * 34) * e, 20 * e, 11 * e), vol(cr, AMARILLO, 5)) for sg in (-1, 1) for j in range(3)]
def lira(cr, x, y, e, r=0.0): 
    with en(cr, x, y, e, r): linea(cr, [(-60, -120), (-90, -20), (-40, 60), (40, 60), (90, -20), (60, -120)], 36, INK, 1, True); linea(cr, [(-60, -120), (-90, -20), (-40, 60), (40, 60), (90, -20), (60, -120)], 20, AMARILLO, 1, True); linea(cr, [(-74, -90), (74, -90)], 22); linea(cr, [(-74, -90), (74, -90)], 10, AMARILLO); [linea(cr, [(q, -88), (q, 60)], 5, BLANCO) for q in (-30, 0, 30)]
@esc_
def neron(cr, t, i, u, k):
    if i == 0:
        c = clamp((u - 3.4) / .6) ** 2
        with cam(cr, k, 1.03, 960, 580, .07):
            capa(cr, playa_tropical, 760)
            if u > 3.4:
                caja(cr, 1000, 860, 560, 60, 20); vol(cr, (230, 80, 90), 10); [caja(cr, q, 900, 30, 90, 6) or vol(cr, MAD, 7) for q in (1040, 1500)]
                linea(cr, [(1600, 330), (1600, 980)], 26); linea(cr, [(1600, 330), (1600, 980)], 14, PAPEL); cr.new_path(); cr.arc(1600, 330, 300, TAU / 2, TAU); cr.close_path(); vol(cr, (250, 200, 60), 11)
                with en(cr, 1240, 930, .95): neronp(cr, 0, 60, 1, "feliz", t, (-.5, 0), mi=(-150, -300), md=(170, -470 + 10 * math.sin(t * 3)), sombra_=False)
                tiq(cr, 520, 1030, 1.05, "duda" if u < 5 else "susto", (.8, -.2), t, mi=(-140, -300), md=(170, -400))
            if c < 1:
                cr.save(); cr.translate(960, 1080); cr.scale(1, max(1 - c, .01)); cr.translate(-960, -1080); capa(cr, roma64, 780); [fuego(cr, x, 800, 280, 380, t, x) for x in (240, 700, 1250, 1720)]; caja(cr, 640, 700, 640, 80, 8); vol(cr, (255, 232, 200), 10)
                neronp(cr, 960, 860, .98, "picaro", t, (0, -.3), mi=(-60, -330), md=(150, -360 + 20 * math.sin(t * 9)), sombra_=False); lira(cr, 900, 500, 1.1, -.1); caja(cr, 620, 770, 680, 340, 8); vol(cr, (240, 206, 170), 11); [texto(cr, "♪", 700 + j * 260, 250 + 30 * math.sin(t * 3 + j), 120, "DejaVu Sans", AMARILLO) for j in range(3)]; cr.restore()
        rot(cr, "ESTABA EN ANZIO", u, 4.6, 660, 150, 90)
    elif u < 4.6:
        with cam(cr, k, 1.03, 960, 600, .08):
            capa(cr, jardin_r); neronp(cr, 1400, 1000, 1.05, "normal", t, (-.7, 0), mi=(-210, -400), md=(130, -260)); masa(cr, "rom", 620, 1130, 980, .8, t, 4, ("agotado", "susto"), ("abraza", "normal"), 2, 20, 6); tiq(cr, 360, 1030, 1.0, "agotado", (.8, 0), t)
        rot(cr, "JARDINES ABIERTOS", u, 1.4, 780, 140, 84)
    else:
        v = u - 4.6
        with cam(cr, clamp(v / 4), 1.04, 960, 560, .08):
            capa(cr, roma64, 780, 0); [per(cr, "rom", j * 2, 400 + j * 380, 1010, .98, "picaro", ("normal", "señala", "normal", "normal")[j], (6, 6, -6, -6)[j]) for j in range(4)]; bocadillo(cr, "¡CANTÓ!", 560, 230, 70, (v - .2) / .3, (-30, 120)); bocadillo(cr, "¿CANTÓ?", 960, 150, 70, (v - .8) / .3, (-30, 160)); bocadillo(cr, "¡Y CON LIRA!", 1380, 240, 70, (v - 1.4) / .3, (-60, 120))
        rot(cr, "RUMOR", v, 1.9, 960, 940, 130)
def jardin_r(cr, y=780):
    grad(cr, 0, y, (90, 60, 160), (240, 130, 120), (255, 210, 130)); [(cr.move_to(q - 60, y), cr.curve_to(q - 80, y - 300, q - 20, y - 460, q, y - 500), cr.curve_to(q + 20, y - 460, q + 80, y - 300, q + 60, y), cr.close_path(), vol(cr, (40, 130, 90), 10)) for q in (100, 330, 1620, 1840)]; [(caja(cr, q, y - 330, 50, 330, 8), vol(cr, (255, 240, 214), 9), caja(cr, q - 16, y - 350, 82, 34, 6), vol(cr, (255, 240, 214), 8)) for q in (560, 760, 1120, 1330)]; caja(cr, 520, y - 392, 910, 46, 6); vol(cr, (255, 232, 200), 9)
    cr.rectangle(-W, y, 3 * W, H); vol(cr, (130, 190, 90), 10, som=0); [(poli(cr, [(q, 850), (q + 120, 690), (q + 240, 850)]), vol(cr, c, 9)) for q, c in ((480, (250, 226, 190)), (940, (230, 90, 80)))]

@esc_
def catorce(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.0, 960, 560, .05):
            cr.rectangle(-W, -H, 3 * W, 3 * H); vol(cr, (240, 200, 140), 0, som=0, brillo=False); suave(cr, [(-50, 700), (200, 640), (330, 420), (240, 200), (300, -60), (180, -60), (110, 200), (190, 420), (90, 580), (-50, 620)]); vol(cr, (70, 160, 220), 9)
            g = np.random.default_rng(5); est = [2, 1, 1, 0, 1, 2, 1, 1, 0, 0, 2, 1, 1, 0]                       # 0 a salvo · 1 dañado · 2 arrasado
            for j in range(14):
                x, y = 500 + (j % 5) * 262 + (j // 5) * 60, 290 + (j // 5) * 210; p = [(x + math.cos(a) * 128 * g.uniform(.86, 1.06), y + math.sin(a) * 112 * g.uniform(.86, 1.06)) for a in [TAU * q / 8 for q in range(8)]]; q = u > 1.0 + j * .2; suave(cr, p); vol(cr, ((110, 190, 90), (240, 150, 70), (80, 56, 76))[est[j]] if q else (250, 224, 180), 9); texto(cr, str(j + 1), x, y + 40, 56, "billete", BLANCO, fondo=.05)
                if est[j] and q: fuego(cr, x, y + 10, 120, (150 if est[j] == 2 else 90) * (1 if u < 3 or u > 3.8 else .25), t, j)
            tiq(cr, 210, 1060, .82, "susto", (.8, -.5), t)
        rot(cr, "6 DÍAS… Y OTRA VEZ", u, 1.6, 980, 110, 80); rot(cr, "SE SALVAN 4", u, 4.7, 1100, 935, 100, .02)
    elif i == 1:
        with cam(cr, k, 1.04, 1050, 560, .08):
            capa(cr, roma64, 780, 0); caja(cr, 800, 160, 640, 760, 26); vol(cr, (226, 214, 220), 14, d=.05); texto(cr, "MUERTOS", 1120, 280, 92, "billete", (150, 60, 70), fondo=.06); u > 1.4 and texto(cr, "?", 1120, 580, 380 + 14 * math.sin(t * 3), "billete", ROJO)
            per(cr, "rom", 3, 1640, 1010, 1.0, "duda", "normal", -7); tiq(cr, 470, 1040, 1.08, "duda" if u < 3 else "susto", (.8, -.3), t, md=(80, -470))
    else:
        with cam(cr, k, 1.04, 960, 580, .07):
            capa(cr, estacion, 780); tiq(cr, 700, 1050, 1.12, "feliz", (.6, -.2), t, md=(210, -430), gd="agarra"); billete(cr, 1180, 470, 1.35, 3, .05 + .03 * math.sin(t * 3)); [(elipse(cr, 900 + (j * 97) % 560, (t * 120 + j * 131) % 900, 10, 10), plano(cr, BLANCO)) for j in range(16)]

# =================== 3 · LENINGRADO 1941 ===================
def cocina_len(cr, y=760):
    grad(cr, 0, y, (60, 70, 130), (110, 120, 180)); [(caja(cr, i * 150, -40, 74, y + 40, 0), plano(cr, BLANCO, 0, .05)) for i in range(14)]; caja(cr, 1240, 110, 420, 460, 12); vol(cr, (190, 200, 220), 11); caja(cr, 1272, 142, 356, 396, 6); vol(cr, (130, 170, 240), 8, brillo=False); linea(cr, [(1450, 142), (1450, 538)], 16, (190, 200, 220)); suave(cr, [(1272, 538), (1272, 480), (1350, 500), (1460, 470), (1560, 500), (1628, 460), (1628, 538)]); vol(cr, BLANCO, 7); [linea(cr, [(1290 + j * 160, 160), (1440 + j * 160, 520)], 14, (250, 240, 200), .8) for j in range(2)]
    caja(cr, 130, 420, 210, 350, 16); vol(cr, (110, 80, 90), 11); caja(cr, 160, 560, 150, 110, 10); vol(cr, (40, 34, 60), 8); tubo(cr, [(236, 420), (236, 200), (236, -40)], 44, (120, 90, 100), 9); damas(cr, y, (150, 130, 160), (110, 96, 140))
def mesa(cr, x, y, w=900, c=(170, 110, 80)): [(caja(cr, x + sg * (w / 2 - 80) - 20, y, 40, 300, 8), vol(cr, osc(c, .2), 9)) for sg in (-1, 1)]; caja(cr, x - w / 2, y - 26, w, 56, 12); vol(cr, c, 11)
@esc_
def cerco(cr, t, i, u, k):
    if u < 4.0:
        with cam(cr, k, 1.0, 960, 560, .06):
            cr.rectangle(-W, -H, 3 * W, 3 * H); vol(cr, (214, 226, 250), 0, som=0, brillo=False); suave(cr, [(1240, -80), (1300, 200), (1500, 330), (1800, 360), (2100, 300), (2100, -80)]); vol(cr, (90, 160, 220), 10); suave(cr, [(-100, 520), (300, 500), (560, 420), (640, 260), (420, 100), (-100, 60)]); vol(cr, (90, 160, 220), 10); texto(cr, "LAGO LÁDOGA", 1660, 150, 50, "billete", BLANCO, fondo=.05); q = ease(clamp((u - .6) / 1.8))
            cr.new_path(); cr.arc(960, 560, 330, .9 - 2.0 * 0, .9 + 3.9 * q); col(cr, INK); cr.set_line_width(56); cr.stroke_preserve(); col(cr, ROJO); cr.set_line_width(36); cr.stroke(); [flecha(cr, 960 + 640 * math.cos(a), 560 + 560 * math.sin(a), 960 + 380 * math.cos(a), 560 + 380 * math.sin(a), 0, 44, ROJO, (u - 1 - j * .2) / .4) for j, a in enumerate((1.1, 2.0, 2.9, 3.8))]
            [(caja(cr, 840 + j * 62, 560 - h, 54, h + 40, 4), vol(cr, c, 7)) for j, (h, c) in enumerate(((80, (250, 206, 120)), (120, (240, 160, 150)), (150, (214, 190, 210)), (90, (130, 190, 200))))]; cr.new_path(); cr.arc(990, 410, 30, TAU / 2, TAU); cr.close_path(); vol(cr, AMARILLO, 6); tiq(cr, 260, 1050, .8, "susto", (.8, -.4), t, md=(170, -430), gd="señala", ad=-.4); nieva(cr, t, 40)
        rot(cr, "CERCADOS", u, 1.6, 960, 150, 104)
    else:
        v = u - 4.0
        with cam(cr, clamp(v / 5), 1.04, 960, 600, .08):
            capa(cr, leningrado, 780); masa(cr, "len", 760, 1840, 960, .84, t, 5, ("agotado", "duda"), ("abraza", "normal"), 1, 16); [per(cr, "len", (2, 1, 2)[j], 900 + j * 280, 1050, .52, ("susto", "agotado", "duda")[j], ("abraza", "normal", "abraza")[j], -5) for j in range(3)]; tiq(cr, 430, 1030, 1.02, "susto", (.8, .1), t, mi=(40, -330), md=(-30, -300)); nieva(cr, t)
        rot(cr, "2,5 MILLONES", v, .4, 700, 140, 96)

@esc_
def pan_esc(cr, t, i, u, k):
    with cam(cr, k, 1.04, 1000, 560, .1):
        capa(cr, cocina_len); 
        if i == 0:
            tiq(cr, 560, 1050, 1.05, "normal" if u < 5.4 else "susto", (.8, .2), t, mi=(-110, -330), md=(170, -330), gd="abierta"); mesa(cr, 1060, 800, 760); poli(cr, [(880, 780), (1240, 780), (1200, 700), (920, 700)]); vol(cr, (190, 60, 60), 10); caja(cr, 850, 660, 420, 40, 18); vol(cr, METAL, 9); elipse(cr, 1060, 742, 30, 30); vol(cr, BLANCO, 6)
            pan(cr, 1060, 600 + 6 * math.sin(t * 3), .62 * (rebote((u - 4.8) / .4) if u > 4.8 else 0), "agotado", t)
        else:
            tiq(cr, 470, 1050, 1.0, "asco", (.8, 0), t, mi=(-110, -300), md=(150, -340)); mesa(cr, 1130, 820, 900); pan(cr, 1080, 650, 1.05, "asco" if u > 1.6 else "normal", t)
            with en(cr, 1390, 300, 1.2, -.9 + .06 * math.sin(t * 9)): suave(cr, [(-90, 90), (-100, -60), (-40, -120), (50, -120), (100, -60), (90, 90)]); vol(cr, (190, 150, 100), 10); texto(cr, "SERRÍN", 0, 0, 44, "billete", BLANCO, fondo=.05)
            [(elipse(cr, 1270 - (j * 37) % 200 - 40, 330 + (t * 420 + j * 71) % 260, 9, 6), vol(cr, (236, 190, 120), 3)) for j in range(22)]
    if i == 0: rot(cr, "125 GRAMOS", u, 6.4, 1050, 150, 110)
    else: rot(cr, "SERRÍN", u, 1.8, 700, 150, 104)
sc_pan = sc_pan_esc

@esc_
def neva(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 580, .08):
            capa(cr, leningrado, 780, True); X = 1420; caja(cr, X - 70, 120, 140, 640, 70); vol(cr, (240, 246, 255), 12); elipse(cr, X, 780, 110, 110); vol(cr, (70, 130, 240), 12); h = lerp(430, 60, ease(clamp(u / 1.8))); caja(cr, X - 28, 720 - h, 56, h, 20); plano(cr, (70, 130, 240)); [linea(cr, [(X + 36, 180 + j * 60), (X + 64, 180 + j * 60)], 8) for j in range(8)]; ojos(cr, X, 760, 34, "agotado", (0, 0), t, (70, 130, 240)); boca(cr, X, 820, 32, "agotado", t)
            tiq(cr, 620 + 5 * math.sin(t * 34), 1040, 1.1, "agotado" if u < 3 else "susto", (.6, 0), t, mi=(40, -340), md=(-30, -300)); nieva(cr, t, 110); [humo(cr, 720, 480, t, 3, .35, (220, 230, 255))]
            if u > 3.4: [linea(cr, [(x, 40), (x, 160)], 8, INK) or (elipse(cr, x, 190, 30, 36), vol(cr, (90, 90, 130), 8)) for x in (300, 900)]
        rot(cr, "−30 °C", u, .8, 1000, 200, 130)
    else:
        with cam(cr, k, 1.03, 960, 620, .07):
            capa(cr, rio_helado); a = u < 2.4
            elipse(cr, 1360, 930, 170, 52); vol(cr, (20, 60, 140), 11, brillo=False); [linea(cr, [(1290, 930 + 8 * math.sin(t * 3)), (1400, 930 + 8 * math.sin(t * 3))], 8, (120, 190, 255), .8)]
            if a: persona(cr, 1610, 1010, .9, "agotado", (-.7, .4), t, ropa=(130, 60, 80), pelo=P1, gorro="boina", cg=(200, 60, 70), mi=(-190, -200 + 16 * math.sin(t * 4)), md=(-150, -230), incl=-.2); linea(cr, [(1430, 830), (1370, 920)], 8, (230, 190, 130)); tiq(cr, 900, 1020, 1.0, "susto", (.8, .3), t, md=(190, -260), incl=.12); cubo(cr, 1120, 960, .9)
            else:
                x = lerp(1050, 560, clamp((u - 2.4) / 4)); tiq(cr, x, 1010, 1.0, "agotado", (-.6, .2), t, flip=True, **dict(corre(t, 5), mi=(-120, -260), md=(-140, -240)), incl=.2); linea(cr, [(x + 120, 760), (x + 330, 930)], 10, (230, 190, 130)); [tubo(cr, [(x + 300, 1000 + q), (x + 480, 1004 + q), (x + 700, 1000 + q)], 16, MAD, 6) for q in (0, 26)]; caja(cr, x + 340, 950, 330, 34, 8); vol(cr, MAD, 9); cubo(cr, x + 430, 952, .95); cubo(cr, x + 580, 952, .95)
            nieva(cr, t)
def rio_helado(cr): leningrado(cr, 640); suave(cr, [(-W, 2 * H), (-200, 760), (600, 736), (1300, 756), (2200, 736), (2 * W, 2 * H)]); vol(cr, (170, 210, 250), 11, d=.02); [linea(cr, [(x, 800 + (x * 13) % 250), (x + 90, 790 + (x * 13) % 250), (x + 150, 806 + (x * 13) % 250)], 7, BLANCO, .8) for x in range(-40, W, 130)]

@esc_
def dado_esc(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 600, .06):
            capa(cr, leningrado, 780); b = u > 2.0; tiq(cr, 700, 1030, 1.1, "feliz" if not b else "duda", (.6, -.1), t, md=(170, -480), gd="agarra"); caja(cr, 1090, 300, 420, 440, 16); vol(cr, PAPEL, 12); caja(cr, 1090, 300, 420, 110, 16); vol(cr, ROJO, 10); texto(cr, "HOY" if not b else "MAÑANA", 1300, 356, 64, "billete", BLANCO, fondo=.05, maxw=380); linea(cr, [(1190, 570), (1270, 660), (1420, 480)], 50); linea(cr, [(1190, 570), (1270, 660), (1420, 480)], 30, (90, 200, 100)); nieva(cr, t)
    elif i == 1:
        with cam(cr, k, 1.0, 960, 560, .06):
            capa(cr, leningrado, 780, True); caja(cr, 420, 200, 1380, 700, 24); vol(cr, (36, 40, 90), 13, brillo=False); n = 50; q = int(750 * clamp((u - .5) / 3.2))   # 750 ventanas encendidas; una se apaga
            for j in range(750):
                if j <= q: x, y = 454 + (j % 50) * 26.6, 236 + (j // 50) * 43; caja(cr, x, y, 18, 28, 3); plano(cr, (255, 210, 90) if j != 431 or u < 6.0 else (70, 60, 110), 0)
            if u > 6.0: flecha(cr, 1500, 960, 454 + 31 * 26.6 + 30, 236 + 8 * 43 + 40, .2, 34, k=(u - 6.0) / .5)
            tiq(cr, 210, 1040, .9, "susto", (.8, -.4), t); nieva(cr, t, 40)
        rot(cr, "100.000 AL MES" if u < 5.4 else "1 DE CADA 750", u if u < 5.4 else u - 5.4, .8 if u < 5.4 else 0, 1000, 120, 92)
    else:
        with cam(cr, k, 1.04, 1000, 600, .06):
            capa(cr, leningrado, 780); v = (u % 1.5) / 1.5; b = abs(math.sin(v * math.pi * 2)) * (1 - v); dado(cr, 1200, 740 - 260 * b, 1.35, (1 - v) * 7 if v < .7 else .05, 1 + int(u / 1.5) % 6, None, t); sombra(cr, 1200, 960, 260 - 100 * b); tiq(cr, 560, 1040, 1.08, "panico" if v < .7 else "agotado", (.7, -.2), t, mi=(-130, -330), md=(130, -330)); nieva(cr, t)
        n = 1 + int(871 * ease(clamp((u - 2.4) / 4.0))); rot(cr, f"DÍA {n}", u, .6, 900, 150, 120)
sc_dado = sc_dado_esc

def almacen(cr, y=780):
    grad(cr, 0, y, (50, 80, 110), (80, 130, 140)); 
    for s_ in range(4): caja(cr, 40, 100 + s_ * 165, 1840, 26, 4); vol(cr, (170, 110, 70), 8)
    N = ("ARROZ", "TRIGO", "MAÍZ", "AVENA", "GUISANTES"); CC = ((250, 240, 220), (250, 200, 90), (255, 170, 60), (220, 190, 140), (130, 200, 100))
    for s_ in range(4):
        for j in range(12): c = CC[(j + s_ * 2) % 5]; x = 62 + j * 152; caja(cr, x, 100 + s_ * 165 - 112, 128, 112, 12); vol(cr, c, 8); texto(cr, N[(j + s_ * 2) % 5], x + 64, 100 + s_ * 165 - 52, 26, "billete", INK, borde=0, fondo=0, maxw=110)
    damas(cr, y, (150, 120, 120), (120, 90, 110))
@esc_
def semillas(cr, t, i, u, k):
    with cam(cr, k, 1.03, 960, 520, .09):
        capa(cr, almacen)
        if i == 0: tiq(cr, 640, 1040, 1.08, "feliz" if u < 3 else "duda", (.4 * math.sin(t * 2), -.6), t, md=(190, -520), gd="señala", ad=-.9); per(cr, "len", 4, 1240, 1020, 1.02, "agotado", "abraza", -4)
        else:
            mesa(cr, 960, 850, 1100, (150, 96, 76)); [(per(cr, "len", tp, x, 1050 + 4 * math.sin(t * 1.6 + tp), .98, "agotado", "abraza", mx)) for tp, x, mx in ((4, 700, 6), (3, 1000, 0), (0, 1290, -6))]; mesa(cr, 960, 900, 1300, (170, 110, 80)); [(caja(cr, 560 + j * 210, 780, 150, 104, 12), vol(cr, ((250, 240, 220), (250, 200, 90), (255, 170, 60), (220, 190, 140))[j], 9), texto(cr, ("ARROZ", "TRIGO", "MAÍZ", "AVENA")[j], 635 + j * 210, 832, 34, "billete", INK, borde=0, fondo=0)) for j in range(4)]
            tiq(cr, 260, 1050, .95, "susto", (.8, 0), t); u > 3.4 and [linea(cr, [(1700, 880), (1700, 800)], 34, (255, 246, 220)) or fuego(cr, 1700, 800, 40, 70, t)]
    if i == 0: rot(cr, "NO SE TOCA", u, 4.4, 960, 940, 100)
    else: rot(cr, "MUEREN 9", u, 4.0, 960, 140, 100)

def camion(cr, x, y, e, t, ex=1):
    with en(cr, x, y + 3 * math.sin(t * 20 + x), e, 0, ex):
        sombra(cr, 0, 6, 330); caja(cr, -300, -250, 380, 200, 16); vol(cr, (110, 140, 90), 11); [linea(cr, [(-240 + j * 90, -244), (-240 + j * 90, -60)], 7, (70, 100, 70)) for j in range(4)]; caja(cr, 90, -210, 170, 160, 26); vol(cr, (90, 124, 84), 11); caja(cr, 130, -184, 96, 66, 10); vol(cr, (180, 220, 255), 7); caja(cr, 240, -120, 80, 74, 12); vol(cr, (90, 124, 84), 9); elipse(cr, 318, -90, 16, 20); vol(cr, AMARILLO, 6)
        for q in (-210, -90, 200): elipse(cr, q, -30, 50, 50); vol(cr, (60, 56, 80), 10); elipse(cr, q, -30, 22, 22); vol(cr, METAL, 6)
        poli(cr, [(330, -110), (900, -190), (900, 30), (330, -70)]); col(cr, (255, 240, 160), .3); cr.fill()
def lago_h(cr): nieve_cielo(cr); suave(cr, [(-W, 2 * H), (-200, 640), (700, 626), (1500, 640), (2200, 624), (2 * W, 2 * H)]); vol(cr, (190, 220, 252), 11, d=.02); [linea(cr, [(x, 690 + (x * 17) % 360), (x + 100, 676 + (x * 17) % 360), (x + 170, 700 + (x * 17) % 360), (x + 260, 690 + (x * 17) % 360)], 6, (110, 160, 220), .8) for x in range(-60, W, 110)]
def nieve_cielo(cr): grad(cr, 0, 640, (14, 18, 84), (40, 60, 160), (120, 150, 230)); g = np.random.default_rng(2); [(elipse(cr, g.uniform(0, W), g.uniform(0, 460), 4, 4), plano(cr, BLANCO)) for _ in range(60)]; [pino(cr, 40 + i * 150, 640, .5 + .2 * (i % 3), (30, 70, 110)) for i in range(13)]
@esc_
def ladoga(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 640, .07):
            capa(cr, lago_h); [camion(cr, (u * 90 + j * 620) % 2500 - 300, 740, .5, t + j) for j in range(4)]; x = 560 + 90 * u; camion(cr, x + 120, 980, 1.25, t); cr.save(); cr.rectangle(-300, -300, 2600, 1000); cr.clip(); tiq(cr, x - 60, 960, .7, "feliz", (.6, -.2), t, md=(150, -520 + 16 * math.sin(t * 7)), sombra_=False); per(cr, "len", 2, x - 220, 960, .66, "agotado", "abraza", 4); cr.restore(); grietas(cr, x + 40, 1030, 320, 10, 3, clamp(u / 2)); nieva(cr, t)
        rot(cr, "SALEN 500.000", u, 4.2, 900, 160, 100)
    else:
        with cam(cr, k, 1.05, 960, 560, .1):
            capa(cr, tenochtitlan, 620, "noche"); [linea(cr, [(x, 760 + 10 * math.sin(t * 2 + x)), (x + 130, 760 + 10 * math.sin(t * 2 + x + 1))], 9, BLANCO, .4) for x in range(-40, W, 210)]; capa(cr, chinampa, 900); tiq(cr, 560, 1050, 1.08, "duda" if u < 2.6 else "susto", (.7, -.4), t, md=(180, -430)); billete(cr, 1300, 300, 1.05, 4, .05 * math.sin(t * 2))

# =================== 4 · TENOCHTITLAN 1520 ===================
@esc_
def lago(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 960, 440, .14):
            capa(cr, tenochtitlan, 620); [canoa(cr, (300 + j * 640 + u * 40) % 2300 - 150, 760 + (j % 2) * 90, .6, t, j) for j in range(3)]; capa(cr, chinampa, 940); tiq(cr, 360, 1070, .98, "feliz", (.7, -.6), t, md=(170, -520))
        rot(cr, "TENOCHTITLAN", u, .7, 760, 130, 100)
    else:
        with cam(cr, k, 1.03, 960, 620, .08):
            capa(cr, tenochtitlan, 560, dx=-30 * k); [canoa(cr, 260 + j * 620 - 60 * u + 200, 800, 1.0, t, j + 1) for j in range(3)]; capa(cr, chinampa, 900)
            for j in range(3): x = 1050 + j * 270; poli(cr, [(x - 110, 820), (x + 110, 820), (x + 130, 760), (x - 130, 760)]); vol(cr, (COL[1], AMARILLO, COL[2])[j], 8); caja(cr, x - 110, 900, 220, 60, 8); vol(cr, (230, 180, 120), 9); [(elipse(cr, x - 70 + q * 46, 890, 26, 22), vol(cr, ((230, 60, 50), (250, 200, 60), (90, 180, 80))[(q + j) % 3], 6)) for q in range(4)]
            [per(cr, "mex", j + 1, 1050 + j * 270, 1090, .76, "feliz", ("saluda", "normal", "agarra")[j], -5) for j in range(3)]; tiq(cr, 470, 1070, 1.05, "feliz", (.8, 0), t, **corre(t, 5))
        rot(cr, "200.000", u, .5, 800, 150, 120)

@esc_
def viruela(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.05, 760, 520, .14):
            capa(cr, tenochtitlan, 560, "ocaso"); capa(cr, chinampa, 820); a = u > 1.0; tiq(cr, 760, 1050, 1.25, "normal" if not a else "panico" if u < 4 else "agotado", (.2, .5), t, mi=(-140, -420) if a else (-120, -240), md=(140, -430) if a else (120, -240)); a and granos(cr, 760, 1050, 1.25)
            if u > 3.2: nao(cr, 1560, 640, .5 * rebote((u - 3.2) / .4), 0, t); [per(cr, "mex", j, 1220 + j * 330, 1030, .85, "susto", "abraza", -6) for j in range(2) if u > 5]
        rot(cr, "VIRUELA", u, 2.4, 1240, 160, 120)
    else:
        with cam(cr, k, 1.05, 960, 640, .1):
            capa(cr, casa_mex); caja(cr, 360, 880, 1200, 90, 20); vol(cr, (240, 200, 110), 11); [linea(cr, [(400 + j * 60, 886), (430 + j * 60, 962)], 5, (190, 140, 70)) for j in range(19)]
            with en(cr, 1330, 850, 1.05, -TAU / 4 + .02 * math.sin(t * 3)): tique(cr, 0, 0, 1, "agotado", (.2 * math.sin(t * 2), -.5), t, mochila=False, sombra_=False, mi=(-60, -230), md=(70, -230)); granos(cr, 0, 0, 1)
            suave(cr, [(820, 790), (1000, 730 + 6 * math.sin(t * 2)), (1300, 750), (1430, 800), (1430, 930), (820, 930)]); vol(cr, (220, 70, 80), 11); [linea(cr, [(880 + j * 130, 770), (870 + j * 130, 920)], 13, AMARILLO) for j in range(4)]; gotas(cr, 660, 660, t, 3, 1.3)
def casa_mex(cr, y=780):
    grad(cr, 0, y, (190, 100, 80), (240, 170, 110)); [(caja(cr, i * 210 + (j % 2) * 105 - 120, j * 110, 196, 98, 8), plano(cr, (255, 210, 150), 0, .16)) for i in range(11) for j in range(8)]; caja(cr, 1380, 170, 300, 340, 10); vol(cr, (90, 40, 100), 11, brillo=False); elipse(cr, 1560, 290, 50, 50); vol(cr, (255, 246, 200), 6); [(elipse(cr, 260 + j * 150, 700, 56, 70), vol(cr, c, 10), caja(cr, 226 + j * 150, 616, 68, 26, 8), vol(cr, c, 8)) for j, c in enumerate(((60, 160, 170), (230, 90, 70)))]
    [linea(cr, [(q, 90), (q + 60, 130), (q + 120, 90), (q + 180, 130), (q + 240, 90)], 18, (40, 160, 160)) for q in range(-40, 1900, 240)]; cr.rectangle(-W, y, 3 * W, H); vol(cr, (226, 170, 120), 11, som=0, brillo=False)

@esc_
def sesenta(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 560, .07):
            capa(cr, casa_mex); per(cr, "mex", 4, 330, 1040, 1.05, "enfado", "agarra", 7); caja(cr, 640, 130, 1060, 720, 16); vol(cr, (250, 224, 170), 13); [linea(cr, [(640 + q * 265, 140), (640 + q * 265, 840)], 8, (214, 170, 110)) for q in (1, 2, 3)]; q = clamp(u / 4)
            for j in range(4):   # páginas del códice con enfermos en su estera (dibujos nuestros)
                if q * 4 > j: x = 772 + j * 265; caja(cr, x - 100, 420, 200, 34, 10); vol(cr, (200, 140, 80), 7); elipse(cr, x - 66, 382, 32, 32); vol(cr, MORENA, 7); caja(cr, x - 34, 366, 130, 52, 22); vol(cr, (COL[0], COL[2], COL[3], COL[1])[j], 7); [(elipse(cr, x - 76 + a * 13, 378 + (a % 2) * 12, 4, 4), plano(cr, ROJO)) for a in range(3)]; [(elipse(cr, x - 80 + (a % 5) * 40, 240 + (a // 5) * 40, 14, 14), vol(cr, ROJO, 4)) for a in range(15) if u * 9 > j * 9 + a]; [linea(cr, [(x - 86, 560 + a * 44), (x + 86 - (a % 2) * 40, 560 + a * 44)], 9, (130, 80, 70)) for a in range(5)]
            xx, yy = 640 + 1060 * q, 480 + 40 * math.sin(t * 8); linea(cr, [(xx, yy), (xx - 90, yy + 170)], 22); linea(cr, [(xx, yy), (xx - 90, yy + 170)], 12, MAD)
            if u > 4.9: X, Y = 1170, 500; cuenco(cr, X, Y + 130, 2.2, True, t)
        rot(cr, "60 DÍAS", u, 2.2, 1170, 930, 110); rot(cr, "HAMBRE", u, 5.5, 1170, 180, 110)
    else:
        with cam(cr, k, 1.12, 960, 800, .1):
            capa(cr, casa_mex); cuenco(cr, 960, 640, 1.7, False, t)
            for j in range(4):
                x = 260 + j * 470; caja(cr, x - 215, 900, 430, 44, 12); vol(cr, (240, 200, 110), 9)
                with en(cr, x + 210, 890, .7, -TAU / 4 + .02 * math.sin(t * 2 + j)): per(cr, "mex", j, 0, 0, 1, "agotado", "abraza") if j != 1 else (tique(cr, 0, 0, 1, "agotado", (0, -.4), t, mochila=False, sombra_=False), granos(cr, 0, 0, 1))
def cuenco(cr, x, y, e, cara, t):
    with en(cr, x, y, e): cr.move_to(-90, -60); cr.curve_to(-80, 30, 80, 30, 90, -60); cr.close_path(); vol(cr, (210, 90, 60), 8); elipse(cr, 0, -60, 90, 18); vol(cr, (110, 50, 50), 7, brillo=False); (ojos(cr, 0, -28, 14, "agotado", (0, 0), t, (210, 90, 60)) if cara else None)

@esc_
def cuitlahuac(cr, t, i, u, k):
    if i == 0:
        q = ramp(u, 3.0, 4.0)
        with cam(cr, k, 1.04, 960, 560, .08):
            capa(cr, salon_mex); caja(cr, 800, 420, 320, 440, 30); vol(cr, (200, 140, 60), 12); caja(cr, 770, 760, 380, 110, 16); vol(cr, (230, 70, 70), 11)
            if q < 1: cr.push_group(); cuitla(cr, 960, 960, .95, "normal" if u < 1.6 else "agotado", t, (0, 0), mi=(-150, -260), md=(150, -260), cad=(0, -190), sombra_=False); cr.pop_group_to_source(); cr.paint_with_alpha(1 - q)
            if q > .3: penacho(cr, 960, 700, .8, t)
            tiq(cr, 420, 1040, 1.0, "duda" if u < 3 else "susto", (.8, -.2), t); granos(cr, 420, 1040, 1.0); per(cr, "mex", 0, 1520, 1030, .98, "susto", "abraza", -6)
        rot(cr, "80 DÍAS", u, 3.4, 960, 170, 110)
    else:
        with cam(cr, k, 1.02, 960, 580, .05):
            capa(cr, salon_mex)
            if u < 3.6: [per(cr, "mex", j, 260 + j * 155, 900, .62, "normal" if j % 5 > 1 or u < 1.6 else "agotado", "normal" if j % 5 > 1 or u < 1.6 else "abraza", 0, 0 if j % 5 > 1 or u < 1.6 else .12) for j in range(10)]
            else:
                for j, (s_, h, c) in enumerate((("LENINGRADO", 110, (120, 170, 240)), ("TENOCHTITLAN", 550, (30, 180, 160)))):
                    x = 860 + j * 480; a = ease((u - 3.8 - j * .8) / .8); a > 0 and (caja(cr, x - 130, 860 - h * a, 260, h * a + 10, 14), vol(cr, c, 12), texto(cr, ("1 / 750", "1 / 150")[j], x, 800 - (0 if j else 90) , 62, "billete", BLANCO, fondo=.06)); texto(cr, s_, x, 920, 50, "billete", (255, 226, 150), fondo=.06)
            tiq(cr, 300 if u > 3.6 else 960, 1080, .92, "susto", (.8, -.3) if u > 3.6 else (0, -.5), t, sombra_=False); granos(cr, 300 if u > 3.6 else 960, 1080, .92)
        if u < 3.6: rot(cr, "4 DE CADA 10", u, 1.2, 960, 150, 110)
        else: rot(cr, "×5", u, 7.4, 1100, 330, 170)
def salon_mex(cr, y=780):
    grad(cr, 0, y, (30, 110, 120), (50, 160, 150)); [(caja(cr, q, 60, 110, y - 60, 10), vol(cr, (230, 90, 70), 10), caja(cr, q - 16, 40, 142, 50, 8), vol(cr, AMARILLO, 8), caja(cr, q - 16, y - 60, 142, 60, 8), vol(cr, AMARILLO, 8)) for q in (60, 540, 1270, 1750)]; [(elipse(cr, q, 260, 90, 90), vol(cr, AMARILLO, 10), elipse(cr, q, 260, 52, 52), vol(cr, (230, 90, 70), 8), ojos(cr, q, 256, 16, "enfado")) for q in (360, 1570)]; damas(cr, y, (240, 200, 140), (220, 150, 110))

def acued(cr, roto):
    A = (250, 220, 180)
    for j in range(8):
        if roto and j == 4: continue
        x = -40 + j * 260; caja(cr, x, 430, 262, 80, 4); vol(cr, A, 10); caja(cr, x + 6, 500, 60, 330, 4); vol(cr, osc(A, .08), 9); caja(cr, x + 6, 404, 250, 34, 10); vol(cr, (70, 180, 230), 7)
def cortes(cr, x, y, e, expr, t, mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, pelo=(90, 50, 34), barba=True, gorro="casco", cg=(190, 200, 220), ropa=(170, 178, 200), ancho=1.2, **k); suave(cr, [(x - 30 * e, y - 630 * e), (x - 150 * e, y - 720 * e), (x - 200 * e, y - 590 * e), (x - 110 * e, y - 600 * e)]); vol(cr, ROJO, 8)
@esc_
def acueducto(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 1000, 600, .08):
            capa(cr, tenochtitlan, 560); capa(cr, chinampa, 800); masa(cr, "mex", 1100, 2100, 900, .7, t, 8, ("enfado", "normal"), ("alto", "saluda"), 1, 26, 2, -7); masa(cr, "esp", 1000, 1900, 990, .78, t, 4, ("enfado",), ("señala", "normal"), 2, 14, 2, -7, ex=-1); cortes(cr, 1130, 1050, 1.08, "chulo", t, (-.8, 0), mi=(-210, -420), md=(130, -260), gi="señala", ai=math.pi + .2)
            tiq(cr, 400, 1060, 1.0, "feliz" if u < 2.4 else "susto", (.8, -.1), t, mi=(-140, -440) if u > 2.4 else (-120, -240), md=(140, -440) if u > 2.4 else (120, -240)); granos(cr, 400, 1060, 1.0)
        rot(cr, "CORTÉS", u, 2.8, 1130, 180, 104)
    else:
        r = u > 2.6
        with cam(cr, k, 1.04, 1050, 560, .1, .01 * math.sin(t * 30) if 2.6 < u < 3.2 else 0):
            capa(cr, tenochtitlan, 640); capa(cr, acued, r)
            if r:
                v = u - 2.6; suave(cr, [(980, 420), (1040, 430), (1080, 560), (1090, 860), (1000, 880), (990, 600)]); vol(cr, (110, 210, 255), 10); [(elipse(cr, 1040 + math.cos(a) * 190, 880 - 60 * abs(math.sin(t * 5 + a * 3)), 26, 26), vol(cr, (200, 240, 255), 6)) for a in (0, .8, 1.6, 2.4, 3.1)]
                for j in range(5): q = clamp(v / 1.1); roca(cr, 1130 + (j - 2) * 90 * q, 470 - 150 * math.sin(q * 3) + 430 * q * q, 44, (250, 220, 180), j)
                polvo(cr, 1100, 860, v / 1.0, 2)
            capa(cr, chinampa, 900); per(cr, "esp", 0, 1420, 1060, 1.0, "enfado", "empuja" if r else "lleva", -4, 0, -1); caja(cr, 1220 if r else 1390, 640 if r else 340, 120, 80, 10); vol(cr, METAL, 10); tiq(cr, 480, 1070, 1.05, "duda" if not r else "panico", (.8, -.5), t, mi=(-150, -450) if r else (-120, -240), md=(150, -450) if r else (120, -240)); granos(cr, 480, 1070, 1.05)
        rot(cr, "SIN AGUA", u, 3.2, 640, 150, 110)

@esc_
def vaso_esc(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 620, .08):
            capa(cr, tenochtitlan, 460); elipse(cr, 960, 960, 330, 90); vol(cr, (246, 210, 160), 11); [linea(cr, [(x, 760 + (x * 7) % 260 + 8 * math.sin(t * 2 + x)), (x + 120, 760 + (x * 7) % 260 + 8 * math.sin(t * 2 + x + 1))], 9, BLANCO, .5) for x in range(-60, W, 150) if abs(x - 930) > 360 or (x * 7) % 260 < 90]
            tiq(cr, 960, 960, .98, "agotado", (.8 * math.sin(t * 1.5), .3), t, mi=(-160, -330), md=(160, -330), pi=(-50, 0), pd=(50, 0)); granos(cr, 960, 960, .98); u > 5.4 and [(caja(cr, x - 26, 640 + 10 * math.sin(t * 3 + x), 52, 52, 8), vol(cr, BLANCO, 7)) for x in (330, 480, 1440, 1590)]
        rot(cr, "AGUA SALADA", u, 5.2, 960, 150, 110)
    elif i == 1:
        d = min(int(u / 1.15), 2)
        with cam(cr, k, 1.04, 900, 600, .1):
            capa(cr, tenochtitlan, 560, ("dia", "ocaso", "noche")[d]); capa(cr, chinampa, 820); b = u > 2.6; tiq(cr, 760, 1050, 1.18, ("normal", "agotado", "panico")[d], (.8, 0), t, md=(140, -500) if b else (180, -300), gd="agarra", mi=(-130, -260)); granos(cr, 760, 1050, 1.18); vaso(cr, 960 if b else 1040, 640 if b else 800, .42, None, t, nivel=1 - ramp(u, 2.8, 4))
        rotulo(cr, f"DÍA {d + 1}", 1420, 260, 130, "billete", .03, (u - d * 1.15) / .25)
    else:
        with cam(cr, k, 1.04, 1100, 520, .12):
            capa(cr, tenochtitlan, 560, "ocaso"); capa(cr, chinampa, 840); rayos(cr, 1180, 560, (150, 255, 210), .18, 18, t * .1); sombra(cr, 1180, 990, 360); vaso(cr, 1180, 980, 1.65 * rebote(clamp(u / .4)), "picaro" if u < 4 else "chulo", t, (-.7, .2)); tiq(cr, 460, 1060, 1.1, "susto" if u < 2 else "panico", (.8, -.4), t, mi=(-160, -470), md=(150, -480)); granos(cr, 460, 1060, 1.1)
sc_vaso = sc_vaso_esc

def lagartija(cr, x, y, e, t, r=0.0):
    with en(cr, x, y, e, r): tubo(cr, [(-60, 0), (-140, 20 + 12 * math.sin(t * 9)), (-200, -20)], 16, (90, 190, 80), 6); [linea(cr, [(q, 6), (q + 14 * sg, 40)], 14, (70, 160, 70)) for q in (-40, 40) for sg in (-1, 1)]; elipse(cr, 0, 0, 74, 28); vol(cr, (100, 200, 90), 8); elipse(cr, 86, -10, 40, 28); vol(cr, (110, 210, 100), 8); ojos(cr, 96, -22, 11, "susto", (0, 0), t, (110, 210, 100))
@esc_
def caida(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 600, .08):
            capa(cr, tenochtitlan, 560, "ocaso"); capa(cr, chinampa, 820); humo(cr, 1500, 560, t, 6, 1.4); humo(cr, 300, 540, t, 6, 1.2); masa(cr, "mex", 1060, 1860, 1010, .85, t, 4, ("agotado", "enfado"), ("abraza", "normal"), 2, 14, 2, -4); tiq(cr, 560, 1050, 1.08, "asco" if u < 4 else "agotado", (.7, .1), t, md=(190, -400), gd="agarra", mi=(-130, -260)); granos(cr, 560, 1050, 1.08); lagartija(cr, 850, 610, 1.1, t, -.3)
        if u > 1.4: [(elipse(cr, 1180 + j * 270, 330, 110, 100), vol(cr, PAPEL, 9)) for j in range(2) if u > 1.6 + j * .6]; u > 1.7 and [linea(cr, [(1140 + j * 22, 390), (1130 + j * 26, 290)], 11, (90, 170, 70)) for j in range(5)]; u > 2.4 and (suave(cr, [(1380, 300), (1450, 270), (1520, 300), (1500, 380), (1400, 390)]), vol(cr, (170, 100, 60), 8))
        rot(cr, "13 DE AGOSTO", u, 5.0, 800, 160, 100)
    else:
        with cam(cr, k, 1.0, 1000, 500, .08):
            capa(cr, estacion, 780); tablero(cr, 1080, 440, .98, (), t, 4, (0, 1, 2, 3)); tiq(cr, 260, 1040, 1.02, "agotado" if u < 4.4 else "susto", (.8, -.2), t); u > 4.6 and flecha(cr, 620, 930, 780, 720, -.3, 46, k=(u - 4.6) / .5)

# =================== 5 · EL SOMME 1916 ===================
def pajaro(cr, x, y, t, e=1.0): a = 26 * math.sin(t * 11 + x); linea(cr, [(x - 40 * e, y - a), (x, y), (x + 40 * e, y - a)], 9 * e, (80, 60, 90), 1, True)
def sold(cr, x, y, e, expr, mira, t, casco=True, incl=0.0, **k): tiq(cr, x, y, e, expr, mira, t, incl=incl, **k); casco and casco_t(cr, x, y, e, incl, -1 if k.get("flip") else 1)
@esc_
def amanecer(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 1100, 560, .1): capa(cr, somme, 600); [pajaro(cr, (300 + j * 230 + u * 60) % 2000, 210 + 50 * (j % 3), t, 1) for j in range(6)]; capa(cr, alambrada, 760, dy=30); sold(cr, 620, 1060, 1.08, "feliz", (.5, -.5), t, md=(150, -420), gd="agarra"); linea(cr, [(790, 600), (800, 520)], 9, (60, 130, 60)); elipse(cr, 802, 500, 34, 28); vol(cr, (240, 50, 50), 7); elipse(cr, 802, 500, 9, 9); plano(cr, INK)
        rot(cr, "1 DE JULIO · 1916", u, 1.4, 700, 150, 84)
    else:
        with cam(cr, k, 1.04, 960, 620, .08): capa(cr, trinchera, 300); [per(cr, "bri", j, x, 1010, .95, ("susto", "normal", "agotado", "duda")[j], "fusil", mx) for j, (x, mx) in enumerate(((230, 6), (520, 4), (1420, -4), (1710, -6)))]; sold(cr, 960, 1040, 1.08, "normal" if u < 3 else "susto", (.3, -.6 if u < 3 else .1), t, md=(190, -540), gd="agarra", mi=(-120, -260)); u > 2.6 and reloj(cr, 1250, 330, .72 * rebote((u - 2.6) / .3), t, c=(220, 170, 60))
        rot(cr, "7:30", u, 3.4, 640, 170, 130)

def canon_b(cr, x, y, e, t, tiro, ex=1):
    with en(cr, x + 26 * tiro * -ex, y, e, 0, ex): sombra(cr, 0, 6, 260); tubo(cr, [(-60, -150), (120, -230), (300, -310)], 62, (120, 130, 90), 10); caja(cr, -120, -200, 160, 130, 20); vol(cr, (110, 120, 84), 10); elipse(cr, -20, -70, 84, 84); vol(cr, MAD, 11); elipse(cr, -20, -70, 30, 30); vol(cr, METAL, 8); [linea(cr, [(-20 + 34 * math.cos(a), -70 + 34 * math.sin(a)), (-20 + 74 * math.cos(a), -70 + 74 * math.sin(a))], 12, osc(MAD, .4)) for a in [TAU * j / 8 for j in range(8)]]; tubo(cr, [(-90, -60), (-190, -30), (-290, 0)], 30, (110, 120, 84), 8); tiro > .3 and (halo(cr, 350, -336, 220, (255, 220, 100), .9), fuego(cr, 370, -290, 130, 130, t))
def obus(cr, x, y, e, r=0.0, expr=None, t=0.0):
    with en(cr, x, y, e, r): cr.move_to(-46, 80); cr.line_to(-46, -20); cr.curve_to(-40, -90, -14, -120, 0, -136); cr.curve_to(14, -120, 40, -90, 46, -20); cr.line_to(46, 80); cr.close_path(); vol(cr, (200, 150, 70), 9); caja(cr, -50, 40, 100, 24, 6); vol(cr, (150, 90, 50), 7); expr and (ojos(cr, 0, -30, 17, expr, (0, 0), t, (200, 150, 70)), boca(cr, 0, 12, 16, expr, t))
@esc_
def bombas(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 600, .06, .006 * math.sin(t * 40)):
            capa(cr, somme, 560, "tarde"); [explo(cr, 1250 + (j * 283) % 640, 620, (u * 1.1 + j * .21) % 1, .8) for j in range(5)]; [canon_b(cr, 240 + j * 330, 930 + 40 * (j % 2), .9, t, max(0, 1 - ((u * 1.6 + j * .33) % 1) * 4)) for j in range(3)]
            for j in range(4): q = (u * .9 + j * .25) % 1; obus(cr, lerp(560, 1500, q), 560 - 420 * math.sin(q * math.pi) + 40 * q, .5, .8 + 1.6 * q)
            sold(cr, 1160, 1070, .95, "susto" if u < 5 else "feliz", (.7, -.2), t, mi=(-160, -520), md=(160, -520))
        n = int(1500 * ease(clamp((u - 2.2) / 2))); rot(cr, f"{n // 1000}.{n % 1000:03d}.000" if n >= 1000 else f"{n}.000", u, 2.2, 800, 160, 116)
    else:
        with cam(cr, k, 1.0, 960, 560, .07):
            capa(cr, tierra_corte, 420)
            for j, x in enumerate((260, 700, 1130)): u > .4 + j * .5 and obus(cr, x, 400 + 16 * math.sin(min((u - .4 - j * .5) * 9, 9)) , .8, 2.7 - j * .1, "agotado", t)
            a = u > 4.0; mesa(cr, 830, 860, 330, (170, 110, 80)); [per(cr, "ale", j, x, 975, .44, "normal" if a else "duda", "agarra" if j < 2 else "abraza", mx) for j, (x, mx) in enumerate(((600, 7), (1060, -7), (1230, -6)))]; [(caja(cr, 760 + j * 46, 812, 34, 26, 4), vol(cr, BLANCO, 4)) for j in range(3)]; halo(cr, 830, 730, 260, (255, 210, 120), .5); elipse(cr, 830, 720, 16, 22); vol(cr, AMARILLO, 5); a and flecha(cr, 330, 620, 540, 800, -.3, 40, k=(u - 4.0) / .5)
        rot(cr, "3 DE CADA 10", u, 1.2, 700, 150, 104)

@esc_
def silbato(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 1000, 600, .08):
            capa(cr, trinchera, 300)
            [linea(cr, [(1100 + q, 1060), (1100 + q, 170)], 38) or linea(cr, [(1100 + q, 1060), (1100 + q, 170)], 22, (230, 170, 100)) for q in (-90, 90)]; [linea(cr, [(1010, 990 - j * 104), (1190, 990 - j * 104)], 26) or linea(cr, [(1010, 990 - j * 104), (1190, 990 - j * 104)], 13, (230, 170, 100)) for j in range(8)]
            persona(cr, 480, 1020, 1.05, "enfado", (.8, -.1), t, ropa=(150, 122, 70), pelo=P1, gorro="gorra", cg=(140, 116, 70), bigote=True, md=(70, -470), gd="agarra", mi=(-120, -250)); elipse(cr, 580, 560, 24, 18); vol(cr, METAL, 6); u < 2.2 and tiembla(cr, 590, 560, 60, -.5, .5, 3)
            y = 1050 - 170 * ease(clamp((u - 1.4) / 4)); f = math.sin(t * 5)
            def carga(c): caja(c, -260, -500, 170, 270, 24); vol(c, (150, 110, 60), 10); tubo(c, [(-250, -530), (-175, -536), (-100, -530)], 60, (120, 130, 90), 8); [linea(c, [(-240, q), (-110, q)], 9, (90, 60, 40)) for q in (-420, -330)]; caja(c, -290, -330, 60, 130, 10); vol(c, (190, 120, 70), 8)
            sold(cr, 1100, y, 1.0, "susto" if u < 4 else "agotado", (.1, -.7), t, mi=(-150, -470 - 40 * f), md=(150, -470 + 40 * f), gi="agarra", gd="agarra", pi=(-46, -40 - 40 * f), pd=(46, -40 + 40 * f), detras=carga, mochila=False, sombra_=False); gotas(cr, 1100, y - 700, t, 3, 1.1)
        if u < 2.2: texto(cr, "¡PIIII!", 760, 330, 130, "billete", AMARILLO, giro=-.08)
        rot(cr, "27 KILOS", u, 3.2, 1540, 420, 104)
    else:
        with cam(cr, k, 1.0, 1200, 540, .08):
            capa(cr, tierra_corte, 420); [explo(cr, 1750 + j * 90, 330, (u + j * .4) % 1, .4) for j in range(2)]; q = ease(clamp((u - 2.6) / 3.2)); x, y = lerp(900, 1560, q), lerp(975, 420, clamp((q - .35) / .65)); per(cr, "ale", 0, x, y - 10 * abs(math.sin(t * 9)), .46, "enfado", "lleva", 5); per(cr, "ale", 2, x - 130, min(y + 120, 975), .46, "enfado", "empuja", 5)
            with en(cr, x, y - 316, .8, -.1): caja(cr, -120, -30, 150, 50, 14); vol(cr, (90, 100, 110), 8); caja(cr, 20, -18, 150, 26, 8); vol(cr, (70, 78, 90), 7)
            [per(cr, "bri", j, 60 + j * 130 + 26 * u, 416 - 6 * abs(math.sin(t * 4 + j)), .4, "agotado", ("rifle", "fusil")[j % 2], 5) for j in range(4)]; sold(cr, 600 + 26 * u, 424, .42, "agotado", (.7, 0), t, **corre(t, 4))
        rot(cr, "¿QUIÉN LLEGA ANTES?", u, 3.0, 640, 560, 80)

def flor(cr, x, y, e, t=0.0): linea(cr, [(x, y), (x + 5 * e, y - 60 * e)], 8 * e, (60, 140, 70)); [(elipse(cr, x + 5 * e + a * 20 * e, y - 70 * e + b * 10 * e, 24 * e, 19 * e), vol(cr, (240, 46, 50), 5 * e)) for a, b in ((-1, 0), (1, 0), (0, -1), (0, .8))]; elipse(cr, x + 5 * e, y - 70 * e, 9 * e, 8 * e); plano(cr, INK)
@esc_
def terranova(cr, t, i, u, k):
    if i == 0:
        q = ramp(u, 4.2, 7.2)
        with cam(cr, k, 1.03, 960, 640, .07):
            capa(cr, somme, 520); capa(cr, alambrada, 640); [explo(cr, 300 + (j * 417) % 1500, 640, (u * .8 + j * .3) % 1, .7) for j in range(4)]; g = np.random.default_rng(6)
            for j in range(33):                                                       # 33 figuras: quedan 3 (nueve de cada diez); donde había alguien, una amapola
                x, y = 130 + (j % 11) * 165 + (j // 11) * 50, 780 + (j // 11) * 130; cae = float(g.random()) * .95 if j not in (5, 16, 27) else 9; e = .42 + .06 * (j // 11); a = clamp((q - cae) / .08) if q > cae else 0
                if a < 1: cr.push_group(); per(cr, "bri", j, x + 14 * min(u, 5), y - 5 * abs(math.sin(t * 5 + j)), e, "susto", "rifle", 5); cr.pop_group_to_source(); cr.paint_with_alpha(1 - a)
                if a > 0: flor(cr, x + 60, y, 1.3 * rebote(a))
        rot(cr, "800 HOMBRES", u, .8, 660, 140, 96); rot(cr, "710 BAJAS", u, 5.0, 1240, 270, 110, .03)
    else:
        with cam(cr, k, 1.04, 960, 600, .06):
            capa(cr, somme, 560, "tarde"); persona(cr, 380, 1040, 1.05, "agotado", (.6, .3), t, ropa=(150, 122, 70), pelo=(200, 196, 206), gorro="gorra", cg=(140, 116, 70), bigote=True, md=(130, -380), mi=(-10, -370), gi="agarra", gd="agarra"); caja(cr, 420, 560, 190, 230, 8); vol(cr, PAPEL, 9); [linea(cr, [(444, 600 + j * 34), (580, 600 + j * 34)], 8, (130, 90, 80)) for j in range(5)]
            for j in range(7): x = 800 + j * 165; per(cr, "bri", j, x, 1030, .74, "agotado", "normal", -3) if j in (1, 5) else sold(cr, x, 1035, .72, "agotado", (0, .5), t) if j == 3 else flor(cr, x, 1030, 2.0)
        rot(cr, "68", u, 1.0, 1300, 220, 190)

@esc_
def seis(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 960, 640, .08):
            capa(cr, somme, 480, "tarde"); g = np.random.default_rng(8); n = int(170 * ease(clamp((u - 2.6) / 3.5))); [flor(cr, x, y, .5 + (y - 560) / 520) for y, x in sorted((float(g.uniform(600, 1070)), float(g.uniform(20, 1900))) for _ in range(170))[:]] if n >= 170 else [flor(cr, x, y, .5 + (y - 560) / 520) for y, x in sorted([(float(g.uniform(600, 1070)), float(g.uniform(20, 1900))) for _ in range(170)][:n])]
            sold(cr, 960, 1010, 1.0, "susto" if u < 4 else "agotado", (.3 * math.sin(t), .5), t, mi=(-50, -300), md=(50, -300))
        rot(cr, "120.000 SALEN", u, .7, 640, 150, 92); rot(cr, "19.240 MUERTOS", u, 3.6, 1420, 930, 78, .03)
    else:
        with cam(cr, k, 1.04, 1050, 580, .1):
            capa(cr, somme, 600, "tarde"); v = clamp(u / 2.2); b = abs(math.sin(v * math.pi * 2.5)) * (1 - v); sombra(cr, 1180, 985, 420); dado(cr, 1180, 740 - 420 * b, 1.65, (1 - v) ** 2 * 12 + .04, 1 if v > .9 else 1 + int(u * 9) % 6, None, t, rojo=v > .9)
            sold(cr, 470, 1050, 1.1, "susto" if v < 1 else "panico", (.8, -.3), t, mi=(-140, -340), md=(140, -340))
        rot(cr, "1 DE CADA 6", u, 1.0, 640, 150, 110); rot(cr, "UNA TIRADA", u, 4.6, 1480, 190, 86, .03)

@esc_
def franceses(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 600, .07):
            capa(cr, somme, 580); [canon_b(cr, 180 + j * 260, 800, .55, t, max(0, 1 - ((u * 1.6 + j * .33) % 1) * 4)) for j in range(4)]; masa(cr, "fra", 500, 1950, 1000, .88, t, 6, ("enfado", "normal"), "corre", 1, 20, 2, 6, dx=u * 90 + 1); sold(cr, 300, 1060, .98, "duda", (.8, -.1), t, md=(80, -470))
        rot(cr, "FRANCIA: 1.600 BAJAS", u, 4.8, 860, 150, 84)
    elif i == 1:
        with cam(cr, k, 1.04, 1100, 560, .08):
            capa(cr, somme, 600, "tarde"); X, Y = 1200, 830; [linea(cr, [(X, Y - 120), (X + a, Y)], 22) or linea(cr, [(X, Y - 120), (X + a, Y)], 11, (100, 110, 120)) for a in (-110, 0, 110)]; caja(cr, X - 160, Y - 230, 330, 110, 24); vol(cr, (100, 112, 124), 12); caja(cr, X - 380, Y - 196, 240, 44, 12); vol(cr, (76, 86, 100), 10); ojos(cr, X, Y - 180, 34, "duda" if u < 3.4 else "chulo", (-.7, 0), t, (100, 112, 124)); capa(cr, alambrada, 940); sold(cr, 480, 1060, 1.08, "duda", (.8, -.1), t, md=(80, -470)); u > 2.8 and [texto(cr, "?", 820, 330 + 12 * math.sin(t * 3), 220, "billete", AMARILLO)]
    else:
        with cam(cr, k, 1.03, 960, 580, .09):
            capa(cr, oficina, 780, (170, 130, 80)); caja(cr, 640, 110, 900, 520, 12); vol(cr, (240, 222, 170), 12); suave(cr, [(1100, 120), (1060, 260), (1140, 400), (1080, 620)], False); col(cr, ROJO); cr.set_line_width(16); cr.stroke(); flecha(cr, 740, 480, 1020, 400, .2, 40, (60, 120, 220)); texto(cr, "NOSOTROS", 850, 210, 54, "billete", (60, 110, 200), fondo=.05)
            u > 1.2 and texto(cr, "NADIE", 1330, 220, 80, "billete", ROJO, fondo=.05); u > 3.0 and [(elipse(cr, 1160 + j * 115, 440 + (j % 2) * 70, 44, 38), plano(cr, (50, 40, 60)), ojos(cr, 1160 + j * 115, 440 + (j % 2) * 70, 17, "picaro", (-.7, 0), t, (90, 100, 110))) for j in range(3)]
            persona(cr, 420, 1020, 1.08, "chulo", (.7, 0), t, ropa=(160, 126, 70), pelo=(220, 214, 220), gorro="gorra", cg=(150, 50, 50), bigote=True, ancho=1.25, md=(210, -470), gd="señala", ad=-.3); sold(cr, 1730, 1040, 1.0, "susto" if u < 3 else "panico", (-.8, -.3), t, md=(130, -470) if u > 3 else (120, -240))

# =================== EL PAGO ===================
VAL = ("MENOS DE 10", "¿?", "1 DE 750", "1 DE 150", "1 DE 6")
@esc_
def cuentas(cr, t, i, u, k):
    ts = {0: (99,) * 5, 1: (.6, 99, 4.4, 7.4, 99), 2: (-1, 2.8, -1, -1, .5)}[i]
    with cam(cr, k, 1.0, 1080, 460, .07 if i else .03):
        capa(cr, estacion, 780); f = [j for j in range(5) if 0 <= u - ts[j]]; foco = max(f, key=lambda j: ts[j]) if f else None; tablero(cr, 1080, 440, 1.02, [VAL[j] if u > ts[j] else None for j in range(5)], t, foco)
        tiq(cr, 250, 1040, 1.02, "duda" if i == 0 else "susto" if i == 1 else ("panico" if u < 3 else "agotado"), (.8, -.5), t, **(corre(t, 8) if i == 0 and u < 1 else dict(md=(170, -440), gd="señala", ad=-.4)))
def puerta_(cr, x, y, e, a, c, dentro, t):
    """Puerta con lo que hay detrás. a = 0 cerrada, 1 abierta."""
    with en(cr, x, y, e):
        caja(cr, -190, -640, 380, 650, 18); vol(cr, osc(c, .3), 13); caja(cr, -156, -606, 312, 610, 8); vol(cr, (30, 26, 60), 9, brillo=False); cr.save(); caja(cr, -152, -602, 304, 604, 8); cr.clip(); dentro(cr); cr.restore()
        w = 312 * (1 - .82 * a); poli(cr, [(-156, -606), (-156 + w, -606 + 50 * a), (-156 + w, 4 + 40 * a), (-156, 4)]); vol(cr, c, 11); elipse(cr, -156 + w * .84, -290, 16, 16); vol(cr, AMARILLO, 6)
@esc_
def salida(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 1100, 540, .1): capa(cr, estacion, 780); puerta_(cr, 1180, 950, 1.25, ease(clamp((u - 2.6) / .8)), (60, 150, 170), lambda c: (cr.rectangle(-200, -640, 400, 700), plano(c, (150, 220, 255)), halo(c, 0, -320, 400, (255, 250, 200), 1)), t); tiq(cr, 520, 1050, 1.1, "duda" if u < 2.6 else "susto", (.8, -.2), t, md=(180, -420), gd="señala", ad=-.2)
        rot(cr, "LA PUERTA", u, 3.0, 620, 130, 104)
    elif i == 1:
        with cam(cr, k, 1.0, 960, 580, .05):
            capa(cr, estacion, 780); ab = (ease(clamp((u - .4) / .6)), .35 * ease(clamp((u - 2.3) / .6)), 0)
            puerta_(cr, 420, 940, 1.02, ab[0], COL[0], lambda c: (c.rectangle(-200, -640, 400, 700), plano(c, (255, 200, 130)), suave(c, [(-200, 20), (-200, -140), (0, -180), (200, -140), (200, 20)]), vol(c, (130, 180, 90), 8)), t); puerta_(cr, 960, 940, 1.02, ab[1], COL[2], lambda c: (c.rectangle(-200, -640, 400, 700), plano(c, (170, 210, 250)), [(elipse(c, -150 + (j * 61) % 300, -600 + (t * 120 + j * 83) % 600, 10, 10), plano(c, BLANCO)) for j in range(14)]), t); puerta_(cr, 1500, 940, 1.02, 0, COL[3], lambda c: None, t)
            u > 5.2 and [linea(cr, [(1320, 940 - 250 - sg * 130), (1680, 940 - 390 + sg * 130)], 44) or linea(cr, [(1320, 940 - 250 - sg * 130), (1680, 940 - 390 + sg * 130)], 28, MAD) for sg in (-1, 1)]; [texto(cr, s_, x, 210, 54, "billete", BLANCO, fondo=.08) for s_, x in (("LONDRES", 420), ("LENINGRADO", 960), ("TENOCHTITLAN", 1500))]
            q = 0 if u < 2.1 else 1 if u < 5.0 else 2; x = lerp((420, 420, 960)[q], (420, 960, 1500)[q], ease(clamp((u - (0, 2.1, 5.0)[q]) / .7))); tiq(cr, x + 210, 1070, .72, ("feliz", "duda", "panico")[q], (-.6, -.3), t, flip=True, mi=(-120, -260), md=(150, -380))
    else:
        with cam(cr, k, 1.05, 960, 560, .1):
            capa(cr, trinchera, 330); rayos(cr, 1040, 60, (255, 240, 180), .16, 20, t * .05); [linea(cr, [(1040 + q, 1090), (1040 + q, 120)], 38) or linea(cr, [(1040 + q, 1090), (1040 + q, 120)], 22, (230, 170, 100)) for q in (-90, 90)]; [linea(cr, [(950, 1010 - j * 104), (1130, 1010 - j * 104)], 26) or linea(cr, [(950, 1010 - j * 104), (1130, 1010 - j * 104)], 13, (230, 170, 100)) for j in range(9)]
            for j in range(9): q = (t * 1.7 + j * .27) % 1; linea(cr, [(lerp(-100, 2050, q), 60 + (j * 47) % 210), (lerp(-100, 2050, q) - 130, 60 + (j * 47) % 210)], 10, (255, 236, 140), .9)
            sold(cr, 560, 1060, 1.1, "panico", (.7, -.7), t, mi=(-130, -330), md=(130, -330)); [per(cr, "bri", j, 1420 + j * 260, 1040, .95, "agotado", "abraza", -5) for j in range(2)]
        rot(cr, "SALIDA", u, .8, 1480, 230, 110)

@esc_
def respuesta(cr, t, i, u, k):
    with cam(cr, k, 1.04, 960, 580, .08):
        capa(cr, campo_lon); humo(cr, 1500, 560, t, 7, 1.3); fuego(cr, 1480, 640, 200, 130, t); per(cr, "lon", 2, 1560, 1030, .9, "agotado", "saluda", -4); billete(cr, 1130, 400 + 10 * math.sin(t * 2), 1.4 * rebote(clamp((u - .3) / .4)), 1, .05, "VUELVES", (40, 150, 80), t, True); tiq(cr, 560, 1050, 1.12, "feliz" if u < 3.4 else "picaro", (.6, -.2), t, md=(210, -480), gd="agarra", mi=(-140, -280)); [(elipse(cr, 560 + a, 1050 - b, q, q * .7), plano(cr, (70, 50, 70), 0, .45)) for a, b, q in ((-64, 600, 26), (56, 700, 22), (-30, 330, 34))]
    rot(cr, "¿CUÁL TE TOCÓ?", u, 3.6, 960, 900, 104)

def chimenea(cr):
    londres1666(cr, 900, 0); cr.rectangle(-W, 820, 3 * W, H); vol(cr, (170, 80, 70), 11, som=0); [linea(cr, [(x, 830 + j * 60), (x + 60, 860 + j * 60), (x + 120, 830 + j * 60)], 8, (120, 50, 60), 1, True) for j in range(5) for x in range(-60 + (j % 2) * 60, W, 120)]
@esc_
def final(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 580, .07):
            capa(cr, estacion, 780); caja(cr, 820, 90, 760, 860, 14); vol(cr, PAPEL, 13); texto(cr, "SE BUSCA", 1200, 190, 110, "billete", ROJO, fondo=.06); texto(cr, "5 TRABAJOS", 1200, 330, 84, "billete", (110, 60, 50), fondo=.05); texto(cr, "1 SEMANA", 1200, 430, 74, "billete", (110, 60, 50), fondo=.05)
            for j in range(5):
                if u > 2 + j * .3: x = 940 + j * 130; elipse(cr, x, 620, 54, 54); vol(cr, COL[j], 8); texto(cr, str(j + 1), x, 620, 64, "billete", BLANCO, fondo=.05)
            texto(cr, "FIRMA AQUÍ", 1060, 800, 44, "billete", INK, borde=0, fondo=0); linea(cr, [(900, 870), (1480, 870)], 8); tiq(cr, 520, 1050, 1.1, "feliz" if u < 4 else "duda", (.8, -.2), t, md=(200, -400 + 10 * math.sin(t * 5)), gd="agarra")
    else:
        with cam(cr, clamp(u / 7), 1.04, 1050, 560, .1):
            capa(cr, chimenea); X = 1180; caja(cr, X - 150, 460, 300, 460, 8); vol(cr, (200, 90, 70), 13); [linea(cr, [(X - 140, 530 + j * 62), (X + 140, 530 + j * 62)], 6, (130, 50, 60)) for j in range(6)]; caja(cr, X - 180, 410, 360, 70, 10); vol(cr, (220, 120, 90), 12); elipse(cr, X, 418, 120, 26); vol(cr, (40, 24, 50), 9, brillo=False)
            if u > 2.4: ojos(cr, X, 412 - 26 * ease(clamp((u - 2.4) / .5)), 32, "susto", (-.6, 0), t, (90, 70, 80))
            elipse(cr, X, 440, 122, 24, 0, TAU / 2); cr.close_path(); vol(cr, (220, 120, 90), 0, som=0); humo(cr, X, 390, t, 4, .6); tiq(cr, 560, 1010, 1.08, "duda" if u < 3 else "susto", (.8, -.4), t, md=(150, -400), gd="agarra"); linea(cr, [(720, 640), (900, 380)], 22); linea(cr, [(720, 640), (900, 380)], 11, MAD); [linea(cr, [(900, 380), (900 + 80 * math.cos(a), 380 + 80 * math.sin(a))], 10) for a in [TAU * j / 12 for j in range(12)]]
        rot(cr, "¿CABES?", u, 1.4, 1590, 640, 108) if u < 7 else None
