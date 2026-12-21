"""GOLPE MAESTRO · Short G1: ¿Por qué la policía no encontró la Mona Lisa, si la tenía delante? (París, 1911)"""
from golpe import *
NAME = "G1_monalisa"; GIRO = "huella"
CLAVE = dict(MONA="a", LISA="a", POLICIA="r", DELANTE="r", PARIS="a", CERRADO="r", LLEVA="r", LLAVE="r", FONTANERO="a", TARDA="r", DIA="r", NADA="r", PICASSO="a", POETA="a", PARED="r", VACIA="r",
             HUELLA="a", HUELLAS="a", DETENIDO="r", OLVIDO="r", VINCENZO="r", PERUGGIA="r", CRISTAL="a", SOBRE="r", TAPABA="r", CUADRO="a", FLORENCIA="a", SOLITO="r", SIETE="a", MESES="a", CARCEL="r", IRONIA="a", FAMOSO="a", MUNDO="a", MISMA="a")
PERU = dict(ropa=(96, 70, 54), pelo=(34, 26, 24), bigote="puntas", corbata=RED)
DETEC = dict(ropa=(108, 92, 66), sombrero="bombin", sc=(84, 62, 44), bigote="morsa", pelo=(92, 58, 36), corbata=NAVY)

def cuarto(cr):
    room(cr, (112, 128, 104), WOOD, 1190); frame(cr, 170, 420, 150, 190, WOOD, SAND); rr(cr, 800, 300, 210, 300, 10); ink(cr, WOOD, 9); rr(cr, 820, 320, 170, 260, 6); ink(cr, (58, 74, 104), 6); line(cr, [(905, 320), (905, 580)], 8, WOOD); ell(cr, 950, 370, 20, 20); col(cr, BONE); cr.fill()
def mesa_detective(cr, t, k=1.0):
    cuarto(cr); g = math.sin(t * 16) * 14
    toon(cr, 560, 1120, 1.12, t=t, expr="normal", look=(-.3, .9), hl=(-150, -190), hr=(40 + g, -196), piernas=False, tilt=.05, **DETEC)
    mona(cr, 540, 1085, .74, .03 * math.sin(t * 5), look=(math.sin(t * 3.2), -.7), expr="susto", blink=(t % 1.7) < .1)
    table(cr, 540, 905, 800, 330, WOOD); papel(cr, 590, 885, 230, 40, -.03)
    with at(cr, 612 + g, 868, 1, .5): cr.rectangle(-7, -120, 14, 120); ink(cr, GOLD, 5); poly(cr, [(-7, 0), (7, 0), (0, 20)]); ink(cr, INK, 3)
def hook(cr, t, d):
    mesa_detective(cr, t); boom(cr, "¿¿??", 260, 470, 130, t - .35, BONE, GOLD)
def hook2(cr, t, d):
    bg(cr, (54, 50, 46)); cr.rectangle(-W, -H, 3 * W, H + 420); ink(cr, WOOD, 12); [line(cr, [(-50, q), (1130, q + 10)], 5, dark(WOOD, .7)) for q in (120, 250, 350)]
    for x in (-10, 960): cr.rectangle(x, 400, 130, 1600); ink(cr, dark(WOOD, .8), 10)
    mona(cr, 540, 900, 1.75, .03 * math.sin(t * 9), look=(math.sin(t * 5), -.3), expr="susto"); boom(cr, "¡CHSSS!", 760, 480, 120, t - .1, RED, INK, .1)
def mapa1(cr, t, d):
    z = lerp(26, 62, ease(t / 1.5)); v = (lerp(6, 2.35, ease(t / 1.5)), lerp(47, 48.4, ease(t / 1.5)), z); mapa(cr, v, ("France",)); x, y = proj(2.35, 48.86, v); pin(cr, x, y, t - .45, 1.3); plate(cr, "PARÍS", 540, 1010, 120, t - .5); plate(cr, "1911", 540, 330, 150, t - .95, GOLD, INK, .05)
