"""Escenas del Short Y14: ¿y si tuvieras que fabricar el oro de tu anillo? (estilo VIVO, ver ESTILO.md)
A dumi se le cae el anillo por el desagüe y, mientras su pareja vuelve a casa (gafas, pelo naranja, jersey turquesa), intenta fabricar otro desde cero. El anillo tiene cara."""
import os, math
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["simulacro"]
from vivo_demo import tierra, ciudad

NAME = "Y14_anillo"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y14_anillo_voz.json"
HOOK = "¿Y SI TUVIERAS QUE FABRICAR EL ORO DE TU ANILLO?"
ACCENT = ("ORO", "ANILLO", "DESAGÜE", "PAREJA", "CERO", "SOL", "HELIO", "HIERRO", "DOS", "MUERTAS", "CIUDAD", "MILLONES", "CHOCAN", "TIERRAS", "TRILLONES", "NO", "NÚCLEO", "METEORITOS", "NADIE", "CHOQUE", "SIFÓN", "TIERRA", "GRIFO")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: LA PRÓXIMA SIMULACIÓN"
ROOT = 49.0
VIVO = True
SFX = dict(coche="whoosh", sol="whoosh", gigante="hit", muertas="pop", baile="whoosh", aparca="pop", choque="boom", nace="pop", tierras="whoosh", reparto="pop",
           hunde="boom", lluvia="hit", duda="pop", puerta="whoosh", sifon="hit", viejo="pop", final="whoosh")
e_ = esc(globals())
PAR = dict(peinado="corto", pelo=(236, 104, 40), ropa=(0, 170, 160), gafas=True)
ORO = (255, 196, 30); LUZ = (255, 236, 130); CIAN = (150, 230, 255); LILA = (230, 170, 255)

# ---------- objetos de este vídeo ----------
def anillo(cr, x, y, r, expr="normal", t=0.0, a=0.0, mira=(0, 0), brillo=.5):
    """Alianza de oro con cara (los ojos, montados en el aro)."""
    if brillo: halo(cr, x, y, r * 2.1, LUZ, brillo)
    with en(cr, x, y, 1, a):
        for w, c in ((.52, INK), (.40, osc(ORO, .28)), (.32, ORO)): elipse(cr, 0, 0, r * .8, r * .8); col(cr, c); cr.set_line_width(r * w); cr.stroke()
        for a0, a1 in ((.52, .68), (.71, .74)): cr.new_path(); cr.arc(0, 0, r * .86, TAU * a0, TAU * a1); col(cr, BLANCO, .9); cr.set_line_width(r * .09); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        if expr: ojos(cr, 0, -r * .74, r * .25, expr, mira, t, ORO); boca(cr, 0, r * .8, r * .17, expr, t)
def aro(cr, x, y, r, a=0.0, k=1.0):                       # anillo suelto, sin cara (montones y lluvia)
    with en(cr, x, y, 1, a):
        for w, c in ((.62, INK), (.38, ORO)): elipse(cr, 0, 0, r * .78, r * .78 * k); col(cr, c); cr.set_line_width(r * w); cr.stroke()
        cr.new_path(); cr.arc(0, 0, r * .8, TAU * .55, TAU * .7); col(cr, BLANCO, .85); cr.set_line_width(r * .1); cr.stroke() if k > .9 else cr.new_path()
def lavabo(cr, x, y, e=1.0, t=0.0, agua=False, bulto=None, sifon=True):
    """Lavabo de pared con el tubo a la vista. (x, y) = centro del borde. bulto = 0–1: el anillo bajando por el tubo."""
    with en(cr, x, y, e):
        P = [(0, 130), (0, 290), (30, 372), (90, 384), (146, 350), (156, 270), (300, 262)]
        if sifon: tubo(cr, P, 50, METAL, 9)
        else: tubo(cr, [(0, 130), (0, 190), (0, 240)], 50, METAL, 9); tubo(cr, [(156, 268), (220, 264), (300, 262)], 50, METAL, 9)
        for q, r in (((0, 222), 0), ((206, 264), 1)): (caja(cr, q[0] - (40 if not r else 16), q[1] - (16 if not r else 40), 80 if not r else 32, 32 if not r else 80, 8), vol(cr, AMARILLO, 7))
        if bulto is not None and bulto < 1:
            u = bulto * 3; i = min(int(u), 2); f = u - i; bx, by = lerp(P[i][0], P[i + 1][0], f), lerp(P[i][1], P[i + 1][1], f); elipse(cr, bx, by, 46, 46); vol(cr, cla(METAL, .3), 8); tiembla(cr, bx, by, 66, -.5, .5, 2, AMARILLO)
        cr.move_to(-330, 0); cr.curve_to(-320, 130, -170, 176, 0, 176); cr.curve_to(170, 176, 320, 130, 330, 0); cr.close_path(); vol(cr, (240, 246, 255), 11)
        elipse(cr, 0, 0, 334, 84); vol(cr, BLANCO, 11, som=.1); elipse(cr, 0, 6, 284, 62); vol(cr, (190, 214, 250), 8, som=.3, brillo=False); elipse(cr, 0, 28, 58, 19); vol(cr, METAL, 6); elipse(cr, 0, 28, 38, 11); plano(cr, INK)
        if agua: linea(cr, [(0, -150), (0, 26)], 40); linea(cr, [(0, -150), (0, 26)], 26, (110, 210, 255)); linea(cr, [(-5, -140 + (t * 300) % 60), (-5, -80 + (t * 300) % 60)], 7, BLANCO); [(elipse(cr, 46 * math.cos(i * 1.3 + t * 9), 24 + 9 * math.sin(i * 2 + t * 11), 14, 9), vol(cr, (200, 240, 255), 4)) for i in range(5)]
        tubo(cr, [(170, -56), (172, -210), (90, -270), (8, -236), (0, -170)], 44, METAL, 9); caja(cr, 130, -76, 84, 34, 10); vol(cr, METAL, 8)
        with en(cr, 172, -262, 1, .5 * agua): caja(cr, -20, -20, 40, 40, 8); vol(cr, METAL, 6); caja(cr, -62, -40, 124, 30, 14); vol(cr, ROJO, 8)
