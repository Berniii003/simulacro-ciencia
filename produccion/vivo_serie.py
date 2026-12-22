"""Miniaturas de SERIE de SIMULACRO para vídeos que NO están hechos con el estilo VIVO (SIM 01–08).
Mismo rótulo, flecha, número y color que las miniaturas nuevas, pero el dibujo es el del propio vídeo: nunca un personaje ni una escena que no salga en él.
uso: python3 vivo_serie.py [función…]  → videos/<nombre>.jpg, <nombre>_en.jpg y, si cambia algo, <nombre>_la.jpg (rótulos en rotulos.py)"""
import os, sys
os.environ["FORMAT"] = "16:9"
from vivo_fondos import *
from vivo_thumb import idiomas
SAL = HERE + "/../videos/"

def color(fr, sat=1.35, luz=(44, 6, 30)):
    """Sube el color del dibujo original y cambia el negro puro por violeta oscuro, el del mundo de SIMULACRO (BGR)."""
    g = cv2.cvtColor(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); a = cv2.addWeighted(fr, sat, g, 1 - sat, 0)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); k = np.clip(1.25 - np.hypot((x - W * .55) / W, (y - H * .45) / H) * 1.3, .25, 1)[..., None]
    v = (np.array(luz, np.float32) * 1.3 * k).astype(np.uint8); return 255 - cv2.multiply(255 - a, 255 - v, scale=1 / 255)          # fusión «trama»
def serie(fr, num, encima):
    """fr = dibujo del vídeo a 1920×1080 (BGR). encima(cr) = rótulo y flecha. num = número del simulacro."""
    fr = color(fr); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); np.ndarray((H, W, 4), np.uint8, s.get_data())[:] = np.dstack([fr, np.full((H, W), 255, np.uint8)]); s.mark_dirty(); cr = cairo.Context(s)
    encima(cr); rotulo(cr, f"SIM {num:02d}", 1740, 92, 74, "simulacro", .02)
    s.flush(); return cv2.resize(np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(), (1280, 720), interpolation=cv2.INTER_AREA)
def guarda(fn):
    idiomas(lambda: fn()[1], f"{SAL}{fn()[0]}.jpg")

def gusano():
    """SIM 08. La esfera, Saturno y los dos astronautas (el del presente, visera ámbar; el del pasado, visera cian) son los de lg_gusano.py."""
    import lg_gusano as L
    s, cr = L.begin(3.0); L.saturn(cr, 250, 905, 150); L.wsphere(cr, 1080, 560, 400, 2.0, inner_rot=.5)
    L.astronaut(cr, 470, 500, 2.3, .12, 1, L.AMB); L.astronaut(cr, 1500, 640, 2.0, .1, 1, L.CYAN, mirror=True); fr = L.finish(s, .18)
    def encima(cr): rotulo(cr, "-1 AÑO", 1060, 170, 175, "simulacro", -.03); flecha(cr, 1130, 1010, 1390, 800, -.3, 54)
    return "SIMULACRO_L1_gusano_thumb", serie(fr, 8, encima)

def gusano_b():
    """SIM 08, variante B para la prueba A/B: el embudo de la garganta que se cierra (sc_pellizco de lg_gusano.py) con el astronauta cayendo dentro."""
    import lg_gusano as L
    s, cr = L.begin(3.0, 0.0); [L.funnel(cr, 1000 + dx, 600 + dy, 34, 1.0, .8, L.RED, 760, 380, rings=15) for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (0, 0))]   # trazo más grueso: se lee a 320×180
    L.glow_dot(cr, 1000, 600, 230, L.RED, .75); L.glow_dot(cr, 1040, 330, 70, L.AMB, .95); L.circle(cr, 1040, 330, 11, L.WHITE)
    L.astronaut(cr, 1450, 380, 2.2, -.55, 1, L.AMB, mirror=True); fr = L.finish(s, .25)
    def encima(cr): rotulo(cr, "SE CIERRA", 640, 150, 190, "simulacro", -.03, maxw=1050); flecha(cr, 560, 860, 900, 640, .3, 56)
    return "SIMULACRO_L1_gusano_thumbB", serie(fr, 8, encima)

# ---------- vídeos ya publicados: parten de su miniatura de siempre (marca/miniaturas_antes), sin las letras viejas ----------
def antes(n, borra=(), zona=(0, 0, 1280, 720)):
    """Miniatura original a 1920×1080. borra = [(x0, y0, x1, y1)] en píxeles de 1280×720: letras viejas que se rellenan con lo que hay alrededor. zona = recorte."""
    im = cv2.imread(f"{HERE}/../marca/miniaturas_antes/{n}.jpg"); m = np.zeros(im.shape[:2], np.uint8)
    for x0, y0, x1, y1 in borra: m[y0:y1, x0:x1] = 255
    if borra: im = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
    x0, y0, x1, y1 = zona; return cv2.resize(im[y0:y1, x0:x1], (W, H), interpolation=cv2.INTER_CUBIC)
ETQ = (1034, 22, 1262, 108)                                     # la etiqueta «SIM 0X» antigua
def jupiter():
    def e(cr): rotulo(cr, "SIN SUELO", 640, 165, 180, "simulacro", -.03, maxw=1080); flecha(cr, 1720, 470, 1500, 270, .3, 50)
    return "SIMULACRO_SIM01_jupiter_thumb", serie(antes("SIM01", [(50, 40, 905, 165), ETQ]), 1, e)