def ext(cr, t, d):
    bg(cr, (150, 176, 172)); dots(cr, WHITE, .25, 300, 1100); torre(cr, 900, 1010, .8); [(ell(cr, (x + t * 30) % 1400 - 150, y, 110, 40), col(cr, WHITE, .85), cr.fill()) for x, y in ((100, 330), (640, 420), (1100, 280))]
    louvre(cr, 540, 1080, 1.0); cr.rectangle(-W, 1080, 3 * W, H); ink(cr, (168, 160, 138), 8); [line(cr, [(q * 190 - 200, 1080), (q * 340 - 700, 1920)], 5, (130, 122, 104)) for q in range(8)]
    ladron(cr, -90 + t * 210, 1180, .5, walk=t * 13, t=t, look=(1, 0), hl=(-60, -190), hr=(110, -200)); stamp(cr, "CERRADO", 540, 700, 170, t - .9)
def salon(cr):
    room(cr, (142, 62, 58), WOOD, 1130); frame(cr, 130, 480, 170, 230, GOLD, TEAL); frame(cr, 960, 470, 190, 250, GOLD, NAVY); ell(cr, 960, 480, 50, 66); ink(cr, SAND, 6)
def bata1(cr, t, d):
    salon(cr); mona(cr, 545, 560, .85, look=(-1 if t < .9 else -.6, .3), expr="sonrisa" if t < .6 else "susto"); x = lerp(-120, 330, ease(t / 1.1))
    toon(cr, x, 1230, 1.0, traje="bata", walk=t * 12 if t < 1.1 else None, t=t, expr="malo", look=(1, -.3), hl=(-70, -210), hr=(120, -230), **{k: v for k, v in PERU.items() if k != "ropa"}); plate(cr, "7:00 H", 800, 300, 90, t - .4, GOLD)
def bata2(cr, t, d):
    salon(cr); speed(cr, t); ganchos(cr, 545, 520, 270, 360); q = ease(t / .3)
    toon(cr, 470, 1230, 1.15, traje="bata", t=t, expr="malo", look=(.4, -.6), hl=(20, lerp(-560, -420, q)), hr=(330, lerp(-560, -420, q)), **{k: v for k, v in PERU.items() if k != "ropa"}); mona(cr, 670, lerp(560, 760, q), .85, .1 * math.sin(t * 20), expr="susto"); boom(cr, "¡ZAS!", 270, 420, 170, t - .1)
def bata3(cr, t, d):
    salon(cr); ganchos(cr, 545, 520, 270, 360); x = 380 + t * 300
    toon(cr, x, 1230, 1.1, traje="bata", walk=t * 12, t=t, expr="feliz", boca="silbido", look=(1, -.6), hl=(-50, -120), hr=(130, -300), delante=lambda c: mona(c, 20, -185, .56, -.06, look=(1, 0), expr="susto"), **{k: v for k, v in PERU.items() if k != "ropa"})
    [text(cr, "♪", x + 170 + 50 * i, 560 - i * 60 - 30 * math.sin(t * 6 + i), 90, "DejaVu Sans", WHITE, 8) for i in range(2) if t > .2 * i]
def pasillo(cr): room(cr, (96, 108, 120), (110, 104, 98), 1180, False)
def puerta(cr, x, ab=0.0, w=330, y0=430, y1=1180):
    cr.rectangle(x - w / 2 - 24, y0 - 24, w + 48, y1 - y0 + 24); ink(cr, dark(WOOD, .6), 9); cr.rectangle(x - w / 2, y0, w, y1 - y0); ink(cr, (232, 220, 168) if ab else INK, 6); ww = w * (1 - .8 * ab)
    poly(cr, [(x - w / 2, y0), (x - w / 2 + ww, y0 - 30 * ab), (x - w / 2 + ww, y1 + 40 * ab), (x - w / 2, y1)]); ink(cr, WOOD, 9)
    if ab < .5: [(rr(cr, x - w / 2 + 40, yy, ww - 80, 270, 8), ink(cr, dark(WOOD, .85), 7)) for yy in (y0 + 50, y0 + 400)]
    ell(cr, x - w / 2 + ww - 34, (y0 + y1) / 2, 17, 17); ink(cr, GOLD, 6)
def puerta1(cr, t, d):
    pasillo(cr); j = 9 * math.sin(t * 40) if t % .6 < .3 else 0; puerta(cr, 740 + j * .4)
    toon(cr, 400 + j, 1260, 1.08, traje="bata", t=t, expr="susto", sudor=True, look=(1, 0), hl=(130, -330), hr=(330 / 1.08 - j, -400), delante=lambda c: mona(c, 0, -185, .5, 0, expr="susto"), **{k: v for k, v in PERU.items() if k != "ropa"}); boom(cr, "¡CLAC!", 800, 380, 130, (t - .2) % .95, BONE, GOLD)