def sol_(cr, x, y, r, expr, t, mira=(0, 0), c=(255, 200, 40), punta=(255, 130, 30), n=14):
    halo(cr, x, y, r * 2, c, .7)
    for i in range(n): a = TAU * i / n + t * .3; q = r * (1.32 + .05 * math.sin(t * 5 + i)); poli(cr, [(x + math.cos(a - .17) * r * .96, y + math.sin(a - .17) * r * .96), (x + math.cos(a) * q, y + math.sin(a) * q), (x + math.cos(a + .17) * r * .96, y + math.sin(a + .17) * r * .96)]); vol(cr, punta, 8)
    elipse(cr, x, y, r, r); vol(cr, c, 11); ojos(cr, x, y - r * .14, r * .22, expr, mira, t, c); boca(cr, x, y + r * .4, r * .26, expr, t); rubor(cr, x, y + r * .2, r * .62, (255, 90, 60))
def globo(cr, x, y, e, a, t, c=(255, 100, 140)):
    with en(cr, x, y, e, a + .06 * math.sin(t * 3 + x)): linea(cr, [(0, 74), (14, 130), (-8, 190)], 6, curva=True); poli(cr, [(-14, 92), (0, 70), (14, 92)]); vol(cr, c, 6); elipse(cr, 0, 0, 66, 78); vol(cr, c, 8); texto(cr, "He", 0, 4, 60, "simulacro", BLANCO)
def muerta(cr, x, y, r, expr="feliz", t=0.0, c=CIAN, mira=(0, 0)):
    """Estrella de neutrones: bola pálida muy apretada, con aureola de angelito (porque está muerta)."""
    halo(cr, x, y, r * 2.1, c, .85); elipse(cr, x, y, r, r); vol(cr, cla(c, .25), max(6, r * .07), d=.17)
    for a in (-.5, .3, 1.0): cr.new_path(); cr.arc(x, y, r * .82, a, a + .3); col(cr, osc(c, .35), .6); cr.set_line_width(r * .05); cr.stroke()
    ojos(cr, x, y - r * .1, r * .25, expr, mira, t, c); boca(cr, x, y + r * .42, r * .25, expr, t); v = r * .06 * math.sin(t * 4)
    for w, q in ((.2, INK), (.1, AMARILLO)): elipse(cr, x, y - r * 1.36 + v, r * .5, r * .15); col(cr, q); cr.set_line_width(r * w); cr.stroke()
def estallido(cr, x, y, r, c, n=14, a=0.0, dent=.62):
    poli(cr, [(x + math.cos(a + TAU * i / (2 * n)) * r * (1 if i % 2 == 0 else dent) * (1 + .1 * math.sin(i * 7)), y + math.sin(a + TAU * i / (2 * n)) * r * (1 if i % 2 == 0 else dent) * (1 + .1 * math.sin(i * 7))) for i in range(2 * n)]); vol(cr, c, 12, d=.05)
def lingote(cr, x, y, e=1.0, a=0.0, expr=None, t=0.0):
    with en(cr, x, y, e, a):
        poli(cr, [(-70, -44), (70, -44), (104, 44), (-104, 44)]); vol(cr, ORO, 8); poli(cr, [(-70, -44), (-52, -72), (84, -72), (70, -44)]); vol(cr, cla(ORO, .5), 7)
        if expr: ojos(cr, 0, -14, 19, expr, (0, 0), t, ORO); boca(cr, 0, 22, 15, expr, t)
def pepita(cr, x, y, r, expr=None, t=0.0, a=0.0, mira=(0, 0)):
    with en(cr, x, y, 1, a):
        suave(cr, [(r * math.cos(TAU * i / 8) * (1, .84, 1.08, .9)[i % 4], r * .84 * math.sin(TAU * i / 8) * (1, 1.05, .86, 1.1)[(i + 1) % 4]) for i in range(8)]); vol(cr, ORO, max(5, r * .1), d=.2)
        if expr: ojos(cr, 0, -r * .16, r * .28, expr, mira, t, ORO); boca(cr, 0, r * .4, r * .24, expr, t)
def nota(cr, x, y, e, a=0.0, c=AMARILLO):
    with en(cr, x, y, e, a): linea(cr, [(20, 0), (20, -84), (58, -66)], 22); linea(cr, [(20, 0), (20, -84), (58, -66)], 11, c); elipse(cr, 0, 0, 26, 20); vol(cr, c, 6)
def gorro_chef(cr, x, y, e):                                  # (x, y) = coronilla
    with en(cr, x, y, e): [(elipse(cr, a, b, r, r * .9), vol(cr, BLANCO, 8)) for a, b, r in ((-62, -70, 52), (62, -70, 52), (0, -96, 66))]; caja(cr, -84, -60, 168, 76, 12); vol(cr, BLANCO, 8)
def conductor(expr, t):
    def f(cr): cr.save(); cr.rectangle(-300, -400, 600, 285); cr.clip(); persona(cr, 48, 44, .37, expr, (.6, 0), t, sombra_=False, **PAR); cr.restore()
    return f
def llave(cr, x, y, e, a):
    with en(cr, x, y, e, a): caja(cr, -14, -40, 30, 220, 12); vol(cr, ROJO, 8); poli(cr, [(-46, -40), (-46, -110), (-16, -120), (-16, -74), (18, -74), (18, -120), (50, -110), (50, -40), (0, -20)]); vol(cr, METAL, 8)
def cubo(cr, x, y, e=1.0):
    with en(cr, x, y, e): sombra(cr, 0, 104, 130); cr.new_path(); cr.arc(0, 0, 96, TAU / 2, TAU); col(cr, INK); cr.set_line_width(9); cr.stroke(); poli(cr, [(-104, 0), (104, 0), (78, 104), (-78, 104)]); vol(cr, (60, 150, 240), 9); elipse(cr, 0, 0, 104, 22); vol(cr, (30, 90, 180), 8, som=0, brillo=False)
def monton_aros(cr, y=1240):
    g = np.random.default_rng(5)
    suave(cr, [(-200, 2300), (-200, y + 60), (160, y - 20), (540, y + 40), (900, y - 40), (1300, y + 70), (1300, 2300)]); vol(cr, osc(ORO, .35), 10)
    P = sorted((y - 10 + g.random() * 740, g.uniform(-120, 1200)) for _ in range(330)); [aro(cr, x, yy, g.uniform(40, 58), g.random() * 3, g.uniform(.45, 1)) for yy, x in P]
def muchas_tierras(cr):
    g = np.random.default_rng(8)
    for j in range(9):
        r = 62 + 13 * j; yy = 560 + sum(46 + 10 * k for k in range(j)); n = int(1400 / (r * 1.75)) + 1
        for i in range(n):
            x = -160 + i * r * 1.75 + (j % 2) * r * .87; elipse(cr, x, yy, r, r); vol(cr, ORO, 8); cr.save(); elipse(cr, x, yy, r * .95, r * .95); cr.clip()
            for k in range(3): a = g.random() * TAU; suave(cr, [(x + math.cos(a) * r * .55 + math.cos(TAU * q / 6) * r * g.uniform(.2, .4), yy + math.sin(a) * r * .5 + math.sin(TAU * q / 6) * r * g.uniform(.2, .36)) for q in range(6)]); plano(cr, osc(ORO, .3), 5)
            cr.restore()
