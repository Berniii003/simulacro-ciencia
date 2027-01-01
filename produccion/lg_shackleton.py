"""Largo BILLETE SOLO IDA L5 (HISTORIA): Shackleton y el Endurance (1914-1917). Hilo visual propio: el mapa con los dos lados y el calendario que corre igual en los dos.
Estilo VIVO (ESTILO.md) con tique, 1920x1080. Mundos: camarote, banquisa de día y de noche, mapa, cabaña del mar de Ross, barrera de hielo, Isla Elefante, bote, montes y factoría de Georgia del Sur."""
import os, functools
from vivo_fondos import *
import vert; vert.AMBER = SUBT["billete"]
from canales import CANALES

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "billete"; C = CANALES[CANAL]; PREFIX = C["PREFIX"]
NAME = "L5_shackleton"
VOZ = HERE + "/L5_shackleton_voz.json"
ROOT = 41.0
VIVO = True
CAPITULOS = {"plan": "El plan", "almendra": "Atrapados", "otros": "El otro lado", "bloque": "497 días", "carpintero": "El bote", "ocho": "8 de mayo", "montes": "36 horas", "cabana": "Los veintidós", "balanza": "La cuenta entera"}
SFX = {"promesa": "hit", "anuncio": "whoosh", "polizon": "hit", "carta": "hit", "cruje": "boom", "hundido": "boom", "deposito": "hit", "grieta": "boom", "piedras": "hit", "ola": "boom", "huellas": "whoosh", "tres": "boom", "puerta": "hit", "intentos": "hit", "yelcho": "boom", "juicio": "whoosh", "final": "boom"}
MAD = (196, 120, 66); LONA = (246, 226, 186); PAPEL = (255, 238, 200); RUTA = (240, 60, 60); RUTA2 = (30, 110, 230)

# Cambio de plano a mitad de frase: (k en que corta, cuánto se acerca, punto fijo x, y). Para las frases largas que no cortan solas.
PLANOS = dict(hielo0=(.5, .2, 1500, 700), hielo2=(.5, .8, 760, 640), promesa0=(.5, .16, 960, 330), promesa1=(.55, .16, 1100, 500), plan1=(.5, .13, 300, 200), plan2=(.5, .12, 400, 700), plan3=(.5, .2, 500, 700), anuncio0=(.5, .22, 1100, 560), anuncio2=(.55, .12, 500, 250),
              polizon1=(.5, .1, 960, 250), almendra0=(.55, .16, 1400, 400), carta0=(.45, .12, 900, 500), carta1=(.5, .05, 960, 540), carta2=(.5, .12, 900, 420), cruje0=(.4, .12, 500, 500), cruje1=(.5, .16, 700, 800), gata0=(.5, .2, 1050, 420), gata1=(.55, .12, 1100, 350), hundido0=(.5, .14, 1300, 500), hundido1=(2, 0, 0, 0), otros1=(.35, .12, 700, 400), sastre1=(.5, .14, 900, 450),
              deposito0=(.5, .12, 900, 330), deposito1=(.45, .1, 1200, 400), deposito2=(.5, .3, 1300, 800), bloque0=(.5, .14, 760, 500), bloque1=(.5, .08, 960, 500), grieta0=(.7, .14, 1000, 500), grieta1=(.45, .14, 800, 700), botes0=(.5, .14, 600, 500), botes1=(.5, .16, 1300, 600), piedras0=(.5, .2, 700, 700), piedras2=(.5, .25, 960, 500), carpintero1=(.45, .1, 1000, 800),
              seis0=(.5, .1, 960, 500), ola0=(.5, .14, 800, 500), capellan1=(.5, .22, 700, 850), huellas0=(.45, .12, 900, 450), huellas1=(.35, .12, 960, 600), montes0=(.5, .14, 700, 500), tres0=(.6, .08, 960, 540), sirena1=(.4, .1, 1100, 600), cabana1=(.5, .2, 900, 700), cabana2=(.5, .1, 960, 600), aurora0=(.55, .12, 900, 400), aurora1=(.5, .1, 960, 760), balanza0=(.5, .1, 700, 400), balanza1=(.5, .06, 960, 400),
              juicio0=(.45, .14, 1000, 650), juicio2=(.5, .3, 1150, 760), medalla0=(.45, .12, 1100, 400), medalla1=(.4, .22, 960, 700), respuesta0=(.45, .1, 700, 500), respuesta1=(.45, .1, 1000, 500), final0=(.5, .12, 960, 420))

def esc_(fn):
    """La escena recibe: i = frase que suena, u = segundos dentro de ella, k = avance 0-1 de la frase."""
    def sc(t, lt, s):
        q = s["cues"] + [s["end"] - s["start"]]; i = max(j for j in range(len(q) - 1) if j == 0 or lt >= q[j] - .12); u = max(lt - q[i], 0)
        su, cr = lienzo(); k = clamp(u / max(q[i + 1] - q[i], .5)); z = PLANOS.get(fn.__name__.strip("_") + str(i))
        if z and k > z[0]: e = 1.0 + z[1] + .02 * clamp(k); cr.translate(z[2], z[3]); cr.scale(e, e); cr.translate(-z[2], -z[3])
        fn(cr, t, i, u, k); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc
_fl = flecha
def flecha(cr, x0, y0, x1, y1, comba=.3, g=44, c=AMARILLO, k=1.0): _fl(cr, x0, y0, x1, y1, comba, g, c, clamp(k)) if k > 0 else None
def cam(cr, k, z=1.03, x=960, y=600, dz=.06, g=0.0): return camara(cr, z + dz * ease(k), x, y, g)
def rot(cr, s, u, t0=.35, x=800, y=140, tam=92, g=-.03, maxw=None): rotulo(cr, s, x, y, tam, "billete", g, (u - t0) / .3, maxw) if u > t0 else None

@functools.lru_cache(400)
def _spr(fn, args, w, h, ox, oy, e):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * e), int(h * e)); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.scale(e, e); c.translate(ox, oy); fn(c, *args); s.flush(); return s
def spr(cr, fn, args, x, y, e=1.0, r=0.0, ex=1, caja_=(620, 900, 310, 830), q=.8):
    w, h, ox, oy = caja_; s = _spr(fn, args, w, h, ox, oy, q)
    with en(cr, x, y, e, r, ex): cr.translate(-ox, -oy); cr.scale(1 / q, 1 / q); cr.set_source_surface(s, 0, 0); cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint()

# ---------- la gente: cada uno con su ropa fija ----------
P1, P2, P3 = (96, 48, 30), (196, 128, 60), (50, 36, 44)
GENTE = dict(
    jefe=dict(ropa=(36, 62, 130), pelo=(60, 40, 40), peinado="corto", ancho=1.14),                          # Shackleton
    capi=dict(ropa=(60, 130, 150), pelo=P1, gorro="gorra", cg=(40, 50, 90)),                                # Worsley
    wild=dict(ropa=(150, 90, 50), pelo=(120, 90, 70), peinado="calvo", barba=True),                        # Frank Wild
    carp=dict(ropa=(200, 90, 60), pelo=(170, 160, 160), gorro="boina", cg=(90, 80, 100), barba=True),      # McNish
    poli=dict(ropa=(250, 190, 70), pelo=(70, 40, 30), peinado="rizos"),                                     # Blackborow
    mack=dict(ropa=(130, 60, 120), pelo=P3, bigote=True, gorro="gorra", cg=(80, 40, 90)),                  # Mackintosh
    hay=dict(ropa=(60, 150, 100), pelo=P2, barba=True),                                                     # Hayward
    cap=dict(ropa=(40, 40, 60), pelo=(150, 90, 50), peinado="corto", gafas=True),                          # Spencer-Smith
    m1=dict(ropa=(90, 120, 180), pelo=P1, gorro="boina", cg=(200, 70, 70)), m2=dict(ropa=(180, 150, 90), pelo=P3, barba=True), m3=dict(ropa=(220, 90, 90), pelo=P2, gorro="marinero"),
    m4=dict(ropa=(80, 160, 150), pelo=(130, 80, 50), peinado="calvo", bigote=True), m5=dict(ropa=(240, 220, 180), pelo=P1, gorro="gorra", cg=(120, 80, 60)), m6=dict(ropa=(120, 90, 170), pelo=(210, 170, 90), barba=True),
    nor=dict(ropa=(50, 60, 90), pelo=(230, 200, 130), barba=True, gorro="gorra", cg=(30, 40, 70), ancho=1.2), chi=dict(ropa=(240, 244, 252), pelo=P3, bigote=True, gorro="gorra", cg=(250, 250, 255)),
    dama=dict(ropa=(240, 130, 150), pelo=P1, peinado="moño", falda=(120, 70, 150)), nino=dict(ropa=(240, 90, 80), pelo=(240, 210, 130), gorro="boina", cg=(70, 120, 180)), nino2=dict(ropa=(80, 170, 120), pelo=(200, 120, 60)))
MAR = ("m1", "m2", "m3", "m4", "m5", "m6")
POSES = dict(normal=dict(mi=(-110, -230), md=(110, -230)), alto=dict(mi=(-150, -560), md=(160, -570)), saluda=dict(mi=(-110, -230), md=(170, -560)), abraza=dict(mi=(40, -330), md=(-30, -300)), empuja=dict(mi=(180, -380), md=(210, -340)),
             corre=paso(1.1), corre2=paso(4.2), señala=dict(mi=(-110, -230), md=(200, -420), gd="señala", ad=-.2), para=dict(mi=(-160, -400), md=(190, -420), ad=-.9), agarra=dict(mi=(-120, -260), md=(190, -400), gd="agarra"),
             tira=dict(mi=(-150, -330), md=(-120, -290), gi="puño", gd="puño", incl=.42, pi=(-120, -10), pd=(110, 0), cad=(-10, -196)), tira2=dict(mi=(-150, -330), md=(-120, -290), gi="puño", gd="puño", incl=.46, pi=(70, 0), pd=(-90, -20), cad=(-10, -200)),
             sienta=dict(mi=(90, -190), md=(130, -200), cad=(-40, -70), pi=(110, -10), pd=(150, 0)), jarra=dict(mi=(-100, -200), md=(100, -200), gi="puño", gd="puño"), rema=dict(mi=(120, -330), md=(170, -330), gi="puño", gd="puño"),
             tumba=dict(mi=(-60, -180), md=(70, -180), cad=(0, -120)), carga=dict(mi=(-90, -430), md=(110, -430)))
def _per(cr, g, expr, pose, mx): persona(cr, 0, 0, 1, expr, (mx / 10, 0), 0.0, sombra_=False, **{**GENTE[g], **POSES[pose]})
def per(cr, g, x, y, e, expr="normal", pose="normal", mx=0, r=0.0, ex=1, som=True):
    if som: sombra(cr, x, y + 4, 130 * e)
    spr(cr, _per, (g, expr, pose, mx), x, y, e, r, ex, (820, 900, 410, 830))
def viva(cr, g, x, y, e, expr="normal", mira=(0, 0), t=0.0, **k): persona(cr, x, y, e, expr, mira, t, **{**GENTE[g], **k})
def fila(cr, quien, x0, x1, y, e, t, exprs=("normal",), poses=("normal",), v=2.0, salto=6, mx=0, ex=1, som=True):
    n = len(quien)
    for j, g in enumerate(quien): per(cr, g, lerp(x0, x1, j / max(n - 1, 1)), y + (j % 2) * 16 - salto * abs(math.sin(t * v + j * 1.3)), e, exprs[j % len(exprs)], poses[j % len(poses)], mx, .03 * math.sin(t * v + j * 2), ex, som)

# ---------- barcos ----------
def _barco(cr, velas, bandera, c):
    """Bergantín de tres palos con chimenea (el Endurance era negro)."""
    for mx, mh, w in ((-330, 480, 105), (10, 560, 0), (330, 560, 150)):
        tubo(cr, [(mx, -120), (mx, -120 - mh / 2), (mx, -120 - mh)], 22, (214, 160, 90), 7)
        for j in range(4 if w > 120 else 0):
            y = -120 - mh + 24 + j * mh * .22; q = w * (.55 + j * .16); caja(cr, mx - q, y, 2 * q, 18, 9); vol(cr, (150, 90, 50), 5)
            if velas: cr.move_to(mx - q, y + 14); cr.line_to(mx + q, y + 14); cr.curve_to(mx + q * 1.2, y + 60, mx + q * 1.1, y + 90, mx + q * 1.08, y + 108); cr.curve_to(mx, y + 86, mx, y + 86, mx - q * 1.08, y + 108); cr.curve_to(mx - q * .9, y + 70, mx - q * .9, y + 50, mx - q, y + 14); cr.close_path(); vol(cr, LONA, 7)
        if not w or w < 120:
            linea(cr, [(mx, -190), (mx - 210, -210)], 14, (150, 90, 50)); linea(cr, [(mx, -120 - mh * .78), (mx - 170, -120 - mh * .92)], 12, (150, 90, 50))
            if velas: poli(cr, [(mx - 10, -200), (mx - 206, -220), (mx - 164, -120 - mh * .88), (mx - 10, -120 - mh * .76)]); vol(cr, LONA, 7)
        linea(cr, [(mx, -110 - mh), (mx + 170, -130)], 5); linea(cr, [(mx, -110 - mh), (mx - 170, -130)], 5)
    caja(cr, -190, -350, 84, 240, 8); vol(cr, (236, 180, 70), 9); caja(cr, -198, -366, 100, 40, 8); vol(cr, (50, 36, 60), 7)
    tubo(cr, [(560, -130), (690, -190), (830, -250)], 18, (214, 160, 90), 6)
    if velas: poli(cr, [(340, -600), (800, -236), (440, -210)]); vol(cr, cla(LONA, .3), 7)
    cr.move_to(-600, -190); cr.line_to(-560, -126); cr.line_to(560, -126); cr.line_to(660, -176); cr.curve_to(620, -20, 560, 90, 440, 110); cr.line_to(-480, 110); cr.curve_to(-560, 70, -590, -50, -600, -190); cr.close_path(); vol(cr, c, 12)
    linea(cr, [(-588, -112), (0, -92), (600, -118)], 13, AMARILLO, curva=True); caja(cr, -60, -190, 160, 74, 8); vol(cr, (240, 230, 210), 7); [(elipse(cr, q, -152, 15, 15), vol(cr, (255, 216, 110), 5)) for q in (-24, 20, 64)]
    [(elipse(cr, -440 + j * 150, -36, 20, 20), vol(cr, (255, 216, 110), 6)) for j in range(6)]
    if bandera: caja(cr, -610, -330, 8, 150, 3); plano(cr, INK); suave(cr, [(-606, -330), (-680, -344), (-740, -322), (-740, -250), (-680, -268), (-606, -250)]); vol(cr, (30, 60, 160), 7); linea(cr, [(-606, -290), (-738, -286)], 14, RUTA); linea(cr, [(-672, -338), (-672, -262)], 14, RUTA)
NEGRO = (58, 46, 84)
def barco(cr, x, y, e=1.0, r=0.0, ex=1, velas=True, c=NEGRO, band=True): spr(cr, _barco, (velas, band, c), x, y, e, r, ex, (1720, 900, 830, 740), .8)
def cara_barco(cr, x, y, e, r, expr, t, mira=(0, 0)):
    with en(cr, x, y, e, r): ojos(cr, 380, -50, 46, expr, mira, t, NEGRO, ceja=BLANCO); boca(cr, 390, 48, 40, expr, t)
def diente(cr, x, y, h, w, r=0.0, c=(196, 232, 255)):
    with en(cr, x, y, 1, r): poli(cr, [(-w, 40), (-w * .6, -h * .55), (-w * .1, -h), (w * .4, -h * .7), (w, 40)]); vol(cr, c, 10, d=.1); linea(cr, [(-w * .3, -h * .55), (-w * .1, -h * .2)], 6, (120, 184, 236), .7)
def mandibula(cr, x, y, w, t, k=1.0, alto=240, s=1, n=8):
    """Dientes de hielo que aprietan: suben y bajan."""
    g = np.random.default_rng(s)
    for j in range(n): a = x - w / 2 + (j + .5) * w / n; h = alto * g.uniform(.65, 1.1) * (.8 + .2 * k); diente(cr, a, y + 10 * math.sin(t * 7 + j) + 50 * (1 - k), h, w / n * .75, .14 * (g.random() - .5) + .02 * math.sin(t * 5 + j), mez((196, 232, 255), (150, 200, 246), g.random()))
def _botecito(cr, c, tapa, nombre):
    cr.move_to(-350, -90); cr.curve_to(-200, -50, 200, -50, 350, -104); cr.curve_to(310, 30, 210, 72, 120, 76); cr.line_to(-190, 76); cr.curve_to(-280, 60, -330, 10, -350, -90); cr.close_path(); vol(cr, c, 11); linea(cr, [(-336, -58), (0, -28), (334, -70)], 13, cla(c, .5), curva=True); linea(cr, [(-316, -6), (0, 20), (306, -14)], 6, osc(c, .4), curva=True)
    if tapa: cr.move_to(-344, -92); cr.curve_to(-200, -150, 150, -150, 344, -106); cr.curve_to(200, -50, -200, -50, -344, -92); cr.close_path(); vol(cr, LONA, 9); [linea(cr, [(-250 + j * 120, -126), (-240 + j * 120, -66)], 5, osc(LONA, .35)) for j in range(5)]
    if nombre: texto(cr, nombre, 10, 26, 44, "billete", BLANCO, fondo=.05, maxw=400)
def botecito(cr, x, y, e=1.0, r=0.0, ex=1, c=(240, 236, 226), tapa=False, nombre=None): spr(cr, _botecito, (c, tapa, nombre), x, y, e, r, ex, (800, 300, 400, 180), .9)
MARES = dict(polar=((26, 100, 170), (190, 234, 255)), noche=((18, 44, 124), (130, 190, 246)), gris=((52, 92, 150), (200, 222, 244)))
def ola(cr, y, t, m="polar", amp=18, f=0.0, larga=420, v=1.5, a=1.0):
    c, l = MARES[m]; p = [(x, y + amp * math.sin(x / larga * TAU + t * v + f) + amp * .4 * math.sin(x / larga * 2.6 * TAU - t * v * 1.3 + f)) for x in range(-160, W + 200, 40)]
    cr.move_to(-160, H * 1.3); [cr.line_to(*q) for q in p]; cr.line_to(W + 200, H * 1.3); cr.close_path(); g = cairo.LinearGradient(0, y - amp, 0, y + 280); A, B = mez(c, l, .2), osc(c, .35)
    g.add_color_stop_rgba(0, *[z / 255 for z in A], a); g.add_color_stop_rgba(1, *[z / 255 for z in B], a); cr.set_source(g); cr.fill(); linea(cr, p, 10, l, .9); linea(cr, [(x, yy + 20) for x, yy in p], 5, l, .35)
def f_mar(cr, m): g = np.random.default_rng(7); _ch(cr, 470, m, g); cr.rectangle(-W, 470, 3 * W, 2 * H); plano(cr, MARES["noche" if m == "noche" else "gris"][0])
def _ch(cr, y, m, g):
    from vivo_fondos import _cielo_hielo; _cielo_hielo(cr, y, m, g)
    if m in ("gris", "noche"): [nube(cr, g.uniform(-.05, 1.05) * W, g.uniform(0, .3) * H, g.uniform(1.3, 2.4), mez((90, 90, 160), (160, 164, 220), g.random()) if m == "gris" else (50, 50, 130)) for _ in range(9)]
