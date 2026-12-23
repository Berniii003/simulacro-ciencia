"""GOLPE MAESTRO · Short G3: ¿Por qué una tienda de césped artificial movía toneladas de tierra? (Banco Central de Fortaleza, Brasil, 2005).
Estética clásica (GOLPE.md). Mismo guion, voz y cortes que `g_fortaleza.py`, que es la versión VIVO.
Hilo visual: el corte del terreno, con la tienda a un lado, el banco al otro y el túnel que crece por debajo."""
from golpe import *
from gl_bancorio import furgo, banco, bolson
NAME = "G3_fortaleza"; GIRO = "giro"; SALIDA = "G3_fortaleza_clasico"; AUDIO = "G3_fortaleza"
CLAVE = {k: "a" for k in "CESPED FORTALEZA BRASIL GORRAS TUNEL LUZ OCHENTA BANCO CENTRAL BILLETES EIFFEL ONCE EFECTIVO DINERO SUSCRIBETE ABUELOS PUERTA".split()} | {k: "r" for k in "TIERRA TONELADAS NADIE CUARENTA HORMIGON NO GRABABAN LUNES ESCONDES CONDENADOS SIN APARECER COMPRAS INVISIBLES".split()}
VERDE = (96, 140, 74); TOLDO = (58, 104, 66); TIERRA = (112, 84, 62); CIELO = (150, 186, 190); ACERA = (164, 148, 120); AMAR = (232, 186, 62); MORENO = (190, 136, 96); HORM = (150, 152, 154)
JEFE = dict(traje="liso", ropa=VERDE, sombrero="gorra", sc=TOLDO, bigote="puntas", pelo=(44, 32, 28), skin=SKIN2)
OBR = [dict(traje="peto", sombrero="casco", sc=AMAR, pelo=(70, 44, 32), skin=SKIN2), dict(traje="peto", sombrero="casco", sc=AMAR, pelo=(30, 24, 22), skin=MORENO, barba=True), dict(traje="peto", sombrero="casco", sc=AMAR, pelo=(120, 70, 40), bigote="morsa")]
VEC = [dict(traje="vestido", ropa=(170, 84, 104), pelo=(50, 34, 30), skin=MORENO), dict(traje="liso", ropa=GOLD, pelo=(150, 146, 140), bigote="morsa", skin=SKIN2)]
POLI = dict(traje="policia", sombrero="plato", pelo=(48, 34, 28), pant=(36, 52, 92), bigote="fino")
BANCA = dict(ropa=NAVY, pelo=(120, 114, 108), corbata=RED); PRESO = dict(traje="preso", sombrero=None)
CARGA = dict(hl=(-96, -500), hr=(96, -500)); ARRIBA = dict(hl=(-170, -470), hr=(170, -470))

def calle(cr, t, y=1180):
    bg(cr, CIELO); dots(cr, WHITE, .22, 300, y); nubes(cr, t)
    for i, (h, c) in enumerate(((330, BRICK), (420, SAND), (300, TEAL), (390, (176, 120, 96)), (340, OLIVE), (430, SAND))):
        x = -80 + i * 210; cr.rectangle(x, y - h, 212, h); ink(cr, light(c, .12), 7); poly(cr, [(x - 14, y - h), (x + 106, y - h - 70), (x + 226, y - h)]); ink(cr, dark(BRICK, .85), 7); [(cr.rectangle(x + 34 + 88 * a, y - h + 50, 54, 74), ink(cr, (84, 104, 116), 5)) for a in (0, 1)]
    cr.rectangle(-W, y, 3 * W, H); ink(cr, ACERA, 9); [line(cr, [(q * 190 - 200, y), (q * 340 - 700, 1920)], 5, dark(ACERA, .84)) for q in range(8)]
def palmera(cr, x, y, s=1.0, t=0.0):
    with at(cr, x, y, s):
        cr.move_to(-22, 0); cr.curve_to(-10, -200, 10, -330, 34, -470); cr.line_to(60, -466); cr.curve_to(44, -320, 26, -190, 26, 0); cr.close_path(); ink(cr, WOOD, 8)
        for i in range(6): a = -2.9 + i * .52 + .04 * math.sin(t * 2 + i); cr.move_to(46, -470); cr.curve_to(46 + 110 * math.cos(a), -500 + 120 * math.sin(a), 46 + 180 * math.cos(a), -470 + 90 * math.sin(a), 46 + 210 * math.cos(a), -400 + 50 * math.sin(a)); cr.curve_to(46 + 150 * math.cos(a), -440 + 60 * math.sin(a), 46 + 80 * math.cos(a), -450 + 60 * math.sin(a), 46, -470); cr.close_path(); ink(cr, (84, 118, 78), 7)
def tienda(cr, x, y, s=1.0, letrero="CÉSPED", ab=1.0):
    """Fachada de la tienda; (x,y) = centro de la base. ab = persiana subida."""
    with at(cr, x, y, s):
        cr.rectangle(-330, -640, 660, 640); ink(cr, (176, 188, 140), 10); cr.rectangle(-290, -350, 310, 230); ink(cr, (168, 196, 200), 9); [rollo(cr, *q) for q in ((-200, -160, .6), (-76, -160, .6), (-138, -212, .6))]; cr.rectangle(70, -370, 200, 370); ink(cr, (44, 34, 32), 9)
        if ab < .97: persiana(cr, 170, 0, 200, 370, ab)
        for i in range(8): q = -348 + i * 87; cr.move_to(q, -470); cr.line_to(q + 87, -470); cr.line_to(q + 87, -410); cr.arc(q + 43.5, -410, 43.5, 0, math.pi); cr.close_path(); ink(cr, TOLDO if i % 2 else WHITE, 7)
        cr.rectangle(-270, -612, 540, 118); ink(cr, TOLDO, 9); text(cr, letrero, 0, -553, 92, "Anton", GOLD, 6, maxw=490)
