"""Motor de los Shorts de GOLPE MAESTRO.  uso: python3 short_golpe.py g_<tema> [stills t1 t2 … | cortes]
El módulo define NAME, CLAVE {PALABRA: "r"|"a"} (subtítulos en rojo o amarillo), GIRO (escena donde la música se corta y vuelve más fuerte) y
PLANOS = {escena: [(cuando, funcion, sonido), …]}: cuando = None (empieza la escena) o la palabra del guion en la que entra el plano;
funcion(cr, t, d) dibuja el plano (t = segundos desde que entra, d = lo que dura); sonido = efecto(s) al entrar, separados por espacio."""
import sys, os, re, json, math, unicodedata, importlib, subprocess, functools, numpy as np, cv2, soundfile as sf
from multiprocessing import Pool
import golpe as G
from golpe import W, H, FPS, cairo
HERE = G.HERE; SR = 44100
mod = importlib.import_module(sys.argv[1]); voz = json.load(open(f"{HERE}/{mod.NAME}_voz.json")); cues = voz["cues"]; D = voz["duration"]
AUD, _ = sf.read(f"{HERE}/{mod.NAME}_voz.wav", dtype="float32")
norm = lambda w: "".join(c for c in unicodedata.normalize("NFD", w.upper()) if c.isalnum() and not unicodedata.combining(c))

def palabras(c):
    """Reparte las palabras en el tiempo usando las pausas reales de la voz en cada signo de puntuación."""
    ws = c["text"].split(); a = AUD[int(c["start"] * SR):int(c["end"] * SR)]; n = 441
    e = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, len(a) - n, n)]); q = e < .035; sil = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i >= 9 and i > 5 and j < len(q) - 3: sil.append((i * .01, j * .01))
        i = max(j, i + 1)
    marks = [k for k, w in enumerate(ws[:-1]) if w[-1] in ",.…?!:;"]; dur = c["end"] - c["start"]
    peso = [len(norm(w)) + 1.2 for w in ws]; tot = sum(peso)
    # empareja signos y silencios en orden, con el menor desajuste total (dejar uno sin pareja cuesta 0,45 s)
    esp = [dur * sum(peso[:k + 1]) / tot for k in marks]; mid = [(x + y) / 2 for x, y in sil]; nm, ns = len(marks), len(sil)
    C = [[0.45 * (i + j) for j in range(ns + 1)] for i in range(nm + 1)]; B = {}
    for i in range(1, nm + 1):
        for j in range(1, ns + 1): C[i][j], B[i, j] = min((C[i - 1][j - 1] + abs(esp[i - 1] - mid[j - 1]), "m"), (C[i - 1][j] + .45, "i"), (C[i][j - 1] + .45, "j"))
    cortes = []; i, j = nm, ns
    while i and j:
        b = B[i, j]
        if b == "m": cortes.insert(0, (marks[i - 1], *sil[j - 1]))
        i -= b != "j"; j -= b != "i"
    out = []; k0, t0 = 0, 0.0
    for k, s0, s1 in cortes + [(len(ws) - 1, dur, dur)]:
        sub = peso[k0:k + 1]; tt = t0
        for w, p in zip(ws[k0:k + 1], sub): dd = (s0 - t0) * p / sum(sub); out.append((w, c["start"] + tt, c["start"] + tt + dd)); tt += dd
        k0, t0 = k + 1, s1
    return out
PAL = [palabras(c) for c in cues]
# planos
SEG = []
for i, c in enumerate(cues):
    for cuando, fn, *s in mod.PLANOS[c["scene"]]:
        t = 0.0 if not SEG else c["start"] - .06
        if cuando:
            hit = [p for p in PAL[i] if norm(p[0]) == norm(cuando)]; assert hit, f"«{cuando}» no está en la frase de {c['scene']}"
            t = hit[0][1] - .04
        SEG.append([t, fn, s[0] if s else "whoosh", c["scene"]])
