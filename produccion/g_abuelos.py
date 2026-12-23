"""Short G4 de GOLPE MAESTRO: ¿por qué unos jubilados pudieron con la cámara acorazada de Londres? (Hatton Garden, Semana Santa de 2015). Estilo VIVO (ESTILO.md).
Hilo visual: el agujero de tres círculos en el muro, visto desde los dos lados. Cada abuelo tiene un color fijo: marrón (el del autobús), granate (el del taladro), verde (el del coche), azul (el de las compras)."""
import golpe as G
from vivo_fondos import *
NAME = "G4_abuelos"; GIRO = "tope"; VIVO = True
CLAVE = {k: "a" for k in "SETENTA AUTOBUS GRATIS LONDRES JOYAS SESENTA TALADRAN CIEN VUELVEN CATORCE MILLONES LIBRAS SUSCRIBETE BARCA ABUELO".split()} | {k: "r" for k in "ACORAZADA SUYO CERRADO ALARMA NO IR MARCHA ROMPE VACIAS ABANDONA NADIE HUELLA ERROR COCHE MICROFONOS ALCANTARILLA".split()}
CANA = (232, 232, 244); PV = (255, 206, 172)
BUS = dict(piel=PV, pelo=CANA, gorro="boina", cg=(120, 96, 80), ropa=(176, 122, 70), bigote=True, pant=(90, 80, 110))
TAL = dict(piel=PV, pelo=CANA, gafas=True, bigote=True, ropa=(180, 46, 70), pant=(70, 60, 110))
COC = dict(piel=PV, pelo=CANA, peinado="calvo", gafas=True, ropa=(50, 150, 120), pant=(90, 80, 70))
COM = dict(piel=(245, 190, 150), pelo=(190, 190, 206), ropa=(50, 110, 220), pant=(60, 60, 80), barba=True)
POLI = dict(gorro="policia", ropa=(40, 70, 160), cg=(30, 46, 120), piel=(250, 196, 156), pelo=(110, 60, 40)); GUARDA = dict(gorro="gorra", cg=(60, 60, 90), ropa=(120, 130, 170), piel=(170, 110, 76), pelo=(40, 30, 34), bigote=True, pant=(50, 54, 90))
TEND = dict(piel=(250, 204, 164), pelo=(210, 110, 50), peinado="rizos", ropa=(255, 170, 40), pant=(80, 70, 120)); c_ = capa

def taladro(cr, x, y, e=1.0, r=0.0, t=0.0):
    with en(cr, x, y, e, r): caja(cr, -150, -76, 250, 150, 28); vol(cr, ROJO, 11); caja(cr, -120, -52, 90, 34, 8); vol(cr, BLANCO, 6); caja(cr, 96, -44, 60, 88, 8); vol(cr, METAL, 9); caja(cr, 152, -34, 210, 68, 6); vol(cr, (200, 210, 230), 10); [linea(cr, [(170 + i * 46 + (t * 160) % 46, -30), (150 + i * 46 + (t * 160) % 46, 30)], 8) for i in range(4)]; caja(cr, 356, -42, 24, 84, 6); vol(cr, AMARILLO, 8); caja(cr, -110, 66, 60, 110, 14); vol(cr, (52, 44, 72), 10)
def puerta_ac(cr, x, y, e=1.0, g=0.0, cara=None, t=0.0):
    """Puerta redonda de cámara acorazada."""
    with en(cr, x, y, e): elipse(cr, 0, 0, 240, 240); vol(cr, (150, 166, 206), 14); [(elipse(cr, 205 * math.cos(TAU * i / 12), 205 * math.sin(TAU * i / 12), 15, 15), vol(cr, AMARILLO, 6)) for i in range(12)]; elipse(cr, 0, 0, 170, 170); vol(cr, (186, 200, 232), 10)
    if cara:
        with en(cr, x, y, e): ojos(cr, 0, -50, 42, cara, (math.sin(t * 2) * .5, 0), t, (186, 200, 232)); boca(cr, 0, 60, 40, cara, t)
    else:
        with en(cr, x, y, e, g): [linea(cr, [(0, 0), (120 * math.cos(TAU * i / 5), 120 * math.sin(TAU * i / 5))], 30) for i in range(5)]; [linea(cr, [(0, 0), (120 * math.cos(TAU * i / 5), 120 * math.sin(TAU * i / 5))], 15, AMARILLO) for i in range(5)]; elipse(cr, 0, 0, 40, 40); vol(cr, AMARILLO, 9)
def bus_dentro(cr, y):
    """Interior de un autobús de dos pisos."""
    grad(cr, 0, H, (200, 40, 56), (240, 90, 80)); cr.rectangle(-W, 0, 3 * W, 200); vol(cr, (255, 236, 200), 10, som=0)
    for i in range(-1, 3): caja(cr, 60 + i * 500, 420, 440, 420, 40); vol(cr, (40, 40, 110), 14, brillo=False)
    cr.rectangle(-W, 900, 3 * W, 36); vol(cr, AMARILLO, 9); cr.rectangle(-W, y, 3 * W, H); vol(cr, (90, 100, 150), 10, som=0, brillo=False); [(caja(cr, i * 180 - 60, y + 60 + 90 * (i % 2), 70, 24, 10), plano(cr, (130, 140, 190))) for i in range(8)]
def bus_vent(cr, t):
    """La calle que pasa por las ventanillas."""
    for i in range(3):
        x0 = 60 + i * 500 - 500
        for q in (0, 500):
            cr.save(); caja(cr, x0 + q + 12, 432, 416, 396, 32); cr.clip()
            for k in range(8): x = (k * 260 - t * 420) % 2080 - 300; h = 160 + (k * 83) % 170; caja(cr, x, 830 - h, 220, 400, 4); vol(cr, ((196, 80, 90), (220, 130, 80), (120, 80, 170))[k % 3], 7); [(caja(cr, x + 34 + a * 90, 860 - h, 50, 60, 4), plano(cr, (255, 226, 120), 5)) for a in range(2)]
            cr.restore()
