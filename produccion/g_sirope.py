"""GOLPE MAESTRO · Short G11: ¿Por qué alguien llenó de agua los barriles de sirope? (Quebec, 2011-2012).
Estética clásica (GOLPE.md). Hilo visual: el barril se ve por dentro y cambia de relleno: sirope, agua, nada."""
from golpe import *
from gl_bancorio import POLI
NAME = "G11_sirope"; GIRO = "giro"
CLAVE = {k: "a" for k in "BARRILES DOLARES SIROPE ARCE TORTITAS CANADA RESERVA GIGANTE TRECE VECES PETROLEO GRATIS NUEVE OCHOCIENTOS TRES PISCINAS INSPECTOR PIANO DESAYUNO MILLON SUSCRIBETE CORONA PREMIA".split()} | {k: "r" for k in "LLENANDO AGUA SIN CAMARAS VACIA VACIAN VACIO VACIOS INVIERNO CONGELA CAE OXIDADOS OXIDA OXIDAN TAMBALEAN NO MULTA CARCEL OCHO SEIS ROBA BANDA".split()}
JEFE = dict(traje="liso", ropa=(158, 66, 54), pelo=(74, 48, 34), barba=True, sombrero="gorra", sc=(92, 96, 72), pant=(66, 74, 92)); SOCIO = dict(traje="liso", ropa=(84, 122, 118), pelo=(40, 30, 28), sombrero="boina", sc=(70, 58, 74), bigote="fino")
INSP = dict(ropa=(128, 116, 82), pelo=(110, 92, 74), sombrero="casco", sc=GOLD, corbata=NAVY); REY = dict(traje="liso", ropa=(132, 52, 74), pelo=(44, 30, 26), bigote="puntas", pant=(60, 44, 60))
AB = dict(hl=(-110, -165), hr=(110, -165)); AR = dict(hl=(-150, -330), hr=(150, -330)); AMB = (204, 158, 92)
def arroyo_(cr, t, helado=False):
    """Orilla con arroyo en primer plano; helado = placa de hielo."""
    if helado: invierno(cr, t, 860, True)
    else: bosque(cr, (156, 178, 160), 860)
    cr.move_to(-60, 1010); [cr.line_to(-60 + 100 * i, 1010 + (0 if helado else 9 * math.sin(t * 5 + i))) for i in range(13)]; cr.line_to(1160, 1290); cr.line_to(-60, 1330); cr.close_path(); ink(cr, (192, 220, 230) if helado else AGUA_, 10)
    if helado: [line(cr, p, 6, WHITE) for p in ([(80, 1080), (220, 1050), (300, 1110)], [(700, 1200), (860, 1150), (980, 1210)], [(380, 1240), (500, 1190)])]
    else: [line(cr, [((170 * i + t * 330) % 1200 - 80, 1060 + 50 * (i % 5)), ((170 * i + t * 330) % 1200 + 20, 1060 + 50 * (i % 5))], 8, WHITE) for i in range(9)]
# ---------- planos ----------
def b_hook(cr, t, d):
    bosque(cr); bidon(cr, 720, 1265, 1.4, .012 * math.sin(t * 20), nivel=clamp(.35 + .14 * t), c=AGUA_, abierto=True, t=t); toon(cr, 280, 1310, 1.25, t=t, expr="malo", look=(.9, -.2), hl=(-60, -300), hr=(225, -560), **JEFE); chorro(cr, 722, 560, 268, 62, t); cubo(cr, 590, 625, 1.15, 1.2); boom(cr, "¡GLU GLU!", 320, 370, 104, t - .5, BONE, NAVY)
def b_precio(cr, t, d):
    rays(cr, GOLD, light(GOLD, .2), t); bidon(cr, 540, 1190, 2.1 * back(t / .25), .02 * math.sin(t * 6)); line(cr, [(640, 540), (790, 640)], 8)
    with at(cr, 770, 720, back((t - .1) / .2) if t > .1 else .001, .1 + .05 * math.sin(t * 6)): poly(cr, [(-60, -110), (60, -110), (190, -30), (190, 110), (-190, 110), (-190, -30)]); ink(cr, BONE, 10); ell(cr, 0, -76, 14, 14); ink(cr, INK, 0); text(cr, "1.800 $", 0, 30, 104, "Anton", RED, maxw=340)
