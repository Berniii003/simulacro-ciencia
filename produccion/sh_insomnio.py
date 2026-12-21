"""Escenas del Short C2 de CUERPO EN JAQUE: ¿qué le pasa a tu cuerpo si no duermes en 11 días?
Estilo del canal: anatomía plana estilizada en rojo y blanco sobre fondo oscuro (nada gore)."""
import os, math, numpy as np
import vert
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, label_box, rgb
from canales import CANALES
from sh_rayo import figure, grid, heart

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]
NAME = "C2_insomnio"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C2_insomnio_voz.json"
HOOK = "¿QUÉ LE PASA A TU CUERPO SI NO DUERMES EN 11 DÍAS?"
ACCENT = ("ONCE", "DÍAS?", "DIECISIETE", "FINAL,", "NÁUSEAS.", "MEMORIA", "IRRITABLE:", "ALUCINACIONES:", "RARO", "PINBALL", "CABEZA.",
          "NEURONAS", "APAGAN", "LENTAS", "DÉBILES.", "BEBIDO", "TROZOS,", "SIETE", "SESENTA", "OLVIDA", "GUINNESS", "PELIGROSO.", "INSOMNIO.")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 44.0
SFX = {"record": "whoosh", "alucina": "boom", "giro": "hit", "neuronas": "whoosh", "trozos": "hit", "guinness": "boom", "final": "whoosh"}

RED = C["ACCENT"]; WHITE = (255, 255, 255)
vert.AMBER = RED; vert.CYAN = (255, 255, 255)
SKIN = (236, 232, 236); DARK = (40, 18, 26); DIM = (90, 60, 70)

def bg(cr, a=(10, 6, 10), b=(24, 10, 16)): dib.fill_bg(cr, a, b)
def cue(s, i): return s["cues"][i] if len(s["cues"]) > i else 99

def big(cr, text, x, y, size, col=WHITE, a=1.0, stroke=True):
    cr.select_font_face("Montserrat", 0, 1); cr.set_font_size(size)
    xb, yb, ew, eh, _, _ = cr.text_extents(text)
    cr.move_to(x - ew / 2 - xb, y + eh / 2)
    cr.text_path(text)
    if stroke:
        cr.set_source_rgba(0, 0, 0, 0.8 * a); cr.set_line_width(size * 0.12); cr.stroke_preserve()
    cr.set_source_rgba(*rgb(col), a); cr.fill()

# ---------- dibujos ----------
def eye(cr, x, y, r, open_=1.0, t=0, veins=0.0, look=(0, 0)):
    """Ojo plano estilizado. open_ 0..1."""
    cr.save(); cr.translate(x, y)
    h = r * 0.62 * max(0.04, open_)
    def lid():
        cr.move_to(-r, 0); cr.curve_to(-r * 0.5, -h * 1.6, r * 0.5, -h * 1.6, r, 0)
        cr.curve_to(r * 0.5, h * 1.6, -r * 0.5, h * 1.6, -r, 0); cr.close_path()
    lid(); cr.set_source_rgb(*rgb((245, 238, 240))); cr.fill_preserve()
    cr.save(); cr.clip()
    if veins:
        rng = np.random.default_rng(4); cr.set_line_width(4); cr.set_source_rgba(*rgb(RED), 0.75 * veins)
        for i in range(10):
            a = rng.random() * 6.283; x0 = math.cos(a) * r; y0 = math.sin(a) * r * 0.5
            cr.move_to(x0, y0)
            for j in range(4):
                x0 *= 0.8; y0 *= 0.8; cr.line_to(x0 + rng.normal() * 10, y0 + rng.normal() * 8)
            cr.stroke()
    lx, ly = look
    circle(cr, lx, ly, r * 0.42, RED); circle(cr, lx, ly, r * 0.2, (12, 6, 8))
    circle(cr, lx - r * 0.12, ly - r * 0.12, r * 0.07, WHITE, 0.9)
    cr.restore()
    lid(); cr.set_source_rgb(*rgb(SKIN)); cr.set_line_width(8); cr.stroke()
    cr.restore()