def barra(cr, x): linea(cr, [(x, -40), (x, 1240)], 38); linea(cr, [(x, -40), (x, 1240)], 22, AMARILLO)
def asiento(cr, x, y): caja(cr, x - 190, y - 420, 380, 420, 50); vol(cr, (50, 80, 200), 12); [(caja(cr, x - 150 + (i % 3) * 110, y - 390 + (i // 3) * 110, 60, 60, 12), plano(cr, (240, 90, 110) if i % 2 else AMARILLO, 0, .7)) for i in range(9)]
def sentado(cr, x, y, e, expr, mira, t, V, **k):
    persona(cr, x, y, e, expr, mira, t, **V, pi=(60, 0), pd=(130, 0), cad=(-20, -150), sombra_=False, **k)
def a_bus(cr, t, d):
    b = 6 * abs(math.sin(t * 7))
    with camara(cr, 1.04 + .05 * ease(t / d), 540, 950, .012 * math.sin(t * 3), 0, b):
        c_(cr, bus_dentro, 1230); bus_vent(cr, t); barra(cr, 80); asiento(cr, 420, 1330); caja(cr, 210, 1290, 420, 70, 24); vol(cr, (40, 64, 170), 11)
        sentado(cr, 430, 1390, 1.35, "picaro" if t % 2.4 < 1.7 else "feliz", (.8 * math.sin(t * 1.4), 0), t, BUS, mi=(60, -250), md=(230, -270), gi="agarra", gd="agarra")
        taladro(cr, 740, 1080 + 4 * math.sin(t * 15), 1.0, -1.15, 0)
def a_sueno(cr, t, d):
    with camara(cr, 1.05 + .04 * ease(t / d), 540, 950):
        c_(cr, bus_dentro, 1230, dx=-40); bus_vent(cr, t); asiento(cr, 300, 1430); sentado(cr, 300, 1470, 1.25, "feliz", (.6, -.8), t, BUS, mi=(-110, -230), md=(190, -460), gd="señala", ad=-1.0)
        k = rebote(t / .35); [(elipse(cr, x, y, r, r * .8), vol(cr, BLANCO, 8, som=.15)) for x, y, r in ((520, 800, 24), (580, 740, 36))]
        with en(cr, 720, 480, k): suave(cr, [(-320, 60), (-300, -180), (-90, -290), (150, -270), (320, -130), (310, 110), (130, 260), (-150, 250)]); vol(cr, BLANCO, 11, som=.1); puerta_ac(cr, 0, 0, .8, t * 2)
def bus_rojo(cr, x, y, e, t):
    """Autobús rojo de dos pisos, de lado."""
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 560); caja(cr, -480, -780, 960, 740, 50); vol(cr, (232, 30, 46), 14, d=.05); [(caja(cr, -440 + i * 176, q, 150, 160, 14), vol(cr, (255, 240, 170) if (i + (q > -500)) % 3 else (150, 220, 255), 9)) for i in range(5) for q in (-720, -390)]; cr.rectangle(-476, -520, 952, 70); vol(cr, BLANCO, 8, som=0); texto(cr, "LONDRES", 0, -484, 58, "golpe", ROJO, borde=0, fondo=0)
        for q in (-300, 300): elipse(cr, q, -44, 80, 80); vol(cr, (52, 44, 72), 12); elipse(cr, q, -44, 34, 34); vol(cr, METAL, 7); linea(cr, [(q + 30 * math.cos(t * 9), -44 + 30 * math.sin(t * 9)), (q - 30 * math.cos(t * 9), -44 - 30 * math.sin(t * 9))], 8)
        cr.save(); caja(cr, 88, -390, 150, 160, 14); cr.clip(); persona(cr, 163, 10, .5, "picaro", (0, 0), t, **BUS, sombra_=False); cr.restore(); caja(cr, 88, -390, 150, 160, 14); plano_borde(cr, 9)
def a_fuera(cr, t, d):
    with camara(cr, 1.05 + .06 * ease(t / d), 560, 980):
        c_(cr, calle_londres, 1230, dx=-50 * t); bus_rojo(cr, lerp(100, 520, ease(t / d)), 1400 + 4 * math.sin(t * 24), 1.05, t)
def a_pase(cr, t, d):
    with camara(cr, 1.05, 540, 900):
        c_(cr, bus_dentro, 1230, dx=30); bus_vent(cr, t); mano(cr, 540, 1240, -TAU / 4, "agarra", PV, 2.6); linea(cr, [(540, 1300), (540, 1700)], 170); linea(cr, [(540, 1300), (540, 1700)], 146, BUS["ropa"])
        with en(cr, 540, lerp(1500, 830, rebote(t / .35)), 1.0, -.04 + .03 * math.sin(t * 4)):
            caja(cr, -380, -250, 760, 480, 36); vol(cr, (70, 150, 240), 14, d=.06); texto(cr, "ABONO JUBILADO", 0, -180, 88, "golpe", BLANCO, maxw=660); caja(cr, -330, -110, 260, 290, 14); vol(cr, (255, 230, 160), 9); cr.save(); caja(cr, -326, -106, 252, 282, 12); cr.clip(); persona(cr, -200, 520, .95, "feliz", (0, 0), 0, piel=(170, 110, 76), pelo=CANA, peinado="rizos", ropa=(250, 120, 160), sombra_=False); cr.restore()
            texto(cr, "GRATIS", 150, -20, 120 * rebote((t - .4) / .25) if t > .4 else .01, "golpe", AMARILLO, giro=-.06); [caja(cr, -30, 70 + i * 44, 330 - 80 * i, 22, 8) or plano(cr, BLANCO, 0, .8) for i in range(2)]
def a_nosuyo(cr, t, d):
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 950):
        c_(cr, bus_dentro, 1230); bus_vent(cr, t); persona(cr, 790, 1400, 1.15, "duda", (-.9, .1), t, **{**POLI, "ropa": (60, 130, 110), "cg": (40, 100, 90)}, mi=(-180, -430), gi="señala", ai=TAU / 2, md=(110, -240)); persona(cr, 280, 1410, 1.15, "chulo", (-.8, -.6), t, **BUS, mi=(-120, -230), md=(180, -400), gd="agarra", ad=-.6); barra(cr, 1000)
        with en(cr, 500, 940, 1, .1): caja(cr, -70, -46, 140, 92, 10); vol(cr, (70, 150, 240), 8)
        [texto(cr, "♪", 130 + 60 * i, 620 - 50 * i - 20 * math.sin(t * 6 + i), 90, "DejaVu Sans", AMARILLO, borde=14, fondo=0) for i in range(2)]
def a_mapa(cr, t, d):
    k = ease(t / 1.2); v = (lerp(4, -1.0, k), lerp(47, 52.6, k), lerp(26, 88, k)); G.mapa(cr, v, ("United Kingdom",), tierra=(255, 214, 120), mar=(40, 160, 230), c=(240, 90, 90)); x, y = G.proj(-.11, 51.52, v); G.pin(cr, x, y, t - .3, 1.5, AMARILLO)
    maestro(cr, 250, 1430, .98, "picaro", (.7, -.6), t, mi=(-120, -230), md=(190, -470), gd="señala", ad=-.9, sombra_=False); rotulo(cr, "LONDRES", 540, 330, 160, "golpe", -.03, (t - .4) / .3); rotulo(cr, "2015", 830, 1290, 120, "golpe", .04, (t - .9) / .3)
def a_calle(cr, t, d):
    k = clamp(t / (d * .45)); h = 640 * rebote(k)
    with camara(cr, 1.05 + .04 * ease(t / d), 540, 980):
        c_(cr, calle_londres, 1230); caja(cr, 170, 560, 740, 690, 10); vol(cr, (130, 40, 110), 13, d=.04); caja(cr, 220, 700, 640, 540, 8); vol(cr, (255, 236, 160), 10, brillo=False); [(poli(cr, [(x - 50, 1060), (x - 26, 1020), (x + 26, 1020), (x + 50, 1060), (x, 1130)]), vol(cr, c, 8)) for x, c in ((340, (120, 230, 255)), (540, (255, 110, 160)), (740, (120, 240, 150)))]
        cr.save(); caja(cr, 222, 702, 636, 536, 6); cr.clip(); caja(cr, 220, 700, 640, h - 100, 4); vol(cr, (160, 170, 200), 9, d=.04); [linea(cr, [(226, 730 + i * 44), (854, 730 + i * 44)], 6, (110, 118, 160)) for i in range(int((h - 130) / 44) + 1)]; cr.restore(); rotulo(cr, "JOYAS", 540, 630, 120, "golpe", 0)
        with en(cr, 540, 980, rebote((t - d * .5) / .25) if t > d * .5 else .001, -.08): caja(cr, -210, -70, 420, 140, 16); vol(cr, BLANCO, 11); texto(cr, "CERRADO", 0, 0, 110, "golpe", ROJO, borde=0, fondo=0)
        persona(cr, 960, 1420, .95, "feliz", (.8, 0), t, **TEND, **paso(t * 9))
def a_banda(cr, t, d):
    with camara(cr, 1.04 + .05 * ease(t / d), 540, 980):
        c_(cr, calle_londres, 1230, dx=20); taladro(cr, 560, 1330, .8, 0, 0)
        for i, (V, x, y, e, ex) in enumerate(((COC, 880, 1370, 1.0, "chulo"), (COM, 200, 1370, 1.05, "picaro"), (TAL, 540, 1420, 1.12, "feliz"))):
            u = 26 * abs(math.sin(t * 5 + i)); persona(cr, x, y, e, ex, (.3 * math.sin(t * 2 + i), 0), t + i, **V, mi=(-140, -250 - (200 + u) * (i == 2)), md=(140, -250 - (190 + u) * (i == 1)), gc=.05 * math.sin(t * 4 + i), codos=(-1 if i == 2 else 1, -1))
def a_tarta(cr, t, d):
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 950):
        c_(cr, sotano, 1230, (90, 110, 190)); persona(cr, 540, 1400, 1.2, "feliz", (0, .3), t, **TAL, mi=(-170, -470), md=(170, -470)); poli(cr, [(466, 690), (614, 690), (540, 480)]); vol(cr, (255, 200, 40), 10); [(elipse(cr, q, r, 13, 13), vol(cr, ROSA, 4)) for q, r in ((520, 650), (566, 640), (540, 580))]; elipse(cr, 540, 478, 26, 26); vol(cr, ROJO, 7)
        caja(cr, 290, 1090, 500, 190, 26); vol(cr, (255, 150, 190), 13); suave(cr, [(284, 1080), (540, 1050), (796, 1080), (790, 1130), (700, 1170), (620, 1120), (540, 1180), (440, 1120), (360, 1170), (290, 1130)]); vol(cr, BLANCO, 10); texto(cr, "67", 540, 1220, 110, "golpe", AMARILLO)
        for x in (420, 540, 660): caja(cr, x - 12, 960, 24, 110, 6); vol(cr, AZUL, 7); halo(cr, x, 930, 90, (255, 220, 90), .8); elipse(cr, x, 930 + 4 * math.sin(t * 20 + x), 15, 24); vol(cr, NARANJA, 5)
        for x, V in ((130, COM), (950, COC)): persona(cr, x, 1400, .95, "feliz", (.6 if x < 540 else -.6, 0), t + x, **V, mi=(-120, -240), md=(120, -240))
        g = np.random.default_rng(4); [(caja(cr, g.uniform(0, W), (g.uniform(0, 1300) + t * 400) % 1300, 22, 14, 3), plano(cr, (ROJO, AMARILLO, VERDE, CIELO)[i % 4], 4)) for i in range(30)]
def hueco(cr):
    """Hueco del ascensor visto de frente: vigas, puertas y cables."""
    grad(cr, 0, H, (30, 24, 70), (60, 50, 120)); caja(cr, 180, -300, 720, 2600, 4); vol(cr, (70, 80, 140), 13, d=.02)
    for i in range(-1, 8): caja(cr, 150, i * 330 - 40, 780, 60, 6); vol(cr, METAL, 10); linea(cr, [(200, i * 330 + 20), (880, i * 330 + 290)], 20); linea(cr, [(200, i * 330 + 20), (880, i * 330 + 290)], 9, (110, 120, 170))
def a_ascensor(cr, t, d):
    with camara(cr, 1.08, 540, 950, .02 * math.sin(t * 3)):
        c_(cr, hueco, dy=-90 * (t / d)); linea(cr, [(650, -300), (650, 2000)], 24); linea(cr, [(650, -300), (650, 2000)], 11, (240, 200, 120)); w = 30 * math.sin(t * 9)
        for i, (V, y) in enumerate(((COM, 560), (TAL, 1010), (COC, 1460))): yy = y - 60 + 90 * t / d; persona(cr, 540 - 10, yy, .72, ("panico", "susto", "agotado")[i], (0, .7), t + i, **V, mi=(158, -290 + w * .5), md=(164, -500 - w * .5), gi="agarra", gd="agarra", ai=0, ad=0, pi=(-50, -30 + w), pd=(50, -30 - w), codos=(1, 1), sombra_=False)
def muro(cr, x=760):
    """Sección gruesa de hormigón a la derecha."""
    caja(cr, x, -60, 700, 1320, 6); vol(cr, (186, 194, 214), 14, d=.03); g = np.random.default_rng(6); [(elipse(cr, x + g.uniform(30, 420), g.uniform(20, 1220), 16, 10), plano(cr, (150, 158, 186), 3)) for _ in range(40)]
def a_taladro(cr, t, d):
    v = 5 * math.sin(t * 70)
    with camara(cr, 1.07, 540, 950, 0, v * .5, 0):
        c_(cr, sotano, 1230); muro(cr, 820); grietas(cr, 830, 950, 200, 9, 3); x = 300 + 50 * ease(t / d); persona(cr, x, 1400, 1.2, "enfado", (.9, .1), t, **TAL, mi=(60, -350 + v), md=(180, -370 + v), gi="agarra", gd="agarra", incl=.14, atras="i"); taladro(cr, x + 220, 950 + v, 1.0, 0, t * 4)
        for i in range(10): f = (t * 2.6 + i / 10) % 1; elipse(cr, 830 - 330 * f, 950 - 240 * math.sin(f * 2.4) * (1 if i % 2 else .4) + 330 * f * f, 20, 15); vol(cr, (200, 206, 224), 6)
    rotulo(cr, "¡RRRRRR!", 540, 340, 170, "golpe", -.04 + .02 * math.sin(t * 50), (t - .1) / .25)
def a_alarma(cr, t, d):
    r = .5 + .5 * math.sin(t * 16)
    with camara(cr, 1.07, 540, 900, 0, 6 * math.sin(t * 60), 0):
        c_(cr, sotano, 1230, (150, 60, 90)); halo(cr, 540, 560, 900, (255, 40, 40), .35 + .45 * r); [(poli(cr, [(540, 560), (540 + 1500 * math.cos(t * 6 + q), 560 + 1500 * math.sin(t * 6 + q)), (540 + 1500 * math.cos(t * 6 + q + .35), 560 + 1500 * math.sin(t * 6 + q + .35))]), col(cr, (255, 120, 90), .35), cr.fill()) for q in (0, TAU / 2)]
        cr.move_to(420, 620); cr.curve_to(420, 400, 660, 400, 660, 620); cr.close_path(); vol(cr, (255, 50 + 60 * r, 50), 13); caja(cr, 390, 610, 300, 60, 12); vol(cr, METAL, 11); tiembla(cr, 540, 560, 210, -.6, .3); tiembla(cr, 540, 560, 210, TAU / 2 - .3, TAU / 2 + .6)
        for x, V in ((230, COM), (850, TAL), (540, COC)): persona(cr, x, 1410, 1.05, "panico", (.2, -.9), t + x, **V, mi=(-150, -540), md=(150, -540), codos=(-1, 1))
def comisaria(cr, t): c_(cr, oficina, 1230, (70, 120, 220))
def mesa(cr, y=1180): caja(cr, 60, y, 960, 60, 12); vol(cr, (190, 116, 60), 11); caja(cr, 110, y + 56, 860, 300, 6); vol(cr, (160, 90, 50), 11)
def telefono(cr, x, y, e, t):
    with en(cr, x, y, e, .06 * math.sin(t * 60)): suave(cr, [(-110, 60), (-80, -40), (80, -40), (110, 60)]); vol(cr, ROJO, 10); elipse(cr, 0, 12, 38, 34); vol(cr, BLANCO, 7); cr.new_path(); suave(cr, [(-130, -50), (-90, -100), (90, -100), (130, -50), (80, -40), (60, -66), (-60, -66), (-80, -40)]); vol(cr, ROJO, 10)
def a_aviso(cr, t, d):
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 950):
        comisaria(cr, t); persona(cr, 480, 1420, 1.25, "duda", (.8, .5), t, **POLI, mi=(-160, -330), md=(170, -330)); mesa(cr); telefono(cr, 800, 1130, 1.2, t); tiembla(cr, 800, 1100, 170, -1.2, -.4)
    rotulo(cr, "¡ALARMA!", 540, 340, 160, "golpe", -.04, (t - .15) / .25)
