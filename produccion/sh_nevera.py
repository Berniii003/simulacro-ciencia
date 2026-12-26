"""Escenas del Short Y15: ¿y si guardaras un trozo de estrella de neutrones en la nevera? (estilo VIVO, ver ESTILO.md)
El trozo es un cubito azul con cara que solo quiere crecer. dumi busca algo que lo apriete, cada vez más bestia; el vecino (calvo, bigote, bata amarilla) ayuda."""
import os, math
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["simulacro"]
from vivo_demo import tierra, ciudad

NAME = "Y15_nevera"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y15_nevera_voz.json"
HOOK = "¿Y SI GUARDARAS UNA ESTRELLA DE NEUTRONES EN LA NEVERA?"
ACCENT = ("NEVERA", "AZÚCAR", "MONTAÑA", "CADUCA", "DIEZ", "CRECER", "GRAVEDAD", "NADIE", "IGUAL", "APRETUJADO", "OLLA", "MAR", "MIL", "TIERRA", "TRES", "SOL", "CORTO", "BILLONES", "PUERTA", "REVIENTA", "PETARDO", "SUELTOS", "MITAD", "NÚCLEO", "ESTRELLA", "FRÍO")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: LA PRÓXIMA SIMULACIÓN"
ROOT = 52.0
VIVO = True
SFX = dict(terron="hit", etiqueta="pop", crecer="whoosh", aplasta="whoosh", congela="pop", cero="hit", olla="pop", mar="whoosh", nucleo="whoosh", sol="whoosh", corto="whoosh",
           puerta="hit", revienta="boom", sueltos="pop", mitad="pop", tuyos="whoosh", guardar="pop", final="whoosh")
e_ = esc(globals())
VEC = dict(peinado="calvo", pelo=(120, 70, 40), bigote=True, ropa=(255, 200, 60))
CIAN = (120, 220, 255); LILA = (170, 140, 255); LUZ = (255, 236, 130)

# ---------- objetos de este vídeo ----------
def trozo(cr, x, y, s, expr="picaro", t=0.0, a=0.0, mira=(0, 0), h=0.0, brillo=.7):
    """El cubito de estrella. (x, y) = centro de la base, s = lado. h = 0–1: lo hinchado que está."""
    if brillo: halo(cr, x, y - s * .5, s * (1.5 + .5 * h), CIAN, brillo)
    with en(cr, x, y, 1, a):
        b = s * (.16 + .22 * h); q = s * .26; w = s / 2
        poli(cr, [(-w, -s), (-w + q, -s - q), (w + q, -s - q), (w, -s)]); vol(cr, (214, 246, 255), max(6, s * .04))
        poli(cr, [(w, -s), (w + q, -s - q), (w + q, -q), (w, 0)]); vol(cr, (60, 140, 230), max(6, s * .04))
        cr.move_to(-w, 0); cr.curve_to(-w - b * h, -s * .3, -w - b * h, -s * .7, -w, -s); cr.curve_to(-s * .2, -s - b * h, s * .2, -s - b * h, w, -s); cr.curve_to(w + b * h, -s * .7, w + b * h, -s * .3, w, 0); cr.close_path(); vol(cr, CIAN, max(7, s * .045))
        for i, (u, v) in enumerate(((-.36, -.86), (.34, -.2), (-.3, -.14), (.38, -.82))): caja(cr, u * s - s * .04, v * s - s * .04, s * .08, s * .08, 3); plano(cr, BLANCO, 0, .8)
        ojos(cr, 0, -s * .6, s * .15, expr, mira, t, CIAN); boca(cr, 0, -s * .27, s * .17, expr, t); rubor(cr, 0, -s * .36, s * .34) if s > 170 and expr not in ("susto", "panico") else None
def bolita(cr, x, y, r, tipo="n", expr="normal", t=0.0, mira=(0, 0)):
    """n = neutrón (lila), p = protón (rojo, +), e = electrón (amarillo, −)."""
    c = {"n": LILA, "p": (255, 90, 100), "e": (255, 214, 50)}[tipo]; elipse(cr, x, y, r, r); vol(cr, c, max(5, r * .1), d=.18)
    if tipo == "e": linea(cr, [(x - r * .5, y), (x + r * .5, y)], r * .3); return
    ojos(cr, x, y - r * .14, r * .26, expr, mira, t, c); boca(cr, x, y + r * .42, r * .24, expr, t)
def comida(cr, x, y, e=1.0):
    with en(cr, x, y, e): caja(cr, -150, -150, 80, 150, 10); vol(cr, (60, 140, 250), 7); caja(cr, -50, -90, 60, 90, 10); vol(cr, (230, 50, 90), 7); poli(cr, [(40, 0), (150, 0), (150, -80)]); vol(cr, (255, 200, 60), 7)
