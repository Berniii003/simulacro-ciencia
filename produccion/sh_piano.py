"""Escenas del Short Y18: la tecla más grave del universo (estilo VIVO, ver ESTILO.md).
Un piano con cara al que le ha salido una tecla de más. dumi la pulsa; la afinadora (moño blanco, gafas, diapasón) y el vecino (rizos naranjas) se ven metidos en el lío. El agujero negro es el músico: melena blanca y pajarita."""
import os, math
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["simulacro"]
from vivo_demo import tierra

NAME = "Y18_piano"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y18_piano_voz.json"
HOOK = "¿Y SI TU PIANO TUVIERA LA TECLA MÁS GRAVE DEL UNIVERSO?"
ACCENT = ("PIANO", "TECLA", "GRAVE", "UNIVERSO")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: LA PRÓXIMA SIMULACIÓN"
ROOT = 58.27                       # si bemol
VIVO = True
SFX = dict(nada="hit", afinadora="pop", octavas="whoosh", pared="boom", cuerda="whoosh", perseo="boom", silencio="whoosh", gas="whoosh", burbujas="pop", vibra="hit", mono="whoosh", nasa="whoosh", calor="pop", cuenta="hit", segundo="pop", final="whoosh")
e_ = esc(globals())
VEC = dict(peinado="rizos", pelo=(255, 120, 40), ropa=(255, 110, 170), pant=(60, 170, 200), bigote=True)
AFI = dict(peinado="moño", pelo=(236, 236, 250), ropa=(40, 190, 170), falda=(40, 190, 170), gafas=True, pant=(250, 210, 180), zap=(220, 50, 80))
LILA = (190, 120, 255); NOCHE = (50, 24, 96); MARFIL = (255, 250, 236); GRANA = (226, 46, 92)
NEG = (1, 0, 1, 1, 0, 1, 1)        # tras qué blancas (la, si, do, re, mi, fa, sol) hay negra

# ---------- objetos de este vídeo ----------
def teclas(cr, x, y, w, h, n, f0=0, hunde=()):
    """n teclas blancas vistas de frente, con sus negras."""
    q = w / n
    for i in range(n): caja(cr, x + i * q, y + (8 if i in hunde else 0), q - 1, h, 7); vol(cr, MARFIL if i not in hunde else (255, 226, 130), 6, som=.15)
    for i in range(n - 1):
        if NEG[(i + f0) % 7]: caja(cr, x + (i + 1) * q - q * .3, y - 2, q * .6, h * .6, 5); vol(cr, (44, 30, 66), 5)
def piano(cr, x, y, e=1.0, expr="normal", t=0.0, mira=(0, 0), hunde=(), c=GRANA, a=0.0):
    """Piano de pared con cara. (x, y) = centro de la base; 600 × 690 a escala 1."""
    with en(cr, x, y, e, a):
        sombra(cr, 0, 6, 400); [(caja(cr, s * 270 - 24, -250, 48, 250, 10), vol(cr, osc(c, .2), 9)) for s in (-1, 1)]
        caja(cr, -270, -660, 540, 640, 18); vol(cr, c, 12, d=.07); caja(cr, -300, -696, 600, 56, 16); vol(cr, cla(c, .15), 11); caja(cr, -230, -600, 460, 240, 20); vol(cr, cla(c, .22), 8, d=.06)
        ojos(cr, 0, -500, 56, expr, mira, t, cla(c, .22)); boca(cr, 0, -405, 46, expr, t); rubor(cr, 0, -430, 130)
        caja(cr, -312, -330, 624, 50, 10); vol(cr, osc(c, .15), 10); teclas(cr, -290, -318, 580, 92, 14, hunde=hunde); caja(cr, -312, -232, 624, 52, 12); vol(cr, cla(c, .1), 10)
        [(caja(cr, q - 16, -56, 32, 46, 8), vol(cr, AMARILLO, 7)) for q in (-50, 0, 50)]
def teclon(cr, x, y, e=1.0, expr="agotado", t=0.0, k=0.0, mira=(0, 0), a=0.0):
    """LA tecla: negra violeta, enorme, con estrellas y cara de sueño. (x, y) = base; k = cuánto está hundida."""
    with en(cr, x, y, e, a):
        halo(cr, 0, -170, 330, LILA, .75); cr.scale(1 + .05 * k, 1 - .2 * k); caja(cr, -92, -380, 184, 384, 26); vol(cr, NOCHE, 12, luz=.2, d=.1); g = np.random.default_rng(3)
        for i in range(16): r = 3 + 3 * g.random(); elipse(cr, g.uniform(-70, 70), g.uniform(-364, -310) if i % 2 else g.uniform(-96, -20), r, r); plano(cr, (255, 240, 200), 0, .5 + .5 * abs(math.sin(t * 3 + i)))
        ojos(cr, 0, -240, 40, expr, mira, t, (90, 60, 150), ceja=LILA); boca(cr, 0, -140, 34, expr, t) if expr in ("susto", "panico", "feliz") else linea(cr, [(-28, -142), (0, -132), (30, -148)], 11, (255, 240, 200), curva=True)
def diapason(cr, x, y, e=1.0, a=0.0, t=0.0, vib=0.0):
    with en(cr, x, y, e, a):
        d = 7 * vib * math.sin(t * 70); p = [(-44 - d, -250), (-44, -110), (0, -66), (44, -110), (44 + d, -250)]
        for w, c in ((40, INK), (22, (200, 220, 245))): linea(cr, p, w, c, curva=False); linea(cr, [(0, -66), (0, 40)], w, c)
        if vib: tiembla(cr, 0, -190, 90, -.5, .5, 2); tiembla(cr, 0, -190, 90, TAU / 2 - .5, TAU / 2 + .5, 2)
