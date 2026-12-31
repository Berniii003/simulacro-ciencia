"""Escenas del Short Y17: ¿y si un agujero negro desbocado viniera hacia la Tierra? (estilo VIVO, ver ESTILO.md)
Un radar de tráfico con cara pilla a un agujero negro con gafas de piloto y bufanda roja. dumi vive en esa calle; su vecino (rizos naranjas, camisa rosa, silla de playa) no se inmuta."""
import os, math
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["simulacro"]
from vivo_demo import tierra

NAME = "Y17_radar"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y17_radar_voz.json"
HOOK = "¿Y SI UN AGUJERO NEGRO DESBOCADO VINIERA HACIA LA TIERRA?"
ACCENT = ("RADAR", "MILLONES", "NEGRO", "HACIA", "MADRID", "BARCELONA", "LUNA", "MINUTOS", "ANILLO", "ESTRELLAS", "CINCUENTA", "TIRÓN", "SOL", "SEMANAS", "ROBA", "PEDAZOS", "ZAMPA", "WEBB", "GOLPE", "GALAXIA", "ESTELA", "DOBLE", "DIAGONAL", "NUNCA", "ESTIRA", "SUELTOS", "NADIE", "MULTA")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: LA PRÓXIMA SIMULACIÓN"
ROOT = 51.0
VIVO = True
SFX = dict(conductor="hit", barcelona="whoosh", luna="whoosh", anillo="whoosh", crece="pop", tiron="whoosh", arranca="hit", bocado="boom", real="pop", patada="boom", estela="whoosh", diagonal="hit", nunca="whoosh", sueltos="pop", final="whoosh")
e_ = esc(globals())
VEC = dict(peinado="rizos", pelo=(255, 120, 40), ropa=(255, 110, 170), pant=(60, 170, 200), bigote=True)
LILA = (190, 120, 255); LUZ = (255, 240, 150); AMA = (255, 196, 20); BEBES = ((255, 226, 90), (120, 230, 255), (255, 160, 210), (170, 255, 170))

# ---------- objetos de este vídeo ----------
def estrellita(cr, x, y, r, c, expr=None, t=0.0, a=0.0, chupete=False):
    poli(cr, [(x + math.cos(a - TAU / 4 + TAU * i / 10) * r * (1 if i % 2 == 0 else .58), y + math.sin(a - TAU / 4 + TAU * i / 10) * r * (1 if i % 2 == 0 else .58)) for i in range(10)]); vol(cr, c, max(4, r * .13))
    if expr: ojos(cr, x, y - r * .1, r * .2, expr, (0, 0), t, c)
    if chupete: elipse(cr, x, y + r * .32, r * .2, r * .13); vol(cr, (255, 100, 130), 4); elipse(cr, x, y + r * .36, r * .08, r * .08); plano(cr, BLANCO, 3)
def veloz(cr, x, y, r, expr="chulo", t=0.0, mira=(0, 0), a=None, cola=1.0, gafas=True, bebes=True, bufanda=True):
    """El agujero negro sin frenos: bola negra, disco naranja, gafas de piloto en la frente y bufanda roja. a = rumbo (rad): pone delante la onda de choque y detrás la estela de estrellas."""
    if a is not None:
        with en(cr, x, y, r / 100, a):
            for i, (w, c) in enumerate(((330, (120, 60, 220)), (230, (255, 90, 170)), (120, LUZ))): L = (900 - 170 * i) * cola + 30 * math.sin(t * 13 + i); poli(cr, [(0, -w * .42), (-L, 0), (0, w * .42)]); col(cr, c, .5); cr.fill()
            for i in range(14 if bebes else 0):
                f = (t * .9 + i / 14) % 1; estrellita(cr, -130 - 720 * f * cola, 120 * (.3 + f * .3) * math.sin(i * 2.4 + t), 30 * (1 - f * .6), BEBES[i % 4], None, t, t * 3 + i)
            for k, (w, c) in enumerate(((44, INK), (26, (110, 230, 255)), (9, BLANCO))): cr.new_path(); cr.move_to(-60, -210); cr.curve_to(230, -150, 230, 150, -60, 210); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, c); cr.set_line_width(w); cr.stroke()
    halo(cr, x, y, r * 2, (255, 140, 60), .7)
    for w, c in ((.44, INK), (.32, (255, 120, 40)), (.12, (255, 226, 110))):
        with en(cr, x, y, 1, -.22): elipse(cr, 0, 0, r * 1.5, r * .46); col(cr, c); cr.set_line_width(r * w); cr.stroke()
    elipse(cr, x, y, r, r); vol(cr, (34, 18, 62), max(6, r * .07), luz=.14, som=.3); cr.new_path(); cr.arc(x, y, r * .84, TAU * .54, TAU * .66); col(cr, LILA, .9); cr.set_line_width(r * .07); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    ojos(cr, x + mira[0] * r * .1, y - r * .06, r * .3, expr, mira, t, (60, 34, 100), ceja=LUZ)
    if expr in ("feliz", "susto", "panico", "enfado", "dientes"): boca(cr, x + mira[0] * r * .12, y + r * .52, r * .3, expr, t)
    else: X = x + mira[0] * r * .12; linea(cr, [(X - r * .26, y + r * .46), (X, y + r * .56), (X + r * .3, y + r * .38)], r * .08, LUZ, curva=True)
    if gafas:
        for w, c in ((.2, INK), (.11, (150, 80, 50))): cr.new_path(); cr.arc(x, y + r * .25, r * 1.07, TAU * .58, TAU * .92); col(cr, c); cr.set_line_width(r * w); cr.stroke()
        for s in (-1, 1): elipse(cr, x + s * r * .27, y - r * .72, r * .25, r * .2); vol(cr, (150, 230, 255), max(5, r * .07), som=.2)
    if bufanda:
        v = [(x + r * .5 - r * .42 * i, y + r * (.95 + .1 * math.sin(t * 14 - i * 1.1) * i * .5)) for i in range(6)]
        linea(cr, v, r * .32, INK, curva=True); linea(cr, v, r * .22, ROJO, curva=True)
