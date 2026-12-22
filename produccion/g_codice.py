"""GOLPE MAESTRO · Short G2: ¿Por qué un electricista guardaba un tesoro del siglo XII en su garaje? (Santiago de Compostela, 2011-2012)"""
from golpe import *
NAME = "G2_codice"; GIRO = "giro"
CLAVE = dict(ELECTRICISTA="a", TESORO="a", GARAJE="r", SANTIAGO="a", COMPOSTELA="a", UNICO="a", CODICE="a", CALIXTINO="a", OCHO="a", SIGLOS="a", PRIMERA="a", GUIA="a", FUERTE="a", NO="r", ESTA="r", MAFIA="r", COLECCIONISTA="r", CINCUENTA="a",
             ANO="r", RASTRO="r", HUIDO="r", TODOS="r", DIAS="r", VEINTICINCO="a", DESPIDIERON="r", CUARENTA="a", MIL="a", CAMARA="r", BILLETES="a", BOLSILLOS="r", MILLON="a", EUROS="a", LIBRO="a", BOLSAS="r", PERIODICOS="r", VENDERLO="r", VENGANZA="r",
             CARCEL="r", DEVOLVER="a", IRONIA="a", PEREGRINOS="a", TIMADORES="r", CHISTE="a")
AMAR = (232, 186, 62)
ELEC = dict(traje="peto", sombrero="casco", sc=AMAR, bigote="morsa", pelo=(150, 146, 140))
POLI = dict(traje="policia", sombrero="plato", pelo=(48, 34, 28), pant=(36, 52, 92))
CIELO = (150, 176, 172); PIEDRA = (150, 138, 116)

def garaje(cr):
    bg(cr, (104, 110, 108)); cr.rectangle(-W, 1180, 3 * W, H); ink(cr, (92, 88, 84), 8); [line(cr, [(-50, q), (1130, q)], 4, (88, 94, 92)) for q in range(170, 1180, 110)]
    for yy in (430, 660): cr.rectangle(-60, yy, 330, 24); ink(cr, WOOD, 7); cr.rectangle(810, yy, 330, 24); ink(cr, WOOD, 7)
    for x, y, c in ((60, 430, BRICK), (180, 430, TEAL), (880, 430, OLIVE), (1000, 430, GOLD), (90, 660, NAVY), (900, 660, RED)): rr(cr, x - 44, y - 90, 88, 88, 8); ink(cr, c, 7); cr.rectangle(x - 48, y - 98, 96, 18); ink(cr, light(c, .3), 6)
    ell(cr, 1010, 600, 52, 52); ink(cr, None, 24); ell(cr, 1010, 600, 52, 52); col(cr, RED); cr.set_line_width(12); cr.stroke()
def bombilla(cr, t, x=540, y=250):
    line(cr, [(x, -60), (x, y - 60)], 8); q = .35 + .1 * math.sin(t * 9); ell(cr, x, y, 170, 170); col(cr, (255, 226, 130), q); cr.fill(); ell(cr, x, y, 44, 50); ink(cr, (255, 230, 140), 8); rr(cr, x - 22, y - 74, 44, 34, 6); ink(cr, GREY, 7)
def escena(cr, t):
    garaje(cr); bombilla(cr, t); bolsa(cr, 130, 1215, 1.15); bolsa(cr, 960, 1210, 1.2, (62, 74, 86))
    toon(cr, 540, 1270, 1.25, t=t, expr="malo", look=(math.sin(t * 3), .1), hl=(-128, -170), hr=(128, -170), delante=lambda c: libro(c, 0, -150, .56, .03 * math.sin(t * 6), look=(math.sin(t * 3 + 1), -.5), expr="susto"), **ELEC)
    bolsa(cr, 260, 1300, .95, (62, 74, 86)); bolsa(cr, 850, 1300, .9); periodico(cr, 560, 1300, .8, .06)
def hook(cr, t, d): escena(cr, t); boom(cr, "¿¿??", 860, 330, 130, t - .3, BONE, GOLD)
def tesoro(cr, t, d):
    rays(cr, (120, 74, 40), GOLD, t * 1.4); poly(cr, [(150, 1500), (190, 760), (330, 900), (430, 700), (560, 860), (700, 690), (810, 880), (900, 760), (950, 1500)]); ink(cr, (48, 52, 58), 12); libro(cr, 535, lerp(1000, 670, back(t / .3)), 1.45, .04 * math.sin(t * 8), look=(0, -.2), expr="feliz")
    poly(cr, [(150, 1500), (200, 1040), (340, 960), (480, 1050), (620, 960), (780, 1050), (900, 970), (950, 1500)]); ink(cr, (58, 62, 70), 12); plate(cr, "SIGLO XII", 800, 262, 110, t - .15, GOLD, INK, .06)
