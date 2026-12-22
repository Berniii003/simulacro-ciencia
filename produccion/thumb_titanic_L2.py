"""Miniatura inglesa del Titanic (BILLETE L2): parte de la española, borra sus letras y escribe las inglesas. La latina es igual que la española.
uso: python3 thumb_titanic_L2.py"""
import os
os.environ["FORMAT"] = "16:9"
from vivo_fondos import *
CREMA, SELLO = (232, 196, 120), (217, 52, 37)                    # colores de la miniatura española (RGB)
im = cv2.imread("../videos/BILLETE_L2_titanic_thumb.jpg"); h, w = im.shape[:2]; b, g, r = [im[..., i].astype(int) for i in range(3)]
zona = np.zeros((h, w), bool); zona[55:220] = True; Y, X = np.mgrid[0:h, 0:w]
titulo = zona & ((im.max(2) < 14) | ((r > 140) & (r - b > 45)))
titulo[196:220, 580:642] &= im.max(2)[196:220, 580:642] < 10     # la primera chimenea se queda
m1 = cv2.dilate(cv2.morphologyEx(titulo.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9))), np.ones((9, 9)))
m2 = cv2.dilate((((X - 1075) ** 2 + (Y - 518) ** 2 < 122 ** 2) & (r > 110) & (r - g > 60) & (g - b < 45)).astype(np.uint8), np.ones((7, 7)))
fondo = cv2.inpaint(cv2.resize(im, (w // 4, h // 4), interpolation=cv2.INTER_AREA), cv2.dilate(cv2.resize(m1, (w // 4, h // 4), interpolation=cv2.INTER_NEAREST), np.ones((3, 3))), 9, cv2.INPAINT_TELEA)
fondo = cv2.resize(cv2.GaussianBlur(fondo, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32) + np.random.default_rng(3).normal(0, 1.6, (h, w, 1))
k = cv2.GaussianBlur(m1.astype(np.float32), (0, 0), 1.5)[..., None]; im = np.clip(im * (1 - k) + fondo * k, 0, 255).astype(np.uint8); im = cv2.inpaint(im, m2, 5, cv2.INPAINT_TELEA)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); np.ndarray((H, W, 4), np.uint8, s.get_data())[:] = np.dstack([cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC), np.full((H, W), 255, np.uint8)]); s.mark_dirty(); cr = cairo.Context(s)
def letras(t, x, y, tam, color, borde=0, giro=0.0, maxw=None):
    cr.select_font_face("Archivo Black"); cr.set_font_size(tam); e = cr.text_extents(t)
    if maxw and e[2] > maxw: cr.set_font_size(tam * maxw / e[2]); e = cr.text_extents(t)
    cr.save(); cr.translate(x, y); cr.rotate(giro); cr.move_to(-e[2] / 2 - e[0], -e[3] / 2 - e[1]); cr.text_path(t); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    if borde: cr.set_source_rgb(0, 0, 0); cr.set_line_width(borde); cr.stroke_preserve()
    cr.set_source_rgb(*[c / 255 for c in color]); cr.fill(); cr.restore()
en_ = lambda t: traduce(t, "en")
letras(en_("¿SOBREVIVIRÍAS?"), 960, 238, 190, CREMA, 36, 0, 1850)
letras(en_("3ª"), 1618, 742, 180, SELLO, 0, -.2); letras(en_("CLASE"), 1632, 878, 58, SELLO, 0, -.2)
s.flush(); ruta = "../videos/BILLETE_L2_titanic_thumb_en.jpg"
cv2.imwrite(ruta, cv2.resize(np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(), (1280, 720), interpolation=cv2.INTER_AREA), [1, 93]); print(ruta)