def puerta2(cr, t, d):
    rays(cr, NAVY, light(NAVY, .14), t); ladr = {k: v for k, v in PERU.items() if k != "ropa"}
    toon(cr, 540, 1330, 1.55, traje="bata", t=t, expr="triste", sudor=True, look=(.7, 0), hl=(-130, -170), hr=(130, -170), **ladr); [text(cr, "?", 200 + 650 * i, 480 - 60 * i, 220, "Bangers", GOLD, 12, rot=.2 * math.sin(t * 7 + i)) for i in range(2)]
def puerta3(cr, t, d):
    pasillo(cr); puerta(cr, 760, ease(t / .25)); 
    toon(cr, 760, 1240, 1.12, traje="peto", sombrero="gorra", sc=(196, 78, 56), bigote="morsa", pelo=(130, 76, 40), t=t, expr="feliz", look=(-1, 0), hl=(-150, -340 + 16 * math.sin(t * 12)), hr=(120, -150), barba=False)
    with at(cr, 760 + 134, 1240 - 168, 1, .5): rr(cr, -14, -40, 28, 200, 10); ink(cr, GREY, 7); ell(cr, 0, -60, 42, 42); ink(cr, GREY, 7); poly(cr, [(-14, -110), (14, -110), (10, -58), (-10, -58)]); ink(cr, (96, 108, 120), 0)
    toon(cr, 270, 1290, 1.02, traje="bata", t=t, expr="feliz", look=(1, 0), hl=(-60, -150), hr=(110, -330), delante=lambda c: mona(c, 0, -185, .5, 0, expr="guiño"), **{k: v for k, v in PERU.items() if k != "ropa"}); bubble(cr, "¡GRACIAS,\nJEFE!", 300, 470, 92, t - .3, (20, 230))
def hueco(cr, t, d):
    salon(cr); ganchos(cr, 545, 560, 290, 390); reloj(cr, 860, 400, 150, t * 9); des = t < d * .72
    toon(cr, 260, 1240, 1.1, traje="policia", sombrero="kepi", bigote="fino", t=t if not des else 0, expr="dormido" if des else "susto", look=(.7, -.6), hl=(-100, -140), hr=(100, -140) if des else (150, -470), tilt=.16 if des else 0)
    if des: [text(cr, "Z", 400 + 60 * i, 640 - 80 * i - 20 * math.sin(t * 4), 80 + 30 * i, "Bangers", WHITE, 8) for i in range(3)]
    else: boom(cr, "¡¿EH?!", 520, 960, 130, t - d * .72)
    plate(cr, "+24 HORAS", 545, 1080, 90, t - .5, GOLD) if des else None
def mapa2(cr, t, d):
    v = (lerp(3, 2.6, t / d), 47.6, lerp(66, 74, t / d)); mapa(cr, v, ("France",)); p = proj(2.35, 48.86, v); ds = [(proj(-2.0, 48.4, v), coche), (proj(.3, 50.2, v), barco), (proj(5.4, 46.0, v), tren)]
    for i, (q, f) in enumerate(ds): k = ease((t - .18 * i) / .45); e = flecha(cr, p, q, k, NAVY, 26); (f(cr, q[0], q[1] + 40, .95, t=t) if k > .5 else None); equis(cr, q[0], q[1] - 20, t - 1.15 - .13 * i, 1.3)
    pin(cr, p[0], p[1], 1, 1.1)
def nada(cr, t, d): mapa2(cr, 1.9 + t, 3.0); stamp(cr, "NADA", 540, 760, 260, t)
def poeta(cr, t, d):
    room(cr, (92, 96, 104), (74, 72, 72), 1180, False); [line(cr, [(0, q), (1080, q)], 5, (70, 74, 82)) for q in range(200, 1180, 120)]
    toon(cr, 540, 1290, 1.35, ropa=(78, 88, 70), t=t, expr="triste", pelo=(60, 40, 28), look=(math.sin(t * 3) * .6, -.2), hl=(-150, -330), hr=(150, -330), corbata=GOLD, nariz=1.3); rejas(cr, 0, 1080, 0, 1920, 6)
    for s in (-1, 1): ell(cr, 540 + s * 202, 846, 40, 34); ink(cr, SKIN, 8)
    plate(cr, "APOLLINAIRE", 540, 400, 120, t - .15); bubble(cr, "¡SOLO ESCRIBO\nVERSOS!", 540, 1130, 66, t - .5, (0, -130)) if d > .9 else None