def afinadora(cr, x, y, e, expr, t, mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, **{**AFI, **k})
def vecino(cr, x, y, e, expr, t, mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, **{**VEC, **k})
def musico(cr, x, y, r, expr="feliz", t=0.0, mira=(0, 0), manos=None):
    """El agujero negro concertista: disco naranja, melena blanca de compositor, pajarita roja y guantes."""
    halo(cr, x, y, r * 2.2, (255, 140, 60), .75)
    for w, c in ((.46, INK), (.34, (255, 120, 40)), (.13, (255, 226, 110))):
        with en(cr, x, y, 1, .16): elipse(cr, 0, 0, r * 1.62, r * .46); col(cr, c); cr.set_line_width(r * w); cr.stroke()
    for i in range(11): an = TAU * (.44 + i * .062); q = r * (1.06 + .05 * math.sin(t * 5 + i)); elipse(cr, x + math.cos(an) * q, y + math.sin(an) * q, r * .33, r * .3); vol(cr, (246, 246, 255), max(5, r * .05))
    elipse(cr, x, y, r, r); vol(cr, (34, 18, 62), max(6, r * .07), luz=.14, som=.3)
    ojos(cr, x + mira[0] * r * .1, y - r * .1, r * .3, expr, mira, t, (60, 34, 100), ceja=(246, 246, 255)) if expr != "feliz" else [(cr.new_path(), cr.arc(x + s * r * .32, y, r * .22, TAU * .53, TAU * .97), cr.set_line_cap(cairo.LINE_CAP_ROUND), col(cr, (255, 240, 200)), cr.set_line_width(r * .1), cr.stroke()) for s in (-1, 1)]
    boca(cr, x + mira[0] * r * .1, y + r * .46, r * .28, expr, t) if expr in ("feliz", "susto", "panico") else linea(cr, [(x - r * .24, y + r * .44), (x, y + r * .52), (x + r * .26, y + r * .38)], r * .08, (255, 240, 200), curva=True)
    for s in (-1, 1): poli(cr, [(x, y + r * 1.02), (x + s * r * .5, y + r * .8), (x + s * r * .5, y + r * 1.24)]); vol(cr, ROJO, max(5, r * .06))
    elipse(cr, x, y + r * 1.02, r * .13, r * .13); vol(cr, cla(ROJO, .2), 5)
    for s, m in zip((-1, 1), manos or ()): tubo(cr, [(x + s * r * .9, y + r * .5), ((x + s * r * 1.25 + m[0]) / 2 + s * r * .25, (y + r * .5 + m[1]) / 2), m], r * .22, (70, 40, 120)); mano(cr, m[0], m[1], TAU / 4, "abierta", BLANCO, r / 130, s)
def largo(cr, x0, y0, x1, y1, w0, w1, n=40, off=0.0, pot=1.7):
    """Teclado en fuga: de lejos (x0, y0, ancho w0) a cerca (x1, y1, ancho w1). off lo hace correr."""
    P = lambda u: (lerp(x0, x1, u), lerp(y0, y1, u), lerp(w0, w1, u)); an = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(an), math.cos(an); f = lambda i: clamp((i + off % 1) / n) ** pot
    Q = lambda u, s: (P(u)[0] + nx * P(u)[2] * s, P(u)[1] + ny * P(u)[2] * s); k0 = int(off)
    poli(cr, [Q(0, -.58), Q(1, -.58), Q(1, .58), Q(0, .58)]); vol(cr, GRANA, 12, d=.05)
    for i in range(-1, n): a, b = f(i), f(i + 1); poli(cr, [Q(a, -.5), Q(b, -.5), Q(b, .5), Q(a, .5)]); plano(cr, MARFIL if (i - k0) % 2 else (240, 232, 226), 2 + 5 * b)
    for i in range(-1, n - 1):
        if NEG[(i - k0) % 7]: m = f(i + 1); d = (f(i + 2) - f(i)) * .17; poli(cr, [Q(m - d, -.5), Q(m + d, -.5), Q(m + d, .1), Q(m - d, .1)]); plano(cr, (44, 30, 66), 2 + 4 * m)
def onda(cr, x0, x1, y, amp, lam, fase, w=26, c=(255, 226, 110)):
    p = [(x, y + amp * math.sin(TAU * x / lam + fase)) for x in np.linspace(x0, x1, 46)]; linea(cr, p, w + 18); linea(cr, p, w, c); linea(cr, [(a, b - w * .2) for a, b in p], w * .25, BLANCO, .8)
def nubecara(cr, x, y, e, expr, t, c=(255, 150, 70), mira=(0, 0)):
    with en(cr, x, y, e): suave(cr, [(-170, 50), (-190, -30), (-110, -60), (-80, -130), (10, -140), (70, -110), (140, -90), (190, -10), (160, 60), (60, 90), (-70, 90)]); vol(cr, c, 11); ojos(cr, 0, -36, 36, expr, mira, t, c); boca(cr, 0, 36, 30, expr, t)
def cronometro(cr, x, y, r, a, c=(255, 90, 110)):
    caja(cr, x - r * .18, y - r * 1.36, r * .36, r * .4, 8); vol(cr, METAL, 8); elipse(cr, x, y, r, r); vol(cr, c, 11); elipse(cr, x, y, r * .76, r * .76); vol(cr, BLANCO, 7, som=.2); [linea(cr, [(x + math.sin(q) * r * .6, y - math.cos(q) * r * .6), (x + math.sin(q) * r * .7, y - math.cos(q) * r * .7)], 7) for q in (TAU * i / 12 for i in range(12))]; linea(cr, [(x, y), (x + math.sin(a) * r * .56, y - math.cos(a) * r * .56)], 12, ROJO); elipse(cr, x, y, 11, 11); plano(cr, INK)
def mono(cr, x, y, e, expr, t, mira=(0, 0), **k):
    M = (150, 90, 56)
    def cab(cr):
        with en(cr, 0, -96):
            [(elipse(cr, s * 112, 0, 40, 44), vol(cr, M, 9), elipse(cr, s * 112, 2, 20, 24), plano(cr, (240, 180, 140))) for s in (-1, 1)]; elipse(cr, 0, 0, 108, 104); vol(cr, M, 10); [(elipse(cr, s * 36, -14, 50, 54), plano(cr, (250, 204, 160))) for s in (-1, 1)]; elipse(cr, 0, 46, 78, 48); vol(cr, (250, 204, 160), 7, som=.15)
            ojos(cr, mira[0] * 6, -16, 31, expr, mira, t, (250, 204, 160)); [(elipse(cr, s * 9, 26, 5, 7), plano(cr, INK)) for s in (-1, 1)]; boca(cr, 0, 56, 30, expr, t); linea(cr, [(-10, -104), (-18, -136), (6, -120), (20, -140)], 12, M, curva=True)
    cuerpo(cr, x, y, e, cab, None, **{**dict(manga=M, pant=M, zap=(110, 64, 44), guante=(250, 204, 160)), **k})
