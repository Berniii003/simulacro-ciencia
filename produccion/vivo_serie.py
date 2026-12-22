"""Miniaturas de SERIE de SIMULACRO para vídeos que NO están hechos con el estilo VIVO (SIM 01–08).
Mismo rótulo, flecha, número y color que las miniaturas nuevas, pero el dibujo es el del propio vídeo: nunca un personaje ni una escena que no salga en él.
uso: python3 vivo_serie.py [función…]  → videos/<nombre>.jpg"""
import os, sys
os.environ["FORMAT"] = "16:9"
from vivo_fondos import *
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
    nombre, im = fn(); r = f"{SAL}{nombre}.jpg"; cv2.imwrite(r, im, [1, 93]); print(r, os.path.getsize(r) // 1024, "KB")

def gusano():
    """SIM 08. La esfera, Saturno y los dos astronautas (el del presente, visera ámbar; el del pasado, visera cian) son los de lg_gusano.py."""
    import lg_gusano as L
    s, cr = L.begin(3.0); L.saturn(cr, 250, 905, 150); L.wsphere(cr, 1080, 560, 400, 2.0, inner_rot=.5)
    L.astronaut(cr, 470, 500, 2.3, .12, 1, L.AMB); L.astronaut(cr, 1500, 640, 2.0, .1, 1, L.CYAN, mirror=True); fr = L.finish(s, .18)
    def encima(cr): rotulo(cr, "-1 AÑO", 1060, 170, 175, "simulacro", -.03); flecha(cr, 1130, 1010, 1390, 800, -.3, 54)
    return "SIMULACRO_L1_gusano_thumb", serie(fr, 8, encima)

# ---------- vídeos ya publicados: parten de su miniatura de siempre (marca/miniaturas_antes), sin las letras viejas ----------
def antes(n, borra=(), zona=(0, 0, 1280, 720)):
    """Miniatura original a 1920×1080. borra = [(x0, y0, x1, y1)] en píxeles de 1280×720: letras viejas que se rellenan con lo que hay alrededor. zona = recorte."""
    im = cv2.imread(f"{HERE}/../marca/miniaturas_antes/{n}.jpg"); m = np.zeros(im.shape[:2], np.uint8)
    for x0, y0, x1, y1 in borra: m[y0:y1, x0:x1] = 255
    if borra: im = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
    x0, y0, x1, y1 = zona; return cv2.resize(im[y0:y1, x0:x1], (W, H), interpolation=cv2.INTER_CUBIC)
ETQ = (1034, 22, 1262, 108)                                     # la etiqueta «SIM 0X» antigua
def jupiter():
    def e(cr): rotulo(cr, "SIN SUELO", 640, 165, 180, "simulacro", -.03); flecha(cr, 1720, 470, 1500, 270, .3, 50)
    return "SIMULACRO_SIM01_jupiter_thumb", serie(antes("SIM01", [(50, 40, 905, 165), ETQ]), 1, e)
def sol():
    def e(cr): rotulo(cr, "NO ES FUEGO", 700, 190, 180, "simulacro", -.03); flecha(cr, 860, 480, 700, 780, -.3, 54)
    return "SIMULACRO_SIM02_sol_thumb", serie(antes("SIM02", [(110, 34, 1000, 260), ETQ]), 2, e)
def neutrones():
    def e(cr): rotulo(cr, "0:07", 1440, 520, 285, "simulacro", -.03); flecha(cr, 1180, 900, 830, 680, .3, 54)
    return "SIMULACRO_SIM03_neutrones_thumb", serie(antes("SIM03", [(765, 200, 1170, 470)]), 3, e)
def agujero():
    def e(cr): rotulo(cr, "0,15 ms", 1420, 480, 215, "simulacro", -.03); flecha(cr, 1290, 850, 840, 640, .3, 54)
    return "SIMULACRO_SIM04_agujero_negro_thumb", serie(antes("SIM04", [(895, 200, 1235, 450)]), 4, e)
def ton618():
    def e(cr): rotulo(cr, "TON 618", 640, 150, 170, "simulacro", -.03); texto(cr, "EL SOL", 250, 640, 88, "simulacro"); flecha(cr, 250, 590, 470, 440, .3, 40)
    return "SIMULACRO_SIM05_ton618_thumb", serie(antes("SIM05", [(120, 285, 325, 412)], (0, 240, 853, 720)), 5, e)
def venus():
    def e(cr): rotulo(cr, "464 °C", 540, 190, 210, "simulacro", -.03); flecha(cr, 720, 480, 1040, 690, -.3, 54)
    return "SIMULACRO_SIM06_venus_thumb", serie(antes("SIM06", [(28, 34, 660, 320), ETQ]), 6, e)
def titan():
    def e(cr): rotulo(cr, "GRAVEDAD 14 %", 690, 175, 165, "simulacro", -.03); flecha(cr, 640, 560, 930, 690, -.3, 54)
    return "SIMULACRO_SIM07_titan_thumb", serie(antes("SIM07", [(48, 40, 902, 195), ETQ]), 7, e)
TODAS = [gusano, jupiter, sol, neutrones, agujero, ton618, venus, titan]
if __name__ == "__main__": [guarda(f) for f in TODAS if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]]
