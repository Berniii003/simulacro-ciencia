"""Voz kokoro de un guion ¿Y si…?: wav + json de cues (escena, texto, inicio, fin)."""
import sys, json, numpy as np, soundfile as sf
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from voice import k, trim, SR
import guiones

def run(key):
    g = getattr(guiones, key)
    lead, gap = 0.15, 0.28
    parts = [np.zeros(int(lead * SR), np.float32)]; t = lead; cues = []
    for i, (sc, txt) in enumerate(g["lines"]):
        a, _ = k().create(txt, voice="em_santa", speed=0.9, lang="es")
        a = trim(a).astype(np.float32); d = len(a) / SR
        cues.append(dict(scene=sc, text=txt, start=round(t, 3), end=round(t + d, 3)))
        g_ = 0.12 if txt.endswith("…") else gap
        parts += [a, np.zeros(int(g_ * SR), np.float32)]; t += d + g_
    parts.append(np.zeros(int(0.6 * SR), np.float32)); t += 0.6
    audio = np.concatenate(parts)
    out = __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + f"/{g['name']}_voz"
    sf.write(out + ".wav", audio, SR)
    json.dump(dict(duration=len(audio) / SR, cues=cues), open(out + ".json", "w"), ensure_ascii=False, indent=1)
    print(key, round(len(audio) / SR, 1))

if __name__ == "__main__":
    for key in sys.argv[1:]: run(key)
