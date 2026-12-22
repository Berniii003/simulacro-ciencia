"""Prueba de animación VIVO: 9 escenas, dos o tres por canal. Son el EJEMPLO de cómo se dibuja una escena con este estilo (ver ESTILO.md).
uso: python3 vivo_demo.py voz | stills | video [salida.mp4]      Cada escena es fn(cr, t, d): t = segundos desde que entra, d = lo que dura."""
import sys, json, subprocess
from multiprocessing import Pool
from vivo_fondos import *
from vivo_thumb import cerebro
if __name__ == "__main__" and W > H: sys.exit("la prueba es vertical: no uses FORMAT=16:9")

# ---------- SIMULACRO ----------
def tierra(cr, x, y, r, g):
    halo(cr, x, y, r * 1.25, (120, 220, 255), .7); elipse(cr, x, y, r, r); vol(cr, (30, 140, 240), 13, d=.09); cr.save(); elipse(cr, x, y, r - 6, r - 6); cr.clip()
    with en(cr, x, y, 1, g):
        for a, q, s, e in ((.3, .62, 1, 1), (1.7, .7, 2, 1.1), (2.9, .6, 3, .9), (4.1, .72, 4, 1.1), (5.3, .55, 5, .9), (0, .1, 6, .7)):
            rng = np.random.default_rng(s); cx, cy = math.cos(a) * r * q, math.sin(a) * r * q; suave(cr, [(cx + math.cos(TAU * i / 9) * r * .3 * e * rng.uniform(.7, 1.3), cy + math.sin(TAU * i / 9) * r * .26 * e * rng.uniform(.7, 1.3)) for i in range(9)]); vol(cr, (84, 200, 70), 9, d=.1)
    cr.restore()
    for i in range(12):                                                         # casas y árboles alrededor
        a = g + TAU * i / 12
        if math.sin(a) < .5:
            with en(cr, x + math.cos(a) * r, y + math.sin(a) * r, 1.15, a + TAU / 4):
                if i % 3 == 0: caja(cr, -44, -70, 88, 80, 6); vol(cr, ((255, 120, 90), (255, 210, 90), (120, 200, 255), (240, 140, 220))[i // 3], 8); poli(cr, [(-58, -66), (0, -126), (58, -66)]); vol(cr, (200, 50, 70), 8); caja(cr, -14, -36, 28, 44, 5); vol(cr, (110, 60, 40), 6)
                else: linea(cr, [(0, 6), (0, -40)], 24); linea(cr, [(0, 6), (0, -40)], 11, (150, 90, 50)); elipse(cr, 0, -78, 42, 50); vol(cr, (50, 180, 80), 8)
def sim_gira(cr, t, d):
    with camara(cr, 1.02 + .06 * ease(t / d), 540, 900):
        capa(cr, espacio, dx=-40 * t, z=1.05); planeta(cr, 870, 560, 74, (240, 226, 200)); tierra(cr, 540, 1560, 560, -t * .9)
        for i in range(6): f = (t * 1.7 + i / 6) % 1; a = -.5 - i * .43; cr.new_path(); cr.arc(540, 1560, 640 + 34 * (i % 3), a - .28 - f * .3, a - f * .3); col(cr, BLANCO, .75 * math.sin(f * math.pi)); cr.set_line_width(11); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        b = 5 * math.sin(t * 7); dumi(cr, 540, 1012, 1.0, "feliz" if t < 1.5 else "normal", (.4, 0), t, mi=(-160, -400 - 40 * math.sin(t * 9)), md=(130, -290 + b), gd="agarra", ad=0, gc=.05 * math.sin(t * 4), incl=.03 * math.sin(t * 3))
        with en(cr, 716, 715 + b, .7): [linea(cr, [(70, -70), (112, -60), (106, -14), (68, -20)], w, c, curva=True) for w, c in ((34, INK), (17, ROJO))]; caja(cr, -66, -96, 138, 116, 20); vol(cr, ROJO, 9); elipse(cr, 2, -94, 66, 17); vol(cr, (110, 60, 34), 7); elipse(cr, 0, -130 - 20 * math.sin(t * 5), 18, 26); plano(cr, BLANCO, 0, .6)
    rotulo(cr, "1.670 KM/H", 540, 215, 118, "simulacro", -.03, (t - .9) / .35)
def vaca(cr, x, y, e, g, t):
    with en(cr, x, y, e, g):
        for q in (-80, -40, 50, 90): tubo(cr, [(q, 30), (q + 14 * math.sin(t * 20 + q), 70), (q + 24 * math.sin(t * 20 + q), 108)], 24, BLANCO, 7)
        suave(cr, [(-130, -50), (0, -78), (130, -56), (142, 20), (90, 58), (-90, 58), (-140, 20)]); vol(cr, BLANCO, 10); [(elipse(cr, a, b, c, c * .8), plano(cr, (60, 40, 70))) for a, b, c in ((-60, -20, 34), (40, 10, 28), (92, -30, 20))]; elipse(cr, -20, 60, 34, 18); vol(cr, ROSA, 6)
        with en(cr, 176, -66, 1, .1): [(elipse(cr, s * 60, -26, 26, 13), vol(cr, BLANCO, 7)) for s in (-1, 1)]; elipse(cr, 0, 0, 56, 62); vol(cr, BLANCO, 9); ojos(cr, 0, -18, 19, "panico", (0, 0), t); elipse(cr, 0, 40, 46, 28); vol(cr, ROSA, 7); boca(cr, 0, 46, 20, "susto", t)
def ciudad(cr, y=1240):
    grad(cr, 0, y, (26, 120, 245), (110, 214, 255), (230, 250, 255)); [nube(cr, W * a, b, e) for a, b, e in ((.15, 420, 1.2), (.8, 560, 1.5), (.45, 300, .9))]
    for j, (cc, h0) in enumerate((((120, 150, 240), 470), ((255, 150, 110), 300))):
        for i in range(-1, 8 + j): w = 190 - 30 * j; x = i * w - 60 * j; h = h0 + (i * 97 + j * 41) % 210; caja(cr, x, y - h, w - 8, h + 40, 8); vol(cr, mez(cc, ((255, 210, 90), (240, 110, 170), (90, 210, 200))[i % 3], .35 * j + .1), 9, d=.1); [(caja(cr, x + 26 + a * 52, y - h + 34 + b * 74, 32, 42, 4), plano(cr, (255, 244, 170) if (a + b + i) % 3 else (90, 120, 200), 5)) for a in range(3) for b in range(int(h / 74) - 1) if x + 26 + a * 52 < x + w - 40]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (84, 88, 120), 10, som=0, brillo=False); [(caja(cr, i * 260 - 100, y + 190, 150, 24, 6), plano(cr, AMARILLO)) for i in range(6)]; cr.rectangle(-W, y, 3 * W, 44); vol(cr, (190, 196, 214), 8, som=0)
def sim_frena(cr, t, d):
    k = clamp((t - .35) / .3); v = max(0, t - .5); tem = 16 * math.exp(-v * 2.5) if t > .35 else 0
    with camara(cr, 1.07, 540, 1000, -.05 * k, tem * math.sin(t * 70), tem * math.cos(t * 61)):
        capa(cr, ciudad); 
        if t > .5: [linea(cr, [(-100 + ((i * 331 + t * 2600) % 1500), 330 + i * 78), (60 + ((i * 331 + t * 2600) % 1500), 326 + i * 78)], 9, BLANCO, .7) for i in range(13)]
        with en(cr, 640 + v * 70, 640 - 50 * math.sin(v * 2), 1, v * 2.2): poli(cr, [(-70, -30), (-40, -86), (50, -86), (86, -30)]); vol(cr, (150, 226, 255), 9); caja(cr, -140, -36, 290, 76, 28); vol(cr, (240, 50, 70), 11); [(elipse(cr, q, 42, 36, 36), vol(cr, (50, 44, 70), 8), elipse(cr, q, 42, 14, 14), vol(cr, METAL, 5)) for q in (-80, 84)]
        vaca(cr, 180 + v * 110, 430 + 40 * math.sin(v * 3), .95, -.3 + .5 * v, t); f = t * 16
        with en(cr, 400 + min(v, 1.2) * 130 + 20 * math.sin(t * 3), 1000 + 20 * math.sin(t * 5), 1.12, lerp(0, 1.25, k)): dumi(cr, 0, 330 * 1, 1, "panico", (.7, .3), t, sombra_=False, cad=(0, -215), pi=(-60 + 40 * math.sin(f), -10), pd=(60 + 40 * math.sin(f + 2), -30), mi=(-210, -470 + 50 * math.sin(f)), md=(210, -500 + 50 * math.cos(f)))
        gotas(cr, 760 + min(v, 1.2) * 100, 700, t, 3, 1.2) if t > .7 else None

# ---------- CUERPO EN JAQUE ----------
def despertador(cr, x, y, e, t, num=None):
    with en(cr, x + 5 * math.sin(t * 55), y, e, .05 * math.sin(t * 48)):
        sombra(cr, 0, 330, 300)
        for sg in (-1, 1): linea(cr, [(sg * 130, 200), (sg * 190, 320)], 54); linea(cr, [(sg * 130, 200), (sg * 190, 320)], 34, (250, 190, 30)); cr.save(); cr.translate(sg * 150, -240); cr.rotate(sg * .55); elipse(cr, 0, 0, 96, 76, TAU / 2, TAU); cr.close_path(); vol(cr, (255, 200, 30), 11); cr.restore()
        elipse(cr, 0, 0, 262, 262); vol(cr, (236, 40, 66), 13); elipse(cr, 0, 0, 214, 214); vol(cr, (255, 248, 230), 10, som=.25); [linea(cr, [(math.sin(a) * 176, -math.cos(a) * 176), (math.sin(a) * 196, -math.cos(a) * 196)], 11) for a in (TAU * i / 12 for i in range(12))]
        for a, l, w, c in ((t * 3, 110, 20, INK), (t * 22, 156, 13, ROJO)): linea(cr, [(0, 0), (math.sin(a) * l, -math.cos(a) * l)], w, c)
        elipse(cr, 0, 0, 18, 18); vol(cr, INK, 0)
    tiembla(cr, x, y, 292 * e, -.8, -.3); tiembla(cr, x, y, 292 * e, TAU / 2 + .3, TAU / 2 + .8)
def cue_dias(cr, t, d):
    n = 1 + int(10 * ease(t / (d * .78)))
    with camara(cr, 1.04 + .08 * ease(t / d), 430, 1000):
        capa(cr, dormitorio, 1230); despertador(cr, 770, 1000, .92, t); s = .05 * math.sin(t * 2.2)
        rey(cr, 330, 1390, 1.16, "agotado" if n > 2 else "normal", (.5, 0), t, organo="panico" if n > 5 else "normal", mi=(-140, -190 + 8 * math.sin(t * 4)), md=(150, -270), incl=s, gc=s * 2.5 + (.12 if n > 5 else 0), cc=(0, 8 * math.sin(t * 2.2)))
    rotulo(cr, f"DÍA {n}", 540, 270, 170 * (1.08 if (t * 10 / (d * .78)) % 1 < .3 and n < 11 else 1), "cuerpo", -.03, t / .3)
def cue_nauseas(cr, t, d):
    z = lerp(1.0, 1.75, ease((t - d * .35) / (d * .5))); s = math.sin(t * 3.4)
    with camara(cr, max(z, 1.06), 540, 1010, .03 * s):
        capa(cr, dormitorio, 1230, False, (30, 170, 150)); q = 1 + .03 * math.sin(t * 9)
        rey(cr, 540, 1400, 1.36 * q, "asco" if t > .5 else "agotado", (.4 * s, .2), t, organo="panico", mi=(-128, -230), md=(128, -230), incl=.09 * s, gc=.16 * s, ai=.2, ad=TAU / 2 - .2, codos=(1, -1))
        for i in range(5): f = (t * .7 + i / 5) % 1; a = t * 3 + i * TAU / 5; x, y = 540 + math.cos(a) * 190 + 60 * s, 560 + math.sin(a) * 46; corazon(cr, x, y, .34, "agotado") if i % 2 else (elipse(cr, x, y, 22, 22), vol(cr, (150, 230, 90), 7))
def conejo(cr, x, y, e, t, c=(180, 110, 255), k=1.0):
    with en(cr, x, y + (1 - rebote(k)) * 700, e):
        for sg in (-1, 1):
            with en(cr, sg * 56, -520, 1, sg * .14 + .06 * math.sin(t * 6 + sg)): elipse(cr, 0, -90, 42, 140); vol(cr, c, 11); elipse(cr, 0, -76, 20, 96); vol(cr, (255, 160, 220), 6, som=.2)
        suave(cr, [(-150, 200), (-150, -200), (-130, -470), (0, -560), (130, -470), (150, -200), (150, 200)]); vol(cr, c, 13); ojos(cr, 0, -390, 54, "picaro", (math.sin(t * 2), .1), t, c); boca(cr, 0, -260, 62, "feliz")
def cue_alucina(cr, t, d):
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 1000, .012 * math.sin(t * 9)):
        capa(cr, dormitorio, 1230, True, (110, 40, 190)); halo(cr, 540, 900, 700, (255, 120, 220), .3)
        conejo(cr, 210, 1180, .95, t, k=(t - .5) / .35); conejo(cr, 890, 1140, 1.05, t + 1, (70, 210, 190), (t - 1.0) / .35); 
        if t > 1.5:
            with en(cr, 760, lerp(-420, -20, rebote((t - 1.5) / .35)), .62, math.pi - .1): conejo(cr, 0, 0, 1, t + 2, (255, 130, 60))
        p = t > .7; f = 6 * math.sin(t * 40) if p else 0; rey(cr, 540 + f, 1400, 1.18, "panico" if p else "agotado", (math.sin(t * 5), 0), t, organo="panico", mi=(-150, -470) if p else (-130, -200), md=(150, -470) if p else (130, -200), codos=(-1, 1) if p else (1, -1))
        gotas(cr, 540, 640, t, 3, 1.3) if p else None

