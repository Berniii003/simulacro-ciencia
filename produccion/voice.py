"""Genera locución con Kokoro a partir de una lista de segmentos.
Cada segmento: ("txt", texto) | ("pause", segundos)
Devuelve wav + json con tiempos de cada frase (para subtítulos y sincronía)."""
import json, sys, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

SR = 24000
_k = None
def k():
    global _k
    if _k is None:
        _k = Kokoro(os.environ.get("MODELS","/home/claude/models")+"/kokoro-v1.0.onnx", os.environ.get("MODELS","/home/claude/models")+"/voices-v1.0.bin")
    return _k

def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0: return a
    s = max(0, idx[0] - int(0.03*SR)); e = min(len(a), idx[-1] + int(0.08*SR))
    return a[s:e]

def build(segments, out, voice="em_alex", speed=0.9, gap=0.18, lead=0.5):
    parts = [np.zeros(int(lead*SR))]; t = lead; cues = []
    for kind, val, *rest in segments:
        if kind == "pause":
            parts.append(np.zeros(int(val*SR))); t += val
        else:
            v = rest[0] if rest else voice
            a, sr = k().create(val, voice=v, speed=speed, lang="es")
            a = trim(a)
            d = len(a)/SR
            cues.append({"start": round(t,3), "end": round(t+d,3), "text": val})
            parts += [a, np.zeros(int(gap*SR))]; t += d + gap
    audio = np.concatenate(parts).astype(np.float32)
    sf.write(out + ".wav", audio, SR)
    json.dump({"duration": len(audio)/SR, "cues": cues}, open(out + ".json", "w"), ensure_ascii=False, indent=1)
    return cues, len(audio)/SR
