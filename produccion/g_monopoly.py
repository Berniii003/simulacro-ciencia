"""GOLPE MAESTRO · Short G5: ¿Por qué el Monopoly delató al robo del siglo? (tren correo de Glasgow, Inglaterra, 1963).
Estética clásica (GOLPE.md). Hilo visual: el tablero, que va de la mesa de la granja a la mesa del juez. Daly, siempre con barba y jersey verde azulado."""
from golpe import *
NAME = "G5_monopoly"; GIRO = "giro"
CLAVE = {k: "a" for k in "MONOPOLY BILLETES INGLATERRA TREN GUANTE BATERIA LIBRAS MAYFAIR MIL GRANJA JUEGO PLAN VAQUERO KETCHUP JOHN DALY SALVO ABOGADO ABSUELTO TARJETA SUSCRIBETE BANCO".split()} | {k: "r" for k in "VERDAD ASALTAR ROJA CABEZA GRACIA BORRAR COBRO NO POLICIA HUELLAS NADA CARCEL TREINTA ANOS LADRONES".split()}
NOCHE = (44, 54, 78); CAMPO = (112, 122, 82); COCINA = (150, 138, 104); PARED = (118, 104, 88); LIB = (128, 164, 118); CIELO = (158, 178, 172)
JEFE = {}; GOR = dict(ropa=(124, 74, 58), sombrero="gorra", sc=(92, 80, 64), mascara=True, corbata=TEAL); RAY = dict(traje="rayas", mascara=True, sombrero="boina", sc=INK, bigote=None)
DALY = dict(traje="liso", ropa=(72, 118, 120), pelo=(64, 42, 30), barba=True); POLI = dict(traje="policia", sombrero="casco", sc=(36, 44, 72), bigote="morsa", pelo=(120, 72, 42))
VAQ = dict(traje="peto", sombrero="paja", pelo=(176, 104, 56), nariz=1.3); LIMP = dict(traje="liso", ropa=(150, 120, 84), sombrero="gorra", sc=OLIVE, bigote="fino", pelo=(48, 38, 34)); MAQ = dict(traje="liso", ropa=(60, 76, 104), sombrero="gorra", sc=(40, 46, 60), pelo=(170, 166, 158))
def peluca(cr, x, y, s):
    """Peluca de juez o abogado inglés; (x,y) = pies del muñeco."""
    with at(cr, x, y - 412 * s, s):
        cr.move_to(-118, -20); cr.curve_to(-140, -170, 140, -170, 118, -20); cr.curve_to(70, -92, -70, -92, -118, -20); cr.close_path(); ink(cr, BONE, 8)
        for q in (-1, 1): [(rr(cr, q * 134 - 34, -44 + 40 * i, 68, 38, 18), ink(cr, BONE, 7)) for i in range(4)]
        [(cr.arc(q, -100 + abs(q) * .3, 20, 3.3, 6.1), col(cr, (170, 160, 140)), cr.set_line_width(6), cr.stroke()) for q in (-60, -20, 20, 60)]
def cocina(cr, y=1190):
    room(cr, COCINA, WOOD, y); cr.rectangle(70, 330, 250, 270); ink(cr, NOCHE, 12); line(cr, [(195, 330), (195, 600)], 9, BONE); line(cr, [(70, 465), (320, 465)], 9, BONE)
    cr.rectangle(720, 360, 320, 26); ink(cr, WOOD, 7); [(rr(cr, 740 + i * 74, 290, 56, 70, 8), ink(cr, (BRICK, TEAL, GOLD, OLIVE)[i], 6)) for i in range(4)]
def lampara(cr, x=540): line(cr, [(x, -60), (x, 180)], 9); poly(cr, [(x - 46, 180), (x + 46, 180), (x + 120, 262), (x - 120, 262)]); ink(cr, OLIVE, 9); ell(cr, x, 268, 40, 20); ink(cr, (250, 226, 150), 6)
def partida(cr, t):
    cocina(cr); lampara(cr); a = math.sin(t * 7); poly(cr, [(430, 270), (650, 270), (1050, 1200), (30, 1200)]); col(cr, (250, 230, 160), .2); cr.fill()
    toon(cr, 300, 1070, .92, t=t, expr="feliz", look=(.4, .6), hl=(-100, -190), hr=(110, -230), piernas=False, **GOR); toon(cr, 790, 1070, .92, t=t + 1, expr="susto", sudor=True, look=(-.4, .8), hl=(-110, -220), hr=(100, -200), piernas=False, **RAY)
    ladron(cr, 540, 1010, 1.0, t=t, expr="malo", boca="sonrisa", look=(.3 * a, .7), hl=(-150, -330 - 30 * a), hr=(150, -330 + 30 * a), piernas=False)
    [(fajo(cr, 540 + q * 150, 1010 - 330 + 30 * a * q * -1 - 30 - 30 * i, .8, .1 * q * i)) for q in (-1, 1) for i in range(2)]
    cr.rectangle(-40, 890, 1160, 420); ink(cr, WOOD, 12); [line(cr, [(-40, q), (1120, q)], 5, dark(WOOD, .75)) for q in (1000, 1110, 1220)]
    tablero(cr, 540, 1060, .92, 0, .52, 7); monton(cr, 130, 1080, 260, 190, 22, 3, sim="£", s=.7); monton(cr, 950, 1080, 260, 170, 22, 8, sim="£", s=.7); y = abs(math.sin(t * 6)) * 60; dado(cr, 490, 1040 - y, .7, t * 5, 6); dado(cr, 590, 1070 - y * .7, .7, -t * 4, 3)
