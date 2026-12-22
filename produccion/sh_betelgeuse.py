"""Escenas del Short Y11: ¿y si Betelgeuse explotara esta noche? (estilo VIVO, ver ESTILO.md)
dumi vive la noche de la supernova desde su balcón; la vecina (moño pelirrojo, bata turquesa) y su perro reaccionan a su manera."""
import os, math
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["simulacro"]
from vivo_demo import ciudad, tierra

NAME = "Y11_betelgeuse"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y11_betelgeuse_voz.json"
HOOK = "¿Y SI BETELGEUSE EXPLOTARA ESTA NOCHE?"
ACCENT = ("BETELGEUSE", "ORIÓN", "NEUTRINOS", "LUNA", "SOMBRA", "DÍA", "CIENTO", "SESENTA", "QUINIENTOS", "COLÓN", "POLVO", "MAGNETAR")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: EL PRÓXIMO, UN MAGNETAR"
ROOT = 44.0
VIVO = True
SFX = dict(hombro="whoosh", aviso="pop", lluvia="whoosh", detector="hit", balcon="boom", sombra="pop", dia="whoosh", corre="whoosh", lejos="pop",
           raro="hit", colon="whoosh", colon2="pop", polvo="whoosh", nube="pop", cuando="whoosh", proximo="boom", final="whoosh")
e_ = esc(globals())
VEC = dict(pelo=(220, 70, 40), peinado="moño", ropa=(30, 190, 170), piel=(240, 170, 130))
ROJIZA = (255, 96, 40)

# ---------- objetos de este vídeo ----------
def betel(cr, x, y, r, expr="agotado", t=0.0, mira=(0, 0), c=ROJIZA, latido=True):
    """Betelgeuse: gigante roja de juguete, vieja y cansada, con la piel a burbujas."""
    b = 1 + (.03 * math.sin(t * 2.3) if latido else 0); r *= b
    halo(cr, x, y, r * 1.9, (255, 120, 60), .55)
    g = np.random.default_rng(11); pts = [(x + math.cos(TAU * i / 16) * r * (1 + .05 * math.sin(t * 3 + i * 1.7)), y + math.sin(TAU * i / 16) * r * (1 + .05 * math.cos(t * 2.6 + i))) for i in range(16)]
    suave(cr, pts); vol(cr, c, max(6, r * .05), d=.18)
    cr.save(); elipse(cr, x, y, r * .95, r * .95); cr.clip()
    for i in range(9): a, q = g.random() * TAU, g.random() * r * .8; k = r * g.uniform(.1, .2); elipse(cr, x + math.cos(a) * q, y + math.sin(a) * q, k, k * .8); plano(cr, cla(c, .35), 0, .5)
    cr.restore()
    ojos(cr, x, y - r * .1, r * .22, expr, mira, t, c); boca(cr, x, y + r * .32, r * .2, expr, t)
    if expr in ("agotado", "normal"): [linea(cr, [(x + s * r * .5, y - r * .5), (x + s * r * .3, y - r * .56)], r * .04, osc(c, .4)) for s in (-1, 1)]

def orion(cr, x, y, e=1.0, t=0.0, lineas=True, bet=True):
    """La constelación de Orión: hombros, cinturón y pies. Devuelve dónde está Betelgeuse."""
    P = dict(bet=(-150, -260), bel=(140, -240), c1=(-50, 0), c2=(0, -10), c3=(50, -20), sai=(-120, 250), rig=(170, 230), cab=(0, -380))
    Q = {k: (x + a * e, y + b * e) for k, (a, b) in P.items()}
    if lineas:
        for a, b in (("bet", "c1"), ("bel", "c3"), ("c1", "c2"), ("c2", "c3"), ("c1", "sai"), ("c3", "rig"), ("bet", "cab"), ("bel", "cab"), ("bet", "bel")): linea(cr, [Q[a], Q[b]], 5 * e, (200, 190, 255), .45)
    for k, (px, py) in Q.items():
        if k == "bet" and not bet: continue
        r = (10 if k in ("c1", "c2", "c3", "cab") else 13) * e * (1 + .15 * math.sin(t * 5 + px)); c = {"bet": (255, 140, 70), "rig": (150, 200, 255)}.get(k, (255, 250, 230))
        halo(cr, px, py, r * 5, c, .6); elipse(cr, px, py, r, r); plano(cr, c)
    return Q["bet"]

def estallido(cr, x, y, r, t, a=1.0):
    """La supernova: rayos que giran, halo blanco azulado y núcleo."""
    if r <= 1: return
    rayos(cr, x, y, (255, 240, 200), .16 * a, 18, t * .3, r * .3); halo(cr, x, y, r * 3, (180, 220, 255), .75 * a); halo(cr, x, y, r * 1.6, (255, 255, 240), a)
    elipse(cr, x, y, r * .5, r * .5); plano(cr, (255, 255, 250), 0, a)
    for i in range(4): an = TAU * i / 4 + .4; linea(cr, [(x - math.cos(an) * r * 1.4, y - math.sin(an) * r * 1.4), (x + math.cos(an) * r * 1.4, y + math.sin(an) * r * 1.4)], max(3, r * .06), BLANCO, .7 * a)

