"""Escenas del Short B12 (BILLETE SOLO IDA): ¿sobrevivirías a un viaje en coche en los 80? (España, agosto de 1985)
Estilo VIVO (ESTILO.md): tique viaja detrás, suelto, con una sandía que hace de pasajero de pruebas. Tragedia real: ningún accidente con personas a la vista.
Fuentes: revista Tráfico y Seguridad Vial n.º 274 (cifras de 1985) y n.º 175 (2005, cinturón trasero); DGT (cinturón: 1975 delante, 1992 detrás; fallecidos de 2024); Motorpasión (uso en 1983 y 1988, la pinza); FIVA, vía Motor16 (vehículos de 2024)."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B12_coche80"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B12_coche80_voz.json"
HOOK = "¿SOBREVIVIRÍAS A UN VIAJE EN COCHE EN LOS 80?"
ACCENT = ("COCHE", "80?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 52.0
SFX = {"atras": "whoosh", "cinturon": "hit", "delante": "whoosh", "pinza": "hit", "bebe": "whoosh", "elefante": "boom", "sandia": "boom", "cifra": "whoosh", "hoy": "whoosh", "cuenta": "hit", "pueblo": "whoosh", "normal": "hit", "bucle": "whoosh"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
COCHE = (240, 120, 40); TAPIZ = (190, 60, 80); CREMA = (255, 238, 206)
e_ = esc(globals())

# ---------- personajes y objetos ----------
def padre(cr, x, y, e, t, expr="chulo", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(60, 170, 200), pelo=(60, 36, 34), bigote=True, gafas=False, **k)
def madre(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(250, 200, 60), pelo=(120, 60, 40), peinado="rizos", **k)
def abuela(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(90, 60, 120), pelo=(220, 216, 232), peinado="moño", gafas=True, **k)
def nina(cr, x, y, e, t, expr="feliz", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(255, 120, 160), pelo=(150, 80, 40), peinado="largo", **k)
def sandia(cr, x, y, r=100, expr="feliz", mira=(0, 0), t=0.0, giro=0.0, cinto=False):
    with en(cr, x, y, r / 100, giro):
        elipse(cr, 0, 0, 122, 100); vol(cr, (60, 170, 70), 11); cr.save(); elipse(cr, 0, 0, 117, 95); cr.clip()
        for q in (-88, -44, 0, 44, 88): linea(cr, [(q * 1.0, -100), (q * 1.25 + 10, -40), (q * 1.25 - 10, 40), (q, 100)], 15, (24, 106, 60), curva=True)
        cr.restore(); linea(cr, [(0, -98), (10, -124), (34, -128)], 13, (110, 80, 40), curva=True); ojos(cr, 0, -18, 27, expr, mira, t, (60, 170, 70)); boca(cr, 0, 38, 28, expr, t)
def berlina(cr, x, y, e, t, c=COCHE, ex=1, dentro=None, baca=True, r=0.0):
    """Sedán cuadrado de los 80, de lado (mira a la derecha), con baca y maletas. dentro(cr) dibuja a los pasajeros tras los cristales."""
    with en(cr, x, y, e, r, ex):
        sombra(cr, 0, 6, 470); b = 5 * abs(math.sin(t * 16)); cr.translate(0, -b)
        poli(cr, [(-250, -240), (-190, -430), (130, -430), (230, -240)]); vol(cr, c, 12)
        for p in ([(-222, -246), (-172, -408), (-34, -408), (-34, -246)], [(-8, -246), (-8, -408), (120, -408), (202, -246)]):
            poli(cr, p); plano(cr, (150, 226, 255), 9)
        if dentro: cr.save(); [poli(cr, p) for p in ([(-222, -246), (-172, -408), (-34, -408), (-34, -246)], [(-8, -246), (-8, -408), (120, -408), (202, -246)])]; cr.clip(); dentro(cr); cr.restore()
        [(poli(cr, p), plano_borde(cr, 10)) for p in ([(-222, -246), (-172, -408), (-34, -408), (-34, -246)], [(-8, -246), (-8, -408), (120, -408), (202, -246)])]
        suave(cr, [(-430, -90), (-436, -220), (-400, -250), (-240, -256), (240, -256), (400, -232), (440, -200), (440, -90), (400, -70), (-400, -70)]); vol(cr, c, 13)
        cr.rectangle(-424, -168, 852, 16); plano(cr, CREMA, 6); linea(cr, [(-20, -250), (-20, -84)], 7); linea(cr, [(-210, -250), (-200, -90)], 7); linea(cr, [(200, -250), (180, -90)], 7); [(caja(cr, q, -222, 54, 16, 8), vol(cr, METAL, 5)) for q in (-96, 90)]
        caja(cr, 392, -206, 46, 46, 8); vol(cr, (255, 246, 170), 8); caja(cr, -440, -206, 34, 50, 6); vol(cr, ROJO, 7); [(caja(cr, q, -100, 80, 34, 12), vol(cr, METAL, 8)) for q in (-462, 384)]
        for q in (-262, 268):
            elipse(cr, q, -72, 82, 82); vol(cr, (50, 42, 70), 11)
            with en(cr, q, -72, 1, t * 11): elipse(cr, 0, 0, 44, 44); vol(cr, METAL, 8); [linea(cr, [(-34 * math.cos(a), -34 * math.sin(a)), (34 * math.cos(a), 34 * math.sin(a))], 7) for a in (0, TAU / 6, TAU / 3)]
        if baca:
            linea(cr, [(-200, -452), (140, -452)], 16); [linea(cr, [(q, -452), (q, -430)], 14) for q in (-180, -30, 120)]
            for a, w, h, cc in ((-196, 150, 96, (150, 84, 50)), (-40, 120, 70, (60, 150, 170)), (86, 60, 110, (230, 70, 90))): caja(cr, a, -462 - h, w, h, 12); vol(cr, cc, 9); linea(cr, [(a + w * .3, -462 - h), (a + w * .3, -464)], 8, AMARILLO); caja(cr, a + w * .5 - 18, -478 - h, 36, 20, 8); plano_borde(cr, 8)
def carretera85(cr, t, y=1270, v=900):
    """Nacional de dos carriles que corre hacia la izquierda, con hitos y quitamiedos."""
    cr.rectangle(-W, y, 3 * W, 330); vol(cr, (112, 104, 132), 10, som=0, brillo=False); [cr.rectangle(-W, q, 3 * W, 9) or plano(cr, BLANCO, 0, .85) for q in (y + 22, y + 296)]
    for i in range(-1, 6): x = (i * 300 - t * v) % 1800 - 300; poli(cr, [(x, y + 150), (x + 150, y + 150), (x + 140, y + 176), (x - 14, y + 176)]); plano(cr, BLANCO)
    for i in range(3): x = (i * 620 - t * v * .9) % 1860 - 300; caja(cr, x, y - 120, 60, 130, 26); vol(cr, BLANCO, 8); caja(cr, x + 4, y - 112, 52, 40, 18); vol(cr, ROJO, 5)
def f_campo(cr): campo85(cr, 1260)
def f_plaza(cr): plaza_pueblo(cr, SUELO)
def asiento(cr, y=1240):
    """Asiento trasero visto desde delante: luneta con campo, bandeja, respaldo de skay."""
    grad(cr, 0, H, (120, 60, 70), (170, 84, 80), (120, 50, 70)); caja(cr, 60, 330, 960, 420, 70); vol(cr, INK, 0); cr.save(); caja(cr, 80, 350, 920, 380, 56); cr.clip(); cr.save(); cr.translate(0, -400); capa(cr, f_campo); cr.restore(); cr.restore(); caja(cr, 80, 350, 920, 380, 56); plano_borde(cr, 20)
    caja(cr, -60, 720, 1200, 70, 20); vol(cr, (90, 50, 60), 11); caja(cr, -80, 780, 1240, 620, 60); vol(cr, TAPIZ, 13, d=.05); [linea(cr, [(x, 800), (x, 1380)], 8, osc(TAPIZ, .4)) for x in range(60, 1080, 120)]; caja(cr, -80, 1350, 1240, 800, 50); vol(cr, cla(TAPIZ, .1), 13, d=.03); [linea(cr, [(x, 1380), (x * 1.2 - 108, 1960)], 8, osc(TAPIZ, .4)) for x in range(60, 1080, 120)]
def perrito(cr, x, y, e, t):
    """El perrito que mueve la cabeza en la bandeja."""
    with en(cr, x, y, e): suave(cr, [(-60, 0), (-64, -60), (-10, -76), (54, -60), (60, 0)]); vol(cr, (190, 120, 60), 8); cr.translate(40, -70); cr.rotate(.22 * math.sin(t * 9)); [(suave(cr, [(sg * 34, -60), (sg * 66, -40), (sg * 56, 14), (sg * 36, -6)]), vol(cr, (130, 76, 44), 7)) for sg in (-1, 1)]; elipse(cr, 0, -30, 48, 44); vol(cr, (214, 140, 74), 8); ojos(cr, 0, -40, 15, "feliz"); elipse(cr, 0, -16, 12, 9); plano(cr, INK)
def sentado(fn, cr, x, y, e, t, expr, mira=(0, 0), **k):
    b = 8 * math.sin(t * 9 + x); fn(cr, x, y + b, e, t, expr, mira, **{**dict(sombra_=False, pi=(-66, -30), pd=(66, -30), cad=(0, -190)), **k})
def ti(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): tique(cr, x, y, e, expr, mira, t, mochila=False, **k)
def f_asiento(cr): asiento(cr)
def cabina(cr):
    """Los dos asientos de delante vistos de frente, por el parabrisas."""
    grad(cr, 0, H, (120, 60, 70), (170, 84, 80), (120, 50, 70)); caja(cr, 300, 420, 480, 260, 40); vol(cr, (160, 226, 255), 14, brillo=False)
    for x in (270, 810): caja(cr, x - 220, 740, 440, 900, 80); vol(cr, TAPIZ, 13, d=.06); caja(cr, x - 120, 600, 240, 170, 50); vol(cr, cla(TAPIZ, .1), 12); [linea(cr, [(x + q, 800), (x + q, 1600)], 8, osc(TAPIZ, .4)) for q in (-110, 0, 110)]
def salpicadero(cr):
    suave(cr, [(-300, 2300), (-300, 1500), (200, 1420), (540, 1410), (880, 1420), (1380, 1500), (1380, 2300)]); vol(cr, (70, 50, 80), 14, d=.04); caja(cr, 470, 1590, 300, 110, 14); vol(cr, (40, 30, 50), 9); [(elipse(cr, q, 1645, 24, 24), vol(cr, METAL, 6)) for q in (500, 740)]; caja(cr, 540, 1612, 160, 66, 6); plano(cr, (250, 200, 90), 6)
def volante(cr, x, y, r, a=0.0):
    with en(cr, x, y, 1, a): elipse(cr, 0, 0, r, r * .8); cr.set_line_width(56); col(cr, INK); cr.stroke(); elipse(cr, 0, 0, r, r * .8); cr.set_line_width(36); col(cr, (90, 70, 100)); cr.stroke(); [(linea(cr, [(0, 0), p], 40), linea(cr, [(0, 0), p], 24, (90, 70, 100))) for p in ((-r + 20, -10), (r - 20, -10), (0, r * .7))]; elipse(cr, 0, 0, 54, 46); vol(cr, (120, 100, 130), 9)
def banda(cr, p, c=(70, 74, 100)): linea(cr, p, 58, curva=True); linea(cr, p, 40, c, curva=True); linea(cr, p, 8, cla(c, .4), curva=True)
def elefante_(cr, x, y, e, t, expr="normal", mira=(0, 0)):
    with en(cr, x, y, e):
        G = (140, 160, 200); [(suave(cr, [(sg * 90, -60), (sg * 250, -150), (sg * 290, 30), (sg * 190, 150), (sg * 90, 90)]), vol(cr, G, 12), suave(cr, [(sg * 120, -30), (sg * 220, -80), (sg * 240, 30), (sg * 180, 100), (sg * 120, 60)]), vol(cr, (250, 170, 180), 6)) for sg in (-1, 1)]
        suave(cr, [(-200, 420), (-210, 210), (-90, 110), (90, 110), (210, 210), (200, 420)]); vol(cr, G, 12); elipse(cr, 0, 0, 156, 150); vol(cr, cla(G, .06), 12); ojos(cr, 0, -40, 38, expr, mira, t, G, 1.5); s = 30 * math.sin(t * 4); tubo(cr, [(0, 40), (10 + s * .3, 190), (60 + s, 260)], 72, cla(G, .06), 10); [linea(cr, [(-26 + s * .1, 110 + 34 * i), (34 + s * .1, 106 + 34 * i)], 6) for i in range(3)]

# ---------- escenas ----------
@e_
def pregunta(cr, t, lt, d):
    k = ease(lt / d)
    with camara(cr, 1.42 - .32 * k, 420, 1180, .008 * math.sin(t * 3)):
        capa(cr, f_campo, dx=60 - 120 * k); carretera85(cr, t)
        def dentro(cr): ti(cr, -112, 6 + 5 * math.sin(t * 9), .6, t, "panico", (.5, -.3), sombra_=False, mi=(-110, -420), md=(110, -420)); padre(cr, 84, -10, .56, t, "chulo", (.7, 0), sombra_=False)
        b = 10 * abs(math.sin(t * 7)); berlina(cr, 540 + 20 * math.sin(t * 2), 1530 - b, 1.12, t, dentro=dentro, r=.012 * math.sin(t * 9))
        f = (t * .9) % 1.6; sandia(cr, 330 - 8 * math.sin(t * 9), 930 - b - 130 * abs(math.sin(t * 5)), 74, "panico" if lt > .4 else "feliz", (.3, .4), t, .25 * math.sin(t * 6)); [polvo(cr, 40 - 30 * i, 1530, ((t * 1.8 + i * .4) % 1), .9, (240, 220, 180)) for i in range(2)]
@e_
def atras(cr, t, lt, d):
    k = lt > d * .32
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1080, .012 * math.sin(t * 4)):
        capa(cr, f_asiento); perrito(cr, 170, 726, .9, t)
        if lt > d * .5: sentado(abuela, cr, 170, 1640, 1.1, t, "enfado" if int(t * 1.2) % 2 else "normal", (.6, 0), mi=(-110, -230), md=(110, -230))
        if lt > d * .64: sentado(nina, cr, 920, 1620, 1.0, t, "feliz", (-.6, 0), mi=(-150, -400 - 30 * math.sin(t * 9)), md=(110, -250))
        sentado(ti, cr, 540, 1660, 1.16, t, "feliz" if not k else "agotado" if lt > d * .64 else "duda", (0, 0) if not k else (.7 * math.sin(t * 3), 0), mi=(-96, -270), md=(96, -270))
        if lt > d * .78: f = rebote((lt - d * .78) / .3); sandia(cr, 540, 1660 - 310 + 8 * math.sin(t * 9) - 300 * (1 - f), 112, "feliz", (0, 0), t, .08 * math.sin(t * 5))
    rotulo(cr, "AGOSTO DE 1985", 540, 290, 110, "billete", -.03, (lt - .3) / .3, maxw=920)
@e_
def cinturon(cr, t, lt, d):
    k = ramp(lt, d * .48, d * .56)
    with camara(cr, 1.06 + .08 * ease(lt / d), 540, 1080, .01 * math.sin(t * 4)):
        capa(cr, f_asiento, blur=2); sentado(ti, cr, 540, 1660, 1.3, t, "duda" if k < .5 else "susto", (.8 * math.sin(t * 4), .4) if k < .5 else (0, -.6), mi=(-210 - 20 * math.sin(t * 8), -300), md=(210 + 20 * math.sin(t * 8), -300))
        if k < .5: [texto(cr, "?", 540 + sg * 330, 860 + 30 * math.sin(t * 5 + sg), 200, "billete", AMARILLO, giro=.2 * sg) for sg in (-1, 1)]
        else:
            u = (lt - d * .52); y0 = 1985 + int(clamp(u / (d * .3)) * 7)
            with en(cr, 880, 660, rebote(u / .3), .05 * math.sin(t * 5)): caja(cr, -150, -140, 300, 310, 20); vol(cr, BLANCO, 12); caja(cr, -150, -140, 300, 84, 20); vol(cr, ROJO, 9); texto(cr, str(y0), 0, 58, 118, "billete", (70, 40, 90), borde=0, fondo=0, maxw=260); [(elipse(cr, q, -140, 15, 26), vol(cr, METAL, 6)) for q in (-80, 80)]
    rotulo(cr, "¿Y MI CINTURÓN?" if k < .5 else "DETRÁS: 1992", 540, 290, 112, "billete", -.03, (lt - .2) / .3 if k < .5 else (lt - d * .54) / .3, maxw=930)
@e_
def delante(cr, t, lt, d):
    n = int(clamp((lt - d * .4) / (d * .4)) * 7 + .01)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1080):
        capa(cr, f_campo, blur=2, dx=-20 * lt)
        for i in range(10):
            x, y = 150 + (i % 5) * 195, 960 + (i // 5) * 400; j = [0, 7, 3, 9, 1, 5, 8, 2, 6, 4][i]; sin_ = j < n
            caja(cr, x - 86, y - 250, 172, 330, 36); vol(cr, TAPIZ, 9); persona(cr, x, y + 200, .56, "chulo" if sin_ else "normal", (0, 0), t + i, ropa=((60, 170, 200), (90, 190, 90), (250, 190, 60), (180, 110, 220), (240, 110, 90))[(i * 3) % 5], pelo=((60, 36, 34), (150, 90, 40), (40, 30, 40))[i % 3], bigote=i % 3 == 0, peinado=("corto", "rizos", "calvo", "largo")[i % 4], sombra_=False, mi=(-90, -260), md=(90, -260))
            cr.save(); cr.rectangle(x - 96, y + 84, 192, 130); plano(cr, (70, 50, 80), 8); cr.restore(); volante(cr, x, y + 110, 62)
            if not sin_: linea(cr, [(x + 38, y - 14), (x - 40, y + 72)], 24); linea(cr, [(x + 38, y - 14), (x - 40, y + 72)], 14, (70, 74, 110))
            else: z = rebote((lt - d * .4 - j * d * .057) / .2); [(linea(cr, p, 34), linea(cr, p, 19, ROJO)) for q in [40 * z] for p in ([(x - q, y + 26 - q), (x + q, y + 26 + q)], [(x + q, y + 26 - q), (x - q, y + 26 + q)])]
    rotulo(cr, "OBLIGATORIO" if lt < d * .36 else f"{n} DE CADA 10: NO", 540, 300, 115, "billete", -.03, (lt - .1) / .3 if lt < d * .36 else 1, maxw=930)
@e_
def pinza(cr, t, lt, d):
    k = ramp(lt, d * .3, d * .42)
    with camara(cr, 1.06 + .12 * ease(lt / d), 540, 1000):
        capa(cr, cabina, blur=2); padre(cr, 540, 1960, 1.75, t, "enfado" if k < .5 else "chulo", (0, .5) if k < .5 else (.5, 0), sombra_=False, mi=(-150, -240), md=(20, -330) if k < .5 else (150, -250), gd="agarra")
        s = 46 * k; banda(cr, [(830, 1060), (690 - s, 1300 + 1.6 * s), (380, 1640 + s)]); capa(cr, salpicadero)
        if k > 0:
            with en(cr, 800, 1210 - 420 * (1 - rebote(k)), 1.45, .5 + .05 * math.sin(t * 6)): [(poli(cr, [(sg * 6, -96), (sg * 50, -110), (sg * 34, 0), (sg * 44, 80), (sg * 12, 96), (sg * 2, 30)]), vol(cr, (250, 200, 110), 8)) for sg in (-1, 1)]; elipse(cr, 0, -6, 24, 20); vol(cr, METAL, 6); ojos(cr, 0, -58, 14, "picaro"); 
            flecha(cr, 1000, 850, 860, 1090, -.3, 50, k=ramp(lt, d * .5, d * .62))
    rotulo(cr, "¡UNA PINZA!", 540, 300, 130, "billete", -.03, (lt - d * .42) / .3, maxw=900)
@e_
def bebe(cr, t, lt, d):
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 1080, .008 * math.sin(t * 4)):
        capa(cr, cabina); sentado(padre, cr, 270, 1750, 1.2, t, "chulo", (.4, 0), mi=(-110, -240), md=(110, -260), gi="agarra", gd="agarra"); sentado(madre, cr, 810, 1750, 1.2, t, "normal", (-.2, .4), mi=(-100, -250), md=(110, -250), gi="agarra", gd="agarra")
        nino(cr, 810, 1725 + 8 * math.sin(t * 9), .7, t)
        capa(cr, salpicadero); volante(cr, 270, 1560, 150, .08 * math.sin(t * 3))
        flecha(cr, 540, 960, 690, 1290, .3, 46, k=ramp(lt, d * .35, d * .5))
    rotulo(cr, "EN BRAZOS", 540, 300, 135, "billete", -.03, (lt - d * .45) / .3)
def nino(cr, x, y, e, t): persona(cr, x, y, e, "feliz", (0, 0), t, ropa=(110, 200, 120), pelo=(200, 130, 50), sombra_=False, mi=(-170, -420 - 30 * math.sin(t * 10)), md=(170, -420 + 30 * math.sin(t * 10)))
@e_
def elefante(cr, t, lt, d):
    h = d * .58
    if lt < h:                                                       # la báscula
        k = ramp(lt, h * .5, h * .78)
        with camara(cr, 1.05 + .06 * lt / h, 540, 1050):
            capa(cr, f_campo, blur=3); caja(cr, 250, 1450, 580, 90, 20); vol(cr, (60, 150, 190), 12); caja(cr, 200, 1400, 680, 60, 24); vol(cr, METAL, 11)
            with en(cr, 540, 1400, 1.2 + .06 * k, 0): cr.scale(1 + .2 * k, 1 - .1 * k); tique(cr, 0, 0, 1, "normal" if k < .3 else "panico", (0, .7), t, mochila=False, mi=(-150, -270 - 90 * k), md=(150, -270 - 90 * k))
            elipse(cr, 540, 1610, 150, 150); vol(cr, BLANCO, 13); [linea(cr, [(540 + 118 * math.cos(a), 1610 + 118 * math.sin(a)), (540 + 138 * math.cos(a), 1610 + 138 * math.sin(a))], 7) for a in [TAU * i / 12 for i in range(12)]] ; a = -2.4 + 4.6 * k + .04 * math.sin(t * 40) * k; linea(cr, [(540, 1610), (540 + 104 * math.cos(a), 1610 + 104 * math.sin(a))], 17, ROJO)
        rotulo(cr, f"{int(round(lerp(70, 3000, k), -1)):,}".replace(",", ".") + " KG", 540, 300, 145, "billete", -.03, (lt - .2) / .3, maxw=900)
    else:
        u = lt - h; L = d - h; g = ease(u / (L * .5))
        with camara(cr, 1.05 + .06 * u / L, 540, 1050, 0, 0, 8 * math.sin(t * 40) * (g < 1)):
            capa(cr, cabina); elefante_(cr, 520, 760 + 200 * (1 - g), 1.5, t, "picaro", (-.6, .4)); caja(cr, 60, 840, 420, 800, 80); vol(cr, TAPIZ, 13, d=.06); [linea(cr, [(270 + q, 890), (270 + q, 1600)], 8, osc(TAPIZ, .4)) for q in (-110, 0, 110)]
            sentado(padre, cr, 270, 1780, 1.2, t, "panico", (.8, -.7), mi=(-110, -240), md=(110, -260), gi="agarra", gd="agarra"); caja(cr, 660, 960, 420, 700, 80); vol(cr, TAPIZ, 13, d=.06); capa(cr, salpicadero); volante(cr, 270, 1560, 150, 0); gotas(cr, 270, 880, t, 4, 1.2)
        rotulo(cr, "¡UN ELEFANTE!", 540, 290, 120, "billete", .03, (u - .5) / .3, maxw=900)
def sc_sandia(t, lt, s): su, cr = lienzo(); _sandia(cr, t, lt, s["end"] - s["start"]); return acabado(su)
def _sandia(cr, t, lt, d):
    """Prueba de choque con sandías: la suelta empuja a la de delante. Sin personas."""
    c = d * .46; z = lt > c; f = clamp(lt / c); q = lt - c; vib = 18 * math.sin(t * 60) * z * (1 - clamp(q / .5))
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050, 0, vib, 0):
        capa(cr, f_pruebas); x0 = lerp(-330, 0, ease(f) * f)
        caja(cr, 900, 760, 300, 720, 14); vol(cr, (190, 186, 206), 13); [(poli(cr, [(900, 800 + 130 * i), (990, 860 + 130 * i), (900, 920 + 130 * i)]), plano(cr, AMARILLO if i % 2 else INK, 6)) for i in range(5)]
        with en(cr, 470 + x0, 1400):
            for a, w in ((-300, 1), (90, 1)): suave(cr, [(a - 40, -120), (a - 90, -430), (a - 20, -450), (a + 30, -180), (a + 190, -190), (a + 200, -110)]); vol(cr, TAPIZ, 12)
            caja(cr, -400, -120, 800, 60, 20); vol(cr, COCHE, 12); [(elipse(cr, p, -40, 62, 62), vol(cr, (50, 42, 70), 11), elipse(cr, p, -40, 26, 26), vol(cr, METAL, 7)) for p in (-270, 260)]
            k = ramp(q, 0, .16) if z else 0; e2 = 44 * k
            sandia(cr, 190 + e2, -290, 96, "susto" if not z else "panico", (-.8, 0) if z else (.6, 0), t); banda(cr, [(86, -420), (190 + e2 * 1.2, -290), (270, -150)], (60, 70, 120))
            sandia(cr, lerp(-200, 10 + e2, k), -290 - 110 * math.sin(math.pi * k), 96, "feliz" if not z else "panico", (.7, 0), t, 1.2 * k)
        if z and q < .5: 
            with en(cr, 610, 970, 2.0 * rebote(q / .15), .2): poli(cr, [((130 if i % 2 else 74) * math.cos(TAU * i / 18), (130 if i % 2 else 74) * math.sin(TAU * i / 18)) for i in range(18)]); vol(cr, AMARILLO, 8)
        tique(cr, 890, 1880, .8, "duda" if not z else "panico", (-.8, -.7), t, sombra_=False, mi=(-150, -430 if z else -280), md=(120, -300)); 
    rotulo(cr, "SUELTA" if not z else "EL DE DELANTE", 540, 300, 125, "billete", -.03, (lt - .3) / .3 if not z else (q - .5) / .3, maxw=920)
def f_pruebas(cr):
    grad(cr, 0, SUELO + 220, (40, 60, 130), (90, 120, 200), (200, 200, 240)); [(caja(cr, i * 230 - 60, 160, 190, 120, 10), vol(cr, (255, 246, 200), 8), halo(cr, i * 230 + 35, 220, 190, (255, 246, 200), .5)) for i in range(6)]
    for i in range(6): cr.rectangle(i * 230 - 90, 300, 26, 1200); vol(cr, (120, 140, 200), 7, som=0)
    cr.rectangle(-W, 700, 3 * W, 60); plano(cr, AMARILLO, 8); [(poli(cr, [(i * 90, 760), (i * 90 + 45, 760), (i * 90 + 80, 700), (i * 90 + 35, 700)]), plano(cr, INK)) for i in range(-3, 14)]; cr.rectangle(-W, 1450, 3 * W, 900); vol(cr, (150, 150, 180), 10, som=0, brillo=False); [linea(cr, [(540 + i * 200, 1460), (540 + i * 420, 2000)], 6, (110, 110, 150)) for i in range(-4, 5)]
@e_
def cifra(cr, t, lt, d):
    h = d * .66; k = lt > h
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050):
        capa(cr, f_ocaso85, dx=-14 * lt)
        n = 17; [(sombra(cr, x, y + 4, 40), cr.save(), cr.translate(x, y), elipse(cr, 0, -16, 34, 20), vol(cr, BLANCO, 6), cr.restore(), caja(cr, x - 13, y - 104, 26, 90, 6), vol(cr, (255, 246, 224), 6), halo(cr, x, y - 128, 74 + 8 * math.sin(t * 9 + i), (255, 200, 90), .8), elipse(cr, x + 2 * math.sin(t * 11 + i), y - 126, 12, 22), plano(cr, (255, 170, 40), 5)) for i in range(n) for x, y in [((130 + (i % 6) * 164) if i < 6 else (212 + (i - 6) * 164) if i < 11 else (130 + (i - 11) * 164), 1160 + 125 * (0 if i < 6 else 1 if i < 11 else 2))] if lt > .2 + i * h * .045]
        tique(cr, 540, 1080, .8, "agotado", (0, .7), t, mochila=False, mi=(-30, -250), md=(30, -250), gi="puño", gd="puño")
    rotulo(cr, "1985: 6.374" if not k else "17 AL DÍA", 540, 300, 130, "billete", -.03, (lt - .4) / .3 if not k else (lt - h) / .3, maxw=930)
def f_ocaso85(cr): meseta(cr, 1010, "ocaso", 0, 96)
def barras(cr, x, y, h, c, s, k):
    caja(cr, x - 120, y - h * k, 240, h * k + 10, 14); vol(cr, c, 12); texto(cr, s, x, y - h * k - 60, 92, "billete", BLANCO) if k > .6 else None
@e_
def hoy(cr, t, lt, d):
    k = ramp(lt, .1, d * .4); m = lt > d * .62
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1050):
        capa(cr, f_campo, blur=3); y = 1400
        if not m: barras(cr, 230, y, 640, (230, 70, 70), "6.374", 1); barras(cr, 580, y, 180, (90, 200, 100), "1.785", k); [texto(cr, s, x, y - 60, 66, "billete", BLANCO) for s, x in (("1985", 230), ("2024", 580))]
        else:
            u = lt - d * .62; q = min(3, 1 + int(u / .35)); auto(cr, 260, 1010, .85, COCHE, t)
            [auto(cr, 690, 820 + 190 * i, .85 * rebote((u - .25 * i) / .25), ((90, 200, 100), (60, 170, 230), (180, 110, 230))[i], t) for i in range(3) if u > .25 * i]; texto(cr, "1985", 260, 1110, 84, "billete", BLANCO); texto(cr, "2024", 640, 1300, 84, "billete", BLANCO)
        tique(cr, 920, 1720, .82, "normal", (-.8, -.5), t, sombra_=False, mi=(-160, -430), md=(110, -250), gi="señala", ai=-2.4)
    rotulo(cr, "MUERTOS EN UN AÑO" if not m else "EL TRIPLE DE VEHÍCULOS", 540, 290, 88, "billete", -.03, (lt - .1) / .3 if not m else (lt - d * .64) / .3, maxw=940)
@e_
def cuenta(cr, t, lt, d):
    n = int(clamp((lt - d * .45) / (d * .35)) * 10 + .01)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050):
        capa(cr, f_clase85); caja(cr, 70, 450, 940, 620, 20); vol(cr, MADERA, 13); caja(cr, 100, 480, 880, 560, 10); vol(cr, (30, 100, 80), 9)
        [texto(cr, s, 300, 590 + 130 * i, 78, "billete", c, maxw=380) for i, (s, c) in enumerate((("1985", AMARILLO), ("544", BLANCO))) if lt > .3 + i * .5]; [texto(cr, s, 760, 590 + 130 * i, 78, "billete", c, maxw=380) for i, (s, c) in enumerate((("2024", AMARILLO), ("53", BLANCO))) if lt > .6 + i * .5]; linea(cr, [(540, 520), (540, 790)], 9, BLANCO); texto(cr, "por millón de vehículos", 540, 850, 50, "billete", BLANCO, fondo=.03, maxw=820)
        [(auto(cr, 170 + 83 * i, 990, .17, COCHE, 0)) for i in range(n)]
        tique(cr, 270, 1740, .95, "duda" if n < 9 else "susto", (.5, -.8), t, mi=(-140, -250), md=(190, -470 + 10 * math.sin(t * 14)), gd="agarra"); sandia(cr, 790, 1350, 115, "normal" if n < 9 else "susto", (-.2, -.8), t, .04 * math.sin(t * 3)); [(elipse(cr, 790 + s * 31, 1330, 38, 42), plano_borde(cr, 11)) for s in (-1, 1)]
    rotulo(cr, "×10" if n >= 10 else "LA CUENTA", 540, 300, 150 if n >= 10 else 125, "billete", -.03, (lt - d * .8) / .3 if n >= 10 else (lt - .1) / .3)
def f_clase85(cr): grad(cr, 0, SUELO, (250, 170, 90), (255, 200, 120), (255, 226, 160)); [(cr.rectangle(i * 130, -300, 60, 1600), plano(cr, BLANCO, 0, .12)) for i in range(-2, 12)]; cr.rectangle(-W, SUELO - 30, 3 * W, 40); vol(cr, (190, 100, 60), 9, som=0); damas(cr, SUELO, (255, 230, 190), (220, 140, 100))
@e_
def pueblo(cr, t, lt, d):
    k = ease(lt / (d * .45)); p = ramp(lt, d * .5, d * .6)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1050):
        capa(cr, f_plaza); berlina(cr, lerp(-500, 330, k), 1400, .82, t * (1 - k), ex=1); polvo(cr, 60, 1400, (lt - d * .3) / .6, 1.4)
        if p > 0: tique(cr, 660, 1580, 1.2 * rebote(p), "feliz", (0, 0), t, mi=(-110, -640 - 14 * abs(math.sin(t * 7))), md=(110, -640 - 14 * abs(math.sin(t * 7)))) ; sandia(cr, 660, 1580 - 1.2 * 700 - 90 - 17 * abs(math.sin(t * 7)), 105 * rebote(p), "feliz", (0, 0), t, .06 * math.sin(t * 7)); abuela(cr, 960, 1440, .85, t, "feliz", (-.5, 0), mi=(-150, -420), md=(130, -420))
    rotulo(cr, "¡HAS LLEGADO!", 540, 300, 118, "billete", -.03, (lt - d * .2) / .3, maxw=900) if p <= 0 else None
@e_
def normal(cr, t, lt, d):
    k = lt > d * .55
    with camara(cr, 1.05 + .09 * ease(lt / d), 540, 1080, .008 * math.sin(t * 4)):
        capa(cr, f_asiento); perrito(cr, 890, 726, .9, t); sentado(abuela, cr, 190, 1640, 1.1, t, "feliz", (0, 0), mi=(-110, -230), md=(110, -230)); sentado(nina, cr, 890, 1620, 1.0, t, "feliz", (0, 0), mi=(-110, -230), md=(110, -250)); sentado(ti, cr, 540, 1660, 1.16, t, "feliz" if not k else "susto", (0, 0), mi=(-96, -270), md=(96, -270)); sandia(cr, 540, 1350 + 8 * math.sin(t * 9), 112, "feliz" if not k else "duda", (0, -.6), t)
    rotulo(cr, "«TODO NORMAL»", 540, 290, 118, "billete", -.03, (lt - d * .5) / .3, maxw=920)
@e_
def bucle(cr, t, lt, d):
    with camara(cr, 1.05 + .1 * ease(lt / d), 540, 1050):
        capa(cr, f_salita); padre(cr, 320, 1540, 1.08, t, "duda" if lt < d * .55 else "susto", (.8, 0), mi=(-120, -250), md=(190, -500) if lt < d * .55 else (170, -330)); tique(cr, 790, 1540, 1.08, "picaro", (-.9, 0), t, mi=(-190, -400), md=(120, -250), gi="señala", ai=3.0)
        with en(cr, 790, 470, .56): caja(cr, -340, -230, 680, 460, 16); vol(cr, (240, 190, 70), 13); caja(cr, -300, -190, 600, 380, 6); vol(cr, (130, 210, 250), 9); cr.save(); caja(cr, -296, -186, 592, 372, 6); cr.clip(); cr.rectangle(-400, 90, 800, 200); vol(cr, (240, 200, 90), 6, som=0); berlina(cr, 0, 150, .56, 0); cr.restore()
def f_salita(cr): salita(cr, SUELO)
