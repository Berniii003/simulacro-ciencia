"""Short G3 de GOLPE MAESTRO: ¿por qué una tienda de césped artificial movía toneladas de tierra? (Banco Central de Fortaleza, Brasil, 2005). Estilo VIVO (ESTILO.md).
Hilo visual: el corte del terreno, con la tienda a un lado, el banco al otro y el túnel que crece por debajo. El jefe viste de verde césped; los que cavan, casco amarillo."""
import golpe as G
from vivo_fondos import *
NAME = "G3_fortaleza"; GIRO = "giro"; VIVO = True
CLAVE = {k: "a" for k in "CESPED FORTALEZA BRASIL GORRAS TUNEL LUZ OCHENTA BANCO CENTRAL BILLETES EIFFEL ONCE EFECTIVO DINERO SUSCRIBETE ABUELOS PUERTA".split()} | {k: "r" for k in "TIERRA TONELADAS NADIE CUARENTA HORMIGON NO GRABABAN LUNES ESCONDES CONDENADOS SIN APARECER COMPRAS INVISIBLES".split()}
CESPED = (70, 200, 70); TELA = (30, 150, 84)
JEFE = dict(piel=(222, 158, 108), pelo=(60, 34, 34), bigote=True, ropa=CESPED, gorro="gorra", cg=TELA, pant=(60, 90, 170))
OBR = [dict(piel=(236, 176, 126), pelo=(70, 40, 30), ropa=(255, 140, 40), gorro="casco", cg=AMARILLO, pant=(60, 80, 160)), dict(piel=(170, 108, 72), pelo=(40, 26, 30), ropa=(60, 150, 230), gorro="casco", cg=AMARILLO, pant=(80, 60, 120), barba=True), dict(piel=(250, 200, 160), pelo=(190, 90, 40), ropa=(230, 80, 110), gorro="casco", cg=AMARILLO, pant=(60, 80, 160), bigote=True)]
VECINA = dict(piel=(200, 134, 92), pelo=(60, 34, 44), peinado="moño", ropa=(250, 110, 160), falda=(120, 70, 200)); VECINO = dict(piel=(240, 184, 140), pelo=(210, 210, 224), peinado="corto", ropa=(255, 210, 70), pant=(40, 130, 150))
POLI = dict(gorro="policia", ropa=(40, 100, 220), cg=(30, 70, 190), bigote=True, piel=(226, 166, 118))
BANCA = dict(piel=(250, 200, 160), pelo=(120, 116, 130), peinado="corto", gafas=True, ropa=(70, 70, 120), pant=(50, 50, 90))
c_ = capa

def rollo(cr, x, y, e=1.0, r=0.0):
    """Rollo de césped artificial."""
    with en(cr, x, y, e, r):
        caja(cr, -110, -46, 220, 92, 40); vol(cr, CESPED, 9); [linea(cr, [(-80 + i * 22, -30 + (i % 3) * 22), (-74 + i * 22, -44 + (i % 3) * 22)], 6, cla(CESPED, .5)) for i in range(8)]; elipse(cr, 108, 0, 28, 46); vol(cr, cla(CESPED, .3), 8); elipse(cr, 108, 0, 12, 20); vol(cr, TELA, 6)
def tienda(cr, x, y, e=1.0, letrero="CÉSPED", ab=1.0):
    """La fachada verde con toldo. ab = puerta abierta."""
    with en(cr, x, y, e):
        caja(cr, -330, -640, 660, 646, 10); vol(cr, (150, 226, 120), 12, d=.05); caja(cr, -290, -330, 290, 230, 10); vol(cr, (150, 230, 255), 10); rollo(cr, -210, -140, .62); rollo(cr, -90, -140, .55); rollo(cr, -150, -196, .55)
        caja(cr, 60, -370, 200, 376, 8); vol(cr, (46, 26, 50), 10, brillo=False)
        if ab < 1: caja(cr, 60, -370, 200 * (1 - ab), 376, 8); vol(cr, (180, 100, 50), 9)
        for i in range(8): q = -350 + i * 88; cr.move_to(q, -470); cr.line_to(q + 88, -470); cr.line_to(q + 88, -400); cr.arc(q + 44, -400, 44, 0, TAU / 2); cr.close_path(); vol(cr, TELA if i % 2 else BLANCO, 8)
        rotulo(cr, letrero, 0, -560, 118, "golpe", 0, maxw=430)
def globo_agua(cr, x, y, t): gotas(cr, x, y, t, 3, 1.1)
def pala(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): linea(cr, [(0, -160), (0, 60)], 32); linea(cr, [(0, -160), (0, 60)], 17, (200, 124, 60)); caja(cr, -36, -186, 72, 28, 12); vol(cr, ROJO, 7); suave(cr, [(-46, 50), (46, 50), (48, 130), (0, 180), (-48, 130)]); vol(cr, METAL, 8)
def pico(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r): linea(cr, [(0, -130), (0, 130)], 32); linea(cr, [(0, -130), (0, 130)], 17, (200, 124, 60)); suave(cr, [(-140, -84), (-60, -140), (60, -140), (140, -84), (50, -108), (-50, -108)]); vol(cr, METAL, 8)

def f_tienda(cr, t, d):
    with camara(cr, 1.02 + .05 * ease(t / d), 540, 980):
        c_(cr, calle_brasil, 1230, dx=-14 * t); tienda(cr, 540, 1240, 1.36)
        for i in range(3):                                          # fila de sacos que salen sin parar
            f = (t * .34 + .3 + i / 3) % 1; x = lerp(700, 1160, f); y = lerp(1250, 1420, f); e = lerp(.7, 1.0, f); w = paso(t * 10 + i * 2, 80, 40, False)
            persona(cr, x, y, e, "agotado", (.8, .2), t + i, **OBR[i], mi=(-128, -600), md=(128, -600), codos=(-1, 1), ai=-1.3, ad=-1.8, **w); saco(cr, x + 4, y - 640 * e, e * .92, .06 * math.sin(t * 9))
        persona(cr, 250, 1400, 1.12, "picaro" if t % 2 < 1.4 else "feliz", (math.sin(t * 2), 0), t, **JEFE, mi=(-150, -430 - 30 * math.sin(t * 9)), md=(150, -270), gc=.05 * math.sin(t * 4)); rollo(cr, 420, 1120, .85, .1 * math.sin(t * 3))
