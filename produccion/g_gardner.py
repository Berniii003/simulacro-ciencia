"""GOLPE MAESTRO · Short G6: ¿Por qué los vigilantes abrieron la puerta a los ladrones? (Museo Gardner, Boston, 18 de marzo de 1990).
Estética clásica (GOLPE.md). Hilo visual: los bigotes postizos de los falsos policías y el reloj (1:24 → 2:45 → 8:15). Vigilante 1 = jersey verde y melena; vigilante 2 = granate."""
from golpe import *
NAME = "G6_gardner"; GIRO = "tiziano"
CLAVE = {k: "a" for k in "POLICIA BOSTON MUSEO MAESTRAS LLAMAR REMBRANDT VERMEER MANET DEGAS TRECE QUINIENTOS SEIS MILLONES DOLARES TIZIANO NAPOLEON ADORNO COMODOS FBI DIEZ RECOMPENSA SUSCRIBETE DIAMANTES".split()} | {k: "r" for k in "MADRUGADA ABRE SALGA ALARMA UNICO ATRACO ESPOSAN OCHENTA MINUTOS RARISIMO DEJAN NUNCA NOMBRES VACIOS".split()}
NOCHE = (42, 50, 72); MURO = (134, 92, 78); SEDA = (112, 58, 66); VERDE = (84, 112, 100); SOTANO = (92, 96, 104); HOL = (72, 96, 92)
F1 = dict(traje="policia", sombrero="plato", pelo=(34, 28, 26)); F2 = dict(traje="policia", sombrero="plato", pelo=(120, 70, 40))
V1 = dict(traje="liso", ropa=(98, 128, 84), pelo=(104, 66, 38)); V2 = dict(traje="liso", ropa=(140, 66, 62), pelo=(36, 30, 30), skin=SKIN2)
def bigotazo(cr, x, y, s, c, caida=0.0, flip=False):
    """Bigote postizo sobre la cara (pies del muñeco en x,y). caida 0–1: se despega de un lado."""
    q = -1 if flip else 1
    with at(cr, x + q * 8 * s, y - 412 * s + 52 * s + 34 * s * caida, sx=q * s, sy=s, rot=.55 * caida * q):
        cr.move_to(0, -12); cr.curve_to(-50, -46, -100, -20, -112, 30); cr.curve_to(-80, 14, -40, 40, 0, 16); cr.curve_to(40, 40, 80, 14, 112, 30); cr.curve_to(100, -20, 50, -46, 0, -12); cr.close_path(); ink(cr, c, 8)
def melena(cr, x, y, s, c):
    with at(cr, x, y - 412 * s, s): [(cr.move_to(q * 96, -70), cr.curve_to(q * 160, -50, q * 158, 30, q * 132, 62), cr.curve_to(q * 116, 70, q * 104, 50, q * 106, 10), cr.close_path(), ink(cr, c, 7)) for q in (-1, 1)]
def falso(cr, x, y, s, V, t=0.0, caida=0.0, flip=False, **k): toon(cr, x, y, s, flip=flip, t=t, **V, **k); bigotazo(cr, x, y - 4 * math.sin(t * 5 + x) * s, s, V["pelo"], caida, flip)
def vig(cr, x, y, s, V, t=0.0, **k):
    toon(cr, x, y, s, t=t, **V, **k)
    if V is V1: melena(cr, x, y - (4 * math.sin(t * 5 + x) if k.get("walk") is None else abs(math.sin(k["walk"])) * 14) * s, s, V["pelo"])
def estrellas(cr, n=36): R = np.random.default_rng(5); [(ell(cr, R.uniform(0, W), R.uniform(30, 560), 4, 4), col(cr, BONE, .8), cr.fill()) for _ in range(n)]
def portal(cr, ab=0.0):
    """Entrada lateral del museo, de noche."""
    bg(cr, MURO); ladrillos(cr, MURO, -60, 1200); cr.rectangle(-W, 1200, 3 * W, H); ink(cr, (92, 90, 96), 9); [line(cr, [(-60, q), (1140, q)], 5, (76, 74, 80)) for q in (1290, 1420, 1580)]
    cr.rectangle(320, 330, 440, 870); ink(cr, SAND, 12); cr.rectangle(370, 400, 340, 800); ink(cr, (246, 224, 160) if ab else INK, 9); w = 340 * (1 - .8 * ab); poly(cr, [(370, 400), (370 + w, 400 - 30 * ab), (370 + w, 1200 + 50 * ab), (370, 1200)]); ink(cr, (58, 84, 78), 10)
    if ab < .4: [(rr(cr, 400, y, 280, h, 8), ink(cr, (70, 100, 92), 7)) for y, h in ((450, 250), (740, 410))]; ell(cr, 668, 800, 18, 18); ink(cr, GOLD, 6)
    line(cr, [(540, 220), (540, 280)], 10); poly(cr, [(490, 280), (590, 280), (620, 330), (460, 330)]); ink(cr, GOLD, 8)