def en_bote(cr, x, y, e, r, t, tapa=True, expr="susto", otros=("jefe", "capi", "m1"), ex="susto", mira=(.6, 0), yo=True, nombre="JAMES CAIRD", **k):
    """El bote con su gente asomando y tú."""
    with en(cr, x, y, e, r):
        cr.save(); cr.rectangle(-460, -900, 920, 860); cr.clip()
        for j, g in enumerate(otros): per(cr, g, (-240, 60, 200, -90, 140)[j], 130 + 5 * math.sin(t * 4 + j), .56, ex, ("rema", "normal", "abraza")[j % 3], 4, .05 * math.sin(t * 3 + j), 1, False)
        if yo: tique(cr, -90, 130, .56, expr, mira, t, sombra_=False, **{**dict(mi=(-130, -300), md=(150, -330)), **k})
        cr.restore(); botecito(cr, 0, 0, 1, 0, 1, tapa=tapa, nombre=nombre)
def nieva(cr, t, n=60, s=3, v=1.0, viento=60):
    g = np.random.default_rng(s)
    for i in range(n): x = (g.random() * 2100 - t * viento * (.6 + .8 * g.random())) % 2100 - 90; y = (g.random() * 1200 + t * v * (90 + 90 * g.random())) % 1200 - 60; r = 4 + 8 * g.random(); elipse(cr, x, y, r, r); plano(cr, BLANCO, 0, .9)
def ventisca(cr, t, a=1.0):
    nieva(cr, t, int(110 * a), 5, 2.0, 1100); g = np.random.default_rng(4)
    for i in range(int(22 * a)): x = (g.random() * 2600 - t * 1500) % 2600 - 300; y = g.random() * H; linea(cr, [(x, y), (x + 220, y - 16)], 6, BLANCO, .55)
    cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (214, 226, 250), 0, .22 * a)

# ---------- bichos y cosas ----------
def _perro(cr, c, expr, paso_):
    for q, d in ((-90, 1), (-54, -1), (58, -1), (92, 1)): tubo(cr, [(q, -70), (q + 8 * d * paso_, -36), (q + 22 * d * paso_, -4)], 22, osc(c, .15), 6)
    suave(cr, [(-130, -70), (-120, -140), (0, -150), (110, -140), (120, -70), (0, -56)]); vol(cr, c, 9); suave(cr, [(-120, -120), (-180, -170), (-170, -230), (-130, -220), (-140, -170), (-96, -140)]); vol(cr, cla(c, .4), 8)
    for sg in (-1, 1): poli(cr, [(130 + sg * 44, -210), (130 + sg * 58, -280), (130 + sg * 14, -232)]); vol(cr, osc(c, .2), 7)
    elipse(cr, 132, -176, 66, 60); vol(cr, c, 9); elipse(cr, 158, -156, 40, 30); vol(cr, BLANCO, 6); ojos(cr, 134, -196, 17, expr, (.4, 0), 0, c); elipse(cr, 186, -166, 13, 10); plano(cr, INK); linea(cr, [(150, -140), (170, -134), (186, -142)], 6, INK, curva=True)
def perro(cr, x, y, e=1.0, t=0.0, expr="normal", c=(150, 160, 190), ex=1, corre=False): sombra(cr, x, y, 130 * e); spr(cr, _perro, (c, expr, (int(t * 7) % 2 * 2 - 1) if corre else 0), x, y - (abs(math.sin(t * 11 + x)) * 12 if corre else 3 * math.sin(t * 3 + x)), e, .02 * math.sin(t * 5 + x), ex, (460, 340, 220, 310), .9)
def gato(cr, x, y, e=1.0, t=0.0, expr="normal", mira=(0, 0), c=(236, 150, 60)):
    """Mrs. Chippy: gato atigrado sentado."""
    with en(cr, x, y, e):
        sombra(cr, 0, 2, 90); linea(cr, [(60, -20), (120, -30), (130 + 14 * math.sin(t * 2.5), -110)], 34, INK, curva=True); linea(cr, [(60, -20), (120, -30), (130 + 14 * math.sin(t * 2.5), -110)], 20, c, curva=True)
        suave(cr, [(-60, 0), (-64, -80), (-30, -140), (30, -140), (64, -80), (62, 0)]); vol(cr, c, 9); [linea(cr, [(-56, -40 - j * 28), (-24, -46 - j * 28)], 8, osc(c, .4)) for j in range(3)]; elipse(cr, 0, -50, 28, 40); plano(cr, cla(c, .6))
        for sg in (-1, 1): poli(cr, [(sg * 24, -218), (sg * 62, -262), (sg * 66, -196)]); vol(cr, c, 8)
        elipse(cr, 0, -180, 74, 62); vol(cr, c, 9); [linea(cr, [(q, -238), (q * .8, -216)], 8, osc(c, .4)) for q in (-18, 0, 18)]; ojos(cr, 0, -186, 22, expr, mira, t, c); elipse(cr, 0, -158, 8, 6); plano(cr, ROSA, 4); [linea(cr, [(sg * 30, -152 + q), (sg * 96, -160 + q * 2)], 4) for sg in (-1, 1) for q in (0, 9)]; [(elipse(cr, sg * 26, -6, 20, 13), vol(cr, cla(c, .5), 6)) for sg in (-1, 1)]
def pinguino(cr, x, y, e=1.0, t=0.0, expr="normal", mira=(0, 0), ex=1):
    with en(cr, x, y, e, .08 * math.sin(t * 4 + x), ex):
        sombra(cr, 0, 2, 70); [(elipse(cr, sg * 26, -4, 28, 12), vol(cr, NARANJA, 6)) for sg in (-1, 1)]; suave(cr, [(-70, -20), (-84, -130), (-50, -230), (50, -230), (84, -130), (70, -20)]); vol(cr, (44, 48, 92), 9); suave(cr, [(-44, -16), (-52, -110), (-30, -170), (30, -170), (52, -110), (44, -16)]); vol(cr, BLANCO, 6)
        for sg in (-1, 1): suave(cr, [(sg * 66, -150), (sg * (104 + 10 * math.sin(t * 9)), -90), (sg * 86, -60), (sg * 64, -90)]); vol(cr, (44, 48, 92), 7)
        ojos(cr, 0, -196, 22, expr, mira, t, (44, 48, 92), ceja=BLANCO); poli(cr, [(-16, -172), (16, -172), (0, -146)]); vol(cr, NARANJA, 6)
def trineo(cr, x, y, e=1.0, carga="cajas", t=0.0, ex=1, r=0.0):
    with en(cr, x, y, e, r, ex):
        sombra(cr, 0, 4, 280); linea(cr, [(-260, -10), (200, -10), (280, -70)], 30, INK, curva=True); linea(cr, [(-260, -10), (200, -10), (280, -70)], 16, (230, 170, 90), curva=True); [linea(cr, [(q, -10), (q, -54)], 14) for q in (-190, -40, 110)]; caja(cr, -250, -74, 440, 26, 8); vol(cr, MAD, 8)
        if carga == "cajas":
            for a, b, w, h, c in ((-230, -174, 150, 100, (214, 150, 80)), (-70, -160, 120, 86, (90, 150, 190)), (60, -180, 120, 106, (200, 80, 70)), (-160, -262, 180, 88, (240, 220, 170))): caja(cr, a, b, w, h, 10); vol(cr, c, 8); linea(cr, [(a + 8, b + h / 2), (a + w - 8, b + h / 2)], 7, osc(c, .4))
            linea(cr, [(-240, -80), (-70, -276), (180, -80)], 7, PAPEL)
        elif carga == "enfermo":
            with en(cr, 150, -118, .62, 1.25): cabeza_(cr, "cap", "agotado", t)
            suave(cr, [(-240, -76), (-236, -150), (0, -170), (100, -176), (120, -76)]); vol(cr, (150, 110, 80), 10); [linea(cr, [(q, -160), (q + 10, -84)], 9, PAPEL) for q in (-160, -60, 40)]
def cabeza_(cr, g, expr, t, mira=(0, 0)):
    """Solo la cabeza de una persona, centrada en (0, 0)."""
    cr.save(); cr.rectangle(-190, -230, 380, 380); cr.clip(); viva(cr, g, 0, 495, 1, expr, mira, t, sombra_=False); cr.restore()
def deposito_(cr, x, y, e=1.0, t=0.0, k=1.0):
    """Montículo de nieve con cajas y bandera."""
    with en(cr, x, y, e * rebote(k)):
        sombra(cr, 0, 4, 260); suave(cr, [(-250, 0), (-200, -120), (-60, -210), (70, -210), (200, -120), (250, 0)]); vol(cr, (236, 244, 255), 11); [(caja(cr, a, b, 100, 76, 8), vol(cr, c, 8)) for a, b, c in ((-120, -90, (214, 150, 80)), (0, -90, (200, 80, 70)), (-60, -170, (90, 150, 190)))]
        linea(cr, [(20, -190), (20, -560)], 22); linea(cr, [(20, -190), (20, -560)], 11, (230, 170, 90)); v = 16 * math.sin(t * 6); suave(cr, [(24, -556), (110, -566 + v), (200, -540 - v), (200, -450 - v), (110, -470 + v), (24, -450)]); vol(cr, RUTA, 9)
def cal(cr, dia, mes, anio, x, y, e=1.0, r=0.0, k=1.0, c=RUTA):
    """Hoja de calendario."""
    if k <= 0: return
    with en(cr, x, y, e * rebote(k), r):
        caja(cr, -150, -150, 312, 316, 18); col(cr, INK, .4); cr.fill(); caja(cr, -160, -160, 320, 320, 20); vol(cr, BLANCO, 10, som=.15); cr.save(); caja(cr, -156, -156, 312, 90, 16); cr.clip(); cr.rectangle(-160, -160, 320, 84); plano(cr, c); cr.restore(); [(elipse(cr, q, -160, 15, 24), vol(cr, METAL, 6)) for q in (-90, 90)]
        texto(cr, mes, 0, -116, 52, "billete", BLANCO, fondo=.04, maxw=280); texto(cr, dia, 0, 6, 150, "billete", INK, borde=0, fondo=0, maxw=260); texto(cr, anio, 0, 116, 52, "billete", c, borde=0, fondo=0)
def letrero(cr, s, x, y, w, h, tam, r=0.0, k=1.0, c=PAPEL, f="billete"):
    if k <= 0: return
    with en(cr, x, y, rebote(k), r): caja(cr, -w / 2, -h / 2, w, h, 12); vol(cr, c, 10); [texto(cr, z, 0, (j - (len(s) - 1) / 2) * tam * 1.28, tam, f, INK, borde=0, fondo=0, maxw=w * .88) for j, z in enumerate(s)]

# ---------- el mapa ----------
COSTA = [(0, 20), (15, 20.5), (30, 21.5), (45, 23), (60, 23), (72, 20), (85, 23), (100, 24.5), (115, 24), (130, 24), (145, 22.5), (160, 20.5), (170, 18), (166, 13.5), (172, 12), (180, 11.6), (190, 11.4), (200, 12), (208, 13.4), (220, 15.4), (235, 16.5), (250, 18.5), (265, 17.5), (280, 17.5), (290, 20.5), (294, 23.5), (301, 26.8), (304, 26.4), (300, 23), (298, 19.5), (299, 15.5), (306, 13.2), (318, 12), (328, 13.5), (336, 16), (346, 18.6)]
MX, MY, MS = 960, 560, 19.0                                                # polo y píxeles por grado
def geo(lon, r, x=MX, y=MY, s=MS): a = math.radians(lon); return (x + s * r * math.sin(a), y - s * r * math.cos(a))
VAHSEL, ROSS, POLO, ELEF, GEORGIA, HUNDE = geo(325, 12.6), geo(167, 13.2), geo(0, 0), geo(305, 29), geo(323, 36), geo(309, 21)
def f_mapa(cr):
    grad(cr, 0, H, (30, 130, 200), (36, 110, 190), (40, 80, 170)); g = np.random.default_rng(3)
    for r in (10, 20, 30, 40, 50): elipse(cr, MX, MY, r * MS, r * MS); col(cr, BLANCO, .16); cr.set_line_width(4); cr.stroke()
    for j in range(12): linea(cr, [(MX, MY), geo(j * 30, 70)], 4, BLANCO, .12)
    for i in range(46): a, b = geo(g.uniform(0, 360), g.uniform(25, 33)); q = g.uniform(12, 34); poli(cr, [(a - q, b), (a - q * .3, b - q * .7), (a + q * .8, b - q * .4), (a + q, b + q * .3), (a, b + q * .6)]); plano(cr, (214, 240, 255), 4)
    p = [geo(*q) for q in COSTA]; cr.save(); cr.translate(10, 18); suave(cr, p); col(cr, INK, .4); cr.fill(); cr.restore(); suave(cr, p); vol(cr, (240, 246, 255), 12, d=.03)
    for i in range(20): a, b = geo(g.uniform(0, 360), g.uniform(1, 13)); q = g.uniform(14, 26); poli(cr, [(a - q, b + q * .6), (a, b - q), (a + q, b + q * .6)]); vol(cr, (170, 190, 240), 5)
    a, b = GEORGIA; suave(cr, [(a - 44, b - 14), (a - 6, b - 20), (a + 40, b + 12), (a + 10, b + 16)]); vol(cr, (120, 200, 130), 7); a, b = ELEF; elipse(cr, a, b, 20, 13); vol(cr, (150, 130, 180), 6)
def mapa(cr, dx=0.0): capa(cr, f_mapa, dx=dx)
def puntos(cr, pts, k, c=RUTA, w=15):
    """Ruta de puntos que se va dibujando."""
    L = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; T = sum(L); d = 0.0
    while d < T * clamp(k):
        q = d; j = 0
        while j < len(L) - 1 and q > L[j]: q -= L[j]; j += 1
        f = q / max(L[j], 1); x, y = lerp(pts[j][0], pts[j + 1][0], f), lerp(pts[j][1], pts[j + 1][1], f); elipse(cr, x, y, w * .75, w * .75); vol(cr, c, 5); d += 34
def equis(cr, x, y, e=1.0, c=RUTA, k=1.0):
    if k > 0:
        with en(cr, x, y, e * rebote(k)): [(linea(cr, p, 34), linea(cr, p, 20, c)) for p in ([(-34, -34), (34, 34)], [(34, -34), (-34, 34)])]
def chincheta(cr, x, y, s, c=RUTA, k=1.0, e=1.0, dx=0, dy=-120, tam=48):
    if k <= 0: return
    with en(cr, x, y, e * rebote(k)): cr.move_to(0, 0); cr.curve_to(-14, -44, -46, -60, -46, -98); cr.curve_to(-46, -160, 46, -160, 46, -98); cr.curve_to(46, -60, 14, -44, 0, 0); cr.close_path(); vol(cr, c, 9); elipse(cr, 0, -100, 18, 18); vol(cr, BLANCO, 5)
    if s: rotulo(cr, s, x + dx, y + dy, tam, "billete", -.02, k)

# =================== INTRO ===================
@esc_
def hielo(cr, t, i, u, k):
    if i == 0 or (i == 1 and k > .62):      # el barco entre los dientes del hielo
        q = k if i == 0 else 1
        with cam(cr, k, 1.04, 1000, 640, .1, .008 * math.sin(t * 9)):
            capa(cr, banquisa, 560, "ocaso", dx=-14 * k); r = -.09 - .03 * q + .012 * math.sin(t * 8); mandibula(cr, 1130, 800, 1150, t, .6, 190, 4, 9)
            barco(cr, 1130, 700 - 16 * q, 1.0, r, 1, False, band=False); cara_barco(cr, 1130, 700 - 16 * q, 1.0, r, "panico", t, (.2, .7)); mandibula(cr, 1130, 900, 1260, t, .5 + .5 * abs(math.sin(t * 3)), 230, 2, 9); grietas(cr, 1130, 960, 620, 11, 4, .5 + .5 * q)
            tique(cr, 330, 990, .92, "susto" if i == 0 else "panico", (.9, -.3), t, mi=(-190, -440 + 14 * math.sin(t * 13)), md=(190, -470 + 14 * math.sin(t * 13)))
            nieva(cr, t, 34)
    elif i == 1:                            # el camarote se dobla
        b = .03 * math.sin(t * 5)
        with cam(cr, k, 1.08, 900, 560, .1, b * .5):
            capa(cr, camarote, 860); [linea(cr, [(x, -40), (x + 60 * ease(k) * s, 420), (x, 900)], 78, INK, curva=True) or linea(cr, [(x, -40), (x + 60 * ease(k) * s, 420), (x, 900)], 58, (150, 86, 50), curva=True) for x, s in ((330, 1), (1240, -1))]
            linea(cr, [(1390, 770), (1920, 770)], 40); tique(cr, 830, 1000, 1.05, "panico" if k > .3 else "susto", (.8 * math.sin(t * 2), -.7), t, mi=(-215, -560), md=(215, -560), mochila=False)
            halo(cr, 620, 260 + 10 * math.sin(t * 3), 260, (255, 210, 110), .6)
            with en(cr, 620, 40, 1, .3 * math.sin(t * 2.4)): linea(cr, [(0, 0), (0, 170)], 8); caja(cr, -38, 168, 76, 96, 16); vol(cr, AMARILLO, 9); caja(cr, -46, 156, 92, 22, 8); vol(cr, METAL, 7)
            [polvo(cr, x, 180, (u * .8 + q) % 1, .7) for x, q in ((330, 0), (1240, .5))]
    else:
        with cam(cr, 1 - k, 1.0, 960, 600, .3):   # se aleja: tú solo en la nada
            capa(cr, banquisa, 520, "ocaso"); barco(cr, 1010, 640, .36, -.09, 1, False); tique(cr, 800, 800, .36, "susto", (.4 * math.sin(t * 2), -.2), t, md=(170, -560 + 30 * math.sin(t * 8))); nieva(cr, t, 50); per(cr, "m2", 1200, 800, .32, "susto", "saluda"); per(cr, "poli", 1290, 806, .32, "susto", "normal")
        rot(cr, "ANTÁRTIDA, 1915", u, .5, 560, 160, 90)

