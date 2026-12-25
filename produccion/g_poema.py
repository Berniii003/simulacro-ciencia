"""GOLPE MAESTRO · Short G7: ¿Por qué estos ladrones dejaron un poema en el banco? (Banco Río, Acassuso, Argentina, 13 de enero de 2006).
Estética clásica (GOLPE.md). Hilo visual: la nota, con cara y piernas, a la que se le va tachando verso a verso. Personajes con la misma ropa que en el largo L1."""
from golpe import *
from gl_bancorio import BETO, ELLA, VIT, ARA, POLI, HALC, GENTE, banco, patrulla, pistola, muro_cajas
NAME = "G7_poema"; GIRO = "giro"
CLAVE = {k: "a" for k in "POEMA ARGENTINA POLICIA NOTA VERSO RICACHONES CORRECTO REPLICAS PLATA DINERO JOYAS OCHO KILOS CUADERNO PELICULA CAER BIEN SUSCRIBETE BOCADILLO TEORIA".split()} | {k: "r" for k in "LADRON VERDAD ARMAS RENCORES PERDIO AMORES AMANTE CONTARSELO CLARA DELATA HUNDIO".split()}
PARED = (112, 124, 128); SUELO = (104, 98, 92); LATON = (166, 148, 106); CIELO = (158, 178, 172); NOCHE = (44, 52, 74); VINO = (112, 58, 66); VERDE = (128, 164, 118); HOJA = (244, 234, 206); BIEN = (84, 132, 84)
VERSOS = ("EN BARRIO DE RICACHONES", "SIN ARMAS", "NI RENCORES", "ES SOLO PLATA", "Y NO AMORES"); FINAL = "v?xxx"
VIG = dict(traje="liso", ropa=(92, 84, 70), sombrero="gorra", sc=(70, 64, 54)); ABUELA = dict(traje="vestido", ropa=(120, 92, 128), pelo=(206, 204, 198))
def marca(cr, x, y, m, s=1.0, t=9.0):
    """v = verdad, x = mentira, ? = en duda."""
    if t < 0 or m == " ": return
    with at(cr, x, y, s * lerp(2.2, 1, ease(t / .12))):
        if m == "v": [line(cr, [(-34, 2), (-8, 30), (40, -34)], w, c) for w, c in ((34, INK), (19, BIEN))]
        if m == "x": [line(cr, [(-30 * q, -30), (30 * q, 30)], w, c) for w, c in ((34, INK), (19, RED)) for q in (-1, 1)]
        if m == "?": text(cr, "?", 0, 0, 104, "Anton", GOLD, 9)
def poema(cr, x, y, s=1.0, t=0.0, rot=0.0, expr="sonrisa", look=(0, 0), marcas="", tm=9.0, hl=(-360, -300), hr=(360, -300), walk=None, sudor=False, piernas=True):
    """La nota, con cara. (x,y) = pies; mide ~860 de alto con s=1. marcas = una letra por verso; tm = segundos desde que cae la última."""
    bob = abs(math.sin(walk)) * 16 if walk is not None else 5 * math.sin(t * 5)
    with at(cr, x, y - bob * s, s, rot):
        if piernas: [(limb(cr, (q * 90, -110), (q * 96, -60), (q * 100 + (50 * math.sin(walk + q) if walk is not None else 0), -14 + bob), 30, HOJA), ell(cr, q * 104 + (50 * math.sin(walk + q) if walk is not None else 0), -10 + bob, 42, 20), ink(cr, INK, 6)) for q in (-1, 1)]
        for q, h in ((-1, hl), (1, hr)): limb(cr, (q * 270, -430), ((q * 270 + h[0]) / 2 + q * 40, (h[1] - 430) / 2 + 30), h, 30, HOJA); ell(cr, *h, 27, 27); ink(cr, WHITE, 7)
        poly(cr, [(-290, -850), (230, -850), (290, -790), (290, -90), (-290, -90)]); ink(cr, HOJA, 11); poly(cr, [(230, -850), (230, -790), (290, -790)]); ink(cr, dark(HOJA, .8), 7)
        [(cr.rectangle(q * 150 - 60, -880, 120, 44), ink(cr, (196, 168, 116), 6)) for q in (-1, 0)]
        for i, v in enumerate(VERSOS):
            yy = -520 + i * 88; m = marcas[i] if i < len(marcas) else " "; ult = i == len(marcas) - 1
            line(cr, [(-262, yy + 40), (262, yy + 40)], 3, (176, 184, 180)); text(cr, v, -262, yy, 66, "Anton", (150, 142, 128) if m == "x" else NAVY, align=0, maxw=400); marca(cr, 218, yy, m, .82, tm if ult else 9)
        for q in (-1, 1):
            ex = q * 66; big = 1.3 if expr == "susto" else 1
            if expr == "guiño" and q == 1: line(cr, [(ex - 30, -712), (ex, -698), (ex + 30, -712)], 10); continue
            ell(cr, ex, -712, 40 * big, 46 * big); ink(cr, WHITE, 8); ell(cr, ex + look[0] * 18, -712 + look[1] * 20, 13, 16); col(cr, INK); cr.fill()
            if expr == "triste": line(cr, [(ex - q * 34, -786), (ex + q * 34, -768)], 11)
            if expr == "malo": line(cr, [(ex - q * 34, -764), (ex + q * 34, -786)], 11)
        if expr in ("susto", "canta"): ell(cr, 0, -612, 26, 30 if expr == "susto" else 12 + 22 * abs(math.sin(t * 11))); ink(cr, (120, 36, 36), 7)
        elif expr == "triste": cr.arc(0, -582, 34, 3.6, 5.8); col(cr, INK); cr.set_line_width(10); cr.stroke()
        elif expr == "silbido": ell(cr, 20, -616, 14, 15); ink(cr, (120, 36, 36), 6)
        else: cr.arc(0, -640, 46, .15, 2.99); col(cr, INK); cr.set_line_width(10); cr.stroke()
        for q in (-1, 1): ell(cr, q * 128, -654, 24, 15); col(cr, RED, .3); cr.fill()
        if sudor:
            for i in range(3): k = (t * 1.5 + i * .33) % 1; ell(cr, (-1) ** i * 216, -780 + 130 * k, 11, 18); ink(cr, (140, 200, 226), 5)
