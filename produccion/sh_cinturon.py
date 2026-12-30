"""Escenas del Short Y16: ¿y si te comprimieras hasta ser un agujero negro? (estilo VIVO, ver ESTILO.md)
Un cinturón dorado con cara tiene un último agujero que es negro. dumi se lo aprieta y encoge: mota, átomo, protón y agujero negro. La vecina de abajo (moño, gafas, bata rosa) lo sufre."""
import os, math
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["simulacro"]
from vivo_demo import tierra

NAME = "Y16_cinturon"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y16_cinturon_voz.json"
HOOK = "¿Y SI TE COMPRIMIERAS HASTA SER UN AGUJERO NEGRO?"
ACCENT = ("PANTALONES", "CINTURÓN", "NEGRO", "HUECO", "MOTA", "SUELO", "VECINA", "ÁTOMO", "PROTÓN", "OCHO", "TIERRA", "ALFILER", "CLIC", "TRAGAS", "NADA", "HAWKING", "EVAPORAN", "DEPRISA", "TREINTA", "LUZ", "CENTÍMETRO", "ENERGÍA", "BOMBAS", "TEORÍA", "TIRANTES")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: LA PRÓXIMA SIMULACIÓN"
ROOT = 49.0
VIVO = True
SFX = dict(ojo="hit", mota="whoosh", suelo="boom", proton="whoosh", niasi="whoosh", alfiler="pop", clic="hit", nada="pop", hawking="whoosh", prisa="pop", dura="hit", luz="whoosh", boom="boom", bombas="hit", visto="whoosh", final="whoosh")
e_ = esc(globals())
VEC = dict(peinado="moño", pelo=(190, 180, 214), gafas=True, ropa=(255, 110, 160), falda=(255, 110, 160))
CUERO = (176, 84, 40); ORO = (255, 200, 40); LILA = (190, 120, 255); LUZ = (255, 240, 150); PANT = (50, 60, 130); AMA = (255, 196, 20)

# ---------- objetos de este vídeo ----------
def remolino(cr, x, y, r, t, c=((255, 120, 60), (255, 206, 60), LILA), k=.36):
    """Disco de gas alrededor de un agujero negro: anillos rotos que giran."""
    halo(cr, x, y, r * 2.3, LILA, .8)
    for i, cc in enumerate(c):
        q = r * (1.75 - .22 * i)
        for j in range(3):
            for w, z in ((r * .2, INK), (r * .13, cc)): elipse(cr, x, y, q, q * k, t * (2 + i) + j * TAU / 3, t * (2 + i) + j * TAU / 3 + 1.75); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, z); cr.set_line_width(w); cr.stroke()
def negro(cr, x, y, r, expr="normal", t=0.0, mira=(0, 0), disco=True):
    """dumi convertido en agujero negro: bola negra con sus dianas a los lados y sus ojos."""
    if disco: remolino(cr, x, y, r, t)
    else: halo(cr, x, y, r * 1.7, LILA, .8)
    with en(cr, x, y, r / 118): _d(cr, -112); _d(cr, 112)
    elipse(cr, x, y, r, r); vol(cr, (34, 18, 62), max(5, r * .07), luz=.12, som=.3); cr.new_path(); cr.arc(x, y, r * .82, TAU * .55, TAU * .7); col(cr, LILA, .9); cr.set_line_width(r * .08); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    if expr == "feliz": [(cr.new_sub_path(), cr.arc(x + s * r * .3, y - r * .08, r * .2, TAU * .5 + .15, TAU - .15), col(cr, AMA), cr.set_line_width(r * .08), cr.stroke()) for s in (-1, 1)]
    else: ojos(cr, x, y - r * .16, r * .31, expr, mira, t, (60, 34, 100), ceja=AMA)
    if expr in ("agotado", "normal"): linea(cr, [(x + q * r * .3, y + r * (.46 + (.05 if i % 2 else -.03))) for i, q in enumerate((-.8, -.4, 0, .4, .8))], r * .07, AMA, curva=True)
    else: boca(cr, x, y + r * .46, r * .3, expr, t)
def _d(cr, x):
    elipse(cr, x, 6, 34, 34); vol(cr, BLANCO, 7, som=.2)
    for a in (0, TAU / 2): cr.move_to(x, 6); cr.arc(x, 6, 27, a, a + TAU / 4); cr.close_path(); plano(cr, INK)
def hebilla(cr, x, y, e, expr="picaro", t=0.0, mira=(0, 0), a=0.0):
    with en(cr, x, y, e, a): caja(cr, -110, -100, 220, 200, 34); vol(cr, ORO, 11); caja(cr, -78, -70, 156, 140, 20); vol(cr, (255, 226, 120), 7); ojos(cr, 0, -16, 32, expr, mira, t, (255, 226, 120)); boca(cr, 0, 40, 28, expr, t)
def correa(cr, x0, y0, x1, y1, w, c=CUERO):
    for g, cc in ((w + 20, INK), (w, c), (w * .8, cla(c, .12))): linea(cr, [(x0, y0), (x1, y1)], g, cc)
    n = int(math.hypot(x1 - x0, y1 - y0) / 34); [linea(cr, [(lerp(x0, x1, (i + .2) / n), lerp(y0, y1, (i + .2) / n) + s * w * .36), (lerp(x0, x1, (i + .65) / n), lerp(y0, y1, (i + .65) / n) + s * w * .36)], max(4, w * .05), ORO, .9) for i in range(n) for s in (-1, 1)]
def puesto(cr, expr="picaro", t=0.0, cola=0.0):
    """Cinturón puesto (coordenadas de los pies de dumi)."""
    poli(cr, [(50, -236), (150 + cola, -262), (160 + cola, -226), (50, -200)]); vol(cr, CUERO, 7); [(elipse(cr, q, -232 - (q - 60) * .12, 5, 5), plano(cr, INK)) for q in (84, 108, 132)]; caja(cr, -80, -242, 160, 46, 12); vol(cr, CUERO, 8); hebilla(cr, 0, -219, .36, expr, t)