def cierre(cr, t, d):
    bg(cr, (156, 120, 92)); [line(cr, [(-50, q), (1130, q)], 4, (134, 100, 76)) for q in range(120, 1240, 70)]; cr.rectangle(150, 420, 780, 820); ink(cr, (30, 30, 36), 14); a = 1 - ease(t / .3)
    if a > .05: libro(cr, 540, 1000, .9, look=(0, -1), expr="susto")
    persiana(cr, 540, 1240, 780, 820, a); cr.rectangle(-W, 1240, 3 * W, H); ink(cr, (96, 92, 88), 8); plate(cr, "GARAJE", 540, 330, 120, 1, BONE); boom(cr, "¡CLANC!", 540, 850, 170, t - .28)
def mapa1(cr, t, d):
    k = ease(t / 1.2); v = (lerp(-3.5, -7.2, k), lerp(40.5, 42.4, k), lerp(52, 105, k)); mapa(cr, v, ("Spain",)); x, y = proj(-8.54, 42.88, v); pin(cr, x, y, t - .4, 1.4, NAVY); plate(cr, "SANTIAGO DE\nCOMPOSTELA", 590, 1060, 105, t - .45)
    plate(cr, "2011", 540, 300, 150, t - 1.25, GOLD, INK, .05)
def plaza(cr, t):
    bg(cr, CIELO); dots(cr, WHITE, .25, 300, 1100); [(ell(cr, (x + t * 30) % 1400 - 150, y, 110, 40), col(cr, WHITE, .85), cr.fill()) for x, y in ((100, 300), (640, 210), (1100, 380))]
    catedral(cr, 540, 1100, 1.0); cr.rectangle(-W, 1100, 3 * W, H); ink(cr, PIEDRA, 8); [line(cr, [(q * 190 - 200, 1100), (q * 340 - 700, 1920)], 5, dark(PIEDRA, .82)) for q in range(8)]
def peregrino(cr, x, y, s, t, walk=True, flip=False, **k):
    d = dict(ropa=BRICK, sombrero="paja", barba=True, pelo=(92, 58, 36), look=(1, 0), hr=(140, -270), expr="feliz"); d.update(k)
    toon(cr, x, y, s, flip, walk=t * 9 if walk else None, t=t, **d); q = -1 if flip else 1; line(cr, [(x + q * 140 * s, y), (x + q * 140 * s, y - 470 * s)], 20 * s, INK); line(cr, [(x + q * 140 * s, y), (x + q * 140 * s, y - 470 * s)], 11 * s, WOOD); concha(cr, x + q * 140 * s, y - 440 * s, .55 * s, WHITE)
def catedral1(cr, t, d): plaza(cr, t); peregrino(cr, 60 + t * 130, 1260, .55, t); peregrino(cr, -120 + t * 130, 1290, .6, t + 1, ropa=OLIVE, barba=False, bigote="fino"); peregrino(cr, 1010 - t * 60, 1275, .55, t, flip=True, ropa=NAVY)
def unico(cr, t, d):
    rays(cr, NAVY, light(NAVY, .16), t); poly(cr, [(380, 1400), (420, 1020), (660, 1020), (700, 1400)]); ink(cr, SAND, 10); rr(cr, 350, 970, 380, 60, 10); ink(cr, light(SAND, .2), 10); libro(cr, 535, 720, 1.1, .03 * math.sin(t * 6), expr="guiño" if t > .5 else "sonrisa"); [text(cr, "✦", 200 + 680 * (i % 2), 460 + 230 * i, 100 + 30 * math.sin(t * 9 + i), "DejaVu Sans", GOLD, 6) for i in range(3)]
def portada(cr, t, d):
    room(cr, (104, 66, 60), WOOD, 1120); libro(cr, 540, 760, 1.55, .03 * math.sin(t * 5), look=(math.sin(t * 3) * .7, 0)); plate(cr, "CÓDICE CALIXTINO", 540, 300, 118, t - .15, GOLD)