def notita(cr, x, y, e, a=0.0, c=AMARILLO):
    with en(cr, x, y, e, a): linea(cr, [(26, 0), (26, -110), (72, -84)], 24); elipse(cr, 0, 4, 36, 27); vol(cr, c, 8); linea(cr, [(26, 0), (26, -110), (72, -84)], 11, c)

# ---------- escenas ----------
@e_
def tecla(cr, t, lt, d):
    """Gancho: la tecla enorme ya está ahí, el piano se asusta y dumi va a pulsarla. Corte: el dedo baja."""
    c = d * .6
    if lt < c:
        k = lt / c
        with camara(cr, 1.04 + .07 * ease(k), 480, 1050, 0, 3 * math.sin(lt * 40), 0):
            capa(cr, sala_piano); rayos(cr, 250, 1130, LILA, .16, 16, lt * .3); piano(cr, 560, 1390, 1.02, "susto", t, (-.9, .3), a=.012 * math.sin(lt * 30)); teclon(cr, 180, 1420 + 6 * math.sin(lt * 5), 1.16, "picaro", t, 0, (.6, 0), -.05)
            dumi(cr, 850, 1600, 1.12, "feliz" if lt < .6 else "duda", (-.9, -.1), t, flip=False, mi=(-250 - 60 * k, -330 - 20 * math.sin(lt * 8)), gi="señala", md=(150, -240), incl=-.08)
    else:
        q = (lt - c) / (d - c); b = ease((q - .25) / .4)
        with camara(cr, 1.06 + .08 * q, 480, 950):
            capa(cr, sala_piano, blur=8); rayos(cr, 470, 1000, LILA, .25, 18, lt * .5); teclas(cr, 640, 760, 620, 620, 4, 2); teclon(cr, 430, 1440, 2.0, "susto" if b < .6 else "agotado", t, b, (.3, -.9))
            X, Y = 470, 620 + 150 * b - 30; tubo(cr, [(1040, 240), (830, 330), (X + 76, Y - 76)], 92, (255, 104, 30), 11); mano(cr, X + 50, Y - 50, TAU * .375, "señala", (255, 196, 20), 2.0)

@e_
def nada(cr, t, lt, d):
    """Silencio: dumi con la oreja pegada a la tecla y un grillo encima del piano."""
    with camara(cr, 1.08 + .05 * ease(lt / d), 420, 1000):
        capa(cr, sala_piano); piano(cr, 620, 1390, 1.02, "duda", t, (-.8, .2)); teclon(cr, 190, 1420, 1.1, "agotado", t, 1)
        dumi(cr, 400, 1610, 1.05, "duda", (-.9, .2), t, incl=-.22, gc=-.2, mi=(-170, -300), md=(140, -430), ad=-2.2, cc=(-10, 0))
        with en(cr, 800, 672 - 24 * abs(math.sin(lt * 7)), 1.1): [linea(cr, [(q, -10), (q - 26, -56), (q - 40, 0)], 10, (40, 130, 60)) for q in (-20, 26)]; elipse(cr, 0, -26, 62, 28); vol(cr, (110, 210, 80), 8); elipse(cr, 58, -44, 30, 30); vol(cr, (130, 226, 90), 8); ojos(cr, 62, -50, 11, "normal", (0, 0), t); [linea(cr, [(66, -72), (100 + q, -122)], 6) for q in (0, 26)]
    bocadillo(cr, "cri, cri…", 780, 420, 84, (lt - .35) / .25, (20, 130))

@e_
def afinadora_(cr, t, lt, d):
    """La afinadora da un golpe de diapasón y le pone al piano un sello de «perfecta»."""
    k = (lt - d * .45) / .22
    with camara(cr, 1.05 + .07 * ease(lt / d), 560, 1000):
        capa(cr, sala_piano); piano(cr, 500, 1380, 1.0, "normal" if k < 0 else "feliz", t, (.6, .2)); teclon(cr, 170, 1410, 1.0, "agotado" if k < 0 else "chulo", t, .3)
        afinadora(cr, 890, 1600, 1.12, "normal" if k < 0 else "feliz", t, (-.8, 0), mi=(-130, -330), gi="agarra", ai=-TAU / 4, md=(150, -270), incl=-.05 + .03 * math.sin(lt * 6)); diapason(cr, 744, 1190, .8, -.12, t, 1)
        dumi(cr, 330, 1640, .98, "duda" if k < .6 else "susto", (.8, -.2), t, mi=(-160, -250), md=(150, -250 - 120 * ramp(lt, d * .5, d * .7)))
    rotulo(cr, "PERFECTA", 540, 300, 124, "simulacro", -.05, k)
sc_afinadora = sc_afinadora_

