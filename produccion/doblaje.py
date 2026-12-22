"""Pistas de audio en inglés y español latino de un vídeo ya montado (mismos tiempos, música y efectos; cambia solo la voz).
uso: python3 doblaje.py MODULO_ESCENAS [en] [la]     (p. ej. lg_gusano, sh_rayo, g_codice, gl_bancorio)
Lee doblajes/<NAME>.py: EN (una línea por frase del guion, en el mismo orden), LA {nº de frase: texto} solo para las frases
que cambian en Latinoamérica, TITULO {en, la} y DESC {en[, la]}.
Salida: doblajes/<NAME>_en.m4a, _la.m4a, _en.srt, _la.srt y _meta.json (título y descripción de cada idioma). La voz de cada canal es la misma en los tres idiomas."""
import os, sys, re, json, importlib, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + "/doblajes")
MODULO = sys.argv[1]; GOLPE = MODULO.startswith(("g_", "gl_")); LARGO = MODULO.startswith(("lg_", "gl_"))
if LARGO: os.environ["FORMAT"] = "16:9"
VMAX = 1.28          # aceleración máxima para que una frase quepa en su hueco

def seseo(t):
    """Pronunciación latina: z y c suave suenan como s (solo para la voz; los subtítulos van bien escritos)."""
    for a, b in (("sce", "se"), ("sci", "si"), ("scé", "sé"), ("scí", "sí")): t = t.replace(a, b)
    t = re.sub(r"c(?=[eiéí])", "s", t); t = re.sub(r"C(?=[eiéí])", "S", t)
    return t.replace("z", "s").replace("Z", "S")

# voces: (motor, voz, velocidad base). El inglés usa una voz nativa del mismo tipo que la del canal
VOCES = {"simulacro": dict(en=("kokoro", "am_santa", 0.95), la=("kokoro", "em_santa", 0.9)),
         "cuerpo": dict(en=("kokoro", "af_heart", 0.95), la=("kokoro", "ef_dora", 0.9)),
         "billete": dict(en=("supertonic", 6, 1.0), la=("supertonic", 6, 1.0)),
         "golpe": dict(en=("supertonic", 5, 1.12), la=("supertonic", 5, 1.12))}

def locutor(canal, idioma, sr):
    motor, voz, base = VOCES[canal][idioma]
    if motor == "kokoro":
        from voice import k, trim, SR
        def decir(t, v): return np.array(trim(k().create(t, voice=voz, speed=base * v, lang="en-us" if idioma == "en" else "es")[0]), np.float32), SR
    else:
        import voz_golpe as vg, sherpa_onnx as so
        vg.SID = voz; T = vg.tts(); lang = "en" if idioma == "en" else "es"
        orig = so.GenerationConfig
        class G:                                    # voz_golpe fija lang="es": aquí se cambia sin tocar ese archivo
            @staticmethod
            def generate(txt, g): g.extra = {"lang": lang}; return T.generate(txt, g)
        def decir(t, v): return vg.say(G, t, base * v), vg.SR
    def f(t, v):
        a, r = decir(t, v)
        if r != sr:
            a = np.interp(np.arange(int(len(a) * sr / r)) * r / sr, np.arange(len(a)), a).astype(np.float32) if r < sr else \
                np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(r), "-ac", "1", "-i", "-", "-ar", str(sr), "-f", "f32le", "-"],
                                             input=a.tobytes(), capture_output=True, check=True).stdout, np.float32)
        return a
    return f

def pista(canal, idioma, textos, cues, dur, sr, ref):
    """Voz completa: cada frase empieza donde la original y acaba antes de la siguiente."""
    decir = locutor(canal, idioma, sr); out = np.zeros(int(dur * sr), np.float32); fin = 0.0; tiempos = []; avisos = []
    for i, (c, t) in enumerate(zip(cues, textos)):
        ini = max(c["start"], fin + 0.06); tope = (cues[i + 1]["start"] if i + 1 < len(cues) else dur) - 0.08
        dicho = seseo(t) if idioma == "la" else t
        a = decir(dicho, 1.0); hueco = tope - ini; v = 1.0
        while len(a) / sr > hueco and v < VMAX:
            v = min(VMAX, max(v * 1.04, v * len(a) / sr / hueco)); a = decir(dicho, v)
        if len(a) / sr > hueco + 0.25: avisos.append((i, round(len(a) / sr - hueco, 2), t))
        s = int(ini * sr); a = a[:len(out) - s]; out[s:s + len(a)] += a; fin = ini + len(a) / sr; tiempos.append((ini, fin))
    act = np.abs(out) > 0.02
    if act.any(): out *= ref / np.sqrt(np.mean(out[act] ** 2))       # mismo volumen que la voz original
    for x in avisos: print("  ⚠ no cabe (acórtala):", *x)
    return np.clip(out, -1, 1), tiempos