def monje(cr, t, d):
    room(cr, (92, 84, 78), (74, 60, 50), 1190, False); rr(cr, 690, 260, 260, 420, 130); ink(cr, (52, 66, 100), 12); ell(cr, 860, 380, 34, 34); col(cr, BONE); cr.fill(); line(cr, [(820, 262), (820, 678)], 9); g = 12 * math.sin(t * 17)
    toon(cr, 440, 1230, 1.25, t=t, ropa=(110, 76, 50), pelo=(92, 58, 36), look=(.5, .9), hl=(-110, -200), hr=(150 + g, -235), piernas=False, tilt=.06, traje="liso", corbata=INK); table(cr, 540, 960, 860, 300, WOOD); papel(cr, 640, 925, 300, 60, -.02)
    with at(cr, 632 + g, 905, 1, .5): cr.move_to(0, 0); cr.curve_to(-40, -80, -30, -160, 10, -210); cr.curve_to(40, -150, 30, -70, 0, 0); ink(cr, WHITE, 6)
    cr.rectangle(890, 860, 40, 84); ink(cr, BONE, 7); ell(cr, 910, 834 + 3 * math.sin(t * 20), 15, 28); ink(cr, GOLD, 6); plate(cr, "+8 SIGLOS", 330, 330, 130, t - .3, GOLD)
def guia(cr, t, d):
    v = (-3.2, 43.0, 82); mapa(cr, v, ("Spain",)); a, b = proj(1.6, 43.9, v), proj(-8.4, 42.88, v); e = flecha(cr, a, b, .06 + .94 * ease(t / 1.6), RED, 26, -.1);
    if e: peregrino(cr, e[0] + 20, e[1] - 10, .5, t, flip=True, look=(1, 0))
    libro(cr, 800, 1060, .72, .06 * math.sin(t * 9), look=(-1, -.5), expr="feliz"); bubble(cr, "¡A LA\nIZQUIERDA!", 370, 1030, 92, t - .8, (270, 30)); plate(cr, "CAMINO DE SANTIAGO", 540, 290, 100, t - .3)
def archivo(cr): room(cr, (120, 108, 88), (108, 98, 88), 1150, False); [(cr.rectangle(-20 + j * 860, 260 + i * 190, 240, 22), ink(cr, WOOD, 7), [(cr.rectangle(-6 + j * 860 + q * 42, 260 + i * 190 - 110 + (q % 3) * 12, 36, 108 - (q % 3) * 12), ink(cr, (BRICK, TEAL, OLIVE, NAVY, RED)[(q + i) % 5], 5)) for q in range(5)]) for i in range(4) for j in (0, 1)]
def abren(cr, t, d):
    archivo(cr); caja_fuerte(cr, 610, 820, 1.0, ease((t - 1.0) / .7) * .5, t if t < 1 else 1); cura(cr, 230, 1260, 1.05, t=t, expr="normal", look=(1, 0), hl=(-90, -150), hr=(190, -350)); plate(cr, "JULIO", 540, 330, 120, t - .15, GOLD, INK, .04)
def vacio(cr, t, d):
    archivo(cr); caja_fuerte(cr, 690, 720, 1.0, 1.0, dentro=lambda c: ([line(c, [(-226 + 20, -226 + 20), (-150, -150)], 3, GREY), line(c, [(206, -206), (90, -90)], 3, GREY)], text(c, "?", 0, 0, 330, "Bangers", GOLD, 12)))
    cura(cr, 260, 1290, 1.12, t=t, expr="susto", sudor=True, look=(1, -.3), hl=(-150, -470), hr=(170, -470)); stamp(cr, "¡VACÍA!", 700, 1130, 150, t - .55)
def coleccionista(cr, t, d):
    room(cr, (84, 48, 66), WOOD, 1180); frame(cr, 170, 430, 180, 230, GOLD, TEAL); frame(cr, 920, 430, 180, 230, GOLD, OLIVE); toon(cr, 540, 1290, 1.35, t=t, ropa=(70, 40, 76), sombrero="chistera", bigote="puntas", expr="malo", look=(.4, 0), hl=(-160, -300), hr=(150, -190), corbata=GOLD); ell(cr, 600, 725, 50, 54); col(cr, GOLD); cr.set_line_width(10); cr.stroke(); plate(cr, "¿?", 860, 900, 150, t - .15, GOLD)
def mafia(cr, t, d):
    bg(cr, (44, 46, 58)); poly(cr, [(540, -60), (60, 1320), (1020, 1320)]); col(cr, (240, 214, 130), .55); cr.fill()
    for i, x in enumerate((230, 850, 540)): toon(cr, x, 1290 + 20 * (i == 2), 1.1 + .15 * (i == 2), t=t, ropa=((62, 62, 74), (62, 62, 74), (30, 32, 40))[i], sombrero="bombin", sc=(30, 32, 40), mascara=i < 2, expr="malo", look=((1, 0), (-1, 0), (0, 0))[i], corbata=RED, hl=(-100, -150), hr=(100, -150), pelo=(30, 26, 24))
    plate(cr, "¿?", 540, 380, 160, t - .15, RED, WHITE)