def corcho(cr):
    grad(cr, 0, H, (50, 40, 130), (110, 60, 180), (200, 90, 170)); [(cr.rectangle(i * 120, -H, 56, 3 * H), plano(cr, BLANCO, 0, .06)) for i in range(-2, 12)]
    caja(cr, 50, 420, 980, 760, 20); vol(cr, (170, 96, 50), 13); caja(cr, 88, 458, 904, 684, 8); vol(cr, (230, 170, 104), 8, som=.2, brillo=False); g = np.random.default_rng(3)
    for _ in range(170): elipse(cr, g.uniform(100, 980), g.uniform(470, 1130), 5, 4); plano(cr, (190, 126, 70), 0, .8)
    cr.rectangle(-W, 1290, 3 * W, H); vol(cr, (120, 70, 160), 9, som=0, brillo=False)
def foto(cr, x, y, e, a, fondo):
    cr.save(); cr.translate(x, y); cr.rotate(a); cr.scale(e, e); caja(cr, -140, -130, 280, 280, 6); vol(cr, BLANCO, 8, som=.1); caja(cr, -118, -108, 236, 200, 4); plano(cr, fondo, 6)

# ---------- escenas ----------
@e_
def desague(cr, t, lt, d):
    """Gancho: el anillo ya está en el aire sobre el lavabo; rebota, cae por el agujero y se ve bajar por el tubo."""
    k = clamp(lt / 1.15); X, Y = 660, 1010
    with camara(cr, 1.05 + .09 * ease(lt / d), 640, 1000):
        capa(cr, aseo, 1310, dx=-6 * lt)
        lavabo(cr, X, Y, 1.0, t, True, clamp((lt - 1.2) / 1.1) if lt > 1.2 else None)
        if k < 1:
            u = k; ax = lerp(480, X, u); ay = lerp(760, Y + 14, u) - 230 * math.sin(math.pi * u) * (1 - .3 * u); r = 88 * (1 - .52 * ease((u - .7) / .3)); anillo(cr, ax, ay, r, "panico", t, u * 5 - .4)
        elif lt < 1.7: texto(cr, "¡GLUP!", X + 60, 860, 100, "simulacro", AMARILLO, giro=-.08)
        dumi(cr, 235, 1490, 1.12, "susto" if k < 1 else "panico", (.9, -.2 if k < .6 else .4), t, mi=(-150, -470), md=(lerp(170, 235, k), lerp(-520, -430, k)), incl=.1 * k); gotas(cr, 250, 860, lt, 3, 1) if k >= 1 else None

@e_
def coche(cr, t, lt, d):
    """La pareja conduce cantando hacia casa; corte a la cocina: dumi con gorro de chef y un bol vacío."""
    c = d * .42
    if lt < c:
        with camara(cr, 1.05 + .05 * lt, 540, 1100):
            capa(cr, ciudad, 1240, dx=70 - 90 * lt)
            [linea(cr, [(1100 - (lt * 1500 + i * 330) % 1500, 900 + 70 * i), (1260 - (lt * 1500 + i * 330) % 1500, 900 + 70 * i)], 9, BLANCO, .7) for i in range(5)]
            auto(cr, 380 + 150 * lt, 1450 + 5 * math.sin(lt * 26), 1.75, (255, 200, 40), t * 1.5, techo=(255, 120, 60), dentro=conductor("feliz", t))
            nota(cr, 640 + 60 * lt, 960 - 60 * lt, 1.0, .2 * math.sin(lt * 6), ROSA); nota(cr, 820, 850 - 50 * lt, .8, -.2, CIELO)
    else:
        q = lt - c
        with camara(cr, 1.03 + .05 * ease(q / (d - c)), 540, 1000):
            capa(cr, cocina_sim, 1290, (60, 110, 230)); b = 20 * math.sin(q * 11)
            dumi(cr, 400, 1500, 1.15, "susto" if q < .5 else "enfado", (.5, .3), t, mi=(-150, -250), md=(205, -340 + b), gd="agarra", ad=-.9); gorro_chef(cr, 400, 1500 - 1.15 * 632, 1.1)
            caja(cr, 540, 1300, 640, 44, 12); vol(cr, (255, 170, 70), 10); [(caja(cr, x, 1340, 40, 260, 8), vol(cr, (220, 130, 60), 8)) for x in (590, 990)]
            linea(cr, [(650, 1100 + b), (770, 1230)], 26); linea(cr, [(650, 1100 + b), (770, 1230)], 14, MADERA)
            elipse(cr, 800, 1190, 170, 40); vol(cr, (190, 230, 255), 9); cr.move_to(630, 1190); cr.curve_to(650, 1330, 950, 1330, 970, 1190); cr.curve_to(930, 1236, 670, 1236, 630, 1190); cr.close_path(); vol(cr, (60, 200, 220), 10)
        rotulo(cr, "DESDE CERO", 540, 290, 118, "simulacro", -.03, (q - .4) / .35)

@e_
def sol(cr, t, lt, d):
    """El Sol, encantado, solo sabe inflar globos de helio; a dumi se lo llevan volando."""
    s = ramp(lt, d * .5, d)
    with camara(cr, 1.03 + .05 * ease(lt / d), 540, 900):
        capa(cr, espacio, (30, 16, 120), (150, 40, 170), (255, 130, 110), 61, dx=-12 * lt)
        sol_(cr, 700, 760, 230, "normal" if lt < 1.3 else "feliz", t, (-.7, .6))
        x, y = 300, 1480 - 170 * s
        for i, (a, b, c) in enumerate(((-250, -850, (255, 100, 140)), (-45, -925, (70, 200, 220)), (-165, -990, (150, 110, 255)))):
            k = clamp((lt - 1.2 - i * .45) / .4)
            if k > 0: gx, gy = lerp(560, x + 130 + a, ease(k)), lerp(860, y + b + 160, ease(k)); linea(cr, [(gx, gy + 80), (x + 162, y - 480)], 5); globo(cr, gx, gy, .35 + .75 * k, 0, t, c)
        dumi(cr, x, y, 1.0, "feliz" if lt < 1.3 else "duda" if s < .3 else "susto", (.7, -.7), t, traje="astro", mi=(-150, -300), md=(150, -470), gd="abierta" if lt < 1.3 else "agarra", ad=-1.3, pi=(-60, -20 * s), pd=(60 + 20 * math.sin(lt * 9) * s, -40 * s), sombra_=False)
    rotulo(cr, "SOLO HELIO", 540, 290, 116, "simulacro", .03, (lt - d * .55) / .35)

