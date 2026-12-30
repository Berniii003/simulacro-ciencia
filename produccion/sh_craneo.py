"""Escenas del Short B11 (BILLETE SOLO IDA): ¿sobrevivirías a una operación de cráneo con los incas? (Perú, hacia 1450, contra EE. UU., 1861-1865)
Estilo VIVO (ESTILO.md): tique es el paciente; la piedra de raspar es el objeto protagonista. Nada gore: la herida es una muesca en el cartón con un vendaje y los cráneos son dibujos de museo.
Fuentes: Kushner, Verano y Titelbaum, World Neurosurgery 2018 (Smithsonian, EurekAlert); Andrushko y Verano 2008 (National Geographic); entrevista a Verano (National Geographic, 2016); CBC Quirks & Quarks 2018."""
import os
from vivo_fondos import *
import vert
from canales import CANALES

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B11_craneo"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B11_craneo_voz.json"
HOOK = "¿SOBREVIVIRÍAS A UNA OPERACIÓN DE CRÁNEO CON LOS INCAS?"
ACCENT = ("CRÁNEO", "INCAS?")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 49.0
SFX = {"piedra": "hit", "honda": "whoosh", "espiritus": "whoosh", "zurda": "hit", "dolor": "hit", "coca": "whoosh", "raspar": "whoosh", "ochenta": "boom", "hueso": "whoosh", "siete": "hit", "guerra": "boom", "dedos": "whoosh", "bala": "boom", "siglos": "whoosh", "bucle": "hit"}
vert.AMBER = SUBT["billete"]
VIVO = True
SUELO = 1230
INCA = (206, 130, 86); PELO = (36, 22, 34); ORO = (255, 200, 40); HUESO = (250, 236, 206); PIEDRA = (120, 130, 160)
UNKU = ((214, 50, 60), (40, 140, 170), (240, 160, 40), (130, 70, 170), (70, 160, 90))
e_ = esc(globals())

# ---------- personajes y objetos ----------
def inca(cr, x, y, e, t, i=0, expr="normal", mira=(0, 0), **k):
    """Inca con unku de cuadros, melena corta y cinta en la frente."""
    c = UNKU[i % 5]
    def tor(cr, _):
        suave(cr, [(-60, -90), (-96, 40), (-104, 104), (0, 112), (104, 104), (96, 40), (60, -90)]); vol(cr, c, 9); _t(cr); vol(cr, c)
        for a in range(4): [(caja(cr, -66 + a * 33, -84 + b * 30, 33, 30, 2), plano(cr, (AMARILLO, BLANCO, INK)[(a + 2 * b) % 3], 4)) for b in range(2)]
    persona(cr, x, y, e, expr, mira, t + i, piel=INCA, pelo=PELO, peinado="largo", ropa=c, pant=INCA, zap=(150, 90, 50), torso=tor, **k)
    with en(cr, x, y - 575 * e, e): pass
def _t(cr): cr.move_to(-62, 22); cr.curve_to(-78, -70, -82, -142, -74, -182); cr.curve_to(-66, -212, -40, -216, 0, -216); cr.curve_to(40, -216, 66, -212, 74, -182); cr.curve_to(82, -142, 78, -70, 62, 22); cr.close_path()
def cirujano(cr, x, y, e, t, expr="normal", mira=(0, 0), **k):
    """El cirujano: tocado con sol de oro y plumas, orejeras y capa verde."""
    def capa_(c): suave(c, [(-76, -404), (76, -404), (136, -200), (160 + 10 * math.sin(t * 3), -30), (0, 4), (-160 + 10 * math.sin(t * 3), -30), (-136, -200)]); vol(c, (30, 150, 130), 10)
    inca(cr, x, y, e, t, 0, expr, mira, detras=capa_, **k); sg = -1 if k.get("flip") else 1; r = k.get("incl", 0)
    with en(cr, x + sg * (420 * math.sin(r)) * e, y - (215 + 345 * math.cos(r)) * e, e, sg * r * 1.0):
        for q in range(5): a = -TAU / 4 + (q - 2) * .3; poli(cr, [(math.cos(a) * 60 - 16, -20 + math.sin(a) * 50), (math.cos(a) * 168, -20 + math.sin(a) * 168), (math.cos(a) * 60 + 16, -20 + math.sin(a) * 50)]); vol(cr, ((240, 60, 70), (60, 190, 200), AMARILLO, (60, 190, 200), (240, 60, 70))[q], 7)
        caja(cr, -108, -56, 216, 40, 14); vol(cr, ROJO, 8); elipse(cr, 0, -40, 34, 34); vol(cr, ORO, 7)
        for s in (-1, 1): elipse(cr, s * 106, 64, 24, 24); vol(cr, ORO, 7)
def raspador(cr, x, y, e=1.0, r=0.0, cara=None):
    """La herramienta: hoja de piedra afilada atada a un mango de madera. Origen en el mango."""
    with en(cr, x, y, e, r):
        caja(cr, -20, -20, 40, 170, 16); vol(cr, MADERA, 9); poli(cr, [(-62, -20), (-84, -100), (-46, -176), (6, -206), (58, -160), (80, -84), (56, -20), (0, 4)]); vol(cr, PIEDRA, 11, d=.2)
        for a, b in (((-46, -160), (-20, -90)), ((8, -196), (14, -110)), ((60, -140), (26, -80)), ((-74, -90), (-30, -60))): linea(cr, [a, b], 7, cla(PIEDRA, .5))
        [linea(cr, [(-26, -4 + q), (26, 8 + q)], 13, (240, 210, 150)) for q in (0, 20, 40)]
        if cara: ojos(cr, 0, -112, 22, cara); boca(cr, 0, -66, 20, cara)