@esc_
def promesa(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 960, 640, .05):
            capa(cr, banquisa, 560, "dia"); n = ("m3", "nor", "m6", "m2", "wild", "m1", "m5", "m4"); fila(cr, n, 160, 1760, 800, .62, t, ("feliz",), ("alto", "saluda"), 5, 26)
            fila(cr, ("capi", "jefe", "poli", "carp", "m1"), 340, 1640, 930, .8, t + 1, ("feliz", "feliz", "sonrisa"), ("saluda", "alto"), 5, 26); tique(cr, 960, 1010, .84, "feliz", (0, 0), t, mi=(-170, -540), md=(170, -540 + 20 * math.sin(t * 7)))
        rot(cr, "28 DE 28", u, .8, 960, 130, 130)
    elif i == 1:
        with cam(cr, k, 1.03, 960, 560, .1):    # la foto con tres huecos
            capa(cr, camarote, 900, (70, 96, 130)); caja(cr, 420, 120, 1080, 740, 14); vol(cr, (190, 120, 60), 14); caja(cr, 470, 170, 980, 640, 6); vol(cr, (250, 232, 196), 9, som=.1); cr.save(); cr.rectangle(474, 174, 972, 632); cr.clip()
            fila(cr, ("m1", "jefe", "wild", "carp"), 560, 1000, 800, .6, 0, ("normal",), ("normal",), 0, 0)
            for j in range(3): cr.save(); cr.translate(1120 + j * 120, 800); cr.scale(.56, .56); elipse(cr, 0, -520, 92, 104); cr.new_sub_path(); _tronco_h(cr); col(cr, (150, 120, 130), .55 + .25 * math.sin(t * 4 + j)); cr.fill(); cr.restore(); texto(cr, "?", 1120 + j * 120, 520 + 8 * math.sin(t * 4 + j), 120, "billete", RUTA)
            cr.restore(); tique(cr, 300, 1040, .95, "duda", (.9, -.2), t, md=(210, -430), gd="señala", ad=-.1)
        flecha(cr, 1650, 300, 1500, 480, .3, 44, k=(u - 1.6) / .5)
    else:
        with cam(cr, k, 1.0, 960, 560, .05):
            mapa(cr); chincheta(cr, *VAHSEL, "TÚ", RUTA, u / .3, 1.2, -150, -90, 80); chincheta(cr, *ROSS, "ELLOS", RUTA2, (u - 1.0) / .3, 1.2, 210, -60, 80)
            tique(cr, 300, 1010, .85, "enfado", (.8, -.3), t, md=(200, -440 + 12 * math.sin(t * 5)), gd="señala", ad=-.4)
def _tronco_h(cr): cr.move_to(-90, 0); cr.curve_to(-120, -200, -110, -400, -60, -410); cr.line_to(60, -410); cr.curve_to(110, -400, 120, -200, 90, 0); cr.close_path()