def f_sacos(cr, t, d):
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 950):
        c_(cr, calle_brasil, 1230, dx=20)
        n = int(3 + t / d * 14); base = [(j, i) for j in range(5) for i in range(5 - j)]
        for k, (j, i) in enumerate(base[:n]): saco(cr, 300 + (i + j / 2) * 158, 1330 - j * 138 - max(0, 200 * (1 - (t / d * 14 + 3 - k))) * (k >= 3), 1.05, .04 * (-1) ** (i + j))
        persona(cr, 900, 1400, 1.12, "susto" if t > d * .45 else "duda", (-.9, -.3), t, flip=False, **VECINA, mi=(-160, -540), md=(150, -540), codos=(-1, 1)); globo_agua(cr, 900, 700, t) if t > d * .45 else None
        persona(cr, 130, 1420, 1.0, "feliz", (.6, 0), t, **JEFE, mi=(-100, -220), md=(120, -430 - 20 * math.sin(t * 12)))
def f_mapa(cr, t, d):
    k = ease(t / 1.5); v = (lerp(-52, -40.5, k), lerp(-12, -5.2, k), lerp(13, 27, k)); G.mapa(cr, v, ("Brazil",), tierra=(255, 214, 120), mar=(40, 170, 230), c=(70, 196, 90))
    x, y = G.proj(-38.54, -3.73, v); G.pin(cr, x, y, t - .4, 1.5, ROJO); maestro(cr, 300, 1430, 1.0, "picaro", (.7, -.7), t, mi=(-120, -230), md=(190, -470), gd="señala", ad=-.95, sombra_=False); rotulo(cr, "FORTALEZA", 540, 330, 150, "golpe", -.03, (t - .6) / .3); rotulo(cr, "2005", 800, 860, 130, "golpe", .04, (t - 1.35) / .3)
def f_casa(cr, t, d):
    k = (t - .45) / .3
    with camara(cr, 1.04 + .05 * ease(t / d), 540, 980):
        c_(cr, calle_brasil, 1230, dx=-30 * t); tienda(cr, 620, 1240, 1.25, "SE ALQUILA", clamp(t / .8)); 
        persona(cr, 270, 1400, 1.2, "feliz", (.6, -.3), t, **JEFE, mi=(-150, -230), md=(150, -540 - 14 * math.sin(t * 14)), gd="agarra", ad=-1.3)
        with en(cr, 456, 730, 1.0, .25 * math.sin(t * 12)): elipse(cr, 0, 0, 34, 34); plano_borde(cr, 26); elipse(cr, 0, 0, 34, 34); col(cr, AMARILLO); cr.set_line_width(12); cr.stroke(); linea(cr, [(0, 34), (0, 120)], 28); linea(cr, [(0, 34), (0, 120)], 13, AMARILLO); linea(cr, [(0, 112), (26, 112)], 22); linea(cr, [(0, 112), (24, 112)], 9, AMARILLO)
def f_cartel(cr, t, d):
    g = abs(math.sin(t * 13))
    with camara(cr, 1.06, 540, 900, 0, 0, 5 * g):
        c_(cr, calle_brasil, 1330, dx=30); caja(cr, 60, 260, 960, 1100, 14); vol(cr, (150, 226, 120), 12, d=.03); [linea(cr, [(70, 470 + i * 110), (1010, 470 + i * 110)], 5, (110, 190, 90)) for i in range(8)]
        rotulo(cr, "CÉSPED", 590, 520, 230, "golpe", .05 - .05 * clamp(t / d * 2)); persona(cr, 330, 1400, 1.2, "feliz", (.7, -.6), t, **JEFE, mi=(-140, -230), md=(190, -520 - 40 * g), gd="agarra", ad=-.9)
        with en(cr, 570, 720 - 50 * g, 1.1, .5 - .6 * g): linea(cr, [(0, 20), (0, 150)], 32); linea(cr, [(0, 20), (0, 150)], 17, (200, 124, 60)); caja(cr, -64, -36, 128, 62, 10); vol(cr, METAL, 8)
def f_furgo(cr, t, d):
    x = lerp(-300, 560, ease(t / .7)); b = 5 * math.sin(t * 26) * (t < .7)
    with camara(cr, 1.05, 540, 980):
        c_(cr, calle_brasil, 1230, dx=-60 * t)
        with en(cr, x, 1390 + b, 1.5): sombra(cr, 0, 4, 300); caja(cr, -270, -330, 380, 300, 22); vol(cr, BLANCO, 11); suave(cr, [(100, -260), (190, -250), (260, -140), (262, -30), (100, -30)]); vol(cr, BLANCO, 11); poli(cr, [(130, -226), (184, -220), (232, -138), (130, -138)]); vol(cr, (150, 230, 255), 7); rotulo(cr, "CÉSPED", -82, -200, 92, "golpe", 0); rollo(cr, -90, -368, 1.0); [(elipse(cr, q, -30, 50, 50), vol(cr, (52, 44, 72), 9), elipse(cr, q, -30, 22, 22), vol(cr, METAL, 5)) for q in (-170, 170)]
        polvo(cr, x - 420, 1390, clamp(t / .8), 1.0)
def f_gorras(cr, t, d):
    with camara(cr, 1.05 + .04 * ease(t / d), 540, 980):
        c_(cr, calle_brasil, 1230, dx=20); q = t > .75
        persona(cr, 250, 1400, 1.15, "feliz", (1, -.3), t, **JEFE, mi=(-130, -230), md=(180, -470), ad=-.7)
        for x, V, f in ((640, VECINA, .3), (900, VECINO, .65)):
            v = dict(V); ya = t > f + .45
            if ya: v.update(gorro="gorra", cg=TELA)
            persona(cr, x, 1390 + (x > 800) * 30, 1.05, "feliz" if ya else "normal", (-.6, -.4 if not ya else 0), t + x, **v, mi=(-150, -540 if ya else -260), md=(150, -540 if ya else -260), codos=(-1, 1) if ya else (1, -1))
            if f < t < f + .45:
                k = (t - f) / .45; gx, gy = lerp(430, x, k), lerp(850, 800, k) - 260 * math.sin(k * math.pi)
                with en(cr, gx, gy, 1.0, k * 6): cr.move_to(-80, 30); cr.curve_to(-84, -70, 78, -74, 80, 28); cr.close_path(); vol(cr, TELA, 9); suave(cr, [(-20, 20), (80, 8), (130, 36), (30, 40)]); vol(cr, osc(TELA, .2), 7)
def f_vecinos(cr, t, d):
    x = lerp(120, 820, t / d); w = paso(t * 13, 90, 60, False)
    with camara(cr, 1.05, 540, 980):
        c_(cr, calle_brasil, 1200, dx=10); persona(cr, x, 1270, .85, "picaro", (.8, 0), t, **OBR[0], mi=(-128, -600), md=(128, -600), codos=(-1, 1), ai=-1.3, ad=-1.8, **w); saco(cr, x + 4, 1270 - 545, .85)
        for q, V, ph in ((230, VECINA, 0), (800, VECINO, 1)): persona(cr, q, 1430, 1.25, "feliz", (0, 0), t + ph, **{**V, "gorro": "gorra", "cg": TELA}, mi=(-170, -480 - 40 * math.sin(t * 12 + ph)), md=(150, -250), gc=.06 * math.sin(t * 6 + ph))

