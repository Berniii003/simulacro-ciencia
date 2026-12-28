"""GOLPE MAESTRO · Short G10: ¿Por qué culpan a un bocadillo del robo de diamantes del siglo? (Amberes, 15-16 de febrero de 2003).
Estética clásica (GOLPE.md). Hilo visual: el bocadillo está en el banquillo de los acusados y el juicio avanza con las pruebas."""
from golpe import *
from gl_bancorio import POLI, muro_cajas
NAME = "G10_salami"; GIRO = "giro"
CLAVE = {k: "a" for k in "BOCADILLO DIAMANTES AMBERES CIENTO NUEVE CIEN MILLON MILLONES BOSQUE ADN JEFE FORZUDO SALAMI JUEVES CAMARA EMBUTIDO PAPELES LIBRE SUSCRIBETE SIROPE SEGURIDAD".split()} | {k: "r" for k in "ACUSA HUNDIR REVIENTA NI UNA ERROR BASURA POLICIA DELATO CUAL NO TIQUE CHARCUTERIA CINCO DIEZ CARCEL CULPABLE VEREDICTO APARECER PIENSATELO".split()}
JEFE = dict(ropa=(74, 110, 88), pelo=(130, 126, 124), corbata=GOLD); FORZ = dict(traje="liso", ropa=(168, 96, 58), pelo=(52, 36, 30), barba=True); RAPI = dict(traje="liso", ropa=(196, 162, 78), pelo=(116, 76, 44))
JUEZ = dict(traje="liso", ropa=(44, 40, 52), pant=(44, 40, 52), pelo=(222, 218, 208)); FISC = dict(ropa=(110, 52, 62), pelo=(44, 32, 30), bigote="puntas", corbata=INK); TEND = dict(traje="peto", sombrero="gorra", sc=(94, 116, 78), pelo=(214, 210, 202), bigote="morsa", pant=(58, 88, 128))
AB = dict(hl=(-110, -165), hr=(110, -165)); AR = dict(hl=(-150, -330), hr=(150, -330))
def acusado(cr, t, expr="susto", look=(0, 0), y=1010, s=1.35, brazos=((-250, -230), (250, -230))):
    """El bocadillo en su tribuna."""
    bocata(cr, 540, y, s, .02 * math.sin(t * 5), expr, look, t, brazos); estrado(cr, 540, y - 8, 760, 400)
def boveda_(cr, n, y=1130): bg(cr, (74, 80, 88)); muro_cajas(cr, 0, 130, 8, 11, n, 135, 91); cr.rectangle(-W, y, 3 * W, H); ink(cr, (96, 98, 102), 10)
def musculos(cr, x, y, s, t, **k):
    """El forzudo: más ancho que nadie."""
    with at(cr, x, y, sx=1.22 * s, sy=s): toon(cr, 0, 0, 1.0, t=t, cabeza=.86, **{**FORZ, **AB, **k})
# ---------- planos ----------
def s_hook(cr, t, d):
    sala(cr); poly(cr, [(430, -60), (650, -60), (980, 1010), (100, 1010)]); col(cr, (250, 236, 170), .2); cr.fill(); acusado(cr, t, "susto", (.7 * math.sin(t * 5), -.3)); plate(cr, "EL ACUSADO", 540, 1170, 104, t + 1, RED, WHITE, 0); boom(cr, "¡YO NO FUI!", 540, 400, 118, t - .55)
def s_diamantes(cr, t, d):
    rays(cr, NAVY, light(NAVY, .13), t); R = np.random.default_rng(4)
    for i in range(16): joya(cr, 110 + 860 * R.random(), (R.random() * 1300 + t * 420) % 1300 - 40, .7 + .5 * R.random(), R.uniform(-.5, .5), ((140, 200, 210), (190, 214, 196), (214, 178, 190))[i % 3])
    joya(cr, 540, 700, 4.4 * back(t / .25), .06 * math.sin(t * 5)); plate(cr, "EL ROBO DEL SIGLO", 540, 1080, 128, t - .15, GOLD)