def a_dona(cr, t, d):
    k = clamp((t - .1) / .25)
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 950):
        comisaria(cr, t); persona(cr, 400, 1420, 1.25, "chulo", (.2, -.2), t, **POLI, mi=(-160, -330), md=(110, -420), gd="agarra", ad=-2.2, incl=-.08, gc=-.05); mesa(cr); elipse(cr, 530, 890, 66, 66); vol(cr, (240, 170, 90), 10); elipse(cr, 530, 884, 56, 52); vol(cr, ROSA, 6); elipse(cr, 530, 888, 20, 20); vol(cr, (130, 80, 50), 6)
        with en(cr, 760, 1080, 1.0, .05): caja(cr, -170, -110, 340, 210, 10); vol(cr, BLANCO, 10); texto(cr, "AVISO", 0, -60, 70, "golpe", (60, 50, 100), borde=0, fondo=0); 
        with en(cr, 760, 1110, lerp(2.4, 1, ease(k)) if t > .1 else .001, -.12): caja(cr, -150, -56, 300, 112, 12); plano_borde(cr, 20); caja(cr, -150, -56, 300, 112, 12); col(cr, ROJO); cr.set_line_width(12); cr.stroke(); texto(cr, "NO IR", 0, 0, 100, "golpe", ROJO, borde=8, fondo=0)