def picasso(cr, t, d):
    bg(cr, (40, 44, 58)); poly(cr, [(540, -40), (160, 1300), (920, 1300)]); col(cr, (240, 214, 130), .85); cr.fill(); ell(cr, 540, 1290, 390, 70); col(cr, (240, 214, 130)); cr.fill()
    toon(cr, 540, 1270, 1.35, traje="rayas", pelo=(20, 18, 20), t=t, expr="susto", sudor=True, look=(.6, .1), hl=(-170, -430), hr=(170, -430)); poly(cr, [(470, 100), (610, 100), (680, 210), (400, 210)]); ink(cr, GREY, 9)
    plate(cr, "PABLO PICASSO", 540, 330, 120, t - .2, GOLD); stamp(cr, "INTERROGADO", 540, 1090, 125, t - .65)
GENTE = [((156, 78, 70), "chistera"), (NAVY, "paja"), (OLIVE, None), ((92, 70, 96), "bombin"), (GOLD, "gorra"), (TEAL, "boina"), (BRICK, "paja")]
def cola(cr, t, d):
    bg(cr, (150, 176, 172)); torre(cr, 860, 700, .62); cr.rectangle(-W, 690, 3 * W, H); ink(cr, (176, 166, 140), 8)
    for j, (y, s, dx) in enumerate(((760, .5, 60), (960, .72, -20), (1230, 1.0, 40))):
        for i in range(-1, 8 - 2 * j):
            c, h = GENTE[(i + j * 3) % 7]; muj = (i + j) % 3 == 2
            toon(cr, dx + i * 250 * s * 1.05 + 60 + t * 50 * (1 if j % 2 else -1), y, s, j % 2 == 0, ropa=c, traje="vestido" if muj else "chaqueta", sombrero=None if muj else h, bigote="fino" if i % 2 else None, walk=t * 6 + i, t=t, expr=("feliz", "normal", "susto")[i % 3], look=(1, 0))
    plate(cr, "¡TODO PARÍS!", 540, 330, 120, t - .3, RED, WHITE)
def pared(cr, t, d):
    salon(cr); rays(cr, (142, 62, 58), (160, 76, 68), t * .6, 540, 560); ganchos(cr, 540, 560, 340, 460)
    for i in range(6): c, h = GENTE[i]; x = 40 + i * 200; y = 1330 - 30 * abs(math.sin(t * 6 + i)); espalda(cr, x, y, c, h)
    boom(cr, "¡OOOH!", 540, 300, 150, t - .15, GOLD, NAVY, .05)
def espalda(cr, x, y, c, h):
    with at(cr, x, y): rr(cr, -115, -190, 230, 420, 70); ink(cr, c, 9); ell(cr, 0, -270, 112, 118); ink(cr, (112, 74, 48), 9); cr.translate(0, -290); hat(cr, h or "bombin", dark(c, .7))
def huella1(cr, t, d):
    bg(cr, (62, 92, 100)); poly(cr, [(-50, 1300), (500, -100), (760, -100), (210, 1300)]); col(cr, WHITE, .1); cr.fill(); mona(cr, 540, 760, 2.3, look=(.8, .8)) ; cr.rectangle(-W, -H, 3 * W, 3 * H); col(cr, (150, 196, 204), .38); cr.fill(); huella(cr, 700, 930, 1.25, INK, .7, .2)
    k = ease(t / .7); lupa(cr, lerp(1200, 700, k), lerp(500, 930, k), 1.45, dentro=lambda c: huella(c, 0, 0, 1.15, RED, 1, .2)); boom(cr, "¡AJÁ!", 300, 420, 160, t - .95)
def ficha(cr, t, d):
    room(cr, (118, 104, 82), WOOD, 1300, False); [(cr.rectangle(60 + i * 330, 160 + j * 260, 300, 230), ink(cr, OLIVE, 9), rr(cr, 170 + i * 330, 260 + j * 260, 80, 30, 8), ink(cr, GOLD, 6)) for i in range(3) for j in range(4)]
    y = lerp(1700, 740, back(t / .35))
    with at(cr, 540, y, 1, -.04):
        papel(cr, 0, 0, 800, 640); cr.rectangle(-350, -250, 320, 400); ink(cr, (150, 160, 156), 8); cr.save(); cr.rectangle(-350, -250, 320, 400); cr.clip(); toon(cr, -190, 330, .95, t=t, expr="enfado", piernas=False, traje="preso", pelo=PERU["pelo"], bigote="puntas"); cr.restore()
        huella(cr, 180, -80, 1.25, INK, .85); text(cr, "HUELLAS", 180, 110, 64, "Anton", INK); [line(cr, [(30, 180 + 40 * i), (340 - 60 * i, 180 + 40 * i)], 7, GREY) for i in range(3)]
    stamp(cr, "FICHADO", 600, 1080, 160, t - 1.35)