def b_que(cr, t, d): rays(cr, TEAL, light(TEAL, .13), t); bidon(cr, 540, 1130, 1.8, .04 * math.sin(t * 8), nivel=.8, c=AGUA_, t=t); [text(cr, "?", x, y, 210, "Bangers", GOLD, 14, rot=.2 * math.sin(t * 6 + x), scale=back((t - q) / .15) if t > q else .001) for x, y, q in ((190, 480, .05), (890, 520, .2), (540, 380, .35))]
def b_arce(cr, t, d): rays(cr, (150, 74, 48), (162, 86, 58), t); [hoja(cr, 120 + 210 * i, (300 * i + 260 * t) % 1350 - 60, .7, (RED, GOLD, BRICK)[i % 3], t * 2 + i) for i in range(5)]; bidon(cr, 540, 1130, 1.8 * back(t / .22), 0, nivel=.86, t=t); plate(cr, "SIROPE DE ARCE", 540, 390, 130, t - .1, GOLD)
def b_tortitas(cr, t, d): room(cr, (152, 164, 142), WOOD, 1190); table(cr, 540, 1080, 960, 240, WOOD, RED); tortitas(cr, 540, 1068, 1.5, 4, ease(t / .6)); chorro(cr, 540, 230, 455, 34, t, SIR); boom(cr, "¡ÑAM!", 250, 420, 130, t - .3)
def b_mapa(cr, t, d): k = ease(t / 1.1); v = (lerp(-90, -72.5, k), lerp(54, 47.5, k), lerp(9, 34, k)); mapa(cr, v, ("Canada",), c=(168, 88, 70)); x, y = proj(-72, 46.3, v); pin(cr, x, y, t - .4, 1.4, NAVY); hoja(cr, 220, 400, 1.2 * back((t - .2) / .2) if t > .2 else .001, WHITE, .1); plate(cr, "QUEBEC", 540, 1040, 160, t - .15); plate(cr, "2011", 800, 360, 160, t - .9, GOLD, INK, .05)
def b_reserva(cr, t, d): u = .035 * t; naveb(cr); toon(cr, 540, 1290, .62, t=t, expr="susto", look=(0, -1), hl=(-150, -330), hr=(150, -330), **SOCIO); plate(cr, "RESERVA DE SIROPE", 540, 370, 128, t - .1, GOLD)
def b_petroleo(cr, t, d):
    rays(cr, (74, 84, 96), (84, 94, 108), t); k = ease(t / .4); a = .17 * k; line(cr, [(540, 700), (540, 1180)], 50); line(cr, [(540, 700), (540, 1180)], 26, GOLD); rr(cr, 380, 1160, 320, 44, 14); ink(cr, GOLD, 9)
    with at(cr, 540, 720, 1, -a): line(cr, [(-330, 0), (330, 0)], 44); line(cr, [(-330, 0), (330, 0)], 22, GOLD)
    q = 330 * math.sin(a); bidon(cr, 220, 700 + q, 1.0); bidon(cr, 860, 700 - q, 1.0, metal=(72, 72, 82), cara="triste", look=(-.8, .3)); text(cr, "SIROPE", 220, 800 + q, 84, "Anton", GOLD, 10); text(cr, "PETRÓLEO", 860, 800 - q, 74, "Anton", BONE, 10); boom(cr, "¡x13!", 540, 390, 118, t - .55)