# =================== EL PLAN ===================
@esc_
def plan(cr, t, i, u, k):
    if i == 0:
        if k < .5:
            with cam(cr, k * 2, 1.03, 960, 560, .08):
                capa(cr, oficina, 800, (60, 130, 170)); caja(cr, 300, 170, 560, 420, 12); vol(cr, (190, 120, 60), 12); caja(cr, 330, 200, 500, 360, 6); vol(cr, (60, 140, 210), 8); suave(cr, [(400, 330), (520, 250), (700, 270), (780, 380), (700, 500), (520, 520), (420, 440)]); vol(cr, BLANCO, 9); puntos(cr, [(440, 350), (590, 385), (720, 480)], k * 2.4, w=12)
                viva(cr, "jefe", 1080, 1000, 1.12, "chulo" if k < .25 else "feliz", (-.6, -.2), t, mi=(-220, -430 + 14 * math.sin(t * 4)), gi="señala", md=(120, -250)); per(cr, "capi", 1500, 1010, .92, "duda", "normal", -6)
            rot(cr, "1914", u, .3, 1480, 200, 130)
        else:
            with cam(cr, k * 2 - 1, 1.03, *POLO, .1): mapa(cr); puntos(cr, [VAHSEL, POLO, ROSS], (k - .5) * 2.4); chincheta(cr, *VAHSEL, None, RUTA); equis(cr, *POLO, .8, AMARILLO, (k - .7) / .1)
            rot(cr, "SHACKLETON", 1, 0, 480, 150, 84)
    elif i == 1:
        with cam(cr, k, 1.03, 900, 640, .06):    # el trineo imposible
            capa(cr, barrera, 640, "dia"); trineo(cr, 1180, 930, 1.35, None, t)
            for j in range(26):
                a, b = 960 + (j % 5) * 100, 790 - (j // 5) * 96; q = clamp((u - .3 - j * .09) / .2)
                if q > 0: caja(cr, a + 9 * math.sin(t * 3 + b), b - 300 * (1 - q), 92, 90, 9); vol(cr, ((214, 150, 80), (90, 150, 190), (200, 80, 70), (240, 220, 170))[(j * 3) % 4], 8)
            linea(cr, [(560, 740), (880, 900)], 10); tique(cr, 480, 990, .95, "agotado" if k > .5 else "enfado", (-.6, .3), t, incl=-.4, mi=(60, -300), md=(110, -290), gi="puño", gd="puño", pi=(-150 + 10 * math.sin(t * 16), 0), pd=(60, 0), cad=(-20, -200)); gotas(cr, 340, 380, t, 4, 1.2)
        rot(cr, "2.900 KM", u, .4, 470, 160, 120)
    elif i == 2:
        with cam(cr, k, 1.0, 960, 540, .04):
            mapa(cr); q = ease(k * 1.6); a, b = geo(330, 34), VAHSEL; barco(cr, lerp(a[0], b[0], q), lerp(a[1], b[1], q) - 40, .16, .04 * math.sin(t * 3), 1, True, NEGRO); a, b = geo(175, 27), ROSS; q2 = ease((k - .4) * 2.4); barco(cr, lerp(a[0], b[0], q2) + 40, lerp(a[1], b[1], q2) + 20, .16, .04 * math.sin(t * 3), -1, True, (40, 110, 170))
            puntos(cr, [ROSS, POLO], (k - .66) * 3, RUTA2)
            for j in range(4): q = clamp((k - .72 - j * .05) / .05); a = lerp(ROSS[0], POLO[0], .2 + j * .22), lerp(ROSS[1], POLO[1], .2 + j * .22); (caja(cr, a[0] - 22, a[1] - 60 * rebote(q), 44, 38, 6), vol(cr, (214, 150, 80), 6)) if q > 0 else None
        rot(cr, "ENDURANCE", u, .5, 480, 190, 74); rot(cr, "AURORA", u, 3.8, 1440, 930, 74)
    else:
        with cam(cr, k, 1.04, 960, 580, .07):
            capa(cr, f_puerto_l, dx=-10 * k); barco(cr, 1330, 700 + 6 * math.sin(t * 1.4), .85, .008 * math.sin(t)); ola(cr, 800, t, "polar", 10); capa(cr, muelle_l); tique(cr, 330 + 300 * ease(k), 1000, .95, "feliz", (.6, -.2), t, **paso(t * 8)); per(cr, "dama", 1220, 990, .8, "feliz", "saluda", -5); per(cr, "m3", 1480, 1000, .8, "feliz", "alto", -5); perro(cr, 1700, 990, 1.0, t)
def f_puerto_l(cr):
    grad(cr, 0, 560, (50, 140, 240), (150, 214, 255), (255, 236, 210)); [nube(cr, W * q, 560 * r, e) for q, r, e in ((.1, .24, 1.3), (.45, .14, .9), (.86, .3, 1.4))]; g = np.random.default_rng(4)
    for j in range(9): x = -80 + j * 240; h = 180 + 170 * g.random(); caja(cr, x, 570 - h, 226, h + 60, 5); vol(cr, ((210, 100, 80), (240, 190, 120), (170, 120, 110), (230, 220, 200))[j % 4], 8, d=.05); poli(cr, [(x - 10, 574 - h), (x + 113, 500 - h), (x + 236, 574 - h)]); vol(cr, (90, 84, 130), 8); [(caja(cr, x + 34 + a * 90, 610 - h + b * 80, 50, 54, 5), vol(cr, (150, 214, 250), 5)) for a in range(2) for b in range(int(h // 95))]
    cr.rectangle(-W, 600, 3 * W, 3 * H); vol(cr, (30, 120, 190), 0, som=0, brillo=False)
def muelle_l(cr): cr.rectangle(-W, 850, 3 * W, H); vol(cr, (200, 150, 110), 10, som=.1, brillo=False); [linea(cr, [(-200 + j * 190, 856), (-400 + j * 230, H * 1.2)], 6, osc((200, 150, 110), .4), .7) for j in range(13)]; [(caja(cr, x, 800, 44, 70, 14), vol(cr, (70, 60, 90), 8)) for x in (170, 900, 1650)]

@esc_
def anuncio(cr, t, i, u, k):
    if i < 2:
        with cam(cr, k, 1.03, 960, 560, .1):
            capa(cr, oficina, 820, (230, 130, 80)); viva(cr, "m5", 330, 1010, .95, ("susto", "duda")[i], (.8, -.2), t, md=(210, -420 + 10 * math.sin(t * 4)), gd="agarra")
            with en(cr, 1060, 500, 1, -.03 + .01 * math.sin(t * 2)):
                caja(cr, -440, -350, 880, 740, 6); vol(cr, (250, 244, 226), 11, som=.12); texto(cr, "THE NEWS", 0, -280, 90, "billete", INK, borde=0, fondo=0); linea(cr, [(-400, -216), (400, -216)], 8); [linea(cr, [(-400 + c * 540, -170 + j * 34), (-150 + c * 540, -170 + j * 34)], 9, (190, 180, 190)) for c in range(2) for j in range(15)]
                caja(cr, -130, -180, 250, 470, 4); vol(cr, PAPEL, 8, som=.05); [texto(cr, s, -5, y, z, "billete", c, borde=0, fondo=0, maxw=226) for s, y, z, c in (("SE BUSCAN", -120, 44, RUTA), ("HOMBRES", -66, 44, RUTA), ("VIAJE", 10, 40, INK), ("PELIGROSO", 60, 40, INK), ("SUELDO BAJO", 130, 34, INK), ("VUELTA", 196, 40, INK), ("DUDOSA", 246, 40, INK))]
                if i == 1:
                    q = rebote((u - 1.6) / .3) if u > 1.6 else 0
                    with en(cr, 0, 40, q, -.2): caja(cr, -350, -100, 700, 200, 16); col(cr, (255, 240, 236), .96); cr.fill_preserve(); col(cr, RUTA); cr.set_line_width(20); cr.stroke(); texto(cr, "NO APARECE", 0, 0, 92, "billete", RUTA, borde=0, fondo=0, maxw=600)
            if i == 1: x = 1330 + 90 * math.sin(t * 1.6); y = 300 + 60 * math.cos(t * 1.1); linea(cr, [(x + 80, y + 80), (x + 200, y + 210)], 50); linea(cr, [(x + 80, y + 80), (x + 200, y + 210)], 32, MADERA); elipse(cr, x, y, 116, 116); col(cr, (190, 236, 255), .4); cr.fill_preserve(); col(cr, INK); cr.set_line_width(34); cr.stroke_preserve(); col(cr, METAL); cr.set_line_width(18); cr.stroke()
    else:
        with cam(cr, k, 1.02, 960, 640, .08):
            capa(cr, oficina, 760, (90, 110, 200)); viva(cr, "jefe", 1600, 960, .95, "susto", (-.8, .1), t, mi=(-170, -470), md=(150, -470)); caja(cr, 1330, 700, 520, 60, 8); vol(cr, MAD, 9); caja(cr, 1360, 750, 460, 230, 6); vol(cr, osc(MAD, .2), 9)
            for j in range(24): q = clamp((u - j * .08) / .3); a = 1370 + (j % 4) * 120; b = 690 - (j // 4) * 40; g_ = lerp(-300, b, ease(q)); caja(cr, a, g_, 110, 60, 4); vol(cr, PAPEL, 6); linea(cr, [(a, g_), (a + 55, g_ + 32), (a + 110, g_)], 5) if j < 20 and q > 0 else None
            fila(cr, ("m1", "nor", "m2", "m6", "m3", "m4", "poli"), -60 + 60 * k, 1080 + 60 * k, 1000, .78, t, ("feliz", "normal", "enfado"), ("saluda", "normal", "alto"), 5, 18, 6)
        rot(cr, "5.000 CANDIDATOS", u, .7, 640, 160, 92)

@esc_
def polizon(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 600, .08):
            capa(cr, camarote, 860, (150, 90, 70)); X = 1050; caja(cr, X - 230, 180, 460, 760, 12); vol(cr, (110, 130, 150), 12); caja(cr, X - 200, 210, 400, 700, 6); vol(cr, (50, 40, 80), 8, brillo=False); cr.save(); cr.rectangle(X - 196, 212, 392, 696); cr.clip()
            q = ease((k - .45) * 4); per(cr, "poli", X, 1010, .92, "susto" if k > .5 else "duda", "normal", 0, 0, 1, False); suave(cr, [(X - 220, 930), (X - 200, 740), (X - 90, 660 + 40 * (1 - q)), (X + 60, 700 + 40 * (1 - q)), (X + 200, 660), (X + 220, 930)]); vol(cr, (200, 80, 90), 9); suave(cr, [(X - 210, 940), (X - 120, 780), (X + 40, 800), (X + 160, 770), (X + 220, 940)]); vol(cr, (80, 150, 190), 9); cr.restore()
            poli(cr, [(X - 230, 180), (X - 230 - 330 * (1 - .6 * q), 230), (X - 230 - 330 * (1 - .6 * q), 990), (X - 230, 940)]); vol(cr, (140, 160, 180), 11); 
            per(cr, "m6", 380, 1010, .92, "picaro", "señala" if k > .5 else "normal", 6); per(cr, "m1", 1600, 1010, .9, "enfado" if k < .4 else "normal", "para" if k < .4 else "normal", -8)
        if k < .45: bocadillo(cr, "¡NO!", 1560, 260, 110, (u - .8) / .25, (20, 140))
        else: rot(cr, "18 AÑOS", u, 0, 420, 150, 100)
    elif i == 1:
        with cam(cr, k, 1.04, 1000, 560, .1):
            capa(cr, camarote, 860, (150, 90, 70)); viva(cr, "jefe", 620, 1000, 1.12, "enfado", (.7, 0), t, md=(220, -430 + 14 * math.sin(t * 6)), gd="señala", ad=0, mi=(-130, -250)); viva(cr, "poli", 1300, 1000, .98, "panico", (-.7, -.2), t, mi=(-120, -300), md=(120, -300)); gotas(cr, 1300, 330, t, 4, 1.1); per(cr, "m4", 1720, 1010, .85, "picaro", "jarra", -6)
            if k > .35:
                bocadillo_img(cr, 990, 215, (k - .35) / .06, plato_poli(t), .7, False)
    else:
        with cam(cr, k, 1.04, 960, 560, .1):
            capa(cr, camarote, 860, (150, 90, 70)); a = k > .55; viva(cr, "jefe", 560, 1000, 1.16, "susto" if not a else "feliz", (.7, 0), t, mi=(-150, -250), md=(130, -260)); viva(cr, "poli", 1280, 1000, .98, "picaro", (-.8, 0), t, md=(150, -300), mi=(-210, -430), gi="señala", ai=TAU / 2)
            if a: elipse(cr, 1470, 690, 130, 26); vol(cr, METAL, 8); [(caja(cr, 1390 + j * 62, 600, 46, 80, 8), vol(cr, (240, 240, 250), 6)) for j in range(3)]; fila(cr, ("m4", "m2"), 180, 1720, 1010, .84, t, ("feliz",), ("saluda",), 5, 20)
        bocadillo(cr, "¡USTED TIENE MÁS CARNE!", 1180, 230, 66, (u - .5) / .3, (90, 120)) if k < .62 else None

# =================== ATRAPADOS ===================
@esc_
def almendra(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 960, 600, .06):
            capa(cr, f_mar, "ocaso", dx=-30 * k); suave(cr, [(-120, 560), (60, 380), (200, 300), (330, 400), (470, 440), (620, 560)]); vol(cr, (96, 130, 150), 10); suave(cr, [(130, 356), (200, 300), (270, 352), (210, 372)]); vol(cr, BLANCO, 7); ola(cr, 570, t, "polar", 12); barco(cr, 1000 + 160 * k, 790 + 12 * math.sin(t * 1.5), .92, .02 * math.sin(t * 1.2), band=False); tique(cr, 860 + 160 * k, 696 + 12 * math.sin(t * 1.5), .42, "feliz", (-.8, 0), t, md=(170, -560 + 30 * math.sin(t * 7)), mi=(-120, -250), sombra_=False); ola(cr, 860, t, "polar", 22, 2)
            [(elipse(cr, 300 + j * 420 - 60 * k, 930 + 14 * math.sin(t * 1.3 + j), 110, 30), vol(cr, (226, 244, 255), 8)) for j in range(4)]
        cal(cr, "5", "DICIEMBRE", "1914", 1500, 260, .9, .04, (u - .3) / .3)
    elif k < .42:
        with cam(cr, k * 2.4, 1.03, 960, 600, .1):
            capa(cr, banquisa, 540, "dia"); barco(cr, 960, 730, .95, .01 * math.sin(t * 2), 1, False, band=False); cara_barco(cr, 960, 730, .95, 0, "susto", t, (0, .6)); q = ease(k * 3); [mandibula(cr, 960 + s * lerp(900, 470, q), 900, 620, t, 1, 190, 3 + s, 4) for s in (-1, 1)]; cr.rectangle(-200, 880, 2400, 400); vol(cr, (206, 226, 250), 9, som=0, brillo=False); tique(cr, 300, 1010, .8, "susto", (.8, -.2), t)
        cal(cr, "18", "ENERO", "1915", 1560, 250, .85, .04, (u - .2) / .3)
    else:                                   # la tableta de chocolate
        with cam(cr, (k - .42) * 1.7, 1.02, 1060, 560, .12):
            capa(cr, comedor, 860, (250, 170, 90)); X, Y = 1080, 540
            with en(cr, X, Y, 1.05, -.05 + .012 * math.sin(t * 2)):
                caja(cr, -500, -290, 1000, 580, 26); vol(cr, (110, 60, 40), 14)
                for a in range(4):
                    for b in range(3): caja(cr, -476 + a * 240, -266 + b * 180, 226, 168, 16); vol(cr, (140, 80, 50), 9, d=.09)
                elipse(cr, 0, 0, 250, 118); vol(cr, (90, 46, 34), 10); elipse(cr, 0, 0, 224, 96); vol(cr, (226, 160, 90), 9)
            barco(cr, X, Y + 14, .27, -.05, 1, False); tique(cr, 330, 1010, .95, "duda", (.8, -.3), t, md=(200, -420), gd="señala", ad=-.2); per(cr, "m5", 1730, 1030, .85, "chulo", "jarra", -7)

@esc_
def invierno(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 600, .06):
            capa(cr, banquisa, 560, "ocaso" if k < .33 else "noche"); barco(cr, 1420, 660, .62, -.03, 1, False); [halo(cr, 1420 + q, 650, 60, (255, 220, 120), .8) for q in (-240, -60, 120)]
            for j, (g, x) in enumerate((("m1", 340), ("m3", 700), ("m6", 1160), ("capi", 1520))): per(cr, g, x + 70 * math.sin(t * 1.7 + j), 930 - 20 * abs(math.sin(t * 8 + j)), .78, "feliz", ("corre", "corre2")[int(t * 5 + j) % 2], 6 * (-1) ** j, 0, (-1) ** j)
            f = (t * .55) % 1; x = lerp(480, 1420, f if int(t * .55) % 2 == 0 else 1 - f); y = 880 - 420 * f * (1 - f) * 2; sombra(cr, x, 965, 50); elipse(cr, x, y, 40, 40); vol(cr, (190, 100, 50), 8); linea(cr, [(x - 30, y - 10), (x, y + 6), (x + 32, y - 8)], 5, PAPEL)
            tique(cr, 960, 1030, .86, "feliz", (.6 * math.sin(t), -.2), t, **paso(t * 9)); [perro(cr, 160 + j * 1580, 1010, .8, t + j, "feliz", ((150, 160, 190), (230, 200, 150))[j], (1, -1)[j]) for j in range(2)]
    else:
        with cam(cr, k, 1.05, 960, 560, .12):
            capa(cr, camarote, 860); halo(cr, 960, 480, 600, (255, 200, 110), .5); viva(cr, "jefe", 640, 1010, 1.12, "agotado", (.7, 0), t, md=(180, -300), mi=(-120, -250)); viva(cr, "capi", 1280, 1010, 1.05, "susto" if k > .35 else "normal", (-.7, 0), t, flip=False, mi=(-130, -260 - 120 * ease((k - .35) * 4)), md=(130, -260))
            if k > .5:                       # la mano de hielo agarra el barquito
                with en(cr, 960, 640, rebote((k - .5) / .08), 0): barco(cr, 0, -40, .26, .08 * math.sin(t * 5), 1, False); [diente(cr, a, 74 + 6 * math.sin(t * 6 + a), h, 32, r) for a, r, h in ((-190, .28, 190), (-95, .1, 120), (0, 0, 100), (95, -.1, 120), (190, -.28, 190))]
        rot(cr, "NO VA A AGUANTAR", u, 1.6, 720, 140, 80)

@esc_
def carta(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 600, .06):
            capa(cr, f_puerto_l); barco(cr, 1080, 730 + 6 * math.sin(t * 1.4), 1.0, .01 * math.sin(t), 1, True, band=False); cara_barco(cr, 1080, 730 + 6 * math.sin(t * 1.4), 1.0, 0, "chulo", t); ola(cr, 830, t, "polar", 12); capa(cr, muelle_l); tique(cr, 330, 1010, .92, "feliz", (.8, -.3), t, md=(180, -540 + 12 * math.sin(t * 6)))
            if k > .4:
                with en(cr, 760, 420, rebote((k - .4) / .06), .05 * math.sin(t * 3)): [(poli(cr, [(s * 20, 60), (s * 90, 190), (s * 40, 180), (s * 4, 210)]), vol(cr, RUTA, 8)) for s in (-1, 1)]; elipse(cr, 0, 0, 104, 104); vol(cr, AMARILLO, 10); texto(cr, "Nº1", 0, 0, 84, "billete", BLANCO)
    elif i == 1:                            # radiografía del casco
        with cam(cr, k, 1.02, 960, 540, .06):
            cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (24, 70, 150)); [linea(cr, [(x, -90), (x, H + 90)], 3, BLANCO, .16) for x in range(-90, W + 100, 60)]; [linea(cr, [(-90, y), (W + 90, y)], 3, BLANCO, .16) for y in range(-90, H + 100, 60)]
            for X, bien, s in ((490, False, "ENDURANCE"), (1430, True, "OTROS POLARES")):
                q = ease((k - .5) * 3) * (0 if bien else 1); b = 44 * q; P = [(-300, -270), (-330 + b, 0), (-200 + b, 240), (0, 320), (200 - b, 240), (330 - b, 0), (300, -270)]
                with en(cr, X, 530, 1, 0): suave(cr, P); vol(cr, (150, 90, 60), 14); cr.save(); suave(cr, P); cr.clip(); suave(cr, [(x * .88, y * .88 - 14) for x, y in P]); plano(cr, (250, 226, 180), 8); [linea(cr, [(-340, y), (0, y + 70 * q + 8 * q * math.sin(t * 20)), (340, y)], 26, INK) or linea(cr, [(-340, y), (0, y + 70 * q + 8 * q * math.sin(t * 20)), (340, y)], 14, MAD) for y in (-150, 40)]; [linea(cr, p, 32) or linea(cr, p, 19, RUTA2) for p in ([(-250, 170), (0, 40)], [(250, 170), (0, 40)], [(-270, 40), (-90, -150)], [(270, 40), (90, -150)])] if bien else None; cr.restore()
                [diente(cr, X + sg * (470 - 40 * ease(k * 2)), 640, 210, 60, -sg * 1.2) for sg in (-1, 1)]; letrero(cr, [s], X, 940, 560, 90, 50)
                if not bien: ojos(cr, X, 480, 44, "panico" if q > .3 else "duda", (0, 0), t, (250, 226, 180))
                else: ojos(cr, X, 480, 44, "chulo", (0, 0), t, (250, 226, 180))
        rot(cr, "ESTUDIO DE 2025", u, .3, 960, 120, 72)
    else:
        with cam(cr, k, 1.04, 900, 560, .1):
            capa(cr, camarote, 860); viva(cr, "jefe", 1480, 1010, 1.05, "duda" if k < .6 else "agotado", (-.8, .2), t, mi=(-190, -330 + 12 * math.sin(t * 12)), gi="puño", md=(110, -260)); caja(cr, 860, 760, 640, 50, 8); vol(cr, MAD, 9)
            with en(cr, 700, 480, 1, -.05 + .01 * math.sin(t * 2)):
                caja(cr, -400, -310, 800, 640, 10); vol(cr, PAPEL, 11, som=.1); texto(cr, "QUERIDA EMILY:", -90, -230, 62, "billete", RUTA2, borde=0, fondo=0); s = "ESTE BARCO NO ES", "TAN FUERTE COMO", "EL ANTERIOR"; [texto(cr, z, 0, -90 + j * 110, 74, "billete", INK, borde=0, fondo=0, maxw=700) for j, z in enumerate(s) if u > 2.6 + j * .5]; linea(cr, [(-120, 262), (-20, 236), (60, 268), (180, 240)], 9, RUTA2, curva=True)

@esc_
def cruje(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 760, 660, .12, .012 * math.sin(t * 13)):
            capa(cr, banquisa, 540, "gris"); r = .05 + .13 * ease(k * 2); y = 700 - 60 * ease(k * 2); barco(cr, 900, y, 1.0, r, 1, False, band=False); cara_barco(cr, 900, y, 1.0, r, "panico", t); q = clamp((k - .4) * 2.4)
            with en(cr, 330 - 120 * q, y - 60 + 330 * q * q, 1, -1.6 * q): caja(cr, -46, -100, 92, 220, 12); vol(cr, (150, 90, 50), 10)
            mandibula(cr, 520, 930, 900, t, 1, 330, 6, 6); cr.rectangle(-200, 920, 2400, 400); vol(cr, (190, 212, 246), 9, som=0, brillo=False); grietas(cr, 640, 950, 700, 12, 3, clamp(k * 2)); tique(cr, 1690, 1010, .86, "panico", (-.8, -.3), t, mi=(-190, -470), md=(190, -470 + 14 * math.sin(t * 13)))
            if k > .62: [espuma_(cr, 380 + j * 150, 920, (u * .7 + j * .3) % 1) for j in range(3)]
        cal(cr, "27", "OCTUBRE", "1915", 260, 230, .85, -.04, (u - .2) / .3)
    else:
        with cam(cr, k, 1.03, 960, 640, .06):
            capa(cr, banquisa, 540, "gris"); barco(cr, 1420, 650, .74, .2, 1, False); mandibula(cr, 1420, 800, 900, t, 1, 130, 6, 8)
            for j, g in enumerate(("m1", "wild", "poli", "m6")): x = 1300 - (u * 150 + j * 270) % 1500; per(cr, g, x, 900 - 14 * abs(math.sin(t * 9 + j)), .66, "susto", ("corre", "corre2")[int(t * 5 + j) % 2], 5, 0, -1)
            for j in range(9): a, b = 240 + j * 180, 1000 + 26 * math.sin(j * 2.3); z = 1 - clamp((u - .6 - j * .12) / .25); c = ((230, 80, 70), (90, 150, 210), (250, 200, 80), (120, 190, 120))[j % 4]; b -= 500 * z; (caja(cr, a, b - 40, 96, 60, 6), vol(cr, c, 8), linea(cr, [(a + 10, b + 10), (a + 86, b + 10)], 6, BLANCO)) if j % 3 else (elipse(cr, a + 40, b - 20, 44, 44), vol(cr, AMARILLO, 8), elipse(cr, a + 40, b - 20, 28, 28), vol(cr, BLANCO, 5), linea(cr, [(a + 40, b - 38), (a + 40, b - 20), (a + 54, b - 14)], 5))
            tique(cr, 520, 1010, .95, "agotado", (.2, .7), t, incl=.1, mi=(-150, -230), md=(190, -190), mochila=True); nieva(cr, t, 40)
def espuma_(cr, x, y, k, e=1.0):
    if 0 < k < 1: [(elipse(cr, x + math.cos(a) * 150 * e * k, y - abs(math.sin(a)) * 210 * e * k + 170 * e * k * k, 20 * e * (1 - k * .6), 20 * e * (1 - k * .6)), vol(cr, (220, 246, 255), 5)) for a in [TAU / 2 * j / 9 for j in range(1, 9)]]

@esc_
def gata(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 1000, 700, .14):
            capa(cr, banquisa, 560, "ocaso"); barco(cr, 330, 620, .42, .22, 1, False); per(cr, "carp", 1520, 1000, 1.0, "triste" if False else "agotado", "abraza", -6); perro(cr, 560, 990, 1.1, t, "agotado"); perro(cr, 300, 960, .9, t + 2, "agotado", (230, 200, 150)); gato(cr, 1060, 1000, 1.6, t, "normal", (.4 * math.sin(t), -.3)); nieva(cr, t, 40, v=.5)
        rot(cr, "MRS. CHIPPY", u, 3.6, 960, 170, 92)
    else:
        with cam(cr, k, 1.05, 960, 520, .16):
            capa(cr, banquisa, 560, "gris"); viva(cr, "carp", 900, 1040, 1.3, "enfado", (-.5, 0), t, mi=(-130, -250), md=(130, -250), gi="puño", gd="puño"); viva(cr, "jefe", 260, 980, .72, "agotado", (.6, .4), t)
            if k > .5:
                with en(cr, 1500, 480, rebote((k - .5) / .08), .06 * math.sin(t * 3)): tubo(cr, [(-150, 170), (-60, 70), (60, -60)], 40, MADERA, 9); caja(cr, 10, -170, 220, 120, 14); vol(cr, METAL, 11); halo(cr, 60, 0, 300, AMARILLO, .3)
            nieva(cr, t, 40)
        rot(cr, "McNISH", u, .4, 1440, 180, 110)

@esc_
def hundido(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 1000, 640, .08):
            capa(cr, banquisa, 520, "ocaso"); suave(cr, [(520, 780), (800, 690), (1300, 700), (1560, 790), (1300, 900), (760, 890)]); vol(cr, (24, 70, 140), 12, brillo=False); q = ease(k * 1.15); cr.save(); cr.rectangle(-200, -300, 2400, 1080 + 40); cr.clip(); barco(cr, 1040, 700 + 620 * q, .78, .3 + .5 * q, 1, False); cr.restore()
            suave(cr, [(520, 800), (800, 812), (1040, 800), (1300, 812), (1560, 800), (1300, 900), (760, 890)]); vol(cr, (30, 84, 160), 0, som=0, brillo=False); [espuma_(cr, 900 + j * 130, 830, (u * .8 + j * .33) % 1, .8) for j in range(3)]
            fila(cr, ("jefe", "wild", "m1"), 160, 460, 1000, .74, t, ("agotado", "susto"), ("normal",), 1, 2, 7); tique(cr, 1640, 1010, .84, "susto", (-.8, 0), t, mi=(-200, -430), md=(190, -440))
        cal(cr, "21", "NOVIEMBRE", "1915", 1500, 230, .8, .04, (u - .2) / .3)
    else:                                   # corte: tú arriba, 3 km abajo
        y0 = -560 * ease((k - .25) * 1.6)
        with camara(cr, 1, dy=y0):
            capa_alta(cr, t); tique(cr, 700, 380, .5, "panico" if k > .3 else "normal", (0, .8), t); per(cr, "m2", 900, 384, .46, "susto", "normal"); tienda(cr, 1230, 384, .6)
        texto(cr, "3.000 m", 1570, 560, 130, "billete", BLANCO) if k > .45 else None; flecha(cr, 1130, 380, 1130, 860, 0, 46, k=(k - .35) / .25)
def capa_alta(cr, t):
    grad(cr, -100, 390, (70, 150, 240), (220, 236, 255)); g = cairo.LinearGradient(0, 460, 0, 1650); [g.add_color_stop_rgb(q, *[v / 255 for v in c]) for q, c in ((0, (70, 180, 226)), (.5, (24, 80, 170)), (1, (16, 26, 90)))]; cr.rectangle(-100, 440, W + 200, 1300); cr.set_source(g); cr.fill()
    poli(cr, [(-60, 384), (1980, 384), (1980, 470), (1700, 500), (1400, 466), (1100, 506), (760, 470), (400, 510), (100, 474), (-60, 496)]); vol(cr, (226, 242, 255), 11, d=.1)
    [(elipse(cr, (300 + j * 233 + 40 * math.sin(t + j)) % 1900, 620 + (j * 171) % 800, 8 + j % 3 * 4, 8 + j % 3 * 4), col(cr, BLANCO, .4), cr.set_line_width(4), cr.stroke()) for j in range(16)]
    for j in range(3):
        with en(cr, 300 + j * 520 + 60 * math.sin(t * .8 + j), 760 + j * 170, .9, 0, (-1) ** j): poli(cr, [(-70, 0), (-126, -40), (-116, 40)]); vol(cr, (90, 120, 200), 7); elipse(cr, 0, 0, 86, 42); vol(cr, (110, 150, 226), 8); ojos(cr, 44, -8, 13, "susto", (0, -.6), t, (110, 150, 226))
    suave(cr, [(-200, 1900), (-100, 1590), (400, 1560), (1000, 1600), (1500, 1550), (2100, 1600), (2200, 1900)]); vol(cr, (70, 66, 140), 10); barco(cr, 760, 1520, .62, -.06, 1, False)

# =================== EL OTRO LADO ===================
@esc_
def otros(cr, t, i, u, k):
    if i == 0:
        if k < .5:
            z = ease(k * 2.2)
            with camara(cr, 1.05 + 1.1 * z, lerp(VAHSEL[0], ROSS[0], z), lerp(VAHSEL[1], ROSS[1] + 60, z)): mapa(cr); puntos(cr, [VAHSEL, POLO, ROSS], k * 2.6, RUTA2, 12); chincheta(cr, *VAHSEL, None, RUTA); chincheta(cr, *ROSS, None, RUTA2, (k - .3) / .08)
        else:
            with cam(cr, k * 2 - 1, 1.03, 960, 640, .08):
                capa(cr, barrera, 620, "dia"); fila(cr, ("m4", "m2", "nor", "m5", "m1"), 330, 1580, 830, .6, t, ("normal", "feliz"), ("normal", "saluda"), 2, 4); fila(cr, ("cap", "hay", "mack", "wild2", "m3"), 260, 1660, 990, .84, t + 1, ("normal", "feliz"), ("normal", "saluda", "jarra"), 2, 4)
            rot(cr, "10 HOMBRES", 1, .5, 480, 170, 110)
    else:
        with cam(cr, k, 1.04, 960, 620, .08, .008 * math.sin(t * 7)):
            capa(cr, barrera, 560, "noche"); cr.rectangle(-W, 600, 3 * W, 190); vol(cr, (20, 60, 130), 8, som=0, brillo=False); q = ease((k - .28) * 1.6); X = 1000 + 1100 * q; barco(cr, X, 660 + 20 * math.sin(t * 4), .62, .09 * math.sin(t * 3), 1, False, (40, 110, 170))
            if q < .05: linea(cr, [(X - 370, 640), (560, 790 + 6 * math.sin(t * 20)), (430, 850)], 12); linea(cr, [(X - 370, 640), (560, 790 + 6 * math.sin(t * 20)), (430, 850)], 6, PAPEL)
            else: linea(cr, [(430, 850), (520 + 40 * math.sin(t * 8), 800), (600, 770 + 30 * math.sin(t * 9))], 12); linea(cr, [(430, 850), (520 + 40 * math.sin(t * 8), 800), (600, 770 + 30 * math.sin(t * 9))], 6, PAPEL)
            cr.rectangle(-W, 790, 3 * W, H); vol(cr, (150, 170, 232), 9, som=0, brillo=False); caja(cr, 380, 780, 90, 100, 16); vol(cr, (80, 70, 110), 9)
            per(cr, "mack", 760, 1000, .92, "panico" if q > 0 else "susto", "alto" if int(t * 3) % 2 else "saluda", 7); per(cr, "hay", 1180, 1010, .9, "panico", "alto", 6); per(cr, "cap", 1560, 1000, .88, "susto", "para", 3); ventisca(cr, t, .8)
        cal(cr, "7", "MAYO", "1915", 250, 230, .85, -.04, (u - .2) / .3, RUTA2)
GENTE["wild2"] = dict(ropa=(210, 110, 60), pelo=(110, 80, 60), barba=True, gorro="boina", cg=(80, 120, 90))   # Ernest Wild
GENTE["joy"] = dict(ropa=(80, 110, 80), pelo=(80, 60, 50), bigote=True, gorro="gorra", cg=(110, 70, 50))     # Joyce

def foca(cr, x, y, e=1.0, t=0.0, expr="normal"):
    with en(cr, x, y, e): sombra(cr, 0, 2, 200); suave(cr, [(-210, -10), (-250, -50), (-150, -60), (0, -120), (110, -170), (190, -160), (200, -90), (120, -10), (0, 0)]); vol(cr, (130, 130, 170), 9); suave(cr, [(20, -30), (80, 10), (30, 20), (-20, -10)]); vol(cr, (110, 110, 150), 7); ojos(cr, 140, -132, 17, expr, (.3, 0), t, (130, 130, 170)); elipse(cr, 186, -112, 11, 8); plano(cr, INK)
def estufa(cr, x, y, e, t):
    with en(cr, x, y, e): sombra(cr, 0, 4, 170); caja(cr, 40, -560, 50, 340, 8); vol(cr, (70, 64, 96), 9); caja(cr, -120, -250, 240, 220, 20); vol(cr, (84, 76, 112), 11); caja(cr, -80, -190, 160, 110, 14); vol(cr, (50, 26, 50), 8, brillo=False); fuego(cr, 0, -86, 120, 90 + 14 * math.sin(t * 9), t, 1); halo(cr, 0, -140, 300, (255, 170, 60), .5); [linea(cr, [(q, -30), (q, 0)], 18) for q in (-90, 90)]
@esc_
def sastre(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 600, .07):
            capa(cr, cabana_polar, 840)
            if k < .4:
                viva(cr, "wild2", 560, 1000, 1.0, "duda", (.6, .4), t, mi=(-60, -300), md=(170, -330 + 40 * math.sin(t * 7)), gd="puño"); cr.save(); poli(cr, [(690, 560), (960, 540), (1010, 960), (870, 966), (836, 720), (800, 970), (650, 960)]); vol(cr, LONA, 11); [linea(cr, [(700 + j * 40, 600), (712 + j * 40, 640)], 6, RUTA) for j in range(6)]; caja(cr, 800, 720, 90, 90, 6); vol(cr, (200, 90, 70), 7); cr.restore(); per(cr, "joy", 1420, 1000, .98, "feliz", "saluda", -6)
            elif k < .72:
                viva(cr, "wild2", 700, 1000, 1.1, "asco" if k > .56 else "normal", (.5, 0), t, md=(150, -330)); cx, cy = 790, 640; tubo(cr, [(cx - 30, cy - 24), (cx + 50, cy + 16), (cx + 110, cy)], 18, MADERA, 6); caja(cr, cx + 90, cy - 40, 60, 60, 12); vol(cr, MADERA, 7); humo(cr, cx + 120, cy - 50, t, 6, .9, (150, 170, 120))
                for j, (s, c) in enumerate((("SERRÍN", (230, 190, 120)), ("TÉ", (130, 180, 90)), ("CAFÉ", (140, 90, 60)))): caja(cr, 1130 + j * 210, 700, 180, 230, 18); vol(cr, c, 10); texto(cr, s, 1220 + j * 210, 815, 50, "billete", BLANCO, maxw=160)
            else: estufa(cr, 960, 990, 1.1, t); per(cr, "joy", 480, 1000, 1.0, "agotado", "jarra", 6); per(cr, "wild2", 1500, 1000, 1.0, "asco", "jarra", -6); elipse(cr, 960, 700, 170, 30); vol(cr, METAL, 9); foca(cr, 950, 696, .55, t, "agotado")
    else:
        with cam(cr, k, 1.03, 900, 600, .08):
            capa(cr, cabana_polar, 840); estufa(cr, 1650, 980, .9, t); viva(cr, "mack", 620, 1000, 1.08, "enfado" if k > .4 else "duda", (.7, -.2), t, md=(200, -420 + 12 * math.sin(t * 4)), gd="señala", ad=-.5); per(cr, "cap", 260, 1010, .9, "normal", "normal", 6)
            bocadillo_img(cr, 1130, 380, (u - .8) / .3, lambda c: (capa_mini(c), per(c, "jefe", 0, 120, .42, "agotado", "tumba" if k > .75 else "abraza", 3, .25 * math.sin(t * 2) if k < .75 else 1.35), nieva(c, t, 24, 4)))
def plato_poli(t):
    """Blackborow de plato principal."""
    def d(cr):
        cr.rectangle(-400, -300, 800, 600); plano(cr, (255, 214, 140)); elipse(cr, 0, 120, 270, 60); vol(cr, METAL, 10); elipse(cr, 0, 110, 210, 40); vol(cr, (240, 244, 255), 7); cr.save(); cr.translate(0, 10); cr.scale(.62, .62); cabeza_(cr, "poli", "panico", t); cr.restore(); [elipse(cr, q, 116, 34, 22) or vol(cr, c, 6) for q, c in ((-150, (90, 180, 90)), (-105, RUTA), (110, (90, 180, 90)), (155, NARANJA))]
        [linea(cr, [(-255 + q, -60), (-255 + q, 0)], 9, METAL) for q in (-16, 0, 16)]; linea(cr, [(-255, 0), (-255, 120)], 14, METAL)
    return d
def capa_mini(cr): cr.rectangle(-400, -260, 800, 520); plano(cr, (120, 170, 240)); suave(cr, [(-500, 60), (-200, 30), (100, 70), (500, 40), (500, 400), (-500, 400)]); vol(cr, (226, 238, 255), 8)
def bocadillo_img(cr, x, y, k, dib, e=1.0, cola=True):
    """Pensamiento con un dibujo dentro."""
    if k <= 0: return
    with en(cr, x, y, e * rebote(k)): [(elipse(cr, a, b, r, r * .8), vol(cr, BLANCO, 8)) for a, b, r in ((-300, 210, 34), (-370, 270, 20)) if cola]; suave(cr, [(-330, 40), (-340, -110), (-200, -210), (0, -240), (210, -210), (340, -110), (330, 60), (210, 180), (0, 210), (-210, 180)]); vol(cr, BLANCO, 12, som=.1); cr.save(); suave(cr, [(-290, 34), (-300, -94), (-176, -180), (0, -206), (186, -180), (300, -94), (290, 50), (186, 154), (0, 180), (-186, 154)]); cr.clip(); dib(cr); cr.restore()

@esc_
def trineo_(cr, t, i, u, k):
    a = k < .5; q = (k * 2) % 1
    if a:
        with cam(cr, q, 1.03, 960, 640, .07):
            capa(cr, barrera, 600, "gris", dx=60 - 120 * q); X = 560 + 260 * q; trineo(cr, X - 40, 960, 1.15, "cajas", t, 1, .012 * math.sin(t * 9))
            linea(cr, [(X + 270, 880), (X + 480, 800), (X + 820, 800)], 9)
            for j, g in enumerate(("joy", "hay", "mack")): per(cr, g, X + 480 + j * 190, 970 + 6 * (j % 2), .82, "agotado", ("tira", "tira2")[int(t * 3 + j) % 2], 5)
            [perro(cr, X + 1040 + j * 150, 960 + 20 * (j % 2), .72, t + j, "agotado", ((150, 160, 190), (230, 200, 150))[j % 2], 1, True) for j in range(2)]; ventisca(cr, t, .55)
        rot(cr, "1.700 KG", u, .4, 420, 160, 110)
    else:
        with cam(cr, q, 1.06, 960, 520, .08):
            capa(cr, barrera, 640, "gris", dx=80 - 160 * q); viva(cr, "mack", 640, 1090, 1.35, "agotado", (.5, .2), t, incl=.3 + .03 * math.sin(t * 6), mi=(-150, -330), md=(-110, -290), gi="puño", gd="puño", pi=(-100, 0), pd=(90, 0)); viva(cr, "hay", 1260, 1080, 1.25, "dientes" if False else "enfado", (.5, 0), t + 1, incl=.34 + .03 * math.sin(t * 6 + 1), mi=(-150, -330), md=(-110, -290), gi="puño", gd="puño")
            [linea(cr, [(x, 640), (x + 420, 560)], 14, PAPEL) for x in (-60, 560)]; [(poli(cr, [(x, y), (x + 60, y - 10), (x + 52, y + 50), (x + 8, y + 56)]), vol(cr, LONA, 7)) for x, y in ((700, 860), (1230, 880))]; ventisca(cr, t, .9)
sc_trineo = sc_trineo_

@esc_
def deposito(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 620, .07):
            capa(cr, montes_georgia, 660, "dia"); deposito_(cr, 960, 930, 1.15, t, u / .4); per(cr, "joy", 420, 990, .95, "feliz", "alto", 5); per(cr, "wild2", 1500, 990, .95, "feliz", "saluda", -5); per(cr, "mack", 1240, 1000, .84, "agotado", "jarra", -4); per(cr, "hay", 660, 1000, .84, "feliz", "jarra", 4)
        cal(cr, "26", "ENERO", "1916", 280, 220, .82, -.04, (u - .2) / .3, RUTA2); rot(cr, "CONSEGUIDO", u, 3.6, 1100, 130, 92)
    elif i == 1:                            # pantalla partida: comida arriba, barco en el fondo
        with cam(cr, k, 1.0, 960, 540, .03):
            capa(cr, montes_georgia, 640, "dia"); deposito_(cr, 480, 900, 1.05, t); per(cr, "mack", 800, 960, .7, "feliz", "saluda", -4)
            cr.save(); poli(cr, [(1010, -90), (2040, -90), (2040, 1200), (900, 1200)]); cr.clip(); cr.translate(0, -780); capa_alta(cr, t); cr.translate(620, 780 + 180); [pez_(cr, 700 + j * 230 + 40 * math.sin(t + j), 240 + j * 120, t + j, (-1) ** j) for j in range(2)]; cr.restore(); linea(cr, [(1010, -90), (900, 1200)], 34, INK); linea(cr, [(1010, -90), (900, 1200)], 20, BLANCO)
        n = int(66 * ease((u - 1.2) / 2.2)); rot(cr, f"{n} DÍAS", u, 1.1, 1400, 250, 150)
    else:
        with cam(cr, k, 1.02, 960, 760, .22):
            capa(cr, montes_georgia, 660, "ocaso"); deposito_(cr, 960, 900, .9, t); nieva(cr, t, 70); [linea(cr, [(660 - j * 90, 930 + j * 12), (690 - j * 90, 934 + j * 12)], 14, (150, 160, 220)) for j in range(8)]; tique(cr, 1420, 990, .85, "triste" if False else "agotado", (-.8, -.1), t)
def pez_(cr, x, y, t, ex):
    with en(cr, x, y + 10 * math.sin(t * 2), 1, 0, ex): poli(cr, [(-60, 0), (-110, -36), (-100, 36)]); vol(cr, (90, 120, 200), 7); elipse(cr, 0, 0, 74, 36); vol(cr, (110, 150, 226), 8); ojos(cr, 38, -8, 12, "duda", (0, .4), t, (110, 150, 226))

# =================== 497 DÍAS ===================
@esc_
def bloque(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.02, 960, 680, .06):
            capa(cr, f_mar, "gris"); ola(cr, 560, t, "polar", 14); w = lerp(1.0, .62, ease(k)); y = 860 + 8 * math.sin(t * 1.4)
            poli(cr, [(960 + x * w, y + b + 14 * math.sin(x)) for x, b in ((-900, -30), (-640, -90), (-200, -110), (300, -108), (700, -84), (900, -20), (820, 90), (300, 130), (-300, 130), (-820, 90))]); vol(cr, (214, 232, 252), 12, d=.12)
            tienda(cr, 960 - 330 * w, y - 40, .75, (255, 150, 60)); tienda(cr, 960 + 330 * w, y - 46, .7, (90, 170, 160)); fila(cr, ("wild", "poli", "capi", "carp"), 960 - 480 * w, 960 + 480 * w, y + 40, .52, t, ("agotado", "susto"), ("abraza", "normal"), 2, 3); tique(cr, 960, y + 60, .66, "susto", (.6 * math.sin(t * 2), .4), t, mi=(-160, -300), md=(160, -300))
            [(pinguino(cr, 960 + s * 830 * w, y + 14, .5, t + s, "duda", (-s * .6, 0))) for s in (-1, 1)]; ola(cr, 1000, t, "polar", 20, 2)
        rot(cr, "5 MESES EN EL HIELO", u, .5, 640, 150, 80)
    else:
        with cam(cr, k, 1.04, 960, 680, .06, .008 * math.sin(t * 6)):
            capa(cr, f_mar, "gris"); ola(cr, 560, t, "polar", 16); g = 260 * ease(k * 1.6)
            for s in (-1, 1): poli(cr, [(960 + s * (g + a), 780 + b) for a, b in ((0, 0), (60, 50), (10, 110), (50, 200), (1300, 200), (1300, -20), (300, -40))]); vol(cr, (214, 232, 252), 12, d=.08)
            zig = [(960 + 30 * math.sin(j * 2), 760 + j * 60) for j in range(6)]; linea(cr, zig, 14) if g < 40 else None
            tique(cr, 960 - g - 280, 960, .84, "panico", (.8, .4), t, mi=(-190, -420), md=(190, -440)); per(cr, "jefe", 960 + g + 230, 950, .84, "susto", "señala", -5, 0, -1); per(cr, "wild", 960 + g + 520, 960, .8, "susto", "para", -5)
            for j in range(3): q = ease((k - .45 - j * .12) * 5); botecito(cr, 640 + j * 320, lerp(1300, 1010 + 10 * math.sin(t * 2 + j), q), .5, .05 * math.sin(t * 2 + j), 1, ((240, 236, 226), (90, 160, 200), (230, 110, 80))[j])
            ola(cr, 1030, t, "polar", 14, 3)
        cal(cr, "9", "ABRIL", "1916", 960, 230, .82, -.04, (u - .2) / .3)

@esc_
def grieta(cr, t, i, u, k):
    ab = ease((k - .45) * 3.4) if i == 0 else 1
    with cam(cr, k, 1.03 if i == 0 else 1.1, 960, 700, .1, .008 * math.sin(t * 12) * ab):
        capa(cr, banquisa, 560, "noche"); [tienda(cr, x, 760, .7, c) for x, c in ((300, (255, 150, 60)), (1640, (90, 170, 160)))]; G = 170 * ab
        for s in (-1, 1):                    # la tienda se rasga en dos
            with en(cr, 960 + s * G, 860, 1.5, s * .12 * ab, s): poli(cr, [(0, 0), (0, -290), (240, 0)]); vol(cr, (230, 90, 80), 10); poli(cr, [(0, 0), (0, -200), (90, 0)]); vol(cr, (255, 220, 130), 7, brillo=False)
        if ab > 0: poli(cr, [(960 - G * 1.1, 850), (960 + G * 1.0, 846), (960 + G * 1.5, 960), (960 + G * 1.9, 1200), (960 - G * 1.9, 1200), (960 - G * 1.4, 960)]); vol(cr, (16, 50, 120), 11, brillo=False)
        if i == 0:
            if ab > .3: saco_(cr, 960, lerp(700, 1000, ease((k - .6) * 3)), .9, .3 * math.sin(t * 5), t); espuma_(cr, 960, 960, ((k - .78) * 3.4) % 1 if k > .78 else 0, 1.3)
            tique(cr, 1560, 1010, .8, "panico" if ab > .2 else "normal", (-.8, 0), t, mi=(-170, -430), md=(170, -430))
        else:
            q = ease((k - .35) * 2.6); X, Y = lerp(960, 760, q), lerp(1040, 800, q); saco_(cr, X, Y, .95, -.3 * q + .1 * math.sin(t * 7), t); viva(cr, "jefe", 520, 1000, 1.12, "enfado", (.7, .4), t, incl=lerp(.4, -.1, q), md=((X - 520) / 1.12, (Y - 1000 - 190) / 1.12 + 40), gd="agarra", mi=(-160, -300)); espuma_(cr, 960, 980, (k - .4) * 2.4, 1.4); gotas(cr, X, Y - 250, t, 5, 1.3); per(cr, "wild", 1560, 1000, .9, "susto", "para", -6)
        nieva(cr, t, 30)
    if i == 0: rot(cr, "¡CRAC!", u, 1.9, 960, 190, 150, .04)
def saco_(cr, x, y, e, r, t):
    """Hombre dentro del saco de dormir."""
    with en(cr, x, y, e, r): suave(cr, [(-90, -190), (-110, 0), (-70, 170), (70, 170), (110, 0), (90, -190)]); vol(cr, (150, 110, 80), 11); [linea(cr, [(-92, q), (92, q)], 7, (110, 76, 60)) for q in (-90, 0, 90)]; cr.save(); cr.translate(0, -230); cr.scale(.86, .86); cabeza_(cr, "m2", "panico", t); cr.restore()

@esc_
def botes(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 640, .08):
            capa(cr, f_mar, "gris"); ola(cr, 560, t, "gris", 24); [en_bote(cr, x, y + 18 * math.sin(t * 1.7 + x), e, .08 * math.sin(t * 1.5 + x), t, False, yo=False, otros=o, ex="agotado", nombre=None) for x, y, e, o in ((1560, 610, .42, ("m1", "carp", "m6")), (330, 640, .46, ("m4", "m5", "m2")))]; ola(cr, 720, t, "gris", 28, 2)
            en_bote(cr, 960, 860 + 22 * math.sin(t * 1.6), 1.2, .07 * math.sin(t * 1.4), t, False, "agotado", ("wild", "capi", "poli"), "agotado"); ola(cr, 960, t, "gris", 30, 4); lluvia_(cr, t)
        rot(cr, "6 DÍAS", u, .4, 420, 170, 120)
    else:
        with cam(cr, k, 1.06, 960, 560, .1, .02 * math.sin(t * 2)):
            capa(cr, f_mar, "noche"); ola(cr, 640, t, "noche", 30); viva(cr, "wild", 560, 1130, 1.25, "duda", (.7, 0), t); m = ("m1", "m3", "m6")
            for j, g in enumerate(m): viva(cr, g, 960 + j * 330, 1150, 1.05, ("feliz", "panico", "agotado")[j], (.6 * math.sin(t * 3 + j), -.6), t + j, incl=.14 * math.sin(t * 3 + j), mi=(-170, -420 - 60 * math.sin(t * 4 + j)), md=(170, -420 + 60 * math.sin(t * 4 + j)))
            for j in range(3): q = t * 2.4 + j * 2; [(elipse(cr, 960 + j * 330 + 120 * math.cos(q + a), 400 + 34 * math.sin(q + a), 17, 17), vol(cr, AMARILLO, 5)) for a in (0, 2.1, 4.2)]
            ola(cr, 960, t, "noche", 26, 3)
def lluvia_(cr, t, n=60):
    g = np.random.default_rng(8)
    for j in range(n): x = (g.random() * (W + 500) - t * 620) % (W + 500) - 100; y = (g.random() * H + t * 1600) % (H + 160) - 120; linea(cr, [(x, y), (x - 32, y + 80)], 5, (210, 232, 255), .5)

@esc_
def piedras(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 680, .1):
            capa(cr, isla_elefante, 720); botecito(cr, 1640, 860, .8, -.1); fila(cr, ("poli", "wild"), 1330, 1620, 960, .8, t, ("feliz",), ("alto", "saluda"), 5, 14); viva(cr, "m2", 420, 990, 1.0, "feliz", (.2, .5), t, mi=(-60, -380), md=(70, -400)); tique(cr, 860, 1010, 1.0, "feliz", (0, .6), t, mi=(-70, -340), md=(80, -360))
            for j in range(12): f = (t * .9 + j / 12) % 1; x0 = (425, 865)[j % 2]; elipse(cr, x0 + 40 * math.sin(j * 3), lerp(640, 960, f * f), 17, 12); vol(cr, (AMARILLO, (190, 180, 206))[j % 3 == 0], 5)
    elif i == 1:
        with cam(cr, k, 1.04, 960, 560, .06):
            capa(cr, isla_elefante, 720, blur=5); n = int(497 * ease((u - .3) / 1.8)); q = .04 * math.sin(t * 2)
            with en(cr, 1090, 480, 1 + .06 * math.exp(-4 * max(u - 2.1, 0)) * (u > 2.1), q): rotulo(cr, str(n), 0, -40, 330, "billete", 0, u / .3); rotulo(cr, "DÍAS SIN TIERRA", 0, 270, 90, "billete", .01, (u - 1.6) / .3)
            tique(cr, 330, 1010, 1.05, "susto" if k > .4 else "feliz", (.8, -.3), t, md=(170, -520), mi=(-180, -420))
    else:
        with cam(cr, 1 - k, 1.0, 960, 760, .3):
            capa(cr, isla_elefante, 720, "ocaso"); fila(cr, ("jefe", "wild", "capi"), 700, 1240, 930, .4, t, ("duda", "susto"), ("normal",), 1, 2, -6); tique(cr, 960, 960, .44, "duda", (.9 * math.sin(t * 1.6), 0), t, md=(150, -440), mi=(-120, -250)); pinguino(cr, 1390, 960, .5, t, "duda", (-.6, 0))
        rot(cr, "0 BARCOS", u, .6, 960, 180, 110)

# =================== EL BOTE ===================
@esc_
def carpintero(cr, t, i, u, k):
    if i == 0:
        cr.rectangle(0, 0, W, H); plano(cr, (32, 126, 200))
        with en(cr, -130 - 40 * k, 350, 1.55 + .06 * k):
            mapa(cr); chincheta(cr, *ELEF, None, RUTA, 1, .8); puntos(cr, [ELEF, geo(311, 33), GEORGIA], (k - .15) * 2, w=11); chincheta(cr, *GEORGIA, None, (60, 190, 90), (k - .5) / .08, .8)
        if u > .4: rot(cr, "1.300 KM", u, .5, 1330, 200, 120)
        q = ease((k - .62) * 5)
        if q > 0:                            # el bote frente a dos coches
            y = lerp(1500, 900, q); caja(cr, 120, y - 190, 1680, 300, 20); vol(cr, PAPEL, 12, som=.1); botecito(cr, 500, y - 10, .82, 0, 1, nombre="6,9 m"); auto(cr, 1130, y + 70, .5, (90, 160, 210), 0); auto(cr, 1540, y + 70, .5, (240, 180, 60), 0)
    else:
        with cam(cr, k, 1.04, 960, 640, .07):
            capa(cr, isla_elefante, 720); f = int(clamp(k * 3.2, 0, 2.99)); botecito(cr, 1080, 830, 1.5, 0, 1, tapa=f >= 1, nombre="JAMES CAIRD"); [(caja(cr, q, 930, 40, 80, 6), vol(cr, MAD, 9)) for q in (760, 1360)]
            if f == 0: q = clamp(k * 5); caja(cr, 640, 640 - 200 * (1 - q), 880, 42, 8); vol(cr, (230, 170, 90), 9)
            a = -.9 + .8 * abs(math.sin(t * 6)); viva(cr, "carp", 380, 1000, 1.1, "enfado", (.7, .1), t, md=(190, -400 + 70 * math.sin(t * 6)), gd="puño", mi=(-130, -260))
            with en(cr, 380 + 215, 1000 - 440 + 77 * math.sin(t * 6), 1, a): linea(cr, [(0, 20), (0, -130)], 30); linea(cr, [(0, 20), (0, -130)], 17, MADERA); caja(cr, -50, -180, 100, 60, 8); vol(cr, METAL, 9)
            if f == 2:
                for j, (s, c) in enumerate((("ÓLEO", (70, 130, 220)), ("SANGRE", (200, 40, 50)))): q = rebote((k - .66 - j * .1) / .05) if k > .66 + j * .1 else 0; ((caja(cr, 1500 + j * 200, 1000 - 200 * q, 170, 200 * q, 14), vol(cr, c, 10), texto(cr, s, 1585 + j * 200, 1000 - 100 * q, 44, "billete", BLANCO, maxw=150)) if q > .1 else None)
                foca(cr, 1640, 780, .7, t, "susto")
            if (t * 6 / math.pi) % 1 < .3: polvo(cr, 680, 640, .4, .6)

@esc_
def seis(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 680, .06):
            capa(cr, isla_elefante, 640); fila(cr, ("wild", "poli", "m3", "m4", "m5", "m6", "m2"), 160, 1000, 850, .56, t, ("susto", "agotado", "feliz"), ("saluda", "alto"), 5, 12, 6); ola(cr, 830, t, "gris", 18); en_bote(cr, 1240 + 180 * ease(k), 930 + 14 * math.sin(t * 1.7), 1.12, .05 * math.sin(t * 1.5), t, True, "susto", ("jefe", "capi", "carp"), "normal", (-.8, -.1), md=(170, -540 + 30 * math.sin(t * 7))); ola(cr, 1000, t, "gris", 22, 3)
        rot(cr, "6 EN EL BOTE", u, .4, 1330, 160, 84); rot(cr, "22 EN LA ISLA", u, 2.3, 520, 200, 84)
    elif k < .62:
        with cam(cr, k, 1.08, 960, 620, .1, .03 * math.sin(t * 1.6)):
            capa(cr, f_mar, "noche"); ola(cr, 560, t, "noche", 34); en_bote(cr, 960, 860 + 24 * math.sin(t * 1.6), 1.45, .08 * math.sin(t * 1.4), t, True, "enfado", ("capi", "jefe", "m1"), "agotado", (.4, .6), md=(150, -330 + 90 * math.sin(t * 7)), gd="puño")
            y = 860 + 24 * math.sin(t * 1.6); [diente(cr, 520 + j * 126, y - 70 + 20 * math.sin(j), 90 + 40 * (j % 3), 44, 3.14 if False else 0) for j in range(8)]; [(elipse(cr, 900 + 90 * math.cos(j) * ((t * 2) % 1) * 2, y - 200 - 160 * ((t * 2) % 1) + j * 14, 14, 12), vol(cr, (220, 244, 255), 5)) for j in range(6)]; ola(cr, 980, t, "noche", 32, 3); nieva(cr, t, 40, v=1.4, viento=400)
    else:
        with cam(cr, (k - .62) * 2.6, 1.04, 1000, 560, .12, .02 * math.sin(t * 2)):
            capa(cr, f_mar, "noche"); ola(cr, 700, t, "noche", 24); tique(cr, 520, 1080, 1.15, "agotado", (.8, 0), t, md=(230, -390), gd="agarra", sombra_=False)
            with en(cr, 1130, 760, 1.1, .05 * math.sin(t * 2)): poli(cr, [(-130, -400), (130, -400), (104, 0), (-104, 0)]); vol(cr, (226, 246, 255), 12, som=.12); poli(cr, [(-114, -230 + 8 * math.sin(t * 5)), (114, -230 - 8 * math.sin(t * 5)), (100, -10), (-100, -10)]); vol(cr, (90, 190, 240), 8); linea(cr, [(-104, -360), (-88, -60)], 14, BLANCO, .8)
            ola(cr, 990, t, "noche", 22, 3)
        rot(cr, "1 VASO AL DÍA", 1, .2, 900, 170, 96)

@esc_
def ola_(cr, t, i, u, k):
    def cresta(y): p = [(x, y + 50 * math.sin(x / 300 + t) + 24 * math.sin(x / 90 - t * 2)) for x in range(-160, 2100, 50)]; return p
    if i == 0 or (i == 1 and k < .3):
        q = k if i == 0 else 1
        with cam(cr, q, 1.05, 960, 520, .08, .02 * math.sin(t * 1.7)):
            capa(cr, f_mar, "noche"); p = cresta(300 - 40 * q); linea(cr, p, 44, (170, 200, 250), .85); linea(cr, p, 20, BLANCO, .9); ola(cr, 640, t, "noche", 26); en_bote(cr, 960, 880 + 20 * math.sin(t * 1.6), 1.2, .06 * math.sin(t * 1.4), t, True, "feliz" if i == 0 else "duda", ("jefe", "capi", "m1"), "feliz" if i == 0 else "duda", (0, -.8), md=(130, -520)); ola(cr, 980, t, "noche", 28, 3)
        if i == 0: bocadillo(cr, "¡SE DESPEJA!", 560, 330, 74, (u - 2.0) / .3, (140, 150))
    elif i == 1:
        with cam(cr, k, 1.06, 960, 560, .1, .02 * math.sin(t * 9)):
            capa(cr, f_mar, "noche"); q = ease((k - .3) * 1.7); olon(cr, t, lerp(500, 60, q)); en_bote(cr, 640, 900, .85, -.22, t, True, "panico", ("jefe", "capi", "m1"), "panico", (.7, -.9), mi=(-180, -500), md=(180, -500)); ola(cr, 980, t, "noche", 34, 3)
        gotas(cr, 640, 420, t, 4, 1.2)
    else:
        a = k < .55
        if a:
            q = k / .55
            with cam(cr, q, 1.06, 960, 560, .1, .03 * math.sin(t * 11)):
                capa(cr, f_mar, "noche"); olon(cr, t, 40); en_bote(cr, 560 + 700 * ease(q), 760 - 190 * math.sin(q * math.pi), 1.05, -.5 + 1.0 * q, t, True, "panico", ("jefe", "capi", "carp"), "panico", (.4, -.4), mi=(-190, -540), md=(190, -540)); [salpica_(cr, 260 + j * 290, 900, (u * .9 + j * .27) % 1) for j in range(6)]; ola(cr, 900, t, "noche", 60, 2, 600, 3)
        else:
            q = (k - .55) / .45
            with cam(cr, q, 1.06, 960, 600, .08, .03 * math.sin(t * 2)):
                capa(cr, f_mar, "noche"); ola(cr, 600, t, "noche", 30); en_bote(cr, 960, 900 + 20 * math.sin(t * 2), 1.45, .06 * math.sin(t * 1.8), t, True, "enfado", ("jefe", "capi", "carp"), "enfado", (.3, .4), mi=(-120, -330), md=(170, -420 - 90 * math.sin(t * 8)), gd="agarra")
                for j in range(3): f = (t * 1.6 + j * .33) % 1; x = 700 + j * 260; [(elipse(cr, x - 260 * f + a_ * 22, 560 - 420 * f * (1 - f) * 2 + a_ * 12, 20, 18), vol(cr, (150, 214, 255), 5)) for a_ in range(1)]; gotas(cr, x - 260 * f, 540 - 840 * f * (1 - f), t, 3, .9)
                ola(cr, 1020, t, "noche", 28, 3)
        if a: rot(cr, "¡AGARRAOS!", u, .1, 960, 130, 104, .03)
sc_ola = sc_ola_
def salpica_(cr, x, y, k):
    """Chorro de espuma que sube y cae."""
    if 0 < k < 1: [(elipse(cr, x + d * k, y - h * math.sin(k * math.pi), q, q), vol(cr, (224, 242, 255), 6)) for d, h, q in ((-120, 170, 26), (110, 190, 24), (-60, 260, 32), (56, 280, 28), (0, 340, 38), (-20, 200, 44), (24, 130, 48))]
def olon(cr, t, y):
    """La ola gigante, con garras de espuma."""
    P = [(-200, 1300), (-200, y + 420), (300, y + 330), (800, y + 200), (1200, y + 60), (1500, y), (1330, y + 90), (1240, y + 210), (1300, y + 360), (1560, y + 480), (2200, y + 520), (2200, 1300)]; P = [(a, b + 14 * math.sin(t * 3 + a)) for a, b in P]
    suave(cr, P); vol(cr, (30, 80, 170), 14, d=.06); [linea(cr, [(200 + j * 150, y + 420 - j * 50), (640 + j * 130, y + 300 - j * 44), (1080 + j * 90, y + 190 - j * 30)], 11, (110, 180, 240), .7, curva=True) for j in range(4)]
    for j in range(13): f = j / 12; a, b = lerp(560, 1500, f), lerp(y + 270, y + 4, f ** 1.2) + 14 * math.sin(t * 5 + j); q = 34 + 30 * f; elipse(cr, a, b, q, q * .9); vol(cr, (232, 246, 255), 7)
    for j in range(5): a = 1.0 + j * .42; diente(cr, 1420 - 40 * j, y + 40 + 46 * j, 110, 34, 2.4 + .1 * math.sin(t * 5 + j), (232, 246, 255))

@esc_
def llegada(cr, t, i, u, k):
    if k < .5:
        with cam(cr, k * 2, 1.03, 960, 660, .08):
            capa(cr, montes_georgia, 640, "gris"); ola(cr, 760, t, "gris", 16); q = ease(k * 2.4); en_bote(cr, 500 + 420 * q, 900 - 10 * q, 1.0, .06 * math.sin(t * 2) * (1 - q) - .05 * q, t, True, "agotado" if q < .8 else "feliz", ("jefe", "capi", "carp"), "agotado"); suave(cr, [(880, 1100), (1000, 930), (1400, 880), (2100, 850), (2100, 1300), (880, 1300)]); vol(cr, (150, 140, 176), 10); ola(cr, 1010, t, "gris", 12, 2, a=.9) if q < .7 else None
        cal(cr, "10", "MAYO", "1916", 270, 230, .85, -.04, (u - .2) / .3)
    else:
        with cam(cr, k * 2 - 1, 1.02, 960, 640, .06):
            capa(cr, montes_georgia, 700, "dia"); tique(cr, 260, 1000, .8, "susto", (.8, -.4), t, md=(170, -500), gd="señala", ad=-.5)
            with en(cr, 1640, 900, .8): caja(cr, -150, -200, 300, 200, 6); vol(cr, (220, 80, 60), 10); poli(cr, [(-176, -196), (0, -310), (176, -196)]); vol(cr, BLANCO, 9); caja(cr, -30, -110, 70, 110, 6); vol(cr, (255, 226, 130), 7); humo(cr, 90, -310, t, 5, .7)
        rot(cr, "EL LADO EQUIVOCADO", 1, .3, 600, 160, 80); flecha(cr, 420, 640, 1440, 700, -.32, 56, k=(k - .62) / .2)

# =================== 8 DE MAYO ===================
def reloj_(cr, x, y, e, a, k=1.0):
    with en(cr, x, y, e * rebote(k)): elipse(cr, 0, 0, 190, 190); vol(cr, AMARILLO, 13); elipse(cr, 0, 0, 158, 158); vol(cr, BLANCO, 9, brillo=False); [linea(cr, [(128 * math.cos(j * TAU / 12), 128 * math.sin(j * TAU / 12)), (146 * math.cos(j * TAU / 12), 146 * math.sin(j * TAU / 12))], 10) for j in range(12)]; [linea(cr, [(0, 0), (l * math.sin(b), -l * math.cos(b))], w) for l, b, w in ((76, a / 12, 20), (118, a, 14))]; elipse(cr, 0, 0, 16, 16); plano(cr, RUTA)
@esc_
def ocho(cr, t, i, u, k):
    q = ease((k - .16) * 2.6); z = ease((k - .62) * 3.4)
    with camara(cr, 1.04 + .9 * z, lerp(960, ROSS[0], z), lerp(560, ROSS[1] - 40, z)): mapa(cr); chincheta(cr, *GEORGIA, None, RUTA, 1, .8); chincheta(cr, *ROSS, None, RUTA2, (k - .5) / .08, 1.0)
    if z < 1: reloj_(cr, 330, 640 + 700 * z, 1.05, -q * TAU * 4 + .5, u / .3)
    d = 10 if q < .3 else 9 if q < .75 else 8
    cal(cr, str(d), "MAYO", "1916", 1560 if z < .5 else 330, 640 if z < .5 else 300, 1.15, .03 * math.sin(t * 20) * (0 < q < 1), u / .3, RUTA if d > 8 else RUTA2)

@esc_
def capellan(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 640, .08):
            capa(cr, barrera, 640, "ocaso", dx=60 - 120 * k); X = 900 + 120 * k
            if k < .62: trineo(cr, X - 380, 950, 1.1, None, t, 1); [per(cr, g, X + 120 + j * 210, 970, .86, "agotado", ("tira", "tira2")[int(t * 2.4 + j) % 2], 4) for j, g in enumerate(("joy", "wild2", "hay"))]
            else: capa(cr, barrera, 640, "noche"); linea(cr, [(960, 940), (960, 690)], 30); linea(cr, [(960, 940), (960, 690)], 17, MADERA); linea(cr, [(880, 760), (1040, 760)], 30); linea(cr, [(880, 760), (1040, 760)], 17, MADERA); suave(cr, [(760, 960), (830, 900), (960, 880), (1090, 900), (1160, 960)]); vol(cr, (226, 236, 255), 10); per(cr, "joy", 560, 990, .86, "triste" if False else "agotado", "abraza", 4); per(cr, "wild2", 1360, 990, .86, "agotado", "abraza", -4)
            ventisca(cr, t, .35)
        if k < .62: rot(cr, "198 DÍAS", u, 1.6, 430, 170, 116)
    else:
        with cam(cr, k, 1.05, 960, 680, .1):
            capa(cr, barrera, 600, "noche", dx=70 - 140 * k); X = 620 + 60 * k; trineo(cr, X, 960, 1.5, "enfermo", t, 1, .01 * math.sin(t * 5)); linea(cr, [(X + 400, 860), (X + 640, 780), (X + 960, 770)], 9)
            [per(cr, g, X + 640 + j * 260, 980, .95, "agotado", ("tira", "tira2")[int(t * 2.2 + j) % 2], 3) for j, g in enumerate(("joy", "wild2"))]; nieva(cr, t, 50, 6, 1, 200)

def pisadas_(cr, x0, y0, x1, y1, n, k=1.0):
    for j in range(int(n * clamp(k))): f = j / n; x, y = lerp(x0, x1, f), lerp(y0, y1, f); e = lerp(1, .35, f); elipse(cr, x + (18 if j % 2 else -18) * e, y, 20 * e, 11 * e); plano(cr, (120, 136, 200), 4 * e)
@esc_
def huellas_(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 640, .08):
            capa(cr, cabana_polar, 840); estufa(cr, 1650, 980, .85, t); viva(cr, "mack", 620, 1000, 1.05, "enfado", (.7, 0), t, md=(200, -430 + 10 * math.sin(t * 5)), gd="señala"); per(cr, "hay", 330, 1010, .94, "normal", "jarra", 5); per(cr, "joy", 1060, 1010, .95, "duda", "para" if k > .4 else "normal", -6); per(cr, "wild2", 1370, 1010, .94, "susto", "para" if k > .5 else "normal", -6)
        if k > .55: bocadillo(cr, "NOS VAMOS HOY", 760, 200, 74, (k - .55) / .05, (-60, 130))
    elif i == 1:
        with cam(cr, k, 1.03, 960, 620, .1):
            capa(cr, barrera, 520, "ocaso" if k < .6 else "noche"); poli(cr, [(-200, 700), (2200, 660), (2200, 1300), (-200, 1300)]); vol(cr, (150, 190, 240), 9, som=0, brillo=False); grietas(cr, 1100, 860, 460, 12, 5, .7)
            q = ease(k * 1.1); e = lerp(.86, .3, q); X, Y = lerp(560, 1180, q), lerp(1000, 720, q); [per(cr, g, X + d * e, Y + a * e, e, "normal", ("corre", "corre2")[int(t * 3 + a) % 2], 6) for g, d, a in (("mack", 130, 0), ("hay", -130, 10))]
            if k < .55: per(cr, "joy", 200, 1010, .84, "susto", "alto" if int(t * 3) % 2 else "saluda", 8)
            if k > .55: ventisca(cr, t, min(1.5, (k - .55) * 5))
        if k < .5: rot(cr, "13:00", u, 2.4, 960, 160, 120)
    else:
        if k < .55:
            with cam(cr, k * 1.8, 1.05, 960, 700, .12): capa(cr, barrera, 520, "dia"); pisadas_(cr, 700, 1010, 1080, 560, 26); per(cr, "joy", 480, 1010, .95, "susto", "señala", 7); per(cr, "wild2", 1380, 1010, .92, "duda", "normal", -5)
            rot(cr, "3 KM", u, 1.8, 330, 180, 120)
        else:
            q = (k - .55) / .45
            with cam(cr, q, 1.0, 960, 620, .16): capa(cr, barrera, 380, "ocaso"); poli(cr, [(-200, 640), (300, 600), (760, 660), (1200, 610), (2200, 650), (2200, 1300), (-200, 1300)]); vol(cr, (226, 238, 255), 11); cr.rectangle(-W, 380, 3 * W, 1); poli(cr, [(-200, 400), (2200, 400), (2200, 646), (1200, 606), (760, 656), (300, 596), (-200, 636)]); vol(cr, (24, 56, 130), 9, som=0, brillo=False); [linea(cr, [(x + 20 * math.sin(t + x), y), (x + 90 + 20 * math.sin(t + x), y)], 7, (120, 180, 240), .7) for x, y in ((300, 470), (700, 540), (1100, 450), (1500, 560), (960, 500))]; pisadas_(cr, 960, 1080, 960, 680, 14)
sc_huellas = sc_huellas_

@esc_
def tres(cr, t, i, u, k):                       # tres retratos sobre el hielo; sin chistes
    with cam(cr, k, 1.0, 960, 560, .06):
        capa(cr, barrera, 760, "noche")
        for j, (g, n, c) in enumerate((("cap", "SPENCER-SMITH", (200, 210, 240)), ("mack", "MACKINTOSH", (255, 214, 140)), ("hay", "HAYWARD", (170, 220, 200)))):
            q = ease((u - .15 - j * .35) * 2.4)
            if q > 0:
                with en(cr, 430 + j * 530, 550 + 60 * (1 - q), q, (-.02, .012, -.01)[j]): caja(cr, -220, -290, 440, 560, 12); vol(cr, MADERA, 12); cr.save(); caja(cr, -180, -250, 360, 400, 8); vol(cr, c, 8); caja(cr, -174, -244, 348, 388, 6); cr.clip(); cr.translate(0, 10); cabeza_(cr, g, "normal", t); cr.restore(); caja(cr, -190, 172, 380, 76, 8); vol(cr, AMARILLO, 7); texto(cr, n, 0, 210, 50, "billete", INK, borde=0, fondo=0, maxw=350)
        nieva(cr, t, 40, 9, .6)
    if k > .45: rot(cr, "2 DÍAS ANTES", 1, .2, 960, 120, 76)

# =================== 36 HORAS ===================
@esc_
def montes_(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 640, .08):
            capa(cr, montes_georgia, 640, "dia", dx=40 - 80 * k); poli(cr, [(-200, 1010), (500, 930), (1200, 780), (2200, 560), (2200, 1300), (-200, 1300)]); vol(cr, (232, 242, 255), 11)
            P = [(330 + 60 * k + j * 370, 975 - j * 62 - 14 * k - j * j * 7) for j in range(4)]; linea(cr, [(a, b - 230) for a, b in P], 12, INK, curva=True); linea(cr, [(a, b - 230) for a, b in P], 6, PAPEL, curva=True)
            for j, g in enumerate((None, "capi", "m2", "jefe")):
                a, b = P[j]; b -= 8 * abs(math.sin(t * 4 + j))
                if g: per(cr, g, a, b, .78, "agotado" if g != "jefe" else "enfado", ("corre", "corre2")[int(t * 3 + j) % 2], 6)
                else: tique(cr, a, b, .78, "susto", (.6, -.5), t, mi=(-120, -260), md=(120, -260), **{k_: v for k_, v in paso(t * 5).items() if k_ in ("pi", "pd")})
        if k > .55:
            with en(cr, 420, 170, .72 * rebote((k - .55) / .06), .04 * math.sin(t * 3)): caja(cr, -250, -170, 500, 330, 24); vol(cr, PAPEL, 12); suave(cr, [(-150, 60), (-150, -100), (-60, -110), (-40, -20), (120, 0), (170, 60)]); vol(cr, (110, 70, 60), 10); caja(cr, -160, 56, 340, 26, 8); vol(cr, (60, 44, 60), 8); [(poli(cr, [(-130 + j * 70, 84), (-110 + j * 70, 84), (-120 + j * 70, 130)]), vol(cr, METAL, 6)) for j in range(5)]
    elif k < .45:
        with cam(cr, k * 2, 1.05, 960, 560, .08):
            capa(cr, montes_georgia, 760, "noche"); fila(cr, ("capi", "jefe", "m2"), 760, 1560, 1000, .95, t, ("agotado", "duda", "dolor"), ("abraza",), 9, 3); tique(cr, 380, 1000, .98, "susto", (.4 * math.sin(t * 3), .9), t + .02 * math.sin(t * 40), mi=(60, -330), md=(-50, -300)); nieva(cr, t, 60, 2, 1, 300)
    else:
        q = (k - .45) / .55
        with cam(cr, q, 1.05, 960, 600, .1, .012 * math.sin(t * 22)):
            capa(cr, montes_georgia, 520, "noche", dx=200 - 420 * q); poli(cr, [(-300, 200), (2300, 1160), (2300, 1500), (-300, 1500)]); vol(cr, (170, 190, 244), 12)
            [linea(cr, [((x * 230 - t * 2600) % 2600 - 300, 0) for _ in (0,)] * 2, 1) for x in ()]
            for j in range(16): a = (j * 173 - t * 2400) % 2700 - 350; b = 200 + (a + 300) * .369 + 60 + (j * 67) % 420; linea(cr, [(a, b), (a + 170, b + 63)], 8, BLANCO, .8)
            for j, g in enumerate(("m2", "capi", None, "jefe")):
                a = 560 + j * 210 + 24 * math.sin(t * 3); b = 200 + (a + 300) * .369 + 12 - 10 * abs(math.sin(t * 17 + j))
                if g: per(cr, g, a, b, .8, "panico" if j else "feliz", "sienta", 6, .36, 1, False)
                else: tique(cr, a, b, .8, "panico", (.8, .3), t, r=.0, sombra_=False, **{**POSES["sienta"], "mi": (-170, -470), "md": (180, -470)}) if False else (cr.save(), cr.translate(a, b), cr.rotate(.36), tique(cr, 0, 0, .8, "panico", (.8, .3), t, sombra_=False, cad=(-40, -70), pi=(110, -10), pd=(150, 0), mi=(-170, -430), md=(180, -430)), cr.restore())
            for j in range(8): f = (t * 2.2 + j / 8) % 1; a = 520 - 320 * f; b = 200 + (a + 300) * .369; elipse(cr, a, b - 120 * f, 22 + 50 * f, 20 + 40 * f); vol(cr, BLANCO, 6, a=1) if False else plano(cr, BLANCO, 5, 1 - f)
sc_montes = sc_montes_

@esc_
def sueno(cr, t, i, u, k):
    with cam(cr, k, 1.05, 960, 640, .1):
        capa(cr, montes_georgia, 640, "noche"); a = k > .5; d = "agotado"
        with en(cr, 520, 990, 1.0, -.1 if not a else 0): per(cr, "capi", 0, 0, 1, "susto" if a else "feliz", "sienta", 4)
        with en(cr, 880, 1000, 1.0, .14 if not a else 0): per(cr, "m2", 0, 0, 1, "susto" if a else "feliz", "sienta", 2)
        viva(cr, "jefe", 1400, 1000, 1.05, "picaro" if a else d, (-.7, .2), t, mi=(-190, -420) if a else (-110, -240), gi="señala" if a else "normal", ai=TAU / 2, md=(120, -240)); 
        if not a: [texto(cr, "Z", 560 + j * 70 + 300 * (j % 2), 500 - j * 60 - 30 * ((t + j) % 1), 70 + j * 14, "billete", BLANCO) for j in range(4)]
        nieva(cr, t, 40)
    if a: bocadillo(cr, "¡MEDIA HORA!", 1280, 210, 92, (k - .62) / .05, (60, 150))
    else: rot(cr, "5 MINUTOS", u, 1.8, 480, 160, 100)

@esc_
def sirena(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 1200, 620, .12):
            if k < .45: capa(cr, montes_georgia, 700, "ocaso"); per(cr, "capi", 1180, 1000, .95, "susto", "normal", 8); per(cr, "jefe", 1530, 1000, .98, "feliz", "saluda", 8); tique(cr, 720, 1000, 1.0, "feliz", (.9, -.2), t, md=(170, -470), mi=(-110, -240)); [(cr.new_path(), cr.arc(1980, 420, 130 + 120 * ((t * 1.2 + j / 4) % 1) + j * 0, math.pi * .75, math.pi * 1.25), col(cr, AMARILLO, 1 - (t * 1.2 + j / 4) % 1), cr.set_line_width(16), cr.stroke()) for j in range(4)]; reloj_(cr, 330, 330, .85, 0 + TAU * 7, u / .3)
            else: capa(cr, factoria, 760); humo(cr, 1240, 250, t, 7, 1.6, (240, 246, 255)); fila(cr, ("m5", "m3", "nor", "m1"), 500 + 60 * k, 1500 + 60 * k, 1000, .72, t, ("agotado", "normal"), ("normal",), 5, 10, 6)
        if k > .45: rot(cr, "¡TUUUUU!", 1, .2, 700 + 8 * math.sin(t * 30), 180, 130, .03)
    else:
        with cam(cr, k, 1.05, 960, 640, .08):
            capa(cr, factoria, 760); q = ease((k - .4) * 2.2); tique(cr, 420, 1000, .95, "agotado" if k < .4 else "duda", (.8, .2), t, md=(170, -480), mi=(-110, -240)); per(cr, "jefe", 180, 1000, .9, "agotado", "normal", 5); suave(cr, [(120, 330), (180, 300), (250, 330)]) if False else None
            for j, g in enumerate(("nino", "nino2")): X = 1120 + j * 230 + 760 * q; per(cr, g, X, 1000 - (40 * abs(math.sin(t * 12 + j)) if q > 0 else 0), .62, "panico" if k > .28 else "normal", ("corre", "corre2")[int(t * 7 + j) % 2] if q > 0 else "para" if k > .28 else "normal", -7 if q == 0 else 6)
            if 0 < q < 1: [polvo(cr, 1150 + 700 * q - j * 90, 980, (t * 2 + j * .3) % 1, .6) for j in range(3)]
        if k > .28: bocadillo(cr, "¡AAAH!", 1240, 330, 110, (k - .28) / .06, (-40, 130)) if k < .75 else None

@esc_
def puerta_(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.05, 960, 620, .08):
            capa(cr, factoria, 760, blur=6); caja(cr, 1080, 160, 640, 860, 10); vol(cr, (190, 80, 70), 12); [linea(cr, [(1080, 160 + j * 86), (1720, 160 + j * 86)], 5, (140, 50, 50)) for j in range(1, 10)]; a = ease((k - .4) * 5); caja(cr, 1210, 330, 380, 690, 8); vol(cr, (255, 214, 120), 11); halo(cr, 1400, 660, 460, (255, 220, 130), .5 * a)
            if a > .3: per(cr, "nor", 1410, 1015, .92, "susto", "normal", -6)
            w = 380 * (1 - .8 * a); caja(cr, 1210, 330, w, 690, 8); vol(cr, (110, 160, 120), 11); elipse(cr, 1210 + w * .85, 690, 15, 15); vol(cr, AMARILLO, 6)
            viva(cr, "jefe", 800, 1010, 1.05, "agotado", (.8, 0), t, md=(200, -430 + (30 * math.sin(t * 16) if k < .4 else 0)), gd="puño"); per(cr, "capi", 520, 1015, .94, "agotado", "abraza", 6); tique(cr, 250, 1015, .88, "agotado", (.8, 0), t)
        if k < .4: rot(cr, "36 HORAS", u, .2, 440, 170, 110)
        else: bocadillo(cr, "¿CUÁNDO ACABÓ LA GUERRA?", 640, 190, 62, (k - .55) / .05, (120, 160))
    else:
        with cam(cr, k, 1.12, 960, 520, .14):
            capa(cr, factoria, 760, blur=9); cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (40, 40, 100), 0, .3 * ease(k * 2)); viva(cr, "nor", 1330, 1130, 1.35, "agotado", (-.7, .3), t, mi=(-110, -230), md=(110, -230)); viva(cr, "jefe", 560, 1130, 1.3, "susto" if k > .3 else "normal", (.7, 0), t)
        if k > .2: rot(cr, "MILLONES", 1, .2, 960, 120, 110)
sc_puerta = sc_puerta_

# =================== LOS VEINTIDÓS ===================
@esc_
def cabana(cr, t, i, u, k):
    if i == 0 and k < .45:
        with cam(cr, k * 2, 1.04, 960, 720, .1):
            capa(cr, isla_elefante, 700, "gris")
            for x, c in ((700, (240, 236, 226)), (1230, (90, 160, 200))): caja(cr, x - 230, 830, 460, 90, 10); vol(cr, (150, 140, 170), 9); [elipse(cr, x - 200 + j * 57, 875, 26, 30) or vol(cr, (170, 160, 190), 6) for j in range(8)]; botecito(cr, x, 800, .86, math.pi, 1, c)
            humo(cr, 960, 680, t, 6, 1.0, (120, 110, 130)); [pinguino(cr, x, 1000, .6, t + x, "duda", (.6, -.3)) for x in (320, 1620)]; per(cr, "m5", 1500, 950, .56, "agotado", "abraza", -5); nieva(cr, t, 50, 4, 1, 400)
        rot(cr, "22 HOMBRES", u, .6, 480, 170, 100)
    elif i == 0:
        with cam(cr, k, 1.03, 960, 640, .1):
            capa(cr, bajo_botes, 860); fila(cr, ("m1", "m4", "m6", "wild"), 260, 1080, 1010, .74, t, ("agotado", "normal"), ("sienta",), 2, 3); q = max(0, math.sin(t * 2.2)); tique(cr, 1450, 1010, .86 + .06 * q, "dolor" if q > .8 else "agotado", (0, -.8), t, cad=(-20, -90 - 60 * q), pi=(-70, 0), pd=(80, 0), md=(120, -430), mi=(-120, -260)); estrellas(cr, 1450, 470, t) if q > .8 and "estrellas" in globals() else None
    elif i == 1:
        with cam(cr, k, 1.08, 960, 680, .1):
            capa(cr, bajo_botes, 860); caja(cr, 520, 830, 860, 70, 12); vol(cr, MAD, 10); [(caja(cr, x, 896, 60, 120, 6), vol(cr, osc(MAD, .2), 8)) for x in (570, 1270)]
            with en(cr, 720, 770, .86, -.25): cabeza_(cr, "poli", "feliz" if k > .7 else "dolor", t)
            suave(cr, [(800, 836), (820, 730), (1000, 710), (1240, 740), (1310, 700), (1370, 720), (1366, 836)]); vol(cr, (200, 80, 90), 10); linea(cr, [(900, 790), (1200, 790)], 9, (240, 200, 150)); per(cr, "m4", 1560, 1010, .84, "duda", "señala", -8, 0, -1); per(cr, "mack2", 380, 1010, .84, "susto", "normal", 8); tique(cr, 1080, 700, .0001, "susto") if False else None
            [(linea(cr, [(1440 - 20, 470), (1440 - 20, 560)], 5)) for _ in ()]
        rot(cr, "SALE ADELANTE", u, 3.4, 960, 170, 92)
    else:
        with cam(cr, k, 1.04, 960, 640, .08):
            capa(cr, bajo_botes, 860); viva(cr, "wild", 960, 1010, 1.02, "feliz", (.5 * math.sin(t * 2), 0), t, md=(180, -480 + 24 * math.sin(t * 6)), mi=(-150, -430)); [(per(cr, g, x, 1010, .72, "agotado" if k < .5 else "feliz", "sienta" if k < .5 else "carga", 6 if x < 960 else -6), (caja(cr, x - 74, 1010 - 336, 148, 116, 30), vol(cr, c, 9)) if k >= .5 else None) for g, x, c in (("m1", 260, (90, 150, 190)), ("m6", 540, (200, 90, 70)), ("m3", 1370, (110, 170, 110)), ("poli", 1650, (230, 170, 80)))]
        n = int(clamp(k) * 105) + 1; cal(cr, str(n), "DÍA", "1916", 1560, 230, .72, .03, 1)
GENTE["mack2"] = dict(ropa=(110, 150, 190), pelo=(90, 60, 50), gafas=True, peinado="corto")                 # los médicos

@esc_
def intentos(cr, t, i, u, k):
    j = 0 if k < .45 else 1 if k < .72 else 2; q = (k - (0, .45, .72)[j]) / (.45, .27, .28)[j]; c = ((200, 80, 70), (90, 160, 120), (240, 180, 70))[j]
    with cam(cr, q, 1.03, 960, 660, .08, .008 * math.sin(t * 20) * (q > .5)):
        capa(cr, f_mar, "gris"); ola(cr, 640, t, "polar", 14); X = 520 + 420 * ease(q * 2) - 60 * ease((q - .5) * 2.4); barco(cr, X, 800 + 10 * math.sin(t * 2), .74, .03 * math.sin(t * 1.5) - (.08 if q > .5 else 0), 1, False, c, band=False); cara_barco(cr, X, 800 + 10 * math.sin(t * 2), .74, 0, "panico" if q > .45 else "enfado", t, (.7, 0)); humo(cr, X - 110, 520, t, 5, .9, (110, 100, 120))
        ola(cr, 890, t, "polar", 14, 2); [diente(cr, 1420 + a * 105, 1000 + 10 * math.sin(t * 4 + a), 330 + 90 * (a % 2), 90, -.12 + .05 * a) for a in range(6)]
        if q > .5:
            with en(cr, 1640, 640, 1): ojos(cr, 0, 0, 44, "enfado", (-.8, .2), t, (196, 232, 255)); boca(cr, 0, 90, 40, "enfado", t)
            equis(cr, X + 60, 420, 2.4, RUTA, (q - .5) / .12)
    rot(cr, f"INTENTO {j + 1}", 1, .2, 420, 160, 104)

@esc_
def yelcho(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 640, .08):
            if k < .6:
                capa(cr, isla_elefante, 700, "gris"); fuego(cr, 960, 960, 180, 120 + 14 * math.sin(t * 9), t, 1); caja(cr, 850, 740, 220, 140, 26); vol(cr, (84, 76, 112), 11); [linea(cr, [(880 + j * 40, 744), (900 + j * 36, 690 - 14 * (j % 2))], 22) or linea(cr, [(880 + j * 40, 744), (900 + j * 36, 690 - 14 * (j % 2))], 12, (250, 240, 220)) for j in range(4)]; humo(cr, 960, 660, t, 4, .7, (230, 230, 240)); fila(cr, ("m1", "wild"), 330, 640, 1000, .86, t, ("asco", "agotado"), ("jarra",), 2, 3, 6); fila(cr, ("poli", "m5"), 1300, 1610, 1000, .86, t, ("agotado", "asco"), ("jarra",), 2, 3, -6)
            else: capa(cr, isla_elefante, 700, "dia"); fila(cr, ("m1", "wild", "poli", "m5", "m3"), 260, 1660, 1000, .92, t, ("feliz",), ("alto", "saluda"), 7, 50)
        if k < .6: cal(cr, "30", "AGOSTO", "1916", 270, 230, .85, -.04, (u - .2) / .3)
        else: rot(cr, "¡BARCO!", 1, .2, 960, 200, 170, .03)
    elif i == 1:
        with cam(cr, k, 1.03, 960, 640, .08):
            if k < .5: capa(cr, f_mar, "gris"); ola(cr, 620, t, "polar", 14); vapor_(cr, 860 + 120 * k, 790 + 10 * math.sin(t * 2), .92, t); ola(cr, 900, t, "polar", 16, 2)
            else: capa(cr, isla_elefante, 660, "dia"); fila(cr, ("m1", "poli", "wild", "m5", "m3"), 150, 850, 860, .56, t, ("feliz",), ("alto", "saluda"), 7, 22, 6); ola(cr, 850, t, "polar", 14); en_bote(cr, 1360 - 60 * k, 930 + 10 * math.sin(t * 2), 1.0, .04 * math.sin(t * 2), t, False, "feliz", ("jefe", "capi", "chi"), "susto" if k < .75 else "feliz", (-.8, 0), nombre="YELCHO", md=(170, -500 + 30 * math.sin(t * 8))); ola(cr, 1010, t, "polar", 16, 2)
        if k < .5: rot(cr, "YELCHO", u, .4, 420, 170, 116)
        elif k < .76: bocadillo(cr, "¿ESTÁIS TODOS BIEN?", 1260, 240, 66, (k - .54) / .05, (-20, 150))
        else: bocadillo(cr, "¡TODOS A SALVO!", 600, 220, 84, (k - .77) / .04, (-60, 140))
    else:
        with cam(cr, k, 1.02, 960, 600, .06):
            capa(cr, isla_elefante, 560, "dia")
            Q = MAR + ("poli", "carp", "wild", "capi", "m3", "m1", "jefe", "m2"); fila(cr, Q, 120, 1800, 780, .5, t, ("feliz",), ("alto", "saluda"), 6, 26); fila(cr, Q[::-1][:13], 190, 1730, 960, .58, t + 1, ("feliz",), ("saluda", "alto"), 6, 28)
        rot(cr, "28 DE 28", u, .1, 960, 200, 180)
def vapor_(cr, x, y, e, t):
    """El Yelcho: escampavía de una chimenea."""
    with en(cr, x, y, e, .02 * math.sin(t * 1.5)):
        [tubo(cr, [(q, -120), (q, -h / 2 - 120), (q, -h - 120)], 18, (214, 160, 90), 6) for q, h in ((-300, 330), (300, 380))]; linea(cr, [(300, -500), (0, -300), (-300, -450)], 5); caja(cr, -150, -260, 300, 150, 12); vol(cr, (250, 244, 230), 10); [(elipse(cr, q, -190, 22, 22), vol(cr, (120, 200, 240), 6)) for q in (-90, 0, 90)]; caja(cr, -50, -430, 90, 180, 10); vol(cr, (250, 190, 60), 10); caja(cr, -58, -446, 106, 46, 8); vol(cr, INK, 7); humo(cr, -4, -450, t, 6, 1.1, (90, 84, 100))
        cr.move_to(-460, -150); cr.line_to(520, -170); cr.curve_to(480, -20, 430, 70, 340, 100); cr.line_to(-360, 100); cr.curve_to(-430, 60, -450, -40, -460, -150); cr.close_path(); vol(cr, (60, 80, 130), 12); linea(cr, [(-450, -100), (0, -84), (506, -116)], 12, BLANCO, curva=True); texto(cr, "YELCHO", 250, -20, 62, "billete", BLANCO)
        caja(cr, -466, -330, 9, 190, 3); plano(cr, INK); v = 8 * math.sin(t * 6); poli(cr, [(-462, -330), (-600, -330 + v), (-600, -280 + v), (-462, -280)]); vol(cr, BLANCO, 6); poli(cr, [(-462, -280), (-600, -280 + v), (-600, -230 + v), (-462, -230)]); vol(cr, (220, 40, 50), 6); caja(cr, -510, -328, 48, 48, 2); vol(cr, (30, 70, 170), 5); estrella_(cr, -486, -304, 15)
def estrella_(cr, x, y, r): poli(cr, [(x + (r if j % 2 == 0 else r * .42) * math.sin(j * TAU / 10), y - (r if j % 2 == 0 else r * .42) * math.cos(j * TAU / 10)) for j in range(10)]); plano(cr, BLANCO)

@esc_
def aurora_(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.03, 960, 640, .1):
            capa(cr, barrera, 640, "dia"); per(cr, "joy", 620, 1000, .96, "duda", "normal", 0, 0, -1); per(cr, "wild2", 960, 1000, .96, "agotado", "abraza", 0, 0, -1); per(cr, "m4", 1290, 1000, .92, "duda", "normal", 0, 0, -1); perro(cr, 300, 990, .8, t, "duda", ex=-1); letrero(cr, ["POLO"], 1640, 720, 260, 100, 60, .04); linea(cr, [(1640, 770), (1640, 990)], 26); linea(cr, [(1640, 770), (1640, 990)], 14, MADERA)
        cal(cr, "10", "ENERO", "1917", 270, 230, .85, -.04, (u - 1.2) / .3, RUTA2)
        if k > .6: bocadillo(cr, "¿Y SHACKLETON?", 1060, 230, 80, (k - .62) / .05, (-60, 150))
    else:
        with cam(cr, k, 1.03, 960, 640, .08):
            capa(cr, barrera, 520, "dia"); cr.rectangle(-W, 560, 3 * W, 250); vol(cr, (40, 110, 180), 8, som=0, brillo=False); barco(cr, 1320 - 140 * k, 690 + 8 * math.sin(t * 2), .66, .02 * math.sin(t * 2), -1, False, (40, 110, 170), band=False); per(cr, "jefe", 1290 - 140 * k, 630 + 8 * math.sin(t * 2), .34, "normal", "saluda", -6, 0, 1, False); cr.rectangle(-W, 800, 3 * W, H); vol(cr, (226, 238, 255), 9, som=0, brillo=False)
            for j, g in enumerate(("joy", "wild2", "m4", "m2", "m5", "m1", "m3", "cap", "mack", "hay")):
                f = ease((k - .45) * 5) if j > 6 else 0
                if f < 1: per(cr, g, 170 + j * 176, 1010, .58, "susto" if j < 7 else "normal", "normal", 4, 0, 1, f == 0)
                if f > 0: cr.save(); x = 170 + j * 176; linea(cr, [(x, 1000), (x, 1000 - 230 * f)], 24); linea(cr, [(x, 1000), (x, 1000 - 230 * f)], 13, MADERA); linea(cr, [(x - 60 * f, 1000 - 160 * f), (x + 60 * f, 1000 - 160 * f)], 24); linea(cr, [(x - 60 * f, 1000 - 160 * f), (x + 60 * f, 1000 - 160 * f)], 13, MADERA); cr.restore()
        rot(cr, "7 DE 10", u, 2.0, 480, 190, 140)
sc_aurora = sc_aurora_

# =================== LA CUENTA ENTERA ===================
@esc_
def balanza(cr, t, i, u, k):
    with cam(cr, k if i == 0 else 1 - .4 * k, 1.02, 960, 600, .05):
        capa(cr, banquisa, 700, "noche"); q = .0 if i == 0 else .2 * ease(k * 2); q += .015 * math.sin(t * 2)
        linea(cr, [(960, 960), (960, 330)], 52); linea(cr, [(960, 960), (960, 330)], 34, AMARILLO); caja(cr, 800, 940, 320, 50, 14); vol(cr, AMARILLO, 11); A, B = (960 - 520 * math.cos(q), 360 - 520 * math.sin(q)), (960 + 520 * math.cos(q), 360 + 520 * math.sin(q)); linea(cr, [A, B], 46); linea(cr, [A, B], 28, AMARILLO); elipse(cr, 960, 360, 44, 44); vol(cr, RUTA, 10)
        for (x, y), l in ((A, 0), (B, 1)):
            [linea(cr, [(x, y), (x + s * 210, y + 350)], 8) for s in (-1, 1)]
            if l == 0: barco(cr, x, y + 316, .3, .05 * math.sin(t * 2), 1, False, band=False)
            else: deposito_(cr, x, y + 354, .62, t, (u - .1) / .3 if i else 1)
            suave(cr, [(x - 250, y + 344), (x, y + 360), (x + 250, y + 344), (x + 170, y + 420), (x, y + 440), (x - 170, y + 420)]); vol(cr, METAL, 11)
    rot(cr, "0 DE 28", u if i == 0 else 1, (len("x") * 4.0) if i == 0 else .1, 440, 130, 110)
    if i == 1: rot(cr, "3 DE 10", u, 1.4, 1430, 130, 110)

@esc_
def juicio(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.04, 960, 600, .08):
            capa(cr, isla_elefante, 740, "ocaso"); caja(cr, 1090, 820, 420, 200, 10); vol(cr, (190, 180, 210), 11); viva(cr, "jefe", 1300, 824, .95, "normal", (0, -.3), t, mi=(-110, -230), md=(110, -230), sombra_=False); viva_t = "duda" if k > .45 else "normal"; tique(cr, 500, 1000, 1.08, viva_t, (.7, -.4), t, md=(140, -400) if k > .45 else (110, -230), mi=(-120, -240))
            with en(cr, 1300, 920, 1, 0): texto(cr, "0 MUERTOS", 0, 0, 72, "billete", INK, borde=0, fondo=0, maxw=370); (linea(cr, [(-180, 0), (-180 + 360 * ease((k - .5) * 4), -6)], 20, RUTA) if k > .5 else None)
    elif i == 1:
        with cam(cr, k, 1.02, 960, 560, .05):
            z = k > .3; capa(cr, isla_elefante, 740, "noche"); caja(cr, 180, 230, 1560, 640, 26); vol(cr, PAPEL, 13); linea(cr, [(960, 260), (960, 840)], 9, (200, 160, 110))
            fila(cr, ("jefe", "wild", "poli", "capi"), 340, 800, 790, .5, t, ("feliz",), ("normal", "saluda"), 3, 6); sello(cr, "28 VIVOS", 570, 360, 78, (60, 170, 90), (u - 1.0) / .3) if "sello" in globals() else rotulo(cr, "28 VIVOS", 570, 360, 78, "billete", -.04, (u - 1.0) / .3)
            if z:
                q = ease((k - .3) * 5); barco(cr, 1230, 560, .32 * q, .05, 1, False, band=False); linea(cr, [(1100, 540), (1150, 590), (1200, 545)], 11, RUTA) if q > .9 else None; rotulo(cr, "BARCO FLOJO", 1330, 330, 62, "billete", .02, (k - .34) / .05)
                if k > .6: deposito_(cr, 1360, 830, .36, t, (k - .6) / .06); rotulo(cr, "EL PLAN", 1580, 650, 62, "billete", -.03, (k - .62) / .05)
            tique(cr, 960, 1060, .52, "duda", (.8 * math.sin(t * 1.5), -.8), t)
    else:
        with cam(cr, k, 1.05, 900, 600, .08):
            capa(cr, camarote, 860); caja(cr, 640, 760, 1000, 60, 10); vol(cr, MAD, 11); caja(cr, 700, 815, 60, 220, 6); vol(cr, osc(MAD, .2), 9); caja(cr, 1520, 815, 60, 220, 6); vol(cr, osc(MAD, .2), 9)
            viva(cr, "jefe", 560, 1000, 1.05, "agotado", (.6, .5), t, md=(330 + 24 * math.sin(t * 9), -270), gd="agarra", mi=(-120, -230))
            with en(cr, 1060, 700, 1, -.03): poli(cr, [(-190, 56), (-150, -40), (210, -40), (190, 56)]); vol(cr, BLANCO, 9); [linea(cr, [(-130 + j * 5, -14 + j * 22), (-130 + 290 * clamp(k * 3 - j * .8), -14 + j * 22)], 7) for j in range(3)]
            for j, g in enumerate(("cap", "mack", "hay")):
                with en(cr, 1290 + j * 130, 700, .3): caja(cr, -170, -230, 340, 420, 12); vol(cr, MADERA, 24); caja(cr, -130, -190, 260, 330, 8); vol(cr, (200, 214, 240), 16); cr.save(); cr.translate(0, -10); cr.scale(.74, .74); cabeza_(cr, g, "normal", t); cr.restore()
            fuego(cr, 1500, 620, 0.1, .1, t, 1) if False else None; halo(cr, 1330, 640, 380, (255, 214, 120), .4)

def medalla_(cr, x, y, e, r=0.0):
    with en(cr, x, y, e, r): poli(cr, [(-60, -190), (60, -190), (44, -50), (-44, -50)]); vol(cr, BLANCO, 10); poli(cr, [(-60, -190), (-20, -190), (-14, -50), (-44, -50)]); vol(cr, (90, 160, 230), 7); poli(cr, [(-94, 30), (-50, -56), (50, -56), (94, 30), (50, 116), (-50, 116)]); vol(cr, METAL, 12); estrella_(cr, 0, 30, 50)
@esc_
def medalla(cr, t, i, u, k):
    if i == 0:
        with cam(cr, k, 1.05, 960, 620, .08):
            capa(cr, isla_elefante, 720, "gris"); botecito(cr, 960, 850, 1.05, 0, 1, tapa=True, nombre="JAMES CAIRD"); viva(cr, "carp", 420, 1000, 1.05, "agotado" if k > .5 else "normal", (.6, 0), t, mi=(-120, -230), md=(150, -260)); viva(cr, "jefe", 1560, 1000, 1.05, "enfado", (-.7, 0), t, mi=(-170, -430) if k > .45 else (-110, -230), md=(110, -230), gi="para" if False else "normal"); q = ease((k - .45) * 2.4); medalla_(cr, lerp(960, 1340, q), 400 + 14 * math.sin(t * 2) + 130 * q, 1.15 - .4 * q, .1 * math.sin(t * 3)) if k > .3 else None
        if k > .72: rot(cr, "SIN MEDALLA", 1, .2, 960, 150, 104)
    else:
        with cam(cr, k, 1.04, 960, 700, .16):
            capa(cr, montes_georgia, 660, "ocaso"); suave(cr, [(-200, 860), (500, 800), (1200, 830), (2200, 790), (2200, 1300), (-200, 1300)]); vol(cr, (110, 180, 110), 10); caja(cr, 640, 790, 640, 200, 14); vol(cr, (176, 170, 200), 12); caja(cr, 610, 740, 700, 70, 12); vol(cr, (196, 190, 220), 10); texto(cr, "HARRY McNISH", 960, 890, 78, "billete", INK, borde=0, fondo=0, maxw=560)
            if k > .4: gato(cr, 960, 744, 1.25 * rebote((k - .4) / .06), t * .0, "normal", (-.4, 0), (190, 128, 60))
            tique(cr, 330, 1010, .9, "agotado" if k < .5 else "feliz", (.8, -.3), t, mi=(40, -300), md=(-30, -280))

@esc_
def respuesta(cr, t, i, u, k):
    a = i == 1
    with cam(cr, k, 1.03, 960, 620, .06):
        capa(cr, f_puerto_l, "dia") if False else capa(cr, f_mar, "gris"); ola(cr, 600, t, "polar", 10); s = 1 if i == 0 else (1 if k > .55 else .9)
        barco(cr, 520, 760 + 8 * math.sin(t * 2), .56, .02 * math.sin(t * 2), 1, True, band=False); barco(cr, 1400, 760 + 8 * math.sin(t * 2 + 1), .56, .02 * math.sin(t * 2 + 1), -1, True, (40, 110, 170), band=False); cr.rectangle(-W, 850, 3 * W, H); vol(cr, MADERA, 11, som=0); [linea(cr, [(x, 850), (x - 40, 1200)], 6, osc(MADERA, .3)) for x in range(-60, 2000, 170)]
        letrero(cr, ["ENDURANCE"], 470, 330, 460, 110, 62); letrero(cr, ["AURORA"], 1400, 330, 380, 110, 62)
        if i == 0: tique(cr, 960, 1010, .86, "duda" if k < .5 else "feliz", (.8 * math.sin(t * 2) if k < .5 else -.8, 0), t, mi=(-190, -430) if k > .5 else (-120, -240), gi="señala" if k > .5 else "normal", ai=TAU / 2, md=(120, -240))
        else:
            q = ease(k * 1.4); tique(cr, 960, 1010, .8, "duda", (.7 * math.sin(t * 2), 0), t, md=(150, -420), mi=(-110, -240)) if k < .45 else tique(cr, 960 - 220 * ease((k - .45) * 4), 1010, .8, "feliz", (.8, 0), t, md=(190, -430), gd="señala", mi=(-110, -240)); [per(cr, g, lerp(300, 1250, q) + j * 150, 1010 - 10 * abs(math.sin(t * 6 + j)), .66, "feliz", ("corre", "corre2")[int(t * 5 + j) % 2], 6) for j, g in enumerate(("m1", "m5", "dama", "m3")) if j != 0 or k > .2]
    if i == 0: rot(cr, "SÍ", u, 1.9, 460, 170, 130)
    else: rot(cr, "3 DE 10", u, 3.0, 1420, 160, 100)

@esc_
def final(cr, t, i, u, k):
    """Avance de Halifax: el barco ardiendo visto desde la ventana."""
    q = ease(k); 
    with cam(cr, k, 1.02 if i == 0 else 1.08, 960, 480, .08, .003 * math.sin(t * 9)):
        capa(cr, f_final); X = 980; barco(cr, X, 640 + 6 * math.sin(t * 1.6), .62, .02, 1, False, (90, 60, 70), band=False); [fuego(cr, X + d, 566, 120, h + 40 * math.sin(t * 8 + d), t + d, 1) for d, h in ((-190, 190), (-40, 270), (120, 220), (250, 150))]; humo(cr, X, 330, t, 10, 2.8, (70, 60, 84)); halo(cr, X, 480, 620, (255, 150, 50), .45 + .1 * math.sin(t * 7)); ola(cr, 716, t, "noche", 8, 1, a=.75)
        # la pared y la ventana
        cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.rectangle(-W, -H, 3 * W, 3 * H); caja(cr, 300, 90, 1320, 740, 10); vol(cr, (190, 110, 90), 11, som=0, brillo=False); cr.set_fill_rule(cairo.FILL_RULE_WINDING)
        for a in ([(960, 90), (960, 830)], [(300, 430), (1620, 430)]): linea(cr, a, 30); linea(cr, a, 16, BLANCO)
        for a in ([(300, 90), (1620, 90), (1620, 830), (300, 830), (300, 90)],): linea(cr, a, 46); linea(cr, a, 28, BLANCO)
        caja(cr, 240, 820, 1440, 50, 8); vol(cr, BLANCO, 9)
        linea(cr, [(120, 46), (1800, 46)], 34); linea(cr, [(120, 46), (1800, 46)], 20, MADERA)
        for s in (-1, 1): poli(cr, [(960 + s * 780, 40), (960 + s * 560, 40), (960 + s * 610 + 10 * math.sin(t * 2), 460), (960 + s * 690, 860), (960 + s * 830, 860)]); vol(cr, (70, 150, 170), 11); [linea(cr, [(960 + s * (620 + q), 90), (960 + s * (650 + q) + 6 * math.sin(t * 2), 460), (960 + s * (700 + q * .7), 830)], 6, (40, 110, 140), curva=True) for q in (0, 50, 100)]
        per(cr, "nino", 470, 1130, .82, "susto", "alto", 5, 0, 1, False); per(cr, "dama", 1450, 1190, 1.0, "susto", "normal", -5, 0, 1, False); tique(cr, 860, 1210, 1.0, "susto" if i == 0 else "duda", (.3, -.7), t, mi=(-190, -330), md=(190, -330), sombra_=False)
    if i == 0: rot(cr, "LA VENTANA", u, 3.2, 640, 150, 80)
def f_final(cr):
    grad(cr, 0, H, (90, 150, 220), (190, 214, 240), (240, 220, 210)); g = np.random.default_rng(5); [nube(cr, g.uniform(0, 1) * W, g.uniform(.05, .25) * H, g.uniform(.9, 1.5), BLANCO) for _ in range(5)]; suave(cr, [(-200, 640), (200, 520), (700, 560), (1200, 500), (1700, 550), (2200, 520), (2200, 900), (-200, 900)]); vol(cr, (130, 150, 190), 9)
    for j in range(16): x = 280 + j * 88; h = g.uniform(36, 74); caja(cr, x, 610 - h, 64, h, 3); vol(cr, ((220, 110, 90), (240, 200, 130), (140, 170, 200))[j % 3], 6); poli(cr, [(x - 6, 612 - h), (x + 32, 580 - h), (x + 70, 612 - h)]); vol(cr, (110, 80, 100), 6)
    cr.rectangle(-W, 610, 3 * W, H); plano(cr, (46, 96, 160))
