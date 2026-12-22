"""Render de un vídeo LARGO horizontal (1920x1080).
uso: FORMAT=16:9 python3 largo.py MODULO [stills t1 t2 ...]
El módulo define: NAME, VOZ (json de voz.py), CANAL (clave de canales.py), CAPITULOS {escena: "Título"},
SFX {escena: "whoosh"|"boom"|"hit"}, ROOT, y sc_<escena>(t, lt, s) -> frame BGR 1920x1080 por cada escena.
Salida: videos/<PREFIX>_<NAME>.mp4 + <NAME>_capitulos.txt + <NAME>_es.srt"""
import os, sys, json, importlib, numpy as np, cv2
from multiprocessing import Pool
assert os.environ.get("FORMAT") == "16:9", "lanza con FORMAT=16:9"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import vert
from vert import W, H, FPS
from canales import CANALES

mod = importlib.import_module(sys.argv[1])
C = CANALES[mod.CANAL]
voz = json.load(open(mod.VOZ)); cues = voz["cues"]
END = 6.0  # pantalla final (para tarjetas de YouTube: 5–20 s)
D = voz["duration"] + END
CAP = getattr(mod, "CAPITULOS", {})

segs = []
for c in cues:
    if segs and segs[-1]["scene"] == c["scene"]:
        segs[-1]["cues"].append(c["start"] - segs[-1]["start"])
    else:
        segs.append(dict(scene=c["scene"], start=0.0 if not segs else c["start"] - 0.15, cues=[0.0]))
for i, s in enumerate(segs):
    s["end"] = segs[i + 1]["start"] if i + 1 < len(segs) else D
    if i: s["cues"] = [x + 0.15 for x in s["cues"]]

def caption_card(fr, title, lt, num):
    """Rótulo de capítulo abajo, centrado, durante 3.5 s."""
    k = vert.ramp(lt, 0.2, 0.6) * (1 - vert.ramp(lt, 3.2, 3.6))
    if k <= 0: return
    r = vert.text_rgba(f"{num:02d} · {title.upper()}", 46, vert.MONT, vert.WHITE, 6, 1200, None, 1.0, 800)
    vert.blit(fr, r[0], W / 2, H - 110, k)

def frame(t):
    s = next(x for x in segs if x["start"] <= t < x["end"]) if t < D else segs[-1]
    lt = t - s["start"]
    fr = getattr(mod, "sc_" + s["scene"])(t, lt, s)
    VIVO = getattr(mod, "VIVO", False)
    if VIVO and s is not segs[0]: fr = vert.golpe_zoom(fr, lt, .05)
    elif lt < 0.12 and s is not segs[0]: fr = cv2.addWeighted(fr, 1.0, np.full_like(fr, 255), 0.25 * (1 - lt / 0.12), 0)
    fr = vert.vignette(fr, getattr(mod, "VIG", .1 if VIVO else 0.35)); fr = fr if VIVO else vert.grain(fr, t, 2)
    if s["scene"] in CAP:
        caption_card(fr, CAP[s["scene"]], lt, list(CAP).index(s["scene"]) + 1)
    lab = vert.text_rgba(C["LABEL"], 26, vert.MONT, C["SUB"], 4, 600, None, 1.0, 700)
    vert.blit(fr, lab[0], W - 60 - lab[1] / 2, 60, 0.7)
    if t > D - END:
        k = vert.ramp(t, D - END, D - END + 0.4)
        fr[:] = (fr * (1 - 0.6 * k)).astype(np.uint8)
        r = vert.text_rgba(C["ENDCARD"], 58, vert.ARCH, vert.WHITE, 8, 1500)
        vert.blit(fr, r[0], W / 2, H / 2 - 260, k)
    return fr

def fmt(t, srt=False):
    h, m = int(t // 3600), int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",") if srt else (f"{m}:{int(s):02d}" if not h else f"{h}:{m:02d}:{int(s):02d}")

def extras():
    starts = {}
    for s in segs:
        if s["scene"] in CAP and s["scene"] not in starts: starts[s["scene"]] = s["start"]
    lines = [f"{fmt(v)} {CAP[k]}" for k, v in starts.items()]
    if lines and not lines[0].startswith("0:00"): lines.insert(0, "0:00 Intro")
    open(f"{HERE}/{mod.NAME}_capitulos.txt", "w").write("\n".join(lines) + "\n")
    with open(f"{HERE}/{mod.NAME}_es.srt", "w") as f:
        for i, c in enumerate(cues, 1):
            f.write(f"{i}\n{fmt(c['start'], True)} --> {fmt(c['end'], True)}\n{c['text']}\n\n")
    print("\n".join(lines))

def cuadro(i): return frame(i / FPS)
if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "stills":
        ts = [float(x) for x in sys.argv[3:]]
        ims = [cv2.resize(frame(t), (480, 270)) for t in ts]
        for im, t in zip(ims, ts): cv2.putText(im, f"{t:.1f}", (8, 26), 0, 0.8, (0, 255, 255), 2)
        while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
        sheet = np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)])
        cv2.imwrite(f"/tmp/{mod.NAME}_sheet.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 85])
        print("ok", [(s["scene"], round(s["start"], 1)) for s in segs])
    else:
        extras()
        wav = f"{HERE}/{mod.NAME}_mix.wav"
        ev = [(s["start"], mod.SFX.get(s["scene"], "whoosh")) for s in segs[1:] if s["scene"] in CAP or s["scene"] in mod.SFX]
        vert.mix(mod.VOZ.replace(".json", ".wav"), D, ev, wav, getattr(mod, "ROOT", 50.0), bed_gain=0.35)
        out = f"{HERE}/../videos/{C['PREFIX']}_{mod.NAME}.mp4"
        # GitHub y Windsor no aceptan archivos de más de 100 MB: tope de ~88 MB
        kbps = int(88 * 8192 / D) - 200
        with Pool(4) as po: vert.encode(po.imap(cuadro, range(int(D * FPS)), chunksize=8), D, wav, out, crf=24, maxrate=f"{min(kbps, 7000)}k")
        print("MB", round(os.path.getsize(out) / 2**20, 1))
        print("listo", round(D, 1), out)
