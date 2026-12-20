"""Escenas del Short C1 de CUERPO EN JAQUE: ¿y si ahora mismo te cayera un rayo?
Estilo del canal: anatomía plana estilizada en rojo y blanco sobre fondo oscuro (nada gore)."""
import os, math, numpy as np, cv2
import vert
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, label_box, rgb
from canales import CANALES

C = CANALES["cuerpo"]
PREFIX = C["PREFIX"]
NAME = "C1_rayo"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/C1_rayo_voz.json"
HOOK = "¿Y SI AHORA MISMO TE CAYERA UN RAYO?"
ACCENT = ("RAYO", "RAYO?", "VOLTIOS", "SOL", "SOBREVIVEN", "QUIETO", "SOLO", "RESPIRAR", "APAGADA", "TÍMPANO", "HORAS", "HELECHO", "LICHTENBERG", "DESAPARECEN", "TORMENTA")
LABEL = C["LABEL"]
ENDCARD = C["ENDCARD"]
ROOT = 46.0
SFX = {"descarga": "boom", "plano": "hit", "reinicio": "hit", "oido": "boom", "helecho": "whoosh"}

# colores del canal en la capa de texto (barra, palabras clave, etiqueta)
RED = C["ACCENT"]; WHITE = (255, 255, 255)
vert.AMBER = RED; vert.CYAN = (255, 255, 255)
BG0, BG1 = (10, 6, 10), (24, 10, 16)
SKIN = (236, 232, 236); DARK = (34, 18, 24)

def bg(cr, a=(10, 6, 10), b=(24, 10, 16)):
    dib.fill_bg(cr, a, b)

def cue(s, i): return s["cues"][i] if len(s["cues"]) > i else 99

# ---------- dibujos ----------
def bolt_pts(x0, y0, x1, y1, seed, n=14, jag=60):
    rng = np.random.default_rng(seed); pts = [(x0, y0)]
    for i in range(1, n):
        f = i / n; pts.append((lerp(x0, x1, f) + rng.normal() * jag, lerp(y0, y1, f) + rng.normal() * 8))
    pts.append((x1, y1)); return pts

def bolt(cr, x0, y0, x1, y1, seed=1, a=1.0, w=10, branches=3, upto=1.0):
    pts = bolt_pts(x0, y0, x1, y1, seed)
    k = max(2, int(len(pts) * upto))
    def path(p):
        cr.move_to(*p[0])
        for q in p[1:]: cr.line_to(*q)
    rng = np.random.default_rng(seed + 50)
    br = []
    for b in range(branches):
        i = int(rng.integers(2, len(pts) - 3))
        if i >= k: continue
        bx, by = pts[i]; ex, ey = bx + rng.choice([-1, 1]) * (120 + rng.random() * 160), by + 160 + rng.random() * 200
        br.append(bolt_pts(bx, by, ex, ey, seed + b + 7, 6, 30))
    for lw, col, al in ((w * 7, RED, 0.18), (w * 3, RED, 0.45), (w, WHITE, 1.0)):
        cr.set_line_join(1); cr.set_line_cap(1)
        path(pts[:k]); cr.set_source_rgba(*rgb(col), al * a); cr.set_line_width(lw); cr.stroke()
        for p in br: path(p); cr.set_source_rgba(*rgb(col), al * a * 0.8); cr.set_line_width(lw * 0.45); cr.stroke()

def clouds(cr, t, y=330, a=1.0, flash=0.0):
    rng = np.random.default_rng(11)
    for i in range(16):
        x = (rng.random() * (W + 400) - 200 + t * (8 + rng.random() * 10)) % (W + 400) - 200
        yy = y + rng.random() * 220; r = 140 + rng.random() * 120
        c = tuple(int(lerp(v, 200, flash)) for v in (38 + i * 2, 30 + i, 40 + i * 2))
        circle(cr, x, yy, r, c, 0.92 * a)

