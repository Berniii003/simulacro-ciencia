"""Largo SIMULACRO L3 (SERIE, SIM 10): aterrizas en la estrella de neutrones de la camiseta de Joy Division (CP 1919).
Estilo VIVO (ESTILO.md) con dumi, 1920x1080. Personas reales en caricatura amable: Jocelyn Bell y Jim Palfreyman. Mundos: prado de Cambridge de 1967 y
su cuarto de aparatos, espacio violeta y rosa, suelo de cristal azul de la estrella, interior de pasta nuclear y una colina de Tasmania de noche.
Las crestas de la camiseta se generan aquí con una fórmula: no son la gráfica de 1970 ni la portada del disco."""
import os
from vivo_fondos import *
import vert; vert.AMBER = SUBT["simulacro"]
from canales import CANALES

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "simulacro"; C = CANALES[CANAL]; PREFIX = C["PREFIX"]
NAME = "L3_neutrones"
VOZ = HERE + "/L3_neutrones_voz.json"
ROOT = 46.0
VIVO = True
CAPITULOS = {"antena": "La estudiante y el garabato", "magnetar": "Te equivocas de estrella", "detras": "La ves por detrás", "peso": "Aterrizas",
             "terron": "Un terrón de recuerdo", "vela": "La estrella tropieza", "choque": "Lo llevas puesto", "nobel": "¿Y Jocelyn?"}
SFX = {"promesa": "whoosh", "papel": "whoosh", "marcianos": "hit", "faro": "boom", "lavadora": "whoosh", "marea": "hit", "peso": "boom", "montana": "whoosh", "escalar": "hit",
       "pasta": "whoosh", "tropezon": "hit", "choque": "boom", "anillo": "whoosh", "final": "whoosh"}
S = 800
AZN = (150, 226, 255)                                                # color de la estrella de neutrones
P = 1.337                                                           # periodo de CP 1919 en segundos: todo lo que late en el vídeo late a su ritmo

def e2(fn):
    """Decorador: la escena recibe n (frase que se está diciendo), u (segundos desde que empezó) y du (lo que dura)."""
    def sc(t, lt, s):
        q = [x for x in s["cues"]]; d = s["end"] - s["start"]; n = max([i for i, x in enumerate(q) if lt >= x - .1] or [0]); a = q[n] - .1 if n else 0.0; b = q[n + 1] - .1 if n + 1 < len(q) else d
        su, cr = lienzo(); fn(cr, lt, n, lt - a, max(b - a, .5)); return acabado(su)
    globals()["sc_" + fn.__name__] = sc; return fn
def cam(cr, u, du, x=960, y=560, a=1.03, b=.08, giro=0.0): return camara(cr, a + b * ease(u / du), x, y, giro)
def rot(cr, s, u, t0=.4, x=800, y=140, tam=100, g=-.03, maxw=1180): rotulo(cr, s, x, y, tam, "simulacro", g, (u - t0) / .3, maxw=maxw)
def pulso(t, ancho=.16): f = (t / P) % 1; return math.exp(-((f - .12) / (ancho / 2)) ** 2)
def sale(u, t0, dur=.45): return rebote((u - t0) / dur) if u > t0 else 0.0

# ---------- piezas ----------
_G = np.random.default_rng(1919); _CR = [[(_G.uniform(-.34, .34), _G.uniform(.03, .09), _G.uniform(.25, 1.0)) for _ in range(6)] for _ in range(60)]
def cresta(i, x, t):
    """Altura (0–1) de la línea i en x ∈ [−1, 1]: bultos inventados en el centro, planos a los lados."""
    b = _CR[i % 60]; return sum(h * math.exp(-((x - c - .012 * math.sin(t * 2 + i + k)) / s) ** 2) * (.75 + .25 * math.sin(t * 3 + i * 1.7 + k)) for k, (c, s, h) in enumerate(b)) * math.exp(-(x / .55) ** 4)
def crestas(cr, x, y, w, h, n=16, t=0.0, c=BLANCO, amp=1.0, g=5, fondo=(26, 18, 44), k=1.0):
    """Las montañas de la camiseta. k = 0–1: cuántas líneas se han dibujado ya."""
    m = 44
    for i in range(int(n * k + .999)):
        yy = y - h / 2 + h * (i + .5) / n; fin = clamp(n * k - i); q = [(x - w / 2 + w * j / m, yy - amp * h / n * 1.9 * cresta(i, 2 * j / m - 1, t)) for j in range(int(m * fin) + 1)]
        if len(q) < 2: continue
        poli(cr, q + [(q[-1][0], yy + h / n * .5), (q[0][0], yy + h / n * .5)]); plano(cr, fondo); linea(cr, q, g, c)
def prenda(cr, x, y, e=1.0, t=0.0, r=0.0, n=15, k=1.0, amp=1.0):
    """La camiseta, extendida. ~640 px de alto."""
    with en(cr, x, y, e, r):
        cr.move_to(-90, -320); cr.curve_to(-50, -270, 50, -270, 90, -320); cr.line_to(190, -296); cr.line_to(370, -120); cr.line_to(270, -20); cr.line_to(214, -74); cr.line_to(222, 310); cr.curve_to(80, 326, -80, 326, -222, 310); cr.line_to(-214, -74); cr.line_to(-270, -20); cr.line_to(-370, -120); cr.line_to(-190, -296); cr.close_path(); vol(cr, (44, 32, 72), 13, d=.05)
        cr.move_to(-90, -320); cr.curve_to(-50, -262, 50, -262, 90, -320); col(cr, INK); cr.set_line_width(22); cr.stroke(); cr.move_to(-90, -320); cr.curve_to(-50, -262, 50, -262, 90, -320); col(cr, (90, 74, 130)); cr.set_line_width(9); cr.stroke()
        crestas(cr, 0, 30, 330, 400, n, t, fondo=(36, 26, 60), k=k, amp=amp)
def torso_cam(t=0.0):
    def f(cr, _): _tr(cr); vol(cr, (44, 32, 72)); crestas(cr, 0, -100, 104, 130, 7, t, g=4, fondo=(40, 28, 66))
    return f
from vivo import _tronco as _tr
JOC = dict(pelo=(70, 36, 30), peinado="largo", ropa=(236, 70, 90), falda=(60, 70, 160), gafas=True, piel=(255, 206, 170))
def joc(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, **k): persona(cr, x, y, e, expr, mira, t, **{**JOC, **k})
JIM = dict(pelo=(150, 90, 50), peinado="corto", barba=True, ropa=(60, 150, 120), piel=(255, 200, 160))
def jim(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, **k): persona(cr, x, y, e, expr, mira, t, **{**JIM, **k})
def astro(cr, x, y, e=1.0, expr="normal", mira=(0, 0), t=0.0, **k): dumi(cr, x, y, e, expr, mira, t, **{**dict(traje="astro", casco=True), **k})
def cara(cr, x, y, r, expr, t, piel, mira=(0, 0)): ojos(cr, x, y - r * .12, r * .22, expr, mira, t, piel); boca(cr, x, y + r * .34, r * .2, expr, t)
def haz(cr, x, y, ang, L=1500, ab=.13, c=(190, 250, 255), a=.5):
    for sg in (0, math.pi):
        with en(cr, x, y, 1, ang + sg):
            for q, w in ((a * .45, 1), (a * .6, .55), (a, .22)): poli(cr, [(0, -6), (L, -L * ab * w), (L, L * ab * w), (0, 6)]); plano(cr, c, 0, q)
def estrella(cr, x, y, r, t, expr="normal", c=AZN, mira=(0, 0), ang=None, giro=None, cara_=True):
    """Estrella de neutrones: bola lisa y brillante. ang = dirección de los chorros; giro = fase para que se vea rodar la superficie."""
    if ang is not None: haz(cr, x, y, ang)
    halo(cr, x, y, r * 2.1, c, .75); elipse(cr, x, y, r, r); vol(cr, c, max(6, r * .05), d=.18)
    if giro is not None:
        cr.save(); elipse(cr, x, y, r * .95, r * .95); cr.clip()
        for i in range(8):
            a = giro + i * TAU / 8
            if math.cos(a) > 0: elipse(cr, x + math.sin(a) * r * .92, y + r * (-.5 if i % 2 else .55), r * .17 * math.cos(a) + 2, r * .15); plano(cr, cla(c, .6), 0, .8)
        cr.restore()
    if cara_: cara(cr, x, y, r, expr, t, c, mira)
def nave_n(cr, x, y, e=1.0, g=0.0, t=0.0):
    """Nave nodriza naranja, redonda, con ventana."""
    with en(cr, x, y, e, g):
        poli(cr, [(-150, -24), (-230, -80), (-210, 0), (-230, 80), (-150, 24)]); vol(cr, ROJO, 8); k = 1 + .2 * math.sin(t * 30); suave(cr, [(-210, -30), (-210 - 110 * k, 0), (-210, 30), (-190, 0)]); vol(cr, AMARILLO, 5)
        elipse(cr, 0, 0, 180, 84); vol(cr, (255, 130, 40), 10); elipse(cr, 70, -14, 46, 40); vol(cr, (150, 236, 255), 7); [(elipse(cr, -90 + 50 * i, 6, 13, 13), vol(cr, BLANCO, 5)) for i in range(3)]
def aspa(cr, x, y, r, k=1.0):
    if k <= 0: return
    for c, w in ((INK, r * .5), (ROJO, r * .32)): [linea(cr, [(x - r * sg * k, y - r * k), (x + r * sg * k, y + r * k)], w, c) for sg in (-1, 1)]
def piramide(cr, x, y, w, c=(240, 186, 90)):
    h = w * .62; poli(cr, [(x - w / 2, y), (x, y - h), (x + w / 2, y)]); vol(cr, c, max(4, w * .03), d=.05); poli(cr, [(x, y - h), (x + w / 2, y), (x + w * .14, y)]); plano(cr, osc(c, .3), 0, .55)
    for i in range(1, 5): f = i / 5; linea(cr, [(x - w / 2 * f, y - h * (1 - f)), (x + w / 2 * f, y - h * (1 - f))], max(2, w * .012), osc(c, .45), .7)
def cartel(cr, s, x, y, tam=60, c=(255, 252, 240), tc=INK, g=0.0, k=1.0):
    if k <= 0: return
    cr.select_font_face("Archivo Black"); cr.set_font_size(tam); w = cr.text_extents(s)[2] + tam
    with en(cr, x, y, rebote(k), g): caja(cr, -w / 2, -tam * .85, w, tam * 1.7, 18); vol(cr, c, 8); texto(cr, s, 0, 0, tam, "simulacro", tc, borde=0, fondo=0)
def lupa(cr, x, y, r, fn=None, ang=.8, c=(150, 90, 220)):
    """Lupa: fn(cr) dibuja lo que se ve dentro, con el origen en el centro."""
    a = (x + math.cos(ang) * r, y + math.sin(ang) * r); b = (x + math.cos(ang) * r * 2.1, y + math.sin(ang) * r * 2.1); linea(cr, [a, b], r * .34); linea(cr, [a, b], r * .22, c)
    elipse(cr, x, y, r * 1.12, r * 1.12); vol(cr, c, 11); elipse(cr, x, y, r, r); vol(cr, (214, 244, 255), 7, som=0, brillo=False)
    cr.save(); elipse(cr, x, y, r * .97, r * .97); cr.clip(); cr.translate(x, y); fn(cr) if fn else None; cr.restore()
    cr.new_path(); cr.arc(x, y, r * .84, TAU * .55, TAU * .68); col(cr, BLANCO, .85); cr.set_line_width(r * .07); cr.stroke()
def marciano(cr, x, y, e=1.0, expr="picaro", t=0.0, mira=(0, 0), tel=False):
    c = (120, 226, 90)
    with en(cr, x, y, e):
        for sg in (-1, 1): linea(cr, [(sg * 30, -200), (sg * 60, -270 + 8 * math.sin(t * 5 + sg))], 9); elipse(cr, sg * 60, -276 + 8 * math.sin(t * 5 + sg), 17, 17); vol(cr, AMARILLO, 5); tubo(cr, [(sg * 26, -40), (sg * 34, -14), (sg * 36, 0)], 24, c, 6); tubo(cr, [(sg * 40, -84), (sg * 92, -80), (sg * (80 if tel and sg > 0 else 104), -130 if tel and sg > 0 else -40 + 12 * math.sin(t * 4))], 20, c, 6)
        suave(cr, [(-46, -30), (-54, -100), (0, -120), (54, -100), (46, -30), (0, -16)]); vol(cr, c, 8); elipse(cr, 0, -160, 88, 70); vol(cr, c, 9); ojos(cr, 0, -170, 27, expr, mira, t, c); boca(cr, 0, -120, 22, expr, t)
        if tel: caja(cr, 78, -180, 26, 84, 12); vol(cr, ROJO, 6); tiembla(cr, 100, -150, 40, -.6, .6, 2)
def postes(cr, y0, t=0.0, n=6, m=9, k=1.0):
    """El radiotelescopio de 1967: filas de postes de madera con cables, en perspectiva."""
    for j in range(n):
        f = (j / max(n - 1, 1)) ** 1.5; y = y0 + 20 + f * (H * .98 - y0); e = .34 + .75 * f; an = 210 * e
        for i in range(m + 6):
            if i / (m + 6) > k: break
            x = 960 + (i - (m + 5) / 2) * an
            for dy in (0, 34): linea(cr, [(x, y - 190 * e + dy * e), (x + an / 2, y - 178 * e + dy * e + 3 * math.sin(t * 2 + i)), (x + an, y - 190 * e + dy * e)], 5 * e, (90, 60, 110), curva=True)
            caja(cr, x - 8 * e, y - 205 * e, 16 * e, 205 * e, 4); vol(cr, (190, 116, 60), 6 * e)
def registrador(cr, x, y, e, t, pico=True):
    """El aparato que dibuja la señal sobre papel."""
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 260); caja(cr, -220, -300, 440, 300, 24); vol(cr, (255, 206, 90), 11); caja(cr, -180, -262, 360, 130, 10); vol(cr, (255, 252, 240), 7, som=.12)
        q = [(-176 + 8.8 * i, -196 - (62 * math.exp(-((((i * .045 - t) / P) % 1 - .5) / .05) ** 2) if pico else 0) + 5 * math.sin(i * 1.9 + t * 9)) for i in range(41)]; linea(cr, q, 5, ROJO)
        linea(cr, [(176, -270), (176, q[-1][1])], 8); [(elipse(cr, -140 + 70 * i, -70, 22, 22), vol(cr, (METAL, ROJO, METAL, VERDE, METAL)[i], 6)) for i in range(5)]
def papel(cr, p, w=120):
    """Tira de papel continuo que pasa por los puntos p."""
    linea(cr, p, w + 16, curva=True); linea(cr, p, w, (255, 252, 238), curva=True); linea(cr, p, 5, (236, 120, 130), curva=True)
def madrid(cr, y=None):
    capa_y = y or 800; noche_ciudad(cr, capa_y, (40, 60, 190), (150, 110, 230), (255, 180, 150), 12)