def portal(cr, y):
    """Portal de madera del edificio, de noche, cerrado con candado."""
    calle_londres(cr, y, False); caja(cr, 420, 420, 560, 820, 10); vol(cr, (190, 80, 70), 13, d=.05); caja(cr, 490, 540, 420, 700, 8); vol(cr, (40, 110, 100), 13); [(caja(cr, 520 + a * 190, 580 + b * 320, 170, 270, 8), vol(cr, (56, 140, 124), 9)) for a in range(2) for b in range(2)]; linea(cr, [(700, 540), (700, 1236)], 9); rotulo(cr, "88", 700, 480, 90, "golpe", 0)
def candado(cr, x, y, e=1.0): 
    with en(cr, x, y, e): cr.new_path(); cr.arc(0, -40, 44, TAU / 2, TAU); plano_borde(cr, 34); cr.new_path(); cr.arc(0, -40, 44, TAU / 2, TAU); col(cr, METAL); cr.set_line_width(18); cr.stroke(); caja(cr, -70, -44, 140, 116, 16); vol(cr, AMARILLO, 10); elipse(cr, 0, 4, 14, 16); plano(cr, INK); caja(cr, -7, 8, 14, 34, 4); plano(cr, INK)
def a_vigila(cr, t, d):
    s = math.sin(t * 2.6)
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 950):
        c_(cr, portal, 1230); persona(cr, 270, 1410, 1.2, "duda" if t < d * .6 else "normal", (.9, -.1 + .3 * s), t, **GUARDA, mi=(-130, -230), md=(170, -380), gd="agarra", ad=.1 * s)
        with en(cr, 500, 950, 1, .12 * s): poli(cr, [(30, -20), (520, -170), (520, 190), (30, 30)]); col(cr, (255, 246, 160), .45); cr.fill(); caja(cr, -50, -26, 90, 56, 10); vol(cr, (52, 44, 72), 9)
        candado(cr, 700, 930, 1.15)
    rotulo(cr, "CERRADO", 540, 330, 130, "golpe", -.03, (t - .8) / .25)
def a_semarcha(cr, t, d):
    v = 6 * math.sin(t * 60)
    with camara(cr, 1.05, 540, 950):
        c_(cr, subsuelo, 760); 
        with en(cr, 620, 764, .62): caja(cr, -560, -760, 1120, 766, 8); vol(cr, (196, 80, 70), 13, d=.05); [(caja(cr, -500 + a * 220, -700 + b * 200, 140, 140, 6), vol(cr, (60, 70, 150), 8)) for a in range(5) for b in range(2)]; caja(cr, -90, -260, 180, 266, 8); vol(cr, (40, 110, 100), 10)
        x = lerp(420, -60, t / d); persona(cr, x, 770, .52, "feliz", (-.9, 0), t, **GUARDA, flip=True, **paso(t * 10)); caja(cr, 150, 930, 800, 440, 16); vol(cr, (60, 100, 130), 13, brillo=False); halo(cr, 540, 1000, 420, (255, 240, 160), .6); caja(cr, 690, 930, 90, 440, 4); vol(cr, (186, 194, 214), 10)
        persona(cr, 400 + v * .4, 1360, .56, "enfado", (1, 0), t, **TAL, mi=(50, -340), md=(170, -360), gi="agarra", gd="agarra", atras="i"); taladro(cr, 510 + v, 1160, .48, 0, t * 4); persona(cr, 250, 1360, .5, "picaro", (.4, -1), t, **COM, mi=(-110, -240), md=(80, -500), gd="señala", ad=-1.6)
def agujero(cr, x, y, e=1.0, dentro=None):
    """Los tres círculos solapados del muro."""
    with en(cr, x, y, e):
        f = lambda r: [elipse(cr, q, 0, r, r) for q in (-150, 0, 150)]
        f(146); col(cr, INK); cr.fill(); f(132); col(cr, (120, 128, 160)); cr.fill(); cr.save(); f(112); cr.clip(); col(cr, (40, 26, 66)); cr.paint(); dentro(cr) if dentro else None; cr.restore()
def interior(cr): cr.rectangle(-300, -150, 600, 300); vol(cr, (166, 182, 216), 0); [(caja(cr, -290 + i * 98, -130 + j * 90, 90, 82, 6), vol(cr, (190, 204, 232), 6), elipse(cr, -216 + i * 98, -90 + j * 90, 8, 8), vol(cr, AMARILLO, 3)) for i in range(6) for j in range(3)]
def hormigon(cr, y):
    grad(cr, 0, H, (150, 158, 186), (200, 206, 224)); g = np.random.default_rng(9); [(elipse(cr, g.uniform(-60, W + 60), g.uniform(0, y), 18, 12), plano(cr, (150, 158, 186), 4)) for _ in range(70)]; [linea(cr, [(-W, q), (2 * W, q)], 6, (140, 148, 180)) for q in (330, 700, 1050)]
    cr.rectangle(-W, y, 3 * W, H); vol(cr, (110, 112, 150), 11, som=0, brillo=False)