# ---------- BILLETE SOLO IDA ----------
def velas(cr):
    capa_ = [(300, 1.0), (860, .8)]
    for x, e in capa_:
        with en(cr, x, 1180, e): caja(cr, -24, -1400, 48, 1400, 10); vol(cr, (150, 86, 46), 10); [(suave(cr, [(-230, y), (0, y - 14), (230, y), (262, y + 170), (214, y + 330), (0, y + 280), (-214, y + 330), (-262, y + 170)]), vol(cr, (255, 240, 206), 11), caja(cr, -262, y - 20, 524, 28, 12), vol(cr, (150, 86, 46), 9)) for y in (-900, -500)]
    for i in range(7): linea(cr, [(-60 + i * 40, 1180), (300, 160)], 7, (110, 62, 40))
def bil_pirata(cr, t, d):
    o = .035 * math.sin(t * 1.9)
    with camara(cr, 1.12, 540, 960, o):
        capa(cr, cielo_mar, 1080, "ocaso", dy=60 * math.sin(t * 1.9)); capa(cr, velas); capa(cr, cubierta, 1210); barril(cr, 960, 1240, 1.15); barril(cr, 90, 1420, 1.3)
        r = abs(math.sin(t * 7)); persona(cr, 740, 1330, 1.12, "feliz", (-1, .1), t, gorro="pirata", cg=(60, 30, 50), barba=True, pelo=(60, 34, 40), ropa=(200, 40, 60), ancho=1.2, mi=(-170, -300 - 30 * r), md=(190, -400), gd="agarra", ad=-1.2, cc=(0, -8 * r), gc=-.08 * r)
        with en(cr, 940, 860, 1.05, .1 + .05 * math.sin(t * 5)): suave(cr, [(-14, 0), (-22, -150), (30, -330), (40, -320), (26, -140), (16, 0)]); vol(cr, (214, 230, 246), 9); caja(cr, -46, -12, 92, 26, 12); vol(cr, AMARILLO, 8)
        m = 4 * math.sin(t * 44) * (t > .8); tique(cr, 300 + m, 1370, 1.12, "susto" if t > .8 else "feliz", (1, 0), t, mi=(-120, -230), md=(130, -250), incl=-.06 * (t > .8), rod=(-1, 1)); gotas(cr, 300, 640, t, 3, 1.1) if t > .8 else None
    rotulo(cr, "1 SEMANA", 540, 400, 140, "billete", -.03, (t - .4) / .35)