def rain(cr, t, a=0.5, n=180):
    rng = np.random.default_rng(12); cr.set_line_width(3)
    for i in range(n):
        x = (rng.random() * W + t * 120) % W; y = (rng.random() * H + t * (1400 + rng.random() * 400)) % H
        cr.move_to(x, y); cr.line_to(x - 10, y + 44)
    cr.set_source_rgba(0.85, 0.85, 0.95, a); cr.stroke()

def figure(cr, cx, top, s=1.0, fill=DARK, line=SKIN, lw=6, legs_col=None, arm_up=0.0):
    """Silueta humana plana de frente. top = coronilla; altura total ≈ 760*s."""
    cr.save(); cr.translate(cx, top); cr.scale(s, s); cr.set_line_cap(1); cr.set_line_join(1)
    legc = legs_col or fill
    limbs = [  # (x0,y0,x1,y1,x2,y2, grosor, color)
        (-70, 210, -120 - 30 * arm_up, 360 - 160 * arm_up, -135 - 40 * arm_up, 500 - 330 * arm_up, 48, fill),
        (70, 210, 120, 360, 135, 500, 48, fill),
        (-38, 430, -50, 590, -55, 750, 60, legc),
        (38, 430, 50, 590, 55, 750, 60, legc),
    ]
    for pas in (0, 1):
        for x0, y0, x1, y1, x2, y2, g, col in limbs:
            cr.move_to(x0, y0); cr.line_to(x1, y1); cr.line_to(x2, y2)
            if pas == 0: cr.set_source_rgb(*rgb(line)); cr.set_line_width(g + lw * 2)
            else: cr.set_source_rgb(*rgb(col)); cr.set_line_width(g)
            cr.stroke()
        rrect(cr, -82, 160, 164, 300, 60)
        if pas == 0: cr.set_source_rgb(*rgb(line)); cr.set_line_width(lw * 2); cr.stroke()
        else: cr.set_source_rgb(*rgb(fill)); cr.fill()
        cr.rectangle(-22, 120, 44, 50)
        if pas == 0: cr.set_source_rgb(*rgb(line)); cr.set_line_width(lw * 2); cr.stroke()
        else: cr.set_source_rgb(*rgb(fill)); cr.fill()
        cr.arc(0, 70, 66, 0, 6.283)
        if pas == 0: cr.set_source_rgb(*rgb(line)); cr.set_line_width(lw * 2); cr.stroke()
        else: cr.set_source_rgb(*rgb(fill)); cr.fill()
    cr.restore()

def heart(cr, x, y, r, c=RED, a=1.0, beat=1.0):
    cr.save(); cr.translate(x, y); cr.scale(r * beat / 100, r * beat / 100)
    cr.move_to(0, 70); cr.curve_to(-120, -10, -80, -110, 0, -50); cr.curve_to(80, -110, 120, -10, 0, 70); cr.close_path()
    cr.set_source_rgba(*rgb(c), a); cr.fill_preserve()
    cr.set_source_rgba(1, 1, 1, 0.9 * a); cr.set_line_width(7); cr.stroke()
    cr.move_to(-30, -55); cr.curve_to(-25, -90, 10, -95, 20, -70); cr.set_line_width(14); cr.set_source_rgba(1, 1, 1, 0.5 * a); cr.stroke()
    cr.restore()

def ecg(cr, t, y, mode="beat", x0=90, x1=990, amp=110, col=RED, a=1.0, alive=1.0):
    """Electro que se desplaza. mode: beat | flat."""
    cr.set_line_width(7); cr.set_line_join(1)
    pts = []
    for x in range(x0, x1, 4):
        u = (x - x0) / 260 - t * 1.4
        ph = u - math.floor(u)
        v = 0
        if mode == "beat":
            if 0.40 < ph < 0.44: v = -0.25
            elif 0.44 < ph < 0.48: v = 1.0
            elif 0.48 < ph < 0.52: v = -0.45
            elif 0.62 < ph < 0.72: v = 0.18 * math.sin((ph - 0.62) / 0.1 * math.pi)
            v *= alive
        pts.append((x, y - v * amp))
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.set_source_rgba(*rgb(col), 0.3 * a); cr.set_line_width(22); cr.stroke_preserve()
    cr.set_source_rgba(*rgb(col), a); cr.set_line_width(7); cr.stroke()
    glow_dot(cr, pts[-1][0], pts[-1][1], 30, col, a)