def p_juego(cr, t, d): partida(cr, t)
def p_billetes(cr, t, d):
    bg(cr, WOOD); [line(cr, [(-50, q), (1130, q + 14)], 6, dark(WOOD, .75)) for q in range(120, 1900, 200)]; tablero(cr, 500, 800, 1.5, -.2, 1, 12); y = lerp(-300, 0, back(t / .25)); limb(cr, (1200, 200), (1000, 400), (720, 640 + y), 130, (48, 44, 54)); [billete(cr, 600 + 26 * i, 760 - 24 * i + y, 2.0, -.25 + .13 * i, sim="£") for i in range(4)]; ell(cr, 720, 650 + y, 92, 78); ink(cr, SKIN, 11); boom(cr, "¡COMPRO!", 470, 380, 170, t - .25)
def p_mapa(cr, t, d):
    k = ease(t / 1.2); v = (lerp(3, -1.4, k), lerp(49, 53, k), lerp(26, 84, k)); mapa(cr, v, ("United Kingdom",)); x, y = proj(-.67, 51.88, v); pin(cr, x, y, t - .4, 1.3, NAVY); plate(cr, "INGLATERRA", 540, 1100, 130, t - .3); plate(cr, "1963", 540, 300, 160, t - .9, GOLD, INK, .05)
def campo(cr, y=1130, luna=True):
    bg(cr, NOCHE); R = np.random.default_rng(3); [(ell(cr, R.uniform(0, W), R.uniform(30, 600), 4, 4), col(cr, BONE, .8), cr.fill()) for _ in range(40)]
    if luna: ell(cr, 210, 330, 84, 84); ink(cr, (240, 228, 188), 9)
    cr.move_to(-200, y); cr.curve_to(100, y - 260, 400, y - 60, 620, y - 160); cr.curve_to(800, y - 240, 1000, y - 100, 1300, y - 180); cr.line_to(1300, y + 40); cr.line_to(-200, y + 40); cr.close_path(); ink(cr, (58, 76, 72), 8); cr.rectangle(-W, y, 3 * W, H); ink(cr, (74, 88, 66), 9)