def puerta(cr, x=540, y=1190, ab=0.0): cr.rectangle(x - 300, y - 640, 600, 640); ink(cr, (44, 46, 54), 13); persiana(cr, x, y, 580, 620, ab)
def b_seguridad(cr, t, d): ladrillos(cr, (142, 104, 88), -60, 1200); cr.rectangle(-W, 1190, 3 * W, H); ink(cr, (122, 118, 112), 10); puerta(cr, 540, 1190); plate(cr, "SIROPE", 540, 460, 110, 9, GOLD); toon(cr, 200, 1310, 1.05, t=t, expr="malo", look=(math.sin(t * 6), 0), **AB, **JEFE); toon(cr, 890, 1310, 1.0, True, t=t, expr="malo", look=(math.sin(t * 6 + 1), 0), **AB, **SOCIO)
def b_sincam(cr, t, d): ladrillos(cr, (142, 104, 88), -60, 1300); cr.rectangle(-W, 1190, 3 * W, H); ink(cr, (122, 118, 112), 10); camara(cr, 600, 740, 1.7, 0, t); equis(cr, 540, 740, t - .15, 3.4)
def b_recuento(cr, t, d):
    rays(cr, OLIVE, light(OLIVE, .12), t)
    for i in range(12): x, y = 210 + 220 * (i % 4), 560 + 220 * (i // 4); papel(cr, x, y, 186, 186, .02 * (-1) ** i); cr.rectangle(x - 91, y - 91, 182, 52); ink(cr, RED if i == 6 else GREY, 6); text(cr, "EFMAMJJASOND"[i], x, y - 64, 44, "Anton", WHITE); text(cr, "✓", x, y + 28, 110, "DejaVu Sans", (84, 134, 84), scale=back((t - .25) / .2) if t > .25 else .001) if i == 6 else line(cr, [(x - 30, y + 26), (x + 30, y + 26)], 9, (176, 166, 148))
    plate(cr, "1 AL AÑO", 540, 360, 130, t - .1, GOLD)
def b_lleva(cr, t, d): bg(cr, (52, 62, 84)); [(ell(cr, 90 + 173 * i, 200 + (i * 97) % 260, 6, 6), col(cr, BONE), cr.fill()) for i in range(6)]; [pino(cr, x, 1110, e, False, (44, 62, 62)) for x, e in ((110, 1.3), (420, 1.0), (930, 1.4))]; cr.rectangle(-W, 1090, 3 * W, H); ink(cr, (78, 80, 90), 10); camion(cr, lerp(380, 640, t / max(d, .1)), 1240, 1.05, t, carga=5); boom(cr, "¡BRRRUM!", 330, 560, 110, t - .15, BONE, RED)
def b_vacia(cr, t, d):
    room(cr, (126, 98, 74), (98, 76, 58), 1190, True, False); n = clamp(.85 - 1.0 * t / max(d, .1)); bidon(cr, 760, 1010, 1.35, -.95, nivel=None, abierto=True, t=t); chorro(cr, 372, 790, 300, 70, t, SIR); rr(cr, 210, 1050, 330, 190, 40); ink(cr, (72, 74, 82), 11); ell(cr, 375, 1062, 160, 34); ink(cr, SIR, 9); toon(cr, 900, 1320, 1.0, True, t=t, expr="feliz", look=(.8, -.2), hl=(-110, -165), hr=(150, -330), **SOCIO)
def b_devuelve(cr, t, d): naveb(cr, 1130, skip=((2, 0), (3, 0), (4, 0))); toon(cr, 250, 1310, 1.1, t=t, expr="feliz", look=(.9, 0), hl=(120, -150), hr=(190, -290), walk=t * 7, **JEFE); bidon(cr, 640, 1290, 1.45, .03 * math.sin(t * 14), nivel=.82, c=AGUA_, t=t); boom(cr, "¡AQUÍ NO HA PASADO NADA!", 540, 400, 74, t - .3)
def b_arroyo(cr, t, d): arroyo_(cr, t); toon(cr, 400, 1130, 1.15, t=t, expr="feliz", look=(.8, .6), hl=(-110, -165), hr=(210, -170), **JEFE); cubo(cr, 680, 1130 + 16 * math.sin(t * 7), 1.2, .5); [gota(cr, 760 + 30 * i, 1010 - (t * 300 + 60 * i) % 160, 13, AGUA_) for i in range(4)]
def b_gratis(cr, t, d): rays(cr, (92, 146, 168), (108, 160, 180), t); cubo(cr, 540, 1090, 2.6 * back(t / .2), .04 * math.sin(t * 9)); stamp(cr, "0 $", 540, 610, 230, t - .1, RED, -.1)
def b_invierno(cr, t, d): invierno(cr, t); toon(cr, 540, 1310, 1.4, t=t, expr="susto", boca="mueca", look=(.2 * math.sin(t * 30), -.5), tilt=.02 * math.sin(t * 50), hl=(-46, -210), hr=(46, -210), **JEFE); plate(cr, "INVIERNO", 540, 400, 170, t - .5, (168, 200, 214), INK)
def b_helado(cr, t, d):
    arroyo_(cr, t, True); k = abs(math.sin(min(t, .9) * 7)); toon(cr, 370, 1130, 1.2, t=t, expr="enfado", look=(.8, .6), hl=(-110, -165), hr=(220, -300 + 120 * k), **JEFE); cubo(cr, 690, 1050 + 90 * k, 1.2, .25, None); [line(cr, [(700, 1150), (700 + 150 * math.cos(a), 1150 + 70 * math.sin(a)), (700 + 230 * math.cos(a + .2), 1150 + 110 * math.sin(a + .2))], 7, INK) for a in (0.2, 1.5, 2.9, 4.4)]; boom(cr, "¡CLONC!", 790, 380, 118, t - .2, BONE, NAVY)
def b_muda(cr, t, d): v = (-72.7, 46.1, 230); mapa(cr, v, ("Canada",), c=(196, 176, 140)); a, b = proj(-71.9, 46.9, v), proj(-73.57, 45.5, v); flecha(cr, a, b, ease(t / .6), RED, 34, .2); pin(cr, *a, 9, 1.1, NAVY); plate(cr, "MONTREAL", 400, 1130, 120, t - .3); camion(cr, *[lerp(p, q, ease(t / .8)) for p, q in zip(a, b)], .42, t, carga=5, flip=True)
def b_directo(cr, t, d):
    naveb(cr, 1130, skip=((2, 0), (3, 0), (2, 1), (3, 1))); n = clamp(.9 - .8 * t / max(d, .1)); bidon(cr, 360, 1270, 1.6, nivel=n, t=t, abierto=True); bidon(cr, 860, 1270, 1.2, nivel=.9 - n, t=t, abierto=True, metal=(178, 132, 96)); P = [(360, 1130), (360, 650), (600, 560), (850, 650), (860, 960)]
    for w, c in ((52, INK), (32, SIR)): cr.move_to(*P[0]); cr.curve_to(350, 480, 850, 480, *P[4]); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, c); cr.set_line_width(w); cr.stroke()
    boom(cr, "¡SLURP!", 600, 390, 130, t - .1)
