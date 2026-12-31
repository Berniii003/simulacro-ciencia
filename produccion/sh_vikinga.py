"""Escenas del Short B13 (BILLETE SOLO IDA): ¿sobrevivirías al invierno en una casa vikinga? (hacia 870; experimento danés de 2011-2012)
Estilo VIVO (ESTILO.md): tique vive en la casa y el malo es una nube de humo con cara. Los vikingos, sin cuernos en el casco.
Fuentes: Christensen y Ryhl-Svendsen, Indoor Air (2014, resumen); EXARC Journal (casas de Moesgård y Bork, leña, temperaturas, CO); Museo Nacional de Dinamarca (casas sin ventanas ni chimenea, animales en un extremo); Berkeley Earth (equivalencia con cigarros); OMS 2021 (15 µg/m³ al día)."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B13_vikinga"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B13_vikinga_voz.json"
HOOK = "¿SOBREVIVIRÍAS AL INVIERNO EN UNA CASA VIKINGA?"
ACCENT = ("CASA", "VIKINGA?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 49.0
SFX = {"casa": "whoosh", "ventanas": "hit", "vaca": "whoosh", "prueba": "whoosh", "lena": "boom", "grados": "whoosh", "sensor": "boom", "limite": "hit", "cigarros": "hit", "bebe": "whoosh", "agachado": "whoosh", "viento": "boom", "novatos": "whoosh", "salida": "whoosh", "bucle": "hit"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
e_ = esc(globals())

# ---------- personajes y objetos ----------
PIELES = (176, 130, 100)
def f_dentro(cr): casa_vikinga(cr, SUELO)
def f_fiordo(cr): fiordo(cr, SUELO)
def f_dia(cr): fiordo(cr, SUELO, "dia")
def f_llano(cr): fiordo(cr, SUELO, "dia", montes=False)
def manto(cr):
    """Capa de piel sobre los hombros (se pasa como delante=)."""
    cr.save(); cr.translate(0, -196)
    suave(cr, [(-96, -190), (-60, -228), (60, -228), (96, -190), (116, -110), (84, -128), (56, -92), (28, -126), (0, -90), (-28, -126), (-56, -92), (-84, -128), (-116, -110)]); vol(cr, PIELES, 9); [linea(cr, [(q, -180), (q + 6, -156)], 6, osc(PIELES, .4)) for q in (-66, -30, 10, 44, 76)]; cr.restore()
def ti(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): tique(cr, x, y, e, expr, mira, t, mochila=False, **{**dict(delante=manto), **k})
def vikingo(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, **{**dict(ropa=(200, 70, 60), pelo=(230, 130, 40), barba=True, gorro="casco", cg=(160, 170, 196), ancho=1.12), **k})
def vikinga_(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, **{**dict(ropa=(60, 130, 190), falda=(60, 130, 190), pelo=(250, 200, 90), peinado="largo"), **k})
def volunt(cr, x, y, e, t, i=0, expr="feliz", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, **{**dict(ropa=((255, 120, 40), (120, 80, 220), (40, 180, 160))[i], gorro=("gorra", None, "boina")[i], cg=(240, 60, 90), peinado=("corto", "moño", "rizos")[i], gafas=i == 1), **k})
def capa_humo(cr, y, t, a=1.0, n=9):
    """Manto de humo pegado al techo, hasta y."""
    for j in range(3):
        for i in range(n): elipse(cr, -80 + i * 156 + 60 * math.sin(t * .6 + j * 2 + i), y - 70 - 190 * (2 - j) + 26 * math.sin(t * 1.3 + i * 1.7 + j), 150, 118); plano(cr, ((176, 160, 196), (150, 134, 176), (128, 112, 160))[2 - j], 0, .8 * a)
    cr.rectangle(-W, -W, 3 * W, W + y - 560); plano(cr, (128, 112, 160), 0, .8 * a)
def vaca_(cr, x, y, e, t, expr="normal", mira=(0, 0), ex=1):
    """Vaca lanuda y rubia, de lado, cabeza a la derecha."""
    with en(cr, x, y, e, 0, ex):
        L = (226, 130, 60); sombra(cr, 0, 4, 330); tubo(cr, [(-260, -300), (-330, -220 + 20 * math.sin(t * 3)), (-320 + 30 * math.sin(t * 3), -110)], 20, L, 7)
        for q in (-200, -90, 90, 190): tubo(cr, [(q, -150), (q, -20)], 50, osc(L, .12)); caja(cr, q - 32, -34, 64, 38, 10); vol(cr, (80, 50, 60), 8)
        suave(cr, [(-280, -120), (-300, -320), (-120, -370), (120, -360), (280, -320), (270, -120), (200, -96), (150, -130), (90, -90), (30, -130), (-40, -90), (-110, -130), (-180, -92)]); vol(cr, L, 12)
        with en(cr, 270, -330 + 8 * math.sin(t * 2.4)):
            for sg in (-1, 1): suave(cr, [(sg * 80, -70), (sg * 190, -90), (sg * 230, -190), (sg * 200, -190), (sg * 150, -130), (sg * 70, -110)]); vol(cr, (255, 240, 206), 9); suave(cr, [(sg * 90, -50), (sg * 170, -60), (sg * 180, -10), (sg * 100, 0)]); vol(cr, L, 9)
            suave(cr, [(-100, -90), (0, -126), (100, -90), (96, 40), (70, 110), (-70, 110), (-96, 40)]); vol(cr, L, 11); ojos(cr, 0, -14, 32, expr, mira, t, L); elipse(cr, 0, 80, 86, 54); vol(cr, (255, 180, 170), 9); [(elipse(cr, sg * 30, 70, 11, 14), plano(cr, (150, 60, 80))) for sg in (-1, 1)]
            suave(cr, [(-90, -90), (-40, -140), (40, -140), (90, -90), (50, -36), (24, -70), (0, -30), (-26, -70), (-52, -36)]); vol(cr, cla(L, .2), 8)
def tronco(cr, x, y, w=230, r=44, a=0.0):
    with en(cr, x, y, 1, a): caja(cr, -w / 2, -r, w, 2 * r, r * .7); vol(cr, (150, 88, 56), 9); linea(cr, [(-w * .3, -r * .3), (w * .15, -r * .25)], 6, (100, 54, 40)); elipse(cr, w / 2 - 8, 0, r * .62, r); vol(cr, (244, 194, 124), 8); elipse(cr, w / 2 - 8, 0, r * .3, r * .5); col(cr, (190, 124, 66)); cr.set_line_width(6); cr.stroke()
def cuna(cr, x, y, e, t, expr="normal", mira=(0, 0)):
    with en(cr, x, y, e, .05 * math.sin(t * 2.2)):
        sombra(cr, 0, 6, 240); suave(cr, [(-150, -190), (0, -230), (150, -190), (170, -110), (-170, -110)]); vol(cr, (246, 232, 214), 9)
        with en(cr, 0, -230, .95): elipse(cr, 0, 0, 100, 96); vol(cr, PIEL, 10); suave(cr, [(-112, 10), (-116, -90), (0, -136), (116, -90), (112, 10), (70, -52), (0, -70), (-70, -52)]); vol(cr, (120, 190, 220), 9); ojos(cr, 0, 0, 27, expr, mira, t, PIEL); boca(cr, 0, 54, 20, "normal" if expr != "feliz" else "feliz", t); rubor(cr, 0, 34, 66)
        suave(cr, [(-180, -140), (0, -160), (180, -140), (176, -60), (-176, -60)]); vol(cr, PIELES, 9); poli(cr, [(-196, -130), (196, -130), (160, -14), (-160, -14)]); vol(cr, (190, 112, 60), 11); [linea(cr, [(q, -104), (q + 34, -66), (q, -36)], 8, (120, 60, 40), curva=True) for q in (-110, -20, 70)]; suave(cr, [(-190, -20), (-120, 26), (0, 38), (120, 26), (190, -20), (110, 2), (-110, 2)]); vol(cr, (150, 84, 50), 9)
def copos(cr, t, n=46, v=1.0, viento=0.0):
    g = np.random.default_rng(5)
    for i in range(n): a, b, r = g.random(), g.random(), 6 + 12 * g.random(); y = (b * H + t * (260 + 300 * a) * v) % (H + 60) - 30; x = (a * W * 1.3 + viento * t * 900 + 40 * math.sin(t * 2 + i)) % (W + 80) - 40; elipse(cr, x, y, r, r); plano(cr, BLANCO, 0, .95)
def sensor_(cr, x, y, e, t, alarma):
    """Medidor de aire colgado del pecho."""
    with en(cr, x, y, e): linea(cr, [(-34, -90), (0, -40), (34, -90)], 8); caja(cr, -46, -46, 92, 110, 14); vol(cr, (240, 244, 250), 9); caja(cr, -32, -32, 64, 44, 6); plano(cr, (255, 90, 80) if alarma and int(t * 6) % 2 else (150, 240, 170), 6); linea(cr, [(-24, -8), (-8, -8), (0, -24), (8, -2), (16, -10), (26, -10)], 5); elipse(cr, 0, 38, 13, 13); vol(cr, ROJO if alarma else VERDE, 5)

# ---------- escenas ----------
@e_
def fuego(cr, t, lt, d):
    k = ease(lt / d); s = lt > d * .5; tos = 10 * abs(math.sin(t * 9)) if s else 0
    with camara(cr, 1.3 - .22 * k, 560, 1080, .008 * math.sin(t * 2)):
        capa(cr, f_dentro); capa_humo(cr, lerp(560, 640, k), t); humito(cr, 730, 690 - 20 * math.sin(t * 2), 1.45, "picaro", t, (-.7, .7))
        ti(cr, 330, 1500 - tos, 1.25, t, "susto" if not s else "panico", (.6, -.5), mi=(-120, -250), md=(70 if s else 170, -420 if s else -330), gc=.06 * math.sin(t * 9) * s)
        hogar(cr, 800, 1480, 1.15, t, "feliz", mira=(-.5, 0)); [humo(cr, 800 + q, 1130, t + i * .3, 6, 1.1, (120, 104, 150)) for i, q in enumerate((-50, 40))]
@e_
def casa(cr, t, lt, d):
    with camara(cr, 1.05 + .12 * ease(lt / d), 540, 1150):
        capa(cr, f_fiordo, dx=-12 * lt); casa_larga(cr, 540, 1320, 1.0, True); humo(cr, 540, 850, t, 8, 1.5, (120, 104, 150)); halo(cr, 540, 1240, 170, (255, 180, 80), .7)
        ti(cr, 210, 1560, .95, t, "feliz" if lt < d * .5 else "duda", (.6, -.5), **paso(t * 7, 60, 30)); vikingo(cr, 860, 1560, 1.0, t, "sonrisa", (-.7, 0), md=(140, -260), mi=(-190, -430 + 26 * math.sin(t * 9))); copos(cr, t)
    rotulo(cr, "AÑO 870", 540, 300, 140, "billete", -.03, (lt - .3) / .3)
@e_
def ventanas(cr, t, lt, d):
    k = lt > d * .5; f = ease((lt - d * .45) / (d * .3))
    with camara(cr, 1.06 + .16 * f, 540, lerp(1050, 500, f)):
        capa(cr, f_dentro)
        if not k:
            with en(cr, 760, 870, 1, -.03 + .02 * math.sin(t * 6)): [linea(cr, [(-104, q), (104, q)], 10, BLANCO, .9) for q in (-110, 110)]; [linea(cr, [(q, -110), (q, 110)], 10, BLANCO, .9) for q in (-104, 0, 104)]; z = rebote((lt - d * .22) / .25); [(linea(cr, p, 48), linea(cr, p, 28, ROJO)) for q in [110 * z] for p in ([(-q, -q), (q, q)], [(q, -q), (-q, q)])] if z > 0 and lt > d * .22 else None
        else: halo(cr, 540, 170, 260, (190, 210, 255), .5); [humo(cr, 540 + q, 640, t + i * .4, 7, 1.05, (120, 104, 150)) for i, q in enumerate((-60, 50))]
        ti(cr, 330, 1500, 1.2, t, "duda" if not k else "susto", (.7, -.4) if not k else (.3, -1), mi=(-120, -260), md=(190, -430) if not k else (120, -500), gd="abierta" if not k else "señala", ad=None if not k else -1.2); hogar(cr, 820, 1500, .85, t)
        if k: flecha(cr, 830, 420, 670, 190, .3, 44, k=clamp((lt - d * .62) / .3))
    rotulo(cr, "SIN VENTANAS" if not k else "UN AGUJERO", 540, 300 if not k else 520, 112, "billete", -.03, (lt - .15) / .3 if not k else (lt - d * .68) / .3, maxw=900)
@e_
def vaca(cr, t, lt, d):
    k = lt > d * .52
    with camara(cr, 1.05 + .08 * ease(lt / d), 560, 1080):
        capa(cr, f_dentro, dx=-14 * lt); x = lerp(1600, 830, rebote(clamp(lt / (d * .45)))); vaca_(cr, x, 1450, 1.12, t, "feliz" if k else "normal", (-.5, .1), -1)
        cr.rectangle(-W, 1380, 3 * W, 130); vol(cr, (206, 160, 70), 9, som=0); g = np.random.default_rng(3); [linea(cr, [(q, 1400 + 90 * g.random()), (q + 50, 1380 + 90 * g.random())], 8, (250, 214, 110)) for q in range(-60, 1120, 44)]
        ti(cr, 195, 1600, 1.0, t, "feliz" if not k else "asco", (.7, -.3), mi=(-90, -250), md=(60 if k else 170, -400 if k else -330), incl=-.06 * k)
        if k: [linea(cr, [(330 + 46 * i + 24 * math.sin(t * 5 + i + q * .05), 1060 - 30 * i - q * 2) for q in (0, 26, 52)], 11, (150, 220, 90), .9, True) for i in range(4)]
    bocadillo(cr, "¡MUUU!", 640, 640, 110, (lt - d * .5) / .25, (-120, 190))
@e_
def prueba(cr, t, lt, d):
    h = d * .52
    if lt < h:
        with camara(cr, 1.05 + .07 * lt / h, 540, 1100):
            capa(cr, f_llano); z = lambda i: rebote(clamp((lt - .6 - i * .5) / .4))
            for i, (x, y) in enumerate(((330, 1270), (760, 1370))): (casa_larga(cr, x, y + 300 * (1 - z(i)), .68 * max(z(i), .05), False), humo(cr, x, y - 310, t + i, 6, .8, (150, 140, 180))) if lt > .6 + i * .5 else None
            linea(cr, [(930, 1240), (930, 800)], 22); linea(cr, [(930, 1240), (930, 800)], 12, METAL); f = 12 * math.sin(t * 6); poli(cr, [(930, 806), (1050, 800 + f), (1050, 930 + f), (930, 936)]); vol(cr, (220, 40, 60), 8, brillo=False); linea(cr, [(934, 870), (1046, 865 + f)], 20, BLANCO); linea(cr, [(968, 808 + f * .3), (968, 930 + f * .3)], 20, BLANCO)
            ti(cr, 240, 1640, .95, t, "duda" if lt < 1.6 else "sonrisa", (.6, -.4), mi=(-110, -250), md=(170, -420))
        rotulo(cr, "DINAMARCA, 2011", 540, 300, 105, "billete", -.03, (lt - h * .45) / .3, maxw=930)
    else:
        u = lt - h; L = d - h
        with camara(cr, 1.05 + .06 * u / L, 540, 1100):
            capa(cr, f_dentro); hogar(cr, 540, 1330, .8, t); capa_humo(cr, 520, t, .8)
            for i, x in enumerate((190, 540, 880)): w = clamp((u + .3 - i * .15) / .5); volunt(cr, lerp(1500, x, ease(w)), 1580 + 40 * (i == 1), 1.05, t + i, i, "feliz" if u < L * .55 else ("duda", "susto", "asco")[i], (0, -.6 if u > L * .55 else 0), **(paso(t * 10 + i, 70, 36) if w < 1 else dict(mi=(-120, -250), md=(120, -250))))
        rotulo(cr, "13 SEMANAS", 540, 300, 130, "billete", .03, (u - L * .4) / .3, maxw=900)
@e_
def lena(cr, t, lt, d):
    n = int(clamp(lt / (d * .62)) * 15); P = [(320 + 150 * j + 75 * (r % 2) - 0, 1500 - 82 * r) for r, m in enumerate((5, 4, 3, 2, 1)) for j in [q + r // 2 for q in range(m)]]
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1080, 0, 0, 7 * math.sin(t * 50) * (lt < d * .62)):
        capa(cr, f_dentro, dx=10 * math.sin(t)); hogar(cr, 860, 1280, .55, t); 
        for i, (x, y) in enumerate(P[:n]): f = clamp((lt / (d * .62) * 15 - i) / 2.5); tronco(cr, x - 60, y - 700 * (1 - f) ** 2, 160, 44)
        ti(cr, 850, 1620, 1.05, t, "feliz" if lt < d * .3 else "agotado", (-.7, -.4), incl=-.05, mi=(-170, -330 - 40 * abs(math.sin(t * 8))), md=(120, -260), gi="agarra"); [gotas(cr, 850, 1080, t, 4, 1.2) if lt > d * .3 else None]
    rotulo(cr, "50 KILOS AL DÍA", 540, 300, 115, "billete", -.03, (lt - d * .3) / .3, maxw=930)
@e_
def grados(cr, t, lt, d):
    k = ramp(lt, .1, d * .5); T = lerp(6, 16, k)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1080):
        capa(cr, f_dentro, blur=2); hogar(cr, 540, 1420, .8, t)
        with en(cr, 800, 1080): caja(cr, -62, -420, 124, 640, 62); vol(cr, BLANCO, 13); elipse(cr, 0, 240, 108, 108); vol(cr, (255, 70, 60), 13); h = 90 + 380 * T / 20; caja(cr, -28, 200 - h, 56, h + 10, 28); vol(cr, (255, 70, 60), 7); [linea(cr, [(34, 130 - 95 * i), (58, 130 - 95 * i)], 8) for i in range(6)]; ojos(cr, 0, 226, 27, "feliz" if k > .8 else "duda", (-.6, 0), t, (255, 70, 60)); boca(cr, 0, 284, 26, "feliz" if k > .8 else "normal", t)
        b = 5 * math.sin(t * 45) * (1 - k); ti(cr, 300 + b, 1590, 1.25, t, "agotado" if k < .6 else "chulo", (.6, -.2), mi=(-60 - 60 * k, -240), md=(60 + 70 * k, -240 - 170 * (k > .9)), gi="puño", gd="puño")
    rotulo(cr, f"{int(round(T))} GRADOS", 540, 300, 135, "billete", -.03, (lt - .1) / .3, maxw=900)
@e_
def sensor(cr, t, lt, d):
    c = d * .52; k = lt > c; q = ease((lt - c) / .5)
    with camara(cr, 1.08 + .1 * ease(lt / d), 540, 1080, 0, 9 * math.sin(t * 55) * (k and lt < c + .4), 0):
        capa(cr, f_dentro, blur=2); capa_humo(cr, lerp(420, 620, q), t)
        if k: humito(cr, 560, lerp(200, 740, rebote(q)), 2.1, "picaro", t, (0, .9))
        ti(cr, 540, 1640, 1.3, t, "duda" if not k else "panico", (0, .8) if not k else (0, -1), mi=(-120, -250) if not k else (-190, -440), md=(130, -240) if not k else (190, -440)); sensor_(cr, 540, 1640 - 330, 1.35, t, k)
        if not k: flecha(cr, 900, 1050, 660, 1330, .3, 48, k=clamp((lt - .3) / .3))
    rotulo(cr, "¡EL HUMO!", 540, 290, 140, "billete", .03, (lt - d * .74) / .25)
@e_
def limite(cr, t, lt, d):
    n = 1 + int(clamp((lt - d * .15) / (d * .5)) * 26)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1080):
        capa(cr, f_dentro, blur=3)
        for x, w, s, c, y in ((190, 260, "MÁXIMO", (90, 200, 110), 850), (690, 640, "TU CASA", (230, 70, 70), 1330)): caja(cr, x - w / 2, y, w, 100, 16); vol(cr, c, 12); texto(cr, s, x, y + 50, 50 if w < 300 else 70, "billete", BLANCO)
        humito(cr, 190, 800, .32, "duda", t, (1, -.3))
        for i in reversed(range(n)): x, y = 450 + (i % 6) * 98, 1272 - (i // 6) * 128; humito(cr, x, y - 10 * abs(math.sin(t * 5 + i)), .32, ("picaro", "feliz", "picaro", "chulo")[i % 4], t + i, (-.5, 0), ((150, 134, 176), (170, 130, 180), (130, 126, 180))[i % 3])
        ti(cr, 190, 1640, .95, t, "susto" if n < 20 else "panico", (.8, -.8), sombra_=False, mi=(-120, -400), md=(150, -430))
    rotulo(cr, f"×{n}", 540, 330, 190, "billete", -.03, (lt - .1) / .3)
@e_
def cigarros(cr, t, lt, d):
    n = int(clamp((lt - d * .3) / (d * .42)) * 19 + .01)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1080):
        capa(cr, f_dentro, blur=3)
        for i in range(n):
            r = i // 10; m = 10 if not r else 9; q = i - 10 * r; x = 660 + (q - (m - 1) / 2) * 56; y = 930 - 70 * (1 - r); f = rebote(clamp((lt - d * .3 - i * d * .022) / .2)) if lt < d * .8 else 1
            caja(cr, x - 25, y - 210 * f, 50, 520, 10); vol(cr, BLANCO, 8, som=.2); caja(cr, x - 25, y - 210 * f, 50, 92, 10); vol(cr, (244, 160, 70), 8)
        caja(cr, 350, 1010, 620, 480, 26); vol(cr, (230, 60, 70), 14); poli(cr, [(350, 1180), (660, 1090), (970, 1180), (970, 1250), (660, 1160), (350, 1250)]); plano(cr, BLANCO, 8); ojos(cr, 660, 1300, 50, "picaro", (-.7, .1), t, (230, 60, 70)); boca(cr, 660, 1410, 46, "picaro", t)
        [humo(cr, 60 + 60 * i, 1100, t + i, 4, .7, (130, 116, 160)) for i in range(2)]
        ti(cr, 220, 1640, 1.05, t, "duda" if n < 10 else "panico", (.8, -.5), mi=(-110, -260), md=(150, -430))
    rotulo(cr, f"{max(n, 1)} AL DÍA", 540, 310, 145, "billete", -.03, (lt - d * .3) / .3, maxw=900)
@e_
def bebe(cr, t, lt, d):
    k = lt > d * .5
    with camara(cr, 1.05 + (.22 if k else .06) * ease(lt / d), 540, 1200):
        capa(cr, f_dentro, blur=1); capa_humo(cr, 600, t); vikingo(cr, 170, 1500, 1.05, t, "agotado", (.4, 0), mi=(-110, -250), md=(90, -330), gd="puño", incl=.04 * math.sin(t * 8)); vikinga_(cr, 900, 1500, 1.02, t, "agotado", (-.5, .3), mi=(-140, -260), md=(110, -250)); ti(cr, 540, 1330, .95, t, "susto" if k else "agotado", (0, .8) if k else (0, 0), mi=(-120, -250), md=(120, -250))
        cuna(cr, 540, 1570, 1.05, t, "duda", (0, -.9)); 
        if k: humito(cr, 800, 1130 + 14 * math.sin(t * 3), .62, "picaro", t, (-1, .7))
    rotulo(cr, "TODA LA FAMILIA" if not k else "Y EL BEBÉ", 540, 300, 115, "billete", -.03, (lt - .2) / .3 if not k else (lt - d * .55) / .25, maxw=930)
@e_
def agachado(cr, t, lt, d):
    k = ease((lt - d * .22) / (d * .2)); s = math.sin(t * 7) * k
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1120):
        capa(cr, f_dentro, dx=-20 * lt); hogar(cr, 860, 1420, .75, t)
        x = lerp(330, 480, clamp(lt / d)); e = 1.25; ti(cr, x, 1600, e, t, "panico" if k < .5 else "chulo", (.4, -.7) if k < .5 else (.8, 0), incl=.75 * k, cad=(-40 * k, lerp(-215, -120, k)), pi=(-80 - 20 * s, 0), pd=(70 + 20 * s, 0), mi=(-120 + 150 * k, lerp(-420, -110, k)), md=(120 + 110 * k, lerp(-420, -90, k)), cc=(20 * k, 20 * k), gc=-.35 * k, delante=None if k > .02 else manto)
        capa_humo(cr, 900, t); humito(cr, 620, 760, 1.2, "picaro" if k < .5 else "enfado", t, (-.4, 1))
        linea(cr, [(-50, 985 + 8 * math.sin(t * 2)), (1130, 985 + 8 * math.sin(t * 2 + 1))], 9, BLANCO, .6)
        if k > .6: flecha(cr, 160, 960, 260, 1180, -.2, 42, k=clamp((lt - d * .5) / .3))
    rotulo(cr, "¡AGÁCHATE!", 540, 300, 135, "billete", -.03, (lt - d * .2) / .25, maxw=900)
@e_
def viento(cr, t, lt, d):
    c = d * .48; k = ease((lt - c) / .4)
    with camara(cr, 1.06 + .06 * ease(lt / d), 540, 1080, 0, 8 * math.sin(t * 50) * (0 < lt - c < .5), 0):
        capa(cr, f_fiordo); [(suave(cr, [(-900, 2100), (-200, 1330), (540, 1150), (1280, 1330), (1980, 2100)]), vol(cr, (226, 170, 80), 14, d=.03))]
        for i in range(-7, 8): linea(cr, [(540 + i * 90, 1180 + abs(i) * abs(i) * 5), (540 + i * 170, 1900)], 8, (184, 124, 50), .8)
        [(suave(cr, [(sg * 260 + 540, 1186), (sg * 640 + 540, 1290), (sg * 700 + 540, 1390), (sg * 560 + 540, 1350), (sg * 480 + 540, 1400), (sg * 380 + 540, 1310), (sg * 280 + 540, 1290)]), vol(cr, (246, 250, 255), 10)) for sg in (-1, 1)]
        caja(cr, 420, 1110, 300, 150, 14); vol(cr, (120, 66, 44), 12); elipse(cr, 570, 1130, 126, 40); vol(cr, (50, 26, 50), 10, brillo=False)
        if k < .1: humo(cr, 570, 1120, t, 8, 1.7, (150, 134, 176)); humito(cr, 590, 760 - 40 * math.sin(t * 2), 1.0, "feliz", t, (-.4, .3))
        else:
            g = clamp((lt - c) / (d * .4)); humito(cr, lerp(590, 570, g), lerp(740, 1010, ease(g)), 1.0 - .2 * g, "picaro", t, (-1, .3)); [humo(cr, 400 - 60 * i, 1060, t * 1.6 + i, 6, 1.0, (150, 134, 176)) for i in range(3)]
            with en(cr, 850 + 250 * (1 - k), 560, 1.25): nube(cr, 0, 0, 1.3, (200, 226, 255)); ojos(cr, -30, -26, 34, "enfado", (-.8, .7), t, (200, 226, 255)); elipse(cr, -90, 40, 26, 22); vol(cr, (70, 100, 180), 8)
            for i in range(5): q = (t * 1.6 + i / 5) % 1; x, y = lerp(770, 330, q), lerp(640, 1060, q) + 40 * (i - 2); linea(cr, [(x + 110, y - 90), (x + 40, y - 20), (x, y)], 12, BLANCO, .85 * (1 - q), True)
        ti(cr, 230, 1370, 1.0, t, "sonrisa" if k < .1 else "panico", (.7, -.4), incl=-.18 * k, mi=(-120 - 70 * k, -260 - 190 * k), md=(190, -260 - 60 * k), gd="agarra")
        copos(cr, t, 40, 1, -1.2 * k)
    rotulo(cr, "¡OTRA VEZ DENTRO!", 540, 300, 105, "billete", -.03, (lt - d * .7) / .25, maxw=940)
@e_
def novatos(cr, t, lt, d):
    k = ease((lt - d * .5) / .45)
    with camara(cr, 1.04 + .05 * ease(lt / d), 540, 1080):
        capa(cr, f_dentro, blur=1); hogar(cr, 330, 1440, .8, t, "enfado", .55); capa_humo(cr, 640, t, 1, 5); [humo(cr, 330 + q, 1250, t * 1.4 + i * .3, 8, 1.2, (110, 96, 140)) for i, q in enumerate((-60, 0, 60))]; volunt(cr, 190, 1640, 1.0, t, 0, "panico", (.6, .2), mi=(-190, -400 - 40 * math.sin(t * 14)), md=(190, -400 + 40 * math.sin(t * 14)))
        if k > 0:
            cr.save(); X = lerp(1180, 545, k); poli(cr, [(X + 40, -100), (1400, -100), (1400, 2100), (X - 40, 2100)]); cr.clip(); capa(cr, f_dentro, dx=230); hogar(cr, 720, 1440, .78, t, "feliz", 1); vikingo(cr, 890, 1640, 1.1, t, "chulo", (-.7, .1), mi=(-150, -330), md=(110, -250), gi="señala", ai=2.8); cr.restore(); linea(cr, [(X + 40, -100), (X - 40, 2100)], 26); linea(cr, [(X + 40, -100), (X - 40, 2100)], 12, BLANCO)
    rotulo(cr, "NOVATO", 290, 330, 92, "billete", -.03, (lt - .3) / .3, maxw=430); rotulo(cr, "VIKINGO", 800, 330, 92, "billete", .03, (lt - d * .62) / .3, maxw=440)
@e_
def salida(cr, t, lt, d):
    h = d * .46
    if lt < h:
        with camara(cr, 1.05 + .06 * lt / h, 540, 1120):
            capa(cr, f_dia); casa_larga(cr, 700, 1330, .85, False); humo(cr, 700, 930, t, 7, 1.2, (150, 140, 180)); [(linea(cr, [(x, y), (x + 4, y - 46)], 9, (60, 160, 70)), [(elipse(cr, x + 4 + 15 * math.cos(a), y - 54 + 15 * math.sin(a), 11, 11), plano(cr, (255, 120, 170), 4)) for a in [TAU * q / 5 for q in range(5)]], elipse(cr, x + 4, y - 54, 8, 8), plano(cr, AMARILLO)) for x, y in ((90, 1700), (890, 1640), (980, 1480), (760, 1760), (60, 1430))]
            ti(cr, 360, 1620 - 70 * abs(math.sin(t * 6)), 1.2, t, "feliz", mi=(-190, -470), md=(190, -470))
        rotulo(cr, "¡SIGUES VIVO!", 540, 300, 125, "billete", -.03, (lt - h * .3) / .3, maxw=920)
    else:
        u = lt - h; L = d - h; k = ease(u / (L * .6))
        with camara(cr, 1.05 + .1 * u / L, 560, 1050, 0, 5 * math.sin(t * 40) * (u < .4), 0):
            capa(cr, f_fiordo); humito(cr, 560, 640 - 30 * math.sin(t * 2), 1.5, "picaro", t, (-.3, .9)); casa_larga(cr, 580, 1370, 1.0 + .16 * k, True, "enfado", t); copos(cr, t, 30); ti(cr, 230, 1680, 1.0, t, "duda" if u < L * .35 else "panico", (.7, -.6), mi=(-130, -380), md=(150, -300), incl=-.1 * k)
        rotulo(cr, "LA MALA ES LA CASA", 540, 300, 100, "billete", .03, (u - L * .45) / .3, maxw=940)
@e_
def bucle(cr, t, lt, d):
    a, b = d * .36, d * .7
    if lt < a:
        k = ramp(lt, a * .3, a * .75)
        with camara(cr, 1.06 + .05 * lt / a, 540, 1080):
            capa(cr, f_dentro); capa_humo(cr, 520, t); ti(cr, 320, 1560, 1.2, t, "chulo", (.7, .2), mi=(-120, -250), md=(210, -340), gd="agarra"); hogar(cr, 790, 1480, 1.0, t, "panico" if k > .1 else "duda", 1 - .97 * k, (-.6, -.3))
            with en(cr, 600, 1120, 1.1, .5 + .9 * k): poli(cr, [(-70, -70), (70, -70), (54, 70), (-54, 70)]); vol(cr, (180, 104, 60), 10); linea(cr, [(-64, -20), (64, -20)], 12, METAL)
            if k > .05: suave(cr, [(650, 1090), (760, 1110), (830, 1220), (850, 1430), (740, 1430), (720, 1240)]); vol(cr, (90, 190, 255), 9)
    elif lt < b:
        u = lt - a
        with camara(cr, 1.08, 540, 1080, .012 * math.sin(t * 20), 6 * math.sin(t * 45), 0):
            capa(cr, f_fiordo); casa_larga(cr, 760, 1300, .8, True); s = 7 * math.sin(t * 60); ti(cr, 400 + s, 1590, 1.35, t, "panico", (-.6, 0), incl=.12, mi=(-40, -270), md=(50, -300), gi="puño", gd="puño"); [(poli(cr, [(330 + 34 * i + s, 1020), (356 + 34 * i + s, 1020), (343 + 34 * i + s, 1066 + 22 * (i % 2))]), vol(cr, (190, 236, 255), 5)) for i in range(5)]; copos(cr, t * 1.4, 120, 1.3, 1.4)
    else:
        u = (lt - b) / (d - b); k = ease(u * 2)
        with camara(cr, 1.08 + .22 * ease(u), 560, 1080):
            capa(cr, f_dentro); capa_humo(cr, 560, t); humito(cr, 730, lerp(300, 690, k), 1.45, "picaro", t, (-.7, .7)); ti(cr, 330, 1500, 1.25, t, "agotado", (.6, .1), mi=(-90, -250), md=(190, -330)); hogar(cr, 800, 1480, 1.15, t, "feliz", .3 + .7 * k, (-.5, 0))
