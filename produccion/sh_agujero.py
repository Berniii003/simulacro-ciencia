"""Escenas del Short Y6: ¿y si un agujero negro cruzara el sistema solar?
Cielo real deformado por lente gravitatoria (remap de un campo de estrellas) + escenas cairo."""
import os, math, numpy as np, cv2
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, label_box, rgb

NAME = "Y6_agujero_negro"
VOZ = os.path.dirname(os.path.abspath(__file__)) + "/Y6_agujero_negro_voz.json"
HOOK = "¿Y SI UN AGUJERO NEGRO CRUZARA EL SISTEMA SOLAR?"
ACCENT = ("AGUJERO", "NEGRO", "VENIR", "DEFORMADAS", "HUBBLE", "SOLITARIO", "NO", "CERCA", "ESPAGUETI", "MILLONES", "TRAGARÍA")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 41.0
SFX = {"freeze": "hit", "tiron": "boom", "aspira": "whoosh", "espagueti": "hit"}

AMB = (255, 176, 32); CY = (63, 211, 230); RED = (240, 70, 60)

# ---------- cielo de fondo y lente gravitatoria ----------
def _starfield(seed=11):
    rng = np.random.default_rng(seed)
    Hs = H + 400
    img = np.zeros((Hs, W, 3), np.float32)
    # banda de la Vía Láctea en diagonal
    y, x = np.mgrid[0:Hs, 0:W].astype(np.float32)
    d = (x * 0.55 - y * 0.35 + 420) / 260.0
    band = np.exp(-d * d)
    noise = cv2.GaussianBlur(rng.random((Hs // 8, W // 8)).astype(np.float32), (0, 0), 2.5)
    noise = cv2.resize(noise, (W, Hs))
    neb = band * (0.35 + noise)
    img += neb[..., None] * np.array([70, 48, 60], np.float32)  # BGR malva
    img += (band * noise * 0.6)[..., None] * np.array([90, 70, 30], np.float32)
    n = 4200
    xs = rng.random(n) * W; ys = rng.random(n) * Hs
    br = rng.random(n) ** 4 * 255 + 40
    for i in range(n):
        c = (br[i], br[i], br[i])
        if rng.random() < 0.15: c = (br[i], br[i] * 0.85, br[i] * 0.6)
        elif rng.random() < 0.1: c = (br[i] * 0.6, br[i] * 0.8, br[i])
        r = 1 if br[i] < 200 else 2
        cv2.circle(img, (int(xs[i]), int(ys[i])), r, c, -1, cv2.LINE_AA)
    # unas galaxias de fondo para que la deformación se note
    for i in range(8):
        cx, cy = int(rng.random() * W), int(rng.random() * Hs)
        cv2.ellipse(img, (cx, cy), (int(8 + rng.random() * 8), int(3 + rng.random() * 3)), rng.random() * 180, 0, 360, (235, 215, 200), -1, cv2.LINE_AA)
    img = cv2.GaussianBlur(img, (0, 0), 0.6)
    return np.clip(img, 0, 255).astype(np.uint8)

_SF = None
def starfield():
    global _SF
    if _SF is None: _SF = _starfield()
    return _SF

GX, GY = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))

def sky(scroll=0.0, dx=0.0):
    sf = starfield(); off = int(scroll) % (sf.shape[0] - H)
    out = sf[off:off + H]
    if dx:
        M = np.float32([[1, 0, dx], [0, 1, 0]])
        return cv2.warpAffine(out, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    return out.copy()

def lens(img, cx, cy, tE, shadow=None, ring=True):
    """Lente de punto: cada píxel ve la fuente en θ − θE²/θ. Sombra negra en el centro."""
    shadow = tE * 0.55 if shadow is None else shadow
    dx = GX - cx; dy = GY - cy; r2 = dx * dx + dy * dy + 1.0
    f = 1.0 - (tE * tE) / r2
    out = cv2.remap(img, cx + dx * f, cy + dy * f, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    r = np.sqrt(r2)
    if ring:  # anillo de fotones tenue
        g = np.exp(-((r - shadow * 1.08) / (shadow * 0.07 + 1)) ** 2) * 160
        out = np.clip(out.astype(np.float32) + g[..., None] * np.array([1.0, 0.85, 0.7], np.float32), 0, 255).astype(np.uint8)
    edge = np.clip((r - shadow) / 3.0, 0, 1)[..., None]
    return (out * edge).astype(np.uint8)

def over(base, s_):
    """Compone una superficie cairo transparente (premultiplicada) sobre un BGR."""
    a = np.ndarray((H, W, 4), np.uint8, s_.get_data())
    al = a[..., 3:4].astype(np.float32) / 255.0
    return np.clip(base.astype(np.float32) * (1 - al) + a[..., :3].astype(np.float32), 0, 255).astype(np.uint8)

def cues(s): return s["cues"] + [99]

# ---------- piezas cairo ----------
def skyline(cr, t, y0=1480, lit=0.8):
    rng = np.random.default_rng(21)
    x = -20
    while x < W + 20:
        w = 70 + rng.random() * 110; h = 60 + rng.random() * 120
        if rng.random() < 0.12: h += 70
        cr.rectangle(x, y0 - h, w, H); cr.set_source_rgb(*rgb((10, 11, 18))); cr.fill()
        for wy in np.arange(y0 - h + 20, y0 + 300, 34):
            for wx in np.arange(x + 10, x + w - 18, 26):
                if rng.random() < 0.33:
                    cr.rectangle(wx, wy, 13, 18); cr.set_source_rgba(1, 0.8, 0.45, 0.75 * lit); cr.fill()
        x += w + 6
    cr.rectangle(0, y0 + 300, W, H); cr.set_source_rgb(*rgb((6, 6, 10))); cr.fill()

def balcony(cr):
    cr.rectangle(0, 1720, W, 400); cr.set_source_rgb(*rgb((8, 8, 12))); cr.fill()
    cr.set_source_rgb(*rgb((26, 26, 34))); cr.set_line_width(10)
    cr.move_to(0, 1640); cr.line_to(W, 1640); cr.stroke()
    for x in range(30, W, 70): cr.move_to(x, 1640); cr.line_to(x, 1720); cr.stroke()

def sun(cr, x, y, r, a=1.0):
    glow_dot(cr, x, y, r * 3.2, (255, 200, 110), 0.55 * a)
    cr.arc(x, y, r, 0, 6.283)
    cr.set_source(dib.radial(cr, x - r * .2, y - r * .2, r * 1.2, [(0, (255, 255, 225), a), (1, (255, 180, 50), a)])); cr.fill()

def bh(cr, x, y, r, a=1.0, disk=True):
    """Agujero negro dibujado (vista esquemática): sombra + anillo + disco tenue."""
    if disk:
        cr.save(); cr.translate(x, y); cr.scale(1, 0.28)
        cr.arc(0, 0, r * 2.6, 0, 6.283); cr.set_source(dib.radial(cr, 0, 0, r * 2.6, [(0.35, (255, 170, 80), 0.0), (0.45, (255, 190, 110), 0.8 * a), (1, (200, 80, 30), 0)])); cr.fill()
        cr.restore()
    glow_dot(cr, x, y, r * 1.9, (255, 210, 150), 0.45 * a)
    circle(cr, x, y, r, (0, 0, 0), a)
    cr.arc(x, y, r * 1.04, 0, 6.283); cr.set_source_rgba(1, 0.85, 0.6, 0.9 * a); cr.set_line_width(max(2, r * 0.06)); cr.stroke()

def planet_pos(cx, cy, R, w, t, ph, ell=1.0):
    a = t * w + ph; return cx + math.cos(a) * R, cy + math.sin(a) * R * ell

PLANETS = [(70, 2.4, 0.3, (190, 180, 170), 8), (105, 1.8, 2.0, (230, 200, 150), 11), (145, 1.4, 4.1, (70, 140, 230), 12),
           (190, 1.1, 1.0, (210, 100, 60), 10), (270, 0.6, 3.3, (220, 180, 130), 26), (350, 0.45, 5.2, (230, 210, 160), 22),
           (420, 0.33, 0.6, (150, 210, 230), 16)]

def solar(cr, t, cx=540, cy=860, ell=0.55, disp=None, alpha=1.0, skip=()):
    for i, (R, w, ph, c, r) in enumerate(PLANETS):
        cr.save(); cr.translate(cx, cy); cr.scale(1, ell); cr.arc(0, 0, R, 0, 6.283); cr.restore()
        cr.set_source_rgba(1, 1, 1, 0.14 * alpha); cr.set_line_width(2); cr.stroke()
    sun(cr, cx, cy, 34, alpha)
    out = []
    for i, (R, w, ph, c, r) in enumerate(PLANETS):
        x, y = planet_pos(cx, cy, R, w, t, ph, ell)
        if disp: x, y = disp(i, x, y)
        out.append((x, y))
        if i in skip: continue
        circle(cr, x, y, r, c, alpha)
    return out

# ---------- escenas ----------
def sc_cielo(t, lt, s):
    c = cues(s)
    cx = lerp(640, 540, ease(min(lt / 6.5, 1))); cy = lerp(900, 840, ease(min(lt / 6.5, 1)))
    tE = lerp(170, 220, min(lt / 6.5, 1))
    fr = lens(sky(scroll=lt * 6), cx, cy, tE)
    s_, cr = surf(); skyline(cr, t); balcony(cr)
    if lt > c[1] + 0.3:
        label_box(cr, "NO BRILLA · NO REFLEJA NADA", 540, 1560, 46, CY, ramp(lt, c[1] + 0.3, c[1] + 0.6))
    return glow(over(fr, s_), 0.35)

def sc_lente(t, lt, s):
    cx = lerp(1150, -80, lt / 4.2); cy = 820
    fr = lens(sky(scroll=300), cx, cy, 210)
    s_, cr = surf()
    label_box(cr, "LENTE GRAVITATORIA", 540, 1520, 50, AMB, ramp(lt, 0.3, 0.6))
    if lt > 2.0:  # el vaso: un vaso de agua translúcido que deforma igual
        a = ramp(lt, 2.0, 2.4)
        cr.move_to(410, 1010); cr.line_to(670, 1010); cr.line_to(640, 1180); cr.line_to(440, 1180); cr.close_path()
        cr.set_source_rgba(0.7, 0.85, 1, 0.10 * a); cr.fill_preserve(); cr.set_source_rgba(0.85, 0.95, 1, 0.7 * a); cr.set_line_width(4); cr.stroke()
        cr.rectangle(425, 1070, 230, 6); cr.set_source_rgba(0.6, 0.8, 1, 0.5 * a); cr.fill()
    return glow(over(fr, s_), 0.35)

def sc_galaxia(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 2, 8), (6, 6, 18)); dib.stars(cr, t, alpha=0.5)
    cx, cy = 540, 860; rot = t * 0.08
    rng = np.random.default_rng(7)
    glow_dot(cr, cx, cy, 300, (255, 220, 170), 0.55)
    for arm in range(2):
        for i in range(700):
            u = rng.random() ** 0.7 * 4.2
            r = 22 * math.exp(0.62 * u) + rng.normal() * 14
            a = u + arm * math.pi + rot + rng.normal() * 0.18
            x = cx + math.cos(a) * r; y = cy + math.sin(a) * r * 0.62
            col = (190, 210, 255) if rng.random() < 0.6 else (255, 220, 180)
            circle(cr, x, y, 1.2 + rng.random() * 2.2, col, 0.75)
    k = ramp(lt, 0.3, 2.6); n = int(140 * k)
    rng2 = np.random.default_rng(3)
    for i in range(140):
        u = rng2.random() * 4.2; r = 22 * math.exp(0.62 * u) + rng2.normal() * 25; a = rng2.random() * 6.283 + rot
        if i >= n: continue
        x = cx + math.cos(a) * r; y = cy + math.sin(a) * r * 0.62
        cr.arc(x, y, 9, 0, 6.283); cr.set_source_rgba(1, 0.6, 0.3, 0.9); cr.set_line_width(2); cr.stroke()
        circle(cr, x, y, 7, (0, 0, 0))
    val = int(100_000_000 * ease(k))
    label_box(cr, f"{val:,}".replace(",", ".") + " AGUJEROS NEGROS", 540, 1540, 46, AMB, ramp(lt, 0.2, 0.5))
    return glow(to_bgr(s_), 0.5)

def hubble(cr, x, y, sc, ang):
    cr.save(); cr.translate(x, y); cr.rotate(ang); cr.scale(sc, sc)
    for sy in (-110, 70):  # paneles solares
        rrect(cr, -60, sy, 120, 40, 4); cr.set_source_rgb(*rgb((40, 70, 150))); cr.fill_preserve()
        cr.set_source_rgb(*rgb((150, 170, 210))); cr.set_line_width(2); cr.stroke()
        for k in range(1, 6): cr.move_to(-60 + k * 20, sy); cr.line_to(-60 + k * 20, sy + 40); cr.stroke()
    cr.rectangle(-4, -70, 8, 140); cr.set_source_rgb(0.6, 0.6, 0.65); cr.fill()
    rrect(cr, -110, -38, 230, 76, 14); cr.set_source(dib.vgrad(cr, -38, 38, (230, 230, 236), (140, 140, 150))); cr.fill()
    cr.rectangle(110, -34, 40, 68); cr.set_source_rgb(*rgb((200, 200, 210))); cr.fill()
    cr.rectangle(150, -36, 10, 72); cr.set_source_rgb(0.15, 0.15, 0.18); cr.fill()
    cr.restore()

def sc_hubble(t, lt, s):
    c = cues(s)
    if lt < c[1]:
        tx, ty = 720, 660
        fr = lens(sky(scroll=700, dx=-200), tx, ty, 60 * ramp(lt, 1.2, 2.2) + 1, shadow=0.5, ring=False)
        s_, cr = surf()
        hubble(cr, 290, 1010, 1.3, -0.55)
        k = ramp(lt, 0.8, 1.5)
        cr.move_to(370, 950); cr.line_to(tx, ty); cr.set_source_rgba(0.4, 0.9, 1, 0.5 * k); cr.set_line_width(3); cr.set_dash([14, 12]); cr.stroke(); cr.set_dash([])
        cr.arc(tx, ty, 120 - 30 * k, 0, 6.283); cr.set_source_rgba(1, 0.7, 0.15, k); cr.set_line_width(5); cr.stroke()
        label_box(cr, "HUBBLE · 2022", 540, 1520, 50, CY, ramp(lt, 0.2, 0.5))
        if lt > 2.0: label_box(cr, "SOLITARIO", tx, ty - 170, 40, AMB, ramp(lt, 2.0, 2.3))
        return glow(over(fr, s_), 0.4)
    l2 = lt - c[1]
    s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (6, 8, 18)); dib.stars(cr, t, alpha=0.6)
    k = ramp(l2, 0.6, 2.2)
    for i in range(7):
        a = i / 7 * 6.283 + l2 * 0.6
        R = 330 * (1 - k)
        sun(cr, 540 + math.cos(a) * R, 820 + math.sin(a) * R, 70 * (1 - k * 0.8), 1 - ramp(l2, 2.0, 2.4))
    if l2 > 1.9:
        b = ramp(l2, 1.9, 2.5); bh(cr, 540, 820, 95 * b + 1, b)
        # regla de 40 km
        y = 1040; cr.move_to(445, y); cr.line_to(635, y); cr.set_source_rgba(1, 1, 1, b); cr.set_line_width(4); cr.stroke()
        for xx in (445, 635): cr.move_to(xx, y - 14); cr.line_to(xx, y + 14); cr.stroke()
        label_box(cr, "40 KM", 540, 1100, 40, AMB, b)
    label_box(cr, "7 SOLES DE MASA", 540, 1520, 50, AMB, ramp(l2, 0.1, 0.4))
    return glow(to_bgr(s_), 0.5)

def sc_velocidad(t, lt, s):
    fr = lens(sky(scroll=900, dx=lt * 320), 540, 820, 150)
    s_, cr = surf()
    rng = np.random.default_rng(4)
    for i in range(40):
        y = 520 + rng.random() * 640; L = 120 + rng.random() * 260
        x = (rng.random() * W + lt * 2400) % (W + L) - L
        cr.move_to(x, y); cr.line_to(x + L, y); cr.set_source_rgba(1, 1, 1, 0.25); cr.set_line_width(2); cr.stroke()
    v = int(180_000 * ease(ramp(lt, 0.2, 2.4)))
    label_box(cr, f"{v:,}".replace(",", ".") + " KM/H", 540, 1520, 66, AMB, ramp(lt, 0.1, 0.3))
    label_box(cr, "50 KM CADA SEGUNDO", 540, 1630, 38, CY, ramp(lt, 1.4, 1.8))
    return glow(over(fr, s_), 0.35)

def _aspira(t, lt):
    s_, cr = surf(); dib.fill_bg(cr, (10, 3, 6), (24, 6, 10)); dib.stars(cr, t, alpha=0.5)
    bx, by = 820, 600; k = ramp(lt, 0.4, 3.2)
    def disp(i, x, y):
        kk = min(1, k * (1.2 + 0.25 * (6 - i)))
        a = kk * 4; xx = lerp(x, bx, kk ** 1.5); yy = lerp(y, by, kk ** 1.5)
        return xx + math.sin(a + i) * 30 * (1 - kk), yy + math.cos(a + i) * 30 * (1 - kk)
    solar(cr, t, 480, 980, 0.55, disp)
    # el Sol también arrastrado
    bh(cr, bx, by, 70, 1.0)
    for i in range(14):  # espiral de succión (la idea equivocada)
        a = t * 3 + i * 0.45; r = 260 - (i * 17 + t * 120) % 240
        cr.arc(bx, by, r, a, a + 0.6); cr.set_source_rgba(1, 0.4, 0.3, 0.35); cr.set_line_width(3); cr.stroke()
    if lt > 2.2:
        p = ramp(lt, 2.2, 3.3); dib.person(cr, lerp(180, bx - 40, p), lerp(1150, by + 40, p), 2.2 * (1 - p * 0.7), (240, 240, 240))
    return s_, cr

def sc_aspira(t, lt, s):
    s_, cr = _aspira(t, lt)
    label_box(cr, "¿SE LO TRAGA TODO?", 540, 1540, 56, RED, ramp(lt, 0.2, 0.5))
    return glow(to_bgr(s_), 0.5)

def sc_freeze(t, lt, s):
    s_, cr = _aspira(25.0 + 3.2, 3.2)
    fr = to_bgr(s_)
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY); fr = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR); fr = (fr * 0.55).astype(np.uint8)
    s2, cr = surf(); k = ramp(lt, 0.05, 0.3)
    cr.set_line_width(46); cr.set_source_rgba(*rgb(RED), k); cr.set_line_cap(1)
    cr.move_to(300, 560); cr.line_to(300 + 480 * k, 560 + 600 * k); cr.stroke()
    cr.move_to(780, 560); cr.line_to(780 - 480 * k, 560 + 600 * k); cr.stroke()
    label_box(cr, "NO FUNCIONA ASÍ", 540, 1540, 62, RED, k)
    return over(fr, s2)