def frigo(cr, x, y, e=1.0, k=0.0, t=0.0, bulto=0.0, tr=None):
    """Nevera roja. (x, y) = centro de la base. k = 0–1 puerta abierta (bisagra a la derecha) · bulto = puerta hinchada · tr(cr) dibuja en la balda central (origen = la balda)."""
    with en(cr, x, y, e):
        sombra(cr, 0, 10, 330); [(caja(cr, q - 30, -20, 60, 34, 8), vol(cr, (60, 50, 80), 6)) for q in (-170, 170)]
        caja(cr, -240, -1010, 480, 1000, 46); vol(cr, (230, 50, 80), 13)
        if k > .02:
            caja(cr, -200, -970, 400, 920, 26); vol(cr, (214, 246, 255), 10, som=.2, brillo=False); halo(cr, 0, -760, 420, (255, 252, 210), .6)
            for q in (-690, -400, -170): caja(cr, -198, q, 396, 20, 6); vol(cr, (150, 210, 250), 6)
            comida(cr, 0, -690, 1.0); [huevo(cr, -140 + 70 * i, -196, 26) for i in range(5)]; caja(cr, -180, -140, 360, 80, 14); vol(cr, (130, 200, 250), 7)
            if tr: cr.save(); cr.translate(0, -402); tr(cr); cr.restore()
            w = 330 * k; poli(cr, [(238, -1000), (238 + w, -1050), (238 + w, 40), (238, -20)]); vol(cr, (250, 90, 110), 12); poli(cr, [(262, -940), (238 + w * .9, -978), (238 + w * .9, -30), (262, -80)]); vol(cr, (255, 226, 230), 8)
            [(poli(cr, [(258, -q), (238 + w * .92, -q - 14), (238 + w * .92, -q + 56), (258, -q + 60)]), vol(cr, (255, 170, 180), 7)) for q in (720, 420)]
            caja(cr, 290, -800, 60, 84, 10); vol(cr, (255, 200, 60), 7); caja(cr, 380, -500, 60, 84, 10); vol(cr, (90, 200, 100), 7)
        else:
            b = 90 * bulto; cr.move_to(-226, -990); cr.curve_to(-80, -990 - b, 80, -990 - b, 226, -990); cr.curve_to(226 + b, -700, 226 + b, -300, 226, -30); cr.curve_to(80, -30 + b * .3, -80, -30 + b * .3, -226, -30); cr.curve_to(-226 - b, -300, -226 - b, -700, -226, -990); cr.close_path(); vol(cr, (246, 80, 104), 12)
            caja(cr, -196, -640, 32, 220, 16); vol(cr, BLANCO, 8); caja(cr, -40, -830, 150, 120, 8); vol(cr, AMARILLO, 7); linea(cr, [(-14, -790), (80, -790)], 7); linea(cr, [(-14, -756), (54, -756)], 7); elipse(cr, 34, -834, 17, 17); vol(cr, CIELO, 6)
            if bulto: [(linea(cr, [(q, r), (q * 1.32, r + 26 * math.sin(t * 30 + q))], 22, CIAN), linea(cr, [(q, r), (q * 1.3, r)], 9, BLANCO)) for q in (-262 - b * .5, 262 + b * .5) for r in (-860, -560, -240)]
def guante(cr, x, y, a, e=1.0, k=0.0):
    """Mano gigante de la gravedad que empuja hacia (cos a, sin a)."""
    with en(cr, x + math.cos(a) * k, y + math.sin(a) * k, e, a): caja(cr, -190, -44, 150, 88, 20); vol(cr, MORADO, 11); caja(cr, -62, -62, 44, 124, 14); vol(cr, AMARILLO, 9); mano(cr, 10, 0, 0, "abierta", BLANCO, 1.7)
def estrella(cr, x, y, r, expr, t, mira=(0, 0)):
    halo(cr, x, y, r * 1.9, CIAN, .8); elipse(cr, x, y, r, r); vol(cr, (206, 236, 255), max(9, r * .045), d=.15)
    for a in (-.5, .3, 1.1): cr.new_path(); cr.arc(x, y, r * .86, a, a + .4); col(cr, (90, 150, 230), .7); cr.set_line_width(r * .05); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    if expr: ojos(cr, x, y - r * .38, r * .17, expr, mira, t, (206, 236, 255)); boca(cr, x, y - r * .02, r * .16, expr, t)
def explota(cr, x, y, r, c, n=14, a=0.0, dent=.62):
    poli(cr, [(x + math.cos(a + TAU * i / (2 * n)) * r * (1 if i % 2 == 0 else dent) * (1 + .1 * math.sin(i * 7)), y + math.sin(a + TAU * i / (2 * n)) * r * (1 if i % 2 == 0 else dent) * (1 + .1 * math.sin(i * 7))) for i in range(2 * n)]); vol(cr, c, 12, d=.05)
def etiqueta_(cr, x, y, e, a, l1, l2):
    with en(cr, x, y, e, a): linea(cr, [(-190, 0), (-250, -40), (-300, -10)], 9, curva=True); poli(cr, [(-210, 0), (-160, -90), (230, -90), (230, 90), (-160, 90)]); vol(cr, (255, 250, 230), 10); elipse(cr, -168, 0, 17, 17); vol(cr, METAL, 6); texto(cr, l1, 36, -38, 58, "simulacro", INK, borde=0, fondo=0, maxw=340); texto(cr, l2, 36, 34, 82, "simulacro", ROJO, borde=0, fondo=0, maxw=340)
def dino(cr, x, y, e, expr, t, ex=1):
    G = (90, 200, 90)
    with en(cr, x, y, e, .03 * math.sin(t * 5), ex):
        sombra(cr, 0, 4, 210); suave(cr, [(-60, -170), (-200, -120), (-330, -40), (-210, -30), (-60, -50)]); vol(cr, G, 9); [(caja(cr, q, -110, 74, 112, 24), vol(cr, G, 9)) for q in (-86, 24)]
        suave(cr, [(-110, -60), (-120, -220), (-50, -330), (70, -330), (120, -200), (100, -60)]); vol(cr, G, 10); elipse(cr, 20, -150, 62, 84); vol(cr, (220, 240, 150), 6, som=0)
        suave(cr, [(-90, -330), (-80, -480), (40, -520), (190, -480), (230, -400), (180, -330), (40, -310)]); vol(cr, G, 10); [(poli(cr, [(-100 - 6 * i, -470 + 78 * i), (-150 - 6 * i, -440 + 78 * i), (-104, -410 + 78 * i)]), vol(cr, NARANJA, 6)) for i in range(4)]
        ojos(cr, 60, -440, 32, expr, (.5, .2), t, G); boca(cr, 140, -368, 32, expr, t); tubo(cr, [(90, -250), (140, -240), (176, -270)], 26, G, 7)

# ---------- escenas ----------
@e_
def nevera(cr, t, lt, d):
    """Gancho: la nevera abierta y el cubito azul brillando dentro, empujando los huevos; después, primer plano entre baldas."""
    c = d * .56
    if lt < c:
        with camara(cr, 1.05 + .1 * ease(lt / c), 640, 1000):
            capa(cr, cocina_menta, 1290, dx=-6 * lt); g = 1 + .05 * math.sin(lt * 14)
            frigo(cr, 690, 1400, 1.0, .75, t, tr=lambda cr: trozo(cr, -10, 0, 170 * g, "picaro", t, .04 * math.sin(lt * 18), (-.7, 0)))
            dumi(cr, 235, 1490, 1.1, "duda" if lt < .8 else "susto", (.9, -.3), t, mi=(-140, -260 - 180 * ramp(lt, .8, 1.1)), md=(190, -400), incl=.06)
    else:
        q = lt - c
        with camara(cr, 1.04 + .08 * ease(q / (d - c)), 540, 1050):
            capa(cr, dentro_nevera, dx=8 * q); s = 330 + 26 * math.sin(q * 9)
            for i, x in enumerate((90, 220, 880, 1000)): z = 8 * math.sin(q * 30 + i); huevo(cr, x + z, 1180, 58); ojos(cr, x + z, 1160, 17, "panico", (.8 if x < 540 else -.8, 0), t, (255, 226, 190)); boca(cr, x + z, 1208, 15, "panico", t)
            trozo(cr, 540, 1240, s, "feliz" if q < .7 else "picaro", t, h=.3 + .3 * math.sin(q * 9)); tiembla(cr, 540, 1080, 250, -.4, .4); tiembla(cr, 540, 1080, 250, TAU / 2 - .4, TAU / 2 + .4)