def galeria(cr, t, luz=True, off=0.0):
    """Dentro del túnel: tierra, puntales y suelo."""
    bg(cr, dark(TIERRA, .62)); rr(cr, -200, 300, 1500, 960, 60); ink(cr, TIERRA, 12); R = np.random.default_rng(4)
    for _ in range(46): x, y = R.uniform(-60, 1140), R.uniform(30, 1200); ell(cr, x, y, 18, 11); ink(cr, dark(TIERRA, .72), 4)
    for i in range(-1, 4): x = (i * 400 - 40 + off) % 1600 - 200; cr.rectangle(x, 300, 54, 940); ink(cr, WOOD, 9)
    cr.rectangle(-W, 290, 3 * W, 58); ink(cr, WOOD, 9); cr.rectangle(-W, 1210, 3 * W, H); ink(cr, dark(TIERRA, .8), 9)
def bombilla(cr, x, y, on=True, s=1.0, t=0.0):
    line(cr, [(x, y - 260 * s), (x, y - 50 * s)], 8)
    if on: ell(cr, x, y, 190 * s, 190 * s); col(cr, (255, 226, 130), .4 + .06 * math.sin(t * 9)); cr.fill()
    ell(cr, x, y, 44 * s, 50 * s); ink(cr, (255, 230, 140) if on else (92, 92, 98), 8); rr(cr, x - 22 * s, y - 74 * s, 44 * s, 34 * s, 6); ink(cr, GREY, 7)
def boveda(cr, y=1150):
    bg(cr, (84, 92, 100)); [(cr.rectangle(-30 + i * 130, 120 + j * 96, 122, 88), ink(cr, (150, 134, 96) if (i * 7 + j) % 5 else (166, 148, 106), 5), ell(cr, 66 + i * 130, 164 + j * 96, 7, 7), col(cr, INK), cr.fill()) for i in range(9) for j in range(int((y - 120) / 96) + 1)]; cr.rectangle(-W, y, 3 * W, H); ink(cr, HORM, 9); [line(cr, [(q * 190 - 200, y), (q * 340 - 700, 1920)], 5, dark(HORM, .82)) for q in range(8)]
def corte(cr, t, k=1.0, gente=0):
    """La tienda, el banco y el túnel por debajo. k = 0–1 lo que han cavado; devuelve la x del frente."""
    y = 640; bg(cr, CIELO); dots(cr, WHITE, .22, 200, y); nubes(cr, t, 150); cr.rectangle(-W, y, 3 * W, H); ink(cr, TIERRA, 10); R = np.random.default_rng(2)
    for _ in range(34): a, b = R.uniform(-30, 1110), R.uniform(700, 1800); ell(cr, a, b, 20, 12); ink(cr, dark(TIERRA, .74), 4)
    cr.rectangle(-W, y, 3 * W, 26); ink(cr, GREY, 6); tienda(cr, 215, y, .58); banco(cr, 800, y, .5); xf = lerp(260, 830, k)
    for w, c in ((174, INK), (154, (52, 40, 36))): line(cr, [(270, y + 14), (270, 1010), (330, 1070), (max(332, xf), 1070)], w, c) if k > .02 else None
    [line(cr, [(232, y + 60 + 52 * i), (308, y + 60 + 52 * i)], 9, WOOD) for i in range(6)]
    for i in range(int((xf - 330) / 96) + 1): cr.rectangle(334 + i * 96, 996, 16, 148); ink(cr, WOOD, 5); (ell(cr, 384 + i * 96, 1024, 11, 13), ink(cr, (255, 230, 140), 4)) if xf > 390 + i * 96 else None
    for i in range(gente): toon(cr, 400 + 140 * i + 20 * math.sin(t * 3 + i), 1140, .235, t=t + i, walk=t * 9 + i, look=(1, 0), expr="malo", **OBR[i])
    return xf

def f_tienda(cr, t, d):
    calle(cr, t); palmera(cr, 60, 1200, 1.2, t); tienda(cr, 560, 1210, 1.28)
    for i in range(3): f = (t * .32 + .25 + i / 3) % 1; x = lerp(740, 1200, f); s = lerp(.7, .95, f); saco(cr, x, 1230 + 50 * f - 505 * s, .85 * s, .05 * math.sin(t * 9 + i)); toon(cr, x, 1230 + 50 * f, s, t=t + i, walk=t * 10 + i * 2, expr="triste", look=(1, 0), sudor=True, **OBR[i], **CARGA)
    toon(cr, 250, 1290, 1.18, t=t, expr="feliz", look=(math.sin(t * 2), 0), hl=(-150, -330 - 40 * math.sin(t * 9)), hr=(120, -200), **JEFE); rollo(cr, 400, 1050, .8, .05 * math.sin(t * 4)); boom(cr, "¿¿??", 800, 300, 130, t - .35, BONE, GOLD)
def f_sacos(cr, t, d):
    rays(cr, (150, 104, 62), GOLD, t); base = [(j, i) for j in range(5) for i in range(5 - j)]; n = 4 + t / d * 14
    for k, (j, i) in enumerate(base[:int(n)]): saco(cr, 250 + (i + j / 2) * 146, 1270 - j * 132 - 260 * (1 - clamp((n - k) * 1.2)) * (k > 3), 1.0, .04 * (-1) ** (i + j))
    stamp(cr, "¿TIERRA?", 560, 400, 170, t - .3)
def f_mapa(cr, t, d):
    k = ease(t / 1.3); v = (lerp(-52, -41.5, k), lerp(-12, -5.4, k), lerp(13, 30, k)); mapa(cr, v, ("Brazil",)); x, y = proj(-38.54, -3.73, v); pin(cr, x, y, t - .45, 1.5, NAVY); plate(cr, "FORTALEZA", 540, 1070, 150, t - .45); plate(cr, "2005", 540, 300, 150, t - .95, GOLD, INK, .05)
