"""Subtítulos LA y EN de un capítulo suelto a partir de los de la temporada.
uso: python3 srt_de_temporada.py LA.srt EN.srt INICIO FIN DESFASE DURACION SALIDA_BASE
INICIO y FIN: tramo del capítulo dentro de la temporada (s). DESFASE: lo que hay que sumar a los tiempos ya relativos al tramo para que casen con el vídeo suelto."""
import re, sys, textwrap
def leer(p):
    t = open(p, encoding="utf-8-sig").read().replace("\r", "")
    s = lambda q: sum(float(x) * k for x, k in zip(q.replace(",", ".").split(":"), (3600, 60, 1)))
    return [(s(a), s(b), " ".join(x.split())) for a, b, x in re.findall(r"(\S+) --> (\S+)\n(.*?)(?:\n\n|\Z)", t, re.S)]
def hora(t): m = round(t * 1000); return f"{m // 3600000:02}:{m // 60000 % 60:02}:{m // 1000 % 60:02},{m % 1000:03}"
def escribir(p, q): open(p, "w", encoding="utf-8").write("\n".join(f"{n}\n{hora(a)} --> {hora(b)}\n" + "\n".join(textwrap.wrap(x, 46)) + "\n" for n, (a, b, x) in enumerate(q, 1)))
if __name__ == "__main__":
    A, B, des, dur = map(float, sys.argv[3:7])
    for l, p in zip(("la", "en"), sys.argv[1:3]):
        q = [(a - A + des, min(b - A + des, dur), x) for a, b, x in leer(p) if A <= a < B and 0 <= a - A + des < dur - .3]
        escribir(f"{sys.argv[7]}_{l}.srt", q); print(l, len(q), q[0], q[-1])