def bodega(cr, y=1130):
    grad(cr, 0, H, (90, 40, 60), (190, 92, 60)); [(cr.rectangle(-W, i * 150 - 60, 3 * W, 146), vol(cr, (156, 82, 54) if i % 2 else (142, 72, 50), 8, som=.2, d=.05)) for i in range(9)]
    elipse(cr, 820, 560, 150, 150); vol(cr, (230, 170, 60), 13); elipse(cr, 820, 560, 112, 112); vol(cr, (110, 200, 250), 9, brillo=False); halo(cr, 820, 560, 420, (255, 240, 180), .5); caja(cr, -300, 200, 1700, 70, 10); vol(cr, (120, 60, 42), 11)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (214, 134, 66), 12, d=.03); [linea(cr, [(540 + i * 170, y + 6), (540 + i * 400, H * 1.1)], 7, (130, 66, 50)) for i in range(-6, 7)]
def bil_galleta(cr, t, d):
    x = lerp(330, 860, ease((t - .9) / (d - .9))); anda = t > .9; f = t * 18
    with camara(cr, 1.05 + .05 * ease(t / d), 540, 1000, .02 * math.sin(t * 1.9)):
        capa(cr, bodega); mx = clamp((x - 460) / 260, -1, 1); g = .7 * .1 * mx
        with en(cr, 470, 1420, 1.5): tique(cr, 0, 0, 1, "asco" if not anda else "panico", (mx, .9), t, mochila=False, mi=(-190, -230), md=(190, -210), gc=g, sombra_=False)
        cr.rectangle(-W, 1130, 3 * W, 2 * H); cr.save(); cr.clip(); capa(cr, bodega); cr.restore(); linea(cr, [(-W, 1130), (2 * W, 1130)], 12)
        [mano(cr, q, 1140, TAU / 4 * .9, "agarra", (255, 226, 160), 1.5) for q in (150, 800)]
        elipse(cr, 330, 1290, 230, 62); vol(cr, METAL, 11, d=.1); elipse(cr, 330, 1284, 170, 40); vol(cr, (190, 204, 226), 7, som=.2); y = 1270 - (12 * abs(math.sin(f / 2)) + 26 if anda else 0); sombra(cr, x, 1290, 170)
        if anda: [tubo(cr, [(x + q, y), (x + q + 16, y + 20), (x + q + 22 * math.sin(f + i * 1.9), y + 46)], 11, (90, 50, 60), 5) for i, q in enumerate((-90, -54, -18, 18, 54, 90))]
        suave(cr, [(x + math.cos(TAU * i / 18) * (136 + 9 * (i % 2)), y - 92 + math.sin(TAU * i / 18) * (118 + 9 * (i % 2))) for i in range(18)]); vol(cr, (240, 176, 84), 12); [(elipse(cr, x + a, y - 92 + b, 9, 9), plano(cr, (150, 90, 40))) for a, b in ((-90, -20), (-60, 60), (70, 70), (96, -10), (0, -92), (0, 88))]
        for i, (a, b) in enumerate(((-52, -50), (46, -34), (-10, 34), (78, 34), (-88, 22))):
            o = clamp((t - .2 - i * .12) / .2)
            if o > 0: elipse(cr, x + a, y - 92 + b, 30 * o, 27 * o); plano(cr, (90, 46, 40), 5); ojos(cr, x + a, y - 96 + b, 12 * o, "normal", (.6, 0), t + i, (140, 200, 80))