def grid(cr, a=0.08):
    cr.set_line_width(2); cr.set_source_rgba(1, 0.3, 0.35, a)
    for x in range(0, W, 60): cr.move_to(x, 0); cr.line_to(x, H)
    for y in range(0, H, 60): cr.move_to(0, y); cr.line_to(W, y)
    cr.stroke()

# helecho de Lichtenberg: ramas precalculadas (x0,y0,x1,y1,grosor,orden de aparición 0..1)
def _fern():
    rng = np.random.default_rng(21); segs = []
    def grow(x, y, ang, L, w, depth, t0):
        if depth > 6 or L < 10: return
        n = 4
        for i in range(n):
            ang2 = ang + rng.normal() * 0.25
            nx, ny = x + math.cos(ang2) * L / n, y + math.sin(ang2) * L / n
            tt = t0 + (i + 1) / n * 0.14
            segs.append((x, y, nx, ny, w, tt)); x, y = nx, ny
            if i in (1, 3):
                for sg in (-1, 1):
                    if rng.random() < 0.85: grow(x, y, ang2 + sg * (0.55 + rng.random() * 0.4), L * 0.55, w * 0.62, depth + 1, tt)
            ang = ang2
    grow(540, 1240, -math.pi / 2 - 0.1, 520, 22, 0, 0.0)
    grow(540, 1240, -math.pi / 2 + 0.9, 300, 15, 1, 0.08)
    grow(540, 1240, -math.pi / 2 - 1.0, 320, 15, 1, 0.1)
    m = max(s[5] for s in segs); return [(a, b, c, d, w, t / m) for a, b, c, d, w, t in segs]
FERN = None

def fern(cr, p, a=1.0, col=(215, 40, 60)):
    global FERN
    if FERN is None: FERN = _fern()
    cr.set_line_cap(1)
    for x0, y0, x1, y1, w, tt in FERN:
        if tt > p: continue
        k = min(1, (p - tt) / 0.05)
        cr.move_to(x0, y0); cr.line_to(lerp(x0, x1, k), lerp(y0, y1, k))
        cr.set_source_rgba(*rgb(col), 0.25 * a); cr.set_line_width(w * 2.6); cr.stroke()
        cr.move_to(x0, y0); cr.line_to(lerp(x0, x1, k), lerp(y0, y1, k))
        cr.set_source_rgba(*rgb(col), 0.85 * a); cr.set_line_width(max(2, w)); cr.stroke()

def skin_bg(cr, flush=0.0):
    dib.fill_bg(cr, (232, 196, 190), (214, 170, 166))
    rng = np.random.default_rng(31)
    for i in range(260):  # poros
        circle(cr, rng.random() * W, rng.random() * H, 2 + rng.random() * 2, (190, 140, 140), 0.35)
    if flush: cr.rectangle(0, 0, W, H); cr.set_source_rgba(1, 0.4, 0.4, 0.15 * flush); cr.fill()

# ---------- escenas ----------
def sc_tormenta(t, lt, s):
    s_, cr = surf(); strike = 1.5; fl = 1 - ramp(lt, strike, strike + 0.35) if lt > strike else 0
    bg(cr, (14, 10, 18), (30, 16, 24))
    if fl: cr.rectangle(0, 0, W, H); cr.set_source_rgba(1, 0.9, 0.95, 0.5 * fl); cr.fill()
    clouds(cr, t, 230, 1, fl * 0.6)
    cr.rectangle(0, 1560, W, H); cr.set_source_rgb(*rgb((20, 12, 16))); cr.fill()
    figure(cr, 540, 720 - lt * 10, 0.68)
    if lt > strike - 0.15:
        bolt(cr, 620, 260, 540, 730 - lt * 10, 3, a=max(fl, 0.25), w=12, upto=min(1, (lt - strike + 0.15) / 0.15))
        glow_dot(cr, 540, 760, 420, RED, 0.5 * fl)
    rain(cr, t)
    return glow(to_bgr(s_), 0.5)

