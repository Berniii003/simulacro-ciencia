"""Escenas del Short Y2: Júpiter donde está la Luna."""
import os, math, functools, numpy as np, cv2
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib
from dib import circle, glow_dot, rrect, label_box, rgb

NAME = "Y2_jupiter_luna"
VOZ = os.path.dirname(os.path.abspath(__file__))+"/Y2_jupiter_luna_voz.json"
HOOK = "¿Y SI JÚPITER ESTUVIERA DONDE ESTÁ LA LUNA?"
ACCENT = ("JÚPITER", "LUNA", "LUNA?", "MAREAS", "VOLCANES", "ÍO", "ÚLTIMA")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 46.0
SFX = {"crece": "boom", "orbita2": "hit", "io2": "hit", "final": "hit"}

# ---------- Júpiter procedural ----------
@functools.lru_cache(None)
def jtex():
    th, tw = 1024, 2048
    y = np.linspace(-1, 1, th)[:, None]
    rng = np.random.default_rng(7)
    n = np.zeros((th, tw), np.float32)
    for o in range(5):
        g = rng.random((4 * 2 ** o, 8 * 2 ** o)).astype(np.float32)
        n += cv2.resize(g, (tw, th), interpolation=cv2.INTER_CUBIC) / 2 ** o
    n /= 2
    lat = y * 1.0 + (n - 0.5) * 0.06
    bands = np.sin(lat * 26) * 0.5 + 0.5 + np.sin(lat * 61 + 1) * 0.2
    c_light = np.array([226, 214, 190], np.float32); c_dark = np.array([150, 105, 70], np.float32); c_or = np.array([200, 140, 90], np.float32)
    b = np.clip(bands, 0, 1)[..., None]
    tex = c_dark * (1 - b) + c_light * b
    tex = tex * (0.9 + 0.2 * n[..., None])
    tex = tex * (1 - 0.25 * np.exp(-((y - 0.0) ** 2) / 0.01))[..., None] + c_or * 0.25 * np.exp(-((y - 0.0) ** 2) / 0.01)[..., None]
    # Gran Mancha Roja
    yy, xx = np.mgrid[0:th, 0:tw].astype(np.float32)
    e = ((xx - 1300) / 120) ** 2 + ((yy - 650) / 52) ** 2
    m = np.exp(-e * 1.2)[..., None]
    tex = tex * (1 - m) + np.array([190, 90, 60], np.float32) * m
    tex = cv2.GaussianBlur(tex, (0, 0), 1.2)
    return np.clip(tex[..., ::-1], 0, 255).astype(np.uint8)  # BGR

@functools.lru_cache(8)
def _sphere(R):
    y, x = np.mgrid[-R:R, -R:R].astype(np.float32) + 0.5
    r2 = (x * x + y * y) / (R * R); m = r2 < 1
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    lat = np.arcsin(np.clip(y / R, -1, 1)); lon = np.arctan2(x / R, z)
    shade = np.clip(0.25 + 0.85 * (z * 0.8 - x / R * 0.35 - y / R * 0.25), 0, 1.1) * (0.55 + 0.45 * z ** 0.4)
    return lat, lon, m, shade

def jupiter(fr, cx, cy, R, rot=0.0, bright=1.0):
    R = max(2, int(R)); tex = jtex(); th, tw = tex.shape[:2]
    lat, lon, m, shade = _sphere(R)
    mx = ((lon / np.pi * 0.5 + 0.5 + rot) % 1) * (tw - 1) * 0.5
    my = (lat / np.pi + 0.5) * (th - 1)
    img = cv2.remap(tex, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR)
    img = np.clip(img * (shade * bright)[..., None], 0, 255).astype(np.uint8)
    x0, y0 = int(cx - R), int(cy - R)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + 2 * R), min(H, y0 + 2 * R)
    if xa >= xb or ya >= yb: return
    a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)[ya - y0:yb - y0, xa - x0:xb - x0, None]
    fr[ya:yb, xa:xb] = (fr[ya:yb, xa:xb] * (1 - a) + img[ya - y0:yb - y0, xa - x0:xb - x0] * a).astype(np.uint8)