def caidos(cr):
    """Calzoncillos de lunares y pantalones en los tobillos."""
    cr.move_to(-72, -240); cr.line_to(72, -240); cr.line_to(84, -140); cr.line_to(14, -132); cr.line_to(0, -168); cr.line_to(-14, -132); cr.line_to(-84, -140); cr.close_path(); vol(cr, (250, 250, 255), 9, guarda=True); cr.save(); cr.clip(); [(elipse(cr, -60 + 40 * (i % 4) + 18 * (i // 4 % 2), -216 + 32 * (i // 4), 9, 9), plano(cr, ROJO)) for i in range(12)]; cr.restore(); cr.new_path(); caja(cr, -76, -248, 152, 24, 8); vol(cr, ROJO, 7)
    suave(cr, [(-140, -8), (-150, -52), (-90, -78), (-30, -58), (30, -58), (90, -78), (150, -52), (140, -8), (50, 4), (-50, 4)]); vol(cr, PANT, 10); [linea(cr, [(q, -52), (q + 24, -36), (q + 6, -18)], 6, osc(PANT, .6), curva=True) for q in (-104, -52, 30, 82)]
def tirantes(cr):
    for s in (-1, 1): linea(cr, [(s * 48, -414), (s * 46, -214)], 30); linea(cr, [(s * 48, -414), (s * 46, -214)], 18, ROJO); caja(cr, s * 46 - 15, -240, 30, 34, 6); vol(cr, ORO, 6)
def bola(cr, x, y, r, expr="chulo", t=0.0, mira=(0, 0)):
    halo(cr, x, y, r * 1.5, (255, 120, 110), .7); elipse(cr, x, y, r, r); vol(cr, (246, 64, 84), max(8, r * .04), d=.14); ojos(cr, x, y - r * .2, r * .2, expr, mira, t, (246, 64, 84)); boca(cr, x, y + r * .3, r * .22, expr, t); q = r * .15; X, Y = x + r * .5, y - r * .66; linea(cr, [(X - q, Y), (X + q, Y)], r * .1, BLANCO); linea(cr, [(X, Y - q), (X, Y + q)], r * .1, BLANCO)
def pelusa(cr, x, y, r, expr, t, c=(200, 190, 225), mira=(0, 0)):
    for i in range(22): a = TAU * i / 22 + .1 * math.sin(t * 3 + i); linea(cr, [(x, y), (x + math.cos(a) * r * 1.25, y + math.sin(a) * r * 1.25), (x + math.cos(a + .35) * r * 1.5, y + math.sin(a + .35) * r * 1.5)], 9, osc(c, .4), curva=True)
    suave(cr, [(x + math.cos(TAU * i / 14) * r * (1 + .1 * math.sin(i * 5)), y + math.sin(TAU * i / 14) * r * (1 + .1 * math.cos(i * 7))) for i in range(14)]); vol(cr, c, 9); ojos(cr, x, y - r * .15, r * .26, expr, mira, t, c); boca(cr, x, y + r * .4, r * .24, expr, t)
def bomba(cr, x, y, e, expr, t, a=0.0):
    with en(cr, x, y, e, a):
        [(poli(cr, [(s * 20, -80), (s * 66, -128), (s * 66, -76), (s * 30, -40)]), vol(cr, (90, 100, 160), 7)) for s in (-1, 1)]; cr.move_to(0, 96); cr.curve_to(-72, 60, -66, -60, -24, -96); cr.line_to(24, -96); cr.curve_to(66, -60, 72, 60, 0, 96); cr.close_path(); vol(cr, (80, 100, 150), 9); caja(cr, -52, -56, 104, 18, 6); vol(cr, ROJO, 5); ojos(cr, 0, -8, 18, expr, (0, .3), t, (80, 100, 150)); boca(cr, 0, 34, 17, expr, t)
def estallido(cr, x, y, r, c, n=14, a=0.0, dent=.62):
    poli(cr, [(x + math.cos(a + TAU * i / (2 * n)) * r * (1 if i % 2 == 0 else dent) * (1 + .1 * math.sin(i * 7)), y + math.sin(a + TAU * i / (2 * n)) * r * (1 if i % 2 == 0 else dent) * (1 + .1 * math.sin(i * 7))) for i in range(2 * n)]); vol(cr, c, 12, d=.05)
def bocata(cr, x, y, r, a, c=(255, 250, 220)):
    elipse(cr, x, y, r, r); plano(cr, c, 0, a)

# ---------- escenas ----------
@e_
def pantalon(cr, t, lt, d):
    """Gancho: pantalones por los tobillos y calzoncillos de lunares, el armario detrás. Corte: se los sube y tira del cinturón, que sonríe."""
    c = d * .42
    if lt < c:
        with camara(cr, 1.05 + .08 * ease(lt / c), 500, 1050):
            capa(cr, vestidor, 1290, dx=-6 * lt); v = 5 * math.sin(lt * 26)
            dumi(cr, 500 + v, 1500, 1.32, "panico" if lt < 1.0 else "susto", (.1, .8), t, pant=AMA, delante=caidos, mi=(-170, -300 - 20 * math.sin(lt * 12)), md=(170, -300 + 20 * math.sin(lt * 12)), pi=(-64, 0), pd=(64, 0), gc=.05 * math.sin(lt * 9)); gotas(cr, 500, 640, lt + .2, 3, 1.3)
    else:
        q = lt - c; k = abs(math.sin(q * 5))
        with camara(cr, 1.12 + .14 * ease(q / (d - c)), 560, 1200):
            capa(cr, vestidor, 1290, dx=10 * q)
            dumi(cr, 480, 1540, 1.4, "enfado", (.6, .5), t, delante=lambda cr: puesto(cr, "picaro", t, 60 + 40 * k), mi=(-120, -250), md=(214 + 40 * k, -262), gd="agarra", ad=0, gi="puño", incl=-.08 * k); gotas(cr, 420, 640, lt, 3, 1.3); tiembla(cr, 480, 1230, 190, TAU / 2 - .3, TAU / 2 + .3)

@e_
def ojo(cr, t, lt, d):
    """Primer plano del cinturón gigante: agujeros normales y el último, un remolino que se traga calcetines."""
    with camara(cr, 1.05 + .14 * ease(lt / d), 720, 860, -.02):
        capa(cr, vestidor, 1290, dx=-30 - 10 * lt, blur=8); correa(cr, -200, 860, 1160, 860, 300); hebilla(cr, 120, 860, 1.75, "picaro", t, (.9, 0))
        for x in (400, 560): elipse(cr, x, 860, 36, 36); vol(cr, (80, 30, 20), 9, som=0)
        remolino(cr, 830, 860, 104, t * 1.6, k=.8); elipse(cr, 830, 860, 104, 104); vol(cr, (24, 10, 48), 10, luz=.1)
        for i, c in enumerate(((255, 90, 120), (60, 210, 200), AMARILLO)):
            f = (lt * .55 + i / 3) % 1; a = 1 + i * 2.1 + f * 5; r = 420 * (1 - f) + 30
            with en(cr, 830 + math.cos(a) * r, 860 + math.sin(a) * r, 1.5 * (1 - f) + .1, a): caja(cr, -20, -60, 40, 80, 12); vol(cr, c, 7); caja(cr, -20, 0, 74, 38, 18); vol(cr, c, 7); caja(cr, -22, -64, 44, 20, 6); vol(cr, BLANCO, 5)
        dumi(cr, 330, 1760, 1.05, "susto" if lt > .7 else "duda", (.8, -.8), t, md=(230, -470), gd="señala", mi=(-150, -300), sombra_=False)
    flecha(cr, 560, 560, 760, 730, -.25, 46, k=ease((lt - .5) / .4))

@e_
def mota(cr, t, lt, d):
    """Tira y encoge a tirones con una lluvia de aire que sale de él. Corte: a ras de suelo entre pelusas con cara."""
    c = d * .46
    if lt < c:
        n = min(3, int(lt / c * 4)); f = clamp((lt / c * 4 - n) / .4); S = (1.35, 1.0, .66, .36, .16); e = lerp(S[n], S[n + 1], rebote(f))
        with camara(cr, 1.05 + .1 * ease(lt / c), 540, 1300):
            capa(cr, vestidor, 1290, dx=8 * lt); y = 1500
            for i in range(9): a = TAU * i / 9; r = (180 + 420 * f) * e; elipse(cr, 540 + math.cos(a) * r, y - 330 * e + math.sin(a) * r, 26 * (1 - f) + 2, 26 * (1 - f) + 2); vol(cr, (190, 236, 255), 5)
            dumi(cr, 540, y, e, "panico", (0, .2), t, delante=lambda cr: puesto(cr, "feliz", t, 80), md=(240, -262), gd="agarra", ad=0, mi=(-130, -250), gi="puño")
            [flecha(cr, 540 + s * 430, y - 660 * e - 170, 540 + s * (190 * e + 50), y - 430 * e - 30, -s * .1, 40, k=ease(lt / .4)) for s in (-1, 1)]
    else:
        q = lt - c
        with camara(cr, 1.04 + .1 * ease(q / (d - c)), 540, 1150):
            capa(cr, tarima_macro, dx=-12 * q)
            pelusa(cr, 830, 1130 + 8 * math.sin(q * 4), 220, "duda", t, mira=(-.9, .3)); pelusa(cr, 150, 1010 + 6 * math.sin(q * 5), 130, "feliz", t, (255, 190, 214))
            dumi(cr, 420, 1480, .92, "susto", (.8, -.6), t, delante=lambda cr: puesto(cr, "picaro", t, 20), mi=(-170, -420), md=(170, -420))
        rotulo(cr, "0,007 mm", 540, 290, 136, "simulacro", -.03, (q - .3) / .3)

def tarima_macro(cr):
    """Suelo del vestidor visto por una mota: tablones enormes, migas y la pata del armario."""
    grad(cr, 0, H, (90, 60, 190), (170, 110, 240), (255, 170, 190)); caja(cr, 690, -200, 420, 1000, 30); vol(cr, (255, 150, 70), 16); caja(cr, 650, 760, 500, 150, 40); vol(cr, (220, 110, 50), 14)
    poli(cr, [(-W, 900), (2 * W, 900), (2 * W, 2 * H), (-W, 2 * H)]); vol(cr, (232, 150, 96), 12, som=0, brillo=False)
    for i in range(-5, 6): linea(cr, [(540 + i * 190, 906), (540 + i * 620, H * 1.2)], 18, osc((232, 150, 96), .5))
    g = np.random.default_rng(5); [roca(cr, g.uniform(-50, 1130), g.uniform(960, 1850), 22 + 40 * g.random(), (255, 214, 130), i) for i in range(14)]
    linea(cr, [(-50, 1700), (300, 1600), (700, 1760), (1150, 1640)], 26, (90, 50, 90), curva=True); linea(cr, [(-50, 1700), (300, 1600), (700, 1760), (1150, 1640)], 12, (60, 200, 200), curva=True)

@e_
def suelo(cr, t, lt, d):
    """Corte del edificio: la mota atraviesa el suelo como una bala. Corte: la vecina, con un agujero en el techo y otro en la alfombra."""
    c = d * .5
    if lt < c:
        k = clamp((lt - .5) / (c - .5)); yy = lerp(664, 1330, k ** 1.6)
        with camara(cr, 1.05 + .06 * ease(lt / c), 540, 900, 0, 10 * math.sin(lt * 70) * (.5 < lt < .9), 8 * math.cos(lt * 63) * (.5 < lt < .9)):
            cr.save(); cr.rectangle(-W, -H, 3 * W, H + 740); cr.clip(); cr.translate(0, -620); capa(cr, vestidor, 1290); cr.restore()
            cr.save(); cr.rectangle(-W, 860, 3 * W, 3 * H); cr.clip(); cr.translate(0, 120); capa(cr, salita, 1290); cr.restore()
            cr.rectangle(-W, 730, 3 * W, 130); vol(cr, (150, 140, 180), 12, som=.2, brillo=False); [(elipse(cr, 40 + i * 90, 770 + 40 * (i % 2), 22, 14), vol(cr, (190, 180, 214), 5)) for i in range(12)]
            if lt > .5: poli(cr, [(500, 726), (580, 726), (560, 790), (590, 866), (490, 866), (520, 790)]); plano(cr, (60, 34, 90), 9); grietas(cr, 540, 735, 260, 9, 3, ease((lt - .5) / .3))
            [linea(cr, [(540 + q, yy - 60), (540 + q, max(yy - 380, 560))], 9, BLANCO, .8) for q in (-34, 0, 34)] if k > 0 else None
            persona(cr, 300, 1680, .92, "normal" if lt < .6 else "susto", (.4, -.9 if lt > .6 else .2), t, mi=(-120, -270), md=(140, -300), **VEC)
            halo(cr, 540, yy, 110, LUZ, .9); dumi(cr, 540, yy + 56, .22, "panico", (0, .8), t, mi=(-160, -460), md=(160, -460), sombra_=False)
            for i in range(8): f = clamp((lt - .55) / .9); poli(cr, [(540 + (i - 3.5) * 60 * f, 860 + 420 * f * f + 20 * (i % 3)), (570 + (i - 3.5) * 60 * f, 880 + 420 * f * f), (545 + (i - 3.5) * 60 * f, 900 + 420 * f * f)]); vol(cr, (220, 214, 236), 5) if f > 0 else cr.new_path()
        rotulo(cr, "70 kg", 800, 330, 120, "simulacro", .05, (lt - .35) / .3)
    else:
        q = lt - c
        with camara(cr, 1.05 + .08 * ease(q / (d - c)), 540, 1050):
            capa(cr, salita, 1290, dx=-8 * q); poli(cr, [(610, -100), (760, -100), (730, 250), (650, 260)]); col(cr, LUZ, .3); cr.fill(); elipse(cr, 690, 1510, 130, 36); vol(cr, (50, 26, 80), 10, som=0); grietas(cr, 690, 1510, 330, 9, 6)
            persona(cr, 330, 1500, 1.2, "enfado", (.8, .8), t, mi=(-120, -250), md=(200, -330 + 16 * math.sin(q * 16)), gd="señala", ad=.6, gi="puño", **VEC)
            for i in range(3): elipse(cr, 690 + 26 * math.sin(q * 3 + i), 1460 - 70 * i - 40 * (q % 1), 34 + 10 * i, 26 + 8 * i); plano(cr, (230, 220, 240), 0, .7 - .2 * i)
        bocadillo(cr, "¡PERDÓN!", 740, 1240, 92, (q - .15) / .25, (-40, 210))

def _atomo(cr, x, y, r, t):
    for i in range(3):
        with en(cr, x, y, 1, i * TAU / 6 + .2): elipse(cr, 0, 0, r, r * .36); col(cr, INK); cr.set_line_width(20); cr.stroke(); elipse(cr, 0, 0, r, r * .36); col(cr, ((90, 230, 255), (255, 210, 80), (255, 130, 200))[i]); cr.set_line_width(10); cr.stroke(); a = t * (4 + i) + i; elipse(cr, math.cos(a) * r, math.sin(a) * r * .36, 34, 34); vol(cr, AMARILLO, 8)
@e_
def proton(cr, t, lt, d):
    """Primero, tan pequeño como un átomo (se sienta en la órbita); corte: cara a cara con un protón."""
    c = d * .56; k = ease(lt / c)
    if lt < c:
        with camara(cr, 1.04 + .3 * k, 540, 860):
            capa(cr, espacio, (10, 50, 130), (30, 120, 210), (150, 110, 250), 92, dx=-14 * lt); bola(cr, 540, 860, 74, "normal", t); _atomo(cr, 540, 860, 430, t); dumi(cr, 540, 1500 - 110 * k, .74 - .22 * k, "susto", (0, -.9), t, delante=lambda cr: puesto(cr, "picaro", t, 80), mi=(-130, -250), md=(240, -262), gd="agarra", ad=0, sombra_=False)
        rotulo(cr, "ÁTOMO", 540, 290, 140, "simulacro", -.03, (lt - d * .3) / .25)
    else:
        q = lt - c
        with camara(cr, 1.04 + .08 * q, 540, 900):
            capa(cr, espacio, (60, 10, 90), (190, 40, 130), (255, 150, 90), 93, dx=10 * q); bola(cr, 700, 800, 290, "chulo", t, (-.8, .5)); dumi(cr, 280, 1480, .84, "duda", (.8, -.6), t, delante=lambda cr: puesto(cr, "picaro", t, 40), mi=(-140, -260), md=(140, -260), sombra_=False)
        rotulo(cr, "PROTÓN", 540, 290, 140, "simulacro", .03, (q - .1) / .25)

@e_
def niasi(cr, t, lt, d):
    """El protón, enorme, se ríe de dumi, que tira del cinturón con el pie apoyado en él."""
    k = abs(math.sin(lt * 5)); g = 1 + .14 * ease(lt / d)
    with camara(cr, 1.05, 540, 960, .006 * math.sin(lt * 30)):
        capa(cr, espacio, (60, 10, 90), (190, 40, 130), (255, 150, 90), 93, dx=14 * lt); bola(cr, 760, 820, 430 * g, "feliz" if lt > d * .4 else "chulo", t, (-.7, .7))
        dumi(cr, 270, 1500, .84, "agotado" if lt < d * .5 else "panico", (.5, -.4), t, delante=lambda cr: puesto(cr, "enfado", t, 90 + 60 * k), md=(260 + 50 * k, -262), gd="agarra", ad=0, mi=(-130, -250), gi="puño", incl=-.18 * k, sombra_=False); gotas(cr, 250, 960, lt, 4, 1.1)
    rotulo(cr, "÷ 8.000.000.000", 540, 290, 116, "simulacro", -.02, (lt - d * .42) / .3, maxw=940)

@e_
def alfiler(cr, t, lt, d):
    """La Tierra con el signo + y cara de protón; delante, dumi sostiene un alfiler: esa cabecita es él."""
    c = d * .5; z = ease((lt - c) / .7)
    with camara(cr, 1.04 + .75 * z, 640, 1060):
        capa(cr, espacio, (14, 30, 110), (40, 80, 200), (150, 120, 250), 94, dx=-10 * lt); tierra(cr, 540, 640, 330, .3 + lt * .12); ojos(cr, 540, 580, 62, "duda" if lt < c else "susto", (.2, .8), t, (30, 140, 240)); boca(cr, 540, 740, 60, "normal" if lt < c else "susto", t)
        dumi(cr, 390, 1590, .96, "duda", (.7, -.1), t, md=(230, -390), gd="agarra", ad=-.2, mi=(-150, -260), sombra_=False)
        X, Y = 640, 1040; linea(cr, [(X, Y), (X - 4, Y + 290)], 18); linea(cr, [(X, Y), (X - 4, Y + 290)], 8, (220, 230, 245)); mano(cr, 634, 1218, -.1, "agarra", AMA, .95); halo(cr, X, Y, 90, LUZ, .7); elipse(cr, X, Y, 34, 34); vol(cr, (60, 30, 100), 7); ojos(cr, X, Y - 4, 10, "susto", (0, 0), t, (60, 30, 100), ceja=AMA)
    flecha(cr, 880, 780, 726, 985 - 20 * z, .2, 40, k=ease((lt - .5) / .4) * (1 - z)); rotulo(cr, "TÚ", 890, 1010, 120, "simulacro", .06, (lt - c - .3) / .3)

@e_
def clic(cr, t, lt, d):
    """La hebilla se cierra, dumi se hunde en sí mismo y queda el agujero negro con sus dianas."""
    c = d * .3
    if lt < c:
        k = clamp(lt / c); S = 1.25 * (1 - ease(k) ** 2) + .02
        with camara(cr, 1.05 + .2 * k, 540, 960):
            capa(cr, espacio, (30, 8, 90), (120, 30, 190), (255, 90, 170), 95); rayos(cr, 540, 960, LILA, .3, 16, -lt)
            with en(cr, 540, 960, 1, 9 * k * k): dumi(cr, 0, 330 * S, S, "panico", (0, 0), t, mi=(-210, -440), md=(210, -440), pi=(-120, -20), pd=(120, -20), sombra_=False)
            for i in range(10): a = TAU * i / 10; r = 900 * (1 - k); linea(cr, [(540 + math.cos(a) * r, 960 + math.sin(a) * r), (540 + math.cos(a) * (r + 170), 960 + math.sin(a) * (r + 170))], 14, BLANCO, .8)
        texto(cr, "¡CLIC!", 540, 340, 200, "simulacro", AMARILLO, giro=-.05)
    else:
        q = lt - c; b = rebote(q / .4)
        with camara(cr, 1.04 + .08 * ease(q / (d - c)), 540, 900):
            capa(cr, espacio, (30, 8, 90), (120, 30, 190), (255, 90, 170), 95, dx=-8 * q); rayos(cr, 540, 900, LILA, .2, 16, q * .4); negro(cr, 540, 900, 250 * b, "susto" if q < 1 else "feliz", t)
            for i in range(26): a = i * 2.4; r = 200 + 34 * i * min(q * 2, 1); x, y = 540 + math.cos(a) * r, 700 + math.sin(a) * r * .8 + 160 * q * q; (caja(cr, x - 12, y - 18, 24, 36, 5), vol(cr, ((255, 90, 120), AMARILLO, (60, 220, 200), (110, 150, 255))[i % 4], 5))
            hebilla(cr, 540, 1330 + 10 * math.sin(q * 6), .95, "feliz", t); correa(cr, 60, 1330, 420, 1330, 96); correa(cr, 660, 1330, 1020, 1330, 96)
        rotulo(cr, "¡ENHORABUENA!", 540, 300, 112, "simulacro", -.03, (q - .2) / .3, maxw=900)

@e_
def nada(cr, t, lt, d):
    """El agujero negro intenta tragarse a la vecina: ni el té se mueve. Corte: primer plano de los dos, ella le sopla."""
    c = d * .52
    if lt < c:
        with camara(cr, 1.04 + .07 * ease(lt / c), 540, 1050):
            capa(cr, salita, 1290, dx=8 * lt); f = .04 * math.sin(lt * 34); negro(cr, 770, 830 + 14 * math.sin(lt * 3), 135 * (1 + f), "enfado", t, (-.9, .3))
            [linea(cr, [(560 - 60 * ((lt * 1.6 + i / 3) % 1), 760 + 70 * i), (600 - 60 * ((lt * 1.6 + i / 3) % 1), 766 + 66 * i)], 10, BLANCO, .8) for i in range(3)]
            persona(cr, 300, 1510, 1.2, "duda", (.9, -.4), t, mi=(-130, -250), md=(120, -330), gd="agarra", **VEC); taza(cr, 300 + 1.2 * 150, 1510 - 1.2 * 340, 1.0, t)
    else:
        q = lt - c
        with camara(cr, 1.06 + .1 * ease(q / (d - c)), 600, 900):
            capa(cr, salita, 1290, dx=-40 - 8 * q, blur=6); persona(cr, 300, 1830, 1.75, "chulo", (.9, -.1), t, mi=(-130, -250), md=(170, -380), gd="agarra", sombra_=False, **VEC); taza(cr, 300 + 1.75 * 200, 1830 - 1.75 * 390, 1.4, t)
            negro(cr, 800, 720 + 12 * math.sin(q * 4), 150, "agotado", t, (-.8, .4)); gotas(cr, 800, 620, q, 3, 1.1)
        rotulo(cr, "CASI NADA", 540, 290, 128, "simulacro", .02, (q - .5) / .3)
def taza(cr, x, y, e, t):
    with en(cr, x, y, e): [linea(cr, [(q, -50), (q + 10 * math.sin(t * 4 + q), -80), (q - 6, -112)], 8, BLANCO, .8, curva=True) for q in (-14, 16)]; elipse(cr, 46, -10, 22, 20); col(cr, INK); cr.set_line_width(18); cr.stroke(); elipse(cr, 46, -10, 22, 20); col(cr, BLANCO); cr.set_line_width(8); cr.stroke(); cr.move_to(-46, -44); cr.line_to(46, -44); cr.curve_to(44, 20, 20, 34, 0, 34); cr.curve_to(-20, 34, -44, 20, -46, -44); cr.close_path(); vol(cr, (120, 220, 255), 8); elipse(cr, 0, -44, 46, 10); vol(cr, (190, 100, 50), 6, som=0)

@e_
def hawking(cr, t, lt, d):
    """Clase: dumi, con puntero, y en la pizarra un agujero negro que suelta vapor; luego la fórmula cobra vida y se evapora de verdad."""
    c = d * .45; k = ease((lt - c) / (d - c))
    with camara(cr, 1.03 + .08 * ease(lt / d), 560, 900):
        capa(cr, clase, 1290, dx=-7 * lt); r = lerp(140, 78, k)
        for i in range(12):
            f = (lt * .6 + i / 12) % 1; a = -TAU / 4 + (i - 5.5) * .5; R = r + 40 + 190 * f; x, y = 560 + math.cos(a) * R, 700 + math.sin(a) * R * .8
            elipse(cr, x, y, 14 + 24 * f, 12 + 20 * f); plano(cr, ((255, 240, 170), (190, 230, 255), (255, 180, 220))[i % 3], 0, .95 * (1 - f))
        negro(cr, 560, 700, r, "normal" if lt < c else "susto", t, (0, -.5), disco=lt < c); gotas(cr, 560, 640, lt, 4, 1.1) if lt > c else None
        dumi(cr, 250, 1530, 1.1, "normal" if lt < c else "susto", (.7, -.7), t, mi=(-140, -250), md=(180, -430), gd="agarra", ad=-.9); linea(cr, [(250 + 1.1 * 190, 1530 - 1.1 * 445), (540, 880)], 20); linea(cr, [(250 + 1.1 * 190, 1530 - 1.1 * 445), (540, 880)], 9, (255, 220, 150))
        persona(cr, 860, 1530, .96, "duda" if lt < c else "susto", (-.6, -.7), t, mi=(-120, -260), md=(120, -260), **VEC)
    rotulo(cr, "SE EVAPORAN", 540, 290, 124, "simulacro", -.02, (lt - d * .62) / .3, maxw=900)

@e_
def prisa(cr, t, lt, d):
    """Tres agujeros negros en fila: el grande ronca, el mediano suda y el pequeño hace ¡puf!"""
    p = d * .52
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 950):
        capa(cr, espacio, (10, 40, 110), (30, 110, 190), (120, 220, 220), 96, dx=12 * lt); negro(cr, 330, 700, 210, "feliz", t); [texto(cr, "z", 500 + 40 * i, 470 - 46 * i - 10 * math.sin(lt * 4 + i), 60 + 18 * i, "simulacro", BLANCO) for i in range(3)]
        negro(cr, 830, 900 + 8 * math.sin(lt * 9), 112 - 14 * ease(lt / d), "agotado", t); gotas(cr, 830, 830, lt, 3, .9)
        if lt < p: negro(cr, 380 + 8 * math.sin(lt * 50), 1280, 62 * (1 - .5 * ease(lt / p)), "panico", t, disco=False); [bocata(cr, 380 + math.cos(i * 1.05) * (70 + 90 * ((lt * 2 + i / 6) % 1)), 1280 + math.sin(i * 1.05) * (70 + 90 * ((lt * 2 + i / 6) % 1)), 14, 1 - (lt * 2 + i / 6) % 1) for i in range(6)]
        else: q = lt - p; estallido(cr, 380, 1280, 210 * rebote(q / .3), LUZ, 12, q); texto(cr, "¡PUF!", 380, 1280, 110, "simulacro", ROJO, giro=-.08)
        dumi(cr, 830, 1560, .66, "duda" if lt < p else "panico", (-.8, -.3), t, traje="astro", casco=True, mi=(-190, -400 if lt > p else -260), md=(150, -400 if lt > p else -260), sombra_=False)

@e_
def dura(cr, t, lt, d):
    """Un cronómetro gigante con cara; dumi aprieta el botón y ya ha terminado."""
    p = d * .34; j = 9 * math.exp(-3 * max(lt - p, 0)) * math.sin(lt * 80) if lt > p else 0
    with camara(cr, 1.04 + .07 * ease(lt / d), 540, 950):
        capa(cr, clase, 1290, (60, 190, 220), dx=9 * lt); X, Y = 610 + j, 860; caja(cr, X - 40, Y - 420 + (24 if p < lt < p + .3 else 0), 80, 110, 16); vol(cr, ROJO, 11); elipse(cr, X, Y, 330, 330); vol(cr, ORO, 14); elipse(cr, X, Y, 272, 272); vol(cr, (255, 252, 240), 10, som=.18)
        [linea(cr, [(X + math.sin(TAU * i / 12) * 226, Y - math.cos(TAU * i / 12) * 226), (X + math.sin(TAU * i / 12) * 252, Y - math.cos(TAU * i / 12) * 252)], 13) for i in range(12)]; ojos(cr, X, Y - 60, 50, "normal" if lt < p else "susto", (-.6, .3), t, (255, 252, 240)); boca(cr, X, Y + 74, 40, "normal" if lt < p else "susto", t); linea(cr, [(X, Y + 160), (X + 190, Y + 40)], 16, ROJO); elipse(cr, X, Y + 160, 18, 18); vol(cr, INK, 0)
        dumi(cr, 230, 1540, 1.05, "normal" if lt < p else "susto", (.7, -.5), t, mi=(-140, -260), md=(190, -470 if lt < p else -380), gd="señala"); sombra(cr, 640, 1500, 300)
        if lt > p: caja(cr, 420, 1270, 560, 150, 24); vol(cr, (44, 40, 66), 12); texto(cr, "¡YA ESTÁ!", 700, 1345, 100, "simulacro", AMARILLO, fondo=.06, maxw=490)
    rotulo(cr, "0,00000000003 s", 540, 290, 110, "simulacro", .02, (lt - d * .46) / .3, maxw=940)

@e_
def luz(cr, t, lt, d):
    """Carrera de la luz sobre una regla: el rayo sale disparado… y se queda a las puertas del primer centímetro."""
    k = ease(lt / (d * .62)); x = lerp(130, 790, k)
    with camara(cr, 1.04 + .08 * ease(lt / d), 640, 1050):
        capa(cr, clase, 1290, (255, 110, 150), dx=-14 * lt); dumi(cr, 560, 1420, 1.0, "normal" if k < .5 else "susto", ((x - 500) / 420, .5), t, mi=(-190, -440), md=(190, -440), codos=(-1, 1), sombra_=False); caja(cr, -60, 1240, 1300, 250, 12); vol(cr, (255, 214, 90), 13)
        for i in range(12): q = 130 + 77 * i; linea(cr, [(q, 1246), (q, 1246 + (130 if i in (0, 10) else 90 if i == 5 else 58))], 11)
        texto(cr, "0", 130, 1430, 84, "simulacro", INK, borde=0, fondo=0); texto(cr, "1 cm", 900, 1430, 84, "simulacro", INK, borde=0, fondo=0)
        for i in range(5): linea(cr, [(130, 1010 + 44 * i), (x - 60, 1010 + 44 * i)], 20 - 3 * abs(i - 2), ((255, 120, 100), (255, 200, 80), BLANCO, (120, 230, 200), (130, 160, 255))[i], .85)
        f = t * 22; [linea(cr, [(x + s * 26, 1160), (x + s * 26 + 34 * math.sin(f + s), 1232)], 18) for s in (-1, 1)]; halo(cr, x, 1090, 230, LUZ, .9); estallido(cr, x, 1090, 128, (255, 226, 70), 11, t * .8, .78); ojos(cr, x + 14, 1070, 30, "enfado" if k < 1 else "agotado", (.8, 0), t, (255, 226, 70)); boca(cr, x + 14, 1130, 28, "dientes" if k < 1 else "agotado", t)
        for s in (0, 1): linea(cr, [(900 + 0 * s, 1240), (900, 830)], 26 - 14 * s, INK if s == 0 else BLANCO)
        v = 14 * math.sin(lt * 7); caja(cr, 900, 830 + v * .3, 150, 110, 6); vol(cr, BLANCO, 9); [(caja(cr, 900 + 50 * a, 830 + v * .3 + 55 * b, 50, 55, 0), plano(cr, INK)) for a in range(3) for b in range(2) if (a + b) % 2]
    rotulo(cr, "NI 1 cm", 540, 290, 140, "simulacro", -.03, (lt - d * .55) / .3)

@e_
def boom(cr, t, lt, d):
    """El agujero negro se raja, sale luz por todas las grietas y revienta en energía."""
    p = d * .45
    if lt < p:
        k = lt / p; j = 14 * k
        with camara(cr, 1.05 + .16 * ease(k), 540, 900, 0, j * math.sin(lt * 71), j * math.cos(lt * 63)):
            capa(cr, espacio, (50, 6, 70), (170, 20, 110), (255, 120, 60), 97); rayos(cr, 540, 900, LUZ, .25 + .4 * k, 14, lt * .6); negro(cr, 540, 900, 260 * (1 + .1 * k), "panico", t)
            for i in range(9):
                a = TAU * i / 9 + .17; L = 40 + 55 * k; z = [(540 + math.cos(a + b) * (278 - L * f), 900 + math.sin(a + b) * (278 - L * f)) for f, b in ((0, 0), (.3, .13), (.62, -.07), (1, .06))]; linea(cr, z, 14 + 14 * k, (255, 120, 50)); linea(cr, z, 5 + 10 * k, LUZ)
            hebilla(cr, 540, 1390, .9, "susto", t, (0, -.8)); correa(cr, 80, 1390, 430, 1390, 90); correa(cr, 650, 1390, 1000, 1390, 90)
    else:
        q = lt - p; b = rebote(q / .35)
        with camara(cr, 1.08, 540, 900, 0, 22 * math.exp(-q * 3) * math.sin(q * 60), 20 * math.exp(-q * 3) * math.cos(q * 53)):
            capa(cr, espacio, (255, 120, 40), (255, 190, 60), (255, 90, 90), 98); rayos(cr, 540, 900, BLANCO, .5, 18, q * .5); [estallido(cr, 540, 900, r * b * (1 + .1 * q), c, n, s * q * .4) for r, c, n, s in ((700, (255, 90, 60), 17, 1), (520, (255, 190, 50), 15, -1), (330, BLANCO, 12, 1))]
            with en(cr, 540 + 200 * math.sin(q * 2), 1330 + 40 * q, .8, -.2 + q * .8): correa(cr, -330, 0, 330, 0, 80); hebilla(cr, 0, 0, .8, "panico", t)
            with en(cr, 230 - 40 * q, 1300 + 30 * q, .9, -.4 - q * .8): caja(cr, -90, -150, 74, 260, 14); vol(cr, PANT, 10); caja(cr, 16, -150, 74, 260, 14); vol(cr, PANT, 10); caja(cr, -92, -190, 184, 80, 12); vol(cr, PANT, 10)
            texto(cr, "E = mc²", 540, 900, 190, "simulacro", ROJO, giro=-.05 + .03 * math.sin(q * 8))

@e_
def bombas(cr, t, lt, d):
    """Treinta bombas con cara, en seis columnas, contadas una a una; dumi, de astronauta, las mira con la libreta."""
    n = int(30 * clamp(lt / (d * .55)))
    with camara(cr, 1.03 + .06 * ease(lt / d), 540, 950):
        capa(cr, desierto, 1290, dx=-8 * lt)
        for i in range(max(n, 1)):
            x, y = 130 + 164 * (i % 6), 570 + 160 * (i // 6); s = clamp((lt - d * .55 * i / 30) / .16); bomba(cr, x, y + 5 * math.sin(lt * 6 + i), .76 * rebote(s) if s else .01, ("chulo", "enfado", "picaro")[i % 3], t + i * .37, .06 * math.sin(lt * 5 + i))
        dumi(cr, 540, 1650, .56, "duda" if lt < d * .5 else "panico", (0, -.9), t, traje="astro", casco=True, mi=(-190, -430 if lt > d * .5 else -280), md=(190, -430 if lt > d * .5 else -280))
    rotulo(cr, f"× {max(n, 1)}", 540, 290, 150, "simulacro", -.02, lt / .25)

@e_
def visto(cr, t, lt, d):
    """Camping de noche: dumi lleva tanto mirando por el telescopio que tiene barba y telarañas; el cielo, nada."""
    c = d * .5
    with camara(cr, 1.04 + .1 * ease(lt / d), 420, 1050):
        capa(cr, camping, 1240, dx=-10 * lt); X, Y = 625, 770; [(linea(cr, [(X, Y), (X + q, 1500)], 30), linea(cr, [(X, Y), (X + q, 1500)], 16, MADERA)) for q in (-130, 0, 130)]
        with en(cr, X, Y, 1.15, -.62): caja(cr, -230, -40, 200, 80, 14); vol(cr, (90, 110, 230), 10); caja(cr, -50, -56, 260, 112, 16); vol(cr, (240, 240, 255), 11); caja(cr, 190, -72, 70, 144, 14); vol(cr, ORO, 10); caja(cr, -262, -26, 46, 52, 10); vol(cr, (50, 44, 70), 8)
        dumi(cr, 250, 1520, 1.12, "agotado", (.8, -.5), t, mi=(-140, -250), md=(200, -470), gd="agarra", codos=(1, 1), incl=.05); 
        bx, by = 262, 1520 - 1.12 * 478; suave(cr, [(bx - 96, by - 20), (bx - 30, by + 22), (bx + 40, by + 22), (bx + 104, by - 20), (bx + 84, by + 100), (bx + 10, by + 190 + 8 * math.sin(lt * 4)), (bx - 70, by + 100)]); vol(cr, (240, 240, 250), 9) if lt > c * .6 else cr.new_path()
        for s in (0, 1): [linea(cr, [(420, 960), (420 + 120 * math.cos(a), 960 + 120 * math.sin(a))], 4, BLANCO, .8) for a in (.9, 1.3, 1.7, 2.1)]; [linea(cr, [(420 + r * math.cos(a), 960 + r * math.sin(a)) for a in (.9, 1.3, 1.7, 2.1)], 4, BLANCO, .8) for r in (45, 80, 112)]
    bocadillo(cr, "¿ALGO?" if lt < c else "NADA…", 290, 600, 96, (lt - .25) / .25 if lt < c else (lt - c) / .25, (-10, 150))

@e_
def final(cr, t, lt, d):
    """Vestidor: suelta el cinturón (que se va reptando ofendido) y estrena tirantes. ¡Ploc! se sueltan y los pantalones se caen: enlaza con el principio."""
    p = d * .84; c = d * .45
    with camara(cr, 1.04 + .08 * ease(lt / d), 500, 1050):
        capa(cr, vestidor, 1290, dx=-6 * lt); x = 760 + 170 * ease((lt - .3) / 2); s = [(x - 40 + 60 * i, 1560 + 20 * math.sin(lt * 9 + i)) for i in range(6)]; linea(cr, s, 74, INK, curva=True); linea(cr, s, 54, CUERO, curva=True); hebilla(cr, s[0][0], s[0][1] - 14, .62, "enfado", t, (-.8, 0))
        if lt < p: dumi(cr, 460, 1500, 1.3, "normal" if lt < c else "feliz", (.6, .5) if lt < c else (0, 0), t, delante=tirantes if lt > c else None, mi=(-110, -330) if lt > c else (-150, -260), md=(110, -330) if lt > c else (190, -330), gi="puño", gd="puño" if lt > c else "señala")
        else:
            q = lt - p; dumi(cr, 460 + 4 * math.sin(q * 26), 1500, 1.32, "panico", (.1, .8), t, pant=AMA, delante=caidos, mi=(-170, -300), md=(170, -300)); [linea(cr, [(460 + s_ * 60, 1000), (460 + s_ * (150 + 90 * min(q * 4, 1)), 780 - 60 * min(q * 4, 1)), (460 + s_ * (240 + 60 * min(q * 4, 1)), 900)], 20, ROJO, curva=True) for s_ in (-1, 1)]
    if lt >= p: bocadillo(cr, "¡PLOC!", 800, 800, 100, (lt - p) / .2, (-150, 160))