def f_casa(cr, t, d):
    calle(cr, t); palmera(cr, 980, 1200, 1.25, t); tienda(cr, 590, 1210, 1.2, "SE ALQUILA", 0); toon(cr, 250, 1290, 1.15, t=t, expr="feliz", look=(1, -.2), hl=(-90, -150), hr=(160, -430 - 16 * math.sin(t * 14)), **JEFE)
    with at(cr, 250 + 184, 1290 - 530 - 18 * math.sin(t * 14), 1.1, .5 + .1 * math.sin(t * 9)): line(cr, [(0, 20), (0, 130)], 24); line(cr, [(0, 20), (0, 130)], 11, GOLD); line(cr, [(0, 122), (30, 122)], 20); line(cr, [(0, 122), (28, 122)], 9, GOLD); ell(cr, 0, -14, 34, 34); ink(cr, GOLD, 8); ell(cr, 0, -14, 14, 14); ink(cr, CIELO, 6)
    stamp(cr, "ALQUILADA", 620, 330, 150, t - .5)
def f_cartel(cr, t, d):
    bg(cr, (176, 188, 140)); [line(cr, [(-20, q), (1100, q)], 5, (150, 164, 118)) for q in range(180, 1300, 110)]; g = abs(math.sin(t * 7.5)); cr.rectangle(-W, 1210, 3 * W, H); ink(cr, ACERA, 9)
    with at(cr, 610, 560, 1, .06 * (1 - clamp(t / d * 1.4))): cr.rectangle(-390, -150, 780, 300); ink(cr, TOLDO, 14); cr.rectangle(-366, -126, 732, 252); col(cr, GOLD); cr.set_line_width(7); cr.stroke(); text(cr, "CÉSPED", 0, 0, 210, "Anton", GOLD, 10)
    toon(cr, 300, 1330, 1.25, t=t, expr="feliz", look=(.8, -.8), hl=(-120, -180), hr=(150, -440 - 40 * g), **JEFE)
    with at(cr, 500, 740 - 60 * g, 1.0, .5 - .7 * g): line(cr, [(0, 10), (0, 150)], 28); line(cr, [(0, 10), (0, 150)], 15, WOOD); rr(cr, -66, -40, 132, 60, 10); ink(cr, GREY, 8)
    boom(cr, "¡TOC!", 800, 960, 120, (t - .1) if t < .5 else t - .5, BONE, GOLD)
def f_furgo(cr, t, d):
    calle(cr, t); palmera(cr, 180, 1200, 1.3, t); x = lerp(-420, 560, ease(t / .6)); furgo(cr, x, 1270, 1.55, t, t < .6); plate(cr, "CÉSPED", x - 130, 990, 100, 1, TOLDO, GOLD, 0); rollo(cr, x - 120, 770, 1.3); rollo(cr, x - 60, 700, 1.1)
    [line(cr, [(x - 520 - 90 * i, 940 + 110 * i), (x - 700 - 90 * i, 940 + 110 * i)], 12, WHITE) for i in range(3)] if t < .7 else None
def gorra(cr, x, y, s, rot):
    with at(cr, x, y, s, rot): cr.translate(0, 90); hat(cr, "gorra", TOLDO)
def f_gorras(cr, t, d):
    rays(cr, TOLDO, light(TOLDO, .14), t); toon(cr, 230, 1290, 1.1, t=t, expr="feliz", look=(1, 0), hl=(-90, -150), hr=(170, -400), **JEFE)
    for x, V, q in ((580, VEC[0], .75), (880, VEC[1], 1.1)):
        ya = t > q; toon(cr, x, 1290, 1.02, t=t + x, expr="feliz" if ya else "normal", look=(-.7, -.3), hl=(-130, -430) if ya else (-90, -150), hr=(130, -430) if ya else (90, -150), **{**V, **(dict(sombrero="gorra", sc=TOLDO) if ya else {})})
        if q - .4 < t < q: k = (t - q + .4) / .4; gorra(cr, lerp(430, x, k), lerp(830, 800, k) - 240 * math.sin(k * 3.14), 1.0, k * 6.28)
    plate(cr, "SE CUENTA…", 540, 320, 130, t - .15, BONE)
def f_vecinos(cr, t, d):
    calle(cr, t); tienda(cr, 540, 1210, 1.0); x = lerp(160, 940, t / d); saco(cr, x, 1230 - 390, .66); toon(cr, x, 1230, .75, t=t, walk=t * 12, expr="malo", look=(1, 0), **OBR[0], **CARGA)
    for q, V, p in ((250, VEC[0], 0), (830, VEC[1], 1)): toon(cr, q, 1420, 1.2, t=t + p, expr="feliz", look=(0, 0), hl=(-150, -390 - 40 * math.sin(t * 12 + p)), hr=(100, -150), **V, sombrero="gorra", sc=TOLDO)
def f_corte(cr, t, d):
    k = ease(t / .9)
    with at(cr, lerp(-260, 0, k), lerp(-160, 0, k), lerp(1.75, 1, k)): corte(cr, t, .97, 3)
    plate(cr, "TÚNEL", 600, 860, 120, t - .8, GOLD)
