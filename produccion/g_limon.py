"""GOLPE MAESTRO · Short G9: ¿Por qué estos ladrones se echaron zumo de limón en la cara? (Pittsburgh, 6 de enero de 1995).
Estética clásica (GOLPE.md). Hilo visual: en su cabeza el ladrón es medio transparente; en la imagen verde de las cámaras se le ve perfectamente."""
from golpe import *
from gl_bancorio import POLI, banco, bolson
NAME = "G9_limon"; GIRO = "giro"
CLAVE = {k: "a" for k in "LADRON TRUCO ZUMO LIMON PITTSBURGH BANCO TINTA INVISIBLE FOTO PRUEBA CINCO DOSCIENTOS DOLARES CIENTO CUATRO DIAS FUNCIONABA NOTICIAS PSICOLOGO PSICOLOGIA LIBROS EXAMENES MEJORES SUSCRIBETE CENTAVOS".split()} | {k: "r" for k in "CAMARAS DESCUBIERTA NO FALLO MAL QUEMA GRABADA MIENTE DETENIDO HORA VEINTICUATRO MEDIO CONDENA TORPE PEORES BASURA SEGURISIMO".split()}
PARED = (112, 138, 134); SUELO = (122, 92, 70); CIELO = (158, 178, 172); ASF = (96, 98, 104); BANO = (150, 178, 172)
CACO = dict(traje="liso", ropa=(150, 74, 58), pelo=(52, 36, 28), bigote="fino"); SOCIO = dict(traje="liso", ropa=(72, 92, 112), pelo=(30, 26, 26), sombrero="gorra", sc=(84, 88, 70))
CAJERA = dict(traje="vestido", ropa=(96, 104, 142), pelo=(150, 96, 56)); PSICO = dict(ropa=(110, 96, 74), pelo=(150, 146, 140), corbata=TEAL); INSP = dict(ropa=(92, 84, 70), pelo=(70, 50, 36), corbata=NAVY, bigote="morsa")
AR = dict(hl=(-150, -330), hr=(150, -330)); AB = dict(hl=(-110, -165), hr=(110, -165))
def caco(cr, x, y, s=1.0, t=0.0, a=1.0, seco=False, **k):
    """El del limón. a < 1 = como él cree que se le ve."""
    d = {**CACO, "expr": "feliz", "look": (0, 0), **AB, **k}
    if a < 1: cr.push_group()
    toon(cr, x, y, s, t=t, **d)
    if not seco: mojado(cr, x, y, s, t, d["look"], d.get("walk"), d.get("tilt", 0.0))
    if a < 1: cr.pop_group_to_source(); cr.paint_with_alpha(a)
def sucursal(cr, t, cajera=True, x=230):
    """Interior del banco: mostrador con ventanilla y cajera."""
    room(cr, PARED, SUELO, 1130, False); cr.rectangle(x - 200, 520, 400, 390); ink(cr, (92, 112, 118), 10)
    if cajera: cr.save(); cr.rectangle(x - 200, 520, 400, 390); cr.clip(); toon(cr, x, 1090, .8, t=t, expr="susto", look=(1, .2), hl=(-150, -330), hr=(150, -330), **CAJERA); cr.restore(); cr.new_path()
    [line(cr, [(x + q, 520), (x + q, 905)], 9, GREY) for q in (-200, 0, 200) if q]; rr(cr, x - 120, 446, 240, 84, 10); ink(cr, RED, 9); text(cr, "CAJA", x, 488, 60, "Anton", WHITE); cr.rectangle(-W, 900, W + x + 250, 250); ink(cr, WOOD, 10); cr.rectangle(-W, 880, W + x + 270, 40); ink(cr, light(WOOD, .2), 9)
