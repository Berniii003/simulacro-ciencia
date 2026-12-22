"""Sonido de estudio para las voces: iguala el volumen de las frases, da cuerpo, quita dureza y siseo, comprime en dos pasos
y devuelve el brillo que falta por encima de 12 kHz. No cambia la voz ni los tiempos: sale con las mismas muestras que entra.
Lo usan voz.py, voz_golpe.py y doblaje.py al final, sobre la locución completa. La mezcla va siempre a 44,1 kHz."""
import subprocess, numpy as np
SR = 44100
# ecualización por canal: (frecuencia Hz, dB). Ajustada midiendo cada voz frente a locuciones profesionales en español
EQ = {"simulacro": ((60, 0), (120, 1), (250, 1.5), (500, 0), (1000, 0), (1800, -1.5), (2800, -3), (5000, -2), (6500, -4), (9000, -1), (16000, 1)),
      "cuerpo": ((60, 0), (120, 0), (220, 1.5), (500, 0), (1000, -1), (1800, -3), (2800, -2.5), (4500, -2.5), (7000, -2), (9000, -2), (16000, 0)),
      "billete": ((60, 0), (120, 0), (250, 2), (500, -.5), (1000, 0), (1800, -1), (2800, 0), (4500, 0), (6500, -2), (9000, 2), (16000, 2)),
      "natural": ((60, 0), (16000, 0)),       # voz_humana.py ya sale a 48 kHz y equilibrada
      "golpe": ((60, 0), (120, 0), (250, 1), (500, 0), (1000, 0), (1800, -1), (2800, -1.5), (4500, 0), (7000, 1), (9000, 2), (16000, 2))}
AIRE = {"simulacro": 0.8, "cuerpo": 0.8, "billete": 0.5, "golpe": 0, "natural": 0}     # brillo añadido por encima de 9,5 kHz

def ff(a, sr, filtros, sr2=None):
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", filtros,
                        "-ar", str(sr2 or sr), "-ac", "1", "-f", "f32le", "-"], input=np.asarray(a, np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()

def remuestrea(a, sr, sr2=SR):
    if sr == sr2: return np.asarray(a, np.float32)
    n = round(len(a) * sr2 / sr); x = ff(a, sr, "anull", sr2)[:n]
    return np.pad(x, (0, n - len(x)))

def _eq(a, sr, puntos):
    """Ecualizador de fase lineal, por bloques solapados (los largos no caben bien en una sola FFT)."""
    n = 8192; h = n // 2; w = np.sin(np.pi * (np.arange(n) + .5) / n) ** 2; f = np.fft.rfftfreq(2 * n, 1 / sr)
    fx, db = zip(*puntos); g = 10 ** (np.interp(np.log(np.maximum(f, 20)), np.log(fx), db) / 20)
    ir = np.roll(np.fft.irfft(g), n // 2)[:n] * np.hanning(n); G = np.fft.rfft(ir, 2 * n)
    x = np.pad(np.asarray(a, np.float64), (n, 2 * n)); y = np.zeros(len(x) + 2 * n)
    for i in range(0, len(x) - n, h): y[i:i + 2 * n] += np.fft.irfft(np.fft.rfft(x[i:i + n] * w, 2 * n) * G)
    return y[n + n // 2:][:len(a)].astype(np.float32)

def _iguala(a, sr, frases, tope=4.0):
    """Lleva cada frase hacia el volumen medio (como mucho ±tope dB), con cambios suaves en las pausas."""
    rms = [np.sqrt(np.mean(a[int(i * sr):int(f * sr)] ** 2) + 1e-12) for i, f in frases]; ref = np.median(rms)
    g = [np.clip(20 * np.log10(ref / r) * .7, -tope, tope) for r in rms]
    x, y = [], []
    for (i, f), k in zip(frases, g): x += [i, max(f, i + .01)]; y += [k, k]
    return a * (10 ** (np.interp(np.arange(len(a)) / sr, x, y) / 20)).astype(np.float32)

def master(a, sr, canal, frases=None, pico=0.85):
    """a: locución completa; frases: [(inicio, fin)] en segundos. Devuelve lo mismo a la misma frecuencia y con la misma duración."""
    a = np.asarray(a, np.float32); n = len(a)
    if frases: a = _iguala(a, sr, frases)
    a = _eq(a, sr, EQ[canal]); act = np.abs(a) > 0.02 * np.abs(a).max()
    a = a * (0.18 / np.sqrt(np.mean(a[act] ** 2)))
    x = ff(a, sr, "highpass=f=70,"
           "deesser=i=0.35:m=0.5:f=0.5,"
           "acompressor=threshold=-14dB:ratio=3:attack=4:release=70:knee=4,"        # sujeta los picos
           "acompressor=threshold=-24dB:ratio=1.8:attack=25:release=220:knee=6,"    # da densidad
           + (f"aexciter=freq=9500:ceil=16000:amount={AIRE[canal]}:drive=4:blend=0," if AIRE[canal] else "") +
           "alimiter=limit=0.42:attack=3:release=50:level=0:latency=1")
    x = np.pad(x, (0, max(0, n - len(x))))[:n]
    return x / (np.abs(x).max() + 1e-9) * pico