# ---------- GOLPE MAESTRO ----------
def lisa(cr, x, y, e=1.0, g=0.0, mira=(0, 0), expr="normal"):
    with en(cr, x, y, e, g):
        caja(cr, -140, -182, 280, 364, 10); vol(cr, (244, 178, 30), 12); caja(cr, -108, -150, 216, 300, 4); vol(cr, (120, 176, 130), 8, brillo=False); cr.save(); caja(cr, -108, -150, 216, 300, 4); cr.clip(); suave(cr, [(-160, 60), (-90, -60), (-30, 0), (40, -70), (120, -20), (160, 60)]); vol(cr, (70, 140, 130), 6)
        elipse(cr, 0, -30, 76, 96); vol(cr, (70, 40, 40), 8); suave(cr, [(-120, 180), (-96, 60), (-30, 34), (30, 34), (96, 60), (120, 180)]); vol(cr, (70, 60, 50), 8); elipse(cr, 0, -36, 54, 68); vol(cr, PIEL, 7); ojos(cr, 0, -46, 19, expr, mira, 0, PIEL, ceja=PIEL); linea(cr, [(-18, -4), (2, 4), (22, -10)], 6, curva=True); [(elipse(cr, q, 118, 46, 18), vol(cr, PIEL, 6)) for q in (-20, 22)]; cr.restore()