def radar(cr, x, y, e, expr="normal", t=0.0, s="", flash=0.0, mira=(0, 0), a=0.0):
    """Radar de tráfico con cara: poste, caja, ojos, pantalla y dos focos. (x, y) = pie del poste."""
    with en(cr, x, y, e, a):
        sombra(cr, 0, 4, 120); caja(cr, -20, -430, 40, 432, 8); vol(cr, METAL, 9); caja(cr, -130, -780, 260, 370, 34); vol(cr, (255, 206, 40), 12); [(poli(cr, [(q, -434), (q + 30, -434), (q + 56, -474), (q + 26, -474)]), plano(cr, INK)) for q in (-116, -56, 4, 64)]
        for q in (-74, 74):
            if flash > 0: halo(cr, q, -800, 420 * flash, BLANCO, .95)
            caja(cr, q - 44, -836, 88, 62, 16); vol(cr, BLANCO if flash > 0 else (180, 230, 255), 9)
        ojos(cr, 0, -676, 42, expr, mira, t, (255, 206, 40)); boca(cr, 0, -584, 36, expr, t)
        caja(cr, -108, -546, 216, 60, 10); vol(cr, (30, 26, 50), 7); texto(cr, s, 0, -516, 40, "simulacro", (255, 90, 80), borde=0, fondo=0, maxw=196) if s else None
def silla(cr, x, y, e=1.0):
    with en(cr, x, y, e):
        for p in ([(-120, 0), (90, -150)], [(100, 0), (-90, -150)]): linea(cr, p, 26); linea(cr, p, 13, METAL)
        poli(cr, [(-150, -400), (-60, -410), (-50, -140), (-120, -140)]); vol(cr, (70, 200, 220), 9); poli(cr, [(-120, -170), (120, -170), (130, -130), (-116, -130)]); vol(cr, (255, 250, 240), 9)
def paco(cr, x, y, e, expr, t, mira=(0, 0), **k):
    """El vecino, sentado en su silla de playa con una bolsa de pipas."""
    silla(cr, x, y, e); d = dict(cad=(0, -160), pi=(90, 0), pd=(150, 0), mi=(-110, -230), md=(110, -300), gd="agarra", sombra_=False); d.update(k); persona(cr, x, y, e, expr, mira, t, **{**VEC, **d})
    if "md" not in k: X, Y = x + e * 128, y - e * 310; caja(cr, X - 34 * e, Y - 60 * e, 68 * e, 84 * e, 8); vol(cr, (255, 70, 70), 6); caja(cr, X - 24 * e, Y - 36 * e, 48 * e, 26 * e, 4); plano(cr, BLANCO)
def casa(cr, x, y, e, a=0.0, c=(255, 170, 70)):
    with en(cr, x, y, e, a): caja(cr, -120, -190, 240, 200, 8); vol(cr, c, 10); poli(cr, [(-160, -180), (0, -320), (160, -180)]); vol(cr, (220, 50, 80), 11); caja(cr, -34, -110, 68, 118, 6); vol(cr, (110, 60, 60), 8); [(caja(cr, q, -140, 48, 50, 6), vol(cr, (190, 236, 255), 7)) for q in (-98, 52)]
def sol(cr, x, y, r, expr, t, mira=(0, 0)):
    halo(cr, x, y, r * 1.9, (255, 200, 60), .8); poli(cr, [(x + math.cos(t * .4 + TAU * i / 28) * r * (1.28 if i % 2 else 1.02), y + math.sin(t * .4 + TAU * i / 28) * r * (1.28 if i % 2 else 1.02)) for i in range(28)]); vol(cr, NARANJA, 9); elipse(cr, x, y, r, r); vol(cr, (255, 216, 50), 11); ojos(cr, x, y - r * .16, r * .24, expr, mira, t, (255, 216, 50)); boca(cr, x, y + r * .42, r * .26, expr, t); rubor(cr, x, y + r * .22, r * .62)
def lunera(cr, x, y, r, expr, t, mira=(0, 0)):
    halo(cr, x, y, r * 1.6, (255, 250, 200), .7); elipse(cr, x, y, r, r); vol(cr, (246, 240, 214), max(7, r * .06)); [(elipse(cr, x + a * r, y + b * r, q * r, q * r * .85), plano(cr, (214, 200, 190))) for a, b, q in ((-.6, -.5, .16), (.62, .4, .18), (.5, -.62, .11), (-.62, .5, .12))]; ojos(cr, x, y - r * .1, r * .26, expr, mira, t, (246, 240, 214)); boca(cr, x, y + r * .44, r * .26, expr, t)
def lente(cr, x, y, R, t, n=170, xm=560, ym=430):
    """Lente gravitatoria de verdad: cada estrella de fondo se ve en θ = (β ± √(β² + 4R²)) / 2, estirada en arco; las que quedan justo detrás forman el anillo."""
    elipse(cr, x, y, R * 1.04, R * 1.04); plano(cr, (18, 8, 50), 0, .92); halo(cr, x, y, R * 2.1, (120, 170, 255), .45); g = np.random.default_rng(12)
    for i in range(n):
        bx, by = g.uniform(-xm, xm) + 30 * math.sin(t * .3), g.uniform(-ym, ym); s = g.uniform(3, 9); c = ((255, 250, 220), (255, 210, 150), (170, 220, 255), (255, 180, 220))[i % 4]; b = math.hypot(bx, by) + 1; an = math.atan2(by, bx); q = math.sqrt(b * b + 4 * R * R)
        for th, k in (((b + q) / 2, 0), ((q - b) / 2, math.pi)):
            if k and th < R * .35: continue
            m = min(R / b, 3.0) * .5; cr.new_path(); cr.arc(x, y, th, an + k - m * .5, an + k + m * .5); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, c, .95); cr.set_line_width(s * (1 if not k else .7)); cr.stroke()
    for w, c, a in ((.12, (120, 180, 255), .55), (.05, (255, 244, 210), .95)): cr.new_path(); cr.arc(x, y, R, 0, TAU); col(cr, c, a); cr.set_line_width(R * w); cr.stroke()
def multa(cr, x, y, e, a=0.0, t=0.0):
    with en(cr, x, y, e, a):
        caja(cr, -250, -330, 500, 660, 16); vol(cr, (255, 250, 236), 12, som=.16); caja(cr, -250, -330, 500, 104, 16); vol(cr, ROJO, 10); texto(cr, "MULTA", 0, -278, 76, "simulacro", BLANCO, borde=0, fondo=0)
def boom_(cr, x, y, r, c, n=14, a=0.0, dent=.6):
    poli(cr, [(x + math.cos(a + TAU * i / (2 * n)) * r * (1 if i % 2 == 0 else dent) * (1 + .1 * math.sin(i * 7)), y + math.sin(a + TAU * i / (2 * n)) * r * (1 if i % 2 == 0 else dent) * (1 + .1 * math.sin(i * 7))) for i in range(2 * n)]); vol(cr, c, 12, d=.05)