@e_
def gigante(cr, t, lt, d):
    """Una estrella gigante va escupiendo elementos en una cinta: carbono, oxígeno, silicio… y un yunque de hierro la atasca."""
    k = lt / d; atas = k > .55; tm = 7 * math.sin(lt * 55) if atas else 0
    with camara(cr, 1.03 + .05 * ease(k), 540, 950, .006 * math.sin(lt * 50) * atas):
        capa(cr, espacio, (40, 10, 90), (150, 20, 110), (255, 110, 70), 62, dx=8 * lt)
        sol_(cr, 420 + tm, 800, 330, "enfado" if atas else "normal", t, (.4, .7), (255, 100, 60), (200, 40, 70), 18)
        gotas(cr, 420, 520, lt, 4, 1.3) if atas else None
        caja(cr, -60, 1210, 1240, 56, 28); vol(cr, (80, 76, 120), 10); [(elipse(cr, 40 + i * 180, 1238, 20, 20), vol(cr, METAL, 5)) for i in range(7)]
        for i, (s, c) in enumerate((("C", (70, 70, 100)), ("O", (60, 170, 255)), ("Si", (190, 150, 255)))):
            u = clamp((k - .04 - i * .13) / .5); x = lerp(430, 1010 - i * 165, ease(u))
            if u > 0: caja(cr, x - 66, 1076, 132, 132, 18); vol(cr, c, 9); texto(cr, s, x, 1142, 76, "simulacro", BLANCO)
        if atas:
            with en(cr, 440 + tm, 1200, 1.15, .02 * math.sin(lt * 40)): poli(cr, [(-150, -150), (130, -150), (120, -100), (50, -84), (44, -44), (86, 0), (-86, 0), (-44, -44), (-56, -90), (-110, -104)]); vol(cr, (110, 120, 150), 10); texto(cr, "Fe", 0, -118, 54, "simulacro", BLANCO)
        dumi(cr, 850, 1520, .8, "feliz" if not atas else "agotado", (-.7, -.4), t, traje="astro", mi=(-170, -420 if not atas else -300), md=(130, -300), gi="señala" if not atas else "abierta")
    rotulo(cr, "HIERRO: ATASCO", 540, 290, 104, "simulacro", -.03, (lt - d * .58) / .35, maxw=880)

@e_
def muertas(cr, t, lt, d):
    """La compra: dumi empuja un carrito con dos estrellas de neutrones, angelicales, sobre una ciudad; el suelo se hunde."""
    h = 40 * ramp(lt, .6, 1.6); tm = 4 * math.sin(lt * 40)
    with camara(cr, 1.03 + .06 * ease(lt / d), 600, 1050):
        capa(cr, noche_ciudad, 1250, (24, 20, 110), (90, 50, 190), (240, 110, 170), 63, dx=-14 * lt)
        cr.rectangle(-W, 1330, 3 * W, 1200); vol(cr, (92, 80, 150), 10, som=0, brillo=False); grietas(cr, 690, 1480, 380, 11, 4, ramp(lt, .5, 1.4))
        y = 1420 + h
        muerta(cr, 590, y - 420 + tm, 150, "feliz", t, CIAN); muerta(cr, 850, y - 430 - tm, 150, "picaro", t, LILA, (-.6, 0))
        poli(cr, [(420, y - 380), (1010, y - 380), (950, y - 110), (500, y - 110)]); col(cr, (200, 220, 250), .35); cr.fill_preserve(); col(cr, INK); cr.set_line_width(20); cr.stroke_preserve(); col(cr, METAL); cr.set_line_width(9); cr.stroke()
        for i in range(1, 7): linea(cr, [(420 + i * 84, y - 376), (500 + i * 64, y - 114)], 7, METAL)
        for i in (1, 2): linea(cr, [(420 + 27 * i, y - 380 + 90 * i), (1010 - 20 * i, y - 380 + 90 * i)], 7, METAL)
        linea(cr, [(420, y - 380), (340, y - 420)], 24); linea(cr, [(420, y - 380), (340, y - 420)], 12, ROJO); [(elipse(cr, q, y - 60, 36, 36), vol(cr, (50, 44, 70), 8)) for q in (530, 920)]
        dumi(cr, 160, 1500, 1.05, "agotado" if lt > 1 else "feliz", (.8, 0), t, mi=(168, -400), md=(186, -424), gi="agarra", gd="agarra", codos=(-1, -1), incl=.12, pi=(-120, 0), pd=(40, 0)); gotas(cr, 220, 900, lt, 3, 1) if lt > 1 else None
    rotulo(cr, "PESAN MÁS QUE EL SOL" if lt < d * .6 else "MIDEN UNA CIUDAD", 540, 290, 100, "simulacro", .02, (lt - (.8 if lt < d * .6 else d * .6)) / .35, maxw=900)

@e_
def baile(cr, t, lt, d):
    """Las dos estrellas bailan agarradas por la gravedad, cada vez más juntas; dumi pone la música con una manivela."""
    k = ease(lt / d); R = lerp(300, 175, k); a = 1.2 + lt * (2.2 + 1.6 * k)
    with camara(cr, 1.03 + .06 * k, 540, 820):
        capa(cr, espacio, (16, 20, 110), (110, 40, 190), (255, 90, 170), 64, dx=16 * lt)
        for i in range(5): q = ((lt * .5 + i / 5) % 1); elipse(cr, 540, 800, 180 + 560 * q, (180 + 560 * q) * .62); col(cr, CIAN, .5 * (1 - q)); cr.set_line_width(12); cr.stroke()
        for s, c in ((0, CIAN), (TAU / 2, LILA)): [(elipse(cr, 540 + math.cos(a + s - .16 * i) * R, 800 + math.sin(a + s - .16 * i) * R * .72, 60 - 5 * i, 60 - 5 * i), plano(cr, c, 0, .34 - .03 * i)) for i in range(1, 10)]
        for s, c in sorted(((0, CIAN), (TAU / 2, LILA)), key=lambda q: math.sin(a + q[0])): muerta(cr, 540 + math.cos(a + s) * R, 800 + math.sin(a + s) * R * .72, 118, "feliz", t, c)
        for i in range(4): f = (lt * .5 + i / 4) % 1; nota(cr, 700 + 90 * i * (1 - f), 1240 - 260 * f, .5 + .5 * f, .3 * math.sin(f * 7), (AMARILLO, ROSA, CIELO, VERDE)[i])
        m = lt * 8; caja(cr, 540, 1270, 300, 210, 20); vol(cr, (200, 70, 120), 11); caja(cr, 566, 1296, 248, 96, 12); vol(cr, (255, 210, 90), 7); [linea(cr, [(590 + i * 34, 1310), (590 + i * 34, 1378)], 8) for i in range(7)]
        mx, my = 500 + 46 * math.cos(m), 1330 + 46 * math.sin(m); linea(cr, [(546, 1330), (500, 1330), (mx, my)], 24); linea(cr, [(546, 1330), (500, 1330), (mx, my)], 12, METAL)
        dumi(cr, 290, 1500, .98, "feliz" if k < .7 else "susto", (.5, -.7), t, traje="astro", mi=(-150, -330 + 30 * math.sin(m)), md=((mx - 290) / .98, (my - 1500) / .98), gd="agarra", gc=.08 * math.sin(m * .5))
    rotulo(cr, "MILLONES DE AÑOS", 540, 290, 104, "simulacro", -.02, (lt - .5) / .35, maxw=900)

