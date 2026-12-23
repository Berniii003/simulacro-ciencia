"""Marco común para Shorts verticales «¿Y si…?»: capas de texto, subtítulos, barra, audio y codificación."""
import json, math, subprocess, functools, numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

import os as _os
FORMAT = _os.environ.get("FORMAT", "9:16")  # "16:9" para vídeos largos
W, H = (1920, 1080) if FORMAT == "16:9" else (1080, 1920)
FPS = 30
ARCH = "/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
_F = _os.path.dirname(_os.path.abspath(__file__)) + "/fuentes/"   # copia propia por si el equipo no trae las fuentes de Google
if not _os.path.exists(ARCH): ARCH = _F + "ArchivoBlack-Regular.ttf"
if not _os.path.exists(MONT): MONT = _F + "Montserrat[wght].ttf"
AMBER = (255, 176, 32); CYAN = (63, 211, 230); WHITE = (255, 255, 255)

def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def ramp(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, x): return a + (b - a) * x

@functools.lru_cache(None)
def pfont(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f

def _wrap(text, f, maxw, d):
    words, lines, cur = text.split(), [], ""
    for w in words:
        c = (cur + " " + w).strip()
        if d.textlength(c, font=f) <= maxw or not cur: cur = c
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

@functools.lru_cache(256)
def text_rgba(text, size, path=ARCH, color=WHITE, stroke=10, maxw=960, accent=None, lh=1.08, wght=None):
    """Bloque de texto centrado con trazo negro: devuelve (rgba uint8, ancho, alto). accent: palabras en ámbar."""
    f = pfont(path, size, wght); d0 = ImageDraw.Draw(Image.new("L", (10, 10)))
    lines = _wrap(text, f, maxw, d0)
    lhp = int(size * lh); w = maxw + 2 * stroke + 20; h = lhp * len(lines) + 2 * stroke + int(size * 0.35)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    acc = set(a.upper() for a in (accent or []))
    for i, ln in enumerate(lines):
        y = stroke + i * lhp; x = (w - d.textlength(ln, font=f)) / 2
        for word in ln.split(" "):
            c = AMBER if word.upper().strip("¿?¡!.,…") in acc or any(ch.isdigit() for ch in word) else color
            d.text((x, y), word, font=f, fill=c + (255,), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += d.textlength(word + " ", font=f)
    a = np.array(im)
    return a, w, h

def blit(frame, rgba, cx, cy, alpha=1.0, scale=1.0):
    """Pega rgba (RGB) centrado en cx,cy sobre frame BGR uint8."""
    if alpha <= 0.01: return
    if scale != 1.0:
        rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    src = rgba[ya - y0:yb - y0, xa - x0:xb - x0]
    a = (src[..., 3:4].astype(np.float32) / 255.0) * alpha
    dst = frame[ya:yb, xa:xb].astype(np.float32)
    frame[ya:yb, xa:xb] = (dst * (1 - a) + src[..., 2::-1].astype(np.float32) * a).astype(np.uint8)

# ---------- subtítulos de 3 palabras ----------
def chunks(cues, n=3):
    out = []
    for c in cues:
        words = c["text"].split(); groups = [words[i:i + n] for i in range(0, len(words), n)]
        if len(groups) > 1 and len(groups[-1]) == 1: groups[-2] += groups[-1]; groups.pop()
        tot = sum(len(" ".join(g)) for g in groups); t = c["start"]; dur = c["end"] - c["start"]
        for g in groups:
            s = " ".join(g); dd = dur * len(s) / tot
            out.append((t, t + dd, s.strip(",.").upper())); t += dd
    return out

@functools.lru_cache(256)
def sub_rgba(ws, k, color, size=92, maxw=930):
    """Subtítulo VIVO: hasta dos líneas, sombra propia y la palabra que se está diciendo (k) en el color del canal."""
    f = pfont(MONT, size, 900); d0 = ImageDraw.Draw(Image.new("L", (8, 8))); an = [d0.textlength(w, font=f) for w in ws]; sp = d0.textlength(" ", font=f)
    lin, x = [[]], 0
    for i, a in enumerate(an):
        if lin[-1] and x + a > maxw: lin.append([]); x = 0
        lin[-1].append(i); x += a + sp
    lh = int(size * 1.08); w, h = max(maxw, int(max(an))) + 60, lh * len(lin) + 70; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for paso in (0, 1, 2):                                  # sombra, contorno y letra: así ningún contorno pisa a la palabra vecina
        for n, l in enumerate(lin):
            x = (w - sum(an[i] for i in l) - sp * (len(l) - 1)) / 2; y = 14 + n * lh
            for i in l:
                if paso < 2: d.text((x, y + (9 if paso == 0 else 0)), ws[i], font=f, fill=(24, 10, 32, 255), stroke_width=13, stroke_fill=(24, 10, 32, 255))
                else: d.text((x, y), ws[i], font=f, fill=(color if i == k else WHITE) + (255,))
                x += an[i] + sp
    return np.array(im)
def golpe_zoom(fr, lt, k=.07, d=.18):
    """Entrada de plano: empieza un poco acercado y se asienta."""
    if lt >= d: return fr
    z = 1 + k * (1 - ease(lt / d)); return cv2.warpAffine(fr, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR)

class Overlay:
    def __init__(self, voz, hook, accent, label):
        self.cues = voz["cues"]; self.D = voz["duration"]; self.ch = chunks(self.cues)
        self.hook = hook; self.accent = accent; self.label = label; self.suby = 1290; self.vivo = False   # vivo: el gancho solo sale al principio y no tapa la escena
    def prepara(self, aud, sr):
        """Modo VIVO: subtítulos cortados con sentido y sincronizados palabra a palabra con la voz."""
        from tiempos import palabras, grupos
        self.vivo = True; self.sub = [g for c in self.cues for g in grupos(palabras(c, aud, sr))]
    def draw_vivo(self, fr, t):
        if t < 2.4: r = text_rgba(self.hook, 74, ARCH, WHITE, 9, 980, tuple(self.accent)); blit(fr, r[0], W / 2, 340, 1 - ramp(t, 2.1, 2.4), 0.82)
        lab = text_rgba(self.label, 28, MONT, WHITE, 4, 500, None, 1.0, 800); blit(fr, lab[0], W / 2, 92, 0.75)
        for i, g in enumerate(self.sub):
            fin = self.sub[i + 1][0][1] if i + 1 < len(self.sub) and self.sub[i + 1][0][1] - g[-1][2] < .3 else g[-1][2] + .12
            if g[0][1] <= t < fin:
                k = max(j for j, p in enumerate(g) if p[1] <= t + 1e-6); a = g[0][1]
                blit(fr, sub_rgba(tuple(p[0].strip(",.…:;").upper() for p in g), k, AMBER), W / 2, self.suby, 1.0, 0.86 + 0.14 * ramp(t, a, a + 0.08)); break
    def draw(self, fr, t, D):
        if self.vivo: return self.draw_vivo(fr, t)
        # gancho arriba: grande los 2.5 primeros segundos, luego encogido y fijo
        k = ramp(t, 2.6, 3.2)
        rg = text_rgba(self.hook, 74, ARCH, WHITE, 9, 980, tuple(self.accent))
        blit(fr, rg[0], W / 2, lerp(580, 375, k), 1.0, lerp(1.0, 0.70, k))
        # etiqueta SIM
        lab = text_rgba(self.label, 30, MONT, CYAN, 4, 400, None, 1.0, 700)
        blit(fr, lab[0], W / 2, 150, 0.9)
        # barra de progreso
        y = 205; cv2.rectangle(fr, (90, y), (W - 90, y + 6), (60, 60, 60), -1)
        cv2.rectangle(fr, (90, y), (90 + int((W - 180) * min(t / D, 1)), y + 6), AMBER[::-1], -1)
        # subtítulo actual (aparece con un pequeño salto)
        for a, b, s in self.ch:
            if a <= t < b + 0.05:
                p = ramp(t, a, a + 0.08)
                r = text_rgba(s, 88, MONT, WHITE, 10, 940, tuple(self.accent), 1.05, 900)
                blit(fr, r[0], W / 2, self.suby, 1.0, 0.86 + 0.14 * p)
                break

# ---------- cairo ----------
def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_bgr(s):
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()); return a[..., :3].copy()

def glow(fr, amount=0.6, k=61):
    sm = cv2.resize(fr, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), k / 8)
    big = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)
    return cv2.addWeighted(fr, 1.0, big, amount, 0)

