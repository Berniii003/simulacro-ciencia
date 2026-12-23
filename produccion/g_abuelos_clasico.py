"""GOLPE MAESTRO · Short G4: ¿Por qué unos jubilados pudieron con la cámara acorazada de Londres? (Hatton Garden, Semana Santa de 2015).
Estética clásica (GOLPE.md). Mismo guion, voz y cortes que `g_abuelos.py`, que es la versión VIVO.
Hilo visual: el agujero de tres círculos en el muro. Cada abuelo, un color: marrón (autobús), granate (taladro), verde (coche), azul (compras)."""
from golpe import *
from gl_bancorio import muro_cajas
NAME = "G4_abuelos"; GIRO = "tope"; SALIDA = "G4_abuelos_clasico"; AUDIO = "G4_abuelos"
CLAVE = {k: "a" for k in "SETENTA AUTOBUS GRATIS LONDRES JOYAS SESENTA TALADRAN CIEN VUELVEN CATORCE MILLONES LIBRAS SUSCRIBETE BARCA ABUELO".split()} | {k: "r" for k in "ACORAZADA SUYO CERRADO ALARMA NO IR MARCHA ROMPE VACIAS ABANDONA NADIE HUELLA ERROR COCHE MICROFONOS ALCANTARILLA".split()}
CANA = (206, 204, 198); NOCHE = (46, 52, 80); HORM = (158, 160, 160); LADR = (150, 84, 66); AMAR = (232, 186, 62); ASF = (84, 88, 96); BUSR = (184, 48, 52); CIELO = (150, 176, 184)
BUS = dict(ropa=(150, 116, 74), pelo=CANA, sombrero="boina", sc=WOOD, bigote="morsa", corbata=OLIVE)
TAL = dict(traje="liso", ropa=(136, 60, 72), pelo=CANA, bigote="morsa"); COC = dict(ropa=(92, 116, 82), pelo=CANA, bigote="fino", corbata=GOLD); COM = dict(traje="liso", ropa=(74, 104, 150), pelo=(150, 146, 140), barba=True)
POLI = dict(traje="policia", sombrero="plato", pelo=(110, 66, 40), pant=(36, 52, 92)); GUARDA = dict(traje="liso", ropa=(120, 124, 140), sombrero="gorra", sc=NAVY, bigote="fino", skin=(190, 136, 96), pelo=(36, 28, 26)); TEND = dict(traje="peto", pelo=(176, 96, 50)); REV = dict(ropa=(70, 110, 104), sombrero="kepi", pelo=(60, 40, 30))
ARRIBA = dict(hl=(-170, -470), hr=(170, -470)); JC = ((140, 200, 210), (196, 96, 120), (120, 170, 120), GOLD, (150, 116, 170))
GAFAS = lambda cr, x, y, s: ([(ell(cr, x + q * 44 * s, y, 42 * s, 44 * s), col(cr, INK), cr.set_line_width(9 * s), cr.stroke()) for q in (-1, 1)], line(cr, [(x - 4 * s, y), (x + 4 * s, y)], 8 * s))

def busdentro(cr, t, y=1200):
    bg(cr, BUSR); cr.rectangle(-W, -H, 3 * W, H + 200); ink(cr, SAND, 9)
    for i in range(3):
        x = -110 + i * 440; cr.save(); rr(cr, x, 330, 390, 420, 40); ink(cr, NOCHE, 12, True); cr.clip()
        for k in range(8): q = (k * 230 - t * 420 - i * 440) % 1840 - 300 + x; h = 130 + (k * 83) % 170; cr.rectangle(q, 750 - h, 200, 400); ink(cr, (LADR, SAND, TEAL)[k % 3], 6); [(cr.rectangle(q + 34 + a * 80, 780 - h, 44, 54), ink(cr, (250, 214, 120), 5)) for a in (0, 1)]
        cr.restore(); cr.new_path(); rr(cr, x, 330, 390, 420, 40); col(cr, INK); cr.set_line_width(12); cr.stroke()
    cr.rectangle(-W, 820, 3 * W, 26); ink(cr, GOLD, 7); cr.rectangle(-W, y, 3 * W, H); ink(cr, (92, 96, 108), 9)