def acera(cr, c=CIELO): bg(cr, c); nubes(cr, 0, 300); cr.rectangle(-W, 1130, 3 * W, H); ink(cr, ASF, 9); cr.rectangle(-W, 1130, 3 * W, 40); ink(cr, GREY, 7)
def cinta(cr, s, x, y, size=80, t=9.0, c=GOLD, tc=INK): plate(cr, s, x, y, size, t, c, tc)
# ---------- planos ----------
def n_hook(cr, t, d):
    sucursal(cr, t, x=170); camara(cr, 900, 440, .95, -.5, t); poly(cr, [(745, 530), (200, 1330), (850, 1330)]); col(cr, (250, 236, 170), .2); cr.fill()
    caco(cr, 510, 1320, 1.25, t, look=(.7, -.8), hl=(-150, -210), hr=(185, -590)); medio_limon(cr, 610, 545, 1.05, -.2 + .05 * math.sin(t * 14)); [gota(cr, 560 + 36 * i, 580 + (t * 260 + 40 * i) % 70, 12) for i in range(3)]
def n_truco(cr, t, d):
    rays(cr, AMARILLO, light(AMARILLO, .2), t); caco(cr, 540, 1760, 2.25, t, look=(.2 * math.sin(t * 4), -.7), hl=(-150, -160), hr=(150, -160)); k = 1 - .15 * abs(math.sin(t * 9)); limon(cr, 540, 400, 1.15 * k, .1 * math.sin(t * 9)); [gota(cr, 420 + 60 * i, 500 + (t * 340 + 47 * i) % 90, 17) for i in range(5)]; boom(cr, "¡CHOF!", 880, 440, 72, t - .75)
def n_mapa(cr, t, d): k = ease(t / 1.1); v = (lerp(-96, -80, k), lerp(39, 40.6, k), lerp(11, 42, k)); mapa(cr, v, ("United States of America",), c=(150, 96, 84)); x, y = proj(-79.99, 40.44, v); pin(cr, x, y, t - .3, 1.4, NAVY); plate(cr, "PITTSBURGH", 540, 1010, 150, t - .1); plate(cr, "1995", 760, 350, 170, t - 1.1, GOLD, INK, .05)
def n_dos(cr, t, d):
    room(cr, PARED, SUELO, 1130, False); cr.rectangle(-W, 880, 3 * W, 270); ink(cr, WOOD, 10); toon(cr, 300, 1300, 1.2, t=t, expr="malo", look=(.3, -.5), **AB, **SOCIO); caco(cr, 770, 1300, 1.2, t, look=(-.2, -.5), hl=(-110, -165), hr=(150, -390 + 14 * math.sin(t * 10))); vigilancia(cr, t, "CÁM 02", "6 ENE 1995"); cinta(cr, "¿Y LA MÁSCARA?", 540, 500, 100, t - 1.0)
def n_porque(cr, t, d): rays(cr, TEAL, light(TEAL, .13), t); limon(cr, 540, 780, 2.0 * back(t / .25), .08 * math.sin(t * 5)); [text(cr, "?", x, y, 210, "Bangers", GOLD, 14, rot=.2 * math.sin(t * 6 + x), scale=back((t - q) / .2) if t > q else .001) for x, y, q in ((190, 460, .15), (880, 480, .3), (850, 1110, .45))]
def n_tinta(cr, t, d):
    bg(cr, (124, 100, 74)); dots(cr, INK, .2, 300, 1500); papel(cr, 540, 700, 800, 760, -.03); W_ = ("ESTO", "ES UN", "ATRACO"); u = t / max(d, .1)
    for i, w in enumerate(W_): text(cr, w, 540, 480 + 205 * i, 185, "Bangers", (168, 140, 40), rot=-.03, a=ramp(u, .02 + .1 * i, .12 + .1 * i) * (1 - ramp(u, .55 + .08 * i, .72 + .08 * i)))
    p = clamp(u / .4); hx, hy = lerp(330, 800, (p * 3) % 1 if p < 1 else 1), 540 + 205 * min(2, int(p * 3)); limb(cr, (1200, 1560), (1060, 1300), (hx + 120, hy + 130), 90, CACO["ropa"]); ell(cr, hx + 110, hy + 120, 56, 50); ink(cr, SKIN, 10); line(cr, [(hx, hy), (hx + 150, hy + 150)], 26); line(cr, [(hx + 14, hy + 14), (hx + 150, hy + 150)], 14, GOLD); medio_limon(cr, 190, 1180, 1.0, 3.14)