def s_mapa(cr, t, d): k = ease(t / 1.1); v = (lerp(8, 4.6, k), lerp(47, 50.7, k), lerp(26, 120, k)); mapa(cr, v, ("Belgium",)); x, y = proj(4.4, 51.22, v); pin(cr, x, y, t - .35, 1.4, NAVY); plate(cr, "AMBERES", 540, 1060, 170, t - .15); plate(cr, "2003", 800, 340, 150, t - 1.1, GOLD, INK, .05)
def s_banda(cr, t, d):
    boveda_(cr, 20 + 60 * t); toon(cr, 220, 1300, 1.05, t=t, expr="malo", look=(.5, -.5), hl=(-140, -330), hr=(150, -190), **JEFE); musculos(cr, 560, 1310, 1.18, t, expr="malo", look=(0, -.4), hl=(-140, -430), hr=(140, -430)); toon(cr, 900, 1300, 1.0, t=t, expr="susto", look=(-.5, -.3), sudor=True, **AB, **RAPI); plate(cr, "109 CAJAS", 540, 420, 170, t - .9, GOLD)
def s_cien(cr, t, d):
    rays(cr, (62, 104, 82), (74, 120, 94), t); monton(cr, 540, 1210, 900, 420, 60, 4, ease(t / .4), s=1.25); R = np.random.default_rng(2); [joya(cr, 140 + 800 * R.random(), 1190 - 60 * R.random(), .8, R.uniform(-.4, .4)) for i in range(9)]; plate(cr, "100.000.000 $", 540, 480, 170, t - .1, GOLD); 