FIN = [s[0] for s in SEG[1:]] + [D]
# subtítulos: 1-3 palabras
SUB = []
for pw in PAL:
    g = []
    for w in pw:
        g.append(w); lar = len(" ".join(x[0] for x in g))
        if w[0][-1] in ",.…?!:;" or len(g) == 3 or lar >= 13: SUB.append(g); g = []
    if g: SUB.append(g)
SUBT = [(g[0][1], (SUB[i + 1][0][1] if i + 1 < len(SUB) and SUB[i + 1][0][1] - g[-1][2] < .25 else g[-1][2] + .1), " ".join(re.sub(r"[.,…:;]", "", x[0]) for x in g).upper()) for i, g in enumerate(SUB)]

@functools.lru_cache(None)
def _tex():
    r = np.random.default_rng(4); n = cv2.GaussianBlur(r.standard_normal((H // 2, W // 2)).astype(np.float32), (0, 0), 1.2); n = cv2.resize(n / np.abs(n).max(), (W, H))
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); v = 1 - .3 * np.clip(((x / W - .5) ** 2 + (y / H - .5) ** 2) * 1.7, 0, 1)
    k = (v * (.985 + .05 * n) * 255).clip(0, 255).astype(np.uint8); return cv2.merge([cv2.convertScaleAbs(k, alpha=.93), cv2.convertScaleAbs(k, alpha=.985), k])
VIVO = getattr(mod, "VIVO", False)      # estilo nuevo (ESTILO.md): sin textura de papel, colores vivos
if VIVO: import vivo
def subt(cr, t):
    for a, b, s in SUBT:
        if a <= t < b:
            ws = s.split(); cr.select_font_face("Anton"); size = 128; cr.set_font_size(size)
            wd = [cr.text_extents(w)[4] for w in ws]; sp = 30; tot = sum(wd) + sp * (len(ws) - 1)
            if tot > 930: k = 930 / tot; size *= k; wd = [w * k for w in wd]; sp *= k; tot = 930
            with G.at(cr, W / 2, 1500 if VIVO else 1345, .84 + .16 * G.back((t - a) / .1)):
                x = -tot / 2
                for w, q in zip(ws, wd):
                    G.text(cr, w, x, 0, size, "Anton", {"r": (255, 74, 66), "a": (255, 206, 62)}.get(mod.CLAVE.get(norm(w)), (255, 255, 255)), 13, (0, 0, 0), align=0); x += q + sp
            return
def frame(t):
    i = max(k for k, s in enumerate(SEG) if s[0] <= t + 1e-6); t0, fn, _, _ = SEG[i]; lt = t - t0; d = FIN[i] - t0
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(s)
    z = 1.0 + .035 * lt / max(d, .1) + (.1 * (1 - G.ease(lt / .14)) if i else 0)     # golpe de zoom al entrar + empuje lento
    cr.translate(W / 2, 760); cr.scale(z, z); cr.translate(-W / 2, -760); fn(cr, lt, d); cr.identity_matrix()
    subt(cr, t); G.text(cr, "GOLPE MAESTRO", W / 2, 1620 if VIVO else 1530, 34, "Anton", G.BONE, 5, a=.8)
    if VIVO: return vivo.acabado(s)
    fr = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(); return cv2.multiply(fr, _tex(), scale=1 / 255)
def _raw(i): cv2.setNumThreads(1); return frame(i / FPS).tobytes()

# ---------- audio ----------
R = np.random.default_rng(7)
def _t(d): return np.arange(int(d * SR)) / SR
def _lp(x, s): return cv2.GaussianBlur(x.astype(np.float32).reshape(1, -1), (0, 0), s).ravel()
def nz(d): return R.standard_normal(int(d * SR)).astype(np.float32)
def fx(k):
    if k == "whoosh": t = _t(.32); return (_lp(nz(.32), 2.5)[:len(t)] * np.sin(np.pi * t / .32) ** 2) * .9
    if k == "pop": t = _t(.12); return np.sin(2 * np.pi * (380 + 900 * t / .12) * t) * np.exp(-t * 34) * .7
    if k == "boom": t = _t(1.3); return np.sin(2 * np.pi * (44 * t + 5 * (1 - np.exp(-t * 14)))) * np.exp(-t * 3.4) + _lp(nz(1.3), 9)[:len(t)] * 3 * np.exp(-t * 7)
    if k == "sello": t = _t(.4); return np.sin(2 * np.pi * 85 * t) * np.exp(-t * 18) * 1.1 + _lp(nz(.4), 1.2)[:len(t)] * np.exp(-t * 60)
    if k == "ding": t = _t(1.0); return (np.sin(2 * np.pi * 1318 * t) + .6 * np.sin(2 * np.pi * 1976 * t) + .3 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 5) * .32
    if k == "boing": t = _t(.6); return np.sin(2 * np.pi * (150 * t + 9 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 4))) * np.exp(-t * 5) * .8
    if k == "toc": t = _t(.5); o = np.zeros(len(t)); [o.__setitem__(slice(int(q * SR), None), o[int(q * SR):] + (np.sin(2 * np.pi * 190 * t) * np.exp(-t * 50))[:len(t) - int(q * SR)]) for q in (0, .15, .3)]; return o
    if k == "clac": t = _t(.3); o = nz(.3)[:len(t)] * np.exp(-t * 90) * .5; q = int(.13 * SR); o[q:] += nz(.3)[:len(t) - q] * np.exp(-t[:len(t) - q] * 110) * .5; return o + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 60) * .3
    if k == "tictac": t = _t(1.0); return sum(np.where(t >= q, np.sin(2 * np.pi * (2100 if i % 2 else 1600) * (t - q)) * np.exp(-np.maximum(t - q, 0) * 130), 0) for i, q in enumerate((0, .25, .5, .75))) * .5
    if k == "flash": t = _t(.35); return nz(.35)[:len(t)] * np.exp(-t * 26) * .45 + np.sin(2 * np.pi * (3200 * t + 2600 * t * t)) * np.exp(-t * 12) * .08
    if k == "nota": t = _t(.8); return np.sin(2 * np.pi * (440 * t - 120 * t * t)) * np.exp(-t * 3) * .4 * (1 + .3 * np.sin(2 * np.pi * 6 * t))
    if k == "riser": t = _t(.7); return _lp(nz(.7), 1.6)[:len(t)] * (t / .7) ** 2 * .9
    if k == "papel": t = _t(.28); return nz(.28)[:len(t)] * np.abs(np.sin(t * 55)) * np.exp(-t * 11) * .3
    if k in ("nada", ""): return np.zeros(10)
    raise KeyError(k)