def baranda(cr, y, c=(255, 120, 170)):
    """Barandilla del balcón en primer término."""
    caja(cr, -40, y - 20, W + 80, 34, 14); vol(cr, c, 9)
    for i in range(-1, 12): caja(cr, i * 104 + 30, y + 8, 22, 260, 10); vol(cr, osc(c, .15), 7)
    cr.rectangle(-40, y + 240, W + 80, 400); vol(cr, (110, 60, 160), 9, som=0, brillo=False)

def maceta(cr, x, y, e, t):
    with en(cr, x, y, e):
        sombra(cr, 0, 2, 70); poli(cr, [(-56, -90), (56, -90), (40, 0), (-40, 0)]); vol(cr, (230, 110, 60), 8)
        for i, a in enumerate((-.5, 0, .5)): an = a + .1 * math.sin(t * 2 + i); linea(cr, [(0, -90), (math.sin(an) * 90, -90 - math.cos(an) * 120)], 12, (40, 150, 60)); elipse(cr, math.sin(an) * 100, -90 - math.cos(an) * 130, 34, 30); vol(cr, (255, 100, 150) if i == 1 else (70, 190, 80), 7)

def perro(cr, x, y, e=1.0, t=0.0, expr="feliz", mira=(0, 0), flip=False, cola=True):
    """El perro de la vecina: salchicha color galleta con orejas largas."""
    c = (220, 150, 80)
    with en(cr, x, y, e, 0, -1 if flip else 1):
        sombra(cr, 0, 4, 150)
        for q in (-90, -50, 60, 96): tubo(cr, [(q, -60), (q + 6 * math.sin(t * 12 + q), -30), (q, 0)], 26, osc(c, .1), 6)
        if cola: a = .6 * math.sin(t * 14); linea(cr, [(-120, -80), (-160 - 20 * math.cos(a), -130 - 30 * math.sin(a))], 30); linea(cr, [(-120, -80), (-160 - 20 * math.cos(a), -130 - 30 * math.sin(a))], 16, c)
        caja(cr, -140, -120, 280, 80, 40); vol(cr, c, 9)
        with en(cr, 150, -140, 1, .1 * math.sin(t * 3)):
            elipse(cr, -30, 10, 34, 64, 0, TAU); vol(cr, osc(c, .35), 7); elipse(cr, 0, 0, 70, 60); vol(cr, c, 9); elipse(cr, 60, 16, 42, 30); vol(cr, cla(c, .3), 7); elipse(cr, 96, 6, 15, 12); plano(cr, INK)
            ojos(cr, 10, -14, 17, expr, mira, t, c); boca(cr, 60, 36, 18, "feliz" if expr == "feliz" else "susto" if expr in ("susto", "panico") else "normal", t)

def reloj_pared(cr, x, y, r, h, t, c=(255, 200, 40)):
    elipse(cr, x, y, r, r); vol(cr, c, 10); elipse(cr, x, y, r * .82, r * .82); vol(cr, BLANCO, 7, som=.2)
    for i in range(12): a = TAU * i / 12; linea(cr, [(x + math.sin(a) * r * .66, y - math.cos(a) * r * .66), (x + math.sin(a) * r * .74, y - math.cos(a) * r * .74)], 7)
    for a, l, w, cc in ((TAU * h / 12, .45, 14, INK), (t * 6, .66, 8, ROJO)): linea(cr, [(x, y), (x + math.sin(a) * r * l, y - math.cos(a) * r * l)], w, cc)
    elipse(cr, x, y, 10, 10); plano(cr, INK)

def lente(cr, x, y, r):
    """Gafas de sol para la escena de día."""
    for s in (-1, 1): caja(cr, x + s * r * .55 - r * .5, y - r * .32, r, r * .64, r * .25); vol(cr, (40, 30, 70), 7)
    linea(cr, [(x - r * .1, y - r * .1), (x + r * .1, y - r * .1)], 8)

def noche(cr): noche_ciudad(cr, 1050)

# ---------- escenas ----------
@e_
def orion_(cr, t, lt, d):
    """Gancho: la consecuencia ya está pasando. Betelgeuse estalla sobre los tejados; dumi lo ve, la vecina riega sin enterarse."""
    k = ramp(lt, 0, 1.2); tem = 10 * math.exp(-lt * 2)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 900, 0, tem * math.sin(lt * 50), tem * math.cos(lt * 43)):
        capa(cr, noche, dx=-12 * lt)
        bx, by = orion(cr, 640, 820, .95, t, bet=False); estallido(cr, bx, by, 60 + 80 * k + 6 * math.sin(lt * 9), lt)
        baranda(cr, 1290); maceta(cr, 120, 1290, .9, t)
        dumi(cr, 430, 1420, 1.15, "susto" if lt < .9 else "panico", (.6, -.9), t, mi=(-150, -300), md=(170, -470 + 20 * math.sin(lt * 8)), gd="señala", ad=-1.0)
        persona(cr, 880, 1420, 1.0, "feliz" if lt < d * .6 else "susto", (-.3, 0) if lt < d * .6 else (-.4, -.9), t, flip=False, mi=(-170, -290), md=(120, -250), **VEC)
        if lt < d * .6: [elipse(cr, 700 + 14 * i, 1170 + ((lt * 400 + i * 60) % 160), 7, 11) or plano(cr, (120, 214, 255)) for i in range(4)]
sc_orion = globals().pop("sc_orion_")