def venda(cr, x, y, e, r=0.0, tam=1.0):
    """Vendaje en la esquina de la cabeza de cartón de tique (coordenadas de sus pies)."""
    with en(cr, x, y - 660 * e, e, r): cr.move_to(-112, -20); cr.curve_to(-40, 14, 40, 14, 112, -20); cr.line_to(112, 26); cr.curve_to(40, 60, -40, 60, -112, 26); cr.close_path(); vol(cr, BLANCO, 8, som=.2); [linea(cr, [(-104, -4 + q), (0, 22 + q), (104, -4 + q)], 5, (200, 190, 200), curva=True) for q in (0, 16)]
def muesca(cr, x, y, e):
    """El golpe: una abolladura en el cartón, con grietas; sin sangre."""
    with en(cr, x + 52 * e, y - 650 * e, e): suave(cr, [(-34, -6), (-16, -28), (18, -26), (36, 0), (14, 24), (-20, 22)]); vol(cr, (150, 96, 70), 7, luz=0); [linea(cr, [(math.cos(a) * 34, math.sin(a) * 24), (math.cos(a) * 60, math.sin(a) * 44)], 6) for a in (-2.4, -.6, .5, 2.2)]
def craneo(cr, x, y, e=1.0, agujeros=((-40, -60, 30),), r=0.0, expr=None, t=0.0, cura=0.0, mira=(0, 0)):
    """Cráneo de museo, simpático. agujeros = (x, y, radio); cura = 0–1 borde de hueso nuevo."""
    with en(cr, x, y, e, r):
        cr.move_to(-150, -10); cr.curve_to(-176, -210, 176, -210, 150, -10); cr.curve_to(150, 50, 110, 60, 104, 100); cr.line_to(96, 170); cr.curve_to(50, 190, -50, 190, -96, 170); cr.line_to(-104, 100); cr.curve_to(-110, 60, -150, 50, -150, -10); cr.close_path(); vol(cr, HUESO, 12)
        for a, b, q in agujeros:
            elipse(cr, a, b, q, q * .9); vol(cr, (110, 60, 80), 8, luz=0, brillo=False)
            if cura > 0: elipse(cr, a, b, q * (1 - .22 * cura), q * .9 * (1 - .22 * cura)); col(cr, (255, 206, 90), min(1, cura * 2)); cr.set_line_width(q * .44 * cura); cr.stroke()
        for sg in (-1, 1): elipse(cr, sg * 58, 40, 42, 44); plano(cr, (90, 46, 76), 8)
        if expr: ojos(cr, 0, 40, 32, expr, mira, t, HUESO, 1.9)
        poli(cr, [(0, 82), (-16, 108), (16, 108)]); plano(cr, (90, 46, 76), 5); caja(cr, -66, 126, 132, 40, 10); vol(cr, BLANCO, 7); [linea(cr, [(q, 128), (q, 164)], 6) for q in (-40, -14, 14, 40)]
def cama(cr, x, y, e=1.0, c=(214, 60, 80)):
    """Poyo de piedra con manta andina de rayas."""
    with en(cr, x, y, e): sombra(cr, 0, 6, 430); caja(cr, -380, -150, 760, 156, 24); vol(cr, (190, 170, 176), 11); [(caja(cr, -360 + i * 122, -128, 108, 112, 16), plano(cr, (206, 188, 190), 6)) for i in range(6)]; caja(cr, -396, -200, 792, 74, 22); vol(cr, c, 10); [(caja(cr, -340 + i * 120, -196, 44, 66, 6), plano(cr, (AMARILLO, (60, 170, 190))[i % 2], 5)) for i in range(6)]
def tumbado(cr, x, y, e, t, expr, mira=(0, 0), **k):
    """tique sentado sobre la cama, con las piernas colgando."""
    tique(cr, x, y, e, expr, mira, t, mochila=False, sombra_=False, **{**dict(pi=(-50, 40), pd=(70, 44), mi=(-130, -210), md=(130, -210)), **k})
def f_sala(cr): sala_inca(cr, SUELO)
def f_andes(cr): andes(cr, SUELO)
def f_ocaso(cr): andes(cr, SUELO, "ocaso")
def f_campa(cr): campamento1863(cr, SUELO)
def yanqui(cr, x, y, e, t, expr="normal", mira=(0, 0), **k): persona(cr, x, y, e, expr, mira, t, ropa=(50, 80, 170), pelo=(150, 90, 50), barba=True, gorro="gorra", cg=(40, 60, 140), pant=(110, 140, 200), **k)
def medico(cr, x, y, e, t, expr="normal", mira=(0, 0), **k):
    def tor(cr, _): _t(cr); vol(cr, (246, 240, 226)); caja(cr, -58, -140, 116, 180, 14); vol(cr, (240, 214, 170), 8); [(elipse(cr, a, b, r, r * .8), plano(cr, (150, 96, 70), 0, .8)) for a, b, r in ((-24, -90, 16), (26, -40, 20), (-8, 4, 13), (30, -110, 10))]
    persona(cr, x, y, e, expr, mira, t, ropa=(246, 240, 226), pelo=(90, 60, 50), bigote=True, gafas=True, pant=(70, 60, 90), torso=tor, **k)

