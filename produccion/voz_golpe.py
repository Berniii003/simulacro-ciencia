"""Voz de GOLPE MAESTRO (narrador enérgico, distinta de la de los otros canales): Supertonic 3, voz masculina M1.
uso: python3 voz_golpe.py CLAVE  → <name>_voz.wav (44,1 kHz) + <name>_voz.json (mismo formato que voz.py)"""
import os, sys, json, hashlib, subprocess, numpy as np, soundfile as sf, sherpa_onnx as so
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import guiones, estudio
SR = 44100
SID, SPEED, STEPS = 5, 1.12, 14   # 5 = M1; 0-4 son voces femeninas, 6-9 las otras masculinas

def tts():
    d = os.environ.get("MODELS", os.path.expanduser("~/models")) + "/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/"
    f = ["duration_predictor.int8.onnx", "text_encoder.int8.onnx", "vector_estimator.int8.onnx", "vocoder.int8.onnx", "tts.json", "unicode_indexer.bin", "voice.bin"]
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(
        supertonic=so.OfflineTtsSupertonicModelConfig(*[d + x for x in f]), num_threads=4)))

def say(T, txt, speed):
    g = so.GenerationConfig(); g.sid = SID; g.speed = speed; g.num_steps = STEPS; g.extra = {"lang": "es"}
    r = T.generate(txt, g); a = np.array(r.samples, np.float32); sr = r.sample_rate
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af",
        "highpass=f=70,equalizer=f=160:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2",
        "-ar", str(SR), "-f", "f32le", "-"], input=a.tobytes(), capture_output=True, check=True)
    a = np.frombuffer(p.stdout, np.float32); i = np.where(np.abs(a) > 0.012)[0]
    a = a[max(0, i[0] - int(.02 * SR)):i[-1] + int(.06 * SR)]
    return a / (np.abs(a).max() + 1e-9) * 0.9

def say_c(T, txt, speed):
    """Guarda cada frase en caché: al retocar un guion largo solo se vuelven a grabar las frases cambiadas."""
    d = os.path.expanduser("~/.cache/voz_golpe"); os.makedirs(d, exist_ok=True)
    f = f"{d}/{hashlib.sha1(repr((SID, STEPS, speed, txt)).encode()).hexdigest()}.npy"
    if not os.path.exists(f): np.save(f, say(T, txt, speed))
    return np.load(f)

def run(key):
    g = getattr(guiones, key); T = tts(); t = 0.12; parts = [np.zeros(int(t * SR), np.float32)]; cues = []
    for sc, txt, *r in g["lines"]:          # r[0] (opcional) = pausa en segundos después de la frase
        a = say_c(T, txt, g.get("speed", SPEED)); d = len(a) / SR; gap = r[0] if r else 0.20
        cues.append(dict(scene=sc, text=txt, start=round(t, 3), end=round(t + d, 3)))
        parts += [a, np.zeros(int(gap * SR), np.float32)]; t += d + gap
    au = estudio.master(np.concatenate(parts), SR, "golpe", [(c["start"], c["end"]) for c in cues], pico=0.9); out = f"{HERE}/{g['name']}_voz"; sf.write(out + ".wav", au, SR)
    json.dump(dict(duration=len(au) / SR, cues=cues), open(out + ".json", "w"), ensure_ascii=False, indent=1)
    print(key, round(len(au) / SR, 1)); [print(c["start"], c["end"], c["scene"], c["text"]) for c in cues]

if __name__ == "__main__":
    for k in sys.argv[1:]: run(k)
