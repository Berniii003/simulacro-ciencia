"""Busca en un guion frases repetidas de los demás guiones. Uso: python3 originalidad.py CLAVE [CLAVE…] | todos
Sale con código 1 si hay algo que reescribir. No mide la calidad: solo avisa de lo copiado."""
import os, re, sys
from difflib import SequenceMatcher
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guiones

UMBRAL, MIN_PALABRAS = 0.80, 5
GUIONES = {k: v for k, v in vars(guiones).items() if isinstance(v, dict) and v.get("lines")}

def palabras(s): return re.findall(r"\w+", s.lower())

def frases(g):
    """Frases sueltas de cada línea, sin las muy cortas."""
    for linea in g["lines"]:
        for f in re.split(r"(?<=[.!?…:])\s+", linea[1]):
            p = palabras(f)
            if len(p) >= MIN_PALABRAS: yield f, p

def revisar(clave):
    avisos = []
    for f, p in frases(GUIONES[clave]):
        for otra, g in GUIONES.items():
            if otra == clave: continue
            for f2, p2 in frases(g):
                r = SequenceMatcher(None, p, p2).ratio()
                if r >= UMBRAL: avisos.append((r, f, otra, f2))
    print(clave, "REVISAR" if avisos else "OK")
    for r, f, otra, f2 in sorted(avisos, reverse=True): print(f"  {r:.0%} «{f}»  ←  {otra}: «{f2}»")
    return bool(avisos)

if __name__ == "__main__":
    claves = list(GUIONES) if sys.argv[1:] == ["todos"] else sys.argv[1:]
    if not claves or any(c not in GUIONES for c in claves): sys.exit("Claves válidas: " + ", ".join(GUIONES))
    sys.exit(1 if any([revisar(c) for c in claves]) else 0)