def sc_orbita(t, lt, s):
    c = cues(s); s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (6, 8, 18)); dib.stars(cr, t, alpha=0.6)
    if lt < c[1]:
        # misma masa: estrella y agujero negro con un planeta girando igual
        for cx, isbh in ((290, False), (790, True)):
            cy = 860
            cr.arc(cx, cy, 170, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.18); cr.set_line_width(2); cr.stroke()
            if isbh: bh(cr, cx, cy, 30, 1.0, disk=False)
            else: sun(cr, cx, cy, 55)
            a = lt * 1.6; px, py = cx + math.cos(a) * 170, cy + math.sin(a) * 170
            dib.earth(cr, px, py, 20, t)
            # flecha de tirón
            dx, dy = cx - px, cy - py; L = math.hypot(dx, dy)
            cr.move_to(px + dx / L * 28, py + dy / L * 28); cr.line_to(px + dx / L * 90, py + dy / L * 90)
            cr.set_source_rgba(*rgb(AMB), 0.9); cr.set_line_width(5); cr.stroke()
        label_box(cr, "ESTRELLA", 290, 1080, 34, CY); label_box(cr, "AGUJERO NEGRO", 790, 1080, 34, CY)
        label_box(cr, "MISMA MASA = MISMO TIRÓN", 540, 1540, 48, AMB, ramp(lt, 0.4, 0.8))
    else:
        l2 = lt - c[1]; cx, cy = 540, 860; k = ramp(l2, 0.5, 1.6)
        cr.save(); cr.translate(cx, cy); cr.scale(1, 0.6); cr.arc(0, 0, 330, 0, 6.283); cr.restore()
        cr.set_source_rgba(0.4, 0.7, 1, 0.35); cr.set_line_width(3); cr.set_dash([12, 10]); cr.stroke(); cr.set_dash([])
        sun(cr, cx, cy, 90 * (1 - k) + 1, 1 - k)
        if k > 0: bh(cr, cx, cy, 34 * k, k)
        a = l2 * 1.2 + 1.0; dib.earth(cr, cx + math.cos(a) * 330, cy + math.sin(a) * 330 * 0.6, 30, t)
        label_box(cr, "LA TIERRA SIGUE IGUAL", 540, 1540, 50, CY, ramp(l2, 1.4, 1.8))
    return glow(to_bgr(s_), 0.45)