def timbre(cr, x, y, s, t): rr(cr, x - 50 * s, y - 80 * s, 100 * s, 160 * s, 14); ink(cr, GOLD, 9); ell(cr, x, y, 27 * s, 27 * s); ink(cr, RED, 7); [line(cr, [(x + r * math.cos(a), y + r * math.sin(a)) for r in (100 * s, (140 + 20 * math.sin(t * 30)) * s)], 9, GOLD) for a in (-.9, -.45, 0, .45, .9)]
def puerta0(cr, t):
    portal(cr); col(cr, NOCHE, .28); cr.paint(); poly(cr, [(480, 330), (600, 330), (1040, 1300), (40, 1300)]); col(cr, (250, 226, 150), .28); cr.fill(); timbre(cr, 900, 800, 1.0, t)
    falso(cr, 300, 1290, 1.18, F2, t, .12 + .5 * clamp((t - .7) / .3), expr="susto" if t > .8 else "feliz", look=(.6, 0), hl=(-100, -160), hr=(100, -160)); falso(cr, 660, 1300, 1.22, F1, t, 0, expr="malo", look=(.5, 0), hl=(-100, -170), hr=(186, -408))
def g_hook(cr, t, d): puerta0(cr, t); boom(cr, "¡RIIING!", 640, 380, 150, t - .05, GOLD, RED)
def g_mirilla(cr, t, d):
    bg(cr, (30, 32, 40)); rr(cr, 90, 330, 900, 800, 50); ink(cr, (70, 74, 82), 14); cr.save(); rr(cr, 140, 380, 800, 640, 30); cr.clip(); bg(cr, (110, 132, 124)); falso(cr, 340, 1230, 1.25, F2, t, .45, expr="feliz", look=(0, -.2), hl=(-90, -160), hr=(130, -600)); falso(cr, 730, 1240, 1.3, F1, t, 0, expr="enfado", boca="habla", look=(0, -.1), hl=(-90, -160), hr=(100, -160)); [(cr.rectangle(0, q, W, 5), col(cr, INK, .14), cr.fill()) for q in range(380, 1020, 16)]; cr.restore(); cr.new_path(); rr(cr, 140, 380, 800, 640, 30); col(cr, INK); cr.set_line_width(12); cr.stroke(); ell(cr, 860, 1075, 18, 18); ink(cr, RED, 6); text(cr, "CÁMARA 1", 330, 1075, 60, "Anton", BONE); plate(cr, "¡POLICÍA!", 540, 270, 130, t - .1, RED, WHITE)
def g_hora(cr, t, d): bg(cr, NOCHE); estrellas(cr); ell(cr, 880, 260, 80, 80); ink(cr, (240, 228, 188), 9); cr.rectangle(-W, 1180, 3 * W, H); ink(cr, (58, 60, 74), 9); reloj(cr, 540, 720, 330, 1.4); plate(cr, "1:24", 540, 1120, 160, t - .15, GOLD); plate(cr, "18 DE MARZO", 420, 280, 110, t - .5)
def g_mapa(cr, t, d): k = ease(t / 1.2); v = (lerp(-84, -72.6, k), lerp(40, 42.6, k), lerp(14, 62, k)); mapa(cr, v, ("United States of America",), c=(150, 96, 84)); x, y = proj(-71.1, 42.34, v); pin(cr, x, y, t - .4, 1.4, NAVY); plate(cr, "BOSTON", 540, 1100, 150, t - .35); plate(cr, "1990", 540, 300, 160, t - .9, GOLD, INK, .05)
def marina(cr, x, y, s=1.0, rot=0.0, t=0.0, marco=True):
    """Un barco en la tormenta, a nuestra manera."""
    with at(cr, x, y, s, rot):
        if marco: cr.rectangle(-196, -236, 392, 472); ink(cr, GOLD, 10); cr.rectangle(-172, -212, 344, 424); ink(cr, dark(GOLD, .75), 6)
        cr.save(); cr.rectangle(-160, -200, 320, 400); ink(cr, (92, 96, 84), 7, True); cr.clip(); poly(cr, [(-160, -200), (40, -200), (-60, -20), (-160, 0)]); col(cr, (206, 186, 120)); cr.fill()
        with at(cr, 10, 60, 1, -.3 + .05 * math.sin(t * 5)): line(cr, [(0, 0), (0, -190)], 11, WOOD); poly(cr, [(8, -180), (96, -60), (8, -40)]); ink(cr, BONE, 6); poly(cr, [(-96, 0), (100, 0), (66, 56), (-64, 56)]); ink(cr, WOOD, 7)
        for i, yy in enumerate((90, 140)): cr.move_to(-200, 240); [cr.curve_to(-180 + 90 * j, yy - 46, -140 + 90 * j, yy - 46, -110 + 90 * j, yy + 20) for j in range(5)]; cr.line_to(300, 260); cr.close_path(); ink(cr, ((52, 82, 84), (70, 106, 104))[i], 6)
        cr.restore(); cr.new_path()