def poli_lupa(cr, x, y, e, t, flip, **k):
    persona(cr, x, y, e, "duda", (.8, .4), t, gorro="policia", ropa=(40, 100, 220), cg=(30, 70, 190), bigote=True, flip=flip, md=(120, -400), gd="agarra", ad=-1.2, mi=(-130, -210), incl=.1, **k); s = -1 if flip else 1
    with en(cr, x + s * (62 + 8 * math.sin(t * 4)) * e, y - 512 * e, e, 0, s):       # la lupa le agranda el ojo
        linea(cr, [(40, 60), (70, 112)], 34); linea(cr, [(40, 60), (70, 112)], 18, (190, 110, 60)); elipse(cr, 0, 0, 76, 76); vol(cr, (200, 240, 255), 0); elipse(cr, 0, 4, 54, 58); vol(cr, (255, 255, 255), 8, som=.15); elipse(cr, 18 * math.sin(t * 2.3), 8, 27, 30); plano(cr, (22, 10, 30)); elipse(cr, 18 * math.sin(t * 2.3) - 10, -4, 10, 10); plano(cr, BLANCO)
        elipse(cr, 0, 0, 76, 76); col(cr, INK); cr.set_line_width(30); cr.stroke_preserve(); col(cr, AMARILLO); cr.set_line_width(14); cr.stroke()