def n_logica(cr, t, d):
    rays(cr, (96, 88, 118), (108, 100, 130), t); k = ramp(t, .9, 1.6); caco(cr, 540, 1330, 1.45, t, lerp(1, .28, k), look=(.1, -.6), hl=(-150, -200), hr=(150, -200)); papel(cr, 190, 480, 250, 230, -.08); text(cr, "ABC", 190, 480, 110, "Bangers", (168, 140, 40), rot=-.08, a=1 - .85 * ramp(t, .2, .8)); text(cr, "=", 385, 480, 150, "Anton", GOLD, 12, scale=back((t - .7) / .2) if t > .7 else .001); boom(cr, "¡PLIN!", 840, 400, 100, t - 1.1)
def bano(cr):
    room(cr, BANO, (120, 128, 134), 1130, False, False); [line(cr, [(0, y), (1080, y)], 4, dark(BANO, .88)) for y in range(200, 1130, 116)]; [line(cr, [(x, -60), (x, 1130)], 4, dark(BANO, .88)) for x in range(60, 1080, 120)]
def n_empapa(cr, t, d):
    bano(cr); rr(cr, 700, 340, 300, 400, 30); ink(cr, (190, 212, 214), 14); rr(cr, 660, 960, 380, 110, 30); ink(cr, WHITE, 11); cr.rectangle(800, 1070, 100, 160); ink(cr, WHITE, 10); [limon(cr, 740 + 105 * i, 930 - 14 * (i % 2), .36, .3 * i) for i in range(3)]
    caco(cr, 390, 1320, 1.3, t, expr="dormido" if t > 1.3 else "feliz", boca="sonrisa", look=(0, -.6), hl=(-150, -200), hr=(185, -585))
    with at(cr, 560, 515, 1.0, -1.1 if t > .9 else -.35): rr(cr, -70, -100, 150, 200, 20); ink(cr, (200, 216, 210), 10); cr.rectangle(-62, -30 if t < .9 else 20, 134, 124 if t < .9 else 74); col(cr, AMARILLO); cr.fill(); cr.arc(88, 0, 50, -1.4, 1.4); col(cr, INK); cr.set_line_width(16); cr.stroke()
    if t > .9: cr.move_to(478, 470); cr.curve_to(420, 490, 345, 560, 330, 670); cr.line_to(450, 670); cr.curve_to(450, 610, 480, 560, 520, 550); cr.close_path(); ink(cr, light(AMARILLO, .25), 8); [gota(cr, 240 + 62 * i, 660 + (t * 420 + 90 * i) % 300, 15) for i in range(6) if i not in (2, 3)]; boom(cr, "¡GLU GLU!", 330, 330, 110, t - .95)
def n_foto(cr, t, d): bano(cr); caco(cr, 380, 1320, 1.3, t, look=(1, -.2), hl=(-130, -190), hr=(260, -330)); instantanea(cr, 790, 860, 1.25, .04, 1.3 * clamp(1 - abs(t - .18) / .2)); boom(cr, "¡CLIC!", 760, 440, 140, t - .1)
def vacia(cr): [line(cr, [(-180, y), (180, y)], 3, (124, 150, 150)) for y in range(-160, 180, 58)]; [line(cr, [(x, -175), (x, 175)], 3, (124, 150, 150)) for x in range(-150, 180, 60)]; rr(cr, 40, -140, 110, 150, 12); ink(cr, (190, 212, 214), 7)
def n_nosale(cr, t, d): rays(cr, GOLD, light(GOLD, .22), t); polaroid(cr, 540, 740, 1.65 * back(t / .22), -.05, vacia); text(cr, "¿?", 520, 700, 250, "Bangers", RED, 14, rot=.05 * math.sin(t * 8)); boom(cr, "¡VACÍA!", 780, 1130, 120, t - .35)
def carrete(cr, x, y, s=1.0, rot=0.0):
    with at(cr, x, y, s, rot): cr.rectangle(70, -88, 330, 176); ink(cr, (70, 52, 44), 9); [(cr.rectangle(90 + 52 * i, q, 26, 22), col(cr, BONE), cr.fill()) for i in range(6) for q in (-76, 54)]; [(cr.rectangle(100 + 100 * i, -40, 82, 80), ink(cr, (150, 110, 80), 5)) for i in range(3)]; rr(cr, -90, -110, 180, 220, 18); ink(cr, GOLD, 10); cr.rectangle(-90, -40, 180, 80); ink(cr, RED, 7); rr(cr, -30, -146, 60, 38, 8); ink(cr, INK, 5)
