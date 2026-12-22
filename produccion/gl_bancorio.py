"""GOLPE MAESTRO · Largo L1: el robo del Banco Río (Acassuso, Argentina, 13 de enero de 2006).
Hilo visual propio: el corte transversal del edificio (`corte`): arriba el teatro, abajo el robo."""
from golpe import *
NAME = "L1_bancorio"; GIRO = "e8"; CLAVE = {}
CAPITULOS = {"f1": "Un banco sin ladrones", "a1": "La idea", "b1": "La hucha del sótano", "c1": "La banda", "d1": "El teatro", "e1": "Mientras tanto, abajo", "g1": "La fuga", "h1": "La parte sin gracia", "i1": "El error", "j1": "¿Y el dinero?"}
MUSICA = {"f1": "tension", "f7": "misterio", "b1": "misterio", "b3": "triste", "b6": "misterio", "d1": "tension", "d8": "misterio", "d9": "triste", "d11": "tension", "e2": "fuga", "e6": "misterio", "e8": "fuga", "g7": "tension", "g9": "misterio", "h1": "triste", "i1": "misterio", "i7": "silencio", "j1": "triste", "j3": "misterio"}
VERDE = (128, 164, 118); CIELO = (150, 186, 190); TARDE = (226, 158, 104); ASF = (84, 88, 96); TIERRA = (112, 84, 62); AGUA = (74, 124, 140); NOCHE = (34, 40, 62); CREMA = (222, 206, 172); METAL = (112, 124, 134)
ARA = dict(traje="liso", ropa=(196, 90, 58), pelo=(44, 32, 28), barba=True)
ING = dict(traje="peto", pelo=(120, 78, 44), sombrero="gorra", sc=NAVY)
BETO = dict(ropa=OLIVE, pelo=(150, 146, 140), bigote="morsa", corbata=GOLD)
CHO = dict(traje="liso", ropa=(86, 110, 150), pelo=(30, 26, 24), sombrero="boina", sc=INK, bigote="fino")
VIT = dict(ropa=(136, 140, 150), pelo=(70, 62, 58), corbata=RED)
POLI = dict(traje="policia", sombrero="plato", pelo=(48, 34, 28), pant=(36, 52, 92))
HALC = dict(traje="liso", ropa=(44, 48, 56), sombrero="casco", sc=(44, 48, 56), pelo=(40, 30, 26), pant=(34, 36, 42))
SILEO = dict(ropa=NAVY, pelo=(84, 58, 40), barba=True, corbata=GOLD)
ELLA = dict(traje="vestido", ropa=(150, 60, 92), pelo=(94, 52, 34))
GENTE = [dict(ropa=BRICK, pelo=(90, 60, 40)), dict(traje="vestido", ropa=TEAL, pelo=(50, 36, 30)), dict(traje="liso", ropa=GOLD, pelo=(150, 146, 140), bigote="morsa"), dict(ropa=(110, 80, 130), pelo=(40, 30, 28)), dict(traje="vestido", ropa=RED, pelo=(176, 130, 66)), dict(traje="liso", ropa=OLIVE, pelo=(70, 46, 34), barba=True)]
ARRIBA = dict(hl=(-170, -470), hr=(170, -470))

# ---------- piezas ----------
def banco(cr, x, y, s=1.0, noche=False):
    """Fachada de la sucursal: 900×560, (x,y) = centro de la base."""
    with at(cr, x, y, s):
        cr.rectangle(-450, -500, 900, 500); ink(cr, CREMA, 10); cr.rectangle(-480, -540, 960, 54); ink(cr, light(CREMA, .3), 9)
        cr.rectangle(-300, -470, 600, 96); ink(cr, RED, 9); text(cr, "BANCO", 0, -422, 78, "Anton", WHITE)
        for q in (-420, -250, 190, 360): cr.rectangle(q - 10 + 0, -350, 90, 230); ink(cr, (250, 214, 120) if noche else (120, 156, 168), 8); line(cr, [(q + 35, -350), (q + 35, -120)], 6); line(cr, [(q - 10, -240), (q + 80, -240)], 6)
        rr(cr, -110, -330, 220, 330, 10); ink(cr, (86, 104, 116), 10); line(cr, [(0, -330), (0, 0)], 8); [(ell(cr, q, -150, 9, 9), ink(cr, GOLD, 4)) for q in (-24, 24)]
        cr.rectangle(-150, -4, 300, 22); ink(cr, GREY, 7)
def patrulla(cr, x, y, s=1.0, t=0, flip=False):
    with at(cr, x, y, sx=-s if flip else s, sy=s):
        k = int(t * 5 + x) % 2
        for i, (q, c) in enumerate(((-28, RED), (28, (70, 130, 240)))):
            if k == i: ell(cr, q, -196, 95, 70); col(cr, c, .35); cr.fill()
            rr(cr, q - 28, -208, 56, 28, 8); ink(cr, light(c, .3) if k == i else dark(c, .6), 6)
        poly(cr, [(-118, -108), (-80, -182), (88, -182), (130, -108)]); ink(cr, WHITE, 8); cr.rectangle(-72, -168, 72, 56); ink(cr, (150, 190, 200), 6); cr.rectangle(12, -168, 76, 56); ink(cr, (150, 190, 200), 6)
        rr(cr, -210, -112, 420, 84, 22); ink(cr, NAVY, 8); cr.rectangle(-206, -84, 412, 18); col(cr, WHITE); cr.fill(); ell(cr, 200, -80, 12, 14); ink(cr, GOLD, 5)
        for q in (-125, 125): ell(cr, q, -28, 42, 42); ink(cr, INK, 6); ell(cr, q, -28, 18, 18); ink(cr, GREY, 4)
def furgo(cr, x, y, s=1.0, t=0, anda=False):
    with at(cr, x, y + (3 * math.sin(t * 34) if anda else 0), s):
        rr(cr, -290, -300, 430, 250, 20); ink(cr, WHITE, 10); poly(cr, [(140, -260), (230, -250), (290, -150), (300, -50), (140, -50)]); ink(cr, WHITE, 10); poly(cr, [(160, -236), (222, -230), (262, -156), (160, -156)]); ink(cr, (150, 190, 200), 7)
        line(cr, [(-80, -296), (-80, -54)], 6); cr.rectangle(-280, -110, 570, 16); col(cr, GREY); cr.fill(); ell(cr, 290, -100, 13, 18); ink(cr, GOLD, 5)
        for q in (-190, 200): ell(cr, q, -44, 54, 54); ink(cr, INK, 7); ell(cr, q, -44, 24, 24); ink(cr, GREY, 5)
def bolson(cr, x, y, s=1.0, rot=0.0, c=(70, 78, 66), lleno=True):
    """Bolsa de deporte con billetes asomando; (x,y) = base."""
    with at(cr, x, y, s, rot):
        [billete(cr, q, -120 - 8 * (i % 2), .8, r, VERDE, "$") for i, (q, r) in enumerate(((-60, -.4), (0, .1), (60, .5))) if lleno]
        rr(cr, -140, -112, 280, 114, 40); ink(cr, c, 9); line(cr, [(-60, -108), (-50, -170), (50, -170), (60, -108)], 12, dark(c, .6)); line(cr, [(-120, -86), (120, -86)], 6, GOLD)
def gomon(cr, x, y, s=1.0, t=0, carga=2, gente=()):
    with at(cr, x, y + 7 * math.sin(t * 3.2), s, .025 * math.sin(t * 2.6)):
        for i, (q, k) in enumerate(gente): toon(cr, q, 60, .62, t=t + i, piernas=False, **k)
        [bolson(cr, -40 + 120 * (i - (carga - 1) / 2), 0, .7, .1 * (-1) ** i) for i in range(carga)]
        cr.move_to(-330, -40); cr.curve_to(-350, 60, -260, 66, -200, 66); cr.line_to(230, 66); cr.curve_to(330, 66, 380, 10, 400, -70); cr.curve_to(330, -70, 310, -14, 230, -14); cr.line_to(-250, -14); cr.curve_to(-280, -14, -290, -40, -330, -40); cr.close_path(); ink(cr, (72, 78, 86), 10)
        line(cr, [(-270, 24), (250, 24)], 9, GOLD)