@e_
def octavas(cr, t, lt, d):
    """Un ascensor con la afinadora y dumi baja octava a octava, hasta la 57."""
    k = ease(lt / (d * .86)); n = int(57 * k); v = lt * 1500 * (1 - .9 * k)
    with camara(cr, 1.06, 540, 960, 0, 5 * math.sin(lt * 47), 0):
        o = (k * 5100) % 300; [(cr.save(), cr.rectangle(-200, a - o, 1500, b), cr.clip(), cr.translate(0, q - o), capa(cr, hueco_ascensor), cr.restore()) for q, a, b in ((0, -200, 1310), (1200, 1110, 1300))]
        for i in range(-1, 8):                                                     # las teclas pasan por la izquierda como pisos
            y = i * 260 - (k * 15000) % 260; caja(cr, -60, y, 260, 250, 12); vol(cr, MARFIL, 9, som=.15); caja(cr, -60, y + 180, 160, 150, 10); vol(cr, (44, 30, 66), 8)
        linea(cr, [(600, -100), (600, 560)], 22); linea(cr, [(600, -100), (600, 560)], 10, METAL); halo(cr, 600, 900, 620, (255, 240, 170), .5)
        caja(cr, 260, 560, 680, 900, 26); vol(cr, (255, 196, 60), 14, d=.05); caja(cr, 300, 690, 600, 720, 16); vol(cr, (90, 60, 190), 9, som=.2); caja(cr, 420, 584, 360, 90, 14); vol(cr, (30, 22, 56), 8); texto(cr, f"-{n}", 600, 630, 74, "simulacro", (255, 90, 80), borde=0, fondo=0)
        dumi(cr, 450, 1400, .96, "normal" if k < .4 else "panico", (.3, -.8), t, mi=(-110, -430 if k > .4 else -240), md=(110, -430 if k > .4 else -240), cc=(0, -14 * k)); afinadora(cr, 750, 1400, .96, "feliz" if k < .7 else "chulo", t, (-.6, -.2), md=(100, -280), mi=(-110, -250))
        for s in (300, 860): caja(cr, s, 690, 40, 720, 10); vol(cr, (255, 170, 40), 8)
        for i in range(9): x = (i * 137) % 1080; y = 1900 - ((lt * 2600 + i * 411) % 2300); linea(cr, [(x, y), (x, y + 170)], 8, BLANCO, .4)
    rotulo(cr, "57 OCTAVAS", 540, 300, 122, "simulacro", .03, (lt - d * .72) / .25)

@e_
def pared(cr, t, lt, d):
    """Tres planos: la cinta métrica, el salón del vecino atravesado por el teclado y la salida a la calle."""
    a, b = d * .40, d * .72
    if lt < a:
        k = ease(lt / (a * .8))
        with camara(cr, 1.05 + .05 * k, 540, 1000):
            capa(cr, sala_piano, dx=70 - 120 * k); n = 22; teclas(cr, lerp(760, -260, k), 1000, 1700, 210, 26); caja(cr, lerp(740, -280, k), 1196, 1900, 60, 12); vol(cr, GRANA, 11)
            x = lerp(760, 190, k); caja(cr, x, 1290, 1100, 54, 6); vol(cr, AMARILLO, 9); [linea(cr, [(x + 30 + 44 * i, 1292), (x + 30 + 44 * i, 1322 if i % 4 else 1336)], 6) for i in range(25)]
            dumi(cr, x + 20, 1640, 1.1, "feliz" if k < .5 else "agotado", (-.6, .2), t, **{**paso(lt * 12, 80), "md": (70, -310)}, gd="agarra", incl=-.14); gotas(cr, x + 10, 980, lt, 3) if k > .5 else None
        rotulo(cr, "+9 METROS", 540, 300, 124, "simulacro", -.03, (lt - a * .35) / .25)
    elif lt < b:
        q = (lt - a) / (b - a); k = ease(q / .45)
        with camara(cr, 1.05 + .05 * q, 540, 1000, 0, 7 * math.sin(lt * 60) * (1 - k), 0):
            capa(cr, salon_vecino); x = lerp(-1300, -120, k)
            vecino(cr, 560, 1400, 1.15, "normal" if k < .5 else "panico", t, (-.9, 0), mi=(-190, -420 if k > .5 else -230), md=(190, -420 if k > .5 else -230), cc=(0, -10 * k)); caja(cr, x - 40, 1130, 1380, 56, 12); vol(cr, osc(GRANA, .1), 11); teclas(cr, x, 1000, 1310, 150, 20)
            polvo(cr, 130, 1180, q * 1.3, 2.0); polvo(cr, 960, 1180, (q - .25) * 1.5, 2.0); [roca(cr, 150 + 420 * ((q * 1.4 + i * .17) % 1), 760 + 300 * ((q * 1.4 + i * .17) % 1) ** 2 + 30 * i, 22, (255, 150, 120), i) for i in range(5)]
            with en(cr, 840, 950 - 120 * math.sin(min(q * 1.6, 1) * 3.1), 1, q * 5): caja(cr, -40, -50, 80, 96, 10); vol(cr, BLANCO, 8); [(elipse(cr, 30 * math.cos(i * 1.3) , -70 - 14 * (i % 3), 17, 15), vol(cr, (255, 240, 170), 5)) for i in range(7)]
    else:
        q = (lt - b) / (d - b)
        with camara(cr, 1.04 + .07 * ease(q), 540, 900):
            capa(cr, calle_sim); largo(cr, 660, 1010, 330, 1960, 60, 470, 34, lt * 5); halo(cr, 660, 1000, 90, BLANCO, .6)
            dumi(cr, 500, 1380, .8, "feliz", (.2, .3), t, **paso(lt * 15, 100)); afinadora(cr, 905, 1560, .98, "susto", t, (-.9, -.2), mi=(-180, -400), md=(150, -300)); auto(cr, 190, 1260, .62, (60, 150, 240), t)

@e_
def cuerda(cr, t, lt, d):
    """La cuerda sale de la Tierra y deja atrás a Próxima Centauri. dumi va montado en ella."""
    k = ease(lt / d); v = 7 * math.sin(lt * 44)
    with camara(cr, 1.05 + .04 * k, 540, 950):
        capa(cr, espacio, (16, 20, 100), (90, 40, 190), (255, 90, 150), 181, dx=60 - 120 * k, dy=-40 * k); [linea(cr, [(x, (y + lt * 1500) % 2200 - 200), (x - 40, (y + lt * 1500) % 2200 - 60)], 7, BLANCO, .5) for x, y in ((90, 0), (980, 500), (320, 900), (760, 1400), (600, 300))]
        tierra(cr, 110, 1790 + 130 * k, 210 - 50 * k, .4); A, B = (170, 1640 + 130 * k), (1010, 90); m = (540 + v, 900 + v)
        for w, c in ((40, INK), (22, (255, 200, 70)), (7, BLANCO)): linea(cr, [A, m, B], w, c, curva=True)
        R = 104; X, Y = lerp(420, 210, k), lerp(430, 960, k); halo(cr, X, Y, R * 2.2, (255, 90, 60), .8); elipse(cr, X, Y, R, R); vol(cr, (255, 96, 66), 11); ojos(cr, X, Y - 14, 30, "susto", (.9, .3), t, (255, 96, 66)); boca(cr, X, Y + 42, 26, "susto", t); [linea(cr, [(X + math.cos(q) * R * 1.16, Y + math.sin(q) * R * 1.16), (X + math.cos(q) * R * 1.4, Y + math.sin(q) * R * 1.4)], 13, (255, 190, 90)) for q in (TAU * i / 10 + lt for i in range(10))]
        dumi(cr, 690 + v * .5, 1060, .86, "feliz", (-.7, -.2), t, traje="astro", casco=True, sombra_=False, pi=(-120, -130), pd=(30, -60), mi=(-190, -360), md=(170, -450 + 20 * math.sin(lt * 9)), incl=.16)
    rotulo(cr, "PRÓXIMA CENTAURI", 540, 290, 92, "simulacro", -.03, (lt - d * .3) / .25, maxw=880)