def a_agujero(cr, t, d):
    with camara(cr, 1.04 + .14 * ease(t / d), 540, 760):
        c_(cr, hormigon, 1230); grietas(cr, 540, 760, 480, 13, 4); agujero(cr, 540, 760, 1.35, interior)
        for x, V in ((230, COM), (850, TAL)): persona(cr, x, 1560, 1.05, "susto" if t > .5 else "feliz", (.6 if x < 540 else -.6, -.8), t + x, **V, mi=(-140, -250), md=(140, -250), sombra_=False)
    rotulo(cr, "¡ACERO!", 540, 350, 160, "golpe", -.04, (t - .6) / .25)
def armario(cr, x, y, e, t, cara): 
    with en(cr, x, y, e):
        caja(cr, -230, -820, 460, 820, 14); vol(cr, (166, 182, 216), 14, d=.05); [(caja(cr, -200 + i * 102, -780 + j * 92, 92, 82, 6), vol(cr, (190, 204, 232), 6), elipse(cr, -124 + i * 102, -740 + j * 92, 8, 8), vol(cr, AMARILLO, 3)) for i in range(4) for j in range(8) if not (1 <= j <= 4)]; ojos(cr, 0, -560, 60, cara, (-.8, .1), t, (166, 182, 216)); boca(cr, 0, -400, 54, cara, t)
def a_empujan(cr, t, d):
    v = 7 * math.sin(t * 40)
    with camara(cr, 1.06, 540, 950):
        c_(cr, sotano, 1230, (90, 110, 190)); armario(cr, 800, 1370, 1.0, t, "chulo")
        for i, (V, x) in enumerate(((COM, 170), (TAL, 400))): persona(cr, x + v * .5, 1420 - 20 * (1 - i), 1.1, "enfado", (1, 0), t + i, **V, mi=(150, -400), md=(180 , -330), ai=-.2, ad=-.1, incl=.3, pi=(-150, 0), pd=(-20, 0), atras="i")
        gotas(cr, 420, 700, t, 3, 1.2)
def maquina(cr, x, y, e, r=0.0, c=(60, 180, 90)):
    """Bomba hidráulica."""
    with en(cr, x, y, e, r): caja(cr, -130, -110, 260, 110, 18); vol(cr, c, 11); caja(cr, -90, -220, 80, 120, 10); vol(cr, METAL, 9); linea(cr, [(20, -110), (130, -260)], 34); linea(cr, [(20, -110), (130, -260)], 18, ROJO); elipse(cr, 60, -56, 34, 34); vol(cr, BLANCO, 7); linea(cr, [(60, -56), (78, -74)], 6, ROJO)
def a_rompe(cr, t, d):
    k = t > .12; q = t - .12; g = np.random.default_rng(3)
    with camara(cr, 1.07, 540, 950, 0, 14 * math.sin(t * 60) * math.exp(-q * 4) if k else 0, 0):
        c_(cr, sotano, 1230, (90, 110, 190)); armario(cr, 880, 1300, .8, t, "feliz"); maquina(cr, 480, 1380, 1.5, 0 if not k else -.12)
        if k:
            for i in range(14): a = -TAU / 4 + g.uniform(-1.4, 1.4); v = g.uniform(400, 950); x, y = 480 + math.cos(a) * v * q, 1180 + math.sin(a) * v * q + 700 * q * q; elipse(cr, x, y, 26, 26); vol(cr, (METAL, AMARILLO, (60, 180, 90))[i % 3], 7); elipse(cr, x, y, 9, 9); plano(cr, INK)
            [(elipse(cr, 480 + 110 * math.cos(i * 1.1), 1090 - 150 * clamp(q * 1.4) + 60 * math.sin(i * 1.7), 80, 66), vol(cr, (120, 116, 150), 8)) for i in range(6)]
        persona(cr, 200, 1420, 1.1, "panico" if k else "enfado", (.9, .2), t, **TAL, mi=(-150, -540), md=(150, -540), codos=(-1, 1))
    rotulo(cr, "¡CRAC!", 540, 340, 190, "golpe", -.05, (t - .12) / .2)
def a_vacias(cr, t, d):
    with camara(cr, 1.05, 540, 980):
        c_(cr, calle_londres, 1230, dx=30 * t)
        for i, (V, x) in enumerate(((TAL, 780), (COM, 500), (COC, 220))): persona(cr, x - 70 * t, 1410 - 16 * i, 1.05, "agotado", (-.5, .6), t + i, **V, flip=True, cc=(0, 8), **{**paso(t * 6 + i, 60, 30), "mi": (-70, -200), "md": (90, -200)})
    rotulo(cr, "0 LIBRAS", 540, 340, 150, "golpe", -.03, (t - .3) / .3)
def parada(cr, x, y, e=1.0):
    with en(cr, x, y, e): linea(cr, [(0, 0), (0, -700)], 36); linea(cr, [(0, 0), (0, -700)], 20, METAL); elipse(cr, 0, -760, 110, 110); vol(cr, ROJO, 12); elipse(cr, 0, -760, 78, 78); vol(cr, BLANCO, 8, som=.1); caja(cr, -124, -792, 248, 64, 8); vol(cr, (40, 60, 150), 9); texto(cr, "BUS", 0, -760, 60, "golpe", BLANCO, borde=0, fondo=0)
def a_abandona(cr, t, d):
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 980):
        c_(cr, calle_londres, 1230, dx=-20); parada(cr, 840, 1330, 1.0); persona(cr, 420, 1410, 1.2, "enfado", (.3, 0), t, **BUS, mi=(-140, -230), md=(170, -540 - 20 * math.sin(t * 12)), gd="abierta", ad=-1.2, codos=(1, 1)); bocadillo(cr, "¡YO ME VOY!", 410, 520, 100, (t - .15) / .25, (0, 170))
def ferreteria(cr, y):
    """Ferretería: estantes con herramientas de colores."""
    grad(cr, 0, y, (40, 130, 200), (90, 190, 240)); g = np.random.default_rng(2)
    for j in range(4):
        yy = 420 + j * 210
        for i in range(8): x = 60 + i * 140; c = (ROJO, AMARILLO, VERDE, NARANJA, MORADO)[(i * 2 + j) % 5]; h = 80 + (i * 37 + j * 23) % 70; (caja(cr, x - 40, yy - h, 80, h, 10) if (i + j) % 3 else elipse(cr, x, yy - 46, 44, 44)); vol(cr, c, 8)
        caja(cr, -80, yy, 1240, 34, 6); vol(cr, (190, 116, 60), 9)
    cr.rectangle(-W, y, 3 * W, H); vol(cr, (240, 226, 190), 10, som=0, brillo=False); damas(cr, y, (250, 236, 200), (240, 170, 90))
def a_tienda(cr, t, d):
    with camara(cr, 1.05 + .04 * ease(t / d), 540, 950):
        c_(cr, ferreteria, 1230); persona(cr, 800, 1390, 1.1, "feliz", (-.7, 0), t, **TEND, mi=(-170, -400), md=(130, -240)); persona(cr, 260, 1410, 1.15, "picaro", (.8, 0), t, **COM, mi=(-120, -230), md=(180, -430), gd="señala", ad=0); maquina(cr, 540, 1330 - 12 * abs(math.sin(t * 7)), 1.15, 0, (50, 140, 250))
def a_precio(cr, t, d):
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 950):
        c_(cr, ferreteria, 1230, dx=20); maquina(cr, 560, 1300, 2.2, .03 * math.sin(t * 8), (50, 140, 250))
        with en(cr, 640, 640, rebote(t / .25), .1 + .05 * math.sin(t * 7)): linea(cr, [(-190, 0), (-260, 190)], 8); poli(cr, [(-230, 0), (-150, -120), (270, -120), (270, 120), (-150, 120)]); vol(cr, AMARILLO, 13); elipse(cr, -170, 0, 20, 20); vol(cr, BLANCO, 7); texto(cr, "96 £", 60, 0, 190, "golpe", ROJO, borde=0, fondo=0)
        persona(cr, 170, 1420, .95, "feliz", (.7, -.4), t, **COM, mi=(-120, -240), md=(150, -480))