def lista1(cr, t, d):
    room(cr, (104, 120, 128), WOOD, 1130)
    for i in range(4): x = 150 + i * 260; toon(cr, x, 1200, .82, traje=("bata", "chaqueta", "policia", "peto")[i], ropa=OLIVE, sombrero=(None, "gorra", "kepi", "gorra")[i], sc=BRICK, bigote=("fino", None, "morsa", "puntas")[i], pelo=((120, 70, 40), INK, (90, 90, 90), (60, 40, 30))[i], t=t, expr=("feliz", "normal", "enfado", "feliz")[i], hl=(-70, -140), hr=(95, -430 - 14 * math.sin(t * 9 + i))); (huella(cr, x + 78, 600, .5, RED), ell(cr, x + 78, 600, 70, 70), col(cr, INK), cr.set_line_width(6), cr.stroke()) if t > .25 * i + .3 else None
    plate(cr, "EMPLEADOS DEL MUSEO", 540, 380, 96, t - .1)
def lista2(cr, t, d):
    rays(cr, (128, 60, 54), (146, 72, 64), t); papel(cr, 540, 740, 720, 900, .03); text(cr, "REVISADOS", 540, 390, 100, "Anton", INK)
    for i, n in enumerate(("PIERRE", "JACQUES", "LOUIS", "PERUGGIA")):
        y = 540 + i * 145; ul = i == 3; text(cr, n, 270, y, 92, "Anton", RED if ul else INK, align=0); rr(cr, 720, y - 44, 88, 88, 10); ink(cr, WHITE, 8)
        if not ul: line(cr, [(738, y), (762, y + 28), (815, y - 50)], 18, (60, 130, 80))
    ell(cr, 540, 975, 360, 84); col(cr, RED); cr.set_line_width(12); cr.stroke(); boom(cr, "¡UPS!", 830, 1120, 150, t - .45)
def quien(cr, t, d):
    bg(cr, (30, 32, 44)); ell(cr, 540, 760, 460, 560); col(cr, GOLD, .9); cr.fill()
    with at(cr, 540, 1290, 1.5): rr(cr, -104, -290, 208, 420, 50); col(cr, INK); cr.fill(); ell(cr, 0, -412, 124, 128); cr.fill(); [ (ell(cr, s * 120, -400, 24, 32), cr.fill()) for s in (-1, 1)]
    text(cr, "?", 540, 690, 330, "Bangers", WHITE, 14, rot=.08 * math.sin(t * 9))
def vinc(cr, t, d):
    rays(cr, RED, dark(RED, .85), t); speed(cr, t, a=.35); toon(cr, 540, 1300, 1.5, t=t, expr="malo", look=(.3, 0), hl=(-130, -200), hr=(150, -200), **PERU); plate(cr, "VINCENZO PERUGGIA", 540, 330, 130, t - .1, BONE)
def cristal(cr, t, d):
    room(cr, (150, 128, 92), WOOD, 1180); g = max(0, math.sin(t * 9)); mona(cr, 710, 640, 1.15, look=(-1, .1), expr="susto"); cr.rectangle(520, 380, 380, 520); col(cr, (170, 214, 222), .42); cr.fill_preserve(); col(cr, WHITE); cr.set_line_width(10); cr.stroke(); line(cr, [(560, 560), (680, 420)], 12, WHITE); line(cr, [(570, 630), (740, 430)], 7, WHITE)
    toon(cr, 290, 1250, 1.15, t=t, traje="peto", sombrero="gorra", sc=(96, 84, 70), expr="feliz", look=(1, -.2), hl=(150, -280), hr=(190, -440 - 60 * g), **{k: v for k, v in PERU.items() if k not in ("ropa",)})
    with at(cr, 290 + 215, 1250 - 505 - 66 * g, 1, .3 - .7 * g): rr(cr, -10, -30, 20, 130, 6); ink(cr, WOOD, 7); rr(cr, -50, -60, 100, 48, 8); ink(cr, GREY, 8)
    plate(cr, "ANTES DEL ROBO", 540, 270, 100, t - .15, GOLD); boom(cr, "¡TOC!", 420, 480, 100, (t - .3) % .7, BONE, GOLD) if t > .3 else None