def interrogan(cr, t, d):
    room(cr, (84, 98, 110), (72, 74, 80), 1180, False); toon(cr, 800, 1290, 1.15, True, t=t, expr="enfado", boca="habla", look=(1, 0), hl=(-100, -150), hr=(150, -300), **POLI)
    k = int(t / .33); r = [dict(ropa=OLIVE, sombrero="gorra", sc=BRICK), dict(ropa=RED, traje="vestido"), dict(ropa=NAVY, sombrero="boina", bigote="fino"), dict(ropa=GOLD, barba=True, pelo=(92, 58, 36))][k % 4]; toon(cr, 290, 1290, 1.12, t=t, expr="susto", sudor=True, look=(1, 0), hl=(-90, -150), hr=(100, -150), **r)
    n = min(49, int(t / 1.5 * 49) + 1); papel(cr, 540, 420, 420, 260, -.03); text(cr, "DECLARACIONES", 540, 335, 56, "Anton", RED, rot=-.03); text(cr, "CASI 50" if n == 49 else str(n), 540, 450, 140, "Anton", INK, rot=-.03, maxw=370)
def anio(cr, t, d):
    rays(cr, TEAL, light(TEAL, .14), t); ms = ["JUL", "AGO", "SEP", "OCT", "NOV", "DIC", "ENE", "FEB", "MAR", "ABR", "MAY", "JUN"]; k = min(11, int(t / .085))
    papel(cr, 540, 760, 620, 700, .02); cr.rectangle(234, 410, 612, 170); ink(cr, RED, 9); text(cr, "2011" if k < 6 else "2012", 540, 496, 130, "Anton", WHITE, rot=.02); text(cr, ms[k], 540, 820, 300, "Anton", INK, rot=.02)
    for i in range(4): q = (t * 2.2 + i / 4) % 1; papel(cr, 540 + (i - 1.5) * 560 * q, 700 - 620 * q, 260 * (1 - .4 * q), 300 * (1 - .4 * q), (i - 1.5) * q * 1.6, 3)
def rastro(cr, t, d):
    room(cr, (118, 104, 82), WOOD, 1200); x = 420 + 240 * math.sin(t * 2.4); toon(cr, 300, 1290, 1.2, t=t, expr="triste", look=(1, .3), hl=(-90, -150), hr=(170, -300), **POLI); lupa(cr, 690, 700, 1.1, dentro=lambda c: text(c, "0", 0, 0, 210, "Anton", INK)); stamp(cr, "NI RASTRO", 590, 1060, 190, t - .12)
def huido(cr, t, d):
    v = (0, 40, 16); mapa(cr, v, ("Spain",)); p = proj(-8.5, 42.9, v)
    for i, q in enumerate(((190, 420), (820, 380), (900, 960), (300, 1130))): flecha(cr, p, q, ease((t - .1 * i) / .4), NAVY, 24, .12); equis(cr, q[0], q[1], t - .85 - .1 * i, 1.2)
    pin(cr, *p, 1, 1.0); plate(cr, "¿HUIDO?", 620, 250, 130, t - .1)
def diario(cr, t, d):
    plaza(cr, t); x = 230 + t * 210; toon(cr, x, 1300, .95, walk=t * 12, t=t, expr="feliz", boca="silbido", look=(1, -.4), hl=(-80, -150), hr=(130, -170), **ELEC); [text(cr, "♪", x + 170 + 50 * i, 860 - i * 60 - 30 * math.sin(t * 6 + i), 90, "DejaVu Sans", WHITE, 8) for i in range(2)]
    ds = "LMXJVSD"; [(rr(cr, 92 + i * 130, 270, 112, 112, 12), ink(cr, GOLD, 8), text(cr, c, 148 + i * 130, 326, 80, "Anton", INK)) for i, c in enumerate(ds) if t > .14 * i]
def quien(cr, t, d):
    k = t > .5; rays(cr, (AMAR if k else (34, 36, 48)), light(AMAR, .3) if k else (42, 44, 58), t); toon(cr, 540, 1310, 1.45, t=t, expr="feliz" if k else "normal", look=(0, -.6), hl=(-150, -210), hr=(215, -500), **ELEC)
    x, y = 540 + 215 * 1.45, 1310 - 560 * 1.45
    if k: ell(cr, x, y - 30, 150, 150); col(cr, (255, 240, 170), .7); cr.fill()
    rr(cr, x - 24, y + 14, 48, 50, 6); ink(cr, GREY, 8); ell(cr, x, y - 36, 54, 60); ink(cr, (255, 236, 150) if k else (90, 92, 100), 9); boom(cr, "¡CLIC!", 260, 370, 140, t - .5, RED, INK)