# ---------- escenas ----------
@e_
def pregunta(cr, t, lt, d):
    k = ease(lt / d)
    with camara(cr, 1.06 + .12 * k, 540, 1000, .006 * math.sin(t * 2)):
        capa(cr, f_sala, blur=2, dx=10 * math.sin(t)); cama(cr, 480, 1560, 1.1)
        tumbado(cr, 400, 1500, 1.25, t, "susto" if lt < d * .5 else "panico", (.7, -.6), cc=(3 * math.sin(t * 36), 0), mi=(-150, -330), md=(110, -290)); muesca(cr, 400, 1500, 1.25); gotas(cr, 330, 700, t, 4, 1.2)
        hx, hy = lerp(640, 566, k) + 10 * math.sin(t * 7), lerp(620, 700, k)
        cirujano(cr, 900, 1560, 1.3, t, "picaro", (-1, -.1), mi=((hx + 70 - 900) / 1.3, (hy + 30 - 1560) / 1.3), md=(130, -250), gi="agarra", codos=(1, -1)); raspador(cr, hx, hy, 1.25, -1.35)
@e_
def piedra(cr, t, lt, d):
    a = d * .24; b = d * .5
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, f_sala, blur=5); halo(cr, 540, 860, 620, (255, 240, 170), .8)
        if lt < b:
            g = lt < a
            with en(cr, 540, 900 + 12 * math.sin(t * 5), 1.9 * rebote(lt / .25 if g else (lt - a) / .25)):
                if g: [mano(cr, sg * 100, 30, -TAU / 4 + sg * .25 + .12 * math.sin(t * 9), "abierta", (120, 220, 240), 1.9, sg) for sg in (-1, 1)]
                else: caja(cr, -180, -90, 360, 200, 24); vol(cr, (60, 190, 190), 10); elipse(cr, 0, 10, 66, 66); vol(cr, (255, 246, 190), 9); [linea(cr, [(-150 + 60 * i, 80), (-120 + 60 * i, 80)], 10, BLANCO) for i in range(6)]
            c = lt if g else lt - a; k = ramp(c, .28, .45)
            if k > 0:
                for p in ([(330, 690), (750, 1110)], [(750, 690), (330, 1110)]): q = (lerp(p[0][0], p[1][0], k), lerp(p[0][1], p[1][1], k)); linea(cr, [p[0], q], 64); linea(cr, [p[0], q], 40, ROJO)
        else:
            u = lt - b; r = .1 * math.sin(t * 3); [linea(cr, [(540 + math.cos(q) * 360, 860 + math.sin(q) * 360), (540 + math.cos(q) * 460, 860 + math.sin(q) * 460)], 18, AMARILLO) for q in [TAU * i / 12 + t * .5 for i in range(12)]]; raspador(cr, 540, 960, 2.7 * rebote(u / .3), r, "chulo")
        tique(cr, 230, 1640, .95, "susto" if lt < b else "panico", (.7, -.8), t, mi=(-140, -400), md=(150, -420), sombra_=False); muesca(cr, 230, 1640, .95)
@e_
def honda(cr, t, lt, d):
    h = d * .52
    if lt < h:
        with camara(cr, 1.04 + .08 * ease(lt / h), 540, 1000):
            capa(cr, f_andes, dx=14 * math.sin(t * .8)); llama(cr, 850, 1380, 1.05, t); tique(cr, 280 + 30 * lt, 1450, 1.2, "feliz", (.6, 0), t, **paso(t * 8))
        rotulo(cr, "PERÚ, 1450", 540, 300, 125, "billete", -.03, (lt - .5) / .3, maxw=900)
    else:
        u = lt - h; L = d - h; im = L * .42; z = u > im; f = clamp(u / im)
        with camara(cr, 1.08 + .05 * f, 540, 1000, 0, 16 * math.sin(t * 60) * (1 - ramp(u, im, im + .4)) * z, 0):
            capa(cr, f_andes, blur=3); an = t * 15; mx, my = 670, 900; inca(cr, 850, 1400, 1.05, t, 1, "enfado", (-1, 0), mi=(-171, -476), md=(130, -260), gi="puño")
            if not z: p = (mx + math.cos(an) * 130, my - 20 + math.sin(an) * 60); linea(cr, [(mx, my), p], 12); linea(cr, [(mx, my), p], 6, (240, 220, 170)); tiembla(cr, mx, my - 20, 110, 2.6, 4.0, 2)
            x, y = lerp(600, 380, f), 860 - 150 * math.sin(math.pi * f)
            tique(cr, 300, 1470, 1.2, "duda" if not z else "agotado", (1, -.2), t, incl=-.22 * z, mi=(-190, -330 - 100 * z), md=(180, -330 - 100 * z)); muesca(cr, 300 - 90, 1476, 1.2) if z else None
            if not z: roca(cr, x, y, 56, (150, 140, 170), 3); [linea(cr, [(x + 80 + q, y - 24 + 24 * i), (x + 170 + q, y - 40 + 24 * i)], 9, BLANCO) for i, q in enumerate((0, 20, 0))]
            else:
                with en(cr, 300, 690, 1.6 * rebote((u - im) / .2), .2): poli(cr, [((130 if i % 2 else 70) * math.cos(TAU * i / 18), (130 if i % 2 else 70) * math.sin(TAU * i / 18)) for i in range(18)]) if u < im + .5 else None; vol(cr, AMARILLO, 9) if u < im + .5 else None
                [estrella(cr, 230 + 170 * math.cos(t * 4 + TAU * i / 4), 640 + 46 * math.sin(t * 4 + TAU * i / 4), 30) for i in range(4)] if u >= im + .4 else None
