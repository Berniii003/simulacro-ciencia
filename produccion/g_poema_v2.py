"""Short G7 con el final nuevo: anuncia al ladrón del flotador (Monroe) en vez de Amberes. Todo lo demás es g_poema.py. Se monta con final_nuevo.py."""
from g_poema import *
from g_poema import PLANOS as _P, CLAVE as _C
from g_flotador import arroyo
NAME = "G7_poema_v2"; CLAVE = _C | {"FLOTADOR": "a", "ESCAPA": "r"}
def n_flota(cr, t, d):
    arroyo(cr, t, 860, 2.4); x = lerp(330, 640, ease(t / 1.6)); y = 1120; [billete(cr, x - 330 - 90 * i, 800 + 70 * math.sin(t * 6 + i * 2), .8, t * 3 + i, sim="$") for i in range(3)]
    flotador(cr, x, y, 1.45, t, "detras"); ladron(cr, x, y + 200, 1.2, t=t, piernas=False, look=(1, 0), expr="malo", hl=(-230, -300), hr=(230, -330 + 50 * math.sin(t * 9))); flotador(cr, x, y, 1.45, t, "delante")
    boom(cr, "¡CHOF!", 800, 400, 150, t - .15, BONE, NAVY)
PLANOS = {**_P, "sigue": [(None, n_sus, "pop ding@.2"), ("escapa", n_flota, "whoosh boing@.15")]}