@e_
def perseo(cr, t, lt, d):
    """El concertista: un agujero negro con melena blanca aporrea un teclado en medio de su cúmulo."""
    k = ease(lt / d); g = lambda p: 50 * max(0, math.sin(lt * 9 + p))
    with camara(cr, 1.04 + .10 * k, 540, 900):
        capa(cr, cumulo, dx=-30 * k); rayos(cr, 540, 760, (255, 220, 130), .18, 18, lt * .3); [(cr.new_path(), cr.arc(540, 800, 260 + 720 * ((lt * .45 + i / 4) % 1), 0, TAU), col(cr, (255, 236, 170), .6 * (1 - (lt * .45 + i / 4) % 1)), cr.set_line_width(22), cr.stroke()) for i in range(4)]
        caja(cr, 70, 1240, 940, 130, 20); vol(cr, GRANA, 13); teclas(cr, 100, 1180, 880, 150, 16, hunde=(3,) if g(0) > 20 else (12,)); musico(cr, 540, 790, 215, "feliz" if lt > d * .4 else "chulo", t, (0, .5), ((270, 1120 - g(0)), (810, 1120 - g(2.6))))
        [notita(cr, 540 + s * (330 + 120 * ((lt * .7 + i * .37) % 1)), 900 - 520 * ((lt * .7 + i * .37) % 1), .9, s * .2, ((255, 226, 90), (120, 230, 255))[i % 2]) for i, s in ((0, -1), (1, 1), (2, 1))]
    rotulo(cr, "¡DE VERDAD!", 540, 290, 120, "simulacro", -.04, (lt - .3) / .25)

@e_
def silencio(cr, t, lt, d):
    """dumi canta al vacío con un megáfono y no sale nada. Una bibliotecaria espacial manda callar."""
    k = ease(lt / d)
    with camara(cr, 1.05 + .06 * k, 480, 1000):
        capa(cr, espacio, (10, 10, 60), (40, 30, 130), (90, 50, 170), 77, dx=-20 * k); [roca(cr, x, y + 14 * math.sin(lt * 2 + x), r, (120, 110, 210), i) for i, (x, y, r) in enumerate(((120, 620, 60), (960, 1480, 80), (160, 1560, 46)))]
        y = 1330 + 16 * math.sin(lt * 2); dumi(cr, 350, y, 1.12, "panico" if lt < d * .5 else "duda", (.8, 0), t, traje="astro", casco=True, sombra_=False, pi=(-90, -30), pd=(60, 0), md=(170, -420), gd="agarra", mi=(-170, -300), incl=.08)
        with en(cr, 600, y - 520, 1.15, -.12): poli(cr, [(-60, -26), (60, -90), (60, 90), (-60, 26)]); vol(cr, (255, 90, 90), 11); elipse(cr, 64, 0, 26, 92); vol(cr, BLANCO, 9); caja(cr, -100, -30, 46, 60, 12); vol(cr, AMARILLO, 8)
        [(cr.new_path(), cr.arc(650, y - 530, 90 + 60 * i, -.5, .2), cr.set_dash([14, 30], -lt * 60), col(cr, BLANCO, .5 - .14 * i), cr.set_line_width(12), cr.stroke(), cr.set_dash([])) for i in range(3)]
        afinadora(cr, 850, 1660, .96, "enfado", t, (-.8, -.3), sombra_=False, mi=(-14, -352), gi="señala", ai=-TAU / 4, md=(140, -230))
    bocadillo(cr, "¡shhh!", 850, 880, 96, (lt - d * .35) / .22, (0, 150))

@e_
def gas(cr, t, lt, d):
    """Nubes de gas al rojo con cara de agobio; dumi se derrite y el termómetro revienta."""
    k = ease(lt / d)
    with camara(cr, 1.05 + .06 * k, 540, 950, 0, 4 * math.sin(lt * 50) * k, 0):
        capa(cr, cumulo); [nubecara(cr, x + 18 * math.sin(lt * 3 + i), y + 14 * math.cos(lt * 4 + i), e, ("agotado", "panico", "asco", "panico")[i], t, c) for i, (x, y, e, c) in enumerate(((210, 560, 1.15, (255, 140, 60)), (560, 760, .8, (255, 90, 120)), (190, 1180, .95, (255, 180, 60)), (540, 1800, 1.2, (255, 110, 70))))]
        X = 880; caja(cr, X - 52, 480, 104, 800, 52); vol(cr, BLANCO, 12, som=.15); h = 640 * ramp(lt, 0, d * .6) + 60; caja(cr, X - 24, 1290 - h, 48, h, 20); plano(cr, ROJO); elipse(cr, X, 1310, 104, 104); vol(cr, ROJO, 12); [linea(cr, [(X + 20, 560 + 80 * i), (X + 48, 560 + 80 * i)], 8) for i in range(9)]
        if lt > d * .6: q = lt - d * .6; [linea(cr, [(X + 60 * math.cos(a), 490 + 60 * math.sin(a)), (X + (90 + 260 * q) * math.cos(a), 490 + (90 + 260 * q) * math.sin(a))], 16, AMARILLO) for a in (-2.7, -2.1, -1.57, -1.0, -.4)]
        dumi(cr, 480, 1400, 1.15, "agotado" if lt < d * .55 else "panico", (.7, -.3), t, traje="astro", casco=True, sombra_=False, mi=(-170, -330 - 40 * math.sin(lt * 18)), md=(180, -360), pi=(-80, -20)); gotas(cr, 480, 760, lt + .1, 5, 1.5)
    rotulo(cr, "¡QUÉ CALOR!", 480, 290, 116, "simulacro", .04, (lt - .25) / .25)