def n_carrete(cr, t, d): rays(cr, NAVY, light(NAVY, .13), t); toon(cr, 290, 1320, 1.25, t=t, boca="habla", look=(.8, -.2), hl=(-110, -165), hr=(190, -330), **INSP); carrete(cr, 650, 700, 1.0, .08 * math.sin(t * 5)); equis(cr, 760, 700, t - .9, 2.0)
def n_apunto(cr, t, d):
    bano(cr); caco(cr, 760, 1320, 1.2, t, look=(-.4, 0), expr="feliz", hl=(-190, -330), hr=(130, -170)); instantanea(cr, 480, 890, .8, -.25); rr(cr, 90, 480, 240, 300, 20); ink(cr, (190, 212, 214), 12); flecha(cr, (400, 820), (270, 690), ease((t - .1) / .25), RED, 30, 0); boom(cr, "¡UY!", 620, 410, 130, t - .3)
def n_entra(cr, t, d): acera(cr); banco(cr, 620, 1135, 1.1); w = t * 9; caco(cr, lerp(90, 330, clamp(t / d)), 1320, 1.15, t, walk=w, expr="dormido", boca="mueca", look=(.6, 0), hl=(-70, -240), hr=(230, -300 + 20 * math.sin(t * 6))); boom(cr, "¡PLOF!", 760, 420, 120, t - .55, BONE, NAVY)
def n_quema(cr, t, d):
    rays(cr, BRICK, light(BRICK, .1), t); j = 7 * math.sin(t * 60); caco(cr, 540 + j, 1760, 2.25, t, expr="susto", boca="mueca", look=(0, 0), hl=(-150, -160), hr=(150, -160))
    for q in (-1, 1): X = 540 + j + q * 99; [line(cr, [(X + 34 * math.cos(a), 795 + 40 * math.sin(a)), (X + 78 * math.cos(a), 795 + 88 * math.sin(a))], 7, RED) for a in np.arange(.3, 6.2, .9)]; [gota(cr, X + q * 40, 900 + (t * 420 + 80 * i) % 190, 17, (150, 200, 220)) for i in range(2)]
    boom(cr, "¡AAAY!", 540, 330, 165, t - .05)
def n_sale(cr, t, d): acera(cr); banco(cr, 420, 1135, 1.0); caco(cr, lerp(420, 640, clamp(t / d)), 1320, 1.2, t, walk=t * 15, tilt=.1, expr="malo", look=(1, 0), hl=(-170, -210), hr=(190, -230)); bolson(cr, lerp(420, 640, clamp(t / d)) + 230, 1160 + 10 * math.sin(t * 15), 1.05, .1); boom(cr, "¡ÑIIIC!", 780, 380, 110, t - .1) if t > .1 else None
def n_5200(cr, t, d): bg(cr, (72, 96, 84)); monton(cr, 540, 1190, 760, 340, 46, 4, ease(t / .35), s=1.2); plate(cr, "5.200 $", 540, 470, 230, t - .05, GOLD)
def n_grabada(cr, t, d): bg(cr, PARED); caco(cr, 540, 1760, 2.25, t, look=(0, -.4), hl=(-150, -160), hr=(150, -160)); vigilancia(cr, t, "CÁM 01", "14:47", .42); boom(cr, "¡SONRÍE!", 540, 455, 84, t - .3)
def n_leyenda(cr, t, d):
    bg(cr, (72, 52, 58)); dots(cr, INK, .3, 300, 1500); papel(cr, 540, 720, 860, 780, -.02); cr.save(); cr.translate(540, 720); cr.rotate(-.02); text(cr, "SE CUENTA QUE…", 0, -290, 86, "Anton", RED); text(cr, "CAYÓ ESA\nMISMA NOCHE", 0, -60, 170, "Anton", INK, maxw=760); [line(cr, [(-360, 190 + 56 * i), (360 - 160 * (i == 2), 190 + 56 * i)], 8, (170, 158, 138)) for i in range(3)]; cr.restore()
