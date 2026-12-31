"""Miniatura B de CUERPO L3 (naufragio) para la prueba A/B: un vaso de agua de mar gigante lleno de sal con mala idea frente a ti en la balsa: «MÁS SED».
Frente a la original «DÍA 43» (tiburón bajo la balsa): otra imagen protagonista y otras palabras. Estilo «una sola escena» de vivo_thumb_c.py.
uso: python3 thumb_naufrago_L3b.py  → videos/CUERPO_L3_naufrago_thumbB.jpg y _en.jpg"""
import os
os.environ["FORMAT"] = "16:9"
from vivo_thumb_c import *

def naufrago_b(cr):
    import lg_naufrago as m
    m.cielo(cr, "dia", 640); rayos(cr, 700, 520, AMARILLO, .3, 22, .1); halo(cr, 700, 560, 640, (150, 240, 255), .8)
    m.balsa(cr, 1500, 900, .86, 0, .05, False, lambda c: m.yo(c, 0, "panico", (-.9, -.2), x=0, y=150, e=1.15, mi=(-215, -480), md=(215, -480)))
    gotas(cr, 1250, 330, n=4, e=1.6)
    agua(cr, 780, (40, 190, 230), (10, 30, 110))
    X = 700
    m.vaso(cr, X, 1060, 3.0, .88, (30, 160, 190), None, 0)
    [m.grano(cr, X + x, y, e, 0, q, g) for x, y, e, q, g in ((-120, 975, 1.15, "enfado", -.1), (0, 985, 1.15, "picaro", .06), (120, 975, 1.15, "enfado", .12), (-60, 870, 1.1, "picaro", .1), (62, 872, 1.1, "enfado", -.1), (0, 765, 1.05, "picaro", 0))]
    ojos(cr, X, 470, 70, "picaro", (.8, 0), 0, (30, 160, 190)); boca(cr, X, 590, 60, "picaro", 0)
    rotulo(cr, "MÁS SED", 1450, 130, 210, "cuerpo", .04, maxw=820)
    return "CUERPO_L3_naufrago_thumbB"

if __name__ == "__main__": guarda(naufrago_b)