def radio(cr, x, y, s=1.0, rot=0.0, on=True, t=0):
    with at(cr, x, y, s, rot):
        cr.rectangle(28, -150, 18, 70); ink(cr, INK, 6); rr(cr, -56, -90, 112, 200, 16); ink(cr, (52, 56, 64), 9); cr.rectangle(-36, -70, 72, 46); ink(cr, (150, 200, 140) if on else (70, 74, 70), 6); [(ell(cr, -24 + 24 * (i % 3), 10 + 26 * (i // 3), 7, 7), col(cr, GREY), cr.fill()) for i in range(9)]
        if on: [(cr.new_sub_path(), cr.arc(38, -150, 34 + 26 * i, -1.2, .3), col(cr, GOLD, .5 + .5 * math.sin(t * 9 - i)), cr.set_line_width(9), cr.stroke()) for i in range(3)]
def pizza(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot):
        rr(cr, -170, -170, 340, 340, 14); ink(cr, (214, 186, 140), 10); ell(cr, 0, 0, 142, 142); ink(cr, (206, 142, 74), 9); ell(cr, 0, 0, 118, 118); ink(cr, (246, 214, 120), 5)
        [(ell(cr, 72 * math.cos(i * 1.26), 72 * math.sin(i * 1.26), 24, 20), ink(cr, WHITE, 4)) for i in range(5)]; [line(cr, [(0, 0), (140 * math.cos(i * .785), 140 * math.sin(i * .785))], 4, (170, 110, 60)) for i in range(8)]; [(ell(cr, 40 * math.cos(i * 2.1 + .5), 40 * math.sin(i * 2.1 + .5), 11, 7), ink(cr, OLIVE, 3)) for i in range(3)]
def pistola(cr, x, y, s=1.0, rot=0.0, c=(60, 64, 72), tapon=False):
    with at(cr, x, y, s, rot):
        poly(cr, [(-60, -10), (-100, 120), (-40, 130), (-10, 30), (10, 10)]); ink(cr, dark(c, .75), 9); rr(cr, -110, -60, 270, 72, 10); ink(cr, c, 9); cr.new_sub_path(); cr.arc(14, 26, 28, 0, 3.14); col(cr, INK); cr.set_line_width(9); cr.stroke(); line(cr, [(-90, -30), (40, -30)], 5, light(c, .3))
        if tapon: cr.rectangle(156, -52, 26, 56); ink(cr, (236, 120, 40), 7)
def muro_cajas(cr, x0, y0, nx, ny, n=0, w=120, h=78, seed=3):
    """Pared de cajas de seguridad; las n primeras (en orden revuelto) están abiertas."""
    ab = set(np.random.default_rng(seed).permutation(nx * ny)[:int(n)])
    for i in range(nx * ny):
        x, y = x0 + (i % nx) * w, y0 + (i // nx) * h
        cr.rectangle(x, y, w, h); ink(cr, (30, 32, 38) if i in ab else ((150, 134, 96) if (i * 7) % 5 else (166, 148, 106)), 5)
        if i in ab: poly(cr, [(x, y), (x - 26, y + 12), (x - 26, y + h + 8), (x, y + h)]); ink(cr, (176, 158, 116), 4)
        else: ell(cr, x + w * .72, y + h / 2, 7, 7); col(cr, INK); cr.fill(); cr.rectangle(x + 14, y + 14, 36, 16); col(cr, INK, .35); cr.fill()
def boveda(cr, n=0, y=880): bg(cr, (74, 80, 88)); muro_cajas(cr, 0, 100, 16, 10, n); cr.rectangle(-W, y, 3 * W, H); ink(cr, (96, 98, 102), 9); [line(cr, [(q * 240, y), (q * 340 - 400, 1200)], 5, (78, 80, 86)) for q in range(9)]
def tubo(cr, t, nivel=.3, v=1.0, luz=True):
    """Dentro del desagüe, mirando al fondo. nivel = altura del agua."""
    bg(cr, (44, 46, 50)); cx, cy = 960, 480
    for i in range(9, -1, -1): q = ((i + (1 - (t * v) % 1)) / 10) ** 2; r = 90 + 1150 * q; ell(cr, cx, cy, r * 1.15, r); ink(cr, tuple(int(a * (.35 + .75 * q)) for a in (124, 116, 104)), 7)
    ell(cr, cx, cy, 90, 78); col(cr, INK); cr.fill(); y = lerp(1180, 640, nivel)
    if nivel < .1:                             # casi seco: solera de cemento y un hilo de agua
        poly(cr, [(-300, 1200), (cx - 80, cy + 72), (cx + 80, cy + 72), (2220, 1200)]); ink(cr, (92, 88, 82), 9); poly(cr, [(760, 1200), (cx - 10, cy + 74), (cx + 10, cy + 74), (1180, 1200)]); ink(cr, AGUA, 7); return
    poly(cr, [(-100, 1200), (-100, y + 150), (cx - 190, cy + 62 + (1 - nivel) * 20), (cx + 190, cy + 62 + (1 - nivel) * 20), (2020, y + 150), (2020, 1200)]); ink(cr, AGUA, 9)
    for i in range(12): q = ((i / 12 + t * .12 * v) % 1) ** 2; yy = cy + 80 + q * 640; ww = 60 + 380 * q; x = cx + math.sin(i * 2.4) * (120 + 760 * q); line(cr, [(x - ww / 2, yy), (x + ww / 2, yy)], 3 + 8 * q, light(AGUA, .35))
def calle(cr, t, cielo=CIELO, y=850, casas=True, seed=2):
    bg(cr, cielo); R = np.random.default_rng(seed)
    if casas:
        x = -60
        while x < W + 60: w, h = 170 + 120 * R.random(), 260 + 240 * R.random(); cr.rectangle(x, y - h, w, h); ink(cr, mixc(cielo, (90, 92, 104), .35 + .2 * R.random()), 6); [(cr.rectangle(x + 24 + 60 * i, y - h + 36 + 70 * j, 28, 38), col(cr, INK, .22), cr.fill()) for i in range(int((w - 30) / 60)) for j in range(int((h - 60) / 70))]; x += w
    cr.rectangle(-W, y, 3 * W, H); ink(cr, ASF, 9); cr.rectangle(-W, y, 3 * W, 34); ink(cr, GREY, 6); [(cr.rectangle(-80 + 300 * i, y + 130, 160, 14), col(cr, WHITE, .7), cr.fill()) for i in range(8)]
def mixc(a, b, k): return tuple(int(p + (q - p) * k) for p, q in zip(a, b))
def tv(cr, x, y, w, h, t, rot="EN VIVO"):
    """Marco de televisor alrededor de (x,y,w,h) ya dibujado."""
    cr.save(); cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.rectangle(-W, -H, 3 * W, 3 * H); rr(cr, x, y, w, h, 40); col(cr, (96, 66, 48)); cr.fill(); cr.restore(); rr(cr, x, y, w, h, 40); col(cr, INK); cr.set_line_width(26); cr.stroke()
    [line(cr, [(x + w + 70, y + 160 + 60 * i), (x + w + 150, y + 160 + 60 * i)], 12) for i in range(6)]; ell(cr, x + w + 110, y + 70, 40, 40); ink(cr, GOLD, 8); cr.rectangle(x + 50, y + 50, 250, 74); ink(cr, RED, 7); text(cr, rot, x + 175, y + 87, 50, "Anton", WHITE, a=.4 + .6 * (t % 1 < .6))
def dinero(cr, x, y, n, ancho=500, t=9.0, seed=5):
    R = np.random.default_rng(seed)
    for i in range(n):
        k = clamp((t - i * .012) / .25); q = R.random(3)
        if k > 0: billete(cr, x + (q[0] - .5) * ancho * (1 - .75 * i / n), lerp(-200, y - i * 5.2, k), 1.0, (q[1] - .5) * 1.1, VERDE, "$")
def corte(cr, t, tun=1.0, agua=1.0, dique=True, arriba=True, abajo=True, barca=None, poli=True, cielo=CIELO, foco=None, puerta=True):
    """Corte transversal: calle, sucursal (dos plantas), sótano con cajas, túnel y desagüe."""
    bg(cr, cielo); [(ell(cr, (x + t * 14) % 2300 - 200, y, 130, 36), col(cr, WHITE, .7), cr.fill()) for x, y in ((200, 90), (900, 60), (1700, 110))]
    cr.rectangle(-W, 400, 3 * W, H); ink(cr, TIERRA, 9); R = np.random.default_rng(1); [(ell(cr, R.random() * 1920, 470 + R.random() * 600, 9 + 14 * R.random(), 7 + 8 * R.random()), col(cr, dark(TIERRA, .8)), cr.fill()) for _ in range(70)]; cr.rectangle(-W, 400, 3 * W, 26); ink(cr, ASF, 7)
    # edificio y sótano
    cr.rectangle(640, 70, 640, 330); ink(cr, CREMA, 10); cr.rectangle(620, 46, 680, 34); ink(cr, RED, 8); text(cr, "BANCO", 960, 64, 34, "Anton", WHITE); cr.rectangle(660, 90, 600, 140); ink(cr, (198, 176, 138), 6); cr.rectangle(660, 244, 600, 150); ink(cr, (184, 196, 190), 6)
    cr.rectangle(640, 426, 640, 230); ink(cr, (92, 98, 106), 11); muro_cajas(cr, 860, 446, 8, 5, 28 if abajo else 0, 50, 34)
    # desagüe
    cr.rectangle(-W, 800, 3 * W, 200); ink(cr, (66, 68, 74), 14); cr.rectangle(-W, 812, 3 * W, 14); col(cr, (120, 114, 104)); cr.fill()
    lv = lerp(972, 890, agua); x0 = -W; cr.move_to(x0, 994); cr.line_to(x0, lv); [cr.line_to(q * 40 - 200, lv + 4 * math.sin(q * 1.3 + t * 4)) for q in range(56)]; cr.line_to(2 * W, 994); cr.close_path(); col(cr, AGUA); cr.fill()
    if dique: cr.rectangle(1560, 868, 34, 126); ink(cr, WOOD, 8); cr.rectangle(1600, 960, W, 34); col(cr, AGUA); cr.fill(); cr.rectangle(1598, 832, W, 128); col(cr, (66, 68, 74)); cr.fill(); [line(cr, [(1540, 890 + 40 * i), (1612, 890 + 40 * i)], 12, dark(WOOD, .7)) for i in range(3)]
    if tun > 0: a, b = (560, 800), (690, 640); e = (lerp(a[0], b[0], tun), lerp(a[1], b[1], tun)); line(cr, [a, e], 74, INK); line(cr, [a, e], 58, (52, 44, 40)); cr.rectangle(520, 792, 80, 20); col(cr, (52, 44, 40)); cr.fill()
    if arriba:
        [toon(cr, 700 + 62 * i, 392, .2, t=t + i, expr="susto", **GENTE[i % 6], **ARRIBA) for i in range(7)]; toon(cr, 1180, 392, .23, True, t=t, expr="malo", boca="habla", hl=(-90, -150), hr=(130, -330), **VIT); [toon(cr, 740 + 70 * i, 228, .19, t=t + i, expr="susto", **GENTE[(i + 3) % 6]) for i in range(5)]
    if abajo: toon(cr, 800, 652, .27, t=t, expr="feliz", hl=(-90, -150), hr=(170 + 20 * math.sin(t * 9), -330), **ING); toon(cr, 1220, 652, .27, True, t=t + 1, expr="malo", hl=(-90, -170), hr=(110, -170), **ARA)
    if poli:
        for q, f in ((150, False), (400, False), (1480, True), (1760, True)): patrulla(cr, q, 402, .5, t, f)
        for q in (270, 540, 1370, 1620): toon(cr, q, 408, .24, q > 960, t=t + q, expr="enfado", look=(1, 0), hr=(170, -260), **POLI)
    if barca is not None: gomon(cr, barca, lv - 18, .36, t, 2, ((-190, ING), (190, ARA)))
    if foco: spot(cr, *foco)

# ---------- 0 · arranque en frío ----------
def f_calle(cr, t, d):
    calle(cr, t, TARDE); banco(cr, 960, 860, 1.05); [patrulla(cr, x, y, 1.15, t, f) for x, y, f in ((230, 960, False), (1690, 960, True))]; [toon(cr, x, 1030, .62, x > 960, t=t + x, expr="enfado", look=(1, 0), hr=(170, -270), **POLI) for x in (520, 700, 1230, 1410)]; plate(cr, "200", 300, 200, 150, t - .3, RED, WHITE)
def f_rehenes(cr, t, d):
    room(cr, (150, 164, 160), (128, 118, 104), 840); [toon(cr, 190 + 220 * i, 900 + 90 * (i % 2), .86, t=t + i, expr="susto", sudor=i % 3 == 0, look=(math.sin(t * 2 + i), 0), **GENTE[i % 6], **ARRIBA) for i in range(8)]; plate(cr, "23", 960, 190, 170, t - .15, GOLD)
def f_pizza(cr, t, d):
    room(cr, (120, 132, 140), (104, 96, 88), 860); toon(cr, 620, 1010, 1.35, t=t, expr="malo", boca="habla", look=(.6, -.2), hl=(-120, -170), hr=(150, -390), **VIT); radio(cr, 620 + 205, 1010 - 560, .8, .2, True, t); bubble(cr, "¡PIZZAS!", 1330, 300, 150, t - .5, (-260, 130)); pizza(cr, 1380, 720, lerp(.01, 1.05, back((t - .9) / .3)) if t > .9 else .001, .1)
def f_silencio(cr, t, d): bg(cr, (24, 26, 34)); radio(cr, 960, 560, 2.3, .06 * math.sin(t * 1.5), False); [(ell(cr, 1290 + 110 * i, 470, 30, 30), col(cr, GREY, clamp(t * 2 - .5 * i)), cr.fill()) for i in range(3)]
def f_horas(cr, t, d):
    calle(cr, t, mixc(TARDE, NOCHE, ease(t / d) * .8)); banco(cr, 1330, 860, .95, t > d * .5); patrulla(cr, 1330, 1000, 1.0, t); reloj(cr, 480, 480, 290, 4 + 3 * clamp(t / max(d - .3, .1)))
def f_entran(cr, t, d):
    calle(cr, t, NOCHE); banco(cr, 960, 900, 1.35, True); speed(cr, t, a=.22); [toon(cr, 200 + 330 * i + t * 90, 1040, .95, walk=t * 11 + i, t=t, expr="enfado", look=(1, 0), hl=(60, -250), hr=(170, -260), **HALC) for i in range(4)]; boom(cr, "¡ADENTRO!", 960, 210, 150, t - .3, RED, INK)
def f_juguete(cr, t, d): rays(cr, (92, 110, 120), (102, 122, 132), t); [pistola(cr, x, y, 1.5, r, c, True) for x, y, r, c in ((520, 560, -.25, (70, 74, 82)), (1360, 600, .2, (92, 88, 80)))]; plate(cr, "DE JUGUETE", 960, 230, 130, t - .3, GOLD)
def f_nadie(cr, t, d): room(cr, (120, 132, 140), (104, 96, 88), 860); spot(cr, 960 + 420 * math.sin(t * 1.6), 620, 330, 330, .75); toon(cr, 300, 1010, 1.1, t=t, expr="susto", look=(1, 0), hr=(180, -300), **HALC); boom(cr, "¿?", 1330, 400, 230, t - .35, GOLD, RED)
def f_vacio(cr, t, d): boveda(cr, 150); toon(cr, 960, 1030, 1.05, t=t, expr="susto", look=(math.sin(t * 3), -.3), **HALC, **ARRIBA); [billete(cr, 300 + 420 * i, 960 + 20 * (i % 2), .8, i, VERDE, "$") for i in range(4)]
def f_puertas(cr, t, d):
    calle(cr, t); banco(cr, 960, 900, 1.45); equis(cr, 960, 660, t - .1, 1.8)
def f_ventanas(cr, t, d): calle(cr, t); banco(cr, 960, 900, 1.45); [equis(cr, x, 560, t - .12 * i, 1.3) for i, x in enumerate((400, 648, 1284, 1532))]
def f_tejados(cr, t, d):
    bg(cr, TARDE); ell(cr, 1450, 330, 150, 150); ink(cr, (250, 214, 130), 0)
    for x, y in ((420, 700), (1420, 620)): cr.rectangle(x - 380, y, 700, 900); ink(cr, BRICK, 10); cr.rectangle(x - 410, y - 34, 760, 50); ink(cr, dark(BRICK, .8), 9); toon(cr, x - 60, y + 90, .85, t=t, piernas=False, expr="enfado", look=(1, .5), hl=(40, -210), hr=(170, -230), **HALC); line(cr, [(x - 10, y - 95), (x + 300, y - 60)], 22, INK)
def f_porque(cr, t, d): corte(cr, t, tun=0, abajo=False, dique=False, agua=.1); [text(cr, "?", x, y, 190, "Bangers", GOLD, 14, rot=.15 * math.sin(t * 6 + x)) for x, y in ((300, 640), (960, 730), (1620, 620))]
def f_brillante(cr, t, d): rays(cr, GOLD, light(GOLD, .25), t); ladron(cr, 960, 1040, 1.4, t=t, look=(math.sin(t * 2), 0), hl=(-160, -200), hr=(210, -480)); ell(cr, 1255, 330, 80, 90); ink(cr, (255, 240, 160), 12)
def f_ridiculo(cr, t, d): bg(cr, (120, 80, 100)); horno(cr, 960, 980, 1.25, t); spot(cr, 960, 600, 420, 420, .82); text(cr, "?", 960, 600, 380, "Bangers", WHITE, 16, rot=.08 * math.sin(t * 7))
def horno(cr, x, y, s, t, abierto=False):
    with at(cr, x, y, s):
        rr(cr, -300, -660, 600, 660, 18); ink(cr, WHITE, 11); cr.rectangle(-300, -560, 600, 14); col(cr, INK); cr.fill(); [(ell(cr, q, -606, 28, 28), ink(cr, METAL, 8), line(cr, [(q, -606), (q + 16 * math.sin(t + q), -626)], 6)) for q in (-220, -120, 120, 220)]
        rr(cr, -240, -500, 480, 390, 20); ink(cr, (255, 170, 80), 11); a = .25 + .12 * math.sin(t * 5); cr.rectangle(-226, -486, 452, 362); col(cr, (255, 226, 140), a); cr.fill()
        for j in (-390, -270, -160): [billete(cr, -150 + 100 * i, j - 22 + 4 * math.sin(t * 6 + i + j), .62, .12 * (-1) ** i, VERDE, "$") for i in range(4)]; line(cr, [(-226, j), (226, j)], 7, GREY)
        [(cr.move_to(q, -520), cr.curve_to(q + 30, -600, q - 30, -680, q + 20 * math.sin(t * 3 + q), -770), col(cr, WHITE, .5), cr.set_line_width(16), cr.stroke()) for q in (-140, 0, 140)]
        line(cr, [(-170, -528), (170, -528)], 20, METAL)
# ---------- 1 · la idea ----------
def a_mapa(cr, t, d): k = ease(t / 1.4); mapa(cr, (lerp(-60, -61, k), lerp(-20, -37, k), lerp(8, 15, k)), ("Argentina",)); plate(cr, "2004", 1400, 300, 190, t - .5, GOLD)
def a_pintor(cr, t, d):
    room(cr, (186, 160, 120), WOOD, 860); g = 26 * math.sin(t * 8); [line(cr, [(1200 + q, 330), (1200 + q * 2.0, 980)], 20, WOOD) for q in (-90, 90)]; cr.rectangle(980, 220, 460, 480); ink(cr, WHITE, 11); banco(cr, 1210, 610, .38); toon(cr, 640, 1010, 1.25, t=t, expr="feliz", look=(1, -.2), hl=(-120, -170), hr=(260, -360 + g), **ARA); line(cr, [(965, 560 + g * 1.2), (1050, 520 + g * 1.2)], 14, WOOD); plate(cr, "FERNANDO ARAUJO", 520, 170, 92, t - .2, GOLD)
def a_karate(cr, t, d):
    rays(cr, RED, dark(RED, .86), t); k = t % 1.1; toon(cr, 760, 1000, 1.25, t=t, expr="enfado", look=(1, 0), hl=(-150, -260), hr=(130 + 150 * ease(k / .12) * (1 - ease((k - .4) / .3)), -300), **{**ARA, "ropa": WHITE, "pant": WHITE}); [(cr.rectangle(1190 + (18 if k > .12 else 0) * i, 560 + 90 * i, 200, 70), ink(cr, WOOD, 9)) for i in range(4)]; boom(cr, "¡KIAI!", 1430, 290, 160, k - .1)
def a_idea(cr, t, d):
    bg(cr, (64, 58, 84)); toon(cr, 560, 1040, 1.3, t=t, expr="malo", look=(.7, -.6), hl=(-110, -170), hr=(90, -330), **ARA); k = back((t - .3) / .3) if t > .3 else .001
    with at(cr, 1290, 430, k): [(ell(cr, 380 * math.cos(i * .63), 250 * math.sin(i * .63), 150, 130), ink(cr, WHITE, 16)) for i in range(10)]; ell(cr, 0, 0, 420, 290); col(cr, WHITE); cr.fill(); banco(cr, 0, 170, .6)
    [(ell(cr, 860 - 60 * i, 620 + 40 * i, 34 - 8 * i, 28 - 6 * i), ink(cr, WHITE, 8)) for i in range(3)]
def a_noche(cr, t, d):
    bg(cr, NOCHE); [text(cr, "✦", 150 + 260 * i, 120 + 70 * (i % 3), 40, "DejaVu Sans", WHITE, a=.6) for i in range(7)]; cr.rectangle(-W, 700, 3 * W, H); ink(cr, TIERRA, 9); banco(cr, 1330, 705, .85); x = lerp(150, 880, clamp(t / 2.6)); line(cr, [(-50, 900), (x, 900)], 190, INK); line(cr, [(-50, 900), (x, 900)], 170, (54, 44, 40)); ladron(cr, x - 60, 985, .33, t=t, walk=t * 9, look=(1, 0), hr=(200, -260))
    if t > 2.7: a = .5 + .5 * math.sin(t * 18); cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, RED, .28 * a); cr.fill(); boom(cr, "¡RIIING!", 1330, 230, 170, t - 2.7, RED, GOLD)
def a_dia(cr, t, d):
    calle(cr, t); banco(cr, 960, 860, 1.05); ladron(cr, 960, 990, 1.0, t=t, expr="susto" if t > 1.6 else "malo", look=(math.sin(t * 5), 0), **(ARRIBA if t > 1.6 else {})); q = ease((t - 1.3) / .5); [patrulla(cr, lerp(x0, x1, q), 1020, 1.3, t, f) for x0, x1, f in ((-400, 330, False), (2320, 1590, True))]
def a_truco(cr, t, d):
    corte(cr, t, tun=1, agua=.6, poli=t > 1.2, foco=(960, 230, 520, 230, .6) if t < d * .55 else (900, 600, 520, 230, .6)); plate(cr, "MENTIRA", 330, 180, 110, t - .6, RED, WHITE); plate(cr, "VERDAD", 330, 560, 110, t - d * .55, GOLD)
def a_piensa(cr, t, d): rays(cr, NAVY, light(NAVY, .12), t); toon(cr, 960, 1040, 1.4, t=t, expr="malo", look=(.2, -.5), hl=(-110, -170), hr=(70, -330), **ARA); [text(cr, "?", 960 + 600 * s, 380, 260, "Bangers", GOLD, 14, rot=.2 * math.sin(t * 5 + s)) for s in (-1, 1)]
def a_necesita(cr, t, d):
    bg(cr, (196, 170, 120)); papel(cr, 960, 540, 1500, 900, -.01, 0, (238, 226, 196)); banco(cr, 960, 640, .55); [flecha(cr, (960 + sx * 640, 760), (960 + sx * 300, 610), ease((t - .5) / .6), RED, 26, .1 * sx) for sx in (-1, 1)]; [patrulla(cr, 960 + sx * 590, 880, .8, t, sx > 0) for sx in (-1, 1)]
    if t > 2: ell(cr, 960, 520, 340, 260); col(cr, RED); cr.set_line_width(16); cr.stroke(); text(cr, "✓", 1420, 330, 260, "DejaVu Sans", (70, 140, 80), 8, scale=back((t - 2) / .25))
# ---------- 2 · la hucha ----------
def b_mapa(cr, t, d):
    k = ease(t / 2.2); v = (lerp(-61, -58.0, k), lerp(-37, -34.4, k), lerp(15, 260, k)); mapa(cr, v, ("Argentina",)); x, y = proj(-58.50, -34.48, v); pin(cr, x, y, t - 1.6, 1.4, NAVY); plate(cr, "ACASSUSO", x - 370, y - 250, 120, t - 1.8, GOLD); text(cr, "BUENOS AIRES", *proj(-58.42, -34.75, v), 70, "Anton", WHITE, 8, a=ramp(t, 2, 2.4))
def b_fachada(cr, t, d): calle(cr, t); banco(cr, 960, 860, 1.25); [(line(cr, [(x, 860), (x, 700)], 26, WOOD), ell(cr, x, 610, 130, 140), ink(cr, OLIVE, 10)) for x in (160, 1760)]; coche(cr, lerp(-300, 2300, t / max(d, 3)), 1010, 1.2, GOLD, t)
def b_porque(cr, t, d): corte(cr, t, tun=0, dique=False, agua=.1, arriba=False, abajo=False, poli=False, foco=(960, 540, 430, 190, .72)); text(cr, "$$$", 960, 545, 200, "Anton", GOLD, 14, scale=1 + .05 * math.sin(t * 6))
def b_2001(cr, t, d): bg(cr, (60, 58, 74)); n = int(lerp(2004.99, 2001, ease((t - .2) / 1.0))); papel(cr, 960, 540, 760, 640, .02); cr.rectangle(584, 236, 752, 130); ink(cr, RED, 9); text(cr, str(n), 960, 610, 330, "Anton", INK, rot=.02)
def b_crisis(cr, t, d):
    bg(cr, (76, 70, 84)); [line(cr, [(150, 180 + 130 * i), (1770, 180 + 130 * i)], 3, (100, 94, 108)) for i in range(6)]; p = [(180, 260), (460, 330), (700, 290), (980, 520), (1240, 480), (1700, 900)]; k = clamp(t / 1.8) * 5; i = min(4, int(k)); u = k - i; q = p[:i + 1] + [(lerp(p[i][0], p[i + 1][0], u), lerp(p[i][1], p[i + 1][1], u))]; line(cr, q, 44, INK); line(cr, q, 28, RED); boom(cr, "¡CRAC!", 1290, 260, 190, t - 1.5, RED, GOLD)
def b_candado(cr, t, d):
    rays(cr, (110, 60, 60), (122, 68, 66), t); banco(cr, 960, 960, 1.25); k = back((t - .2) / .3) if t > .2 else .001
    with at(cr, 960, 650, 1.5 * k): cr.new_sub_path(); cr.arc(0, -70, 80, 3.14, 6.283); col(cr, INK); cr.set_line_width(54); cr.stroke(); cr.new_sub_path(); cr.arc(0, -70, 80, 3.14, 6.283); col(cr, METAL); cr.set_line_width(34); cr.stroke(); rr(cr, -130, -70, 260, 210, 24); ink(cr, GOLD, 12); ell(cr, 0, 20, 26, 26); ink(cr, INK, 0); line(cr, [(0, 20), (0, 80)], 20)
def b_cola(cr, t, d):
    calle(cr, t, (150, 150, 156)); banco(cr, 1500, 860, 1.05); [toon(cr, 120 + 190 * i, 1000 + 40 * (i % 2), .8, t=t + i, expr=("enfado", "susto", "triste")[i % 3], boca="habla", look=(1, 0), hl=(-140, -420 - 40 * math.sin(t * 8 + i)), hr=(150, -440 + 40 * math.sin(t * 8 + i)), **GENTE[i % 6]) for i in range(6)]; stamp(cr, "CERRADO", 1500, 640, 130, t - .8)
def b_corralito(cr, t, d):
    bg(cr, (150, 176, 140)); cr.rectangle(-W, 760, 3 * W, H); ink(cr, OLIVE, 9); dinero(cr, 960, 860, 50, 900); [(cr.rectangle(300 + 165 * i, 560, 44, 380), ink(cr, WOOD, 9)) for i in range(9)]; [line(cr, [(270, y), (1670, y)], 34, INK) or line(cr, [(270, y), (1670, y)], 20, WOOD) for y in (650, 800)]; plate(cr, "EL CORRALITO", 960, 250, 170, t - .1, RED, WHITE)
def b_leccion(cr, t, d): room(cr, (164, 140, 110), WOOD, 860); toon(cr, 620, 1010, 1.3, t=t, expr="malo", look=(.6, .3), hl=(-60, -230), hr=(80, -230), **GENTE[2]); dinero(cr, 1330, 960, 60, 560, t)
def b_guarda(cr, t, d):
    k = ease((t - .3) / .7); room(cr, (110, 120, 126), (90, 92, 96), 880, False); caja_fuerte(cr, 1250, 560, 1.15, 1 - ease((t - 1.4) / .5), t if t > 1.9 else 1); toon(cr, 480, 1020, 1.2, t=t, expr="feliz", look=(1, 0), hl=(-110, -170), hr=(210, -330), **GENTE[2])
    if t < 1.5: bolson(cr, lerp(760, 1250, k), lerp(720, 660, k), .9)
def b_cajas(cr, t, d):
    boveda(cr, 0); lupa(cr, 960 + 330 * math.sin(t * 1.1), 480, 1.5, .7, lambda c: text(c, "?", 0, 0, 230, "Bangers", INK))
def b_hucha(cr, t, d):
    rays(cr, (62, 104, 82), (74, 120, 94), t)
    with at(cr, 960, 620, 1.55 * (1 + .015 * math.sin(t * 6))):
        for q in (-150, -60, 70, 150): cr.rectangle(q - 28, 120, 56, 110); ink(cr, (226, 140, 150), 9)
        ell(cr, 0, 0, 280, 190); ink(cr, (240, 160, 168), 11); ell(cr, 250, 10, 60, 50); ink(cr, (226, 140, 150), 9); [(ell(cr, 236 + 30 * i, 10, 8, 13), col(cr, INK), cr.fill()) for i in (0, 1)]; poly(cr, [(100, -160), (170, -240), (190, -120)]); ink(cr, (226, 140, 150), 9); ell(cr, 160, -50, 15, 18); col(cr, INK); cr.fill(); rr(cr, -70, -186, 130, 22, 10); ink(cr, INK, 0)
        q = (t * 1.2) % 1; billete(cr, 0, lerp(-420, -190, q), .8, 1.57, VERDE, "$"); rr(cr, -70, -176, 130, 60, 0); col(cr, (240, 160, 168)); cr.fill()
    ladron(cr, 250, 1040, .85, t=t, look=(1, -.3), hl=(-60, -250), hr=(60, -250)); boom(cr, "¡CHAS!", 1600, 260, 130, t - .8)
# ---------- 3 · la banda ----------
def ficha(n, k, titulo, c, extra=None):
    def f(cr, t, d):
        rays(cr, c, dark(c, .9), t); papel(cr, 660, 560, 760, 880, -.02, 0, (238, 226, 196)); cr.save(); cr.rectangle(330, 170, 660, 780); ink(cr, light(c, .45), 8, True); cr.clip(); toon(cr, 660, 1110, 1.45, t=t, look=(math.sin(t * 1.3), 0), **k); cr.restore(); cr.new_path(); plate(cr, titulo, 1390, 300, 100, t - .25, GOLD)
        if extra: extra(cr, t)
    f.__name__ = "ficha_" + n; return f
def c_ficha(cr, t, d): bg(cr, (92, 66, 52)); [papel(cr, 300 + 330 * i, 540 + 30 * (-1) ** i, 280, 380, .06 * (-1) ** i) for i in range(5)]; [text(cr, "?", 300 + 330 * i, 540 + 30 * (-1) ** i, 220, "Bangers", INK) for i in range(5)]; line(cr, [(0, 300), (1920, 330)], 6, RED)
def x_llave(cr, t):
    with at(cr, 1390, 770, 1.05, .5 + .3 * math.sin(t * 4)): rr(cr, -34, -60, 68, 330, 24); ink(cr, METAL, 11); ell(cr, 0, -110, 100, 100); ink(cr, METAL, 11); poly(cr, [(-42, -240), (42, -240), (36, -110), (-36, -110)]); col(cr, TEAL); cr.fill()
def x_blindado(cr, t):
    with at(cr, 1390, 860, 1.0): rr(cr, -290, -330, 430, 270, 14); ink(cr, OLIVE, 11); poly(cr, [(140, -260), (260, -250), (300, -60), (140, -60)]); ink(cr, dark(OLIVE, .85), 11); text(cr, "$", -75, -195, 170, "Anton", GOLD, 9); [(ell(cr, q, -40, 58, 58), ink(cr, INK, 7), ell(cr, q, -40, 24, 24), ink(cr, GREY, 5)) for q in (-190, 200)]
def x_volante(cr, t):
    with at(cr, 1390, 700, 1.0, .5 * math.sin(t * 3)): ell(cr, 0, 0, 200, 200); col(cr, INK); cr.set_line_width(62); cr.stroke(); ell(cr, 0, 0, 200, 200); col(cr, (70, 60, 56)); cr.set_line_width(40); cr.stroke(); [line(cr, [(0, 0), (190 * math.cos(a), 190 * math.sin(a))], 34, INK) for a in (.5, 2.64, 4.71)]; ell(cr, 0, 0, 58, 58); ink(cr, GOLD, 10)
def c_teatro(cr, t, d):
    bg(cr, (60, 24, 34)); cr.rectangle(-W, 880, 3 * W, H); ink(cr, WOOD, 10); poly(cr, [(960, -100), (520, 960), (1400, 960)]); col(cr, (255, 236, 170), .35); cr.fill(); toon(cr, 960, 980, 1.3, t=t, expr="triste" if int(t * 1.2) % 2 else "feliz", boca="habla", look=(0, -.5), hl=(-230, -400), hr=(230, -430), **VIT)
    for s in (-1, 1): [(cr.move_to(960 + s * (960 - 110 * i), -40), cr.curve_to(960 + s * (930 - 110 * i), 400, 960 + s * (990 - 110 * i), 700, 960 + s * (960 - 90 * i), 1000), cr.line_to(960 + s * (1100 - 90 * i), 1000), cr.line_to(960 + s * (1100 - 110 * i), -40), cr.close_path(), ink(cr, RED if i % 2 else dark(RED, .85), 9)) for i in range(4, -1, -1)]
def c_pies(cr, t, d): corte(cr, t, tun=0, dique=False, agua=.1, arriba=False, abajo=False, poli=False, foco=(960, 900, 980, 170, .55)); flecha(cr, (300, 560), (420, 830), ease(t / .5), RED, 28)
def c_rio(cr, t, d):
    bg(cr, (112, 146, 110)); poly(cr, [(1240, -50), (1330, 300), (1220, 620), (1340, 1150), (2100, 1150), (2100, -50)]); ink(cr, AGUA, 10); [line(cr, [(1430 + 90 * (i % 3), 120 + 110 * i), (1580 + 90 * (i % 3), 120 + 110 * i)], 8, light(AGUA, .3)) for i in range(9)]; [(cr.rectangle(80 + 180 * (i % 6), 90 + 230 * (i // 6), 120, 130), ink(cr, (BRICK, CREMA, GREY, SAND)[i % 4], 7)) for i in range(24)]; k = ease(t / 1.6); line(cr, [(330, 555), (lerp(330, 1260, k), 555)], 58, INK); line(cr, [(330, 555), (lerp(330, 1260, k), 555)], 38, AGUA); pin(cr, 330, 560, 1, 1.2); text(cr, "RÍO DE LA PLATA", 1640, 540, 90, "Anton", WHITE, 9, rot=1.35)
def c_moto(cr, t, d):
    tubo(cr, t, .55, 3.2)
    with at(cr, 960 + 60 * math.sin(t * 3), 960 + 14 * math.sin(t * 9), 1.15, .06 * math.sin(t * 3)):
        toon(cr, 0, 20, 1.0, t=t, piernas=False, expr="feliz", hl=(-150, -190), hr=(150, -190), **ING); poly(cr, [(-200, -40), (-130, -170), (130, -170), (200, -40), (120, 80), (-120, 80)]); ink(cr, RED, 12); line(cr, [(-160, -190), (160, -190)], 26, INK); ell(cr, 0, -60, 46, 46); ink(cr, (255, 240, 170), 9)
    [(ell(cr, 960 + s * (300 + 60 * i) + 30 * math.sin(t * 12 + i), 980 - 50 * ((t * 3 + i * .3) % 1), 40, 26), col(cr, WHITE, .7), cr.fill()) for s in (-1, 1) for i in range(3)]
def c_fotos(cr, t, d):
    k = t > 1.5; room(cr, (150, 164, 160), (128, 118, 104), 860); toon(cr, 560, 1000, 1.1, t=t, expr="susto" if k else "malo", look=(1, 0), hl=(-60, -330), hr=(60, -330), **ARA); toon(cr, 860, 1010, 1.05, t=t, expr="susto" if k else "feliz", look=(1, 0), **ING); rr(cr, 480, 580, 150, 100, 14); ink(cr, (40, 42, 48), 9); ell(cr, 556, 630, 34, 34); ink(cr, (150, 190, 200), 8)
    if t % .7 < .1 and not k: cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, WHITE, .6); cr.fill()
    toon(cr, lerp(2200, 1430, ease((t - 1.1) / .4)), 1020, 1.25, True, t=t, expr="enfado", boca="habla", look=(1, 0), hr=(260, -330), **POLI); boom(cr, "¡FUERA!", 1200, 220, 170, t - 1.6, RED, GOLD)
def c_calend(cr, t, d): rays(cr, TEAL, light(TEAL, .12), t); papel(cr, 960, 540, 760, 640, -.02); cr.rectangle(584, 226, 752, 140); ink(cr, RED, 9); text(cr, str(max(0, 14 - int(max(0, t - .6) * 9))), 960, 620, 380, "Anton", INK); [papel(cr, 960 + (i - 1) * 700 * q, 480 - 500 * q, 300, 260, (i - 1) * q * 2) for i in range(3) for q in ((t * 1.7 + i / 3) % 1,)]
def c_cava(cr, t, d): corte(cr, t, tun=clamp(t / max(d - 1, 1)), dique=False, agua=.1, arriba=False, abajo=False, poli=False, foco=(620, 730, 330, 260, .5)); toon(cr, 480, 985, .3, t=t, expr="enfado", look=(1, -.4), hr=(160 + 30 * math.sin(t * 12), -330), **ING)
def c_tunel(cr, t, d):
    bg(cr, (50, 40, 36)); ell(cr, 960, 560, 820, 470); ink(cr, (92, 70, 54), 14); ell(cr, 1130, 540, 470, 330); ink(cr, (60, 46, 40), 9); [(cr.rectangle(x, 150 + abs(x - 960) * .1, 40, 900), ink(cr, WOOD, 9)) for x in (300, 1560)]; cr.rectangle(270, 150, 1360, 50); ink(cr, WOOD, 9); g = 34 * math.sin(t * 11)
    toon(cr, 760, 1010, 1.1, t=t, expr="enfado", sudor=True, look=(1, 0), hl=(100, -230), hr=(230 + g, -330), **ING); line(cr, [(860 + g, 740), (1150 + g, 600)], 24, WOOD); poly(cr, [(1120 + g, 560), (1260 + g, 540), (1190 + g, 660)]); ink(cr, METAL, 10); [(ell(cr, 1300 - 260 * q, 560 + 380 * q * q + 60 * i, 24, 18), ink(cr, TIERRA, 6)) for i in range(4) for q in ((t * 2.2 + i * .25) % 1,)]; plate(cr, "18 m", 1470, 330, 150, t - 1.4, GOLD)
def c_problema(cr, t, d): bg(cr, (60, 62, 68)); cr.rectangle(-W, 880, 3 * W, H); ink(cr, (96, 90, 84), 10); cr.rectangle(-W, 930, 3 * W, 22); col(cr, AGUA); cr.fill(); q = 8 * math.sin(t * 9); [bolson(cr, 960 + dx, 700 - dy + q, 1.15) for dx, dy in ((-170, 0), (170, 0), (0, 125))]; toon(cr, 960, 1010, 1.05, t=t, expr="triste", sudor=True, hl=(-240, -270), hr=(240, -270), piernas=True, look=(0, -.8), **ING); plate(cr, "190 kg", 1500, 300, 140, t - 1.0, RED, WHITE)
def c_seco(cr, t, d): tubo(cr, t, .02, .15); gomon(cr, 960, 960, 1.2, 0, 2); boom(cr, "¡CRRRC!", 1450, 330, 140, t - .3, BONE, GREY)
def c_dique(cr, t, d): corte(cr, t, tun=1, dique=t > .5, agua=clamp((t - 1.2) / 1.8), arriba=False, abajo=False, poli=False, foco=(1100, 880, 760, 230, .45)); boom(cr, "¡CLONC!", 1580, 700, 100, t - .5)
def c_sube(cr, t, d): corte(cr, t, tun=1, agua=1, arriba=False, abajo=False, poli=False, barca=lerp(500, 1100, ease(t / 2.5))); 
def c_barca(cr, t, d): tubo(cr, t, .62, 1.4); gomon(cr, 960, 880, 1.45, t, 1, ((-190, {**ING, "expr": "feliz"}), (190, {**ARA, "expr": "feliz"}))); boom(cr, "¡EN BARCA!", 960, 210, 150, t - .3)
def c_suscribe(cr, t, d):
    rays(cr, GOLD, light(GOLD, .22), t); ladron(cr, 560, 1040, 1.35, t=t, boca="habla", look=(1, 0), hl=(-150, -200), hr=(260, -360)); k = t > 2.2; s = back((t - .5) / .3) if t > .5 else .001
    with at(cr, 1290, 500, s * (.94 if 2.1 < t < 2.3 else 1)): rr(cr, -330, -90, 660, 180, 90); ink(cr, GREY if k else RED, 13); text(cr, "SUSCRITO ✓" if k else "SUSCRÍBETE", 0, 0, 100, "Anton", WHITE, maxw=560)
    x, y = lerp(1750, 1400, ease((t - 1.3) / .7)), lerp(950, 560, ease((t - 1.3) / .7)); poly(cr, [(x, y), (x, y + 130), (x + 34, y + 100), (x + 60, y + 156), (x + 88, y + 142), (x + 62, y + 88), (x + 106, y + 84)]); ink(cr, WHITE, 9)
def c_nada(cr, t, d): corte(cr, t, tun=1, agua=1, arriba=False, abajo=False, poli=False, cielo=(120, 170, 190)); plate(cr, "13 · 01 · 2006", 960, 230, 120, t - .3, RED, WHITE)
# ---------- 4 · el teatro ----------
def d_fecha(cr, t, d): bg(cr, (44, 46, 58)); papel(cr, 660, 540, 640, 760, -.03); cr.rectangle(345, 170, 630, 150); ink(cr, RED, 9); text(cr, "VIERNES", 660, 245, 110, "Anton", WHITE, rot=-.03); text(cr, "13", 660, 600, 430, "Anton", INK, rot=-.03); reloj(cr, 1400, 540, 270, 12.5 + t * .03)
def d_entran(cr, t, d):
    calle(cr, t); banco(cr, 1300, 860, 1.2); toon(cr, 200 + t * 130, 1010, 1.0, walk=t * 8, t=t, expr="normal", look=(1, 0), **VIT); toon(cr, -40 + t * 130, 1020, 1.0, walk=t * 8 + 1, t=t, look=(1, 0), **{**BETO, "traje": "bata", "pelo": (110, 62, 30), "bigote": None})
def d_medico(cr, t, d): rays(cr, TEAL, light(TEAL, .12), t); toon(cr, 700, 1040, 1.4, t=t, expr="malo", look=(math.sin(t * 2), 0), **{**BETO, "traje": "bata", "pelo": (120, 66, 30)}); [(ell(cr, 700 + 60 * math.cos(a) * 2.7, 395 + 55 * math.sin(a) * 1.5, 52, 44), ink(cr, (120, 66, 30), 9)) for a in np.linspace(3.0, 6.4, 8)]; boom(cr, "¡PELUCA!", 1370, 350, 150, t - .3); bolson(cr, 1370, 900, 1.5, .03, (58, 62, 70), False)
def d_gris(cr, t, d): rays(cr, (92, 94, 104), (102, 104, 116), t); toon(cr, 960, 1040, 1.45, t=t, expr="malo", look=(math.sin(t * 2) * .5, 0), hl=(-60, -270), hr=(60, -270), **VIT); [text(cr, "✦", 960 + sx * 420, 330 + 90 * sx, 130 + 30 * math.sin(t * 8), "DejaVu Sans", GOLD, 8) for sx in (-1, 1)]
def d_gritos(cr, t, d): room(cr, (150, 164, 160), (128, 118, 104), 840); speed(cr, t, a=.4); [toon(cr, 1090 + 215 * i, 990, .88, t=t + i, expr="susto", look=(-1, 0), **GENTE[i], **ARRIBA) for i in range(4)]; toon(cr, 400, 1020, 1.25, t=t, expr="enfado", boca="habla", look=(1, 0), hr=(230, -330), hl=(-150, -400), **VIT); pistola(cr, 400 + 340, 1020 - 440, .8, 0, tapon=False); boom(cr, "¡MANOS ARRIBA!", 1130, 200, 130, t - .15, RED, GOLD)
def d_patrullas(cr, t, d): calle(cr, t); banco(cr, 960, 860, 1.0); [patrulla(cr, lerp(x0, x1, ease((t - .25 * i) / .5)), y, 1.15, t, f) for i, (x0, x1, y, f) in enumerate(((-400, 260, 930, False), (2300, 1660, 930, True), (-400, 640, 1050, False), (2300, 1290, 1050, True)))]; boom(cr, "¡NIINO NIINO!", 960, 190, 120, t - .5, NAVY, RED)
def d_tele(cr, t, d): calle(cr, t); banco(cr, 800, 830, .95); patrulla(cr, 420, 920, .9, t); patrulla(cr, 1180, 920, .9, t, True); tv(cr, 130, 90, 1420, 880, t)
def d_queria(cr, t, d): corte(cr, t, agua=1, abajo=False, foco=(1180, 320, 210, 160, .7)); boom(cr, "¡PERFECTO!", 1530, 200, 110, t - .3)
def d_radio(cr, t, d): room(cr, (120, 132, 140), (104, 96, 88), 860); toon(cr, 1420, 1020, 1.0, True, t=t, expr="susto", look=(1, 0), **POLI, **ARRIBA); toon(cr, 720, 1020, 1.3, t=t, expr="malo", boca="habla" if t > 1.5 else None, look=(.7, 0), hl=(-110, -170), hr=(130, -400), **VIT); radio(cr, lerp(1290, 905, ease(t / .5)), 470, .9, .15, True, t)
def d_walter(cr, t, d): rays(cr, (92, 94, 104), (102, 104, 116), t); toon(cr, 640, 1040, 1.35, t=t, expr="feliz", look=(.4, 0), hl=(-110, -170), hr=(70, -190), **VIT); papel(cr, 1330, 520, 720, 440, .04, 0, WHITE); cr.rectangle(975, 290, 716, 110); ink(cr, RED, 8); text(cr, "HOLA, SOY", 1340, 346, 76, "Anton", WHITE, rot=.04); text(cr, "WALTER", 1325, 570, 200, "Bangers", INK, rot=.04, scale=back((t - .2) / .25) if t > .2 else .001)
def d_sileo(cr, t, d): calle(cr, t, TARDE); patrulla(cr, 1500, 960, 1.5, t); toon(cr, 700, 1030, 1.35, t=t, expr="normal", boca="habla", look=(1, 0), hl=(-110, -170), hr=(140, -390), **SILEO); radio(cr, 895, 460, .85, .15, True, t); plate(cr, "MIGUEL SILEO", 1370, 260, 110, t - .3, GOLD)
def partida(cr, t, m=0):
    cr.save(); cr.rectangle(0, 0, 952, H); cr.clip(); bg(cr, TARDE); dots(cr, INK, .1, 500, 1080); toon(cr, 480, 1080, 1.4, t=t, expr="normal" if m == 0 else "triste", boca="habla" if int(t / 1.4) % 2 == 0 else None, look=(1, 0), hl=(-120, -170), hr=(150, -390), **SILEO); radio(cr, 690, 500, .85, .15, True, t); cr.restore(); cr.save(); cr.rectangle(968, 0, 960, H); cr.clip(); bg(cr, (92, 98, 112)); dots(cr, INK, .16, 500, 1080); toon(cr, 1440, 1080, 1.4, True, t=t, expr="malo", boca="habla" if int(t / 1.4) % 2 else None, look=(1, 0), hl=(-120, -170), hr=(150, -390), **VIT); radio(cr, 1230, 500, .85, -.15, True, t); cr.restore(); cr.rectangle(950, -20, 20, 1200); ink(cr, BONE, 8)
def d_calma(cr, t, d): partida(cr, t); bubble(cr, "¡CALMA!", 330, 190, 110, t - .3, (80, 130)); bubble(cr, "LO PENSARÉ…", 1500, 180, 100, t - 1.5, (-60, 140))
def d_suelta(cr, t, d): calle(cr, t, TARDE); banco(cr, 420, 900, 1.2); [toon(cr, 520 + max(0, t - 1.1 * i) * 330, 1010, .95, walk=t * 11 + i, t=t, expr="susto", look=(1, 0), **GENTE[i + 1], **ARRIBA) for i in range(2) if t > 1.1 * i]; toon(cr, 1660, 1030, 1.1, True, t=t, expr="feliz", look=(1, 0), hl=(-150, -330), hr=(200, -330), **POLI)
def d_cumple(cr, t, d):
    room(cr, (176, 120, 130), WOOD, 850); [(cr.move_to(q * 200 - 100, 40), cr.curve_to(q * 200 - 60, 130, q * 200 + 60, 130, q * 200 + 100, 40), col(cr, INK), cr.set_line_width(5), cr.stroke(), poly(cr, [(q * 200 - 34, 98), (q * 200 + 34, 98), (q * 200, 170)]), ink(cr, (GOLD, TEAL, RED)[q % 3], 6)) for q in range(11)]
    toon(cr, 420, 1010, 1.15, t=t, expr="feliz", boca="habla", look=(1, 0), hl=(-160, -400 + 30 * math.sin(t * 7)), hr=(160, -400 - 30 * math.sin(t * 7)), **VIT); toon(cr, 960, 1000, 1.05, t=t, expr="susto", look=(math.sin(t * 3), 0), hl=(-60, -200), hr=(60, -200), **GENTE[4]); [toon(cr, 1330 + 250 * i, 1010, .95, t=t + i, expr="triste", boca="habla", look=(-1, 0), **GENTE[i]) for i in range(2)]; [text(cr, "♪", 620 + 300 * i, 330 + 50 * math.sin(t * 5 + i), 130, "DejaVu Sans", WHITE, 9) for i in range(4)]
    cr.rectangle(840, 870, 240, 110); ink(cr, WHITE, 9); cr.rectangle(840, 870, 240, 34); ink(cr, (226, 140, 150), 7); [(cr.rectangle(880 + 60 * i, 815, 16, 56), ink(cr, GOLD, 5), ell(cr, 888 + 60 * i, 800, 10, 17 + 3 * math.sin(t * 15 + i)), ink(cr, (255, 200, 80), 4)) for i in range(3)]
def d_espera(cr, t, d): calle(cr, t, TARDE); [patrulla(cr, x, 930, 1.1, t, x > 960) for x in (240, 1680)]; [toon(cr, 480 + 240 * i, 1020, .95, t=t + i, expr="normal", look=(math.sin(t + i), -.3), hl=(-50, -230), hr=(50, -230), **(HALC if i % 2 else POLI)) for i in range(5)]; 
def d_ramallo(cr, t, d): bg(cr, INK); text(cr, "RAMALLO", 960, 500, 330, "Anton", BONE, a=ease(t / .3)); text(cr, "1999", 960, 760, 130, "Anton", RED, a=ease((t - .5) / .3))
def d_directo(cr, t, d): bg(cr, (40, 42, 58)); cr.rectangle(-W, 760, 3 * W, H); ink(cr, (56, 58, 70), 9); banco(cr, 800, 780, .85, True); [patrulla(cr, x, 900, .85, t, x > 800) for x in (380, 1230)]; tv(cr, 130, 90, 1420, 880, t, "1999")
def d_tres(cr, t, d): bg(cr, (22, 24, 32)); [(cr.rectangle(660 + 260 * i, 520, 80, 300), ink(cr, BONE, 8), ell(cr, 700 + 260 * i, 470, 60, 60), col(cr, (255, 210, 110), .25 * ramp(t, .3 * i, .3 * i + .4)), cr.fill(), ell(cr, 700 + 260 * i, 480, 17, 34 + 3 * math.sin(t * 11 + i)), ink(cr, (255, 200, 90), 5)) for i in range(3)]
def d_recuerda(cr, t, d): partida(cr, t, 1); bubble(cr, "NO QUEREMOS\nOTRO RAMALLO…", 1480, 190, 88, t - 1.6, (-60, 160)); 
def d_paciencia(cr, t, d):
    k = t > d * .5; rays(cr, (TEAL if k else (96, 88, 84)), light(TEAL, .12) if k else (106, 98, 94), t)
    if not k:
        with at(cr, 960, 560, 1.7, .02 * math.sin(t * 50)): rr(cr, -240, -90, 320, 130, 20); ink(cr, GOLD, 12); poly(cr, [(-170, 30), (-60, 30), (-90, 220), (-200, 220)]); ink(cr, INK, 10); cr.rectangle(80, -60, 60, 70); ink(cr, METAL, 10); line(cr, [(140, -25), (330, -25)], 22, METAL)
        equis(cr, 960, 560, t - 1.2, 3.4)
    else: reloj(cr, 960, 540, 330, 1 + t * .7); ladron(cr, 370, 1020, .95, t=t, look=(1, -.3), hr=(190, -330)); toon(cr, 1560, 1020, .95, True, t=t, expr="dormido", hl=(-50, -230), hr=(50, -230), **POLI)
# ---------- 5 · abajo ----------
def e_mira(cr, t, d): corte(cr, t, foco=(960, 240, 1100, 260, .7))
def e_suelo(cr, t, d): corte(cr, t, foco=(960, 540, 420, 200, .68)); flecha(cr, (330, 540), (590, 540), ease(t / .4), RED, 34, 0)
def e_poderosa(cr, t, d):
    k = (t * .7) % 1; boveda(cr, 6 + 3 * t); toon(cr, 520, 1020, 1.2, t=t, expr="feliz", look=(1, 0), hl=(60, -200), hr=(230, -300), **ING)
    with at(cr, 960 + 5 * math.sin(t * 50) * (k < .5), 640): cr.rectangle(-190, -60, 260, 130); ink(cr, RED, 11); cr.rectangle(70, -28, 90 + 90 * ease(k * 2), 60); ink(cr, METAL, 10); ell(cr, -110, 4, 38, 38); ink(cr, WHITE, 8); line(cr, [(-110, 4), (-110 + 28 * math.sin(k * 5), 4 - 28 * math.cos(k * 5))], 7, RED); cr.move_to(-190, 40); cr.curve_to(-330, 160, -150, 300, -330, 360); col(cr, INK); cr.set_line_width(24); cr.stroke()
    boom(cr, "¡CRAC!", 1420, 400, 150, k * 1.43 - .75); plate(cr, "LA PODEROSA", 960, 160, 110, t - 2.6, GOLD)
def e_cuenta(cr, t, d): n = 145 * ease((t - .6) / 2.2); boveda(cr, n); plate(cr, f"{int(n)}", 560, 480, 300, 1, GOLD); text(cr, "÷", 1000, 480, 260, "Anton", WHITE, 14, a=ramp(t, 2.6, 2.9)); plate(cr, "3 h 30", 1390, 480, 190, t - 2.8, BONE)
def e_minuto(cr, t, d): boveda(cr, 60 + 2 * t); reloj(cr, 620, 520, 300, t / 1.5); plate(cr, "1 caja\n90 s", 1340, 520, 190, t - .15, RED, WHITE)
def e_botin(cr, t, d):
    rays(cr, (62, 104, 82), (74, 120, 94), t); dinero(cr, 560, 960, 70, 800, t); [(ell(cr, 1230 + 90 * (i % 5), 940 - 60 * (i // 5), 58, 34), ink(cr, GOLD, 8)) for i in range(15) if t > .9 + .03 * i]
    if t > 1.6: [joya(cr, x, y, 1.0, t) for x, y in ((1230, 560), (1460, 500), (1680, 600))]
def joya(cr, x, y, s, t, c=(130, 200, 220)):
    with at(cr, x, y, s, .06 * math.sin(t * 4 + x)): ell(cr, 0, 90, 66, 66); col(cr, INK); cr.set_line_width(34); cr.stroke(); ell(cr, 0, 90, 66, 66); col(cr, GOLD); cr.set_line_width(18); cr.stroke(); poly(cr, [(-60, -40), (-34, -80), (34, -80), (60, -40), (0, 30)]); ink(cr, c, 9); line(cr, [(-60, -40), (60, -40)], 5); line(cr, [(-18, -40), (0, 28), (18, -40)], 5)
def e_bolsas(cr, t, d): boveda(cr, 90); [bolson(cr, 330 + 420 * i, 960 + 20 * (i % 2), 1.35 * back((t - .15 * i) / .25) if t > .15 * i else .001, .04 * (-1) ** i, ((70, 78, 66), (78, 66, 74), (62, 70, 86))[i % 3]) for i in range(4)]; toon(cr, 960, 860, .8, t=t, expr="feliz", hl=(-170, -420), hr=(170, -420), piernas=False, **ARA)
def e_millones(cr, t, d): rays(cr, (62, 104, 82), (74, 120, 94), t); dinero(cr, 960, 1100, 140, 1700, t * 1.2); plate(cr, "19.000.000 $", 960, 330, 210, t - .5, GOLD)
def e_kilos(cr, t, d):
    bg(cr, (150, 140, 120)); cr.rectangle(-W, 900, 3 * W, H); ink(cr, WOOD, 9); q = ease(t / .5) * .12; line(cr, [(960, 940), (960, 330)], 40, INK); line(cr, [(960, 940), (960, 330)], 24, METAL)
    with at(cr, 960, 340, 1, -q): line(cr, [(-560, 0), (560, 0)], 40, INK); line(cr, [(-560, 0), (560, 0)], 24, METAL)
    for sx in (-1, 1): x, y = 960 + sx * 555, 340 - sx * q * 560 + 0; [line(cr, [(x, y), (x + a, y + 330)], 6) for a in (-190, 190)]; rr(cr, x - 230, y + 325, 460, 34, 14); ink(cr, GOLD, 9)
    dinero(cr, 405, 340 + q * 560 + 300, 40, 380); [toon(cr, 1405 + 100 * i, 340 - q * 560 + 330, .5, t=t + i, expr="susto", **GENTE[i + 1]) for i in (-1, 1)]; plate(cr, "190 kg", 960, 170, 140, t - .5, RED, WHITE)
def e_barca(cr, t, d): tubo(cr, t, .6, .5); gomon(cr, 960, 890, 1.5, t, 3); text(cr, "✓", 1560, 380, 300, "DejaVu Sans", (110, 190, 110), 12, scale=back((t - .4) / .25) if t > .4 else .001)
def e_pide(cr, t, d): partida(cr, t); pizza(cr, 1150, 170, .75 * back((t - .9) / .3) if t > .9 else .001, .08); [(rr(cr, 1700 + 80 * i, 130, 54, 150, 12), ink(cr, RED, 8), cr.rectangle(1704 + 80 * i, 180, 46, 40), col(cr, WHITE), cr.fill()) for i in range(2) if t > 2.0]
def e_respiran(cr, t, d): calle(cr, t, TARDE); banco(cr, 960, 860, 1.0); [toon(cr, x, 1030, 1.05, x > 960, t=t + x, expr="feliz", look=(1, 0), **(POLI if x < 900 else SILEO)) for x in (330, 1590)]; [(pizza(cr, 960 + 30 * math.sin(t * 3), 930, .55)) for _ in (0,)]
def e_logica(cr, t, d): room(cr, (164, 140, 110), WOOD, 860); table(cr, 960, 760, 900, 300, WOOD, RED); pizza(cr, 960, 690, .8); toon(cr, 420, 1020, 1.1, t=t, expr="dormido", hl=(-40, -230), hr=(60, -230), **BETO); bubble(cr, "Zzz…", 700, 260, 130, t - .4, (-130, 130)); toon(cr, 1520, 1020, 1.1, True, t=t, expr="feliz", look=(1, 0), **ARA)
def e_giro(cr, t, d): rays(cr, RED, dark(RED, .86), t); pizza(cr, 960, 560, 1.9, t * .3); equis(cr, 960, 560, t - 1.4, 4.0, INK)
def e_tiempo(cr, t, d): rays(cr, GOLD, light(GOLD, .22), t); reloj(cr, 960, 560, 340, t * .8); [(at(cr, 960, 560, 1, t * .8 * 6.28).__enter__(), cr.restore()) for _ in ()]; ladron(cr, 330, 1030, 1.05, t=t, look=(1, 0), hr=(180, -400), boca="sonrisa"); [pizza(cr, 1560, 760 - 60 * i, .8, .06 * i) for i in range(3)]
# ---------- 6 · la fuga ----------
def vestuario(cr): bg(cr, (112, 126, 128)); [line(cr, [(0, y), (1920, y)], 4, (98, 110, 112)) for y in range(90, 880, 90)]; [line(cr, [(x, 0), (x, 880)], 4, (98, 110, 112)) for x in range(90, 1920, 150)]; cr.rectangle(-W, 880, 3 * W, H); ink(cr, (104, 100, 96), 9)
def armario(cr, x, y=890):
    cr.rectangle(x - 240, y - 640, 480, 640); ink(cr, (150, 100, 62), 11); line(cr, [(x, y - 640), (x, y)], 8); [(ell(cr, x + q, y - 320, 14, 14), ink(cr, GOLD, 5)) for q in (-34, 34)]
def agujero(cr, x, y, s=1.0):
    with at(cr, x, y, s): poly(cr, [(180 * math.cos(a) * (1 + .1 * (-1) ** i), 130 * math.sin(a) * (1 + .12 * (-1) ** i)) for i, a in enumerate(np.linspace(0, 6.0, 14))]); ink(cr, (150, 142, 130), 11); ell(cr, 0, 0, 140, 98); col(cr, INK); cr.fill()
def g_mueble(cr, t, d): vestuario(cr); agujero(cr, 960, 700, 1.4); x = lerp(960, 1440, ease((t - .7) / .8)); armario(cr, x); toon(cr, x - 370 if False else 480, 1020, 1.1, t=t, expr="malo", look=(1, 0), hr=(230, -300), **BETO); plate(cr, "50 cm", 960, 440, 120, t - 2.6, GOLD)
def g_pasan(cr, t, d):
    vestuario(cr); armario(cr, 1580); agujero(cr, 960, 650, 1.8); k = t / max(d, .1)
    if k < .66: q = (t * 1.5) % 1; s = lerp(1.2, .35, q); bolson(cr, lerp(330, 960, q), lerp(980, 700, q), s) if k < .33 else joya(cr, lerp(330, 960, q), lerp(880, 650, q), s, t)
    else: cr.save(); ell(cr, 960, 650, 250, 176); cr.clip(); toon(cr, 960, 650 + 300, .95, t=t, expr="feliz", look=(0, 0), piernas=False, hl=(-150, -330), hr=(170, -420 + 30 * math.sin(t * 14)), **ING); cr.restore()
def g_trampa(cr, t, d): vestuario(cr); agujero(cr, 1430, 620, 1.5); rr(cr, 640, 640, 560, 250, 16); ink(cr, (70, 74, 82), 12); [rr(cr, 670 + 84 * i, 560, 74, 190, 20) or ink(cr, RED, 9) for i in range(4)]; [(cr.move_to(710 + 84 * i, 560), cr.curve_to(760 + 84 * i, 430, 960, 460, 1090, 660), col(cr, (GOLD, NAVY, OLIVE, INK)[i]), cr.set_line_width(12), cr.stroke()) for i in range(4)]; cr.rectangle(1030, 690, 150, 90); ink(cr, INK, 8); text(cr, f"00:{max(0, 59 - int(t * 3)):02d}", 1105, 736, 56, "Anton", RED); toon(cr, 320, 1020, 1.1, t=t, expr="susto", sudor=True, look=(1, .2), **HALC, hl=(-110, -160), hr=(120, -400)); text(cr, "?", 930, 300, 260, "Bangers", GOLD, 14, scale=back((t - 1) / .25) if t > 1 else .001)
def g_barcas(cr, t, d): tubo(cr, t, .62, .4); gomon(cr, 560, 830, .95, t, 1, ((-190, ING),)); gomon(cr, 1330, 960, 1.2, t + 1, 3); 
def g_dique(cr, t, d): corte(cr, t, abajo=False, barca=700, cielo=TARDE, foco=(1080, 890, 760, 210, .5)); text(cr, "✓", 1577, 740, 150, "DejaVu Sans", (110, 190, 110), 10, scale=back((t - .3) / .25) if t > .3 else .001)
def g_oscuras(cr, t, d): tubo(cr, t, .62, 2.4); gomon(cr, 960, 880, 1.45, t, 1, ((-190, {**ING, "expr": "susto"}), (190, {**ARA, "expr": "malo"}))); spot(cr, 960, 600, 560, 430, .75)
def g_debajo(cr, t, d): corte(cr, t, abajo=False, barca=lerp(640, 60, t / d), cielo=TARDE)
def g_furgo(cr, t, d):
    bg(cr, TARDE); cr.rectangle(-W, 560, 3 * W, H); ink(cr, TIERRA, 9); cr.rectangle(-W, 560, 3 * W, 40); ink(cr, ASF, 8); [(cr.rectangle(90 + 420 * i, 200 - 40 * (i % 2), 330, 360 + 40 * (i % 2)), ink(cr, mixc(TARDE, (90, 92, 104), .45), 7)) for i in range(5)]
    furgo(cr, 960, 565, 1.0, t); cr.rectangle(850, 560, 150, 300); ink(cr, (52, 54, 60), 9); cr.rectangle(-W, 840, 3 * W, 200); ink(cr, (66, 68, 74), 12); cr.rectangle(858, 830, 134, 40); col(cr, (66, 68, 74)); cr.fill(); cr.rectangle(-W, 940, 3 * W, 94); col(cr, AGUA); cr.fill(); [line(cr, [(890, 600 + 46 * i), (960, 600 + 46 * i)], 9, METAL) for i in range(6)]
    cr.rectangle(855, 500, 140, 64); col(cr, INK); cr.fill(); gomon(cr, lerp(1700, 1060, ease(t / 2.4)), 935, .5, t, 2, ((-190, ING), (190, ARA))); plate(cr, "14 manzanas", 1560, 200, 100, t - .5, GOLD)
    if t > 3.2: flecha(cr, (925, 830), (925, 420), ease((t - 3.2) / .5), RED, 28, 0)
def g_carga(cr, t, d):
    bg(cr, (70, 74, 82)); cr.rectangle(120, 80, 1680, 800); ink(cr, (150, 156, 164), 12); [line(cr, [(x, 80), (x, 880)], 6, (124, 130, 138)) for x in range(330, 1800, 210)]; cr.rectangle(-W, 880, 3 * W, H); ink(cr, (92, 94, 100), 9); ell(cr, 960, 960, 330, 74); ink(cr, INK, 14); q = (t * 1.4) % 1; bolson(cr, 960, lerp(1100, 700, ease(q)), 1.1); cr.rectangle(700, 1036, 520, 90); col(cr, (92, 94, 100)); cr.fill(); toon(cr, 480, 960, 1.05, t=t, expr="feliz", look=(1, .3), hr=(260, -260), **BETO); toon(cr, 1440, 960, 1.05, True, t=t, expr="feliz", look=(1, .3), hr=(260, -260), **VIT); [bolson(cr, 240 + 90 * i, 880 - 60 * (i % 2), .8) for i in range(2)]
def g_trafico(cr, t, d): calle(cr, t, TARDE, 800); [coche(cr, (x + t * v) % 2500 - 300, 900 + dy, 1.1, c, t) for x, v, dy, c in ((200, 330, 0, GOLD), (1000, 330, 0, TEAL), (1800, 330, 0, OLIVE))]; furgo(cr, 500 + t * 330, 1030, .85, t, True)
def g_radio(cr, t, d): calle(cr, t, mixc(TARDE, NOCHE, .4)); toon(cr, 640, 1040, 1.4, t=t, expr="triste", boca="habla" if t < 1.4 else None, look=(1, 0), hl=(-110, -170), hr=(150, -390), **SILEO); radio(cr, 850, 460, .9, .15, False); bubble(cr, "¿WALTER?", 1330, 290, 150, t - .3, (-270, 120))
def g_siete(cr, t, d): bg(cr, NOCHE); reloj(cr, 960, 520, 340, 7.05); [patrulla(cr, x, 1010, 1.2, t, x > 960) for x in (280, 1640)]
def g_susto(cr, t, d): room(cr, (70, 80, 96), (60, 62, 70), 860); [toon(cr, 240 + 300 * i, 1010, 1.05, t=t + i, expr="susto" if t > .8 else "enfado", sudor=True, look=(1, 0), hl=(40, -240), hr=(180, -270), **HALC) for i in range(3)]; spot(cr, 1320, 560, 360 + 20 * math.sin(t * 9), 360, .7)
def g_nada(cr, t, d): room(cr, (120, 132, 140), (104, 96, 88), 860); [toon(cr, 260 + 280 * i, 1000 + 40 * (i % 2), .9, t=t + i, expr="feliz" if i % 2 else "susto", **GENTE[i], hl=(-120, -170), hr=(120, -170)) for i in range(6)]; text(cr, "✓", 960, 250, 260, "DejaVu Sans", (110, 190, 110), 12, scale=back((t - .8) / .25) if t > .8 else .001)
def nota(cr, x, y, s, k=9.0, rot=-.02):
    with at(cr, x, y, s, rot):
        cr.rectangle(-560, -350, 1120, 700); ink(cr, (246, 238, 214), 11); [line(cr, [(-520, q), (520, q)], 3, (170, 190, 206)) for q in range(-240, 330, 130)]
        for i, l in enumerate(("En barrio de ricachones,", "sin armas ni rencores,", "es solo plata", "y no amores.")): text(cr, l, 0, -225 + 150 * i, 112, "Bangers", NAVY, a=ramp(k, i * 1.0, i * 1.0 + .3), maxw=1000)
def g_verso(cr, t, d): bg(cr, (92, 66, 52)); dots(cr, INK, .2, 300, 1080); pistola(cr, 200, 860, 1.3, -.4, tapon=True); nota(cr, 960, 540, 1.15, t)
def g_nota(cr, t, d): bg(cr, (104, 96, 88)); nota(cr, 1050, 620, .6, 9, .08); pistola(cr, 420, 560, 1.2, .3, tapon=True); spot(cr, 1050, 620, 480, 360, .6)
def g_poema(cr, t, d): room(cr, (120, 132, 140), (104, 96, 88), 860); toon(cr, 560, 1030, 1.3, t=t, expr="susto", look=(.7, .3), hl=(60, -280), hr=(210, -300), **HALC); toon(cr, 1450, 1030, 1.25, True, t=t, expr="triste", look=(.5, .3), **SILEO); nota(cr, 900, 640, .3, 9, .06); boom(cr, "¡¿UN POEMA?!", 1000, 220, 150, t - .8, GOLD, RED)
# ---------- 7 · la parte sin gracia ----------
def h_genios(cr, t, d): bg(cr, (120, 100, 140)); [papel(cr, 330 + 420 * i, 520 + 40 * (-1) ** i, 380, 520, .05 * (-1) ** i) for i in range(4)]; [text(cr, w, 330 + 420 * i, 340 + 40 * (-1) ** i, 84, "Anton", RED, rot=.05 * (-1) ** i, maxw=330) for i, w in enumerate(("¡GENIOS!", "¡BRILLANTE!", "¡ARTISTAS!", "¡LEYENDA!"))]; [toon(cr, 330 + 420 * i, 860 + 40 * (-1) ** i, .55, t=t, expr="malo", **k) for i, k in enumerate((VIT, ARA, BETO, ING))]
def h_apaga(cr, t, d): bg(cr, (40, 42, 54)); ell(cr, 960, 1000, 620, 90); col(cr, (62, 66, 80)); cr.fill(); toon(cr, 960, 1000, 1.15, t=t, expr="triste", look=(0, .5), **GENTE[2])
def h_ahorros(cr, t, d): bg(cr, (84, 90, 100)); muro_cajas(cr, 0, 60, 16, 13, 150); spot(cr, 700, 620, 520, 470, .5); toon(cr, 700, 1030, 1.2, t=t, expr="triste", look=(.6, .2), hl=(-110, -170), hr=(150, -270), **{**GENTE[1], "pelo": (190, 188, 184)}); cr.rectangle(1040, 700, 330, 210); ink(cr, (30, 32, 38), 12); cr.rectangle(1040, 660, 330, 44); ink(cr, (176, 158, 116), 9)
def h_cancer(cr, t, d): bg(cr, (116, 136, 140)); cr.rectangle(-W, 880, 3 * W, H); ink(cr, (90, 104, 108), 9); cr.rectangle(1000, 170, 460, 340); ink(cr, (170, 200, 206), 11); line(cr, [(1230, 170), (1230, 510)], 8); toon(cr, 600, 1010, 1.2, t=t, expr="triste", look=(.5, .3), hl=(-100, -160), hr=(100, -160), **{**GENTE[5], "pelo": (120, 110, 104)}); rr(cr, 1000, 700, 620, 130, 20); ink(cr, WHITE, 10); cr.rectangle(970, 600, 34, 290); ink(cr, METAL, 8); line(cr, [(1700, 880), (1700, 300)], 14, METAL); rr(cr, 1655, 300, 90, 130, 20); ink(cr, (200, 226, 230), 8)
def h_paga(cr, t, d): room(cr, (130, 140, 136), (104, 96, 88), 860); banco(cr, 1380, 870, .8); [billete(cr, lerp(1300, 560, q), 560 - 200 * math.sin(q * 3.14), .95, q * 5, VERDE, "$") for i in range(5) for q in ((t * .6 + i * .2) % 1,)]; toon(cr, 460, 1010, 1.15, t=t, expr="normal", look=(1, 0), hr=(200, -300), **GENTE[1])
def h_anillo(cr, t, d): bg(cr, (56, 52, 68)); ell(cr, 960, 540, 430, 430); col(cr, (90, 84, 108)); cr.fill(); cr.push_group(); joya(cr, 960, 480, 2.6, t); cr.pop_group_to_source(); cr.paint_with_alpha(1 - .8 * ease((t - .6) / 1.4))
def h_versiones(cr, t, d):
    k = t > 3.4; bg(cr, INK); cr.save(); cr.rectangle(0, 0, 952, H); cr.clip(); bg(cr, TEAL); pistola(cr, 440, 560, 1.7, -.1, tapon=True); cr.restore(); cr.save(); cr.rectangle(968, 0, 960, H); cr.clip(); bg(cr, BRICK); 
    if k: pistola(cr, 1420, 400, 1.3, -.1); [toon(cr, 1190 + 240 * i, 1080, .8, t=t + i, expr="enfado", boca="habla", look=(-.4, 0), hr=(110, -400), **(POLI if i == 0 else {**POLI, "sombrero": "gorra", "sc": (90, 70, 50)})) for i in range(3)]
    else: text(cr, "?", 1440, 540, 420, "Bangers", WHITE, 14)
    cr.restore(); plate(cr, "DE JUGUETE", 475, 200, 110, t - 1.6, GOLD)
    if k: plate(cr, "DE VERDAD", 1440, 170, 100, t - 5.5, RED, WHITE)
def h_miedo(cr, t, d): bg(cr, (44, 46, 60)); toon(cr, 1330, 1030, 1.35, True, t=t, expr="susto", sudor=True, look=(1, 0), **GENTE[4], **ARRIBA); pistola(cr, 420, 520, 1.6, .02 * math.sin(t * 7), tapon=t > 3.2); spot(cr, 1330, 560, 430, 480, .45)
def h_duda(cr, t, d): rays(cr, (70, 74, 92), (78, 82, 102), t); ladron(cr, 960, 1040, 1.35, t=t, expr="triste", look=(math.sin(t * 2), -.4), hl=(-240, -330), hr=(240, -330)); [text(cr, "?", 960 + 480 * s, 420, 240, "Bangers", GOLD, 14) for s in (-1, 1)]
# ---------- 8 · el error ----------
def i_como(cr, t, d): rays(cr, (96, 88, 84), (106, 98, 94), t); huella(cr, 620, 540, 2.2) if t < 9 else None; equis(cr, 620, 540, t - 2.0, 3.0); cr.rectangle(1130, 330, 420, 420); ink(cr, (150, 142, 130), 11); ell(cr, 1340, 560, 150, 130); col(cr, INK); cr.fill(); equis(cr, 1340, 540, t - 2.8, 3.0)
def cocina(cr): room(cr, (186, 190, 160), (150, 120, 90), 880); cr.rectangle(-60, 130, 520, 230); ink(cr, WOOD, 10); line(cr, [(200, 130), (200, 360)], 7); cr.rectangle(1500, 130, 520, 230); ink(cr, WOOD, 10); line(cr, [(1740, 130), (1740, 360)], 7)
def i_bolsa(cr, t, d): cocina(cr); toon(cr, 560, 1020, 1.25, t=t, expr="feliz", look=(1, 0), hl=(-110, -170), hr=(230, -330), **BETO); bolson(cr, 930, 760, 1.25, .04 * math.sin(t * 5)); [(ell(cr, 850 + 50 * i, 780 + 230 * q, 9, 16), ink(cr, AGUA, 4)) for i in range(5) for q in ((t * 1.6 + i * .23) % 1,)]; ell(cr, 940, 1030, 220, 26); col(cr, AGUA, .8); cr.fill(); toon(cr, 1450, 1020, 1.15, True, t=t, expr="susto", look=(1, 0), hl=(-60, -300), hr=(60, -300), **ELLA)
def i_horno(cr, t, d): cocina(cr); horno(cr, 1130, 960, 1.15, t); toon(cr, 480, 1020, 1.2, t=t, expr="normal", look=(1, 0), hl=(-110, -170), hr=(230, -300), **ELLA); boom(cr, "¡AL HORNO!", 480, 210, 130, t - .4)
def i_fuego(cr, t, d): bg(cr, (255, 170, 80)); [(line(cr, [(0, y), (1920, y)], 16, INK), line(cr, [(0, y), (1920, y)], 8, GREY), [billete(cr, 150 + 330 * i, y - 60 + 6 * math.sin(t * 5 + i), 1.5, .08 * (-1) ** i, VERDE, "$") for i in range(6)]) for y in (330, 620, 910)]; [(cr.move_to(q, 1000), cr.curve_to(q + 50, 760, q - 50, 520, q + 40 * math.sin(t * 3 + q), 200), col(cr, WHITE, .4), cr.set_line_width(24), cr.stroke()) for q in (300, 780, 1260, 1700)]
def i_plan(cr, t, d): room(cr, (150, 120, 140), WOOD, 870); toon(cr, 1330, 1020, 1.25, True, t=t, expr="enfado", look=(1, 0), hl=(-60, -230), hr=(60, -230), **ELLA); toon(cr, 480, 1020, 1.15, t=t, expr="feliz", boca="silbido", look=(-1, -.3), hr=(190, -160), **BETO); rr(cr, 620, 760, 270, 200, 20); ink(cr, BRICK, 11); line(cr, [(700, 760), (700, 710), (810, 710), (810, 760)], 14); billete(cr, 760, 750, .8, .2, VERDE, "$")
def i_otra(cr, t, d):
    k = back(t / .3); bg(cr, (84, 48, 66)); toon(cr, 330, 1040, 1.1, t=t, expr="enfado", look=(1, 0), **ELLA)
    with at(cr, 1230, 520, k, .03): cr.rectangle(-470, -390, 940, 780); ink(cr, WHITE, 12); cr.save(); cr.rectangle(-430, -350, 860, 620); ink(cr, (150, 200, 214), 8, True); cr.clip(); ell(cr, 0, 420, 900, 260); col(cr, SAND); cr.fill(); toon(cr, -150, 330, .95, t=t, expr="feliz", **{**BETO, "sombrero": "paja"}); toon(cr, 160, 330, .9, t=t, expr="feliz", **GENTE[4]); cr.restore(); cr.new_path(); text(cr, "♥", 10, -240, 150, "DejaVu Sans", RED, 9, scale=1 + .1 * math.sin(t * 8))
def i_fiscal(cr, t, d): room(cr, (104, 92, 84), WOOD, 870); table(cr, 1350, 760, 620, 300, dark(WOOD, .85)); toon(cr, 1350, 1010, 1.05, True, t=t, expr="susto", look=(1, 0), piernas=False, hl=(-120, -250), hr=(120, -250), ropa=INK, pelo=(120, 110, 104)); cr.rectangle(1040, 800, 620, 250); ink(cr, dark(WOOD, .85), 9); cr.rectangle(1010, 770, 680, 40); ink(cr, WOOD, 9); toon(cr, 560, 1020, 1.25, t=t, expr="enfado", boca="habla", look=(1, 0), hl=(-140, -200), hr=(240, -340), **ELLA); bubble(cr, "BLA BLA BLA\nBLA BLA", 880, 240, 100, t - .2, (-170, 140))
def i_lineas(cr, t, d):
    bg(cr, (28, 40, 60)); R = np.random.default_rng(8); P = R.random((46, 2)) * (1800, 960) + (60, 60); n = int(clamp(t / 2.5) * 45); [line(cr, [tuple(P[i]), tuple(P[(i * 7 + 3) % 46])], 3, (70, 110, 150)) for i in range(n)]; [(rr(cr, x - 14, y - 24, 28, 48, 6), ink(cr, GOLD if i % 9 == 0 and t > 2.6 else (120, 160, 190), 5)) for i, (x, y) in enumerate(P)]; plate(cr, f"{int(300 * clamp(t / 2.2)):d}.000", 960, 480, 220, .5 + t, BONE)
def i_cadena(cr, t, d):
    bg(cr, (92, 66, 52)); ks = (BETO, VIT, ING, CHO, ARA); [papel(cr, 250 + 355 * i, 520, 310, 560, .03 * (-1) ** i, 0, (238, 226, 196)) for i in range(5)]; line(cr, [(250, 260), (1670, 260)], 9, RED); [toon(cr, 250 + 355 * i, 770, .78, t=t, expr="triste" if t > .6 + .5 * i else "malo", **k) for i, k in enumerate(ks)]; [equis(cr, 250 + 355 * i, 520, t - .6 - .5 * i, 1.8) for i in range(5)]
def i_aguanto(cr, t, d): corte(cr, t, foco=(960, 250, 1200, 280, .4)); text(cr, "✓", 960, 700, 260, "DejaVu Sans", (110, 190, 110), 14, scale=back((t - .8) / .25) if t > .8 else .001)
def i_matri(cr, t, d):
    bg(cr, (60, 24, 34)); q = ease((t - .5) / .25) * 80; toon(cr, 420, 1030, 1.15, t=t, expr="susto", look=(1, 0), **BETO); toon(cr, 1500, 1030, 1.15, True, t=t, expr="enfado", look=(-1, -.2), hl=(-60, -230), hr=(60, -230), **ELLA)
    for s in (-1, 1): cr.save(); cr.translate(s * q, 0); poly(cr, [(960, 200), (930, 380), (1000, 500), (920, 650), (960, 900), (960 + s * 700, 900), (960 + s * 700, 200)]); cr.clip(); text(cr, "♥", 960, 540, 620, "DejaVu Sans", RED, 14); cr.restore()
# ---------- 9 · ¿y el dinero? ----------
def j_juicio(cr, t, d):
    room(cr, (104, 78, 60), WOOD, 870); k = abs(math.sin(min(t, 1.2) * 5.2)); toon(cr, 1460, 800, .95, True, t=t, expr="enfado", look=(1, 0), piernas=False, hl=(-120, -250), hr=(170, -320 - 60 * k), ropa=INK, traje="liso", pelo=(200, 198, 194)); cr.rectangle(1150, 560, 620, 420); ink(cr, dark(WOOD, .8), 11); cr.rectangle(1110, 530, 700, 44); ink(cr, WOOD, 9); cr.rectangle(1110, 530, 700, 44); ink(cr, WOOD, 9); [toon(cr, 200 + 215 * i, 1010, .85, t=t + i, expr="triste", look=(1, -.3), **k2) for i, k2 in enumerate((ARA, BETO, CHO, ING))]; boom(cr, "¡TOC!", 1000, 330, 140, t - .35); plate(cr, "2010", 380, 200, 130, t - .8, GOLD)
def j_rejas(cr, t, d): room(cr, (110, 112, 116), (84, 82, 80), 880, False); [toon(cr, 330 + 420 * i, 1010, 1.0, t=t + i, expr="triste", look=(.3, 0), hl=(-120, -330), hr=(120, -330), **{**k, "traje": "preso", "sombrero": None}) for i, k in enumerate((ARA, BETO, CHO, ING))]; rejas(cr, 0, 1920, 0, 1080, 11, 26); plate(cr, "7 – 12,5 años", 960, 200, 130, t - 1.2, GOLD)
def j_uruguay(cr, t, d): v = (-57.2, -33.6, 85); mapa(cr, v, ("Uruguay",), c=GOLD); e = flecha(cr, proj(-58.9, -34.7, v), proj(-56.5, -33.6, v), ease((t - .8) / 1.2), RED, 32, -.2); toon(cr, *((e[0], e[1] - 30) if e else proj(-58.9, -34.7, v)), .55, t=t, expr="feliz", look=(1, 0), **VIT); plate(cr, "+21 años", 1500, 230, 130, t - .3, RED, WHITE); text(cr, "URUGUAY", *proj(-55.6, -34.0, v), 84, "Anton", WHITE, 9)
def j_libres(cr, t, d): calle(cr, t, CIELO); [toon(cr, 160 + 300 * i + t * 90, 1010, .95, walk=t * 8 + i, t=t, expr="feliz", look=(1, 0), **k) for i, k in enumerate((ING, CHO, BETO, ARA, VIT))]
def j_barras(cr, t, d):
    rays(cr, (50, 60, 74), (56, 66, 82), t); k = ease((t - .3) / 1.0); cr.rectangle(480, 900 - 640, 380, 640); ink(cr, VERDE, 12); text(cr, "19 M$", 670, 580, 130, "Anton", WHITE, 9); h = 640 * 1.5 / 19 * k; cr.rectangle(1060, 900 - h, 380, h + 1); ink(cr, GOLD, 12); text(cr, "1,5 M$", 1250, 770, 130, "Anton", GOLD, 9, a=k); line(cr, [(380, 902), (1540, 902)], 12, BONE)
def j_donde(cr, t, d): bg(cr, (44, 60, 70)); caja_fuerte(cr, 960, 560, 1.45, ease(t / .6), 1, lambda c: text(c, "?", 0, 0, 340, "Bangers", GOLD, 12))
def j_faltan(cr, t, d): bg(cr, (64, 58, 84)); [toon(cr, 230 + 230 * i, 1000, .82, t=t + i, look=(1, 0), **k) for i, k in enumerate((ARA, ING, BETO, CHO, VIT))]; [toon(cr, 1450 + 270 * i, 1000, .9, t=t, skin=INK, ropa=INK, pelo=INK, traje="liso", pant=INK, expr="dormido") for i in range(2)]; [text(cr, "?", 1450 + 270 * i, 700, 200, "Bangers", GOLD, 12, scale=1 + .06 * math.sin(t * 6 + i)) for i in range(2)]
def j_agarrate(cr, t, d): rays(cr, GOLD, light(GOLD, .22), t); ladron(cr, 960, 1040, 1.4, t=t, boca="habla", look=(math.sin(t * 3), 0), hl=(-200, -420), hr=(200, -420))
def j_abogado(cr, t, d): room(cr, (120, 90, 70), WOOD, 870); [(cr.rectangle(80 + 48 * i, 180 + 200 * j, 40, 150), ink(cr, (BRICK, TEAL, OLIVE, NAVY, RED)[(i + j) % 5], 6)) for i in range(9) for j in range(2)]; toon(cr, 960, 1020, 1.35, t=t, expr="feliz", look=(.3, 0), hl=(-120, -180), hr=(190, -330), ropa=INK, pelo=(30, 26, 24), bigote="fino", corbata=RED, delante=None); rr(cr, 1130, 610, 210, 150, 14); ink(cr, BRICK, 10); boom(cr, "¡PROTESTO!", 1480, 270, 130, t - .4, RED, GOLD)
def j_cine(cr, t, d):
    bg(cr, (30, 30, 40)); cr.rectangle(380, 110, 1160, 640); ink(cr, BONE, 14); cr.save(); cr.rectangle(394, 124, 1132, 612); cr.clip(); cr.translate(960, 430); cr.scale(.62, .62); cr.translate(-960, -540); corte(cr, t); cr.restore(); poly(cr, [(960, 1100), (394, 736), (1526, 736)]); col(cr, (255, 240, 180), .12); cr.fill(); [(rr(cr, 60 + 230 * i, 930, 190, 260, 40), ink(cr, dark(RED, .7), 10)) for i in range(8)]; toon(cr, 960, 1180, .95, t=t, expr="feliz", look=(0, -.6), piernas=False, hl=(-190, -430), hr=(190, -430), **ARA)
def j_joyeria(cr, t, d):
    k = t > 1.2; bg(cr, (196, 176, 150)); cr.rectangle(-W, 900, 3 * W, H); ink(cr, GREY, 9); cr.rectangle(260, 130, 1400, 770); ink(cr, (70, 60, 90), 13); cr.rectangle(330, 330, 780, 480); ink(cr, (200, 226, 230), 11); [joya(cr, 460 + 170 * i, 640, .85, t, ((130, 200, 220), (220, 120, 140), (140, 210, 150), (230, 200, 120))[i]) for i in range(4)]; rr(cr, 1190, 330, 380, 570, 12); ink(cr, (120, 90, 70), 11); toon(cr, 1390, 960, 1.05, t=t, expr="feliz", look=(-.5, 0), hl=(-190, -400), hr=(110, -170), **VIT)
    if k: plate(cr, "JOYERÍA", 960, 220, 150, t - 1.2, GOLD)
    [text(cr, "✦", 480 + 210 * i, 470 + 30 * (i % 2), 70 + 30 * math.sin(t * 9 + i), "DejaVu Sans", WHITE, 6) for i in range(3)]
def j_perfecto(cr, t, d): rays(cr, (60, 70, 92), (68, 78, 102), t); papel(cr, 960, 540, 1100, 640, -.02, 0); text(cr, "EL ROBO", 960, 400, 150, "Anton", INK, rot=-.02); text(cr, "PERFECTO", 960, 610, 250, "Anton", RED, rot=-.02); equis(cr, 960, 540, t - 1.9, 4.6, INK)
def j_contar(cr, t, d): bg(cr, (24, 26, 34)); ladron(cr, 960, 1040, 1.35, t=t, look=(math.sin(t * 2), 0), boca="recta", hl=(-120, -170), hr=(20, -390)); spot(cr, 960, 560, 420, 460, .7)
def j_diamantes(cr, t, d):
    rays(cr, (64, 52, 96), (74, 60, 110), t); R = np.random.default_rng(3); [joya_suelta(cr, 200 + 1520 * R.random(), (R.random() * 1100 + t * 160 * (1 + i % 3)) % 1200 - 60, .5 + .5 * R.random(), t + i) for i in range(18)]; toon(cr, 960, 1060, 1.2, t=t, expr="triste", look=(0, -.5), **{**GENTE[3], "ropa": (60, 62, 74)})
def joya_suelta(cr, x, y, s, t):
    with at(cr, x, y, s, .3 * math.sin(t * 2)): poly(cr, [(-90, -30), (-50, -80), (50, -80), (90, -30), (0, 90)]); ink(cr, (180, 226, 240), 10); line(cr, [(-90, -30), (90, -30)], 6); line(cr, [(-28, -30), (0, 88), (28, -30)], 6)
def j_bocadillo(cr, t, d):
    rays(cr, (64, 52, 96), (74, 60, 110), t)
    with at(cr, 960, 560, 1.9 * back(t / .3), -.06 + .03 * math.sin(t * 4)):
        cr.move_to(-330, 70); cr.line_to(250, 70); cr.curve_to(360, 70, 340, 130, 250, 150); cr.line_to(-270, 150); cr.curve_to(-350, 140, -350, 90, -330, 70); cr.close_path(); ink(cr, (214, 160, 92), 11); poly(cr, [(-320, 40)] + [(-320 + 50 * i, 76 if i % 2 else 50) for i in range(13)] + [(290, 30), (-320, 20)]); ink(cr, (120, 170, 90), 8); cr.rectangle(-316, 0, 590, 34); ink(cr, (214, 96, 84), 8)
        cr.move_to(-330, 0); cr.curve_to(-350, -140, -200, -150, 0, -150); cr.curve_to(100, -150, 170, -140, 200, -120); cr.curve_to(170, -90, 230, -70, 200, -40); cr.curve_to(240, -30, 230, 0, 260, 4); cr.close_path(); ink(cr, (226, 172, 100), 11); [line(cr, [(q, -120), (q + 40, -84)], 9, (180, 124, 66)) for q in (-240, -140, -40, 60)]

PLANOS = {
    "f1": [(None, f_calle, "boom"), ("Dentro", f_rehenes, "whoosh pop@.2")], "f2": [(None, f_pizza, "whoosh pop@.5 ding@.9"), ("silencio", f_silencio, "clac")], "f3": [(None, f_horas, "tictac tictac@1")],
    "f4": [(None, f_entran, "boom whoosh@.3"), ("encuentran", g_nada, "ding@.8"), ("pistolas", f_juguete, "clac pop@.3"), ("ni", f_nadie, "whoosh boom@.35")], "f5": [(None, f_vacio, "boom")],
    "f6": [(None, f_puertas, "sello@.1"), ("ventanas", f_ventanas, "sello sello@.2 sello@.35"), ("Había", f_tejados, "whoosh")], "f7": [(None, f_porque, "whoosh"), ("respuesta", f_brillante, "ding"), ("Pero", f_ridiculo, "nota")],
    "a1": [(None, a_mapa, "whoosh sello@.5")], "a2": [(None, a_pintor, "whoosh pop@.2"), ("clases", a_karate, "whoosh toc@.1")], "a3": [(None, a_idea, "pop@.3 ding@.5")], "a4": [(None, a_noche, "whoosh ding@2.7 ding@3")], "a5": [(None, a_dia, "whoosh flash@1.4")], "a6": [(None, a_truco, "whoosh pop@.6")],
    "a7": [(None, a_piensa, "pop"), ("plan", a_necesita, "papel whoosh@.5 ding@2")],
    "b1": [(None, b_mapa, "whoosh pop@1.6"), ("sucursal", b_fachada, "whoosh")], "b2": [(None, b_porque, "ding"), ("entenderlo", b_2001, "papel papel@.3 papel@.6 sello@1.2")], "b3": [(None, b_crisis, "whoosh boom@1.5"), ("gobierno", b_candado, "clac@.2"), ("gente", b_cola, "whoosh sello@.8")], "b4": [(None, b_corralito, "sello")],
    "b5": [(None, b_leccion, "papel papel@.3"), ("billetes", b_guarda, "whoosh clac@1.8")], "b6": [(None, b_cajas, "whoosh")], "b7": [(None, b_hucha, "nota ding@.8")],
    "c1": [(None, c_ficha, "papel")], "c2": [(None, ficha("ing", ING, "SEBASTIÁN\nGARCÍA BOLSTER", TEAL, x_llave), "clac pop@.25")], "c3": [(None, ficha("beto", BETO, "ALBERTO «BETO»\nDE LA TORRE", BRICK, x_blindado), "clac pop@.25")], "c4": [(None, ficha("chofer", CHO, "JULIÁN\nZALLOECHEVARRÍA", OLIVE, x_volante), "clac pop@.25")],
    "c5": [(None, ficha("vitette", {**VIT, "expr": "malo", "boca": "habla"}, "MARIO\nVITETTE", (92, 94, 116), lambda cr, t: bubble(cr, "BLA BLA BLA", 1390, 690, 130, t - .8, (-330, 60))), "clac pop@.25"), ("cuenta", c_teatro, "whoosh nota@.3")],
    "c6": [(None, c_pies, "whoosh"), ("desagüe", c_rio, "whoosh")], "c6b": [(None, c_moto, "whoosh riser"), ("dos", c_fotos, "flash flash@.7 boom@1.6"), ("catorce", c_calend, "papel papel@.3")], "c7": [(None, c_cava, "toc toc@.8"), ("Meses", c_tunel, "toc toc@.6 toc@1.2 pop@1.4")],
    "c8": [(None, c_problema, "boing"), ("desagüe", c_seco, "clac@.3")], "c9": [(None, c_dique, "boom@.5 riser@1.3"), ("escapar", c_sube, "ding")], "c10": [(None, c_barca, "pop@.3")], "c11": [(None, c_suscribe, "pop@.5 clac@2.2 ding@2.3"), ("este", c_nada, "whoosh")],
    "d1": [(None, d_fecha, "boom tictac@.6")], "d2": [(None, d_entran, "whoosh"), ("peluca", d_medico, "pop@.3"), ("Otro", d_gris, "whoosh ding@.3")], "d3": [(None, d_gritos, "boom"), ("Alguien", d_patrullas, "whoosh flash@.4 whoosh@.6")], "d4": [(None, d_tele, "clac"), ("Justo", d_queria, "ding")],
    "d5": [(None, d_radio, "whoosh clac@.4"), ("Dice", d_walter, "papel pop@.2")], "d6": [(None, d_sileo, "whoosh pop@.3")], "d7": [(None, d_calma, "pop@.3 pop@1.5"), ("Suelta", d_suelta, "whoosh whoosh@1.1")], "d8": [(None, d_cumple, "ding nota@.5 nota@1.6")],
    "d9": [(None, d_espera, "whoosh"), ("Ramallo", d_ramallo, "boom")], "d10": [(None, d_directo, "whoosh"), ("Murieron", d_tres, "nada")], "d11": [(None, d_recuerda, "clac pop@1.6")], "d12": [(None, d_paciencia, "whoosh sello@1.2")],
    "e1": [(None, e_mira, "whoosh"), ("nadie", e_suelo, "boom")], "e2": [(None, e_poderosa, "riser boom@1 boom@2.5 pop@2.6")], "e3": [(None, e_cuenta, "papel tictac@.6 tictac@1.6 pop@2.8"), ("Sale", e_minuto, "ding")], "e4": [(None, e_botin, "papel ding@.9 ding@1.6"), ("Todo", e_bolsas, "whoosh pop@.15 pop@.3")],
    "e5": [(None, e_millones, "riser sello@.5"), ("Si", e_kilos, "boing sello@.5"), ("Ahora", e_barca, "ding@.4")], "e6": [(None, e_pide, "clac pop@.9 pop@2")], "e7": [(None, e_respiran, "whoosh"), ("Tiene", e_logica, "nota")], "e8": [(None, e_giro, "boom sello@1.4"), ("Eran", e_tiempo, "tictac ding")],
    "g1": [(None, g_mueble, "whoosh riser@.7 pop@2.6")], "g2": [(None, g_pasan, "whoosh whoosh@.7 whoosh@1.4")], "g2b": [(None, g_trampa, "clac tictac@.5 tictac@1.5")], "g3": [(None, g_barcas, "whoosh"), ("dique", g_dique, "ding@.3")], "g4": [(None, g_oscuras, "whoosh"), ("Por", g_debajo, "whoosh")],
    "g5": [(None, g_furgo, "whoosh pop@.5 whoosh@3.2")], "g6": [(None, g_carga, "clac"), ("Arrancan", g_trafico, "riser")], "g7": [(None, g_radio, "clac pop@.3")], "g8": [(None, g_siete, "tictac"), ("recibe", f_entran, "boom"), ("Esperan", g_susto, "riser")],
    "g9": [(None, g_nada, "ding@.8"), ("Hay", f_juguete, "clac"), ("Y", g_nota, "papel")], "g10": [(None, g_verso, "papel pop@1 pop@2 pop@3")], "g11": [(None, g_poema, "boom@.8")],
    "h1": [(None, h_genios, "papel"), ("Pero", h_apaga, "nada")], "h2": [(None, h_ahorros, "nada"), ("Un", h_cancer, "nada")], "h3": [(None, h_paga, "papel"), ("Pero", h_anillo, "nada")], "h4": [(None, h_versiones, "clac pop@1.6 pop@5.5")], "h5": [(None, h_duda, "pop"), ("detalle", h_miedo, "boom")],
    "i1": [(None, i_como, "whoosh sello@2 sello@2.8")], "i2": [(None, i_bolsa, "whoosh"), ("Su", i_horno, "clac ding@.4")], "i3": [(None, i_fuego, "ding")], "i4": [(None, i_plan, "nota"), ("Con", i_otra, "flash boom@.1")], "i5": [(None, i_fiscal, "pop")], "i6": [(None, i_lineas, "riser tictac@.5 tictac@1.5"), ("banda", i_cadena, "sello@.6 sello@1.1 sello@1.6 sello@2.1")],
    "i7": [(None, i_aguanto, "ding@.8"), ("No", i_matri, "boom@.4")], "j1": [(None, j_juicio, "toc boom@.35"), ("cuatro", j_rejas, "clac pop@1.2"), ("Vitette", j_uruguay, "whoosh pop@.3")], "j2": [(None, j_libres, "whoosh"), ("Se", j_barras, "whoosh ding@1"), ("El", j_donde, "clac")], "j2b": [(None, j_faltan, "whoosh")],
    "j3": [(None, j_agarrate, "pop"), ("conductor", j_abogado, "toc boom@.4")], "j4": [(None, j_cine, "whoosh")], "j5": [(None, j_joyeria, "ding ding@1.2")], "j6": [(None, j_perfecto, "papel sello@1.9"), ("perfecto", j_contar, "nada")],
    "j7": [(None, j_diamantes, "whoosh ding"), ("bocadillo", j_bocadillo, "boom")],
}