def concierto(cr, x, y, s=1.0, rot=0.0, marco=True):
    with at(cr, x, y, s, rot):
        if marco: cr.rectangle(-196, -236, 392, 472); ink(cr, GOLD, 10); cr.rectangle(-172, -212, 344, 424); ink(cr, dark(GOLD, .75), 6)
        cr.save(); cr.rectangle(-160, -200, 320, 400); ink(cr, (196, 182, 146), 7, True); cr.clip(); [(poly(cr, [(-160 + i * 64 + (j % 2) * 32, 110 + j * 30), (-128 + i * 64 + (j % 2) * 32, 95 + j * 30), (-96 + i * 64 + (j % 2) * 32, 110 + j * 30), (-128 + i * 64 + (j % 2) * 32, 125 + j * 30)]), col(cr, INK), cr.fill()) for j in range(4) for i in range(-1, 6)]
        rr(cr, -150, 0, 130, 60, 6); ink(cr, BRICK, 6); toon(cr, -50, 150, .42, traje="vestido", ropa=GOLD, pelo=(96, 60, 36), expr="feliz"); toon(cr, 80, 150, .44, traje="vestido", ropa=(80, 108, 140), pelo=(60, 40, 30), boca="o"); cr.restore(); cr.new_path()
def tiziano(cr, x, y, s=1.0, t=0.0, look=(0, 0), triste=False):
    """El Tiziano del museo: un toro blanco en el mar, con cara."""
    with at(cr, x, y, s):
        cr.rectangle(-316, -256, 632, 512); ink(cr, GOLD, 12); cr.rectangle(-284, -224, 568, 448); ink(cr, dark(GOLD, .75), 7); cr.save(); cr.rectangle(-266, -206, 532, 412); ink(cr, (190, 156, 120), 8, True); cr.clip(); cr.rectangle(-300, 40, 600, 300); ink(cr, (70, 112, 118), 7); poly(cr, [(-270, 40), (-180, -50), (-90, 40)]); ink(cr, (108, 116, 132), 6)
        rr(cr, -110, -20, 270, 130, 60); ink(cr, WHITE, 9); cr.move_to(20, -30); cr.curve_to(60, -170, 180, -170, 200, -60); cr.curve_to(150, -110, 110, -70, 90, -10); cr.close_path(); ink(cr, RED, 7); ell(cr, -130, -36, 66, 70); ink(cr, WHITE, 9); [(poly(cr, [(-130 + q * 40, -84), (-130 + q * 84, -140), (-130 + q * 14, -100)]), ink(cr, BONE, 6)) for q in (-1, 1)]; [(ell(cr, -130 + q * 26, -52, 18, 22), ink(cr, WHITE, 6), ell(cr, -130 + q * 26 + 8 * look[0], -50 + 8 * look[1], 7, 9), col(cr, INK), cr.fill()) for q in (-1, 1)]; ell(cr, -130, 2, 46, 26); ink(cr, (220, 164, 150), 7)
        (cr.arc(-130, 14, 16, 3.5, 5.9) if triste else cr.arc(-130, -8, 18, .3, 2.84)); col(cr, INK); cr.set_line_width(7); cr.stroke(); [(cr.arc(-240 + 110 * i, 120 + 10 * math.sin(t * 4 + i), 44, 3.4, 6.0), col(cr, light((70, 112, 118), .4)), cr.set_line_width(8), cr.stroke()) for i in range(6)]; cr.restore(); cr.new_path()
