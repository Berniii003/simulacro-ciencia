"""Largo BILLETE SOLO IDA 01 (SERIE): ¿Sobrevivirías al Titanic? Tu billete de tercera decide.
Escenas cairo 1920x1080. Estilo: grabado histórico sepia con tramas de tinta y acentos rojos."""
import os, math, numpy as np, cv2
import vert
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp, ARCH, MONT
import dib
from dib import circle, glow_dot, rrect, rgb, radial, vgrad
from canales import CANALES
from sh_pompeya import INK, RED, GOLD, mix, fin, hatch, figure, PAPER0, PAPER1

HERE = os.path.dirname(os.path.abspath(__file__))
CANAL = "billete"
C = CANALES[CANAL]
NAME = "L2_titanic"
VOZ = HERE + "/L2_titanic_voz.json"
ROOT = 41.0
CAPITULOS = {"muelle": "El billete", "vigia": "23:40", "botes": "Botes para la mitad", "siete": "El primer bote",
             "giro": "La verdad de la tercera", "agua": "Dos grados bajo cero", "cuentas": "Las cuentas"}
SFX = {"choque": "boom", "compart": "hit", "reglas": "hit", "cohetes": "whoosh", "segunda": "hit",
       "rotura": "boom", "helada": "whoosh", "millvina": "hit", "final": "whoosh"}

vert.AMBER = GOLD
WHITE = (255, 255, 255); TAU = 6.2832
NIGHT0, NIGHT1 = (40, 34, 30), (16, 14, 14)
SEA_D, SEA_L = (52, 56, 58), (120, 124, 116)
HULL = (30, 26, 24); SUPER = (232, 222, 200); FUN = (205, 150, 80)
ACC = ("TERCERA", "3ª", "TÚ", "BILLETE", "ICEBERG", "BOTES", "1.178", "2.200", "LEY", "MAPA", "27", "65", "NO", "MUJERES",
       "NIÑOS", "−2", "°C", "LOWE", "CARPATHIA", "MILLVINA", "PROBABLEMENTE", "MEDUSA", "DECIDE", "MINUTOS", "HORAS",
       "ÚLTIMO", "CANDADO", "DISTANCIA", "PRIMERO", "SEIS", "CINCO", "CUATRO", "ÚLTIMA")

def cue(s, i): return s["cues"][i] if len(s["cues"]) > i else 999.0
def pop(lt, t0, d=0.35): return ramp(lt, t0, t0 + d)
def win(lt, a, b, d=0.35): return pop(lt, a, d) * (1 - pop(lt, b, d))