def sc_descarga(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr)
    z = 1.0 + 0.05 * lt
    figure(cr, 540, 600 - 20 * lt, 0.8 * z, fill=(46, 20, 28))
    rng = np.random.default_rng(int(t * 14))
    cx = 540
    for k in range(3):  # corriente que cruza el cuerpo de la cabeza a los pies
        pts = [(cx + rng.normal() * 20, 610 - 20 * lt)]
        for i in range(10):
            pts.append((cx + rng.normal() * 50, lerp(660, 1200, (i + 1) / 10)))
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        cr.set_source_rgba(*rgb(RED), 0.45); cr.set_line_width(20); cr.stroke_preserve()
        cr.set_source_rgba(1, 1, 1, 0.9); cr.set_line_width(4); cr.stroke()
    v = int(10_000_000 * ramp(lt, 0.2, 1.6))
    label_box(cr, f"{v:,} V".replace(",", "."), 540, 1530, 64, RED)
    label_box(cr, "MENOS DE UN PARPADEO", 540, 1630, 40, WHITE, ramp(lt, 2.2, 2.6))
    return glow(to_bgr(s_), 0.55)

def thermo(cr, x, val, vmax, label, col, a=1.0):
    y0, y1 = 720, 1380
    rrect(cr, x - 34, y0, 68, y1 - y0, 34); cr.set_source_rgba(1, 1, 1, 0.12 * a); cr.fill()
    yy = lerp(y1, y0, min(1, val / vmax))
    rrect(cr, x - 20, yy, 40, y1 - yy, 20); cr.set_source_rgba(*rgb(col), a); cr.fill()
    circle(cr, x, y1 + 24, 52, col, a)
    label_box(cr, label, x, y0 - 60, 36, col, a)

def sc_calor(t, lt, s):
    s_, cr = surf(); bg(cr)
    bolt(cr, 300, 200, 330, 1500, 8, a=0.75 + 0.25 * math.sin(t * 40), w=14, branches=4)
    glow_dot(cr, 760, 560, 140, (255, 200, 80), 0.7); circle(cr, 760, 560, 56, (255, 210, 90))
    k = ramp(lt, 0.3, 2.6)
    thermo(cr, 560, 5500 * min(1, k * 3), 30000, "SOL", (255, 200, 80))
    thermo(cr, 880, 30000 * k, 30000, "RAYO", RED)
    label_box(cr, f"{int(30000 * k):,} K".replace(",", "."), 540, 1540, 62, RED)
    label_box(cr, "×5 LA SUPERFICIE DEL SOL", 540, 1640, 40, WHITE, ramp(lt, 2.8, 3.2))
    return glow(to_bgr(s_), 0.5)

def sc_supervive(t, lt, s):
    s_, cr = surf(); bg(cr); c1 = cue(s, 1)
    for i in range(10):
        r, c = divmod(i, 5); x = 180 + c * 180; y = 700 + r * 300
        on = ramp(lt, 0.2 + i * 0.12, 0.4 + i * 0.12)
        dead = i == 7
        col = (90, 40, 50) if dead else tuple(int(lerp(60, 236, on)) for _ in range(3))
        figure(cr, x, y, 0.3, fill=col, line=(RED if dead else WHITE), lw=5)
    label_box(cr, "9 DE CADA 10 SOBREVIVEN", 540, 1540, 52, WHITE, ramp(lt, 1.4, 1.8))
    if lt > c1:
        k = ramp(lt, c1, c1 + 0.5)
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(0.04, 0.02, 0.03, 0.6 * k); cr.fill()
        label_box(cr, "PERO…", 540, 960, 90, RED, k)
    return glow(to_bgr(s_), 0.4)