@e_
def burbujas(cr, t, lt, d):
    """El agujero negro infla dos burbujas por los lados y el gas tiembla con cada una."""
    k = .5 + .5 * math.sin(lt * 4 - 1.4); r = 110 + 130 * k
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 880, .02 * math.sin(lt * 4)):
        capa(cr, cumulo); [(cr.new_path(), cr.arc(540, 820, 200 + 900 * ((lt * .6 + i / 5) % 1), 0, TAU), col(cr, (255, 246, 200), .75 * (1 - (lt * .6 + i / 5) % 1)), cr.set_line_width(30), cr.stroke()) for i in range(5)]
        for s in (-1, 1):
            X, Y = 540 + s * (190 + r), 820 - s * 130; linea(cr, [(540, 820), (X, Y)], 56); linea(cr, [(540, 820), (X, Y)], 34, (120, 220, 255)); elipse(cr, X, Y, r, r); col(cr, (150, 226, 255), .55); cr.fill_preserve(); col(cr, INK); cr.set_line_width(11); cr.stroke(); cr.arc(X, Y, r * .78, TAU * .55, TAU * .68); col(cr, BLANCO); cr.set_line_width(16); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); elipse(cr, X + r * .45, Y + r * .45, r * .09, r * .09); plano(cr, BLANCO)
        musico(cr, 540, 820, 165, "susto", t, (0, .2)); w = 20 * math.sin(lt * 30); nubecara(cr, 210 + w, 1380, .95, "panico", t, (255, 150, 70)); nubecara(cr, 880 - w, 1290, .85, "panico", t, (255, 100, 130)); dumi(cr, 540 + w * .6, 1630, .95, "susto", (0, -.9), t, traje="astro", casco=True, sombra_=False, mi=(-190, -380), md=(190, -380)); tiembla(cr, 540, 1330, 200, -.5, .5); tiembla(cr, 540, 1330, 200, TAU / 2 - .5, TAU / 2 + .5)

@e_
def vibra(cr, t, lt, d):
    """Un metrónomo gigante que apenas se mueve. A dumi le crece la barba esperando el tic."""
    k = ease(lt / (d * .8)); an = lerp(-.42, .10, k)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, espacio, (20, 60, 130), (50, 120, 190), (255, 180, 120), 55); capa(cr, _suelo_arena)
        sombra(cr, 660, 1400, 420); poli(cr, [(500, 620), (820, 620), (960, 1400), (360, 1400)]); vol(cr, MADERA, 14, d=.07); poli(cr, [(560, 690), (760, 690), (850, 1220), (470, 1220)]); vol(cr, (255, 236, 200), 9, som=.2)
        with en(cr, 660, 1210, 1, an): linea(cr, [(0, 0), (0, -700)], 26); linea(cr, [(0, 0), (0, -700)], 12, METAL); poli(cr, [(-54, -560), (54, -560), (38, -460), (-38, -460)]); vol(cr, AMARILLO, 10); [linea(cr, [(0, -690), (-120 + 50 * i, -560 + 16 * i)], 3, BLANCO, .8) for i in range(3)]
        ojos(cr, 660, 1300, 32, "agotado", (-.5, 0), t, MADERA); caja(cr, 340, 1380, 640, 50, 12); vol(cr, osc(MADERA, .2), 11)
        X = 220; dumi(cr, X, 1610, 1.1, "normal" if k < .3 else "agotado", (.8, -.7), t, mi=(-120, -230), md=(130, -250))
        L = 300 * k; Y = 1610 - 520 * 1.1 + 60
        if L > 20: suave(cr, [(X - 84, Y - 10), (X + 100, Y - 10), (X + 90, Y + L * .6), (X + 20 + 10 * math.sin(lt * 3), Y + 60 + L), (X - 64, Y + L * .6)]); vol(cr, (246, 246, 255), 9); linea(cr, [(X - 18, Y + 20), (X + 34, Y + 20)], 10)
    rotulo(cr, "10 MILLONES DE AÑOS", 540, 290, 92, "simulacro", -.03, (lt - d * .45) / .25, maxw=900)
def _suelo_arena(cr): suave(cr, [(-W, 2 * H), (-300, 1330), (100, 1290), (560, 1340), (1000, 1290), (1500, 1340), (2 * W, 2 * H)]); vol(cr, (255, 200, 130), 10, d=.02, som=.2); [linea(cr, [(x, y), (x + 120, y - 10), (x + 240, y)], 6, (220, 140, 90), .7, True) for x, y in ((60, 1420), (520, 1490), (760, 1600), (160, 1700), (560, 1780))]

@e_
def mono_(cr, t, lt, d):
    """Hace diez millones de años: un simio pulsa la tecla y da por hecho que está rota."""
    k = lt / d; h = ramp(lt, d * .2, d * .35)
    with camara(cr, 1.05 + .08 * ease(k), 540, 1050):
        capa(cr, selva, 1300, dx=-16 * k); teclon(cr, 790, 1500, 1.35, "picaro" if h < .5 else "agotado", t, h, (-.6, 0))
        mono(cr, 370, 1560, 1.25, "feliz" if h < 1 else ("duda" if lt < d * .7 else "enfado"), t, (.8, -.1), md=(260, -420 + 120 * h) if lt < d * .6 else (170, -420), gd="señala" if lt < d * .6 else "abierta", mi=(-170, -240 - (160 if lt > d * .6 else 0)), incl=.1 * h, gc=.06 * math.sin(lt * 5))
        for i in range(3): x = (lt * 260 + i * 420) % 1400 - 160; f = math.sin(lt * 12 + i) * 26; linea(cr, [(x - 60, 560 + 60 * i - f), (x, 580 + 60 * i), (x + 60, 560 + 60 * i - f)], 13, (110, 50, 90), curva=True)
    rotulo(cr, "0 HUMANOS", 540, 290, 124, "simulacro", .03, (lt - d * .4) / .25)