def tono(f, d, arm=(1, .5, .25, .12), dec=6.0, atk=.006): t = _t(d); return sum(a * np.sin(2 * np.pi * f * (n + 1) * t) for n, a in enumerate(arm)) * np.exp(-t * dec) * np.minimum(1, t / atk)
def musica(giro):
    """Marcha de misterio en do menor: tuba, pizzicato, caja y un clarinete que se cuela. Original, sin derechos de terceros."""
    N = int(D * SR) + SR * 2; m = np.zeros(N, np.float32); B = 60 / 116; hz = lambda n: 440 * 2 ** ((n - 69) / 12)
    def put(x, t, g): i = int(t * SR); j = min(N, i + len(x)); m[i:j] += x[:max(0, j - i)].astype(np.float32) * g if j > i else 0
    prog = [(36, (60, 63, 67)), (36, (60, 63, 67)), (41, (60, 65, 68)), (43, (59, 62, 67)), (36, (60, 63, 67)), (44, (60, 63, 68)), (43, (59, 65, 67)), (36, (60, 63, 67))]
    mel = [[(0, 72), (.5, 71), (1, 72), (2, 75)], [(0, 74), (.5, 72), (1, 67)], [(0, 77), (.5, 75), (1, 74), (2, 72)], [(0, 71), (1, 74), (1.5, 71), (2, 67)], [(0, 72), (.5, 71), (1, 72), (1.5, 74), (2, 75), (3, 79)], [(0, 80), (1, 79), (2, 75)], [(0, 77), (.5, 74), (1, 71), (2, 74)], [(0, 72), (1, 60)]]
    caja = lambda d, g: _lp(nz(d), .8) * np.exp(-_t(d) * 26) * g
    bar = 0; t0 = 0.0
    while t0 < D:
        rt, ch = prog[bar % 8]; fuerte = t0 > giro; ini = bar < 1
        for b in range(4):
            t = t0 + b * B
            if giro - 2 * B < t < giro + .1: continue   # corte de música antes del giro
            if b % 2 == 0: put(tono(hz(rt + (7 if b == 2 and bar % 2 else 0)), .5, (1, .7, .45, .2, .1), 5, .015), t, .34)
            else:
                for n in ch: put(tono(hz(n), .28, (1, .4, .2), 15), t, .10)
            put(caja(.14, 1), t, .10 if b % 2 else .05)
            if b == 3: [put(caja(.09, 1), t + B * q, .06 + .02 * q) for q in (.25, .5, .75)]
            if fuerte: put(np.sin(2 * np.pi * 52 * _t(.3) * (1 + np.exp(-_t(.3) * 30))) * np.exp(-_t(.3) * 12), t, .3); put(tono(hz(rt + 12), .2, (1, .6, .4, .3), 14), t + B / 2, .12)
        if not ini and (bar // 8) % 2 == 0 or fuerte:
            for q, n in mel[bar % 8]:
                if not giro - 2 * B < t0 + q * B < giro + .1: put(tono(hz(n), .42, (1, .05, .4, .04, .2), 5.5, .02), t0 + q * B, .085)
        t0 += 4 * B; bar += 1
    return m[:int(D * SR)]
def mezcla(out):
    N = int(D * SR); v = np.zeros(N, np.float32); v[:min(N, len(AUD))] = AUD[:N]; giro = next(c["start"] for c in cues if c["scene"] == mod.GIRO)
    env = _lp(cv2.resize(np.abs(v[::100]).reshape(1, -1), (N // 100, 1)).ravel(), 25); env = cv2.resize((env / env.max()).reshape(1, -1), (N, 1)).ravel(); duck = 1 - .5 * np.clip(env * 3, 0, 1)
    f = np.zeros(N + SR * 3, np.float32)
    for t, _, ks, _ in SEG:
        for k in ks.split():
            q = 0.0
            if "@" in k: k, q = k.split("@"); q = float(q)
            x = fx(k); i = int((t + q) * SR); f[i:i + len(x)] += x[:max(0, len(f) - i)].astype(np.float32)
    m = v * .95 + musica(giro) * duck * .62 + f[:N] * .3; m[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR)); sf.write(out, np.tanh(m * .95), SR)

if __name__ == "__main__":
    a = sys.argv[2:]
    if a and a[0] == "cortes": [print(round(s[0], 2), s[3], s[1].__name__) for s in SEG]
    elif a and a[0] == "stills":
        ts = [float(x) for x in a[1:]] or [s[0] + min(.75, (f - s[0]) * .7) for s, f in zip(SEG, FIN)]
        with Pool(4) as p: ims = p.map(frame, ts)
        ims = [cv2.resize(x, (324, 576), interpolation=cv2.INTER_AREA) for x in ims]; [cv2.putText(x, f"{t:.1f}", (6, 26), 0, .8, (0, 0, 255), 2) for x, t in zip(ims, ts)]
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        for k in range(0, len(ims), 18): cv2.imwrite(f"/tmp/{mod.NAME}_sheet{k // 18}.jpg", np.vstack([np.hstack(ims[i:i + 6]) for i in range(k, min(k + 18, len(ims)), 6)]), [1, 85])
        print("hojas", math.ceil(len(ims) / 18), "duración", D, "planos", len(SEG))
    else:
        wav = f"/tmp/{mod.NAME}_mix.wav"; mezcla(wav); out = f"{HERE}/../videos/GOLPE_{mod.NAME}.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "8M", "-bufsize", "8M",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        with Pool(4) as po:
            for b in po.imap(_raw, range(int(D * FPS)), chunksize=6): p.stdin.write(b)
        p.stdin.close(); p.wait(); print("listo", out, round(D, 1), "s", len(SEG), "planos")