def espiral(cr, x, y, r, t, k=.55, c=((255, 240, 220), (200, 190, 255), (255, 170, 220)), giro=-.25):
    halo(cr, x, y, r * 1.25, (200, 140, 255), .6); g = np.random.default_rng(5)
    with en(cr, x, y, 1, giro):
        for b in range(3):
            q = [(math.cos(b * TAU / 3 + u * 4.2 + t * .5) * r * (.12 + .88 * u), math.sin(b * TAU / 3 + u * 4.2 + t * .5) * r * (.12 + .88 * u) * k) for u in np.linspace(0, 1, 16)]
            for w, cc in ((.26, INK), (.2, ((150, 90, 240), (240, 100, 200), (90, 140, 255))[b]), (.07, cla(((150, 90, 240), (240, 100, 200), (90, 140, 255))[b], .6))): linea(cr, q, r * w, cc, curva=True)
        for i in range(70): u = g.random(); an = i % 3 * TAU / 3 + u * 4.2 + t * .5 + g.normal(0, .12); s = r * (.012 + .02 * g.random()); elipse(cr, math.cos(an) * r * (.12 + .88 * u), math.sin(an) * r * (.12 + .88 * u) * k, s, s); plano(cr, c[i % 3])
        elipse(cr, 0, 0, r * .22, r * .22 * (k + .2)); vol(cr, (255, 236, 160), max(5, r * .03))
def rayas(cr, a, t, n=16, c=BLANCO, al=.6):
    """Líneas de velocidad en todo el cuadro, en la dirección a."""
    g = np.random.default_rng(6)
    for i in range(n): u, v = g.uniform(-1100, 1100), (g.random() + t * g.uniform(1.4, 2.4)) % 1 * 2800 - 1400; L = g.uniform(120, 300); p = lambda q: (540 + math.cos(a) * q - math.sin(a) * u, 900 + math.sin(a) * q + math.cos(a) * u); linea(cr, [p(v), p(v + L)], 9, c, al)

# ---------- escenas ----------
@e_
def radar_(cr, t, lt, d):
    """Gancho: el agujero negro ya viene disparado por tu calle, las casas se doblan y el radar salta. Corte: la cara del radar y la cifra."""
    c = d * .5
    if lt < c:
        k = ease(lt / c); r = 150 + 110 * k; f = max(0, 1 - abs(((lt * 2.2) % 1) - .15) * 7)
        with camara(cr, 1.06 + .08 * k, 540, 980, 0, 9 * math.sin(lt * 61), 8 * math.cos(lt * 53)):
            capa(cr, calle_sim); rayos(cr, 540, 900, LUZ, .16, 18, lt); veloz(cr, 545, 760 + 40 * k, r, "chulo", t, (-.2, .5))
            for i in range(9): z = (lt * 1.3 + i / 9) % 1; an = i * 2.4; R = 620 * (1 - z) + 120; roca(cr, 540 + math.cos(an) * R, 950 + math.sin(an) * R * .8, 26 * (1 - z) + 6, ((255, 120, 90), (90, 200, 220), (255, 200, 70))[i % 3], i)
            radar(cr, 880, 1560, .98, "susto", t, "¡¡¡!!!", f, (-.8, .1), -.05 - .03 * math.sin(lt * 30)); dumi(cr, 215, 1580, 1.08, "panico", (.8, -.6), t, mi=(-190, -430), md=(190, -300), incl=.06); gotas(cr, 210, 860, lt + .2, 3, 1.2)
    else:
        q = lt - c; n = int(3434400 * min(1, q / (d - c) * 2.2)); f = max(0, 1 - ((q * 2.5) % 1) * 4)
        with camara(cr, 1.05 + .12 * ease(q / (d - c)), 560, 900, .02 * math.sin(q * 30)):
            capa(cr, calle_sim, blur=8, dx=-14 * q); radar(cr, 560, 2230, 2.1, "panico" if q > .5 else "susto", t, f"{n:,}".replace(",", "."), f, (-.2, .3))
            dumi(cr, 180, 1700, .86, "susto", (.8, -.8), t, mi=(-140, -260), md=(180, -470), gd="señala", sombra_=False)
        rotulo(cr, "km/h", 850, 1290, 100, "simulacro", .06, (q - .4) / .3)
sc_radar = sc_radar_

@e_
def conductor(cr, t, lt, d):
    """La foto de la multa con el conductor posando y su peso. Corte: de noche, enorme sobre los tejados, mirándote."""
    c = d * .55
    if lt < c:
        with camara(cr, 1.04 + .08 * ease(lt / c), 540, 900):
            capa(cr, comisaria, 1290, dx=-8 * lt); b = rebote(lt / .35)
            multa(cr, 660, 760, 1.12 * b, .04 + .015 * math.sin(lt * 4))
            with en(cr, 660, 760, 1.12 * b, .04 + .015 * math.sin(lt * 4)):
                caja(cr, -210, -196, 420, 330, 10); cr.save(); vol(cr, (90, 70, 200), 9, guarda=True); cr.clip(); rayos(cr, 0, -30, LILA, .4, 14, lt * .3); veloz(cr, 0, -30, 100, "feliz" if lt > .7 else "chulo", t, (-.2, 0)); cr.restore(); cr.new_path()
                texto(cr, "10.000.000", 0, 196, 74, "simulacro", ROJO, borde=0, fondo=0); texto(cr, "DE SOLES", 0, 268, 58, "simulacro", INK, borde=0, fondo=0)
            dumi(cr, 250, 1610, 1.05, "duda" if lt < .9 else "susto", (.8, -.9), t, md=(160, -250), mi=(-170, -250 - 170 * ramp(lt, .8, 1.1)))
    else:
        q = lt - c; k = ease(q / (d - c))
        with camara(cr, 1.05 + .1 * k, 540, 1000, 0, 6 * math.sin(q * 50), 0):
            capa(cr, azotea, dx=6 * q); rayos(cr, 560, 620, (255, 150, 80), .18, 16, q * .3); veloz(cr, 560, 640, 200 + 60 * k, "picaro", t, (-.3, .9)); paco(cr, 800, 1600, 1.0, "normal", t, (-.3, -.8)) ; dumi(cr, 260, 1580, 1.1, "panico", (.5, -.9), t, mi=(-190, -430), md=(180, -430))