def estrella(cr, x, y, r, c=AMARILLO): poli(cr, [(x + (r if i % 2 == 0 else r * .45) * math.sin(TAU * i / 10 + .2), y - (r if i % 2 == 0 else r * .45) * math.cos(TAU * i / 10 + .2)) for i in range(10)]); vol(cr, c, 7)
def llama(cr, x, y, e, t):
    with en(cr, x, y, e, 0, -1):
        sombra(cr, 0, 4, 190); [(linea(cr, [(q, -130), (q + 4 * math.sin(t * 3 + q), -8)], 46), linea(cr, [(q, -130), (q + 4 * math.sin(t * 3 + q), -8)], 28, (246, 230, 204))) for q in (-100, -56, 66, 108)]
        k = 5 * math.sin(t * 3); suave(cr, [(-150, -150), (-160, -260), (-60, -300), (60, -290), (110, -330), (120, -480 + k), (200, -480 + k), (196, -260), (140, -130), (0, -110)]); vol(cr, (255, 244, 224), 11)
        [(suave(cr, [(q - 14, -530 + k), (q, -610 + k), (q + 16, -530 + k)]), vol(cr, (255, 226, 200), 7)) for q in (130, 180)]; suave(cr, [(108, -470 + k), (112, -550 + k), (190, -560 + k), (270, -510 + k), (268, -460 + k), (180, -440 + k)]); vol(cr, (255, 244, 224), 10); ojos(cr, 180, -512 + k, 19, "chulo", (.6, 0), t, (255, 244, 224)); linea(cr, [(226, -474 + k), (262, -480 + k)], 7)
        caja(cr, -90, -316, 150, 110, 14); vol(cr, (230, 60, 90), 9); [(caja(cr, -76 + 34 * i, -310, 18, 98, 4), plano(cr, AMARILLO, 4)) for i in range(4)]
@e_
def espiritus(cr, t, lt, d):
    k = ramp(lt, d * .52, d * .62)
    with camara(cr, 1.05 + .07 * ease(lt / d), 540, 1000):
        if k < .5:
            capa(cr, f_ocaso, blur=2); tique(cr, 540, 1480, 1.2, "duda", (0, -.9), t, mi=(-190, -300), md=(190, -300)); muesca(cr, 540, 1480, 1.2)
            for i in range(3):
                f = (lt * .5 + i / 3) % 1; x = 540 + (i - 1) * 260 * ease(f) + 26 * math.sin(t * 4 + i); y = 700 - 230 * f
                with en(cr, x, y, .5 + .8 * f, .15 * math.sin(t * 3 + i)): suave(cr, [(-70, 60), (-80, -40), (0, -110), (80, -40), (70, 60), (40, 30), (14, 74), (-20, 30), (-44, 70)]); vol(cr, ((180, 120, 250), (110, 220, 200), (255, 130, 170))[i], 9); ojos(cr, 0, -30, 22, "picaro", (0, 0), t); boca(cr, 0, 18, 20, "feliz")
        else:
            capa(cr, f_vitrina); [craneo(cr, x, y, .95, a, .05 * math.sin(t * 2 + x), "enfado" if i != 1 else "duda", t, 0, (0, .3)) for i, (x, y, a) in enumerate(((270, 830, ((-50, -80, 34),)), (800, 830, ((40, -90, 40),)), (540, 1190, ((-10, -96, 36),))))]; tique(cr, 200, 1700, .9, "susto", (.8, -.9), t, sombra_=False, md=(170, -420), mi=(-120, -260), gd="señala", ad=-1.0)
    if k >= .5: rotulo(cr, "¡QUÉ VA!", 540, 300, 140, "billete", -.03, (lt - d * .57) / .3)
    elif lt > .3: rotulo(cr, "¿ESPÍRITUS?", 540, 290, 130, "billete", .03, (lt - .3) / .3, maxw=900)
def f_vitrina(cr):
    grad(cr, 0, H, (30, 90, 110), (40, 150, 150), (110, 210, 180)); [(cr.rectangle(i * 120, -300, 56, 2600), plano(cr, BLANCO, 0, .06)) for i in range(-2, 12)]
    for x in (270, 800): halo(cr, x, 760, 330, (255, 240, 170), .7)
    halo(cr, 540, 1120, 330, (255, 240, 170), .7)
    for y, a, b in ((1010, 40, 1040), (1380, 40, 1040)): caja(cr, a, y, b - a, 46, 8); vol(cr, (150, 84, 56), 10)
    cr.rectangle(-W, 1560, 3 * W, 900); vol(cr, (120, 60, 80), 10, som=0, brillo=False)