def balanza(cr, x, y, a, izq, der):
    sombra(cr, x, y + 6, 260); poli(cr, [(x - 130, y), (x - 34, y - 60), (x + 34, y - 60), (x + 130, y)]); vol(cr, (255, 180, 40), 10); caja(cr, x - 20, y - 650, 40, 610, 14); vol(cr, (255, 200, 60), 10)
    L = 330; p = lambda s: (x + s * L * math.cos(a), y - 650 + s * L * math.sin(a)); linea(cr, [p(-1), p(1)], 44); linea(cr, [p(-1), p(1)], 26, (255, 214, 80)); elipse(cr, x, y - 650, 36, 36); vol(cr, ROJO, 9)
    for s, f in ((-1, izq), (1, der)):
        u, v = p(s); [linea(cr, [(u, v), (u + k * 150, v + 230)], 7) for k in (-1, 1)]; cr.move_to(u - 176, v + 226); cr.curve_to(u - 130, v + 320, u + 130, v + 320, u + 176, v + 226); cr.close_path(); vol(cr, (255, 200, 60), 10); cr.save(); cr.translate(u, v + 230); f(cr); cr.restore()
def montana(cr, t, expr):
    poli(cr, [(-190, 0), (-90, -190), (-50, -160), (20, -320), (90, -170), (120, -200), (190, 0)]); vol(cr, (130, 110, 190), 10); poli(cr, [(-28, -210), (20, -320), (66, -220), (34, -190), (14, -220), (-8, -186)]); vol(cr, BLANCO, 7); ojos(cr, 10, -120, 32, expr, (-.9, .2), t, (130, 110, 190)); boca(cr, 10, -50, 30, expr, t)

@e_
def terron(cr, t, lt, d):
    """Balanza gigante en la calle: el cubito contra una montaña con cara. Quedan igualados."""
    k = ease((lt - .5) / 1.0); a = lerp(.24, 0, k) + .03 * math.sin(lt * 5) * k
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 950):
        capa(cr, ciudad, 1240, dx=10 * lt)
        balanza(cr, 540, 1410, a, lambda cr: trozo(cr, 0, 0, 104, "chulo", t, mira=(.6, 0)), lambda cr: cr.scale(.95, .95) or montana(cr, t, "normal" if lt < 1 else "susto"))
        dumi(cr, 190, 1530, .66, "normal" if lt < 1.4 else "susto", (.5, -.7), t, mi=(-140, -250), md=(200, -470), gd="señala"); auto(cr, 900, 1500, .62, ROJO, 0)
    rotulo(cr, "MIL MILLONES DE t", 540, 290, 104, "simulacro", -.03, (lt - d * .52) / .35, maxw=900)

@e_
def etiqueta(cr, t, lt, d):
    """Dentro de la nevera: dumi asoma la cabeza y lee la etiqueta; un temporizador de cocina ya corre."""
    with camara(cr, 1.03 + .09 * ease(lt / d), 600, 1000):
        capa(cr, dentro_nevera, dx=-9 * lt); trozo(cr, 330, 1240, 300, "picaro", t, .03 * math.sin(lt * 10), (.5, -.2), .2)
        etiqueta_(cr, 720, 830 + 8 * math.sin(lt * 4), 1.18, .07 * math.sin(lt * 3), "CADUCA EN", "10 MIN")
        with en(cr, 640 + 4 * math.sin(lt * 60), 1156, .95): elipse(cr, 0, 0, 86, 86); vol(cr, (240, 60, 70), 10); elipse(cr, 0, 6, 60, 60); vol(cr, BLANCO, 7); linea(cr, [(0, 6), (44 * math.sin(lt * 4), 6 - 44 * math.cos(lt * 4))], 10); caja(cr, -14, -112, 28, 30, 8); vol(cr, METAL, 6)
        dumi(cr, 915, 1850, 1.12, "duda" if lt < d * .5 else "panico", (-.7, -.5), t, mi=(-170, -330), md=(140, -300), gi="señala", ai=-2.4, sombra_=False, gc=-.1)

@e_
def crecer(cr, t, lt, d):
    """dumi se sienta encima del cubito para que no crezca; el cubito lo levanta hasta el techo."""
    k = ramp(lt, d * .42, d); s = lerp(210, 520, k) + 14 * math.sin(lt * 16)
    with camara(cr, 1.04 + .03 * lt / d, 540, 1000):
        capa(cr, cocina_menta, 1290, dx=5 * lt); trozo(cr, 560, 1450, s, "picaro" if k < .3 else "feliz", t, .02 * math.sin(lt * 20), (0, -.6), .3 + .5 * k); tiembla(cr, 560, 1450 - s / 2, s * .78, -.4, .4); tiembla(cr, 560, 1450 - s / 2, s * .78, TAU / 2 - .4, TAU / 2 + .4)
        y = 1450 - s * 1.12; dumi(cr, 590, y + 120, .88, "normal" if k < .1 else "panico", (-.2, .8), t, cad=(0, -150), pi=(lerp(-205, -130, k), lerp(60, 0, k)), pd=(lerp(205, 130, k), lerp(60, 0, k)), mi=(-190, -200 - 260 * k), md=(190, -200 - 260 * k), sombra_=False)
        gotas(cr, 590, y - 370, lt, 4, .9) if k > .2 else None
    rotulo(cr, "¡QUIERE CRECER!", 540, 260, 108, "simulacro", -.03, (lt - d * .55) / .3, maxw=900)