def a_noches(cr, t, d):
    n = t / d * 2.2; f = n % 1; dia = .5 + .5 * math.cos(n * TAU)
    with camara(cr, 1.05, 540, 950):
        c_(cr, calle_londres, 1230, True, False); a = math.pi * (1 + f); x, y = 540 + 430 * math.cos(a), 760 + 480 * math.sin(a); halo(cr, x, y, 260, (255, 240, 170), .9); elipse(cr, x, y, 86, 86); vol(cr, (255, 246, 196), 9); elipse(cr, x + 34, y - 14, 18, 18); plano(cr, (226, 210, 160)); maestro(cr, 540, 1420, 1.05, "picaro", (math.cos(a), math.sin(a)), t, mi=(-150, -230), md=(170, -520), gd="señala", ad=-1.3, codos=(1, 1))
    rotulo(cr, f"NOCHE {min(3, 1 + int(n))}", 540, 330, 160, "golpe", -.03, t / .2)
def a_vuelven(cr, t, d):
    x = lerp(-150, 0, ease(t / d))
    with camara(cr, 1.05, 540, 980):
        c_(cr, sotano, 1230, dx=-40 * t)
        for i, (V, q) in enumerate(((TAL, 800), (COM, 430))): persona(cr, x + q, 1410, 1.12, ("feliz", "picaro")[i], (.8, 0), t + i, **V, **{**paso(t * 8 + i, 80, 44), "mi": (-100, -230), "md": (130, -300)})
        maquina(cr, x + 590, 1180, .8, .05 * math.sin(t * 16), (50, 140, 250))
def a_polilla(cr, t, d):
    def den(cr):
        interior(cr); cr.rectangle(-300, -150, 600, 300); col(cr, (30, 16, 60), .72); cr.fill(); [ojos(cr, q, 0, 30, "feliz" if t > .7 else "picaro", (math.sin(t * 3), 0), t, (60, 50, 90)) for q in (-120, 130)]
    with camara(cr, 1.05 + .08 * ease(t / d), 540, 800):
        c_(cr, hormigon, 1230, dx=20); grietas(cr, 540, 760, 480, 13, 4); agujero(cr, 540, 760, 1.35, den); [linea(cr, [(200, 600), (330 + 60 * i, 560 + 10 * i)], 5, BLANCO, .8) for i in range(4)]; [linea(cr, [(200 + 40 * i, 598 - 10 * i), (230 + 34 * i, 640 - 6 * i), (300 + 20 * i, 660 - 12 * i)], 4, BLANCO, .7, curva=True) for i in range(4)]
        y = 900 + 50 * math.sin(t * 2.4); linea(cr, [(860, 500), (860, y)], 5, BLANCO); elipse(cr, 860, y + 34, 36, 40); vol(cr, MORADO, 8); [linea(cr, [(860 + s * 26, y + 26 + 12 * i), (860 + s * 64, y + 6 + 22 * i), (860 + s * 60, y + 34 + 24 * i)], 7) for s in (-1, 1) for i in range(3)]; ojos(cr, 860, y + 30, 14, "duda", (-1, 0), t, MORADO)
        maestro(cr, 300, 1440, .9, "susto", (.5, -.8), t, mi=(-120, -240), md=(160, -480), gd="señala", ad=-1.0)
def joya(cr, x, y, e, r, c):
    with en(cr, x, y, e, r): poli(cr, [(-60, -14), (-32, -54), (32, -54), (60, -14), (0, 62)]); vol(cr, c, 9); linea(cr, [(-58, -14), (58, -14)], 6); linea(cr, [(-22, -52), (0, 56), (22, -52)], 5)
JC = ((120, 230, 255), (255, 110, 160), (120, 240, 150), (255, 220, 70), (200, 140, 255))
def a_cajas(cr, t, d):
    n = int(73 * ease(t / (d * .8))); g = np.random.default_rng(6)
    with camara(cr, 1.05 + .04 * ease(t / d), 540, 950):
        c_(cr, boveda, 1230, (70, 96, 190), True, 6 * (n // 6))
        for i in range(10): f = (t * 1.3 + i / 10) % 1; x0, y0 = 120 + (i * 331) % 860, 420 + (i * 173) % 560; joya(cr, x0 + 60 * f, y0 - 160 * math.sin(f * 2.6) + 460 * f * f, .7, f * 5, JC[i % 5])
        persona(cr, 540, 1410, 1.15, "feliz", (math.sin(t * 5), -.3), t, **COM, mi=(-180, -540 + 30 * math.sin(t * 14)), md=(180, -540 - 30 * math.sin(t * 14)), codos=(-1, 1))
    rotulo(cr, f"{n} CAJAS", 540, 330, 160, "golpe", -.03, t / .25)
def a_joyas(cr, t, d):
    g = np.random.default_rng(8); k = ease(t / .5)
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 950):
        c_(cr, boveda, 1230, (150, 60, 160), True, 40)
        for x, V in ((210, TAL), (870, COC)): persona(cr, x, 1330, 1.05, "feliz", (.5 if x < 540 else -.5, .4), t + x, **V, mi=(-150, -540), md=(150, -540), codos=(-1, 1))
        for i in range(70): j = i / 70; x = 540 + g.uniform(-1, 1) * 480 * (1 - j * .8); y = 1420 - 470 * j * k; (joya(cr, x, y, .85, g.uniform(-1, 1), JC[i % 5]) if i % 3 else (elipse(cr, x, y, 40, 34), vol(cr, AMARILLO, 8)))
        for i in range(5): f = (t * 1.5 + i / 5) % 1; x, y = 200 + i * 170, 900 + (i % 2) * 130; r = 46 * math.sin(f * math.pi); poli(cr, [(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)]); plano(cr, BLANCO)
    rotulo(cr, "14 MILLONES £", 540, 340, 140, "golpe", -.03, (t - .1) / .3, maxw=860)
def cubo(cr, x, y, e, r=0.0, t=0.0):
    """Cubo de basura con ruedas lleno de joyas."""
    with en(cr, x, y, e, r):
        sombra(cr, 0, 4, 200); [joya(cr, -100 + i * 50, -440 - 26 * (i % 2), .8, .4 * (-1) ** i, JC[i % 5]) for i in range(5)]; elipse(cr, 110, -36, 40, 40); vol(cr, (52, 44, 72), 9); poli(cr, [(-150, -420), (150, -420), (120, -20), (-120, -20)]); vol(cr, (50, 160, 80), 12); caja(cr, -168, -440, 336, 44, 10); vol(cr, (40, 130, 70), 10); [linea(cr, [(q, -370), (q * .85, -70)], 8, (36, 120, 60)) for q in (-70, 0, 70)]
        with en(cr, -190, -470, 1, -.9): caja(cr, -30, -190, 40, 200, 10); vol(cr, (40, 130, 70), 9)
def a_cubo(cr, t, d):
    x = lerp(-60, 300, t / d)
    with camara(cr, 1.05, 540, 980):
        c_(cr, calle_londres, 1230, dx=-40 * t)
        for V, q, y in ((COC, 480, 1340), (TAL, 0, 1420)): w = paso(t * 10 + q, 90, 50, False); persona(cr, x + q, y, 1.08, "feliz", (.8, 0), t + q, **V, mi=(120, -340), md=(170, -350), gi="agarra", gd="agarra", incl=.14, atras="i", **w); cubo(cr, x + q + 330, y, .82, .1 + .03 * math.sin(t * 18), t)
def a_lupa(cr, t, d):
    x = 540 + 210 * math.sin(t * 2.4)
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 900):
        c_(cr, boveda, 1230, (70, 96, 190), True, 36); persona(cr, 540, 1420, 1.2, "duda", (math.cos(t * 2.4), 0), t, **POLI, bigote=True, mi=(-140, -240), md=(170 + 40 * math.sin(t * 2.4), -400), gd="agarra", ad=-1.0)
        with en(cr, 800 + 48 * math.sin(t * 2.4), 800, 1.3): linea(cr, [(-50, 60), (-80, 130)], 40); linea(cr, [(-50, 60), (-80, 130)], 22, (190, 110, 60)); elipse(cr, 0, 0, 90, 90); vol(cr, (200, 240, 255), 0); texto(cr, "0", 0, 0, 120, "golpe", ROJO, borde=0, fondo=0); elipse(cr, 0, 0, 90, 90); plano_borde(cr, 34); elipse(cr, 0, 0, 90, 90); col(cr, AMARILLO); cr.set_line_width(16); cr.stroke()
    rotulo(cr, "0 HUELLAS", 540, 340, 150, "golpe", -.03, (t - .2) / .25)
