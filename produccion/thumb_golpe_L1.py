"""Miniatura del largo L1 (Banco Río), en español y en inglés. uso: python3 thumb_golpe_L1.py"""
import os
os.environ["FORMAT"] = "16:9"
import numpy as np, cv2
from gl_bancorio import *
from rotulos import traduce
from vivo_thumb import idiomas, IDIOMA
def dibuja():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(s)
    bg(cr, (240, 150, 70)); banco(cr, 960, 420, .72)
    for x, f in ((170, False), (520, False), (1400, True), (1750, True)): patrulla(cr, x, 436, 1.0, .1, f)
    for x in (350, 1570): toon(cr, x, 440, .62, x > 960, t=0, expr="enfado", look=(1, .8), hr=(170, -260), **POLI)
    cr.rectangle(-W, 430, 3 * W, 700); ink(cr, TIERRA, 14); cr.rectangle(-W, 430, 3 * W, 40); ink(cr, ASF, 12)
    rr(cr, -100, 520, 2120, 900, 60); ink(cr, (38, 40, 46), 16); cr.rectangle(-W, 930, 3 * W, 300); ink(cr, (60, 150, 175), 12); [line(cr, [(x, 985 + 40 * (i % 2)), (x + 170, 985 + 40 * (i % 2))], 10, (150, 215, 225)) for i, x in enumerate(range(40, 1900, 260))]
    gomon(cr, 1330, 925, 1.32, 0, 2, ((-200, {**ING, "expr": "feliz"}), (200, {**VIT, "expr": "malo", "sombrero": "bombin"})))
    text(cr, traduce("19", IDIOMA[0]), 400, 690, 330, "Anton", GOLD, 26, rot=-.03); text(cr, traduce("MILLONES", IDIOMA[0]), 400, 910, 190, "Anton", WHITE, 24, rot=-.03, maxw=720)
    return cv2.resize(np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(), (1280, 720), interpolation=cv2.INTER_AREA)
idiomas(dibuja, "../videos/GOLPE_L1_bancorio_thumb.jpg")