def landscape(cr, t, lit=0.0):
    # cielo
    c0 = tuple(int(lerp(a, b, lit)) for a, b in zip((6, 10, 28), (70, 80, 110)))
    c1 = tuple(int(lerp(a, b, lit)) for a, b in zip((20, 30, 60), (150, 140, 130)))
    dib.fill_bg(cr, c0, c1); dib.stars(cr, t, alpha=1 - lit * 0.9)

def hills(cr, t, lit=0.0):
    cA = tuple(int(lerp(a, b, lit)) for a, b in zip((10, 14, 24), (70, 60, 50)))
    cB = tuple(int(lerp(a, b, lit)) for a, b in zip((4, 6, 12), (40, 34, 30)))
    cr.move_to(0, 1450)
    for x in range(0, W + 60, 60): cr.line_to(x, 1450 - 90 * math.sin(x / 210) - 40 * math.sin(x / 77))
    cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgb(*rgb(cA)); cr.fill()
    cr.move_to(0, 1600)
    for x in range(0, W + 60, 60): cr.line_to(x, 1600 - 60 * math.sin(x / 150 + 2) - 30 * math.sin(x / 50))
    cr.line_to(W, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgb(*rgb(cB)); cr.fill()
    rng = np.random.default_rng(3)
    for i in range(70):  # luces de ciudad
        x = rng.random() * W; y = 1600 + rng.random() * 220
        circle(cr, x, y, 2 + rng.random() * 2.5, (255, 200, 120), 0.9 * (1 - lit * 0.6))
    for i in range(5):  # árboles
        x = 80 + i * 230 + rng.random() * 60; y = 1590 - 50 * math.sin(x / 150 + 2)
        cr.move_to(x, y - 120); cr.line_to(x - 45, y); cr.line_to(x + 45, y); cr.close_path(); cr.set_source_rgb(*rgb(cB)); cr.fill()

def sky_scene(t, R, lit=0.0, moon=False, rot_speed=0.004):
    s_, cr = surf(); landscape(cr, t, lit)
    fr = to_bgr(s_)
    if moon:
        s2, c2 = surf(); c2.set_source_rgba(0, 0, 0, 0); c2.paint()
    jupiter(fr, 540, 900, R, t * rot_speed, 1.0 + lit * 0.4)
    s3, c3 = surf(); c3.set_source_surface(s_, 0, 0); c3.paint()
    # colinas por encima
    s4, c4 = surf(); hills(c4, t, lit)
    a = np.ndarray((H, W, 4), np.uint8, s4.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    fr = (fr * (1 - al) + a[..., :3] * al).astype(np.uint8)
    return fr

def sc_noche(t, lt, s):
    s_, cr = surf(); landscape(cr, t)
    glow_dot(cr, 540, 900, 70, (230, 235, 255), 0.6); circle(cr, 540, 900, 14, (240, 240, 230))
    hills(cr, t)
    return glow(to_bgr(s_), 0.5)

def sc_crece(t, lt, s):
    k = ease(min(lt / 2.6, 1)); R = lerp(14, 560, k ** 1.5)
    fr = sky_scene(t, R)
    return glow(fr, 0.35)

def sc_cielo(t, lt, s):
    fr = sky_scene(t, 560 + lt * 4)
    return glow(fr, 0.3)

def sc_punos(t, lt, s):
    fr = sky_scene(t, 560)
    s_, cr = surf()
    up = ease(min(lt / 0.8, 1))
    for i, x in enumerate((330, 750)):
        y = lerp(2200, 960, up)
        cr.save(); cr.translate(x, y)
        cr.move_to(-70, 80); cr.line_to(-110 + i * 40, 1200); cr.line_to(110 + i * 40, 1200); cr.line_to(90, 80); cr.close_path()
        cr.set_source_rgb(*rgb((22, 18, 20))); cr.fill()
        rrect(cr, -150, -150, 300, 270, 90); cr.set_source_rgb(*rgb((26, 20, 22))); cr.fill()
        for k in range(4): rrect(cr, -140 + k * 70, -170, 66, 90, 30); cr.fill()
        cr.restore()
    a = np.ndarray((H, W, 4), np.uint8, s_.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    fr = (fr * (1 - al) + a[..., :3] * al).astype(np.uint8)
    return fr

def sc_lleno(t, lt, s):
    lit = ramp(lt, 0.3, 2.0)
    fr = sky_scene(t, 560, lit)
    return glow(fr, 0.3 + lit * 0.5)

def sc_orbita(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (4, 6, 16), (10, 14, 34)); dib.stars(cr, t)
    fr = to_bgr(s_); jupiter(fr, 540, 900, 300, t * 0.01)
    c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    s2, c2 = surf()
    n = int(318 * ramp(lt, 0.2, 2.6)) if lt < c1 else 318
    for i in range(n):
        a = i * 2.39996; r = 280 * math.sqrt(i / 318)
        dib.earth(c2, 540 + math.cos(a) * r, 900 + math.sin(a) * r, 7)
    label_box(c2, f"{n} TIERRAS", 540, 1540, 48, (255, 176, 32))
    if lt >= c1:  # Júpiter "gira alrededor nuestro" -> tachado
        u = lt - c1
        dib.earth(c2, 540, 1440, 30)
        c2.arc(540, 1440, 90, 0, 6.283); c2.set_source_rgba(1, 1, 1, 0.5); c2.set_line_width(3); c2.stroke()
    a = np.ndarray((H, W, 4), np.uint8, s2.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    fr = (fr * (1 - al) + a[..., :3] * al).astype(np.uint8)
    return glow(fr, 0.4)

def sc_orbita2(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (4, 6, 16), (10, 14, 34)); dib.stars(cr, t)
    cr.save(); cr.translate(540, 900); cr.scale(1, 0.42); cr.arc(0, 0, 420, 0, 6.283); cr.restore()
    cr.set_source_rgba(0.25, 0.83, 0.9, 0.6); cr.set_line_width(3); cr.set_dash([14, 12]); cr.stroke(); cr.set_dash([])
    fr = to_bgr(s_); ang = lt * 1.3
    ex, ey = 540 + math.cos(ang) * 420, 900 + math.sin(ang) * 420 * 0.42
    behind = math.sin(ang) < 0
    s2, c2 = surf()
    if behind: dib.earth(c2, ex, ey, 34)
    a = np.ndarray((H, W, 4), np.uint8, s2.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    fr = (fr * (1 - al) + a[..., :3] * al).astype(np.uint8)
    jupiter(fr, 540, 900, 230, t * 0.02)
    s3, c3 = surf()
    if not behind: dib.earth(c3, ex, ey, 34)
    label_box(c3, "1 VUELTA = 1,5 DÍAS", 540, 1420, 48, (255, 176, 32), ramp(lt, 1.5, 1.9))
    a = np.ndarray((H, W, 4), np.uint8, s3.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    fr = (fr * (1 - al) + a[..., :3] * al).astype(np.uint8)
    return glow(fr, 0.4)

def sc_marea(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (4, 6, 16), (10, 14, 34)); dib.stars(cr, t)
    fr = to_bgr(s_); jupiter(fr, 540, -300, 700, t * 0.01)
    c1 = s["cues"][1] if len(s["cues"]) > 1 else 99
    s2, c2 = surf()
    st = 1 + 0.18 * ramp(lt, 0.3, 1.8)
    c2.save(); c2.translate(540, 1050); c2.scale(1 / st ** 0.5, st); c2.arc(0, 0, 330, 0, 6.283); c2.restore()
    c2.set_source_rgba(0.3, 0.6, 1, 0.45); c2.fill()
    heat = ramp(lt, c1 + 0.3, c1 + 2.5) if lt >= c1 else 0
    dib.earth(c2, 540, 1050, 300, t, tint=((190, 50, 15), 0.75 * heat))
    if heat > 0:
        rng = np.random.default_rng(5); c2.set_line_width(5)
        for k in range(10):
            x, y = 540 + (rng.random() - .5) * 400, 1050 + (rng.random() - .5) * 400
            c2.move_to(x, y)
            for j in range(4): x += (rng.random() - .5) * 90; y += (rng.random() - .5) * 90; c2.line_to(x, y)
            c2.set_source_rgba(1, 0.7, 0.2, heat); c2.stroke()
    label_box(c2, "MAREAS ×25.000", 540, 1520, 52, (255, 176, 32), ramp(lt, 0.4, 0.8))
    a = np.ndarray((H, W, 4), np.uint8, s2.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    fr = (fr * (1 - al) + a[..., :3] * al).astype(np.uint8)
    return glow(fr, 0.5)

def io_disk(cr, x, y, r, t):
    cr.save(); cr.arc(x, y, r, 0, 6.283); cr.clip()
    cr.arc(x, y, r, 0, 6.283); cr.set_source(dib.radial(cr, x - r * .3, y - r * .3, r * 1.5, [(0, (250, 235, 120), 1), (1, (170, 140, 40), 1)])); cr.fill()
    rng = np.random.default_rng(11)
    for i in range(22):
        circle(cr, x + (rng.random() - .5) * 1.8 * r, y + (rng.random() - .5) * 1.8 * r, r * (0.04 + rng.random() * 0.08), [(120, 60, 30), (230, 120, 40), (40, 30, 25), (250, 250, 220)][i % 4], 0.85)
    cr.restore()
    cr.arc(x, y, r, 0, 6.283); cr.set_source(dib.radial(cr, x - r * .5, y - r * .5, r * 2.2, [(0.5, (0, 0, 0), 0), (1, (0, 0, 0), 0.75)])); cr.fill()

def sc_io(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (4, 6, 16), (10, 14, 34)); dib.stars(cr, t)
    fr = to_bgr(s_); jupiter(fr, 540, 820, 250, t * 0.02)
    s2, c2 = surf()
    for r, col, name, d, y in ((360, (250, 230, 120), "ÍO · 421.700 KM", 0, 1500), (330, (200, 210, 230), "LUNA · 384.400 KM", 1, 1590)):
        c2.save(); c2.translate(540, 820); c2.scale(1, 0.35); c2.arc(0, 0, r, 0, 6.283); c2.restore()
        c2.set_source_rgba(*rgb(col), 0.6); c2.set_line_width(3); c2.stroke()
        label_box(c2, name, 540, y, 42, col, ramp(lt, 0.3 + d * 0.6, 0.7 + d * 0.6))
    ang = lt * 0.9; io_disk(c2, 540 + math.cos(ang) * 360, 820 + math.sin(ang) * 126, 26, t)
    a = np.ndarray((H, W, 4), np.uint8, s2.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    fr = (fr * (1 - al) + a[..., :3] * al).astype(np.uint8)
    return glow(fr, 0.4)

def sc_io2(t, lt, s):
    s_, cr = surf(); dib.fill_bg(cr, (2, 3, 8), (8, 8, 20)); dib.stars(cr, t)
    io_disk(cr, 540, 1000, 420, t)
    rng = np.random.default_rng(12)
    for k, (a0, h) in enumerate(((-0.9, 260), (-0.2, 340), (0.6, 220))):
        bx, by = 540 + math.sin(a0) * 420, 1000 - math.cos(a0) * 420
        grow = ramp(lt, k * 0.4, k * 0.4 + 1.2)
        for i in range(90):
            ph = (i / 90 + lt * 0.35) % 1; spread = (rng.random() - .5) * 1.6
            px = bx + math.sin(a0) * h * ph * grow + spread * h * 0.5 * math.sin(ph * 3.14) * grow
            py = by - math.cos(a0) * h * ph * grow * (1.4 - ph * 0.8)
            circle(cr, px, py, 3 + rng.random() * 4, (255, 210, 150), 0.6 * (1 - ph))
    label_box(cr, "+400 VOLCANES ACTIVOS", 540, 1560, 48, (255, 176, 32), ramp(lt, 0.4, 0.8))
    return glow(to_bgr(s_), 0.6)

def sc_final(t, lt, s):
    fr = sky_scene(t, 560)
    fade = ramp(lt, 1.6, 3.2)
    fr = (fr * (1 - 0.75 * fade)).astype(np.uint8)
    return glow(fr, 0.3)