@e_
def barcelona(cr, t, lt, d):
    """Va y viene entre Madrid y Barcelona como una pelota de pimpón; dumi se marea con el cronómetro."""
    f = lt * 1.05; u = abs((f % 2) - 1); x = lerp(980, 100, u); v = 1 if f % 2 < 1 else -1
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, dos_ciudades, dx=4 * math.sin(lt)); [linea(cr, [(110, 640 + 26 * i), (970, 640 + 26 * i)], 10, BLANCO, .35) for i in range(-2, 3)]
        veloz(cr, x, 640, 100, "feliz", t, (v * .8, 0), 0 if v > 0 else math.pi, .7, bufanda=False)
        for X, s in ((190, "MADRID"), (880, "BARCELONA")): caja(cr, X - 170, 1262, 340, 84, 14); vol(cr, (30, 90, 210), 9); texto(cr, s, X, 1304, 54, "simulacro", BLANCO, borde=0, fondo=0, maxw=300)
        dumi(cr, 540, 1600, 1.0, "susto" if lt < d * .5 else "agotado", (v * (1 - 2 * abs(u - .5)) if u < .5 else -v * .6, -.8), t, mi=(-140, -260), md=(130, -380), gd="agarra", gc=.12 * math.sin(lt * 6)); X, Y = 688, 1206; elipse(cr, X, Y, 56, 56); vol(cr, (255, 90, 110), 9); elipse(cr, X, Y, 40, 40); vol(cr, BLANCO, 5); linea(cr, [(X, Y), (X + 28 * math.sin(lt * 12), Y - 28 * math.cos(lt * 12))], 7, ROJO)
    rotulo(cr, "0,5 s", 540, 300, 140, "simulacro", -.03, (lt - d * .55) / .3)

@e_
def luna(cr, t, lt, d):
    """Sale de la Luna rumbo a tu tejado. Corte: en la cocina, los macarrones ni se han hecho y ya está en la ventana."""
    c = d * .5
    if lt < c:
        k = lt / c; p = lambda q: (lerp(260, 760, q), lerp(560, 1180, q)); x, y = p(.32 + k * .5)
        with camara(cr, 1.05 + .08 * ease(k), 540, 960):
            capa(cr, espacio, (16, 20, 110), (90, 40, 190), (240, 100, 170), 101, dx=-10 * lt); tierra(cr, 860, 1420, 330, .4 + lt * .1); lunera(cr, 250, 520, 170, "susto", t, (.8, .7)); [(elipse(cr, *p(i / 9), 9, 9), plano(cr, BLANCO, 0, .8)) for i in range(2, 9)]
            veloz(cr, x, y, 84, "chulo", t, (.6, .5), math.atan2(620, 500), .55); dumi(cr, 780, 1106, .42, "panico", (-.7, -.8), t, mi=(-190, -430), md=(190, -430), sombra_=False)
    else:
        q = lt - c; s = max(0, 402 - int(q * 190))
        with camara(cr, 1.05 + .1 * ease(q / (d - c)), 500, 1000):
            capa(cr, cocina_sim, dx=-8 * q); veloz(cr, 300, 570, 95 + 45 * ease(q / 1.6), "feliz", t, (.3, .4))
            dumi(cr, 390, 1570, 1.2, "duda" if q < .5 else "panico", (.7, .1) if q < .5 else (-.3, -.9), t, md=(215, -385), gd="agarra", mi=(-160, -400 if q > .5 else -250))
            X, Y = 800, 1100; caja(cr, X - 230, Y + 90, 520, 700, 14); vol(cr, (255, 120, 100), 11); caja(cr, X - 260, Y + 60, 580, 50, 12); vol(cr, BLANCO, 9); caja(cr, X - 130, Y - 80, 260, 150, 20); vol(cr, METAL, 11); [linea(cr, [(X - 90 + 45 * i, Y - 70), (X - 100 + 48 * i, Y - 190)], 20) for i in range(5)]; [linea(cr, [(X - 90 + 45 * i, Y - 70), (X - 100 + 48 * i, Y - 190)], 11, (255, 226, 130)) for i in range(5)]; [linea(cr, [(X + j, Y - 220 - 30 * i), (X + j + 16 * math.sin(q * 6 + i), Y - 250 - 30 * i)], 14, BLANCO, .6) for j in (-50, 40) for i in range(3)]
            caja(cr, X - 150, Y + 160, 320, 120, 20); vol(cr, (30, 26, 50), 9); texto(cr, f"{s // 60}:{s % 60:02d}", X + 10, Y + 220, 92, "simulacro", (120, 255, 140), borde=0, fondo=0)
        rotulo(cr, "< 7 min", 540, 290, 130, "simulacro", .02, (q - .3) / .3)

@e_
def anillo(cr, t, lt, d):
    """En la azotea: las estrellas se apartan y se curvan alrededor de un hueco; dumi lo señala, el vecino come pipas."""
    k = ease(lt / d); R = 60 + 110 * k
    with camara(cr, 1.04 + .09 * k, 540, 720):
        capa(cr, azotea, dx=-6 * lt); lente(cr, 540 + 40 * math.sin(lt * .8), 560, R, t, 150, 560, 300)
        dumi(cr, 290, 1570, 1.1, "duda" if lt < d * .4 else "susto", (.5, -.9), t, md=(190, -520 + 10 * math.sin(lt * 8)), gd="señala", mi=(-140, -250), incl=-.05); paco(cr, 790, 1600, 1.02, "normal" if lt < d * .6 else "duda", t, (-.4, -.9))
    flecha(cr, 860, 860, 700 + 20 * k, 690, -.25, 44, k=ease((lt - d * .5) / .4))

@e_
def crece(cr, t, lt, d):
    """La Luna, ofendida, al lado de un anillo de su mismo tamaño. Corte: cincuenta años después, con barba y bastón, y ahí sigue, ya enorme."""
    c = d * .5
    if lt < c:
        with camara(cr, 1.05 + .06 * ease(lt / c), 540, 760):
            capa(cr, azotea, dx=8 * lt); lente(cr, 300, 620, 150 * rebote(lt / .5 + .3), t, 90, 250, 230); lunera(cr, 770, 620, 156, "enfado", t, (-.9, 0))
            [linea(cr, [(300 + s * 150, 420), (300 + s * 150, 380)], 12, AMARILLO) for s in (-1, 1)]; linea(cr, [(150, 400), (450, 400)], 12, AMARILLO); [linea(cr, [(770 + s * 156, 420), (770 + s * 156, 380)], 12, AMARILLO) for s in (-1, 1)]; linea(cr, [(614, 400), (926, 400)], 12, AMARILLO); texto(cr, "=", 540, 620, 150)
            dumi(cr, 540, 1580, 1.12, "susto", (0, -.9), t, mi=(-200, -420), md=(200, -420))
    else:
        q = lt - c; k = ease(q / (d - c))
        def barba(e):
            return lambda cr: None
        with camara(cr, 1.05 + .1 * k, 480, 1050):
            capa(cr, azotea, dx=-20 - 8 * q); lente(cr, 640, 690, 200 + 40 * k, t, 120, 520, 260)
            e = 1.14; x, y = 330, 1580; dumi(cr, x, y, e, "agotado", (.4, -.7), t, mi=(-140, -250), md=(150, -270), gd="agarra", incl=.1, gc=.03 * math.sin(q * 5))
            for w, cc in ((28, INK), (15, MADERA)): linea(cr, [(x + 150, y - 420), (x + 215, y - 440), (x + 212, y - 370), (x + 205, y)], w, cc, curva=True)
            mano(cr, x + 200, y - 312, 0, "agarra", AMA, 1.1); bx, by = x + 62, y - e * 462; suave(cr, [(bx - 96, by - 14), (bx - 30, by + 30), (bx + 40, by + 30), (bx + 104, by - 14), (bx + 84, by + 100), (bx + 10, by + 200 + 8 * math.sin(q * 4)), (bx - 70, by + 100)]); vol(cr, (240, 240, 250), 9); linea(cr, [(bx - 26, by + 26), (bx + 6, by + 16), (bx + 36, by + 28)], 9, curva=True)
            paco(cr, 800, 1610, .98, "feliz", t, (-.3, -.8), pelo=(236, 236, 246))
        rotulo(cr, "50 AÑOS", 540, 270, 120, "simulacro", -.03, (q - .15) / .3)