@e_
def zurda(cr, t, lt, d):
    c = (lt * 1.15) % 1.3; g = ramp(c, .35, .55) - ramp(c, .8, 1.2)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, f_andes, blur=2)
        tique(cr, 380, 1470, 1.2, "panico" if g > .4 else "susto", (1, -.2), t, incl=-.14 * g, mi=(-190, -400), md=(150, -260)); muesca(cr, 380 - 100 * g, 1470 + 10 * g, 1.2)
        hx, hy = lerp(850, 640, g), lerp(820, 885, g)
        inca(cr, 810, 1470, 1.2, t, 3, "enfado", (-1, -.1), md=(140, -250), mi=((hx - 810) / 1.2, (hy - 1470) / 1.2), gi="puño")
        with en(cr, hx, hy, 1.2, lerp(.45, -.95, g)): caja(cr, -15, -210, 30, 240, 12); vol(cr, MADERA, 8); [(poli(cr, [(math.cos(a - .24) * 50, -230 + math.sin(a - .24) * 50), (math.cos(a) * 92, -230 + math.sin(a) * 92), (math.cos(a + .24) * 50, -230 + math.sin(a + .24) * 50)]), vol(cr, (160, 170, 190), 7)) for a in [TAU * i / 6 for i in range(6)]]; elipse(cr, 0, -230, 58, 58); vol(cr, (160, 170, 190), 9)
        flecha(cr, 640, 480, 470, 670, .3, 46, k=ramp(lt, d * .4, d * .55))
    rotulo(cr, "LADO IZQUIERDO", 540, 300, 115, "billete", -.03, (lt - d * .35) / .3, maxw=930)
@e_
def dolor(cr, t, lt, d):
    k = lt > d * .55
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 1000, 0, 0 if k else 6 * math.sin(t * 50), 0):
        capa(cr, f_sala, blur=2); cama(cr, 540, 1590, 1.1); tumbado(cr, 540, 1530, 1.4, t, "duda" if k else "panico", (-.6, -.5) if k else (0, 0), mi=(-150, -270), md=(150, -270), gi="puño", gd="puño", cc=(0 if k else 7 * math.sin(t * 60), 0)); muesca(cr, 540, 1530, 1.4)
        if not k: gotas(cr, 540, 610, t, 6, 1.5)
    if not k and lt > .5: rotulo(cr, "PIEL: ¡AAAH!", 540, 300, 125, "billete", -.04 + .02 * math.sin(t * 30), (lt - .5) / .25, maxw=900)
    if k: rotulo(cr, "HUESO: BAH", 540, 300, 130, "billete", .03, (lt - d * .55) / .3, maxw=900)
@e_
def coca(cr, t, lt, d):
    k = ramp(lt, d * .58, d * .66)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, f_sala, blur=2, dx=20 * math.sin(t * .7)); tique(cr, 290, 1500, 1.2, "feliz" if k < .5 else "duda", (.6, 0), t, mochila=False, cc=(12 * math.sin(t * 3), 0), gc=.12 * math.sin(t * 3), md=(130, -240), mi=(-120, -400), gi="agarra"); venda(cr, 290 + 14 * math.sin(t * 3), 1500, 1.2, .12 * math.sin(t * 3))
        with en(cr, 290 - 160, 1500 - 500, 1.2, .08 * math.sin(t * 4)):                                          # quero de madera con cerveza de maíz
            poli(cr, [(-54, -90), (54, -90), (36, 70), (-36, 70)]); vol(cr, (186, 70, 60), 10); [linea(cr, [(-44, -30 + q), (-14, -6 + q), (14, -30 + q), (44, -6 + q)], 9, AMARILLO) for q in (0, 34)]; [(elipse(cr, -36 + 24 * i, -94 - 8 * abs(math.sin(t * 4 + i)), 24, 20), vol(cr, (255, 244, 200), 6)) for i in range(4)]
        inca(cr, 800, 1480, 1.15, t, 2, "sonrisa" if k < .5 else "duda", (-.8, 0) if k < .5 else (0, -.6), mi=(-170, -350), md=(170, -250 if k < .5 else -400))
        if k < .5:
            for i in range(6): a = -2.2 + i * .5; elipse_hoja(cr, 800 - 210, 1480 - 440, a + .1 * math.sin(t * 3 + i))
        else: [texto(cr, "?", 660 + 150 * i, 600 + 40 * math.sin(t * 4 + i * 2), 170, "billete", AMARILLO, giro=.2 * (i - 1)) for i in range(3)]
    if k < .5: rotulo(cr, "¿ANESTESIA?", 540, 300, 125, "billete", -.03, (lt - .3) / .3, maxw=900)
def elipse_hoja(cr, x, y, a):
    with en(cr, x, y, 1.25, a): cr.move_to(20, 0); cr.curve_to(50, -40, 110, -34, 140, 0); cr.curve_to(110, 34, 50, 40, 20, 0); cr.close_path(); vol(cr, (70, 190, 80), 7); linea(cr, [(0, 0), (126, 0)], 6, (30, 110, 60))