def n_falso(cr, t, d): n_leyenda(cr, 9, d); stamp(cr, "FALSO", 540, 740, 300, t - .05); 
def n_dias(cr, t, d):
    rays(cr, TEAL, light(TEAL, .12), t); n = int(104 * ease(t / 1.5)); m = ("ENERO", "FEBRERO", "MARZO", "ABRIL")[min(3, sum(n >= q for q in (26, 54, 85)))]; [papel(cr, 540 + 9 * i, 730 + 9 * i, 740, 800) for i in (2, 1)]; papel(cr, 540, 730, 740, 800); cr.rectangle(170, 330, 740, 190); ink(cr, RED, 10); text(cr, m, 540, 425, 130, "Anton", WHITE); text(cr, str(n), 540, 760, 390, "Anton", INK); text(cr, "DÍAS", 540, 1040, 130, "Anton", RED)
    for i in range(3): q = (t * 1.7 + i / 3) % 1; (papel(cr, 540 + 620 * q, 700 - 300 * q + 700 * q * q, 240, 260, 2.4 * q) if t < 1.5 else None)
def n_sofa(cr, t, d):
    room(cr, (132, 104, 88), WOOD, 1180); rr(cr, 120, 760, 840, 330, 60); ink(cr, OLIVE, 12); caco(cr, 540, 1290, 1.15, t, .55 + .25 * math.sin(t * 5), look=(0, -.3), hl=(-230, -330), hr=(230, -330), piernas=False); rr(cr, 90, 1010, 900, 210, 40); ink(cr, light(OLIVE, .12), 12); [(rr(cr, q, 890, 130, 330, 46), ink(cr, OLIVE, 12)) for q in (60, 890)]
    text(cr, "✓", 850, 520, 260, "DejaVu Sans", (110, 170, 100), 14, scale=back((t - .4) / .25) if t > .4 else .001); bubble(cr, "¡SOY\nINVISIBLE!", 330, 480, 100, t - .15, (100, 190))
def aparato(cr, t, dibuja):
    """Televisor de tubo con dibuja(cr) dentro de la pantalla (170,440)-(850,1010)."""
    room(cr, (88, 80, 104), (92, 70, 58), 1190); table(cr, 540, 1130, 860, 200); [line(cr, [(540, 380), (540 + q, 220)], 13, GREY) for q in (-150, 150)]; rr(cr, 90, 370, 900, 740, 50); ink(cr, (104, 72, 50), 14); cr.save(); rr(cr, 140, 420, 690, 640, 60); ink(cr, (60, 84, 96), 13, True); cr.clip(); dibuja(cr); cr.restore(); cr.new_path(); [(ell(cr, 908, y, 36, 36), ink(cr, GOLD, 8)) for y in (500, 610)]; [line(cr, [(872, 720 + 44 * i), (944, 720 + 44 * i)], 9) for i in range(6)]
def n_tele(cr, t, d):
    def f(c): rays(c, (60, 84, 96), (70, 96, 108), t, 485, 740); caco(c, 485, 1330, 1.3, .5, look=(0, -.2)); c.rectangle(140, 930, 690, 130); ink(c, RED, 9); text(c, "¿LO CONOCES?", 485, 994, 96, "Anton", WHITE); col(c, INK, .12); [c.rectangle(140, y, 690, 5) for y in range(420, 1060, 16)]; c.fill()
    aparato(cr, t, f); plate(cr, "19 ABRIL", 540, 300, 100, t - .4, GOLD)
def n_hora(cr, t, d): bg(cr, (44, 52, 74)); reloj(cr, 540, 740, 340, 11.35 + .8 * ease(t / max(d - .15, .3))); boom(cr, "¡RIIING!", 540, 255, 104, t - .1, BONE, RED)
def n_detenido(cr, t, d):
    rays(cr, RED, dark(RED, .86), t); [toon(cr, x, 1290, 1.1, x > 540, t=t + x, expr="enfado", look=(.9, 0), hl=(-110, -170), hr=(150, -290), **POLI) for x in (190, 890)]; caco(cr, 540, 1340, 1.25, t, seco=True, expr="susto", look=(0, 0), hl=(-52, -190), hr=(52, -190)); esposas(cr, 540, 1105, 1.3); boom(cr, "¡CLAC!", 540, 400, 150, t - .1)