@e_
def aplasta(cr, t, lt, d):
    """En su estrella, manos enormes de gravedad lo aprietan por todos lados. Corte: en la nevera, nadie; silba."""
    c = d * .6
    if lt < c:
        p = 26 * abs(math.sin(lt * 7))
        with camara(cr, 1.03 + .06 * lt / c, 540, 860):
            capa(cr, espacio, (20, 20, 110), (90, 40, 190), (240, 90, 180), 71, dx=-10 * lt); estrella(cr, 540, 800, 370, None, t)
            for i in range(6): a = TAU * i / 6 + .5; guante(cr, 540 + math.cos(a) * 275, 800 + math.sin(a) * 275, a + TAU / 2, .8, p)
            q = 1 - .05 * abs(math.sin(lt * 7)); trozo(cr, 526, 810 + 90 * q, 180 * q, "agotado", t)
            dumi(cr, 800, 1510, .6, "susto", (-.6, -.8), t, traje="astro", casco=True, mi=(-180, -430), md=(150, -260), gi="señala", sombra_=False)
        rotulo(cr, "GRAVEDAD", 540, 250, 120, "simulacro", .02, (lt - .7) / .3)
    else:
        q = lt - c
        with camara(cr, 1.04 + .06 * q, 540, 1000):
            capa(cr, dentro_nevera, dx=8 * q); trozo(cr, 540, 1240, 300 + 70 * ease(q / (d - c)), "feliz" if q > .4 else "chulo", t, .05 * math.sin(q * 9), h=.5)
            huevo(cr, 170, 1180, 58); ojos(cr, 170, 1160, 18, "susto", (.8, 0), t); huevo(cr, 930, 1180, 58); ojos(cr, 930, 1160, 18, "susto", (-.8, 0), t)
        bocadillo(cr, "¡LIBRE!", 540, 690, 110, q / .25, (0, 130))

@e_
def congela(cr, t, lt, d):
    """dumi, con bufanda y tiritando, lo mete en el congelador. Al cubito le da igual."""
    f = 5 * math.sin(lt * 50)
    with camara(cr, 1.04 + .07 * ease(lt / d), 560, 1050):
        capa(cr, congelador, dx=-8 * lt); caja(cr, 520, 1010, 330, 380, 26); col(cr, (170, 230, 255), .55); cr.fill(); trozo(cr, 670, 1360, 240, "chulo", t, mira=(-.7, 0), h=.2)
        caja(cr, 520, 1010, 330, 380, 26); col(cr, (200, 240, 255), .35); cr.fill_preserve(); plano_borde(cr, 11); linea(cr, [(560, 1050), (560, 1200)], 16, BLANCO, .9)
        dumi(cr, 270 + f, 1500, 1.12, "agotado" if lt < d * .5 else "duda", (.8, 0), t, mi=(-60, -300), md=(70, -330), codos=(1, -1)); y = 1500 - 1.12 * 432
        for q in (0, 1): suave(cr, [(170 + f + 0, y - 14 + 26 * q), (270 + f, y + 14 + 26 * q), (372 + f, y - 14 + 26 * q), (372 + f, y + 22 + 26 * q), (270 + f, y + 50 + 26 * q), (170 + f, y + 22 + 26 * q)]); vol(cr, (ROJO, (60, 200, 220))[q], 8)
        [(elipse(cr, 400 + 90 * ((lt * .8 + i / 3) % 1), 870 - 50 * ((lt * .8 + i / 3) % 1), 26 + 26 * ((lt * .8 + i / 3) % 1), 22), plano(cr, BLANCO, 0, .7 * (1 - (lt * .8 + i / 3) % 1))) for i in range(3)]
    bocadillo(cr, "ME DA IGUAL", 640, 780, 84, (lt - d * .42) / .25, (30, 170))

@e_
def cero(cr, t, lt, d):
    """Dentro del cubito: neutrones apretados como en el metro en hora punta, a −273 °C, con un termómetro congelado; dumi, atrapado en medio."""
    p = 9 * math.sin(lt * 13)
    with camara(cr, 1.06 + .08 * ease(lt / d), 540, 950, .008 * math.sin(lt * 21)):
        capa(cr, congelador, dx=6 * lt); caja(cr, 60, 480, 960, 990, 60); vol(cr, (70, 60, 190), 16)
        cr.save(); caja(cr, 74, 494, 932, 962, 50); cr.clip(); E = ("enfado", "agotado", "asco", "panico", "susto")
        for j in range(6):
            for i in range(6):
                x, y = 90 + i * 180 + 90 * (j % 2) + p * math.sin(i * 2 + j), 560 + j * 166 + p * math.cos(i + j * 3)
                if not (j in (2, 3) and 420 < x < 660): bolita(cr, x, y, 100, "n", E[(i * 3 + j * 2) % 5], t, (math.sin(i + j), math.cos(i * j)))
        cr.save(); dumi(cr, 540 + p, 1480, 1.05, "agotado", (0, -.3), t, mi=(-90, -470), md=(90, -470), codos=(1, -1), sombra_=False); cr.restore()
        for i, x in enumerate((130, 330, 760, 960)): bolita(cr, x + p, 1400 - 30 * (i % 2), 112, "n", E[i], t, (0, -.5))
        cr.restore(); caja(cr, 60, 480, 960, 990, 60); plano_borde(cr, 16)
    rotulo(cr, "−273 °C", 540, 300, 140, "simulacro", -.03, (lt - .4) / .3)