def veinticinco(cr, t, d):
    room(cr, (108, 100, 92), (120, 106, 90), 1220, False)
    for x in (120, 960): cr.rectangle(x - 60, 200, 120, 1020); ink(cr, SAND, 9); cr.rectangle(x - 84, 1160, 168, 60); ink(cr, light(SAND, .2), 8)
    for q in (-90, 90): line(cr, [(400 + q * .5, 640), (400 + q * 1.5, 1300)], 30, INK); line(cr, [(400 + q * .5, 640), (400 + q * 1.5, 1300)], 16, WOOD)
    for i in range(5): yy = 780 + i * 115; line(cr, [(340 - i * 17, yy), (460 + i * 17, yy)], 26, INK); line(cr, [(340 - i * 17, yy), (460 + i * 17, yy)], 13, WOOD)
    line(cr, [(720, -50), (720, 440)], 9); poly(cr, [(570, 520), (720, 440), (870, 520)]); col(cr, INK); cr.set_line_width(12); cr.stroke(); [(line(cr, [(q, 520), (q, 560)], 10), ell(cr, q, 580, 28, 34), ink(cr, (255, 232, 140), 7)) for q in (570, 670, 770, 870)]
    g = 14 * math.sin(t * 15); toon(cr, 400, 1010, .95, t=t, expr="feliz", look=(1, -.3), hl=(-80, -150), hr=(170 + g, -390), **ELEC); n = min(25, int(t / .9 * 25) + 1); plate(cr, f"{n} AÑOS", 740, 940, 150, 1, GOLD)
def despido(cr, t, d):
    bg(cr, CIELO); cr.rectangle(-W, 1180, 3 * W, H); ink(cr, PIEDRA, 8); cr.rectangle(-60, 130, 420, 1050); ink(cr, (196, 180, 146), 10); rr(cr, 30, 560, 260, 620, 120); ink(cr, (236, 206, 130), 10); k = ease(t / .5)
    x = lerp(300, 760, k); y = 1180 - 330 * math.sin(k * 2.6) ; toon(cr, x, y + 80, .95, t=t, expr="susto", look=(1, 0), hl=(-170, -420), hr=(170, -420), tilt=.2, **ELEC); limb(cr, (150, 900), (230, 860), (330, 900), 60, (38, 36, 44)); ell(cr, 350, 890, 42, 66); ink(cr, INK, 6)
    stamp(cr, "DESPEDIDO", 600, 400, 170, t - .35)
def reclama(cr, t, d):
    room(cr, (104, 120, 128), WOOD, 1200); toon(cr, 330, 1290, 1.2, t=t, expr="enfado", boca="habla", look=(1, 0), hl=(-110, -170), hr=(190, -330), **ELEC); papel(cr, 760, 760, 480, 560, .05); text(cr, "RECLAMO", 765, 590, 100, "Anton", RED, rot=.05); text(cr, "40.000 €", 755, 760, 130, "Anton", INK, rot=.05, scale=1 + .05 * math.sin(t * 8)); [line(cr, [(590, 880 + 45 * i), (900 - 90 * i, 890 + 45 * i)], 7, GREY) for i in range(2)]
def no(cr, t, d): rays(cr, RED, dark(RED, .85), t); cura(cr, 540, 1330, 1.35, t=t, expr="enfado", look=(-.3, 0), hl=(-170, -330), hr=(170, -330)); boom(cr, "¡NO!", 540, 300, 190, t - .02, GOLD, INK, -.05)
def camara(cr, t, d):
    room(cr, (96, 116, 104), (84, 94, 88), 1200, False); cr.rectangle(640, 860, 360, 340); ink(cr, WOOD, 9); [(cr.rectangle(670, 890 + q * 100, 300, 84), ink(cr, dark(WOOD, .85), 6), ell(cr, 820, 932 + q * 100, 14, 14), ink(cr, GOLD, 5)) for q in range(3)]
    for i in range(6): billete(cr, 720 + 40 * i, 840 - 14 * (i % 3), .8, .1 * i - .2)
    toon(cr, 400, 1280, 1.1, t=t, expr="malo", look=(math.sin(t * 5), 0), hl=(-90, -160), hr=(270, -380), **ELEC); col(cr, (60, 170, 110), .2); cr.rectangle(-W, -H, 3 * W, 3 * H); cr.fill()
    for q in range(0, H, 14): cr.rectangle(-60, q, W + 120, 4)
    col(cr, INK, .16); cr.fill()
    for sx, sy, a, b in ((90, 230, 1, 1), (990, 230, -1, 1), (90, 1240, 1, -1), (990, 1240, -1, -1)): line(cr, [(sx + a * 90, sy), (sx, sy), (sx, sy + b * 90)], 12, WHITE)
    if t % .8 < .5: ell(cr, 170, 310, 24, 24); col(cr, RED); cr.fill()
    text(cr, "REC", 215, 312, 76, "Anton", WHITE, 6, align=0); text(cr, "CÁM 01", 750, 312, 70, "Anton", WHITE, 6, align=0)