def gal(cr, c=HOL, y=1190): room(cr, c, WOOD, y)
def g_museo(cr, t, d): gal(cr); x = -60 * t; marina(cr, 250 + x, 560, 1.05, 0, t); tiziano(cr, 760 + x, 540, .82, t); concierto(cr, 1240 + x, 560, 1.05); [(ell(cr, q, 1130, 26, 26), ink(cr, GOLD, 7), line(cr, [(q, 1150), (q, 1290)], 14, GOLD)) for q in (120, 540, 960)]; [(cr.move_to(q, 1140), cr.curve_to(q + 100, 1240, q + 320, 1240, q + 420, 1140), col(cr, RED), cr.set_line_width(20), cr.stroke()) for q in (-300, 120, 540, 960)]
def mostrador(cr, x=700, y=980, w=620): rr(cr, x - w / 2, y, w, 340, 12); ink(cr, WOOD, 12); rr(cr, x - w / 2 + 36, y + 60, w - 72, 230, 8); ink(cr, dark(WOOD, .85), 7); rr(cr, x - w / 2 - 26, y - 34, w + 52, 50, 10); ink(cr, light(WOOD, .15), 10)
def garita(cr): room(cr, VERDE, (96, 82, 70), 1190); [(rr(cr, 90 + i * 220, 330, 190, 150, 12), ink(cr, (54, 58, 66), 9), rr(cr, 108 + i * 220, 348, 154, 114, 6), ink(cr, (120, 148, 142), 5)) for i in range(4)]
def g_norma(cr, t, d):
    bg(cr, (124, 108, 80)); papel(cr, 540, 760, 780, 900, -.03); text(cr, "NORMAS", 520, 410, 140, "Anton", RED, rot=-.03)
    [(rr(cr, 220, 545 + i * 200, 84, 84, 10), ink(cr, WHITE, 8), text(cr, n, 350, 590 + i * 200, 92, "Anton", INK, align=0, maxw=520)) for i, n in enumerate(("PEDIR NOMBRE", "LLAMAR ANTES", "LUEGO, ABRIR"))]; (ell(cr, 540, 790, 372, 92 * ease((t - .4) / .2)), col(cr, RED), cr.set_line_width(13), cr.stroke()) if t > .4 else None
def g_abre(cr, t, d): k = ease(t / .25); portal(cr, k); vig(cr, 540, 1240, 1.1, V1, t, expr="feliz", look=(0, 0), hl=(-150, -340 + 20 * math.sin(t * 12)), hr=(120, -170)); bubble(cr, "¡PASEN,\nAGENTES!", 760, 470, 100, t - .25, (-110, 210))
def g_cara(cr, t, d): rays(cr, (84, 52, 58), (98, 62, 68), t); falso(cr, 500, 1430, 1.85, F1, t, .1, expr="enfado", boca="habla", look=(.5, 0), hl=(-120, -170), hr=(196, -320)); ell(cr, 860, 838, 60, 52); ink(cr, SKIN, 10); rr(cr, 890, 808, 130, 44, 22); ink(cr, SKIN, 9); boom(cr, "¡TÚ!", 850, 420, 180, t - .15, RED, GOLD)
def g_sale(cr, t, d): garita(cr); x = lerp(640, 330, ease(t / 1.0)); falso(cr, 130, 1290, 1.05, F1, t, 0, expr="malo", look=(1, 0), hl=(-90, -160), hr=(150, -330)); mostrador(cr, 790, 960, 540); vig(cr, x, 1290, 1.08, V1, t, walk=t * 9 if t < 1 else None, expr="susto", sudor=True, look=(-1, 0), hl=(-170, -440), hr=(170, -440)); flecha(cr, (820, 860), (520, 760), ease((t - .1) / .4), RED, 28, .3)
def g_mostrador(cr, t, d): garita(cr); mostrador(cr, 540, 860, 860); rr(cr, 420, 1130, 240, 120, 12); ink(cr, INK, 8); [line(cr, [(540 + 190 * math.cos(a), 1180 + 170 * math.sin(a)), (540 + 270 * math.cos(a), 1180 + 240 * math.sin(a))], 11, GOLD) for a in (-2.6, -2.1, -1.57, -1.04, -.5)]; text(cr, "?", 540, 680, 260, "Bangers", GOLD, 14, rot=.1 * math.sin(t * 8)); boton(cr, 540, 1190, .24, 0, t)
def g_boton(cr, t, d): rays(cr, (120, 40, 44), (140, 50, 52), t); speed(cr, t, a=.3); boton(cr, 540, 780, 1.7, 0, t); plate(cr, "ALARMA", 540, 330, 150, t - .1, GOLD); stamp(cr, "SIN PULSAR", 540, 1110, 150, t - .55)
def g_esposan(cr, t, d):
    garita(cr); [vig(cr, x, 1290, 1.12, V, t + i, expr="susto", sudor=True, look=((.6, -.6)[i], 0), hl=(-52, -190), hr=(52, -190)) for i, (V, x) in enumerate(((V1, 330), (V2, 750)))]; [esposas(cr, x, 1290 - 190 * 1.12, .95) for x in (330, 750)]; boom(cr, "¡CLIC, CLIC!", 540, 380, 140, t - .15, BONE, GOLD)
