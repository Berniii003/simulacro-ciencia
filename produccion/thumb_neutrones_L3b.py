"""Miniatura B de SIMULACRO L3 (estrella de neutrones) para la prueba A/B: el astronauta aplastado bajo una montaña de pirámides, «TU PESO».
Frente a la original «1 MILÍMETRO» (montaña de 1 mm con la camiseta de Joy Division): otra imagen protagonista y otras palabras.
uso: python3 thumb_neutrones_L3b.py  → videos/SIMULACRO_L3_neutrones_thumbB.jpg y _en.jpg"""
import os
os.environ["FORMAT"] = "16:9"
import vivo_thumb_c as v

def neutrones_b(cr): v.neutrones_c(cr); return "SIMULACRO_L3_neutrones_thumbB"

if __name__ == "__main__": v.guarda(neutrones_b)
