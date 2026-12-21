"""Escenas del Short B3 (BILLETE SOLO IDA): ¿sobrevivirías a la peste negra en 1348?
Estilo: grabado histórico sepia con tramas de tinta y acentos rojos (piezas de sh_pompeya y sh_pirata). Nada gore."""
import os, math, numpy as np
import vert
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, rgb
from canales import CANALES
from sh_pompeya import INK, RED, GOLD, mix, fin, bg, hatch, cam, figure, label, frame_border, house
from sh_pirata import waves, ship, rat, coin, candle, parchment

C = CANALES["billete"]
PREFIX = C["PREFIX"]
NAME = "B3_peste"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/B3_peste_voz.json"
HOOK = "¿SOBREVIVIRÍAS A LA PESTE NEGRA EN 1348?"
ACCENT = ("PESTE", "NEGRA", "1348?", "SICILIA", "MÁS", "FIEBRE", "BULTOS", "NEGROS", "CINCO", "MUERTO.", "SEIS", "DIEZ",
          "COMETA.", "REZAR.", "AZOTAN", "ASESINO", "PULGAS", "RATAS", "TOS.", "TERCIO", "MITAD", "REYES", "ALFONSO",
          "SUELDO", "BOCCACCIO", "HUIRÍAS", "QUEDARÍAS?", "CONTESTAR…")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 41.0
SFX = {"bultos": "hit", "dias": "boom", "giro": "hit", "pulga": "whoosh", "europa": "boom", "rey": "hit", "final": "whoosh"}

vert.AMBER = C["ACCENT"]
vert.CYAN = (226, 92, 70)

def cue(s, i): return s["cues"][i] if len(s["cues"]) > i else 99

def big(cr, text, x, y, size, col=INK, a=1.0, stroke=None):
    cr.select_font_face("Serif", 0, 1); cr.set_font_size(size)
    xb, yb, ew, eh, _, _ = cr.text_extents(text)
    cr.move_to(x - ew / 2 - xb, y + eh / 2); cr.text_path(text)
    if stroke:
        cr.set_source_rgba(*rgb(stroke), a); cr.set_line_width(size * 0.1); cr.stroke_preserve()
    cr.set_source_rgba(*rgb(col), a); cr.fill()

# ---------- piezas ----------
def person(cr, x, top, s=1.0, robe=(120, 92, 66), hood=False, a=1.0, lean=0.0):
    """Figura medieval de grabado, de frente. top = coronilla; alto ≈ 600*s."""
    cr.save(); cr.translate(x, top); cr.rotate(lean); cr.scale(s, s)
    # túnica
    cr.move_to(-70, 130); cr.curve_to(-110, 300, -150, 520, -160, 600); cr.line_to(160, 600)
    cr.curve_to(150, 520, 110, 300, 70, 130); cr.close_path()
    cr.set_source_rgba(*rgb(robe), a); cr.fill_preserve()
    cr.save(); cr.clip(); hatch(cr, -170, 120, 170, 610, 12, 1.2, 0.3 * a); cr.restore()
    cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(5); cr.stroke()
    # brazos
    for sg in (-1, 1):
        cr.move_to(sg * 70, 150); cr.curve_to(sg * 120, 250, sg * 125, 330, sg * 110, 400)
        cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(40); cr.stroke()
        cr.move_to(sg * 70, 150); cr.curve_to(sg * 120, 250, sg * 125, 330, sg * 110, 400)
        cr.set_source_rgba(*rgb(robe), a); cr.set_line_width(30); cr.stroke()
    # cabeza
    circle(cr, 0, 70, 62, (232, 210, 170), a)
    cr.arc(0, 70, 62, 0, 6.283); cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(5); cr.stroke()
    if hood:
        cr.move_to(-80, 140); cr.curve_to(-90, -20, 90, -20, 80, 140); cr.curve_to(50, 60, -50, 60, -80, 140)
        cr.set_source_rgba(*rgb(robe), a); cr.fill_preserve(); cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(4); cr.stroke()
    circle(cr, -22, 66, 6, INK, a); circle(cr, 22, 66, 6, INK, a)
    cr.restore()