def tira(cr, i, m=" ", t=9.0, tm=-1.0, y=330):
    """Tira de papel con el verso i y su marca."""
    if t < 0: return
    with at(cr, 540, y, back(t / .2), -.02): cr.rectangle(-450 + 10, -84 + 12, 900, 168); col(cr, INK, .5); cr.fill(); poly(cr, [(-450, -84), (450, -84), (436, -40), (450, 0), (436, 44), (450, 84), (-450, 84), (-436, 40), (-450, 0), (-436, -44)]); ink(cr, HOJA, 9); text(cr, VERSOS[i], -72, 0, 116, "Anton", NAVY, maxw=640); marca(cr, 350, 0, m, 1.45, tm)
def boveda(cr, n=58, y=1190): bg(cr, (78, 82, 86)); muro_cajas(cr, 0, 140, 9, 12, n, 120, 86); cr.rectangle(-W, y, 3 * W, H); ink(cr, SUELO, 10); [line(cr, [(-60, q), (1140, q)], 5, dark(SUELO, .82)) for q in (1290, 1420, 1580)]
def mundo(cr, c=CIELO, y=1130): bg(cr, c); nubes(cr, 0, 330); cr.rectangle(-W, y, 3 * W, H); ink(cr, (96, 98, 104), 9); cr.rectangle(-W, y, 3 * W, 40); ink(cr, GREY, 7)
def replica(cr, x, y, s, r=0.0): pistola(cr, x, y, s, r, (84, 88, 96), True)
def destellos(cr, t, pts):
    for x, y in pts:
        if (t * 4 + x) % 2 < 1.3: line(cr, [(x - 28, y), (x + 28, y)], 9, WHITE); line(cr, [(x, y - 28), (x, y + 28)], 9, WHITE)
# ---------- planos ----------
def gancho(cr, t):
    boveda(cr); poly(cr, [(300, 760), (980, 260), (1080, 1290), (520, 1290)]); col(cr, (250, 230, 160), .3); cr.fill()
    toon(cr, 220, 1300, 1.1, t=t, expr="susto", sudor=True, look=(1, -.1), hl=(-120, -190), hr=(150, -330), **HALC); rr(cr, 350, 905, 92, 46, 10); ink(cr, INK, 6); cr.rectangle(438, 896, 26, 64); ink(cr, GOLD, 6)
    poema(cr, 710, 1270, .98, t, .03 * math.sin(t * 4), "guiño" if .9 < t % 1.7 < 1.4 else "sonrisa", (-.7, .1), "", 9, (-350, -770 + 25 * math.sin(t * 7)), (318, -250)); [replica(cr, x, y, .8, r) for x, y, r in ((470, 1400, -.2), (760, 1420, .1), (980, 1390, .3))]