@e_
def raspar(cr, t, lt, d):
    a = d * .42; b = lt > d * .62
    if lt < a:
        with camara(cr, 1.05 + .08 * lt / a, 540, 1000):
            capa(cr, f_sala, blur=2); cama(cr, 420, 1560, 1.0); tumbado(cr, 340, 1510, 1.15, t, "asco", (.8, -.7)); r = t * 9; hx, hy = 330 + 26 * math.cos(r), 716 + 14 * math.sin(r)
            cirujano(cr, 830, 1540, 1.2, t, "normal", (-1, .1), mi=((hx + 130 - 830) / 1.2, (hy + 30 - 1540) / 1.2), md=(120, -250), gi="agarra"); raspador(cr, hx + 120, hy + 6, .8, -1.5); [(elipse(cr, 300 + 90 * math.cos(i * 1.7 + t * 6), 690 - 60 * ((t * 2 + i / 5) % 1), 9, 9), vol(cr, HUESO, 4)) for i in range(5)]
        rotulo(cr, "RAS, RAS, RAS", 540, 300, 115, "billete", .03 * math.sin(t * 12), (lt - .2) / .3, maxw=900)
    else:                                                                                                      # corte: hueso, membrana y cerebro
        u = clamp((lt - a) / (d * .72 - a)); f = ease(u); hondo = 250 * f
        with camara(cr, 1.05 + .06 * ease((lt - a) / (d - a)), 540, 980):
            capa(cr, f_corte); cr.move_to(330, 740); cr.curve_to(400, 740 + hondo * 1.15, 680, 740 + hondo * 1.15, 750, 740); cr.line_to(750, 732); cr.line_to(330, 732); cr.close_path(); plano(cr, (90, 210, 210)); cr.move_to(330, 742); cr.curve_to(400, 740 + hondo * 1.15, 680, 740 + hondo * 1.15, 750, 742); col(cr, INK); cr.set_line_width(12); cr.stroke()
            x = 540 + (70 * math.sin(t * 10) if not b else 0); y = 740 + hondo * .82 - (30 + 90 * ramp(lt, d * .74, d * .84)); raspador(cr, x, y - 200, 1.3, TAU / 2 + (.2 * math.sin(t * 10) if not b else 0)); (ojos(cr, x, y - 70, 27, "chulo"), boca(cr, x, y - 18, 24, "chulo")) if b else None; ce = "susto" if not b else "feliz"
            ojos(cr, 540, 1200, 70, ce, (0, -.9), t, ROSA); boca(cr, 540, 1340, 56, ce, t); rubor(cr, 540, 1290, 190); [(elipse(cr, 360 + 60 * i, 700 - 90 * ((t * 1.7 + i * .37) % 1), 12, 10), vol(cr, HUESO, 5)) for i in range(7)] if not b else None
        rotulo(cr, "¡STOP!", 540, 300, 150, "billete", -.03, (lt - d * .72) / .25)
def f_corte(cr):
    grad(cr, 0, 760, (30, 130, 160), (90, 210, 210)); cr.rectangle(-W, 740, 3 * W, 290); vol(cr, HUESO, 12, d=.05); g = np.random.default_rng(5); [(elipse(cr, g.uniform(-60, 1140), g.uniform(800, 980), 16 + 18 * g.random(), 12 + 10 * g.random()), plano(cr, (226, 196, 150), 5)) for _ in range(34)]
    cr.rectangle(-W, 1030, 3 * W, 36); vol(cr, (90, 160, 240), 9, som=0); cr.rectangle(-W, 1066, 3 * W, 1200); vol(cr, (255, 130, 160), 10, som=0, brillo=False)
    for i in range(8): x = i * 160 - 40; linea(cr, [(x, 1090), (x + 70, 1170), (x - 20, 1260), (x + 80, 1380), (x, 1500), (x + 60, 1640)], 15, (214, 80, 124), curva=True) if not 1 < i < 6 else linea(cr, [(x - 40, 1640), (x + 30, 1700), (x - 10, 1780), (x + 60, 1900)], 15, (214, 80, 124), curva=True)
    texto(cr, "HUESO", 200, 890, 62, "billete", BLANCO); texto(cr, "MEMBRANA", 810, 1046, 56, "billete", (190, 226, 255))
@e_
def ochenta(cr, t, lt, d):
    k = ramp(lt, d * .42, d * .85); n = int(100 - 20 * k)
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1050):
        capa(cr, f_ocaso, blur=3)
        for i in range(100):
            x, y = 112 + (i % 10) * 95, 560 + (i // 10) * 76; v = (i * 37 + 11) % 100 < 80 or k <= ((i * 13) % 100) / 100 * .8; o = 7 * abs(math.sin(t * 5 + i))
            with en(cr, x, y - (o if v and k > .3 else 0), .38):
                caja(cr, -88, -92, 176, 170, 16); vol(cr, (255, 226, 160) if v else (130, 116, 150), 13); caja(cr, -84, -78, 168, 26, 4); plano(cr, ROJO if v else (100, 80, 120)); [(elipse(cr, sg * 34, -14, 15, 19), plano(cr, INK)) for sg in (-1, 1)]; linea(cr, [(-30, 36), (0, 54 if v else 24), (30, 36)], 13, curva=True)
        tique(cr, 540, 1800, 1.0, "susto" if lt < d * .5 else "feliz", (0, -.8), t, sombra_=False, mochila=False, mi=(-190, -470 - 20 * math.sin(t * 9)), md=(190, -470 + 20 * math.sin(t * 9))); venda(cr, 540, 1800, 1.0)
    if lt > d * .42: rotulo(cr, "80 DE CADA 100", 540, 340, 120, "billete", -.03, (lt - d * .5) / .3, maxw=930)
@e_
def hueso(cr, t, lt, d):
    c = ease(lt / (d * .8))
    with camara(cr, 1.05 + .1 * ease(lt / d), 540, 900):
        capa(cr, f_vitrina2); craneo(cr, 540, 930, 2.1, ((36, -86, 44),), .02 * math.sin(t * 2), "feliz" if c > .7 else "duda", t, c, (.2, -.8))
        if c > .15: [estrella(cr, 616 + 150 * math.cos(TAU * i / 5 + t), 750 + 130 * math.sin(TAU * i / 5 + t), 22 + 8 * math.sin(t * 7 + i), BLANCO) for i in range(5)]
        flecha(cr, 920, 500, 740, 690, -.3, 44, k=ramp(lt, d * .3, d * .5)); tique(cr, 880, 1740, .95, "sonrisa", (-.9, -.8), t, sombra_=False, mochila=False, mi=(-160, -430), md=(120, -250), gi="señala", ai=-2.2); venda(cr, 880, 1740, .95)
    rotulo(cr, "HUESO NUEVO", 540, 300, 120, "billete", -.03, (lt - d * .5) / .3, maxw=900)
def f_vitrina2(cr):
    grad(cr, 0, H, (90, 40, 110), (190, 70, 120), (255, 160, 120)); halo(cr, 540, 860, 760, (255, 240, 180), .9); [(cr.rectangle(-W, y, 3 * W, 8), plano(cr, BLANCO, 0, .08)) for y in range(0, 1900, 110)]
    caja(cr, 200, 1300, 680, 70, 12); vol(cr, (255, 200, 60), 11); caja(cr, 250, 1366, 580, 800, 8); vol(cr, (70, 40, 110), 11)
@e_
def siete(cr, t, lt, d):
    n = min(7, 1 + int(lt / (d * .62) * 7)); P = [(-250, -20), (-190, -110), (-105, -170), (0, -195), (105, -170), (190, -110), (250, -20)]
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, f_andes, blur=2); tique(cr, 540, 1500, 1.35, "agotado" if n < 7 else "chulo", (0, .2), t, mochila=False, mi=(-120, -240), md=(120, -240)); 
        for i in range(n):
            a = 2.6 * (i - 3) / 6; x, y = 540 + (i % 2 * 2 - 1) * (30 + 9 * i), 640 + 17 * i
            with en(cr, 540 + 96 * math.sin(a * .8) * 1.1, 612 + 34 * (i % 3), rebote((lt - i * d * .62 / 7) / .2) * 1.05, .7 * (1 if i % 2 else -1)): caja(cr, -58, -19, 116, 38, 18); vol(cr, (255, 190, 160), 7); caja(cr, -18, -15, 36, 30, 5); plano(cr, BLANCO, 4)
        for sg, i in ((-1, 1), (1, 4)): inca(cr, 540 + sg * 400, 1380, .85, t, i, "susto", (-sg, 0), mi=(-120, -380), md=(120, -380))
    rotulo(cr, f"{n}" if n < 7 else "¡7 VECES!", 540, 310, 150, "billete", -.03, 1)