@e_
def hombro(cr, t, lt, d):
    """Quién es: Orión en grande y Betelgeuse en el hombro, vieja y cansada, con dumi astronauta señalándola."""
    with camara(cr, 1.0 + .08 * ease(lt / d), 380, 760):
        capa(cr, espacio, dx=-20 * lt)
        orion(cr, 560, 1060, 1.9, t, bet=False); betel(cr, 275, 566, 150 + 10 * ease(lt / d), "agotado", t, (.5, .3))
        with en(cr, 780, 1290 + 20 * math.sin(lt * 1.6), 1, .08 * math.sin(lt * 1.2)):
            dumi(cr, 0, 0, .95, "normal" if lt < d * .5 else "duda", (-.8, -.6), t, traje="astro", casco=True, md=(120, -300), mi=(-200, -430), gi="señala", ai=-2.4, sombra_=False, pi=(-80, 30), pd=(50, -10))
    rotulo(cr, "BETELGEUSE", 540, 290, 110, "simulacro", -.03, (lt - .4) / .35)

@e_
def aviso(cr, t, lt, d):
    """El aviso que no ves: dumi duerme en el sofá; el reloj marca las horas y unas chispitas cruzan la pared sin que nadie se entere."""
    with camara(cr, 1.05 + .04 * ease(lt / d), 540, 1100):
        grad(cr, 0, 1240, (60, 40, 150), (120, 60, 190), (200, 90, 190))
        for i in range(-1, 12): cr.rectangle(i * 110, 0, 48, 1240); plano(cr, BLANCO, 0, .05)
        caja(cr, 90, 420, 300, 380, 14); vol(cr, (255, 236, 214), 9); caja(cr, 112, 442, 256, 336, 8); plano(cr, (40, 24, 110), 6); orion(cr, 240, 610, .38, t, False)
        reloj_pared(cr, 790, 560, 130, 3 + 9 * ease(lt / d), t * 4)
        cr.rectangle(-W, 1240, 3 * W, H); vol(cr, (150, 90, 170), 9, som=0, brillo=False)
        caja(cr, 120, 1080, 840, 200, 60); vol(cr, (240, 80, 110), 10); caja(cr, 90, 1020, 120, 300, 50); vol(cr, (220, 60, 100), 9); caja(cr, 870, 1020, 120, 300, 50); vol(cr, (220, 60, 100), 9)
        sombra(cr, 540, 1330, 520)
        with en(cr, 560, 1090, 1, -math.pi / 2):
            dumi(cr, 0, 330, .95, "agotado", (0, 0), t, sombra_=False, mi=(-110, -200), md=(110, -200), incl=0, cc=(0, 6 * math.sin(lt * 2)))
        for i in range(3): f = (lt * .6 + i / 3) % 1; texto(cr, "Z", 300 + 60 * f + 40 * i, 900 - 220 * f, 70 - 20 * i, "simulacro", BLANCO, giro=-.2, fondo=.05) if f < .9 else None
        for i in range(26): f = (lt * .9 + i * .137) % 1; px = -100 + 1300 * f; py = 260 + (i * 211) % 1100 + 200 * f; elipse(cr, px, py, 6, 6); plano(cr, (180, 255, 230), 0, .8); linea(cr, [(px - 50, py - 8), (px, py)], 4, (180, 255, 230), .4)
    rotulo(cr, "HORAS ANTES", 540, 300, 100, "simulacro", .03, (lt - .5) / .35)

@e_
def lluvia(cr, t, lt, d):
    """La lluvia de neutrinos: miles de chispas cruzan a dumi en la calle; él se rasca la cabeza, el perro ni se inmuta."""
    with camara(cr, 1.06, 540, 1100, .01 * math.sin(lt)):
        capa(cr, noche_ciudad, 1160, dx=-10 * lt)
        cr.rectangle(-W, 1160, 3 * W, H); vol(cr, (80, 70, 140), 9, som=0, brillo=False); [(caja(cr, i * 260 - 100 - (lt * 60) % 260, 1440, 150, 22, 6), plano(cr, AMARILLO)) for i in range(7)]
        caja(cr, 860, 760, 26, 420, 10); vol(cr, (60, 50, 100), 7); halo(cr, 873, 760, 220, (255, 220, 140), .6); elipse(cr, 873, 760, 46, 30); vol(cr, (255, 230, 150), 7)
        perro(cr, 820, 1400, .8, t, "feliz", (-.5, 0), True)
        dumi(cr, 420, 1400, 1.2, "duda", (.4, .2), t, mi=(-160, -280), md=(30, -600 + 10 * math.sin(lt * 18)), gd="abierta", ad=-1.6)
        for i in range(90): f = (lt * 1.6 + i * .0731) % 1; px = (i * 97) % 1250 - 100 + 300 * f; py = -100 + 2000 * f; linea(cr, [(px - 30, py - 110), (px, py)], 6, (150, 255, 220), .55); elipse(cr, px, py, 6, 6); plano(cr, (220, 255, 240))
    if lt > d * .45: texto(cr, "NI COSQUILLAS", 540, 330, 86, "simulacro", BLANCO, giro=-.04)