@e_
def olla(cr, t, lt, d):
    """La olla a presión hierve; el cubito levanta la tapa como si fuera un sombrero."""
    k = ramp(lt, d * .45, d * .7); j = 5 * math.sin(lt * 45)
    with camara(cr, 1.05 + .06 * ease(lt / d), 600, 1050):
        capa(cr, cocina_menta, 1290, (255, 170, 70), dx=-7 * lt); caja(cr, 420, 1360, 620, 300, 14); vol(cr, (90, 84, 120), 11); [(elipse(cr, 500 + i * 150, 1440, 26, 26), vol(cr, BLANCO, 7)) for i in range(4)]
        for i in range(7): h = 46 + 24 * math.sin(lt * 22 + i * 2); poli(cr, [(560 + i * 56, 1360), (584 + i * 56, 1360 - h), (608 + i * 56, 1360)]); vol(cr, (60, 150, 255), 6)
        with en(cr, 730 + j, 1310): trozo(cr, -10, -150, 290, "chulo", t, h=.2, mira=(-.6, 0)) if k > 0 else None; caja(cr, -230, -290, 460, 290, 40); vol(cr, METAL, 12); [(caja(cr, s * 262 - 40, -210, 80, 44, 16), vol(cr, (50, 44, 70), 9)) for s in (-1, 1)]; caja(cr, -150, -190, 300, 90, 14); vol(cr, (255, 210, 60), 8); texto(cr, "PRESIÓN", 0, -145, 56, "simulacro", ROJO, borde=0, fondo=0)
        with en(cr, 730 + j, 1020 - 260 * k, 1, -.22 * k): cr.move_to(-240, 16); cr.curve_to(-220, -120, 220, -120, 240, 16); cr.close_path(); vol(cr, cla(METAL, .2), 11); caja(cr, -44, -130, 88, 50, 16); vol(cr, ROJO, 9)
        for i in range(4): f = (lt * 1.6 + i / 4) % 1; elipse(cr, 960 + 70 * f, 960 - 330 * f, 30 + 54 * f, 26 + 44 * f); vol(cr, BLANCO, 6, som=.1) if f < .8 else cr.new_path()
        dumi(cr, 220, 1500, 1.1, "feliz" if k < .2 else "susto", (.8, -.2), t, mi=(-140, -260), md=(180, -380 - 80 * k)); gotas(cr, 220, 880, lt, 3, 1) if k > .2 else None

@e_
def mar(cr, t, lt, d):
    """Fosa oceánica: un submarino se arruga como una lata; el cubito toma el sol en una hamaca."""
    k = ease((lt - .5) / 1.4)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000, .008 * math.sin(lt * 3)):
        capa(cr, fondo_marino, .62, 81, dx=-14 * lt)
        with en(cr, 330, 640 + 20 * math.sin(lt * 2), 1, -.06): cr.scale(1 + .06 * k, 1 - .42 * k); elipse(cr, 0, 0, 230, 120); vol(cr, (255, 200, 40), 12); caja(cr, -50, -190, 100, 90, 16); vol(cr, (255, 170, 30), 10); [(elipse(cr, q, -6, 34, 34), vol(cr, CIELO, 9)) for q in (-110, 0, 110)]; [linea(cr, [(q, -96), (q + 26, -40), (q - 14, 20), (q + 20, 90)], 8, a=k) for q in (-60, 62)]
        for i in range(8): x = 60 + i * 140; y = 500 + 60 * (i % 2) + 50 * abs(math.sin(lt * 4 + i)); flecha(cr, x, y - 120, x, y, 0, 24, CIELO)
        linea(cr, [(560, 1330), (1000, 1210)], 40); linea(cr, [(560, 1330), (1000, 1210)], 24, (255, 90, 130)); [linea(cr, [(q, 1300 - 20 * r), (q + 20, 1450)], 20, MADERA) for q, r in ((640, 0), (920, 3))]
        trozo(cr, 770, 1270, 220, "chulo", t, -.27, h=.2, mira=(-.4, 0)); caja(cr, 676, 1112, 74, 40, 12); caja(cr, 766, 1088, 74, 40, 12); plano(cr, INK)
        dumi(cr, 260, 1500, .98, "panico", (.7, -.2), t, traje="astro", casco=True, mi=(-120, -440), md=(120, -440), codos=(-1, 1)); [(elipse(cr, 330 + 14 * math.sin(lt * 5 + i), 900 - 420 * ((lt * .5 + i / 5) % 1), 12 + 3 * i, 12 + 3 * i), col(cr, BLANCO, .8), cr.set_line_width(5), cr.stroke()) for i in range(5)]
    rotulo(cr, "× 1.000", 540, 290, 140, "simulacro", .02, (lt - d * .5) / .3)

@e_
def nucleo(cr, t, lt, d):
    """El centro de la Tierra: dumi llega en una tuneladora y apoya el cubito en el núcleo; el núcleo suda."""
    with camara(cr, 1.04 + .07 * ease(lt / d), 540, 1050, .006 * math.sin(lt * 44)):
        capa(cr, centro_tierra, dy=8 * math.sin(lt * 4))
        with en(cr, 230, 1010 + 6 * math.sin(lt * 40), 1.05, .45): caja(cr, -210, -120, 290, 240, 40); vol(cr, (90, 110, 230), 12); poli(cr, [(80, -120), (290, 0), (80, 120)]); vol(cr, METAL, 11); [linea(cr, [(80 + 52 * i + (lt * 200) % 50, -110 + 30 * i), (100 + 52 * i, 100 - 28 * i)], 9) for i in range(3)]; elipse(cr, -70, -20, 66, 66); vol(cr, CIELO, 10)
        a = lt * 7; trozo(cr, 800, 1370, 230, "feliz", t, .1 * math.sin(a), h=.3); dumi(cr, 480, 1400, .82, "agotado" if lt < 1.5 else "susto", (.8, 0), t, mi=(-160, -330), md=(180, -330)); gotas(cr, 480, 930, lt, 4, 1)
        for i in range(5): x = 620 + 90 * i; flecha(cr, x, 760 + 24 * math.sin(lt * 9 + i), x + 6, 960 + 24 * math.sin(lt * 9 + i), 0, 30, (255, 240, 150))
    rotulo(cr, "× 3 MILLONES", 540, 290, 124, "simulacro", -.02, (lt - d * .48) / .3, maxw=900)