def corte(cr, t, k=1.0, z=1.0, noche=True):
    """La tienda, el banco y el túnel por debajo. k = 0–1 lo que han cavado."""
    y = 640; c_(cr, subsuelo, y); tienda(cr, 210, y + 4, .56)
    with en(cr, 850, y + 4, .62): caja(cr, -300, -760, 600, 766, 8); vol(cr, (120, 150, 220), 12, d=.05); [(caja(cr, -250 + a * 130, -700 + b * 120, 90, 80, 6), vol(cr, AMARILLO if (a * 3 + b) % 4 == 0 else (50, 60, 130), 7)) for a in range(4) for b in range(4)]; poli(cr, [(-330, -760), (0, -860), (330, -760)]); vol(cr, (240, 200, 120), 11); caja(cr, -80, -190, 160, 196, 8); vol(cr, (90, 50, 60), 9)
    p = [(210, y + 6), (210, 1010), (300, 1080), (lerp(300, 850, clamp((k - .2) / .8)), 1080)]
    for w, c in ((150, INK), (126, (60, 30, 44))): linea(cr, p[:3] + ([p[3]] if k > .2 else []), w, c)
    n = int((p[3][0] - 300) / 88); [(caja(cr, 306 + i * 88, 1022, 16, 118, 4), vol(cr, (206, 134, 70), 5)) for i in range(n + 1) if k > .2]; [(halo(cr, 356 + i * 88, 1050, 90, (255, 230, 130), .8), elipse(cr, 356 + i * 88, 1046, 11, 13), vol(cr, (255, 246, 160), 4)) for i in range(n) if k > .2]
    [linea(cr, [(180, y + 60 + i * 62), (240, y + 60 + i * 62)], 10, (206, 134, 70)) for i in range(6)]
    return p[3][0]
def f_corte(cr, t, d):
    k = ease(t / (d * .8))
    with camara(cr, lerp(1.7, 1.06, k), lerp(200, 540, k), lerp(300, 950, k)):
        corte(cr, t, .85)
        for i in range(3): f = (t * .35 + i / 3) % 1; x = lerp(770, 330, f); persona(cr, x, 1140, .165, "normal", (-1, 0), t + i, flip=True, **OBR[i], **paso(t * 11 + i)); saco(cr, x - 4, 1052, .3)
    flecha(cr, 860, 1330, 640, 1180, .3, 46, k=ease((t - .6) / .4))
def f_luz(cr, t, d):
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 980):
        c_(cr, galeria, 1230); f = .5 + .5 * math.sin(t * 11); persona(cr, 380, 1400, 1.2, "feliz", (.5, -.5), t, **OBR[0], mi=(-150, -210), md=(150, -540), gd="agarra", ad=-1.3)
        with en(cr, 566, 730, 1.7): linea(cr, [(0, -420), (0, -60)], 8); halo(cr, 0, 0, 230, (255, 236, 130), .9 if t > .2 else .2); elipse(cr, 0, 0, 52, 60); vol(cr, (255, 246, 150) if t > .2 else (120, 110, 130), 8); caja(cr, -24, -86, 48, 36, 6); vol(cr, METAL, 6)
        persona(cr, 860, 1330, .95, "susto" if t < .4 else "feliz", (-.7, -.5), t, **OBR[2], mi=(-140, -440), md=(130, -220))
def f_aire(cr, t, d):
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 980):
        c_(cr, galeria, 1230, dx=20)
        with en(cr, 540, 560, 1.5): caja(cr, -230, -90, 460, 170, 26); vol(cr, BLANCO, 11); caja(cr, -200, 26, 400, 32, 12); vol(cr, (60, 60, 100), 7); elipse(cr, 180, -40, 14, 14); vol(cr, VERDE, 5)
        for i in range(6): f = (t * 1.3 + i / 6) % 1; x = 300 + i * 96; linea(cr, [(x + 16 * math.sin(f * 9 + q), 680 + 250 * f + q * 24) for q in range(5)], 12, (200, 244, 255), .9 * math.sin(f * math.pi), curva=True)
        poli(cr, [(230, 1330), (330, 1100), (860, 1100), (900, 1330)]); vol(cr, (255, 90, 120), 10); [linea(cr, [(300 + i * 120, 1330), (370 + i * 110, 1108)], 26, BLANCO, .9) for i in range(5)]
        persona(cr, 540, 1420, 1.15, "chulo", (0, .1), t, **OBR[1], mi=(-190, -470), ai=-2.2, md=(150, -330), gd="agarra", ad=-1.2, gc=.05 * math.sin(t * 3))
        with en(cr, 728, 1000, 1.1): poli(cr, [(-46, -90), (46, -90), (28, 30), (-28, 30)]); vol(cr, (255, 170, 40), 8); linea(cr, [(10, -70), (44, -160)], 12, ROJO); elipse(cr, -40, -92, 28, 28); vol(cr, (255, 230, 80), 6)
def f_monte(cr, t, d):
    k = ease(t / (d * .6))
    with camara(cr, 1.04 + .05 * ease(t / d), 540, 1000):
        c_(cr, calle_brasil, 1230); h = 720 * k; suave(cr, [(-60, 1330), (160, 1330 - h * .5), (420, 1330 - h), (640, 1330 - h * .95), (900, 1330 - h * .5), (1140, 1330), (540, 1360)]); vol(cr, (176, 104, 58), 13, d=.05); g = np.random.default_rng(2)
        for i in range(22): x = g.uniform(180, 900); elipse(cr, x, 1330 - g.uniform(.03, .5) * h, 26, 18); vol(cr, (140, 78, 50), 6)
        [saco(cr, q, 1400, .9, r) for q, r in ((120, -.1), (930, .1))]; persona(cr, 540, 1350 - h * .95, .72, "agotado", (0, .3), t, **OBR[0], mi=(-150, -300), md=(150, -300), sombra_=False); pala(cr, 662, 1200 - h * .95, .8, .1 * math.sin(t * 6))
    rotulo(cr, "¿30 TONELADAS?", 540, 330, 130, "golpe", -.03, (t - .35) / .3, maxw=820)