def bolsillos(cr, t, d):
    bg(cr, (72, 86, 82)); speed(cr, t, a=.25); cr.rectangle(190, -100, 700, 1700); ink(cr, (58, 88, 128), 14); cr.rectangle(190, 330, 700, 70); ink(cr, WOOD, 10); rr(cr, 480, 310, 120, 110, 12); ink(cr, GOLD, 10); line(cr, [(540, 420), (540, 1600)], 8)
    for sx in (-1, 1):
        n = int(clamp(t / .9) * 5) + 1; [billete(cr, 540 + sx * (205 + 34 * math.sin(i * 2)), 640 - 46 * i + 6 * math.sin(t * 9 + i), 1.05, sx * (.2 + .25 * (i % 3) - .2)) for i in range(n, 0, -1)]; rr(cr, 540 + sx * 205 - 125, 640, 250, 330, 24); ink(cr, (72, 104, 148), 11); line(cr, [(540 + sx * 205 - 105, 665), (540 + sx * 205 + 105, 665)], 6, GOLD, [16, 12])
    k = abs(math.sin(t * 6)); limb(cr, (1200, 200), (1050, 330), (790, 560 - 90 * k), 100, (196, 78, 56)); ell(cr, 780, 570 - 90 * k, 66, 58); ink(cr, SKIN, 10); boom(cr, "¡ÑAM!", 300, 1130, 140, t - .4)
def registro(cr, t, d):
    bg(cr, (62, 70, 96)); cr.rectangle(-W, -H, 3 * W, H + 1190); ink(cr, (150, 128, 100), 8); cr.rectangle(590, 400, 360, 790); ink(cr, WOOD, 12); [(rr(cr, 640, yy, 260, 270, 8), ink(cr, dark(WOOD, .82), 7)) for yy in (460, 800)]; ell(cr, 640, 770, 18, 18); ink(cr, GOLD, 6); s = int(t * 6) % 2
    col(cr, (RED, (70, 120, 220))[s], .16); cr.rectangle(-W, -H, 3 * W, 3 * H); cr.fill(); cr.rectangle(-W, 1190, 3 * W, H); ink(cr, (92, 88, 90), 8); toon(cr, 130, 1290, 1.0, t=t, expr="enfado", look=(1, 0), hl=(-80, -150), hr=(110, -160), **{**POLI, "bigote": "fino"}); toon(cr, 400, 1300, 1.12, t=t, expr="enfado", boca="habla", look=(1, 0), hl=(-90, -160), hr=(195 + 14 * abs(math.sin(t * 14)), -400), **POLI)
    boom(cr, "¡POLICÍA!", 480, 330, 135, t - .12, RED, NAVY); plate(cr, "JULIO 2012", 760, 1110, 84, t - .7, GOLD)
def millon(cr, t, d):
    rays(cr, (62, 104, 82), (76, 122, 96), t); rng = np.random.default_rng(5)
    for i in range(70): k = clamp((t - i * .012) / .25); q = rng.random(4); w = 1 - (i / 70) ** .8; billete(cr, 540 + (q[0] - .5) * 1050 * (.25 + w * .75), lerp(-200, 1300 - i * 8.2 + q[1] * 30, k), 1.0, (q[2] - .5) * 1.2, ((128, 164, 118), (196, 160, 112), (170, 140, 176), (150, 176, 190))[i % 4]) if k > 0 else None
    toon(cr, 540, 1000, .85, t=t, expr="susto", look=(0, 1), piernas=False, hl=(-190, -350), hr=(190, -350), **POLI); plate(cr, "+1.000.000 €", 540, 320, 150, t - .55, GOLD)
def libro_q(cr, t, d):
    bg(cr, (30, 32, 44)); ell(cr, 540, 760, 460, 540); col(cr, GOLD, .9); cr.fill()
    with at(cr, 540, 760, 1.6): rr(cr, -160, -215, 330, 440, 16); col(cr, INK); cr.fill()
    text(cr, "?", 545, 760, 400, "Bangers", WHITE, 14, rot=.08 * math.sin(t * 9))
def linterna(cr, t, d):
    garaje(cr); [bolsa(cr, x, y, s, c) for x, y, s, c in ((150, 1220, 1.2, (62, 74, 86)), (930, 1220, 1.25, (48, 52, 58)), (400, 1240, 1.0, (48, 52, 58)), (700, 1250, 1.05, (62, 74, 86)))]; x = lerp(200, 560, ease(t / .9)); spot(cr, x, 1050, 300, 300, .78); persiana(cr, 540, 1240, 1180, 1200, clamp(t / .35) * .93); boom(cr, "¡RAAAS!", 540, 440, 150, t - .1, BONE, GOLD)