# =================== intro ===================
@e2
def camiseta(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du, 960, 600, 1.04, .22):
            capa(cr, espacio, blur=2); rayos(cr, 960, 620, (150, 220, 255), .14, 20, lt * .1); prenda(cr, 960, 640, 1.42, lt, .02 * math.sin(lt), 15, amp=1.2)
            y = lerp(330, 640, ease(u / du)); tiembla(cr, 960, y - 640, 60, -2.2, -.9, 3)
            astro(cr, 960, y, .62, "susto", (0, .8), lt, mi=(-230, -430 + 20 * math.sin(lt * 9)), md=(230, -430 - 20 * math.sin(lt * 9)), pi=(-120, -30), pd=(120, -50), sombra_=False)
        rot(cr, "AQUÍ", u, 1.2, 420, 190, 130); flecha(cr, 520, 290, 730, 560, -.3, 40, k=ramp(u, 1.4, 1.9))
    elif n == 1:
        with cam(cr, u, du, 960, 560):
            capa(cr, pueblo_blanco, 760, dx=-14 * u)
            G = (dict(pelo=(250, 250, 255), peinado="moño", gafas=True), dict(pelo=(40, 30, 40), peinado="rizos", piel=(150, 92, 60)), dict(pelo=(230, 130, 50), barba=True), dict(pelo=(250, 210, 90), peinado="largo"))
            for i, g in enumerate(G):
                x = -200 + i * 420 + 190 * u; persona(cr, x, 985, (.78, .72, .86, .76)[i], ("feliz", "chulo", "picaro", "feliz")[i], (.3, 0), lt, torso=torso_cam(lt), ropa=(44, 32, 72), **g, **paso(lt * 8 + i * 1.3, 70))
            k = sale(u, 2.6)
            if k > 0:                                                  # el disco
                with en(cr, 1560, 420, k, .1): caja(cr, -190, -190, 380, 380, 10); vol(cr, (40, 30, 66), 11); crestas(cr, 0, 0, 220, 230, 14, lt, g=4, fondo=(36, 26, 60)); 
                with en(cr, 1740, 420, k * .92, lt * 2): elipse(cr, 0, 0, 170, 170); vol(cr, (30, 22, 40), 9); [(elipse(cr, 0, 0, q, q), col(cr, (90, 80, 120)), cr.set_line_width(3), cr.stroke()) for q in (140, 118, 96)]; elipse(cr, 0, 0, 58, 58); vol(cr, ROJO, 6); caja(cr, 10, -8, 34, 12, 4); plano(cr, BLANCO); elipse(cr, 0, 0, 9, 9); plano(cr, INK)
        rot(cr, "1979", u, 3.2, 560, 150, 130)
    else:
        with cam(cr, u, du, 960, 480, 1.03, .1):
            capa(cr, espacio, (18, 8, 70), (70, 30, 150), (180, 70, 190), 9)
            p = pulso(lt); estrella(cr, 960, 330, 170 + 16 * p, lt, "picaro", ang=None); halo(cr, 960, 330, 700, AZN, .5 * p)
            crestas(cr, 960, 860, 2300, 640, 9, lt, BLANCO, 1.1 + .7 * p, 9, (40, 22, 90))
            astro(cr, 960 + 30 * math.sin(lt * 1.4), lerp(420, 1000, ease(u / du * 1.05)), .72, "panico", (0, .8), lt, mi=(-110, -600), md=(110, -600), gi="agarra", gd="agarra", ai=-1.6, ad=-1.6, sombra_=False)
            y = lerp(420, 1000, ease(u / du * 1.05)); x = 960 + 30 * math.sin(lt * 1.4)            # el paracaídas
            [linea(cr, [(x + sg * 80, y - 440), (x + sg * q, y - 640)], 6) for sg in (-1, 1) for q in (60, 210)]; cr.move_to(x - 270, y - 620); cr.curve_to(x - 250, y - 880, x + 250, y - 880, x + 270, y - 620); cr.curve_to(x + 150, y - 670, x - 150, y - 670, x - 270, y - 620); cr.close_path(); vol(cr, (255, 110, 50), 10)
        rot(cr, "ESTÁ MUERTA… Y LATE", u, 1.0, 640, 140, 84)