@e_
def sol(cr, t, lt, d):
    """El centro del Sol: el Sol abraza al cubito con todas sus fuerzas, rojo del esfuerzo; dumi con gafas de sol."""
    p = abs(math.sin(lt * 6)); C = mez((255, 200, 50), (255, 90, 60), .3 + .5 * ease(lt / d))
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 950, .008 * math.sin(lt * 40)):
        capa(cr, centro_sol, dx=10 * math.sin(lt * 2)); rayos(cr, 560, 860, (255, 250, 200), .25, 16, lt * .3)
        elipse(cr, 580, 800, 330, 320); vol(cr, C, 13); ojos(cr, 580, 700, 56, "enfado", (0, .7), t, C); boca(cr, 580, 830, 60, "dientes", t)
        trozo(cr, 565, 1210, 250 - 12 * p, "feliz", t, h=.4)
        for s in (-1, 1): X = 575 + s * (175 - 18 * p); tubo(cr, [(580 + s * 290, 900), (580 + s * 370, 1060), (X + s * 40, 1110)], 62, C, 10); mano(cr, X + s * 14, 1110, TAU / 2 if s > 0 else 0, "abierta", (255, 240, 150), 1.5)
        dumi(cr, 190, 1500, .84, "agotado", (.7, -.4), t, mi=(-130, -260), md=(120, -260)); [(caja(cr, 194 + q, 1500 - .84 * 580, 66, 44, 14), plano(cr, INK)) for q in (-66, 10)]; gotas(cr, 190, 1000, lt, 4, 1)
    rotulo(cr, "200.000 MILLONES", 540, 290, 110, "simulacro", .02, (lt - d * .45) / .3, maxw=920)

@e_
def corto(cr, t, lt, d):
    """La cinta métrica: la marca del Sol se queda abajo y dumi sube agarrado a la punta, dejando atrás planetas, hacia una marca que no llega."""
    v = 2400 * ease(lt / d) + 300 * lt
    with camara(cr, 1.06, 540, 960, .012 * math.sin(lt * 5)):
        capa(cr, espacio, (20, 14, 100), (100, 30, 180), (240, 80, 170), 73, dy=80 * lt / d)
        for i, (x, r, c, an) in enumerate(((220, 120, (255, 150, 80), (255, 220, 150)), (880, 100, (90, 200, 220), None), (180, 80, (240, 90, 120), None), (900, 140, (130, 110, 240), (200, 220, 255)), (200, 90, (120, 220, 110), None))): y = 900 - i * 620 + v; planeta(cr, x, y, r, c, an) if -300 < y < 2300 else None
        cr.save(); caja(cr, 470, 620, 150, 1700, 8); vol(cr, AMARILLO, 11, d=.05); cr.restore()
        for i in range(24): y = 640 + (i * 76 + v * 1.0) % 1720; linea(cr, [(474, y), (474 + (90 if i % 4 == 0 else 50), y)], 9) if y < 2300 else None
        y = 1120 + v * 1.0
        if y < 2200: linea(cr, [(420, y), (670, y)], 16, ROJO); elipse(cr, 790, y, 90, 90); vol(cr, (255, 210, 50), 10); ojos(cr, 790, y - 16, 22, "susto", (0, -.9), t); boca(cr, 790, y + 36, 20, "susto", t)
        dumi(cr, 545, 1040, .84, "duda" if lt < d * .35 else "panico", (.3, -.9), t, traje="astro", casco=True, mi=(-90, -140), md=(215, -540), gi="agarra", gd="señala", ad=-1.2, pi=(-90, -20 - 20 * math.sin(lt * 12)), pd=(80, -20 + 20 * math.sin(lt * 12)), sombra_=False)
        [linea(cr, [(x, (y0 + v * 1.6) % 2100 - 100), (x, (y0 + v * 1.6) % 2100 + 120)], 8, BLANCO, .6) for x, y0 in ((90, 0), (330, 700), (740, 1200), (1000, 500), (860, 1700))]
    rotulo(cr, "¡NI DE LEJOS!", 540, 280, 122, "simulacro", -.03, (lt - d * .5) / .3, maxw=780)

@e_
def puerta(cr, t, lt, d):
    """La nevera se hincha: dumi y el vecino empujan con la espalda; les patinan los pies."""
    b = .35 + .65 * ease(lt / d) + .06 * math.sin(lt * 30); f = lt * 13; j = 6 * math.sin(lt * 47)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050, .01 * math.sin(lt * 37)):
        capa(cr, cocina_menta, 1290, dx=5 * lt); halo(cr, 540, 880, 700, CIAN, .7); frigo(cr, 540 + j, 1390, .98, 0, t, b)
        dumi(cr, 215, 1510, 1.02, "panico", (.7, -.5), t, incl=.2, mi=(-60, -330), md=(230, -400), gd="abierta", ad=0, pi=(-150 + 26 * math.sin(f), 0), pd=(-10 - 26 * math.sin(f), 0)); persona(cr, 880, 1510, 1.0, "enfado" if lt < d * .5 else "panico", (-.7, -.5), t, incl=-.2, mi=(-230, -400), md=(60, -330), ai=TAU / 2, pi=(20 + 26 * math.sin(f), 0), pd=(150 - 26 * math.sin(f), 0), **VEC)
        gotas(cr, 330, 900, lt, 3, 1); gotas(cr, 790, 900, lt + .3, 3, 1); polvo(cr, 120, 1510, (lt * 2) % 1, .6); polvo(cr, 970, 1510, (lt * 2 + .5) % 1, .6)

