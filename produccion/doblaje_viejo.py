"""Doblaje latino (y, si se da el texto, inglés) de un vídeo del que ya no hay escenas ni mezcla por separado: quita la voz del audio original y pone la nueva.
uso: python3 doblaje_viejo.py AUDIO_O_VIDEO GUION.json CANAL SALIDA_BASE [desfase]
GUION.json: [[inicio, fin, texto latino, texto inglés (opcional)], …] (tiempos del .srt; en los Shorts sacados de un largo, los del largo menos el inicio del corte). Si no se da el desfase, lo busca comparando con la voz original.
Necesita $SEP/UVR-MDX-NET-Inst_HQ_3.onnx (publicado en GitHub por sherpa-onnx, source-separation-models)."""
import os, sys, json, subprocess, numpy as np, soundfile as sf, sherpa_onnx as so
SRC, GUION, CANAL, SAL = sys.argv[1:5]; DES = float(sys.argv[5]) if len(sys.argv) > 5 else None
sys.argv = ["doblaje_viejo.py", "lg_"]          # doblaje.py lee sys.argv al importarse
import doblaje as d
SR = 44100
def leer(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
def separar(x):
    m = os.environ.get("SEP", "/home/user/sep") + "/UVR-MDX-NET-Inst_HQ_3.onnx"
    s = so.OfflineSourceSeparation(so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(
        uvr=so.OfflineSourceSeparationUvrModelConfig(model=m), num_threads=2)))
    T, M = 8 * SR, SR                        # trozos de 8 s con 1 s de margen: entero no cabe en memoria
    out = [np.zeros_like(x), np.zeros_like(x)]
    for i in range(0, len(x), T):
        A, B = max(0, i - M), min(len(x), i + T + M)
        for k, q in enumerate(s.process(sample_rate=SR, samples=np.ascontiguousarray(x[A:B].T)).stems):
            y = np.array(q.data).T[:B - A]; w = np.ones(len(y), np.float32)
            if A: w[:2 * M] = np.linspace(0, 1, 2 * M)[:len(w)]
            if B < len(x) and i + T < len(x): w[-2 * M:] = np.linspace(1, 0, 2 * M)[-len(w):]
            out[k][A:A + len(y)] += y * w[:, None]
    return out
def env(x, n=SR // 20): x = np.abs(x).mean(1) if x.ndim > 1 else np.abs(x); return x[:len(x) // n * n].reshape(-1, n).mean(1)

x = leer(SRC)
if os.path.exists(SAL + "_fondo.wav"): b = sf.read(SAL + "_fondo.wav", dtype="float32")[0]; a = x - b          # ya separado antes: al retocar el texto no se repite
else: a, b = separar(x)
g = json.load(open(GUION))
def casa(e, des):
    m = np.zeros(len(e)); [m.__setitem__(slice(max(0, int((i + des) * 20)), max(0, int((f + des) * 20))), 1) for i, f, *_ in g]; return np.corrcoef(m, e)[0, 1]
ea, eb = env(a), env(b); r = np.arange(-15, 15, .05) if DES is None else [DES]
(ca, da), (cb, db) = (max((casa(e, q), q) for q in r) for e in (ea, eb)); voz, fondo, des, c = (a, b, da, ca) if ca > cb else (b, a, db, cb)
print("desfase", round(des, 2), "parecido", round(c, 2)); assert c > .18, "los tiempos del guion no casan con este audio"
v = voz.mean(1); act = np.abs(v) > .02; D = len(x) / SR
cues = [dict(start=max(0, i + des), end=f + des) for i, f, *_ in g]
for L, txt in [("la", [q[2] for q in g])] + ([("en", [q[3] for q in g])] if len(g[0]) > 3 else []):
    out, tt = d.pista(CANAL, L, txt, cues, D, SR, np.sqrt((v[act] ** 2).mean()))
    m = fondo[:len(out)] + out[:len(fondo), None]; m /= max(1, np.abs(m).max()); sf.write(SAL + "_tmp.wav", m, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SAL + "_tmp.wav", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", f"{SAL}_{L}.m4a"], check=True)
    d.srt(f"{SAL}_{L}.srt", tt, txt)
sf.write(SAL + "_fondo.wav", fondo, SR); print("listo", round(D, 1), "s")
