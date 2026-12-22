"""Voz natural (VoxCPM2, gratuita, Apache 2.0) con el timbre de cada canal, el que eligió el dueño: voces_ref/<canal>.flac.
Lo llama voz.py; si algo falla, voz.py graba con la voz de respaldo (kokoro o supertonic) y el vídeo sale igual.
Se ejecuta con su propio Python, el que instala setup_voz.sh: $MODELS/voxcpm/v/bin/python voz_humana.py entrada.json salida.json
entrada: {canal, frases: [texto…]} · salida: {sr, trozos: [{wav, frases: [[inicio, fin]…]}…]}
Habla en trozos de varias frases (así la entonación enlaza), escucha cada trozo con Whisper, repite los que salen mal dichos y saca
de ahí los tiempos de cada frase. Guarda los trozos en ~/.cache/voz_humana: al retocar un guion solo se regraba lo cambiado."""
import os, sys, json, time, difflib, hashlib, unicodedata, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.environ.get("MODELS", os.path.expanduser("~/models")) + "/voxcpm"
CACHE = os.path.expanduser("~/.cache/voz_humana"); LARGO = 230; INTENTOS = 4
ESTILO = {"simulacro": "Natural and expressive, talking to a friend, suspenseful documentary storyteller, varied intonation",
          "cuerpo": "Natural and expressive, warm and curious, talking to a friend, varied intonation",
          "billete": "Natural and expressive, deep storyteller, intimate, dramatic pauses, varied intonation"}
limpia = lambda w: "".join(c for c in unicodedata.normalize("NFD", w.lower()) if c.isalnum() and not unicodedata.combining(c))
_tts = _asr = None

def tts():
    global _tts
    if _tts is None:
        import torch
        import torch
        torch.set_num_threads(os.cpu_count())
        torch.jit.script = lambda f=None, *a, **k: f          # voxcpm lo usa y las versiones nuevas de torch ya no lo traen
        from voxcpm import VoxCPM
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

def trozo(canal, frases):
    import soundfile as sf
    os.makedirs(CACHE, exist_ok=True); texto = " ".join(frases); ref = hashlib.sha1(open(f"{HERE}/voces_ref/{canal}.flac", "rb").read()).hexdigest()
    base = f"{CACHE}/{hashlib.sha1(repr((canal, ref, ESTILO[canal], frases)).encode()).hexdigest()}"
    if os.path.exists(base + ".json"): return json.load(open(base + ".json"))
    mejor = None; pal = len(texto.split())
    for s in range(INTENTOS):
        t = time.time(); a, sr = habla(canal, texto, 11 + s); v = np.flatnonzero(np.abs(a) > .02)
        a = a[max(0, v[0] - int(.03 * sr)):v[-1] + int(.08 * sr)]; mal, ts = reparte(frases, escucha(a, sr), a, sr)
        if len(a) / sr > pal * .75 + 2: mal += 5                          # demasiado largo: se ha inventado algo o se ha quedado parado
        print(f"  {len(a) / sr:.1f} s en {time.time() - t:.0f} s · palabras dudosas: {mal} · {texto[:50]}", flush=True)
        if mejor is None or mal < mejor[0]: mejor = (mal, a, ts, sr)
        if mal == 0: break
    mal, a, ts, sr = mejor
    if mal > max(1, pal * .06):
        if len(frases) == 1: raise RuntimeError(f"no sale bien dicha: {texto}")
        return None                                                       # se parte en trozos más cortos
    if mal: print("  ⚠ escúchala:", texto)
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
