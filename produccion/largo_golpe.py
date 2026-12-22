"""Motor de los LARGOS de GOLPE MAESTRO (1920×1080, caricatura).  uso: FORMAT=16:9 python3 largo_golpe.py gl_<tema> [cortes | stills t1 t2 … | audio | video]
Mismo formato de módulo que los Shorts (NAME, PLANOS con palabras del guion como ancla) y además:
CAPITULOS {escena: "Título"} (la escena donde empieza cada capítulo) y MUSICA {escena: ambiente} (desde esa escena suena: misterio, tension, fuga, triste, silencio).
Sin subtítulos quemados: salen en <NAME>_es.srt. Salida: videos/GOLPE_<NAME>.mp4, <NAME>_capitulos.txt y <NAME>_es.srt"""
import os, sys, json, math, subprocess, numpy as np, cv2, soundfile as sf
assert os.environ.get("FORMAT") == "16:9", "lanza con FORMAT=16:9"
from multiprocessing import Pool
import golpe as G, short_golpe as S
from golpe import W, H, FPS, cairo
mod, cues, HERE, SR = S.mod, S.cues, S.HERE, S.SR
END = 9.0; D = S.D + END                      # pantalla final: 9 s para las tarjetas de YouTube
SEG = S.SEG; FIN = S.FIN[:-1] + [D]; CAP = mod.CAPITULOS
INI = {}
for c in cues: INI.setdefault(c["scene"], c["start"])
CAPT = [(0.0 if k == cues[0]["scene"] else INI[k] - .06, v) for k, v in CAP.items()]

def frame(t):
    i = max(k for k, s in enumerate(SEG) if s[0] <= t + 1e-6); t0, fn, _, _ = SEG[i]; lt = t - t0; d = FIN[i] - t0
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(s)
    z = 1.0 + .012 * min(lt, 8) + (.05 * (1 - G.ease(lt / .16)) if i else 0)
    cr.translate(G.CX, G.CY); cr.scale(z, z); cr.translate(-G.CX, -G.CY); fn(cr, lt, d); cr.identity_matrix()
    for n, (c0, tit) in enumerate(CAPT):
        q = t - c0 - .3
        if n and 0 <= q < 3.4:                 # rótulo de capítulo (el primero es el arranque en frío: sin rótulo)
            x = G.lerp(-900, 0, G.back(q / .35)) if q < 3 else G.lerp(0, -1100, G.ease((q - 3) / .4))
            cr.save(); cr.translate(x, 0); cr.select_font_face("Anton"); cr.set_font_size(62); w = cr.text_extents(tit.upper())[4]
            cr.rectangle(70, 938, 110, 92); G.ink(cr, G.RED, 8); G.text(cr, str(n), 125, 984, 64, "Anton", G.WHITE); cr.rectangle(180, 938, w + 60, 92); G.ink(cr, G.BONE, 8); G.text(cr, tit.upper(), 210, 984, 62, "Anton", G.INK, align=0); cr.restore()
    G.text(cr, "GOLPE MAESTRO", W - 50, 52, 32, "Anton", G.BONE, 5, a=.8, align=1)
    if t > S.D + .4:                           # cierre: fondo oscuro con hueco para las tarjetas
        k = G.ease((t - S.D - .4) / .5); cr.rectangle(0, 0, W, H); G.col(cr, G.INK, .72 * k); cr.fill()
        if S.VIVO: S.vivo.maestro(cr, 960, G.lerp(1800, 1030, k), .95, t=t, mira=(math.sin(t * 1.5), 0), mi=(-210, -330), md=(210, -330))
        else: G.ladron(cr, 960, G.lerp(1700, 1010, k), .95, t=t, look=(math.sin(t * 1.5), 0), hl=(-210, -330), hr=(210, -330))
        G.text(cr, "¿EL SIGUIENTE GOLPE?", 960, 170, 110, "Anton", G.GOLD, 10, a=k)
    if S.VIVO: return S.vivo.acabado(s)
    fr = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(); return cv2.multiply(fr, S._tex(), scale=1 / 255)
def _raw(i): cv2.setNumThreads(1); return frame(i / FPS).tobytes()