def bolsas(cr, t, d):
    garaje(cr); bombilla(cr, t); speed(cr, t, a=.3); periodico(cr, 200, 1200, 1.0, -.2, "FÚTBOL"); periodico(cr, 880, 1190, 1.0, .22, "EL TIEMPO"); libro(cr, 535, lerp(1050, 740, back(t / .35)), 1.25, .04 * math.sin(t * 9), look=(math.sin(t * 5) * .6, -.1), expr="feliz")
    poly(cr, [(230, 1420), (200, 1080), (300, 930), (380, 1040), (470, 950), (560, 1050), (650, 940), (740, 1040), (820, 950), (880, 1100), (850, 1420)]); ink(cr, (48, 52, 58), 12); line(cr, [(290, 1120), (275, 1260)], 14, GREY); periodico(cr, 540, 1240, .95, .05, "SUCESOS"); boom(cr, "¡AQUÍ ESTÁ!", 540, 305, 120, t - .3, RED, GOLD)
def vender(cr, t, d):
    room(cr, (150, 128, 92), WOOD, 1150); table(cr, 540, 1010, 760, 280, WOOD, (94, 134, 138)); libro(cr, 540, 780, 1.0, .02 * math.sin(t * 6), look=(0, .3), expr="triste"); papel(cr, 540, 370, 460, 180, -.04); text(cr, "EN VENTA", 540, 370, 110, "Anton", INK, rot=-.04); equis(cr, 540, 370, t - 1.0, 2.0); [line(cr, [(840 + q, 988), (880 + q, 960), (860 + q, 930)], 4) for q in (0, 30)]
def venganza(cr, t, d):
    f = .3 < t < .42 or .5 < t < .6; bg(cr, (232, 226, 200) if f else (52, 38, 66)); poly(cr, [(760, -20), (640, 420), (760, 400), (620, 860), (930, 330), (800, 350), (900, -20)]); ink(cr, GOLD, 10); poly(cr, [(160, -20), (90, 300), (170, 290), (60, 640), (300, 230), (210, 250), (290, -20)]); ink(cr, GOLD, 10)
    toon(cr, 540, 1330, 1.5, t=t, expr="malo", look=(math.sin(t * 2) * .4, 0), hl=(-60, -250), hr=(60, -250), **ELEC); stamp(cr, "VENGANZA", 540, 1130, 175, t - .4)
def carcel(cr, t, d):
    room(cr, (110, 112, 116), (84, 82, 80), 1200, False); [line(cr, [(0, q), (1080, q)], 5, (88, 90, 96)) for q in range(200, 1200, 125)]; toon(cr, 380, 1290, 1.25, t=t, expr="triste", look=(.8, -.2), hl=(-120, -330), hr=(130, -330), **{**ELEC, "traje": "preso", "sombrero": None}); rejas(cr, 0, 760, 0, 1920, 5)
    n = min(8, max(1, int((t - .75) / .12) + 1)); papel(cr, 840, 640, 400, 480, .05); cr.rectangle(652, 396, 384, 96); ink(cr, RED, 8); text(cr, "AÑOS", 846, 446, 76, "Anton", WHITE, rot=.05); text(cr, ("+" if n == 8 else "") + str(n), 838, 670, 260, "Anton", INK, rot=.05, maxw=340)
def devolver(cr, t, d):
    bg(cr, CIELO); catedral(cr, 700, 1120, .82); cr.rectangle(-W, 1120, 3 * W, H); ink(cr, PIEDRA, 8); toon(cr, 200, 1290, .95, t=t, expr="triste", look=(1, 0), hl=(-80, -150), hr=(150, -330), **{**ELEC, "traje": "preso", "sombrero": None})
    for i in range(9):
        q = t * 1.3 - i * .1
        if 0 < q < 1: billete(cr, lerp(330, 700, q), 960 - 420 * math.sin(q * 3.14) + 100 * q, .8, q * 7 + i)
    plate(cr, "¡DEVUÉLVELO!", 540, 270, 118, t - .15, RED, WHITE)