@e2
def promesa(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du, 960, 540):
            capa(cr, espacio, dx=-10 * u)
            estrella(cr, 380, 420, 150, lt, "enfado", (255, 90, 120)); estrella(cr, 900, 380, 130, lt, "panico", (150, 255, 170), giro=lt * 25); aspa(cr, 380, 420, 120, sale(u, .7)); aspa(cr, 900, 380, 110, sale(u, 1.3))
            k = ramp(u, 1.9, 2.6); capa_y = 990
            for i in range(9): w = 210; yy = capa_y - 470 - 118 * (i // 3) - 700 * (1 - ease((u - 2.0 - i * .09) / .35)); piramide(cr, 1290 + (i % 3) * 160, yy, w, ((240, 186, 90), (255, 206, 110), (226, 160, 80))[i % 3]) if k > 0 else None
            astro(cr, 1450, capa_y, .8, "panico" if u > 2.2 else "duda", (0, -.7) if u > 2.2 else (-.7, 0), lt, mi=(-120, -600), md=(120, -600), ai=-1.6, ad=-1.6, cad=(0, -215 + 50 * k), sombra_=False)
        rot(cr, "1.500 PIRÁMIDES", u, 2.5, 660, 850, 92)
    elif n == 1:
        with cam(cr, u, du, 960, 480, 1.02, .16):
            capa(cr, dormitorio, 800, False, (255, 150, 90), blur=5)
            tubo(cr, [(-140, 1010), (500, 900), (1330, 640)], 420, (255, 196, 150), 13)             # el dedo
            suave(cr, [(1040, 560), (1240, 430), (1500, 400), (1590, 520), (1500, 690), (1270, 760), (1090, 700)]); vol(cr, (255, 226, 214), 11, d=.06)
            for q, h in ((0, 74), (-70, 40), (66, 46)): poli(cr, [(1330 + q - h * .9, 440), (1330 + q, 440 - h), (1330 + q + h * .9, 440)]); vol(cr, (120, 220, 255), 6)
            linea(cr, [(1330, 366), (1330, 300)], 7); poli(cr, [(1330, 300), (1392 + 6 * math.sin(lt * 8), 318), (1330, 340)]); vol(cr, ROJO, 5)
            astro(cr, 1240, 446, .2, "feliz", (.6, -.5), lt, md=(150, -480), gd="señala", ad=-.9, sombra_=False)
        rot(cr, "UNA MONTAÑA", u, .6, 560, 170, 110); flecha(cr, 860, 230, 1210, 330, -.25, 40, k=ramp(u, 1.0, 1.5))
    else:
        with cam(cr, u, du, 960, 560):
            capa(cr, recibidor, 790)
            m = math.sin(lt * 2.4); dumi(cr, 900, 990, 1.0, "duda" if u < 3 else "susto", (.2 + .5 * m, .7), lt, mi=(-150, -330 + 30 * m), md=(180, -300 - 30 * m), gd="agarra", incl=.07 * m)
            lupa(cr, 1140, 640 - 30 * m, 100, lambda cr: (_diana_g(cr, lt)), .9)
            [texto(cr, "?", 420 + 130 * i + 960 * (i > 1), 330 + 40 * math.sin(lt * 3 + i), 130, "simulacro", (AMARILLO, ROSA, CIELO, AMARILLO)[i], giro=.15 * math.sin(lt * 2 + i)) for i in range(4)]
        rot(cr, "LO LLEVAS PUESTO", u, 2.2, 760, 140, 96)
def _diana_g(cr, t): cr.rectangle(-200, -200, 400, 400); plano(cr, (255, 104, 30)); [linea(cr, [(-120, -70 + 40 * i), (120, -70 + 40 * i)], 5, (200, 70, 20)) for i in range(5)]; halo(cr, 10, 0, 90, AMARILLO, .9); texto(cr, "?", 0, 0, 110, "simulacro", BLANCO)

# =================== 1 · Jocelyn ===================
@e2
def antena(cr, lt, n, u, du):
    capa_ = lambda: capa(cr, campo_antena, 560, dx=-10 * u)
    if n == 0:
        with cam(cr, u, du, 1000, 600):
            capa_(); postes(cr, 560, lt, 4, 9)
            joc(cr, 1080, 1000, 1.02, "feliz", (-.4, 0), lt, md=(170, -520 + 24 * math.sin(lt * 7)), ad=-1.2); dumi(cr, 560, 1000, .96, "feliz", (.7, 0), lt, mi=(-120, -240), md=(200, -330), incl=.05)
        rot(cr, "24 AÑOS", u, 2.6, 900, 140, 120)
    elif n == 1:
        with cam(cr, u, du, 960, 640):
            capa_(); postes(cr, 560, lt, 3, 9, ramp(u, 0, 5) * .9 + .1)
            g = abs(math.sin(u * 3.4)); golpe = g < .22
            caja(cr, 1130, 560 + (18 if golpe else 0), 44, 440, 8); vol(cr, (200, 124, 64), 10)
            joc(cr, 860, 1005, 1.05, "dientes" if golpe else "normal", (.7, -.1), lt, md=(200, lerp(-420, -640, g)), mi=(110, lerp(-400, -600, g)), gd="agarra", gi="agarra", incl=lerp(.16, -.12, g), ad=lerp(.1, -1.2, g), ai=lerp(.1, -1.2, g))
            with en(cr, 860 + 210 * 1.05, 1005 + lerp(-420, -640, g) * 1.05, 1.05, lerp(.1, -1.0, g)): linea(cr, [(-60, 0), (130, 0)], 28); linea(cr, [(-60, 0), (130, 0)], 14, MADERA); caja(cr, 100, -66, 90, 132, 14); vol(cr, METAL, 9)
            if golpe: polvo(cr, 1152, 1000, .4, 1.0); texto(cr, "¡PAM!", 1400, 520, 110, "simulacro", AMARILLO, giro=.1)
            dumi(cr, 420, 1000, .86, "susto" if golpe else "normal", (.7, -.3), lt, md=(190, -200), gd="agarra", incl=.03); linea(cr, [(420 + 160, 830), (650, 930)], 8, (90, 60, 110))
        rot(cr, "CAMBRIDGE · 1967", u, .3, 700, 140, 90)
    else:
        with cam(cr, u, du, 960, 600, 1.2, -.14):
            capa_(); postes(cr, 560, lt, 6, 12)
            for i in range(6):                                          # ropa tendida: es un tendedero
                x = 470 + i * 190; y = 690 + 8 * math.sin(lt * 2 + i)
                if i % 2: prenda(cr, x, y + 60, .24, lt, .06 * math.sin(lt * 2 + i), 6)
                else: caja(cr, x - 44, y - 10, 34, 110, 8); vol(cr, (ROSA, AMARILLO, CIELO)[i // 2], 6); caja(cr, x + 6, y - 10, 34, 110, 8); vol(cr, (ROSA, AMARILLO, CIELO)[i // 2], 6)
            b = (u * 1.1) % 2; bx = lerp(500, 1450, b if b < 1 else 2 - b); by = 880 - 240 * abs(math.sin(u * 1.1 * math.pi)); elipse(cr, bx, by, 32, 32); vol(cr, (214, 250, 60), 7)
            dumi(cr, 330, 1010, .8, "feliz", (.7, -.2), lt, md=(210, -330), gd="agarra", ad=-.4); joc(cr, 1580, 1010, .84, "chulo", (-.7, -.1), lt)
            with en(cr, 330 + 185, 1010 - 275, 1, -.5): linea(cr, [(0, 0), (70, 0)], 18); elipse(cr, 120, 0, 58, 46); col(cr, INK); cr.set_line_width(20); cr.stroke(); elipse(cr, 120, 0, 58, 46); col(cr, ROJO); cr.set_line_width(9); cr.stroke()
        rot(cr, "57 PISTAS DE TENIS", u, 1.6, 760, 140, 90)
@e2
def papel_(cr, lt, n, u, du):
    if n in (0, 2):
        with cam(cr, u, du, 960, 600, 1.03, .07 if n == 0 else .16):
            capa(cr, despacho67, 760)
            k = ramp(u, 0, 5) if n == 0 else 1
            registrador(cr, 1390, 800, 1.1, lt, False)
            for i in range(int(3 + 6 * k)): x = 1150 - 160 * (i % 5) + 30 * (i // 5); y = 1010 - 56 * (i // 5) - 6 * math.sin(lt * 3 + i); elipse(cr, x, y, 110, 40); vol(cr, (255, 252, 238), 7); linea(cr, [(x - 80, y), (x + 80, y)], 5, (236, 120, 130))
            papel(cr, [(1290, 610), (1130, 640 + 12 * math.sin(lt * 5)), (1040, 830), (900, 930), (760, 720 + 10 * math.sin(lt * 4)), (640, 690)], 88)
            if n == 0: joc(cr, 520, 1000, 1.05, "agotado" if u > 2.5 else "normal", (.8, .2), lt, md=(170, -330), mi=(90, -300), gd="agarra", gi="agarra"); dumi(cr, 1690, 1010, .8, "susto", (-.7, .3), lt, mi=(-190, -420), md=(150, -480))
            else:
                joc(cr, 520, 1000, 1.05, "duda" if u < 2 else "picaro", (.8, .2), lt, md=(190, -350 + 10 * math.sin(lt * 12)), gd="agarra", mi=(90, -300), gi="agarra"); linea(cr, [(720, 640), (770, 690)], 18); linea(cr, [(720, 640), (766, 686)], 9, AMARILLO)
                texto(cr, "?", 960, 420, 330 * sale(u, 2.2), "simulacro", ROJO, giro=.06 * math.sin(lt * 3)) if u > 2.3 else None
        if n == 0: rot(cr, "30 METROS AL DÍA", u, 1.2, 800, 140, 92)
    elif n == 1:
        with cam(cr, u, du, 1010, 560, 1.03, .1):
            capa(cr, despacho67, 760, blur=6)
            with en(cr, 960, 600, 1, -.05):
                caja(cr, -1200, -240, 2400, 480, 6); vol(cr, (255, 252, 238), 11, d=.02); [linea(cr, [(-1200, -180 + 60 * i), (1200, -180 + 60 * i)], 3, (240, 170, 170), .7) for i in range(7)]; [linea(cr, [(-1200 + 100 * i - (60 * u) % 100, -236), (-1200 + 100 * i - (60 * u) % 100, 236)], 3, (240, 170, 170), .5) for i in range(26)]
                q = [(-1200 + 12 * i, 40 + 16 * math.sin(i * .37 + 2) * math.sin(i * .11) - (46 * abs(math.sin(i * 2.1)) if 96 < i < 112 else 0)) for i in range(200)]; linea(cr, q, 7, (60, 40, 150))
            def dentro(cr): cr.rectangle(-300, -300, 600, 600); plano(cr, (255, 252, 238)); linea(cr, [(-230 + 14 * i, 40 - (150 * abs(math.sin(i * 1.7 + .6)) * math.exp(-((i - 16) / 7) ** 2)) + 6 * math.sin(i * 2)) for i in range(34)], 12, (60, 40, 150)); 
            lupa(cr, 1010 + 12 * math.sin(lt * 1.6), 590 + 8 * math.sin(lt * 2.3), 230, dentro, .75)
            joc(cr, 330, 1190, 1.15, "susto" if u > 1.2 else "duda", (.8, -.2), lt, mi=(-130, -260), md=(120, -300), sombra_=False)
        rot(cr, "0,6 CM", u, 2.6, 1010, 190, 120)
    else:
        with cam(cr, u, du, 960, 560, 1.02, .07):
            capa(cr, despacho67, 760, (110, 80, 200)); p = pulso(lt)
            caja(cr, 250, 210, 1240, 380, 20); vol(cr, (30, 24, 66), 12); cr.save(); caja(cr, 256, 216, 1228, 368, 16); cr.clip()
            f = lambda x: math.exp(-((((x - 870) / 420 - lt / P + .12 + .5) % 1 - .5) / .035) ** 2); q = [(256 + 8 * i, 480 - 210 * f(256 + 8 * i) + 5 * math.sin(i * 1.3 + lt * 8)) for i in range(155)]; linea(cr, q, 16, (255, 90, 130), .5); linea(cr, q, 8, (255, 236, 150)); cr.restore()
            joc(cr, 620, 1010, .82, "susto", (.4, -.7), lt, mi=(-170, -440 - 40 * p), md=(170, -440 - 40 * p)); dumi(cr, 1130, 1010 - 20 * p, .8, "feliz", (-.3, -.7), lt, mi=(-160, -330 - 130 * p), md=(160, -330 - 130 * p), gc=.12 * p)
            texto(cr, "¡PUM!", 1590, 720, 90 + 40 * p, "simulacro", AMARILLO, giro=.08) if p > .15 else None
        rot(cr, "CADA 1,33 S", u, 2.0, 870, 130, 100)
globals()["sc_papel"] = globals().pop("sc_papel_")
@e2
def marcianos(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du):
            capa(cr, espacio, (20, 40, 110), (40, 120, 170), (150, 230, 150), 17); planeta(cr, 1330, 850, 420, (150, 110, 230), bandas=((-.5, .2, (190, 150, 255)), (.0, .16, (110, 80, 200))))
            [marciano(cr, x, y + 10 * math.sin(lt * 3 + i), e, ("picaro", "feliz", "chulo")[i], lt, (-.6, .2), i == 1) for i, (x, y, e) in enumerate(((1090, 520, .95), (1340, 450, 1.3), (1610, 530, .95)))]
            astro(cr, 480, 1000, .95, "susto" if u > 1.5 else "duda", (.8, -.4), lt, md=(200, -430), sombra_=False)
        rot(cr, "¿HOMBRECILLOS VERDES?", u, 2.8, 640, 130, 76)
    elif n == 1:
        with cam(cr, u, du, 960, 560):
            capa(cr, campo_antena, 560); postes(cr, 560, lt, 4, 9)
            [marciano(cr, 860 + 270 * i, 690 + 12 * math.sin(lt * 4 + i), .9, "feliz", lt, (-.6, .3), i == 1) for i in range(3)]
            joc(cr, 450, 1005, 1.06, "enfado", (.8, -.2), lt, md=(220, -400 + 24 * math.sin(lt * 11)), gd="señala", ad=-.15, mi=(-96, -230), gi="puño", incl=.06)
            with en(cr, 300, 990, 1, 0): [(caja(cr, -80 + 5 * (i % 2), -40 - 34 * i, 170, 32, 5), vol(cr, (BLANCO, (255, 220, 140))[i % 2], 6)) for i in range(5)]; texto(cr, "TESIS", 6, -24, 28, "simulacro", INK, borde=0, fondo=0)
        rot(cr, "¿Y MI TESIS?", u, 2.4, 640, 140, 104)
    elif n == 2:
        with cam(cr, u, du, 960, 480):
            capa(cr, noche_ciudad, 820, (18, 20, 110), (70, 60, 190), (190, 110, 210), 21)
            for i, (x, y, t0, f) in enumerate(((480, 330, 0, 0), (1400, 280, 1.8, .5))):
                k = sale(u, t0); p = pulso(lt + f * (1 if i == 0 else 1.1)); halo(cr, x, y, 330 * k * (.5 + .5 * p), (AZN, (255, 220, 120))[i], .9)
                for r in range(3): q = ((lt + r * .45) / P) % 1; elipse(cr, x, y, 60 + 200 * q, 60 + 200 * q); col(cr, BLANCO, .6 * (1 - q) * min(k, 1)); cr.set_line_width(7); cr.stroke()
                estrella(cr, x, y, 62 * k, lt, "feliz", (AZN, (255, 220, 120))[i]) if k > 0 else None
            joc(cr, 960, 1040, .98, "susto" if u > 1.8 else "normal", (.7 if u > 1.8 else -.7, -.7), lt, mi=(-210, -470), gi="señala", ai=-2.4, md=(210, -470) if u > 1.8 else (140, -240), gd="señala" if u > 1.8 else "abierta", ad=-.7 if u > 1.8 else None)
            for i in range(26): x = (i * 173 + 40 * math.sin(lt + i)) % 1920; y = (i * 97 + 150 * lt) % 1080; elipse(cr, x, y, 7, 7); plano(cr, BLANCO, 0, .85)
        rot(cr, "OTRA MÁS", u, 2.2, 940, 140, 104)
    else:
        with cam(cr, u, du):
            capa(cr, espacio, (30, 16, 110), (100, 50, 200), (90, 190, 240), 27); k = ease((u - 3.0) / .9)
            for sg in (-1, 1):
                x = 960 + sg * 360; estrella(cr, x, 520, 180, lt, "chulo", (AZN, (255, 220, 120))[sg > 0], ang=lt * 1.2 * sg) if k > .05 else None
                with en(cr, x + sg * 420 * k, 700 + 700 * k * k, 1.6, sg * 1.2 * k): marciano(cr, 0, 0, 1, "panico" if k > 0 else "feliz", lt, (-sg * .6, 0), True)
            astro(cr, 960, 1040, .74, "duda" if k <= 0 else "susto", (0, -.6), lt, mi=(-200, -360), md=(200, -360), sombra_=False)
        rot(cr, "ERAN ESTRELLAS", u, 3.6, 900, 130, 96)

# =================== el faro ===================
@e2
def faro(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du, 960, 520, 1.03, .1, .006 * math.sin(lt * 30) * (2.4 < u < 3.4)):
            capa(cr, espacio, (50, 10, 80), (170, 40, 130), (255, 130, 90), 33); b = ease((u - 2.3) / 1.6); r = 330 + 14 * math.sin(lt * 6)
            if u < 2.4: rayos(cr, 960, 500, (255, 200, 120), .2, 18, lt * .1); halo(cr, 960, 500, 720, (255, 110, 60), .7); elipse(cr, 960, 500, r, r); vol(cr, (255, 100, 60), 14, d=.18); cara(cr, 960, 500, r, "panico" if u > 1.2 else "agotado", lt, (255, 100, 60))
            else:
                rayos(cr, 960, 500, (255, 236, 170), .4 * (1 - b * .7), 24, lt * .3)
                for i in range(26): a = i * 2.4; q = (240 + 900 * b) * (.6 + .4 * ((i * 37) % 10) / 10); elipse(cr, 960 + math.cos(a) * q, 500 + math.sin(a) * q * .7, 90 * (1 - b * .5), 80 * (1 - b * .5)); plano(cr, ((255, 120, 60), (255, 200, 90), (255, 90, 150))[i % 3], 0, .8 * (1 - b * .6))
                estrella(cr, 960, 500, 74, lt, "chulo", ang=lt * 2)
            astro(cr, 330 - 60 * b, 1010, .74, "panico" if u > 2.3 else "duda", (.8, -.4), lt, mi=(-200, -460), md=(200, -460), incl=-.15 * b, sombra_=False)
        rot(cr, "¡PUM!", u, 2.4, 1450, 220, 130, .08)
    elif n == 1:
        with cam(cr, u, du, 960, 480):
            capa(cr, madrid, 860); y = lerp(-300, 400, rebote(u / 1.1)); estrella(cr, 960, y, 330, lt, "feliz", mira=(0, .6))
            linea(cr, [(620, 790), (1300, 790)], 16); linea(cr, [(620, 790), (1300, 790)], 7, AMARILLO); [linea(cr, [(x, 760), (x, 820)], 12, AMARILLO) for x in (620, 1300)]
            cartel(cr, "MADRID", 960, 880, 60, (90, 60, 200), BLANCO, k=(u - 1.0) / .3); astro(cr, 330, 1010, .8, "susto", (.7, -.6), lt, mi=(-190, -440), md=(190, -460)); 
        rot(cr, "MÁS QUE EL SOL", u, 1.8, 1370, 180, 78, .03, 660)
    elif n == 2:
        with cam(cr, u, du, 960, 500):
            capa(cr, espacio, (16, 10, 80), (60, 30, 150), (150, 70, 200), 41); a = -lt * TAU / P / 2; p = max(0, math.cos(2 * (a - math.atan2(280, -520)))) ** 12
            estrella(cr, 1180, 420, 170, lt, "chulo", ang=a, giro=lt * TAU / P)
            suave(cr, [(-100, 1200), (100, 930), (500, 880), (900, 960), (1050, 1200)]); vol(cr, (150, 100, 210), 11, d=.04)
            halo(cr, 540, 560, 620, (240, 255, 255), .9 * p); astro(cr, 540, 960, .92, "panico" if p > .3 else "duda", (.6, -.4), lt, md=(90, -560) if p > .3 else (190, -340), mi=(-90, -560) if p > .3 else (-160, -280), incl=-.14 * p)
        rot(cr, "UN FARO", u, .8, 620, 140, 116)
    elif n == 3:
        with cam(cr, u, du, 960, 560, 1.03, .08):
            capa(cr, taller_pintor, 780); k = clamp(u / (du * .62)); K = ease((u - du * .72) / .7)
            if K < .5:
                with en(cr, 1080, 520, 1 - .1 * K): caja(cr, -400, -390, 800, 780, 14); vol(cr, MADERA, 11); caja(cr, -360, -350, 720, 700, 6); vol(cr, (38, 28, 64), 8, brillo=False); crestas(cr, 0, 10, 600, 560, 20, 0 if k < 1 else lt, g=6, fondo=(38, 28, 64), k=k)
            else: halo(cr, 1080, 520, 640, (255, 240, 170), .7); prenda(cr, 1080, 540, 1.24 * rebote((K - .5) * 2), lt, .03 * math.sin(lt * 2))
            persona(cr, 420, 1005, 1.0, "normal" if K < .5 else "feliz", (.8, -.2), lt, pelo=(110, 70, 40), gafas=True, ropa=(70, 120, 220), md=(230, -400 + 60 * math.sin(lt * 5)), gd="agarra", ad=-.4)
        rot(cr, "80 VUELTAS", u, 1.4, 1080, 90, 80)
    else:
        with cam(cr, u, du, 960, 520):
            capa(cr, espacio, dx=-14 * u); g = np.random.default_rng(6); k = ease((u - 3.2) / 1.6)
            for i in range(30): x, y = 120 + (i % 8) * 235 + g.uniform(-50, 50), 150 + (i // 8) * 215 + g.uniform(-40, 40); estrella(cr, x, y, 34 + 12 * g.random(), lt + i, "feliz", ((150, 226, 255), (255, 180, 210), (255, 226, 140), (170, 255, 200))[i % 4], ang=lt * (1 + i % 3) + i if i % 5 == 0 else None)
            estrella(cr, 1560, 420, 150, lt, "picaro", (255, 90, 120)); astro(cr, lerp(420, 1290, k), lerp(980, 780, k) - 200 * math.sin(k * math.pi), .82, "feliz", (.8, -.3), lt, mi=(-210, -330), md=(230, -420), incl=.35 * k, pi=(-120, -20), sombra_=False)
        rot(cr, "¡ESA MISMA!", u, 3.2, 760, 140, 104)

# =================== 2 · dos errores ===================
def campo_mag(cr, x, y, r, t, c=(255, 150, 200), a=.7):
    for i in range(5):
        k = 1 + i * .55 + .12 * math.sin(t * 3 + i)
        for sg in (-1, 1): cr.new_path(); elipse(cr, x + sg * r * k * .95, y, r * k * .95, r * k * .8); col(cr, c, a * (1 - i * .16)); cr.set_line_width(11 - i); cr.set_dash([34, 20], -t * 90 * sg); cr.stroke(); cr.set_dash([])
def iman(cr, x, y, e, g=0.0):
    with en(cr, x, y, e, g):
        for w, c in ((92, INK), (70, ROJO)): cr.new_path(); cr.set_line_cap(cairo.LINE_CAP_BUTT); cr.arc(0, 0, 90, math.pi, TAU); cr.line_to(90, 90); cr.move_to(-90, 0); cr.line_to(-90, 90); col(cr, c); cr.set_line_width(w); cr.stroke()
        for sg in (-1, 1): caja(cr, sg * 90 - 42, 70, 84, 56, 6); vol(cr, BLANCO, 9)
def atomo(cr, x, y, r, t, k=0.0, expr="feliz"):
    """k = 0 redondo, 1 estirado como un fideo."""
    a, b = r * lerp(1, .2, k), r * lerp(1, 2.0, k)
    halo(cr, x, y, b * 1.2, (150, 230, 255), .4); elipse(cr, x, y, a, b); vol(cr, (110, 200, 255), 8, d=.1)
    for i in range(3): q = t * 4 + i * TAU / 3; elipse(cr, x + math.cos(q) * a, y + math.sin(q) * b, 13, 13); vol(cr, AMARILLO, 5)
    rr = min(a * .8, r * .42) if k < .5 else r * .3; elipse(cr, x, y, rr, r * .4); vol(cr, (255, 110, 130), 6); ojos(cr, x, y - 6, r * .13, expr, (0, 0), t, (255, 110, 130)); boca(cr, x, y + r * .2, r * .11, expr, t)
MAG = (255, 90, 130)
@e2
def magnetar(cr, lt, n, u, du):
    f = lambda: capa(cr, espacio, (50, 8, 90), (150, 20, 120), (255, 90, 110), 51, dx=-8 * u)
    if n == 0:
        with cam(cr, u, du, 1200, 520, 1.03, .14): f(); campo_mag(cr, 1250, 520, 190, lt); estrella(cr, 1250, 520, 230, lt, "picaro", MAG, (-.6, .2)); astro(cr, 480, 980, .95, "feliz" if u < 1.3 else "susto", (.8, -.3), lt, md=(210, -430), sombra_=False)
        rot(cr, "ERROR 1", u, .4, 620, 150, 120)
    elif n == 1:
        with cam(cr, u, du):
            f(); estrella(cr, 560, 560, 210, lt, "normal", mira=(.7, 0)); iman(cr, 560, 260, .5, .1 * math.sin(lt * 3)); campo_mag(cr, 1290, 560, 180, lt); estrella(cr, 1290, 560, 210, lt, "chulo", MAG, (-.7, 0)); iman(cr, 1290, 250, 1.5 * sale(u, 1.4) + .01, .08 * math.sin(lt * 9))
            for i in range(9): a = lt * 1.1 + i * .7; r = 560 - (lt * 160 + i * 60) % 330; caja(cr, 1290 + r * math.cos(a) - 24, 560 + r * .7 * math.sin(a) - 7, 48, 14, 6); vol(cr, METAL, 4)   # cucharas y tornillos volando
            astro(cr, 930, 1040, .62, "susto", (.6, -.6), lt, mi=(-190, -430), sombra_=False)
        rot(cr, "× 1.000", u, 2.0, 910, 160, 120)
    elif n == 2:
        with cam(cr, u, du, 960, 560):
            capa(cr, dentro_cuerpo, (200, 60, 150), 9, blur=3); k = ease((u - 1.2) / 2.4)
            for i in range(6): atomo(cr, 300 + (i % 3) * 330 + 14 * math.sin(lt * 3 + i), 360 + (i // 3) * 400 + 12 * math.cos(lt * 2 + i), 120, lt + i, k, "feliz" if k < .15 else "panico")
            tubo(cr, [(1240, 620), (1340, 700 + 14 * math.sin(lt * 14)), (1430, 640)], 30, (255, 240, 220), 7)
            astro(cr, 1560, 1020 - 60 * k, .92, "panico" if k > .15 else "duda", (-.8, -.2), lt, mi=(-220, -420), sombra_=False)
        rot(cr, "ÁTOMOS FIDEO", u, 2.4, 720, 120, 92)
    elif n == 3:
        with cam(cr, u, du, 960, 540, 1.04, .06, .01 * math.sin(lt * 26)):
            f(); campo_mag(cr, 1640, 420, 150, lt); estrella(cr, 1640, 420, 180, lt, "feliz", MAG, (-.7, .2)); k = clamp((u - 1.0) / 3.4); g = np.random.default_rng(3)
            cr.save(); cr.translate(760, 1000); cr.scale(1 - .25 * k, 1 + .16 * k); cr.translate(-760, -1000); astro(cr, 760, 1000, 1.05, "panico", (.7, -.3), lt, mi=(-190, -520), md=(210, -500), sombra_=False); cr.restore()
            for i in range(int(70 * k)): a = g.uniform(-.8, .6); r = 90 + (lt * 260 + g.random() * 900) % 900; elipse(cr, 760 + r * math.cos(a), 640 + g.uniform(-260, 300) + r * math.sin(a) * .5, 11, 24); vol(cr, ((255, 104, 30), BLANCO, (255, 196, 20))[i % 3], 4)
            for i, s_ in enumerate(("SANGRE", "NERVIOS", "TÚ")):
                kk = sale(u, 2.2 + i * .75)
                if kk > 0: cartel(cr, s_, 330, 330 + 170 * i, 58, k=1, g=-.04); aspa(cr, 330, 330 + 170 * i, 60, sale(u, 2.6 + i * .75))
    else:
        with cam(cr, u, du):
            f(); campo_mag(cr, 1500, 460, 150, lt); estrella(cr, 1500, 460, 190, lt, "enfado", MAG, (-.8, .3)); k = ease(u / 1.6); nave_n(cr, lerp(1000, 420, k), 560 + 30 * math.sin(lt * 5), 1.3, .06 * math.sin(lt * 4), lt) if 0 else None
            with en(cr, lerp(1050, 420, k), 620 + 20 * math.sin(lt * 5), 1.5, -.05, -1): nave_n(cr, 0, 0, 1, 0, lt)
            [linea(cr, [(lerp(1300, 760, k) + 50 * i, 520 + 60 * i), (lerp(1500, 1060, k) + 50 * i, 520 + 60 * i)], 8, BLANCO, .6) for i in range(4)]
        rot(cr, "ESTA NO", u, .2, 760, 170, 130)

def lavadora_(cr, x, y, e, t, vel=14, expr="normal"):
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 280); caja(cr, -220, -520, 440, 520, 30); vol(cr, (240, 246, 255), 12); caja(cr, -190, -492, 380, 80, 14); vol(cr, (110, 200, 240), 7); elipse(cr, 130, -452, 26, 26); vol(cr, ROJO, 6); caja(cr, -160, -474, 130, 40, 8); plano(cr, (40, 30, 70), 5); texto(cr, "1.400", -95, -454, 30, "simulacro", (120, 255, 160), borde=0, fondo=0)
        elipse(cr, 0, -210, 168, 168); vol(cr, METAL, 11); elipse(cr, 0, -210, 128, 128); vol(cr, (60, 130, 220), 8, brillo=False); cr.save(); elipse(cr, 0, -210, 122, 122); cr.clip()
        for i in range(7): a = t * vel + i * TAU / 7; elipse(cr, 74 * math.cos(a), -210 + 74 * math.sin(a), 48, 34); vol(cr, (ROSA, AMARILLO, VERDE, NARANJA, BLANCO, MORADO, CIELO)[i], 5)
        cr.restore(); cr.new_path(); cr.arc(0, -210, 104, TAU * .54, TAU * .67); col(cr, BLANCO, .8); cr.set_line_width(12); cr.stroke()
VEL = (130, 255, 160)
def giros(cr, x, y, r, t, c=BLANCO):
    for i in range(5): a = t * 22 + i * TAU / 5; cr.new_path(); cr.save(); cr.translate(x, y); cr.scale(1, .34); cr.arc(0, 0, r * (1.2 + .1 * i), a, a + 1.1); cr.restore(); col(cr, c, .75); cr.set_line_width(12); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
@e2
def lavadora(cr, lt, n, u, du):
    f = lambda: capa(cr, espacio, (6, 40, 90), (20, 90, 150), (110, 220, 180), 61, dx=-10 * u)
    if n == 0:
        with cam(cr, u, du, 1150, 480, 1.03, .1):
            f(); [estrella(cr, 1180 + math.cos(i * 1.9) * (300 + 40 * i), 460 + math.sin(i * 1.9) * (200 + 26 * i), 16 + 4 * (i % 3), lt, c=((255, 220, 140), (255, 170, 150))[i % 2], cara_=False) for i in range(15)]
            giros(cr, 1180, 460, 200, lt); estrella(cr, 1180 + 5 * math.sin(lt * 60), 460, 200, lt, "panico", VEL, ang=lt * 17, giro=lt * 21); nave_n(cr, 420 + 60 * ease(u / 2), 640, 1.3, .05 * math.sin(lt * 4), lt); astro(cr, 440 + 60 * ease(u / 2), 590, .5, "susto", (.8, -.3), lt, sombra_=False)
        rot(cr, "ERROR 2", u, .4, 800, 130, 110)
    elif n == 1:
        with cam(cr, u, du, 960, 600, 1.03, .06, .006 * math.sin(lt * 40)):
            capa(cr, bano, 780); lavadora_(cr, 1160 + 6 * math.sin(lt * 46), 985 - 5 * abs(math.sin(lt * 31)), 1.12, lt); giros(cr, 1160, 210, 90, lt, AMARILLO); estrella(cr, 1160, 210, 92, lt, "feliz", VEL, giro=lt * 23)
            dumi(cr, 520, 1000, 1.02, "susto", (.8, -.3), lt, md=(220, -440), gd="señala", ad=-.5, mi=(-170, -330), incl=.03 * math.sin(lt * 30))
        rot(cr, "716 VUELTAS / S", u, .6, 560, 150, 88)
    elif n == 2:
        with cam(cr, u, du, 960, 640, 1.04, .05):
            f(); suave(cr, [(-400, 1500), (-300, 900), (300, 790), (960, 760), (1620, 790), (2220, 900), (2320, 1500)]); vol(cr, VEL, 12, d=.03)
            for i in range(22): yy = 800 + 13 * i; x = 1960 - (lt * 5200 + i * 733) % 2600; linea(cr, [(x, yy + 26), (x + 420, yy + 26)], 9, ((40, 170, 120), BLANCO)[i % 2], .65)
            j = 10 * math.sin(lt * 50); astro(cr, 960, 770 + j, .92, "panico", (-.7, .7), lt, pi=(-90, -60 - 30 * abs(math.sin(lt * 30))), pd=(90, -60 - 30 * abs(math.cos(lt * 30))), mi=(-230, -420), md=(230, -420), incl=-.08, sombra_=False)
        rot(cr, "1/5 DE LA LUZ", u, 1.8, 420, 190, 96)
    elif n == 3:
        with cam(cr, u, du):
            f(); giros(cr, 700, 720, 250, lt); estrella(cr, 700, 720, 260, lt, "chulo", VEL, giro=lt * 20)
            k = ease(u / 2.0) if u < 2.6 else 1; x, y = 700 + 760 * k, 480 - 230 * k; tr = [(700 + 760 * q * k, 480 - 230 * q * k) for q in (0, .5, .9)]; linea(cr, tr, 12, BLANCO, .5) if u < 3 else None; astro(cr, x, y + 200, .55, "panico", (.5, -.5), lt, mi=(-200, -480), md=(200, -480), incl=.4, sombra_=False)
            aspa(cr, 1440, 330, 170, sale(u, 2.7))
        rot(cr, "MENTIRA", u, 2.9, 760, 150, 130)
    elif n == 4:
        with cam(cr, u, du, 960, 640):
            f(); suave(cr, [(-400, 1500), (-300, 960), (300, 860), (960, 830), (1620, 860), (2220, 960), (2320, 1500)]); vol(cr, VEL, 12, d=.03)
            for i in range(10): x = 1960 - (lt * 4200 + i * 533) % 2600; linea(cr, [(x, 900 + 18 * i), (x + 320, 900 + 18 * i)], 8, (40, 170, 120), .6)
            cr.save(); cr.translate(960, 850); q = 1 - .5 * ease((u - 2.4) / 1.2); cr.scale(1 + .5 * (1 - q), q); astro(cr, 0, 0, .95, "panico" if u < 4 else "agotado", (0, 0), lt, mi=(-220, -300), md=(220, -300), sombra_=False); cr.restore()
            flecha(cr, 560, 300, 560, 300 + 420 * ramp(u, .2, .9), 0, 92, ROJO, k=ramp(u, .2, .9)); flecha(cr, 1400, 760, 1400, 590, 0, 42, CIELO, k=ramp(u, 1.8, 2.3)); cartel(cr, "GRAVEDAD: 5", 380, 230, 56, ROJO, BLANCO, k=(u - .4) / .3); cartel(cr, "GIRO: 1", 1420, 500, 56, CIELO, INK, k=(u - 2.0) / .3)
    else:
        with cam(cr, u, du):
            f(); giros(cr, 420, 420, 130, lt); estrella(cr, 420, 420, 140, lt, "panico", VEL, giro=lt * 20); aspa(cr, 420, 420, 120, sale(u, .5)); estrella(cr, 1290, 460, 220, lt, "feliz", ang=-lt * TAU / P / 2, giro=lt * TAU / P); halo(cr, 1290, 460, 520, AZN, .3 + .4 * pulso(lt)); prenda(cr, 1660, 830, .5, lt, .08 * math.sin(lt * 2), 11)
            astro(cr, 800, 1030, .84, "feliz", (.7, -.4), lt, md=(210, -460), gd="señala", ad=-.7, sombra_=False)
        rot(cr, "¡ESTA!", u, 2.0, 960, 140, 124)

# =================== 3 · la ves por detrás ===================
def lente(cr, x, y, r, t, n=60):
    """Estrellas del fondo dobladas en arcos alrededor de la bola."""
    g = np.random.default_rng(23)
    for i in range(n): q = r * g.uniform(1.15, 3.0); a = g.random() * TAU + t * .05; w = g.uniform(.05, .3) * r * 1.6 / q; cr.new_path(); cr.arc(x, y, q, a, a + w); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, ((255, 250, 226), (190, 240, 255), (255, 200, 240))[i % 3], .85); cr.set_line_width(g.uniform(3, 8)); cr.stroke()
@e2
def detras(cr, lt, n, u, du):
    f = lambda: capa(cr, espacio, (20, 14, 100), (90, 40, 180), (120, 160, 255), 71, blur=2, dx=-6 * u)
    X, Y, R = 1080, 500, 290
    if n == 0:
        with cam(cr, u, du, X, Y, 1.0, .16): f(); lente(cr, X, Y, R, lt); estrella(cr, X, Y, R, lt, "feliz", ang=-lt * TAU / P / 2, giro=lt * TAU / P, mira=(-.6, .2)); astro(cr, 330, 1000, .86, "feliz", (.8, -.3), lt, mi=(-170, -480), md=(190, -480), sombra_=False)
        rot(cr, "CP 1919", u, .5, 520, 150, 120)
    elif n == 1:
        with cam(cr, u, du, X, Y):
            f(); lente(cr, X, Y, R, lt); k = clamp(u / 3.4); a = lerp(-2.6, 0, ease(k)); nx = X + 620 * math.sin(a); atras_ = True
            if k < 1 and abs(nx - X) > R + 60: nave_n(cr, nx, Y - 60, .62, 0, lt)
            estrella(cr, X, Y, R, lt, "picaro", mira=(-.5, -.3))
            z = ramp(u, 2.7, 3.4)                                        # la nave, deformada en arco por encima del borde
            if z > 0:
                for i in range(15): b = -TAU / 4 + (i - 7) * .055 * z; elipse(cr, X + math.cos(b) * (R + 54), Y + math.sin(b) * (R + 54), 34, 30); plano(cr, INK)
                for i in range(15): b = -TAU / 4 + (i - 7) * .055 * z; elipse(cr, X + math.cos(b) * (R + 54), Y + math.sin(b) * (R + 54), 26, 22); plano(cr, (255, 130, 40) if i not in (9, 10) else (150, 236, 255))
                [((elipse(cr, X + math.cos(b) * (R + 56), Y + math.sin(b) * (R + 56), 7, 7)), plano(cr, BLANCO)) for b in (-TAU / 4 - .24, -TAU / 4 - .12, -TAU / 4)]
            astro(cr, 330, 1000, .9, "duda" if z < .5 else "susto", (.8, -.4), lt, md=(210, -470), gd="señala", ad=-.7, sombra_=False)
        rot(cr, "¿SIGUE AHÍ?", u, 3.6, 440, 150, 96); flecha(cr, 690, 190, 900, 190, -.25, 34, k=ramp(u, 4.0, 4.4))
    elif n == 2:
        with cam(cr, u, du):
            f(); estrella(cr, 960, 520, 230, lt, "chulo", mira=(-.6, 0)); nave_n(cr, 1580, 520, .8, 0, lt); ojos(cr, 230, 520, 70, "susto", (.8, 0), lt, (255, 196, 20))
            for sg in (-1, 1):
                p = [(1440, 520 + sg * 30), (1230, 520 + sg * 330), (960, 520 + sg * 375), (690, 520 + sg * 330), (330, 520 + sg * 30)]; linea(cr, p, 26, INK, curva=True); linea(cr, p, 13, AMARILLO, curva=True)
                for i in range(5):
                    f_ = (lt * .45 + i / 5) % 1; j = min(int(f_ * 4), 3); w = f_ * 4 - j; q = [lerp(p[j][z], p[j + 1][z], w) for z in (0, 1)]; elipse(cr, q[0], lerp(q[1], 520 + sg * 350 * math.sin(math.pi * clamp(f_ * 1.0)), .5), 14, 14); vol(cr, BLANCO, 5)
        rot(cr, "LA LUZ SE DOBLA", u, .8, 760, 100, 86)
    elif n == 3:
        with cam(cr, u, du, 960, 560):
            f(); r = 215
            for x, fr, s_, c in ((520, .5, "50 %", (255, 150, 90)), (1330, .76, "76 %", AZN)):     # vista cenital: qué parte de la bola llega a tus ojos
                elipse(cr, x, 500, r, r); vol(cr, (70, 60, 130), 11); k = ease((u - (.4 if fr == .5 else 2.0)) / 1.0); h = math.acos(1 - 2 * fr) * k
                if k > 0: cr.move_to(x, 500); cr.arc(x, 500, r - 7, TAU / 4 - h, TAU / 4 + h); cr.close_path(); vol(cr, c, 6, d=.05, brillo=False)
                ojos(cr, x, 800 + 6 * math.sin(lt * 3), 34, "feliz" if fr > .5 and k > .9 else "normal", (0, -.7), lt, (255, 196, 20)); texto(cr, s_, x, 500, 96, "simulacro", BLANCO) if k > .5 else None
            cartel(cr, "PELOTA", 520, 215, 50, k=u / .3); cartel(cr, "ESTRELLA", 1330, 215, 50, k=(u - 1.8) / .3); astro(cr, 930, 1030, .74, "susto", (.6, -.5), lt, mi=(-180, -330), md=(180, -360), sombra_=False)
    else:
        with cam(cr, u, du, 1080, 500):
            capa(cr, orbita, 830); X = 1130; estrella(cr, X, 420, 250, lt, c=(170, 140, 255), cara_=False); cr.save(); elipse(cr, X, 420, 244, 244); cr.clip(); m = 60 * math.sin(lt * .8)
            elipse(cr, X - 60 + m, 560, 44, 30); vol(cr, (255, 230, 90), 6); cr.new_path(); cr.arc(X + 80 + m, 500, 110, .3, 1.9); col(cr, INK); cr.set_line_width(48); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke(); cr.arc(X + 80 + m, 500, 110, .3, 1.9); col(cr, (255, 230, 90)); cr.set_line_width(34); cr.stroke()
            for i in range(-3, 4): elipse(cr, X, 420, abs(i) * 82, 244); col(cr, BLANCO, .35); cr.set_line_width(4); cr.stroke(); linea(cr, [(X - 250, 420 + i * 70), (X + 250, 420 + i * 70)], 4, BLANCO, .35)
            cr.restore(); caja(cr, 420, 420, 200, 150, 14); vol(cr, (240, 240, 250), 9); [(elipse(cr, 460 + 40 * (i % 4), 455 + 40 * (i // 4), 14, 14), vol(cr, (255, 200, 60), 4)) for i in range(12)]; texto(cr, "NICER", 520, 620, 46, "simulacro", BLANCO)
            poli(cr, [(620, 460), (900, 300), (900, 560), (620, 530)]); plano(cr, AZN, 0, .3); astro(cr, 300, 1030, .7, "feliz", (.7, -.5), lt, md=(170, -480), sombra_=False)
        rot(cr, "PRIMER MAPA · 2019", u, 1.2, 760, 130, 80)

# =================== la marea ===================
def estirado(cr, x, y, e, k, expr, t, **kw):
    """dumi estirado hacia abajo: k = cuánto."""
    cr.save(); cr.translate(x, y); cr.scale(1 - .28 * k, 1 + .55 * k); astro(cr, 0, 0, e, expr, (0, .7), t, **{**dict(mi=(-150, -480), md=(150, -480), sombra_=False), **kw}); cr.restore()
@e2
def marea(cr, lt, n, u, du):
    f = lambda c0=(20, 14, 100): capa(cr, espacio, c0, (110, 30, 160), (90, 200, 255), 77, blur=1)
    if n in (0, 1, 2):
        T = (("¡TIRONES!", 1.6, 110), ("× 8", 3.4, 150), ("× 64", 1.2, 170))[n]; k = (.0, .45, 1.0)[n] + (.12, .35, .25)[n] * ease(u / du)
        with cam(cr, u, du, 960, 700, 1.03, .1, .008 * math.sin(lt * 30) * (n > 0)):
            f(); R = (620, 760, 980)[n]; estrella(cr, 960, 1060 + R * .72, R, lt, cara_=False, giro=lt * 2); halo(cr, 960, 1100, 900, AZN, .5)
            if n == 0: astro(cr, 960, 800, .84, "feliz" if u < 1.6 else "susto", (0, .5), lt, mi=(-200, -340), md=(200, -340), sombra_=False)
            else: estirado(cr, 960, 910, .68, k, "panico", lt)
            for i in range(6): h = 90 + 150 * k; x = 960 + (i - 2.5) * 80 + (170 if i > 2 else -170); y = 700 + (lt * 340 + i * 70) % 160; flecha(cr, x, y - h, x, y, 0, 24 + 14 * k, ROJO)
            [flecha(cr, 960 + sg * 200, 330, 960 + sg * 200, 400, 0, 16, CIELO) for sg in (-1, 1)] if n else None
        rot(cr, T[0], u, T[1], 480, 220, T[2]); cartel(cr, ("", "2.000 KM", "1.000 KM")[n], 1450, 230, 64, k=(u - .3) / .3) if n else None
    elif n == 3:
        with cam(cr, u, du, 960, 540):
            f((60, 8, 70)); k = clamp((u - .8) / 1.0); y = lambda i: 330 + 110 * i + 60 * i * k; [linea(cr, [(860, 250 + i * 160), (780, 300 + i * 160)], 7, BLANCO, .5) for i in range(5)]
            _diana_p(cr, 960, 300 - 40 * k, lt, k)
            caja(cr, 890, 440 + 20 * k, 140, 190, 50); vol(cr, (238, 242, 252), 10); [(caja(cr, 960 + sg * (60 + 130 * k) - 24, 460 + 60 * k, 48, 170, 24), vol(cr, (238, 242, 252), 8)) for sg in (-1, 1)]; [(caja(cr, 960 + sg * 44 - 26, 660 + 130 * k, 52, 170, 24), vol(cr, (216, 224, 242), 8), zapato(cr, 960 + sg * 44, 880 + 190 * k, 0, NARANJA, sg)) for sg in (-1, 1)]
            if k > 0: [(_muelle(cr, 960, 420, 960, 440 + 20 * k), _muelle(cr, 930, 630 + 20 * k, 920, 660 + 130 * k), _muelle(cr, 990, 630 + 20 * k, 1004, 660 + 130 * k)) for _ in (0,)]
        rot(cr, "FIN DEL VIAJE", u, 2.0, 430, 190, 92)
    else:
        with cam(cr, u, du, 960, 640):
            capa(cr, suelo_neutrones, S); k = clamp((u - 2.4) / 1.6)
            if u < 2.6:
                for i in range(6): a = lt * 4 + i * TAU / 6; r = 330 * (1 - ease(u / 2.4)); with_ = (960 + math.cos(a) * r, 480 + math.sin(a) * r * .7); [_diana_p(cr, *with_, lt, 0, .6), None][1] if i == 0 else (caja(cr, with_[0] - 30, with_[1] - 60, 60, 120, 26), vol(cr, (238, 242, 252), 8))
                halo(cr, 960, 480, 400, AMARILLO, .8 * ease(u / 2.4))
            else: y = lerp(420, 985, k * k); astro(cr, 960, y, .95, "susto" if k < 1 else "feliz", (0, .5), lt, mi=(-200, -460), md=(200, -460), sombra_=k > .8); polvo(cr, 960, 985, (u - 4.0) / .6, 1.6, (190, 240, 255))
        rot(cr, "¡CONTACTO!", u, 4.1, 760, 150, 120)
def _muelle(cr, x0, y0, x1, y1, n=9): linea(cr, [(lerp(x0, x1, i / n) + (18 if i % 2 else -18) * (0 < i < n), lerp(y0, y1, i / n)) for i in range(n + 1)], 8, (90, 90, 120))
def _diana_p(cr, x, y, t, k=0.0, e=1.0):
    with en(cr, x, y, e): elipse(cr, 0, 0, 118, 112); vol(cr, (255, 196, 20), 10); ojos(cr, 0, -16, 36, "panico" if k > 0 else "agotado", (0, .3), t, (255, 196, 20)); boca(cr, 0, 56, 36, "panico" if k > 0 else "agotado", t)

# =================== 4 · peso y montaña ===================
def movil(cr, x, y, e=1.0, g=0.0, t=0.0, texto_=None, roto=False):
    with en(cr, x, y, e, g):
        caja(cr, -60, -110, 120, 220, 22); vol(cr, (60, 50, 100), 9); caja(cr, -48, -94, 96, 188, 12); vol(cr, (120, 220, 255), 5, som=.1, brillo=False)
        ojos(cr, 0, -20, 20, "panico" if roto else "susto", (0, .4), t, (120, 220, 255)); boca(cr, 0, 34, 18, "panico", t); grietas(cr, 0, 0, 90, 8, 5) if roto else None
@e2
def peso(cr, lt, n, u, du):
    f = lambda: capa(cr, suelo_neutrones, S, dx=-5 * u)
    if n == 0:
        with cam(cr, u, du, 960, 800, 1.05, .2): f(); k = ease(u / 1.6); astro(cr, 960, 895, 1.05, "susto", (0, .6), lt, cad=(0, -215 + 70 * k), mi=(-170, -215 + 120 * k), md=(170, -215 + 120 * k), sombra_=True); grietas(cr, 960, 900, 330, 11, 6, k)
        rot(cr, "UF", u, .8, 560, 200, 150)
    elif n == 1:
        with cam(cr, u, du, 960, 560, 1.0, .05, .008 * math.sin(lt * 40) * (3 < u < 6.5)):
            f(); q = clamp((u - 2.6) / 4.0); m = 0
            for j, fila in enumerate((9, 8, 7, 6, 5, 4)):
                for i in range(fila): m += 1; t0 = 2.4 + m * .075; k = clamp((u - t0) / .35); y = lerp(-300, 812 - 96 * j, k * k); piramide(cr, 960 + (i - (fila - 1) / 2) * 172, y, 210, ((240, 186, 90), (255, 206, 110), (226, 160, 80))[m % 3]) if k > 0 else None
            e = 1 - .45 * q; cr.save(); cr.translate(960, 1000); cr.scale(1 + .5 * q, e); astro(cr, 0, 0, .32 if u > 2.4 else lerp(1, .32, ease((u - 1.4) / 1.0)), "panico" if u > 2.4 else "normal", (0, -.6), lt, mi=(-150, -600), md=(150, -600), ai=-1.6, ad=-1.6, sombra_=False); cr.restore()
        cartel(cr, "70 KG", 400, 420, 84, k=min((u - .3) / .3, 1)) if u < 2.4 else None; rot(cr, "× 1.500", u, 5.6, 960, 150, 140)
    elif n == 2:
        with cam(cr, u, du, 960, 900, 1.05, .3):
            f(); k = ease(u / .8); r = 200 + 420 * k; elipse(cr, 960, 960, r, 34 + 22 * (1 - k)); vol(cr, (255, 104, 30), 10, d=.1); elipse(cr, 960, 952, r * .5, 24); vol(cr, (238, 242, 252), 7); elipse(cr, 960, 946, r * .24, 20); vol(cr, (255, 196, 20), 6); ojos(cr, 960, 912, 26, "agotado", (.4 * math.sin(lt * 2), 0), lt, (255, 196, 20))
            for i in range(24): a = i * 2.4; q = (lt * .4 + i * .13) % 1; elipse(cr, 960 + math.cos(a) * r * (1 + .3 * q), 960 + math.sin(a) * 50, 10, 6); plano(cr, (255, 200, 90), 3, 1 - q)
        rot(cr, "PLANO", u, .9, 800, 260, 130)
    else:
        with cam(cr, u, du, 1000, 700):
            f(); T0 = 1.2; k = clamp((u - T0) / .1); y = lerp(560, 940, k); astro(cr, 560, 985, 1.0, "susto" if u < T0 else "panico", (.8, .1 + .6 * k), lt, md=(210, -430), mi=(-160, -300))
            if k < 1: movil(cr, 860 + 60, y - 60, .8, .1, lt)
            else:
                b = clamp((u - T0 - .1) / .9); [((elipse(cr, 1000, 950, 300 * q * b + 60, 60 * q * b + 12)), col(cr, BLANCO, .8 * (1 - b)), cr.set_line_width(16), cr.stroke()) for q in (1, 1.8, 2.6)]; halo(cr, 1000, 940, 500, (255, 240, 170), .9 * (1 - b)); caja(cr, 900, 938, 200, 18, 8); vol(cr, (60, 50, 100), 6); [linea(cr, [(940 + 40 * i, 930), (930 + 46 * i, 880 - 20 * (i % 2))], 6, (120, 220, 255)) for i in range(4)]
                with en(cr, 1330, 700, sale(u, 3.6) + .001, .1): caja(cr, -74, -126, 148, 252, 30); vol(cr, (255, 90, 150), 10); caja(cr, -46, -94, 92, 188, 14); plano(cr, (150, 30, 90), 6); ojos(cr, 0, -20, 22, "feliz", t=lt, piel=(150, 30, 90)); boca(cr, 0, 40, 20, "sonrisa", lt)
        rot(cr, "1.600 KM/S", u, 1.6, 760, 150, 116)
@e2
def montana(cr, lt, n, u, du):
    f = lambda: capa(cr, suelo_neutrones, S, dx=-7 * u)
    if n == 0:
        with cam(cr, u, du, 960, 600):
            f(); dumi_r = 1; cr.save(); cr.translate(0, 1960); cr.scale(1, -1); cr.push_group(); astro(cr, 960, 985, .95, "feliz", (0, 0), lt, md=(200, -430), sombra_=False); cr.pop_group_to_source(); cr.paint_with_alpha(.35); cr.restore(); astro(cr, 960, 985, .95, "feliz" if u < 3.8 else "duda", (.4 * math.sin(lt), .3), lt, md=(200, -430), mi=(-160, -300))
            for i in range(5): x, y = 400 + 270 * i, 860 + 36 * (i % 2); r = 26 * abs(math.sin(lt * 2.4 + i)); poli(cr, [(x, y - r), (x + r * .24, y - r * .24), (x + r, y), (x + r * .24, y + r * .24), (x, y + r), (x - r * .24, y + r * .24), (x - r, y), (x - r * .24, y - r * .24)]); plano(cr, BLANCO)
        rot(cr, "¿LISO?", u, 1.2, 640, 160, 130)
    elif n == 1:
        with cam(cr, u, du, 960, 600):                                   # corte: la corteza con sus núcleos en red
            f(); k = ramp(u, 0, .8); caja(cr, 200, 1080 - 560 * k, 1520, 900, 20); vol(cr, (60, 150, 224), 13, d=.03); y0 = 1080 - 560 * k
            for j in range(5):
                for i in range(12): x = 290 + i * 122 + (61 if j % 2 else 0); y = y0 + 90 + j * 100 + 5 * math.sin(lt * 6 + i + j); linea(cr, [(x, y), (x + 122, y)], 9, (30, 90, 180)) if i < 11 else None; linea(cr, [(x, y), (x + (61 if j % 2 == 0 else -61), y + 100)], 9, (30, 90, 180)) if j < 4 else None; elipse(cr, x, y, 34, 34); vol(cr, (255, 200, 70) if (i + j) % 3 else (255, 120, 110), 7)
            pt = [(700, y0 + 4), (790, y0 - 74), (860, y0 - 40), (960, y0 - 130), (1060, y0 - 30), (1130, y0 - 66), (1220, y0 + 4)]; z = ease((u - 3.4) / .8); poli(cr, [(x, y0 + 4 + (y - y0 - 4) * z) for x, y in pt]); vol(cr, (130, 230, 255), 9) if z > .02 else cr.new_path()
            astro(cr, 440, y0 + 8, .62, "susto" if z > .1 else "normal", (.8, .2), lt, md=(200, -330), gd="señala", ad=.2)
        rot(cr, "¡MONTAÑAS!", u, 3.7, 1160, 200, 100)
    elif n == 2:
        with cam(cr, u, du):
            capa(cr, laboratorio, 780, (120, 90, 220)); caja(cr, 720, 200, 900, 520, 14); vol(cr, MADERA, 11); caja(cr, 750, 230, 840, 460, 6); vol(cr, (30, 90, 80), 7, brillo=False)
            k = ramp(u, .6, 4.5); q = [(800 + 11 * i, 610 - 170 * math.exp(-((i - 32) / 7) ** 2) * (1 + .12 * math.sin(i * 1.9))) for i in range(int(66 * k) + 2)]; linea(cr, q, 9, BLANCO); linea(cr, [(800, 640), (1530, 640)], 5, (255, 230, 140)); texto(cr, "h = ?", 1380, 330, 90, "simulacro", BLANCO, fondo=0, borde=0)
            persona(cr, 540, 1000, 1.0, "normal" if u < 3.5 else "susto", (.7, -.2), lt, pelo=(150, 96, 50), ropa=(255, 150, 50), md=(230, -400 + 40 * math.sin(lt * 6)), gd="agarra", ad=-.4); dumi(cr, 1660, 1010, .82, "duda", (-.7, -.4), lt, mi=(-150, -360), md=(70, -520), ad=-2.2)
        rot(cr, "2021", u, .4, 440, 180, 110)
    elif n == 3:
        with cam(cr, u, du, 960, 940, 1.1, .5):
            f(); poli(cr, [(930, 985), (948, 966), (958, 974), (968, 958), (990, 985)]); vol(cr, (130, 230, 255), 4); astro(cr, 700, 985, .62, "susto", (.7, .7), lt, mi=(-140, -250), md=(200, -200), gd="señala", ad=.6, cad=(0, -150), incl=.12)
        rot(cr, "< 1 MM", u, .1, 960, 280, 190); flecha(cr, 1220, 560, 1040, 900, .3, 44, k=ramp(u, .4, .9))
    else:
        with cam(cr, u, du, 960, 600):
            f(); suave(cr, [(700, 985), (640, 760), (760, 560), (980, 500), (1200, 580), (1290, 780), (1220, 985)]); vol(cr, (255, 206, 120), 14, d=.12); [(elipse(cr, x, y, r, r * .8), plano(cr, (240, 176, 90), 0, .8)) for x, y, r in ((840, 700, 40), (1080, 640, 30), (1010, 860, 50), (1160, 820, 26))]; cara(cr, 970, 740, 200, "chulo", lt, (255, 206, 120))
            linea(cr, [(980, 510), (980, 350)], 14); linea(cr, [(980, 510), (980, 350)], 6, BLANCO); poli(cr, [(984, 350), (1150 + 8 * math.sin(lt * 8), 390), (984, 440)]); vol(cr, ROJO, 8); [nube(cr, x + 30 * math.sin(lt + x), 640, .7) for x in (600, 1360)]
            astro(cr, 380, 1000, .62, "susto", (.7, -.7), lt, mi=(-170, -440), md=(190, -460))
        rot(cr, "EL TECHO DEL MUNDO", u, 1.0, 860, 140, 84)
def pico(cr, x, y, h, c=(130, 230, 255)): poli(cr, [(x - h * .9, y), (x - h * .45, y - h * .62), (x - h * .25, y - h * .5), (x, y - h), (x + h * .28, y - h * .55), (x + h * .5, y - h * .66), (x + h, y)]); vol(cr, c, max(6, h * .022), d=.06)
@e2
def escalar(cr, lt, n, u, du):
    if n in (0, 1) and (n == 0 or u < 3.6):
        with cam(cr, u, du, 960, 560, 1.03, .07):
            capa(cr, suelo_neutrones, S, dx=-5 * u); pico(cr, 1240, 990, 640); linea(cr, [(1240, 352), (1240, 260)], 10); poli(cr, [(1242, 262), (1350 + 7 * math.sin(lt * 8), 290), (1242, 320)]); vol(cr, ROJO, 7); caja(cr, 1560, 350, 40, 640, 6); vol(cr, AMARILLO, 8); [linea(cr, [(1560, 390 + 60 * i), (1584, 390 + 60 * i)], 6) for i in range(10)]; texto(cr, "1 MM", 1735, 560, 64, "simulacro", BLANCO)
            if n == 0: dumi_x = 620; astro(cr, 620, 990, .92, "feliz" if u < 1.4 else "chulo", (.7, -.4), lt, md=(190, -480), gd="agarra", ad=-1.2); piolet(cr, 620 + 175, 990 - 445, 1.0, -.2)
            else: k = .12 * ease(u / 3) + .012 * math.sin(lt * 20); x, y = 830 + 300 * k, 900 - 330 * k; astro(cr, x, y, .8, "agotado", (.6, -.6), lt, mi=(110, -470), md=(190, -560), gi="agarra", gd="agarra", ai=-.6, ad=-.6, pd=(120, -110), incl=.3, sombra_=False); gotas(cr, x + 60, y - 560, lt, 4, 1.5); piolet(cr, x + 170, y - 480, 1.0, .2)
        rot(cr, "¿FÁCIL?", u, .8, 560, 170, 120) if n == 0 else rot(cr, "PESA 1.500 PIRÁMIDES", u, .4, 700, 140, 76)
    elif n == 1:
        with cam(cr, u - 3.6, du - 3.6, 960, 620):
            capa(cr, ciudad_nieve, 860); m = 0
            for j, fila in enumerate((7, 8, 9)):
                for i in range(fila): m += 1; k = sale(u, 3.6 + m * .09); h = 200 + 60 * j; pico(cr, 960 + (i - (fila - 1) / 2) * 250, 760 + 130 * j, h * min(k, 1.1), ((160, 170, 235), (130, 150, 225), (110, 190, 245))[j]) if k > .05 else None
            dumi(cr, 960, 1030, .72, "agotado", (0, -.4), lt, mi=(-190, -300), md=(190, -300), incl=.05 * math.sin(lt * 2)); gotas(cr, 960, 520, lt, 4, 1.4)
        rot(cr, "≈ 15.000 EVERESTS", u, 5.2, 900, 170, 104)
    elif n == 2:
        with cam(cr, u, du, 960, 600):
            capa(cr, suelo_neutrones, S, dx=-5 * u)
            for i in range(6):                                          # todo lo alto se viene abajo
                k = clamp((u - .5 - i * .5) / .22); h = 330 * (1 - .96 * k); x = 260 + 280 * i
                if i % 3 == 0: caja(cr, x - 60, 960 - h, 120, h, 6); vol(cr, (ROSA, CIELO)[i // 3], 9, d=.04); [(caja(cr, x - 38 + 46 * a, 960 - h + h * .12 + h * .2 * b, 28, h * .12, 3), plano(cr, (255, 236, 150))) for a in range(2) for b in range(4)] if k < .5 else None
                elif i % 3 == 1: linea(cr, [(x, 960), (x, 960 - h * .6)], 30, (150, 90, 60)); elipse(cr, x, 960 - h * .75, 100, h * .3 + 5); vol(cr, VERDE, 9)
                else: pico(cr, x, 960, max(h, 14), (255, 170, 90))
                polvo(cr, x, 970, (u - .5 - i * .5 - .15) / .5, .9, (200, 240, 255))
            astro(cr, 960, 1010, .72, "susto", (.5 * math.sin(lt * 2), -.4), lt, sombra_=False)
        rot(cr, "PROHIBIDO SUBIR", u, 3.4, 800, 150, 96)
    else:
        with cam(cr, u, du, 960, 560):
            capa(cr, suelo_neutrones, S); cr.save(); cr.rectangle(960, -100, 1200, 1400); cr.clip(); capa(cr, cancha, 780); cr.restore(); linea(cr, [(960, -20), (960, 1100)], 30); linea(cr, [(960, -20), (960, 1100)], 14, AMARILLO); k = clamp((u - .8) / max(du - 2, 1))
            for x, m, c in ((480, 90, AZN), (1440, 111, (120, 255, 160))): caja(cr, x - 210, 260, 420, 200, 24); vol(cr, (40, 30, 66), 12); halo(cr, x, 360, 240, c, .25); texto(cr, f"{int(m * k)}′", x, 360, 150, "simulacro", c, borde=4, fondo=0)
            b = abs(math.sin(lt * 2.6)); astro(cr, 420, 1000, .82, "feliz", (.5, .3), lt, pd=(120, -80 * b)); elipse(cr, 640, 960 - 10 * b, 40, 36); vol(cr, BLANCO, 7); persona(cr, 1330, 1000, .84, "agotado" if k > .8 else "feliz", (.4, .2), lt * 1.24, ropa=ROJO, pelo=(40, 30, 40), pd=(120, -80 * abs(math.sin(lt * 3.2)))); elipse(cr, 1570, 930 - 120 * abs(math.sin(lt * 3.2)), 40, 40); vol(cr, BLANCO, 7)
        cartel(cr, "AQUÍ", 480, 180, 56, k=u / .3); cartel(cr, "EN LA TIERRA", 1380, 180, 56, k=(u - .5) / .3)
def piolet(cr, x, y, e=1.0, g=0.0):
    with en(cr, x, y, e, g): linea(cr, [(0, 90), (0, -120)], 26); linea(cr, [(0, 90), (0, -120)], 13, NARANJA); suave(cr, [(-90, -90), (-40, -134), (30, -136), (80, -112), (30, -108), (-30, -106)]); vol(cr, METAL, 7)

# =================== 5 · el terrón ===================
def terron_(cr, x, y, e=1.0, t=0.0, expr="picaro", c=(236, 246, 255), g=0.0):
    with en(cr, x, y, e, g):
        halo(cr, 0, 0, 190, AZN, .55); poli(cr, [(-80, -56), (-30, -96), (96, -84), (80, -40)]); vol(cr, cla(c, .5), 7); poli(cr, [(80, -40), (96, -84), (100, 50), (80, 88)]); vol(cr, osc(c, .2), 7); caja(cr, -80, -56, 162, 146, 10); vol(cr, c, 9); ojos(cr, 0, -2, 25, expr, (0, 0), t, c); boca(cr, 2, 50, 22, expr, t)
def nucleo(cr, y=0):
    """Interior de la estrella: neutrones apretados y luminosos."""
    grad(cr, 0, H, (40, 20, 130), (120, 40, 190), (255, 120, 170)); g = np.random.default_rng(91); s = 128
    for j in range(-1, 11):
        for i in range(-1, 17): x = i * s + (s / 2 if j % 2 else 0) + g.uniform(-9, 9); yy = j * s * .88 + g.uniform(-9, 9); elipse(cr, x, yy, 60, 60); vol(cr, ((130, 90, 230), (170, 100, 235), (110, 120, 240))[int(g.integers(0, 3))], 6, brillo=False)
    halo(cr, W / 2, H * .5, 900, (255, 200, 240), .4)
def cafe(cr, x, y, e, t):
    with en(cr, x, y, e): elipse(cr, 0, 6, 150, 30); vol(cr, BLANCO, 7); elipse(cr, 104, -70, 40, 40); col(cr, INK); cr.set_line_width(30); cr.stroke(); elipse(cr, 104, -70, 40, 40); col(cr, (255, 100, 90)); cr.set_line_width(14); cr.stroke(); cr.move_to(-96, -130); cr.curve_to(-92, -20, -60, 0, 0, 0); cr.curve_to(60, 0, 92, -20, 96, -130); cr.close_path(); vol(cr, (255, 100, 90), 9); elipse(cr, 0, -130, 96, 24); vol(cr, (110, 60, 36), 8); [linea(cr, [(-34 + 34 * i, -170), (-34 + 34 * i + 16 * math.sin(t * 3 + i), -215), (-34 + 34 * i, -260)], 9, BLANCO, .6, curva=True) for i in range(3)]
@e2
def terron(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du, 960, 600):
            capa(cr, suelo_neutrones, S, dx=-6 * u); caja(cr, 860, 760, 640, 36, 12); vol(cr, (255, 160, 90), 9); [(caja(cr, q, 790, 30, 190, 8), vol(cr, (220, 120, 70), 7)) for q in (900, 1430)]; cafe(cr, 1330, 754, .95, lt); k = sale(u, 1.8); terron_(cr, 1030, 690 - 16 * abs(math.sin(lt * 3)), .74 * k + .001, lt, "feliz"); astro(cr, 520, 995, 1.0, "feliz", (.8, 0), lt, md=(230, -360), gd="señala", ad=-.05)
        rot(cr, "UN RECUERDO", u, .8, 760, 150, 110)
    elif n == 1:
        with cam(cr, u, du, 960, 620, 1.03, .1):
            k = ease((u - 2.2) / 1.4); cr.save(); cr.translate(0, -1080 * k); capa(cr, suelo_neutrones, S)
            astro(cr, 700, 985, .95, "duda", (.6, .7), lt, md=(200, -200), gd="señala", ad=.6) if k < 1 else None; terron_(cr, 1010, 930, .5, lt, "agotado", (120, 190, 230)) if k < 1 else None; aspa(cr, 1010, 930, 80, sale(u, .9)) if k < 1 else None; cr.restore()
            if k > 0:
                cr.save(); cr.translate(0, 1080 * (1 - k)); cr.rectangle(-200, -10, 2400, 1400); cr.clip(); capa(cr, nucleo)
                for i in range(9): a = i * 2.4 + lt * .5; x, y = 960 + math.cos(a) * (430 + 40 * (i % 3)), 520 + math.sin(a) * (270 + 30 * (i % 2)); elipse(cr, x, y, 62, 62); vol(cr, (255, 200, 90), 8); ojos(cr, x, y - 8, 15, "picaro", (0, 0), lt + i, (255, 200, 90)); boca(cr, x, y + 24, 13, "feliz", lt)
                astro(cr, 960, 820, .8, "susto", (0, 0), lt, mi=(-190, -330), md=(190, -330), incl=.08 * math.sin(lt * 3), sombra_=False); cr.restore()
        rot(cr, "CASI TODO NEUTRONES", u, 4.0, 760, 130, 84)
    else:
        with cam(cr, u, du, 960, 560):
            capa(cr, pueblo_blanco, 800); k = ease((u - 1.5) / 1.6); linea(cr, [(700, 560 + 90 * k), (1300, 560 - 90 * k)], 44); linea(cr, [(700, 560 + 90 * k), (1300, 560 - 90 * k)], 24, AMARILLO); poli(cr, [(930, 985), (1000, 550), (1070, 985)]); vol(cr, MORADO, 10)
            xi, yi, xd, yd = 700, 560 + 90 * k, 1300, 560 - 90 * k; [(linea(cr, [(x, y), (x - 130, y + 160)], 7), linea(cr, [(x, y), (x + 130, y + 160)], 7), suave(cr, [(x - 170, y + 160), (x + 170, y + 160), (x + 110, y + 220), (x - 110, y + 220)]), vol(cr, METAL, 9)) for x, y in ((xi, yi), (xd, yd))]
            terron_(cr, xi, yi + 110, .5, lt, "chulo"); pico(cr, xd, yd + 168, 270, (120, 180, 130)); poli(cr, [(xd - 62, yd - 24), (xd, yd - 102), (xd + 72, yd - 20), (xd + 20, yd + 4), (xd - 20, yd - 10)]); plano(cr, BLANCO, 6); ojos(cr, xd, yd + 70, 20, "susto", (-.6, 0), lt, (120, 180, 130)); boca(cr, xd, yd + 118, 18, "susto", lt)
            dumi(cr, 310, 1000, .9, "susto", (.8, -.2), lt, mi=(-190, -430), md=(200, -400))
        rot(cr, "1.000 MILLONES DE T", u, 1.6, 860, 140, 88)
@e2
def pasta(cr, lt, n, u, du):
    f = lambda: capa(cr, nucleo, blur=7)
    def fila_n(y, t):                                                   # ñoquis
        for i in range(10): x = 200 + i * 170; yy = y + 14 * math.sin(t * 3 + i); elipse(cr, x, yy, 66, 48); vol(cr, (255, 224, 150), 9); [linea(cr, [(x - 34 + 22 * q, yy - 26), (x - 40 + 22 * q, yy + 26)], 5, (230, 170, 90)) for q in range(4)]
    def fila_e(y, t): [tubo(cr, [(-60, y + 26 * j), (640, y + 26 * j + 20 * math.sin(t * 2 + j)), (1300, y + 26 * j - 20 * math.sin(t * 2 + j)), (1980, y + 26 * j)], 17, (255, 214, 110), 5) for j in range(6)]
    def fila_l(y, t):
        for j in range(4): suave(cr, [(-80 + 130 * i, y + 46 * j + (14 if i % 2 else -14)) for i in range(17)] + [(2050 - 130 * i, y + 34 + 46 * j + (-14 if i % 2 else 14)) for i in range(17)]); vol(cr, ((255, 206, 110), (240, 90, 60))[j % 2], 8, d=.05)
    if n == 0:
        with cam(cr, u, du, 960, 600):
            f(); caja(cr, 640, 800, 900, 40, 12); vol(cr, (255, 160, 90), 9); elipse(cr, 1090, 790, 330, 54); vol(cr, BLANCO, 10); g = np.random.default_rng(2)
            for i in range(16): a = g.random() * TAU; r = 190 * g.random(); tubo(cr, [(1090 + math.cos(a) * 230, 760 - 50 * g.random()), (1090 + math.cos(a + 1.7) * r, 660 - 60 * g.random() + 8 * math.sin(lt * 4 + i)), (1090 + math.cos(a + 3) * 220, 765 - 40 * g.random())], 17, (255, 214, 110), 5)
            [halo(cr, 1090, 700, 330, (255, 240, 170), .5)]; ojos(cr, 1090, 690, 34, "picaro", (-.6, 0), lt, (255, 214, 110)); boca(cr, 1090, 744, 28, "picaro", lt); astro(cr, 420, 1000, .98, "feliz", (.8, 0), lt, mi=(-190, -430), md=(220, -430)); [linea(cr, [(420 + sg * 215, 1000 - 430), (420 + sg * 215, 1000 - 610)], 14, METAL) for sg in (-1, 1)]
        rot(cr, "PASTA NUCLEAR", u, 1.8, 780, 140, 104)
    elif n == 1:
        with cam(cr, u, du, 960, 560):
            f(); ks = [ease((u - t0) / .5) for t0 in (.6, 2.2, 3.8)]; cr.save(); cr.translate(-2000 * (1 - ks[0]), 0); fila_n(330, lt); cr.restore(); cr.save(); cr.translate(2000 * (1 - ks[1]), 0); fila_e(470, lt); cr.restore(); cr.save(); cr.translate(-2100 * (1 - ks[2]), 0); fila_l(680, lt); cr.restore()
            [cartel(cr, s, 400, y, 54, k=(u - t0) / .3) for s, y, t0 in (("ÑOQUIS", 250, .9), ("ESPAGUETIS", 545, 2.5), ("LASAÑA", 750, 4.1))]; astro(cr, 1560, 800, .74, "feliz", (-.7, .3), lt, mi=(-190, -430), incl=.08 * math.sin(lt * 4), sombra_=False)
    elif n == 2:
        with cam(cr, u, du, 960, 600, 1.03, .06):
            f(); g = abs(math.sin(u * 2.6)); golpe = g < .2; fila_l(800, 0); X = 1090; mx, my = lerp(1000, 780, g), lerp(740, 420, g)
            astro(cr, 560, 880, 1.0, "dientes" if golpe else "enfado", (.7, .2), lt, md=(lerp(230, 170, g), lerp(-250, -560, g)), mi=(lerp(130, 60, g), lerp(-250, -540, g)), gd="agarra", gi="agarra", ad=lerp(.4, -1, g), ai=lerp(.4, -1, g), incl=lerp(.2, -.12, g), sombra_=False)
            with en(cr, 560 + lerp(230, 170, g), 880 + lerp(-250, -560, g), 1.2, lerp(.45, -.9, g)): linea(cr, [(-60, 0), (160, 0)], 30); linea(cr, [(-60, 0), (160, 0)], 15, MADERA); caja(cr, 130, -80, 110, 160, 16); vol(cr, METAL, 10); grietas(cr, 190, 0, 100, 7, 4) if u > 2.5 else None
            texto(cr, "¡CLONC!", 1290, 500, 120, "simulacro", AMARILLO, giro=.1) if golpe else None; trozos_m(cr, 860, 720, clamp((u - 3.0) / 1.0))
        rot(cr, "¿EL MÁS DURO?", u, .8, 1400, 130, 84)
    else:
        with cam(cr, u, du, 960, 660, 1.04, .06, .02 * math.sin(lt * 38) * ramp(u, 2.6, 3.4)):
            capa(cr, suelo_neutrones, S); j = 14 * math.sin(lt * 26); q = ramp(u, 2.6, 3.4); elipse(cr, 1100, 960, 200, 40); vol(cr, (30, 60, 150), 10, brillo=False); terron_(cr, 1100, 890 + j * .4, .95, lt, "enfado" if q < .1 else "panico"); astro(cr, 700, 990, 1.0, "dientes" if q < .2 else "panico", (.7, .1), lt, md=(265 + j * .4, -150), mi=(200 + j * .4, -120), gd="agarra", gi="agarra", incl=-.3, cad=(-50, -190), pi=(-40, 0), pd=(90, 0)); grietas(cr, 960, 980, 900 * q, 13, 7) if q > 0 else None
            [polvo(cr, 260 + 460 * i, 960, ((lt * 1.4 + i * .3) % 1) * q, 1.0, (190, 240, 255)) for i in range(4)]
        rot(cr, "¡SE MUEVE!", u, 3.0, 860, 170, 120)
def trozos_m(cr, x, y, k):
    if not 0 < k < 1: return
    g = np.random.default_rng(5)
    for i in range(14): a = -g.uniform(.3, 2.8); v = 300 + 420 * g.random(); s = 16 + 16 * g.random(); px, py = x + math.cos(a) * v * k, y + math.sin(a) * v * k + 420 * k * k; poli(cr, [(px - s, py), (px, py - s), (px + s, py + s * .4)]); vol(cr, METAL, 4)

# =================== 6 · Vela tropieza ===================
def antena_v(cr, x, y, e, ang, t=0.0):
    """La antena grande de Tasmania. ang = hacia dónde mira (−π/2 = arriba)."""
    with en(cr, x, y, e):
        sombra(cr, 0, 6, 260); poli(cr, [(-120, 0), (-50, -300), (50, -300), (120, 0)]); vol(cr, (220, 230, 250), 11); [linea(cr, [(-104 + 22 * i, -60 - 80 * i), (104 - 22 * i, -60 - 80 * i)], 8) for i in range(3)]; caja(cr, -80, -70, 60, 70, 6); vol(cr, (255, 150, 60), 7)
        with en(cr, 0, -320, 1, ang): cr.move_to(150, -290); cr.curve_to(-60, -190, -60, 190, 150, 290); cr.close_path(); vol(cr, (240, 244, 255), 12, d=.08); elipse(cr, 150, 0, 54, 290); vol(cr, (190, 206, 236), 10, brillo=False); [linea(cr, [(150, sg * 200), (340, 0)], 9, (110, 110, 140)) for sg in (-1, 1)]; elipse(cr, 340, 0, 26, 26); vol(cr, ROJO, 7); elipse(cr, 0, 0, 44, 44); vol(cr, METAL, 8)
VELA = (255, 214, 120)
@e2
def vela(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du, 960, 520):
            capa(cr, espacio, (24, 14, 100), (130, 40, 170), (255, 150, 120), 95); fase = u * 3 if u < 2.6 else 7.8 + (u - 2.6) * 9; estrella(cr, 1150, 470, 250, lt, "normal" if u < 2.6 else "panico", VELA, giro=fase, ang=-fase * .5); giros(cr, 1150, 470, 250, lt * .5) if u > 2.6 else None
            astro(cr, 440, 1010, .9, "duda" if u < 2.6 else "susto", (.8, -.4), lt, mi=(-190, -420), md=(200, -420), sombra_=False)
        rot(cr, "¡ACELERA!", u, 2.8, 620, 150, 120)
    elif n == 1:
        with cam(cr, u, du, 960, 600): capa(cr, tasmania, 790, dx=-8 * u); antena_v(cr, 1330, 985, 1.0, -1.0 + .02 * math.sin(lt)); jim(cr, 700, 1000, 1.0, "feliz", (.6, -.4), lt, md=(200, -470), gd="señala", ad=-.7); dumi(cr, 350, 1000, .88, "normal", (.7, -.4), lt)
        rot(cr, "TASMANIA", u, .8, 620, 150, 110)
    elif n == 2:
        with cam(cr, u, du, 960, 560):
            capa(cr, tasmania, 790); d_ = (lt * .55) % 1; X = 1100; a = math.pi + math.pi * d_; k = .5 + .5 * math.sin(a * 2)
            sx, sy = 960 + 1000 * math.cos(a), 760 + 640 * math.sin(a); estrella(cr, sx, sy, 60, lt, "chulo", VELA); antena_v(cr, X, 985, 1.0, clamp(math.atan2(sy - 660, sx - X), -2.7, -.4)); jim(cr, 560, 1000, .95, "agotado", (.4, -.4), lt); cafe(cr, 800, 980, .6, lt)
            with en(cr, 320, 430, 1): elipse(cr, 0, 0, 150, 150); vol(cr, BLANCO, 12); [linea(cr, [(math.cos(i * TAU / 12) * 118, math.sin(i * TAU / 12) * 118), (math.cos(i * TAU / 12) * 134, math.sin(i * TAU / 12) * 134)], 8) for i in range(12)]; cr.move_to(0, 0); cr.arc(0, 0, 112, -TAU / 4, -TAU / 4 + TAU * 19 / 24 * clamp(u / 3)); cr.close_path(); plano(cr, (255, 180, 60), 5); linea(cr, [(0, 0), (90 * math.sin(lt * 5), -90 * math.cos(lt * 5))], 10); elipse(cr, 0, 0, 12, 12); plano(cr, ROJO)
        rot(cr, "19 HORAS AL DÍA", u, 2.4, 900, 140, 96)
    else:
        with cam(cr, u, du, 960, 600, 1.03, .1):
            capa(cr, salon_jim, 790); v = u > 4.4; jim(cr, 720, 1000, 1.02, "agotado" if not v else "susto", (.6, .1), lt, md=(210, -400) if v else (170, -260), gd="agarra" if v else "abierta", mi=(-160, -260)); movil(cr, 720 + 250 + (7 * math.sin(lt * 60) if v else 0), 1000 - 440 if v else 850, .9, .1, lt) if v else None; (tiembla(cr, 970, 560, 120, -.6, .6), tiembla(cr, 970, 560, 120, math.pi - .6, math.pi + .6), cartel(cr, "¡BZZZ!", 1230, 420, 70, AMARILLO, k=(u - 4.5) / .3)) if v else None
        cartel(cr, "12·12·2016", 560, 170, 84, (40, 30, 66), (255, 120, 90), k=(u - .3) / .3)
def salon_jim(cr, y=None):
    dormitorio(cr, y, True, (40, 130, 150))
@e2
def tropezon(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du, 960, 520):
            capa(cr, espacio, (24, 14, 100), (130, 40, 170), (255, 150, 120), 95, blur=3); caja(cr, 130, 230, 1660, 470, 24); vol(cr, (30, 24, 66), 13); cr.save(); caja(cr, 138, 238, 1644, 454, 20); cr.clip(); m = 1700 * clamp(u / 4.2); T_ = [250 + 190 * i for i in range(4)] + [250 + 190 * 5 - 46 + 144 * i for i in range(5)]
            q = [(150 + 6 * i, 560 - sum(230 * math.exp(-((150 + 6 * i - c) / 12) ** 2) for c in T_) + 6 * math.sin(i * 1.7)) for i in range(int(m / 6))]; linea(cr, q, 18, (255, 90, 130), .5) if len(q) > 2 else None; linea(cr, q, 9, (255, 236, 150)) if len(q) > 2 else None; cr.restore()
            if m > 950: cr.set_dash([18, 14]); elipse(cr, 1010, 440, 74, 150); col(cr, ROJO); cr.set_line_width(10); cr.stroke(); cr.set_dash([]); texto(cr, "¿?", 1010, 420, 90, "simulacro", ROJO)
            jim(cr, 960, 1230, 1.0, "panico" if m > 950 else "normal", (0, -.7), lt, mi=(-90, -560), md=(90, -560), ai=-1.0, ad=-2.1, sombra_=False); astro(cr, 420, 1060, .6, "susto", (.5, -.7), lt, sombra_=False)
        rot(cr, "SE SALTA UN LATIDO", u, 2.4, 700, 130, 84)
    elif n in (1, 2):
        with cam(cr, u, du, 960, 540, 1.03, .06, .012 * math.sin(lt * 40) * (n == 2 and 2.6 < u < 3.6)):
            capa(cr, espacio, (24, 14, 100), (130, 40, 170), (255, 150, 120), 95); X, Y, R = 1060, 560, 380; halo(cr, X, Y, 700, VELA, .5); em = n == 2 and u > 2.6; ex = lt * .5 + (1.6 * ease((u - 2.6) / .5) + .8 * max(0, u - 2.8) if em else 0); el = lt * 2.4
            elipse(cr, X, Y, R, R); vol(cr, VELA, 14, d=.08); elipse(cr, X, Y, R - 70, R - 70); vol(cr, (70, 60, 200), 11, brillo=False); [((elipse(cr, X + math.cos(ex + i * TAU / 8) * (R - 34), Y + math.sin(ex + i * TAU / 8) * (R - 34), 20, 20)), vol(cr, (240, 130, 60), 6)) for i in range(8)]
            for j in range(4):
                for i in range(4): cr.new_path(); r = 70 + 62 * j; a = el * (1.3 - .15 * j) + i * TAU / 4 + j; cr.arc(X, Y, r, a, a + .95); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, ((120, 220, 255), (190, 160, 255), (255, 170, 230))[(i + j) % 3], .95); cr.set_line_width(24); cr.stroke()
            ojos(cr, X, Y - 10, 34, "picaro" if not em else "chulo", (0, 0), lt, (70, 60, 200)); boca(cr, X, Y + 46, 28, "picaro", lt); texto(cr, "¡ZAS!", 1590, 330, 130, "simulacro", AMARILLO, giro=.1) if em and u < 4.4 else None
            cartel(cr, "SUELO", 1560, 860, 50, VELA, k=(u - 1.0) / .3) if n == 2 else None; cartel(cr, "LÍQUIDO", 1060, 750, 46, (120, 220, 255), k=(u - (3.2 if n == 1 else 0)) / .3); astro(cr, 330, 1010, .84, "duda" if not em else "susto", (.8, -.3), lt, md=(70, -520) if n == 1 else (210, -430), ad=-2.2 if n == 1 else None, sombra_=False)
        rot(cr, "¿POR QUÉ?", u, .3, 460, 150, 104) if n == 1 else None
    else:
        with cam(cr, u, du, 1000, 600):
            capa(cr, noche_ciudad, 830, (40, 20, 110), (120, 50, 170), (255, 130, 160), 44); suave(cr, [(-200, 1300), (100, 930), (960, 890), (1800, 930), (2150, 1300)]); vol(cr, (90, 150, 110), 11, d=.03); s = 1 if u < 1.6 else 0; cr.move_to(1010, 940); cr.line_to(1010, 560); cr.curve_to(1010, 360, 1410, 360, 1410, 560); cr.line_to(1410, 940); cr.close_path(); vol(cr, (190, 196, 224), 13); texto(cr, "R.I.P.", 1210, 800, 80, "simulacro", (120, 110, 160), borde=4, fondo=0)
            y = lerp(700, 520, rebote((u - 1.4) / .6)) if u > 1.4 else 700; cr.save(); caja(cr, 1010, 200, 400, 500, 10); cr.clip(); cr.restore(); estrella(cr, 1210, y, 120, lt, "agotado" if u < 1.4 else "feliz", VELA, giro=lt * 5 if u > 1.4 else None, ang=lt * 2 if u > 1.4 else None); astro(cr, 520, 1000, .95, "normal" if u < 1.4 else "panico", (.8, -.2), lt, mi=(-190, -300 - 160 * (u > 1.4)), md=(190, -300 - 160 * (u > 1.4)))
        rot(cr, "NO TAN MUERTA", u, 1.8, 700, 150, 104)

# =================== 7 · lo llevas puesto ===================
def oro(cr, x, y, r, t=0.0, i=0):
    with en(cr, x, y, 1, t + i): poli(cr, [(math.cos(k * TAU / 6) * r * (1 if k % 2 else .78), math.sin(k * TAU / 6) * r * (1 if k % 2 else .78)) for k in range(6)]); vol(cr, (255, 200, 40), max(4, r * .16))
def anillo_(cr, x, y, r, t=0.0, expr=None):
    halo(cr, x, y, r * 1.9, (255, 220, 110), .5)
    for w, c in ((r * .44, INK), (r * .3, (244, 180, 30)), (r * .09, (255, 240, 170))): elipse(cr, x, y, r, r * .96); col(cr, c); cr.set_line_width(w); cr.stroke()
    for i in range(3): a = -2.3 + i * .35; elipse(cr, x + math.cos(a) * r, y + math.sin(a) * r * .96, r * .05, r * .05); plano(cr, BLANCO)
def ondas(cr, x, y, t, c=(190, 230, 255), n=7):
    for i in range(n): q = (t * .35 + i / n) % 1; elipse(cr, x, y, 1300 * q, 760 * q); col(cr, c, .55 * (1 - q)); cr.set_line_width(16 * (1 - q) + 4); cr.stroke()
@e2
def choque(cr, lt, n, u, du):
    f = lambda: capa(cr, espacio, (16, 10, 90), (100, 30, 160), (255, 150, 90), 101)
    if n == 0:
        with cam(cr, u, du, 960, 560):
            capa(cr, recibidor, 790); m = math.sin(lt * 3); dumi(cr, 760, 1000, 1.05, "duda", (.4 * m, .7), lt, mi=(-90, -260 + 20 * m), md=(110, -250 - 20 * m), incl=.06 * m)
            for i, (x, y, s_) in enumerate(((1230, 380, "¿RELOJ?"), (1480, 560, "¿GAFAS?"), (1250, 740, "¿ANILLO?"))): cartel(cr, s_, x, y + 8 * math.sin(lt * 3 + i), 62, ((255, 252, 240), (190, 240, 255), (255, 214, 90))[i], k=(u - .8 - .6 * i) / .3, g=(-.05, .04, -.03)[i])
        rot(cr, "¿QUÉ LLEVAS?", u, .3, 620, 150, 104)
    elif n == 1:
        with cam(cr, u, du, 960, 560, 1.05, .05):
            k = ramp(u, 1.8, 2.6); cr.save(); cr.translate(960, 540); cr.scale(1 + .022 * k * math.sin(lt * 14), 1 - .022 * k * math.sin(lt * 14)); cr.translate(-960, -540); capa(cr, bosque, 700); poli(cr, [(760, 760), (1900, 600), (1980, 690), (800, 870)]); vol(cr, (240, 244, 255), 11); poli(cr, [(760, 760), (60, 600), (-40, 690), (720, 870)]); vol(cr, (214, 226, 250), 11); caja(cr, 640, 600, 260, 290, 10); vol(cr, (110, 170, 240), 11); texto(cr, "LIGO", 770, 690, 64, "simulacro", BLANCO)
            [linea(cr, [a, b], 10, ROJO, .5 + .5 * math.sin(lt * 20)) for a, b in (((900, 780), (1900, 640)), ((640, 780), (40, 640)))]; cr.restore(); ondas(cr, 960, 200, lt) if k > 0 else None; dumi(cr, 1330, 1010, .86, "normal" if k < .5 else "panico", (-.6, -.4), lt, mi=(-200, -300 - 140 * k), md=(200, -300 - 140 * k))
        cartel(cr, "17·08·2017", 620, 160, 84, (40, 30, 66), (255, 120, 90), k=(u - .3) / .3)
    elif n == 2:
        with cam(cr, u, du, 960, 520, 1.03, .06, .014 * math.sin(lt * 40) * (u > 2.6)):
            f(); k = clamp(u / 2.7); r = 420 * (1 - k ** 1.6); a = 2.0 + 10 * k ** 2.2
            if k < 1: ondas(cr, 960, 500, lt * (1 + 2 * k)); [estrella(cr, 960 + sg * r * math.cos(a), 500 + sg * r * .5 * math.sin(a), 110, lt, "panico" if k > .5 else "susto", (AZN, (255, 170, 200))[sg > 0]) for sg in (-1, 1)]
            else:
                b = clamp((u - 2.7) / 1.2); rayos(cr, 960, 500, (255, 236, 150), .4, 22, lt * .4); halo(cr, 960, 500, 400 + 600 * b, (255, 246, 200), 1)
                for i in range(46): q = i * 2.4; d_ = (180 + 900 * ease(b)) * (.4 + .6 * ((i * 29) % 13) / 13); oro(cr, 960 + math.cos(q) * d_, 500 + math.sin(q) * d_ * .62, 14 + 14 * ((i * 7) % 5) / 5, lt, i)
            astro(cr, 300, 1040, .62, "panico" if k >= 1 else "susto", (.7, -.6), lt, mi=(-190, -450), md=(200, -450), sombra_=False)
        rot(cr, "¡CHOCAN!", u, 2.8, 760, 140, 124)
    else:
        with cam(cr, u, du, 960, 560):
            f(); halo(cr, 1240, 470, 640, (255, 180, 90), .85); g = np.random.default_rng(8)
            for i in range(60): a = g.random() * TAU + lt * .12; d_ = 80 + 420 * g.random(); elipse(cr, 1240 + math.cos(a) * d_, 470 + math.sin(a) * d_ * .6, 46, 40); plano(cr, ((255, 140, 80), (255, 90, 140), (255, 220, 130))[i % 3], 0, .35)
            for i in range(34): a = i * 2.4 + lt * .15; d_ = 70 + 11 * i; oro(cr, 1240 + math.cos(a) * d_, 470 + math.sin(a) * d_ * .6, 15 + 11 * ((i * 7) % 5) / 5, lt * .8, i)
            for i, s_ in enumerate(("Au", "Pt", "U")): cartel(cr, s_, 1000 + 240 * i, 400 + 90 * (i % 2) + 10 * math.sin(lt * 2 + i), 74, ((255, 210, 70), (226, 236, 250), (150, 240, 130))[i], k=(u - 1.6 - .4 * i) / .3)
            with en(cr, 560, 660, 1, -.42): caja(cr, -50, -38, 250, 76, 14); vol(cr, MORADO, 10); caja(cr, 190, -52, 100, 104, 14); vol(cr, AMARILLO, 10)
            linea(cr, [(560, 700), (480, 1010)], 16, METAL); linea(cr, [(560, 700), (650, 1010)], 16, METAL); astro(cr, 320, 1010, .92, "susto", (.8, -.3), lt, md=(170, -330), gd="agarra", sombra_=False)
        rot(cr, "RECIÉN HECHOS", u, 2.9, 760, 140, 100)
@e2
def anillo(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du, 960, 520, 1.03, .14):
            capa(cr, comedor, 800, (150, 60, 160), blur=7); rayos(cr, 1010, 500, (255, 226, 130), .16, 18, lt * .2)
            tubo(cr, [(560, 1240), (600, 1000), (640, 900)], 260, (255, 104, 30), 13); elipse(cr, 700, 760, 210, 190); vol(cr, (255, 196, 20), 13)
            for i, (x, y, a, l) in enumerate(((540, 660, -1.75, 250), (660, 600, -1.5, 330), (800, 610, -1.2, 330), (890, 700, -.86, 260))):
                bx, by = x + math.cos(a) * l, y + math.sin(a) * l; tubo(cr, [(x, y), ((x + bx) / 2, (y + by) / 2), (bx, by)], 92, (255, 196, 20), 12)
                if i == 2: mx, my = x + math.cos(a) * l * .5, y + math.sin(a) * l * .5; halo(cr, mx, my, 330, (255, 240, 160), .9 * (.7 + .3 * pulso(lt))); [linea(cr, [(mx - 62 * math.cos(a + TAU / 4), my - 62 * math.sin(a + TAU / 4)), (mx + 62 * math.cos(a + TAU / 4), my + 62 * math.sin(a + TAU / 4))], w, c) for w, c in ((62, INK), (40, (244, 180, 30)), (12, (255, 244, 180)))]
            tubo(cr, [(560, 860), (440, 790), (380, 660)], 96, (255, 196, 20), 12); estrella(cr, 1500, 560, 170, lt, "picaro", mira=(-.8, -.2)); flecha(cr, 1310, 470, 960, 440, -.2, 48, k=ramp(u, 2.0, 2.6))
        rot(cr, "ESTRELLA CON FORMA DE ANILLO" if 0 else "¿TU ANILLO?", u, 1.4, 760, 130, 110)
    elif n == 1:
        with cam(cr, u, du, 960, 560):
            capa(cr, espacio, (50, 8, 90), (150, 20, 120), (255, 90, 110), 51); campo_mag(cr, 1180, 460, 150, lt); q = pulso(lt); halo(cr, 1180, 460, 700, (255, 200, 120), .7 * q); estrella(cr, 1180, 460, 190, lt, "chulo", MAG, (-.5, .2))
            for i in range(26): f_ = (lt * .4 + i * .137) % 1; a = i * 2.4; oro(cr, 1180 + math.cos(a) * (200 + 700 * f_), 460 + math.sin(a) * (200 + 500 * f_), 16 + 8 * (i % 3), lt, i)
            for i in range(10): k = sale(u, 5.6 + i * .07); (oro(cr, 330 + i * 140, 930, 46 * min(k, 1.1), 0, i * 0), (elipse(cr, 330 + i * 140, 930, 66, 66), col(cr, ROJO), cr.set_line_width(12), cr.stroke()) if i == 0 and u > 6.6 else None) if k > .05 else None
            astro(cr, 420, 860, .8, "susto", (.8, -.3), lt, mi=(-190, -400), md=(200, -400), sombra_=False) if u < 5.4 else None
        rot(cr, "¿1 DE CADA 10?", u, 6.0, 700, 140, 104)
    elif n == 2:
        with cam(cr, u, du, 960, 560):
            capa(cr, espacio, (16, 10, 90), (100, 30, 160), (255, 150, 90), 101); s = .12 * math.sin(lt * 1.8); linea(cr, [(560, 520 - 420 * s), (1360, 520 + 420 * s)], 40); linea(cr, [(560, 520 - 420 * s), (1360, 520 + 420 * s)], 22, AMARILLO); poli(cr, [(890, 980), (960, 510), (1030, 980)]); vol(cr, MORADO, 10)
            y1, y2 = 520 - 420 * s, 520 + 420 * s; [estrella(cr, 500 + 130 * i, y1 - 90, 74, lt, "enfado", (AZN, (255, 170, 200))[i]) for i in (0, 1)]; estrella(cr, 1370, y2 - 110, 92, lt, "chulo", MAG); astro(cr, 960, 1060, .62, "duda", (.6 * math.sin(lt * 1.8), -.7), lt, mi=(-190, -430), md=(190, -430), sombra_=False)
        rot(cr, "NADIE LO SABE", u, .8, 900, 140, 110)
    else:
        with cam(cr, u, du, 960, 560, 1.03, .12):
            capa(cr, comedor, 800, (150, 60, 160)); r = 300; elipse(cr, 1080, 540, r * .86, r * .82); vol(cr, (28, 16, 90), 0, brillo=False); cr.save(); elipse(cr, 1080, 540, r * .9, r * .86); cr.clip(); capa(cr, espacio); lente(cr, 1080, 540, 110, lt, 30); estrella(cr, 1080, 540, 104, lt, "feliz", ang=-lt * TAU / P / 2); cr.restore(); anillo_(cr, 1080, 540, r, lt); a = lt * 1.4; dumi(cr, 420, 1000, .98, "susto" if u < 3 else "feliz", (.8, -.2), lt, md=(220, -420), gd="señala", ad=-.3)
            with en(cr, 1080 + math.cos(a) * 372, 540 + math.sin(a) * 358, .24, a + TAU / 4): nave_n(cr, 0, 0, 1, 0, lt)
        rot(cr, "EN TU DEDO", u, 3.4, 620, 150, 116)

# =================== 8 · Jocelyn y cierre ===================
def auditorio(cr, y=None):
    """Sala de premios: telón granate, focos y escenario dorado."""
    y = y or 780; grad(cr, 0, y, (90, 10, 60), (190, 30, 80), (230, 70, 90))
    for i in range(24): x = i * 86 - 30; suave(cr, [(x, -200), (x + 60, -200), (x + 74, 300), (x + 60, y + 20), (x, y + 20), (x - 12, 300)]); vol(cr, ((196, 30, 76), (170, 20, 70))[i % 2], 7, d=.12, brillo=False)
    for x in (380, 960, 1540): poli(cr, [(x - 40, -60), (x + 40, -60), (x + 300, y + 200), (x - 300, y + 200)]); plano(cr, (255, 240, 170), 0, .16)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (240, 180, 80), 10, som=0, brillo=False); [linea(cr, [(W / 2 + i * 130, y + 4), (W / 2 + i * 330, H * 1.2)], 6, (190, 120, 50), .8) for i in range(-9, 10)]
def medalla(cr, x, y, r, t=0.0, s="NOBEL"):
    halo(cr, x, y, r * 2, (255, 230, 130), .7); elipse(cr, x, y, r, r); vol(cr, (255, 200, 50), r * .09); elipse(cr, x, y, r * .8, r * .8); col(cr, (190, 120, 20)); cr.set_line_width(r * .05); cr.stroke(); texto(cr, s, x, y, r * .42, "simulacro", BLANCO, fondo=.05)
@e2
def nobel(cr, lt, n, u, du):
    if n in (0, 1):
        with cam(cr, u, du, 960 if n == 0 else 1300, 600, 1.03, .06 if n == 0 else .16):
            capa(cr, auditorio, 780); caja(cr, 420, 860, 560, 170, 10); vol(cr, BLANCO, 11); texto(cr, "1974", 700, 914, 78, "simulacro", MORADO, borde=4, fondo=0)
            persona(cr, 700, 862, .9, "feliz", (.2, -.2) if n == 0 else (-.4, 0), lt, pelo=(170, 160, 170), ropa=(60, 60, 110), gafas=True, mi=(-170, -470), md=(170, -520), gd="agarra"); medalla(cr, 700 + 165, 862 - 540, 84, lt); [elipse(cr, (i * 137 + 30 * math.sin(lt * 2 + i)) % 1920, (i * 71 + 200 * lt) % 1080, 9, 13) or plano(cr, (AMARILLO, CIELO, ROSA)[i % 3], 3) for i in range(34)]
            joc(cr, 1420, 1010, 1.0, "normal" if u < 3 and n == 0 else "duda", (-.8, -.2), lt, md=(110, -260), mi=(-110, -260), pelo=(70, 36, 30)); 
            if n == 1:
                with en(cr, 1700, 560, 1, .05): caja(cr, -130, -170, 260, 340, 10); vol(cr, (255, 252, 238), 9); texto(cr, "LISTA", 0, -120, 50, "simulacro", INK, borde=0, fondo=0); [linea(cr, [(-90, -50 + 62 * i), (80, -50 + 62 * i)], 12, (120, 110, 160)) for i in range(2)]; texto(cr, "¿BELL?", 0, 96, 50, "simulacro", ROJO, borde=0, fondo=0) if u > .8 else None
        rot(cr, "PARA EL JEFE", u, 3.6, 760, 150, 104) if n == 0 else rot(cr, "“LA ESTUDIANTE”", u, 1.2, 1130, 170, 78)
    elif n == 2:
        with cam(cr, u, du, 960, 600):
            capa(cr, auditorio, 780); medalla(cr, 1010, 330, 130 * sale(u, .8) + .1, lt, "3 M $") if u > .8 else None; joc(cr, 760, 1000, 1.0, "feliz", (.6, 0), lt, pelo=(236, 236, 246), ropa=(120, 80, 210), falda=(120, 80, 210), md=(210, -420), mi=(-150, -300)); G = (dict(piel=(130, 78, 50), pelo=(30, 24, 30), peinado="rizos", ropa=(255, 180, 40)), dict(piel=(236, 180, 130), pelo=(40, 30, 40), peinado="largo", ropa=(60, 190, 160)), dict(piel=(180, 116, 76), pelo=(30, 24, 30), peinado="corto", ropa=(240, 90, 120)))
            for i, g in enumerate(G):
                k = ease((u - 2.6 - .5 * i) / .7); x = lerp(2200, 1180 + 250 * i, k); persona(cr, x, 1005, .82, "feliz", (-.6, 0), lt, mi=(-120, -470), md=(150, -460 - 30 * abs(math.sin(lt * 5 + i))), **g); caja(cr, x - 130, 560, 110, 80, 6); vol(cr, (255, 252, 238), 7); texto(cr, "BECA", x - 75, 600, 32, "simulacro", MORADO, borde=0, fondo=0)
        rot(cr, "LO DONÓ TODO" , u, 4.6, 560, 150, 100)
    else:
        with cam(cr, u, du, 960, 600, 1.02, .12):
            capa(cr, despacho67, 760); caja(cr, 1130, 760, 200, 240, 14); vol(cr, METAL, 11); [linea(cr, [(1160 + 34 * i, 790), (1164 + 32 * i, 970)], 7, (100, 100, 140)) for i in range(5)]
            with en(cr, 890, 560 + 8 * math.sin(lt * 3), 1, -.08): halo(cr, 0, 0, 330, (255, 240, 160), .85); caja(cr, -190, -90, 380, 180, 8); vol(cr, (255, 252, 238), 10); linea(cr, [(-165 + 9 * i, 30 - (90 * abs(math.sin(i * 1.7 + .6)) * math.exp(-((i - 18) / 7) ** 2)) + 4 * math.sin(i * 2)) for i in range(37)], 8, (60, 40, 150))
            joc(cr, 560, 1000, 1.04, "feliz", (.7, 0), lt, md=(170, -420), gd="agarra"); dumi(cr, 1560, 1000, .92, "feliz", (-.8, -.1), lt, mi=(-170, -480), md=(170, -480))
        rot(cr, "NO LO TIRÓ", u, 1.8, 900, 150, 110)
@e2
def final(cr, lt, n, u, du):
    if n == 0:
        with cam(cr, u, du, 960, 560, 1.03, .1):
            capa(cr, noche_ciudad, 840, (30, 20, 120), (130, 60, 190), (255, 140, 170), 63); estrella(cr, 1500, 230, 90, lt, "picaro", ang=-lt * TAU / P / 2, mira=(-.6, .4)); X = 860 - 40 * u
            cr.rectangle(-100, 960, 2200, 300); vol(cr, (120, 90, 180), 10, som=0); persona(cr, 1150 - 60 * u, 1000, 1.02, "chulo", (-.6, 0), lt, torso=torso_cam(lt), ropa=(44, 32, 72), pelo=(255, 120, 60), peinado="rizos", **paso(lt * 7, 60)); dumi(cr, 520, 1000, .98, "susto", (.8, 0), lt, md=(210, -400), gd="señala", ad=-.2, mi=(-150, -300))
            z = ramp(u, 3.4, 4.2); lupa(cr, 1150 - 60 * u + 40, 560, 230 * z + 1, lambda cr: (cr.rectangle(-300, -300, 600, 600), plano(cr, (36, 26, 60)), crestas(cr, 0, 0, 460, 420, 7, lt, g=8), astro(cr, 0, 20, .16, "feliz", (0, 0), lt, md=(150, -460), sombra_=False)), .9) if z > .05 else None
        rot(cr, "1 MM = CORDILLERA", u, 4.6, 700, 140, 90)
    else:
        with cam(cr, u, du, 960, 540, 1.03, .06):
            capa(cr, noche_ciudad, 800, (20, 10, 90), (90, 30, 160), (240, 90, 150), 77); X, Y = 1180, 430; k = ease((u - 2.2) / 1.6); r = 26 + 74 * k
            for i in range(26): a = lt * 1.6 + i * .5; q = (1 - (lt * .16 + i * .131) % 1); d_ = r + 620 * q * k; caja(cr, X + math.cos(a) * d_ - 12, Y + math.sin(a) * d_ * .7 - 9, 24, 18, 4); vol(cr, (ROSA, CIELO, AMARILLO, BLANCO)[i % 4], 4)
            for w, c in ((46, (255, 120, 60)), (24, (255, 220, 120))): elipse(cr, X, Y, r * 1.75, r * .62); col(cr, c, .95); cr.set_line_width(w * r / 100 + 3); cr.stroke()
            halo(cr, X, Y, r * 3, (255, 170, 90), .6); elipse(cr, X, Y, r, r); plano(cr, (14, 6, 26), 6); elipse(cr, X, Y, r * 1.75, r * .62, .1, TAU / 2 - .1); col(cr, (255, 220, 120)); cr.set_line_width(20 * r / 100 + 2); cr.stroke()
            dumi(cr, 480, 1010, .98, "duda" if k < .1 else "panico", (.8, -.5), lt, mi=(-200, -440), md=(210, -470), incl=.12 * k)
        rot(cr, "VIERNES", u, 1.6, 560, 150, 110)