# ---------- música: un ambiente por tramo, todo sintetizado aquí ----------
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def tramo(mood, d, seed):
    N = int(d * SR) + SR * 3; m = np.zeros(N, np.float32); R = np.random.default_rng(seed)
    def put(x, t, g):
        i = int(t * SR); j = min(N, i + len(x))
        if j > i: m[i:j] += x[:j - i].astype(np.float32) * g
    caja = lambda q: S._lp(R.standard_normal(int(q * SR)), .8) * np.exp(-S._t(q) * 26)
    bombo = lambda: np.sin(2 * np.pi * 52 * S._t(.3) * (1 + np.exp(-S._t(.3) * 30))) * np.exp(-S._t(.3) * 12)
    pad = lambda n, q: sum(np.sin(2 * np.pi * hz(n) * k * S._t(q)) / k ** 1.6 for k in (1, 2, 3)) * np.sin(np.pi * np.clip(S._t(q) / q, 0, 1)) ** .7
    P = {"misterio": [(36, (60, 63, 67)), (41, (60, 65, 68)), (43, (59, 62, 67)), (36, (60, 63, 67)), (44, (60, 63, 68)), (41, (60, 65, 68)), (43, (59, 65, 67)), (43, (59, 62, 67))],
         "tension": [(38, (62, 65, 69)), (38, (62, 65, 70)), (37, (61, 64, 69)), (38, (62, 65, 69))],
         "fuga": [(33, (57, 60, 64)), (33, (57, 60, 64)), (41, (57, 60, 65)), (40, (56, 59, 64))], "triste": [(36, (55, 60, 63)), (44, (56, 60, 63)), (41, (56, 60, 65)), (43, (55, 59, 62))]}[mood]
    B = 60 / {"misterio": 104, "tension": 88, "fuga": 142, "triste": 66}[mood]; esc = [60, 62, 63, 65, 67, 68, 71, 72, 74, 75]; bar = 0; t0 = 0.0
    while t0 < d:
        rt, ch = P[bar % len(P)]; vuelta = bar // 8
        if mood == "misterio":
            for b in range(4):
                t = t0 + b * B
                if b % 2 == 0: put(S.tono(hz(rt + (7 if b else 0)), .5, (1, .7, .45, .2, .1), 5, .015), t, .3)
                else: [put(S.tono(hz(n), .28, (1, .4, .2), 15), t, .09) for n in ch]; put(caja(.12), t, .06)
            if vuelta % 2:
                k = 4
                for q in (0, .5, 1, 2, 2.5, 3): k = int(np.clip(k + R.integers(-2, 3), 0, 9)); put(S.tono(hz(esc[k] + 12), .4, (1, .05, .4, .04, .2), 5.5, .02), t0 + q * B, .06) if R.random() < .75 else None
        if mood == "tension":
            [put(pad(n - 12, 4.4 * B), t0, .05) for n in ch]
            for b in range(8): put(S.tono(hz(rt + (0, 0, 12, 0, 0, 1, 0, 12)[b]), .24, (1, .6, .4, .25), 12), t0 + b * B / 2, .15)
            [put(S.tono(2100 if b % 2 else 1600, .05, (1,), 120, .001), t0 + b * B, .07) for b in range(4)]
            if bar % 4 == 3: put(S.tono(hz(rt - 12), 2.0, (1, .5, .3), 2, .02), t0 + 2 * B, .25)
        if mood == "fuga":
            for b in range(8): put(S.tono(hz(rt + (0, 12, 0, 12, 7, 12, 0, 12)[b]), .2, (1, .6, .4, .3), 13), t0 + b * B / 2, .17)
            for b in range(4): put(bombo(), t0 + b * B, .28); put(caja(.12), t0 + (b + .5) * B, .07); put(caja(.16), t0 + b * B, .12) if b % 2 else None
            k = 3
            if vuelta % 2 or bar % 8 > 3:
                for q in (0, .5, 1.5, 2, 3): put(S.tono(hz(ch[int(R.integers(0, 3))] + 12), .3, (1, .3, .4, .1, .2), 8, .008), t0 + q * B, .08)
        if mood == "triste":
            [put(pad(n - 12, 4.6 * B), t0, .05) for n in ch]; put(S.tono(hz(rt), 2.4, (1, .4, .2), 1.6, .01), t0, .16)
            [put(S.tono(hz(n + 12), 1.6, (1, .35, .12), 2.6, .004), t0 + q * B, .08) for q, n in ((0, ch[2]), (1, ch[1]), (2.5, ch[0] + 12 if bar % 2 else ch[2]))]
        t0 += 4 * B; bar += 1
    return m