def sc_tiron(t, lt, s):
    c = cues(s); s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (6, 8, 18)); dib.stars(cr, t, alpha=0.6)
    cx, cy = 540, 860
    p = ramp(lt, 0.2, 5.0)
    bx, by = lerp(-150, 1250, p), lerp(420, 1180, p)
    def disp(i, x, y):
        dx, dy = bx - x, by - y; d = math.hypot(dx, dy) + 60
        f = min(120, 9e5 / d ** 2) * ramp(lt, 0.4, 1.2)
        return x + dx / d * f, y + dy / d * f
    e_out = c[1] + 2.4
    pos = solar(cr, t, cx, cy, 0.55, disp, skip=(2,))
    ex, ey = pos[2]
    if lt > e_out:  # la Tierra sale despedida
        q = ramp(lt, e_out, e_out + 1.6); ex, ey = lerp(ex, -60, q), lerp(ey, 520, q)
    ice = ramp(lt, c[1] + 1.0, c[1] + 2.2)
    dib.earth(cr, ex, ey, 18 + 6 * ice, t, tint=((235, 245, 255), 0.75 * ice))
    bh(cr, bx, by, 34, 1.0)
    glow_dot(cr, bx, by, 160, (255, 140, 60), 0.25)
    if lt < c[1]: label_box(cr, "ÓRBITAS DESORDENADAS", 540, 1540, 50, AMB, ramp(lt, 0.4, 0.8))
    elif lt < e_out: label_box(cr, "AÑO MÁS LARGO · TIERRA HELADA", 540, 1540, 44, CY, ramp(lt, c[1] + 0.3, c[1] + 0.6))
    else: label_box(cr, "O EXPULSADA A LA OSCURIDAD", 540, 1540, 46, RED, ramp(lt, e_out, e_out + 0.3))
    return glow(to_bgr(s_), 0.45)