@e_
def revienta(cr, t, lt, d):
    """¡Boom! salen volando con la puerta. Corte: el estallido enorme asoma tras el horizonte y un dinosaurio sostiene un petardito."""
    c = d * .36
    if lt < c:
        q = lt; b = rebote(q / .35)
        with camara(cr, 1.1, 540, 950, 0, 18 * math.exp(-q * 3) * math.sin(q * 60), 16 * math.exp(-q * 3) * math.cos(q * 53)):
            capa(cr, cocina_menta, 1290); rayos(cr, 540, 960, LUZ, .5, 18, q * .5); explota(cr, 540, 960, 640 * b, (90, 110, 255), 16, q * .4); explota(cr, 540, 960, 470 * b, CIAN, 14, -q * .5); explota(cr, 540, 960, 250 * b, BLANCO, 11, q * .6)
            for i in range(9): a = TAU * i / 9 + .3; r = 120 + 560 * q; huevo(cr, 540 + math.cos(a) * r, 960 + math.sin(a) * r, 34)
            with en(cr, 540 + 90 * q, 640 - 120 * q, .8, q * 2.4): caja(cr, -150, -260, 300, 520, 30); vol(cr, (246, 80, 104), 12); caja(cr, -120, -100, 28, 150, 12); vol(cr, BLANCO, 7)
            with en(cr, 300 - 70 * q, 1150 - 60 * q, .7, -.35 - .5 * q): dumi(cr, 0, 320, 1, "panico", (0, 0), t, mi=(-210, -440), md=(210, -470), pi=(-120, -40), pd=(120, -60), sombra_=False)
            with en(cr, 780 + 70 * q, 1160 - 60 * q, .7, .35 + .5 * q): persona(cr, 0, 320, 1, "panico", (0, 0), t, mi=(-210, -440), md=(210, -470), pi=(-120, -40), pd=(120, -60), sombra_=False, **VEC)
        texto(cr, "¡BOOM!", 540, 330, 190, "simulacro", AMARILLO, giro=-.06) if q > .1 else None
    else:
        q = lt - c; g = 1 + .05 * math.sin(q * 9)
        with camara(cr, 1.04 + .07 * ease(q / (d - c)), 540, 1050):
            capa(cr, magma, 1260, 83, dx=-10 * q); rayos(cr, 780, 900, LUZ, .35, 16, q * .3); [explota(cr, 790, 880, r * g, cc, 15, s * q * .3) for r, cc, s in ((430, (90, 110, 255), 1), (310, CIAN, -1), (180, BLANCO, 1))]; suave(cr, [(-300, 2300), (-300, 1300), (200, 1260), (600, 1290), (1000, 1250), (1400, 1300), (1400, 2300)]); vol(cr, (120, 70, 120), 11, d=.02)
            dino(cr, 330, 1480, 1.12, "duda" if q < 1 else "agotado", t); px, py = 330 + 1.12 * 190, 1480 - 1.12 * 290
            linea(cr, [(px, py + 40), (px, py - 60)], 40); linea(cr, [(px, py + 40), (px, py - 60)], 24, ROJO); f = (q * 1.4) % 1; explota(cr, px, py - 90, 26 + 26 * f, AMARILLO, 8, q * 3); texto(cr, "¡pif!", px + 40, py - 190, 64, "simulacro", BLANCO, giro=.1) if q > .3 else None
            dumi(cr, 850, 1520, .74, "susto", (-.5, -.6), t, mi=(-190, -430), md=(190, -430))

@e_
def sueltos(cr, t, lt, d):
    """Neutrones sueltos bajando en paracaídas, cada uno con su etiqueta; dumi, chamuscado, lee una."""
    with camara(cr, 1.03 + .06 * ease(lt / d), 540, 1000):
        capa(cr, noche_ciudad, 1250, (30, 40, 140), (120, 60, 200), (255, 130, 150), 84, dx=-12 * lt); cr.rectangle(-W, 1330, 3 * W, 1200); vol(cr, (92, 80, 150), 10, som=0, brillo=False); grietas(cr, 600, 1480, 380, 11, 4, 1)
        for i, (x, y0, r) in enumerate(((170, 420, 62), (460, 560, 70), (800, 440, 80), (960, 760, 60), (640, 860, 62))):
            y = y0 + 90 * lt; a = .16 * math.sin(lt * 2.4 + i)
            with en(cr, x, y, 1, a): [linea(cr, [(k * r * 1.3, -r * 2), (0, -r * .6)], 6) for k in (-1, 0, 1)]; cr.move_to(-r * 1.5, -r * 1.9); cr.curve_to(-r * 1.4, -r * 3.5, r * 1.4, -r * 3.5, r * 1.5, -r * 1.9); cr.curve_to(r * .7, -r * 2.3, -r * .7, -r * 2.3, -r * 1.5, -r * 1.9); cr.close_path(); vol(cr, ((255, 100, 130), (255, 200, 60), (80, 210, 200))[i % 3], 9); bolita(cr, 0, 0, r, "n", ("susto", "agotado")[i % 2], t); caja(cr, r * .5, r * .5, 108, 56, 8); vol(cr, (255, 250, 230), 6); texto(cr, "10 min", r * .5 + 54, r * .5 + 28, 30, "simulacro", ROJO, borde=0, fondo=0, maxw=94)
        dumi(cr, 300, 1510, 1.02, "agotado" if lt < d * .45 else "susto", (.5, -.5), t, mi=(-140, -250), md=(180, -440), gd="agarra"); [(elipse(cr, 300 + q, 1510 - 1.02 * w, 20, 13), plano(cr, INK, 0, .6)) for q, w in ((-70, 480), (60, 610), (-30, 300), (40, 260))]
        with en(cr, 300, 1510 - 1.02 * 650): [(elipse(cr, 20 * math.sin(lt * 3 + i), -40 * i - 30 * ((lt) % 1), 24 + 8 * i, 20 + 6 * i), plano(cr, (90, 80, 120), 0, .5 - .13 * i)) for i in range(3)]
        etiqueta_(cr, 660, 1140, .82, -.06 + .03 * math.sin(lt * 5), "CADUCA EN", "10 MIN")