@e_
def guerra(cr, t, lt, d):
    k = ramp(lt, d * .62, d * .74)
    with camara(cr, 1.05 + .06 * ease(lt / d), 540, 1000):
        capa(cr, f_campa, dx=16 * math.sin(t * .6)); [humo(cr, x, 760, t + x, 4, 1.3) for x in (170, 930)]
        for i, x in enumerate((170, 420, 670, 920)):
            v = i % 2 == 0 or k < .5
            if v: yanqui(cr, x, 1440, .92, t + i, "agotado" if k < .5 else "susto", (.5 if x < 540 else -.5, 0), mi=(-100, -240), md=(100, -240))
            else:
                with en(cr, x, 1440, 1.0): sombra(cr, 0, 4, 100); caja(cr, -22, -210, 44, 210, 5); vol(cr, MADERA, 8); caja(cr, -80, -160, 160, 42, 5); vol(cr, MADERA, 8)
                with en(cr, x, 1230, .92, .1): cr.move_to(-104, 0); cr.curve_to(-112, -120, 104, -124, 106, -4); cr.close_path(); vol(cr, (40, 60, 140), 9); cr.move_to(-30, -14); cr.curve_to(40, -36, 130, -28, 160, 8); cr.curve_to(100, 4, 30, 6, -30, 6); cr.close_path(); vol(cr, (30, 44, 110), 8)
    rotulo(cr, "EE. UU., 1863" if k < .5 else "1 DE CADA 2", 540, 300, 125, "billete", -.03, (lt - .3) / .3 if k < .5 else (lt - d * .68) / .3, maxw=930)
@e_
def dedos(cr, t, lt, d):
    with camara(cr, 1.05 + .08 * ease(lt / d), 540, 950):
        capa(cr, f_campa, blur=4); medico(cr, 350, 1520, 1.35, t, "sonrisa" if lt < d * .6 else "duda", (.7, 0), mi=(-150, -260), md=(230, -470), gd="abierta", ad=-1.4)
        x, y = 800, 830 + 12 * math.sin(t * 5)
        with en(cr, x, y, 3.3, -TAU / 4 + .06 * math.sin(t * 6)): mano(cr, 0, 0, 0, "abierta", (246, 190, 150))
        [(elipse(cr, x + a, y + b, r, r * .8), plano(cr, (120, 76, 60), 0, .85)) for a, b, r in ((-60, -50, 26), (40, -110, 22), (10, 10, 34), (64, -30, 18), (-14, -140, 17))]
        for i in range(6):
            a = TAU * i / 6 + t * .9; g = (x + 205 * math.cos(a), y - 40 + 250 * math.sin(a))
            with en(cr, *g, .8, .3 * math.sin(t * 4 + i)): [linea(cr, [(0, 0), (62 * math.cos(q), 62 * math.sin(q))], 13, (70, 150, 60)) for q in [TAU * j / 8 for j in range(8)]]; elipse(cr, 0, 0, 48, 46); vol(cr, ((130, 220, 80), (240, 130, 200), (255, 180, 60))[i % 3], 8); ojos(cr, 0, -8, 17, "picaro", (0, 0), t); boca(cr, 0, 20, 15, "feliz")
        tique(cr, 800, 1700, .95, "asco", (-.2, -.9), t, mochila=False, sombra_=False, mi=(-130, -260), md=(130, -260)); venda(cr, 800, 1700, .95)
    rotulo(cr, "SIN LAVAR", 540, 300, 135, "billete", -.03, (lt - d * .45) / .3)