def g_atraco(cr, t, d):
    rays(cr, SEDA, light(SEDA, .1), t); f = clamp((t - .35) / .4); toon(cr, 540, 1330, 1.5, t=t, expr="malo", boca="sonrisa", look=(.2, 0), hl=(-100, -170), hr=(170, -460), **F1); bigotazo(cr, lerp(540, 800, f), lerp(1330, 1310, f), 1.5, F1["pelo"], f); bubble(cr, "¡ESTO ES\nUN ATRACO!", 540, 390, 120, t - .1, (0, 180))
def g_correr(cr, t, d): bg(cr, NOCHE); estrellas(cr); cr.rectangle(-W, 1200, 3 * W, H); ink(cr, (74, 74, 86), 9); [ladron(cr, 160 + i * 330 + t * 170, 1290, .95, t=t + i, walk=t * 15 + i, expr="susto", look=(1, 0), hl=(-140, -330), hr=(150, -350)) for i in range(2)]; [line(cr, [(20 + 40 * i - t * 50, 700 + 130 * i), (190 + 40 * i - t * 50, 700 + 130 * i)], 10, WHITE) for i in range(4)]; boom(cr, "¡CORRE!", 540, 400, 170, t - .05)
def g_quedan(cr, t, d):
    gal(cr, SEDA); reloj(cr, 540, 500, 210, 1.4 + 1.35 * ease(t / (d * .8))); n = int(81 * ease(t / (d * .8))); falso(cr, 200, 1290, 1.05, F1, t, 0, expr="feliz", boca="silbido", look=(.4, -.6), hl=(-90, -160), hr=(90, -160)); falso(cr, 890, 1290, 1.05, F2, t, .5, expr="feliz", look=(-.5, -.5), hl=(-90, -160), hr=(120, -420)); plate(cr, f"{n} MIN", 540, 1130, 150, 1, GOLD)
def carga(cr, t, f, c, nom):
    gal(cr, c); ganchos(cr, 800, 540, 280, 340); x = 420 + 90 * t; falso(cr, x, 1290, 1.15, F1, t, 0, walk=t * 9, expr="malo", look=(1, -.2), hl=(-150, -330), hr=(170, -330)); f(x + 10, 1290 - 210); plate(cr, nom, 540, 300, 130, t - .08, GOLD)