sc_mono = sc_mono_

@e_
def nasa(cr, t, lt, d):
    """Una máquina con manivela encoge la onda: entra larguísima y sale apretada por la bocina. El vecino se tapa los oídos."""
    k = ease(lt / (d * .6)); o = lt > d * .5
    with camara(cr, 1.05 + .05 * k, 540, 1000, 0, (5 * math.sin(lt * 60)) if o else 0, 0):
        capa(cr, laboratorio, 1250, (60, 90, 210)); onda(cr, -80, 330, 800, 90, 1500, -lt * 2, 30, LILA)
        caja(cr, 300, 620, 400, 620, 30); vol(cr, (255, 150, 50), 14, d=.07); caja(cr, 350, 680, 300, 170, 16); vol(cr, (26, 40, 80), 9); p = [(360 + 280 * i / 40, 765 + 50 * math.sin(i / 40 * TAU * (1 + 7 * k) + lt * 9)) for i in range(41)]; linea(cr, p, 9, (120, 255, 190))
        ojos(cr, 500, 950, 42, "susto" if o else "normal", (.6, 0), t, (255, 150, 50)); boca(cr, 500, 1030, 34, "susto" if o else "normal", t); [(elipse(cr, 380 + 120 * i, 1150, 26, 26), vol(cr, (ROJO, AMARILLO, VERDE)[i], 7)) for i in range(3)]
        poli(cr, [(690, 760), (900, 600), (900, 1000), (690, 860)]); vol(cr, AMARILLO, 13); elipse(cr, 904, 800, 54, 204); vol(cr, (190, 110, 30), 11)
        if o: [(cr.new_path(), cr.arc(900, 800, 120 + 60 * ((lt * 5 + i) % 3), -.7, .7), col(cr, INK), cr.set_line_width(26), cr.stroke_preserve(), col(cr, BLANCO), cr.set_line_width(13), cr.stroke()) for i in range(3)]
        a = lt * 9; hx, hy = 290 + 70 * math.cos(a), 1120 + 70 * math.sin(a); linea(cr, [(300, 1120), (hx, hy)], 34); linea(cr, [(300, 1120), (hx, hy)], 18, METAL); elipse(cr, hx, hy, 26, 26); vol(cr, ROJO, 8)
        dumi(cr, 170, 1620, 1.05, "enfado" if not o else "feliz", (.7, -.2), t, md=((hx - 170) / 1.05, (hy - 1620) / 1.05), gd="agarra", mi=(-130, -250), incl=.08 * math.sin(a)); vecino(cr, 850, 1640, 1.0, "normal" if not o else "panico", t, (-.6, -.7), mi=(-118, -500) if o else (-120, -240), md=(118, -500) if o else (120, -240), codos=(1, -1))
    rotulo(cr, "+57 OCTAVAS", 540, 300, 116, "simulacro", -.03, (lt - d * .55) / .25)

@e_
def calor(cr, t, lt, d):
    """Debate en la tele: la olla de gas en medio, una dice que la calienta la música y el otro que la cuchara."""
    k = ease(lt / d)
    with camara(cr, 1.05 + .07 * k, 540, 1020):
        capa(cr, plato_tele); afinadora(cr, 235, 1480, 1.1, "enfado", t, (.9, 0), md=(150, -430 + 20 * math.sin(lt * 12)), gd="agarra", ad=-TAU / 4, mi=(-130, -250), incl=.06); diapason(cr, 400, 960, .8, .1, t, 1)
        vecino(cr, 860, 1480, 1.1, "enfado", t, (-.9, 0), mi=(-170, -440 - 20 * math.sin(lt * 12)), gi="agarra", ai=-TAU / 4, md=(130, -250), incl=-.06); linea(cr, [(672, 800), (672, 1030)], 34); linea(cr, [(672, 800), (672, 1030)], 18, MADERA); elipse(cr, 672, 780, 44, 58); vol(cr, MADERA, 9)
        caja(cr, 250, 1400, 580, 260, 24); vol(cr, (255, 110, 170), 13, d=.06)
        nubecara(cr, 540, 1110 + 10 * math.sin(lt * 9), .74, "duda", t, (255, 150, 70), (math.sin(lt * 4), 0)); caja(cr, 400, 1190, 280, 210, 30); vol(cr, (90, 120, 230), 12); [(caja(cr, 540 + s * 166 - 30, 1240, 60, 34, 14), vol(cr, INK, 5)) for s in (-1, 1)]; [(elipse(cr, 450 + 60 * i, 1404, 24, 30 + 12 * math.sin(lt * 20 + i)), vol(cr, (255, 170, 40), 6)) for i in range(4)]
    rotulo(cr, "¿SONIDO O MEZCLA?", 540, 300, 96, "simulacro", .02 * math.sin(lt * 6), (lt - d * .3) / .25, maxw=860)