def a_libro(cr, t, d):
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 950):
        c_(cr, dormitorio, 1230, True, (60, 140, 160)); persona(cr, 540, 1430, 1.3, "duda" if t % 1.6 < 1 else "feliz", (.1, .9), t, **COM, mi=(-170, -350), md=(170, -350), codos=(1, -1))
        with en(cr, 540, 1080, 1.0, .03 * math.sin(t * 5)): caja(cr, -270, -190, 540, 380, 14); vol(cr, (255, 206, 30), 14, d=.05); linea(cr, [(0, -186), (0, 186)], 10); texto(cr, "FORENSE", 0, -100, 110, "golpe", BLANCO, maxw=480); texto(cr, "PARA TORPES", 0, 30, 92, "golpe", ROJO, borde=10, fondo=0, maxw=370); [linea(cr, [(-200 + i * 40, 130), (-190 + i * 40, 110)], 8, INK) for i in range(11)]
        [mano(cr, x, 1090, a, "agarra", COM["piel"], 1.3) for x, a in ((270, 0), (810, TAU / 2))]
def a_error(cr, t, d):
    with camara(cr, 1.05 + .08 * ease(t / d), 540, 950):
        c_(cr, calle_londres, 1230, dx=-20); persona(cr, 540, 1410, 1.3, "chulo" if t < .5 else "susto", (math.sin(t * 4), 0), t, **COC, mi=(-140, -230), md=(150, -470), gd="agarra", ad=-1.2)
        with en(cr, 748, 740, .9, .3 * math.sin(t * 9)): elipse(cr, 0, 0, 34, 34); plano_borde(cr, 24); elipse(cr, 0, 0, 34, 34); col(cr, AMARILLO); cr.set_line_width(11); cr.stroke(); caja(cr, -30, 40, 60, 110, 14); vol(cr, (52, 44, 72), 9); elipse(cr, 0, 80, 12, 12); vol(cr, ROJO, 4)
def a_coche(cr, t, d):
    x = lerp(-260, 500, ease(t / .6)); f = (t * 5) % 1
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 980):
        c_(cr, calle_londres, 1230); auto(cr, x, 1400, 1.75, (246, 248, 255), t * (t < .6), techo=(50, 46, 70))
        for i, (q, r, ex) in enumerate(((210, 700, 1), (870, 640, -1), (540, 560, 1))): camaravig(cr, q, r, 1.15, .45, t > .4, t + i, ex); (halo(cr, q + ex * 110, r + 40, 190 * (1 - f), BLANCO, .9) if t > .6 and int(t * 5) % 3 == i else None)
        flecha(cr, 860, 930, 720, 1090, .3, 46, k=ease((t - .7) / .3))
def a_micro(cr, t, d):
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 950):
        comisaria(cr, t); persona(cr, 400, 1420, 1.25, "feliz" if t > .8 else "duda", (.6, .1), t, **{**POLI, "gorro": None}, mi=(-150, -330), md=(150, -330)); cr.new_path(); cr.arc(404, 800, 158, TAU / 2 + .1, TAU - .1); plano_borde(cr, 40); cr.new_path(); cr.arc(404, 800, 158, TAU / 2 + .1, TAU - .1); col(cr, ROJO); cr.set_line_width(22); cr.stroke(); [(caja(cr, 404 + s * 150 - 34, 770, 68, 110, 24), vol(cr, ROJO, 10)) for s in (-1, 1)]
        mesa(cr); caja(cr, 600, 960, 360, 226, 18); vol(cr, (80, 84, 130), 12); [(elipse(cr, 690 + i * 180, 1050, 56, 56), vol(cr, (200, 206, 224), 9), linea(cr, [(690 + i * 180 + 40 * math.cos(t * 6 + q), 1050 + 40 * math.sin(t * 6 + q)) for q in (0, TAU / 2)], 9)) for i in range(2)]; [caja(cr, 640 + i * 34, 1160 - 34 * abs(math.sin(t * 9 + i)), 22, 34 * abs(math.sin(t * 9 + i)) + 4, 3) or plano(cr, VERDE, 3) for i in range(9)]
def pub(cr, y):
    """Pub inglés: madera, botellas y lámparas."""
    grad(cr, 0, y, (110, 40, 50), (170, 80, 60)); [(caja(cr, i * 150 - 40, 300, 140, y - 300, 4), vol(cr, (150, 78, 50), 8, d=.05)) for i in range(-1, 9)]
    for j in range(2): caja(cr, 80, 560 + j * 200, 920, 30, 6); vol(cr, (110, 60, 44), 9); [(caja(cr, 120 + i * 96, 450 + j * 200, 50, 110, 12), vol(cr, (VERDE, NARANJA, ROJO, CIELO, AMARILLO)[(i + j) % 5], 7), caja(cr, 135 + i * 96, 416 + j * 200, 20, 44, 5), vol(cr, (240, 220, 180), 5)) for i in range(9)]
    for x in (250, 830): linea(cr, [(x, -20), (x, 220)], 8); halo(cr, x, 290, 330, (255, 220, 130), .7); poli(cr, [(x - 80, 290), (x - 40, 210), (x + 40, 210), (x + 80, 290)]); vol(cr, (40, 140, 100), 9)
    cr.rectangle(-W, y, 3 * W, H); vol(cr, (120, 70, 70), 10, som=0, brillo=False)
