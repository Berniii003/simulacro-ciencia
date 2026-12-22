"""Reparto de las palabras del guion en el tiempo y corte de los subtítulos (lo usan short.py, short_golpe.py y vivo_demo.py)."""
import unicodedata, numpy as np
norm = lambda w: "".join(c for c in unicodedata.normalize("NFD", w.upper()) if c.isalnum() and not unicodedata.combining(c))
# palabras que piden otra detrás: un subtítulo nunca termina en una de estas
SUELTAS = set("A ANTE CON CONTRA DE DEL DESDE EN ENTRE HACIA HASTA PARA POR SEGUN SIN SOBRE TRAS AL EL LA LOS LAS LO UN UNA UNOS UNAS Y E O U NI QUE SI SE ME TE LE LES NOS SU SUS TU TUS MI MIS ES SON MAS MUY TAN NO COMO CUANDO PERO PORQUE CADA ESTE ESTA ESE ESA UNOS HA HAN HAS".split())

def palabras(c, aud, sr):
    """[(palabra, inicio, fin)] de una frase c = {text, start, end}, usando las pausas reales de la voz en cada signo de puntuación."""
    ws = c["text"].split(); a = aud[int(c["start"] * sr):int(c["end"] * sr)]; n = sr // 100
    e = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, len(a) - n, n)]); q = e < .035; sil = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i >= 9 and i > 5 and j < len(q) - 3: sil.append((i * .01, j * .01))
        i = max(j, i + 1)
    marks = [k for k, w in enumerate(ws[:-1]) if w[-1] in ",.…?!:;"]; dur = c["end"] - c["start"]
    peso = [len(norm(w)) + 1.2 for w in ws]; tot = sum(peso)
    # empareja signos y silencios en orden, con el menor desajuste total (dejar uno sin pareja cuesta 0,45 s)
    esp = [dur * sum(peso[:k + 1]) / tot for k in marks]; mid = [(x + y) / 2 for x, y in sil]; nm, ns = len(marks), len(sil)
    C = [[0.45 * (i + j) for j in range(ns + 1)] for i in range(nm + 1)]; B = {}
    for i in range(1, nm + 1):
        for j in range(1, ns + 1): C[i][j], B[i, j] = min((C[i - 1][j - 1] + abs(esp[i - 1] - mid[j - 1]), "m"), (C[i - 1][j] + .45, "i"), (C[i][j - 1] + .45, "j"))
    cortes = []; i, j = nm, ns
    while i and j:
        b = B[i, j]
        if b == "m": cortes.insert(0, (marks[i - 1], *sil[j - 1]))
        i -= b != "j"; j -= b != "i"
    out = []; k0, t0 = 0, 0.0
    for k, s0, s1 in cortes + [(len(ws) - 1, dur, dur)]:
        sub = peso[k0:k + 1]; tt = t0
        for w, p in zip(ws[k0:k + 1], sub): dd = (s0 - t0) * p / sum(sub); out.append((w, c["start"] + tt, c["start"] + tt + dd)); tt += dd
        k0, t0 = k + 1, s1
    return out

def grupos(pw, n=3, lar=17):
    """Corta una frase en subtítulos de 1 a 3 palabras que se leen de un vistazo: respeta la puntuación y no deja colgando «de», «el», «que»…"""
    out = []; i = 0
    while i < len(pw):
        j = i + 1
        while j < len(pw) and pw[j - 1][0][-1] not in ",.…?!:;" and (j - i < n and len(" ".join(x[0] for x in pw[i:j + 1])) <= lar or all(norm(x[0]) in SUELTAS for x in pw[i:j])): j += 1
        k = j
        while k > i + 1 and k < len(pw) and norm(pw[k - 1][0]) in SUELTAS and pw[k - 1][0][-1] not in ",.…?!:;": k -= 1
        if norm(pw[k - 1][0]) in SUELTAS and k < j: k = j
        out.append(pw[i:k]); i = k
    return out
