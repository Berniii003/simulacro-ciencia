"""Miniatura B del Titanic (BILLETE L2) para la prueba A/B: el bote nº 7, el primero, bajando de noche casi vacío (sc_siete de lg_titanic.py: 27 personas en 65 plazas).
Mismo dibujo del vídeo (grabado), rótulo de tabla de madera de BILLETE SOLO IDA y flecha amarilla a los asientos vacíos.
uso: python3 thumb_titanic_L2b.py  → videos/BILLETE_L2_titanic_thumbB.jpg y _en.jpg"""
import os
os.environ["FORMAT"] = "16:9"
from vivo_fondos import *
from vivo_thumb import idiomas
import lg_titanic as T

def dibujo():
    sf, cr = T.begin(0.95); T.stars(cr, 3.0, 0.8)
    T.glow_dot(cr, 1250, 600, 600, (255, 196, 120), 0.22)                                    # luz del farol sobre el bote
    cr.rectangle(0, 0, 640, H); cr.set_source_rgb(*T.rgb((24, 22, 20))); cr.fill()            # costado del barco
    for r_ in range(7):
        for k in range(8): T.circle(cr, 50 + k * 76, 120 + r_ * 112, 10, (255, 220, 140), 0.9)
    cr.rectangle(0, 0, 640, 70); cr.set_source_rgb(*T.rgb((200, 190, 170))); cr.fill()
    cx, cy, e = 1200, 640, 4.0
    for x in (cx - 95 * e, cx + 95 * e): cr.move_to(x, 0); cr.line_to(x, cy - 30 * e); cr.set_source_rgba(.9, .85, .75, .85); cr.set_line_width(6); cr.stroke()   # cabos del pescante
    T.lifeboat(cr, cx, cy, e, 0, 12, 0.0, lantern=True, t=1.0)
    for k in range(12):                                                                      # 12 asientos: solo 3 ocupados
        px = cx + (-96 + k * 192 / 11) * e
        if k in (1, 2, 4): T.person_icon(cr, px, cy - 26 * e, 2.3, (60, 30, 26)); T.circle(cr, px, cy - 26 * e - 58, 18, (232, 196, 150))
        else: cr.rectangle(px - 22, cy - 22 * e - 4, 44, 12); cr.set_source_rgb(*T.rgb((130, 90, 60))); cr.fill()
    T.sea(cr, 860, 3.0, 1.0)
    return T.finish(sf, 0.3)

def b():
    fr = dibujo(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    np.ndarray((H, W, 4), np.uint8, s.get_data())[:] = np.dstack([fr, np.full((H, W), 255, np.uint8)]); s.mark_dirty(); cr = cairo.Context(s)
    rotulo(cr, "MEDIO VACÍO", 1220, 170, 180, "billete", -.03, maxw=1250)
    flecha(cr, 1060, 1010, 1520, 610, -.3, 58)
    s.flush(); return cv2.resize(np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(), (1280, 720), interpolation=cv2.INTER_AREA)

if __name__ == "__main__": idiomas(b, HERE + "/../videos/BILLETE_L2_titanic_thumbB.jpg")