def flea(cr, x, y, s=1.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.rotate(-0.3); cr.scale(1.0, 0.7); circle(cr, 0, 0, 90, (110, 70, 40)); cr.restore()
    cr.save(); cr.rotate(-0.3); cr.scale(1.0, 0.7); cr.arc(0, 0, 90, 0, 6.283); cr.restore()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(6); cr.stroke()
    cr.save(); cr.rotate(-0.3); cr.scale(1.0, 0.7); cr.arc(0, 0, 90, 0, 6.283); cr.restore(); cr.save(); cr.clip()
    hatch(cr, -100, -100, 100, 100, 10, 0.6, 0.4); cr.restore()
    circle(cr, 92, -30, 30, (100, 64, 36)); circle(cr, 102, -38, 6, INK)
    cr.move_to(118, -20); cr.line_to(150, 10); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(6); cr.stroke()
    kick = math.sin(t * 8)
    for i, (x0, l) in enumerate(((-50, 120), (0, 110), (50, 100))):
        cr.move_to(x0, 40); cr.line_to(x0 - 30 - (20 * kick if i == 0 else 0), 40 + l * 0.6)
        cr.line_to(x0 - 60 - (40 * kick if i == 0 else 0), 40 + l)
        cr.set_line_width(8); cr.stroke()
    cr.restore()

def bacteria(cr, x, y, ang, s=1.0, a=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(s, s)
    rrect(cr, -36, -14, 72, 28, 14); cr.set_source_rgba(*rgb(RED), a); cr.fill_preserve()
    cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(3); cr.stroke()
    circle(cr, -20, 0, 6, (120, 20, 20), a); circle(cr, 20, 0, 6, (120, 20, 20), a)
    cr.restore()

def cross_door(cr, x, y, w=150, h=260, a=1.0):
    """Puerta marcada con la cruz roja de las casas apestadas."""
    cr.rectangle(x - w / 2, y - h, w, h); cr.set_source_rgba(*rgb((96, 66, 40)), a); cr.fill_preserve()
    cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(4); cr.stroke()
    cr.move_to(x, y - h + 40); cr.line_to(x, y - 40); cr.move_to(x - 45, y - h / 2 - 20); cr.line_to(x + 45, y - h / 2 - 20)
    cr.set_source_rgba(*rgb(RED), a); cr.set_line_width(16); cr.stroke()

def city(cr, base=1240, night=0.0):
    xs = [(20, 160, 200), (190, 140, 160), (340, 200, 240), (550, 130, 170), (690, 180, 210), (880, 170, 180)]
    for x, w, h in xs:
        house(cr, x, base - h, w, h, night)
    # torre de campanario
    cr.rectangle(470, base - 420, 90, 420); cr.set_source_rgb(*rgb(mix((214, 192, 150), (50, 42, 36), night))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    cr.move_to(460, base - 420); cr.line_to(515, base - 520); cr.line_to(570, base - 420); cr.close_path()
    cr.set_source_rgb(*rgb(RED)); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.stroke()
    cr.rectangle(0, base, W, H - base); cr.set_source_rgb(*rgb(mix((190, 160, 112), (40, 34, 30), night))); cr.fill()
    cr.move_to(0, base); cr.line_to(W, base); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()

def map_europe(cr, k, t):
    """Mapa esquemático de Europa con la mancha que avanza (k 0..1)."""
    land = [(150, 1180), (120, 980), (200, 900), (170, 800), (260, 700), (330, 560), (430, 520), (520, 600),
            (600, 520), (700, 450), (820, 470), (930, 560), (950, 760), (900, 960), (800, 1040), (700, 1000),
            (640, 1100), (560, 1050), (500, 1160), (420, 1080), (330, 1200), (240, 1160)]
    cr.move_to(*land[0])
    for p in land[1:]: cr.line_to(*p)
    cr.close_path(); cr.set_source_rgb(*rgb((214, 190, 140))); cr.fill_preserve()
    cr.save(); cr.clip(); hatch(cr, 100, 440, 980, 1220, 14, 0.8, 0.22)
    # la peste avanza desde Sicilia (abajo) hacia el norte
    r = 60 + k * 900
    glow_dot(cr, 600, 1150, r * 1.1, (150, 30, 20), 0.5)
    cr.arc(600, 1150, r, 0, 6.283); cr.set_source_rgba(*rgb(RED), 0.45); cr.fill()
    cr.restore()
    cr.move_to(*land[0])
    for p in land[1:]: cr.line_to(*p)
    cr.close_path(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(5); cr.stroke()

# ---------- escenas ----------
def sc_hook(t, lt, s):
    s_, cr = surf(); bg(cr, 0.35)
    cr.save(); cam(cr, 1.05 + 0.02 * lt, 540, 1100)
    city(cr, 1300, 0.35)
    cross_door(cr, 540, 1300, 130, 230)
    cr.restore()
    for i in range(3):
        rat(cr, (100 + i * 300 + lt * 120) % (W + 100) - 50, 1360 + i * 30, 1.4, 1, t + i)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_barcos(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (214, 160, 110), (236, 210, 160))
    glow_dot(cr, 820, 760, 260, (255, 220, 150), 0.6)
    cr.save(); cam(cr, 1.0 + 0.02 * lt, 540, 1000)
    # puerto de Mesina
    for x, w, h in ((620, 140, 160), (760, 150, 200), (910, 160, 150)):
        house(cr, x, 1050 - h, w, h)
    waves(cr, 1040, t, n=3, amp=10)
    ship(cr, lerp(160, 360, ease(min(1, lt / 4))), 1100, 0.55, t, flag=False)
    ship(cr, lerp(-60, 120, ease(min(1, lt / 4))), 1180, 0.42, t + 1, flag=False)
    waves(cr, 1200, t + 1, n=2, amp=14)
    cr.restore()
    # ratas bajando por la amarra
    k = ramp(lt, 2.0, 4.5)
    if k > 0:
        cr.move_to(480, 1080); cr.line_to(700, 1150); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
        for i in range(3):
            u = (k * 1.5 - i * 0.3)
            if 0 < u < 1: rat(cr, lerp(480, 700, u), lerp(1068, 1138, u), 0.9, 1, t + i)
    label(cr, "SICILIA · OTOÑO DE 1347", 1560, RED, ramp(lt, 0.5, 0.9), 44)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_bultos(t, lt, s):
    s_, cr = surf(); bg(cr, 0.2, glowred=0.5 * ramp(lt, 0, 1.5))
    shiver = math.sin(t * 40) * 4 * ramp(lt, 0.2, 1.0)
    person(cr, 540 + shiver, 520, 1.25, robe=(200, 180, 150))
    # ondas de fiebre
    for i in range(4):
        ph = (t * 0.8 + i / 4) % 1
        cr.arc(540, 620, 100 + ph * 260, 3.6, 5.8); cr.set_source_rgba(*rgb(RED), 0.6 * (1 - ph)); cr.set_line_width(8); cr.stroke()
    c1 = cue(s, 1) if len(s["cues"]) > 1 else 1.6
    k = ramp(lt, 1.6, 2.4)
    for (x, y) in ((440, 720), (640, 720), (490, 1010), (590, 1010)):
        circle(cr, x, y, 22 * k, (40, 26, 20)); cr.arc(x, y, 36 * k, 0, 6.283)
        cr.set_source_rgba(*rgb(RED), k); cr.set_line_width(6); cr.stroke()
    label(cr, "FIEBRE", 1500, RED, ramp(lt, 0.3, 0.7) * (1 - ramp(lt, 1.6, 1.8)), 50)
    label(cr, "BUBONES: GANGLIOS HINCHADOS", 1560, GOLD, ramp(lt, 2.0, 2.4), 40)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_dias(t, lt, s):
    s_, cr = surf(); bg(cr, 0.55)
    for i in range(5):
        x = 170 + i * 185
        lit = 1.0 - ramp(lt, 0.4 + i * 0.5, 0.7 + i * 0.5)
        candle(cr, x, 1100, lit, t + i)
        big(cr, f"DÍA {i + 1}", x, 1170, 34, (236, 220, 180), 1, INK)
    label(cr, "3 A 5 DÍAS", 1560, RED, ramp(lt, 0.3, 0.7), 54)
    frame_border(cr)
    return fin(s_, 0.35)

def sc_florencia(t, lt, s):
    s_, cr = surf(); bg(cr, 0.25)
    city(cr, 760, 0.25)
    k = ramp(lt, 0.6, 3.0)
    for i in range(10):
        x = 120 + i * 93; dead = i < 6 and k * 6 > i
        a = 0.25 if dead else 1.0
        person(cr, x, 880, 0.34, robe=(150, 110, 80) if not dead else (120, 110, 100), a=a)
        if dead:
            cr.move_to(x - 40, 900); cr.line_to(x + 40, 1100); cr.move_to(x + 40, 900); cr.line_to(x - 40, 1100)
            cr.set_source_rgba(*rgb(RED), 0.9); cr.set_line_width(9); cr.stroke()
    label(cr, "FLORENCIA: 6 DE CADA 10", 1560, RED, ramp(lt, 0.5, 0.9), 44)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_medicos(t, lt, s):
    s_, cr = surf(); bg(cr, 0.15)
    # nubes de aire podrido verdoso
    for i in range(10):
        a = t * 0.4 + i
        glow_dot(cr, 540 + math.cos(a) * 340, 760 + math.sin(a * 1.3) * 180, 170, (110, 120, 60), 0.35)
    person(cr, 540, 760, 0.95, robe=(70, 50, 40), hood=True)
    # libro abierto
    cr.save(); cr.translate(540, 1110)
    for sg in (-1, 1):
        cr.move_to(0, 0); cr.curve_to(sg * 60, -20, sg * 120, -20, sg * 170, 0); cr.line_to(sg * 170, 90)
        cr.curve_to(sg * 120, 70, sg * 60, 70, 0, 90); cr.close_path()
        cr.set_source_rgb(*rgb((240, 226, 190))); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    cr.restore()
    c1 = cue(s, 1)
    if lt > c1:
        q = ramp(lt, c1, c1 + 0.6)
        x = lerp(-100, 900, (lt - c1) / 2.5); y = lerp(560, 480, (lt - c1) / 2.5)
        cr.move_to(x, y); cr.line_to(x - 260, y + 60); cr.set_source_rgba(*rgb(GOLD), 0.8 * q); cr.set_line_width(14); cr.stroke()
        glow_dot(cr, x, y, 80, (255, 230, 160), q); circle(cr, x, y, 18, (255, 240, 200), q)
    label(cr, "AIRE «CORRUPTO»", 1560, RED, ramp(lt, 0.4, 0.8), 48)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_remedios(t, lt, s):
    s_, cr = surf(); bg(cr, 0.3)
    # brasero con humo de hierbas
    cr.move_to(380, 1100); cr.line_to(700, 1100); cr.line_to(640, 1200); cr.line_to(440, 1200); cr.close_path()
    cr.set_source_rgb(*rgb((70, 60, 50))); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    glow_dot(cr, 540, 1080, 180, (250, 150, 60), 0.6)
    for i in range(14):
        ph = (t * 0.35 + i / 14) % 1
        circle(cr, 540 + 60 * math.sin(ph * 8 + i), 1060 - ph * 520, 30 + ph * 60, (150, 140, 120), 0.4 * (1 - ph))
    # ramillete de flores
    k = ramp(lt, 1.2, 1.8)
    for i in range(6):
        a = -1.2 + i * 0.5
        x = 820 + math.cos(a) * 70 * k; y = 760 + math.sin(a) * 70 * k
        cr.move_to(820, 900); cr.line_to(x, y); cr.set_source_rgba(*rgb((80, 100, 50)), k); cr.set_line_width(5); cr.stroke()
        circle(cr, x, y, 22 * k, RED if i % 2 else GOLD, k)
    # manos rezando
    q = ramp(lt, 2.8, 3.3)
    cr.save(); cr.translate(250, 860)
    for sg in (-1, 1):
        cr.move_to(0, -120); cr.curve_to(sg * 50, -80, sg * 60, 40, sg * 40, 120); cr.line_to(0, 120); cr.close_path()
        cr.set_source_rgba(*rgb((232, 210, 170)), q); cr.fill_preserve(); cr.set_source_rgba(*rgb(INK), q); cr.set_line_width(5); cr.stroke()
    cr.restore()
    label(cr, "HIERBAS · FLORES · REZOS", 1560, GOLD, ramp(lt, 0.4, 0.8), 44)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_flagelantes(t, lt, s):
    s_, cr = surf(); bg(cr, 0.45)
    city(cr, 1000, 0.45)
    for i in range(6):
        x = (i * 200 + lt * 70) % (W + 300) - 150
        bob = abs(math.sin(t * 3 + i)) * 10
        person(cr, x, 820 - bob, 0.45, robe=(60, 44, 36), hood=True)
        # látigo
        sw = math.sin(t * 5 + i * 1.3)
        cr.move_to(x + 50, 960); cr.curve_to(x + 100, 900 - 40 * sw, x + 130, 880, x + 120 + 40 * sw, 840)
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    # cruz procesional
    xc = (lt * 70 + 900) % (W + 300) - 150
    cr.move_to(xc, 1000); cr.line_to(xc, 640); cr.move_to(xc - 50, 700); cr.line_to(xc + 50, 700)
    cr.set_source_rgb(*rgb(RED)); cr.set_line_width(14); cr.stroke()
    label(cr, "FLAGELANTES", 1560, RED, ramp(lt, 0.4, 0.8), 50)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_giro(t, lt, s):
    s_, cr = surf(); bg(cr, 0.65)
    for i in range(8):
        a = t * 0.4 + i
        glow_dot(cr, 540 + math.cos(a) * 300, 860 + math.sin(a * 1.3) * 200, 160, (110, 120, 60), 0.3 * (1 - ramp(lt, 0.3, 1.5)))
    k = ramp(lt, 0.5, 1.0)
    big(cr, "NO ERA", 540, 760, 110, (236, 220, 180), 1, INK)
    big(cr, "EL AIRE", 540, 900, 110, (236, 220, 180), 1, INK)
    cr.move_to(240, 940); cr.line_to(840, 720); cr.set_source_rgba(*rgb(RED), k); cr.set_line_width(20); cr.stroke()
    frame_border(cr)
    return fin(s_, 0.35)

def sc_pulga(t, lt, s):
    s_, cr = surf(); bg(cr, 0.2); c1 = cue(s, 1)
    if lt < c1:
        z = lerp(1.0, 1.3, ease(min(1, lt / c1)))
        cr.save(); cam(cr, z, 540, 900)
        rat(cr, 560, 1100, 6.0, 1, t)
        flea(cr, 600, 760, 1.4 + 0.4 * ramp(lt, 0.5, 2.0), t)
        rng = np.random.default_rng(4)
        for i in range(10):
            bacteria(cr, 600 + rng.normal() * 140, 760 + rng.normal() * 80, rng.random() * 3 + t * 0.3, 0.9, ramp(lt, 1.5, 2.2))
        cr.restore()
        label(cr, "YERSINIA PESTIS", 1560, RED, ramp(lt, 1.8, 2.2), 50)
    else:
        lt2 = lt - c1
        person(cr, 260, 700, 0.75, robe=(140, 100, 70))
        person(cr, 820, 700, 0.75, robe=(110, 90, 70))
        for i in range(14):
            ph = (lt2 * 0.7 + i / 14) % 1
            x = lerp(330, 760, ph); y = 790 + math.sin(ph * 3.14) * -60 + (i % 3 - 1) * 30
            bacteria(cr, x, y, ph * 6, 0.6, math.sin(ph * 3.14))
        label(cr, "DE PERSONA A PERSONA", 1560, RED, ramp(lt2, 0.3, 0.7), 46)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_europa(t, lt, s):
    s_, cr = surf(); bg(cr, 0.1)
    k = ramp(lt, 0.2, 3.5)
    cr.save(); cr.translate(540, 1020); cr.scale(0.85, 0.85); cr.translate(-540, -760)
    map_europe(cr, k, t)
    cr.restore()
    yr = int(lerp(1347, 1351, k))
    big(cr, str(yr), 540, 560, 90, RED, 1, (236, 220, 180))
    label(cr, "1/3 A 1/2 DE EUROPA", 1560, RED, ramp(lt, 1.5, 1.9), 48)
    frame_border(cr)
    return fin(s_, 0.3)

def crown(cr, x, y, s=1.0, a=1.0, tilt=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(tilt); cr.scale(s, s)
    cr.move_to(-150, 80); cr.line_to(-170, -80); cr.line_to(-90, 0); cr.line_to(0, -110); cr.line_to(90, 0)
    cr.line_to(170, -80); cr.line_to(150, 80); cr.close_path()
    cr.set_source_rgba(*rgb(GOLD), a); cr.fill_preserve(); cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(6); cr.stroke()
    for xx in (-90, 0, 90): circle(cr, xx, 40, 16, RED, a)
    cr.restore()

def sc_rey(t, lt, s):
    s_, cr = surf(); bg(cr, 0.3)
    k = ramp(lt, 1.8, 3.2)
    y = lerp(780, 1060, ease(k)); tilt = lerp(0, 1.2, k)
    # cojín / suelo
    cr.rectangle(0, 1140, W, 30); cr.set_source_rgb(*rgb(INK)); cr.fill()
    crown(cr, 540, y, 1.4, 1.0, tilt)
    big(cr, "ALFONSO XI", 540, 520, 80, INK, ramp(lt, 0.4, 0.8), (236, 220, 180))
    label(cr, "REY DE CASTILLA · 1350", 1560, RED, ramp(lt, 0.8, 1.2), 44)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_salarios(t, lt, s):
    s_, cr = surf(); bg(cr, 0.05)
    # campo con pocos trabajadores y monedas que caen
    cr.rectangle(0, 1080, W, 400); cr.set_source_rgb(*rgb((200, 170, 100))); cr.fill()
    cr.save(); cr.rectangle(0, 1080, W, 400); cr.clip(); hatch(cr, 0, 1080, W, 1480, 18, 1.5, 0.3); cr.restore()
    person(cr, 200, 760, 0.55, robe=(140, 100, 60))
    k = ramp(lt, 0.8, 4.0)
    rng = np.random.default_rng(6)
    for i in range(int(30 * k)):
        x = 520 + rng.random() * 420; ph = (lt * 0.9 + rng.random()) % 1
        coin(cr, x, 560 + ph * 520, 22, 1 - 0.5 * ph)
    # flecha que sube
    cr.move_to(320, 1040); cr.line_to(500, 640); cr.set_source_rgba(*rgb(RED), ramp(lt, 1.5, 2.0)); cr.set_line_width(16); cr.stroke()
    cr.move_to(450, 640); cr.line_to(510, 625); cr.line_to(500, 690); cr.close_path(); cr.fill()
    label(cr, "SUELDOS POR LAS NUBES", 1560, RED, ramp(lt, 1.2, 1.6), 46)
    frame_border(cr)
    return fin(s_, 0.3)

def sc_final(t, lt, s):
    s_, cr = surf(); c1 = cue(s, 1)
    dib.fill_bg(cr, (220, 200, 150), (180, 160, 110))
    cr.save(); cam(cr, 0.5, 200, 1080); city(cr, 1080, 0.2); cr.restore()
    # colinas de Florencia y diez jóvenes que se alejan
    cr.move_to(0, 1050); cr.curve_to(300, 900, 700, 980, W, 880); cr.line_to(W, H); cr.line_to(0, H); cr.close_path()
    cr.set_source_rgb(*rgb((150, 140, 80))); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    cr.save(); cr.move_to(0, 1050); cr.curve_to(300, 900, 700, 980, W, 880); cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.clip()
    hatch(cr, 0, 860, W, H, 14, 0.9, 0.25); cr.restore()
    for i in range(10):
        x = 420 + i * 44 + lt * 14; y = 1000 - i * 8 - lt * 3
        figure(cr, x, y, 0.8, INK, walk=t * 6 + i)
    if lt > c1:
        q = ramp(lt, c1, c1 + 0.6)
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0.15, 0.1, 0.07, 0.55 * q); cr.fill()
        big(cr, "¿HUIR", 300, 760, 110, (236, 220, 180), q, INK)
        big(cr, "O QUEDARTE?", 600, 900, 100, RED, q, INK)
    label(cr, "BOCCACCIO · DECAMERÓN", 1560, GOLD, ramp(lt, 0.4, 0.8) * (1 - ramp(lt, c1, c1 + 0.3)), 44)
    frame_border(cr)
    return fin(s_, 0.3)