@e_
def tiron(cr, t, lt, d):
    """Todo cae a la vez hacia el mismo sitio, tan tranquilo: la casa, el Sol, el vecino en su silla y tú con el café."""
    k = lt / d; v = lambda i, a=16: a * math.sin(lt * 2.4 + i * 1.7)
    with camara(cr, 1.05 + .05 * ease(k), 540, 950, .03 * math.sin(lt * .9)):
        capa(cr, espacio, (30, 10, 100), (140, 40, 190), (255, 120, 120), 102, dy=-30 + 20 * k); rayas(cr, -TAU / 4 - .25, lt, 22, BLANCO, .5)
        sol(cr, 830, 600 + v(1), 150, "feliz" if lt > d * .5 else "normal", t, (-.5, .4)); casa(cr, 240, 820 + v(2), 1.05, -.12 + .04 * math.sin(lt * 2)); paco(cr, 820, 1330 + v(3), .86, "feliz", t, (-.5, 0))
        dumi(cr, 400, 1500 + v(4), 1.06, "duda" if lt < d * .45 else "feliz", (.4, .3), t, md=(150, -330), gd="agarra", mi=(-170, -420), pi=(-80, -30), pd=(80, 10), incl=.06, sombra_=False)
        X, Y = 400 + 1.06 * 176, 1500 + v(4) - 1.06 * 350; cr.move_to(X - 36, Y - 40); cr.line_to(X + 40, Y - 40); cr.line_to(X + 30, Y + 36); cr.line_to(X - 26, Y + 36); cr.close_path(); vol(cr, BLANCO, 7); elipse(cr, X + 2, Y - 40, 38, 10); vol(cr, (130, 70, 40), 5, som=0)
    bocadillo(cr, "¿QUÉ TIRÓN?", 330, 420, 84, (lt - d * .3) / .3, (60, 170)) if lt > d * .3 else None

@e_
def arranca(cr, t, lt, d):
    """El Sol lleva la Tierra atada como un globo. El agujero pasa, le echa el lazo y la cuerda se parte."""
    c = d * .55; k = ease((lt - c) / (d - c)); j = 8 * math.sin(lt * 50) if c * .6 < lt < c + .3 else 0
    with camara(cr, 1.04 + .08 * ease(lt / d), 540, 950, 0, j, 0):
        capa(cr, espacio, (14, 20, 100), (70, 40, 190), (200, 80, 200), 103, dx=-12 * lt); X, Y = 620 + 120 * k + 10 * math.sin(lt * 4), 1130 + 30 * k
        veloz(cr, 800, 610 - 20 * k, 160, "picaro" if lt < c else "feliz", t, (-.7, .6)); sol(cr, 230, 620, 165, "normal" if lt < c * .5 else "susto" if lt < c else "panico", t, (.9, .7))
        if lt < c: linea(cr, [(320, 760), (420, 900), (X - 90, Y - 120)], 24, INK, curva=True); linea(cr, [(320, 760), (420, 900), (X - 90, Y - 120)], 12, (255, 230, 120), curva=True)
        else: [(linea(cr, p, 24, INK, curva=True), linea(cr, p, 12, (255, 230, 120), curva=True)) for p in ([(320, 760), (380, 850), (330 - 40 * k, 920 + 30 * math.sin(lt * 9))], [(X - 90, Y - 120), (X - 170, Y - 170), (X - 190, Y - 90 + 30 * math.sin(lt * 9))])]
        linea(cr, [(800, 770), (X + 120, Y - 260), (X + 60, Y - 160)], 26, INK, curva=True); linea(cr, [(800, 770), (X + 120, Y - 260), (X + 60, Y - 160)], 14, ROJO, curva=True)
        tierra(cr, X, Y, 190, .3 + lt * .3); ojos(cr, X, Y - 20, 42, "susto" if lt < c else "panico", (.7, -.7), t, (30, 140, 240)); boca(cr, X, Y + 74, 42, "susto", t)
        dumi(cr, 190, 1640, .72, "duda" if lt < c * .6 else "panico", (.6, -.7), t, traje="astro", casco=True, mi=(-190, -430), md=(190, -430), sombra_=False)
    rotulo(cr, "QUEDAN 2 SEMANAS", 540, 290, 96, "simulacro", -.02, (lt - d * .3) / .3, maxw=920)

