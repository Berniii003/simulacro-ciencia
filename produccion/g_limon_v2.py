"""Short G9 con el final nuevo: anuncia el de los diamantes y los bombones (Amberes, 2007) en vez del robo de 2003. Todo lo demás es g_limon.py. Se monta con final_nuevo.py."""
from g_limon import *
from g_limon import PLANOS as _P, CLAVE as _C
NAME = "G9_limon_v2"; CLAVE = _C | {"BOMBONES": "a", "DIAMANTES": "a", "ROBA": "r"}
def n_bombon(cr, t, d):
    rays(cr, (112, 58, 66), (128, 72, 80), t); [joya(cr, 130 + 205 * i, 420 + (t * 520 + 170 * i) % 420, .9, .4 * math.sin(t * 3 + i)) for i in range(5)]
    bombones(cr, 540, 900, 1.55 * back(t / .22), .03 * math.sin(t * 6), tuple(i for i in (4, 0, 2) if t > .45 + .18 * (4, 0, 2).index(i)))
    for q in (-1, 1): limb(cr, (540 + q * 700, 1420), (540 + q * 520, 1290), (540 + q * 400, 1090), 92, (48, 44, 54)); ell(cr, 540 + q * 396, 1080, 62, 56); ink(cr, WHITE, 10)
PLANOS = {**_P, "sigue": [(None, n_sus, "pop ding@.2"), ("roba", n_bombon, "whoosh ding@.45 ding@.63 ding@.81")]}
