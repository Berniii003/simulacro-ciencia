"""Escenas del Short Y3: volar en Titán (imágenes del SIM 07 recortadas en vertical + rótulos)."""
import os, subprocess, functools, numpy as np, cv2
from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp
import dib

NAME = "Y3_titan_volar"
VOZ = os.path.dirname(os.path.abspath(__file__))+"/Y3_titan_volar_voz.json"
HOOK = "¿Y SI PUDIERAS VOLAR CON TUS PROPIOS BRAZOS?"
ACCENT = ("VOLAR", "BRAZOS", "BRAZOS?", "TITÁN", "DESPEGARÍAS", "METANO", "DRAGONFLY")
LABEL = "SIMULACRO · ¿Y SI…?"
ENDCARD = "SÍGUEME: CADA SEMANA CAEMOS EN UN SITIO NUEVO"
ROOT = 52.0
SFX = {"titan": "whoosh", "frio": "hit", "kraken": "whoosh"}
SRC = os.environ.get("TITAN_SRC", "/mnt/user-data/outputs/SIM07_Titan/SIMULACRO_07_Titan.mp4")

# escena -> (inicio en el vídeo largo, centro horizontal del recorte 0..1, zoom)
CLIPS = {"vuelo": (313.5, 0.5, -1.6, 7.5), "titan": (160.0, 0.79, 1.0, 9), "peso": (299.0, 0.5, 1.0, 4.5), "aire": (148.0, 0.5, 1.0, 9),
         "frio": (339.0, 0.5, 1.0, 9), "lluvia": (126.0, 0.5, 1.0, 9), "kraken": (323.5, 0.3, 1.0, 9), "dragonfly": (408.0, 0.5, 1.0, 4)}
STATS = {"peso": [("GRAVEDAD", "14 %")], "aire": [("AIRE", "×4 MÁS DENSO")], "frio": [("TEMPERATURA", "-179 °C")],
         "kraken": [("KRAKEN MARE", "= 5 GRANDES LAGOS")], "dragonfly": [("DRAGONFLY", "2028")]}

class Reader:
    def __init__(self): self.cap = cv2.VideoCapture(SRC); self.pos = None; self.last = None
    def get(self, t):
        f = int(round(t * 30))
        if self.pos is None or f < self.pos or f > self.pos + 60:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, f); self.pos = f
        while self.pos <= f:
            ok, fr = self.cap.read(); self.pos += 1
            if ok: self.last = fr
        return self.last
R = Reader()

def vertical(src, cx, zoom, lt):
    if zoom < 0:  # modo "encajar": recorte ancho sobre fondo difuminado
        z = -zoom; h, w = src.shape[:2]; cw, ch = int(w / z), int(h / z)
        x0, y0 = int(cx * w - cw / 2), int((h - ch) / 2)
        part = src[y0:y0 + ch, x0:x0 + cw]
        bg = cv2.resize(cv2.GaussianBlur(cv2.resize(part, (W // 8, H // 8)), (0, 0), 3), (W, H))
        bg = (bg * 0.7).astype(np.uint8)
        sc = 1 + 0.03 * lt / 6; fw = int(W * 1.35 * sc); fh = int(fw * ch / cw)
        fg = cv2.resize(part, (fw, fh), interpolation=cv2.INTER_CUBIC)
        X0 = (W - fw) // 2; Y0 = 900 - fh // 2
        xa, xb = max(0, X0), min(W, X0 + fw)
        bg[Y0:Y0 + fh, xa:xb] = fg[:, xa - X0:xb - X0]
        return bg
    h, w = src.shape[:2]; ch = h / zoom / (1 + 0.04 * lt / 6); cw = ch * W / H
    x0 = int(np.clip(cx * w - cw / 2, 0, w - cw)); y0 = int((h - ch) / 2)
    crop = src[y0:y0 + int(ch), x0:x0 + int(cw)]
    return cv2.resize(crop, (W, H), interpolation=cv2.INTER_CUBIC)

def stat(fr, lt, items):
    s_, cr = surf()
    for i, (a, b) in enumerate(items):
        k = ramp(lt, 0.3 + i * 0.3, 0.7 + i * 0.3)
        dib.label_box(cr, a, 540, 1500, 40, (63, 211, 230), k)
        dib.label_box(cr, b, 540, 1600, 62, (255, 176, 32), k)
    a = np.ndarray((H, W, 4), np.uint8, s_.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    return (fr * (1 - al) + a[..., :3] * al).astype(np.uint8)

def make(scene):
    def fn(t, lt, s):
        t0, cx, z, mx = CLIPS[scene]
        u = lt % (2 * mx); u = u if u < mx else 2 * mx - u
        fr = vertical(R.get(t0 + u), cx, z, lt)
        fr = cv2.convertScaleAbs(fr, alpha=1.08, beta=4)
        if scene in STATS: fr = stat(fr, lt, STATS[scene])
        return fr
    return fn

for _k in CLIPS: globals()["sc_" + _k] = make(_k)