@e_
def bocado(cr, t, lt, d):
    """La Tierra se rompe en trozos como una galleta y él se los zampa. Corte: se relame con la servilleta puesta."""
    c = d * .56
    if lt < c:
        k = lt / c; g = np.random.default_rng(9)
        with camara(cr, 1.05 + .12 * ease(k), 560, 900, 0, 9 * math.sin(lt * 57), 8 * math.cos(lt * 49)):
            capa(cr, espacio, (60, 10, 70), (190, 30, 110), (255, 130, 70), 104); rayos(cr, 760, 700, (255, 170, 90), .22, 16, -lt); veloz(cr, 740, 660, 250, "feliz", t, (-.7, .5))
            for i in range(13):
                f = clamp(k * 1.5 - i * .05); a = TAU * i / 13; x0, y0 = 300 + math.cos(a) * 170 * (.3 + (i % 3) * .35) * (1 + .6 * k), 1160 + math.sin(a) * 170 * (.3 + (i % 3) * .35) * (1 + .6 * k); x, y = lerp(x0, 740, f ** 2), lerp(y0, 790, f ** 2)
                with en(cr, x, y, 1 - .75 * f ** 3, lt * (i % 5 - 2)): roca(cr, 0, 0, 74, ((30, 140, 240), (84, 200, 70), (150, 90, 60))[i % 3], i)
            casa(cr, lerp(300, 740, max(0, k * 1.3 - .3) ** 2), lerp(1010, 790, max(0, k * 1.3 - .3) ** 2), .6, lt * 1.4); dumi(cr, 800 - 30 * k, 1680 - 60 * k, .82, "panico", (-.7, -.8), t, traje="astro", casco=True, mi=(-200, -400), md=(210, -430), pi=(-110, -40), pd=(90, 20), incl=-.12, sombra_=False)
        texto(cr, "¡CRAC!", 330, 420, 150, "simulacro", AMARILLO, giro=-.1) if lt < c * .6 else None
    else:
        q = lt - c; b = 1 + .05 * math.sin(q * 9)
        with camara(cr, 1.05 + .06 * q, 540, 850):
            capa(cr, espacio, (60, 10, 70), (190, 30, 110), (255, 130, 70), 104, dx=8 * q); veloz(cr, 540, 800, 290 * b, "feliz", t, (0, 0), bufanda=False); poli(cr, [(330, 1010), (750, 1010), (540, 1310)]); vol(cr, BLANCO, 12); [(elipse(cr, 440 + 66 * i, 1060 + 60 * (i % 2), 14, 14), plano(cr, ROJO)) for i in range(4)]
            for s in (-1, 1): linea(cr, [(540 + s * 380, 1330), (540 + s * 370, 960)], 34); linea(cr, [(540 + s * 380, 1330), (540 + s * 370, 960)], 18, METAL)
            caja(cr, 120, 860, 100, 120, 16); vol(cr, METAL, 9); [linea(cr, [(146 + 24 * i, 868), (146 + 24 * i, 780)], 15, METAL) for i in range(3)]; suave(cr, [(890, 990), (880, 820), (930, 740), (960, 860), (940, 990)]); vol(cr, METAL, 9)
            dumi(cr, 735, 1500, .42, "asco", (-.3, -.9), t, traje="astro", casco=True, mi=(-190, -430), md=(190, -430), sombra_=False)
        bocadillo(cr, "¡BURP!", 800, 450, 110, q / .2, (-120, 170))

@e_
def real(cr, t, lt, d):
    """El James Webb, con su espejo de panal dorado y cara, saca una foto: dumi, incrédulo, la recoge."""
    k = ease((lt - d * .35) / .5)
    with camara(cr, 1.04 + .08 * ease(lt / d), 520, 900):
        capa(cr, espacio, (8, 30, 90), (20, 90, 170), (110, 200, 220), 105, dx=-10 * lt); X, Y = 420, 720 + 8 * math.sin(lt * 2)
        for i in range(4): poli(cr, [(X - 330 + 14 * i, Y + 330 + 26 * i), (X + 250 - 10 * i, Y + 250 + 26 * i), (X + 330 - 14 * i, Y + 330 + 26 * i), (X - 220 + 10 * i, Y + 430 + 26 * i)]); vol(cr, ((255, 180, 210), (220, 160, 240), (190, 170, 250), (255, 210, 230))[i], 8)
        linea(cr, [(X, Y + 60), (X, Y + 340)], 44); linea(cr, [(X, Y + 60), (X, Y + 340)], 26, METAL)
        for r, n in ((2, 12), (1, 6)):
            for i in range(n): a = TAU * i / n; q = 108 * r * (1 if r == 1 or i % 2 else .87 * 1.0); hx, hy = X + math.cos(a) * q * (1 if r == 1 else 1.0), Y + math.sin(a) * q; poli(cr, [(hx + math.cos(TAU * j / 6 + TAU / 12) * 62, hy + math.sin(TAU * j / 6 + TAU / 12) * 62) for j in range(6)]); vol(cr, (255, 200, 40), 8)
        elipse(cr, X, Y, 124, 118); vol(cr, (255, 216, 80), 9); ojos(cr, X, Y - 26, 44, "normal" if lt < d * .3 else "feliz" if lt > d * .6 else "susto", (.6, .3), t, (255, 216, 80)); boca(cr, X, Y + 56, 38, "normal" if lt < d * .3 else "feliz", t)
        if k > 0:
            with en(cr, lerp(520, 790, k), lerp(760, 1130, k), .2 + .8 * k, .1 - .3 * (1 - k)):
                caja(cr, -170, -190, 340, 390, 10); vol(cr, BLANCO, 10, som=.15); caja(cr, -146, -166, 292, 270, 6); vol(cr, (40, 20, 100), 8, guarda=True); cr.save(); cr.clip(); veloz(cr, 60, -80, 44, "chulo", t, (.5, 0), -.6, .8, bufanda=False); cr.restore(); cr.new_path(); texto(cr, "2025", 0, 152, 70, "simulacro", ROJO, borde=0, fondo=0)
        dumi(cr, 330, 1690, .92, "duda" if lt < d * .5 else "susto", (.8, -.4), t, traje="astro", casco=True, mi=(-160, -280), md=(290, -380), gd="agarra", sombra_=False)

@e_
def patada(cr, t, lt, d):
    """Dos agujeros negros se dan un cabezazo. Corte: el nuestro sale despedido de su galaxia."""
    c = d * .48
    if lt < c:
        k = clamp(lt / (c * .62)); g = 200 * (1 - k ** 2) + 160; b = lt > c * .62; q = lt - c * .62
        with camara(cr, 1.05 + .1 * ease(lt / c), 540, 860, 0, 20 * math.sin(q * 60) * math.exp(-q * 3) if b else 0, 0):
            capa(cr, espacio, (30, 10, 90), (120, 30, 180), (255, 90, 150), 106)
            if b: rayos(cr, 540, 860, LUZ, .4, 18, q); [boom_(cr, 540, 860, r * rebote(q / .25), cc, 13, s * q) for r, cc, s in ((560, (255, 110, 60), 1), (400, AMARILLO, -1))]
            for i in range(3): cr.new_path(); cr.arc(540, 860, 330 + 170 * ((lt * .9 + i / 3) % 1) * 3, 0, TAU); col(cr, BLANCO, .35); cr.set_line_width(12); cr.stroke()
            veloz(cr, 540 - g, 860, 165, "enfado" if not b else "panico", t, (.8, 0), bufanda=not b); veloz(cr, 540 + g, 860, 150, "enfado" if not b else "panico", t, (-.8, 0), gafas=False, bufanda=False)
            dumi(cr, 540, 1590, .7, "susto" if not b else "panico", (0, -.9), t, traje="astro", casco=True, mi=(-210, -430), md=(210, -430), sombra_=False)
        texto(cr, "¡CLONC!", 540, 590, 160, "simulacro", ROJO, giro=-.06) if b else None
    else:
        q = lt - c; k = ease(q / (d - c))
        with camara(cr, 1.05 + .06 * k, 540, 900):
            capa(cr, espacio, (20, 14, 96), (90, 40, 180), (230, 90, 170), 107, dx=12 * q); espiral(cr, 330, 1130, 330, t); boom_(cr, 480, 960, 120 * (1 - k) + 30, AMARILLO, 10, q); veloz(cr, lerp(500, 800, k), lerp(940, 620, k), 120, "panico", t, (.5, -.5), -.82, .6 + .3 * k)
            dumi(cr, 810, 1580, .82, "susto", (-.2, -.9), t, traje="astro", casco=True, md=(200, -430), mi=(-200, -430), sombra_=False)
        rotulo(cr, "¡FUERA!", 380, 340, 130, "simulacro", -.06, (q - .15) / .25)