def gol_delante(cr, t, d):
    k = (t - d * .45) / .35
    with camara(cr, 1.04 + .07 * ease(t / d), 540, 950):
        capa(cr, museo, 1220); cr.save(); cr.translate(540, 1000); lisa(cr, 0, -260 * rebote(k) if k > 0 else 0, 1.15, .05 * math.sin(t * 5) * (k > 0), (math.sin(t * 3), 0)); cr.restore()
        caja(cr, 330, 1010, 420, 380, 12); vol(cr, (110, 30, 70), 12); caja(cr, 300, 980, 480, 56, 10); vol(cr, (244, 178, 30), 11)
        o = 24 * math.sin(t * 2.6); poli_lupa(cr, 210 + o, 1390, 1.12, t, True); poli_lupa(cr, 870 - o, 1400, 1.12, t + .7, False)
    rotulo(cr, "¿DÓNDE ESTÁ?", 540, 400, 140, "golpe", -.03, (t - .3) / .3, maxw=760); flecha(cr, 860, 560, 700, 660, .3, 44, k=ease((t - d * .62) / .3))
def gol_huye(cr, t, d):
    x = lerp(-60, 640, ease(t / d) * .85 + .15 * t / d); f = t * 7.5; w = paso(f, 100, 60, False)
    with camara(cr, 1.05, 540, 950):
        capa(cr, museo, 1220, dx=lerp(60, -60, t / d))
        persona(cr, 860, 1330, 1.05, "chulo", (1, -.2), t, gorro="policia", ropa=(40, 100, 220), cg=(30, 70, 190), bigote=True, mi=(-60, -170), md=(150, -260), gc=.05 * math.sin(t * 3)); [linea(cr, [(930 + 22 * i, 640 - 26 * i - 10 * math.sin(t * 6)), (944 + 22 * i, 626 - 26 * i - 10 * math.sin(t * 6))], 10, BLANCO) for i in range(3)]
        def cuadro(cr): lisa(cr, 96, -300 - 6 * abs(math.cos(f)), .82, .06 * math.sin(f), (-.8, 0), "susto")
        maestro(cr, x, 1410, 1.24, "picaro", (1 if t % 1.6 < 1.1 else -1, 0), t, mi=(-70, -250), md=(206, -250), gd="agarra", ad=2.6, incl=.12, atras="i", delante=cuadro, **w); polvo(cr, x - 120, 1410, (f / math.pi) % 1, .55)

DEMO = {
    "simulacro": [(sim_gira, "¿Y si la Tierra dejara de girar de golpe?"), (sim_frena, "Todo lo que no esté sujeto seguiría a mil seiscientos setenta kilómetros por hora.")],
    "cuerpo": [(cue_dias, "¿Qué le pasa a tu cuerpo si no duermes en once días?"), (cue_nauseas, "Al tercer día llegan las náuseas."), (cue_alucina, "Y después, las alucinaciones: ves cosas que no están.")],
    "billete": [(bil_pirata, "¿Sobrevivirías una semana en un barco pirata?"), (bil_galleta, "Desayuno: galleta con tantos bichos que decían que andaba sola.")],
    "golpe": [(gol_delante, "¿Por qué la policía no encontró la Mona Lisa, si la tenía delante?"), (gol_huye, "Un hombre descuelga el cuadro… y se lo lleva.")]}