@e_
def detector(cr, t, lt, d):
    """Bajo tierra: un tanque de agua forrado de bolas doradas que se encienden; la científica salta, la alarma gira."""
    on = lt > .5; s = math.sin(lt * 30) * 6 * on
    with camara(cr, 1.03 + .06 * ease(lt / d), 540, 1000, 0, s, 0):
        grad(cr, 0, H, (20, 40, 110), (40, 110, 200), (20, 60, 140))
        for j in range(12):
            for i in range(10):
                x = 60 + i * 108 + (j % 2) * 54; y = 140 + j * 92; f = on and ((i * 3 + j * 7 + int(lt * 10)) % 5 == 0)
                if f: halo(cr, x, y, 80, (255, 230, 120), .7)
                elipse(cr, x, y, 40, 40); vol(cr, (255, 230, 120) if f else (200, 150, 50), 6, d=.2)
        cr.rectangle(-W, 1240, 3 * W, H); vol(cr, (40, 170, 220), 9, som=0, brillo=False)
        for i in range(30): q = (i * 131) % 1080; linea(cr, [(q, 1280 + (i * 37) % 400), (q + 80, 1280 + (i * 37) % 400)], 6, (160, 240, 255), .5)
        caja(cr, 120, 1050, 300, 230, 20); vol(cr, (90, 100, 140), 9); caja(cr, 150, 1080, 240, 120, 12); plano(cr, (20, 30, 60), 6)
        linea(cr, [(160 + i * 12, 1150 - (60 * math.sin(i * .9 + lt * 20) if on else 0)) for i in range(20)], 6, (120, 255, 160))
        if on: a = lt * 9; poli(cr, [(270, 1010), (270 + 600 * math.cos(a), 1010 + 600 * math.sin(a)), (270 + 600 * math.cos(a + .4), 1010 + 600 * math.sin(a + .4))]); col(cr, ROJO, .25); cr.fill()
        elipse(cr, 270, 1010, 40, 34, TAU / 2, TAU); cr.close_path(); vol(cr, ROJO, 7)
        j = abs(math.sin(lt * 9)) * 80 * on
        persona(cr, 720, 1420 - j, 1.1, "panico" if on else "normal", (-.6, -.5), t, pelo=(40, 30, 40), peinado="corto", ropa=(250, 250, 250), gafas=True, mi=(-200, -470), md=(200, -480))
    rotulo(cr, "−12 HORAS", 540, 300, 110, "simulacro", -.03, (lt - .7) / .35)

@e_
def balcon(cr, t, lt, d):
    """La segunda media Luna: Betelgeuse convertida en un faro en Orión junto a la Luna de verdad; dumi suelta la taza, la vecina sale en bata."""
    k = ramp(lt, .2, 1.0)
    with camara(cr, 1.08 - .05 * ease(lt / d), 540, 800):
        capa(cr, noche, dx=10 * lt)
        halo(cr, 540, 700, 900, (200, 220, 255), .35 * k)
        bx, by = orion(cr, 600, 720, .9, t, bet=False); estallido(cr, bx, by, 90 + 10 * math.sin(lt * 4), lt)
        elipse(cr, 900, 330, 70, 70, -TAU / 4, TAU / 4); cr.close_path(); vol(cr, (255, 246, 200), 7); elipse(cr, 900, 330, 70, 70); col(cr, (255, 246, 200), .25); cr.fill()
        baranda(cr, 1290)
        dumi(cr, 360, 1420, 1.15, "normal" if lt < .5 else "susto", (.5, -.9), t, mi=(-160, -330), md=(200, -330), gd="abierta")
        if lt > .5: f = ramp(lt, .5, 1.1); caja(cr, 600 + 60 * f, 1050 + 300 * f, 70, 80, 14); vol(cr, (255, 210, 60), 7); [gotas(cr, 640 + 60 * f, 1050 + 300 * f, lt, 3, .5, (160, 100, 60))]
        persona(cr, 860, 1420, 1.0, "susto", (-.4, -.9), t, mi=(-230, -580), md=(230, -590), **VEC)
    if lt > d * .4: flecha(cr, 280, 420, bx - 90, by - 30, -.25, 34, AMARILLO, ramp(lt, d * .4, d * .6)); texto(cr, "½ LUNA", 230, 360, 70, "simulacro", AMARILLO, giro=-.08)

@e_
def sombra_(cr, t, lt, d):
    """El perro y su sombra larguísima a medianoche: dumi lo pasea, el perro persigue su propia sombra."""
    with camara(cr, 1.05, 540, 1100, .015 * math.sin(lt * 2)):
        capa(cr, noche_ciudad, 1100, (40, 30, 130), (120, 100, 220), (200, 190, 255))
        halo(cr, 900, 300, 500, (230, 240, 255), .6); estallido(cr, 900, 300, 50, lt)
        cr.rectangle(-W, 1100, 3 * W, H); vol(cr, (110, 120, 190), 9, som=0, brillo=False)
        f = lt * 8; px = 320 + 40 * lt
        for sx, sy, e in ((px, 1420, 1.1), (px + 360, 1430, .8)):
            with en(cr, sx, sy): cr.move_to(-60, 0); cr.line_to(60, 0); cr.line_to(-360, 520); cr.line_to(-560, 520); cr.close_path(); col(cr, (40, 20, 90), .45); cr.fill()
        dumi(cr, px, 1420, 1.1, "feliz" if lt < d * .5 else "duda", (.6, .4), t, **{**paso(f, 70, 36), "md": (170, -260)}, gd="agarra")
        gx = px + 360 + 40 * math.sin(lt * 5)
        linea(cr, [(px + 1.1 * 185, 1420 - 1.1 * 260), (gx + 120, 1300)], 6, ROJO, curva=False)
        perro(cr, gx, 1430, .8, t, "duda" if lt > .6 else "feliz", (-1, .8), True)
    rotulo(cr, "00:00", 540, 300, 120, "simulacro", .03, (lt - .4) / .35)