def g_remb(cr, t, d): carga(cr, t, lambda x, y: marina(cr, x, y, .74, .05 * math.sin(t * 12), t), HOL, "REMBRANDT")
def g_verm(cr, t, d): carga(cr, t, lambda x, y: concierto(cr, x, y, .74, .05 * math.sin(t * 12)), SEDA, "VERMEER")
def g_trece(cr, t, d):
    rays(cr, VERDE, light(VERDE, .12), t)
    for i in range(13):
        k = clamp((t - i * .06) / .18); x, y = (180 + (i % 5) * 180, 640 + (i // 5) * 240); x += 90 if i // 5 == 2 else 0
        if k > 0: (marina(cr, x, y, .42 * back(k), .1 * (-1) ** i, t) if i % 3 == 0 else concierto(cr, x, y, .42 * back(k), .08 * (-1) ** i) if i % 3 == 1 else frame(cr, x, y, 130, 160, (GOLD, WOOD)[i % 2], (SAND, TEAL, BRICK)[i // 5], 16))
    plate(cr, "13 PIEZAS", 540, 340, 170, t - .5, RED, WHITE)
def g_raro(cr, t, d): bg(cr, (36, 34, 46)); poly(cr, [(540, -60), (120, 1290), (960, 1290)]); col(cr, (240, 214, 130), .55); cr.fill(); falso(cr, 340, 1290, 1.2, F1, t, 0, expr="normal", look=(1, -.4), hl=(-90, -160), hr=(110, -330)); falso(cr, 760, 1290, 1.2, F2, t, .4, expr="susto", look=(-1, -.4), hl=(-110, -330), hr=(90, -160)); [text(cr, "?", 250 + 300 * i, 520 - 60 * (i % 2), 220, "Bangers", GOLD, 12, rot=.2 * math.sin(t * 6 + i)) for i in range(3)]
def g_tiziano(cr, t, d): gal(cr, SEDA); spot(cr, 540, 640, 520, 460, .45); tiziano(cr, 540, 660, 1.35, t, (math.sin(t * 4), 0), t > .5); bubble(cr, "¿Y YO?", 700, 300, 120, t - .5, (-300, 160)); stamp(cr, "SE QUEDA", 540, 1130, 150, t - .8)
def g_que(cr, t, d): gal(cr); falso(cr, 540, 1290, 1.35, F1, t, 0, expr="feliz", look=(0, -.9), hl=(-150, -470), hr=(150, -470)); cr.move_to(330, 640); cr.curve_to(380, 330, 700, 330, 750, 640); cr.close_path(); ink(cr, (92, 60, 96), 11); text(cr, "?", 540, 530, 170, "Bangers", WHITE, 10)
def g_aguila(cr, t, d): rays(cr, NAVY, light(NAVY, .13), t); aguila(cr, 540, 1130, 1.7, .03 * math.sin(t * 6), t); [line(cr, [(x - 30, y), (x + 30, y)], 9, WHITE) or line(cr, [(x, y - 30), (x, y + 30)], 9, WHITE) for x, y in ((200, 520), (900, 640), (820, 1050)) if (t * 5 + x) % 2 < 1.2]; plate(cr, "¿ESTO?", 540, 330, 150, t - .3, GOLD)
def g_napo(cr, t, d):
    bg(cr, (156, 172, 166)); cr.rectangle(-W, 1190, 3 * W, H); ink(cr, OLIVE, 9); w = math.sin(t * 6); line(cr, [(770, 1290), (770, 470)], 34); line(cr, [(770, 1290), (770, 470)], 19, WOOD); aguila(cr, 770, 480, .62); cr.move_to(782, 520); cr.curve_to(870, 480 + 30 * w, 930, 580 - 30 * w, 1080, 520); cr.line_to(1080, 860); cr.curve_to(930, 920 - 30 * w, 870, 820 + 30 * w, 782, 860); cr.close_path(); ink(cr, WHITE, 9); [(cr.rectangle(q, 536, 92, 310), col(cr, c), cr.fill()) for q, c in ((796, NAVY), (984, RED))]
    toon(cr, 370, 1290, 1.25, t=t, expr="enfado", look=(1, -.4), hl=(-90, -160), hr=(20, -190), ropa=(44, 58, 98), pelo=(40, 30, 28), corbata=WHITE)
    with at(cr, 370, 1290 - 412 * 1.25, 1.25): cr.move_to(-210, -50); cr.curve_to(-150, -110, -110, -210, 0, -210); cr.curve_to(110, -210, 150, -110, 210, -50); cr.curve_to(100, -84, -100, -84, -210, -50); cr.close_path(); ink(cr, INK, 9); ell(cr, 0, -136, 26, 26); ink(cr, RED, 6)
    boom(cr, "¡MI ÁGUILA!", 350, 400, 92, t - .1, BONE, RED)
def g_quinientos(cr, t, d): rays(cr, OLIVE, light(OLIVE, .12), t); monton(cr, 540, 1290, 1060, 560, 120, 4, ease(t / .6), s=1.05); plate(cr, "500 MILLONES $", 540, 360, 145, t - .15, GOLD)
def g_minuto(cr, t, d): bg(cr, (60, 84, 84)); reloj(cr, 540, 700, 330, t * .9); [billete(cr, (i * 173 + 60) % 1080, (i * 211 + t * 900) % 1500 - 100, 1.0, t * 2 + i) for i in range(14)]; plate(cr, "6 MILLONES $\nPOR MINUTO", 540, 1070, 120, t - .1, GOLD)
def sotano(cr): room(cr, SOTANO, (76, 74, 76), 1190, False); [line(cr, [(-20, q), (1100, q)], 5, dark(SOTANO, .82)) for q in range(330, 1190, 120)]; cr.rectangle(-W, 210, 3 * W, 40); ink(cr, BRICK, 8); cr.rectangle(-W, 266, 3 * W, 26); ink(cr, OLIVE, 7)
def atado(cr, x, y, s, V, t):
    vig(cr, x, y, s, V, t, expr="normal", boca="triste", hl=(-46, -180), hr=(46, -180)); esposas(cr, x, y - 180 * s, .85)
    with at(cr, x, y - 412 * s - 4 * math.sin(t * 5 + x) * s, s): rr(cr, -130, -54, 260, 74, 10); ink(cr, (176, 180, 184), 8); [line(cr, [(q, -46), (q + 14, 12)], 4, (130, 134, 140)) for q in (-80, 0, 70)]
def g_irse(cr, t, d): sotano(cr); atado(cr, 270, 1290, 1.08, V1, t); atado(cr, 560, 1290, 1.08, V2, t + 1); falso(cr, 900, 1290, 1.08, F1, t, 0, expr="feliz", look=(-1, .1), hl=(-160, -330), hr=(90, -160)); bubble(cr, "UNA COSITA…", 740, 470, 100, t - .15, (100, 210))
def g_comodos(cr, t, d): sotano(cr); atado(cr, 280, 1290, 1.2, V1, t); falso(cr, 790, 1290, 1.2, F2, t, .5, expr="feliz", boca="habla", look=(-1, .2), hl=(-190, -270), hr=(110, -170)); rr(cr, 450, 890, 230, 150, 50); ink(cr, (206, 160, 160), 10); [line(cr, [(480, 930 + 35 * i), (650, 930 + 35 * i)], 5, (180, 130, 132)) for i in range(3)]; bubble(cr, "¿ESTÁN\nCÓMODOS?", 560, 440, 120, t - .1, (150, 230))
def g_manana(cr, t, d):
    bg(cr, (214, 178, 128)); ell(cr, 540, 760 - 60 * ease(t), 230, 230); ink(cr, GOLD, 11); cr.rectangle(-W, 900, 3 * W, H); ink(cr, (120, 112, 104), 9); auto(cr, lerp(-300, 330, ease(t / .6)), 1280, 1.35, (52, 72, 116), t * (t < .6)); f = t % .4 < .2; ell(cr, lerp(-300, 330, ease(t / .6)), 965, 34, 26); ink(cr, RED if f else (70, 110, 180), 7); toon(cr, 840, 1290, 1.15, t=t, expr="susto", look=(-.6, -.2), hl=(-160, -430), hr=(100, -170), traje="policia", sombrero="plato", pelo=(150, 100, 60))
def g_ocho(cr, t, d): rays(cr, (206, 168, 116), (216, 182, 134), t); reloj(cr, 540, 690, 320, 8.25); plate(cr, "8:15", 540, 1110, 170, t - .05, RED, WHITE)
def g_fbi(cr, t, d): room(cr, (86, 92, 104), (70, 66, 64), 1190, False); [(cr.rectangle(70 + i * 330, 330, 280, 380), ink(cr, (150, 156, 150), 9), [line(cr, [(76 + i * 330, 366 + 40 * j), (344 + i * 330, 366 + 40 * j)], 5, (112, 118, 114)) for j in range(9)]) for i in range(3)]; toon(cr, 540, 1290, 1.3, t=t, expr="malo", boca="habla", look=(.2, 0), hl=(-150, -300), hr=(160, -440), ropa=(52, 56, 70), pelo=(44, 36, 34), corbata=RED); [(rr(cr, 540 + q * 57 - 48, 1290 - 412 * 1.3 - 52, 96, 58, 12), ink(cr, INK, 5)) for q in (-1, 1)]; plate(cr, "FBI", 540, 300, 170, t - .1, NAVY, WHITE)
def g_tachado(cr, t, d):
    rays(cr, (70, 66, 80), (80, 76, 92), t); papel(cr, 540, 760, 800, 900, .03); text(cr, "¿QUIÉNES?", 540, 420, 130, "Anton", INK, rot=.03)
    for i in range(2): y = 640 + 270 * i; ell(cr, 290, y, 74, 74); ink(cr, GREY, 8); text(cr, "?", 290, y, 110, "Bangers", WHITE, 6); k = ease((t - .15 - .2 * i) / .2); rr(cr, 400, y - 44, max(1, 430 * k), 88, 6); col(cr, INK); cr.fill()
    stamp(cr, "SECRETO", 580, 1130, 160, t - .6)
def g_recomp(cr, t, d): ladrillos(cr, MURO, -60, 1960); y = 760; papel(cr, 540, y, 760, 900, -.03, 0, (232, 208, 156)); text(cr, "RECOMPENSA", 530, 420, 130, "Anton", RED, rot=-.03, maxw=660); marina(cr, 540, 720, .82, -.03, t); text(cr, "10.000.000 $", 550, 1060, 130, "Anton", INK, rot=-.03, maxw=660); [(ell(cr, a, b, 16, 16), ink(cr, GOLD, 5)) for a, b in ((190, 360), (870, 335))]
def g_marcos(cr, t, d):
    gal(cr, SEDA); vac = lambda x, y, w, h: (cr.rectangle(x - w / 2 - 30, y - h / 2 - 30, w + 60, h + 60), ink(cr, GOLD, 10), cr.rectangle(x - w / 2, y - h / 2, w, h), ink(cr, dark(SEDA, .82), 8)); vac(260, 560, 270, 360); vac(800, 560, 330, 400)
    for x, V in ((300, dict(ropa=OLIVE, pelo=(80, 50, 34))), (560, dict(traje="vestido", ropa=TEAL, pelo=(150, 90, 50))), (820, dict(ropa=BRICK, sombrero="gorra", sc=NAVY))): toon(cr, x, 1290, .95, t=t + x, expr="triste", look=((540 - x) / 400, -1), hl=(-80, -150), hr=(80, -150), **V)
    plate(cr, "VACÍOS", 540, 290, 140, t - 1.0, RED, WHITE)
def g_diam(cr, t, d): bg(cr, (40, 44, 62)); speed(cr, t, a=.25); R = np.random.default_rng(3); [joya(cr, 540 + R.uniform(-1, 1) * 470 * (1 - i / 75), 1270 - i * 7.5, 1.05, R.uniform(-.9, .9), ((140, 200, 210), (190, 222, 226), (120, 176, 196))[i % 3]) for i in range(int(60 * ease(t / .6)))]; joya(cr, 540, 620 + 14 * math.sin(t * 5), 2.6, .06 * math.sin(t * 6)); plate(cr, "100 MILLONES", 540, 330, 150, t - .3, GOLD)
def g_sus(cr, t, d): rays(cr, GOLD, light(GOLD, .22), t); ladron(cr, 540, 1330, 1.45, t=t, look=(0, 0), hl=(-130, -190), hr=(180, -440)); bubble(cr, "¡CHSSS!", 760, 420, 120, t - .15, (-90, 200))
def g_bucle(cr, t, d): puerta0(cr, t); boom(cr, "¡RIIING!", 640, 380, 150, t - .5, GOLD, RED)

PLANOS = {
    "timbre0": [(None, g_hook, "ding ding@.4"), ("venimos", g_mirilla, "flash pop@.1"), ("Es", g_hora, "tictac pop@.15")],
    "boston": [(None, g_mapa, "whoosh pop@.4 sello@.9"), ("museo", g_museo, "whoosh")],
    "abre": [(None, g_norma, "papel sello@.4"), ("vigilante", g_abre, "clac pop@.25")],
    "cara": [(None, g_cara, "boom"), ("chico", g_sale, "whoosh")],
    "boton": [(None, g_mostrador, "riser"), ("único", g_boton, "boom sello@.55")],
    "atraco": [(None, g_esposan, "clac clac@.25"), ("Caballeros", g_atraco, "boom boing@.35")],
    "reloj": [(None, g_correr, "whoosh"), ("quedan", g_quedan, "tictac tictac@1")],
    "obras": [(None, g_remb, "whoosh"), ("Vermeer", g_verm, "whoosh"), ("Trece", g_trece, "pop pop@.2 pop@.4 ding@.5")],
    "tiziano": [(None, g_raro, "boing"), ("Dejan", g_tiziano, "nota sello@.8")],
    "aguila": [(None, g_que, "riser"), ("adorno", g_aguila, "ding"), ("Napoleón", g_napo, "boom")],
    "cuentas": [(None, g_quinientos, "papel papel@.3"), ("Seis", g_minuto, "tictac pop@.1")],
    "comodos": [(None, g_irse, "whoosh pop@.15"), ("preguntan", g_comodos, "pop boing@.1")],
    "manana": [(None, g_manana, "whoosh"), ("ocho", g_ocho, "ding")],
    "fbi": [(None, g_fbi, "whoosh pop@.1"), ("nunca", g_tachado, "papel sello@.6")],
    "marcos": [(None, g_recomp, "papel ding@.3"), ("marcos", g_marcos, "whoosh nota@1")],
    "sigue": [(None, g_sus, "whoosh pop@.15"), ("cien", g_diam, "ding pop@.3")],
    "bucle": [(None, g_bucle, "whoosh ding@.5")],
}