def f_cuenta(cr, t, d):
    with camara(cr, 1.04 + .05 * ease(t / d), 540, 950):
        c_(cr, oficina, 1230, (90, 80, 200)); caja(cr, 150, 380, 780, 560, 14); vol(cr, (190, 116, 60), 12); caja(cr, 180, 410, 720, 500, 8); vol(cr, (30, 96, 80), 8, brillo=False)
        with en(cr, 540, 560): caja(cr, -260, -60, 520, 120, 60); vol(cr, (176, 104, 58), 8); elipse(cr, 232, 0, 34, 58); vol(cr, (90, 46, 40), 7); linea(cr, [(-250, 92), (250, 92)], 8, BLANCO); texto(cr, "80 METROS", 0, 136, 66, "golpe", BLANCO, fondo=0, borde=0)
        texto(cr, "+40 TONELADAS", 640, 820, 108 * rebote((t - .7) / .3) if t > .7 else .01, "golpe", AMARILLO, maxw=470)
        maestro(cr, 215, 1430, .98, "chulo", (.6, -.5), t, mi=(-120, -230), md=(190, -400 + 16 * math.sin(t * 7)), gd="señala", ad=-.7); [saco(cr, 640 + i * 150, 1400, .95, .05 * (-1) ** i) for i in range(3)]
def f_cavan(cr, t, d):
    g = math.sin(t * 11)
    with camara(cr, 1.07, 540, 980, 0, 5 * max(0, g), 0):
        c_(cr, galeria, 1230, dx=-20)
        for i, x in enumerate((250, 700)):
            q = math.sin(t * 11 + i * 2); persona(cr, x, 1400 - 20 * i, 1.12, "enfado" if i == 0 else "agotado", (.8, .2), t + i, **OBR[i], mi=(60, -400 - 90 * q), md=(170, -390 - 110 * q), gi="agarra", gd="agarra", incl=.14 - .1 * q, atras="i"); pico(cr, x + 200, 1400 - 20 * i - 470 * 1.12 - 100 * q, 1.15, .5 - .9 * q)
        for i in range(9): f = (t * 2.2 + i / 9) % 1; elipse(cr, 990 - 330 * f, 900 - 260 * math.sin(f * 2.6) + 380 * f, 24, 18); vol(cr, (150, 86, 54), 6)
def f_ochenta(cr, t, d):
    with camara(cr, 1.05, 540, 950):
        x = corte(cr, t, lerp(.2, 1, ease(t / (d * .85)))); q = math.sin(t * 16); persona(cr, x + 4, 1140, .17, "enfado", (1, 0), t, **OBR[0], md=(180, -400 - 100 * q), mi=(100, -380 - 80 * q)); polvo(cr, x + 40, 1130, (t * 2.4) % 1, .45)
        linea(cr, [(240, 1220), (x, 1220)], 22); linea(cr, [(240, 1220), (x, 1220)], 10, AMARILLO); [linea(cr, [(q, 1192), (q, 1248)], 16, INK) for q in (240, x)]
    rotulo(cr, f"{int(8 + 72 * ease(t / (d * .85)))} METROS", 540, 1340, 120, "golpe", -.02, t / .25)
def f_techo(cr, t, d):
    with camara(cr, 1.05 + .07 * ease(t / d), 540, 900):
        c_(cr, galeria, 1230); [persona(cr, x, 1400 + dy, 1.1, "duda", (.1 * s, -1), t + i, **OBR[i], mi=(-120, -230), md=(130, -500) if i == 1 else (130, -240), gd="señala" if i == 1 else "abierta", ad=-1.4 if i == 1 else None, gc=.05 * math.sin(t * 4 + i)) for i, (x, dy, s) in enumerate(((210, 0, 1), (850, 20, -1)))]
        [texto(cr, "?", 540 + 150 * i, 520 + 50 * abs(i) + 20 * math.sin(t * 6 + i), 210 if i == 0 else 130, "golpe", AMARILLO, giro=.15 * i) for i in (-1, 0, 1)]
def f_banco(cr, t, d):
    k = ease(t / .5)
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 800):
        c_(cr, boveda, 860, (60, 120, 190), False); monton(cr, 540, 900, 900, 520, 5); caja(cr, -40, 880, 1160, 150, 6); vol(cr, (190, 196, 214), 12); g = np.random.default_rng(1); [(elipse(cr, g.uniform(0, 1080), g.uniform(905, 1005), 14, 9), plano(cr, (150, 156, 180), 3)) for _ in range(34)]
        cr.rectangle(-W, 1030, 3 * W, H); vol(cr, (150, 84, 52), 10, som=0); caja(cr, 220, 1060, 640, 700, 60); vol(cr, (60, 30, 44), 12, brillo=False); halo(cr, 540, 1160, 380, (255, 230, 130), .7)
        [persona(cr, x, 1620, .95, "feliz" if t > .5 else "susto", (.1, -1), t + i, **OBR[i], mi=(-150, -540 - 20 * math.sin(t * 16)), md=(150, -540 - 20 * math.cos(t * 16)), codos=(-1, 1), sombra_=False) for i, x in enumerate((390, 690))]
    rotulo(cr, "BANCO CENTRAL", 540, 330, 150, "golpe", -.03, (t - .15) / .3, maxw=860)
def f_viernes(cr, t, d):
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 980):
        c_(cr, subsuelo, 1180); 
        with en(cr, 700, 1184, 1.0): caja(cr, -300, -760, 600, 766, 8); vol(cr, (120, 150, 220), 12, d=.05); [(caja(cr, -250 + a * 130, -700 + b * 120, 90, 80, 6), vol(cr, (50, 60, 130), 7)) for a in range(4) for b in range(4)]; poli(cr, [(-330, -760), (0, -850), (330, -760)]); vol(cr, (240, 200, 120), 11); caja(cr, -90, -200, 180, 206, 8); vol(cr, (90, 50, 60), 9)
        halo(cr, 200, 420, 260, (255, 250, 200), .8); elipse(cr, 200, 420, 70, 70); vol(cr, (255, 246, 196), 8); persona(cr, 300, 1350, 1.05, "feliz", (-.6, 0), t, **BANCA, flip=True, **paso(t * 9)); bocadillo(cr, "¡HASTA EL LUNES!", 440, 560, 78, (t - .2) / .3, (-90, 130))