@e_
def aparca(cr, t, lt, d):
    """Desde la ventana: la pareja aparca a golpecitos contra un cubo de basura; dumi, en primer plano, se tira de los pelos que no tiene."""
    v = math.sin(lt * 5); g = v > .8
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1050):
        capa(cr, ciudad, 1080)
        with en(cr, 900 + 12 * g, 1290, 1, .12 * g): caja(cr, -66, -170, 132, 176, 14); vol(cr, (70, 180, 100), 9); caja(cr, -80, -200, 160, 40, 14); vol(cr, (90, 210, 120), 8)
        auto(cr, 545 + 60 * v, 1290, 1.25, (255, 200, 40), v * .3, techo=(255, 120, 60), dentro=conductor("feliz", t)); tiembla(cr, 830, 1200, 40, -.8, .8, 2, AMARILLO) if g else None
        for p in ([(-200, -200), (110, -200), (150, 500), (60, 1000), (90, 1420), (-200, 1420)], [(1280, -200), (980, -200), (930, 500), (1030, 1000), (1000, 1420), (1280, 1420)]): suave(cr, p); vol(cr, (255, 90, 120), 12)
        caja(cr, -200, 1400, 1480, 90, 16); vol(cr, (255, 240, 220), 12); cr.rectangle(-W, 1484, 3 * W, 1200); vol(cr, (130, 90, 220), 10, som=0, brillo=False)
        dumi(cr, 290, 1690, 1.15, "panico", (.8, -.2), t, mi=(-140, -510), md=(150, -510), codos=(-1, 1), ai=.4, ad=2.7, gc=.05 * math.sin(lt * 34)); gotas(cr, 290, 1010, lt, 3, 1.1)

@e_
def choque(cr, t, lt, d):
    """El choque: las dos estrellas se aplastan y el estallido dorado lanza a dumi hacia atrás."""
    k = ramp(lt, 0, .22); b = rebote((lt - .2) / .45) if lt > .2 else 0; q = max(0, lt - .2)
    with camara(cr, 1.08, 540, 850, 0, 14 * math.exp(-q * 3) * math.sin(lt * 60) * (lt > .2), 12 * math.exp(-q * 3) * math.cos(lt * 53) * (lt > .2)):
        capa(cr, espacio, (50, 10, 110), (190, 40, 160), (255, 140, 90), 65); rayos(cr, 540, 800, LUZ, .4 * min(1, b), 18, lt * .4)
        if b > 0: estallido(cr, 540, 800, 470 * b, (255, 110, 40), 15, lt * .3); estallido(cr, 540, 800, 340 * b, (255, 210, 50), 13, -lt * .4); estallido(cr, 540, 800, 190 * b, BLANCO, 10, lt * .5)
        x = lerp(330, 96, k); muerta(cr, 540 - x, 800, 130, "grito" if k > .5 else "feliz", t, CIAN, (1, 0)); muerta(cr, 540 + x, 800, 130, "grito" if k > .5 else "feliz", t, LILA, (-1, 0))
        for i in range(14): a = TAU * i / 14 + .2; r = 200 + 620 * q; pepita(cr, 540 + math.cos(a) * r, 800 + math.sin(a) * r, 24 + 10 * (i % 3), a=a + lt * 5) if q > 0 else None
        with en(cr, 330 - 40 * q, 1480 - 10 * q, .85, -.5 * min(1, q * 2)): dumi(cr, 0, 0, 1, "panico", (.5, -.8), t, traje="astro", mi=(-210, -440), md=(210, -470), pi=(-110, -30), pd=(120, -60), sombra_=False)
    texto(cr, "¡PUM!", 540, 330, 190, "simulacro", AMARILLO, giro=-.06) if q > .1 else None

@e_
def nace(cr, t, lt, d):
    """Nace el oro: dumi acuna una pepita recién nacida, con chupete, delante de la nube del estallido."""
    m = .1 * math.sin(lt * 4)
    with camara(cr, 1.04 + .08 * ease(lt / d), 520, 1050):
        capa(cr, espacio, (60, 16, 120), (200, 60, 150), (255, 170, 90), 66, dx=10 * lt); rayos(cr, 540, 760, LUZ, .2, 16, lt * .25)
        for i in range(12): a = TAU * i / 12 + lt * .1; r = 330 + 40 * math.sin(lt * 2 + i); elipse(cr, 540 + math.cos(a) * r, 740 + math.sin(a) * r * .75, 130, 110); vol(cr, ((255, 130, 80), (255, 90, 140), (170, 90, 230))[i % 3], 9)
        halo(cr, 540, 740, 420, LUZ, 1); [pepita(cr, 540 + 400 * math.cos(i * 1.05 + lt * .3), 690 + 250 * math.sin(i * 1.05 + lt * .3), 30, a=i + lt) for i in range(6)]
        dumi(cr, 470, 1500, 1.2, "feliz", (.4, .4), t, traje="astro", mi=(-30, -285), md=(190, -315), codos=(1, -1), gi="abierta", gd="abierta", ai=.2, ad=-1.8, gc=m, incl=m * .4)
        with en(cr, 570, 1500 - 1.2 * 360 + 10 * math.sin(lt * 4), 1, m * 1.6): halo(cr, 0, 0, 200, LUZ, .8); suave(cr, [(-130, 20), (-60, 10), (60, 10), (130, 20), (100, 110), (0, 140), (-100, 110)]); vol(cr, (140, 210, 255), 9); pepita(cr, 0, -22, 88, "feliz", t); elipse(cr, 0, 14, 26, 20); vol(cr, ROSA, 6); elipse(cr, 0, 14, 10, 8); plano(cr, BLANCO, 4)
    rotulo(cr, "¡ES ORO!", 540, 290, 126, "simulacro", .03, (lt - .5) / .35)

