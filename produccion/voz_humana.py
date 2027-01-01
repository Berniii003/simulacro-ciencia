"""Voz natural (VoxCPM2, gratuita, Apache 2.0) con el timbre de cada canal, el que eligió el dueño: voces_ref/<canal>.flac.
Lo llama voz.py; si algo falla, voz.py graba con la voz de respaldo (kokoro o supertonic) y el vídeo sale igual.
Se ejecuta con su propio Python, el que instala setup_voz.sh: $MODELS/voxcpm/v/bin/python voz_humana.py entrada.json salida.json
entrada: {canal, frases: [texto…]} · salida: {sr, trozos: [{wav, frases: [[inicio, fin]…]}…]}
Habla en trozos de varias frases (así la entonación enlaza), escucha cada trozo con Whisper, repite los que salen mal dichos y saca
de ahí los tiempos de cada frase. Guarda los trozos en ~/.cache/voz_humana: al retocar un guion solo se regraba lo cambiado."""
import os, sys, json, time, difflib, hashlib, subprocess, unicodedata, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.environ.get("MODELS", os.path.expanduser("~/models")) + "/voxcpm"
CACHE = os.path.expanduser("~/.cache/voz_humana"); LARGO = 230; INTENTOS = 4; TONO = 2.5      # TONO: semitonos que puede apartarse un trozo del tono de la voz de referencia
ESTILO = {"simulacro": "Natural and expressive, talking to a friend, suspenseful documentary storyteller, varied intonation",
          "cuerpo": "Natural and expressive, warm and curious, talking to a friend, varied intonation",
          "billete": "Natural and expressive, deep storyteller, intimate, dramatic pauses, varied intonation"}
limpia = lambda w: "".join(c for c in unicodedata.normalize("NFD", w.lower()) if c.isalnum() and not unicodedata.combining(c))
_tts = _asr = None

def tts():
    global _tts
    if _tts is None:
        import torch
        torch.set_num_threads(os.cpu_count())
        torch.jit.script = lambda f=None, *a, **k: f          # voxcpm lo usa y las versiones nuevas de torch ya no lo traen
        from voxcpm import VoxCPM
        if "avx512_bf16" not in open("/proc/cpuinfo").read():  # sin bfloat16 en la CPU torch lo emula y va lentísimo: en float32 es el mismo modelo
            import voxcpm.model.voxcpm2 as v2; v2.pick_runtime_dtype = lambda d, c: "float32"
        _tts = VoxCPM.from_pretrained(MOD + "/m", load_denoiser=False, optimize=False, device="cpu", local_files_only=True)
    return _tts

def habla(canal, texto, semilla):
    import torch
    torch.manual_seed(semilla); m = tts()
    a = np.asarray(m.generate(text=f"({ESTILO[canal]}){texto}", reference_wav_path=f"{HERE}/voces_ref/{canal}.flac"), np.float32)
    return a / (np.abs(a).max() + 1e-9) * .8, m.tts_model.sample_rate

def escucha(a, sr):
    """Palabras oídas: [(palabra, inicio, fin)]."""
    global _asr
    if _asr is None:
        from faster_whisper import WhisperModel
        _asr = WhisperModel(MOD + "/w", device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
    x = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), np.convolve(a, np.ones(3) / 3, "same")).astype(np.float32)
    s, _ = _asr.transcribe(x, language="es", beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    return [(limpia(w.word), w.start, w.end) for q in s for w in q.words if limpia(w.word)]

def reparte(frases, oido, a, sr):
    """Compara guion y audio. Devuelve (palabras mal dichas, tiempos de cada frase)."""
    A = [(limpia(w), i) for i, f in enumerate(frases) for w in f.replace("…", " ").split() if limpia(w)]
    B = [w for w, *_ in oido]; mal = 0; t0 = [None] * len(A); t1 = [None] * len(A)
    for op, i, j, k, l in difflib.SequenceMatcher(None, [w for w, _ in A], B, autojunk=False).get_opcodes():
        if op == "equal":
            for q in range(j - i): t0[i + q], t1[i + q] = oido[k + q][1:]
            continue
        x, y = "".join(w for w, _ in A[i:j]), "".join(B[k:l])
        if j > i and l > k:
            t0[i], t1[j - 1] = oido[k][1], oido[l - 1][2]
            if any(c.isdigit() for c in y) or difflib.SequenceMatcher(None, x, y).ratio() >= .6: continue    # cifras o casi igual
        if max(len(x), len(y)) > 2: mal += max(j - i, l - k)
    n = int(.02 * sr); e = np.sqrt(np.convolve(a ** 2, np.ones(n) / n, "same")); voz = e > .02
    cortes = []
    for f in range(1, len(frases)):
        p = next(q for q, w in enumerate(A) if w[1] == f)
        ant = next((t1[q] for q in range(p - 1, -1, -1) if t1[q] is not None), 0.0); sig = next((t0[q] for q in range(p, len(A)) if t0[q] is not None), len(a) / sr)
        i, j = max(0, int((ant - .25) * sr)), min(len(a), int((sig + .25) * sr))
        z = np.flatnonzero(np.diff(np.concatenate([[0], (~voz[i:j]).astype(int), [0]])))      # huecos de silencio
        if len(z): h = max(zip(z[::2], z[1::2]), key=lambda h: h[1] - h[0]); cortes.append((i + h[0], i + h[1]))
        else: q = i + int(np.argmin(e[i:j])); cortes.append((q, q))
    v = np.flatnonzero(voz); ini = [v[0]] + [c[1] for c in cortes]; fin = [c[0] for c in cortes] + [v[-1]]
    if any(y - x < .15 * sr for x, y in zip(ini, fin)): mal += 5          # frases sin tiempo propio: el reparto no vale
    return mal, [(x / sr, y / sr) for x, y in zip(ini, fin)]

def tono(a, sr):
    """Tono medio de la voz en Hz (mediana por autocorrelación en las partes sonoras)."""
    p = sr // 12000; x = np.convolve(a, np.ones(p) / p, "same")[::p]; sr = sr / p; n = int(.08 * sr); o = []; u = .1 * np.abs(x).max()
    for i in range(0, len(x) - n, int(.02 * sr)):
        y = x[i:i + n]
        if np.sqrt((y ** 2).mean()) < u: continue
        y = y - y.mean(); c = np.correlate(y, y, "full")[n - 1:]; c = c / c[0]; lo, hi = int(sr / 350), int(sr / 65); k = lo + int(np.argmax(c[lo:hi]))
        if c[k] > .55: o.append(sr / k)
    return float(np.median(o)) if o else 0.0

def sube(a, sr, st):
    """Cambia el tono st semitonos sin tocar la duración ni el timbre."""
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"rubberband=pitch={2 ** (st / 12):.5f}:formant=preserved:pitchq=quality",
                        "-f", "f32le", "-"], input=a.astype(np.float32).tobytes(), capture_output=True)
    if p.returncode: return a                                             # ffmpeg sin rubberband: se queda como está
    b = np.frombuffer(p.stdout, np.float32)[:len(a)]; return np.pad(b, (0, len(a) - len(b)))