def f_rompe(cr, t, d):
    k = clamp((t - .15) / .3); tem = 14 * math.exp(-t * 3)
    with camara(cr, 1.07, 540, 1000, 0, tem * math.sin(t * 60), tem * math.cos(t * 51)):
        c_(cr, boveda, 1130, (60, 120, 190), False); monton(cr, 150, 1180, 460, 420, 6); monton(cr, 950, 1180, 460, 420, 7); grietas(cr, 540, 1330, 430, 13, 3, k); elipse(cr, 540, 1330, 250 * k, 96 * k); vol(cr, (50, 26, 40), 12, brillo=False)
        if k > .3:
            cr.save(); cr.rectangle(0, -H, W, H + 1340); elipse(cr, 540, 1335, 240 * k, 90 * k); cr.clip(); persona(cr, 540, 1700 - 160 * rebote(k), 1.2, "feliz", (math.sin(t * 5), -.2), t, **OBR[0], mi=(-210, -470), md=(210, -470), sombra_=False); cr.restore()
        for i in range(9): a = -.3 - i * .32; r = 640 * ease(t / .6); caja(cr, 540 + math.cos(a) * r - 30, 1250 + math.sin(a) * r + 500 * t * t - 24, 60, 48, 8); vol(cr, (190, 196, 214), 7)
    rotulo(cr, "¡CRAC!", 540, 340, 190, "golpe", -.05, (t - .15) / .25)
def f_camara(cr, t, d):
    with camara(cr, 1.04 + .06 * ease(t / d), 540, 850):
        c_(cr, boveda, 1230, (60, 120, 190), False); camaravig(cr, 520, 500, 2.2, .1 * math.sin(t * 3), t < .75, t); w = paso(t * 10, 80, 50); x = lerp(120, 900, t / d); persona(cr, x, 1400, 1.0, "picaro", (0, -1), t, **OBR[1], **{**w, "mi": (-130, -600), "md": (130, -600), "ai": -1.3, "ad": -1.8}, codos=(-1, 1)); fajo_(cr, x, 710, .05 * math.sin(t * 9), 2.0)
def f_nograba(cr, t, d):
    g = np.random.default_rng(int(t * 14))
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 950):
        c_(cr, oficina, 1230, (60, 150, 170)); caja(cr, 170, 420, 740, 560, 40); vol(cr, (80, 76, 120), 13); caja(cr, 220, 466, 640, 450, 24); vol(cr, (40, 44, 80), 9, brillo=False); cr.save(); caja(cr, 224, 470, 632, 442, 22); cr.clip(); [(cr.rectangle(g.uniform(220, 840), g.uniform(470, 900), g.uniform(20, 120), 12), plano(cr, (210, 220, 250), 0, g.uniform(.15, .6))) for _ in range(70)]; cr.restore()
        texto(cr, "SIN GRABAR", 540, 690, 150, "golpe", ROJO, giro=-.05, maxw=560); caja(cr, 440, 970, 200, 60, 8); vol(cr, (80, 76, 120), 9); caja(cr, 100, 1020, 880, 60, 12); vol(cr, (190, 116, 60), 11)
        persona(cr, 540, 1640, 1.15, "agotado", (0, .4), t, **{**POLI, "ropa": (90, 110, 150)}, mi=(-170, -330), md=(170, -330), gc=.14 * math.sin(t * 2.2), cc=(0, 10 * math.sin(t * 2.2)), sombra_=False)
def f_pasan(cr, t, d):
    with camara(cr, 1.05, 540, 980):
        c_(cr, galeria, 1230, dx=-20 * t); x = lerp(980, 420, ease(t / d) * .7 + .3 * t / d); linea(cr, [(x - 60, 1260), (220, 1080)], 20); linea(cr, [(x - 60, 1260), (220, 1080)], 9, (240, 210, 140))
        with en(cr, x + 130, 1390, 1.35, .04 * math.sin(t * 14)): sombra(cr, 0, 4, 240); monton(cr, 0, -150, 330, 300, 3, .9); caja(cr, -190, -190, 380, 180, 50); vol(cr, (40, 130, 230), 11); [linea(cr, [(-186, q), (186, q)], 9, osc((40, 130, 230), .35)) for q in (-140, -60)]
        s = math.sin(t * 9); persona(cr, 170, 1400, 1.12, "agotado", (.8, .2), t, **OBR[2], mi=(60, -300), md=(110 - 20 * s, -290), gi="agarra", gd="agarra", ai=.3, ad=.3, incl=-.16 - .05 * s); gotas(cr, 150, 690, t, 3, 1.1)
    rotulo(cr, "3,5 TONELADAS", 540, 340, 140, "golpe", -.03, (t - .35) / .3, maxw=820)
def eiffel(cr, x, y, h, c=(214, 140, 70)):
    with en(cr, x, y, h / 1000):
        cr.move_to(-250, 0); cr.curve_to(-130, -200, -80, -420, -36, -960); cr.line_to(36, -960); cr.curve_to(80, -420, 130, -200, 250, 0); cr.line_to(140, 0); cr.curve_to(110, -150, -110, -150, -140, 0); cr.close_path(); vol(cr, c, 13); [linea(cr, [(-q * .9, -yy), (q * .9, -yy - 60)], 9, osc(c, .4)) for yy, q in ((250, 100), (330, 84), (480, 60), (560, 52), (650, 44), (740, 38))]; [linea(cr, [(q * .9, -yy), (-q * .9, -yy - 60)], 9, osc(c, .4)) for yy, q in ((250, 100), (330, 84), (480, 60), (560, 52), (650, 44), (740, 38))]
        for yy, q in ((210, 150), (430, 92)): caja(cr, -q, -yy, 2 * q, 34, 6); vol(cr, cla(c, .2), 9)
        linea(cr, [(0, -960), (0, -1030)], 16)
def f_torre(cr, t, d):
    k = ease(t / (d * .65)); n = int(20 * k) + 1
    with camara(cr, 1.03 + .04 * ease(t / d), 540, 950):
        c_(cr, calle_medieval_no, 1230); eiffel(cr, 330, 1330, 880); g = np.random.default_rng(3); [fajo_(cr, 800 + g.uniform(-9, 9), 1306 - i * 42, g.uniform(-.06, .06), 1.35, ((96, 200, 110), (80, 184, 120))[i % 2]) for i in range(n)]
        maestro(cr, 566, 1430, .82, "susto" if t > .6 else "picaro", (.8, -.8), t, mi=(-120, -300), md=(140, -430)); linea(cr, [(560, 426), (900, 426)], 10, BLANCO, .8) if k > .95 else None
def calle_medieval_no(cr, y):
    """Prado de París a pleno día."""
    grad(cr, 0, y, (30, 140, 250), (120, 215, 255), (250, 240, 200)); [nube(cr, W * a, b, e) for a, b, e in ((.12, 420, .9), (.85, 330, 1.2), (.6, 620, .7))]; [(caja(cr, i * 150 - 30, y - 150 - (i * 53) % 70, 146, 260, 6), vol(cr, (240, 214, 180), 8), caja(cr, i * 150 - 36, y - 190 - (i * 53) % 70, 158, 46, 14), vol(cr, (110, 130, 180), 8)) for i in range(-1, 9)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (90, 200, 90), 10, som=0, brillo=False); [(elipse(cr, i * 170 - 40, y + 10, 90, 60), vol(cr, (50, 170, 80), 8)) for i in range(8)]; cr.rectangle(-W, y + 30, 3 * W, 2 * H); vol(cr, (110, 214, 100), 8, som=0, brillo=False)
