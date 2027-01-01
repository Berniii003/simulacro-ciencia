"""Rótulos de las miniaturas de los vídeos LARGOS en inglés y español latino (los usa vivo.py al dibujar).
Cada rótulo nuevo de una miniatura de largo se añade aquí en el momento de crearla: sin su versión en inglés, `guarda` da error a propósito.
EN: siempre que lleve letras. Mismo significado, 1–3 palabras y mayúsculas; nada que no diga el vídeo.
LA: solo si en Latinoamérica se escribe distinto. Los decimales pasan de coma a punto solos en los dos idiomas."""
import re
EN = {
    "EN CASA": "AT HOME", "ALLÍ": "THERE", "PESA MÁS QUE EL SOL": "HEAVIER THAN THE SUN", "PESA MÁS": "HEAVIER",
    "DÍA 43": "DAY 43", "497 DÍAS": "497 DAYS", "EN LA TIERRA": "ON EARTH", "340 DÍAS": "340 DAYS", "¡ESTÁ VIVA!": "SHE'S ALIVE!", "TU PESO": "YOUR WEIGHT", "SIN AVISO": "NO WARNING", "ESTÁS AQUÍ": "YOU ARE HERE",
    "-1 AÑO": "-1 YEAR", "SIN SUELO": "NO GROUND", "NO ES FUEGO": "NOT FIRE", "0,15 ms": "0.15 ms", "TON 618": "TON 618", "EL SOL": "THE SUN",
    "464 °C": "464 °C", "GRAVEDAD 14 %": "14% GRAVITY", "6 CAÍDAS": "6 FALLS", "11 DÍAS": "11 DAYS", "MEDIO VACÍO": "HALF EMPTY",
    "19 MILLONES": "19 MILLION", "19": "19", "MILLONES": "MILLION", "¿SOBREVIVIRÍAS?": "WOULD YOU SURVIVE?", "3ª": "3rd", "CLASE": "CLASS",
    "¿CUÁL?": "WHICH ONE?", "147 ENTRAN": "147 GET ON", "15 SALEN": "15 GET OFF", "¿FUE ÉL?": "WAS IT HIM?", "Z": "Z", "277 AÑOS": "277 YEARS OLD", "¿QUEMA?": "HOT?", "1 MILÍMETRO": "1 MILLIMETER", "ESTO TE MATA": "THIS KILLS YOU", "NO BEBAS": "DON'T DRINK", "MÁS SED": "MORE THIRST",
}
LA = {}
def traduce(s, idioma):
    if idioma == "es": return s
    if idioma == "la": r = LA.get(s, s)
    elif s in EN: r = EN[s]
    elif s in EN.values() or re.fullmatch(r"SIM \d+", s) or not re.search(r"[^\W\d_]", s): r = s
    else: raise SystemExit(f"Falta el rótulo «{s}» en inglés: añádelo a EN en rotulos.py")
    return re.sub(r"(?<=\d),(?=\d)", ".", r)