def trozo(canal, frases):
    import soundfile as sf
    os.makedirs(CACHE, exist_ok=True); texto = " ".join(frases); ref = hashlib.sha1(open(f"{HERE}/voces_ref/{canal}.flac", "rb").read()).hexdigest()
    base = f"{CACHE}/{hashlib.sha1(repr((2, canal, ref, ESTILO[canal], frases)).encode()).hexdigest()}"
    if os.path.exists(base + ".json"): return json.load(open(base + ".json"))
    mejor = None; pal = len(texto.split()); quiero = tono(*sf.read(f"{HERE}/voces_ref/{canal}.flac", dtype="float32"))
    for s in range(INTENTOS):
        t = time.time(); toma = f"{base}_{s}.wav"
        if os.path.exists(toma): a, sr = sf.read(toma, dtype="float32")
        else:
            a, sr = habla(canal, texto, 11 + s); v = np.flatnonzero(np.abs(a) > .02); a = a[max(0, v[0] - int(.03 * sr)):v[-1] + int(.08 * sr)]; sf.write(toma, a, sr)
        mal, ts = reparte(frases, escucha(a, sr), a, sr); st = 12 * np.log2(max(tono(a, sr), 1) / quiero)      # semitonos por encima de la referencia
        if len(a) / sr > pal * .75 + 2: mal += 5                          # demasiado largo: se ha inventado algo o se ha quedado parado
        print(f"  {len(a) / sr:.1f} s en {time.time() - t:.0f} s · palabras dudosas: {mal} · tono {st:+.1f} · {texto[:50]}", flush=True)
        nota = mal * 3 + max(0, abs(st) - TONO)                           # primero que se diga bien; después, que el tono no salte de un trozo a otro
        if mejor is None or nota < mejor[0]: mejor = (nota, mal, a, ts, sr, st)
        if nota == 0: break
    nota, mal, a, ts, sr, st = mejor
    if mal > max(1, pal * .06):
        if len(frases) == 1: raise RuntimeError(f"no sale bien dicha: {texto}")
        return None                                                       # se parte en trozos más cortos
    if mal: print("  ⚠ escúchala:", texto)
    if abs(st) > 1: a = sube(a, sr, -float(np.sign(st)) * min(abs(st) - 1, 2))        # retoque fino: lo que pase de 1 semitono
    sf.write(base + ".wav", a, sr); r = dict(wav=base + ".wav", sr=sr, frases=ts); json.dump(r, open(base + ".json", "w")); return r

def graba(canal, frases):
    r = trozo(canal, frases)
    if r: return [r]
    m = len(frases) // 2; return graba(canal, frases[:m]) + graba(canal, frases[m:])

if __name__ == "__main__":
    e = json.load(open(sys.argv[1])); g = [[]]
    for f in e["frases"]:
        if g[-1] and len(" ".join(g[-1] + [f])) > LARGO: g.append([])
        g[-1].append(f)
    out = [r for q in g for r in graba(e["canal"], q)]
    json.dump(dict(sr=out[0]["sr"], trozos=out), open(sys.argv[2], "w"))