def f_finde(cr, t, d):
    q = min(1, int(t / (d * .5)))
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 950):
        c_(cr, oficina, 1230, (80, 180, 200)); caja(cr, 300, 400, 480, 520, 16); vol(cr, BLANCO, 12); caja(cr, 300, 400, 480, 130, 16); vol(cr, ROJO, 10); texto(cr, ("SÁBADO", "DOMINGO")[q], 540, 466, 100, "golpe", BLANCO, fondo=0, borde=0); texto(cr, ("6", "7")[q], 540, 730, 290, "golpe", (60, 40, 90), fondo=.05, borde=0)
        persona(cr, 230, 1420, 1.05, "feliz", (0, 0), t, **{**BANCA, "ropa": (255, 120, 90)}, mi=(-150, -400), md=(170, -400), incl=.07 * math.sin(t * 5))
def f_lunes(cr, t, d):
    q = t > .3
    with camara(cr, 1.06 + .08 * ease(t / .4), 540, 950, 0, 7 * math.sin(t * 50) * math.exp(-t * 2), 0):
        c_(cr, boveda, 1130, (60, 120, 190), False); [fajo_(cr, x, y, r, 1.0) for x, y, r in ((160, 1240, .3), (900, 1210, -.4), (820, 1420, .2))]; grietas(cr, 760, 1300, 330, 11, 3); elipse(cr, 760, 1300, 200, 78); vol(cr, (50, 26, 40), 12, brillo=False)
        persona(cr, 360, 1410, 1.3, "panico" if q else "feliz", (.9, .5), t, **BANCA, mi=(-150, -560) if q else (-130, -230), md=(170, -560) if q else (150, -240), codos=(-1, 1) if q else (1, -1)); gotas(cr, 360, 600, t, 3, 1.3) if q else None
    rotulo(cr, "¡VACÍO!", 540, 330, 180, "golpe", -.05, (t - .35) / .25)
def f_monton(cr, t, d):
    with camara(cr, 1.04 + .06 * ease(t / d), 540, 980):
        c_(cr, oficina, 1230, (240, 90, 130)); monton(cr, 540, 1360, 1150, 760, 4, 1.15); 
        persona(cr, 540, 1420, 1.15, "panico" if t > .4 else "feliz", (math.sin(t * 6), -.3), t, **JEFE, mi=(-160, -520), md=(160, -520), codos=(-1, 1)); gotas(cr, 540, 690, t, 3, 1.2)
def f_alfombra(cr, t, d):
    q = 12 * math.sin(t * 13)
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 1000):
        c_(cr, oficina, 1230, (240, 90, 130), dx=20); suave(cr, [(60, 1400), (180, 1130 + q), (420, 960 - q), (680, 980 + q), (900, 1150 - q), (1020, 1400), (540, 1430)]); vol(cr, (130, 60, 190), 14, d=.07); [linea(cr, [(110 + i * 100, 1412), (110 + i * 100, 1450)], 14, AMARILLO) for i in range(9)]; [(suave(cr, [(260 + i * 190, 1300), (300 + i * 190, 1230), (340 + i * 190, 1300), (300 + i * 190, 1360)]), vol(cr, (250, 190, 60), 8)) for i in range(3)]
        for x, y, r in ((90, 1370, .4), (980, 1360, -.4), (300, 1400, .1), (760, 1410, -.2)): fajo_(cr, x, y, r, 1.1)
        persona(cr, 540, 1060 + abs(q), .95, "panico", (0, .8), t, **JEFE, mi=(-170, -160), md=(170, -160), ai=1.4, ad=1.7, sombra_=False); gotas(cr, 540, 440, t, 3, 1.1)
VEN = dict(piel=(250, 204, 164), pelo=(40, 30, 50), peinado="corto", bigote=True, ropa=(250, 250, 255), pant=(200, 40, 80), manga=(250, 250, 255))
def conce(cr, y):
    """Concesionario de coches con banderines."""
    grad(cr, 0, y, (20, 130, 250), (110, 215, 255), (240, 250, 220)); caja(cr, 60, y - 760, 960, 780, 12); vol(cr, (255, 236, 200), 12, d=.04); caja(cr, 110, y - 560, 860, 560, 10); vol(cr, (150, 226, 255), 10); [linea(cr, [(110 + i * 215, y - 556), (110 + i * 215, y)], 14, BLANCO) for i in range(1, 4)]; rotulo(cr, "COCHES", 540, y - 660, 130, "golpe", 0)
    linea(cr, [(-60, 260), (540, 380), (1140, 260)], 8, curva=True); [(poli(cr, [(i * 100 - 30, 290 + 50 * math.sin(i / 10 * math.pi)), (i * 100 + 40, 290 + 50 * math.sin((i + .7) / 10 * math.pi)), (i * 100 + 5, 370 + 50 * math.sin(i / 10 * math.pi))]), vol(cr, (ROJO, AMARILLO, VERDE, AZUL)[i % 4], 7)) for i in range(11)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (150, 150, 180), 10, som=0, brillo=False); [linea(cr, [(W / 2 + i * 300, y + 6), (W / 2 + i * 620, H * 1.1)], 14, BLANCO, .8) for i in range(-3, 4)]
def f_conce(cr, t, d):
    with camara(cr, 1.05 + .04 * ease(t / d), 540, 980):
        c_(cr, conce, 1230); auto(cr, 540, 1290, 1.2, ROJO); persona(cr, 220, 1420, 1.12, "picaro", (.8, 0), t, **JEFE, mi=(-130, -230), md=(180, -420), gd="señala", ad=-.2); persona(cr, 880, 1420, 1.12, "feliz", (-.8, 0), t, **VEN, flip=False, mi=(-170, -330 - 20 * math.sin(t * 10)), md=(150, -240))
def f_once(cr, t, d):
    n = min(11, int(t / .055) + 1); cs = (ROJO, AMARILLO, VERDE, AZUL, NARANJA, MORADO, ROSA, (40, 200, 200), BLANCO, (90, 90, 120), (160, 220, 60))
    with camara(cr, 1.04, 540, 1000):
        c_(cr, conce, 900)
        for i in range(n): f, c = divmod(i, 3); auto(cr, 190 + c * 350 + (175 if f == 3 else 0), 930 + f * 165, .74 * rebote((t - i * .055) / .2), cs[i], t)
    rotulo(cr, f"×{n}", 540, 560, 230, "golpe", -.05, t / .2)
