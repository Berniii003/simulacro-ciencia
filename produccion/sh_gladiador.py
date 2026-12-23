"""Escenas del Short B6 (BILLETE SOLO IDA): ¿sobrevivirías como gladiador en el Coliseo?
Estilo VIVO (ESTILO.md): tique es el gladiador novato; el pulgar gigante es el objeto protagonista (y el mito que se desmonta).
Fuentes: Lösch et al., PLoS ONE 2014 (Éfeso, s. II–III d. C.); National Geographic (Curry, 2021); History.com (Andrews)."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B6_gladiador"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B6_gladiador_voz.json"
HOOK = "¿SOBREVIVIRÍAS COMO GLADIADOR EN EL COLISEO?"
ACCENT = ("GLADIADOR", "COLISEO?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 46.0
SFX = {"arena": "boom", "giro": "hit", "diez": "whoosh", "trampa": "hit", "cuenta": "whoosh", "bucle": "hit"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
BRONCE = (214, 150, 60)

def escena(fn):
    def sc(t, lt, s): su, cr = lienzo(); fn(cr, t, lt, s["end"] - s["start"]); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return sc

# ---------- objetos ----------
def puno(cr, x, y, e=1.0, abajo=True, c=PIEL):
    """Puño gigante con el pulgar arriba o abajo."""
    with en(cr, x, y, e, math.pi if abajo else 0):
        caja(cr, -26, -230, 60, 150, 30); vol(cr, c, 10)                         # pulgar
        caja(cr, -90, -110, 190, 170, 60); vol(cr, c, 11)                        # puño
        for i in range(4): caja(cr, 40, -96 + i * 40, 70, 40, 20); vol(cr, cla(c, .08), 7)
        caja(cr, -70, 50, 150, 120, 30); vol(cr, (240, 240, 250), 10)            # manga de toga
def escudo(cr, x, y, e=1.0, r=0.0, c=ROJO):
    with en(cr, x, y, e, r):
        caja(cr, -80, -120, 160, 240, 30); vol(cr, c, 10); elipse(cr, 0, 0, 34, 34); vol(cr, BRONCE, 7)
        for sg in (-1, 1): linea(cr, [(sg * 50, -90), (sg * 50, 90)], 8, AMARILLO, .8)
def espada(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r):
        poli(cr, [(-14, 0), (14, 0), (10, -180), (0, -210), (-10, -180)]); vol(cr, METAL, 7); caja(cr, -40, -6, 80, 20, 8); vol(cr, BRONCE, 6); caja(cr, -10, 10, 20, 60, 8); vol(cr, (120, 70, 40), 6)
def casco(cr, x, y, e=1.0, r=0.0):
    with en(cr, x, y, e, r):
        cr.move_to(-120, 20); cr.curve_to(-130, -170, 130, -170, 120, 20); cr.close_path(); vol(cr, BRONCE, 10)
        caja(cr, -150, 0, 300, 34, 16); vol(cr, cla(BRONCE, .2), 8)
        for i in range(5): elipse(cr, -60 + i * 30, -40, 9, 9); plano(cr, INK)
        suave(cr, [(-20, -150), (20, -150), (60, -230), (0, -260), (-60, -230)]); vol(cr, ROJO, 8)
def rival(cr, x, y, e, t, expr="enfado", **k):
    persona(cr, x, y, e, expr, (-1, 0), t, ropa=(170, 40, 50), gorro="casco", cg=BRONCE, barba=True, pelo=(60, 36, 30), ancho=1.15, flip=True, **k)
def gladiador(cr, x, y, e, expr, mira, t, **k):
    """tique armado: escudo en la izquierda, espada en la derecha."""
    mi = k.pop("mi", (-170, -300)); md = k.pop("md", (170, -330))
    tique(cr, x, y, e, expr, mira, t, mi=mi, md=md, gi="agarra", gd="agarra", **k)
    espada(cr, x + md[0] * e + 14 * e, y + md[1] * e, e * .9, .25)
    escudo(cr, x + mi[0] * e - 10 * e, y + mi[1] * e + 20 * e, e * .85, -.08)

# ---------- escenas ----------
@escena
def pulgar(cr, t, lt, d):
    k = ramp(lt, .3, 1.2)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO, dx=-8 * lt)
        rival(cr, 760, 1420, 1.05, t, "chulo", md=(170, -380), gd="agarra", mi=(-140, -260))
        tique(cr, 330, 1500, 1.0, "susto" if lt < 1 else "panico", (.6, -1), t, mi=(-120, -230), md=(110, -230), incl=-.15, cad=(0, -160))
        puno(cr, 540, lerp(500, 660, k), 1.2, True)

@escena
def cuadro(cr, t, lt, d):
    with camara(cr, 1.08 - .06 * ease(lt / d), 540, 950):
        capa(cr, museo, SUELO, blur=2)
        with en(cr, 540, 760, 1.0, .02 * math.sin(t * 1.5)):                        # el cuadro de 1872, con su escena
            caja(cr, -400, -330, 800, 600, 10); vol(cr, (220, 160, 50), 14)
            cr.save(); caja(cr, -350, -280, 700, 500, 6); cr.clip(); cr.translate(-350, -280); cr.scale(700 / W, 500 / H); coliseo(cr, H * .7, gente=True)
            for i in range(5): puno(cr, 150 + i * 200, 500, 1.1, True)
            cr.restore(); caja(cr, -350, -280, 700, 500, 6); plano_borde(cr, 8)
        texto(cr, "1872", 540, 1150, 110, "billete", AMARILLO, fondo=.06)
        tique(cr, 860, 1560, .85, "duda", (-1, -.6), t, mi=(-150, -260), md=(-60, -500), gd="señala", ad=-2.2)
    rotulo(cr, "UN CUADRO", 330, 300, 110, "billete", -.03, (lt - .4) / .35)

@escena
def gesto(cr, t, lt, d):
    sw = int(lt / .9) % 2
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO, blur=3)
        puno(cr, 320, 760, 1.05, True, (255, 196, 150)); puno(cr, 760, 760, 1.05, False, (255, 196, 150))
        for x, on in ((320, sw == 0), (760, sw == 1)): halo(cr, x, 760, 260, AMARILLO, .5 if on else 0)
        tique(cr, 540, 1560, .9, "duda", (-.8 if sw == 0 else .8, -.6), t, mi=(-160, -300), md=(160, -420), gd="abierta", incl=.05 * math.sin(t * 3))
    rotulo(cr, "NADIE SABE", 540, 300, 120, "billete", .03, (lt - .3) / .35, maxw=900)

@escena
def arena(cr, t, lt, d):
    f = t * 8; k = ramp(lt, 1.6, 2.2)
    with camara(cr, 1.1 - .06 * ease(lt / d), 540, 1000, 0, 4 * k * math.sin(t * 40), 0):
        capa(cr, coliseo, SUELO, dx=30 * lt)
        gladiador(cr, 540, 1420, 1.15, "susto" if lt < 1.6 else "chulo", (0, -.5), t, **{k_: v for k_, v in paso(f).items() if k_ in ("pi", "pd", "cad", "api", "apd")})
        for i in range(10): q = (t * .7 + i / 10) % 1; elipse(cr, (i * 113) % 1080, 300 + q * 700, 14, 10); plano(cr, ((255, 90, 80), (255, 210, 60), BLANCO)[i % 3])   # flores y pañuelos que caen
        if lt > 1.6:
            with en(cr, 820, 700, rebote(k)): elipse(cr, 0, 0, 110, 110); vol(cr, AMARILLO, 9); texto(cr, "$$$", 0, 0, 70, "billete", BLANCO, fondo=.05)
    rotulo(cr, "CARÍSIMO", 540, 300, 130, "billete", -.03, (lt - 1.8) / .35)

@escena
def alquiler(cr, t, lt, d):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO, blur=3)
        persona(cr, 260, 1440, 1.0, "picaro", (1, 0), t, ropa=(250, 250, 240), falda=(250, 250, 240), peinado="calvo", md=(170, -380), gd="abierta", mi=(-130, -240))   # el dueño
        persona(cr, 820, 1440, 1.0, "asco", (-1, 0), t, ropa=(120, 50, 170), peinado="rizos", pelo=(50, 30, 30), flip=True, md=(-170, -360), gd="agarra", mi=(130, -240))   # el que paga los juegos
        for i in range(6): q = (lt * 1.2 + i / 6) % 1; elipse(cr, lerp(680, 420, q), 1060 - 160 * math.sin(q * math.pi), 34, 34); vol(cr, AMARILLO, 6)
        gladiador(cr, 540, 1560, .7, "duda", (0, -.5), t, sombra_=False)
        texto(cr, "15.000", 540, 640, 80, "billete", AMARILLO, fondo=.06)
    rotulo(cr, "SI MUERES, PAGAS", 540, 300, 100, "billete", -.03, (lt - .3) / .35, maxw=940)

@escena
def galeno(cr, t, lt, d):
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, celda, SUELO, blur=2)
        caja(cr, 120, 1250, 600, 80, 20); vol(cr, MADERA, 8)                          # banco
        tique(cr, 380, 1420, 1.0, "agotado", (1, -.2), t, cad=(0, -150), pi=(-90, 0), pd=(60, 0), md=(180, -260), mi=(-140, -230))
        caja(cr, 520, 1130, 120, 50, 20); vol(cr, BLANCO, 6)                          # venda
        x = 820; persona(cr, x, 1440, 1.05, "normal", (-1, .3), t, ropa=BLANCO, barba=True, pelo=(140, 130, 130), flip=True, md=(-260, -330 + 20 * math.sin(t * 6)), gd="agarra", mi=(120, -240))
        linea(cr, [(x - 300, 1110 + 20 * math.sin(t * 6)), (x - 340, 1150)], 5, METAL)
        texto(cr, "GALENO", x, 820, 70, "billete", BLANCO, fondo=.05)
    rotulo(cr, "COMO UN ATLETA", 540, 300, 110, "billete", .03, (lt - .4) / .35, maxw=940)

def cuenco(cr, x, y, e=1.0, habas=True):
    with en(cr, x, y, e):
        elipse(cr, 0, -40, 160, 40); vol(cr, (240, 200, 120), 7)
        for i in range(14): elipse(cr, -120 + (i * 37) % 240, -50 + (i % 3) * 10, 16, 12); vol(cr, (110, 170, 80) if habas and i % 2 else (230, 190, 110), 4)
        suave(cr, [(-170, -40), (170, -40), (130, 40), (0, 60), (-130, 40)]); vol(cr, (190, 100, 60), 9)
@escena
def comida(cr, t, lt, d):
    k = ramp(lt, .4, 1.2)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, celda, SUELO, blur=2)
        with en(cr, 800, lerp(640, -300, ramp(lt, 1.6, 2.6)), 1, t * 2):                # el chuletón se va volando
            suave(cr, [(-110, -40), (40, -80), (120, -20), (90, 60), (-90, 60)]); vol(cr, (200, 70, 70), 9); elipse(cr, 20, 0, 40, 26); plano(cr, BLANCO, 5)
            linea(cr, [(-130, -90), (130, 90)], 20, ROJO); linea(cr, [(-130, 90), (130, -90)], 20, ROJO)
        caja(cr, 380, 1180, 520, 60, 14); vol(cr, MADERA, 8)
        cuenco(cr, 640, 1180, 1.0 * rebote(k))
        tique(cr, 300, 1500, 1.0, "duda" if lt < 1.6 else "asco", (1, .2), t, mi=(-150, -260), md=(160, -330), gd="abierta")
    rotulo(cr, "CEBADA Y HABAS", 540, 300, 110, "billete", -.03, (lt - .3) / .35, maxw=940)

@escena
def cebada(cr, t, lt, d):
    with camara(cr, 1.08 - .06 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO, blur=3)
        for i in range(9):                                                              # espigas de cebada
            x = 90 + i * 115; h = 260 + 80 * math.sin(i * 1.7)
            with en(cr, x, SUELO + 30, 1, .08 * math.sin(t * 2 + i)):
                linea(cr, [(0, 0), (0, -h)], 10, (200, 170, 70))
                for j in range(6): elipse(cr, -14 + (j % 2) * 28, -h + j * 26, 14, 22); vol(cr, (240, 200, 90), 4)
        gladiador(cr, 540, 1520, 1.05, "feliz", (0, -.3), t, mi=(-170, -320), md=(170, -350))
        rival(cr, 900, 1560, .8, t, "feliz", md=(140, -330), mi=(-130, -240), sombra_=False)
    rotulo(cr, "«COMEDORES DE CEBADA»", 540, 300, 90, "billete", -.03, (lt - .2) / .35, maxw=960)

@escena
def ceniza(cr, t, lt, d):
    k = ramp(lt, .6, 1.8)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, celda, SUELO, blur=2)
        with en(cr, 250, 1080):                                                         # hoguera que da la ceniza
            for i in range(3): poli(cr, [(-60 + i * 40, 60), (-40 + i * 40, -60 - 30 * math.sin(t * 9 + i)), (-20 + i * 40, 60)]); plano(cr, (255, 140 + 40 * i, 40))
            caja(cr, -100, 60, 200, 40, 14); vol(cr, (120, 70, 40), 7)
        tique(cr, 620, 1460, 1.1, "normal" if lt < 1.8 else "asco", (.2, -.6), t, md=(60, -470 + 60 * (1 - k)), gd="agarra", mi=(-150, -260), incl=-.08 * k)
        with en(cr, 680, 1460 - 470 * 1.1 + 66 * (1 - k), 1.0, -.6 * k):              # taza de ceniza
            caja(cr, -40, -60, 80, 90, 16); vol(cr, (190, 120, 70), 7); elipse(cr, 0, -60, 40, 12); plano(cr, (130, 130, 140))
        for i in range(5): q = (t * .6 + i / 5) % 1; elipse(cr, 700 + 30 * math.sin(q * 6 + i), 820 - q * 300, 20 + 20 * q, 16 + 16 * q); plano(cr, (170, 170, 180), 0, .6 * (1 - q))
    rotulo(cr, "CENIZA", 540, 300, 140, "billete", -.03, (lt - .3) / .35)

@escena
def efeso(cr, t, lt, d):
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, subsuelo, 900)
        for i, (x, y, r) in enumerate(((300, 1250, .3), (560, 1320, -.2), (790, 1220, .5))):   # huesos que brillan
            halo(cr, x, y, 120, (180, 230, 255), .4 + .2 * math.sin(t * 4 + i))
            with en(cr, x, y, 1.2, r): linea(cr, [(-60, 0), (60, 0)], 34); linea(cr, [(-60, 0), (60, 0)], 20, BLANCO); [(elipse(cr, sx * 66, sy * 13, 17, 15), vol(cr, BLANCO, 6)) for sx in (-1, 1) for sy in (-1, 1)]
        tique(cr, 700, 900, .7, "susto", (-.4, .8), t, md=(-170, -230), gd="agarra", mi=(-160, -260), incl=-.15)
        with en(cr, 540, 720 + 20 * math.sin(t * 2), .8):                             # lupa
            elipse(cr, 0, 0, 80, 80); vol(cr, (190, 230, 255), 12, som=.1); linea(cr, [(56, 56), (130, 130)], 26, (120, 70, 40))
        texto(cr, "SIGLOS II–III", 540, 1120, 70, "billete", BLANCO, fondo=.05)
    rotulo(cr, "ÉFESO", 300, 300, 130, "billete", -.03, (lt - .3) / .35)

@escena
def giro(cr, t, lt, d):
    with camara(cr, 1.25 - .15 * ease(lt / d), 540, 1050, .02):
        capa(cr, coliseo, SUELO)
        tique(cr, 430, 1460, 1.05, "susto" if lt < 1.4 else "feliz", (.6, -.6), t, cad=(0, -120), pi=(-120, 0), pd=(80, 0), mi=(-200, -200), md=(150, -380), gd="señala", ad=-1.4, incl=-.3)
        escudo(cr, 220, 1420, .7, -1.2); espada(cr, 700, 1440, .8, 1.6)
        rival(cr, 820, 1440, 1.0, t, "duda", md=(170, -330), gd="abierta", mi=(-130, -240))
    rotulo(cr, "¿MUERES?", 540, 300, 140, "billete", -.03, (lt - .1) / .3)
    if lt > 1.4: rotulo(cr, "CASI NUNCA", 540, 520, 110, "billete", .04, (lt - 1.4) / .3, maxw=900)

@escena
def diez(cr, t, lt, d):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO, blur=3)
        for i in range(10):                                                              # 10 combates: escudos en fila
            k = ramp(lt, i * .15, i * .15 + .3)
            if k <= 0: continue
            x = 150 + (i % 5) * 195; y = 760 + (i // 5) * 300
            muerte = (i == 4 and lt > 2.0) or (i == 9 and lt > 2.8)
            escudo(cr, x, y, .65 * rebote(k), 0, (90, 80, 100) if muerte else ROJO)
            if muerte: texto(cr, "†", x, y - 10, 90, "billete", BLANCO, fondo=.04)
        tique(cr, 540, 1640, .75, "duda", (0, -.6), t, mi=(-150, -260), md=(150, -260), sombra_=False)
    rotulo(cr, "1 DE CADA 5… O 10", 540, 300, 100, "billete", -.03, (lt - .4) / .35, maxw=960)

@escena
def dedo(cr, t, lt, d):
    with camara(cr, 1.06 + .05 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO)
        rival(cr, 820, 1420, 1.0, t, "normal", md=(150, -300), gd="agarra", mi=(-130, -240))
        tique(cr, 400, 1470, 1.05, "susto", (0, -1), t, cad=(0, -120), pi=(-110, 0), pd=(90, 0), md=(80, -620 - 20 * math.sin(t * 4)), gd="señala", ad=-1.57, mi=(-200, -200), incl=-.1)
        halo(cr, 480, 760, 140, AMARILLO, .6)
        escudo(cr, 190, 1430, .65, -1.4)
    rotulo(cr, "CLEMENCIA", 540, 300, 130, "billete", .03, (lt - .4) / .35, maxw=900)

@escena
def trampa(cr, t, lt, d):
    n = 1 + int(lt / .6)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000, 0, 3 * math.sin(t * 30), 0):
        capa(cr, coliseo, SUELO, blur=2)
        with en(cr, 820, 620, 1.0):                                                      # calendario que pasa hojas
            caja(cr, -150, -160, 300, 320, 20); vol(cr, BLANCO, 9); caja(cr, -150, -160, 300, 80, 20); vol(cr, ROJO, 8)
            texto(cr, f"AÑO {n}", 0, 40, 80, "billete", INK, borde=0, fondo=0)
        for i in range(3): q = (lt * 1.6 + i / 3) % 1; with_ = (820 + 200 * q, 620 - 300 * q + 500 * q * q); caja(cr, with_[0] - 80, with_[1] - 80, 160, 160, 12); plano(cr, BLANCO, 5, 1 - q)
        f = t * 10
        gladiador(cr, 380, 1460, 1.05, "agotado", (.4, 0), t, mi=(-170, -300 + 40 * math.sin(f)), md=(200 + 40 * math.sin(f), -360))
        rival(cr, 760, 1500, .9, t, "enfado", md=(200 - 40 * math.sin(f), -360), gd="agarra", mi=(-130, -240))
    rotulo(cr, "AÑO TRAS AÑO", 540, 300, 120, "billete", -.03, (lt - .3) / .35, maxw=940)

@escena
def cuenta(cr, t, lt, d):
    k = ease(lt / (d * .85)); n = min(10, int(lt / (d * .85) * 10)); p = round(100 * (8 / 9) ** n)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO, blur=4)
        for i in range(10): espada(cr, 130 + i * 92, 1060, .5, .0 if i >= n else .5); (elipse(cr, 130 + i * 92, 1100, 18, 18), plano(cr, AMARILLO)) if i < n else None
        caja(cr, 140, 680, 800, 70, 35); vol(cr, (90, 60, 90), 7)                       # barra de supervivencia
        caja(cr, 150, 690, 780 * p / 100, 50, 25); vol(cr, (90, 210, 90) if p > 50 else NARANJA, 6)
        texto(cr, f"{p} %", 540, 560, 120, "billete", AMARILLO, fondo=.06)
        tique(cr, 540, 1640, .8, "normal" if p > 60 else "susto", (0, -.8), t, mi=(-150, -260), md=(150, -260), sombra_=False)
        texto(cr, f"{n} COMBATES", 540, 1240, 60, "billete", BLANCO, fondo=.04)
    rotulo(cr, "NUESTRA CUENTA", 540, 300, 100, "billete", -.03, (lt - .2) / .35, maxw=900)

@escena
def edad(cr, t, lt, d):
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO, blur=5)
        with en(cr, 680, 1250):                                                          # lápida con relieve de gladiador
            suave(cr, [(-180, 0), (-180, -480), (-140, -560), (140, -560), (180, -480), (180, 0)]); vol(cr, (220, 210, 200), 10)
            texto(cr, "XXV", 0, -440, 90, "billete", (150, 120, 110), borde=4, fondo=0)
            escudo(cr, -50, -220, .55, 0, (190, 170, 160)); espada(cr, 70, -150, .55, .2)
        for i in range(4): f = (t * .3 + i / 4) % 1; elipse(cr, 500 + i * 80, 1250 - 60 * i, 10, 6); plano(cr, ((255, 120, 140), (255, 220, 120))[i % 2])
        tique(cr, 300, 1500, .95, "triste", (1, -.3), t, mi=(-60, -260), md=(60, -260))
    rotulo(cr, "25 AÑOS", 540, 300, 140, "billete", -.03, (lt - .3) / .35)

@escena
def bucle(cr, t, lt, d):
    k = ramp(lt, 1.6, 2.4)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, coliseo, SUELO, dx=-8 * lt)
        rival(cr, 780, 1420, 1.0, t, "duda", md=(170, -380), gd="agarra", mi=(-140, -260))
        tique(cr, 340, 1470, 1.0, "chulo", (.5, -1), t, cad=(0, -130), pi=(-110, 0), pd=(90, 0), md=(60, -620), gd="señala", ad=-1.57, mi=(-200, -200), incl=-.1)
        puno(cr, 560, lerp(560, -400, k), 1.3, True)