def toc(cr, t, d):
    pasillo(cr); puerta(cr, 720); g = 16 * abs(math.sin(t * 14)); toon(cr, 330, 1260, 1.15, t=t, expr="enfado", look=(1, 0), hl=(-90, -160), hr=(215 + g, -400), **DETEC); boom(cr, "¡TOC, TOC!", 600, 400, 130, t - .15)
def informe(cr, t, d):
    bg(cr, WOOD); [line(cr, [(-50, q), (1130, q + 16)], 6, dark(WOOD, .75)) for q in range(150, 1900, 210)]; papel(cr, 520, 760, 760, 900, -.04, 0); text(cr, "INFORME", 510, 420, 130, "Anton", INK, rot=-.04)
    n = int(clamp((t - .15) / .75) * 24); s = "NADA RARO\nEN ESTA CASA"[:n]; [text(cr, l, 220, 640 + 170 * i, 120, "Bangers", NAVY, rot=-.04, align=0) for i, l in enumerate(s.split("\n")) if l]
    ls = s.split("\n"); x = 235 + 50 * len(ls[-1]); y = 650 + 165 * (len(ls) - 1); limb(cr, (1150, 1500), (950, 1200), (x + 110, y + 90), 110, DETEC["ropa"]); ell(cr, x + 105, y + 80, 72, 62); ink(cr, SKIN, 10)
    with at(cr, x + 20, y + 10, 1, -.7): cr.rectangle(-12, -20, 24, 210); ink(cr, GOLD, 7)
def tapaba(cr, t, d):
    k = ease(t / .5); mesa_detective(cr, t); flecha(cr, (180, 640), (330, 1010), ease((t - .3) / .35), RED, 34, .35); boom(cr, "¡AQUÍ!", 240, 560, 140, t - .55)
def mapa3(cr, t, d):
    v = (lerp(5.4, 6.9, ease(t / d)), 46.4, 66); mapa(cr, v, ("Italy",), c=(110, 142, 96)); a, b = proj(2.35, 48.86, v), proj(11.25, 43.77, v); e = flecha(cr, a, b, ease(t / 1.5), RED, 28, -.22); pin(cr, *a, 1, .9, NAVY); tren(cr, e[0] - 20, e[1] - 40, .95, t) if e else None; plate(cr, "FLORENCIA", b[0] - 190, b[1] + 150, 96, t - 1.0); plate(cr, "1913", 540, 330, 150, t - .15, GOLD, INK, .04)
def solito(cr, t, d):
    rays(cr, TEAL, light(TEAL, .15), t); toon(cr, 540, 1290, 1.4, t=t, expr="feliz", look=(0, 0), hl=(-190, -260), hr=(190, -260), **PERU); mona(cr, 540, 1000, .95, .04 * math.sin(t * 8), expr="feliz"); plate(cr, "¡SE VENDE!", 540, 330, 140, t - .1, RED, WHITE, .05)
def antic(cr, t, d):
    room(cr, (120, 96, 72), WOOD, 1180); frame(cr, 140, 420, 160, 200, GOLD, TEAL); ell(cr, 940, 470, 70, 100); ink(cr, BRICK, 8); mona(cr, 360, 760, .95, -.05, look=(1, 0), expr="feliz")
    toon(cr, 760, 1260, 1.25, True, ropa=(74, 50, 70), pelo=(190, 186, 180), barba=True, bigote="morsa", t=t, expr="susto" if t > .5 else "normal", look=(1, -.1), hl=(-120, -200), hr=(170, -320), corbata=GOLD); ell(cr, 700, 800, 46, 46) if t < .5 else None; col(cr, GOLD); cr.set_line_width(9); cr.stroke()
    boom(cr, "¡ES ELLA!", 560, 380, 135, t - .55, RED, GOLD)
