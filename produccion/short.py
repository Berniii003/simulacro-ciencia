"""Render de un Short ¿Y si…?  uso: python3 short.py MODULO [stills t1 t2 ...]"""
import sys, json, importlib, numpy as np, cv2
from multiprocessing import Pool
HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__)); sys.path.insert(0, HERE)
import vert
from vert import W, H, FPS

mod = importlib.import_module(sys.argv[1])
voz = json.load(open(mod.VOZ))
END = 1.6
D = voz["duration"] + END
cues = voz["cues"]
# segmentos: escenas contiguas
segs = []
for i, c in enumerate(cues):
    if segs and segs[-1]["scene"] == c["scene"]:
        segs[-1]["cues"].append(c["start"] - segs[-1]["start"])
    else:
        segs.append(dict(scene=c["scene"], start=0.0 if not segs else c["start"] - 0.15, cues=[0.0]))
for i, s in enumerate(segs):
    s["end"] = segs[i + 1]["start"] if i + 1 < len(segs) else D
    if i: s["cues"] = [x + 0.15 for x in s["cues"]]
ov = vert.Overlay(voz, mod.HOOK, mod.ACCENT, mod.LABEL); VIVO = getattr(mod, "VIVO", False); ov.suby = getattr(mod, "SUBY", 1530 if VIVO else 1290)
if VIVO:
    import os, soundfile; wv = mod.VOZ.replace(".json", ".wav")      # sin el wav (clon limpio) los subtítulos se reparten por longitud de palabra
    ov.prepara(*(soundfile.read(wv, dtype="float32") if os.path.exists(wv) else (np.zeros(int(D * 24000), np.float32), 24000)))

def frame(t):
    s = next(x for x in segs if x["start"] <= t < x["end"]) if t < D else segs[-1]
    lt = t - s["start"]
    fr = getattr(mod, "sc_" + s["scene"])(t, lt, s)
    # transición: destello corto en cada corte
    if lt < 0.12 and s is not segs[0]: fr = cv2.addWeighted(fr, 1.0, np.full_like(fr, 255), getattr(mod, "FLASH", 0 if VIVO else 0.35) * (1 - lt / 0.12), 0)
    fr = vert.vignette(fr, getattr(mod, "VIG", .12 if VIVO else .45)); fr = (vert.golpe_zoom(fr, lt) if s is not segs[0] else fr) if VIVO else vert.grain(fr, t, 3)
    ov.draw(fr, t, D)
    if t > D - END:  # tarjeta final
        k = vert.ramp(t, D - END, D - END + 0.3)
        r = vert.text_rgba(mod.ENDCARD, 64, vert.ARCH, vert.WHITE, 8, 900, ("SÍGUEME",))
        vert.blit(fr, r[0], W / 2, getattr(mod, "ENDY", 380 if VIVO else 980), k)
    return fr

def cuadro(i): return frame(i / FPS)
if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "stills":
        ts = [float(x) for x in sys.argv[3:]]
        ims = [cv2.resize(frame(t), (360, 640)) for t in ts]
        for im, t in zip(ims, ts): cv2.putText(im, f"{t:.1f}", (8, 30), 0, 0.9, (0, 255, 255), 2)
        while len(ims) % 5: ims.append(np.zeros_like(ims[0]))
        sheet = np.vstack([np.hstack(ims[i:i + 5]) for i in range(0, len(ims), 5)])
        cv2.imwrite(f"/tmp/{mod.NAME}_sheet.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 85]); print("ok", [ (s['scene'], round(s['start'],1)) for s in segs])
    else:
        wav = f"{HERE}/{mod.NAME}_mix.wav"
        ev = [(s["start"], mod.SFX.get(s["scene"], "whoosh")) for s in segs[1:]]
        vert.mix(mod.VOZ.replace(".json", ".wav"), D, ev, wav, getattr(mod, "ROOT", 55.0))
        n = int(D * FPS)
        with Pool(4) as po: vert.encode(po.imap(cuadro, range(n), chunksize=8), D, wav, f"{HERE}/../videos/{getattr(mod, 'PREFIX', 'SIMULACRO')}_{mod.NAME}.mp4")
        print("listo", D)