_GR = None
def grain(fr, t, amt=10):
    global _GR
    if _GR is None:
        rng = np.random.default_rng(5); _GR = [rng.integers(-amt, amt + 1, (H // 2, W // 2), dtype=np.int16) for _ in range(6)]
    g = cv2.resize(_GR[int(t * 24) % 6], (W, H), interpolation=cv2.INTER_NEAREST)
    return np.clip(fr.astype(np.int16) + g[..., None], 0, 255).astype(np.uint8)

_VIG = None
def vignette(fr, s=0.45):
    global _VIG
    if _VIG is None:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H / 2) / (H * 0.75)) ** 2)
        _VIG = (1 - s * np.clip(r, 0, 1) ** 2)[..., None].astype(np.float32)
    return (fr * _VIG).astype(np.uint8)

# ---------- audio ----------
SR = 44100; Q = SR / 24000      # Q: los desenfoques se ajustaron a 24 kHz; así suenan igual a 44,1
def music_bed(D, root=55.0, seed=1, pulse=True):
    """Pad grave + pulso suave, generado aquí."""
    t = np.arange(int(D * SR)) / SR; rng = np.random.default_rng(seed)
    ch = [root, root * 1.5, root * 2, root * 2.4]
    pad = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) * (0.5 + 0.5 * np.sin(2 * np.pi * (0.05 + 0.03 * i) * t)) for i, f in enumerate(ch)) / len(ch)
    pad *= 0.22
    if pulse:
        beat = 60 / 92; ph = (t % beat) / beat
        # fase integrada dentro de cada golpe (150 → 50 Hz). Con el tiempo absoluto dentro del seno, el barrido subía a varios kHz y pitaba
        kick = np.sin(2 * np.pi * 50 * beat * (ph + 2 / 30 * (1 - np.exp(-ph * 30)))) * np.exp(-ph * 9) * 0.25
        pad += kick
    n = rng.standard_normal(len(t)).astype(np.float32)
    air = cv2.GaussianBlur(n.reshape(1, -1), (0, 0), 6 * Q).ravel() * 0.05 * Q ** .5
    fade = np.minimum(1, t / 1.5) * np.minimum(1, (D - t) / 1.5)
    return ((pad + air) * fade).astype(np.float32)