def f_luz(cr, t, d): on = t > .12; galeria(cr, t); bombilla(cr, 560, 640, on, 1.5, t); toon(cr, 330, 1290, 1.2, t=t, expr="feliz" if on else "normal", look=(.6, -.7), hl=(-100, -150), hr=(150, -420), **OBR[0]); boom(cr, "¡CLIC!", 830, 420, 130, t - .15, BONE, GOLD)
def f_aire(cr, t, d):
    galeria(cr, t); rr(cr, 300, 420, 560, 200, 24); ink(cr, WHITE, 11); rr(cr, 340, 560, 480, 30, 10); ink(cr, (70, 78, 86), 6); ell(cr, 800, 470, 13, 13); ink(cr, (96, 170, 90), 5)
    for i in range(5): f = (t * 1.2 + i / 5) % 1; x = 380 + i * 100; line(cr, [(x + 14 * math.sin(f * 9 + q), 650 + 190 * f + q * 22) for q in range(5)], 11, (214, 232, 232))
    toon(cr, 580, 1290, 1.15, t=t, expr="feliz", look=(0, -.4), hl=(-170, -430), hr=(170, -330), **OBR[1]); line(cr, [(536, 800), (624, 800)], 9); [(rr(cr, 580 + q * 50 - 40 + 0, 782, 80, 50, 16), ink(cr, INK, 5), line(cr, [(580 + q * 50 - 20, 796), (580 + q * 50 - 4, 818)], 6, WHITE)) for q in (-1, 1)]
    with at(cr, 778, 890, 1.0, .06): poly(cr, [(-46, -80), (46, -80), (30, 50), (-30, 50)]); ink(cr, (226, 150, 62), 8); line(cr, [(12, -70), (50, -160)], 10, RED); ell(cr, -40, -84, 26, 26); ink(cr, AMAR, 6)
    boom(cr, "¡AAAH!", 250, 760, 100, t - .3, BONE, TEAL)
def f_monte(cr, t, d):
    calle(cr, t); h = 640 * ease(t / 1.1); cr.move_to(-40, 1270); cr.curve_to(200, 1240, 330, 1270 - h, 540, 1270 - h); cr.curve_to(750, 1270 - h, 880, 1240, 1120, 1270); cr.close_path(); ink(cr, TIERRA, 12); R = np.random.default_rng(2); [(ell(cr, 540 + (R.random() - .5) * 700 * (1 - u), 1240 - u * h * .8, 24, 15), ink(cr, dark(TIERRA, .74), 5)) for u in R.random(20) * .85]
    toon(cr, 540, 1290 - h, .72, t=t, expr="triste", look=(0, .3), sudor=True, hl=(-110, -150), hr=(120, -240), **OBR[0]); pala(cr, 640, 1180 - h, .9, .08 * math.sin(t * 6)); [saco(cr, x, 1290, .95, r) for x, r in ((130, -.06), (960, .06))]; stamp(cr, "30 TONELADAS", 540, 1080, 140, t - .35)
def f_cuenta(cr, t, d):
    room(cr, (112, 100, 122), WOOD, 1200); papel(cr, 650, 660, 720, 760, .02); text(cr, "NUESTRA CUENTA", 650, 345, 84, "Anton", INK, rot=.02)
    with at(cr, 650, 520, 1, .02): rr(cr, -290, -54, 580, 108, 50); ink(cr, TIERRA, 9); ell(cr, 252, 0, 34, 52); ink(cr, (52, 40, 36), 7); line(cr, [(-290, 88), (290, 88)], 8, RED); text(cr, "80 METROS", 0, 146, 84, "Anton", INK)
    text(cr, "+40", 640, 815, 200 * max(.01, back((t - .9) / .2)) if t > .9 else 1, "Anton", RED, rot=.02) ; text(cr, "TONELADAS", 636, 965, 100, "Anton", RED, rot=.02) if t > .9 else None
    ladron(cr, 210, 1290, 1.05, t=t, look=(1, -.4), hl=(-90, -150), hr=(180, -390 + 14 * math.sin(t * 7)))
def f_cavan(cr, t, d):
    galeria(cr, t, off=-60 * t); poly(cr, [(1000, 300), (930, 520), (1010, 760), (940, 1000), (1000, 1230), (1300, 1230), (1300, 300)]); ink(cr, dark(TIERRA, .7), 11)
    for i, x in enumerate((230, 640)): q = math.sin(t * 11 + i * 2); toon(cr, x, 1290 - 15 * i, 1.1, t=t, tilt=.08 - .06 * q, expr=("enfado", "triste")[i], sudor=True, look=(1, 0), hl=(60, -300 - 80 * q), hr=(170, -320 - 90 * q), **OBR[i]); pico(cr, x + 210, 930 - 15 * i - 100 * q, 1.1, .7 - .8 * q)
    for i in range(8): f = (t * 2.2 + i / 8) % 1; ell(cr, 950 - 300 * f, 860 - 240 * math.sin(f * 2.6) + 340 * f, 20, 14); ink(cr, TIERRA, 5)
    plate(cr, "3 MESES", 540, 250, 130, t - .1, GOLD)
def f_ochenta(cr, t, d):
    k = ease(t / (d * .85)); xf = corte(cr, t, lerp(.15, .97, k)); q = math.sin(t * 16); toon(cr, xf - 50, 1140, .235, t=t, expr="enfado", look=(1, 0), hl=(60, -300 - 80 * q), hr=(170, -320 - 90 * q), **OBR[0])
    line(cr, [(290, 1200), (xf, 1200)], 24); line(cr, [(290, 1200), (xf, 1200)], 11, GOLD); [line(cr, [(q, 1172), (q, 1228)], 14) for q in (290, xf)]; plate(cr, f"{int(8 + 72 * k)} METROS", 540, 860, 130, 1, GOLD)
def f_techo(cr, t, d):
    galeria(cr, t); [toon(cr, x, 1290, 1.12, t=t + i, flip=i == 1, expr="susto", look=(.3, -1), hl=(-90, -150), hr=(130, -470) if i else (100, -160), **OBR[i]) for i, x in enumerate((260, 820))]; [text(cr, "?", 540 + 190 * i, 540 + 60 * abs(i) + 16 * math.sin(t * 6 + i), 260 if i == 0 else 160, "Bangers", GOLD, 13, rot=.16 * i) for i in (-1, 0, 1)]
