"""Short G6 con el final nuevo: anuncia el poema del Banco Río en vez de Amberes. Todo lo demás es g_gardner.py. Se monta con final_nuevo.py."""
from g_gardner import *
from g_gardner import PLANOS as _P, CLAVE as _C
from g_poema import poema
NAME = "G6_gardner_v2"; CLAVE = _C | {"POEMA": "a", "ACABA": "r"}
def g_poema(cr, t, d):
    room(cr, (92, 104, 116), (80, 76, 78), 1190); caja_fuerte(cr, 385, 860, 1.05, ease(t / .3), t); k = ease((t - .12) / .4)
    poema(cr, lerp(350, 690, k), 1330, lerp(.45, 1.02, k), t, .05 * math.sin(t * 5), "sonrisa", (-.2, 0), walk=t * 9 if t < .55 else None); boom(cr, "¡TACHÁN!", 560, 340, 130, t - .3)
PLANOS = {**_P, "sigue": [(None, g_sus, "whoosh pop@.15"), ("acaba", g_poema, "clac ding@.3")]}