@e_
def estela(cr, t, lt, d):
    """Paseo por la estela: estrellas recién nacidas con chupete. Corte: la estela mide como dos Vías Lácteas puestas en fila."""
    c = d * .5
    if lt < c:
        with camara(cr, 1.05 + .08 * ease(lt / c), 600, 800, -.02):
            capa(cr, espacio, (14, 16, 90), (60, 40, 170), (180, 80, 200), 108, dx=-24 * lt)
            for w, cc in ((330, (90, 60, 210)), (220, (150, 80, 230)), (110, (255, 130, 210))): linea(cr, [(-200, 1190), (300, 960), (900, 600)], w, cc, .55, curva=True)
            for i in range(9): u = ((i / 9) - lt * .12) % 1; x, y = lerp(-60, 830, u), lerp(1140, 690, u) + 70 * math.sin(i * 2.1); estrellita(cr, x, y + 8 * math.sin(lt * 5 + i), 82 - 20 * (i % 3), BEBES[i % 4], "feliz" if i % 2 else "normal", t + i, .15 * math.sin(lt * 4 + i), True)
            veloz(cr, 880, 610, 130, "chulo", t, (.7, -.3), -.55, .3, bebes=False); dumi(cr, 720, 1660, .88, "feliz", (-.3, -.8), t, traje="astro", casco=True, mi=(-220, -400), md=(220, -400), sombra_=False)
    else:
        q = lt - c; k = ease(q / .8)
        with camara(cr, 1.04 + .06 * ease(q / (d - c)), 540, 850):
            capa(cr, espacio, (14, 16, 90), (60, 40, 170), (180, 80, 200), 109, dx=10 * q); L = lerp(80, 860, k)
            for w, cc in ((120, INK), (96, (150, 80, 230)), (44, (255, 150, 220))): linea(cr, [(110, 640), (110 + L - 40, 640)], w, cc)
            [estrellita(cr, 130 + 90 * i, 640 + 16 * math.sin(i * 3 + lt * 4), 32, BEBES[i % 4], None, t, lt + i) for i in range(9) if 90 * i < L - 60]; veloz(cr, 110 + L, 640, 84, "chulo", t, (.7, 0), 0, .1, bebes=False, bufanda=False)
            [espiral(cr, x, 960, 205 * rebote((q - .35 - .3 * i) / .3), t, .5, giro=0) for i, x in enumerate((315, 765)) if q > .35 + .3 * i]
            [linea(cr, [(x, 760), (x, 1120)], 8, BLANCO, .7) for x in (100, 540, 980)]; dumi(cr, 540, 1700, .72, "susto", (0, -.9), t, traje="astro", casco=True, mi=(-250, -400), md=(250, -400), sombra_=False)
        rotulo(cr, "× 2", 540, 330, 150, "simulacro", -.03, (q - .8) / .25)

@e_
def diagonal(cr, t, lt, d):
    """dumi, en el tejado del planeta, con prismáticos: el agujero asoma por la esquina, de lado, y se le cambia la cara."""
    k = ease(lt / d); p = lt > d * .5
    with camara(cr, 1.05 + .07 * k, 540, 950):
        capa(cr, espacio, (20, 12, 100), (110, 40, 190), (255, 110, 160), 110, dx=-14 * lt); x, y = lerp(870, 640, k), lerp(540, 690, k); [linea(cr, [(x - 60 - 70 * i, y + 120 + 48 * i), (x - 92 - 70 * i, y + 142 + 48 * i)], 14, AMARILLO) for i in range(1, 6) if y + 142 + 48 * i < 1040]
        veloz(cr, x, y, 125, "picaro", t, (-.7, .7), math.atan2(48, -70), .6); tierra(cr, 380, 1780, 420, .2); dumi(cr, 330, 1390, 1.0, "normal" if not p else "panico", (.7, -.8), t, mi=(60, -500) if not p else (-190, -430), md=(150, -500) if not p else (200, -430), gi="agarra" if not p else "abierta", gd="agarra" if not p else "abierta", sombra_=False)
        if not p:
            with en(cr, 400, 885, 1.0, -.5): [(caja(cr, -30, q, 130, 52, 12), vol(cr, (70, 60, 110), 9), elipse(cr, 100, q + 26, 16, 30), vol(cr, (150, 230, 255), 6)) for q in (-54, 4)]
        else: gotas(cr, 330, 760, lt, 3, 1.2)
    rotulo(cr, "EN DIAGONAL", 540, 290, 104, "simulacro", .03, (lt - d * .6) / .3, maxw=820)

@e_
def nunca(cr, t, lt, d):
    """El universo es una cinta de goma que se estira: él corre sudando y la Tierra se aleja, con dumi diciéndole adiós."""
    k = ease(lt / d); s = lerp(.85, .4, k)
    with camara(cr, 1.04, 540, 950):
        capa(cr, espacio, (10, 40, 110), (50, 60, 200), (190, 90, 220), 111, dx=16 * lt); y0, y1 = lerp(860, 600, k), 2100; a = lambda u: (lerp(840, 20, u), lerp(y0, y1, u)); w = lambda u: lerp(60 * s + 20, 560, u)
        poli(cr, [(a(0)[0] - w(0), y0), (a(0)[0] + w(0), y0), (a(1)[0] + w(1), y1), (a(1)[0] - w(1), y1)]); vol(cr, (255, 110, 160), 12)
        for i in range(10): u = ((i + lt * 2.2) / 10 % 1) ** 1.5; x, y = a(u); linea(cr, [(x - w(u) * .94, y), (x + w(u) * .94, y)], 5 + 10 * u, (190, 50, 120))
        tierra(cr, 840, y0 - 100 * s, 200 * s, .2); dumi(cr, 840, y0 - 285 * s, .62 * s, "feliz", (-.4, .8), t, mi=(-150, -250), md=(190, -440 + 50 * math.sin(lt * 12)), sombra_=False)
        [flecha(cr, 690 - 60 * i, 1000 + 90 * i, 735 - 60 * i, 920 + 90 * i, 0, 30, k=ease((lt - .4 * i) / .3)) for i in range(2)]
        f = lt * 14; X, Y = 390, 1210 + 14 * abs(math.sin(f))
        for g in (0, math.pi): lx = X + 90 * math.sin(f + g); ly = 1440 - 60 * max(0, math.cos(f + g)); tubo(cr, [(X + (20 if g else -20), Y + 110), (X + 50 * math.sin(f + g) + 40, 1340), (lx, ly - 34)], 34, (60, 34, 100), 7); zapato(cr, lx, ly, .2 * max(0, math.cos(f + g)), ROJO)
        veloz(cr, X, Y, 150, "agotado" if lt > d * .3 else "enfado", t, (.8, -.6)); gotas(cr, X, Y - 130, lt, 4, 1.3)
    rotulo(cr, "NUNCA", 330, 320, 130, "simulacro", -.04, (lt - .5) / .3)