def sc_espagueti(t, lt, s):
    fr = lens(sky(scroll=1200), 540, 1200, 150)
    s_, cr = surf()
    k = ramp(lt, 0.4, 2.8)
    y = lerp(880, 970, k); sy = 1 + 1.4 * k; sx = 1 - 0.55 * k
    cr.save(); cr.translate(540, y); cr.scale(sx * 2.4, sy * 2.4); dib.person(cr, 0, 0, 1.0, (235, 235, 240)); cr.restore()
    a = ramp(lt, 0.6, 1.0)
    for yy, d in ((y - 62 * sy * 2.4 - 20, -1), (y + 30 * sy * 2.4 + 10, 1)):
        cr.move_to(540, yy); cr.line_to(540, yy + d * 90); cr.set_source_rgba(*rgb(AMB), a); cr.set_line_width(8); cr.stroke()
        cr.move_to(520, yy + d * 70); cr.line_to(540, yy + d * 95); cr.line_to(560, yy + d * 70); cr.stroke()
    for xx, d in ((540 - 80, 1), (540 + 80, -1)):
        cr.move_to(xx - d * 90, y - 40); cr.line_to(xx - d * 20, y - 40); cr.set_source_rgba(*rgb(CY), a); cr.set_line_width(6); cr.stroke()
    label_box(cr, "ESPAGUETIZACIÓN", 540, 1540, 56, AMB, ramp(lt, 0.8, 1.1))
    return glow(over(fr, s_), 0.35)