def chest(cr, t, lt, beat=1.0, hc=RED, flash=0.0):
    bg(cr); grid(cr, 0.05)
    figure(cr, 540, 300, 1.55, fill=(40, 18, 26))
    heart(cr, 590, 840, 120, hc, 1.0, beat)
    if flash:
        rng = np.random.default_rng(int(t * 20))
        for i in range(70):
            a = rng.random() * 6.283; r = rng.random() * 110
            glow_dot(cr, 590 + math.cos(a) * r, 840 + math.sin(a) * r * 0.9, 14, WHITE, flash)

def sc_corazon(t, lt, s):
    s_, cr = surf()
    b = 1 + 0.07 * max(0, math.sin(t * 7.5)) ** 8
    fl = ramp(lt, 1.6, 2.0) * (0.6 + 0.4 * math.sin(t * 50))
    chest(cr, t, lt, b, flash=fl)
    label_box(cr, "TODAS A LA VEZ", 540, 1540, 52, RED, ramp(lt, 2.0, 2.4))
    return glow(to_bgr(s_), 0.5)

def sc_plano(t, lt, s):
    s_, cr = surf(); chest(cr, t, lt, 1.0, (90, 70, 76))
    rrect(cr, 60, 1000, 960, 170, 20); cr.set_source_rgba(0, 0, 0, 0.6); cr.fill()
    ecg(cr, t, 1090, "flat", 100, 980, col=(200, 200, 205))
    return glow(to_bgr(s_), 0.3)

def sc_reinicio(t, lt, s):
    s_, cr = surf()
    k = ramp(lt, 0.6, 1.6)
    b = 1 + 0.1 * k * max(0, math.sin(t * 6)) ** 8
    hc = tuple(int(lerp(a, b_, k)) for a, b_ in zip((90, 70, 76), RED))
    chest(cr, t, lt, b, hc)
    rrect(cr, 60, 1000, 960, 170, 20); cr.set_source_rgba(0, 0, 0, 0.6); cr.fill()
    ecg(cr, t, 1090, "beat", 100, 980, amp=60, alive=k)
    label_box(cr, "VUELVE A LATIR SOLO", 540, 1540, 48, RED, ramp(lt, 1.0, 1.4))
    return glow(to_bgr(s_), 0.45)