def f_banco(cr, t, d):
    boveda(cr, 860); monton(cr, 540, 860, 860, 360, 80, 5); cr.rectangle(-W, 850, 3 * W, 110); ink(cr, HORM, 11); cr.rectangle(-W, 960, 3 * W, H); ink(cr, TIERRA, 10); rr(cr, 230, 985, 620, 900, 70); ink(cr, (52, 40, 36), 12)
    for i, x in enumerate((390, 690)): toon(cr, x, 1450, .95, t=t + i, expr="feliz" if t > .4 else "susto", look=(.2 - .4 * i, -1), hl=(-150, -450 - 14 * math.sin(t * 16)), hr=(150, -450 - 14 * math.cos(t * 16)), **OBR[i])
    plate(cr, "BANCO CENTRAL", 540, 330, 150, t - .15, GOLD)
def f_viernes(cr, t, d):
    calle(cr, t); col(cr, (226, 140, 80), .3); cr.rectangle(-W, -H, 3 * W, H + 1180); cr.fill(); banco(cr, 660, 1180, 1.0); toon(cr, 330 - 60 * t, 1290, 1.1, True, t=t, walk=t * 9, expr="feliz", look=(1, 0), hl=(-90, -150), hr=(130, -400), **BANCA); bubble(cr, "¡HASTA EL\nLUNES!", 700, 420, 110, t - .25, (-250, 260))
def f_rompe(cr, t, d):
    boveda(cr, 1000); monton(cr, 130, 1080, 380, 330, 34, 6); monton(cr, 960, 1080, 380, 330, 34, 7); k = clamp((t - .1) / .2)
    for i in range(9): a = i * .698 + .2; line(cr, [(540 + 150 * math.cos(a), 1190 + 60 * math.sin(a)), (540 + 270 * k * math.cos(a + .1), 1190 + 110 * k * math.sin(a + .1)), (540 + 400 * k * math.cos(a), 1190 + 160 * k * math.sin(a))], 8)
    ell(cr, 540, 1190, 230 * k, 88 * k); ink(cr, (40, 32, 32), 11)
    if k > .2: cr.save(); cr.rectangle(-W, -H, 3 * W, H + 1190); ell(cr, 540, 1190, 224 * k, 84 * k); cr.clip(); toon(cr, 540, 1570 - 180 * back(k), 1.1, t=t, expr="feliz", look=(math.sin(t * 6), 0), **OBR[0], **ARRIBA); cr.restore(); cr.new_path()
    for i in range(9): a = -.3 - i * .32; r = 600 * ease(t / .6); poly(cr, [(540 + math.cos(a) * r + 34 * math.cos(q + i), 1080 + math.sin(a) * r + 480 * t * t + 26 * math.sin(q + i)) for q in (0, 1.3, 2.7, 4.4)]); ink(cr, HORM, 7)
    boom(cr, "¡CRAC!", 540, 330, 180, t - .12, RED, GOLD)
def f_camara(cr, t, d):
    boveda(cr); on = t < .75
    line(cr, [(520, -20), (520, 330)], 44); line(cr, [(520, -20), (520, 330)], 28, GREY)
    with at(cr, 520, 400, 1.5, .18 + .12 * math.sin(t * 3)): rr(cr, -190, -80, 330, 160, 18); ink(cr, BONE, 11); rr(cr, 130, -58, 80, 116, 10); ink(cr, (60, 64, 72), 9); ell(cr, 206, 0, 24, 46); ink(cr, (120, 156, 168), 7); ell(cr, -150, -44, 14, 14); ink(cr, RED if on and t % .4 < .2 else dark(RED, .4), 5)
    x = lerp(160, 900, t / d); fajo(cr, x, 1280 - 555, 1.9, .05 * math.sin(t * 9)); toon(cr, x, 1280, 1.0, t=t, walk=t * 10, expr="malo", look=(0, -1), **OBR[1], **CARGA)
def f_nograba(cr, t, d):
    room(cr, (92, 110, 118), (84, 82, 80), 1210, False); R = np.random.default_rng(int(t * 14))
    for i, (x, y) in enumerate(((300, 420), (780, 420), (300, 760), (780, 760))): rr(cr, x - 220, y - 155, 440, 310, 22); ink(cr, (60, 64, 72), 11); cr.save(); rr(cr, x - 190, y - 128, 380, 256, 12); ink(cr, (40, 46, 52), 7, True); cr.clip(); [(cr.rectangle(x - 190 + R.random() * 360, y - 128 + R.random() * 250, 20 + 90 * R.random(), 9), col(cr, BONE, .15 + .4 * R.random()), cr.fill()) for _ in range(26)]; cr.restore(); cr.new_path()
    toon(cr, 540, 1420, 1.15, t=t, expr="dormido", tilt=.12 * math.sin(t * 2.2), hl=(-110, -160), hr=(110, -160), **{**POLI, "sombrero": "gorra", "sc": NAVY}); [text(cr, "Z", 700 + 60 * i, 1000 - 70 * i - 20 * math.sin(t * 4 + i), 80 + 26 * i, "Bangers", WHITE, 8) for i in range(3)]; stamp(cr, "NO GRABA", 540, 590, 170, t - .1)
def f_pasan(cr, t, d):
    galeria(cr, t, off=60 * t); x = lerp(760, 620, t / d); line(cr, [(x - 160, 1150), (330, 1010)], 20); line(cr, [(x - 160, 1150), (330, 1010)], 9, SAND); monton(cr, x + 50, 1130, 460, 330, 46, 3); poly(cr, [(x - 210, 1070), (x + 310, 1070), (x + 270, 1230), (x - 170, 1230)]); ink(cr, NAVY, 11); [(ell(cr, x + q, 1246, 46, 46), ink(cr, INK, 6), ell(cr, x + q, 1246, 19, 19), ink(cr, GREY, 4)) for q in (-90, 190)]
    toon(cr, 230, 1290, 1.1, t=t, walk=t * 7, expr="triste", sudor=True, look=(1, 0), tilt=-.1, hl=(90, -250), hr=(110, -250), **OBR[2]); stamp(cr, "3,5 TONELADAS", 540, 420, 150, t - .35)