def n_ensenan(cr, t, d):
    room(cr, (92, 98, 108), (80, 76, 74), 1190, False); line(cr, [(540, -60), (540, 260)], 12); poly(cr, [(440, 340), (500, 250), (580, 250), (640, 340)]); ink(cr, OLIVE, 9); poly(cr, [(440, 345), (640, 345), (900, 1100), (180, 1100)]); col(cr, (250, 236, 170), .22); cr.fill()
    toon(cr, 230, 1270, 1.1, t=t, expr="enfado", boca="habla", look=(1, .3), hl=(-60, -230), hr=(190, -300), **INSP); caco(cr, 860, 1270, 1.1, t, seco=True, expr="susto", look=(-1, .5), hl=(-90, -230), hr=(90, -230)); table(cr, 540, 1090, 960, 200)
    polaroid(cr, 545, 850, .8, .05, lambda c: (toon(c, 0, 330, .72, t=.5, expr="feliz", **CACO), c.rectangle(-180, -175, 360, 350), col(c, (34, 120, 74), .4), c.fill()))
def n_frase(cr, t, d): rays(cr, (120, 92, 120), (134, 106, 134), t); caco(cr, 540, 1590, 1.75, t, seco=True, expr="susto", boca="habla", look=(0, -.1), **AR); bubble(cr, "¡PERO SI ME PUSE\nEL ZUMO!", 540, 430, 128, t - .05, (40, 200))
def n_carcel(cr, t, d): room(cr, (104, 106, 112), (84, 82, 80), 1190, False); caco(cr, 540, 1310, 1.35, t, seco=True, traje="preso", expr="triste", **AR); rejas(cr, 0, 1080, -80, 1300, 6); plate(cr, "McARTHUR WHEELER", 540, 350, 104, t - .1); plate(cr, "24 AÑOS Y MEDIO", 540, 1120, 120, t - .5, RED, WHITE)
def moneda(cr, x, y, r, s="1¢"): ell(cr, x + 8, y + 12, r, r); col(cr, INK, .35); cr.fill(); ell(cr, x, y, r, r); ink(cr, (190, 118, 70), 10); ell(cr, x, y, r * .8, r * .8); ink(cr, None, 5); text(cr, s, x, y, r * .85, "Anton", dark((190, 118, 70), .5))
def n_058(cr, t, d):
    rays(cr, OLIVE, light(OLIVE, .11), t); R = np.random.default_rng(6); [moneda(cr, 540 + R.uniform(-380, 380), lerp(-200, 1010 + R.uniform(-60, 170), ease((t - .035 * i) / .3)), 62) for i in range(24) if t > .035 * i]; plate(cr, "0,58 $", 540, 560, 270, t - .2, GOLD); plate(cr, "POR DÍA", 540, 830, 130, t - .8, RED, WHITE)
def estante(cr, y=430):
    for j in range(2): [(cr.rectangle(-20 + 74 * i, y + 230 * j - (150 + 20 * ((i * 7 + j) % 3)), 62, 150 + 20 * ((i * 7 + j) % 3)), ink(cr, (BRICK, TEAL, OLIVE, NAVY, (150, 110, 60))[(i * 3 + j) % 5], 7)) for i in range(16)]; cr.rectangle(-W, y + 230 * j, 3 * W, 26); ink(cr, WOOD, 9)