def sfx_whoosh(d=0.6, seed=0):
    n = np.random.default_rng(seed).standard_normal(int(d * SR)).astype(np.float32)
    env = np.sin(np.linspace(0, np.pi, len(n))) ** 2
    n = cv2.GaussianBlur(n.reshape(1, -1), (0, 0), 3 * Q).ravel() * Q ** .5
    return n * env * 0.5

def sfx_boom(d=2.5, seed=1):
    t = np.arange(int(d * SR)) / SR
    n = np.random.default_rng(seed).standard_normal(len(t)).astype(np.float32)
    low = cv2.GaussianBlur(n.reshape(1, -1), (0, 0), 25 * Q).ravel() * 6 * Q ** .5
    s = (np.sin(2 * np.pi * 40 * t * (1 + 1.5 * np.exp(-t * 4))) * 0.9 + low) * np.exp(-t * 1.8)
    return s.astype(np.float32)

def sfx_hit(seed=2):
    t = np.arange(int(0.5 * SR)) / SR
    return (np.sin(2 * np.pi * 70 * t) * np.exp(-t * 10) * 0.8).astype(np.float32)

def sfx_pop(seed=3):
    t = np.arange(int(0.12 * SR)) / SR
    return (np.sin(2 * np.pi * (320 + 2600 * t) * t) * np.exp(-t * 38) * 0.55).astype(np.float32)

def mix(voice_wav, D, events, out_wav, root=55.0, bed_gain=0.55):
    import soundfile as sf
    v, sr = sf.read(voice_wav, dtype="float32")
    if sr != SR: import estudio; v = estudio.remuestrea(v, sr, SR)
    N = int(D * SR); vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
    bed = music_bed(D, root)[:N]
    # ducking: envolvente de la voz
    env = cv2.GaussianBlur(np.abs(vo).reshape(1, -1), (0, 0), SR * 0.08).ravel()
    env = env / (env.max() + 1e-9); duck = 1 - 0.65 * np.clip(env * 4, 0, 1)
    fx = np.zeros(N, np.float32)
    for t0, kind in events:
        if not kind: continue
        s = {"whoosh": sfx_whoosh(), "boom": sfx_boom(), "hit": sfx_hit(), "pop": sfx_pop()}[kind]
        i = int(t0 * SR); j = min(N, i + len(s)); fx[i:j] += s[:j - i]
    m = vo * 1.0 + bed * duck * bed_gain + fx * 0.45 * duck
    m = m / (np.abs(m).max() + 1e-9) * 0.89
    sf.write(out_wav, m, SR)

def encode(frames_iter, D, wav, out, crf=22, maxrate="7M"):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf), "-maxrate", maxrate, "-bufsize", maxrate, "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-shortest", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for fr in frames_iter: p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
