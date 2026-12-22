"""Voz de un guion con la voz de su canal (VOICE en canales.py): wav + json de cues (escena, texto, inicio, fin).
El canal sale de guion["canal"] o, en los Shorts, de la inicial de name: Y simulacro, C cuerpo, B billete.
GOLPE MAESTRO no usa este archivo: voz_golpe.py. Sale a 44,1 kHz y con el sonido de estudio.py."""
import sys, json, numpy as np, soundfile as sf
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from voice import k, trim, SR as SR_K
import guiones, estudio
from canales import CANALES

INICIAL = {"Y": "simulacro", "C": "cuerpo", "B": "billete"}
SR = estudio.SR; GANANCIA = 0.6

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
        return lambda txt, vel: estudio.remuestrea(vg.say(T, txt, vel * 1.1), vg.SR) * GANANCIA   # mismo volumen que las voces kokoro
    return lambda txt, vel: estudio.remuestrea(trim(k().create(txt, voice=v, speed=vel, lang="es")[0]), SR_K)

def run(key):
    g = getattr(guiones, key)
    c = canal(g); decir = locutor(c)
    lead, gap = 0.15, 0.28
    parts = [np.zeros(int(lead * SR), np.float32)]; t = lead; cues = []
    for i, (sc, txt) in enumerate(g["lines"]):
        a = decir(txt, g.get("speed", 0.9)); d = len(a) / SR
        cues.append(dict(scene=sc, text=txt, start=round(t, 3), end=round(t + d, 3)))
        g_ = 0.12 if txt.endswith("…") else 0.38 if txt.endswith("?") else gap      # tras una pregunta, un respiro
        parts += [a, np.zeros(int(g_ * SR), np.float32)]; t += d + g_
    parts.append(np.zeros(int(0.6 * SR), np.float32)); t += 0.6
    audio = estudio.master(np.concatenate(parts), SR, c, [(q["start"], q["end"]) for q in cues])
    out = __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + f"/{g['name']}_voz"
    sf.write(out + ".wav", audio, SR)
    json.dump(dict(duration=len(audio) / SR, cues=cues), open(out + ".json", "w"), ensure_ascii=False, indent=1)
    print(key, round(len(audio) / SR, 1))

if __name__ == "__main__":
    for key in sys.argv[1:]: run(key)