def musica():
    m = np.zeros(int(D * SR) + SR, np.float32); ks = [(0.0 if k == cues[0]["scene"] else INI[k] - .1, v) for k, v in mod.MUSICA.items()]
    for i, (a, mood) in enumerate(ks):
        b = ks[i + 1][0] if i + 1 < len(ks) else D
        if mood == "silencio": continue
        x = tramo(mood, b - a, 11 + i); n = int((b - a + .5) * SR); x = x[:n]; e = np.ones(len(x), np.float32); q = int(.5 * SR); e[-q:] = np.linspace(1, 0, q); e[:SR // 20] = np.linspace(0, 1, SR // 20)
        i0 = int(a * SR); j = min(len(m), i0 + len(x)); m[i0:j] += (x * e)[:j - i0]
    return m[:int(D * SR)]
def mezcla(out):
    N = int(D * SR); v = np.zeros(N, np.float32); v[:min(N, len(S.AUD))] = S.AUD[:N]
    env = S._lp(cv2.resize(np.abs(v[::100]).reshape(1, -1), (N // 100, 1)).ravel(), 25); env = cv2.resize((env / env.max()).reshape(1, -1), (N, 1)).ravel(); duck = 1 - .6 * np.clip(env * 3, 0, 1)
    f = np.zeros(N + SR * 3, np.float32)
    for t, _, ks, _ in SEG:
        for k in ks.split():
            q = 0.0
            if "@" in k: k, q = k.split("@"); q = float(q)
            x = S.fx(k); i = int((t + q) * SR); f[i:i + len(x)] += x[:max(0, len(f) - i)].astype(np.float32)
    mu = musica(); fondo = mu * duck * .48 + f[:N] * .17 * (1 - .25 * np.clip(env * 3, 0, 1)); m = v * .95 + fondo; m[-SR:] *= np.linspace(1, 0, SR); sf.write(out, np.tanh(m * .95), SR)
    # comprobación: la voz tiene que quedar ≥ 8 dB por encima del fondo en cada frase
    db = [20 * math.log10((np.sqrt((v[a:b] ** 2).mean()) + 1e-6) / (np.sqrt((fondo[a:b] ** 2).mean()) + 1e-6)) for a, b in ((int(c["start"] * SR), int(c["end"] * SR)) for c in cues)]
    print("voz sobre fondo: mín", round(min(db), 1), "dB en", cues[int(np.argmin(db))]["scene"], "· frases < 8 dB:", [c["scene"] for c, x in zip(cues, db) if x < 8])

def fmt(t, srt=False): m, s = divmod(t, 60); return f"00:{int(m):02d}:{s:06.3f}".replace(".", ",") if srt else f"{int(m)}:{int(s):02d}"
def extras():
    open(f"{HERE}/{mod.NAME}_capitulos.txt", "w").write("\n".join(f"{fmt(a)} {b}" for a, b in CAPT) + "\n"); n = 0
    with open(f"{HERE}/{mod.NAME}_es.srt", "w") as f:
        for pw in S.PAL:                        # un subtítulo por trozo de frase, ≤ 84 caracteres en dos líneas
            g = []; trozos = []
            for w in pw:
                g.append(w); lar = len(" ".join(x[0] for x in g))
                if (w[0][-1] in ".?!…:" and lar > 25) or (w[0][-1] == "," and lar > 48) or lar > 70: trozos.append(g); g = []
            if g: trozos.append(g)
            for g in trozos:
                s = " ".join(x[0] for x in g); n += 1
                if len(s) > 42: k = min((i for i, c in enumerate(s) if c == " "), key=lambda i: abs(i - len(s) / 2)); s = s[:k] + "\n" + s[k + 1:]
                f.write(f"{n}\n{fmt(g[0][1], True)} --> {fmt(g[-1][2], True)}\n{s}\n\n")
    print(open(f"{HERE}/{mod.NAME}_capitulos.txt").read())

if __name__ == "__main__":
    a = sys.argv[2:]; wav = f"/tmp/{mod.NAME}_mix.wav"
    if a and a[0] == "cortes":
        for s, f in zip(SEG, FIN): print(round(s[0], 1), f"{f - s[0]:.1f}s", s[3], s[1].__name__, "← LARGO" if f - s[0] > 8 else "← CORTO" if f - s[0] < .7 else "")
        print("duración", fmt(D), "· planos", len(SEG))
    elif a and a[0] == "stills":
        ts = [float(x) for x in a[1:]] or [s[0] + min(2.2, (f - s[0]) * .75) for s, f in zip(SEG, FIN)]
        with Pool(4) as p: ims = p.map(frame, ts)
        ims = [cv2.resize(x, (640, 360), interpolation=cv2.INTER_AREA) for x in ims]; [cv2.putText(x, f"{t:.1f}", (6, 24), 0, .7, (0, 0, 255), 2) for x, t in zip(ims, ts)]
        while len(ims) % 3: ims.append(np.zeros_like(ims[0]))
        for k in range(0, len(ims), 12): cv2.imwrite(f"/tmp/{mod.NAME}_sheet{k // 12:02d}.jpg", np.vstack([np.hstack(ims[i:i + 3]) for i in range(k, min(k + 12, len(ims)), 3)]), [1, 85])
        print("hojas", math.ceil(len(ims) / 12), "duración", fmt(D), "planos", len(SEG))
    else:
        if "video" not in a: mezcla(wav)
        extras()
        if "audio" in a: sys.exit()
        out = f"{HERE}/../videos/GOLPE_{mod.NAME}.mp4"; kb = min(6000, int(86 * 8192 / D) - 200)      # GitHub no acepta más de 100 MB
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-maxrate", f"{kb}k", "-bufsize", f"{2 * kb}k",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        with Pool(4) as po:
            for b in po.imap(_raw, range(int(D * FPS)), chunksize=8): p.stdin.write(b)
        p.stdin.close(); p.wait(); print("listo", out, fmt(D), len(SEG), "planos", round(os.path.getsize(out) / 2 ** 20, 1), "MB")