def n_hook(cr, t, d): gancho(cr, t)
def n_recita(cr, t, d): rays(cr, VINO, light(VINO, .1), t); poema(cr, 540, 1330, 1.12, t, .04 * math.sin(t * 5), "canta", (0, -.6), "", 9, (-370, -640), (370, -500 + 40 * math.sin(t * 6))); [text(cr, "♥", x, y + 20 * math.sin(t * 5 + x), 130, "DejaVu Sans", RED, 9) for x, y in ((130, 420), (950, 480), (110, 1120))]
def n_mapa(cr, t, d): k = ease(t / 1.1); v = (lerp(-62, -60.5, k), lerp(-26, -35.5, k), lerp(9, 24, k)); mapa(cr, v, ("Argentina",)); x, y = proj(-58.5, -34.5, v); pin(cr, x, y, t - .4, 1.4, NAVY); plate(cr, "ARGENTINA", 540, 1120, 140, t - .15); plate(cr, "2006", 540, 300, 160, t - .7, GOLD, INK, .05)
def n_cerco(cr, t, d):
    mundo(cr); banco(cr, 540, 1140, 1.0); [patrulla(cr, lerp(x0, x1, ease((t - .1 * i) / .3)), y, 1.05, t, f) for i, (x0, x1, y, f) in enumerate(((-300, 200, 1230, False), (1400, 880, 1230, True)))]
    [toon(cr, x, 1400, .72, t=t + x, expr="enfado", look=(.3, -.8), hl=(-120, -330), hr=(120, -330), **V) for x, V in ((390, POLI), (690, HALC))]; boom(cr, "¡RODEADOS!", 540, 380, 130, t - .15)