@e_
def cuenta(cr, t, lt, d):
    """El concierto más largo: dumi, con telarañas, en la butaca. Corte: cuenta las vibraciones a palitos en la pared."""
    c = d * .5
    if lt < c:
        k = ease(lt / c)
        with camara(cr, 1.05 + .1 * k, 540, 900):
            capa(cr, teatro); caja(cr, 300, 1010, 480, 76, 14); vol(cr, GRANA, 11); teclas(cr, 320, 976, 440, 90, 10, hunde=(0,)); musico(cr, 540, 760, 140, "chulo", t, (0, .3), ((350, 950), (720, 920 + 10 * math.sin(lt * 3))))
            for i in range(5): x = 90 + 225 * i; caja(cr, x - 92, 1330, 184, 700, 50); vol(cr, (190, 40, 110), 12, d=.07)
            for x, q in ((90, 0), (765, 1), (990, 2)): elipse(cr, x, 1290, 62, 66); vol(cr, (240, 236, 220), 9); ojos(cr, x, 1284, 17, "agotado", (0, -.4), t, (240, 236, 220)); [linea(cr, [(x - 24 + 16 * j, 1324), (x - 24 + 16 * j, 1342)], 6) for j in range(4)]
            dumi(cr, 430, 1850, 1.12, "agotado", (.2, -.8), t, sombra_=False, gc=.1 * math.sin(lt * 2), mi=(-90, -250), md=(90, -250)); [linea(cr, [(540, 1290), (560 + 22 * i, 1400 - 30 * i)], 3, BLANCO, .9) for i in range(5)]; [linea(cr, [(545 + 8 * i, 1310 + 22 * i), (562 + 20 * i, 1385 - 8 * i)], 3, BLANCO, .9) for i in range(4)]
        rotulo(cr, "2.500 MILLONES DE AÑOS", 540, 300, 84, "simulacro", -.02, (lt - .5) / .25, maxw=850)
    else:
        q = (lt - c) / (d - c); n = int(250 * ease(q / .7))
        with camara(cr, 1.05 + .05 * q, 540, 1000):
            capa(cr, _muro); m = n // 5
            for i in range(m): x, y = 110 + (i % 10) * 92, 480 + (i // 10) * 128; [linea(cr, [(x + 15 * j, y), (x + 15 * j + 3, y + 84)], 9, BLANCO) for j in range(4)]; linea(cr, [(x - 12, y + 70), (x + 60, y + 12)], 9, (255, 220, 90))
            dumi(cr, 560, 1640, 1.1, "enfado" if q < .6 else "agotado", (.5, -.8), t, md=(230 + 20 * math.sin(lt * 30), -430), gd="agarra", mi=(-160, -260)); gotas(cr, 560, 960, lt, 4, 1.2)
        rotulo(cr, f"{n}", 540, 290, 160, "simulacro", -.03, q / .1)
def _muro(cr):
    grad(cr, 0, H, (20, 130, 130), (20, 130, 130), (16, 90, 110)); [(caja(cr, i * 190 + (j % 2) * 95 - 100, j * 110, 180, 100, 10), vol(cr, mez((30, 140, 140), (70, 180, 160), .25 * ((i * 3 + j) % 4)), 5, som=.15, d=.05)) for j in range(13) for i in range(-1, 8)]; cr.rectangle(-W, 1400, 3 * W, H); vol(cr, (236, 160, 90), 10, som=0, brillo=False); [linea(cr, [(540 + i * 130, 1404), (540 + i * 330, 2100)], 6, (170, 90, 60), .7) for i in range(-7, 8)]

@e_
def segundo(cr, t, lt, d):
    """Tu piano, tan contento: una tecla, una cuerda que tiembla y un cronómetro que marca un segundo."""
    k = ramp(lt, d * .2, d * .3); v = 26 * k * math.sin(lt * 80)
    with camara(cr, 1.05 + .07 * ease(lt / d), 560, 1000):
        capa(cr, sala_piano); rayos(cr, 560, 1000, (255, 226, 110), .2 * k, 18, lt * .4); piano(cr, 570, 1400, 1.05, "feliz" if k > .3 else "normal", t, (-.5, .4), hunde=(5,) if k > .3 else (), a=.02 * k * math.sin(lt * 40))
        [linea(cr, [(290, 612), (570, 612 + 2 * v), (850, 612)], w, c, curva=True) for w, c in ((26, INK), (13, AMARILLO))]; [(elipse(cr, q, 612, 26, 26), vol(cr, METAL, 8)) for q in (290, 850)]
        dumi(cr, 260, 1630, 1.08, "feliz", (.8, -.3), t, md=(200, -390 + 30 * k), gd="señala", mi=(-170, -330 - 60 * k)); cronometro(cr, 880, 1290, 140, TAU * ramp(lt, d * .25, d * .9)); [notita(cr, 420 + 190 * i, 540 - 70 * ((lt * 1.4 + i * .3) % 1), .9, .1 * i, ((255, 226, 90), (120, 230, 255), (255, 150, 200))[i]) for i in range(3)] if k > .3 else None
    rotulo(cr, "1 SEGUNDO", 540, 290, 128, "simulacro", .03, (lt - d * .45) / .25)

@e_
def final(cr, t, lt, d):
    """Todos sentados a esperar delante de la tecla, con palomitas. Corte: la tecla abre un ojo y empieza a brillar. Enlaza con el principio."""
    c = d * .55
    if lt < c:
        with camara(cr, 1.04 + .06 * ease(lt / c), 540, 1050):
            capa(cr, sala_piano); piano(cr, 560, 1310, .98, "feliz", t, (-.4, .5)); teclon(cr, 550, 1450, .98, "agotado", t, .5)
            afinadora(cr, 890, 1640, 1.05, "normal", t, (-.9, -.2), mi=(-130, -260), md=(130, -240), gc=.05 * math.sin(lt * 3))
            dumi(cr, 200, 1670, 1.06, "feliz", (.7, -.2), t, md=(130, -300 - 20 * math.sin(lt * 7)), gd="agarra", mi=(-120, -250)); caja(cr, 300, 1310 - 20 * math.sin(lt * 7), 100, 120, 12); vol(cr, ROJO, 9); [(elipse(cr, 318 + 21 * i, 1306 - 20 * math.sin(lt * 7) - 10 * (i % 2), 19, 17), vol(cr, (255, 246, 200), 5)) for i in range(4)]
    else:
        q = (lt - c) / (d - c); k = ease(q / .5)
        with camara(cr, 1.06 + .1 * q, 540, 1050, 0, 5 * k * math.sin(lt * 50), 0):
            capa(cr, sala_piano, blur=5); rayos(cr, 540, 1000, LILA, .3 * k, 20, lt * .5); halo(cr, 540, 1050, 700, LILA, .5 * k); teclon(cr, 540, 1500, 1.9, "agotado" if q < .25 else "chulo", t, 1 - k, (0, .2))
            [(cr.new_path(), cr.arc(540, 1050, 320 + 420 * ((lt * .5 + i / 3) % 1), 0, TAU), col(cr, (255, 236, 170), .6 * k * (1 - (lt * .5 + i / 3) % 1)), cr.set_line_width(24), cr.stroke()) for i in range(3)]; dumi(cr, 170, 1700, .95, "susto", (.9, -.7), t, mi=(-150, -400), md=(150, -400)); vecino(cr, 930, 1710, .95, "susto", t, (-.9, -.7), mi=(-150, -400), md=(150, -400))
