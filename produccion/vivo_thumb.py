"""Miniaturas VIVO (1280×720). uso: python3 vivo_thumb.py [función…]  → videos/<nombre>.jpg
Receta: 1 protagonista del canal con reacción exagerada + 1 objeto imposible en el centro con rótulo de 1–3 palabras + 1 secundario que oculta o sabe algo + flecha al detalle absurdo + escenario lleno."""
import os, sys
if __name__ == "__main__": os.environ["FORMAT"] = "16:9"
from vivo_fondos import *
SAL = HERE + "/../videos/"

def idiomas(dibuja, ruta):
    """dibuja() → imagen final. Guarda la española en `ruta` y la inglesa en `…_en.jpg`; la latina (`…_la.jpg`) solo si cambia algún rótulo: si no, YouTube enseña la española."""
    base, original = os.path.splitext(ruta)[0], None
    for i in ("es", "en", "la"):
        IDIOMA[0] = i
        try: im = dibuja()
        finally: IDIOMA[0] = "es"
        r = ruta if i == "es" else f"{base}_{i}.jpg"
        if i == "es": original = im
        elif np.array_equal(im, original):
            if os.path.exists(r): os.remove(r)
            print(f"{r}: igual que la española, no hace falta"); continue
        cv2.imwrite(r, im, [1, 93]); print(r, os.path.getsize(r) // 1024, "KB")
def guarda(fn, ruta=None):
    """Miniatura en español, inglés y latino. Los rótulos se traducen en rotulos.py."""
    nombre = []
    def dibuja():
        s, cr = lienzo(); nombre[:] = [fn(cr)]; return cv2.resize(acabado(s, 1.2, .14), (1280, 720), interpolation=cv2.INTER_AREA)
    if not ruta: dibuja(); ruta = f"{SAL}{nombre[0]}.jpg"
    idiomas(dibuja, ruta)

def cerebro(cr, x, y, e=1.0, expr="agotado", t=0.0):
    with en(cr, x, y, e):
        suave(cr, [(-120, 20), (-128, -40), (-84, -92), (-20, -104), (50, -100), (112, -62), (128, 0), (100, 52), (40, 70), (-60, 66)]); vol(cr, (255, 140, 170), 10)
        for p in ([(-20, -98), (-30, -70), (-6, -54)], [(-96, -52), (-70, -60), (-58, -40)], [(60, -90), (50, -66), (78, -52)], [(112, 20), (88, 16), (84, 34)], [(-114, 20), (-90, 14), (-86, 34)]): linea(cr, p, 7, (190, 50, 100), curva=True)
        ojos(cr, 0, -14, 28, expr, (0, 0), t, (255, 140, 170)); boca(cr, 2, 38, 24, expr, t)

def simulacro_gusano(cr):
    """SIM08: sales antes de haber entrado (−1 año)."""
    capa(cr, espacio, blur=0); planeta(cr, 1700, 190, 120, (255, 170, 80), (255, 220, 150), ((-.5, .2, (230, 110, 60)), (.1, .25, (255, 220, 150)), (.55, .15, (230, 110, 60)))); capa(cr, suelo_lunar, 800)
    X, Y, R = 1090, 500, 330                                                   # la puerta: esfera-ventana a otro cielo
    sombra(cr, X, 905, 460, .7); [(poli(cr, [(X + sg * 210, 740), (X + sg * 300, 740), (X + sg * 370, 910), (X + sg * 200, 910)]), vol(cr, METAL, 10)) for sg in (-1, 1)]
    elipse(cr, X, Y, R + 62, R + 62); vol(cr, (120, 132, 168), 13)
    for i in range(16): a = TAU * i / 16; elipse(cr, X + math.cos(a) * (R + 32), Y + math.sin(a) * (R + 32), 13, 13); vol(cr, (255, 200, 40) if i % 2 else (90, 230, 255), 5)
    elipse(cr, X, Y, R, R); vol(cr, (10, 150, 190), 12, brillo=False); cr.save(); elipse(cr, X, Y, R - 5, R - 5); cr.clip(); rayos(cr, X, Y, (150, 255, 220), .4, 22, .2)
    for i in range(7): cr.new_path(); cr.arc(X, Y, R * (1 - i * .13), i * .9, i * .9 + 3.4); col(cr, ((255, 255, 255), (110, 255, 214), (255, 236, 120))[i % 3], .75); cr.set_line_width(18 - i * 1.6); cr.stroke()
    halo(cr, X, Y, R, (255, 255, 230), .9); cr.restore()
    dumi(cr, X + 40, 905, 1.08, "panico", (-1, .1), traje="astro", pi=(-120, 6), pd=(120, -50), mi=(-215, -330), md=(190, -420), incl=-.1, apd=-.35)       # el que sale
    rotulo(cr, "-1 AÑO", X + 10, 118, 150, "simulacro", -.03)
    dumi(cr, 330, 960, 1.28, "feliz", (1, 0), traje="astro", pi=(-120, -40), pd=(130, 0), mi=(-150, -200), md=(205, -330), incl=.1, api=.4, gd="abierta")   # el que aún no ha entrado
    grietas(cr, X + 190, 915, 150); flecha(cr, 860, 1000, 560, 800, .3, 54); return "SIMULACRO_L1_gusano_thumb_vivo"

def cuerpo_insomnio(cr):
    """11 días sin dormir: el cerebro sigue de guardia dentro del despertador."""
    capa(cr, dormitorio, 790); halo(cr, 980, 480, 760, (255, 200, 120), .35)
    X, Y = 985, 560                                                             # despertador gigante
    sombra(cr, X, 960, 400, .65)
    for sg in (-1, 1): linea(cr, [(X + sg * 170, Y + 260), (X + sg * 250, 950)], 66); linea(cr, [(X + sg * 170, Y + 260), (X + sg * 250, 950)], 46, (250, 190, 30)); cr.save(); cr.translate(X + sg * 210, Y - 330); cr.rotate(sg * .55); elipse(cr, 0, 0, 128, 100, TAU / 2, TAU); cr.close_path(); vol(cr, (255, 200, 30), 12); cr.restore()
    linea(cr, [(X, Y - 330), (X, Y - 400)], 42); linea(cr, [(X, Y - 330), (X, Y - 400)], 22, METAL); caja(cr, X - 62, Y - 452, 124, 60, 24); vol(cr, METAL, 10)
    elipse(cr, X, Y, 352, 352); vol(cr, (236, 40, 66), 14); elipse(cr, X, Y, 296, 296); vol(cr, (255, 248, 230), 11, som=.25)
    for i in range(12):
        a = TAU * i / 12
        if not 1 < i < 5: linea(cr, [(X + math.sin(a) * 250, Y - math.cos(a) * 250), (X + math.sin(a) * 276, Y - math.cos(a) * 276)], 14)
    caja(cr, X - 200, Y + 10, 400, 236, 34); vol(cr, (70, 16, 90), 11, brillo=False); cr.save(); caja(cr, X - 196, Y + 14, 392, 228, 32); cr.clip(); halo(cr, X, Y + 130, 230, (255, 120, 190), .8); cerebro(cr, X - 10, Y + 146, .98); cr.restore(); gotas(cr, X + 120, Y + 90, n=2, e=.8)
    poli(cr, [(X - 200, Y + 246), (X + 200, Y + 246), (X + 248, Y + 318), (X - 248, Y + 318)]); vol(cr, (236, 40, 66), 11); caja(cr, X - 40, Y + 270, 80, 28, 12); vol(cr, AMARILLO, 7)
    rotulo(cr, "11 DÍAS", X, Y - 110, 142, "cuerpo", -.03); tiembla(cr, X, Y, 392, -.75, -.25); tiembla(cr, X, Y, 392, TAU / 2 + .25, TAU / 2 + .75)
    rey(cr, 330, 985, 1.24, "agotado", (.5, 0), organo="panico", pi=(-80, 0), pd=(90, 0), mi=(-150, -190), md=(150, -300), incl=.07, gc=.08, gd="agarra", ad=0)
    with en(cr, 575, 640, 1.15, -.1): [linea(cr, [(80, -70), (124, -66), (120, -10), (78, -16)], w, c, curva=True) for w, c in ((38, INK), (20, BLANCO))]; caja(cr, -76, -120, 156, 150, 24); vol(cr, BLANCO, 10); elipse(cr, 2, -118, 76, 20); vol(cr, (110, 60, 34), 8); corazon(cr, 2, -44, .62, "panico")
    cr.save(); cr.rectangle(1500, 0, 420, 1080); cr.clip()                       # la alucinación asoma detrás de la puerta
    for sg, r in ((-1, -.12), (1, .16)):
        with en(cr, 1690 + sg * 66, 420, 1, r): elipse(cr, 0, -90, 46, 150); vol(cr, (180, 110, 255), 11); elipse(cr, 0, -76, 22, 104); vol(cr, (255, 160, 220), 6, som=.2)
    suave(cr, [(1530, 1100), (1530, 760), (1560, 480), (1690, 380), (1830, 480), (1880, 1100)]); vol(cr, (180, 110, 255), 13); ojos(cr, 1680, 560, 62, "picaro", (-1, .1), piel=(180, 110, 255)); boca(cr, 1672, 710, 72, "feliz"); cr.restore()
    caja(cr, 1790, -40, 200, 1010, 10); vol(cr, (255, 180, 60), 13); elipse(cr, 1836, 560, 24, 24); vol(cr, METAL, 8); mano(cr, 1812, 800, 0, "agarra", (180, 110, 255), 1.7)
    flecha(cr, 1480, 1010, 1175, 780, .3, 54); return "CUERPO_C2_insomnio_thumb_vivo"

def titanic(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r):
        for i in range(4): poli(cr, [(-290 + i * 150, -300), (-280 + i * 150, -120), (-206 + i * 150, -120), (-216 + i * 150, -300)]); vol(cr, (255, 170, 50), 10); caja(cr, -294 + i * 150, -330, 82, 46, 4); vol(cr, (40, 30, 60), 9)
        caja(cr, -400, -140, 760, 70, 8); vol(cr, BLANCO, 10); caja(cr, -470, -84, 920, 60, 8); vol(cr, (255, 240, 214), 10)
        poli(cr, [(-640, -40), (620, -40), (560, 150), (-560, 150)]); vol(cr, (44, 34, 74), 12, d=.08); poli(cr, [(-582, 96), (574, 96), (560, 150), (-560, 150)]); vol(cr, (220, 40, 50), 8)
        for yy, n, q in ((-108, 17, -380), (-56, 21, -450), (10, 26, -560), (56, 24, -530)): [(elipse(cr, q + i * 44, yy, 9, 9), plano(cr, (255, 230, 120), 4)) for i in range(n)]
def billete_titanic(cr):
    """BSI 01: los botes bajan medio vacíos y tú vas en tercera."""
    capa(cr, cielo_mar, 610, "noche"); suave(cr, [(1540, 660), (1580, 420), (1660, 330), (1720, 170), (1810, 280), (1900, 360), (2000, 660)]); vol(cr, (190, 236, 255), 11, d=.2)
    titanic(cr, 900, 490, 1.05, .16); cr.rectangle(-100, 640, 2200, 600); vol(cr, (16, 84, 160), 0, som=0, brillo=False)
    for j in range(4):
        yy = 640 + j * 95; suave(cr, [(-200, 1400)] + [(-200 + i * 150, yy + (26 if i % 2 else -20)) for i in range(17)] + [(2300, 1400)]); vol(cr, mez((20, 110, 190), (10, 50, 120), j / 3), 9, d=.01, som=0)
    X, Y = 1190, 800                                                            # bote enorme, casi sin nadie
    for sg in (-1, 1): linea(cr, [(X + sg * 420, Y - 60), (X + sg * 300, -40)], 24); linea(cr, [(X + sg * 420, Y - 60), (X + sg * 300, -40)], 12, (230, 180, 110))
    suave(cr, [(X - 590, Y - 90), (X, Y - 40), (X + 590, Y - 90), (X + 540, Y), (X, Y + 20), (X - 540, Y)]); vol(cr, (130, 70, 36), 11); [(caja(cr, X - 400 + i * 190, Y - 78, 130, 32, 8), vol(cr, (226, 150, 80), 8)) for i in range(5)]
    persona(cr, X + 330, Y + 120, .82, "chulo", (-1, .1), gorro="chistera", cg=(40, 34, 60), bigote=True, pelo=(120, 60, 30), ropa=(60, 46, 90), mi=(-90, -330), gi="agarra", ai=-1.2, md=(150, -260), sombra_=False)
    with en(cr, X + 238, Y - 172, 1, -.12): caja(cr, -28, -30, 60, 52, 12); vol(cr, BLANCO, 8); elipse(cr, 2, -28, 28, 8); vol(cr, (150, 80, 30), 5)
    cr.move_to(X - 640, Y - 120); cr.curve_to(X - 300, Y - 10, X + 300, Y - 10, X + 640, Y - 120); cr.curve_to(X + 600, Y + 130, X + 400, Y + 210, X, Y + 214); cr.curve_to(X - 400, Y + 210, X - 600, Y + 130, X - 640, Y - 120); cr.close_path(); vol(cr, (255, 250, 236), 14, d=.1)
    cr.move_to(X - 640, Y - 120); cr.curve_to(X - 300, Y - 10, X + 300, Y - 10, X + 640, Y - 120); cr.line_to(X + 632, Y - 74); cr.curve_to(X + 300, Y + 36, X - 300, Y + 36, X - 632, Y - 74); cr.close_path(); vol(cr, (236, 60, 50), 11, d=.1)
    rotulo(cr, "MEDIO VACÍO", X + 10, Y + 106, 116, "billete", 0)
    poli(cr, [(-60, 830), (520, 930), (520, 1000), (-60, 1200)]); vol(cr, (214, 134, 66), 13, d=.06); [linea(cr, [(-60, 875 + i * 50), (515, 945 + i * 14)], 6, (130, 60, 50)) for i in range(4)]
    tique(cr, 290, 916, 1.2, "panico", (1, .1), pi=(-110, -18), pd=(110, 24), mi=(-170, -430), md=(270, -350), incl=.22, api=.12, apd=.17, gd="abierta"); gotas(cr, 330, 150, n=3, e=1.2)
    flecha(cr, 860, 330, 1010, 700, -.3, 54); return "BILLETE_L2_titanic_thumb_vivo"

def fajo(cr, x, y, r=0.0, e=1.0):
    with en(cr, x, y, e, r): caja(cr, -62, -32, 124, 64, 6); vol(cr, (70, 190, 90), 7); caja(cr, -48, -20, 96, 40, 4); col(cr, (200, 250, 190)); cr.set_line_width(5); cr.stroke(); caja(cr, -14, -34, 28, 68, 3); vol(cr, (255, 244, 200), 5)
def golpe_bancorio(cr):
    """L1: 200 policías arriba, el botín se va en barca por el desagüe."""
    capa(cr, tunel, 760, (84, 84, 220)); X, Y = 960, 860
    suave(cr, [(X - 640, Y - 40), (X - 600, Y - 130), (X, Y - 90), (X + 600, Y - 130), (X + 650, Y - 40), (X + 560, Y + 70), (X, Y + 100), (X - 560, Y + 70)]); vol(cr, (30, 40, 90), 13, d=.14)
    caja(cr, X - 260, Y - 610, 560, 560, 36); vol(cr, (120, 136, 176), 15, d=.09); caja(cr, X - 212, Y - 350, 464, 252, 14); vol(cr, (40, 26, 66), 11, brillo=False); cr.save(); caja(cr, X - 208, Y - 346, 456, 244, 14); cr.clip(); halo(cr, X + 20, Y - 210, 300, AMARILLO, .7)
    g = np.random.default_rng(7); [fajo(cr, X - 170 + (i % 5) * 96, Y - 125 - (i // 5) * 56, (g.random() - .5) * .5) for i in range(17)]; cr.restore()
    poli(cr, [(X - 212, Y - 98), (X + 252, Y - 98), (X + 320, Y - 20), (X - 280, Y - 20)]); vol(cr, (150, 166, 206), 12); [(elipse(cr, X + q, Y - 58, 13, 13), vol(cr, AMARILLO, 6)) for q in (-190, 230)]; fajo(cr, X - 60, Y - 62, -.2); fajo(cr, X + 110, Y - 48, .25)
    for sx, sy in ((-226, -576), (266, -576)): elipse(cr, X + sx, Y + sy, 13, 13); vol(cr, METAL, 6)
    rotulo(cr, "19 MILLONES", X + 20, Y - 460, 150, "golpe", -.025, maxw=500)
    suave(cr, [(X - 670, Y - 30), (X - 600, Y - 66), (X, Y - 20), (X + 600, Y - 66), (X + 670, Y - 30), (X + 590, Y + 100), (X, Y + 130), (X - 590, Y + 100)]); vol(cr, (255, 120, 30), 14, d=.16); [linea(cr, [(X - 520 + i * 260, Y + 18 - abs(i - 2) * 9), (X - 516 + i * 260, Y + 96 - abs(i - 2) * 12)], 9, osc((255, 120, 30), .4)) for i in range(5)]
    maestro(cr, X - 480, Y - 6, 1.16, "picaro", (1, -.35), pi=(-80, 0), pd=(80, 0), mi=(-150, -260), md=(176, -262), gd="señala", ad=-.12, incl=.05, atras="i", sombra_=False)
    linea(cr, [(X - 760, 1040), (X - 590, 430)], 34); linea(cr, [(X - 760, 1040), (X - 590, 430)], 18, (220, 150, 80)); mano(cr, X - 652, Y - 300 + 90, -1.2, "agarra", BLANCO, 1.2)
    poli(cr, [(1450, 60), (1870, 60), (1990, 760), (1330, 760)]); col(cr, (255, 246, 170), .3); cr.fill()   # la alcantarilla y el policía que mira al otro lado
    elipse(cr, 1660, 66, 270, 92); vol(cr, (90, 100, 130), 14); elipse(cr, 1660, 66, 222, 68); vol(cr, (150, 220, 255), 9, brillo=False)
    cr.save(); cr.translate(1650, 100); cr.rotate(math.pi); cr.scale(-1, 1); persona(cr, 0, 420, .95, "duda", (.9, .5), gorro="policia", ropa=(40, 100, 220), cg=(30, 70, 190), bigote=True, sombra_=False, mi=(-160, -300), md=(160, -300)); cr.restore()
    flecha(cr, 1560, 700, 1235, 660, .32, 54); return "GOLPE_L1_bancorio_thumb_vivo"

def cuerpo_extremos(cr):
    """CUERPO L1_extremos: un termómetro gigante congelado abajo y ardiendo arriba; el rey entre el hielo y el sudor."""
    capa(cr, nieve, 800); cr.save(); cr.rectangle(W * .5, -H, W, 3 * H); cr.clip(); capa(cr, desierto, 800); cr.restore()
    linea(cr, [(W * .5, -20), (W * .5, H + 20)], 14, BLANCO, .7)
    X = 1060
    halo(cr, X, 200, 360, (255, 140, 40), .8)
    for i in range(7): a = -TAU / 4 + (i - 3) * .28; linea(cr, [(X + math.cos(a) * 60, 170 + math.sin(a) * 40), (X + math.cos(a) * 230 + 20 * math.sin(i), 120 + math.sin(a) * 200)], 46, (255, 120 + 18 * i, 30), .95, curva=True)
    with en(cr, X, 880, 1.6): caja(cr, -46, -420, 92, 420, 46); vol(cr, BLANCO, 10); caja(cr, -20, -390, 40, 380, 20); plano(cr, (230, 236, 250)); caja(cr, -20, -390, 40, 300, 20); plano(cr, ROJO); [linea(cr, [(24, -60 - i * 50), (40, -60 - i * 50)], 6) for i in range(7)]
    grietas(cr, X + 10, 330, 90, 7, 4)
    with en(cr, X, 900, 1): caja(cr, -210, -170, 420, 300, 50); vol(cr, (180, 230, 255), 12); elipse(cr, 0, -30, 110, 110); vol(cr, ROJO, 9); ojos(cr, 0, -50, 30, "panico", (0, 0), 0, ROJO); boca(cr, 0, 6, 26, "panico", 0); caja(cr, -170, -140, 120, 50, 20); plano(cr, BLANCO, 0, .6)
    rotulo(cr, "−40° Y 50°", X, 110, 120, "cuerpo", -.04)
    rey(cr, 430, 985, 1.05, "panico", (.8, -.4), 0, organo="panico", mi=(-200, -560), md=(210, -520), incl=-.06)
    for i, (a, b) in enumerate(((-150, -770), (120, -800), (0, -840))): cubo_hielo_t(cr, 430 + a * 1.05, 985 + b * 1.05 + 40, .5, (.3, -.2, .1)[i])
    gota_t(cr, 1660, 760, 1.5, "picaro"); mano(cr, 1560, 760, TAU / 2 + .4, "señala", (90, 200, 255), 1.4, -1)
    flecha(cr, 1560, 420, 1200, 300, -.35, 54, AMARILLO)
    return "CUERPO_L1_extremos_thumb"
def cuerpo_espacio(cr):
    """CUERPO L2_espacio: la silla del comedor al rojo vivo, que espera al astronauta recién llegado; su gemelo Mark sabe algo."""
    import lg_espacio as m
    capa(cr, comedor, 800); X = 1010
    rayos(cr, X, 640, AMARILLO, .3, 20, .1); halo(cr, X, 640, 620, (255, 110, 40), .95)
    m.silla(cr, X - 20, 1010, 1.75, (255, 74, 44), None, 0); m.calor(cr, X + 20, 590, .4, 6, 78, (255, 150, 40))
    ojos(cr, X, 640, 60, "picaro", (-.7, -.1), 0, (255, 74, 44)); boca(cr, X, 742, 58, "picaro", 0)
    rey(cr, 400, 1010, 1.22, "panico", (.9, 0), 0, organo="panico", mi=(-215, -520), md=(215, -500), incl=-.1, **m.MONO); gotas(cr, 400, 120, n=4, e=1.5)
    m.gemelo_(cr, 1620, 1010, 1.0, 0, "picaro", (-.9, .1), mi=(-215, -430), gi="señala", ai=TAU / 2)
    rotulo(cr, "¿QUEMA?", X + 60, 170, 210, "cuerpo", -.04, maxw=900)
    flecha(cr, 1420, 330, 1200, 590, .3, 60, AMARILLO); return "CUERPO_L2_espacio_thumb"
def cuerpo_naufrago(cr):
    """CUERPO L3_naufrago: un vaso de mar más grande que tú, lleno de granos de sal con mala idea; el dorado, detrás, ya sabe cómo acaba esto."""
    import lg_naufrago as m
    m.cielo(cr, "dia", 560); X = 960; rayos(cr, X, 560, AMARILLO, .34, 22, .1); m.ola(cr, 640, .4, "dia", 16); halo(cr, X, 600, 620, (150, 240, 255), .9)
    m.vaso(cr, X, 1010, 2.75, .86, (30, 160, 190), None, .3)
    [m.grano(cr, X + x, y, e, .2, q, g) for x, y, e, q, g in ((-105, 930, 1.0, "picaro", -.1), (0, 940, 1.0, "enfado", .06), (108, 930, 1.0, "picaro", .12), (-56, 838, .95, "enfado", .1), (58, 842, .95, "picaro", -.1))]
    ojos(cr, X, 560, 76, "picaro", (-.7, -.1), 0, (30, 160, 190)); boca(cr, X, 690, 66, "picaro", 0)
    m.dorado(cr, 1600, 800, 1.06, .2, "chulo", .1, -1, (.5, 0)); m.ola(cr, 1000, .8, "dia", 20, 3)
    rey(cr, 370, 1110, 1.24, "panico", (.9, 0), 0, organo="panico", mi=(-215, -520), md=(215, -500), incl=-.1, **m.CAMI); gotas(cr, 370, 210, n=4, e=1.5); m.ola(cr, 1010, .2, "dia", 16, 1)
    rotulo(cr, "NO BEBAS", X + 90, 130, 200, "cuerpo", -.04, maxw=1000)
    flecha(cr, 1560, 330, 1215, 560, .3, 60, AMARILLO); return "CUERPO_L3_naufrago_thumb"
def cubo_hielo_t(cr, x, y, e, g=0.0):
    with en(cr, x, y, e, g): caja(cr, -70, -70, 140, 140, 26); vol(cr, (190, 235, 255), 9); caja(cr, -50, -54, 40, 30, 12); plano(cr, BLANCO, 0, .7)
def gota_t(cr, x, y, e, expr="picaro"):
    with en(cr, x, y, e):
        c = (90, 200, 255); cr.move_to(0, -90); cr.curve_to(30, -40, 64, 0, 64, 30); cr.curve_to(64, 70, 34, 92, 0, 92); cr.curve_to(-34, 92, -64, 70, -64, 30); cr.curve_to(-64, 0, -30, -40, 0, -90); cr.close_path(); vol(cr, c, 8)
        ojos(cr, 0, 26, 18, expr, (-.6, -.4), 0, c); boca(cr, 0, 58, 15, expr, 0)

def simulacro_cinco_fines(cr):
    """SIM09 L2_cinco_fines: la Tierra rodeada por las cinco formas (roca, estrella errante, rayo gamma, burbuja de vacío) y el Sol, el único que sonríe."""
    from lg_cinco_fines import asteroide, estrella_c, tierra_c, chorros
    capa(cr, espacio, (30, 12, 100), (130, 40, 190), (255, 110, 160), 31)
    cr.new_sub_path(); cr.arc(2050, 420, 420, 0, TAU); col(cr, (20, 240, 200), .9); cr.fill_preserve(); col(cr, BLANCO); cr.set_line_width(16); cr.stroke(); halo(cr, 2050, 420, 520, (150, 255, 230), .4)
    chorros(cr, -40, 980, 1400, -.42, 0)
    estrella_c(cr, 1500, 150, 90, (255, 90, 80), 0, "enfado")
    asteroide(cr, 560, 170, 110, 0, "enfado", 1, 3.6)
    X, Y = 990, 560
    tierra_c(cr, X, Y, 270, 0, "panico", (.3, -.2), atm=1)
    rotulo(cr, "¿CUÁL?", X, 170, 170, "simulacro", -.04, maxw=760)
    estrella_c(cr, 1640, 820, 190, (255, 205, 40), 0, "picaro", mira=(-.6, -.2))
    flecha(cr, 1330, 380, 1560, 620, .35, 56, AMARILLO)
    dumi(cr, 330, 1000, 1.0, "panico", (.8, -.3), 0, traje="astro", casco=True, mi=(-230, -560), md=(230, -520), incl=-.06, sombra_=False)
    rotulo(cr, "SIM 09", 1740, 92, 74, "simulacro", .02)
    return "SIMULACRO_L2_cinco_fines_thumb"

def billete_medusa(cr):
    """BSI 03: la cuerda cortada; 147 suben a la balsa y salen 15, y el capitán se hace el loco desde su bote."""
    import lg_medusa as m
    capa(cr, m.f_tormenta, 470); halo(cr, 1180, 300, 620, (255, 190, 110), .75); m.ola(cr, 560, 1.2, "tormenta", 34, 0, 500); m.ola(cr, 660, 2.0, "tormenta", 34, 2, 460)
    m.bote(cr, 1590, 560, .95, .4, 0, rema=False); cr.save(); cr.rectangle(1200, -100, 900, 690); cr.clip(); m.capitan(cr, 1600, 790, .92, "picaro", (-1, .1), md=(150, -250), mi=(-210, -400), gi="abierta"); cr.restore()
    spr = m.spr; spr(cr, m._bote, ((226, 90, 60),), 1590, 575, 1.1, .02, 1, (760, 240, 380, 130), .9)
    m.ola(cr, 640, .6, "tormenta", 26, 3, 420)
    m.balsa(cr, 700, 930, 1.35, -.05, False)
    m.masa(cr, 20, 460, 850, .78, .7, 5, ("panico", "susto"), ("alto", "abraza"), 3, 20); m.masa(cr, 800, 1090, 880, .74, .3, 3, ("susto", "panico"), ("abraza", "normal"), 6, 14)
    tique(cr, 640, 985, 1.36, "panico", (.9, -.1), mi=(-190, -430), md=(235, -350), gd="agarra", incl=.1, sombra_=False); gotas(cr, 640, 130, n=3, e=1.3)
    m.cabo(cr, (930, 512), (1190, 700), 60, 40); [linea(cr, [(1180, 700), (1200 + 60 * math.cos(a), 700 + 60 * math.sin(a))], 12, (236, 196, 120)) for a in (-.3, .3, .9, 1.5)]
    m.ola(cr, 1000, 1.4, "tormenta", 26, 1, 520)
    rotulo(cr, "147 ENTRAN", 1480, 790, 118, "billete", -.04, 1, 760); rotulo(cr, "15 SALEN", 1540, 950, 118, "billete", .03, 1, 640)
    flecha(cr, 1130, 180, 1190, 610, .35, 50); return "BILLETE_L3_medusa_thumb"

def billete_cinco_dias(cr):
    """BSI 04: el que mata no es el fuego ni el cañón, es un vaso de agua. Tenochtitlan al atardecer y Cortés con el acueducto roto detrás."""
    import lg_cinco_dias as m
    capa(cr, tenochtitlan, 600, "ocaso"); capa(cr, chinampa, 850); rayos(cr, 1010, 520, (170, 255, 210), .3, 22, .1); halo(cr, 1010, 560, 640, (190, 255, 200), .7)
    m.cortes(cr, 1640, 1080, 1.22, "chulo", 0, (-.9, 0), mi=(-230, -330), md=(130, -250), gi="señala", ai=math.pi, sombra_=False)
    sombra(cr, 1010, 1040, 400); m.vaso(cr, 1010, 1030, 1.86, "picaro", .4, (-.8, .1))
    tique(cr, 380, 1090, 1.42, "panico", (.9, .1), mi=(-190, -430), md=(210, -430), sombra_=False); m.granos(cr, 380, 1090, 1.42)
    flecha(cr, 1470, 190, 1290, 330, -.3, 50); rotulo(cr, "ESTO TE MATA", 1010, 962, 150, "billete", -.03, 1, 1000); return "BILLETE_L4_cinco_dias_thumb"

def golpe_hatton(cr):
    """L3: dos abuelos salen por el agujero de la cámara acorazada cargados de joyas y el vigilante, al lado, duerme."""
    import gl_hatton as a
    capa(cr, muro_camara); X, Y = 940, 640
    rayos(cr, X, Y, AMARILLO, .34, 22, .1); halo(cr, X, Y, 760, (255, 240, 150), .75)
    a.agujero(cr, X, Y, 1.85, cara=False, luz=.9)
    cr.save(); [cr.arc(X + q * 1.85, Y, 206, 0, TAU) or cr.close_path() for q in (-118, 0, 118)]; cr.rectangle(0, -200, 1920, Y + 200); cr.clip()          # asoman del hueco: por debajo los tapa el borde
    a.collins(cr, X + 150, Y + 520, 1.18, "feliz", (.5, 0), 0, mi=(-60, -330), md=(190, -560), sombra_=False)
    a.perkins(cr, X - 150, Y + 520, 1.18, "feliz", (-.5, 0), 0, mi=(-190, -560), md=(60, -330), sombra_=False); cr.restore()
    g = np.random.default_rng(5)
    for i in range(20): q = -300 + 32 * i; (a.lingote if i % 5 == 2 else lambda c, x, y, e, r, i=i: a.gema(c, x, y, e, a.GC[i % 5], r))(cr, X + q, Y + 170 + 46 * (i % 2) - 30 * math.cos(q / 200), g.uniform(1.0, 1.35), g.uniform(-.6, .6))
    a.maestro(cr, 270, 1030, 1.24, "susto", (1, .1), 0, mi=(-130, -510), md=(150, -500), sombra_=False)
    a.vigil(cr, 1640, 1030, 1.24, "feliz", (0, 0), 0, gorro=None, sombra_=False); a.gorra_dormir(cr, 1645, 340, 1.35); [texto(cr, "Z", 1590 + 100 * i, 190 - 45 * i, 90 + 36 * i, "golpe", BLANCO) for i in range(3)]
    rotulo(cr, "277 AÑOS", X, 150, 190, "golpe", -.03, maxw=760); return "GOLPE_L3_hatton_thumb"

def golpe_amberes(cr):
    """L2: la bolsa de basura de 100 millones, reventada de diamantes en el bosque, y Salami, el medio bocadillo al que todos culpan."""
    import gl_amberes as a
    capa(cr, bosque, 800); X, Y = 930, 950
    rayos(cr, X, 520, AMARILLO, .34, 22, .1); halo(cr, X, 470, 640, (255, 240, 150), .75)
    g = np.random.default_rng(11)
    for i in range(30):                                           # el chorro de diamantes que sale por la boca de la bolsa
        an = -TAU / 4 + g.uniform(-1.0, 1.0); r = g.uniform(120, 430); (a.lingote if i % 6 == 0 else lambda c, x, y, e, q, i=i: a.gema(c, x, y, e, a.GC[i % 5], q))(cr, X + math.cos(an) * r * 1.25, 470 + math.sin(an) * r, g.uniform(.9, 1.5), g.uniform(-.8, .8))
    suave(cr, [(X - 215, 500), (X - 120, 440), (X, 470), (X + 130, 436), (X + 215, 500), (X + 330, 700), (X + 350, 880), (X + 240, 985), (X, 1005), (X - 240, 985), (X - 350, 880), (X - 330, 700)]); vol(cr, (70, 60, 120), 16, d=.09)
    elipse(cr, X, 492, 196, 46); vol(cr, (34, 24, 60), 12, brillo=False); [a.gema(cr, X - 150 + 60 * i, 478 - 16 * (i % 2), 1.05, a.GC[i % 5], (-.3, .2, 0, -.2, .3, .1)[i]) for i in range(6)]
    suave(cr, [(X - 206, 500), (X - 120, 536), (X, 520), (X + 120, 540), (X + 206, 500), (X + 190, 560), (X, 584), (X - 190, 560)]); vol(cr, (92, 80, 150), 11)
    ojos(cr, X, 700, 66, "panico", (.9, .3), 0, (70, 60, 120)); boca(cr, X, 830, 56, "panico", 0)
    a.maestro(cr, 330, 1010, 1.24, "susto", (1, .1), 0, mi=(-130, -510), md=(150, -500), sombra_=False)
    a.salami(cr, 1580, 985, 1.55, "panico", (-.8, -.2), 0); gotas(cr, 1560, 560, n=4, e=1.7)
    rotulo(cr, "¿FUE ÉL?", 1530, 200, 200, "golpe", .04, maxw=560)
    flecha(cr, 1810, 330, 1680, 600, .3, 62, AMARILLO); return "GOLPE_L2_amberes_thumb"

def simulacro_neutrones(cr):
    """L3 (SIM 10): escalar una montaña de un milímetro, reventado, con la camiseta de Joy Division de bandera y la regla que delata lo que mide."""
    import lg_neutrones as n
    capa(cr, suelo_neutrones, 850); rayos(cr, 1010, 420, (255, 120, 220), .5, 22, .1); halo(cr, 1010, 470, 760, (150, 230, 255), .75)
    n.pico(cr, 1010, 1010, 700); linea(cr, [(1010, 330), (1010, 60)], 20)
    n.prenda(cr, 1175, 175, .52, 0, .07, 9)
    caja(cr, 1590, 310, 110, 700, 12); vol(cr, AMARILLO, 13); [linea(cr, [(1594, 350 + 62 * i), (1594 + (62 if i % 5 == 0 else 38), 350 + 62 * i)], 9) for i in range(11)]
    n.astro(cr, 440, 970, 1.22, "agotado", (.7, -.5), 0, mi=(-215, -190), md=(330, -470), gi="abierta", gd="agarra", ad=-.3, pd=(160, -130), incl=.12, sombra_=False); n.piolet(cr, 855, 400, 1.6, .3)
    gotas(cr, 470, 270, n=4, e=1.8)
    rotulo(cr, "1 MILÍMETRO", 1170, 800, 158, "simulacro", -.03, maxw=1000)
    flecha(cr, 1810, 300, 1720, 560, .3, 62, ROJO); rotulo(cr, "SIM 10", 1740, 92, 74, "simulacro", .02)
    return "SIMULACRO_L3_neutrones_thumb"

TODAS = [billete_cinco_dias, simulacro_neutrones, golpe_hatton, golpe_amberes, billete_medusa, simulacro_cinco_fines, cuerpo_extremos, cuerpo_espacio, cuerpo_naufrago, simulacro_gusano, cuerpo_insomnio, billete_titanic, golpe_bancorio]
if __name__ == "__main__": [guarda(f) for f in TODAS if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]]