def b_barriles(cr, t, d):
    bg(cr, (96, 84, 74)); dots(cr, INK, .2, 300, 1500); n = int(40 * ease(t / 1.0)); [bidon(cr, 100 + 126 * (i % 8), 1240 - 178 * (i // 8), .5) for i in range(n)]; plate(cr, f"{int(9571 * ease(t / 1.0)):,}".replace(",", "."), 540, 420, 230, t + 1, GOLD)
def b_piscina(cr, t, d):
    bg(cr, (158, 186, 190)); nubes(cr, t, 330); [(cr.rectangle(-60 + 150 * i, 560 - 40 * (i * 3 % 4), 130, 400), ink(cr, (BRICK, SAND, TEAL, OLIVE)[i % 4], 8), [(cr.rectangle(-36 + 150 * i + 50 * a, 600 + 70 * b, 28, 38), ink(cr, NAVY, 4)) for a in (0, 1) for b in range(4)]) for i in range(8)]
    cr.rectangle(-W, 860, 3 * W, H); ink(cr, BONE, 10); poly(cr, [(150, 930), (930, 930), (1090, 1300), (-10, 1300)]); ink(cr, SIR, 14); [line(cr, [(150 + 195 * i, 934), (-10 + 275 * i, 1296)], 9, light(SIR, .4), [26, 22]) for i in (1, 2, 3)]
    cr.save(); cr.rectangle(-W, -H, 3 * W, H + 1130); cr.clip(); toon(cr, 520, 1330 + 14 * math.sin(t * 5), 1.05, t=t, expr="feliz", look=(0, -.4), piernas=False, hl=(-210, -300 + 60 * math.sin(t * 9)), hr=(210, -300 - 60 * math.sin(t * 9)), **SOCIO); cr.restore(); cr.new_path(); ell(cr, 520, 1130, 190, 24); ink(cr, SIR, 8); plate(cr, "x3", 850, 420, 220, t - .25, GOLD, RED, .06)
def b_inspector(cr, t, d): naveb(cr, 1130, skip=((2, 0), (3, 0), (4, 0))); toon(cr, lerp(420, 540, t / max(d, .1)), 1310, 1.3, t=t, walk=t * 8, expr="normal", look=(.6, -.4), hl=(-110, -165), hr=(60, -240), **INSP); papel(cr, lerp(500, 620, t / max(d, .1)), 1010, 150, 190, .1, 4); plate(cr, "JULIO 2012", 540, 370, 150, t - .1, GOLD)
def b_sube(cr, t, d): naveb(cr, 1130, filas=3); [bidon(cr, x, y, 1.0) for x, y in ((410, 1290), (670, 1290), (540, 965))]; toon(cr, lerp(250, 540, ease(t / .6)), lerp(1000, 645, ease(t / .6)) - 90 * math.sin(math.pi * clamp(t / .6)), .72, t=t, expr="feliz", look=(.4, .3), hl=(-140, -330), hr=(140, -330), **INSP)
def b_cae(cr, t, d):
    naveb(cr, 1130, filas=3); speed(cr, t, a=.35); [bidon(cr, x, 1290, 1.0) for x in (410, 670)]; a = .3 * math.sin(t * 9); bidon(cr, 540 + 60 * math.sin(t * 9), 965, 1.0, a); toon(cr, 540 + 140 * math.sin(t * 9), 655, .74, t=t, tilt=a, expr="susto", look=(0, .8), hl=(-230, -300 - 90 * math.sin(t * 18)), hr=(230, -300 + 90 * math.sin(t * 18)), sudor=True, **INSP); boom(cr, "¡UOOOH!", 900, 1090, 80, t - .15)
def piano(cr, x, y, s=1.0, rot=0.0):
    """Piano vertical; (x,y) = base."""
    with at(cr, x, y, s, rot): cr.rectangle(-200, -400, 400, 400); ink(cr, (92, 58, 44), 12); cr.rectangle(-216, -426, 432, 40); ink(cr, (112, 72, 54), 10); cr.rectangle(-170, -360, 340, 110); ink(cr, (74, 46, 36), 7); papel(cr, 0, -310, 120, 90, 0, 3); cr.rectangle(-222, -210, 444, 60); ink(cr, WHITE, 9); [line(cr, [(-222 + 37 * i, -208), (-222 + 37 * i, -152)], 4) for i in range(1, 12)]; [(cr.rectangle(-222 + 37 * i - 9, -208, 18, 34), col(cr, INK), cr.fill()) for i in range(1, 12) if i % 7 not in (3, 0)]; cr.rectangle(-222, -150, 444, 26); ink(cr, (112, 72, 54), 8)
def b_piano(cr, t, d): rays(cr, (110, 92, 118), (122, 104, 130), t); k = 1130 - 700 * (1 - ease(t / .2)); bidon(cr, 260, k, 1.45, nivel=.88, t=t); text(cr, "=", 520, 860, 220, "Anton", GOLD, 14, scale=back((t - .3) / .2) if t > .3 else .001); piano(cr, 800, k, 1.05); plate(cr, "280 KILOS", 540, 440, 140, t - .4, GOLD)
def b_vacio(cr, t, d): rays(cr, RED, dark(RED, .86), t); bidon(cr, 540, 1160, 2.1, .07 * math.sin(t * 9), nivel=0, abierto=True); boom(cr, "¡TOC, TOC!", 540, 390, 110, t - .1, BONE, NAVY)
def b_oxidados(cr, t, d): naveb(cr, 1130, filas=3); [bidon(cr, x, 1280, 1.35, .01 * math.sin(t * 9 + x), oxido=True) for x in (210, 880)]; toon(cr, 540, 1310, 1.1, t=t, expr="susto", look=(math.sin(t * 5), .2), hl=(-60, -240), hr=(150, -330), **INSP); boom(cr, "¡PUAJ!", 540, 470, 120, t - .3, BONE, OLIVE)
def b_noox(cr, t, d): rays(cr, AMB, light(AMB, .18), t); bidon(cr, 540, 1150, 2.0, 0, nivel=.86, t=t); text(cr, "✓", 860, 560, 280, "DejaVu Sans", (84, 134, 84), 14, scale=back((t - .2) / .2) if t > .2 else .001); plate(cr, "SIROPE", 400, 400, 130, t - .05, GOLD)
def b_siox(cr, t, d): rays(cr, (74, 116, 138), (86, 130, 152), t); bidon(cr, 540, 1150, 2.0, 0, nivel=.86, c=AGUA_, t=t, oxido=True); equis(cr, 860, 560, t - .15, 2.0); plate(cr, "AGUA", 380, 400, 150, t - .05, BONE)
def trio(cr, t, k):
    """Los tres rellenos: vacío, agua, sirope. k = cuál se mira."""
    rays(cr, NAVY, light(NAVY, .12), t); D_ = (dict(nivel=0, rot=.13 * math.sin(t * 9)), dict(nivel=.84, c=AGUA_, oxido=True), dict(nivel=.84)); N = ("VACÍO", "AGUA", "SIROPE")
    for i in range(3): e = 1.34 if i == k else 1.04; x = 190 + 350 * i; (ell(cr, x, 820, 210, 330), col(cr, GOLD, .3), cr.fill()) if i == k else None; bidon(cr, x, 1030, e, t=t, **D_[i]); text(cr, N[i], x, 1130, 96 if i == k else 72, "Anton", GOLD if i == k else BONE, 10)
def b_t1(cr, t, d): trio(cr, t, 0); equis(cr, 190, 470, t - .3, 1.5)
def b_t2(cr, t, d): trio(cr, t, 1); equis(cr, 190, 470, 9, 1.5); equis(cr, 540, 470, t - .3, 1.5)
def b_t3(cr, t, d): trio(cr, t, 2); [equis(cr, x, 470, 9, 1.5) for x in (190, 540)]; text(cr, "?", 890, 440, 200, "Bangers", GOLD, 14, rot=.15 * math.sin(t * 8))
def b_t4(cr, t, d): rays(cr, GOLD, light(GOLD, .22), t); bidon(cr, 540, 1120 - 60 * abs(math.sin(t * 8)), 2.0, .05 * math.sin(t * 8), cara="feliz", look=(0, -.2)); [hoja(cr, 150 + 780 * (i % 2), 500 + 260 * (i // 2), .8, RED, .3 * math.sin(t * 5 + i)) for i in range(4)]; boom(cr, "¡TACHÁN!", 540, 360, 120, t - .1)
def b_robado(cr, t, d): naveb(cr, 1130, filas=0); [line(cr, [(q, 1140), (q + 60, 1140)], 6, (104, 98, 88)) for q in range(40, 1000, 130)]; toon(cr, 330, 1310, 1.2, t=t, expr="triste", look=(math.sin(t * 4), .2), hl=(-160, -240), hr=(160, -240), **INSP); bidon(cr, 780, 1270, 1.3, nivel=None); text(cr, "?", 780, 640, 300, "Bangers", GOLD, 16, rot=.1 * math.sin(t * 6)); plate(cr, "RECUPERADO: 1 DE CADA 6", 540, 390, 88, t - .5, GOLD)
def b_desayuno(cr, t, d):
    room(cr, (176, 140, 108), WOOD, 1190); toon(cr, 540, 1290, 1.45, t=t, expr="feliz", look=(0, .5), boca="habla", hl=(-215, -330), hr=(215, -330), ropa=TEAL, traje="liso", pelo=(120, 76, 44)); table(cr, 540, 1070, 980, 240, WOOD, BONE); tortitas(cr, 540, 1060, .95, 3, 1.0); line(cr, [(228, 810), (228, 640)], 20); line(cr, [(228, 810), (228, 640)], 9, GREY); bubble(cr, "¡QUÉ RICO!", 540, 330, 120, t - .15, (40, 170))
def b_millon(cr, t, d): rays(cr, (84, 108, 84), (96, 120, 94), t); toon(cr, 320, 1310, 1.3, t=t, expr="feliz", boca="habla", look=(.6, 0), hl=(-110, -165), hr=(170, -330), **JEFE); monton(cr, 800, 1230, 330, 170, 16, 3, ease(t / .4), s=.95); plate(cr, "1 MILLÓN", 540, 420, 180, t - .5, GOLD); text(cr, "(SEGÚN ÉL)", 540, 585, 72, "Anton", BONE, 9, scale=back((t - .8) / .2) if t > .8 else .001)
def b_multa(cr, t, d): bg(cr, (72, 52, 58)); dots(cr, INK, .3, 300, 1500); h = -700 * (1 - ease(t / .25)); toon(cr, 540, 1330, .82, t=t, expr="susto", look=(0, -1), **AR, **JEFE); papel(cr, 540, 600 + h, 860, 560, -.02); text(cr, "MULTA", 540, 420 + h, 130, "Anton", RED, rot=-.02); text(cr, "9.100.000 $", 540, 630 + h, 190, "Anton", INK, rot=-.02, maxw=780); [line(cr, [(190, 790 + 36 * i + h), (820 - 200 * i, 780 + 36 * i + h)], 8, (170, 158, 138)) for i in range(2)]
def b_ocho(cr, t, d): room(cr, (104, 106, 112), (84, 82, 80), 1190, False); toon(cr, 540, 1310, 1.35, t=t, expr="triste", **AR, **{**JEFE, "traje": "preso"}); rejas(cr, 0, 1080, -80, 1300, 6); plate(cr, "8 AÑOS", 540, 380, 200, t - .1, RED, WHITE)
def b_seis(cr, t, d): b_ocho(cr, 9 + t, d); plate(cr, "+ 6", 540, 1110, 200, t - .05, GOLD, INK, .05)
def b_sus(cr, t, d): rays(cr, TEAL, light(TEAL, .14), t); ladron(cr, 400, 1330, 1.35, t=t, look=(.4, 0), hl=(-130, -190), hr=(230, -330)); rr(cr, 620, 730, 400, 130, 24); ink(cr, RED, 11); text(cr, "SUSCRÍBETE", 820, 796, 80, "Anton", WHITE, maxw=350, scale=1 + .04 * math.sin(t * 9))
def corona(cr, x, y, s=1.0, rot=0.0):
    """Corona real; (x,y) = centro de la base."""
    with at(cr, x, y, s, rot):
        poly(cr, [(-150, 0), (-180, -170), (-90, -80), (0, -210), (90, -80), (180, -170), (150, 0)]); ink(cr, GOLD, 11); [(ell(cr, a, b, 20, 20), ink(cr, RED, 7)) for a, b in ((-180, -176), (0, -216), (180, -176))]; rr(cr, -160, -26, 320, 56, 14); ink(cr, light(GOLD, .15), 10); [joya(cr, q, 2, .34, 0, k) for q, k in ((-96, (140, 200, 210)), (0, RED), (96, (120, 170, 110)))]
def b_corona(cr, t, d): bg(cr, (46, 48, 66)); ladrillos(cr, (70, 72, 90), -60, 1190, 92); cr.rectangle(-W, 1190, 3 * W, H); ink(cr, (60, 58, 66), 10); poly(cr, [(620, -60), (780, -60), (960, 1190), (440, 1190)]); col(cr, (250, 236, 170), .2); cr.fill(); cr.rectangle(560, 960, 280, 240); ink(cr, (120, 52, 60), 11); corona(cr, 700, 930, 1.15, .04 * math.sin(t * 8)); ladron(cr, 270, 1320, 1.15, t=t, look=(1, -.3), hl=(-110, -165), hr=(250, -350))
def b_rey(cr, t, d):
    rays(cr, (112, 60, 84), (126, 72, 96), t); toon(cr, 330, 1310, 1.25, t=t, expr="feliz", look=(.8, 0), hl=(-110, -165), hr=(210, -300), **REY); corona(cr, 330, 1310 - 1.25 * 500 + 4 * math.sin(t * 5 + 330), .82); ladron(cr, 810, 1310, 1.15, flip=True, t=t, look=(.8, .2), boca="sonrisa", hl=(-110, -165), hr=(120, -190)); fajo(cr, 600, 940, 1.1, -.1, GOLD); text(cr, "?", 580, 470, 230, "Bangers", GOLD, 14, rot=.1 * math.sin(t * 7))
def b_sabe(cr, t, d): room(cr, (152, 164, 142), WOOD, 1190); toon(cr, 540, 1270, 1.45, t=t, expr="enfado", boca="mueca", look=(0, .5), hl=(-215, -330), hr=(170, -210), ropa=TEAL, traje="liso", pelo=(120, 76, 44)); table(cr, 540, 1070, 980, 240, WOOD, RED); tortitas(cr, 540, 1060, .95, 3, 1.0, AGUA_); boom(cr, "¿¡AGUA!?", 540, 370, 130, t - .3, BONE, NAVY)

PLANOS = {
    "relleno0": [(None, b_hook, "boom boing@.5"), ("mil", b_precio, "ding sello@.1")],
    "antes": [(None, b_que, "pop pop@.2 pop@.35"), ("Sirope", b_arce, "whoosh ding@.1"), ("El", b_tortitas, "pop boing@.3")],
    "mapa": [(None, b_mapa, "whoosh pop@.4 sello@.9"), ("Allí", b_reserva, "boom sello@.1")],
    "precio": [(None, b_petroleo, "whoosh boom@.55")],
    "seguridad": [(None, b_seguridad, "nota"), ("Sin", b_sincam, "clac sello@.15"), ("recuento", b_recuento, "papel ding@.25")],
    "metodo": [(None, b_lleva, "whoosh boom@.15"), ("vacía", b_vacia, "boing"), ("devuelve", b_devuelve, "clac pop@.3")],
    "arroyo": [(None, b_arroyo, "whoosh"), ("¡Gratis!", b_gratis, "ding sello@.1")],
    "giro": [(None, b_invierno, "riser sello@.5"), ("arroyo", b_helado, "whoosh boom@.2")],
    "directo": [(None, b_muda, "whoosh pop@.3"), ("ni", b_directo, "boing@.1")],
    "cuentas": [(None, b_barriles, "toc toc@.4 sello@1.0"), ("Con", b_piscina, "whoosh sello@.25")],
    "inspector": [(None, b_inspector, "papel sello@.1"), ("sube", b_sube, "boing"), ("casi", b_cae, "riser boom@.15")],
    "vacio": [(None, b_piano, "boom@.15 sello@.4"), ("Ese", b_vacio, "toc@.1")],
    "oxido": [(None, b_oxidados, "whoosh pop@.3"), ("El", b_noox, "ding@.2"), ("agua,", b_siox, "sello@.15")],
    "ironia": [(None, b_t1, "boing sello@.3"), ("Con", b_t2, "whoosh sello@.3"), ("Solo", b_t3, "nota"), ("¡sirope!", b_t4, "ding boom@.1")],
    "destino": [(None, b_robado, "whoosh sello@.5"), ("Alguien", b_desayuno, "pop pop@.15")],
    "condena": [(None, b_millon, "papel ding@.5"), ("multa?", b_multa, "whoosh boom@.2")],
    "carcel": [(None, b_ocho, "clac sello@.1"), ("Si", b_seis, "sello@.05")],
    "sigue": [(None, b_sus, "pop ding@.2"), ("roba", b_corona, "whoosh ding@.2"), ("rey", b_rey, "ding")],
    "bucle": [(None, b_sabe, "pop boing@.3"), ("sabe", b_hook, "boom")],
}
