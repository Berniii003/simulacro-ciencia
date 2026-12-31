"""Cambia solo el final (escenas «sigue» y «bucle») de un Short ya montado. Lo anterior sale tal cual del vídeo aprobado.
uso: python3 final_nuevo.py g_<tema>_v2 prepara | montar | doblajes
Antes: voz_golpe.py CLAVE_V2. prepara = pone las frases en los tiempos del original; montar = vídeo; doblajes = tras doblaje.py g_<tema>_v2."""
import sys, os, re, json, subprocess, importlib, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); MOD, QUE = sys.argv[1:3]; NAME = importlib.import_module(MOD).NAME; VIEJO = NAME.removesuffix("_v2")
SR = 44100; V = f"{HERE}/../videos/GOLPE_"; cues0 = json.load(open(f"{HERE}/{VIEJO}_voz.json"))["cues"]; N0 = len(cues0) - 2; ini = cues0[N0]["start"]
assert cues0[N0]["scene"] == "sigue"
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def lee(p, sr): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def une(viejo, nuevo, sr, sal):
    """Audio del original hasta 0,1 s antes de «sigue»; después, el nuevo al mismo volumen."""
    c = int((ini - .1) * sr); f = int(.02 * sr); a, b = lee(viejo, sr), lee(nuevo, sr); r = lambda x: np.sqrt(np.mean(x[c - 8 * sr:c] ** 2)); g = r(a) / r(b)
    k = np.linspace(0, 1, f); o = np.concatenate([a[:c], a[c:c + f] * (1 - k) + b[c:c + f] * k * g, b[c + f:] * g]); print(NAME, "ganancia", round(float(g), 3), "pico", round(float(np.abs(o).max()), 3)); sf.write(sal, np.clip(o, -.95, .95), sr)
if QUE == "prepara":
    p = f"{HERE}/{NAME}_voz"; j = json.load(open(p + ".json")); x, _ = sf.read(p + ".wav", dtype="float32"); cs = j["cues"]; o = []; d = ini - cs[N0]["start"]; dur = j["duration"] + d; y = np.zeros(int(dur * SR), np.float32)
    for i, c in enumerate(cs):
        t = cues0[i]["start"] if i < N0 else c["start"] + d; e = cues0[i]["end"] if i < N0 else c["end"] + d
        s = x[int(c["start"] * SR):int(c["end"] * SR)]; s = s[:int((cues0[i + 1]["start"] - t) * SR)] if i < N0 else s; q = int(t * SR); y[q:q + len(s)] = s[:len(y) - q]; o.append({**c, "start": round(t, 3), "end": round(e, 3)})
    sf.write(p + ".wav", y, SR); json.dump(dict(duration=len(y) / SR, cues=o), open(p + ".json", "w"), ensure_ascii=False, indent=1); print(NAME, round(dur, 2), "s")
elif QUE == "montar":
    sys.argv = ["short_golpe.py", MOD]; sg = importlib.import_module("short_golpe"); T = f"/tmp/{NAME}"; n0 = int(np.ceil((ini - .06) * sg.FPS)); sg.mezcla(T + "_mix.wav")
    ff("-i", T + "_mix.wav", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", str(SR), T + "_ln.wav"); une(f"{V}{VIEJO}.mp4", T + "_ln.wav", SR, T + "_audio.wav")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{sg.W}x{sg.H}", "-r", str(sg.FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "8M", "-bufsize", "8M", "-pix_fmt", "yuv420p", T + "_cola.mp4"], stdin=subprocess.PIPE)
    from multiprocessing import Pool
    with Pool(4) as po:
        for b in po.imap(sg._raw, range(n0, int(sg.D * sg.FPS)), chunksize=6): p.stdin.write(b)
    p.stdin.close(); assert p.wait() == 0
    ff("-i", f"{V}{VIEJO}.mp4", "-an", "-c", "copy", "-frames:v", str(n0), T + "_cabeza.mp4"); open(T + ".txt", "w").write(f"file '{T}_cabeza.mp4'\nfile '{T}_cola.mp4'\n")      # el corte cae en un fotograma clave: se copia sin recomprimir
    ff("-f", "concat", "-safe", "0", "-i", T + ".txt", "-i", T + "_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{V}{NAME}.mp4"); print("listo", NAME, n0)
elif QUE == "doblajes":
    B = f"{HERE}/doblajes/"
    for L in ("en", "la"):
        une(f"{B}{VIEJO}_{L}.m4a", f"{B}{NAME}_{L}.m4a", 48000, f"/tmp/{NAME}_{L}.wav"); ff("-i", f"/tmp/{NAME}_{L}.wav", "-c:a", "aac", "-b:a", "128k", f"{B}{NAME}_{L}.m4a")
        a, b = (re.split(r"\n\n+", open(f"{B}{n}_{L}.srt").read().strip()) for n in (VIEJO, NAME)); assert len(a) == len(b); open(f"{B}{NAME}_{L}.srt", "w").write("\n\n".join(a[:N0] + b[N0:]) + "\n\n")