@e_
def tierras(cr, t, lt, d):
    """Un mar de Tierras macizas de oro hasta el horizonte; dumi, con prismáticos de telescopio, no da crédito."""
    s = lt > d * .48
    with camara(cr, 1.12 - .08 * ease(lt / d), 540, 700):
        capa(cr, espacio, (24, 14, 110), (120, 40, 190), (255, 150, 110), 67)
        halo(cr, 540, 560, 620, (255, 200, 90), .7); capa(cr, muchas_tierras, dy=26 * math.sin(lt * 1.5), dx=-10 * lt)
        for i in range(7): f = (lt * .7 + i * .29) % 1; x = (i * 197) % 1000 + 40; texto(cr, "+", x, 640 + (i * 131) % 600, 60 * math.sin(f * math.pi) + 2, "simulacro", BLANCO, borde=0, fondo=0)
        tierra(cr, 850, 1190, 120, .3 * math.sin(lt)); ojos(cr, 850, 1175, 28, "susto", (-.6, -.3), t); boca(cr, 850, 1240, 26, "susto", t)
        dumi(cr, 380, 1500, 1.1, "duda" if not s else "susto", (.5, -.5), t, traje="astro", mi=(-190, -430 if s else -270), md=(200, -440 if s else -280), sombra_=False)
    rotulo(cr, "2017" if not s else "≈ 200 TIERRAS", 540, 290, 130 if not s else 112, "simulacro", -.03, (lt - (.3 if not s else d * .48)) / .35, maxw=880)

@e_
def reparto(cr, t, lt, d):
    """Llueven anillos en la calle: a dumi le llegan al cuello y le sale uno por cada dedo."""
    k = ease(lt / d)
    with camara(cr, 1.04 + .05 * k, 540, 1000):
        capa(cr, ciudad, 1240, dx=8 * lt)
        for i in range(10): f = (lt * .9 + i * .37) % 1; aro(cr, (i * 283) % 1000 + 40, 380 + 900 * f, 46, f * 6 + i, .5 + .5 * abs(math.sin(f * 9 + i)))
        dumi(cr, 540, 1560, 1.25, "feliz" if lt < d * .5 else "panico", (0, -.4), t, mi=(-220, -480 + 20 * math.sin(lt * 9)), md=(220, -480 - 20 * math.sin(lt * 9)), sombra_=False)
        for s in (-1, 1): [aro(cr, 540 + s * (190 + 24 * j), 1560 - 1.25 * (348 + 34 * j), 40, s * .7, .55) for j in range(3)]
        aro(cr, 550, 1560 - 1.25 * 646, 66, .2, .45)
        capa(cr, monton_aros, dy=lerp(260, -40, k))
        for i in range(8): f = (lt * 1.1 + i * .23) % 1; aro(cr, (i * 367) % 1040 + 20, 500 + 900 * f, 62, f * 5 + i, .5 + .5 * abs(math.cos(f * 8)))
    rotulo(cr, "CASI 40 TRILLONES", 540, 290, 106, "simulacro", .02, (lt - .9) / .35, maxw=900)

@e_
def hunde(cr, t, lt, d):
    """Corte de la Tierra de lava: las pepitas de oro se hunden hasta el núcleo diciendo adiós; dumi, arriba, sobre un flotador."""
    k = ease(lt / d); X, Y, R = 540, 1225, 440
    with camara(cr, 1.02 + .07 * k, 540, 1000):
        capa(cr, espacio, (50, 10, 80), (170, 30, 100), (255, 110, 60), 68, dx=-8 * lt)
        halo(cr, X, Y, R * 1.6, (255, 120, 40), .9); g = np.random.default_rng(4)
        elipse(cr, X, Y, R, R); vol(cr, (210, 50, 50), 14); elipse(cr, X, Y, R * .88, R * .88); vol(cr, (255, 110, 40), 9, som=.2); elipse(cr, X, Y, R * .42, R * .42); vol(cr, (255, 214, 90), 10); ojos(cr, X, Y - 26, 38, "picaro", (0, -.6), t, (255, 214, 90)); boca(cr, X, Y + 62, 40, "feliz", t)
        for i in range(12): a = TAU * i / 12 + .1 * lt; r = R * (.62 + .1 * math.sin(i * 3)); b = 16 + 8 * (i % 3); elipse(cr, X + math.cos(a) * r, Y + math.sin(a) * r, b, b); vol(cr, (255, 170, 60), 5)
        for i in range(9): f = clamp(k * 1.9 - .1 * i); a = -2.85 + i * .32 + .12 * math.sin(lt * 2 + i); r = lerp(R * .95, R * .36, f); pepita(cr, X + math.cos(a) * r, Y + math.sin(a) * r, 54, "susto" if i % 2 else "agotado", t, .3 * math.sin(lt * 4 + i))
        y0 = Y - R + 6 + 7 * math.sin(lt * 3); dumi(cr, X, y0, .56, "susto" if lt < d * .5 else "panico", (0, .9), t, mi=(-170, -330), md=(190, -230), gd="señala", ad=1.2, sombra_=False); elipse(cr, X, y0 - 8, 110, 30); vol(cr, (70, 210, 230), 9); gotas(cr, X, y0 - 340, lt, 3, .7)
    rotulo(cr, "AL NÚCLEO", 540, 230, 110, "simulacro", -.03, (lt - d * .6) / .35)