def T(fr, text, x, y, size=84, a=1.0, color=WHITE, font=ARCH, maxw=1500, scale=1.0, accent=ACC, stroke=None, wght=None):
    if a <= 0.01: return
    if y < 175 and size >= 56: y = 175
    r = vert.text_rgba(text, size, font, color, stroke if stroke is not None else max(4, size // 9), maxw, accent, 1.08, wght)
    vert.blit(fr, r[0], x, y, a, scale)

def L(fr, text, x, y, a=1.0, size=40, color=(226, 92, 70)):
    T(fr, text, x, y, size, a, color, MONT, 1400, 1.0, None, 5, 800)

# ---------- marco ----------
def begin(night=0.0):
    sf, cr = surf()
    dib.fill_bg(cr, mix(PAPER0, NIGHT0, night), mix(PAPER1, NIGHT1, night))
    return sf, cr

def finish(sf, g=0.2): return fin(sf, g)

def cam(cr, z=1.0, cx=W / 2, cy=H / 2, dx=0, dy=0, rot=0.0):
    cr.translate(cx + dx, cy + dy); cr.rotate(rot); cr.scale(z, z); cr.translate(-cx, -cy)

_ST = np.random.default_rng(8)
_STARS = np.c_[_ST.random(220) * W, _ST.random(220) * H * 0.6, _ST.random(220) * 1.8 + 0.6, _ST.random(220)]
def stars(cr, t, a=1.0):
    for x, y, r, ph in _STARS:
        circle(cr, x, y, r, (240, 228, 200), a * (0.5 + 0.4 * math.sin(t * 1.5 + ph * 30)))

def sea(cr, y, t, night=1.0, a=1.0, amp=7, n=5, calm=False, x0=0, x1=W):
    for j in range(n):
        yy = y + j * (34 + j * 10)
        cr.move_to(x0, H + 40); cr.line_to(x0, yy)
        for x in range(int(x0), int(x1) + 24, 24):
            cr.line_to(x, yy + (amp * (0.3 if calm else 1)) * math.sin(x * 0.013 + t * 1.1 + j * 1.9))
        cr.line_to(x1, H + 40); cr.close_path()
        c = mix(mix(SEA_L, SEA_D, 0.5 + 0.5 * j / n), (14, 16, 18), night * 0.75)
        cr.set_source_rgba(*rgb(c), a); cr.fill_preserve()
        cr.set_source_rgba(*rgb(INK if night < 0.5 else (8, 8, 8)), 0.6 * a); cr.set_line_width(2.2); cr.stroke()
    if calm:  # reflejos de espejo
        cr.set_line_width(2)
        for k in range(30):
            xx = (k * 173 + t * 12) % W; yy = y + 30 + (k * 53) % 260
            cr.move_to(xx, yy); cr.line_to(xx + 40, yy); cr.set_source_rgba(0.9, 0.85, 0.7, 0.18 * a); cr.stroke()

def titanic(cr, x, y, s=1.0, t=0.0, night=0.0, tilt=0.0, lights=0.0, smoke=True, stern_only=False, bow_only=False):
    """Trasatlántico de perfil, proa a la derecha. (x,y) = centro en la línea de flotación."""
    cr.save(); cr.translate(x, y); cr.rotate(tilt); cr.scale(s, s)
    if stern_only: cr.rectangle(-900, -800, 900, 1400); cr.clip()
    if bow_only: cr.rectangle(0, -800, 900, 1400); cr.clip()
    hull_c = mix(HULL, (8, 8, 8), night * 0.5)
    # obra viva roja (bajo la flotación)
    cr.move_to(-760, 0); cr.line_to(760, 0); cr.line_to(735, 60); cr.line_to(-700, 60); cr.curve_to(-740, 50, -760, 25, -760, 0)
    cr.set_source_rgb(*rgb(mix(RED, (40, 14, 10), night * 0.5))); cr.fill()
    # casco
    cr.move_to(-770, -120); cr.line_to(745, -132); cr.line_to(785, -138); cr.line_to(760, 0); cr.line_to(-760, 0)
    cr.curve_to(-775, -30, -790, -80, -770, -120); cr.close_path()
    cr.set_source_rgb(*rgb(hull_c)); cr.fill_preserve()
    cr.save(); cr.clip(); hatch(cr, -800, -140, 800, 0, 9, 0.9, 0.25, 1.4, (90, 80, 70)); cr.restore()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    # superestructura
    sc = mix(SUPER, (70, 64, 58), night * 0.7)
    cr.rectangle(-560, -170, 1080, 48); cr.set_source_rgb(*rgb(sc)); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(2.5); cr.stroke()
    cr.rectangle(-470, -205, 880, 36); cr.set_source_rgb(*rgb(sc)); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.stroke()
    # botes en la cubierta
    for k in range(8):
        for sgn in (-1, 1):
            bx = sgn * (90 + k * 44) - 15
            if abs(bx) > 420: continue
            rrect(cr, bx, -222, 32, 14, 6); cr.set_source_rgb(*rgb(mix((240, 236, 222), (90, 84, 78), night * 0.7))); cr.fill()
    # chimeneas
    for k, fx in enumerate((-300, -100, 100, 300)):
        cr.move_to(fx - 34, -205); cr.line_to(fx - 56, -400); cr.line_to(fx + 12, -400); cr.line_to(fx + 34, -205); cr.close_path()
        cr.set_source_rgb(*rgb(mix(FUN, (60, 44, 30), night * 0.6))); cr.fill_preserve()
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(2.5); cr.stroke()
        cr.move_to(fx - 51, -360); cr.line_to(fx - 56, -400); cr.line_to(fx + 12, -400); cr.line_to(fx + 17, -360); cr.close_path()
        cr.set_source_rgb(*rgb((20, 18, 16))); cr.fill()
        if smoke and k < 3:
            for j in range(5):
                ph = (t * 0.35 + j / 5) % 1
                circle(cr, fx - 30 - ph * 260, -410 - ph * 90, 16 + ph * 40, mix((120, 110, 100), (60, 56, 52), night), 0.35 * (1 - ph))
    # mástiles y cable de antena
    for mx, mh in ((-640, 520), (560, 560)):
        cr.move_to(mx, -130); cr.line_to(mx - 20, -130 - mh); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(5); cr.stroke()
    cr.move_to(-660, -650); cr.line_to(540, -690); cr.set_line_width(1.5); cr.stroke()
    # ojos de buey
    if lights > 0:
        for row, yy in enumerate((-100, -70, -42, -150, -190)):
            for k in range(-34, 35):
                xx = k * 21 + (row % 2) * 10
                if row >= 3 and abs(xx) > (520 if row == 3 else 420): continue
                if abs(xx) > 740: continue
                h_ = (k * 7919 + row * 104729) % 97
                if h_ < 25: continue
                circle(cr, xx, yy, 3.4, (255, 220, 140), lights * (0.75 + 0.25 * math.sin(t * 3 + k)))
    cr.restore()

def iceberg(cr, x, y, s=1.0, night=1.0, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    pts = [(-260, 0), (-210, -90), (-160, -120), (-120, -240), (-60, -280), (-10, -230), (40, -330), (90, -250), (150, -200), (200, -110), (270, 0)]
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.close_path()
    cr.set_source_rgba(*rgb(mix((236, 232, 220), (120, 124, 126), night * 0.6)), a); cr.fill_preserve()
    cr.save(); cr.clip(); cr.rectangle(0, -340, 300, 340); cr.clip(); hatch(cr, 0, -340, 300, 0, 8, 2.2, 0.35 * a); cr.restore()
    cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(3); cr.stroke()
    cr.restore()

def lifeboat(cr, x, y, s=1.0, n=0, cap=12, night=0.0, canvas=False, lantern=False, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-120, -24); cr.line_to(120, -24); cr.curve_to(110, 10, 80, 22, 50, 24); cr.line_to(-50, 24); cr.curve_to(-80, 22, -110, 10, -120, -24); cr.close_path()
    cr.set_source_rgb(*rgb(mix((236, 230, 212) if not canvas else (200, 186, 150), (90, 84, 76), night * 0.6))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    cr.move_to(-112, -12); cr.line_to(112, -12); cr.set_line_width(1.5); cr.stroke()
    for k in range(cap):
        px = -96 + k * (192 / max(1, cap - 1))
        if k < n:
            circle(cr, px, -38, 7, INK); cr.rectangle(px - 6, -32, 12, 10); cr.set_source_rgb(*rgb(INK)); cr.fill()
    if lantern:
        cr.move_to(110, -24); cr.line_to(110, -80); cr.set_line_width(3); cr.stroke()
        glow_dot(cr, 110, -84, 40, (255, 210, 120), 0.7 + 0.2 * math.sin(t * 5)); circle(cr, 110, -84, 6, (255, 230, 160))
    cr.restore()

def person_icon(cr, x, y, s, c, a=1.0):
    circle(cr, x, y - 26 * s, 9 * s, c, a)
    rrect(cr, x - 10 * s, y - 15 * s, 20 * s, 30 * s, 6 * s); cr.set_source_rgba(*rgb(c), a); cr.fill()

def clock_big(fr, text, x, y, a=1.0, size=120):
    T(fr, text, x, y, size, a, GOLD, ARCH, 900, 1.0, (), 10)

def section(cr, x0, y0, w, h, night=0.0, flood=0.0, nflood=0, tilt=0.0):
    """Corte longitudinal del barco: cubiertas, mamparos, botes arriba. Proa a la derecha."""
    cr.save()
    cr.translate(x0 + w / 2, y0 + h / 2); cr.rotate(tilt); cr.translate(-(x0 + w / 2), -(y0 + h / 2))
    cr.move_to(x0, y0); cr.line_to(x0 + w, y0 - 10); cr.line_to(x0 + w + 40, y0 - 14); cr.line_to(x0 + w, y0 + h)
    cr.line_to(x0 + 40, y0 + h); cr.curve_to(x0 + 10, y0 + h - 10, x0 - 10, y0 + h * 0.5, x0, y0); cr.close_path()
    cr.set_source_rgb(*rgb(mix((228, 214, 182), (70, 62, 54), night))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    nd = 7
    for k in range(1, nd):
        yy = y0 + h * k / nd
        cr.move_to(x0 + 10, yy); cr.line_to(x0 + w, yy); cr.set_line_width(1.6); cr.set_source_rgba(*rgb(INK), 0.6); cr.stroke()
    nb = 16
    for k in range(1, nb):
        xx = x0 + w * k / nb
        cr.move_to(xx, y0 + h * 0.35); cr.line_to(xx, y0 + h); cr.set_line_width(3 if k else 1); cr.set_source_rgba(*rgb(INK), 0.85); cr.stroke()
    # agua en los compartimentos de proa
    if nflood > 0:
        for k in range(nflood):
            i = nb - 1 - k
            lev = min(1.0, max(0.0, flood * nflood - k))
            if lev <= 0: continue
            xa = x0 + w * i / nb; hh = h * 0.65 * lev
            cr.rectangle(xa + 2, y0 + h - hh, w / nb - 4, hh); cr.set_source_rgba(*rgb((70, 96, 110)), 0.85); cr.fill()
    cr.restore()

# ---------- escenas ----------
def sc_frio(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t)
    z = lerp(1.0, 1.25, ease(lt / 34)); tilt = lerp(0.05, 0.12, ease(lt / 34))
    cr.save(); cam(cr, z, W * 0.55, H * 0.6)
    titanic(cr, W * 0.5, H * 0.66, 0.85, t, 1.0, tilt, 1.0 - 0.3 * pop(lt, cue(s, 4)), smoke=False)
    sea(cr, H * 0.66, t, 1.0)
    # marcador TÚ en el extremo de abajo
    k = pop(lt, cue(s, 3))
    if k > 0:
        px, py = W * 0.5 - 560 * 0.85, H * 0.66 - 70
        cr.arc(px, py, 26 + 6 * math.sin(t * 6), 0, TAU); cr.set_source_rgba(*rgb(RED), 0.9 * k); cr.set_line_width(6); cr.stroke()
        circle(cr, px, py, 9, RED, k)
    cr.restore()
    fr = finish(sf, 0.35)
    T(fr, "TU BILLETE DECIDE", W / 2, 200, 104, win(lt, 0.1, cue(s, 1)))
    T(fr, "14 DE ABRIL DE 1912", W / 2, 200, 84, win(lt, cue(s, 1), cue(s, 3)), GOLD)
    if k > 0:
        px, py = W * 0.5 - 560 * 0.85, H * 0.66 - 70
        L(fr, "TÚ", W * 0.55 + (px - W * 0.55) * z, H * 0.6 + (py - 90 - H * 0.6) * z, k * (1 - pop(lt, cue(s, 4))), 54)
    T(fr, "≈ 1.500 MUERTOS", W / 2, 200, 96, win(lt, cue(s, 4), cue(s, 5)), (240, 90, 70))
    T(fr, "¿CUÁNTAS POSIBILIDADES TENÍAS?", W / 2, 200, 84, win(lt, cue(s, 5), cue(s, 6)))
    T(fr, "BILLETE SOLO IDA", W / 2, 420, 130, pop(lt, cue(s, 6)), GOLD)
    T(fr, "EPISODIO 1 · TITANIC", W / 2, 560, 60, pop(lt, cue(s, 6) + 0.4))
    return fr

def sc_muelle(t, lt, s):
    sf, cr = begin(0.0)
    m = pop(lt, cue(s, 3), 0.8)
    if m < 1:
        cr.save(); cam(cr, lerp(1.0, 1.1, lt / 20), W * 0.5, H * 0.6, -40 * lt / 20)
        # muelle y barco
        titanic(cr, W * 0.55, H * 0.7, 1.05, t, 0.0)
        cr.rectangle(0, H * 0.72, W, H); cr.set_source_rgb(*rgb((170, 142, 100))); cr.fill()
        cr.save(); cr.rectangle(0, H * 0.72, W, H); cr.clip(); hatch(cr, 0, H * 0.72, W, H, 12, 0.4, 0.25); cr.restore()
        cr.move_to(0, H * 0.72); cr.line_to(W, H * 0.72); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
        for i in range(22):
            x = (i * 97 + lt * (40 + (i % 3) * 15)) % (W + 200) - 100
            figure(cr, x, H * 0.86 + (i % 4) * 22, 0.9 + (i % 3) * 0.1, INK, bundle=(i % 2 == 0), walk=t * 6 + i)
        # gaviotas
        for i in range(5):
            gx = (i * 380 + t * 60) % (W + 100) - 50; gy = 200 + 60 * math.sin(t + i)
            cr.move_to(gx - 18, gy); cr.curve_to(gx - 8, gy - 12, gx - 2, gy - 6, gx, gy); cr.curve_to(gx + 2, gy - 6, gx + 8, gy - 12, gx + 18, gy)
            cr.set_source_rgb(*rgb(INK)); cr.set_line_width(2.5); cr.stroke()
        cr.restore()
    if m > 0:  # mapa de la ruta
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(*rgb(PAPER0), m); cr.fill()
        pts = [(1500, 430, "SOUTHAMPTON"), (1560, 560, "CHERBURGO"), (1290, 420, "QUEENSTOWN"), (260, 640, "NUEVA YORK")]
        # costas esquemáticas
        cr.set_source_rgba(*rgb(INK), 0.5 * m); cr.set_line_width(3)
        cr.move_to(1450, 250); cr.curve_to(1520, 330, 1480, 420, 1530, 470); cr.curve_to(1600, 480, 1650, 450, 1700, 470); cr.stroke()
        cr.move_to(1250, 330); cr.curve_to(1330, 360, 1330, 440, 1260, 470); cr.stroke()
        cr.move_to(1520, 600); cr.curve_to(1620, 560, 1700, 600, 1800, 640); cr.stroke()
        cr.move_to(120, 420); cr.curve_to(200, 560, 220, 700, 300, 860); cr.stroke()
        prog = ramp(lt, cue(s, 3), cue(s, 4) + 3)
        segs_ = len(pts) - 1; fpos = prog * segs_
        cr.set_source_rgba(*rgb(RED), m); cr.set_line_width(6); cr.set_dash([18, 12])
        cr.move_to(pts[0][0], pts[0][1])
        for i in range(1, len(pts)):
            f = min(1, max(0, fpos - (i - 1)))
            if f <= 0: break
            x0, y0 = pts[i - 1][:2]; x1, y1 = pts[i][:2]
            cr.line_to(lerp(x0, x1, f), lerp(y0, y1, f) - 60 * math.sin(f * math.pi) * (i == 3))
        cr.stroke(); cr.set_dash([])
        for i, (x, y, n) in enumerate(pts):
            if fpos >= i - 0.05: circle(cr, x, y, 12, RED, m)
    fr = finish(sf)
    L(fr, "SOUTHAMPTON · 10 DE ABRIL · MEDIODÍA", W / 2, 190, win(lt, 0.3, cue(s, 2)), 44)
    T(fr, "RUMBO A AMÉRICA", W / 2, 200, 84, win(lt, cue(s, 2), cue(s, 3)))
    if m > 0:
        pts = [(1500, 430, "SOUTHAMPTON"), (1560, 560, "CHERBURGO"), (1290, 420, "QUEENSTOWN"), (260, 640, "NUEVA YORK")]
        fpos = ramp(lt, cue(s, 3), cue(s, 4) + 3) * 3
        for i, (x, y, n) in enumerate(pts):
            L(fr, n, x, y + (50 if i != 2 else -50), m * pop(fpos, i - 0.05, 0.3), 34, INK)
    return fr

def ticket(cr, cx, cy, w, h, ang, stamp=0.0):
    cr.save(); cr.translate(cx, cy); cr.rotate(ang)
    rrect(cr, -w / 2, -h / 2, w, h, 14); cr.set_source_rgb(*rgb((244, 232, 204))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    rrect(cr, -w / 2 + 20, -h / 2 + 20, w - 40, h - 40, 8); cr.set_line_width(1.5); cr.stroke()
    cr.select_font_face("Montserrat", 0, 1)
    for txt, yy, sz in (("BILLETE DE PASAJE", -h / 2 + 80, 44), ("SOUTHAMPTON → NUEVA YORK", -h / 2 + 150, 34),
                        ("10 DE ABRIL DE 1912", -h / 2 + 200, 30)):
        cr.set_font_size(sz); xb, yb, ew, eh, _, _ = cr.text_extents(txt); cr.move_to(-ew / 2 - xb, yy); cr.show_text(txt)
    for k in range(6):
        cr.move_to(-w / 2 + 60, 40 + k * 26); cr.line_to(w / 2 - 260, 40 + k * 26); cr.set_line_width(1.2); cr.stroke()
    if stamp > 0:
        cr.save(); cr.translate(w / 2 - 150, 90); cr.rotate(-0.25); sc = lerp(1.8, 1.0, ease(stamp)); cr.scale(sc, sc)
        cr.arc(0, 0, 95, 0, TAU); cr.set_source_rgba(*rgb(RED), 0.9 * min(1, stamp * 2)); cr.set_line_width(8); cr.stroke()
        cr.set_font_size(70); txt = "3ª"; xb, yb, ew, eh, _, _ = cr.text_extents(txt); cr.move_to(-ew / 2 - xb, 20); cr.show_text(txt)
        cr.set_font_size(22); txt = "TERCERA CLASE"; xb, yb, ew, eh, _, _ = cr.text_extents(txt); cr.move_to(-ew / 2 - xb, 60); cr.show_text(txt)
        cr.restore()
    cr.restore()

def sc_billete(t, lt, s):
    sf, cr = begin(0.1)
    g = pop(lt, cue(s, 2), 0.6)
    if g < 1:
        z = lerp(0.9, 1.08, ease(lt / 12))
        cr.save(); cam(cr, z); ticket(cr, W / 2, H / 2 + 30, 1100, 560, -0.04 + 0.02 * math.sin(t * 0.5), ramp(lt, 1.0, 1.5)); cr.restore()
        if g > 0: cr.rectangle(0, 0, W, H); cr.set_source_rgba(*rgb(mix(PAPER0, NIGHT0, 0.1)), g); cr.fill()
    if g > 0:
        cols = 66; tot = 2200; third = 706
        for i in range(tot):
            cx = 200 + (i % cols) * 23.5; cy = 330 + (i // cols) * 18.5
            isr = i >= tot - third
            k = ramp(lt, cue(s, 2) + 0.6 + (i / tot) * 1.2, cue(s, 2) + 0.9 + (i / tot) * 1.2)
            circle(cr, cx, cy, 6, RED if (isr and lt > cue(s, 2) + 3) else INK, g * k * (1 if isr or lt < cue(s, 2) + 3 else 0.45))
    fr = finish(sf)
    T(fr, "SOLO UN PRECIO", W / 2, 200, 84, win(lt, cue(s, 0) + 1.2, cue(s, 1)))
    T(fr, "DÓNDE DUERMES · POR DÓNDE SUBES · A QUÉ DISTANCIA DE UN BOTE", W / 2, 200, 56, win(lt, cue(s, 1) + 1.5, cue(s, 2)), WHITE, ARCH, 1700)
    T(fr, "2.200 A BORDO", W / 2, 205, 88, g)
    T(fr, "706 EN TERCERA", W * 0.7, 1000 - 60, 64, pop(lt, cue(s, 2) + 3), (240, 90, 70))
    return fr

def bunk(cr, x, y, w, h):
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(7)
    cr.rectangle(x, y, w, h); cr.stroke()
    for yy in (y + h * 0.42, y + h * 0.92):
        rrect(cr, x + 8, yy - 30, w - 16, 30, 6); cr.set_source_rgb(*rgb((236, 228, 210))); cr.fill_preserve()
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(2.5); cr.stroke()
        cr.rectangle(x + 8, yy - 42, 70, 14); cr.set_source_rgb(*rgb((250, 246, 236))); cr.fill()

def sc_tercera(t, lt, s):
    sf, cr = begin(0.15)
    sway = 0.012 * math.sin(t * 0.8)
    cr.save(); cam(cr, lerp(1.0, 1.12, ease(lt / 19)), rot=sway)
    cr.rectangle(-50, -50, W + 100, H + 100); cr.set_source_rgb(*rgb((232, 226, 210))); cr.fill()
    cr.rectangle(-50, H * 0.82, W + 100, H); cr.set_source_rgb(*rgb((150, 120, 84))); cr.fill()
    cr.save(); cr.rectangle(-50, H * 0.82, W + 100, H); cr.clip(); hatch(cr, -50, H * 0.82, W + 50, H + 50, 30, 0.2, 0.3); cr.restore()
    # remaches del casco
    for k in range(40): circle(cr, k * 50, 120, 4, INK, 0.5)
    bunk(cr, 220, 300, 430, 600); bunk(cr, 1270, 300, 430, 600)
    # ojo de buey con el mar
    px, py = W / 2, 400
    cr.save(); cr.arc(px, py, 110, 0, TAU); cr.clip()
    cr.rectangle(px - 120, py - 120, 240, 240); cr.set_source_rgb(*rgb((150, 160, 160))); cr.fill()
    sea(cr, py + 10 + 14 * math.sin(t * 0.8), t, 0.3, 1.0, 9, 3, x0=px - 130, x1=px + 130)
    cr.restore()
    cr.arc(px, py, 110, 0, TAU); cr.set_source_rgb(*rgb((140, 110, 60))); cr.set_line_width(22); cr.stroke()
    for k in range(8): circle(cr, px + 128 * math.cos(k * TAU / 8), py + 128 * math.sin(k * TAU / 8), 6, INK)
    # lámpara
    la = 0.12 * math.sin(t * 1.3)
    cr.save(); cr.translate(W / 2, 0); cr.rotate(la)
    cr.move_to(0, 0); cr.line_to(0, 620); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    glow_dot(cr, 0, 650, 160, (255, 220, 150), 0.5); circle(cr, 0, 650, 18, (255, 236, 190))
    cr.restore()
    # maleta
    rrect(cr, 760, 820, 220, 120, 10); cr.set_source_rgb(*rgb((150, 104, 60))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    cr.restore()
    fr = finish(sf)
    L(fr, "CUBIERTAS BAJAS · EXTREMO DEL BARCO", W / 2, 190, win(lt, 0.3, cue(s, 2)), 44)
    T(fr, "COMEDOR, MANTELES, AGUA CORRIENTE", W / 2, 200, 70, win(lt, cue(s, 2) + 1, cue(s, 3)))
    T(fr, "4 DÍAS DE CALMA", W / 2, 200, 90, pop(lt, cue(s, 3)), GOLD)
    return fr

def sc_avisos(t, lt, s):
    sf, cr = begin(0.95)
    stars(cr, t)
    x = lerp(W * 0.3, W * 0.62, lt / 21)
    titanic(cr, x, H * 0.64, 0.42, t, 1.0, 0.0, 1.0)
    sea(cr, H * 0.64, t, 1.0, calm=True)
    nw = int(min(5, max(0, (lt - cue(s, 1)) / 1.3 + 1))) if lt > cue(s, 1) else 0
    for i in range(nw):
        sx = [180, 1750, 320, 1600, 1000][i]; sy = H * 0.62
        circle(cr, sx, sy, 5, (255, 220, 140))
        for r in range(3):
            rr = ((t * 80 + r * 60) % 180) + 20
            cr.arc(sx, sy, rr, math.pi * 1.1, math.pi * 1.9); cr.set_source_rgba(1, 0.85, 0.55, 0.5 * (1 - rr / 200)); cr.set_line_width(3); cr.stroke()
    fr = finish(sf, 0.35)
    T(fr, "HIELO EN LA RUTA", W / 2, 200, 90, win(lt, cue(s, 1), cue(s, 2)), WHITE)
    T(fr, f"AVISOS: {max(1, nw)}", W / 2, 200, 96, win(lt, cue(s, 2), cue(s, 3)), GOLD)
    T(fr, "SIN LUNA · MAR DE ESPEJO", W / 2, 200, 80, win(lt, cue(s, 3), cue(s, 4)))
    T(fr, "NO FRENA", W / 2, 330, 90, win(lt, cue(s, 3) + 2.5, cue(s, 4)), (240, 90, 70))
    return fr

def sc_vigia(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t, 0.8)
    z = lerp(1.0, 1.3, ease(lt / 15))
    cr.save(); cam(cr, z, W * 0.35, H * 0.4)
    # mástil y cofa
    cr.move_to(W * 0.35, H + 50); cr.line_to(W * 0.35 - 30, -100); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(26); cr.stroke()
    shake = 6 * math.sin(t * 60) * win(lt, cue(s, 2), cue(s, 2) + 1.2, 0.1)
    rrect(cr, W * 0.35 - 150 + shake, H * 0.38, 270, 120, 16); cr.set_source_rgb(*rgb((60, 50, 40))); cr.fill_preserve()
    cr.set_source_rgb(*rgb((10, 8, 8))); cr.set_line_width(4); cr.stroke()
    figure(cr, W * 0.35 - 70, H * 0.38, 1.3, (10, 8, 8)); figure(cr, W * 0.35 + 40, H * 0.38, 1.3, (10, 8, 8))
    # campana
    bx, by = W * 0.35 + 150, H * 0.33
    cr.save(); cr.translate(bx, by); cr.rotate(0.5 * math.sin(t * 14) * win(lt, cue(s, 2), cue(s, 2) + 1.5, 0.1))
    cr.move_to(-26, 40); cr.curve_to(-26, -10, -14, -34, 0, -34); cr.curve_to(14, -34, 26, -10, 26, 40); cr.close_path()
    cr.set_source_rgb(*rgb(GOLD)); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke(); cr.restore()
    cr.restore()
    # sombra delante
    k = ramp(lt, cue(s, 1) + 2, cue(s, 3) + 1.5)
    iceberg(cr, lerp(W * 0.95, W * 0.75, k), H * 0.9, lerp(0.6, 1.6, k), 1.0, 0.3 + 0.7 * k)
    sea(cr, H * 0.9, t, 1.0)
    fr = finish(sf, 0.3)
    clock_big(fr, "23:39", W * 0.75, 220, win(lt, 0.3, cue(s, 3)), 110)
    L(fr, "FREDERICK FLEET, VIGÍA", W * 0.75, 320, win(lt, cue(s, 1) + 2, cue(s, 3)), 40)
    T(fr, "«¡ICEBERG, JUSTO DELANTE!»", W / 2, 220, 96, pop(lt, cue(s, 3)), (240, 90, 70))
    return fr

def sc_choque(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t, 0.6)
    imp = cue(s, 1)
    sh = 7 * math.sin(t * 50) * win(lt, imp, imp + 2.5, 0.1)
    cr.save(); cam(cr, lerp(1.25, 1.05, ease(lt / 17)), W * 0.5, H * 0.6, sh, sh * 0.5)
    rot = -0.06 * ramp(lt, 0, imp)
    pass_ = ramp(lt, 0, 16)
    iceberg(cr, lerp(W * 1.15, W * -0.1, pass_), H * 0.68, 1.5, 1.0)
    titanic(cr, W * 0.45, H * 0.7, 1.1, t, 1.0, rot, 1.0)
    # chispas del roce
    if imp < lt < imp + 6:
        rng = np.random.default_rng(int(t * 30))
        for i in range(30):
            xx = W * 0.45 + 300 + rng.random() * 500 - (lt - imp) * 60; yy = H * 0.7 - rng.random() * 60
            circle(cr, xx, yy, 2 + rng.random() * 3, (255, 210, 150), 0.8 * rng.random())
    sea(cr, H * 0.7, t, 1.0)
    cr.restore()
    fr = finish(sf, 0.3)
    clock_big(fr, "23:40", W / 2, 220, win(lt, 0.2, cue(s, 2)), 140)
    T(fr, "LO ROZA", W / 2, 370, 90, win(lt, imp, cue(s, 2)), (240, 90, 70))
    T(fr, "TÚ CASI NO NOTAS NADA", W / 2, 220, 90, pop(lt, cue(s, 2)))
    return fr

def sc_hielo(t, lt, s):
    sf, cr = begin(0.9)
    cut = pop(lt, cue(s, 3), 0.8)
    cr.save(); cam(cr, lerp(1.0, 1.08, lt / 17), W / 2, H * 0.4, 0, -260 * cut)
    # cubierta de proa
    cr.rectangle(0, H * 0.62, W, 60); cr.set_source_rgb(*rgb((110, 92, 70))); cr.fill()
    cr.save(); cr.rectangle(0, H * 0.62, W, 60); cr.clip(); hatch(cr, 0, H * 0.62, W, H * 0.62 + 60, 40, 0.0001, 0.3); cr.restore()
    cr.rectangle(0, H * 0.45, W, 12); cr.set_source_rgb(*rgb((180, 170, 150))); cr.fill()
    for k in range(25): cr.rectangle(k * 80, H * 0.45, 6, H * 0.17); cr.fill()
    rng = np.random.default_rng(5)
    for i in range(26):
        ix = rng.random() * W; iy = H * 0.62 + 8 + rng.random() * 40; r = 8 + rng.random() * 20
        if i == 3: ix = W * 0.5 + 200 * math.sin(t * 1.2); iy = H * 0.62 + 20 - abs(80 * math.sin(t * 2.4))
        cr.save(); cr.translate(ix, iy); cr.rotate(i)
        cr.move_to(-r, 0); cr.line_to(-r * 0.3, -r * 0.8); cr.line_to(r * 0.7, -r * 0.5); cr.line_to(r, r * 0.3); cr.line_to(0, r * 0.5); cr.close_path()
        cr.set_source_rgb(*rgb((228, 230, 226))); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(2); cr.stroke(); cr.restore()
    for i in range(7):
        figure(cr, 300 + i * 220 + 15 * math.sin(t + i), H * 0.62 + 6, 1.4, (30, 26, 22), walk=(t * 3 + i) * (i % 2))
    # corte: agua entrando abajo
    yy = H * 0.62 + 60
    cr.rectangle(0, yy, W, H); cr.set_source_rgb(*rgb((60, 52, 46))); cr.fill()
    for k in range(5):
        cr.rectangle(0, yy + 70 + k * 130, W, 6); cr.set_source_rgb(*rgb((30, 26, 22))); cr.fill()
    lev = ramp(lt, cue(s, 3) - 0.5, cue(s, 3) + 3)
    cr.rectangle(0, yy + 560 - 330 * lev, W, 600); cr.set_source_rgba(*rgb((70, 96, 110)), 0.9 * cut); cr.fill()
    for i in range(12):
        jx = 200 + i * 140; jy = yy + 540 - 330 * lev
        cr.move_to(jx, yy + 400); cr.curve_to(jx + 10, jy - 40, jx - 10, jy - 20, jx, jy); cr.set_source_rgba(0.8, 0.85, 0.9, 0.4 * cut); cr.set_line_width(4); cr.stroke()
    cr.restore()
    fr = finish(sf, 0.25)
    T(fr, "HIELO EN CUBIERTA", W / 2, 200, 88, win(lt, 0.3, cue(s, 2)))
    T(fr, "¿INSUMERGIBLE?", W / 2, 200, 100, win(lt, cue(s, 2), cue(s, 3)), GOLD)
    T(fr, "EL MAR YA ESTÁ ENTRANDO", W / 2, 200, 88, pop(lt, cue(s, 3) + 0.4), (240, 90, 70))
    return fr

def sc_compart(t, lt, s):
    sf, cr = begin(0.2)
    nfl = 4 if lt < cue(s, 2) else 5
    fl = ramp(lt, cue(s, 1), cue(s, 2)) * 0.8 if lt < cue(s, 2) else min(1.0, 0.64 + ramp(lt, cue(s, 2), cue(s, 3) + 6))
    tilt = 0.06 * ramp(lt, cue(s, 3), cue(s, 3) + 6)
    cr.save(); cam(cr, lerp(0.96, 1.04, lt / 14))
    section(cr, 160, 360, 1600, 420, 0.0, fl, nfl if lt > cue(s, 1) else 0, tilt)
    cr.restore()
    for k in range(16):
        x = 160 + 1600 * (k + 0.5) / 16
        if k >= 11 and lt > cue(s, 2): circle(cr, x, 840, 8, RED, pop(lt, cue(s, 2) + (15 - k) * 0.2))
    fr = finish(sf)
    L(fr, "16 COMPARTIMENTOS ESTANCOS", W / 2, 190, win(lt, 0.3, cue(s, 1)), 46, INK)
    T(fr, "4 INUNDADOS: FLOTA", W / 2, 200, 84, win(lt, cue(s, 1), cue(s, 2)))
    T(fr, "5 ABIERTOS", W / 2, 200, 110, win(lt, cue(s, 2), cue(s, 3)), (240, 90, 70))
    T(fr, "REBOSA AL SIGUIENTE", W / 2, 200, 88, pop(lt, cue(s, 3)))
    return fr

def sc_andrews(t, lt, s):
    sf, cr = begin(0.55)
    cr.save(); cam(cr, lerp(1.0, 1.1, lt / 18))
    # plano extendido
    cr.save(); cr.translate(W * 0.36, H * 0.6); cr.rotate(-0.05)
    cr.rectangle(-480, -230, 960, 460); cr.set_source_rgb(*rgb((60, 80, 110))); cr.fill()
    cr.set_source_rgba(0.9, 0.9, 0.95, 0.75); cr.set_line_width(2)
    cr.move_to(-420, -40); cr.line_to(420, -50); cr.line_to(400, 80); cr.line_to(-400, 80); cr.close_path(); cr.stroke()
    for k in range(1, 16): cr.move_to(-420 + k * 52, -40); cr.line_to(-420 + k * 52, 80); cr.stroke()
    for k in range(4): cr.rectangle(-180 + k * 110, -150, 40, 100); cr.stroke()
    cr.restore()
    figure(cr, W * 0.12, H * 0.84, 3.2, (24, 20, 16))
    # reloj de arena
    hx, hy = W * 0.78, H * 0.52; k = ramp(lt, cue(s, 1), 18)
    cr.save(); cr.translate(hx, hy)
    cr.move_to(-120, -200); cr.line_to(120, -200); cr.line_to(12, 0); cr.line_to(120, 200); cr.line_to(-120, 200); cr.line_to(-12, 0); cr.close_path()
    cr.set_source_rgba(1, 1, 1, 0.15); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(6); cr.stroke()
    top = lerp(170, 10, k)
    cr.move_to(-120 * (1 - top / 200) * 0.9 - 6, -top); cr.line_to(120 * (1 - top / 200) * 0.9 + 6, -top); cr.line_to(8, -6); cr.line_to(-8, -6); cr.close_path()
    cr.set_source_rgb(*rgb(GOLD)); cr.fill()
    bh = lerp(10, 150, k)
    cr.move_to(-120 * 0.9, 196); cr.line_to(120 * 0.9, 196); cr.line_to(0, 196 - bh); cr.close_path(); cr.fill()
    cr.move_to(0, 0); cr.line_to(0, 196 - bh); cr.set_source_rgb(*rgb(GOLD)); cr.set_line_width(4); cr.stroke()
    cr.restore()
    cr.restore()
    fr = finish(sf)
    L(fr, "THOMAS ANDREWS, EL DISEÑADOR", W * 0.36, 190, win(lt, 0.3, cue(s, 1)), 44)
    T(fr, "1–2 HORAS", W * 0.36, 230, 130, win(lt, cue(s, 1) + 1, cue(s, 3)), (240, 90, 70))
    T(fr, "¿CUÁNTOS BOTES HAY?", W / 2, 220, 100, pop(lt, cue(s, 3)), GOLD)
    return fr

def sc_botes(t, lt, s):
    sf, cr = begin(0.1)
    for i in range(20):
        k = pop(lt, 0.3 + i * 0.12, 0.25)
        if k <= 0: continue
        x = 230 + (i % 10) * 162; y = 380 + (i // 10) * 120
        lifeboat(cr, x, y + 30 * (1 - k), 0.6, 0, 12)
    # barras
    b = pop(lt, cue(s, 1), 0.6)
    if b > 0:
        cr.rectangle(220, 640, 1480 * 1178 / 2200 * ramp(lt, cue(s, 1), cue(s, 1) + 1.5), 80); cr.set_source_rgb(*rgb((236, 228, 206))); cr.fill_preserve()
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    b2 = pop(lt, cue(s, 2), 0.6)
    if b2 > 0:
        cr.rectangle(220, 780, 1480 * ramp(lt, cue(s, 2), cue(s, 2) + 1.5), 80); cr.set_source_rgb(*rgb(RED)); cr.fill_preserve()
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    if lt > cue(s, 3):
        k = pop(lt, cue(s, 3))
        cr.rectangle(220 + 1480 * 1178 / 2200, 760, 1480 * (1 - 1178 / 2200), 120); cr.set_source_rgba(*rgb(INK), 0.0)
        cr.set_dash([14, 10]); cr.set_source_rgba(*rgb(INK), k); cr.set_line_width(5); cr.stroke(); cr.set_dash([])
    fr = finish(sf)
    T(fr, "20 BOTES", W / 2, 200, 100, win(lt, 0.3, cue(s, 1)))
    T(fr, "1.178 PLAZAS", 220 + 740 * 1178 / 2200, 680, 56, b, INK, ARCH, 900, 1.0, (), 0)
    T(fr, "2.200 PERSONAS", W / 2, 820, 56, b2, WHITE)
    T(fr, "CASI LA MITAD SIN SITIO", W / 2, 200, 88, pop(lt, cue(s, 3)), (240, 90, 70))
    return fr

def sc_reglas(t, lt, s):
    sf, cr = begin(0.15)
    cr.save(); cam(cr, lerp(1.06, 0.98, ease(lt / 15)), rot=0.02)
    cr.rectangle(560, 140, 800, 860); cr.set_source_rgb(*rgb((246, 238, 216))); cr.fill_preserve()
    cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    cr.select_font_face("Montserrat", 0, 1); cr.set_font_size(40)
    for txt, yy in (("REGLAMENTO", 240), ("BOARD OF TRADE", 290)):
        xb, yb, ew, eh, _, _ = cr.text_extents(txt); cr.move_to(W / 2 - ew / 2 - xb, yy); cr.show_text(txt)
    for k in range(14):
        cr.move_to(640, 360 + k * 40); cr.line_to(1280 - (k % 3) * 80, 360 + k * 40); cr.set_line_width(2); cr.stroke()
    cr.restore()
    st = ramp(lt, cue(s, 2) + 1.5, cue(s, 2) + 2.0)
    if st > 0:
        cr.save(); cr.translate(W / 2, 640); cr.rotate(-0.18); sc = lerp(1.6, 1.0, ease(st)); cr.scale(sc, sc)
        rrect(cr, -330, -80, 660, 160, 14); cr.set_source_rgba(*rgb(RED), st); cr.set_line_width(10); cr.stroke()
        cr.set_font_size(76); txt = "CUMPLE LA LEY"; xb, yb, ew, eh, _, _ = cr.text_extents(txt); cr.move_to(-ew / 2 - xb, 26); cr.show_text(txt)
        cr.restore()
    fr = finish(sf)
    T(fr, "ERA LEGAL", W / 2, 200, 100, win(lt, 0.2, cue(s, 1)), (240, 90, 70))
    T(fr, "16 BOTES · 960 PERSONAS", W / 2, 470, 76, win(lt, cue(s, 1), cue(s, 2) + 1.5), RED)
    T(fr, "EL PROBLEMA ERA LA LEY", W / 2, 200, 84, pop(lt, cue(s, 2) + 3.5))
    return fr

MAZE = [(260, 760), (420, 760), (420, 660), (300, 660), (300, 560), (560, 560), (560, 470), (700, 470), (700, 380), (860, 380), (860, 300), (960, 300)]
def sc_mapa(t, lt, s):
    sf, cr = begin(0.35)
    cr.save(); cam(cr, lerp(1.0, 1.1, ease(lt / 25)), W * 0.4, H * 0.55)
    section(cr, 160, 280, 1600, 540, 0.25)
    # botes arriba en el centro
    for k in range(6): lifeboat(cr, 820 + k * 70, 262, 0.25, 0, 1)
    # camino de laberinto
    p = ramp(lt, cue(s, 2), cue(s, 4) + 3) * (len(MAZE) - 1)
    cr.move_to(*MAZE[0])
    for i in range(1, len(MAZE)):
        f = min(1, max(0, p - (i - 1)))
        if f <= 0: break
        x0, y0 = MAZE[i - 1]; x1, y1 = MAZE[i]; cr.line_to(lerp(x0, x1, f), lerp(y0, y1, f))
    cr.set_source_rgb(*rgb(RED)); cr.set_line_width(7); cr.set_dash([16, 10]); cr.stroke(); cr.set_dash([])
    # callejones sin salida
    for (a, b) in (((420, 660), (520, 660)), ((300, 560), (200, 560)), ((700, 380), (620, 380))):
        if p > 2: cr.move_to(*a); cr.line_to(*b); cr.set_source_rgba(*rgb(INK), 0.6); cr.set_line_width(4); cr.stroke()
    pulse = 22 + 5 * math.sin(t * 6)
    cr.arc(MAZE[0][0], MAZE[0][1], pulse, 0, TAU); cr.set_source_rgb(*rgb(RED)); cr.set_line_width(5); cr.stroke(); circle(cr, *MAZE[0], 9, RED)
    cr.restore()
    fr = finish(sf)
    L(fr, "TÚ", 260 + 0, 830, 1.0 - pop(lt, cue(s, 1)), 50)
    T(fr, "LOS BOTES: ARRIBA DEL TODO", W / 2, 200, 76, win(lt, cue(s, 1), cue(s, 3)))
    T(fr, "UN LABERINTO", W / 2, 200, 96, win(lt, cue(s, 3), cue(s, 4)), GOLD)
    T(fr, "NI UN SIMULACRO CON LOS BOTES", W / 2, 200, 80, pop(lt, cue(s, 4)), (240, 90, 70))
    return fr

def sc_siete(t, lt, s):
    sf, cr = begin(0.95)
    stars(cr, t, 0.6)
    cr.save(); cam(cr, lerp(1.0, 1.1, lt / 20), W * 0.5, H * 0.5)
    # costado del barco (casco enorme)
    cr.rectangle(0, 0, W * 0.45, H); cr.set_source_rgb(*rgb((24, 22, 20))); cr.fill()
    for r_ in range(6):
        for k in range(12):
            circle(cr, 60 + k * 70, 160 + r_ * 120, 7, (255, 220, 140), 0.85)
    cr.rectangle(0, 0, W * 0.45, 60); cr.set_source_rgb(*rgb((200, 190, 170))); cr.fill()
    # pescante y bote bajando
    d = ramp(lt, cue(s, 1), 20)
    by = lerp(140, 760, d)
    cr.move_to(W * 0.45, 60); cr.curve_to(W * 0.5, 20, W * 0.56, 40, W * 0.56, 90); cr.set_source_rgb(*rgb((180, 170, 150))); cr.set_line_width(10); cr.stroke()
    cr.move_to(W * 0.56 - 70, 90); cr.line_to(W * 0.56 - 70, by - 30); cr.move_to(W * 0.56 + 70, 90); cr.line_to(W * 0.56 + 70, by - 30)
    cr.set_source_rgba(0.85, 0.8, 0.7, 0.7); cr.set_line_width(2); cr.stroke()
    lifeboat(cr, W * 0.56, by, 1.1, 27 * 12 // 65 if lt > cue(s, 3) else 0, 12, 0.6)
    sea(cr, H * 0.83, t, 1.0)
    cr.restore()
    # contador de asientos
    if lt > cue(s, 2):
        k = pop(lt, cue(s, 2))
        for i in range(65):
            x = 1300 + (i % 13) * 45; y = 280 + (i // 13) * 50
            filled = i < 27 and lt > cue(s, 3) + i * 0.03
            circle(cr, x, y, 14, RED if filled else (90, 84, 78), k * (1 if filled else 0.6))
    fr = finish(sf, 0.3)
    clock_big(fr, "00:45", W * 0.25, 200, win(lt, cue(s, 1), cue(s, 2) + 1), 110)
    L(fr, "BOTE Nº 7: EL PRIMERO", W * 0.25, 300, win(lt, cue(s, 1) + 1, cue(s, 3) + 2), 44)
    T(fr, "27 / 65", 1570, 600, 110, pop(lt, cue(s, 3)), (240, 90, 70))
    T(fr, "NADIE QUIERE SUBIR", 1570, 720, 52, pop(lt, cue(s, 4)))
    return fr

def sc_cohetes(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t, 0.7)
    titanic(cr, W * 0.36, H * 0.72, 0.6, t, 1.0, 0.05, 1.0, smoke=False)
    # cohetes
    for j in range(3):
        t0 = cue(s, 0) + j * 7
        u = lt - t0
        if 0 < u < 6:
            sx = W * 0.36 + 40; top = H * 0.2 + j * 30
            yy = lerp(H * 0.6, top, ramp(u, 0, 1.2))
            cr.move_to(sx, H * 0.6); cr.line_to(sx, yy); cr.set_source_rgba(1, 0.95, 0.85, 0.5 * (1 - ramp(u, 1.2, 2))); cr.set_line_width(3); cr.stroke()
            if u > 1.2:
                f = ramp(u, 1.2, 4); a = 1 - ramp(u, 3, 6)
                glow_dot(cr, sx, top, 200 * f, (255, 250, 230), 0.6 * a)
                for k in range(18):
                    ang = k * TAU / 18; circle(cr, sx + math.cos(ang) * 160 * f, top + math.sin(ang) * 160 * f + 60 * f * f, 4, (255, 250, 230), a)
    # el Californian en el horizonte
    cx = W * 0.84
    for k in range(5): circle(cr, cx + k * 14, H * 0.71, 3, (255, 220, 140), 0.8)
    sea(cr, H * 0.72, t, 1.0)
    d = pop(lt, cue(s, 3), 0.6)
    if d > 0:
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(*rgb(NIGHT1), 0.6 * d); cr.fill()
        cr.move_to(300, 640); cr.line_to(300 + 1320 * ramp(lt, cue(s, 3), cue(s, 3) + 2), 640); cr.set_source_rgba(*rgb(GOLD), d); cr.set_line_width(8); cr.set_dash([20, 12]); cr.stroke(); cr.set_dash([])
        circle(cr, 300, 640, 14, RED, d); circle(cr, 1620, 640, 14, GOLD, d * ramp(lt, cue(s, 3) + 1.5, cue(s, 3) + 2))
    fr = finish(sf, 0.4)
    clock_big(fr, "00:45", W * 0.2, 200, win(lt, 0.2, cue(s, 1)), 100)
    L(fr, "EL CALIFORNIAN", cx + 30, H * 0.71 - 60, win(lt, cue(s, 1), cue(s, 3)), 40, GOLD)
    T(fr, "NO VIENEN", W * 0.7, 230, 96, win(lt, cue(s, 2) + 3, cue(s, 3)), (240, 90, 70))
    L(fr, "TITANIC", 300, 700, d, 40, GOLD); L(fr, "CARPATHIA", 1620, 700, d, 40, GOLD)
    T(fr, "93 KM · CASI 4 HORAS", W / 2, 520, 84, d)
    T(fr, "AL TITANIC LE QUEDAN MENOS DE 2", W / 2, 230, 76, pop(lt, cue(s, 4)), (240, 90, 70))
    return fr

def sc_escalera(t, lt, s):
    sf, cr = begin(0.6)
    tilt = lerp(0.03, 0.09, ease(lt / 18))
    cr.save(); cam(cr, lerp(1.05, 1.15, lt / 18), rot=tilt)
    cr.rectangle(-100, -100, W + 200, H + 200); cr.set_source_rgb(*rgb((84, 72, 60))); cr.fill()
    # escalera diagonal
    for k in range(16):
        x = 300 + k * 85; y = 940 - k * 50
        cr.rectangle(x, y, 90, 50); cr.set_source_rgb(*rgb((150, 120, 84))); cr.fill_preserve()
        cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    cr.move_to(300, 880); cr.line_to(1660, 80); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(8); cr.stroke()
    for i in range(10):
        u = ((lt * 0.04 + i * 0.09) % 1)
        x = 340 + u * 1300; y = 930 - u * 760
        figure(cr, x, y, 1.6, (22, 18, 14), bundle=(i % 3 == 0), walk=t * 4 + i)
    # agua abajo
    lev = ramp(lt, 0, 18)
    cr.rectangle(-100, H - 60 - 120 * lev, W + 200, 400); cr.set_source_rgba(*rgb((70, 96, 110)), 0.85); cr.fill()
    cr.restore()
    fr = finish(sf)
    clock_big(fr, "01:00", W * 0.2, 200, win(lt, 0.2, cue(s, 1)), 100)
    T(fr, "UNA ESCALERA QUE SUBE", W / 2, 200, 84, win(lt, cue(s, 1), cue(s, 2)))
    T(fr, "MALETAS · FAMILIAS · PRISAS", W / 2, 200, 76, win(lt, cue(s, 2), cue(s, 3)))
    T(fr, "CADA MINUTO, UN BOTE MENOS", W / 2, 200, 84, pop(lt, cue(s, 3)), (240, 90, 70))
    return fr

def gate(cr, x, y, w, h, a=1.0):
    cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(10)
    cr.rectangle(x, y, w, h); cr.stroke()
    for k in range(1, 9): cr.move_to(x + w * k / 9, y); cr.line_to(x + w * k / 9, y + h); cr.stroke()
    cr.move_to(x, y + h * 0.5); cr.line_to(x + w, y + h * 0.5); cr.stroke()
    rrect(cr, x + w * 0.45, y + h * 0.42, w * 0.1, h * 0.16, 8); cr.set_source_rgba(*rgb(GOLD), a); cr.fill()

def sc_giro(t, lt, s):
    sf, cr = begin(0.3)
    ph2 = pop(lt, cue(s, 3), 0.6)
    if ph2 < 1:
        cr.save(); cam(cr, lerp(1.0, 1.08, lt / 12))
        gate(cr, 560, 260, 800, 600, 1 - ph2)
        k = pop(lt, cue(s, 2) + 1.5, 0.5)
        if k > 0:
            cr.move_to(520, 230); cr.line_to(1400, 900); cr.move_to(1400, 230); cr.line_to(520, 900)
            cr.set_source_rgba(*rgb(RED), k * (1 - ph2)); cr.set_line_width(24); cr.stroke()
        cr.restore()
    if ph2 > 0:
        cr.save(); cam(cr, lerp(1.0, 1.08, ease((lt - cue(s, 3)) / 20)), W * 0.4, H * 0.6)
        cr.push_group()
        section(cr, 160, 330, 1600, 520, 0.25)
        for k in range(6): lifeboat(cr, 820 + k * 70, 312, 0.25, 0, 1)
        circle(cr, 250, 800, 14, RED)
        dd = ramp(lt, cue(s, 4), cue(s, 4) + 3)
        cr.move_to(250, 800); cr.line_to(lerp(250, 990, dd), lerp(800, 330, dd))
        cr.set_source_rgb(*rgb(RED)); cr.set_line_width(8); cr.stroke()
        if dd > 0.98:
            cr.move_to(990, 330); cr.line_to(960, 365); cr.move_to(990, 330); cr.line_to(950, 335); cr.stroke()
        cr.pop_group_to_source(); cr.paint_with_alpha(ph2)
        cr.restore()
    fr = finish(sf)
    T(fr, "¿REJAS CERRADAS?", W / 2, 200, 100, win(lt, 0.2, cue(s, 2)))
    L(fr, "INVESTIGACIÓN BRITÁNICA, 1912", W / 2, 190, win(lt, cue(s, 2), cue(s, 3)), 44, INK)
    T(fr, "«NINGÚN INTENTO DE RETENERLOS»", W / 2, 960, 70, win(lt, cue(s, 2) + 1.5, cue(s, 3)), WHITE)
    T(fr, "NO ES UN CANDADO. ES EL MAPA.", W / 2, 200, 78, win(lt, cue(s, 3), cue(s, 5)), GOLD, maxw=1800)
    T(fr, "LA DISTANCIA JUEGA CONTRA TI", W / 2, 200, 78, pop(lt, cue(s, 5)), (240, 90, 70), maxw=1800)
    L(fr, "TÚ", 250, 880, ph2 * (1 - pop(lt, cue(s, 5))), 48)
    return fr

def icon_row(cr, x, y, n, k, c_on, c_off, s=1.0, sp=54, a=1.0):
    for i in range(n): person_icon(cr, x + i * sp * s, y, 1.5 * s, c_on if i < k else c_off, a)

def sc_segunda(t, lt, s):
    sf, cr = begin(0.2)
    a1 = pop(lt, cue(s, 1) - 0.3); a2 = pop(lt, cue(s, 1) + 1.2)
    icon_row(cr, 520, 480, 12, 1, RED, (120, 110, 100), 1.0, 90, a1)
    icon_row(cr, 520, 720, 12, 2, RED, (120, 110, 100), 1.0, 90, a2)
    f = pop(lt, cue(s, 3), 0.6)
    if f > 0:
        cr.rectangle(0, 0, W, H); cr.set_source_rgba(*rgb(PAPER1), 0.85 * f); cr.fill()
        for i in range(5):
            figure(cr, 600 + i * 170, 760, 2.2 if i % 2 else 1.4, INK)
        lifeboat(cr, W / 2, 900, 1.6, 0, 12)
    fr = finish(sf)
    T(fr, "EL DATO QUE NADIE CUENTA", W / 2, 200, 84, win(lt, 0.2, cue(s, 1)))
    L(fr, "HOMBRES DE 2ª: 1 DE CADA 12", 1015, 400, a1 * (1 - f), 54, INK)
    L(fr, "HOMBRES DE 3ª: 1 DE CADA 6", 1015, 640, a2 * (1 - f), 54, INK)
    T(fr, "1 DE CADA 12", W / 2, 200, 110, win(lt, cue(s, 2), cue(s, 3)), (240, 90, 70))
    T(fr, "MUJERES Y NIÑOS PRIMERO", W / 2, 220, 96, f, GOLD)
    return fr

def sc_inclina(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t, 0.6)
    tilt = lerp(0.16, 0.24, ease(lt / 12))
    titanic(cr, W * 0.5, H * 0.68, 0.95, t, 1.0, tilt, 0.85, smoke=False)
    for i in range(14):
        u = ((lt * 0.05 + i * 0.07) % 1)
        x = W * 0.5 + lerp(300, -500, u) * 0.95; y = H * 0.68 - 200 * 0.95 + math.tan(tilt) * (x - W * 0.5)
        figure(cr, x, y, 0.45, (200, 190, 170))
    sea(cr, H * 0.68, t, 1.0)
    fr = finish(sf, 0.35)
    clock_big(fr, "02:00", W * 0.2, 200, win(lt, 0.2, cue(s, 1)), 100)
    T(fr, "HACIA LA POPA", W * 0.6, 220, 90, pop(lt, cue(s, 2)))
    return fr

def sc_plegable(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t, 0.6)
    titanic(cr, W * 0.45, H * 0.66, 1.0, t, 1.0, 0.27, 0.8, smoke=False)
    d = ramp(lt, 0.5, 6)
    lifeboat(cr, W * 0.78, lerp(H * 0.4, H * 0.68, d), 0.9, 9, 12, 0.7, canvas=True)
    sea(cr, H * 0.68, t, 1.0)
    fr = finish(sf, 0.35)
    clock_big(fr, "02:05", W * 0.2, 200, win(lt, 0.2, cue(s, 1)), 100)
    L(fr, "ÚLTIMO BOTE", W * 0.78, H * 0.3, win(lt, 0.8, cue(s, 1) + 1), 46, GOLD)
    T(fr, "1.500 A BORDO", W / 2, 220, 100, win(lt, cue(s, 1), cue(s, 2)), (240, 90, 70))
    T(fr, "NO HAY MÁS BOTES", W / 2, 220, 100, pop(lt, cue(s, 2)))
    return fr

def sc_rotura(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t, 0.6)
    brk = cue(s, 1) + 1.2
    lights = 1.0 if lt < cue(s, 0) + 3 else (0.5 + 0.5 * math.sin(t * 40) if lt < cue(s, 0) + 4.5 else 0.0)
    if lt < brk:
        tilt = lerp(0.3, 0.42, ramp(lt, 0, brk))
        titanic(cr, W * 0.5, H * 0.62, 1.0, t, 1.0, tilt, lights, smoke=False)
    else:
        u = lt - brk
        titanic(cr, W * 0.55 + 60 * u, H * 0.62 + 90 * u, 1.0, t, 1.0, lerp(0.42, 0.7, ramp(u, 0, 3)), 0, False, bow_only=True)
        st_tilt = lerp(0.42, 1.45, ramp(u, 0, 3.0))
        titanic(cr, W * 0.5, H * 0.62 + 150 * ramp(u, 3.5, 9) ** 2, 1.0, t, 1.0, st_tilt, 0, False, stern_only=True)
    sea(cr, H * 0.66, t, 1.0)
    fr = finish(sf, 0.3)
    if brk < lt < brk + 0.5:
        fr = cv2.addWeighted(fr, 1.0, np.full_like(fr, 255), 0.5 * (1 - (lt - brk) / 0.5), 0)
    clock_big(fr, "02:15", W * 0.2, 200, win(lt, 0.2, cue(s, 1)), 100)
    T(fr, "SE PARTE EN DOS", W / 2, 220, 100, win(lt, brk, cue(s, 2) + 2), (240, 90, 70))
    return fr

def sc_agua(t, lt, s):
    sf, cr = begin(1.0)
    under = pop(lt, cue(s, 1), 0.8)
    if under < 1:
        stars(cr, t, 0.6)
        sea(cr, H * 0.6, t, 1.0)
        # remolino donde estaba el barco
        for k in range(6):
            rr = 40 + k * 40 + (t * 30) % 40
            cr.save(); cr.translate(W / 2, H * 0.68); cr.scale(1, 0.25); cr.arc(0, 0, rr, 0, TAU); cr.restore()
            cr.set_source_rgba(0.85, 0.8, 0.7, 0.4 * (1 - k / 6)); cr.set_line_width(3); cr.stroke()
    if under > 0:
        cr.rectangle(0, 0, W, H); cr.set_source(vgrad(cr, 0, H, (40, 52, 58), (8, 12, 16))); cr.paint_with_alpha(under)
        rng = np.random.default_rng(1)
        for i in range(60):
            bx = rng.random() * W; sp = 60 + rng.random() * 120
            by = H - ((t * sp + rng.random() * H) % (H + 100)); circle(cr, bx, by, 3 + rng.random() * 8, (200, 220, 230), 0.4 * under)
        # termómetro
        tx, ty = W * 0.72, H * 0.52
        rrect(cr, tx - 30, ty - 300, 60, 520, 30); cr.set_source_rgba(0.95, 0.95, 0.92, under); cr.fill()
        circle(cr, tx, ty + 240, 56, RED, under)
        lev = lerp(300, 40, ramp(lt, cue(s, 2), cue(s, 2) + 2.5))
        cr.rectangle(tx - 14, ty + 220 - lev, 28, lev); cr.set_source_rgba(*rgb(RED), under); cr.fill()
        for k in range(10):
            cr.move_to(tx + 30, ty - 260 + k * 48); cr.line_to(tx + 52, ty - 260 + k * 48); cr.set_source_rgba(*rgb(INK), under); cr.set_line_width(3); cr.stroke()
        # silueta pataleando
        figure(cr, W * 0.32, H * 0.45 + 20 * math.sin(t * 2), 3.0, (6, 8, 10), walk=t * 8)
    fr = finish(sf, 0.3)
    clock_big(fr, "02:20", W / 2, 220, win(lt, 0.2, cue(s, 1)), 140)
    T(fr, "EL GOLPE", W * 0.32, 220, 100, win(lt, cue(s, 1), cue(s, 2)))
    T(fr, "−2 °C", W * 0.72 + 220, H * 0.52, 120, pop(lt, cue(s, 2) + 1.5), (240, 90, 70))
    T(fr, "NO CONTROLAS LA RESPIRACIÓN", W * 0.4, 220, 70, pop(lt, cue(s, 3)))
    return fr

_HEADS = np.random.default_rng(12)
HEADS = np.c_[_HEADS.random(260) * W, H * 0.6 + _HEADS.random(260) ** 1.5 * H * 0.38, _HEADS.random(260)]
def sc_helada(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t, 0.7)
    sea(cr, H * 0.56, t, 1.0, amp=5)
    fade = 1 - 0.85 * ramp(lt, cue(s, 1), cue(s, 3) + 3)
    for x, y, ph in HEADS:
        if ph > fade + 0.1: continue
        sc_ = 0.4 + (y - H * 0.56) / H * 1.6
        circle(cr, x + 6 * math.sin(t + ph * 9), y + 4 * math.sin(t * 2 + ph * 7), 7 * sc_, (226, 214, 190), 0.85)
    for i, bx in enumerate((W * 0.12, W * 0.86, W * 0.62)):
        lifeboat(cr, bx + 10 * math.sin(t * 0.5 + i), H * 0.585, 0.35, 5, 12, 0.8, lantern=(i == 0), t=t)
    fr = finish(sf, 0.3)
    T(fr, "15–30 MINUTOS", W / 2, 230, 120, win(lt, cue(s, 1), cue(s, 2) + 2), (240, 90, 70))
    T(fr, "BOTES MEDIO VACÍOS", W / 2, 230, 96, win(lt, cue(s, 2) + 2, cue(s, 3)))
    T(fr, "CASI NINGUNO VUELVE", W / 2, 230, 96, pop(lt, cue(s, 3)), GOLD)
    return fr

def sc_catorce(t, lt, s):
    sf, cr = begin(1.0)
    stars(cr, t, 0.7)
    sea(cr, H * 0.6, t, 1.0, amp=4)
    u = ramp(lt, 0, 13)
    bx = lerp(W * 0.15, W * 0.55, u)
    lifeboat(cr, bx, H * 0.63, 1.0, 9, 12, 0.6, lantern=True, t=t)
    for k in range(4):
        hx = W * 0.65 + k * 90; on = lt > cue(s, 2) + k * 0.5
        circle(cr, hx, H * 0.66 + 6 * math.sin(t * 2 + k), 12, RED if on else (226, 214, 190), 0.9)
    fr = finish(sf, 0.35)
    L(fr, "BOTE 14 · OFICIAL HAROLD LOWE", W / 2, 190, win(lt, 0.3, cue(s, 2)), 44, GOLD)
    clock_big(fr, "≈ 03:00", W / 2, 320, win(lt, cue(s, 1) + 1, cue(s, 2)), 100)
    T(fr, "4 DE CIENTOS", W / 2, 230, 120, pop(lt, cue(s, 3)), (240, 90, 70))
    return fr

def sc_carpathia(t, lt, s):
    sf, cr = begin(lerp(1.0, 0.7, ramp(lt, cue(s, 1), 14)))
    dawn = ramp(lt, cue(s, 1), 14)
    cr.rectangle(0, 0, W, H * 0.6); cr.set_source(vgrad(cr, 0, H * 0.6, (30, 28, 30), mix((60, 50, 44), (200, 140, 90), dawn))); cr.fill()
    stars(cr, t, 0.6 * (1 - dawn))
    k = pop(lt, cue(s, 1), 1.0)
    if k > 0:
        cx = W * 0.72
        cr.save(); cr.translate(cx, H * 0.6); cr.scale(0.28, 0.28)
        cr.rectangle(-500, -110, 1000, 110); cr.set_source_rgba(0.08, 0.07, 0.06, k); cr.fill()
        cr.rectangle(-60, -330, 90, 230); cr.fill()
        for j in range(14): circle(cr, -440 + j * 66, -60, 10, (255, 220, 140), k)
        cr.restore()
        glow_dot(cr, cx, H * 0.59, 160, (255, 210, 140), 0.4 * k)
    sea(cr, H * 0.6, t, 1.0 - 0.4 * dawn)
    for i, bx in enumerate((W * 0.2, W * 0.38)):
        lifeboat(cr, bx + 8 * math.sin(t * 0.6 + i), H * 0.7 + i * 60, 0.8, 10, 12, 0.7)
    fr = finish(sf, 0.35)
    clock_big(fr, "≈ 04:00", W * 0.72, 220, win(lt, cue(s, 1), cue(s, 2) + 2), 100)
    L(fr, "EL CARPATHIA", W * 0.72, 320, win(lt, cue(s, 1) + 1, cue(s, 2) + 2), 44, GOLD)
    T(fr, "≈ 700 SUPERVIVIENTES", W / 2, 220, 90, pop(lt, cue(s, 2) + 1))
    return fr

def sc_cuentas(t, lt, s):
    sf, cr = begin(0.15)
    off = (120, 110, 100)
    rows = [(cue(s, 1), "1ª CLASE", 6, 10), (cue(s, 2), "2ª CLASE", 4, 10), (cue(s, 3), "3ª CLASE", 1, 4)]
    p2 = pop(lt, cue(s, 4), 0.6)
    if p2 < 1:
        for i, (t0, lab, k, n) in enumerate(rows):
            a = pop(lt, t0 + 0.3) * (1 - p2)
            if a <= 0: continue
            n_ = 10 if n == 10 else 8; k_ = k if n == 10 else 2
            icon_row(cr, 600, 380 + i * 210, n_, k_, RED, off, 1.2, 72, a)
    if p2 > 0:
        r2 = [(cue(s, 4) + 2, 144, 140), (cue(s, 5), 100, 46), (cue(s, 6), 6, 1)]
        for i, (t0, n, k) in enumerate(r2):
            a = pop(lt, t0 + 0.3) * p2 * (1 - pop(lt, cue(s, 7)))
            if a <= 0: continue
            if n > 12:
                cols = 36 if n == 144 else 25
                for j in range(n):
                    circle(cr, 720 + (j % cols) * 30, 330 + i * 210 + (j // cols) * 28, 11, RED if j < k else off, a)
            else:
                icon_row(cr, 720, 420 + i * 210, n, k, RED, off, 1.2, 90, a)
    fin_ = pop(lt, cue(s, 7), 0.6)
    fr = finish(sf)
    for i, (t0, lab, k, n) in enumerate(rows):
        a = pop(lt, t0 + 0.3) * (1 - p2)
        L(fr, lab, 400, 360 + i * 210, a, 54, INK)
        L(fr, f"{k} DE CADA {n}", 1700, 360 + i * 210, a, 50, RED)
    labs = ["MUJER, 1ª: 140 DE 144", "MUJER, 3ª: MENOS DE LA MITAD", "HOMBRE, 3ª: 1 DE CADA 6"]
    for i, lb in enumerate(labs):
        t0 = [cue(s, 4) + 2, cue(s, 5), cue(s, 6)][i]
        L(fr, lb, W / 2, 250 + i * 210, pop(lt, t0 + 0.3) * p2 * (1 - fin_), 50, INK)
    T(fr, "¿CUÁNTAS POSIBILIDADES TENÍAS?", W / 2, 200, 76, win(lt, 0.2, cue(s, 1)))
    T(fr, "PROBABLEMENTE, NO SOBREVIVIRÍAS", W / 2, H / 2, 100, fin_, (240, 90, 70))
    return fr

def baby(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1, 0.6); cr.arc(0, 0, 120, 0, TAU); cr.restore()
    cr.set_source_rgb(*rgb((236, 226, 204))); cr.fill_preserve(); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(4); cr.stroke()
    cr.save(); cr.rectangle(-120, -80, 240, 160); cr.clip(); hatch(cr, -120, -80, 120, 80, 12, 0.6, 0.25); cr.restore()
    circle(cr, 80, -10, 42, (236, 200, 170)); cr.arc(80, -10, 42, 0, TAU); cr.set_source_rgb(*rgb(INK)); cr.set_line_width(3); cr.stroke()
    cr.arc(70, -16, 5, 0.3, 2.8); cr.stroke(); cr.arc(92, -16, 5, 0.3, 2.8); cr.stroke()
    cr.restore()

def sc_millvina(t, lt, s):
    sf, cr = begin(0.25)
    tl = pop(lt, cue(s, 2), 0.6)
    cr.save(); cam(cr, lerp(1.0, 1.1, lt / 19), W * 0.5, H * 0.5, 0, -160 * tl)
    glow_dot(cr, W / 2, H * 0.5, 500, (255, 230, 180), 0.5)
    baby(cr, W / 2, H * 0.52 + 6 * math.sin(t), 1.6)
    cr.restore()
    if tl > 0:
        p = ramp(lt, cue(s, 2), cue(s, 2) + 5)
        cr.move_to(260, 800); cr.line_to(260 + 1400 * p, 800); cr.set_source_rgba(*rgb(INK), tl); cr.set_line_width(6); cr.stroke()
        circle(cr, 260, 800, 16, RED, tl);
        if p > 0.98: circle(cr, 1660, 800, 16, RED, tl)
    fr = finish(sf, 0.3)
    T(fr, "MILLVINA DEAN", W / 2, 200, 100, win(lt, 0.3, cue(s, 2)), GOLD)
    L(fr, "9 SEMANAS · TERCERA CLASE", W / 2, 300, win(lt, 1.0, cue(s, 2)), 44, INK)
    L(fr, "1912", 260, 860, tl, 48, INK); L(fr, "2009", 1660, 860, tl * pop(lt, cue(s, 2) + 5), 48, INK)
    T(fr, "97 AÑOS", W / 2, 690, 110, tl * pop(lt, cue(s, 2) + 2), RED)
    T(fr, "LA ÚLTIMA SUPERVIVIENTE VENÍA DE TERCERA", W / 2, 200, 70, pop(lt, cue(s, 3)), GOLD)
    return fr

def raft(cr, x, y, s, t, a=1.0):
    cr.save(); cr.translate(x, y); cr.rotate(0.05 * math.sin(t * 0.9)); cr.scale(s, s)
    for k in range(9):
        cr.rectangle(-300 + k * 66, -20, 60, 30); cr.set_source_rgba(*rgb((120, 90, 60)), a); cr.fill_preserve()
        cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(2); cr.stroke()
    cr.move_to(0, -20); cr.line_to(0, -340); cr.set_line_width(8); cr.stroke()
    cr.move_to(6, -330); cr.curve_to(160, -280, 170, -150, 6, -60); cr.close_path()
    cr.set_source_rgba(*rgb((200, 186, 150)), a); cr.fill_preserve(); cr.set_source_rgba(*rgb(INK), a); cr.set_line_width(3); cr.stroke()
    for i in range(12): figure(cr, -270 + i * 46, -22, 0.7, (20, 16, 12))
    cr.restore()

def sc_final(t, lt, s):
    sf, cr = begin(0.75)
    cr.rectangle(0, 0, W, H * 0.62); cr.set_source(vgrad(cr, 0, H * 0.62, (60, 52, 46), (130, 100, 70))); cr.fill()
    raft(cr, W * 0.5, H * 0.66, lerp(1.0, 1.25, ease(lt / 22)), t)
    sea(cr, H * 0.66, t, 0.7, amp=16)
    fr = finish(sf, 0.3)
    ke = 1 - ramp(lt, s["end"] - s["start"] - 6.3, s["end"] - s["start"] - 5.9)
    T(fr, "PRÓXIMO BILLETE", W / 2, 200, 96, win(lt, 0.2, cue(s, 1) + 2), GOLD)
    T(fr, "LA BALSA DE LA MEDUSA · 1816", W / 2, 200, 76, win(lt, cue(s, 1) + 2, 99) * ke, maxw=1800)
    T(fr, "147 → 15", W / 2, 340, 110, pop(lt, cue(s, 2)) * ke, (240, 90, 70))
    return fr