sc_sombra = globals().pop("sc_sombra_")

@e_
def dia(cr, t, lt, d):
    """De día: en plena ciudad soleada se ve un punto brillante junto al Sol; dumi con gafas de sol lo señala, un señor con helado mira y se le cae la bola."""
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 900):
        capa(cr, ciudad, 1240, dx=-15 * lt)
        halo(cr, 250, 330, 260, (255, 240, 170), .8); elipse(cr, 250, 330, 70, 70); plano(cr, (255, 246, 190))
        halo(cr, 820, 480, 120, (210, 230, 255), .9); elipse(cr, 820, 480, 16, 16); plano(cr, BLANCO); [linea(cr, [(820 + math.cos(a) * 26, 480 + math.sin(a) * 26), (820 + math.cos(a) * 60, 480 + math.sin(a) * 60)], 5, BLANCO, .8) for a in (0, TAU / 4, TAU / 2, TAU * .75)]
        dumi(cr, 360, 1430, 1.15, "chulo", (.7, -.9), t, md=(200, -470 + 10 * math.sin(lt * 6)), gd="señala", ad=-1.1, mi=(-150, -260))
        lente(cr, 360 + 1.15 * 14, 1430 - 1.15 * 370, 1.15 * 46)
        persona(cr, 820, 1430, 1.0, "normal" if lt < d * .5 else "susto", (-.2, -.9), t, pelo=(70, 60, 60), peinado="calvo", bigote=True, ropa=(255, 160, 40), ancho=1.2, mi=(-150, -330), md=(140, -250))
        cx, cy = 820 - 150, 1430 - 330; linea(cr, [(cx, cy), (cx, cy - 60)], 0); poli(cr, [(cx - 26, cy - 40), (cx + 26, cy - 40), (cx, cy + 30)]); vol(cr, (230, 170, 90), 6)
        hb = ramp(lt, d * .5, d * .85); elipse(cr, cx, cy - 60 + 560 * hb, 32, 30); vol(cr, ROSA, 6)
    rotulo(cr, "DE DÍA", 540, 300, 120, "simulacro", -.03, (lt - .4) / .35)

@e_
def corre(cr, t, lt, d):
    """¿Esconderse? dumi corre al portal con una cacerola en la cabeza; la vecina, tranquila en la puerta, lo para por el cuello."""
    stop = lt > d * .5; f = lt * 14
    with camara(cr, 1.05, 540, 1100):
        capa(cr, noche_ciudad, 1150, dx=-30 * lt)
        estallido(cr, 860, 330, 60, lt)
        cr.rectangle(-W, 1150, 3 * W, H); vol(cr, (90, 80, 150), 9, som=0, brillo=False)
        caja(cr, 700, 620, 330, 560, 20); vol(cr, (190, 90, 60), 10); caja(cr, 760, 700, 210, 480, 100); vol(cr, (110, 50, 40), 8); texto(cr, "REFUGIO", 865, 660, 44, "simulacro", BLANCO, fondo=.05)
        x = lerp(160, 520, ramp(lt, 0, d * .5)) + (8 * math.sin(lt * 40) if stop else 0)
        dumi(cr, x, 1430, 1.1, "panico" if not stop else "duda", (.8, 0) if not stop else (.7, -.3), t, **(paso(f, 100, 60) if not stop else dict(mi=(-160, -330), md=(150, -330))), incl=.18 if not stop else -.05)
        hx, hy = x + 20, 1430 - 1.1 * 520
        caja(cr, hx - 110, hy - 40, 220, 70, 20); vol(cr, METAL, 8); linea(cr, [(hx + 100, hy - 10), (hx + 200, hy - 30)], 22); linea(cr, [(hx + 100, hy - 10), (hx + 200, hy - 30)], 10, METAL)
        persona(cr, 860, 1430, 1.0, "chulo" if stop else "normal", (-.7, 0), t, mi=(-260 if stop else -120, -330 if stop else -230), md=(120, -250), **VEC)
    if stop: texto(cr, "NO HACE FALTA", 540, 330, 86, "simulacro", BLANCO, giro=.03)

@e_
def lejos(cr, t, lt, d):
    """La cinta métrica cósmica: la zona de peligro roja acaba a 160 años luz; la cámara se aleja hasta Betelgeuse, mucho más allá. dumi, aliviado, sobre la Tierra."""
    z = lerp(1.35, 1.0, ramp(lt, d * .45, d * .75)); half = lt > d * .5
    with camara(cr, z, 170, 1300):
        capa(cr, espacio, (30, 12, 90), (110, 40, 170), (230, 90, 150), 9)
        cr.new_path(); cr.arc(170, 1300, 380, -TAU / 4 - .5, TAU / 4); col(cr, ROJO, .18); cr.line_to(170, 1300); cr.fill()
        cr.new_path(); cr.arc(170, 1300, 380, -TAU / 4 - .5, 0); col(cr, ROJO); cr.set_line_width(12); cr.set_dash([30, 20]); cr.stroke(); cr.set_dash([])
        tierra(cr, 170, 1300, 120, t * .3)
        dumi(cr, 170, 1185, .42, "susto" if not half else "feliz", (1, -.3), t, md=(150, -330), mi=(-150, -330))
        caja(cr, 300, 1340, 760, 60, 14); vol(cr, AMARILLO, 8)
        for i in range(20): linea(cr, [(320 + i * 38, 1340), (320 + i * 38, 1370 - 14 * (i % 5 == 0))], 5)
        texto(cr, "160", 560, 1240, 60, "simulacro", ROJO)
        betel(cr, 880, 760, 70, "agotado", t, (-1, .5))
        texto(cr, "530", 880, 900, 72, "simulacro", AMARILLO)
    rotulo(cr, "160 AÑOS LUZ" if not half else "530 AÑOS LUZ", 540, 300, 100, "simulacro", -.03, (lt - .4) / .35 if not half else (lt - d * .5) / .35)