def carcel(cr, t, d):
    room(cr, (110, 112, 116), (84, 82, 80), 1200, False); [line(cr, [(0, q), (1080, q)], 5, (88, 90, 96)) for q in range(200, 1200, 125)]; toon(cr, 400, 1290, 1.25, traje="preso", t=t, expr="normal", look=(.8, -.2), hl=(-120, -330), hr=(130, -330), pelo=PERU["pelo"], bigote="puntas"); rejas(cr, 0, 780, 0, 1920, 5)
    n = min(7, int(t / .17) + 1); papel(cr, 850, 660, 350, 460, .05); cr.rectangle(688, 424, 340, 90); ink(cr, RED, 8); text(cr, "MESES", 858, 470, 70, "Anton", WHITE, rot=.05); text(cr, str(n), 848, 690, 280, "Anton", INK, rot=.05, scale=1 + .15 * (1 - (t / .17) % 1 if n < 7 else 0))
def fama1(cr, t, d):
    rays(cr, (92, 52, 104), (112, 66, 124), t); mona(cr, 540, 690, 1.45, .04 * math.sin(t * 7), gafas=True, expr="feliz")
    for i in range(5):
        x = 60 + i * 240; f = (t * 3.1 + i * .37) % 1; espalda(cr, x, 1330 - 14 * abs(math.sin(t * 8 + i)), GENTE[i][0], GENTE[i][1]); rr(cr, x + 40, 960, 120, 84, 12); ink(cr, INK, 6); ell(cr, x + 100, 1002, 28, 28); ink(cr, GREY, 6)
        if f < .22: poly(cr, [(x + 100 + (190 if q % 2 else 70) * math.cos(q * .3927), 940 + (190 if q % 2 else 70) * math.sin(q * .3927)) for q in range(16)]); col(cr, WHITE, .95); cr.fill()
def fama2(cr, t, d):
    rays(cr, GOLD, light(GOLD, .28), t * 1.5); speed(cr, t, a=.5); mona(cr, 540, 800, 1.6, 0, gafas=True, expr="feliz"); boom(cr, "¡FAMOSA!", 540, 290, 190, t - .05, RED, INK, -.05)
    rng = np.random.default_rng(3); [(cr.save(), cr.translate(rng.random() * W, (rng.random() * H + t * 900 * (.6 + rng.random())) % H), cr.rotate(t * 6 + i), cr.rectangle(-14, -8, 28, 16), ink(cr, (RED, NAVY, WHITE, TEAL)[i % 4], 4), cr.restore()) for i in range(46)]
def bucle(cr, t, d): mesa_detective(cr, t)

PLANOS = {
    "mesa0": [(None, hook, "pop@.35"), ("tenía", hook2, "whoosh boing@.1")],
    "louvre": [(None, mapa1, "whoosh pop@.45 sello@.95"), ("lunes", ext, "whoosh sello@.9")],
    "bata": [(None, bata1, "whoosh"), ("descuelga", bata2, "boom"), ("se", bata3, "whoosh nota@.2")],
    "puerta": [(None, puerta1, "clac clac@.7"), ("quién", puerta2, "whoosh"), ("fontanero", puerta3, "ding pop@.3")],
    "hueco": [(None, hueco, "tictac tictac@1")],
    "mapa": [(None, mapa2, "whoosh pop@.2 pop@.4 clac@1.15"), ("Nada", nada, "sello boom")],
    "poeta": [(None, poeta, "clac"), ("Picasso", picasso, "boom sello@.65")],
    "cola": [(None, cola, "whoosh"), ("pared", pared, "ding boing@.15")],
    "huella": [(None, huella1, "riser ding@.95")],
    "ficha": [(None, ficha, "papel whoosh sello@1.35")],
    "lista": [(None, lista1, "whoosh pop@.3 pop@.55 pop@.8 pop@1.05"), ("suya", lista2, "papel boing@.45")],
    "cristal": [(None, quien, "riser"), ("Vincenzo", vinc, "boom"), ("ayudado", cristal, "whoosh toc@.3")],
    "mesa": [(None, toc, "toc@.15"), ("escribió", informe, "papel papel@.3 papel@.6"), ("sobre", tapaba, "boom ding@.55")],
    "florencia": [(None, mapa3, "whoosh sello@.15"), ("solito", solito, "pop"), ("anticuario", antic, "whoosh boom@.55")],
    "carcel": [(None, carcel, "clac pop@.17 pop@.34 pop@.51 pop@.68 pop@.85 ding@1.02")],
    "fama": [(None, fama1, "flash flash@.4 flash@.8 flash@1.3"), ("famoso", fama2, "boom ding")],
    "bucle": [(None, bucle, "whoosh")],
}