def f_torre(cr, t, d):
    bg(cr, CIELO); dots(cr, WHITE, .22, 300, 1180); nubes(cr, t); cr.rectangle(-W, 1200, 3 * W, H); ink(cr, OLIVE, 9); torre(cr, 330, 1210, 1.38); k = ease(t / 1.05); n = int(23 * k) + 1; R = np.random.default_rng(3); [fajo(cr, 770 + R.uniform(-8, 8), 1180 - i * 38, 1.25, R.uniform(-.05, .05), ((128, 164, 118), (146, 178, 134))[i % 2]) for i in range(n)]
    line(cr, [(330, 312), (900, 312)], 9, RED, [26, 18]) if t > 1.1 else None; plate(cr, "330 M", 560, 560, 130, t - 1.1, GOLD)
def f_finde(cr, t, d):
    room(cr, (128, 150, 146), WOOD, 1200); q = 0 if t < .6 else 1; papel(cr, 610, 660, 600, 680, .02); cr.rectangle(310, 320, 600, 170); ink(cr, RED, 9); text(cr, ("SÁBADO", "DOMINGO")[q], 610, 406, 130, "Anton", WHITE, rot=.02, maxw=540); text(cr, ("6", "7")[q], 604, 750, 380, "Anton", INK, rot=.02)
    if .6 < t < 1: f = (t - .6) / .4; papel(cr, 610 + 300 * f, 660 - 700 * f, 500, 560, f * 1.4, 4)
    toon(cr, 190, 1290, 1.02, t=t, expr="dormido", hl=(-90, -150), hr=(100, -160), **{**BANCA, "traje": "liso", "ropa": TEAL}); [text(cr, "Z", 300 + 40 * i, 760 - 70 * i, 70 + 20 * i, "Bangers", WHITE, 8) for i in range(2)]
def f_lunes(cr, t, d):
    boveda(cr); [billete(cr, x, y, .9, r, (128, 164, 118), "$") for x, y, r in ((130, 1250, .3), (960, 1240, -.4), (620, 1290, .2))]; ell(cr, 770, 1200, 210, 70); ink(cr, (40, 32, 32), 12); [line(cr, [(770 + 210 * math.cos(a), 1200 + 70 * math.sin(a)), (770 + 300 * math.cos(a + .1), 1200 + 104 * math.sin(a + .1))], 7) for a in (0, .8, 1.7, 2.6, 3.5, 4.4, 5.3)]
    toon(cr, 350, 1290, 1.3, t=t, expr="susto", sudor=True, look=(.9, .6), **BANCA, **ARRIBA); boom(cr, "¡VACÍO!", 560, 320, 170, t - .1, RED, GOLD)
def f_monton(cr, t, d): rays(cr, (62, 104, 82), (76, 122, 96), t); monton(cr, 540, 1300, 1150, 820, 130, 4, clamp(t / .3 + .3)); toon(cr, 540, 1190, 1.1, t=t, expr="susto", sudor=True, look=(math.sin(t * 6), 0), piernas=False, **JEFE, **ARRIBA)
def f_alfombra(cr, t, d):
    room(cr, (150, 110, 96), WOOD, 1150); q = 14 * math.sin(t * 13); frame(cr, 200, 440, 200, 240, GOLD, TEAL); frame(cr, 890, 440, 200, 240, GOLD, OLIVE); [billete(cr, x, y, .95, r, (128, 164, 118), "$") for x, y, r in ((70, 1230, .4), (1010, 1225, -.4), (180, 1265, .1), (890, 1265, -.2))]; toon(cr, 540, 1170, 1.0, t=t, expr="susto", sudor=True, look=(0, .7), piernas=False, hl=(-190, -170 + q), hr=(190, -170 - q), **JEFE)
    cr.move_to(60, 1270); cr.curve_to(120, 1060 + q, 300, 960 - q, 440, 1000 + q); cr.curve_to(560, 1040 - q, 640, 960 + q, 760, 1000 - q); cr.curve_to(900, 1040, 980, 1130, 1020, 1270); cr.close_path(); ink(cr, (132, 52, 64), 12); [line(cr, [(110 + i * 96, 1275), (110 + i * 96, 1310)], 11, GOLD) for i in range(10)]; [(poly(cr, [(280 + i * 180, 1130), (330 + i * 180, 1190), (280 + i * 180, 1250), (230 + i * 180, 1190)]), ink(cr, GOLD, 7)) for i in range(4)]; boom(cr, "¡BOING!", 545, 470, 120, t - .2, BONE, GOLD)
VEN = dict(ropa=(136, 60, 72), pelo=(40, 30, 28), bigote="fino", corbata=GOLD)
def conce(cr, t, y=1180):
    bg(cr, CIELO); nubes(cr, t, 170); cr.rectangle(60, 420, 960, y - 420); ink(cr, SAND, 11); cr.rectangle(110, 620, 860, y - 620); ink(cr, (168, 196, 200), 9); [line(cr, [(110 + i * 215, 620), (110 + i * 215, y)], 9) for i in range(1, 4)]; cr.rectangle(220, 450, 640, 140); ink(cr, RED, 10); text(cr, "COCHES", 540, 520, 118, "Anton", WHITE, 6); cr.rectangle(-W, y, 3 * W, H); ink(cr, HORM, 9)
    line(cr, [(-20, 250), (540, 350), (1100, 250)], 6); [(poly(cr, [(i * 100 - 24, 262 + 62 * math.sin(i / 10 * 3.14)), (i * 100 + 40, 262 + 62 * math.sin((i + .6) / 10 * 3.14)), (i * 100 + 8, 340 + 62 * math.sin(i / 10 * 3.14))]), ink(cr, (RED, GOLD, TEAL, NAVY)[i % 4], 6)) for i in range(11)]