def n_psico(cr, t, d): room(cr, (138, 124, 98), WOOD, 1190); estante(cr); toon(cr, 540, 1320, 1.35, t=t, look=(-.2, .7), expr="normal", hl=(-150, -190), hr=(150, -190), **PSICO); [(cr.new_path(), ell(cr, 540 + q * 59 - 3, 1320 - 1.35 * 428 + 4, 52, 52), col(cr, INK), cr.set_line_width(9), cr.stroke()) for q in (-1, 1)]; periodico(cr, 540, 1090, 1.0, .02, "LIMÓN") 
def n_espejo(cr, t, d):
    room(cr, (126, 108, 136), (96, 80, 92), 1190); rr(cr, 560, 330, 440, 820, 200); ink(cr, GOLD, 16); cr.save(); rr(cr, 590, 360, 380, 760, 180); ink(cr, (186, 208, 210), 9, True); cr.clip(); toon(cr, 780, 1230, 1.05, t=t, expr="feliz", look=(-.5, -.2), hl=(-140, -200), hr=(140, -200), ropa=RED, traje="liso"); cr.restore(); cr.new_path()
    poly(cr, [(690, 690), (672, 560), (730, 620), (780, 540), (830, 620), (888, 560), (870, 690)]); ink(cr, GOLD, 10); toon(cr, 270, 1320, 1.15, t=t, expr="feliz", look=(1, -.2), hl=(-120, -170), hr=(140, -190), ropa=(150, 128, 92), traje="liso", pant=(74, 90, 118)); ell(cr, 330, 1318, 60, 18); ink(cr, AMARILLO, 7); text(cr, "?", 260, 520, 230, "Bangers", GOLD, 14, rot=.12 * math.sin(t * 6))
def n_examen(cr, t, d): bg(cr, (72, 80, 96)); dots(cr, INK, .2, 300, 1500); papel(cr, 540, 720, 720, 860, .03, 0); text(cr, "EXAMEN", 540, 400, 110, "Anton", NAVY, rot=.03); [(line(cr, [(270, 530 + 96 * i), (330, 530 + 96 * i)], 12, RED if i != 2 else (90, 140, 84)), line(cr, [(370, 530 + 96 * i), (760 - 70 * (i % 2), 530 + 96 * i)], 9, (150, 140, 124))) for i in range(6)]; ell(cr, 800, 1010, 130, 120); col(cr, RED); cr.set_line_width(14); cr.stroke(); text(cr, "2", 800, 1010, 190, "Bangers", RED, scale=back((t - .3) / .2) if t > .3 else .001)
def n_barras(cr, t, d):
    rays(cr, NAVY, light(NAVY, .11), t); k = ease((t - .1) / .35); k2 = back((t - .8) / .35) if t > .8 else 0; line(cr, [(120, 1130), (960, 1130)], 16, BONE)
    for x, v, kk, c, s in ((320, 12, k, RED, "SU NOTA"), (760, 62, k2, GOLD, "SE PONÍAN")): h = 9.6 * v * kk; (cr.rectangle(x - 120, 1130 - h, 240, h), ink(cr, c, 12), text(cr, str(int(round(v * min(kk, 1)))), x, 1130 - h - 90, 150, "Anton", WHITE, 12)) if kk > .02 else None; text(cr, s, x, 1215, 62, "Anton", BONE, 7)
    line(cr, [(120, 1130 - 480), (960, 1130 - 480)], 8, BONE, [28, 22]); text(cr, "LA MEDIA", 300, 610, 64, "Anton", BONE, 8)
def n_nadie(cr, t, d): acera(cr); [toon(cr, x, 1200, .8, x > 540, t=t + x, expr="normal", look=(-.9, 0), **AB, ropa=c, traje="liso", pelo=p) for x, c, p in ((150, TEAL, (90, 60, 40)), (930, OLIVE, (30, 26, 26)))]; caco(cr, 540, 1330, 1.3, t, .3 + .1 * math.sin(t * 6), look=(.4 * math.sin(t * 3), -.2), hl=(-150, -330), hr=(150, -330)); cinta(cr, "¿INVISIBLE?", 540, 400, 130, t - .3)
def n_libro(cr, t, d):
    rays(cr, GOLD, light(GOLD, .2), t)
    with at(cr, 540, 740, 1.0 * back(t / .25), -.04):
        cr.rectangle(-300, -410, 640, 850); ink(cr, BONE, 11); [line(cr, [(318, -400 + 40 * i), (336, -400 + 40 * i)], 4) for i in range(21)]; rr(cr, -330, -430, 640, 850, 14); ink(cr, TEAL, 13); cr.rectangle(-330, -430, 60, 850); ink(cr, dark(TEAL, .75), 9); text(cr, "PSICOLOGÍA", 22, -320, 118, "Anton", BONE, maxw=510); cr.save(); ell(cr, 22, 40, 220, 235); ink(cr, light(GOLD, .3), 11, True); cr.clip(); caco(cr, 22, 480, 1.05, 0, look=(0, -.2)); cr.restore(); cr.new_path(); text(cr, "TEMA 1: EL LIMÓN", 22, 345, 66, "Anton", GOLD, maxw=510)