def sol():
    def e(cr): rotulo(cr, "NO ES FUEGO", 700, 185, 180, "simulacro", -.03, maxw=1090); flecha(cr, 860, 480, 700, 780, -.3, 54)
    return "SIMULACRO_SIM02_sol_thumb", serie(antes("SIM02", [(110, 34, 1000, 150), (330, 165, 780, 262), ETQ]), 2, e)
def neutrones():
    def e(cr): rotulo(cr, "0:07", 1440, 520, 285, "simulacro", -.03); flecha(cr, 1180, 900, 830, 680, .3, 54)
    return "SIMULACRO_SIM03_neutrones_thumb", serie(antes("SIM03", [(765, 200, 1170, 470)]), 3, e)
def agujero():
    def e(cr): rotulo(cr, "0,15 ms", 1440, 480, 215, "simulacro", -.03, maxw=750); flecha(cr, 1290, 850, 840, 640, .3, 54)
    return "SIMULACRO_SIM04_agujero_negro_thumb", serie(antes("SIM04", [(895, 200, 1235, 450)]), 4, e)
def ton618():
    """El letrero viejo del Sol se tapa girando el propio dibujo: las bandas del disco son círculos con centro en (985, 969)."""
    im = cv2.imread(f"{HERE}/../marca/miniaturas_antes/SIM05.jpg"); gi = cv2.warpAffine(im, cv2.getRotationMatrix2D((985, 969), -14, 1), (1280, 720), borderMode=cv2.BORDER_REFLECT)
    m = np.zeros((720, 1280), np.float32); m[278:414, 112:334] = 1; m[414:452, 185:255] = 1; m = cv2.GaussianBlur(m, (0, 0), 5)[..., None]; m = np.clip(m * 1.6, 0, 1); im = (im * (1 - m) + gi * m).astype(np.uint8)
    fr = cv2.resize(im[240:720, 0:853], (W, H), interpolation=cv2.INTER_CUBIC)
    def e(cr): halo(cr, 495, 420, 70, (255, 236, 150), .9); elipse(cr, 495, 420, 13, 13); plano(cr, (255, 250, 220)); rotulo(cr, "TON 618", 700, 160, 190, "simulacro", -.03); texto(cr, "EL SOL", 270, 760, 120, "simulacro", maxw=470); flecha(cr, 270, 690, 470, 455, .3, 50)
    return "SIMULACRO_SIM05_ton618_thumb", serie(fr, 5, e)
def venus():
    def e(cr): rotulo(cr, "464 °C", 540, 190, 210, "simulacro", -.03); flecha(cr, 720, 480, 1040, 690, -.3, 54)
    return "SIMULACRO_SIM06_venus_thumb", serie(antes("SIM06", [(28, 34, 660, 320), ETQ]), 6, e)
def titan():
    def e(cr): rotulo(cr, "GRAVEDAD 14 %", 730, 180, 165, "simulacro", -.03, maxw=1180); flecha(cr, 640, 560, 930, 690, -.3, 54)
    return "SIMULACRO_SIM07_titan_thumb", serie(antes("SIM07", [(48, 40, 902, 195), ETQ]), 7, e)
def temporada():
    """Los seis sitios de la temporada, cada uno con su propio dibujo."""
    fr = np.zeros((H, W, 3), np.uint8); fr[:] = (36, 14, 30); w, h = 640, 540
    Z = [("SIM01", (330, 190, 970, 730)), ("SIM02", (100, 270, 740, 810)), ("SIM03", (122, 120, 762, 660)), ("SIM04", (150, 110, 790, 650)), ("SIM05", (640, 180, 1280, 720)), ("SIM06", (560, 180, 1200, 720))]
    for i, (n, (x0, y0, x1, y1)) in enumerate(Z):
        im = cv2.imread(f"{HERE}/../marca/miniaturas_antes/{n}.jpg"); im = cv2.copyMakeBorder(im, 0, 100, 0, 0, cv2.BORDER_REFLECT)[y0:y1, x0:x1]; fr[(i // 3) * h:(i // 3) * h + h, (i % 3) * w:(i % 3) * w + w] = cv2.resize(im, (w, h))
    fr = color(fr); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); np.ndarray((H, W, 4), np.uint8, s.get_data())[:] = np.dstack([fr, np.full((H, W), 255, np.uint8)]); s.mark_dirty(); cr = cairo.Context(s)
    for p in ([(w, -20), (w, H + 20)], [(2 * w, -20), (2 * w, H + 20)], [(-20, h), (W + 20, h)]): linea(cr, p, 26); linea(cr, p, 10, AMARILLO)
    rotulo(cr, "6 CAÍDAS", 960, 540, 230, "simulacro", -.03); s.flush()
    return "SIMULACRO_T1_temporada_thumb", cv2.resize(np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(), (1280, 720), interpolation=cv2.INTER_AREA)
TODAS = [gusano, gusano_b, jupiter, sol, neutrones, agujero, ton618, venus, titan, temporada]
if __name__ == "__main__": [guarda(f) for f in TODAS if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]]