def pinta(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): poli(cr, [(-46, -140), (46, -140), (36, 0), (-36, 0)]); vol(cr, (255, 180, 40), 9); suave(cr, [(-56, -130), (-50, -170), (0, -186), (50, -170), (56, -130), (0, -118)]); vol(cr, BLANCO, 8)
def a_pub(cr, t, d):
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 950):
        c_(cr, pub, 1230); g = abs(math.sin(t * 7))
        persona(cr, 260, 1400, 1.15, "feliz", (.8, 0), t, **TAL, mi=(-130, -260), md=(170, -400 - 60 * g), codos=(1, 1)); persona(cr, 820, 1400, 1.15, "feliz", (-.8, 0), t + 1, **COC, mi=(-150, -300), md=(150, -300 - 50 * g)); caja(cr, 180, 1150, 720, 54, 14); vol(cr, (190, 116, 60), 11); caja(cr, 500, 1200, 80, 300, 8); vol(cr, (160, 90, 50), 10); pinta(cr, 400, 1152, .9); pinta(cr, 700, 1152, .9)
        with en(cr, 545, 1150, 1.1): caja(cr, -44, -60, 88, 60, 10); vol(cr, (200, 90, 60), 8); linea(cr, [(0, -60), (0, -150)], 14, VERDE); elipse(cr, 0, -180, 40, 52); vol(cr, (60, 60, 90), 9); [linea(cr, [(-34, -200 + i * 20), (34, -200 + i * 20)], 5, METAL) for i in range(3)]
        bocadillo(cr, "¡FUIMOS NOSOTROS!", 500, 480, 88, (t - .1) / .25, (-150, 170)); flecha(cr, 760, 860, 620, 960, .3, 34, k=ease((t - .4) / .3))
def a_genios(cr, t, d):
    with camara(cr, 1.04 + .06 * ease(t / d), 540, 950):
        c_(cr, boveda, 1230, (70, 96, 190), True, 60)
        for i, (V, x) in enumerate(((COM, 190), (COC, 890), (TAL, 540))):
            persona(cr, x, 1360 + 60 * (i == 2), 1.05, "duda" if t > .5 else "chulo", (0, -.7), t + i, **V, mi=(-120, -240), md=(120, -240))
            f = max(0, t - .4 - .1 * i)
            with en(cr, x, 640 + 60 * (i == 2) + 900 * f * f, .62, f * 3 * (-1) ** i): poli(cr, [(-88, 40), (-106, -62), (-52, -22), (0, -78), (52, -22), (106, -62), (88, 40)]); vol(cr, AMARILLO, 13)
def a_mirar(cr, t, d):
    def den(cr): interior(cr); halo(cr, 0, 0, 340, (255, 240, 150), .6); persona(cr, 0, 420, .72, "picaro", (0, 0), t, **TAL, sombra_=False)
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 900):
        c_(cr, hormigon, 1230); grietas(cr, 540, 720, 450, 13, 4); agujero(cr, 540, 720, 1.2, den); persona(cr, 220, 1420, 1.0, "normal", (-.9, 0), t, **GUARDA, flip=False, mi=(-130, -240), md=(130, -240)); persona(cr, 860, 1420, 1.0, "chulo", (.9, -.2), t, **POLI, mi=(-130, -240), md=(130, -240)); flecha(cr, 540, 1190, 540, 960, .25, 46, k=ease((t - .15) / .35))
def a_barca(cr, t, d):
    o = .04 * math.sin(t * 2.2)
    with camara(cr, 1.07, 540, 950, o, 0, 8 * math.sin(t * 2.6)):
        c_(cr, tunel, 1180, (84, 84, 220)); L = [dict(ropa=(90, 90, 120), piel=PIEL, pelo=(70, 40, 40)), dict(ropa=(240, 240, 250), piel=(240, 180, 140), pelo=(30, 24, 40), gafas=True), dict(ropa=(255, 200, 60), piel=PIEL, pelo=(150, 80, 40), bigote=True)]
        cr.save(); cr.rectangle(-W, -H, 3 * W, H + 1250); cr.clip()
        for i, V in enumerate(L): persona(cr, 290 + i * 250, 1440, .95, ("feliz", "picaro", "feliz")[i], (.7, 0), t + i, **V, mi=(-110, -300), md=(110, -300), sombra_=False)
        cr.restore(); suave(cr, [(60, 1160), (130, 1120), (540, 1170), (950, 1120), (1020, 1160), (960, 1330), (540, 1370), (120, 1330)]); vol(cr, (255, 120, 30), 15, d=.16); [linea(cr, [(180 + i * 180, 1210), (184 + i * 180, 1310)], 10, osc((255, 120, 30), .4)) for i in range(5)]; [fajo_(cr, 300 + i * 160, 1120 - 20 * (i % 2), .2 * (-1) ** i, 1.0) for i in range(4)]
        for i in range(6): f = (t * .9 + i / 6) % 1; linea(cr, [(1080 - 1300 * f + i * 40, 1400 + (i % 3) * 50), (1180 - 1300 * f + i * 40, 1400 + (i % 3) * 50)], 9, (170, 250, 200), .7)
    rotulo(cr, "¡SUSCRÍBETE!", 540, 330, 150, "golpe", -.04, (t - .1) / .3, maxw=820)
def a_parada(cr, t, d):
    x = lerp(60, 560, t / d); w = paso(t * 13, 100, 60)
    with camara(cr, 1.05, 540, 980):
        c_(cr, calle_londres, 1230, dx=-50 * t); parada(cr, 880, 1340, 1.0); persona(cr, x, 1410, 1.2, "picaro", (.8 if t % 1 < .7 else -.8, 0), t, **BUS, incl=.12, **w); polvo(cr, x - 110, 1410, (t * 4) % 1, .6); gotas(cr, x, 690, t, 3, 1.1)

PLANOS = {
    "bus0": [(None, a_bus, "pop@.35"), ("robar", a_sueno, "whoosh ding@.3"), ("autobús", a_fuera, "boom")],
    "abono": [(None, a_pase, "papel ding@.45"), ("ni", a_nosuyo, "whoosh nota@.2")],
    "londres": [(None, a_mapa, "whoosh pop@.35 sello@.95"), ("Semana", a_calle, "clac sello@1.3")],
    "banda": [(None, a_banda, "whoosh"), ("cumple", a_tarta, "ding pop@.3")],
    "taladro": [(None, a_ascensor, "whoosh"), ("taladran", a_taladro, "boom clac@.4")],
    "alarma": [(None, a_alarma, "boom"), ("policía", a_aviso, "clac toc@.3"), ("decide", a_dona, "sello@.15 boing@.4")],
    "vigilante": [(None, a_vigila, "whoosh clac@.8"), ("se", a_semarcha, "whoosh")],
    "tope": [(None, a_agujero, "boom sello@.6"), ("Empujan…", a_empujan, "whoosh"), ("se", a_rompe, "boom@.12 clac@.3")],
    "casa": [(None, a_vacias, "nota"), ("autobús", a_abandona, "pop@.15")],
    "compra": [(None, a_tienda, "whoosh"), ("menos", a_precio, "ding pop")],
    "vuelven": [(None, a_noches, "tictac"), ("vuelven", a_vuelven, "whoosh"), ("Nadie", a_polilla, "pop boing@.6")],
    "botin": [(None, a_cajas, "clac clac@.3 clac@.6"), ("catorce", a_joyas, "ding boom"), ("cubos", a_cubo, "whoosh")],
    "libro": [(None, a_lupa, "whoosh sello@.2"), ("tenía", a_libro, "papel boing@.8")],
    "coche": [(None, a_error, "boom"), ("propio", a_coche, "whoosh flash@.6 flash@.8")],
    "micros": [(None, a_micro, "clac"), ("escuchó", a_pub, "pop@.1")],
    "porque": [(None, a_genios, "pop clac@.6"), ("nadie", a_mirar, "ding")],
    "sigue": [(None, a_barca, "whoosh ding@.1")],
    "bucle": [(None, a_parada, "whoosh"), ("en", a_bus, "whoosh")],
}