@e_
def bala(cr, t, lt, d):
    k = ramp(lt, d * .5, d * .6)
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000, 0, 14 * math.sin(t * 55) * (k > .5) * (1 - ramp(lt, d * .6, d * .8)), 0):
        capa(cr, f_andes, blur=3); cr.save(); poli(cr, [(560, -400), (2400, -400), (2400, 2400), (520, 2400)]); cr.clip(); capa(cr, f_campa, blur=2); cr.restore(); linea(cr, [(560, -200), (520, 2200)], 26); linea(cr, [(560, -200), (520, 2200)], 12, BLANCO)
        for sg, x, r in ((-1, 280, 0), (1, 800, 1)):
            caja(cr, x - 130, 1180, 260, 300, 10); vol(cr, (200, 180, 176) if not r else MADERA, 11); z = k > .5
            if r and z:
                g = np.random.default_rng(3); f = lt - d * .55; [(lambda a, v: (poli(cr, [(x + math.cos(a) * v * f * 4 + q, 1060 + math.sin(a) * v * f * 4 + 500 * f * f * .4 + w) for q, w in ((-34, 20), (4, -36), (36, 24))]), vol(cr, (226, 120, 60), 7)))(g.random() * TAU, 60 + 150 * g.random()) for _ in range(16)]; polvo(cr, x, 1150, f / .7, 1.6)
            else: suave(cr, [(x - 80, 1180), (x - 120, 1090), (x - 60, 990), (x + 60, 990), (x + 120, 1090), (x + 80, 1180)]); vol(cr, (226, 120, 60), 10); caja(cr, x - 46, 950, 92, 50, 12); vol(cr, (226, 120, 60), 8); grietas(cr, x - 30, 1080, 80, 7, 4) if z and not r else None; ojos(cr, x, 1070, 24, "agotado" if z and not r else "susto", (-.6 if r else .4, -.6), t); boca(cr, x, 1128, 24, "mareo" if z and not r else "susto", t)
        if k <= .5: f = clamp(lt / (d * .52)); roca(cr, 280 + 150 * (1 - f), 520 + 430 * f, 48, (150, 140, 170), 3); y = 520 + 430 * f; elipse(cr, 800, y, 44, 44); vol(cr, (90, 90, 120), 9); [linea(cr, [(800 - 30 + 30 * i, y - 70), (800 - 30 + 30 * i, y - 150)], 9, NARANJA) for i in range(3)]
    rotulo(cr, "PIEDRA", 270, 330, 88, "billete", -.03, (lt - .2) / .3); rotulo(cr, "BALA", 810, 330, 88, "billete", .03, (lt - .4) / .3)
@e_
def siglos(cr, t, lt, d):
    k = ease((lt - d * .5) / (d * .4)); f = lerp(8, 4, k) if lt > d * .5 else 8
    with camara(cr, 1.05 + .05 * ease(lt / d), 540, 1000):
        capa(cr, f_ocaso, blur=2)
        E = [(150, 1290, 40), (410, 1160, 53), (680, 1000, 80)]
        for i, (x, y, p) in enumerate(E): z = rebote((lt - .1 - i * d * .11) / .3) if lt > .1 + i * d * .11 else 0; caja(cr, x - 120, y + 30 * (1 - z), 270, 900, 12); vol(cr, ((170, 120, 110), (200, 150, 110), (240, 190, 80))[i], 11); [linea(cr, [(x - 110, y + 90 * j), (x + 140, y + 90 * j)], 6, INK, .5) for j in range(1, 6)]; texto(cr, f"{p}%", x + 14, y + 74, 84, "billete", BLANCO, maxw=220) if z > 0 else None
        inca(cr, 160, 1290, .62, t, 1, "agotado" if lt > d * .5 else "duda", (1, -.4)); inca(cr, 425, 1160, .66, t, 4, "normal", (1, -.4)); cirujano(cr, 690, 1000, .72, t, "chulo", (-.6, .2), md=(150, -430), gd="agarra"); raspador(cr, 690 + 118, 1000 - 320, .6, .2)
        tique(cr, 950, 1660, .8, "feliz" if lt < d * .5 else "susto", (-.9, -.5), t, mochila=False, mi=(-130, -330), md=(110, -250)); venda(cr, 950, 1660, .8); flecha(cr, 400, 640, 180, 800, -.3, 40, k=ramp(lt, d * .55, d * .7))
    rotulo(cr, "¿CUÁNTOS SE SALVABAN?", 540, 300, 90, "billete", -.03, (lt - .2) / .3, maxw=940)
@e_
def bucle(cr, t, lt, d):
    k = lt > d * .5
    with camara(cr, 1.05 + .13 * ease(lt / d), 540, 1000):
        capa(cr, f_sala, blur=2); cama(cr, 480, 1560, 1.1); tumbado(cr, 400, 1500, 1.25, t, "duda" if not k else "chulo", (.8, -.2), mi=(-150, -280), md=(120, -330 if k else -260), gd="señala" if k else "abierta", ad=-.1 if k else None); venda(cr, 400, 1500, 1.25)
        h = 640 + 14 * math.sin(t * 5); cirujano(cr, 860, 1560, 1.3, t, "sonrisa" if k else "picaro", (-1, 0), mi=(-150, (h + 60 - 1560) / 1.3), md=(130, -250), gi="agarra"); raspador(cr, 860 - 195, h + 60, 1.1, -.3)