@e_
def lluvia(cr, t, lt, d):
    """Millones de años después: granizo de meteoritos con pepitas dentro; dumi se tapa con un paraguas que no sirve de nada."""
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000, .008 * math.sin(lt * 40)):
        capa(cr, magma, 1260, dx=-12 * lt)
        for i in range(8):
            f = (lt * .55 + i * .31) % 1; x0 = (i * 251) % 1100 + 140; x, y = x0 - 330 * f, 330 + 1010 * f; r = 46 + 18 * (i % 3)
            for w, c, L in ((r * 1.5, (255, 110, 40), 230), (r * .8, LUZ, 160)): linea(cr, [(x, y), (x + L * .32, y - L)], w, c, .85)
            roca(cr, x, y, r, (130, 90, 130), i); pepita(cr, x - 4, y - 2, r * .5, "feliz" if i % 3 == 0 else None, t, lt * 2 + i)
            polvo(cr, x0 - 340, 1360, (f - .0) * 4, .8, (255, 200, 140)) if f < .25 else None
        for i, (x, y) in enumerate(((770, 1420), (900, 1500), (690, 1530))): elipse(cr, x, y, 110, 32); vol(cr, (60, 30, 80), 8, som=0); pepita(cr, x, y - 16, 44, a=i)
        dumi(cr, 340, 1490, 1.08, "asco" if lt < 1.4 else "picaro", (.6, -.5 if lt < 1.4 else .5), t, mi=(-150, -260), md=(110, -420), gd="agarra", ad=-1.5)
        px, py = 340 + 1.08 * 112, 1490 - 1.08 * 432; linea(cr, [(px, py + 40), (px - 40, py - 330)], 22); linea(cr, [(px, py + 40), (px - 40, py - 330)], 11, MADERA)
        with en(cr, px - 40, py - 320, 1, -.1 + .05 * math.sin(lt * 20)): cr.move_to(-290, 60); cr.curve_to(-250, -150, 250, -150, 290, 60); [cr.curve_to(290 - 145 * i - 40, 20, 290 - 145 * i - 105, 20, 290 - 145 * (i + 1), 60) for i in range(4)]; cr.close_path(); vol(cr, (70, 200, 220), 11); [linea(cr, [(0, -98), (q, 40)], 6) for q in (-145, 0, 145)]; [(elipse(cr, a, b, 26, 18), plano(cr, INK)) for a, b in ((-90, -30), (110, -14))]
    rotulo(cr, "METEORITOS", 540, 280, 112, "simulacro", .02, (lt - d * .62) / .35, maxw=880)

@e_
def duda(cr, t, lt, d):
    """Caso abierto: dumi detective ante el corcho con hilo rojo; la foto del choque… y la de un magnetar que se hace el loco."""
    m = lt > d * .56
    with camara(cr, 1.03 + .05 * ease(lt / d) + .1 * m, 540 if not m else 720, 900):
        capa(cr, corcho)
        foto(cr, 260, 680, 1.05, -.07, (60, 30, 130)); muerta(cr, -52, 4, 34, "susto", t, CIAN); muerta(cr, 52, 4, 34, "susto", t, LILA); estallido(cr, 0, 2, 30, AMARILLO, 8); cr.restore()
        foto(cr, 790, 690, 1.05, .06 + .03 * math.sin(lt * 24) * m, (30, 60, 150)); [linea(cr, [(0, -6), (math.cos(q) * 104, -6 + math.sin(q) * 80)], 9, LUZ) for q in (.3, 1.2, 2.6, 3.7, 5.3)]; muerta(cr, 0, 4, 50, "chulo", t, (255, 130, 150)); cr.restore()
        foto(cr, 520, 960, .8, .03, (120, 40, 90)); texto(cr, "?", 0, 0, 170, "simulacro", AMARILLO); cr.restore()
        for a, b in (((260, 556), (790, 560)), ((260, 556), (520, 866)), ((790, 560), (520, 866))): linea(cr, [a, b], 12); linea(cr, [a, b], 6, ROJO)
        [(elipse(cr, a, b, 17, 17), vol(cr, ROJO, 5)) for a, b in ((260, 556), (790, 560), (520, 866))]
        if m: texto(cr, "¿?", 262, 690, 150 * rebote((lt - d * .56) / .3) + 1, "simulacro", AMARILLO, giro=-.1); flecha(cr, 980, 1130, 880, 850, .3, 40, k=clamp((lt - d * .6) / .4))
        b = 14 * math.sin(lt * 5); dumi(cr, 280, 1520, .95, "duda" if not m else "susto", (.6, -.7), t, mi=(-140, -230), md=(190, -420 + b), gd="agarra", ad=-1.2)
        with en(cr, 280 - 4, 1520 - .95 * 628, .95): elipse(cr, 0, 14, 150, 24); vol(cr, (150, 100, 60), 8); cr.move_to(-104, 8); cr.curve_to(-100, -110, 100, -110, 104, 8); cr.close_path(); vol(cr, (170, 116, 70), 9); caja(cr, -102, -18, 204, 26, 6); vol(cr, (90, 50, 50), 6)
        lx, ly = 280 + .95 * 214, 1520 - .95 * (480 - b); linea(cr, [(lx - 14, ly + 40), (lx + 20, ly - 50)], 28); linea(cr, [(lx - 14, ly + 40), (lx + 20, ly - 50)], 15, MADERA); elipse(cr, lx + 50, ly - 118, 78, 78); col(cr, (190, 240, 255), .45); cr.fill_preserve(); col(cr, INK); cr.set_line_width(26); cr.stroke_preserve(); col(cr, METAL); cr.set_line_width(12); cr.stroke()
    rotulo(cr, "NADIE LO SABE" if not m else "¿OTRA COSA?", 540, 290, 108, "simulacro", -.02, (lt - (d * .25 if not m else d * .56)) / .35, maxw=880)

@e_
def puerta(cr, t, lt, d):
    """La puerta se abre: la pareja con la compra; dumi le explica el choque con dos naranjas."""
    k = ease(lt / .55); s = lt > d * .5
    with camara(cr, 1.03 + .06 * ease(lt / d), 560, 1050):
        capa(cr, recibidor, 1310, dx=-6 * lt); x0, y0, w, h = 600, 560, 400, 760
        caja(cr, x0 - 34, y0 - 34, w + 68, h + 40, 12); vol(cr, (255, 240, 220), 11); cr.save(); cr.rectangle(x0, y0, w, h); cr.clip(); grad(cr, y0, y0 + h, (80, 180, 255), (200, 236, 255)); nube(cr, 720, 720, .8); auto(cr, 900, y0 + h - 60, .8, (255, 200, 40), 0, techo=(255, 120, 60)); cr.rectangle(x0, y0 + h - 60, w, 90); plano(cr, VERDE); cr.restore()
        if k > .25: persona(cr, 790, 1450, 1.04, "feliz" if not s else "duda", (-.7, 0), t, mi=(-130, -230), md=(140, -230), gi="agarra", gd="agarra", **PAR); caja(cr, 860, 1450 - 250, 150, 180, 10); vol(cr, (220, 160, 100), 9); [(elipse(cr, 890 + 40 * i, 1194, 28, 34), vol(cr, (VERDE, ROJO, AMARILLO)[i], 6)) for i in range(3)]
        q = w * (1 - .8 * k); poli(cr, [(x0, y0), (x0 + q, y0 + 34 * k), (x0 + q, y0 + h + 40 * k), (x0, y0 + h)]); vol(cr, (240, 90, 80), 12); elipse(cr, x0 + q - 34 * (1 - .5 * k), y0 + h * .55, 18, 18); vol(cr, AMARILLO, 6)
        a = abs(math.sin(lt * 5)); mx = 50 + 110 * a; dumi(cr, 270, 1500, 1.05, "susto" if not s else "feliz", (.8, 0), t, mi=(-mx, -390), md=(mx + 20, -390), gi="agarra", gd="agarra", ai=-.6, ad=-2.5, codos=(-1, 1))
        for g_, c in ((-1, CIAN), (1, LILA)): muerta(cr, 280 + g_ * 1.05 * mx, 1500 - 1.05 * 440, 54, "feliz", t, c)
        estallido(cr, 280, 1040, 60, AMARILLO, 9) if a < .15 else None
    bocadillo(cr, "¿CÓMO?", 800, 420, 96, (lt - d * .55) / .3, (-10, 150))