def n_nadie(cr, t, d): room(cr, PARED, SUELO, 1190); cr.rectangle(380, 470, 320, 720); ink(cr, (34, 36, 44), 11); poly(cr, [(700, 470), (900, 520), (900, 1260), (700, 1190)]); ink(cr, WOOD, 10); [toon(cr, x, 1300, 1.1, t=t + x, expr="susto", look=(q, -.2), hl=(-140, -300), hr=(140, -300), **HALC) for x, q in ((210, 1), (870, -1))]; text(cr, "¿?", 540, 780, 230, "Bangers", GOLD, 14, rot=.12 * math.sin(t * 7)); plate(cr, "NADIE", 540, 320, 170, t - .25, RED, WHITE)
def n_pistolas(cr, t, d): bg(cr, SUELO); [line(cr, [(-60, q), (1140, q)], 6, dark(SUELO, .84)) for q in range(200, 1900, 210)]; [line(cr, [(q, 0), (q, 1920)], 6, dark(SUELO, .84)) for q in (180, 540, 900)]; [replica(cr, x, y - 300 * (1 - back((t - .12 * i) / .2)), 2.1, r) for i, (x, y, r) in enumerate(((400, 520, -.18), (660, 800, .16), (380, 1070, -.06))) if t > .12 * i]
def n_nota(cr, t, d): room(cr, PARED, SUELO, 1190); toon(cr, 190, 1300, 1.0, t=t, expr="susto", look=(1, -.2), hl=(-100, -170), hr=(170, -300), **POLI); toon(cr, 900, 1300, 1.0, t=t, expr="normal", look=(-1, -.2), hl=(-170, -300), hr=(100, -170), **HALC); poema(cr, 545, 1290, .82, t, 0, "malo", (math.sin(t * 5), 0), "", 9, (-330, -330), (330, -330)); boom(cr, "¡TACHÁN!", 540, 360, 140, t - .1)
def n_plantilla(cr, t, d):
    bg(cr, (124, 100, 74)); papel(cr, 540, 860, 860, 640, .02)
    for i, l in enumerate("RICACHONES"): x, y = 235 + (i % 5) * 153, 730 + (i // 5) * 240; text(cr, l, x, y, 190, "Anton", NAVY, a=float(t > .06 * i)); cr.rectangle(x - 60, y - 9, 120, 9); col(cr, BONE); cr.fill()
    q = min(9, int(t / .06)); x, y = 235 + (q % 5) * 153, 730 + (q // 5) * 240; rr(cr, x - 90, y - 130, 180, 260, 10); col(cr, GOLD); cr.set_line_width(26); cr.stroke(); limb(cr, (1200, 1500), (1000, 1250), (x + 100, y + 120), 90, (48, 44, 54)); ell(cr, x + 96, y + 116, 62, 54); ink(cr, SKIN, 10); plate(cr, "LETRA: ANÓNIMA", 540, 340, 130, t - .5, GOLD)
def n_lupa(cr, t, d): rays(cr, NAVY, light(NAVY, .13), t); poema(cr, 760, 1310, .92, t, 0, "susto", (-.8, 0), "", 9, (-330, -240), (340, -240), sudor=True); ladron(cr, 240, 1310, 1.15, t=t, look=(.9, -.2), hl=(-110, -170), hr=(150, -330)); lupa(cr, 460, 800 + 10 * math.sin(t * 5), .85, .55, lambda c: (ell(c, 0, 0, 80, 92), ink(c, WHITE, 9), ell(c, -24, 0, 26, 32), col(c, INK), c.fill())); text(cr, "¿?", 540, 400, 220, "Bangers", GOLD, 13)
def n_versos(cr, t, d): bg(cr, (92, 72, 56)); dots(cr, INK, .2, 300, 1500); poema(cr, 540, 1330, 1.2, t, 0, "sonrisa", (0, .8), "", 9, (-350, -300), (350, -300)); k = int(t / .16) % 5; rr(cr, 190, 1330 + 1.2 * (-520 + 88 * k) - 52, 700, 102, 12); col(cr, RED); cr.set_line_width(13); cr.stroke()
def casona(cr, x, y, s, c):
    with at(cr, x, y, s):
        cr.rectangle(-230, -330, 460, 330); ink(cr, c, 10); poly(cr, [(-270, -330), (-170, -470), (170, -470), (270, -330)]); ink(cr, BRICK, 10); [(cr.rectangle(q - 30, yy, 60, 84), ink(cr, (120, 156, 168), 7)) for q in (-150, 150) for yy in (-280, -140)]; [(cr.rectangle(q - 14, -230, 28, 230), ink(cr, WHITE, 7)) for q in (-74, 74)]; poly(cr, [(-104, -230), (0, -310), (104, -230)]); ink(cr, WHITE, 8); rr(cr, -40, -160, 80, 160, 36); ink(cr, WOOD, 8)
def n_barrio(cr, t, d): mundo(cr, y=1040); [casona(cr, x, y, s, c) for x, y, s, c in ((200, 1050, .9, SAND), (900, 1050, .9, (196, 170, 160)), (550, 1110, 1.12, BONE))]; cr.rectangle(-W, 1100, 3 * W, H); ink(cr, OLIVE, 9); auto(cr, lerp(-200, 560, ease(t / 1.2)), 1330, 1.3, GOLD, t); tira(cr, 0, t=t)
def n_rico(cr, t, d): rays(cr, GOLD, light(GOLD, .2), t); toon(cr, 540, 1330, 1.22, t=t, expr="feliz", look=(math.sin(t * 3), 0), hl=(-230, -330), hr=(230, -330), ropa=(58, 54, 66), sombrero="chistera", bigote="morsa", pelo=(150, 146, 140)); [fajo(cr, 540 + q * 280, 1330 - 440 - 44 * i, 1.0, .06 * (-1) ** i, VERDE) for q in (-1, 1) for i in range(4)]; tira(cr, 0, "v", 9, t - .15)
def n_sinarmas(cr, t, d): rays(cr, TEAL, light(TEAL, .12), t); [replica(cr, 200 + 325 * i, 610 - 60 * (i % 2), 1.15 * back((t - .9 - .1 * i) / .2), .1 * (-1) ** i) for i in range(3) if t > .9 + .1 * i]; toon(cr, 540, 1330, 1.0, t=t, expr="normal", look=(0, -.8), hl=(-170, -440), hr=(170, -440), **HALC); tira(cr, 1, t=t)
def n_cuela(cr, t, d): bg(cr, (134, 156, 150)); poema(cr, 540, 1330, 1.0, t, .03 * math.sin(t * 6), "silbido", (.6, -.7), "v", 9, (-240, -140), (240, -140)); ell(cr, 540, 395 + 8 * math.sin(t * 5), 170, 34); col(cr, INK); cr.set_line_width(34); cr.stroke(); ell(cr, 540, 395 + 8 * math.sin(t * 5), 170, 34); col(cr, GOLD); cr.set_line_width(19); cr.stroke(); text(cr, "♪", 900, 560 + 30 * math.sin(t * 6), 150, "DejaVu Sans", WHITE, 9)
def n_testigos(cr, t, d):
    room(cr, (120, 96, 78), WOOD, 1190); cr.rectangle(-40, 300, 1160, 70); ink(cr, dark(WOOD, .8), 9)
    for i, (x, V) in enumerate(((200, VIG), (540, POLI), (880, {**VIG, "bigote": "morsa"}))): k = back((t - .15 * i) / .2); toon(cr, x, 1300, 1.0, t=t + i, expr="enfado", boca="habla", look=(0, 0), hl=(-60, -200), hr=(130, -470 * k), **V)
    cr.rectangle(-40, 1130, 1160, 200); ink(cr, dark(WOOD, .9), 11); cr.rectangle(-60, 1100, 1200, 46); ink(cr, light(WOOD, .12), 10); boom(cr, "¡LO JURO!", 540, 470, 150, t - .3)
def n_verdad(cr, t, d): rays(cr, (120, 40, 44), (140, 50, 52), t); speed(cr, t, a=.25); pistola(cr, 500, 740, 2.8, .03 * math.sin(t * 18), (62, 66, 76)); tira(cr, 1, "?", 9, t - .2); plate(cr, "¿Y SI NO ERAN\nDE JUGUETE?", 540, 1100, 84, t - .35, GOLD)
def n_rencores(cr, t, d): boveda(cr, 90); toon(cr, 540, 1310, 1.35, t=t, expr="enfado", boca="habla" if t > .8 else None, look=(.2, 0), hl=(-190, -480 - 20 * math.sin(t * 15)), hr=(190, -480 + 20 * math.sin(t * 15)), **ABUELA); tira(cr, 2, "x", t, t - 1.0)
def n_generaciones(cr, t, d):
    room(cr, VINO, WOOD, 1190); toon(cr, 540, 1320, .8, t=t, expr="triste", look=(0, -1), hl=(-70, -190), hr=(70, -190), **ABUELA)
    for i, (x, y, k) in enumerate(((250, 420, ABUELA), (790, 420, {**GENTE[1], "ropa": NAVY}), (250, 800, ELLA), (790, 800, {**GENTE[4], "ropa": OLIVE}))):
        q = back((t - .13 * i) / .2)
        if t < .13 * i: continue
        with at(cr, x, y, .92 * q, .02 * (-1) ** i): cr.rectangle(-196, -196, 392, 372); ink(cr, GOLD, 10); cr.save(); cr.rectangle(-164, -164, 328, 308); ink(cr, (176, 160, 130), 8, True); cr.clip(); toon(cr, 0, 390, .98, t=0, expr="normal", hl=(-90, -90), hr=(90, -90), **k); cr.restore(); cr.new_path(); joya(cr, 0, 150, .78)
def n_plata(cr, t, d): rays(cr, OLIVE, light(OLIVE, .12), t); poema(cr, 540, 1330, .92, t, 0, "sonrisa", (0, .3), "v?x", 9, (-370, -470), (370, -470)); [fajo(cr, 540 + q * 345, 1330 - 470 - 44 * i, 1.0, .05 * (-1) ** i, VERDE) for q in (-1, 1) for i in range(3)]; tira(cr, 3, t=t, y=310)
def n_dinero(cr, t, d): bg(cr, (72, 96, 84)); monton(cr, 540, 1330, 1000, 560, 110, 4, ease(t / .4), s=1.05); plate(cr, "PLATA = DINERO", 540, 420, 150, t - .05, GOLD)
def n_joyas(cr, t, d):
    room(cr, PARED, SUELO, 1190); table(cr, 560, 1010, 700, 280); rr(cr, 330, 900, 460, 100, 16); ink(cr, GREY, 10); cr.rectangle(290, 866, 540, 34); ink(cr, light(GREY, .4), 9); rr(cr, 460, 920, 200, 62, 8); ink(cr, INK, 5); text(cr, f"{8 * ease(t / .5):.1f} KG", 560, 951, 50, "Anton", (150, 210, 140))
    R = np.random.default_rng(6); [joya(cr, 560 + R.uniform(-1, 1) * 210 * (1 - i / 34), 838 - i * 8, .8, R.uniform(-.9, .9), ((140, 200, 210), RED, GOLD, (120, 170, 120))[i % 4]) for i in range(int(28 * ease(t / .4)))]; destellos(cr, t, ((300, 700), (800, 640), (560, 540))); toon(cr, 940, 1330, .95, t=t, expr="susto", look=(-1, -.1), hl=(-170, -330), hr=(100, -170), **POLI); tira(cr, 3, "x", 9, t - .5)
def n_tiembla(cr, t, d): bg(cr, (36, 34, 46)); poly(cr, [(540, -60), (90, 1330), (990, 1330)]); col(cr, (240, 214, 130), .5); cr.fill(); poema(cr, 540 + 5 * math.sin(t * 50), 1330, 1.08, t, 0, "susto", (math.sin(t * 6), .6), "v?xx", 9, (-150, -620), (150, -620), sudor=True)
def n_corazon(cr, t, d):
    rays(cr, VINO, light(VINO, .1), t); k = ease((t - .35) / .15)
    for q in (-1, 1):
        with at(cr, 540 + q * 34 * k, 800, 1.0 + .03 * math.sin(t * 12), q * .1 * k): cr.move_to(0, -150); cr.curve_to(q * 60, -330, q * 350, -300, q * 330, -70); cr.curve_to(q * 310, 90, q * 120, 210, 0, 330); [cr.line_to(a, b) for a, b in ((34, 220), (-34, 110), (34, 0), (-20, -80))]; cr.close_path(); ink(cr, RED, 12)
    tira(cr, 4, t=t); boom(cr, "¡CRAC!", 780, 1130, 140, t - .4, BONE, INK)
def n_mes(cr, t, d):
    room(cr, (150, 138, 104), WOOD, 1190); papel(cr, 780, 620, 380, 440, .03); cr.rectangle(592, 402, 376, 96); ink(cr, RED, 8); text(cr, "FEBRERO", 780, 450, 70, "Anton", WHITE, rot=.03); [(equis(cr, 646 + 90 * (i % 4), 550 + 74 * (i // 4), t - .05 * i, .34)) for i in range(16)]
    toon(cr, 340, 1320, 1.3, t=t, expr="malo", look=(.7, .4), hl=(-120, -170), hr=(170, -330), **ELLA); rr(cr, 512, 700, 136, 150, 18); ink(cr, GREY, 9); cr.rectangle(528, 718, 104, 110); ink(cr, (176, 206, 206), 5); text(cr, "♥", 580, 773, 80, "DejaVu Sans", RED, 5, scale=1 + .15 * math.sin(t * 9)); rr(cr, 512, 852, 136, 150, 18); ink(cr, GREY, 9); [(rr(cr, 530 + 36 * (i % 3), 872 + 30 * (i // 3), 26, 18, 5), ink(cr, BONE, 3)) for i in range(12)]
def n_amante(cr, t, d):
    bg(cr, (84, 48, 60))
    with at(cr, 540, 760, back(t / .2), -.03):
        cr.rectangle(-450, -430, 900, 860); ink(cr, WHITE, 12); cr.save(); cr.rectangle(-410, -390, 820, 690); ink(cr, (158, 190, 192), 9, True); cr.clip(); ell(cr, 230, -230, 80, 80); ink(cr, GOLD, 8); cr.rectangle(-450, 60, 900, 90); ink(cr, TEAL, 7); cr.rectangle(-450, 150, 900, 300); ink(cr, SAND, 8); toon(cr, -170, 420, 1.05, t=t, expr="feliz", hl=(-120, -170), hr=(130, -250), **{**BETO, "sombrero": "paja", "traje": "liso"}); toon(cr, 170, 420, 1.0, t=t, expr="feliz", hl=(-130, -250), hr=(120, -170), **{**GENTE[4], "ropa": (190, 130, 70)}); cr.restore(); cr.new_path(); text(cr, "♥", 0, -240, 190, "DejaVu Sans", RED, 10, scale=1 + .1 * math.sin(t * 9))
    boom(cr, "¡¿CÓMO?!", 560, 1085, 120, t - .3, RED, GOLD)
def n_furia(cr, t, d): rays(cr, (150, 60, 50), (168, 74, 60), t); speed(cr, t, a=.25); toon(cr, 540, 1420, 1.75, t=t, expr="enfado", look=(0, 0), hl=(-150, -330), hr=(150, -330), **ELLA); [(ell(cr, 540 + q * (260 + 90 * k), 560 - 130 * k, 34 + 40 * k, 28 + 34 * k), col(cr, WHITE, .85 * (1 - k)), cr.fill()) for q in (-1, 1) for k in ((t * 1.6) % 1, (t * 1.6 + .5) % 1)]
def n_cuenta(cr, t, d): room(cr, (96, 108, 124), SUELO, 1190); toon(cr, 270, 1310, 1.15, t=t, expr="enfado", boca="habla", look=(1, 0), hl=(-130, -200), hr=(190, -330 + 20 * math.sin(t * 14)), **ELLA); toon(cr, 820, 1310, 1.1, t=t, expr="feliz", look=(-1, .2), hl=(-90, -230), hr=(40, -240), **POLI); papel(cr, 790, 1060, 190, 220, -.05, 5, WHITE); bubble(cr, "¡FUE ÉL!\nY ÉL. Y ÉL…", 480, 430, 110, t - .1, (-140, 220))
def n_registro(cr, t, d):
    room(cr, (92, 96, 88), (92, 74, 58), 1190); cr.rectangle(560, 560, 440, 630); ink(cr, WOOD, 11)
    for i in range(3): k = ease((t - .15 * i) / .2) * (1, .6, .8)[i]; y = 590 + 200 * i; cr.rectangle(584 - 50 * k, y, 392, 170); ink(cr, light(WOOD, .15), 9); ell(cr, 780 - 50 * k, y + 85, 18, 18); ink(cr, GOLD, 6)
    [papel(cr, x + 60 * math.sin(t * 2 + i), 420 + (t * 260 + i * 210) % 800, 90, 120, t * 2 + i, 3) for i, x in enumerate((180, 460, 900, 700))]; toon(cr, 290, 1320, 1.2, t=t, expr="malo", look=(1, 0), hl=(-150, -330), hr=(210, -330 + 40 * math.sin(t * 16)), **POLI); plate(cr, "REGISTRO", 540, 310, 140, t - .1, NAVY, WHITE)
def libreta(cr, x, y, s, rot, t=9.0):
    with at(cr, x, y, s, rot): rr(cr, -260, -330, 540, 690, 22); ink(cr, dark(BRICK, .65), 10); rr(cr, -280, -350, 540, 690, 22); ink(cr, BRICK, 12); [(cr.rectangle(-306, -300 + 76 * i, 56, 22), ink(cr, GREY, 6)) for i in range(9)]; cr.rectangle(-200, -230, 410, 430); ink(cr, HOJA, 9); [text(cr, v, 5, -176 + 80 * i, 62, "Anton", NAVY, maxw=370) for i, v in enumerate(VERSOS) if t > .1 * i]
def n_tapa(cr, t, d): rays(cr, GOLD, light(GOLD, .2), t); libreta(cr, 560, 800, 1.25, .04 * math.sin(t * 5), t + .3); limb(cr, (-100, 1560), (60, 1400), (215, 1130), 96, (36, 52, 92)); ell(cr, 222, 1120, 66, 58); ink(cr, SKIN, 10); boom(cr, "¡PILLADOS!", 560, 330, 140, t - .3, RED, INK)
def n_boletin(cr, t, d): bg(cr, (92, 72, 56)); dots(cr, INK, .2, 300, 1500); n = min(5, 1 + int(t / .22)); poema(cr, 540, 1330, 1.2, t, 0, "triste", (0, .8), FINAL[:n], t - .22 * (n - 1) if n < 5 else t - .88, (-350, -200), (350, -200), sudor=True)
def n_unodecinco(cr, t, d): rays(cr, RED, dark(RED, .88), t); text(cr, "1/5", 540, 760, 470, "Anton", WHITE, 20, scale=back(t / .2)); stamp(cr, "SUSPENSO", 540, 1130, 150, t - .35)
def n_piensa(cr, t, d): bg(cr, NOCHE); dots(cr, GOLD, .1, 300, 1500); ladron(cr, 540, 1340, 1.45, t=t, expr="malo", look=(.5, -.7), hl=(-120, -170), hr=(80, -330)); [text(cr, "?", 540 + 370 * q, 560, 250, "Bangers", GOLD, 14, rot=.2 * math.sin(t * 5 + q)) for q in (-1, 1)]
def n_caerbien(cr, t, d):
    bg(cr, (60, 34, 40)); poly(cr, [(540, -60), (60, 1250), (1020, 1250)]); col(cr, (244, 220, 150), .45); cr.fill(); cr.rectangle(-W, 1200, 3 * W, H); ink(cr, WOOD, 10)
    for q in (-1, 1): cr.move_to(540 + q * 700, -20); cr.line_to(540 + q * 330, -20); cr.curve_to(540 + q * 360, 400, 540 + q * 470, 700, 540 + q * 440, 1240); cr.line_to(540 + q * 700, 1240); cr.close_path(); ink(cr, RED, 11); [line(cr, [(540 + q * z, 0), (540 + q * (z + 20), 1230)], 6, dark(RED, .75)) for z in (440, 500)]
    [toon(cr, x, 1310, .92, t=t + x, expr="feliz", tilt=.08 * math.sin(t * 6 + x), look=(0, .3), hl=(-130, -210), hr=(150, -430), mascara=True, **V) for x, V in ((290, ARA), (540, VIT), (790, BETO))]
    [(line(cr, [(x, y), (x + 6, y + 60)], 9, OLIVE), ell(cr, x, y, 24, 22), ink(cr, RED, 6)) for i, x in enumerate((180, 420, 660, 900)) for y in (430 + (t * 420 + 170 * i) % 640,)]; boom(cr, "¡BRAVO!", 540, 350, 160, t - .1)
def n_peli(cr, t, d):
    bg(cr, (30, 30, 42)); rr(cr, 130, 300, 820, 620, 16); ink(cr, BONE, 14); cr.save(); rr(cr, 150, 320, 780, 580, 10); cr.clip(); rays(cr, BRICK, light(BRICK, .12), t, 540, 620); [ladron(cr, x, 1010, .8, t=t + x, walk=t * 9 + x, look=(1, 0), hl=(-140, -300), hr=(150, -330)) for x in (330, 740)]; cr.restore(); cr.new_path(); poly(cr, [(540, 1960), (150, 900), (930, 900)]); col(cr, (240, 226, 180), .13); cr.fill()
    for i in range(5): x = 90 + 225 * i; ell(cr, x, 1230, 80, 86); ink(cr, GENTE[i]["pelo"], 9); rr(cr, x - 104, 1270, 208, 300, 30); ink(cr, VINO, 10)
    plate(cr, "BASADA EN HECHOS REALES", 540, 1030, 84, t - .15, GOLD)
def n_sus(cr, t, d): rays(cr, TEAL, light(TEAL, .14), t); ladron(cr, 400, 1330, 1.35, t=t, look=(.4, 0), hl=(-130, -190), hr=(230, -330)); rr(cr, 620, 730, 400, 130, 24); ink(cr, RED, 11); text(cr, "SUSCRÍBETE", 820, 796, 80, "Anton", WHITE, maxw=350, scale=1 + .04 * math.sin(t * 9))
def bocata(cr, x, y, s, rot):
    with at(cr, x, y, s, rot): rr(cr, -330, 40, 660, 120, 56); ink(cr, (206, 150, 86), 12); [(cr.move_to(-320 + 80 * i, 40), cr.curve_to(-310 + 80 * i, 96, -250 + 80 * i, 96, -240 + 80 * i, 40), cr.close_path(), ink(cr, (120, 156, 84), 7)) for i in range(8)]; rr(cr, -326, 0, 652, 46, 18); ink(cr, (190, 92, 84), 8); rr(cr, -316, -34, 632, 44, 14); ink(cr, (240, 208, 110), 8); cr.move_to(-336, -30); cr.curve_to(-340, -210, 340, -210, 336, -30); cr.close_path(); ink(cr, (218, 164, 98), 12); [line(cr, [(q, -124), (q + 60, -90)], 10, dark((218, 164, 98), .75)) for q in (-200, -70, 60, 190)]
def n_bocata(cr, t, d): bg(cr, (58, 78, 66)); speed(cr, t, a=.22); bocata(cr, 540, 800, 1.35 * back(t / .22), .05 * math.sin(t * 6)); [joya(cr, x, y, 1.1, .3 * math.sin(t * 3 + x)) for x, y in ((180, 1120), (430, 1170), (680, 1150), (910, 1110))]; boom(cr, "¡ÑAM!", 780, 420, 170, t - .25)
def n_versos2(cr, t, d): room(cr, (176, 130, 128), WOOD, 1190); toon(cr, 260, 1320, 1.15, t=t, expr="feliz", look=(1, 0), hl=(-120, -190), hr=(200, -330), **{**GENTE[0], "ropa": NAVY}); papel(cr, 520, 900, 190, 230, .06, 0, HOJA); text(cr, "♥", 520, 900, 130, "DejaVu Sans", RED, 6); toon(cr, 850, 1320, 1.1, t=t, expr="normal", look=(-1, 0), hl=(-60, -200), hr=(90, -340), **{**GENTE[1]}); text(cr, "?", 850, 520, 200, "Bangers", GOLD, 13, rot=.15 * math.sin(t * 6)); bubble(cr, "PARA TI…", 330, 420, 120, t - .1, (-40, 200))
def n_bucle(cr, t, d): gancho(cr, t)

PLANOS = {
    "nota0": [(None, n_hook, "boom ding@.3"), ("poema", n_recita, "nota pop@.1")],
    "cerco": [(None, n_mapa, "whoosh pop@.4 sello@.7"), ("policía", n_cerco, "whoosh boom@.15"), ("no", n_nadie, "clac sello@.25")],
    "hallazgo": [(None, n_pistolas, "toc"), ("nota", n_nota, "ding pop@.1"), ("mano", n_plantilla, "papel papel@.3 pop@.5")],
    "examen": [(None, n_lupa, "whoosh"), ("Vamos", n_versos, "papel tictac@.2")],
    "barrio": [(None, n_barrio, "whoosh pop@.1"), ("Correcto", n_rico, "ding sello@.15")],
    "armas": [(None, n_sinarmas, "papel pop@.9 pop@1 pop@1.1"), ("Parece", n_cuela, "nota")],
    "giro": [(None, n_testigos, "toc boom@.3"), ("armas", n_verdad, "boom sello@.35")],
    "rencores": [(None, n_rencores, "whoosh sello@1"), ("joyas", n_generaciones, "pop pop@.13 pop@.26 pop@.39")],
    "plata": [(None, n_plata, "papel"), ("dinero", n_dinero, "papel pop@.05"), ("encontraron", n_joyas, "ding sello@.5")],
    "amores": [(None, n_tiembla, "tictac"), ("no", n_corazon, "riser boom@.4")],
    "amante": [(None, n_mes, "papel toc@.3"), ("él", n_amante, "flash boom@.3")],
    "delata": [(None, n_furia, "riser"), ("Contárselo", n_cuenta, "pop pop@.2")],
    "cuaderno": [(None, n_registro, "clac papel@.3"), ("pone", n_tapa, "ding boom@.3")],
    "cuenta": [(None, n_boletin, "ding boing@.22 sello@.44 sello@.66 sello@.88"), ("solo", n_unodecinco, "boom sello@.35")],
    "teoria": [(None, n_piensa, "whoosh"), ("caer", n_caerbien, "ding pop@.1"), ("hicieron", n_peli, "whoosh pop@.15")],
    "sigue": [(None, n_sus, "pop ding@.2"), ("hundió", n_bocata, "boing pop@.25")],
    "bucle": [(None, n_versos2, "whoosh pop@.1"), ("pregúntate", n_bucle, "boom")],
}