def f_conce(cr, t, d): conce(cr, t); auto(cr, 560, 1200, 1.35, RED); toon(cr, 200, 1290, 1.1, t=t, expr="malo", look=(1, 0), hl=(-90, -150), hr=(170, -330), **JEFE); toon(cr, 890, 1290, 1.1, True, t=t, expr="feliz", look=(1, 0), hl=(-100, -150), hr=(150, -280), **VEN)
def f_once(cr, t, d):
    rays(cr, NAVY, light(NAVY, .14), t); n = min(11, int(t / .055) + 1); cs = (RED, GOLD, TEAL, OLIVE, BRICK, (110, 80, 130), SAND, (96, 140, 74), WHITE, GREY, (74, 104, 150))
    for i in range(n): f, c = divmod(i, 3); auto(cr, 190 + c * 350 + (175 if f == 3 else 0), 720 + f * 170, .68 * back((t - i * .055) / .2), cs[i])
    plate(cr, f"×{n}", 540, 360, 230, 1, GOLD)
def f_paga(cr, t, d):
    room(cr, (104, 124, 140), WOOD, 1200); toon(cr, 780, 1240, 1.15, True, t=t, expr="susto" if t > .3 else "feliz", look=(.6, .5), hl=(-150, -400), hr=(150, -400), **VEN); toon(cr, 260, 1240, 1.15, t=t, expr="malo", look=(1, 0), hl=(-90, -150), hr=(170, -330), **JEFE); table(cr, 540, 1040, 900, 260); monton(cr, 540, 1040 - 420 * (1 - ease(t / .25)), 460, 270, 36, 8); stamp(cr, "EN EFECTIVO", 540, 420, 160, t - .3)
def carretera(cr, t, off=0.0):
    bg(cr, CIELO); nubes(cr, t); [(ell(cr, q, 1130, 330, 200), ink(cr, OLIVE, 8)) for q in (60, 620, 1120)]; cr.rectangle(-W, 1110, 3 * W, H); ink(cr, (84, 88, 96), 9); [(cr.rectangle((i * 300 - off) % 1800 - 300, 1330, 170, 16), col(cr, WHITE, .75), cr.fill()) for i in range(6)]
def camion(cr, x, y, s=1.0):
    """Camión portacoches de dos pisos, mira a la derecha."""
    with at(cr, x, y, s):
        [auto(cr, -430 + i * 300, -390, .6, (RED, GOLD, TEAL)[i]) for i in range(3)]; [auto(cr, -430 + i * 300, -112, .6, (OLIVE, WHITE, BRICK)[i]) for i in range(3)]; [(cr.rectangle(-620, q, 940, 30), ink(cr, NAVY, 8)) for q in (-388, -112)]; [(cr.rectangle(q, -388, 22, 290), ink(cr, NAVY, 7)) for q in (-620, 298)]
        cr.move_to(340, -60); cr.line_to(340, -390); cr.line_to(500, -396); cr.curve_to(600, -390, 620, -200, 630, -60); cr.close_path(); ink(cr, RED, 11); poly(cr, [(470, -356), (540, -352), (588, -220), (470, -220)]); ink(cr, (168, 196, 200), 7); ell(cr, 610, -110, 14, 18); ink(cr, GOLD, 5)
        for q in (-510, -390, 160, 480): ell(cr, q, -44, 52, 52); ink(cr, INK, 7); ell(cr, q, -44, 22, 22); ink(cr, GREY, 5)
def f_camion(cr, t, d):
    k = ease(t / .8); carretera(cr, t, 900 * k); camion(cr, lerp(-560, 120, k), 1270, .86); toon(cr, 820, 1300, 1.05, True, t=t, expr="enfado", boca="habla", look=(1, 0), hl=(-150, -470), hr=(130, -330), **POLI); line(cr, [(978, 840), (978, 700)], 22); line(cr, [(978, 840), (978, 700)], 11, WOOD)
    ell(cr, 968, 640, 86, 86); ink(cr, RED, 10); ell(cr, 968, 640, 70, 70); col(cr, WHITE); cr.set_line_width(6); cr.stroke(); text(cr, "ALTO", 968, 640, 64, "Anton", WHITE); boom(cr, "¡ÑIIIC!", 420, 470, 140, t - .75, BONE, RED)
def f_relleno(cr, t, d):
    carretera(cr, t); k = t > .3; q = max(0, t - .3); auto(cr, 480, 1270, 1.75, RED, 0, False, k); R = np.random.default_rng(5)
    if k: monton(cr, 200, 1060, 260, 200, 22, 3); [billete(cr, 220 + math.cos(a) * v * q, 960 + math.sin(a) * v * q + 560 * q * q, .85, r + q * 5, (128, 164, 118), "$") for a, v, r in ((-1.57 + R.uniform(-1.0, 1.1), R.uniform(450, 1050), R.uniform(-1, 1)) for _ in range(22))]
    toon(cr, 900, 1300, 1.12, True, t=t, expr="susto" if k else "normal", look=(1, 0), hl=(-150, -460) if k else (-90, -150), hr=(150, -460) if k else (130, -260), **POLI); boom(cr, "¡SORPRESA!", 560, 380, 140, t - .35, RED, GOLD)