def ironia(cr, t, d): rays(cr, GOLD, light(GOLD, .28), t); libro(cr, 540, 780, 1.6, .06 * math.sin(t * 7), look=(.4, -.2), expr="guiño" if t > .4 else "sonrisa"); [text(cr, "?", 170 + 740 * i, 420 + 60 * i, 210, "Bangers", RED, 12, rot=.2 * math.sin(t * 7 + i)) for i in range(2)]
def abierto(cr, t, d):
    rays(cr, (92, 52, 104), (112, 66, 124), t)
    with at(cr, 540, 800, 1.0, .015 * math.sin(t * 5)):
        cr.rectangle(-450, -330, 900, 690); ink(cr, (132, 58, 44), 12)
        for sx in (-1, 1): cr.move_to(0, -290); cr.curve_to(sx * 120, -350, sx * 300, -330, sx * 420, -300); cr.line_to(sx * 420, 320); cr.curve_to(sx * 300, 290, sx * 120, 270, 0, 330); cr.close_path(); ink(cr, (244, 230, 190), 9)
        text(cr, "¡OJO,", -215, -190, 120, "Bangers", RED); text(cr, "PEREGRINO!", -215, -70, 96, "Bangers", RED, maxw=350); [line(cr, [(-370, 30 + 50 * i), (-70 - 60 * (i % 2), 30 + 50 * i)], 8, (150, 120, 84)) for i in range(5)]
        cr.save(); cr.rectangle(60, -270, 320, 340); ink(cr, SAND, 8, True); cr.clip(); ladron(cr, 220, 260, .72, t=t, look=(-1, 0), piernas=False); cr.restore(); cr.new_path(); [line(cr, [(70, 120 + 50 * i), (370 - 70 * (i % 2), 120 + 50 * i)], 8, (150, 120, 84)) for i in range(4)]
    plate(cr, "SIGLO XII", 540, 330, 110, t - .2, GOLD)
def timadores(cr, t, d):
    room(cr, (120, 84, 60), WOOD, 1170); rr(cr, 660, 210, 360, 140, 14); ink(cr, WOOD, 9); text(cr, "POSADA", 840, 280, 96, "Anton", GOLD, 5); ladron(cr, 780, 1280, 1.18, flip=True, t=t, look=(1, 0), hl=(-110, -170), hr=(170, -360), boca="sonrisa"); peregrino(cr, 270, 1290, 1.05, t, walk=False, expr="susto", look=(1, 0), hr=(-150, -270) if False else (140, -270))
    papel(cr, 545, 860, 190, 230, -.06); text(cr, "AGUA", 545, 805, 54, "Anton", INK, rot=-.06); text(cr, "99 €", 545, 885, 80, "Anton", RED, rot=-.06); boom(cr, "¡TIMO!", 300, 420, 150, t - .3, RED, GOLD)
def bucle(cr, t, d): escena(cr, t)

PLANOS = {
    "garaje0": [(None, hook, "pop@.3"), ("tesoro", tesoro, "ding whoosh"), ("garaje", cierre, "whoosh boom@.28")],
    "santiago": [(None, mapa1, "whoosh pop@.4 sello@1.25"), ("catedral", catedral1, "ding whoosh"), ("libro", unico, "whoosh ding@.5")],
    "libro": [(None, portada, "boom"), ("ocho", monje, "whoosh papel@.3 papel@.7"), ("llaman", guia, "whoosh pop@.8")],
    "vacia": [(None, abren, "whoosh tictac clac@1"), ("libro", vacio, "boom sello@.55")],
    "teorias": [(None, coleccionista, "whoosh"), ("Una", mafia, "clac"), ("policía", interrogan, "whoosh pop@.33 pop@.66 pop@1 ding@1.5")],
    "nada": [(None, anio, "papel papel@.3 papel@.6"), ("rastro", rastro, "sello boom")],
    "giro": [(None, huido, "whoosh clac@.85 clac@1.05"), ("Iba", diario, "ding nota@.3")],
    "quien": [(None, quien, "whoosh clac@.5 ding@.55"), ("Veinticinco", veinticinco, "whoosh pop@.4 ding@.9"), ("despidieron", despido, "boing sello@.35")],
    "reclama": [(None, reclama, "papel"), ("dijeron", no, "boom")],
    "camara": [(None, camara, "flash clac@.2"), ("billetes", bolsillos, "whoosh papel@.2 papel@.5 pop@.4")],
    "registro": [(None, registro, "toc boom@.12 sello@.7"), ("más", millon, "riser ding@.55")],
    "garaje": [(None, libro_q, "riser"), ("garaje", linterna, "clac whoosh@.1"), ("plástico", bolsas, "boom ding@.3")],
    "motivo": [(None, vender, "whoosh sello@1"), ("investigadores", venganza, "boom sello@.4")],
    "carcel": [(None, carcel, "clac pop@.87 pop@1.11 pop@1.35 ding@1.6"), ("devolver", devolver, "whoosh papel@.2 papel@.5")],
    "ironia": [(None, ironia, "pop"), ("propio", abierto, "papel whoosh"), ("timadores", timadores, "boom")],
    "bucle": [(None, bucle, "whoosh")],
}