@e_
def mitad(cr, t, lt, d):
    """Ocho neutrones en una estantería de fiesta con reloj: a los diez minutos, cuatro hacen «plop» y se vuelven protón + electrón."""
    c = d * .42; k = clamp((lt - .15) / (c - .15))
    with camara(cr, 1.03 + .06 * ease(lt / d), 540, 950):
        capa(cr, espacio, (14, 40, 120), (60, 60, 200), (190, 110, 240), 85, dx=12 * lt)
        for i in range(8):
            x, y = 165 + 250 * (i % 4), 570 + 235 * (i // 4) + 12 * math.sin(lt * 3 + i); g = (lt - c - .12 * i) if i % 2 == (i // 4) else -1
            if g < 0: bolita(cr, x, y, 98, "n", "normal" if lt < c else "susto", t, (0, -.5))
            else: u = rebote(g / .3); explota(cr, x, y, 130 * (1 - clamp(g / .4)) + 1, LUZ, 10) if g < .4 else None; bolita(cr, x - 14, y + 10, 80, "p", "feliz", t); bolita(cr, x + 84 * u, y - 80 * u - 30 * math.sin(g * 5), 30, "e")
        dumi(cr, 330, 1510, .8, "duda" if lt < c else "susto", (.3, -.8), t, traje="astro", mi=(-150, -270), md=(170, -390), gd="agarra", sombra_=False)
        with en(cr, 640, 1280, 1): elipse(cr, 0, 0, 128, 128); vol(cr, ROJO, 12); elipse(cr, 0, 0, 96, 96); vol(cr, BLANCO, 8); [linea(cr, [(math.sin(TAU * i / 12) * 76, -math.cos(TAU * i / 12) * 76), (math.sin(TAU * i / 12) * 88, -math.cos(TAU * i / 12) * 88)], 7) for i in range(12)]; a = TAU / 6 * k; cr.move_to(0, 0); cr.arc(0, 0, 76, -TAU / 4, -TAU / 4 + a); cr.close_path(); plano(cr, ROJO, 0, .5) if a > .01 else cr.new_path(); linea(cr, [(0, 0), (math.sin(a) * 72, -math.cos(a) * 72)], 13); caja(cr, -18, -166, 36, 44, 10); vol(cr, METAL, 7)
    rotulo(cr, "LA MITAD, ¡PLOP!", 540, 290, 112, "simulacro", .02, (lt - c) / .3, maxw=900)

@e_
def tuyos(cr, t, lt, d):
    """dumi detrás de una pantalla de rayos X: en su barriga, un núcleo con protones y neutrones abrazados, durmiendo tan tranquilos."""
    z = ease((lt - .4) / 1.0)
    with camara(cr, 1.03 + .1 * z, 540, 1050):
        capa(cr, laboratorio, 1290, (90, 110, 230), dx=60 - 7 * lt); dumi(cr, 540, 1560, 1.36, "susto" if lt < .9 else "feliz", (0, .7), t, mi=(-230, -330), md=(230, -330), gi="agarra", gd="agarra", ai=0, ad=TAU / 2)
        X, Y = 540, 1190; caja(cr, X - 280, Y - 190, 560, 400, 34); vol(cr, (240, 240, 255), 13); caja(cr, X - 246, Y - 158, 492, 336, 22); vol(cr, (24, 40, 120), 9, brillo=False); cr.save(); caja(cr, X - 240, Y - 152, 480, 324, 18); cr.clip()
        halo(cr, X, Y + 8, 300, CIAN, .6); P = [(-70, -52, "p"), (72, -54, "p"), (0, -92, "n"), (-104, 34, "n"), (104, 34, "n"), (-46, 86, "p"), (56, 88, "p"), (0, 6, "n")]; b = 1 + .04 * math.sin(lt * 5)
        [bolita(cr, X + a * b, Y + 10 + q * b, 62, k, "feliz", t) for a, q, k in P]; [(texto(cr, "z", X + 150 + 26 * i, Y - 70 - 30 * i - 16 * math.sin(lt * 3 + i), 40 + 12 * i, "simulacro", BLANCO)) for i in range(3)]; cr.restore()
        mano(cr, X - 276, Y + 60, 0, "agarra", (255, 196, 20), 1.35); mano(cr, X + 276, Y + 60, TAU / 2, "agarra", (255, 196, 20), 1.35)
    rotulo(cr, "A SALVO", 540, 290, 130, "simulacro", -.03, (lt - d * .45) / .3)

@e_
def guardar(cr, t, lt, d):
    """Una estrella de neutrones con puerta de nevera: dumi mete el cubito dentro y las dos sonríen."""
    k = ramp(lt, d * .35, d * .62); o = 1 - ramp(lt, d * .74, d * .86); X, Y = 660, 850
    with camara(cr, 1.03 + .06 * ease(lt / d), 560, 950):
        capa(cr, espacio, (30, 10, 100), (150, 40, 170), (255, 140, 120), 86, dx=-12 * lt); rayos(cr, X, Y, CIAN, .16, 16, lt * .2); estrella(cr, X, Y, 390, "normal" if o > .5 else "feliz", t, (-.5, .5))
        caja(cr, X - 120, Y + 70, 240, 260, 24); vol(cr, (30, 60, 150), 11, brillo=False)
        a, b = lerp(505, X - 14, k), lerp(1050, Y + 318, k) - 130 * math.sin(k * math.pi); s = lerp(190, 170, k)
        if o > .05: trozo(cr, a, b + (0 if k else 6 * math.sin(lt * 5)), s, "picaro" if k < .5 else "feliz", t, mira=(.6, 0))
        w = 200 * o; q = X + 120; poli(cr, [(q, Y + 66), (q + w, Y + 40), (q + w, Y + 370), (q, Y + 334)]); vol(cr, (246, 80, 104), 11) if o > .05 else (cr.new_path(), caja(cr, X - 124, Y + 66, 248, 268, 24), vol(cr, (246, 80, 104), 11), caja(cr, X - 100, Y + 150, 24, 100, 10), vol(cr, BLANCO, 6))
        dumi(cr, 225, 1510, .98, "duda" if k < .2 else "feliz", (.6, -.4), t, traje="astro", casco=True, mi=(-150, -260), md=(215 + 60 * k, -430 + 20 * k), sombra_=False)

@e_
def final(cr, t, lt, d):
    """La cocina, chamuscada: dumi va a cerrar la nevera, el vecino tirita… y detrás de la leche asoma otro cubito. Enlaza con el principio."""
    c = d * .42; p = ramp(lt, d * .62, d * .74)
    with camara(cr, 1.03 + .1 * ease((lt - c) / (d - c)), 640, 980):
        capa(cr, cocina_menta, 1290, dx=-5 * lt); g = 1 + .05 * math.sin(lt * 14)
        frigo(cr, 690, 1400, 1.0, .75, t, tr=lambda cr: trozo(cr, -10, 0, 170 * g * p, "picaro", t, .04 * math.sin(lt * 18), (-.7, 0)) if p > .02 else None)
        if lt < d * .55: [(elipse(cr, 560 + 60 * math.sin(i * 2 + lt) - 70 * ((lt * .6 + i / 6) % 1), 1010 + 340 * ((lt * .6 + i / 6) % 1), 60, 34), plano(cr, BLANCO, 0, .55 * (1 - (lt * .6 + i / 6) % 1))) for i in range(6)]
        dumi(cr, 235, 1490, 1.1, "agotado" if lt < d * .5 else "feliz" if p < .2 else "susto", (.9, -.3), t, mi=(-140, -260 - 180 * p), md=(190, -400), incl=.06)
    bocadillo(cr, "¡BRRR!", 250, 640, 90, (lt - .3) / .25 if lt < d * .5 else 0, (10, 130))