NOMBRE = dict(simulacro="SIMULACRO", cuerpo="CUERPO EN JAQUE", billete="BILLETE SOLO IDA", golpe="GOLPE MAESTRO")
FPS, SR, TMP = 30, 44100, "/tmp/vivo_demo"
def voz():
    import soundfile as sf, voz as V, voz_golpe as vg
    parts, seg, t = [np.zeros(int(.12 * SR), np.float32)], [], .12
    for canal, es in DEMO.items():
        dec = V.locutor(canal) if canal != "golpe" else None; vg.SID = 5; T = vg.tts() if canal == "golpe" else None
        for i, (fn, txt) in enumerate(es):
            a = vg.say(T, txt, 1.12) if canal == "golpe" else cv2.resize(np.asarray(dec(txt, .95), np.float32).reshape(1, -1), None, fx=SR / V.SR, fy=1).ravel(); a = a / (np.abs(a).max() + 1e-9) * .85
            g = .5 if i == len(es) - 1 else .22; seg.append(dict(canal=canal, i=i, t=t - .1, v0=t, v1=t + len(a) / SR, txt=txt)); parts += [a, np.zeros(int(g * SR), np.float32)]; t += len(a) / SR + g
    v = np.concatenate(parts); x = np.random.default_rng(1).standard_normal(int(.35 * SR)).astype(np.float32); x = cv2.GaussianBlur(x.reshape(1, -1), (0, 0), 6).ravel() * np.sin(np.linspace(0, np.pi, int(.35 * SR))) ** 2 * .7   # solo un soplido suave en cada corte: nada de tonos agudos
    for s in seg[1:]: i = int(max(s["t"] - .1, 0) * SR); v[i:i + len(x)] += x[:len(v) - i]
    seg[0]["t"] = 0.0; sf.write(TMP + ".wav", v, SR); json.dump(dict(D=len(v) / SR, seg=seg), open(TMP + ".json", "w")); print(round(len(v) / SR, 1), [(s["canal"], round(s["t"], 1)) for s in seg])
J = json.load(open(TMP + ".json")) if os.path.exists(TMP + ".json") else None
def frame(t):
    import vert; k = max(i for i, s in enumerate(J["seg"]) if s["t"] <= t + 1e-6); s = J["seg"][k]; fin = J["seg"][k + 1]["t"] if k + 1 < len(J["seg"]) else J["D"]; su, cr = lienzo(); DEMO[s["canal"]][s["i"]][0](cr, t - s["t"], fin - s["t"]); fr = acabado(su)
    if k: fr = vert.golpe_zoom(fr, t - s["t"])
    vert.AMBER = SUBT[s["canal"]]; ov = _ov(k); ov.draw_vivo(fr, t); return fr
@functools.lru_cache(None)
def _ov(k):
    import vert, soundfile as sf; s = J["seg"][k]; o = vert.Overlay(dict(cues=[dict(text=s["txt"], start=s["v0"], end=s["v1"])], duration=J["D"]), " ", (), NOMBRE[s["canal"]]); o.suby = 1530; o.prepara(*sf.read(TMP + ".wav", dtype="float32")); return o
def _raw(i): return frame(i / FPS).tobytes()
if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if m == "voz": voz()
    elif m == "stills":
        ts = [s["t"] + (e - s["t"]) * q for s, e in zip(J["seg"], [x["t"] for x in J["seg"][1:]] + [J["D"]]) for q in (.3, .85)]
        with Pool(4) as p: ims = [cv2.resize(x, (324, 576), interpolation=cv2.INTER_AREA) for x in p.map(frame, ts)]
        cv2.imwrite(TMP + "_sheet.jpg", np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, 18, 6)]), [1, 88])
    else:
        out = sys.argv[2] if len(sys.argv) > 2 else TMP + ".mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", TMP + ".wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        with Pool(4) as po: [p.stdin.write(b) for b in po.imap(_raw, range(int(J["D"] * FPS)), chunksize=8)]
        p.stdin.close(); p.wait(); print(out, os.path.getsize(out) // 2 ** 20, "MB")