def asiento(cr, x, y): rr(cr, x - 170, y - 430, 340, 440, 44); ink(cr, NAVY, 10); [(rr(cr, x - 130 + (i % 3) * 95, y - 390 + (i // 3) * 100, 52, 52, 10), col(cr, (RED, GOLD)[i % 2], .7), cr.fill()) for i in range(12)]
def barra(cr, x): line(cr, [(x, -40), (x, 1210)], 34); line(cr, [(x, -40), (x, 1210)], 20, GOLD)
def sentado(cr, x, y, s, t, V, **k):
    toon(cr, x, y, s, t=t, piernas=False, **V, **k)
def rodillas(cr, x, y, s): [(limb(cr, (x + q * 34 * s, y - 118 * s), (x + (q * 40 + 50) * s, y - 128 * s), (x + (q * 40 + 90) * s, y - 40 * s), 44 * s, (52, 54, 62)), ell(cr, x + (q * 40 + 106) * s, y - 22 * s, 44 * s, 21 * s), ink(cr, (40, 28, 24), 7)) for q in (-1, 1)]
def londres(cr, t, y=1190, noche=True):
    bg(cr, NOCHE if noche else CIELO)
    if noche: R = np.random.default_rng(7); [(ell(cr, R.uniform(0, 1080), R.uniform(40, 560), 4, 4), col(cr, BONE, .8), cr.fill()) for _ in range(34)]; ell(cr, 860, 250, 78, 78); ink(cr, (244, 232, 190), 9); ell(cr, 886, 236, 15, 15); col(cr, SAND); cr.fill()
    else: nubes(cr, t)
    cr.rectangle(196, y - 830, 100, 560); ink(cr, SAND, 8); poly(cr, [(186, y - 830), (246, y - 960), (306, y - 830)]); ink(cr, TEAL, 8); ell(cr, 246, y - 760, 38, 38); ink(cr, BONE, 7); line(cr, [(246, y - 760), (246, y - 784)], 6); line(cr, [(246, y - 760), (262, y - 752)], 6)
    for i in range(5):
        x = -70 + i * 250; h = 520 - 70 * (i % 2); c = (LADR, dark(LADR, .85))[i % 2]; cr.rectangle(x, y - h, 250, h); ink(cr, c, 8); cr.rectangle(x - 8, y - h - 22, 266, 30); ink(cr, SAND, 7); [(cr.rectangle(x + 36 + a * 104, y - h + 54 + b * 130, 66, 88), ink(cr, (250, 214, 120) if noche and (a + b + i) % 3 == 0 else (84, 100, 116), 6)) for a in (0, 1) for b in (0, 1)]; cr.rectangle(x + 14, y - 150, 222, 150); ink(cr, (120, 128, 132), 7); [line(cr, [(x + 20, y - q), (x + 230, y - q)], 4, (92, 98, 104)) for q in (30, 60, 90, 120)]
    cr.rectangle(-W, y, 3 * W, H); ink(cr, ASF, 9); cr.rectangle(-W, y, 3 * W, 32); ink(cr, GREY, 6)
def sotano(cr, c=(96, 104, 118)): room(cr, c, (92, 90, 92), 1190, False); [line(cr, [(-20, q), (1100, q)], 5, dark(c, .82)) for q in range(170, 1180, 130)]; cr.rectangle(-W, 210, 3 * W, 38); ink(cr, BRICK, 8); cr.rectangle(-W, 262, 3 * W, 24); ink(cr, OLIVE, 7)
def cajas(cr, n=0, y=1170): bg(cr, (74, 80, 88)); muro_cajas(cr, -20, 110, 9, int((y - 110) / 88) + 1, n, 126, 88); cr.rectangle(-W, y, 3 * W, H); ink(cr, HORM, 9); [line(cr, [(q * 190 - 200, y), (q * 340 - 700, 1920)], 5, dark(HORM, .82)) for q in range(8)]
def oficina(cr, c=(104, 124, 140)): room(cr, c, WOOD, 1200); rr(cr, 90, 330, 300, 360, 12); ink(cr, NOCHE, 11); line(cr, [(240, 330), (240, 690)], 8); line(cr, [(90, 510), (390, 510)], 8); cr.rectangle(700, 340, 290, 220); ink(cr, SAND, 10); [(cr.rectangle(726 + (i % 3) * 86, 364 + (i // 3) * 92, 62, 70), ink(cr, (BONE, GOLD, TEAL)[i % 3], 5)) for i in range(6)]
def puerta(cr, x, y, s=1.0, g=0.0):
    """Puerta redonda de cámara acorazada."""
    with at(cr, x, y, s):
        ell(cr, 0, 0, 240, 240); ink(cr, (108, 120, 130), 13); [(ell(cr, 205 * math.cos(i * .5236), 205 * math.sin(i * .5236), 14, 14), ink(cr, GOLD, 5)) for i in range(12)]; ell(cr, 0, 0, 168, 168); ink(cr, (140, 152, 160), 9)
        for w, c in ((30, INK), (16, GOLD)): [line(cr, [(0, 0), (120 * math.cos(g + i * 1.257), 120 * math.sin(g + i * 1.257))], w, c) for i in range(5)]
        ell(cr, 0, 0, 38, 38); ink(cr, GOLD, 8)
def agujero(cr, x, y, s=1.0, dentro=None):
    """Los tres círculos solapados del muro."""
    with at(cr, x, y, s):
        f = lambda r: [ell(cr, q, 0, r, r) for q in (-150, 0, 150)]
        for r, c in ((144, INK), (131, (120, 122, 124)), (116, INK)): f(r); col(cr, c); cr.fill()
        cr.save(); f(107); cr.clip(); col(cr, (36, 34, 44)); cr.paint(); dentro(cr) if dentro else None; cr.restore(); cr.new_path()
def pared(cr): bg(cr, HORM); R = np.random.default_rng(9); [(ell(cr, R.uniform(0, 1080), R.uniform(0, 1180), 14, 9), col(cr, dark(HORM, .8)), cr.fill()) for _ in range(60)]; [line(cr, [(-20, q), (1100, q)], 5, dark(HORM, .82)) for q in (300, 660, 1020)]; cr.rectangle(-W, 1200, 3 * W, H); ink(cr, (92, 90, 92), 9)
def rejilla(cr): cr.rectangle(-320, -160, 640, 320); ink(cr, (120, 132, 140), 0); muro_cajas(cr, -300, -150, 6, 4, 0, 100, 78)
def grietas(cr, x, y, r0, r1, n=9, k=1.0): [line(cr, [(x + r0 * math.cos(a), y + r0 * .8 * math.sin(a)), (x + (r0 + (r1 - r0) * .5 * k) * math.cos(a + .1), y + (r0 + (r1 - r0) * .5 * k) * .8 * math.sin(a + .1)), (x + (r0 + (r1 - r0) * k) * math.cos(a), y + (r0 + (r1 - r0) * k) * .8 * math.sin(a))], 7) for a in (i * 6.283 / n + .2 for i in range(n))]
def maquina(cr, x, y, s=1.0, rot=0.0, c=OLIVE):
    """Bomba hidráulica; (x,y) = base."""
    with at(cr, x, y, s, rot): line(cr, [(20, -110), (140, -270)], 32); line(cr, [(20, -110), (140, -270)], 17, RED); cr.rectangle(-90, -220, 80, 120); ink(cr, GREY, 8); rr(cr, -130, -110, 260, 110, 18); ink(cr, c, 10); ell(cr, 60, -56, 34, 34); ink(cr, WHITE, 7); line(cr, [(60, -56), (78, -74)], 6, RED)
def candado(cr, x, y, s=1.0):
    with at(cr, x, y, s): cr.arc(0, -40, 44, 3.14, 6.28); col(cr, INK); cr.set_line_width(32); cr.stroke(); cr.arc(0, -40, 44, 3.14, 6.28); col(cr, GREY); cr.set_line_width(17); cr.stroke(); rr(cr, -70, -44, 140, 116, 16); ink(cr, GOLD, 9); ell(cr, 0, 6, 13, 15); col(cr, INK); cr.fill(); cr.rectangle(-6, 8, 12, 32); cr.fill()
def telefono(cr, x, y, s, t):
    with at(cr, x, y, s, .06 * math.sin(t * 60)): poly(cr, [(-110, 60), (-76, -40), (76, -40), (110, 60)]); ink(cr, RED, 9); ell(cr, 0, 14, 36, 32); ink(cr, BONE, 6); rr(cr, -130, -92, 260, 46, 22); ink(cr, RED, 9)
def parada(cr, x, y, s=1.0):
    with at(cr, x, y, s): line(cr, [(0, 0), (0, -690)], 34); line(cr, [(0, 0), (0, -690)], 20, GREY); ell(cr, 0, -750, 108, 108); ink(cr, RED, 11); ell(cr, 0, -750, 74, 74); ink(cr, WHITE, 7); cr.rectangle(-124, -782, 248, 64); ink(cr, NAVY, 8); text(cr, "BUS", 0, -750, 56, "Anton", WHITE)
def abono(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot):
        rr(cr, -370, -240, 740, 480, 34); ink(cr, (74, 104, 150), 12); text(cr, "ABONO JUBILADO", 0, -166, 92, "Anton", WHITE, maxw=640); cr.save(); cr.rectangle(-320, -90, 260, 280); ink(cr, SAND, 8, True); cr.clip(); toon(cr, -190, 560, 1.15, expr="feliz", ropa=(110, 80, 130), pelo=None, piernas=False, bigote="puntas"); cr.restore(); cr.new_path(); [line(cr, [(-10, 100 + 46 * i), (310 - 70 * i, 100 + 46 * i)], 12, BONE) for i in range(2)]

def a_bus(cr, t, d):
    cr.translate(0, 5 * abs(math.sin(t * 7))); busdentro(cr, t); barra(cr, 90); asiento(cr, 420, 1230); sentado(cr, 430, 1290, 1.3, t, BUS, expr="malo" if t % 2.4 < 1.7 else "feliz", look=(.9 * math.sin(t * 1.4), 0), hl=(60, -190), hr=(200, -200)); rodillas(cr, 430, 1290, 1.3)
    taladro(cr, 730, 1010 + 4 * math.sin(t * 15), 1.0, -1.15); limb(cr, (560, 960), (640, 1090), (690, 1040), 40, BUS["ropa"]); ell(cr, 694, 1034, 32, 32); ink(cr, SKIN, 8); plate(cr, "76 AÑOS", 330, 270, 130, t - .35, GOLD)
def a_sueno(cr, t, d):
    busdentro(cr, t); asiento(cr, 250, 1260); sentado(cr, 260, 1310, 1.2, t, BUS, expr="feliz", look=(.6, -.8), hl=(-90, -180), hr=(150, -360)); k = back(t / .3)
    [(ell(cr, x, y, r, r * .85), ink(cr, WHITE, 8)) for x, y, r in ((480, 810, 24), (540, 740, 36))]
    with at(cr, 700, 460, k): [(ell(cr, 240 * math.cos(i * .785), 190 * math.sin(i * .785), 130, 115), ink(cr, WHITE, 16)) for i in range(8)]; ell(cr, 0, 0, 290, 230); col(cr, WHITE); cr.fill(); puerta(cr, 0, 0, .86, t * 2)
def busrojo(cr, x, y, s, t):
    with at(cr, x, y, s):
        ell(cr, 0, 4, 500, 24); col(cr, INK, .3); cr.fill(); rr(cr, -480, -780, 960, 740, 50); ink(cr, BUSR, 13); [(rr(cr, -440 + i * 176, q, 150, 160, 14), ink(cr, (250, 214, 120) if (i + (q > -500)) % 3 else (130, 160, 172), 8)) for i in range(5) for q in (-720, -390)]; cr.rectangle(-476, -520, 952, 70); ink(cr, BONE, 7); text(cr, "76 · HATTON GARDEN", 0, -485, 56, "Anton", INK)
        cr.save(); rr(cr, 88, -390, 150, 160, 14); cr.clip(); toon(cr, 163, -90, .52, t=t, expr="malo", look=(1, 0), piernas=False, **BUS); cr.restore(); cr.new_path(); rr(cr, 88, -390, 150, 160, 14); col(cr, INK); cr.set_line_width(9); cr.stroke()
        for q in (-300, 300): ell(cr, q, -44, 80, 80); ink(cr, INK, 8); ell(cr, q, -44, 34, 34); ink(cr, GREY, 7); line(cr, [(q + 28 * math.cos(t * 9), -44 + 28 * math.sin(t * 9)), (q - 28 * math.cos(t * 9), -44 - 28 * math.sin(t * 9))], 7)
def a_fuera(cr, t, d): londres(cr, t); busrojo(cr, lerp(60, 520, ease(t / d)), 1290 + 4 * math.sin(t * 24), 1.02, t); boom(cr, "¡PIII!", 260, 330, 130, t - .1, BONE, RED)
def a_pase(cr, t, d):
    rays(cr, BUSR, light(BUSR, .12), t); y = lerp(1500, 720, back(t / .3)); limb(cr, (640, 1900), (600, 1500), (560, y + 330), 150, BUS["ropa"]); ell(cr, 550, y + 260, 100, 84); ink(cr, SKIN, 11); abono(cr, 540, y, 1.15, -.04 + .03 * math.sin(t * 4)); stamp(cr, "GRATIS", 700, 700, 150, t - .45)
def a_nosuyo(cr, t, d):
    busdentro(cr, t); toon(cr, 800, 1290, 1.12, True, t=t, expr="enfado", look=(1, 0), hl=(-90, -150), hr=(190, -330), **REV); toon(cr, 270, 1290, 1.15, t=t, expr="normal", boca="silbido", look=(-1, -.6), hl=(-90, -150), hr=(170, -340), **BUS); abono(cr, 480, 860, .24, .1); [text(cr, "♪", 90 + 60 * i, 640 - 60 * i - 20 * math.sin(t * 6 + i), 90, "DejaVu Sans", WHITE, 8) for i in range(2)]; stamp(cr, "NO ES SUYO", 560, 330, 150, t - .3)
def a_mapa(cr, t, d):
    k = ease(t / 1.1); v = (lerp(4, -1.2, k), lerp(47, 52.8, k), lerp(26, 86, k)); mapa(cr, v, ("United Kingdom",)); x, y = proj(-.11, 51.52, v); pin(cr, x, y, t - .35, 1.4, NAVY); plate(cr, "LONDRES", 540, 1090, 150, t - .35); plate(cr, "2015", 540, 300, 150, t - .95, GOLD, INK, .05)
def a_calle(cr, t, d):
    londres(cr, t); cr.rectangle(150, 470, 780, 730); ink(cr, (92, 60, 96), 12); cr.rectangle(210, 650, 660, 540); ink(cr, (250, 226, 160), 10); [(poly(cr, [(x - 60, 1120), (x - 20, 960), (x + 20, 960), (x + 60, 1120)]), ink(cr, NAVY, 7), joya(cr, x, 1020, .8, 0, c)) for x, c in ((340, JC[0]), (540, JC[1]), (740, JC[2]))]
    persiana(cr, 540, 1190, 660, 540, 1 - ease(t / 1.1)); cr.rectangle(190, 500, 700, 126); ink(cr, INK, 9); text(cr, "JOYAS", 540, 563, 104, "Anton", GOLD); stamp(cr, "CERRADO", 540, 910, 160, t - 1.3)
def a_banda(cr, t, d):
    londres(cr, t); taladro(cr, 470, 1210, .85)
    for i, (V, x, y, s, e) in enumerate(((COM, 200, 1270, 1.05, "malo"), (COC, 880, 1270, 1.05, "feliz"), (TAL, 540, 1300, 1.15, "feliz"))): u = 30 * abs(math.sin(t * 5 + i)); toon(cr, x, y, s, t=t + i, expr=e, look=(.3 * math.sin(t * 2 + i), 0), hl=(-130, -400 - u) if i == 2 else (-90, -150), hr=(130, -400 - u) if i == 1 else (100, -160), **V)
def a_tarta(cr, t, d):
    sotano(cr); toon(cr, 540, 1230, 1.2, t=t, expr="feliz", look=(0, .4), hl=(-170, -430), hr=(170, -430), **TAL); poly(cr, [(462, 620), (618, 620), (540, 400)]); ink(cr, GOLD, 9); [(ell(cr, a, b, 12, 12), ink(cr, RED, 4)) for a, b in ((520, 580), (570, 570), (540, 500))]; ell(cr, 540, 398, 24, 24); ink(cr, WHITE, 6)
    for x, V in ((150, COM), (930, COC)): toon(cr, x, 1260, .95, t=t + x, expr="feliz", look=(1 if x < 540 else -1, 0), hl=(-100, -330), hr=(100, -330), **V)
    rr(cr, 300, 1080, 480, 180, 22); ink(cr, (206, 150, 156), 11); cr.move_to(296, 1090); [cr.curve_to(296 + i * 81 + 10, 1160, 296 + i * 81 + 70, 1160, 296 + (i + 1) * 81.3, 1100) for i in range(6)]; cr.line_to(784, 1070); cr.line_to(296, 1070); cr.close_path(); ink(cr, WHITE, 9); text(cr, "67", 540, 1200, 100, "Anton", RED, 5)
    for x in (430, 540, 650): cr.rectangle(x - 11, 970, 22, 102); ink(cr, TEAL, 6); ell(cr, x, 945 + 3 * math.sin(t * 20 + x), 15, 26); ink(cr, GOLD, 5)
    R = np.random.default_rng(4); [(cr.rectangle(R.uniform(0, W), (R.uniform(0, 1250) + t * 400) % 1250, 20, 13), ink(cr, (RED, GOLD, TEAL, OLIVE)[i % 4], 3)) for i in range(26)]
def a_ascensor(cr, t, d):
    bg(cr, (62, 66, 84)); cr.rectangle(170, -300, 740, 2600); ink(cr, (92, 98, 112), 11); o = 90 * t / d
    for i in range(-1, 8): cr.rectangle(140, i * 330 - 40 - o, 800, 54); ink(cr, GREY, 9); line(cr, [(190, i * 330 + 20 - o), (890, i * 330 + 286 - o)], 18); line(cr, [(190, i * 330 + 20 - o), (890, i * 330 + 286 - o)], 8, (120, 126, 136))
    line(cr, [(640, -300), (640, 2000)], 22); line(cr, [(640, -300), (640, 2000)], 10, SAND); w = 30 * math.sin(t * 9)
    for i, (V, y) in enumerate(((COM, 560), (TAL, 930), (COC, 1300))): toon(cr, 520, y + 40 + o * .6, .72, t=t + i, expr=("susto", "triste", "enfado")[i], sudor=True, look=(.3, .9), hl=(162, -240 + w), hr=(166, -420 - w), **V)
def a_taladro(cr, t, d):
    v = 5 * math.sin(t * 70); sotano(cr); cr.rectangle(830, -60, 700, 1260); ink(cr, HORM, 13); R = np.random.default_rng(6); [(ell(cr, 850 + 230 * R.random(), 1180 * R.random(), 12, 8), col(cr, dark(HORM, .78)), cr.fill()) for _ in range(30)]; grietas(cr, 850, 930, 30, 190); x = 270 + 50 * t / d
    toon(cr, x, 1290, 1.2, t=t, expr="enfado", sudor=True, look=(1, .2), tilt=.06, hl=(80, -270 + v), hr=(190, -290 + v), **TAL); taladro(cr, x + 210, 930 + v, .95, 0, t * 4); [(ell(cr, 830 - 330 * f, 930 - 240 * math.sin(f * 2.4) * (1 if i % 2 else .4) + 300 * f * f, 18, 13), ink(cr, HORM, 5)) for i, f in enumerate((t * 2.6 + i / 9) % 1 for i in range(9))]; boom(cr, "¡RRRRR!", 520, 370, 170, t - .1, RED, GOLD, -.08 + .03 * math.sin(t * 50)); plate(cr, "50 CM", 900, 1110, 90, t - .5, GOLD)
def a_alarma(cr, t, d):
    bg(cr, (120, 40, 44)); col(cr, (216, 84, 70), .8); [(poly(cr, [(540, 560), (540 + 1700 * math.cos(t * 5 + q), 560 + 1700 * math.sin(t * 5 + q)), (540 + 1700 * math.cos(t * 5 + q + .5), 560 + 1700 * math.sin(t * 5 + q + .5))]), cr.fill()) for q in (0, 2.09, 4.19)]; cr.rectangle(-W, 1200, 3 * W, H); ink(cr, (74, 50, 54), 9)
    cr.move_to(420, 620); cr.curve_to(420, 400, 660, 400, 660, 620); cr.close_path(); ink(cr, (240, 74 + 60 * (t % .3 < .15), 60), 12); rr(cr, 390, 612, 300, 56, 10); ink(cr, GREY, 9)
    for x, V in ((210, COM), (870, COC), (540, TAL)): toon(cr, x, 1290, 1.02, t=t + x, expr="susto", sudor=True, look=(.2, -1), **V, **ARRIBA)
    boom(cr, "¡NIIINO!", 540, 330, 130, t - .1, BONE, GOLD)
def a_aviso(cr, t, d): oficina(cr); toon(cr, 430, 1260, 1.25, t=t, expr="susto", look=(1, .5), hl=(-120, -330), hr=(150, -250), **POLI); table(cr, 540, 1050, 960, 260); telefono(cr, 790, 985, 1.25, t); [line(cr, [(790 + 180 * math.cos(a), 960 + 170 * math.sin(a)), (790 + 240 * math.cos(a), 960 + 230 * math.sin(a))], 11) for a in (-2.4, -1.9, -1.4, -.9)]; boom(cr, "¡ALARMA!", 600, 350, 140, t - .3, RED, GOLD)
def a_dona(cr, t, d):
    oficina(cr); toon(cr, 380, 1260, 1.25, t=t, expr="dormido", boca="sonrisa", look=(0, 0), hl=(-120, -330), hr=(130, -290), **POLI); table(cr, 540, 1050, 960, 260); ell(cr, 540, 880, 76, 76); ink(cr, (206, 150, 90), 9); ell(cr, 540, 874, 62, 58); ink(cr, (206, 130, 140), 5); ell(cr, 540, 880, 23, 23); ink(cr, (104, 124, 140), 7); papel(cr, 800, 830, 380, 380, .05); text(cr, "AVISO", 805, 720, 92, "Anton", INK, rot=.05); [line(cr, [(660, 900 + 40 * i), (930 - 60 * i, 912 + 40 * i)], 6, GREY) for i in range(3)]; stamp(cr, "NO IR", 790, 840, 130, t - .15)
def portal(cr, t): londres(cr, t); cr.rectangle(430, 380, 560, 820); ink(cr, SAND, 12); cr.rectangle(490, 520, 440, 680); ink(cr, (58, 92, 84), 12); [(cr.rectangle(520 + a * 200, 560 + b * 310, 180, 260), ink(cr, (74, 112, 100), 8)) for a in (0, 1) for b in (0, 1)]; line(cr, [(710, 520), (710, 1196)], 8); text(cr, "88", 710, 450, 90, "Anton", INK)
def a_vigila(cr, t, d):
    s = math.sin(t * 2.6); portal(cr, t); ell(cr, 710, 860 + 60 * s, 190, 210); col(cr, (255, 240, 170), .4); cr.fill(); candado(cr, 710, 870, 1.3); toon(cr, 230, 1290, 1.18, t=t, expr="normal", look=(1, -.2 + .4 * s), hl=(-90, -150), hr=(170, -330), **GUARDA); poly(cr, [(490, 860), (700, 700 + 60 * s), (700, 1020 + 60 * s), (490, 900)]); col(cr, (255, 240, 170), .3); cr.fill(); rr(cr, 420, 856, 86, 48, 8); ink(cr, INK, 6); plate(cr, "CERRADA", 640, 290, 130, t - .8, GOLD)
def a_semarcha(cr, t, d):
    bg(cr, NOCHE); cr.rectangle(220, 250, 820, 510); ink(cr, LADR, 10); [(cr.rectangle(290 + a * 190, 310 + b * 180, 110, 120), ink(cr, (84, 100, 116), 7)) for a in range(4) for b in (0, 1) if not (a == 2 and b)]; cr.rectangle(660, 520, 150, 240); ink(cr, (58, 92, 84), 9); cr.rectangle(-W, 760, 3 * W, H); ink(cr, (112, 84, 62), 10); cr.rectangle(-W, 760, 3 * W, 26); ink(cr, GREY, 6); toon(cr, lerp(460, 60, t / d), 775, .62, True, t=t, walk=t * 10, expr="feliz", boca="silbido", look=(1, 0), **GUARDA)
    rr(cr, 130, 880, 820, 380, 16); ink(cr, (70, 78, 92), 12); cr.rectangle(690, 880, 90, 380); ink(cr, HORM, 8); v = 4 * math.sin(t * 60); toon(cr, 440, 1255, .56, t=t, expr="enfado", look=(1, 0), hl=(60, -250), hr=(150, -270), **TAL); taladro(cr, 540 + v, 1085, .42, 0, t * 4); toon(cr, 240, 1255, .54, t=t, expr="malo", look=(.4, -1), hl=(-90, -150), hr=(110, -480), **COM)
def a_agujero(cr, t, d): pared(cr); grietas(cr, 540, 690, 260, 520, 11); agujero(cr, 540, 690, 1.35, rejilla); [toon(cr, x, 1400, 1.0, t=t + x, expr="susto" if t > .5 else "feliz", look=(.8 if x < 540 else -.8, -.8), hl=(-100, -160), hr=(100, -160), **V) for x, V in ((210, COM), (870, TAL))]; stamp(cr, "ACERO", 540, 360, 170, t - .6)
def armario(cr, x, y, s, t, cara=True):
    with at(cr, x, y, s):
        cr.rectangle(-230, -820, 460, 820); ink(cr, (108, 120, 130), 13); muro_cajas(cr, -200, -790, 4, 9, 0, 100, 84)
        if cara: rr(cr, -170, -640, 340, 260, 30); ink(cr, (140, 152, 160), 9); [(ell(cr, q * 70, -560, 42, 46), ink(cr, WHITE, 7), ell(cr, q * 70 - 16, -552, 13, 15), col(cr, INK), cr.fill(), line(cr, [(q * 70 - 44, -624 + 8 * q), (q * 70 + 44, -624 - 8 * q)], 12)) for q in (-1, 1)]; cr.arc(0, -470, 48, .15, 2.99); col(cr, INK); cr.set_line_width(10); cr.stroke()
def a_empujan(cr, t, d): v = 6 * math.sin(t * 40); sotano(cr); armario(cr, 820, 1230, .98, t); [toon(cr, x + v, 1290 - 20 * (1 - i), 1.1, t=t + i, expr="enfado", sudor=True, look=(1, 0), tilt=.14, hl=(150, -330), hr=(190, -240), **V) for i, (V, x) in enumerate(((COM, 150), (TAL, 390)))]; boom(cr, "¡GNNN!", 330, 400, 150, t - .1, BONE, GOLD)
def a_rompe(cr, t, d):
    k = t > .12; q = max(0, t - .12); sotano(cr); armario(cr, 890, 1220, .8, t); maquina(cr, 520, 1250, 1.5, -.12 if k else 0)
    if k: [(ell(cr, 520 + 120 * math.cos(i * 1.1), 960 - 160 * clamp(q * 1.4) + 60 * math.sin(i * 1.7), 84, 68), ink(cr, (120, 118, 124), 7)) for i in range(6)]; R = np.random.default_rng(3); [(ell(cr, x, y, 25, 25), ink(cr, (GREY, GOLD, OLIVE)[i % 3], 7), ell(cr, x, y, 9, 9), col(cr, INK), cr.fill()) for i, (x, y) in enumerate((520 + math.cos(a) * w * q, 1040 + math.sin(a) * w * q + 700 * q * q) for a, w in ((-1.57 + R.uniform(-1.4, 1.4), R.uniform(400, 950)) for _ in range(13)))]
    toon(cr, 200, 1290, 1.1, t=t, expr="susto" if k else "enfado", sudor=True, look=(1, .2), **TAL, **ARRIBA); boom(cr, "¡CRAC!", 560, 360, 190, t - .12, RED, GOLD)
def a_vacias(cr, t, d): londres(cr, t); [toon(cr, x - 70 * t, 1290 - 14 * i, 1.05, True, t=t + i, walk=t * 6 + i, expr="triste", look=(.6, .8), tilt=.05, **V) for i, (V, x) in enumerate(((TAL, 860), (COM, 560), (COC, 260)))]; plate(cr, "0 LIBRAS", 540, 330, 160, t - .3, RED, WHITE)
def a_abandona(cr, t, d): londres(cr, t, noche=False); parada(cr, 850, 1250, 1.0); toon(cr, 360, 1290, 1.2, t=t, expr="enfado", boca="habla", look=(.4, 0), hl=(-90, -150), hr=(160, -430 - 16 * math.sin(t * 12)), **BUS); bubble(cr, "¡YO ME\nVOY!", 420, 400, 130, t - .15, (-40, 230))
def ferreteria(cr):
    bg(cr, (120, 140, 144))
    for j in range(4):
        yy = 420 + j * 200
        for i in range(8): x = 50 + i * 142; h = 80 + (i * 37 + j * 23) % 66; c = (RED, GOLD, TEAL, BRICK, NAVY, OLIVE)[(i * 2 + j) % 6]; (rr(cr, x - 40, yy - h, 80, h, 8) if (i + j) % 3 else ell(cr, x, yy - 44, 42, 42)); ink(cr, c, 7)
        cr.rectangle(-80, yy, 1240, 30); ink(cr, WOOD, 8)
    cr.rectangle(-W, 1180, 3 * W, H); ink(cr, SAND, 9); [line(cr, [(q * 190 - 200, 1180), (q * 340 - 700, 1920)], 5, dark(SAND, .84)) for q in range(8)]
def a_tienda(cr, t, d): ferreteria(cr); toon(cr, 840, 1290, 1.1, True, t=t, expr="feliz", look=(1, 0), hl=(-90, -150), hr=(120, -330), **TEND); toon(cr, 240, 1290, 1.12, t=t, expr="malo", look=(1, 0), hl=(-90, -150), hr=(170, -330), **COM); maquina(cr, 540, 1270 - 12 * abs(math.sin(t * 7)), 1.15, 0, NAVY); plate(cr, "FERRETERÍA", 540, 260, 120, 1, BONE)
def a_precio(cr, t, d):
    rays(cr, TEAL, light(TEAL, .14), t); maquina(cr, 520, 1270, 2.3, .03 * math.sin(t * 8), NAVY)
    with at(cr, 640, 480, back(t / .2), .1 + .05 * math.sin(t * 7)): line(cr, [(-190, 0), (-250, 170)], 7); poly(cr, [(-250, 0), (-160, -130), (300, -130), (300, 130), (-160, 130)]); ink(cr, GOLD, 12); ell(cr, -180, 0, 20, 20); ink(cr, TEAL, 7); text(cr, "96 £", 75, 0, 190, "Anton", RED, maxw=380)
def a_noches(cr, t, d):
    n = t / d * 2.2; f = n % 1; q = .5 + .5 * math.cos(n * 6.283); londres(cr, t, noche=False); col(cr, NOCHE, .25 + .5 * q); cr.rectangle(-W, -H, 3 * W, H + 1190); cr.fill(); a = 3.1416 * (1 + f); x, y = 540 + 420 * math.cos(a), 760 + 330 * math.sin(a); ell(cr, x, y, 84, 84); ink(cr, (244, 232, 190), 9); ladron(cr, 540, 1290, 1.1, t=t, look=(math.cos(a), -.8), hl=(-90, -150), hr=(130, -330)); plate(cr, f"NOCHE {min(3, 1 + int(n))}", 540, 320, 160, 1, GOLD)
def a_vuelven(cr, t, d): x = lerp(-120, 20, ease(t / d)); sotano(cr); [toon(cr, x + q, 1290, 1.12, t=t + i, walk=t * 8 + i, expr=("feliz", "malo")[i], look=(1, 0), hl=(-90, -200) if i == 0 else (-90, -150), hr=(100, -200) if i == 0 else (140, -230), **V) for i, (V, q) in enumerate(((TAL, 820), (COM, 330)))]; maquina(cr, x + 575, 1130, .85, .05 * math.sin(t * 16), NAVY)
def a_polilla(cr, t, d):
    def den(cr): rejilla(cr); cr.rectangle(-320, -160, 640, 320); col(cr, INK, .7); cr.fill(); [(ell(cr, q + s * 34, 0, 26, 30), ink(cr, WHITE, 6), ell(cr, q + s * 34 + 10 * math.sin(t * 3), 2, 9, 11), col(cr, INK), cr.fill()) for q in (-120, 130) for s in (-1, 1)]
    pared(cr); grietas(cr, 540, 690, 260, 520, 11); agujero(cr, 540, 690, 1.35, den); [line(cr, [(170, 480), (170 + 210 * math.cos(a), 480 + 210 * math.sin(a))], 4, WHITE) for a in (0, .4, .8, 1.2, 1.57)]; [line(cr, [(170 + r * math.cos(a), 480 + r * math.sin(a)) for a in (0, .4, .8, 1.2, 1.57)], 4, WHITE) for r in (70, 130, 190)]
    y = 960 + 50 * math.sin(t * 2.4); line(cr, [(900, 300), (900, y)], 5, WHITE); [line(cr, [(900 + s * 26, y + 26 + 12 * i), (900 + s * 70, y + 4 + 22 * i), (900 + s * 64, y + 36 + 24 * i)], 7) for s in (-1, 1) for i in range(3)]; ell(cr, 900, y + 34, 42, 46); ink(cr, (92, 60, 96), 8); [(ell(cr, 900 + s * 15, y + 26, 13, 15), ink(cr, WHITE, 4), ell(cr, 896 + s * 15, y + 28, 5, 6), col(cr, INK), cr.fill()) for s in (-1, 1)]
    ladron(cr, 250, 1400, 1.05, t=t, look=(1, -.8), hl=(-90, -150), hr=(160, -400)); plate(cr, "2 DÍAS AHÍ", 560, 330, 140, t - .6, GOLD)
def a_cajas(cr, t, d):
    n = int(73 * ease(t / (d * .75))); cajas(cr, n * .9); [joya(cr, 120 + (i * 331) % 860 + 60 * f, 380 + (i * 173) % 460 - 160 * math.sin(f * 2.6) + 460 * f * f, .8, f * 5, JC[i % 5]) for i, f in enumerate((t * 1.3 + i / 9) % 1 for i in range(9))]; toon(cr, 540, 1290, 1.2, t=t, expr="feliz", look=(math.sin(t * 5), -.3), hl=(-170, -450 + 24 * math.sin(t * 14)), hr=(170, -450 - 24 * math.sin(t * 14)), **COM); plate(cr, f"{n} CAJAS", 540, 330, 170, 1, GOLD)
def a_joyas(cr, t, d):
    rays(cr, (92, 52, 104), (112, 66, 124), t); [toon(cr, x, 1200, 1.05, t=t + x, expr="feliz", look=(.6 if x < 540 else -.6, .4), **V, **ARRIBA) for x, V in ((200, TAL), (880, COC))]; R = np.random.default_rng(8); k = ease(t / .45)
    for i in range(80): u = i / 80; x = 540 + R.uniform(-1, 1) * 500 * (1 - u * .82); y = 1290 - 430 * u * k; r = R.uniform(-1, 1); joya(cr, x, y, .95, r, JC[i % 5]) if i % 3 else (ell(cr, x, y, 42, 36), ink(cr, GOLD, 7))
    plate(cr, "14 MILLONES £", 540, 340, 150, t - .1, GOLD)
def cubo(cr, x, y, s=1.0):
    with at(cr, x, y, s): [joya(cr, -100 + i * 50, -440 - 26 * (i % 2), .9, .4 * (-1) ** i, JC[i % 5]) for i in range(5)]; ell(cr, 100, -36, 40, 40); ink(cr, INK, 7); poly(cr, [(-150, -420), (150, -420), (120, -16), (-120, -16)]); ink(cr, (74, 112, 88), 11); [line(cr, [(q, -380), (q * .85, -50)], 6, (54, 84, 66)) for q in (-70, 0, 70)]; rr(cr, -170, -440, 340, 36, 10); ink(cr, (74, 112, 88), 9)
def a_cubo(cr, t, d): x = lerp(-30, 160, t / d); londres(cr, t); [(toon(cr, x + q, 1290 - e, 1.02, t=t + q, walk=t * 10 + q, expr="feliz", look=(1, 0), hl=(110, -260), hr=(150, -280), **V), cubo(cr, x + q + 270, 1290 - e, .85)) for V, q, e in ((COC, 560, 30), (TAL, 90, 0))]; plate(cr, "¿BASURA?", 540, 330, 140, t - .1)
def a_lupa(cr, t, d): x = 660 + 130 * math.sin(t * 2.4); cajas(cr, 60); toon(cr, 330, 1290, 1.2, t=t, expr="susto", look=(1, .2), hl=(-90, -150), hr=(180, -330), **POLI, bigote="fino"); lupa(cr, x, 790, 1.05, -.5, lambda c: text(c, "0", 0, 0, 210, "Anton", RED)); stamp(cr, "NI UNA HUELLA", 540, 380, 145, t - .2)
def a_libro(cr, t, d):
    room(cr, (92, 116, 112), WOOD, 1180); frame(cr, 170, 440, 180, 220, GOLD, SAND); frame(cr, 910, 440, 180, 220, GOLD, NAVY); toon(cr, 540, 1210, 1.35, t=t, expr="susto" if t % 1.6 < .9 else "feliz", look=(0, .9), hl=(-150, -150), hr=(150, -150), **COM); GAFAS(cr, 540, 1210 - 428 * 1.35 + 4 * math.sin(t * 5 + 540) * 0, 1.35)
    with at(cr, 540, 1080, 1.0, .03 * math.sin(t * 5)): rr(cr, -290, -200, 580, 400, 12); ink(cr, GOLD, 13); line(cr, [(0, -196), (0, 196)], 8); text(cr, "CIENCIA FORENSE", 0, -110, 86, "Anton", INK, maxw=500); cr.rectangle(-270, -40, 540, 110); ink(cr, INK, 0); text(cr, "PARA TORPES", 0, 15, 92, "Anton", WHITE, maxw=490); huella(cr, 0, 128, .42, RED)
    [(ell(cr, x, 1090, 40, 46), ink(cr, SKIN, 8)) for x in (246, 834)]
def a_error(cr, t, d):
    londres(cr, t, noche=False); k = t > .5; toon(cr, 480, 1290, 1.3, t=t, expr="susto" if k else "malo", look=(math.sin(t * 4) if not k else .8, -.2), sudor=k, hl=(-90, -150), hr=(170, -400), **COC)
    with at(cr, 716, 790, 1.1, .3 * math.sin(t * 9)): ell(cr, 0, 0, 36, 36); col(cr, INK); cr.set_line_width(24); cr.stroke(); ell(cr, 0, 0, 36, 36); col(cr, GOLD); cr.set_line_width(11); cr.stroke(); rr(cr, -32, 44, 64, 110, 14); ink(cr, INK, 6); ell(cr, 0, 82, 13, 13); ink(cr, RED, 4)
    [text(cr, "?", 250 + 580 * i, 430 + 50 * i, 210, "Bangers", GOLD, 12, rot=.2 * math.sin(t * 7 + i)) for i in (0, 1)]
def camvig(cr, x, y, s, rot, flip=False):
    line(cr, [(x, y - 260), (x, y)], 30); line(cr, [(x, y - 260), (x, y)], 17, GREY)
    with at(cr, x, y, sx=-s if flip else s, sy=s, rot=rot): rr(cr, -120, -52, 210, 104, 14); ink(cr, BONE, 9); rr(cr, 84, -38, 54, 76, 8); ink(cr, (60, 64, 72), 7); ell(cr, -90, -26, 11, 11); ink(cr, RED, 4)
def a_coche(cr, t, d):
    londres(cr, t); auto(cr, lerp(-300, 520, ease(t / .55)), 1280, 1.7, WHITE, t * (t < .55)); [camvig(cr, x, y, 1.2, r, f) for x, y, r, f in ((190, 560, .5, False), (890, 520, -.5, True))]
    for q in (.6, .8):
        if q < t < q + .1: bg(cr, WHITE)
    plate(cr, "SU COCHE", 540, 330, 150, t - .3, RED, WHITE)
def a_micro(cr, t, d):
    oficina(cr); toon(cr, 360, 1260, 1.25, t=t, expr="feliz" if t > .8 else "normal", look=(1, .3), hl=(-120, -330), hr=(150, -260), **{**POLI, "sombrero": None}); y = 1260 - 420 * 1.25; cr.arc(360, y - 4, 172, 3.3, 6.12); col(cr, INK); cr.set_line_width(34); cr.stroke(); cr.arc(360, y - 4, 172, 3.3, 6.12); col(cr, GREY); cr.set_line_width(18); cr.stroke(); [(rr(cr, 360 + s * 164 - 30, y - 34, 60, 100, 20), ink(cr, RED, 8)) for s in (-1, 1)]
    table(cr, 540, 1050, 960, 260); rr(cr, 590, 790, 380, 240, 16); ink(cr, (92, 98, 112), 11)
    for q in (690, 870): ell(cr, q, 880, 62, 62); ink(cr, BONE, 8); [line(cr, [(q, 880), (q + 50 * math.cos(t * 6 + a), 880 + 50 * math.sin(t * 6 + a))], 8) for a in (0, 2.09, 4.19)]
    [(cr.rectangle(630 + i * 38, 1006 - (14 + 36 * abs(math.sin(t * 11 + i))), 22, 14 + 36 * abs(math.sin(t * 11 + i))), col(cr, GOLD), cr.fill()) for i in range(8)]; plate(cr, "GRABANDO", 780, 690, 96, t - .3, RED, WHITE)
def pinta(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot): poly(cr, [(-46, -140), (46, -140), (36, 0), (-36, 0)]); ink(cr, (206, 142, 52), 8); [(ell(cr, q, -146, 24, 20), ink(cr, WHITE, 6)) for q in (-34, 34, 0)]
def a_pub(cr, t, d):
    room(cr, (112, 62, 52), (88, 58, 46), 1180); g = abs(math.sin(t * 7))
    for j in (0, 1): cr.rectangle(60, 560 + j * 190, 960, 26); ink(cr, WOOD, 8); [(rr(cr, 96 + i * 98, 450 + j * 190, 48, 110, 10), ink(cr, (OLIVE, BRICK, TEAL, GOLD, RED)[(i + j) % 5], 6), cr.rectangle(110 + i * 98, 412 + j * 190, 20, 42), ink(cr, INK, 4)) for i in range(10)]
    toon(cr, 230, 1270, 1.15, t=t, expr="feliz", boca="habla", look=(1, 0), hl=(-100, -160), hr=(150, -300 - 60 * g), **TAL); toon(cr, 850, 1270, 1.15, True, t=t + 1, expr="feliz", look=(1, 0), hl=(-100, -160), hr=(150, -300 - 50 * g), **COC); pinta(cr, 405, 950 - 69 * g, .95, .1); pinta(cr, 675, 950 - 57 * g, .95, -.1); table(cr, 540, 1080, 620, 260)
    line(cr, [(540, 1060), (540, 960)], 15); ell(cr, 540, 920, 38, 50); ink(cr, GREY, 8); [line(cr, [(508, 902 + i * 18), (572, 902 + i * 18)], 4) for i in range(3)]; rr(cr, 500, 1030, 80, 34, 8); ink(cr, RED, 6); bubble(cr, "¡FUIMOS\nNOSOTROS!", 470, 390, 110, t - .1, (-120, 260))
def a_genios(cr, t, d):
    cajas(cr, 60)
    for i, (V, x) in enumerate(((COM, 190), (COC, 890), (TAL, 540))):
        y = 1260 + 35 * (i == 2); toon(cr, x, y, 1.08, t=t + i, expr="susto" if t > .6 else "malo", look=(0, -.6), hl=(-90, -150), hr=(90, -150), **V); f = max(0, t - .5 - .08 * i)
        with at(cr, x, y - 660 + 1000 * f * f, 1.0, f * 3 * (-1) ** i): poly(cr, [(-84, 40), (-104, -62), (-50, -20), (0, -78), (50, -20), (104, -62), (84, 40)]); ink(cr, GOLD, 9); [(ell(cr, q, 16, 9, 9), ink(cr, RED, 4)) for q in (-44, 0, 44)]
    stamp(cr, "¿GENIOS?", 540, 370, 170, t - .1)
def a_mirar(cr, t, d):
    def den(cr): rejilla(cr); toon(cr, 0, 300, .8, t=t, expr="malo", look=(0, .6), piernas=False, hl=(-150, -250), hr=(150, -250), **TAL)
    pared(cr); grietas(cr, 540, 640, 240, 480, 11); agujero(cr, 540, 640, 1.25, den); toon(cr, 190, 1290, .98, True, t=t, expr="normal", boca="silbido", look=(1, -.3), **GUARDA); toon(cr, 890, 1290, .98, t=t, expr="dormido", hl=(-90, -150), hr=(90, -150), **POLI); plate(cr, "NADIE BAJÓ", 540, 1000, 110, t - .3, GOLD)
def a_barca(cr, t, d):
    bg(cr, (48, 54, 62)); [(ell(cr, 540, 640, 1000 * q, 900 * q), ink(cr, tuple(int(v * (1.15 - .5 * q)) for v in (112, 116, 112)) if i % 2 else tuple(int(v * (1.05 - .5 * q)) for v in (112, 116, 112)), 8)) for i, q in enumerate((1.3, 1.02, .8, .62, .47, .35, .25))]; ell(cr, 540, 640, 170, 150); ink(cr, (26, 28, 34), 7); y = 1130 + 10 * math.sin(t * 2.6); L = [dict(traje="liso", ropa=(196, 90, 58), pelo=(44, 32, 28), barba=True), dict(ropa=(136, 140, 150), pelo=(70, 62, 58)), dict(traje="liso", ropa=GOLD, pelo=(120, 78, 44), sombrero="gorra", sc=NAVY)]
    [toon(cr, 290 + i * 250, y + 90, 1.0, t=t + i, piernas=False, expr=("feliz", "malo", "feliz")[i], look=(1, 0), hl=(-90, -170), hr=(90, -170), **V) for i, V in enumerate(L)]
    cr.move_to(60, y - 40); cr.curve_to(140, y - 90, 200, y - 20, 300, y - 20); cr.line_to(780, y - 20); cr.curve_to(880, y - 20, 940, y - 90, 1020, y - 40); cr.curve_to(1000, y + 120, 920, y + 130, 860, y + 130); cr.line_to(220, y + 130); cr.curve_to(160, y + 130, 80, y + 120, 60, y - 40); cr.close_path(); ink(cr, BRICK, 13); line(cr, [(150, y + 50), (930, y + 50)], 9, GOLD); cr.rectangle(-W, y + 100, 3 * W, H); ink(cr, (74, 108, 100), 10); [line(cr, [((1180 - 500 * t + i * 263) % 1300 - 160, 1290 + (i % 4) * 90), ((1180 - 500 * t + i * 263) % 1300 - 50, 1290 + (i % 4) * 90)], 8, (130, 164, 150)) for i in range(8)]; plate(cr, "¡SUSCRÍBETE!", 540, 320, 150, t - .1, GOLD)
def a_parada(cr, t, d): x = lerp(80, 480, t / d); londres(cr, t, noche=False); parada(cr, 880, 1250, 1.0); toon(cr, x, 1290, 1.2, t=t, walk=t * 13, expr="malo", look=(1 if t % 1 < .7 else -1, 0), sudor=True, tilt=.06, hl=(-130, -230), hr=(130, -230), **BUS); [(ell(cr, x - 190 - 60 * i - 60 * ((t * 3) % 1), 1270 - 14 * i, 34 - 8 * i, 24 - 6 * i), ink(cr, BONE, 5)) for i in range(3)]

from g_abuelos import PLANOS as _P          # mismos cortes y sonidos que la versión anterior: la mezcla y los doblajes siguen valiendo
PLANOS = {k: [(q, globals()[f.__name__], *s) for q, f, *s in v] for k, v in _P.items()}