@e_
def raro(cr, t, lt, d):
    """El giro: el estallido se congela y rebobina; Betelgeuse guiña, dumi se queda con la interrogación encima."""
    rev = ramp(lt, .3, d * .8)
    with camara(cr, 1.06, 540, 900, .02 * math.sin(lt * 3)):
        capa(cr, espacio, (40, 14, 100), (150, 40, 190), (255, 110, 160), 5)
        for i in range(10): cr.rectangle(-20, (i * 210 - lt * 900) % 2100 - 100, 1200, 26); plano(cr, BLANCO, 0, .06)
        estallido(cr, 620, 640, 160 * (1 - rev) + 2, -lt * 4, 1 - rev)
        if rev > .3: betel(cr, 620, 640, 170 * ramp(rev, .3, 1), "picaro", t, (-.6, .4))
        for dx in (0, 130): x = 210 + dx - 20 * math.sin(lt * 12); poli(cr, [(x + 100, 1000), (x, 1080), (x + 100, 1160)]); vol(cr, AMARILLO, 9)
        dumi(cr, 700, 1440, 1.1, "duda", (-.4, -.8), t, md=(160, -560), mi=(-130, -260), gd="abierta", ad=-1.4)
        texto(cr, "?", 880, 860 + 14 * math.sin(lt * 5), 200, "simulacro", AMARILLO, giro=.15)

def calendario(cr, x, y, ano, e=1.0, a=0.0):
    with en(cr, x, y, e, a):
        caja(cr, -170, -150, 340, 300, 24); vol(cr, BLANCO, 10); caja(cr, -170, -150, 340, 90, 24); vol(cr, ROJO, 10)
        for s in (-1, 1): caja(cr, s * 90 - 12, -180, 24, 70, 12); vol(cr, METAL, 6)
        texto(cr, str(ano), 0, 40, 110, "simulacro", (60, 40, 120), fondo=.03)

@e_
def colon(cr, t, lt, d):
    """El viaje de la luz: un rayo cruza el espacio mientras el calendario corre de 1496 a 2026; dumi lo persigue en patinete espacial."""
    k = ramp(lt, .2, d * .9); ano = int(lerp(1496, 2026, k))
    with camara(cr, 1.04, 540, 1000):
        capa(cr, espacio, (30, 14, 110), (120, 40, 190), (255, 120, 150), 13, dx=-200 * k)
        betel(cr, 120, 520, 90, "picaro", t, (1, 0))
        x = lerp(220, 930, k)
        for i in range(6): linea(cr, [(220, 520 + 30 * math.sin((x - 220) * .04 - i)), (x - i * 18, 520 + 30 * math.sin(lt * 10 + i))], 30 - 4 * i, ((255, 250, 220), (255, 200, 120))[i % 2], .55, curva=False)
        halo(cr, x, 520, 120, (255, 250, 220), .9); elipse(cr, x, 520, 28, 28); plano(cr, BLANCO)
        tierra(cr, 1000, 560, 70, t * .4)
        calendario(cr, 540, 770, ano, 1.0, .04 * math.sin(lt * 3))
        dumi(cr, lerp(180, 760, k) , 1470, .85, "panico", (1, -.4), t, **paso(lt * 16, 90, 50), incl=.2)
    rotulo(cr, "530 AÑOS", 540, 300, 110, "simulacro", .03, (lt - .4) / .35)

def mar_rosa(cr):
    grad(cr, 0, 1150, (30, 14, 100), (120, 40, 170), (255, 120, 140)); g = np.random.default_rng(21)
    for i in range(140): r = 1.4 + 3 * g.random() ** 3; elipse(cr, g.random() * W, g.random() * 1000, r, r); plano(cr, (255, 250, 220), 0, .8)
    cr.rectangle(-W, 1150, 3 * W, H); vol(cr, (60, 60, 170), 0, som=0, brillo=False)
    for i in range(60): f = g.random(); yy = 1160 + f * f * 800; x = g.uniform(-.1, 1.1) * W; linea(cr, [(x, yy), (x + 30 + 120 * f, yy)], 3 + 6 * f, (255, 150, 190) if i % 3 else (150, 170, 255), .6)