def f_condena(cr, t, d):
    room(cr, (110, 112, 116), (84, 82, 80), 1200, False); [line(cr, [(0, q), (1080, q)], 5, (88, 90, 96)) for q in range(200, 1200, 125)]
    for i in range(5): toon(cr, 100 + i * 220, 1200, .85, t=t + i, expr=("triste", "enfado", "triste", "susto", "enfado")[i], look=(.4 * math.sin(t * 2 + i), 0), **{**OBR[i % 3], **PRESO})
    toon(cr, 540, 1300, 1.12, t=t, expr="triste", look=(0, .4), hl=(-130, -330), hr=(130, -330), **{**JEFE, **PRESO}); rejas(cr, 0, 1080, 0, 1920, 7); plate(cr, str(int(119 * ease(t / .85))), 540, 330, 190, 1, GOLD); stamp(cr, "CONDENADOS", 540, 540, 140, t - .9)
def f_tres(cr, t, d):
    rays(cr, TEAL, light(TEAL, .14), t)
    for i in range(3):
        v = max(0, t - .55 - .15 * i) if i < 2 else 0; x, y = 230 + 310 * i + (-1 + 2 * i) * 90 * v, 640 - 420 * v * v - 22 * abs(math.sin(t * 5 + i))
        if i < 2: a = .5 * math.sin(t * 26); [(poly(cr, [(x + q * 110, y - 20), (x + q * 200, y - 100 - 80 * a), (x + q * 250, y - 40 - 90 * a), (x + q * 210, y + 10 - 30 * a), (x + q * 110, y + 30)]), ink(cr, WHITE, 8)) for q in (-1, 1)]
        with at(cr, x, y, 1.0, .06 * math.sin(t * 6 + i)):
            cr.rectangle(-130, -84, 260, 168); ink(cr, (128, 164, 118), 10); cr.rectangle(-112, -66, 224, 132); col(cr, (88, 116, 84)); cr.set_line_width(5); cr.stroke(); [(ell(cr, q * 36, -14, 24, 28), ink(cr, WHITE, 6), ell(cr, q * 36 + 6, -12, 8, 10), col(cr, INK), cr.fill()) for q in (-1, 1)]
            (cr.arc(0, 26, 24, .1, 3.04), cr.close_path(), ink(cr, (120, 36, 36), 6)) if i < 2 else (cr.arc(0, 52, 22, 3.5, 5.9), col(cr, INK), cr.set_line_width(8), cr.stroke())
    toon(cr, 540, 1290, .95, t=t, expr="susto", look=(-.3, -1), **POLI, **ARRIBA); stamp(cr, "SIN APARECER", 540, 330, 140, t - .75)
def f_invis(cr, t, d):
    corte(cr, t, .97, 3)
    for q in (-1, 1): x = 520 + q * 70 + 30 * math.sin(t * 2); toon(cr, x, 660, .5, q < 0, t=t, walk=t * 6, expr="normal", look=(1, .2), hl=(-90, -150), hr=(140, -300), **POLI); lupa(cr, x + q * 95, 510, .3)
    plate(cr, "AQUÍ ABAJO", 560, 880, 100, t - .5, GOLD); [text(cr, "?", 460 + 130 * i, 300, 130, "Bangers", RED, 10, rot=.2 * math.sin(t * 6 + i)) for i in (0, 1)]
def f_compras(cr, t, d):
    k = t > .7; conce(cr, t); auto(cr, 900, 1190, .95, GOLD); toon(cr, 430, 1290, 1.2, t=t, expr="susto" if k else "feliz", look=(.9 if k else 0, 0), hl=(-160, -230), hr=(160, -230), **JEFE)
    for x in (238, 622): rr(cr, x - 85, 1050, 170, 200, 8); ink(cr, (170, 84, 104), 9); cr.new_sub_path(); cr.arc(x, 1050, 40, 3.14, 6.28); col(cr, INK); cr.set_line_width(9); cr.stroke(); [billete(cr, x + q, 1036, .6, r, (128, 164, 118), "$") for q, r in ((-30, -.9), (34, 1.0))]; text(cr, "OFERTA", x, 1150, 50, "Anton", WHITE)
    if k: toon(cr, lerp(1300, 880, ease((t - .7) / .22)), 1300, 1.2, True, t=t, expr="malo", look=(1, 0), hl=(-90, -150), hr=(200, -330), **POLI); boom(cr, "¡PILLADO!", 540, 330, 150, t - .72, RED, GOLD)
def f_abuelos(cr, t, d):
    rays(cr, (92, 52, 104), (112, 66, 124), t); v = 5 * math.sin(t * 60)
    for i, (x, k) in enumerate(((210, dict(ropa=(150, 116, 74), sombrero="boina", sc=WOOD, bigote="morsa")), (870, dict(ropa=OLIVE, bigote="fino")), (540, dict(ropa=(136, 60, 72), bigote="morsa")))): toon(cr, x, 1250 + 50 * (i == 2), 1.05 + .13 * (i == 2), t=t + i, pelo=(206, 204, 198), expr=("malo", "feliz", "malo")[i], look=(0, 0), hl=(-40, -190) if i == 2 else (-110, -330), hr=(80, -200) if i == 2 else (110, -330), **k)
    taladro(cr, 620 + v, 1060, 1.05, 0, t)
    plate(cr, "¡SUSCRÍBETE!", 540, 330, 150, t - .1, GOLD)
def f_calle2(cr, t, d):
    i = sum(t > q for q in (.45, .9, 1.3)); calle(cr, t); palmera(cr, 70, 1200, 1.2, t); tienda(cr, 600, 1210, 1.24, ("PAN", "FLORES", "ZAPATOS", "CÉSPED")[i], clamp(t / d)); ladron(cr, 230, 1290, 1.05, t=t, look=(1, -.2), hl=(-90, -150), hr=(130, -400)); text(cr, "?", 420, 720, 220, "Bangers", GOLD, 12, rot=.12 * math.sin(t * 7))

from g_fortaleza import PLANOS as _P          # mismos cortes y sonidos que la versión anterior: la mezcla y los doblajes siguen valiendo
PLANOS = {k: [(q, globals()[f.__name__], *s) for q, f, *s in v] for k, v in _P.items()}