def n_sus(cr, t, d): rays(cr, TEAL, light(TEAL, .14), t); ladron(cr, 400, 1330, 1.35, t=t, look=(.4, 0), hl=(-130, -190), hr=(230, -330)); rr(cr, 620, 730, 400, 130, 24); ink(cr, RED, 11); text(cr, "SUSCRÍBETE", 820, 796, 80, "Anton", WHITE, maxw=350, scale=1 + .04 * math.sin(t * 9))
def n_basura(cr, t, d):
    bg(cr, (52, 66, 70)); [(cr.rectangle(x, -60, 70, 1200), ink(cr, (78, 58, 46), 9)) for x in (40, 250, 800, 990)]; cr.rectangle(-W, 1100, 3 * W, H); ink(cr, (78, 92, 66), 10); bolsa(cr, 540, 1200, 1.9, rot=.02 * math.sin(t * 9)); joya(cr, 800, 1130, .8, .2); lupa(cr, 560, 720, 1.0, .7, lambda c: text(c, "?", 0, 0, 220, "Bangers", RED, 10)); 
def n_seguro(cr, t, d): rays(cr, (120, 60, 58), (134, 72, 68), t); caco(cr, 540, 1330, 1.35, t, expr="malo", boca="sonrisa", look=(0, 0), hl=(-105, -190), hr=(105, -190)); plate(cr, "100 % SEGURO", 540, 420, 140, t - .1, GOLD)

PLANOS = {
    "camara0": [(None, n_hook, "boom"), ("truco", n_truco, "whoosh boing@.75")],
    "mapa": [(None, n_mapa, "whoosh pop@.3 sello@1.1"), ("Dos", n_dos, "clac sello@1.0")],
    "tinta": [(None, n_porque, "pop pop@.15 pop@.3"), ("tinta", n_tinta, "papel nota@1.1")],
    "logica": [(None, n_logica, "whoosh ding@1.1")],
    "prueba": [(None, n_empapa, "pop boing@.95"), ("foto", n_foto, "flash@.1"), ("no", n_nosale, "ding boom@.35")],
    "carrete": [(None, n_carrete, "whoosh sello@.9"), ("O", n_apunto, "boing@.3")],
    "escuece": [(None, n_entra, "whoosh boom@.55"), ("quema", n_quema, "boing")],
    "botin": [(None, n_sale, "whoosh"), ("cinco", n_5200, "papel ding@.1"), ("Y", n_grabada, "clac flash@.3")],
    "giro": [(None, n_leyenda, "papel riser"), ("No", n_falso, "sello boom@.05")],
    "dias": [(None, n_dias, "papel papel@.35 papel@.7 papel@1.05 sello@1.5"), ("Casi", n_sofa, "pop ding@.4")],
    "tele": [(None, n_tele, "clac pop@.4"), ("menos", n_hora, "tictac"), ("detenido", n_detenido, "boom clac@.1")],
    "frase": [(None, n_ensenan, "papel"), ("Pero", n_frase, "boing pop@.05")],
    "condena": [(None, n_carcel, "clac sello@.5"), ("Cincuenta", n_058, "ding toc@.2 sello@.8")],
    "estudio": [(None, n_psico, "papel"), ("sabe", n_espejo, "pop ding@.2")],
    "examen": [(None, n_examen, "papel sello@.3"), ("peores", n_barras, "whoosh boing@.8")],
    "ironia": [(None, n_nadie, "whoosh"), ("libros", n_libro, "papel ding@.2")],
    "sigue": [(None, n_sus, "pop ding@.2"), ("propia", n_basura, "nota pop@.2")],
    "bucle": [(None, n_seguro, "sello@.1"), ("acuérdate", n_hook, "boom")],
}
