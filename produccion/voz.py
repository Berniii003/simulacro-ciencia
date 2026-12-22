"""Voz de un guion con la voz de su canal (VOICE en canales.py): wav + json de cues (escena, texto, inicio, fin).
El canal sale de guion["canal"] o, en los Shorts, de la inicial de name: Y simulacro, C cuerpo, B billete.
GOLPE MAESTRO no usa este archivo: voz_golpe.py."""
import sys, json, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from voice import k, trim, SR
import guiones
from canales import CANALES

INICIAL = {"Y": "simulacro", "C": "cuerpo", "B": "billete"}
GANANCIA = 0.6

def canal(g):
    c = g.get("canal") or INICIAL.get(g["name"][0])
    if c not in CANALES: sys.exit(f'{g["name"]}: añade canal="simulacro"|"cuerpo"|"billete" al guion')
    return c

def locutor(c):
    """Devuelve la función (texto, velocidad) → audio de la voz del canal."""
    v = CANALES[c]["VOICE"]
    if v.startswith("supertonic:"):
        import voz_golpe as vg
        vg.SID = int(v.split(":")[1]); T = vg.tts()
        def decir(txt, vel):   # misma frecuencia y volumen que las voces kokoro
            r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(vg.SR), "-ac", "1", "-i", "-", "-ar", str(SR),
                                "-f", "f32le", "-"], input=vg.say(T, txt, vel * 1.1).tobytes(), capture_output=True, check=True)
            return np.frombuffer(r.stdout, np.float32) * GANANCIA
        return decir
    return lambda txt, vel: trim(k().create(txt, voice=v, speed=vel, lang="es")[0]).astype(np.float32)

def run(key):
    g = getattr(guiones, key)
    decir = locutor(canal(g))
    lead, gap = 0.15, 0.28
    parts = [np.zeros(int(lead * SR), np.float32)]; t = lead; cues = []
    for i, (sc, txt) in enumerate(g["lines"]):
        a = decir(txt, g.get("speed", 0.9)); d = len(a) / SR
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