def srt(p, tiempos, textos):
    f = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}".replace(".", ",")
    open(p, "w").write("".join(f"{i}\n{f(a)} --> {f(b)}\n{t}\n\n" for i, ((a, b), t) in enumerate(zip(tiempos, textos), 1)))

def meta(nombre, d, base):
    """Si el módulo no trae título o descripción latinos, usa los originales (con sus capítulos)."""
    import guiones
    g = next(v for v in vars(guiones).values() if isinstance(v, dict) and v.get("name") == nombre)
    cap = f"{HERE}/{nombre}_capitulos.txt"
    la = d.DESC.get("la") or g.get("desc_yt", "") + ("\n\nCapítulos:\n" + open(cap).read().strip() if os.path.exists(cap) else "")
    json.dump(dict(en=dict(title=d.TITULO["en"], desc=d.DESC["en"]), la=dict(title=d.TITULO.get("la") or g["titles_yt"], desc=la)),
              open(base + "_meta.json", "w"), ensure_ascii=False, indent=1)

def main():
    idiomas = sys.argv[2:] or ["en", "la"]
    if GOLPE:
        import voz_golpe  # noqa: antes de short_golpe, que lee sys.argv
        sys.argv = ["short_golpe.py", MODULO]; sg = importlib.import_module("short_golpe"); mod = sg.mod
        cues, D, sr = sg.cues, sg.D, sg.SR; mez = sg.mezcla; voz = sg.AUD; canal = "golpe"
        if LARGO: import largo_golpe; mez, D = largo_golpe.mezcla, largo_golpe.D     # música y cierre de los largos (gl_)
    else:
        import vert; mod = importlib.import_module(MODULO); j = json.load(open(mod.VOZ)); cues = j["cues"]; sr = 24000
        D = j["duration"] + (6.0 if LARGO else 1.6)
        canal = getattr(mod, "CANAL", None) or {"Y": "simulacro", "C": "cuerpo", "B": "billete"}[mod.NAME[0]]
    d = importlib.import_module(mod.NAME); base = f"{HERE}/doblajes/{mod.NAME}"
    es = [c["text"] for c in cues]; en = d.EN.strip().split("\n")
    assert len(en) == len(es), f"EN tiene {len(en)} líneas y el guion {len(es)}"
    textos = dict(en=en, la=[d.LA.get(i, t) for i, t in enumerate(es)])
    meta(mod.NAME, d, base)
    for L in idiomas:
        out, tiempos = pista(canal, L, textos[L], cues, D, sr, 0.16 if GOLPE else 0.10)
        tmp = f"/tmp/{mod.NAME}_{L}"; sf.write(tmp + "_voz.wav", out, sr)
        if GOLPE: sg.AUD = out; sg.R = np.random.default_rng(7); mez(tmp + ".wav")
        else:
            segs = [c for i, c in enumerate(cues) if i == 0 or c["scene"] != cues[i - 1]["scene"]]; cap = getattr(mod, "CAPITULOS", {})
            ev = [(c["start"] - 0.15, mod.SFX.get(c["scene"], "whoosh")) for c in segs[1:] if not LARGO or c["scene"] in cap or c["scene"] in mod.SFX]
            vert.mix(tmp + "_voz.wav", D, ev, tmp + ".wav", getattr(mod, "ROOT", 50.0 if LARGO else 55.0), **(dict(bed_gain=0.35) if LARGO else {}))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp + ".wav", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "128k", f"{base}_{L}.m4a"], check=True)
        srt(f"{base}_{L}.srt", tiempos, textos[L]); print(mod.NAME, L, round(D, 1), "s")

if __name__ == "__main__": main()