def f_paga(cr, t, d):
    k = clamp((t - .15) / .3)
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 950):
        c_(cr, oficina, 1230, (60, 170, 220)); persona(cr, 760, 1390, 1.15, "susto" if k > .5 else "feliz", (-.5, .6), t, **VEN, mi=(-190, -470), md=(190, -470)); persona(cr, 250, 1390, 1.15, "chulo", (.8, .2), t, **JEFE, mi=(-130, -240), md=(200, -380), ad=.6)
        caja(cr, 60, 1180, 960, 60, 12); vol(cr, (190, 116, 60), 11); caja(cr, 110, 1236, 860, 260, 6); vol(cr, (160, 90, 50), 11); monton(cr, 540, 1190 - 500 * (1 - rebote(k)), 480, 330, 8, .95) if k > 0 else None
def cegonha(cr, x, y, e, t, anda=0.0, lleno=False):
    """Camión que lleva coches en dos pisos (mira a la derecha)."""
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 620); [auto(cr, -430 + i * 300, -372, .6, (ROJO, AMARILLO, VERDE)[i], 0) for i in range(3)]; [auto(cr, -430 + i * 300, -112, .6, (AZUL, NARANJA, MORADO)[i], 0) for i in range(3)]
        [(caja(cr, -620, q, 940, 34, 8), vol(cr, (70, 90, 160), 9)) for q in (-368, -112)]; [linea(cr, [(q, -100), (q, -360)], 24) for q in (-600, 300)]; [linea(cr, [(q, -100), (q, -360)], 11, (120, 140, 210)) for q in (-600, 300)]
        suave(cr, [(330, -70), (330, -380), (480, -390), (590, -330), (620, -180), (622, -70)]); vol(cr, (240, 60, 70), 12); poli(cr, [(470, -350), (560, -320), (590, -210), (470, -210)]); vol(cr, (160, 230, 255), 8); caja(cr, 590, -130, 44, 36, 8); vol(cr, AMARILLO, 6)
        for q in (-500, -380, 180, 480): elipse(cr, q, -44, 52, 52); vol(cr, (52, 44, 72), 10); elipse(cr, q, -44, 22, 22); vol(cr, METAL, 5)
def f_camion(cr, t, d):
    x = lerp(-500, 180, ease(t / .8)); 
    with camara(cr, 1.05, 540, 980):
        c_(cr, carretera, 1200, dx=-90 * ease(t / .8)); cegonha(cr, x, 1330, .82, t); linea(cr, [(975, 900), (1000, 780)], 26); linea(cr, [(975, 900), (1000, 780)], 13, METAL); persona(cr, 825, 1430, 1.0, "enfado", (-1, 0), t, **POLI, mi=(-190, -420), ai=TAU / 2, md=(176, -480), gd="agarra", ad=-1.2, codos=(1, 1))
        elipse(cr, 1000, 740, 66, 66); vol(cr, ROJO, 9); texto(cr, "ALTO", 1000, 740, 56, "golpe", BLANCO, fondo=0, borde=0)
def f_relleno(cr, t, d):
    k = clamp((t - .35) / .25); g = np.random.default_rng(5)
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 980, 0, 8 * math.sin(t * 55) * math.exp(-max(0, t - .35) * 4) * (t > .35), 0):
        c_(cr, carretera, 1200, dx=-40); auto(cr, 470, 1400, 1.75, ROJO, 0, True); monton(cr, 560, 1050, 330, 230, 3, 1.0) if k else None
        for i in range(24):
            if k: a = -TAU / 4 + g.uniform(-1.1, 1.1); v = g.uniform(500, 1100); q = t - .35; fajo_(cr, 520 + math.cos(a) * v * q, 1010 + math.sin(a) * v * q + 620 * q * q, g.uniform(-1, 1) + q * 5, 1.0)
        persona(cr, 900, 1420, 1.15, "panico" if k else "duda", (-.9, .1), t, **POLI, mi=(-160, -540) if k else (-150, -300), md=(150, -540) if k else (130, -230), codos=(-1, 1) if k else (1, -1))
    rotulo(cr, "¡SORPRESA!", 540, 340, 160, "golpe", -.05, (t - .4) / .25)
def f_condena(cr, t, d):
    with camara(cr, 1.04 + .05 * ease(t / d), 540, 980):
        c_(cr, celda, 1230); [persona(cr, 90 + i * 225, 1290, .85, ("agotado", "enfado", "agotado", "duda", "agotado")[i], (.3 * math.sin(t * 2 + i), .3), t + i, **{**(OBR[i % 3]), "gorro": None, "ropa": (255, 140, 60)}, mi=(-110, -230), md=(110, -230)) for i in range(5)]
        persona(cr, 540, 1430, 1.12, "agotado", (0, .5), t, **{**JEFE, "gorro": None, "ropa": (255, 140, 60)}, mi=(-130, -400), md=(130, -400), gi="agarra", gd="agarra", ai=-1.5, ad=-1.6)
        for i in range(7): linea(cr, [(i * 180, -60), (i * 180, 1500)], 40); linea(cr, [(i * 180, -60), (i * 180, 1500)], 24, METAL)
    rotulo(cr, f"{int(119 * ease(t / 1.0))} CONDENADOS", 540, 360, 140, "golpe", -.03, t / .25, maxw=880)
def f_tres(cr, t, d):
    with camara(cr, 1.04 + .05 * ease(t / d), 540, 950):
        c_(cr, calle_brasil, 1230)
        for i in range(3):
            v = max(0, t - .55 - .2 * i) if i < 2 else 0; x, y = 250 + 290 * i + (-160 + 300 * i) * v * .5, 560 - 300 * v * v - 40 * abs(math.sin(t * 5 + i))
            with en(cr, x, y, 1.0, .1 * math.sin(t * 6 + i)):
                if i < 2: al = .5 * math.sin(t * 26); [(suave(cr, [(sg * 90, -40), (sg * 190, -110 - 90 * al), (sg * 250, -30 - 120 * al), (sg * 170, 10), (sg * 90, 20)]), vol(cr, BLANCO, 9)) for sg in (-1, 1)]
                caja(cr, -125, -78, 250, 156, 14); vol(cr, (96, 200, 110), 11); elipse(cr, 0, 0, 56, 60); vol(cr, cla((96, 200, 110), .4), 7); ojos(cr, 0, -12, 22, "picaro" if i < 2 else "agotado", (0, 0), t, cla((96, 200, 110), .4)); boca(cr, 0, 32, 18, "feliz" if i < 2 else "triste", t); [(elipse(cr, sg * 95, 0, 14, 14), vol(cr, AMARILLO, 5)) for sg in (-1, 1)]
        persona(cr, 540, 1420, 1.05, "susto", (.2 * math.sin(t * 3), -1), t, **POLI, mi=(-170, -560), md=(170, -560));