def carabela(cr, x, y, e, t):
    with en(cr, x, y + 10 * math.sin(t * 2), e, .03 * math.sin(t * 1.7)):
        caja(cr, -14, -620, 28, 600, 10); vol(cr, MADERA, 7)
        for yy, w in ((-560, 190), (-360, 240)): suave(cr, [(-w, yy), (0, yy - 30), (w, yy), (w * .9, yy + 170), (0, yy + 200), (-w * .9, yy + 170)]); vol(cr, (255, 244, 220), 8); elipse(cr, 0, yy + 90, 50, 50); col(cr, ROJO, .9); cr.set_line_width(16); cr.stroke(); linea(cr, [(0, yy + 40), (0, yy + 140)], 16, ROJO); linea(cr, [(-50, yy + 90), (50, yy + 90)], 16, ROJO)
        poli(cr, [(-420, -120), (420, -150), (330, 40), (-330, 40)]); vol(cr, (170, 90, 40), 10)
        for i in range(6): elipse(cr, -250 + i * 100, -60, 18, 18); vol(cr, (60, 30, 20), 5)

@e_
def colon2(cr, t, lt, d):
    """1490 y pico: la carabela navega de noche; en el cielo, Betelgeuse estalla sin que nadie la mire. El marinero vigía mira al otro lado; dumi, de polizón, sí la ve."""
    with camara(cr, 1.05 + .04 * ease(lt / d), 540, 900):
        capa(cr, mar_rosa, dx=-10 * lt)
        bx, by = orion(cr, 380, 520, .8, t, bet=False); estallido(cr, bx, by, 40 + 10 * math.sin(lt * 6), lt)
        carabela(cr, 600, 1260, 1.0, t)
        persona(cr, 760, 1150, .75, "feliz", (1, -.2), t, pelo=(60, 40, 30), barba=True, gorro="marinero", ropa=(60, 90, 200), mi=(-120, -250), md=(200, -420), gd="señala", ad=-.4)
        dumi(cr, 430, 1150, .75, "susto", (-.6, -.9), t, mi=(-200, -440), md=(130, -250), gi="señala", ai=-2.2)
        for i in range(8): f = (lt * .5 + i / 8) % 1; linea(cr, [(-100 + 1300 * f, 1350 + i * 60), (-20 + 1300 * f, 1350 + i * 60)], 10, BLANCO, .5)
    calendario(cr, 900, 330, 1496, .55, .1)

@e_
def polvo(cr, t, lt, d):
    """2019: en la tele, Betelgeuse se apaga y el rótulo grita «¿VA A ESTALLAR?»; dumi en el sofá con palomitas que salen volando."""
    dim = ramp(lt, .2, d * .7)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        grad(cr, 0, 1240, (110, 50, 170), (190, 80, 180), (255, 140, 160)); [(cr.rectangle(i * 120, 0, 54, 1240), plano(cr, BLANCO, 0, .05)) for i in range(10)]
        cr.rectangle(-W, 1240, 3 * W, H); vol(cr, (90, 60, 140), 9, som=0, brillo=False)
        cr.save(); cr.translate(0, -120); caja(cr, 140, 380, 800, 560, 40); vol(cr, (50, 40, 70), 12); caja(cr, 180, 420, 720, 470, 20); plano(cr, (20, 10, 60), 6)
        cr.save(); caja(cr, 180, 420, 720, 470, 20); cr.clip(); espacio(cr, (20, 10, 70), (60, 20, 110), (120, 40, 140), 2)
        betel(cr, 540, 640, 150, "susto", t, (0, 0), mez(ROJIZA, (120, 90, 110), dim))
        caja(cr, 180, 800, 720, 90, 0); plano(cr, ROJO); texto(cr, "¿VA A ESTALLAR?", 540, 845, 54, "simulacro", BLANCO, fondo=.03)
        cr.restore()
        caja(cr, 500, 940, 80, 180, 10); vol(cr, (50, 40, 70), 8); cr.restore()
        caja(cr, 60, 1210, 960, 200, 60); vol(cr, (40, 150, 200), 10)
        dumi(cr, 540, 1480, 1.05, "panico" if dim > .4 else "normal", (0, -.6), t, mi=(-140, -280), md=(160, -330 + 20 * math.sin(lt * 10)), gd="agarra")
        bx, by = 540 + 1.05 * 160, 1480 - 1.05 * 330; poli(cr, [(bx - 50, by - 60), (bx + 50, by - 60), (bx + 35, by + 40), (bx - 35, by + 40)]); vol(cr, (240, 60, 60), 7)
        for i in range(7): f = ramp(lt, d * .45 + i * .05, d * .9); px, py = bx + (i - 3) * 60 * f, by - 70 - 400 * f + 500 * f * f; elipse(cr, px, py, 20, 16); vol(cr, (255, 246, 210), 5)
    rotulo(cr, "2019", 540, 215, 100, "simulacro", -.03, (lt - .4) / .35)

@e_
def nube(cr, t, lt, d):
    """La explicación: Betelgeuse estornuda una nube de polvo que le tapa media cara; dumi astronauta se abanica con un mapa."""
    k = ramp(lt, .4, d * .7)
    with camara(cr, 1.05, 540, 900, .02 * math.sin(lt * 2)):
        capa(cr, espacio, (40, 14, 110), (140, 50, 190), (255, 130, 160), 8)
        betel(cr, 470, 820, 300, "asco" if lt > .3 else "normal", t, (.6, .4))
        for i in range(11):
            a = -.4 + i * .09; r = 240 + 360 * k * (1 + .2 * (i % 3)); q = 60 + 80 * k
            elipse(cr, 470 + math.cos(a) * r * .9, 900 + math.sin(a) * r * .4 + 100, q, q * .8); vol(cr, (150, 120, 130), 6, d=.2)
        with en(cr, 860, 1380 + 20 * math.sin(lt * 1.7), 1, .1 * math.sin(lt)):
            dumi(cr, 0, 0, .85, "asco", (-.8, -.2), t, traje="astro", casco=True, sombra_=False, md=(180, -380 + 60 * math.sin(lt * 14)), mi=(-150, -250))
    rotulo(cr, "POLVO", 540, 300, 120, "simulacro", .03, (lt - .4) / .35)