def clock(cr, x, y, r, hours, col=WHITE):
    circle(cr, x, y, r, (20, 10, 14)); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgb(*rgb(col)); cr.set_line_width(8); cr.stroke()
    for i in range(12):
        a = i / 12 * 6.283; cr.move_to(x + math.sin(a) * r * 0.82, y - math.cos(a) * r * 0.82)
        cr.line_to(x + math.sin(a) * r * 0.92, y - math.cos(a) * r * 0.92)
    cr.set_line_width(6); cr.stroke()
    a = hours / 12 * 6.283; am = hours * 6.283
    cr.move_to(x, y); cr.line_to(x + math.sin(a) * r * 0.5, y - math.cos(a) * r * 0.5); cr.set_source_rgb(*rgb(RED)); cr.set_line_width(14); cr.stroke()
    cr.move_to(x, y); cr.line_to(x + math.sin(am) * r * 0.78, y - math.cos(am) * r * 0.78); cr.set_source_rgb(*rgb(col)); cr.set_line_width(8); cr.stroke()
    circle(cr, x, y, 14, RED)

def brain(cr, x, y, s, patches=None, t=0):
    """Cerebro de perfil hecho de parches; patches: lista de brillos 0..1 (24)."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1.0, 0.72); cr.arc(0, 0, 300, 0, 6.283); cr.restore()
    cr.set_source_rgb(*rgb((60, 24, 34))); cr.fill_preserve(); cr.save()
    cr.clip()
    rng = np.random.default_rng(9)
    k = 0
    for gy in range(-3, 3):
        for gx in range(-4, 4):
            if k >= 24: break
            b = 1.0 if patches is None else patches[k]
            px, py = gx * 76 + 38 + (gy % 2) * 30, gy * 70 + 35
            col = tuple(int(lerp(d, c, b)) for d, c in zip((50, 26, 34), (232, 120, 130)))
            cr.save(); cr.translate(px, py); cr.rotate(rng.random())
            rrect(cr, -36, -32, 72, 64, 26); cr.set_source_rgb(*rgb(col)); cr.fill_preserve()
            cr.set_source_rgba(0.1, 0.03, 0.05, 1); cr.set_line_width(6); cr.stroke()
            cr.restore(); k += 1
    cr.restore()
    cr.save(); cr.scale(1.0, 0.72); cr.arc(0, 0, 300, 0, 6.283); cr.restore()
    cr.set_source_rgb(*rgb(SKIN)); cr.set_line_width(9); cr.stroke()
    rrect(cr, 60, 170, 60, 150, 26); cr.set_source_rgb(*rgb((200, 90, 100))); cr.fill()
    cr.restore()

def bed(cr, x, y, w=820):
    rrect(cr, x - w / 2, y, w, 90, 20); cr.set_source_rgb(*rgb((60, 30, 40))); cr.fill()
    rrect(cr, x - w / 2 + 20, y - 40, 200, 70, 30); cr.set_source_rgb(*rgb(SKIN)); cr.fill()
    cr.rectangle(x - w / 2, y + 90, 26, 120); cr.rectangle(x + w / 2 - 26, y + 90, 26, 120)
    cr.set_source_rgb(*rgb((60, 30, 40))); cr.fill()

def doctor(cr, x, top, s):
    figure(cr, x, top, s, fill=(225, 225, 230), line=(120, 120, 130), lw=5)
    cr.save(); cr.translate(x, top + 300 * s)
    cr.rectangle(-12 * s * 3, -4 * s * 3, 24 * s * 3, 8 * s * 3); cr.rectangle(-4 * s * 3, -12 * s * 3, 8 * s * 3, 24 * s * 3)
    cr.set_source_rgb(*rgb(RED)); cr.fill(); cr.restore()

def zzz(cr, t, x, y, a=1.0, crossed=True):
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1
        big(cr, "Z", x + i * 60 + ph * 40, y - i * 70 - ph * 60, 70 + i * 20, WHITE, a * (1 - ph) * 0.8)
    if crossed:
        cr.move_to(x - 40, y + 40); cr.line_to(x + 230, y - 260); cr.set_source_rgba(*rgb(RED), a); cr.set_line_width(18); cr.stroke()

# ---------- escenas ----------
def sc_reloj(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr, 0.04)
    hrs = 264 * ease(min(1, lt / 3.2))
    eye(cr, 540, 870, 300, 1.0, t, veins=ramp(lt, 0.5, 3.0), look=(math.sin(t * 1.3) * 20, 0))
    label_box(cr, f"DÍA {min(11, 1 + int(hrs // 24))} · {int(hrs)} HORAS", 540, 1560, 56, WHITE)
    return glow(to_bgr(s_), 0.4)

def sc_record(t, lt, s):
    s_, cr = surf(); bg(cr)
    c1 = cue(s, 1)
    # calendario que pasa de 1963 a 1964
    k = ramp(lt, 0.3, 1.6)
    rrect(cr, 360, 500, 360, 230, 24); cr.set_source_rgb(*rgb(SKIN)); cr.fill()
    cr.rectangle(360, 500, 360, 70); cr.set_source_rgb(*rgb(RED)); cr.fill()
    big(cr, "1963" if k < 0.5 else "1964", 540, 535, 48, WHITE, 1, False)
    big(cr, "28 DIC" if k < 0.5 else "8 ENE", 540, 650, 72, DARK, 1, False)
    figure(cr, 540, 790, 0.56, fill=DARK)
    doctor(cr, 250, 850 + 20 * (1 - ramp(lt, 0.4, 1.0)), 0.46)
    doctor(cr, 830, 850 + 20 * (1 - ramp(lt, 0.6, 1.2)), 0.46)
    label_box(cr, "17 AÑOS · VIGILADO POR MÉDICOS", 540, 1560, 40, WHITE, ramp(lt, 0.8, 1.2))
    if lt > c1:
        q = ramp(lt, c1, c1 + 0.5)
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0.04, 0.02, 0.03, 0.55 * q); cr.fill()
        big(cr, "¿Y EL FINAL?", 540, 960, 96, RED, q)
    return glow(to_bgr(s_), 0.4)

def sc_dia3(t, lt, s):
    s_, cr = surf(); bg(cr); c1 = cue(s, 1)
    sway = math.sin(t * 2.2) * 0.04
    cr.save(); cr.translate(540, 1400); cr.rotate(sway); cr.translate(-540, -1400)
    figure(cr, 540, 540, 0.9, fill=DARK)
    # remolino de náuseas en la tripa
    for i in range(30):
        a = t * 4 + i * 0.4; r = 10 + i * 3.2
        circle(cr, 540 + math.cos(a) * r, 880 + math.sin(a) * r * 0.8, 6, RED, 0.9 - i / 40)
    cr.restore()
    if lt > c1 - 0.3:
        # recuerdos que se borran
        k = ramp(lt, c1, c1 + 1.8)
        for i, w in enumerate(("CASA", "NOMBRE", "AYER", "LLAVES")):
            x = 180 + (i % 2) * 720; y = 600 + (i // 2) * 200
            a = 1 - min(1, max(0, k * 1.6 - i * 0.2))
            label_box(cr, w, x, y, 40, WHITE, max(0.08, a))
    label_box(cr, "DÍA 3: NÁUSEAS", 540, 1560, 52, RED, ramp(lt, 0.4, 0.8) * (1 - ramp(lt, c1, c1 + 0.2)))
    label_box(cr, "LA MEMORIA FALLA", 540, 1560, 52, WHITE, ramp(lt, c1 + 0.2, c1 + 0.5))
    return glow(to_bgr(s_), 0.4)

def sc_humor(t, lt, s):
    s_, cr = surf(); bg(cr, (16, 6, 8), (40, 10, 14))
    k = ramp(lt, 0.2, 3.0)
    shake = (math.sin(t * 60) * 6 * k, math.cos(t * 53) * 6 * k)
    cr.save(); cr.translate(*shake)
    # cabeza de frente con cejas fruncidas
    circle(cr, 540, 860, 300, DARK); cr.arc(540, 860, 300, 0, 6.283); cr.set_source_rgb(*rgb(SKIN)); cr.set_line_width(10); cr.stroke()
    eye(cr, 430, 820, 80, 0.55, t, veins=1.0); eye(cr, 650, 820, 80, 0.55, t, veins=1.0)
    for sg in (-1, 1):
        cr.move_to(540 + sg * 40, 710 + 20 * k); cr.line_to(540 + sg * 190, 690 - 10 * k)
    cr.set_source_rgb(*rgb(SKIN)); cr.set_line_width(22); cr.stroke()
    cr.move_to(440, 1010); cr.curve_to(500, 980 - 0, 580, 980, 640, 1010); cr.set_line_width(14); cr.stroke()
    cr.restore()
    # medidor de irritación
    rrect(cr, 140, 1410, 800, 40, 20); cr.set_source_rgba(1, 1, 1, 0.12); cr.fill()
    rrect(cr, 140, 1410, 800 * k, 40, 20); cr.set_source_rgb(*rgb(RED)); cr.fill()
    for i in range(int(8 * k)):  # chispas de enfado
        a = i * 0.8 + t; glow_dot(cr, 540 + math.cos(a) * 380, 860 + math.sin(a) * 380, 40, RED, 0.6)
    label_box(cr, "IRRITABLE", 540, 1560, 56, RED, ramp(lt, 0.6, 1.0))
    return glow(to_bgr(s_), 0.5)

def sc_alucina(t, lt, s):
    s_, cr = surf(); bg(cr, (6, 4, 8), (14, 6, 12)); c1 = cue(s, 1)
    figure(cr, 300, 760, 0.7, fill=DARK)
    # sombras que aparecen y desaparecen
    rng = np.random.default_rng(14)
    for i in range(6):
        ph = (lt * 0.55 + i / 6) % 1; a = math.sin(ph * math.pi) * (0.3 + 0.7 * ramp(lt, 0.3, 1.5))
        x = 580 + rng.random() * 400; y = 520 + rng.random() * 600; r = 50 + rng.random() * 70
        cr.save(); cr.translate(x, y)
        cr.move_to(-r, r * 2); cr.curve_to(-r, -r * 0.5, r, -r * 0.5, r, r * 2); cr.close_path()
        cr.set_source_rgba(0.25, 0.08, 0.12, a * 0.9); cr.fill()
        circle(cr, -r * 0.3, r * 0.2, 9, RED, a); circle(cr, r * 0.3, r * 0.2, 9, RED, a)
        cr.restore()
    label_box(cr, "PARANOIA", 540, 1560, 56, WHITE, ramp(lt, 0.2, 0.6) * (1 - ramp(lt, c1, c1 + 0.2)))
    label_box(cr, "VES COSAS QUE NO ESTÁN", 540, 1560, 46, RED, ramp(lt, c1 + 0.2, c1 + 0.5))
    return glow(to_bgr(s_), 0.5)

def sc_giro(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr, 0.06)
    p = 1 + 0.04 * math.sin(t * 5)
    cr.save(); cr.translate(540, 880); cr.scale(p, p)
    big(cr, "?", 0, 0, 560, RED, ramp(lt, 0.0, 0.4))
    cr.restore()
    label_box(cr, "LO QUE NO PASA", 540, 1560, 56, WHITE, ramp(lt, 0.8, 1.2))
    return glow(to_bgr(s_), 0.6)

def sc_pinball(t, lt, s):
    s_, cr = surf(); bg(cr)
    # máquina de pinball en perspectiva plana
    cr.move_to(320, 500); cr.line_to(760, 500); cr.line_to(860, 1230); cr.line_to(220, 1230); cr.close_path()
    cr.set_source_rgb(*rgb((50, 18, 28))); cr.fill_preserve(); cr.set_source_rgb(*rgb(SKIN)); cr.set_line_width(10); cr.stroke()
    for (x, y, r) in ((430, 720, 55), (650, 760, 62), (540, 920, 50)):
        on = 0.5 + 0.5 * math.sin(t * 9 + x)
        glow_dot(cr, x, y, r * 2, RED, 0.5 * on); circle(cr, x, y, r, RED); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
    # flippers
    f = 0.4 * max(0, math.sin(t * 6)) ** 6
    for sg, px in ((-1, 400), (1, 680)):
        cr.save(); cr.translate(px, 1140); cr.rotate(sg * (0.35 - f))
        rrect(cr, -10 if sg < 0 else -150, -16, 160, 32, 16); cr.set_source_rgb(*rgb(SKIN)); cr.fill(); cr.restore()
    # bola
    u = (lt * 0.8) % 1
    bx = 540 + math.sin(u * 6.283 * 2) * 200; by = 1100 - abs(math.sin(u * 6.283)) * 450
    glow_dot(cr, bx, by, 60, WHITE, 0.6); circle(cr, bx, by, 26, (230, 230, 240))
    # marcador
    sc = int(lt * 23457) % 1000000
    rrect(cr, 370, 530, 340, 90, 16); cr.set_source_rgb(0.03, 0.02, 0.03); cr.fill()
    big(cr, f"{sc:06d}", 540, 575, 58, RED, 1, False)
    label_box(cr, "DÍA 10: GANA A SU MÉDICO", 540, 1560, 46, WHITE, ramp(lt, 1.6, 2.0))
    return glow(to_bgr(s_), 0.5)

def neuron_net(cr, t, off_level, seed=5, n=34, a=1.0):
    rng = np.random.default_rng(seed)
    pts = [(120 + rng.random() * 840, 560 + rng.random() * 640) for _ in range(n)]
    states = []
    for i, (x, y) in enumerate(pts):
        # cada neurona se apaga a ratos, más cuanto mayor off_level
        ph = math.sin(t * (0.9 + (i % 5) * 0.3) + i * 1.7)
        off = 1.0 if ph > 1 - 2 * off_level * (0.5 + 0.5 * ((i * 37) % 10) / 10) else 0.0
        states.append(1 - off)
    cr.set_line_width(4)
    for i, (x, y) in enumerate(pts):
        for j in range(i + 1, n):
            x2, y2 = pts[j]
            if (x - x2) ** 2 + (y - y2) ** 2 < 210 ** 2:
                b = states[i] * states[j]
                cr.move_to(x, y); cr.line_to(x2, y2)
                cr.set_source_rgba(1, lerp(0.3, 0.85, b), lerp(0.35, 0.85, b), (0.12 + 0.4 * b) * a); cr.stroke()
    for (x, y), st in zip(pts, states):
        if st: glow_dot(cr, x, y, 46, RED, 0.6 * a)
        circle(cr, x, y, 16, RED if st else (55, 35, 42), a)
        cr.arc(x, y, 16, 0, 6.283); cr.set_source_rgba(1, 1, 1, (0.9 if st else 0.25) * a); cr.set_line_width(4); cr.stroke()

def sc_neuronas(t, lt, s):
    s_, cr = surf(); bg(cr); c1 = cue(s, 1)
    if lt < c1:
        k = ramp(lt, 0.0, c1)
        sc = lerp(1.0, 2.4, ease(k))
        cr.save(); cr.translate(540, 800); cr.scale(sc, sc); cr.translate(-540, -800)
        figure(cr, 540, 380, 1.4, fill=DARK)
        cr.restore()
        glow_dot(cr, 540, 700 - 100 * k, 300 * k, RED, 0.4 * k)
    else:
        neuron_net(cr, t, ramp(lt, c1 + 0.8, c1 + 3.5))
        # ojo abierto: el animal sigue despierto
        rrect(cr, 770, 1370, 240, 110, 30); cr.set_source_rgba(0, 0, 0, 0.65); cr.fill()
        eye(cr, 890, 1425, 75, 1.0, t)
        label_box(cr, "NEURONAS QUE SE APAGAN", 540, 1530, 44, RED, ramp(lt, c1 + 0.3, c1 + 0.7))
        label_box(cr, "ESTUDIO EN RATAS · DESPIERTAS", 540, 1630, 34, WHITE, ramp(lt, c1 + 1.2, c1 + 1.6))
    return glow(to_bgr(s_), 0.45)

def spike_train(cr, t, y, speed, amp, col, a=1.0):
    cr.set_line_width(7); pts = []
    for x in range(90, 990, 4):
        u = (x / 300 - t * speed) % 1
        v = math.exp(-((u - 0.5) / 0.03) ** 2)
        pts.append((x, y - v * amp))
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.set_source_rgba(*rgb(col), 0.3 * a); cr.set_line_width(20); cr.stroke_preserve()
    cr.set_source_rgba(*rgb(col), a); cr.set_line_width(7); cr.stroke()

def sc_lentas(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr, 0.05); c1 = cue(s, 1)
    big(cr, "DESCANSADA", 540, 560, 50, WHITE, 0.9)
    spike_train(cr, t, 780, 1.6, 170, WHITE)
    big(cr, "SIN DORMIR", 540, 880, 50, RED, 0.9)
    k = ramp(lt, 0.4, 2.0)
    spike_train(cr, t, 1140, lerp(1.6, 0.6, k), lerp(170, 60, k), RED)
    if lt > c1:
        q = ramp(lt, c1, c1 + 0.4)
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0.04, 0.02, 0.03, 0.75 * q); cr.fill()
        # copa que se tambalea
        cr.save(); cr.translate(540, 900); cr.rotate(math.sin(t * 3) * 0.15)
        cr.move_to(-130, -260); cr.line_to(130, -260); cr.curve_to(130, -60, 60, 0, 0, 0); cr.curve_to(-60, 0, -130, -60, -130, -260)
        cr.set_source_rgba(1, 1, 1, q); cr.set_line_width(10); cr.stroke()
        cr.move_to(-118, -150); cr.line_to(118, -150); cr.curve_to(110, -60, 50, -12, 0, -12); cr.curve_to(-50, -12, -110, -60, -118, -150)
        cr.set_source_rgba(*rgb(RED), 0.9 * q); cr.fill()
        cr.move_to(0, 0); cr.line_to(0, 200); cr.move_to(-90, 200); cr.line_to(90, 200)
        cr.set_source_rgba(1, 1, 1, q); cr.set_line_width(10); cr.stroke()
        cr.restore()
        label_box(cr, "COMO SI HUBIERAS BEBIDO", 540, 1560, 46, RED, q)
    else:
        label_box(cr, "MÁS LENTAS · MÁS DÉBILES", 540, 1560, 46, WHITE, ramp(lt, 1.6, 2.0))
    return glow(to_bgr(s_), 0.45)

def sc_trozos(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr, 0.04)
    k = ramp(lt, 0.2, 2.6)
    pat = []
    for i in range(24):
        thr = ((i * 7919) % 24) / 24
        flick = 0.5 + 0.5 * math.sin(t * 3 + i)
        pat.append(0.15 if thr < k * 0.6 and flick > 0.3 else 1.0)
    brain(cr, 540, 860, 1.25 + 0.03 * lt, pat, t)
    zzz(cr, t, 840, 700, ramp(lt, 0.6, 1.2), crossed=False)
    label_box(cr, "DORMIDO A TROZOS", 540, 1560, 56, RED, ramp(lt, 0.5, 0.9))
    return glow(to_bgr(s_), 0.45)

def sc_resta(t, lt, s):
    s_, cr = surf(); bg(cr); c1 = cue(s, 1)
    seq = [100, 93, 86, 79, 72, 65]
    n = 1 + int(min(5, max(0, (lt - 0.3) / ((c1 + 1.2) / 6)) ))
    for i in range(n):
        y = 540 + i * 120
        a = 1.0 if i == n - 1 else 0.35
        big(cr, str(seq[i]), 540, y, 110 if i == n - 1 else 80, RED if seq[i] == 65 else WHITE, a)
        if i: big(cr, "−7", 780, y - 60, 40, RED, 0.6 * a, False)
    if lt > c1 + 1.3:
        q = ramp(lt, c1 + 1.3, c1 + 1.8)
        big(cr, "…¿?", 540, 1250, 130, WHITE, q * (0.6 + 0.4 * math.sin(t * 6)))
    label_box(cr, "DÍA 11", 540, 1560, 56, RED, ramp(lt, 0.2, 0.6))
    return glow(to_bgr(s_), 0.45)

def sc_guinness(t, lt, s):
    s_, cr = surf(); bg(cr)
    # trofeo
    cr.save(); cr.translate(540, 820)
    cr.move_to(-180, -260); cr.line_to(180, -260); cr.curve_to(170, -40, 80, 30, 0, 30); cr.curve_to(-80, 30, -170, -40, -180, -260)
    cr.set_source_rgb(*rgb((235, 205, 120))); cr.fill()
    for sg in (-1, 1):
        cr.arc(sg * 200, -170, 70, 0, 6.283); cr.set_source_rgb(*rgb((235, 205, 120))); cr.set_line_width(22); cr.stroke()
    cr.rectangle(-30, 30, 60, 140); cr.rectangle(-140, 170, 280, 60); cr.set_source_rgb(*rgb((200, 170, 90))); cr.fill()
    cr.restore()
    # sello de "cerrado"
    k = ramp(lt, 0.5, 0.8); sc = lerp(2.2, 1.0, k)
    if lt > 0.5:
        cr.save(); cr.translate(540, 820); cr.rotate(-0.3); cr.scale(sc, sc)
        rrect(cr, -330, -80, 660, 160, 20); cr.set_source_rgba(*rgb(RED), 0.92 * k); cr.fill_preserve()
        cr.set_source_rgba(1, 1, 1, k); cr.set_line_width(10); cr.stroke()
        big(cr, "NO SE ACEPTA", 0, 0, 82, WHITE, k, False)
        cr.restore()
    label_box(cr, "DEMASIADO PELIGROSO", 540, 1560, 50, RED, ramp(lt, 1.6, 2.0))
    return glow(to_bgr(s_), 0.45)

def sc_final(t, lt, s):
    s_, cr = surf(); bg(cr, (8, 6, 12), (20, 10, 18))
    big(cr, "1964", 540, 540, 70, WHITE, 1 - ramp(lt, 1.0, 1.6), False)
    big(cr, "DÉCADAS DESPUÉS", 540, 540, 64, WHITE, ramp(lt, 1.2, 1.8), False)
    bed(cr, 540, 1060)
    # cabeza en la almohada, ojos muy abiertos
    circle(cr, 330, 990, 100, DARK); cr.arc(330, 990, 100, 0, 6.283); cr.set_source_rgb(*rgb(SKIN)); cr.set_line_width(8); cr.stroke()
    eye(cr, 300, 975, 34, 1.0, t, veins=ramp(lt, 1.5, 3.5)); eye(cr, 370, 975, 34, 1.0, t, veins=ramp(lt, 1.5, 3.5))
    rrect(cr, 400, 1000, 470, 70, 30); cr.set_source_rgb(*rgb((200, 70, 85))); cr.fill()  # manta
    # reloj que no para
    clock(cr, 780, 790, 115, lt * 1.6)
    zzz(cr, t, 470, 900, ramp(lt, 2.0, 2.6), crossed=True)
    label_box(cr, "INSOMNIO", 540, 1560, 60, RED, ramp(lt, 3.2, 3.6))
    # vuelve el ojo del principio para cerrar el bucle
    q = ramp(lt, 5.0, 5.6)
    if q:
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0.04, 0.02, 0.04, q); cr.fill()
        eye(cr, 540, 820, 330 * q, 1.0, t, veins=1.0)
    return glow(to_bgr(s_), 0.4)