def via(cr, y): cr.rectangle(-W, y, 3 * W, 60); ink(cr, (110, 104, 96), 7); [(cr.rectangle(q * 90 - 40, y + 8, 52, 30), ink(cr, WOOD, 5)) for q in range(15)]; cr.rectangle(-W, y - 10, 3 * W, 16); ink(cr, GREY, 6)
def vagon(cr, x, y, w=720, t=0, c=(128, 46, 48)):
    """Vagón correo; (x,y) = esquina inferior izquierda."""
    rr(cr, x, y - 420, w, 380, 26); ink(cr, c, 11); rr(cr, x - 12, y - 450, w + 24, 54, 24); ink(cr, GREY, 9); cr.rectangle(x + 6, y - 180, w - 12, 20); ink(cr, GOLD, 5)
    [(rr(cr, x + 50 + i * 120, y - 350, 76, 100, 10), ink(cr, (250, 222, 140), 7)) for i in range(int((w - 60) // 120)) if i != 2]; cr.rectangle(x + 280, y - 370, 130, 320); ink(cr, (40, 36, 40), 8)
    for q in (110, 210, w - 210, w - 110): ell(cr, x + q, y - 30, 42, 42); ink(cr, INK, 7); ell(cr, x + q, y - 30, 16, 16); ink(cr, GREY, 5)
def p_asalto(cr, t, d):
    campo(cr); via(cr, 1080); vagon(cr, 330, 1090, 900); rr(cr, 440, 540, 360, 70, 8); ink(cr, BONE, 6); text(cr, "CORREO", 620, 576, 60, "Anton", RED)
    for i, V in enumerate((GOR, JEFE, RAY)): x = 640 - i * 250 - t * 150; (ladron if V is JEFE else toon)(cr, x, 1290 - 20 * (i % 2), .92, flip=True, t=t + i, walk=t * 12 + i, look=(1, 0), hl=(-175, -520), hr=(175, -520), **({"expr": "malo"} | V)); saco(cr, x, 1290 - 20 * (i % 2) - 495 - 10 * abs(math.sin(t * 12 + i)), 1.35, .1 * math.sin(t * 9 + i))
    boom(cr, "¡AL SACO!", 560, 330, 150, t - .2)
def p_parar(cr, t, d):
    campo(cr); semaforo(cr, 760, 1180, 1.0, True, False, 0, t); toon(cr, 200, 1280, 1.0, t=t, expr="normal", look=(1, -.7), hl=(-90, -150), hr=(110, -380), **GOR); ladron(cr, 460, 1300, .95, t=t, look=(1, -.8), hl=(-100, -170), hr=(100, -170)); [text(cr, "?", 200 + 240 * i, 600 - 40 * i, 190, "Bangers", GOLD, 12, rot=.2 * math.sin(t * 7 + i)) for i in (0, 1)]
def p_guante(cr, t, d): campo(cr, luna=False); semaforo(cr, 540, 1650, 1.42, t < .3, False, ease(t / .35), t); boom(cr, "¡PLAF!", 270, 450, 150, t - .3, GOLD, RED)
def p_bateria(cr, t, d):
    campo(cr, luna=False); on = t > .45; semaforo(cr, 720, 1290, 1.12, False, on, 1, t); cr.move_to(330, 1060); cr.curve_to(400, 800, 560, 760, 640, 440); col(cr, INK); cr.set_line_width(20); cr.stroke(); cr.move_to(330, 1060); cr.curve_to(400, 800, 560, 760, 640, 440); col(cr, RED); cr.set_line_width(9); cr.stroke()
    rr(cr, 130, 1050, 340, 220, 16); ink(cr, (60, 64, 72), 11); cr.rectangle(130, 1100, 340, 60); ink(cr, GOLD, 6); text(cr, "+        -", 300, 1130, 70, "Anton", INK); [(cr.rectangle(x, 1010, 50, 42), ink(cr, GREY, 7)) for x in (180, 370)]
    if on: boom(cr, "¡CLIC!", 270, 700, 150, t - .45, RED, INK)
def p_maq(cr, t, d):
    room(cr, (92, 104, 100), (84, 78, 72), 1190, False); cr.rectangle(90, 340, 330, 300); ink(cr, NOCHE, 13); [(ell(cr, 860, 420 + i * 170, 66, 66), ink(cr, BONE, 10), line(cr, [(860, 420 + i * 170), (894, 392 + i * 170)], 8, RED)) for i in range(2)]
    toon(cr, 540, 1290, 1.4, t=t, expr="triste", look=(-.2, .3), hl=(-140, -170), hr=(176, -400), **{k: v for k, v in MAQ.items() if k not in ("sombrero", "sc")})
    with at(cr, 540, 1290 - 412 * 1.4 + 6 * math.sin(t * 5 + 540), 1.4): cr.save(); cr.move_to(-120, -10); cr.curve_to(-124, -150, 124, -150, 120, -10); cr.close_path(); cr.clip(); poly(cr, [(-140, -84), (140, -112), (140, -64), (-140, -36)]); ink(cr, WHITE, 7); cr.restore(); cr.new_path()
def p_gorra(cr, t, d):
    bg(cr, (52, 54, 58)); [line(cr, [(q * 200 - 300, -20), (q * 200 - 300, 1950)], 6, (40, 42, 46)) for q in range(9)]; ell(cr, 540, 860, 420, 300); col(cr, (226, 208, 160), .5); cr.fill()
    with at(cr, 540, 960, 2.0, -.14): hat(cr, "gorra", (40, 46, 60)); ell(cr, -10, -110, 20, 20); ink(cr, GOLD, 5)
def p_cadena(cr, t, d):
    campo(cr); via(cr, 700); vagon(cr, 420, 710, 800); cr.move_to(760, 700); cr.line_to(1300, 700); cr.line_to(1300, 1320); cr.line_to(200, 1320); cr.close_path(); ink(cr, CAMPO, 9)
    for i, (V, x, y) in enumerate(((RAY, 860, 960), (GOR, 580, 1120), (JEFE, 270, 1290))): (ladron if V is JEFE else toon)(cr, x, y, .82 + .08 * i, t=t + i, look=(.6, .3), hl=(-140, -170), hr=(140, -190), **V)
    for i in range(5): u = (t * .55 + i / 5) % 1; saco(cr, lerp(960, 60, u), lerp(800, 1240, u) - 40 * abs(math.sin(u * 9.4)), .8, .3 * math.sin(u * 9))
    plate(cr, "120 SACOS", 540, 330, 150, t - .25, GOLD)
def p_monton(cr, t, d): rays(cr, OLIVE, light(OLIVE, .12), t); monton(cr, 540, 1290, 1080, 480, 130, 6, ease(t / .5), sim="£", s=1.05); (ladron(cr, 540, 880, .72, t=t, expr="feliz", hl=(-170, -430), hr=(170, -430), piernas=False), monton(cr, 540, 1290, 1080, 400, 110, 9, 1, sim="£", s=1.05)) if t > .45 else None; plate(cr, "2.600.000 £", 540, 330, 150, t - .1, GOLD)
def p_mayfair(cr, t, d):
    n = int(6000 * ease(t / (d * .7))); bg(cr, (206, 214, 186)); [line(cr, [(-50, q), (1130, q)], 4, (186, 196, 164)) for q in range(100, 1900, 90)]; cr.rectangle(190, 420, 700, 860); ink(cr, BONE, 14); cr.rectangle(190, 420, 700, 190); ink(cr, NAVY, 12); text(cr, "MAYFAIR", 540, 518, 140, "Anton", WHITE); text(cr, "400 £", 540, 1200, 110, "Anton", INK)
    R = np.random.default_rng(2); [casita(cr, 250 + (i % 7) * 97, 700 + (i // 7) * 105 - 260 * (1 - ease((t - i * .035) / .15)), 1.35, RED if (i * 5) % 4 == 0 else (84, 128, 84)) for i in range(28) if t > i * .035]; stamp(cr, f"× {n:,}".replace(",", "."), 540, 300, 150, t)
def granja(cr, t, noche=True):
    campo(cr) if noche else (bg(cr, CIELO), nubes(cr, t), cr.rectangle(-W, 1010, 3 * W, H), ink(cr, CAMPO, 9), [line(cr, [(-60, q), (1140, q - 30)], 6, dark(CAMPO, .85)) for q in (1120, 1240, 1380)])
    cr.rectangle(330, 700, 560, 400); ink(cr, SAND, 11); poly(cr, [(280, 710), (400, 480), (820, 480), (940, 710)]); ink(cr, BRICK, 11); cr.rectangle(700, 400, 70, 130); ink(cr, BRICK, 8); cr.rectangle(560, 860, 110, 240); ink(cr, WOOD, 9); lz = (250, 218, 130) if noche else (96, 116, 126)
    [(cr.rectangle(x, 780, 110, 100), ink(cr, lz, 8), line(cr, [(x + 55, 780), (x + 55, 880)], 6)) for x in (390, 730)]; [(ell(cr, 736 + 24 * i + 10 * math.sin(t * 3 + i), 350 - 60 * i, 30 + 10 * i, 24 + 8 * i), col(cr, WHITE, .6), cr.fill()) for i in range(3)]
def p_granja(cr, t, d): granja(cr, t); auto(cr, lerp(-200, 240, ease(t / .8)), 1270, 1.0, OLIVE, t * (t < .8)); auto(cr, lerp(100, 780, ease(t / .8)), 1290, 1.05, OLIVE, t * (t < .8)); plate(cr, "ESCONDITE", 540, 290, 130, t - .5)
def p_aburre(cr, t, d):
    cocina(cr); reloj(cr, 540, 420, 120, t * 3); [(ladron if V is JEFE else toon)(cr, x, 1280, 1.0, t=t * .4 + i, expr="dormido" if i == 1 else "triste", look=(0, .5), tilt=(.2, -.14, .1)[i], hl=(-90, -150), hr=(100, -160), **V) for i, (V, x) in enumerate(((GOR, 200), (JEFE, 540), (RAY, 880)))]; [text(cr, "Z", 640 + 60 * i, 650 - 60 * i, 80 + 24 * i, "Bangers", WHITE, 8) for i in range(2)]
def p_caja(cr, t, d):
    rays(cr, TEAL, light(TEAL, .14), t); y = lerp(1700, 0, back(t / .3)); ladron(cr, 540, 1330, 1.35, t=t, expr="feliz", look=(0, -.4), hl=(-240, -330), hr=(240, -330)); cr.translate(0, y)
    rr(cr, 190, 800, 700, 330, 16); ink(cr, RED, 14); rr(cr, 230, 840, 620, 250, 10); ink(cr, BONE, 8); text(cr, "MONOPOLY", 540, 965, 170, "Anton", RED, maxw=560); [(ell(cr, x, 965, 46, 52), ink(cr, SKIN, 9)) for x in (190, 890)]; cr.translate(0, -y); boom(cr, "¡A JUGAR!", 540, 340, 150, t - .3)
def p_irse(cr, t, d): granja(cr, t, False); x = 260 + 420 * t; auto(cr, x, 1290, 1.35, OLIVE, t); [(ell(cr, x - 340 - 60 * i, 1270 - 10 * i, 50 - 8 * i, 36 - 5 * i), col(cr, WHITE, .7), cr.fill()) for i in range(4)]; plate(cr, "PASO 1: IRSE", 540, 300, 120, t - .1)
def fregona(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot): line(cr, [(0, -420), (0, 0)], 30); line(cr, [(0, -420), (0, 0)], 16, GOLD); rr(cr, -60, -20, 120, 36, 10); ink(cr, GREY, 8); [(rr(cr, -62 + i * 25, 12, 24, 84 - 8 * (i % 2), 10), ink(cr, BONE, 6)) for i in range(5)]
def p_pagar(cr, t, d): cocina(cr); k = ease(t / .4); ladron(cr, 260, 1290, 1.15, t=t, look=(1, 0), hl=(-90, -160), hr=(lerp(110, 230, k), -290)); fregona(cr, 960, 1190, 1.15, .06); toon(cr, 780, 1290, 1.15, t=t, expr="feliz", look=(-1, 0), hl=(-170, -290), hr=(150, -330), **LIMP); fajo(cr, 560, 940, 1.1, .1); fajo(cr, 556, 900, 1.1, -.05); plate(cr, "PASO 2: LIMPIAR", 540, 300, 120, t - .15, GOLD)
def p_cobro(cr, t, d): rays(cr, (150, 120, 84), (164, 134, 98), t); toon(cr, 540, 1320, 1.5, t=t, expr="feliz", look=(.5 * math.sin(t * 8), .5), hl=(-90, -290), hr=(90, -290), **LIMP); [billete(cr, 540 + 74 * (i - 2.5), 880 - 30 * abs(math.sin(t * 9 + i)) - 40 * (2.5 - abs(i - 2.5)), 1.35, (i - 2.5) * .2, sim="£") for i in range(6)]; plate(cr, "SE CUENTA…", 540, 330, 130, t - .1)
def lata(cr, x, y, s=1.0, c=TEAL, rot=0.0):
    with at(cr, x, y, s, rot): cr.rectangle(-44, -110, 88, 110); ink(cr, GREY, 8); cr.rectangle(-44, -84, 88, 58); ink(cr, c, 6); ell(cr, 0, -110, 44, 14); ink(cr, light(GREY, .4), 6)
def desorden(cr, t, huellas=0):
    cocina(cr); [saco(cr, x, y, 1.15, r) for x, y, r in ((130, 1230, -.1), (290, 1270, .06), (960, 1240, .1))]; table(cr, 580, 960, 620, 260); [lata(cr, 350 + i * 82, 944, .9, (TEAL, RED, OLIVE)[i % 3], (0, 0, 1.4)[i % 3] if i < 5 else 0) for i in range(3)]; ketchup(cr, 660, 944, .52); tablero(cr, 800, 920, .26, .1, .5)
    [billete(cr, a, b, .7, r, sim="£") for a, b, r in ((420, 1290, .3), (640, 1300, -.4), (820, 1310, .2), (520, 1240, -.1))]
    [huella(cr, a, b, .55, RED, 1, r) for a, b, r in ((195, 720, .2), (520, 700, -.3), (880, 640, .3), (400, 1080, 0), (700, 1080, .3), (560, 520, .1), (930, 860, -.2))[:huellas]]
def p_nolimpia(cr, t, d): desorden(cr, t); fregona(cr, 860, 1200, 1.2, .1); line(cr, [(840, 700), (1080, 560)], 4, WHITE); [line(cr, [(880 + 60 * i, 676 - 34 * i), (890 + 62 * i, 790 - 60 * i)], 4, WHITE) for i in range(4)]; stamp(cr, "SIN LIMPIAR", 540, 420, 160, t - .3)
def p_vaquero(cr, t, d): granja(cr, t, False); vaca(cr, 280, 1300, 1.25, t); toon(cr, 800, 1300, 1.15, True, t=t, expr="susto", look=(-.4, -.4), hl=(-120, -170), hr=(170, -420), **VAQ); bubble(cr, "¡AHÍ PASA\nALGO RARO!", 700, 420, 96, t - .2, (70, 240))
def p_poli(cr, t, d): bg(cr, INK); cr.rectangle(-W, 1200, 3 * W, H); ink(cr, (60, 54, 50), 8); k = ease(t / .2); cr.rectangle(300, 280, 480, 920); ink(cr, (244, 224, 160), 12); poly(cr, [(300, 280), (300 - 200 * k, 220), (300 - 200 * k, 1270), (300, 1200)]); ink(cr, WOOD, 11); toon(cr, 540, 1250, 1.25, t=t, expr="enfado", look=(0, 0), hl=(-150, -330), hr=(150, -330), **POLI); boom(cr, "¡POLICÍA!", 540, 340, 140, t - .1, RED, GOLD)
def p_restos(cr, t, d): desorden(cr, t); toon(cr, 330, 1300, 1.0, t=t, expr="susto", look=(.8, -.6), hl=(-110, -170), hr=(170, -400), **POLI); boom(cr, "¡ANDA!", 740, 400, 150, t - .3)
def p_huellas(cr, t, d): desorden(cr, t, 1 + int(t / .1)); lupa(cr, 540 + 30 * math.sin(t * 4), 690, 1.2, dentro=lambda c: huella(c, 0, 0, 1.1, RED, 1, .1))
def p_ketchup(cr, t, d): rays(cr, (196, 160, 90), (206, 172, 104), t); ketchup(cr, 540, 1250, 2.0, .05 * math.sin(t * 8)); huella(cr, 500, 760, .95, WHITE, 1, .2); flecha(cr, (900, 480), (640, 720), ease((t - .15) / .3), NAVY, 30); boom(cr, "¡UNA!", 850, 420, 130, t - .1)
def p_tabhuella(cr, t, d): bg(cr, WOOD); [line(cr, [(-50, q), (1130, q + 14)], 6, dark(WOOD, .75)) for q in range(120, 1900, 200)]; tablero(cr, 540, 780, 1.5, .1, 1, 5); [huella(cr, a, b, 1.1, RED, 1, r) for i, (a, b, r) in enumerate(((360, 600, .2), (700, 680, -.3), (460, 950, .4), (740, 990, 0))) if t > .1 * i]; boom(cr, "¡PILLADOS!", 540, 290, 140, t - .35, RED, GOLD)
def p_giro(cr, t, d):
    bg(cr, (34, 36, 48)); poly(cr, [(540, -100), (100, 1150), (980, 1150)]); col(cr, (240, 214, 130), .8); cr.fill(); ell(cr, 540, 1150, 440, 110); col(cr, (240, 214, 130)); cr.fill(); tablero(cr, 540, 860 + 16 * math.sin(t * 3), 1.0, .08 * math.sin(t * 2), .9, 4); text(cr, "¿…?", 540, 400, 200, "Bangers", GOLD, 12)
def p_salva(cr, t, d):
    y = 1040 + 14 * math.sin(t * 4); bg(cr, CIELO); nubes(cr, t, 330); toon(cr, 540, y + 270, 1.3, t=t, expr="feliz", look=(0, -.3), hl=(-210, -340), hr=(210, -340), piernas=False, **DALY); cr.rectangle(-W, 1130, 3 * W, H); ink(cr, TEAL, 10)
    [(cr.arc(x * 180 + 30 * math.sin(t * 3), 1150 + j * 90, 60, 3.5, 5.9), col(cr, light(TEAL, .35)), cr.set_line_width(9), cr.stroke()) for x in range(-1, 8) for j in (1, 2, 3)]; tablero(cr, 540, y + 60, 1.05, .04 * math.sin(t * 4), .34); boom(cr, "¡SALVADO!", 540, 370, 150, t - .1)
def p_daly(cr, t, d):
    room(cr, PARED, WOOD, 1300, False); [line(cr, [(0, q), (1080, q)], 5, dark(PARED, .82)) for q in range(260, 1300, 130)]; toon(cr, 540, 1310, 1.4, t=t, expr="normal", look=(.3 * math.sin(t * 3), 0), hl=(-160, -240), hr=(160, -240), **DALY); rr(cr, 300, 930, 480, 170, 12); ink(cr, INK, 10); text(cr, "J. DALY", 540, 1015, 120, "Anton", BONE); plate(cr, "EL ACUSADO", 540, 330, 130, t - .3)
def p_solo(cr, t, d):
    rays(cr, NAVY, light(NAVY, .1), t); O = ((tablero, "JUEGO"), (0, "KÉTCHUP"), (0, "SACOS"), (0, "CAMIÓN")); papel(cr, 540, 780, 820, 960, .02); text(cr, "HUELLAS DE DALY", 540, 400, 100, "Anton", INK)
    for i, n in enumerate(("JUEGO", "KÉTCHUP", "SACOS", "CAMIÓN")):
        y = 570 + i * 165; text(cr, n, 220, y, 100, "Anton", INK, align=0)
        if t > .12 * i: huella(cr, 790, y, .62, RED) if i == 0 else line(cr, [(740, y), (840, y)], 18, GREY)
def p_nada(cr, t, d): p_solo(cr, 2 + t, d); stamp(cr, "NADA MÁS", 560, 900, 190, t)
def sala(cr): room(cr, (104, 74, 58), (84, 58, 44), 1200, False); [(cr.rectangle(30 + i * 210, 330, 180, 620), ink(cr, (120, 86, 66), 8)) for i in range(5)]; cr.rectangle(-W, 270, 3 * W, 40); ink(cr, GOLD, 7)
def toga(c): poly(c, [(-66, -292), (66, -292), (112, -150), (134, -24), (-134, -24), (-112, -150)]); ink(c, (38, 36, 44), 9); poly(c, [(-26, -292), (26, -292), (34, -200), (0, -222), (-34, -200)]); ink(c, WHITE, 6)
def p_abogado(cr, t, d):
    sala(cr); g = 14 * math.sin(t * 9); toon(cr, 370, 1290, 1.3, t=t, expr="malo", boca="habla", look=(.8, -.2), hl=(-150, -190), hr=(190, -450 + g), pelo=None, ropa=(38, 36, 44), delante=toga); peluca(cr, 370, 1290 - 4 * math.sin(t * 5 + 370), 1.3); table(cr, 830, 1040, 380, 260); tablero(cr, 830, 1010, .5, 0, .45, 3); bubble(cr, "¡UN MOMENTO!", 640, 420, 110, t - .1, (-160, 210))
def p_antes(cr, t, d):
    room(cr, (150, 112, 104), WOOD, 1180); frame(cr, 220, 460, 180, 200, GOLD, OLIVE); frame(cr, 860, 460, 180, 200, GOLD, TEAL); toon(cr, 290, 1210, 1.1, t=t, expr="feliz", look=(.7, .4), hl=(-90, -200), hr=(120, -300), **DALY); toon(cr, 790, 1210, 1.05, traje="vestido", ropa=(112, 84, 118), pelo=(206, 204, 198), t=t + 1, expr="feliz", look=(-.7, .4), hl=(-120, -300), hr=(100, -200))
    table(cr, 540, 1040, 620, 260, WOOD, BONE); tablero(cr, 540, 1000, .62, 0, .42, 5); dado(cr, 540, 960 - 50 * abs(math.sin(t * 7)), .55, t * 5, 4); plate(cr, "¿Y SI FUE ANTES?", 540, 300, 120, t - .2, GOLD)
def p_juez(cr, t, d):
    sala(cr); k = abs(math.cos(min(t, .5) * 6.283 * 1.5)) if t < .5 else 0; toon(cr, 540, 1080, 1.25, t=t, expr="normal", look=(0, .3), hl=(-150, -200), hr=(210, -330 - 60 * k), pelo=None, ropa=RED, traje="liso", piernas=False); peluca(cr, 540, 1080 - 4 * math.sin(t * 5 + 540), 1.25); martillo(cr, 850, 660 - 60 * k, .8, .3 - .5 * k); cr.rectangle(120, 920, 840, 420); ink(cr, WOOD, 13); rr(cr, 180, 980, 720, 300, 10); ink(cr, dark(WOOD, .85), 8); cr.rectangle(80, 880, 920, 56); ink(cr, light(WOOD, .1), 11); stamp(cr, "ABSUELTO", 540, 1090, 180, t - .2, (70, 120, 80))
def p_tarjeta(cr, t, d):
    rays(cr, GOLD, light(GOLD, .22), t); speed(cr, t, a=.4)
    with at(cr, 540, 780, back(t / .25), -.06 + .02 * math.sin(t * 5)):
        cr.rectangle(-430, -290, 880, 600); col(cr, INK, .35); cr.fill(); cr.rectangle(-440, -300, 880, 600); ink(cr, (226, 150, 74), 14); cr.rectangle(-410, -270, 820, 540); col(cr, INK); cr.set_line_width(6); cr.stroke(); text(cr, "SALGA DE LA CÁRCEL", 0, -190, 105, "Anton", INK, maxw=760); cr.save(); cr.rectangle(-400, -120, 800, 380); cr.clip(); toon(cr, 60, 260, .72, t=t, walk=t * 12, expr="feliz", look=(1, 0), hl=(-150, -300), hr=(150, -340), **DALY); cr.restore(); cr.new_path(); rejas(cr, -400, -170, -120, 260, 3, 24)
def p_treinta(cr, t, d):
    room(cr, (104, 108, 114), (84, 82, 80), 1230, False); [line(cr, [(0, q), (1080, q)], 5, (86, 90, 96)) for q in range(200, 1230, 125)]
    for i in range(7): f = i > 3; toon(cr, (130 + i * 270) if not f else (265 + (i - 4) * 270), 1060 if not f else 1290, .86, traje="preso", t=t + i, expr=("triste", "enfado", "susto", "triste")[i % 4], look=(.2, 0), hl=(-80, -150), hr=(80, -150), pelo=((58, 38, 26), INK, (150, 96, 50), (110, 106, 100))[i % 4], bigote=(None, "fino", "morsa", None)[i % 4])
    rejas(cr, 0, 1080, 0, 1920, 6, 24); plate(cr, "7 × 30 AÑOS", 540, 330, 160, t - .35, RED, WHITE)
def banco(cr, x, y, s=1.0):
    with at(cr, x, y, s): cr.rectangle(-330, -420, 660, 420); ink(cr, BONE, 11); poly(cr, [(-370, -420), (0, -600), (370, -420)]); ink(cr, SAND, 11); text(cr, "BANCO", 0, -478, 84, "Anton", INK); [(cr.rectangle(q - 30, -400, 60, 400), ink(cr, light(BONE, .4), 8)) for q in (-270, -140, 140, 270)]; rr(cr, -70, -250, 140, 250, 8); ink(cr, WOOD, 9)
def p_banco(cr, t, d):
    bg(cr, CIELO); nubes(cr, t, 330); cr.rectangle(-W, 1010, 3 * W, H); ink(cr, (120, 118, 116), 9); banco(cr, 540, 1020, 1.0); f = t % .4 < .2
    for i, x in enumerate((130, 400, 680, 950)): toon(cr, x, 1290, .9, t=t + i, expr="enfado", look=((540 - x) / 500, -.5), hl=(-90, -170), hr=(150 if x < 540 else 110, -380), traje="policia", sombrero="plato", pelo=(60, 44, 34)); [(ell(cr, q, 700, 70, 70), col(cr, RED if f == (q < 540) else (70, 110, 180), .7), cr.fill()) for q in (90, 990)]
def p_vacio(cr, t, d): room(cr, (128, 132, 128), (112, 104, 96), 1180, False); caja_fuerte(cr, 540, 760, 1.15, ease(t / .35), t, lambda c: [line(c, [(-200, -200), (-200 + 160 * math.cos(a), -200 + 160 * math.sin(a))], 5, WHITE) for a in (0, .5, 1.05, 1.57)]); boom(cr, "¿¿Y ELLOS??", 540, 340, 140, t - .15, BONE, RED)
def p_bucle(cr, t, d): partida(cr, t)

PLANOS = {
    "partida0": [(None, p_juego, "pop toc@.3"), ("billetes", p_billetes, "papel boom@.25")],
    "tren": [(None, p_mapa, "whoosh pop@.4 sello@.9"), ("asaltar", p_asalto, "whoosh boing@.2")],
    "guante": [(None, p_parar, "whoosh"), ("guante", p_guante, "whoosh boom@.3"), ("batería", p_bateria, "whoosh clac@.35 ding@.5")],
    "maquinista": [(None, p_maq, "whoosh"), ("Esa", p_gorra, "nota")],
    "botin": [(None, p_cadena, "whoosh pop@.25"), ("seiscientas", p_monton, "papel ding@.2"), ("tablero", p_mayfair, "pop pop@.2 pop@.4 pop@.6 sello@1.6")],
    "granja": [(None, p_granja, "whoosh"), ("matar", p_aburre, "tictac"), ("sacan", p_caja, "boing boom@.3")],
    "plan": [(None, p_irse, "whoosh"), ("pagar", p_pagar, "papel pop@.15")],
    "sucio": [(None, p_cobro, "papel papel@.3"), ("limpiar", p_nolimpia, "whoosh sello@.3")],
    "vaquero": [(None, p_vaquero, "whoosh pop@.2"), ("policía", p_poli, "clac boom@.1"), ("sigue", p_restos, "whoosh boing@.3")],
    "huellas": [(None, p_huellas, "riser"), ("bote", p_ketchup, "pop boing@.1"), ("Monopoly", p_tabhuella, "boom ding@.35")],
    "giro": [(None, p_giro, "boom"), ("salvó", p_salva, "ding boing@.1")],
    "daly": [(None, p_daly, "flash pop@.3"), ("solo", p_solo, "papel pop@.12"), ("nada", p_nada, "sello")],
    "abogado": [(None, p_abogado, "whoosh pop@.1"), ("antes", p_antes, "nota toc@.3")],
    "libre": [(None, p_juez, "toc sello@.2"), ("tarjeta", p_tarjeta, "papel ding@.2")],
    "treinta": [(None, p_treinta, "clac clac@.4 sello@.35")],
    "sigue": [(None, p_banco, "whoosh"), ("sin", p_vacio, "clac boom@.15")],
    "bucle": [(None, p_bucle, "whoosh toc@.4")],
}