def s_porcaja(cr, t, d):
    bg(cr, (74, 80, 88)); dots(cr, INK, .25, 300, 1500); cr.rectangle(190, 520, 700, 460); ink(cr, (150, 134, 96), 14); cr.rectangle(230, 560, 620, 380); ink(cr, (30, 32, 38), 9); [fajo(cr, 330 + 140 * (i % 4), 900 - 52 * (i // 4), .95) for i in range(int(12 * ease(t / .5)))]; joya(cr, 440, 700, 1.0, -.2); joya(cr, 640, 700, 1.0, .2)
    poly(cr, [(190, 520), (110, 590), (110, 1050), (190, 980)]); ink(cr, (176, 158, 116), 10); plate(cr, "÷ 109", 760, 400, 150, t - .1); plate(cr, "917.000 $ POR CAJA", 540, 1130, 116, t - .5, GOLD)
def s_alarma(cr, t, d):
    room(cr, (92, 98, 116), (74, 72, 78), 1190); rr(cr, 330, 420, 420, 90, 20); ink(cr, GREY, 11); cr.move_to(370, 510); cr.curve_to(370, 780, 710, 780, 710, 510); cr.close_path(); ink(cr, dark(RED, .75), 12); [line(cr, [(q - 24, 610), (q, 622), (q + 24, 610)], 9) for q in (490, 590)]; ell(cr, 540, 690, 16, 18); ink(cr, (60, 20, 24), 6)
    for i in range(3): q = (t * .8 + i / 3) % 1; text(cr, "Z", 740 + 130 * q, 470 - 170 * q, 80 + 90 * q, "Bangers", BONE, 9, a=1 - q)
    ladron(cr, 540, 1330, 1.0, t=t, look=(0, -.6), hl=(-110, -165), hr=(44, -318)); boom(cr, "¡CHSS!", 850, 960, 96, t - .3, BONE, NAVY)
def s_tira(cr, t, d):
    bosque(cr); auto(cr, 330, 1230, 1.35, (120, 60, 62), t); k = ease((t - .15) / .6); bolsa(cr, lerp(420, 800, k), lerp(980, 1255, k) - 330 * math.sin(math.pi * k), 1.0, rot=6.283 * k); boom(cr, "¡PLOF!", 820, 820, 110, t - .75, BONE, RED)
def s_bolsa(cr, t, d):
    bosque(cr, y=1010); bolsa(cr, 330, 1180, 1.6, rot=-.35); [papel(cr, x, y, 130, 160, r + .05 * math.sin(t * 5 + x), 4) for x, y, r in ((560, 1200, .5), (930, 1130, -.4), (120, 1235, .3))]; bocata(cr, 710, 1200, 1.2 * back(t / .2), .03 * math.sin(t * 5), "susto", (-.3, -.4), t); plate(cr, "PRUEBA N.º 1", 540, 430, 130, t - .4, GOLD)
def s_odia(cr, t, d): bosque(cr); bolsa(cr, 830, 1250, 1.15, rot=.2); toon(cr, 400, 1320, 1.35, t=t, expr="enfado", look=(.8, .4), hl=(-80, -190), hr=(230, -300 + 16 * math.sin(t * 16)), **TEND); boom(cr, "¡GRRR!", 770, 410, 120, t - .1)
def s_llama(cr, t, d):
    rays(cr, OLIVE, light(OLIVE, .12), t); toon(cr, 540, 1450, 1.7, t=t, expr="enfado", boca="habla", look=(-.3, 0), hl=(-190, -230 + 30 * math.sin(t * 12)), hr=(150, -390), **TEND); 
    with at(cr, 800, 775, 1.5, .2): rr(cr, -24, -66, 48, 132, 12); ink(cr, INK, 6); rr(cr, -15, -52, 30, 40, 5); ink(cr, (170, 200, 180), 4); line(cr, [(14, -68), (14, -104)], 11)
    bubble(cr, "¿POLICÍA?\n¡OTRA VEZ BASURA!", 540, 320, 92, t - .15, (110, 190))
def s_fiscal(cr, t, d): sala(cr); toon(cr, 330, 1320, 1.3, t=t, expr="enfado", boca="habla", look=(.9, 0), hl=(-90, -190), hr=(250, -350 + 12 * math.sin(t * 14)), **FISC); bocata(cr, 800, 1010, .95, 0, "susto", (-.8, 0), t, ((-240, -250), (240, -250))); estrado(cr, 800, 1002, 460, 330); boom(cr, "¡TÚ!", 720, 500, 150, t - .15)
def s_adn(cr, t, d): rays(cr, (74, 82, 104), (84, 92, 116), t); adn(cr, 200, 740, 860, 80, t); adn(cr, 880, 740, 860, 80, t + 1); lupa(cr, 540, 660, 1.45, .7, lambda c: bocata(c, 10, 105, .62, 0, "susto", (0, 0), t)); plate(cr, "ADN", 540, 1130, 170, t - .2, GOLD)
def sospechoso(cr, t, quien, nombre):
    bg(cr, (112, 126, 128)); [line(cr, [(-60, y), (1140, y)], 5, (92, 106, 108)) for y in range(300, 1150, 90)]; cr.rectangle(-W, 1190, 3 * W, H); ink(cr, (84, 82, 84), 9); quien(cr); plate(cr, nombre, 540, 1130, 150, t - .1, BONE)
def s_jefe(cr, t, d): sospechoso(cr, t, lambda c: toon(c, 540, 1330, 1.5, t=t, expr="malo", look=(.3 * math.sin(t * 4), 0), **AB, **JEFE), "¿EL JEFE?")
def s_forz(cr, t, d): sospechoso(cr, t, lambda c: musculos(c, 540, 1340, 1.5, t, expr="enfado", hl=(-150, -400), hr=(150, -400)), "¿EL FORZUDO?")
def s_cual(cr, t, d): rays(cr, TEAL, light(TEAL, .13), t); bocata(cr, 540, 1010, 1.7, .04 * math.sin(t * 6), "normal", (math.sin(t * 6), -.4), t, ((-240, -330), (240, -330))); [text(cr, "?", x, y, 220, "Bangers", GOLD, 14, rot=.2 * math.sin(t * 6 + x), scale=back((t - q) / .15) if t > q else .001) for x, y, q in ((230, 420, .05), (850, 440, .2))]
def s_cronica(cr, t, d):
    bg(cr, (72, 58, 54)); dots(cr, INK, .3, 300, 1500); [periodico(cr, x, y, 1.7, r, "EL JUICIO") for x, y, r in ((330, 480, -.1), (770, 560, .08), (330, 900, .06), (780, 990, -.07))]; k = t / max(d, .1); lx = 540 + 260 * math.sin(k * 6.2); ly = 720 + 190 * math.cos(k * 5); lupa(cr, lx, ly, 1.1, .7, lambda c: [line(c, [(-110, q), (110 - 50 * (q % 3), q)], 13, (120, 112, 98)) for q in range(-90, 110, 36)])
def s_nosale(cr, t, d):
    sala(cr, (92, 84, 104)); papel(cr, 540, 660, 780, 720, -.02); text(cr, "PRUEBAS", 540, 385, 110, "Anton", RED, rot=-.02)
    for i, (w, ok) in enumerate((("DOCUMENTOS", 1), ("ADN DEL PISO", 1), ("EL PORTERO", 1), ("BOCADILLO", 0))): y = 520 + 118 * i; text(cr, w, 270, y, 84, "Anton", INK if ok else (150, 140, 124), align=0, maxw=430); text(cr, "✓", 830, y, 100, "DejaVu Sans", (84, 134, 84)) if ok else equis(cr, 830, y, t - .45, .8)
    bocata(cr, 540, 1255, .72, 0, "feliz" if t > .5 else "normal", (0, -.6), t)
def s_piso(cr, t, d):
    room(cr, (138, 120, 92), WOOD, 1190); cr.rectangle(560, 380, 400, 700); ink(cr, WOOD, 12); k = ease((t - .2) / .3); cr.rectangle(600, 420, 320, 620); ink(cr, (52, 40, 34), 8); [(cr.rectangle(600, y, 320, 18), ink(cr, light(WOOD, .1), 6)) for y in (620, 830)]; [(rr(cr, 630 + 90 * i, 545, 64, 74, 8), ink(cr, c, 7)) for i, c in enumerate((RED, OLIVE, GOLD))]; tique(cr, 750, 742, .3, .08); w = lerp(320, 60, k); poly(cr, [(600, 420), (600 - (0 if k < .5 else 1) * 110 * k + (w if k < .5 else 0), 420 + 30 * k), (600 - (0 if k < .5 else 1) * 110 * k + (w if k < .5 else 0), 1040 + 30 * k), (600, 1040)]); ink(cr, light(WOOD, .12), 10)
    toon(cr, 300, 1320, 1.3, t=t, expr="normal" if t < .5 else "susto", look=(.9, -.2), hl=(-110, -165), hr=(190, -330), **POLI)
def s_tique(cr, t, d): rays(cr, GOLD, light(GOLD, .22), t); tique(cr, 540, 730, 1.5 * back(t / .22), .04 * math.sin(t * 6)); boom(cr, "¡AJÁ!", 810, 1090, 120, t - .3)
def s_jueves(cr, t, d): rays(cr, TEAL, light(TEAL, .12), t); papel(cr, 550, 700, 640, 620, .02); papel(cr, 540, 690, 640, 620, -.02); cr.rectangle(222, 380, 636, 150); ink(cr, RED, 10); text(cr, "JUEVES", 540, 456, 118, "Anton", WHITE); text(cr, "13", 540, 720, 300, "Anton", INK); text(cr, "FEBRERO", 540, 950, 80, "Anton", RED); plate(cr, "12:56", 540, 1140, 150, t - .75, GOLD)
def s_dosdias(cr, t, d):
    rays(cr, (96, 88, 118), (108, 100, 130), t)
    for i, (w, n) in enumerate((("JUE", "13"), ("VIE", "14"), ("SÁB", "15"))): x = 210 + 330 * i; papel(cr, x, 740, 280, 340, .02 * (-1) ** i); cr.rectangle(x - 136, 574, 272, 96); ink(cr, (GOLD, GREY, RED)[i], 8); text(cr, w, x, 622, 72, "Anton", WHITE, 5); text(cr, n, x, 790, 170, "Anton", INK)
    flecha(cr, (230, 530), (850, 530), ease((t - .1) / .5), RED, 28, -.16); text(cr, "SALAMI", 210, 985, 84, "Anton", GOLD, 9); text(cr, "ROBO", 870, 985, 100, "Anton", RED, 9) if t > .55 else None
def tienda(cr):
    room(cr, (152, 146, 118), (130, 112, 92), 1190, False); line(cr, [(-60, 420), (1140, 420)], 18); line(cr, [(-60, 420), (1140, 420)], 8, GREY)
    for i, x in enumerate((90, 230, 370, 690, 830, 980)): c = ((150, 62, 56), (176, 92, 72))[i % 2]; line(cr, [(x, 424), (x, 480)], 7); rr(cr, x - 34, 476, 68, 190 + 30 * (i % 3), 32); ink(cr, c, 9); [line(cr, [(x - 30, 520 + 46 * j), (x + 30, 506 + 46 * j)], 5, BONE) for j in range(4)]
def s_camara(cr, t, d): tienda(cr); camara(cr, 700, 860, 1.7, -.12 + .1 * math.sin(t * 4), t); boom(cr, "¡CLIC!", 290, 1080, 120, t - .2, BONE, RED)
def s_compra(cr, t, d):
    tienda(cr); musculos(cr, 560, 1330, 1.4, t, expr="feliz", look=(.6, -.3), hl=(-130, -190), hr=(170, -400))
    with at(cr, 850, 730, 1.1, .3 + .06 * math.sin(t * 8)): rr(cr, -52, -160, 104, 320, 50); ink(cr, (150, 62, 56), 11); [line(cr, [(-46, -100 + 60 * j), (46, -122 + 60 * j)], 6, BONE) for j in range(5)]
    vigilancia(cr, t, "TIENDA", "12:56", .3); boom(cr, "¡PILLADO!", 400, 480, 100, t - .75)
def s_barreras(cr, t, d):
    bg(cr, (74, 80, 88)); dots(cr, INK, .25, 300, 1500); n = 10 * ease(t / max(d * .75, .4))
    for i in range(10): x, y = 200 + 170 * (i % 5), 640 + 240 * (i // 5); on = i < n; cr.new_path(); cr.arc(x + (26 if on else 0), y - 40, 40, math.pi, 2 * math.pi); col(cr, INK); cr.set_line_width(26); cr.stroke(); cr.arc(x + (26 if on else 0), y - 40, 40, math.pi, 2 * math.pi); col(cr, GREY); cr.set_line_width(11); cr.stroke(); rr(cr, x - 60, y - 40, 120, 104, 14); ink(cr, (110, 160, 104) if on else GOLD, 9); text(cr, "✓", x, y + 12, 74, "DejaVu Sans", WHITE, 6) if on else (ell(cr, x, y + 10, 12, 12), col(cr, INK), cr.fill())
    plate(cr, "10 BARRERAS", 540, 380, 130, t + 1); plate(cr, "SUPERADAS", 540, 1070, 140, t - .9, OLIVE, WHITE)
def s_charcu(cr, t, d):
    tienda(cr); k = ease(t / .2); musculos(cr, 540, lerp(1330, 1345, k), 1.35, t, expr="susto", look=(0, -.8), **AR); rejas(cr, 120, 960, lerp(-1500, -80, k), lerp(-60, 1270, k), 6, 28); boom(cr, "¡CLONC!", 540, 400, 130, t - .2, BONE, RED)
def s_carcel(cr, t, d): room(cr, (104, 106, 112), (84, 82, 80), 1190, False); musculos(cr, 540, 1320, 1.35, t, traje="preso", expr="triste", hl=(-135, -330), hr=(135, -330)); rejas(cr, 0, 1080, -80, 1300, 6); plate(cr, "5 AÑOS", 540, 390, 190, t - .15, RED, WHITE)
def s_diez(cr, t, d): room(cr, (92, 96, 108), (84, 82, 80), 1190, False); toon(cr, 540, 1320, 1.4, t=t, expr="enfado", look=(0, .1), **AR, **{**JEFE, "traje": "preso"}); rejas(cr, 0, 1080, -80, 1300, 6); plate(cr, "10 AÑOS", 540, 380, 220, t - .1, RED, WHITE)
def s_papeles(cr, t, d):
    bosque(cr, y=1010); bolsa(cr, 540, 1240, 1.7, rot=.02 * math.sin(t * 8)); k = back(t / .3)
    for x, y, r, w in ((205, 740, -.12, 290), (875, 750, .12, 290), (540, 460, .02, 380)): papel(cr, lerp(540, x, k), lerp(1000, y, k), w, 300, r); text(cr, "SU NOMBRE", lerp(540, x, k), lerp(1000, y - 60, k), 62, "Anton", RED, rot=r); [line(cr, [(lerp(540, x, k) - 110, lerp(1000, y + 24 + 42 * i, k)), (lerp(540, x, k) + 100 - 50 * i, lerp(1000, y + 24 + 42 * i, k))], 7, (150, 140, 124)) for i in range(2)]
def s_veredicto(cr, t, d):
    sala(cr); k = (t * 1.6) % 1; toon(cr, 540, 1240, 1.45, t=t, expr="enfado", boca="habla", look=(0, .3), hl=(-150, -250), hr=(190, -330), **JUEZ); estrado(cr, 540, 1000, 860, 420); a = -1.1 if t < .3 else 0.0; martillo(cr, 850, 900, .8, 1.35 + a); boom(cr, "¡TOC!", 890, 480, 100, t - .32)
def s_libre(cr, t, d):
    rays(cr, GOLD, light(GOLD, .2), t); R = np.random.default_rng(8); [(cr.save(), cr.translate(1080 * R.random(), (1300 * R.random() + 380 * t) % 1300), cr.rotate(R.random() * 6 + t * 3), cr.rectangle(-14, -8, 28, 16), ink(cr, (RED, TEAL, OLIVE, NAVY)[i % 4], 4), cr.restore()) for i in range(36)]
    bocata(cr, 540, 1000 - 90 * abs(math.sin(t * 7)), 1.6, .06 * math.sin(t * 7), "feliz", (0, -.2), t, ((-235, -320), (235, -320))); stamp(cr, "ABSUELTO", 540, 1130, 150, t - .35, (70, 120, 76), -.06)
def s_culpable(cr, t, d): rays(cr, RED, dark(RED, .85), t); j = 6 * math.sin(t * 50); tique(cr, 540 + j, 700, 1.45, .03 * math.sin(t * 9), True, t); esposas(cr, 540, 1130, 1.5); stamp(cr, "CULPABLE", 540, 925, 180, t - .64)
def s_nada(cr, t, d): bg(cr, (56, 60, 74)); caja_fuerte(cr, 560, 700, 1.25, ease(t / .35), t, lambda c: (joya(c, 0, 150, .55), line(c, [(-150, 196), (150, 196)], 6, GREY))); text(cr, "?", 560, 640, 260, "Bangers", GOLD, 14, scale=back((t - .4) / .2) if t > .4 else .001)
def s_busca(cr, t, d): bg(cr, (36, 40, 54)); ladron(cr, 400, 1320, 1.35, t=t, look=(math.sin(t * 3), -.1), expr="triste", hl=(-130, -190), hr=(210, -330)); lupa(cr, 760, 740, 1.05, .5, lambda c: text(c, "0", 0, 0, 230, "Bangers", RED, 10)); spot(cr, 540, 780, 560, 620, .55); plate(cr, "SIGUEN SIN APARECER", 540, 380, 116, t - .1)
def s_sus(cr, t, d): rays(cr, TEAL, light(TEAL, .14), t); ladron(cr, 400, 1330, 1.35, t=t, look=(.4, 0), hl=(-130, -190), hr=(230, -330)); rr(cr, 620, 730, 400, 130, 24); ink(cr, RED, 11); text(cr, "SUSCRÍBETE", 820, 796, 80, "Anton", WHITE, maxw=350, scale=1 + .04 * math.sin(t * 9))
def barril(cr, x, y, s=1.0):
    with at(cr, x, y, s): cr.move_to(-120, 0); cr.curve_to(-150, -110, -150, -210, -120, -320); cr.line_to(120, -320); cr.curve_to(150, -210, 150, -110, 120, 0); cr.close_path(); ink(cr, WOOD, 11); [line(cr, [(-134, q), (134, q)], 20, INK) for q in (-60, -258)]; [line(cr, [(-134, q), (134, q)], 9, GREY) for q in (-60, -258)]; ell(cr, 0, -320, 120, 26); ink(cr, light(WOOD, .15), 9); poly(cr, [(0, -214), (14, -186), (42, -196), (32, -164), (56, -146), (22, -136), (6, -108), (-6, -108), (-22, -136), (-56, -146), (-32, -164), (-42, -196), (-14, -186)]); ink(cr, RED, 6)
def s_sirope(cr, t, d):
    room(cr, (150, 128, 100), (104, 82, 66), 1190); [barril(cr, x, y, 1.05 * back((t - .05 * i) / .2) if t > .05 * i else .001) for i, (x, y) in enumerate(((200, 1230), (540, 1230), (880, 1230), (370, 892), (710, 892)))]
    if t > .25:
        k = ease((t - .25) / .9); S_ = (164, 92, 40); ell(cr, 710, 556, 118, 25); ink(cr, S_, 8)
        for q, h in ((-86, 110), (-30, 250), (30, 150), (84, 210)): rr(cr, 710 + q - 20, 560, 40, 24 + h * k, 20); ink(cr, S_, 8); rr(cr, 710 + q - 16, 552, 32, 24, 4); col(cr, S_); cr.fill()
    plate(cr, "SIROPE", 540, 390, 170, t - .3, GOLD)
def s_ofrece(cr, t, d):
    tienda(cr); toon(cr, 330, 1250, 1.25, t=t, traje="vestido", ropa=(96, 104, 142), pelo=(150, 96, 56), expr="feliz", boca="habla", look=(.8, 0), hl=(-120, -190), hr=(230, -380)); estrado(cr, 250, 1070, 800, 330, (132, 100, 72)); tique(cr, 720, 720, .8 * back(t / .25), .1 * math.sin(t * 7)); bubble(cr, "¿QUIERE\nEL TIQUE?", 330, 300, 90, t - .15, (30, 150))
def s_bucle(cr, t, d): s_hook(cr, min(t, .5), d)

PLANOS = {
    "juicio0": [(None, s_hook, "boom boing@.55"), ("diamantes", s_diamantes, "ding pop@.15")],
    "mapa": [(None, s_mapa, "whoosh pop@.35 sello@1.1"), ("Una", s_banda, "boom clac@.1 sello@.9")],
    "millones": [(None, s_cien, "papel ding@.1"), ("Casi", s_porcaja, "whoosh sello@.5")],
    "alarma": [(None, s_alarma, "nota pop@.3")],
    "basura": [(None, s_tira, "whoosh boom@.75"), ("bocadillo", s_bolsa, "pop sello@.4")],
    "tendero": [(None, s_odia, "boing"), ("llama", s_llama, "ding pop@.15")],
    "fiscal": [(None, s_fiscal, "sello pop@.15"), ("ADN", s_adn, "whoosh sello@.2")],
    "cual": [(None, s_cual, "pop pop@.2"), ("jefe", s_jefe, "flash sello@.1"), ("forzudo", s_forz, "flash sello@.1")],
    "giro": [(None, s_cronica, "papel riser"), ("bocadillo", s_nosale, "papel sello@.45")],
    "tique": [(None, s_piso, "whoosh clac@.2"), ("tique", s_tique, "ding boom@.3")],
    "hora": [(None, s_jueves, "papel tictac@.4 sello@.9"), ("Dos", s_dosdias, "whoosh sello@.55")],
    "super": [(None, s_camara, "pop flash@.2"), ("forzudo", s_compra, "clac boom@.75")],
    "ironia": [(None, s_barreras, "clac clac@.4 clac@.8 sello@.9"), ("cayó", s_charcu, "boom sello@.2")],
    "condena": [(None, s_carcel, "clac sello@.15"), ("diez", s_diez, "clac sello@.1"), ("basura", s_papeles, "papel pop@.2")],
    "veredicto": [(None, s_veredicto, "whoosh toc@.3"), ("bocadillo", s_libre, "ding sello@.35"), ("tique", s_culpable, "tictac sello@.64 boom@.68")],
    "botin": [(None, s_nada, "whoosh pop@.4"), ("Casi", s_busca, "nota")],
    "sigue": [(None, s_sus, "pop ding@.2"), ("toneladas", s_sirope, "toc sello@.3")],
    "bucle": [(None, s_ofrece, "pop"), ("Que", s_bucle, "boom")],
}