def f_invis(cr, t, d):
    with camara(cr, 1.06, 540, 950):
        corte(cr, t, 1); [persona(cr, 380 + 150 * i + 20 * math.sin(t * 3 + i), 1140, .17, "picaro", (1, 0), t + i, **OBR[i], **paso(t * 8 + i)) for i in range(3)]
        for q in (-1, 1): persona(cr, 540 + q * 90 + 30 * math.sin(t * 2), 652, .42, "duda", (q, .3), t, **POLI, flip=q < 0, mi=(-120, -230), md=(140, -420))
        maestro(cr, 540, 1445, .44, "picaro", (0, -.8), t, mi=(-120, -540), md=(120, -230), gi="señala", ai=-1.5, sombra_=False)
def f_compras(cr, t, d):
    k = t > .7
    with camara(cr, 1.05 + .06 * ease(t / d), 540, 980):
        c_(cr, conce, 1230); [auto(cr, x, 1270, .8, c, 0) for x, c in ((180, AZUL), (900, AMARILLO))]; persona(cr, 480, 1420, 1.12, "susto" if k else "feliz", (.9 if k else 0, 0), t, **JEFE, mi=(-190, -330), md=(190, -330), gi="agarra", gd="agarra", ai=1.4, ad=1.7)
        for x in (260, 700): caja(cr, x - 90, 1060, 180, 200, 10); vol(cr, (250, 90, 140), 10); cr.new_path(); cr.arc(x, 1042, 44, TAU / 2, TAU); plano_borde(cr, 12); fajo_(cr, x - 20, 1032, -.3); fajo_(cr, x + 40, 1026, .3); texto(cr, "REBAJAS", x, 1140, 44, "golpe", BLANCO, fondo=0, borde=0)
        if k: persona(cr, lerp(1300, 930, ease((t - .7) / .3)), 1430, 1.1, "chulo", (-1, 0), t, **POLI, mi=(-210, -400), ai=TAU / 2 - .1, md=(130, -240))
def f_abuelos(cr, t, d):
    with camara(cr, 1.04 + .06 * ease(t / d), 540, 980):
        c_(cr, calle_londres, 1230); v = 4 * math.sin(t * 60)
        for i, (x, k) in enumerate(((200, dict(gorro="boina", cg=(120, 96, 80), ropa=(170, 120, 70), bigote=True)), (880, dict(peinado="calvo", gafas=True, ropa=(60, 130, 120))), (540, dict(peinado="corto", gafas=True, bigote=True, ropa=(170, 50, 70))))): persona(cr, x, 1330 + 90 * (i == 2), 1.0 + .15 * (i == 2), ("picaro", "chulo", "feliz")[i], (0, 0), t + i, pelo=(232, 232, 244), piel=(255, 206, 172), **k, mi=(-130, -240), md=(130, -240) if i < 2 else (100, -330), gd="agarra" if i == 2 else "abierta", ad=0 if i == 2 else None)
        with en(cr, 720 + v, 1050, 1.1): caja(cr, -110, -60, 220, 120, 24); vol(cr, ROJO, 10); caja(cr, 104, -30, 60, 60, 8); vol(cr, METAL, 8); caja(cr, 160, -18, 190, 36, 4); vol(cr, (200, 210, 230), 8); [linea(cr, [(176 + i * 40 + (t * 90) % 40, -16), (160 + i * 40 + (t * 90) % 40, 16)], 7) for i in range(4)]; caja(cr, -70, 50, 50, 100, 12); vol(cr, (52, 44, 72), 9)
    rotulo(cr, "¡SUSCRÍBETE!", 540, 340, 150, "golpe", -.04, (t - .1) / .3, maxw=820)
def f_calle2(cr, t, d):
    with camara(cr, 1.05, 540, 980):
        c_(cr, calle_brasil, 1230, dx=60 - 50 * t); tienda(cr, 560, 1240, 1.2, ("PAN", "FLORES", "ZAPATOS", "CÉSPED")[min(3, int(t / d * 4))], clamp(t / d)); maestro(cr, 230, 1430, 1.0, "duda", (.8, -.2), t, mi=(-120, -230), md=(120, -520), ad=-2, gd="abierta")

PLANOS = {
    "tienda0": [(None, f_tienda, "pop@.35"), ("saca", f_sacos, "whoosh sello@.3")],
    "mapa": [(None, f_mapa, "whoosh pop@.45 sello@.95"), ("empresa", f_casa, "whoosh ding@.5")],
    "gorras": [(None, f_cartel, "toc@.1 toc@.5"), ("furgoneta", f_furgo, "whoosh"), ("cuenta", f_gorras, "whoosh pop@.75 pop@1.1")],
    "vecinos": [(None, f_vecinos, "pop")],
    "tunel": [(None, f_corte, "boom"), ("luz", f_luz, "clac"), ("aire", f_aire, "whoosh boing@.3")],
    "tierra": [(None, f_monte, "whoosh sello@.35"), ("nosotros", f_cuenta, "papel ding@.9")],
    "metros": [(None, f_cavan, "clac clac@.5"), ("Ochenta", f_ochenta, "whoosh riser@.4"), ("qué", f_techo, "pop")],
    "banco": [(None, f_banco, "boom ding@.15")],
    "suelo": [(None, f_viernes, "whoosh pop@.25"), ("rompen", f_rompe, "boom sello@.15")],
    "camaras": [(None, f_camara, "whoosh clac@.75"), ("Pero", f_nograba, "flash")],
    "botin": [(None, f_pasan, "whoosh sello@.35"), ("Apilados", f_torre, "riser ding@1.1")],
    "lunes": [(None, f_finde, "papel papel@.6"), ("hasta", f_lunes, "boom")],
    "giro": [(None, f_monton, "boom"), ("escondes", f_alfombra, "whoosh boing@.2")],
    "coches": [(None, f_conce, "whoosh ding@.4"), ("once", f_once, "pop pop@.1 pop@.2 pop@.3 pop@.4 pop@.5"), ("Y", f_paga, "sello@.3")],
    "camion": [(None, f_camion, "whoosh clac@.8"), ("coches", f_relleno, "whoosh boom@.35")],
    "caida": [(None, f_condena, "clac sello@.9"), ("casi", f_tres, "whoosh nota@.6")],
    "ironia": [(None, f_invis, "pop"), ("delató", f_compras, "ding boom@.7")],
    "sigue": [(None, f_abuelos, "whoosh ding@.1")],
    "bucle": [(None, f_calle2, "pop pop@.45 pop@.9 pop@1.3"), ("mira", f_tienda, "whoosh")],
}