def sc_gaia(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (6, 8, 18)); dib.stars(cr, t, alpha=0.7)
    ax, bx, y = 170, 860, 860
    sun(cr, ax, y, 26); dib.earth(cr, ax + 48, y - 20, 9, t)
    label_box(cr, "TÚ", ax, y + 90, 36, CY)
    k = ramp(lt, 0.3, 2.6)
    cr.move_to(ax + 70, y); cr.line_to(lerp(ax + 70, bx - 70, k), y); cr.set_source_rgba(1, 1, 1, 0.7); cr.set_line_width(4); cr.set_dash([16, 12]); cr.stroke(); cr.set_dash([])
    a = ramp(lt, 1.6, 2.2)
    if a > 0:
        o = lt * 1.4
        cr.arc(bx, y, 95, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.2 * a); cr.set_line_width(2); cr.stroke()
        bh(cr, bx, y, 30, a, disk=False)
        sun(cr, bx + math.cos(o) * 95, y + math.sin(o) * 95, 18, a)
        label_box(cr, "GAIA BH1", bx, y + 160, 36, AMB, a)
    v = int(1560 * ease(k))
    label_box(cr, f"{v:,}".replace(",", ".") + " AÑOS LUZ", 540, 1540, 60, AMB, ramp(lt, 0.2, 0.5))
    return glow(to_bgr(s_), 0.45)

def sc_final(t, lt, s):
    img = sky(scroll=lt * 6, dx=0)
    ap = [ramp(lt, 0.6 + i * 0.5, 1.2 + i * 0.5) for i in range(4)]
    for (x, y, e), a in zip(((250, 640, 80), (850, 560, 70), (330, 1040, 65), (800, 1120, 85)), ap):
        if a > 0: img = lens(img, x, y, e * a + 1)
    # al final vuelve el gran agujero del principio (bucle)
    b = ramp(lt, 3.4, 5.0)
    if b > 0: img = lens(img, lerp(900, 640, b), lerp(1000, 900, b), 170 * b + 1)
    s_, cr = surf(); skyline(cr, t); balcony(cr)
    label_box(cr, "MILLONES SIN DESCUBRIR", 540, 1560, 50, AMB, ramp(lt, 0.3, 0.6) * (1 - ramp(lt, 4.6, 5.0)))
    return glow(over(img, s_), 0.35)