def head(cr, x, y, s, t, stem_on=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    # perfil de cabeza mirando a la derecha
    cr.move_to(-150, 200); cr.curve_to(-230, 40, -200, -210, 10, -230); cr.curve_to(190, -240, 250, -90, 230, 10)
    cr.line_to(265, 80); cr.line_to(225, 95); cr.curve_to(230, 150, 210, 190, 150, 190); cr.line_to(110, 300); cr.line_to(-120, 300); cr.close_path()
    cr.set_source_rgb(*rgb((40, 18, 26))); cr.fill_preserve(); cr.set_source_rgb(*rgb(SKIN)); cr.set_line_width(8); cr.stroke()
    # cerebro
    cr.save(); cr.translate(10, -90); cr.scale(1.0, 0.68); cr.arc(0, 0, 165, 0, 6.283); cr.restore()
    cr.set_source_rgb(*rgb((220, 200, 210))); cr.fill()
    cr.set_source_rgba(0.6, 0.4, 0.5, 0.6); cr.set_line_width(5)
    for i in range(6):
        cr.move_to(-130 + i * 45, -150); cr.curve_to(-110 + i * 45, -100, -150 + i * 45, -60, -120 + i * 45, -30)
    cr.stroke()
    # tronco del encéfalo (centro de la respiración)
    rrect(cr, -50, -10, 50, 190, 22)
    on = stem_on
    cr.set_source_rgb(*rgb(tuple(int(lerp(70, c, on)) for c in RED))); cr.fill()
    cr.restore()

def lungs(cr, x, y, s, breathe):
    cr.save(); cr.translate(x, y); cr.scale(s * (1 + 0.06 * breathe), s * (1 + 0.04 * breathe))
    for sg in (-1, 1):
        cr.save(); cr.scale(sg, 1)
        cr.move_to(20, -120); cr.curve_to(130, -140, 170, 60, 150, 160); cr.curve_to(100, 190, 40, 170, 25, 120); cr.close_path()
        cr.restore()
        cr.set_source_rgb(*rgb((200, 60, 80))); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
    cr.move_to(0, -220); cr.line_to(0, -110); cr.set_line_width(22); cr.set_source_rgb(*rgb(SKIN)); cr.stroke()
    cr.restore()

def sc_pulmon(t, lt, s):
    s_, cr = surf(); bg(cr); grid(cr, 0.05)
    c1, c2 = cue(s, 1), cue(s, 2)
    if lt < c1:  # el corazón late, pero aviso de peligro en otra parte
        heart(cr, 540, 880, 150, RED, 1, 1 + 0.08 * max(0, math.sin(t * 6)) ** 8)
        cr.move_to(360, 1100); cr.line_to(720, 660); cr.set_source_rgba(1, 1, 1, ramp(lt, 1.0, 1.4)); cr.set_line_width(18); cr.stroke()
        label_box(cr, "EL PELIGRO NO ES ESTE", 540, 1540, 44, WHITE, ramp(lt, 0.8, 1.2))
    elif lt < c2:
        k = ramp(lt, c1, c1 + 0.6)
        blink = 0.5 + 0.5 * math.sin(t * 8)
        head(cr, 520, lerp(1000, 900, k), lerp(1.4, 1.9, k), t, stem_on=0.15 + 0.15 * blink)
        label_box(cr, "CENTRO DE LA RESPIRACIÓN: APAGADO", 540, 1540, 38, RED, ramp(lt, c1 + 0.5, c1 + 0.9))
    else:
        lungs(cr, 540, 820, 1.5, 0)
        o2 = lerp(98, 60, ramp(lt, c2, c2 + 2.6))
        heart(cr, 540, 1120, 60 * (1 - 0.0 * o2), (int(lerp(235, 90, ramp(lt, c2 + 1.4, c2 + 2.8))), 52, 64), 1, 1 + 0.08 * max(0, math.sin(t * 6)) ** 8)
        label_box(cr, f"OXÍGENO {int(o2)} %", 540, 1540, 52, RED)
    return glow(to_bgr(s_), 0.45)

def sc_oido(t, lt, s):
    s_, cr = surf(); bg(cr)
    # ondas del trueno
    for i in range(7):
        r = ((lt * 500 + i * 140) % 980)
        cr.arc(80, 950, r, -0.9, 0.9); cr.set_source_rgba(*rgb(RED), 0.7 * (1 - r / 980)); cr.set_line_width(14); cr.stroke()
    # conducto auditivo y tímpano estilizados
    rrect(cr, 380, 880, 360, 140, 70); cr.set_source_rgb(*rgb((60, 26, 34))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(SKIN)); cr.set_line_width(7); cr.stroke()
    crack = ramp(lt, 1.4, 1.8); wob = 18 * math.sin(lt * 30) * (1 - crack)
    cr.save(); cr.translate(760, 950); cr.scale(0.35, 1); cr.arc(0, 0, 150, 0, 6.283); cr.restore()
    cr.set_source_rgb(*rgb((235, 200, 205))); cr.fill()
    cr.move_to(760 + wob, 810); cr.curve_to(790 + wob, 900, 790 + wob, 1000, 760 + wob, 1090)
    cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
    if crack:
        rng = np.random.default_rng(5); cr.set_source_rgba(*rgb(RED), crack); cr.set_line_width(7)
        for k in range(6):
            x, y = 765, 950; cr.move_to(x, y)
            a = k / 6 * 6.283
            for j in range(4):
                x += math.cos(a + rng.normal() * 0.5) * 18 * crack; y += math.sin(a + rng.normal() * 0.5) * 38 * crack; cr.line_to(x, y)
            cr.stroke()
    # caracol
    cr.save(); cr.translate(900, 1060)
    for i in range(40):
        a = i * 0.35; r = 70 - i * 1.6
        cr.line_to(math.cos(a) * r, math.sin(a) * r)
    cr.restore(); cr.set_source_rgba(1, 1, 1, 0.6); cr.set_line_width(6); cr.stroke()
    label_box(cr, "50–80 %: TÍMPANO ROTO", 540, 1540, 50, RED, ramp(lt, 2.0, 2.4))
    return glow(to_bgr(s_), 0.45)

def sc_piernas(t, lt, s):
    s_, cr = surf(); bg(cr)
    k = ramp(lt, 0.3, 2.2)
    legc = tuple(int(lerp(a, b, k)) for a, b in zip((46, 20, 28), (70, 110, 190)))
    figure(cr, 540, 20 - 120 * ease(min(1, lt / 4)), 1.75, fill=(46, 20, 28), legs_col=legc)
    rng = np.random.default_rng(8)
    for i in range(int(40 * k)):  # escarcha
        x = 380 + rng.random() * 320; y = 900 + rng.random() * 450
        circle(cr, x, y, 4 + rng.random() * 5, (210, 230, 255), 0.7 * k)
    # reloj de horas
    cx, cy = 880, 560
    circle(cr, cx, cy, 90, (20, 10, 14)); cr.arc(cx, cy, 90, 0, 6.283); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
    a = lt * 2.2
    cr.move_to(cx, cy); cr.line_to(cx + math.sin(a) * 70, cy - math.cos(a) * 70); cr.set_line_width(6); cr.stroke()
    cr.move_to(cx, cy); cr.line_to(cx + math.sin(a / 12) * 45, cy - math.cos(a / 12) * 45); cr.set_source_rgb(*rgb(RED)); cr.set_line_width(9); cr.stroke()
    label_box(cr, "QUERAUNOPARÁLISIS", 540, 1540, 50, (120, 170, 255), ramp(lt, 1.6, 2.0))
    label_box(cr, "TEMPORAL · DURA HORAS", 540, 1635, 36, WHITE, ramp(lt, 2.4, 2.8))
    return glow(to_bgr(s_), 0.4)

def sc_helecho(t, lt, s):
    s_, cr = surf(); c1 = cue(s, 1)
    skin_bg(cr)
    zoom = 1 + 0.04 * lt
    cr.save(); cr.translate(540, 900); cr.scale(zoom, zoom); cr.translate(-540, -900)
    fern(cr, ramp(lt, 0.4, c1 + 0.3))
    cr.restore()
    cr.rectangle(0, 0, W, H); cr.set_source(dib.radial(cr, 540, 900, 1300, [(0.4, (0, 0, 0), 0), (1, (20, 6, 10), 0.85)])); cr.fill()
    if lt > c1:
        label_box(cr, "FIGURAS DE LICHTENBERG", 540, 1540, 50, RED, ramp(lt, c1, c1 + 0.4))
    return glow(to_bgr(s_), 0.25)

def sc_final(t, lt, s):
    s_, cr = surf()
    D = s["end"] - s["start"]
    fade = ramp(lt, 0.6, 3.2)
    skin_bg(cr)
    fern(cr, 1.0, 1 - fade)
    cr.rectangle(0, 0, W, H); cr.set_source(dib.radial(cr, 540, 900, 1300, [(0.4, (0, 0, 0), 0), (1, (20, 6, 10), 0.85)])); cr.fill()
    label_box(cr, "DÍA 1" if fade < 0.5 else "DÍA 2", 540, 1540, 56, RED, 1 - ramp(lt, 3.4, 3.7))
    # vuelve la tormenta para cerrar el bucle
    st = ramp(lt, 3.3, 4.2)
    if st:
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(*rgb((14, 10, 18)), st); cr.fill()
        clouds(cr, t, 230, st)
        rain(cr, t, 0.5 * st)
        figure(cr, 540, 720, 0.68, fill=DARK, line=tuple(int(c * st * (1 - ramp(lt, 5.0, 5.4))) for c in SKIN))
        if lt > 4.6:
            f = 1 - ramp(lt, 4.6, 4.95)
            cr.rectangle(0, 0, W, H); cr.set_source_rgba(1, 0.9, 0.95, 0.35 * f); cr.fill()
            bolt(cr, 620, 260, 600, 700, 3, a=f, w=10, upto=1.0)
    return glow(to_bgr(s_), 0.4)
