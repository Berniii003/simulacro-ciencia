"""Voz de un guion con la voz natural de su canal (voz_humana.py; si falla, la de respaldo, VOICE en canales.py): wav + json de cues (escena, texto, inicio, fin).
El canal sale de guion["canal"] o, en los Shorts, de la inicial de name: Y simulacro, C cuerpo, B billete.
GOLPE MAESTRO no usa este archivo: voz_golpe.py. Sale a 44,1 kHz y con el sonido de estudio.py."""
import os, sys, json, subprocess, tempfile, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from voice import k, trim, SR as SR_K
import guiones, estudio
from canales import CANALES

MOTOR = os.environ.get("MODELS", os.path.expanduser("~/models")) + "/voxcpm/v/bin/python"
INICIAL = {"Y": "simulacro", "C": "cuerpo", "B": "billete"}
SR = estudio.SR; GANANCIA = 0.6

def canal(g):
    c = g.get("canal") or INICIAL.get(g["name"][0])
    if c not in CANALES: sys.exit(f'{g["name"]}: añade canal="simulacro"|"cuerpo"|"billete" al guion')
    return c

def locutor(c):
    """Voz de respaldo del canal: función (texto, velocidad) → audio."""
    v = CANALES[c]["VOICE"]
    if v.startswith("supertonic:"):
        import voz_golpe as vg
        vg.SID = int(v.split(":")[1]); T = vg.tts()
        return lambda txt, vel: estudio.remuestrea(vg.say(T, txt, vel * 1.1), vg.SR) * GANANCIA   # mismo volumen que las voces kokoro
    return lambda txt, vel: estudio.remuestrea(trim(k().create(txt, voice=v, speed=vel, lang="es")[0]), SR_K)

def natural(c, textos):
    """Voz natural del canal (voz_humana.py, en su propio Python). Devuelve [(audio, [(inicio, fin) de cada frase])…]."""
    with tempfile.TemporaryDirectory() as d:
        json.dump(dict(canal=c, frases=textos), open(d + "/e.json", "w"))
        subprocess.run([MOTOR, HERE + "/voz_humana.py", d + "/e.json", d + "/s.json"], check=True, stderr=open("/tmp/voz_humana.log", "w"))
        r = json.load(open(d + "/s.json"))
    return [(estudio.remuestrea(sf.read(x["wav"], dtype="float32")[0], x["sr"]), x["frases"]) for x in r["trozos"]]

def respaldo(c, textos, vel):
    decir = locutor(c); r = []
    for x in textos: a = decir(x, vel); r.append((a, [(0.0, len(a) / SR)]))
    return r

MINIMO = 488                                                            # segundos de un largo: por debajo de 8 min no caben anuncios a mitad de vídeo
def respira(lines, trozos, falta):
    """Reparte `falta` segundos en las pausas entre frases (el triple al cambiar de escena), sin tocar la voz. La pausa va en mitad del silencio."""
    corte = [1 if a[0] == b[0] else 3 for a, b in zip(lines, lines[1:])] + [0]; u = min(falta / sum(corte), .35); n = 0; r = []
    for a, fr in trozos:
        ps, t, i0, ts = [], 0.0, 0, []
        for j, (x, y) in enumerate(fr):
            ts.append((x + t, y + t)); ex = u * corte[n]; n += 1
            i1 = int((y + fr[j + 1][0]) / 2 * SR) if j + 1 < len(fr) else len(a)
            ps += [a[i0:i1], np.zeros(int(ex * SR), np.float32)]; t += int(ex * SR) / SR; i0 = i1
        r.append((np.concatenate(ps), ts))
    return r

def run(key):
    g = getattr(guiones, key); c = canal(g); textos = [x for _, x in g["lines"]]; perfil = "natural"
    try:
        if not os.path.exists(MOTOR): raise RuntimeError("falta el motor: ejecuta setup_voz.sh")
        trozos = natural(c, textos); falta = MINIMO - sum(len(a) / SR + .28 for a, _ in trozos)
        if g["name"][0] == "L" and falta > 0: trozos = respira(g["lines"], trozos, falta)
    except Exception as e:
        print(f"AVISO: {key} se graba con la voz de RESPALDO, no con la natural del canal ({e}). Detalle: /tmp/voz_humana.log")
        trozos = respaldo(c, textos, g.get("speed", 0.9)); perfil = c
    gap = 0.28; t = 0.15; parts = [np.zeros(int(t * SR), np.float32)]; t = len(parts[0]) / SR; cues = []
    for a, frases in trozos:
        for x, y in frases:
            sc, txt = g["lines"][len(cues)]; cues.append(dict(scene=sc, text=txt, start=round(t + x, 3), end=round(t + y, 3)))
        g_ = 0.12 if txt.endswith("…") else 0.38 if txt.endswith("?") else gap      # tras una pregunta, un respiro
        p = np.zeros(int(g_ * SR), np.float32); parts += [a, p]; t += (len(a) + len(p)) / SR
    parts.append(np.zeros(int(0.6 * SR), np.float32))
    audio = estudio.master(np.concatenate(parts), SR, perfil, [(q["start"], q["end"]) for q in cues])
    out = HERE + f"/{g['name']}_voz"
    sf.write(out + ".wav", audio, SR)
    json.dump(dict(duration=len(audio) / SR, cues=cues), open(out + ".json", "w"), ensure_ascii=False, indent=1)
    print(key, round(len(audio) / SR, 1))

if __name__ == "__main__":
    for key in sys.argv[1:]: run(key)