@e_
def cuando(cr, t, lt, d):
    """¿Cuándo? Un reloj de arena con 100.000 años de arena… y, al girar la cámara, un rayo de luz que ya viene de camino hacia la Tierra. dumi se encoge de hombros."""
    two = lt > d * .5
    with camara(cr, 1.05, 540, 1000):
        capa(cr, espacio, (30, 14, 100), (100, 40, 170), (230, 100, 160), 4, dx=-40 * lt)
        if not two:
            with en(cr, 600, 860, 1, .05 * math.sin(lt * 2)):
                for s in (-1, 1): caja(cr, -260, s * 380 - 30, 520, 60, 20); vol(cr, MADERA, 9)
                cr.move_to(-200, -350); cr.curve_to(-200, -80, -30, -40, -30, 0); cr.curve_to(-30, 40, -200, 80, -200, 350); cr.line_to(200, 350); cr.curve_to(200, 80, 30, 40, 30, 0); cr.curve_to(30, -40, 200, -80, 200, -350); cr.close_path(); col(cr, (200, 230, 255), .35); cr.fill_preserve(); col(cr, INK); cr.set_line_width(12); cr.stroke()
                poli(cr, [(-170, -300), (170, -300), (30, -20), (-30, -20)]); vol(cr, (255, 200, 90), 6); poli(cr, [(-190, 340), (190, 340), (0, 200)]); vol(cr, (255, 200, 90), 6); linea(cr, [(0, -20), (0, 200)], 6, (255, 200, 90))
            texto(cr, "100.000 AÑOS", 600, 300, 80, "simulacro", AMARILLO)
        else:
            q = ramp(lt, d * .5, d); betel(cr, 150, 420, 80, "picaro", t, (1, .6)); x = lerp(260, 820, q)
            for i in range(6): linea(cr, [(230, 460), (x - 20 * i, 460 + (x - 230) * .45)], 30 - 4 * i, (255, 250, 220), .5)
            halo(cr, x, 460 + (x - 230) * .45, 120, (255, 250, 220), .9); tierra(cr, 900, 840, 90, t * .4)
        dumi(cr, 300, 1450, 1.1, "duda", (.4, -.5), t, mi=(-220, -420 - 30 * abs(math.sin(lt * 3))), md=(220, -420 - 30 * abs(math.sin(lt * 3))), gi="abierta", gd="abierta")

@e_
def proximo(cr, t, lt, d):
    """El anzuelo: donde estaba la Luna aparece un magnetar con líneas de campo; el móvil de dumi sale volando hacia él."""
    k = ramp(lt, .2, d * .8)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 900, .015 * math.sin(lt * 9)):
        capa(cr, noche)
        for i in range(6): a = 120 + i * 70; cr.new_path(); elipse(cr, 700, 560, a, a * 1.6); col(cr, (120, 230, 255), .5 - .06 * i); cr.set_line_width(8); cr.stroke()
        halo(cr, 700, 560, 260, (140, 220, 255), .9); elipse(cr, 700, 560, 60, 60); vol(cr, (180, 240, 255), 8); ojos(cr, 700, 550, 16, "enfado", (-.5, .6), t, (180, 240, 255))
        baranda(cr, 1290)
        dumi(cr, 340, 1420, 1.15, "panico", (.7, -.8), t, mi=(-160, -330), md=(200 + 60 * k, -400 - 60 * k), gd="abierta")
        px, py = lerp(560, 690, k), lerp(980, 620, k)
        with en(cr, px, py, 1 - .5 * k, k * 6): caja(cr, -40, -70, 80, 140, 16); vol(cr, (60, 60, 90), 7); caja(cr, -30, -56, 60, 110, 8); plano(cr, (120, 200, 255))
    rotulo(cr, "MAGNETAR", 540, 300, 110, "simulacro", -.03, (lt - .3) / .35)

@e_
def final(cr, t, lt, d):
    """Cierre que enlaza con el gancho: el mismo balcón, Orión tranquilo y Betelgeuse roja; dumi y la vecina miran al hombro… y algo parpadea."""
    with camara(cr, 1.02 + .05 * ease(lt / d), 540, 800):
        capa(cr, noche, dx=-6 * lt)
        bx, by = orion(cr, 640, 620, 1.05, t, bet=False); r = 20 + 6 * math.sin(lt * 7) + 30 * ramp(lt, d * .7, d)
        halo(cr, bx, by, r * 5, (255, 130, 60), .8); elipse(cr, bx, by, r, r); plano(cr, (255, 140, 70))
        baranda(cr, 1290); maceta(cr, 120, 1290, .9, t)
        dumi(cr, 430, 1420, 1.15, "normal" if lt < d * .7 else "susto", (.6, -.9), t, mi=(-150, -300), md=(170, -330))
        persona(cr, 880, 1420, 1.0, "normal", (-.3, -.9), t, mi=(-170, -290), md=(120, -250), **VEC)
        perro(cr, 690, 1440, .6, t, "duda", (-.3, -1), True)