@e_
def sueltos(cr, t, lt, d):
    """dumi alumbra con la linterna: en lo oscuro se van abriendo ojos por todas partes."""
    c = d * .5; a = -1.1 + .5 * math.sin(lt * 2.2)
    with camara(cr, 1.04 + .08 * ease(lt / d), 540, 950):
        capa(cr, espacio, (34, 18, 110), (80, 34, 160), (170, 60, 170), 112, dx=-10 * lt); X, Y = 560, 1240
        poli(cr, [(X, Y), (X + 1300 * math.cos(a - .2), Y + 1300 * math.sin(a - .2)), (X + 1300 * math.cos(a + .2), Y + 1300 * math.sin(a + .2))]); col(cr, LUZ, .35); cr.fill()
        for i, (x, y, r) in enumerate(((230, 590, 100), (830, 620, 120), (520, 800, 84), (900, 940, 90), (150, 890, 74), (530, 520, 58), (930, 1220, 66))):
            z = lt - .22 * i
            if z > 0: veloz(cr, x + 10 * math.sin(lt * 2 + i), y + 12 * math.cos(lt * 1.7 + i), r * rebote(z / .3), ("picaro", "normal", "feliz", "chulo")[i % 4], t + i * .7, ((540 - x) / 540, .7), gafas=i % 3 == 0, bufanda=False)
        dumi(cr, 400, 1590, 1.0, "duda" if lt < c * .8 else "panico", (.3, -.9), t, traje="astro", casco=True, md=(150, -350), gd="agarra", mi=(-170, -420 if lt > c * .8 else -260), sombra_=False)
        with en(cr, X, Y, 1.0, a): caja(cr, -90, -24, 110, 48, 12); vol(cr, (255, 90, 90), 8); poli(cr, [(16, -28), (60, -46), (60, 46), (16, 28)]); vol(cr, (255, 200, 60), 8)
    rotulo(cr, "¿CUÁNTOS?", 540, 270, 110, "simulacro", .02, (lt - .5) / .3)

@e_
def final(cr, t, lt, d):
    """dumi rompe la multa y se acuesta; la ventana se llena de destellos. Corte: el radar de la calle, de noche, otra vez. Enlaza con el principio."""
    a, c = d * .27, d * .62
    if lt < a:
        with camara(cr, 1.05 + .06 * ease(lt / a), 540, 1050):
            capa(cr, dormitorio, 1290, True, (110, 70, 220)); k = ease((lt - .35) / .4); dumi(cr, 540, 1560, 1.25, "enfado" if lt < .4 else "feliz", (0, .4), t, mi=(-150 - 60 * k, -330), md=(150 + 60 * k, -330), gi="agarra", gd="agarra")
            for s in (-1, 1):
                cr.save(); cr.translate(540 + s * 80 * k, 1140 + 10 * k); cr.rotate(s * .25 * k); poli(cr, [(0, -260)] + [(12 * (1 if i % 2 else -1), -210 + 52 * i) for i in range(9)] + [(0, 260), (s * 260, 260), (s * 260, -260)]); cr.clip(); multa(cr, 0, 0, .6, 0, t); texto(cr, "3.434.400", 0, 0, 52, "simulacro", INK, borde=0, fondo=0); texto(cr, "km/h", 0, 70, 52, "simulacro", INK, borde=0, fondo=0); cr.restore()
    elif lt < c:
        q = lt - a; f = max(0, 1 - ((q * 1.6) % 1) * 3) if q > (c - a) * .5 else 0
        with camara(cr, 1.05 + .1 * ease(q / (c - a)), 500, 1000):
            capa(cr, dormitorio, 1290, True, (110, 70, 220), dx=-10 * q); halo(cr, 160, 840, 760, (255, 250, 220), .95 * f) if f else None
            caja(cr, 180, 1040, 60, 480, 16); vol(cr, (255, 170, 60), 10); caja(cr, 200, 1290, 900, 200, 24); vol(cr, (255, 170, 60), 11); caja(cr, 230, 1190, 260, 130, 50); vol(cr, BLANCO, 9)
            dumi(cr, 640, 1180 + 640 * 0 + 200, 1.0, "feliz" if q < (c - a) * .5 else "susto", (-.8, -.3), t, pi=(200, -20), pd=(260, 0), cad=(60, -100), incl=-.75, mi=(-60, -190), md=(110, -190), sombra_=False)
            b = 8 * math.sin(q * 3); suave(cr, [(520, 1270 - b), (680, 1220 - b), (900, 1240 + b), (1150, 1230), (1150, 1520), (480, 1520)]); vol(cr, (70, 200, 220), 11); [(elipse(cr, 620 + 110 * i, 1370 + 50 * (i % 2), 24, 24), plano(cr, BLANCO, 0, .7)) for i in range(5)]
    else:
        q = lt - c; f = max(0, 1 - ((q * 1.7) % 1) * 3)
        with camara(cr, 1.05 + .1 * ease(q / (d - c)), 640, 950, .01 * math.sin(q * 30)):
            capa(cr, calle_sim, 1010, "noche"); veloz(cr, 520, 930, 60 + 90 * ease(q / (d - c)), "picaro", t, (0, .5)); radar(cr, 850, 1580, 1.0, "panico", t, "¡¡¡!!!", f, (-.8, .1), .04 * math.sin(q * 34)); dumi(cr, 230, 1580, 1.1, "agotado" if q < .5 else "panico", (.7, -.3), t, mi=(-160, -300 if q < .5 else -430), md=(170, -300 if q < .5 else -440))