@e_
def sifon(cr, t, lt, d):
    """La pareja, de rodillas con la llave inglesa, desmonta el tubo y el anillo cae al cubo; dumi mira por encima."""
    c = d * .66; f = lt > c; b = .35 * math.sin(lt * 9) * (not f)
    with camara(cr, 1.04 + .1 * ease(lt / d), 560, 1200):
        capa(cr, aseo, 1310, dx=6 * lt)
        dumi(cr, 210, 1450, 1.0, "agotado" if lt < d * .4 else "duda" if not f else "susto", (.8, .5), t, mi=(-140, -240), md=(150, -300))
        lavabo(cr, 600, 860, 1.0, t, sifon=not f); cubo(cr, 600, 1330, 1.05)
        if f:
            u = clamp((lt - c) / .4); y = lerp(1090, 1312, u * u); cr.save(); cr.rectangle(0, 0, W, 1332); cr.clip(); anillo(cr, 600, y, 62, "feliz", t, u * 4); cr.restore(); texto(cr, "¡CLONC!", 600, 690, 104, "simulacro", AMARILLO, giro=-.08) if u >= 1 else None
        persona(cr, 900, 1450, 1.0, "enfado" if not f else "chulo", (-.7, -.2 if not f else .3), t, cad=(0, -140), pi=(-70, 0), pd=(80, 0), mi=(-165, -290), md=(120, -170), gi="agarra", ai=-2.2, incl=-.1, **PAR); llave(cr, 900 - 190, 1450 - 330, .95, -.8 + b)

@e_
def viejo(cr, t, lt, d):
    """El anillo, con barba y bastón, al lado de una Tierra bebé con chupete; dumi, detrás, hace la cuenta."""
    b = 10 * math.sin(lt * 3)
    with camara(cr, 1.03 + .06 * ease(lt / d), 540, 1000):
        capa(cr, espacio, (30, 20, 120), (130, 50, 200), (255, 150, 150), 69, dx=-10 * lt); rayos(cr, 360, 900, LUZ, .2, 16, lt * .2)
        dumi(cr, 640, 1330, .8, "feliz" if lt < 1.1 else "susto", (-.6, .4), t, mi=(-190, -430), md=(190, -430), sombra_=False)
        anillo(cr, 340, 1090 + b, 235, None, t, brillo=.9); ojos(cr, 340, 916 + b, 50, "chulo", (.7, .2), t, ORO, ceja=(240, 244, 255)); [(elipse(cr, 344 + s * 52, 918 + b, 62, 64), plano_borde(cr, 9)) for s in (-1, 1)]
        v = 12 * math.sin(lt * 3); suave(cr, [(200, 1190 + b), (270, 1230 + b), (340, 1236 + b), (410, 1230 + b), (480, 1190 + b), (460, 1360 + b), (390 + v, 1470 + b), (340 + v, 1530 + b), (290 + v, 1470 + b), (220, 1360 + b)]); vol(cr, (242, 246, 255), 10); boca(cr, 340, 1258 + b, 34, "feliz", t)
        linea(cr, [(90, 1500), (90, 1120), (50, 1080), (20, 1130)], 32, curva=True); linea(cr, [(90, 1500), (90, 1120), (50, 1080), (20, 1130)], 18, MADERA, curva=True)
        with en(cr, 830, 1330 + b, 1, .1 * math.sin(lt * 5)):
            elipse(cr, 0, 0, 170, 170); vol(cr, (40, 150, 245), 11); cr.save(); elipse(cr, 0, 0, 162, 162); cr.clip(); [(suave(cr, [(a + 62 * math.cos(TAU * i / 7) * (1 + .2 * (i % 2)), q + 50 * math.sin(TAU * i / 7)) for i in range(7)]), vol(cr, (90, 210, 80), 7)) for a, q in ((-120, -90), (120, 30), (-60, 140))]; cr.restore()
            ojos(cr, 0, -30, 38, "susto", (-.8, -.3), t); elipse(cr, 0, 62, 48, 36); vol(cr, ROSA, 8); elipse(cr, 0, 62, 18, 14); vol(cr, BLANCO, 5); caja(cr, -80, -212, 160, 60, 30); vol(cr, ROSA, 9); elipse(cr, 0, -216, 24, 24); vol(cr, BLANCO, 6)
    rotulo(cr, "MÁS VIEJO", 540, 290, 124, "simulacro", .03, (lt - .5) / .35)

@e_
def final(cr, t, lt, d):
    """Final en bucle: dumi se pone el anillo, abre el grifo… y el anillo resbala y sale volando, como al principio."""
    a = lt > d * .4; k = ramp(lt, d * .78, d); X, Y = 660, 1010
    with camara(cr, 1.03 + .04 * ease(lt / d), 620, 1000):
        capa(cr, aseo, 1310, dx=-4 * lt)
        persona(cr, 930, 1470, .95, "feliz" if not a else "panico", (-.8, -.2), t, mi=(-140, -250) if not a else (-190, -430), md=(110, -250), **PAR)
        lavabo(cr, X - 40, Y + 30, .92, t, a)
        hx, hy = lerp(140, 185, a), -430 - 10 * math.sin(lt * 5); dumi(cr, 235, 1490, 1.12, "feliz" if k < .2 else "susto", (.8, -.2), t, mi=(-140, -250), md=(hx, hy), ad=-.5)
        px, py = 235 + 1.12 * (hx + 60), 1490 + 1.12 * (hy - 34)
        anillo(cr, lerp(px, 480, k), lerp(py, 760, k) - 60 * math.sin(k * math.pi), lerp(50, 88, k), "feliz" if k < .2 else "panico", t, -.4 * k); tiembla(cr, px, py, 70, -1.2, -.2, 2, AMARILLO) if not a else None
