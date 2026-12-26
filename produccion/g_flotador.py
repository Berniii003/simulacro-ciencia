"""GOLPE MAESTRO · Short G8: ¿Por qué el banco se llenó de hombres vestidos como el ladrón? (Monroe, estado de Washington, 30 de septiembre de 2008).
Estética clásica (GOLPE.md). Hilo visual: todos llevan el mismo uniforme; «tú» eres el pelirrojo y el ladrón es el de la gorra y la peluca negra."""
from golpe import *
from gl_bancorio import POLI, banco, patrulla, furgo, bolson
NAME = "G8_flotador"; GIRO = "giro"
CLAVE = {k: "a" for k in "TRABAJADOR VEINTIOCHO DOLARES HORA UNIFORME MONROE BANCO AZUL AMARILLO DOCENA JEFE FURGON DINERO CUATROCIENTOS TRECE MIL FLOTADOR CABLE HELICOPTERO MATRICULA ADN BOTELLA SUELDO SIETE SUSCRIBETE LIMON BUENO UNICO".split()} | {k: "r" for k in "LADRON VAYAIS ESPRAY SACOS DOCE NADA ENSAYADO DISFRAZ MUJER REMATO CARCEL ROBO CAZO INVISIBLE".split()}
AZUL = (66, 96, 142); CHAL = (218, 182, 66); CIELO = (158, 178, 172); ASF = (96, 98, 104); PARED = (146, 128, 104); VERDE = (128, 164, 118); AGUA = (84, 128, 136); MONTE = (98, 118, 92); NOCHE = (44, 52, 74)
TU = dict(pelo=(178, 92, 46)); CACO = dict(pelo=(22, 22, 28), sombrero="gorra", sc=(58, 60, 68))
PELOS = [(58, 38, 26), (150, 146, 140), (120, 78, 44), (196, 160, 90), (40, 30, 28), (92, 62, 44)]
TESTIGO = dict(traje="liso", ropa=(104, 92, 70), pelo=(166, 160, 150), barba=True, sombrero="boina", sc=(112, 62, 52), pant=(70, 66, 60))
def chaleco(cr):
    for q in (-1, 1): poly(cr, [(q * 60, -290), (q * 26, -290), (q * 14, -200), (q * 14, -104), (q * 97, -104), (q * 102, -190), (q * 92, -262)]); ink(cr, CHAL, 7); poly(cr, [(q * 15, -172), (q * 101, -172), (q * 101, -144), (q * 15, -144)]); ink(cr, BONE, 4); line(cr, [(q * 48, -286), (q * 50, -176)], 13, BONE)
def peon(cr, x, y, s=1.0, t=0.0, masc=True, **k):
    """Hombre con el uniforme del anuncio. Las manos altas quedan por delante de la mascarilla porque nunca llegan a la boca."""
    d = dict(traje="liso", ropa=AZUL, pant=(74, 90, 118), delante=chaleco, look=(0, 0)); d.update(k); toon(cr, x, y, s, t=t, **d)
    if masc: mascarilla(cr, x, y, s, t, d["look"], d.get("walk"), d.get("tilt", 0.0), d.get("flip", False))
def calle(cr, y=1130, c=CIELO): bg(cr, c); nubes(cr, 0, 300); cr.rectangle(-W, y, 3 * W, H); ink(cr, ASF, 9); cr.rectangle(-W, y, 3 * W, 40); ink(cr, GREY, 7)
def arboles(cr, y, n=7, c=MONTE): [(cr.rectangle(x - 13, y - 60, 26, 80), ink(cr, WOOD, 7), [(poly(cr, [(x - 105 + 20 * j, y - 50 - 95 * j), (x, y - 210 - 95 * j), (x + 105 - 20 * j, y - 50 - 95 * j)]), ink(cr, (c, dark(c, .88))[i % 2], 8)) for j in range(3)]) for i, x in enumerate(np.linspace(-20, 1100, n))]
def arroyo(cr, t, y=900, v=1.0):
    bg(cr, CIELO); nubes(cr, 0, 260); cr.rectangle(-W, y - 90, 3 * W, H); ink(cr, MONTE, 9); arboles(cr, y - 60); cr.rectangle(-W, y, 3 * W, H); ink(cr, AGUA, 11)
    for j in range(8):
        for i in range(5): x = (i * 290 + j * 130 - t * 150 * v) % 1450 - 180; yy = y + 60 + 86 * j; cr.move_to(x, yy); cr.curve_to(x + 34, yy - 18, x + 66, yy + 18, x + 104, yy); col(cr, light(AGUA, .4)); cr.set_line_width(8); cr.stroke()
def cartel(cr, x, y, s=1.0, rot=0.0, cuerpo="", size=150, cab="SE BUSCA"):
    with at(cr, x, y, s, rot): papel(cr, 0, 0, 700, 640); cr.rectangle(-350, -320, 700, 150); ink(cr, RED, 9); text(cr, cab, 0, -243, 112, "Anton", WHITE, maxw=640); text(cr, cuerpo, 0, 70, size, "Anton", NAVY, maxw=640); ell(cr, 0, -330, 24, 24); ink(cr, GOLD, 7)
def tag(cr, s, x, y, t=9.0, c=RED, tc=WHITE, size=92, dy=120):
    if t < 0: return
    plate(cr, s, x, y, size, t, c, tc, 0); k = ease(t / .2)
    if k > .1: poly(cr, [(x - 24, y + 72), (x + 24, y + 72), (x, y + dy)]); ink(cr, c, 7)
# ---------- planos ----------
def gancho(cr, t):
    calle(cr, 1090); banco(cr, 540, 1095, 1.1)
    for i, x in enumerate((110, 970)): peon(cr, x, 1190, .86, t + i, pelo=PELOS[i], look=(1 - 2 * i, .1), hl=(-105, -150), hr=(105, -150))
    peon(cr, 275, 1270, .98, t, **TU, expr="susto", look=(1, 0), hl=(-140, -330), hr=(110, -150)); peon(cr, 838, 1270, .98, t + 2, pelo=PELOS[3], look=(-1, 0), expr="susto", hl=(-110, -150), hr=(140, -330))
    peon(cr, 540, 1330, 1.16, t, **CACO, expr="malo", look=(math.sin(t * 5), 0), hl=(-150, -210), hr=(150, -210)); [bolson(cr, 540 + q * 185, 1300 + 6 * math.sin(t * 9 + q), .92, q * .06) for q in (-1, 1)]
def n_hook(cr, t, d): gancho(cr, t)
def n_sueldo(cr, t, d): bg(cr, (124, 100, 74)); dots(cr, INK, .2, 300, 1500); cartel(cr, 540, 640, 1.2, -.03, "28,50 $", 230); plate(cr, "POR HORA", 400, 1010, 130, t - .3, GOLD); boom(cr, "¡GUAU!", 880, 1130, 92, t - .5)
def n_igual(cr, t, d): rays(cr, TEAL, light(TEAL, .13), t); peon(cr, 270, 1310, 1.15, t, **TU, expr="feliz", look=(.5, 0), hl=(-120, -170), hr=(120, -170)); peon(cr, 810, 1310, 1.15, t + 1, **CACO, expr="malo", look=(-.5, 0), hl=(-120, -170), hr=(120, -170)); text(cr, "=", 540, 900, 260, "Anton", GOLD, 15, scale=back((t - .3) / .2) if t > .3 else .001); tag(cr, "TÚ", 270, 470, t - .1, NAVY); tag(cr, "LADRÓN", 790, 470, t - .6)
def n_mapa(cr, t, d): k = ease(t / 1.2); v = (lerp(-100, -120.5, k), lerp(40, 46.6, k), lerp(11, 46, k)); mapa(cr, v, ("United States of America",), c=(150, 96, 84)); x, y = proj(-121.97, 47.86, v); pin(cr, x, y, t - .4, 1.4, NAVY); plate(cr, "MONROE", 540, 1080, 150, t - .1); plate(cr, "2008", 760, 330, 160, t - 1.2, GOLD, INK, .05)
def n_cita(cr, t, d): calle(cr, 1060); banco(cr, 600, 1065, 1.05); x = lerp(60, 330, clamp(t / d)); peon(cr, x, 1320, 1.15, t, False, **TU, walk=t * 9, expr="feliz", look=(1, -.1), hl=(-100, -170), hr=(150, -330)); cartel(cr, x + 185, 960, .3, .06, "28,50 $", 200); flecha(cr, (640, 1240), (640, 1100), ease((t - .25) / .3), RED, 34, 0)
def n_ropa(cr, t, d):
    rays(cr, NAVY, light(NAVY, .12), t); f = t > 1.75; toon(cr, 430, 1320, 1.45, t=t, traje="liso", ropa=AZUL if t > .1 else BONE, pant=(74, 90, 118), delante=chaleco if t > .9 else None, look=(.4, .2), expr="feliz", hl=(-130, -190), hr=(130, -190), **TU)
    if f: mascarilla(cr, 430, 1320, 1.45, t, (.4, .2))
    [plate(cr, s, 830, yy, 82, t - q, c, tc, .03) for s, yy, q, c, tc in (("AZUL", 1130, .1, AZUL, WHITE), ("CHALECO", 960, .9, CHAL, INK), ("MASCARILLA", 640, 1.75, WHITE, INK))]
def docena(cr, t, tt=9.0, mira=(0, 0), paso=.05, tu=True, caco=False):
    for i in range(12):
        c, r = i % 4, i // 4; x = 150 + 260 * c; y = 800 + 255 * r; k = back((tt - paso * i) / .16)
        if tt < paso * i: continue
        v = TU if tu and i == 9 else CACO if caco and i == 6 else dict(pelo=PELOS[(i * 5) % 6]); peon(cr, x, y + 40 * (1 - k), .74, t + i * .7, **v, look=mira if i != 9 else (0, -.4), expr="susto" if i == 9 and tu else "normal", hl=(-105, -160), hr=(105, -160))
def n_docena(cr, t, d): calle(cr, 640); docena(cr, t, t); plate(cr, "12 IGUALES", 540, 290, 112, t - .75, GOLD)
def n_jefe(cr, t, d): calle(cr); reloj(cr, 540, 390, 140, 11.25 + t * .4); [peon(cr, 150 + 260 * i, 1310, .98, t + i, **(TU if i == 1 else dict(pelo=PELOS[i])), look=((-1) ** int(t * 2 + i), -.2), hl=(-105, -160), hr=(105, -160) if i != 1 else (90, -330)) for i in range(4)]; bubble(cr, "¿Y EL JEFE?", 540, 650, 96, t - .35, (-110, 105))
def n_quietos(cr, t, d): bg(cr, (124, 100, 74)); dots(cr, INK, .2, 300, 1500); cartel(cr, 540, 720, 1.25, .02, "NO OS\nVAYÁIS", 190, "IMPORTANTE"); limb(cr, (1240, 1560), (1080, 1330), (880, 1090), 92, AZUL); ell(cr, 870, 1080, 62, 54); ink(cr, SKIN, 10)
def n_furgo(cr, t, d): calle(cr, 1010); banco(cr, 540, 1015, 1.0); furgo(cr, lerp(-450, 470, ease(t / .7)), 1250, 1.35, t, t < .7); text(cr, "$", lerp(-450, 470, ease(t / .7)) - 200, 1010, 190, "Anton", OLIVE, 8); peon(cr, 960, 1330, .95, t, **CACO, expr="malo", look=(-1, 0), hl=(-150, -190), hr=(100, -160))
GUARDA = dict(traje="liso", ropa=(92, 84, 70), sombrero="gorra", sc=(70, 64, 54), pelo=(70, 50, 36))
def n_spray(cr, t, d):
    rays(cr, (150, 74, 56), (166, 88, 66), t); toon(cr, 830, 1310, 1.15, t=t, expr="dormido" if t > .25 else "susto", boca="mueca" if t > .25 else "o", tilt=.12, look=(-.6, 0), hl=(-60, -420) if t > .3 else (-130, -300), hr=(60, -420) if t > .3 else (130, -300), **GUARDA)
    peon(cr, 230, 1310, 1.15, t, **CACO, expr="malo", look=(1, 0), hl=(-110, -170), hr=(190, -390)); rr(cr, 420, 780, 62, 130, 14); ink(cr, RED, 9); rr(cr, 434, 750, 34, 36, 8); ink(cr, INK, 6)
    R = np.random.default_rng(int(t * 12)); [(ell(cr, 490 + 230 * u, 768 + 34 * u + R.uniform(-70, 70) * u, 18 + 34 * u, 16 + 30 * u), col(cr, (236, 214, 170), .75), cr.fill()) for u in np.linspace(.05, 1, 16)]; boom(cr, "¡PSSSST!", 520, 420, 150, t - .05)
def n_sacos(cr, t, d): bg(cr, OLIVE); speed(cr, t, a=.35); peon(cr, 540, 1330, 1.35, t, **CACO, walk=t * 15, expr="malo", look=(1, 0), hl=(-190, -230), hr=(190, -230)); [bolson(cr, 540 + q * 270, 1190 + 12 * math.sin(t * 15), 1.25, q * .1) for q in (-1, 1)]; boom(cr, "¡ÑACA!", 540, 370, 150, t - .1)
def n_30(cr, t, d):
    rays(cr, BRICK, light(BRICK, .1), t); ell(cr, 540, 760, 330, 330); ink(cr, BONE, 18); rr(cr, 490, 372, 100, 62, 12); ink(cr, GOLD, 9); k = ease(t / max(d - .2, .4)); cr.move_to(540, 760); cr.arc(540, 760, 290, -1.5708, -1.5708 + 3.1416 * k + .01); cr.close_path(); col(cr, RED, .55); cr.fill(); a = 3.1416 * k; line(cr, [(540, 760), (540 + 270 * math.sin(a), 760 - 270 * math.cos(a))], 17); [line(cr, [(540 + 300 * math.sin(i * .5236), 760 - 300 * math.cos(i * .5236)), (540 + 270 * math.sin(i * .5236), 760 - 270 * math.cos(i * .5236))], 9) for i in range(12)]; plate(cr, f"{int(30 * k)} S", 540, 1130, 150, 9, GOLD)
def n_400(cr, t, d): bg(cr, (72, 96, 84)); monton(cr, 540, 1320, 1000, 600, 120, 4, ease(t / .4), s=1.05); plate(cr, "400.000 $", 540, 400, 190, t - .1, GOLD)
def n_13000(cr, t, d):
    rays(cr, GOLD, light(GOLD, .2), t); [fajo(cr, 130 + (i * 173) % 860, (i * 211 + t * 1500) % 1500 - 60, 1.15, i * .7, VERDE) for i in range(16)]; plate(cr, "13.333 $", 540, 640, 230, t - .05, RED, WHITE); plate(cr, "CADA SEGUNDO", 540, 900, 120, t - .3)
def n_persigue(cr, t, d):
    calle(cr, 1060); patrulla(cr, 250, 1130, 1.1, t); toon(cr, 250, 1320, 1.05, t=t, expr="enfado", boca="habla", look=(1, 0), hl=(-120, -170), hr=(170, -390), **POLI)
    papel(cr, 760, 760, 480, 640, .03); text(cr, "¿DÓNDE ESTÁ?", 760, 500, 78, "Anton", RED, rot=.03, maxw=430); cr.save(); cr.rectangle(560, 560, 400, 470); cr.clip(); peon(cr, 760, 1190, 1.12, 0, **CACO, expr="malo", hl=(-90, -100), hr=(90, -100)); cr.restore(); cr.new_path()
def n_doce(cr, t, d): bg(cr, (120, 60, 58)); docena(cr, t, 9, (0, 0), tu=False); plate(cr, "¿CUÁL?", 540, 290, 112, t - .15, GOLD)
def n_corre(cr, t, d): bg(cr, CIELO); nubes(cr, t * 6, 280); cr.save(); cr.translate(-(t * 330) % 187 - 187, 0); arboles(cr, 1000, 9); cr.restore(); cr.rectangle(-W, 1000, 3 * W, H); ink(cr, MONTE, 10); [line(cr, [((i * 260 - t * 900) % 1400 - 160, 1120 + 90 * (i % 4)), ((i * 260 - t * 900) % 1400 - 60, 1120 + 90 * (i % 4))], 9, dark(MONTE, .75)) for i in range(9)]; peon(cr, 540, 1310, 1.2, t, **CACO, walk=t * 16, tilt=.08, expr="malo", look=(1, 0), hl=(-185, -215), hr=(185, -215)); [bolson(cr, 540 + q * 240, 1180 + 10 * math.sin(t * 16), 1.0, q * .12) for q in (-1, 1)]
def n_flotador(cr, t, d): arroyo(cr, t, 780, .5); k = back(t / .3); flotador(cr, 540, 1010 - 160 * (1 - k), 1.75 * max(k, .05), t); boom(cr, "¡TACHÁN!", 540, 420, 160, t - .2)
def n_cable(cr, t, d):
    arroyo(cr, t, 860, 1.6); yy = 830; [(cr.rectangle(q - 26, 600, 52, 330), ink(cr, WOOD, 10)) for q in (30, 1050)]; x = 470 + 26 * math.sin(t * 5)
    flotador(cr, x, 1190, 1.35, t, "detras"); peon(cr, x, 1450, 1.12, t, **CACO, piernas=False, expr="malo", look=(1, -.4), hl=(-150 + 50 * math.sin(t * 5), -598), hr=(170 - 50 * math.sin(t * 5), -598)); bolson(cr, x - 190, 1200, .8, -.1); flotador(cr, x, 1190, 1.35, t, "delante")
    for w, c in ((20, INK), (9, GREY)): line(cr, [(30, 750), (x, 782), (1050, 750)], w, c)
    plate(cr, "CABLE", 800, 620, 110, t - .7, GOLD); boom(cr, "¡HOP!", 230, 460, 120, t - .3)
def n_heli(cr, t, d): arroyo(cr, t, 1010, .5); poly(cr, [(500, 620), (180 + 160 * math.sin(t * 2.4), 1300), (620 + 160 * math.sin(t * 2.4), 1300)]); col(cr, (250, 236, 170), .5); cr.fill(); helicoptero(cr, lerp(700, 480, ease(t / 1.2)), 500, 1.3, t); boom(cr, "¡FLAP FLAP!", 700, 850, 100, t - .15, BONE, NAVY)
def n_nada(cr, t, d): arroyo(cr, t, 820, .3); flotador(cr, 540, 1050, 1.5, t); text(cr, "¿?", 540, 860, 260, "Bangers", GOLD, 15, rot=.1 * math.sin(t * 7)); plate(cr, "NI RASTRO", 540, 420, 150, t - .15, RED, WHITE)
def n_ensayo(cr, t, d):
    bg(cr, NOCHE); poly(cr, [(540, -60), (60, 1250), (1020, 1250)]); col(cr, (244, 220, 150), .4); cr.fill(); cr.rectangle(-W, 1200, 3 * W, H); ink(cr, WOOD, 10); peon(cr, 640, 1310, 1.2, t, **CACO, expr="susto", sudor=True, look=(math.sin(t * 5), 0), walk=t * 12, hl=(-170, -300), hr=(150, -300))
    with at(cr, 270, 460, 1, -.06): rr(cr, -200, -60, 400, 250, 10); ink(cr, (52, 54, 62), 10); text(cr, "ENSAYO", 0, 70, 104, "Anton", WHITE, maxw=350); cr.save(); cr.translate(-200, -70); cr.rotate(-.35 * (1 - ease((t - .3) / .1))); cr.rectangle(0, -60, 400, 60); ink(cr, BONE, 9); [(poly(cr, [(q, -60), (q + 45, -60), (q + 20, 0), (q - 25, 0)]), col(cr, INK), cr.fill()) for q in (40, 140, 240, 340)]; cr.restore()
def muelle(cr, c=PARED): bg(cr, c); ladrillos(cr, c, -60, 1130); cr.rectangle(-W, 1130, 3 * W, H); ink(cr, ASF, 10)
def disfraz(cr, x, y, s=1.0):
    with at(cr, x, y, s):
        cr.move_to(-150, 10); cr.curve_to(-170, -90, -60, -130, 0, -100); cr.curve_to(60, -130, 150, -80, 140, 10); cr.close_path(); ink(cr, (24, 24, 30), 9); [line(cr, [(q, -80), (q - 14, 0)], 6, (74, 74, 86)) for q in (-90, -40, 20, 80)]
        with at(cr, 190, 60, .95, .2): hat(cr, "gorra", (58, 60, 68))
        cr.save(); cr.translate(-230, 0); cr.rotate(-.3); rr(cr, -40, -120, 60, 130, 12); ink(cr, RED, 8); cr.restore()
def n_disfraz(cr, t, d): muelle(cr); contenedor(cr, 400, 1200, 1.25); disfraz(cr, 640, 1250, 1.15); flecha(cr, (900, 760), (720, 1080), ease((t - .1) / .3), RED, 36, -.15); boom(cr, "¡OLVIDADO!", 540, 470, 135, t - .3)
def n_vuelve(cr, t, d): muelle(cr); contenedor(cr, 70, 1190, .95); auto(cr, 700, 1180, 1.4, GREY, t * 0); disfraz(cr, 700, 1290, .8); peon(cr, 800, 1330, 1.0, t, False, pelo=(92, 62, 44), expr="susto", look=(-1, 0), hl=(-150, -140), hr=(110, -160), delante=None); toon(cr, 230, 1320, 1.15, t=t, expr="normal", look=(1, 0), hl=(-105, -160), hr=(105, -160), **TESTIGO); boom(cr, "¡TE VI!", 300, 480, 140, t - .9)
def n_matricula(cr, t, d):
    rays(cr, OLIVE, light(OLIVE, .1), t); rr(cr, 190, 270, 700, 300, 30); ink(cr, WHITE, 14); text(cr, "WASHINGTON", 540, 325, 58, "Anton", RED); text(cr, "¡TE PILLÉ!", 540, 450, 150, "Anton", NAVY, maxw=620)
    toon(cr, 390, 1320, 1.15, t=t, expr="malo", look=(.5, .3), hl=(-30, -230), hr=(150 + 14 * math.sin(t * 20), -300), **TESTIGO); papel(cr, 640, 960, 250, 300, .06, int(1 + t * 4) if t < 1 else 5); line(cr, [(600 + 14 * math.sin(t * 20), 930), (680 + 14 * math.sin(t * 20), 830)], 24); line(cr, [(600 + 14 * math.sin(t * 20), 930), (680 + 14 * math.sin(t * 20), 830)], 12, GOLD)
def n_mujer(cr, t, d): calle(cr, 1090); auto(cr, 520, 1180, 1.75, GREY); toon(cr, 800, 1330, 1.15, t=t, expr="enfado", look=(-1, 0), hl=(-130, -190), hr=(150, -390), traje="vestido", ropa=(150, 60, 92), pelo=(196, 160, 90)); toon(cr, 230, 1330, 1.05, t=t, traje="liso", ropa=AZUL, pelo=(92, 62, 44), expr="susto", sudor=True, look=(1, 0), hl=(-150, -330), hr=(150, -330)); bubble(cr, "¡¿MI COCHE?!", 600, 470, 120, t - .3, (150, 220))
def n_botella(cr, t, d):
    rays(cr, NAVY, light(NAVY, .13), t); toon(cr, 250, 1320, 1.15, t=t, expr="malo", look=(1, 0), hl=(-110, -170), hr=(190, -400), ropa=(44, 48, 60), pelo=(48, 34, 28)); botella(cr, 640, 1080, 1.75, .06 * math.sin(t * 5)); plate(cr, "FBI", 250, 450, 130, t - .05, GOLD)
    for i in range(12): y = 420 + 62 * i; a = 78 * math.sin(i * .75 + t * 4); line(cr, [(915 - a, y), (915 + a, y)], 9, BONE); [(ell(cr, 915 + q * a, y, 19, 19), ink(cr, c, 6)) for q, c in ((-1, RED), (1, TEAL))]
    stamp(cr, "COINCIDE", 620, 660, 125, t - .75)
def n_carcel(cr, t, d): room(cr, (104, 106, 112), (84, 82, 80), 1190, False); toon(cr, 540, 1310, 1.35, t=t, traje="preso", pelo=(92, 62, 44), expr="triste", look=(0, 0), hl=(-150, -330), hr=(150, -330)); rejas(cr, 0, 1080, -80, 1300, 6); plate(cr, "ANTHONY CURCIO", 540, 370, 110, t - .1); plate(cr, "6 AÑOS", 540, 1130, 150, t - .5, RED, WHITE)
def n_curro(cr, t, d): calle(cr); a = .35 * math.sin(t * 9); peon(cr, 400, 1310, 1.25, t, **TU, expr="triste", sudor=True, look=(.6, .3), hl=(60, -250), hr=(170, -200)); pala(cr, 620, 1130, 1.6, -.3 + a * .5); n = int(28.5 * t * 9); plate(cr, f"{n * 100:,} $".replace(",", "."), 540, 420, 170, t - .1, GOLD); [billete(cr, 860 + 30 * (-1) ** i, 1290 - 26 * i, .85, .1 * (-1) ** i, VERDE, "$") for i in range(min(9, int(t * 6)))]
def n_siete(cr, t, d):
    bg(cr, (72, 80, 96)); dots(cr, INK, .2, 300, 1500)
    for x, a, b, c, q in ((272, "6,7", "TRABAJANDO", OLIVE, 0), (808, "6", "EN LA CÁRCEL", RED, .45)):
        if t >= q:
            with at(cr, x, 760, back((t - q) / .2), .03 if q else -.03): papel(cr, 0, 0, 440, 600); cr.rectangle(-220, -300, 440, 120); ink(cr, c, 9); text(cr, "AÑOS", 0, -240, 86, "Anton", WHITE); text(cr, a, 0, 20, 270, "Anton", INK, maxw=390); text(cr, b, 0, 235, 74, "Anton", c, maxw=400)
    text(cr, "VS", 540, 760, 74, "Bangers", GOLD, 12)
def n_escondido(cr, t, d): calle(cr, 640); docena(cr, t, 9, (.3 * math.sin(t), 0), tu=False, caco=True); k = ease((t - .5) / .5); cr.save(); spot(cr, 670, 830, lerp(1300, 150, k), lerp(1500, 215, k), .72 * k); cr.restore(); tag(cr, "ÉL", 670, 500, t - 1.0)
def n_cazo(cr, t, d): rays(cr, GOLD, light(GOLD, .2), t); toon(cr, 540, 1330, 1.3, t=t, expr="feliz", look=(0, 0), hl=(-150, -330), hr=(170, -400), **TESTIGO); papel(cr, 780, 770, 210, 230, .08, 4); boom(cr, "¡CAZADO!", 540, 370, 150, t - .3, RED, INK)
def n_sus(cr, t, d): rays(cr, TEAL, light(TEAL, .14), t); ladron(cr, 400, 1330, 1.35, t=t, look=(.4, 0), hl=(-130, -190), hr=(230, -330)); rr(cr, 620, 730, 400, 130, 24); ink(cr, RED, 11); text(cr, "SUSCRÍBETE", 820, 796, 80, "Anton", WHITE, maxw=350, scale=1 + .04 * math.sin(t * 9))
def n_limon(cr, t, d):
    room(cr, (120, 112, 134), (92, 82, 88), 1190); cr.push_group(); toon(cr, 450, 1330, 1.35, t=t, expr="feliz", look=(.5, -.3), hl=(-140, -200), hr=(200, -420), traje="liso", ropa=BRICK); cr.pop_group_to_source(); cr.paint_with_alpha(.72 + .28 * math.sin(t * 7)); limon(cr, 790, 690, 1.0, .5 + .1 * math.sin(t * 8)); [(ell(cr, 760 - 70 * i, 830 + (t * 420 + 130 * i) % 330, 13, 21), ink(cr, (240, 224, 130), 6)) for i in range(3)]; text(cr, "¿?", 540, 400, 200, "Bangers", GOLD, 13)
def n_ganga(cr, t, d): bg(cr, (124, 100, 74)); dots(cr, INK, .2, 300, 1500); cartel(cr, 690, 600, .95, .04, "500 $\nLA HORA", 170); toon(cr, 270, 1320, 1.2, t=t, traje="liso", ropa=AZUL, expr="feliz", look=(.8, -.5), hl=(-120, -170), hr=(170, -400), **TU); text(cr, "♥", 270, 560, 130, "DejaVu Sans", RED, 9, scale=1 + .1 * math.sin(t * 9))

PLANOS = {
    "anuncio0": [(None, n_hook, "boom"), ("Veintiocho", n_sueldo, "papel ding@.3"), ("Uniforme", n_igual, "whoosh pop@.1 sello@.6")],
    "mapa": [(None, n_mapa, "whoosh pop@.4 sello@1.2"), ("Te", n_cita, "whoosh")],
    "docena": [(None, n_ropa, "pop@.1 pop@.9 pop@1.75"), ("Llegas", n_docena, "pop pop@.15 pop@.3 pop@.45 boing@.75")],
    "jefe": [(None, n_jefe, "tictac"), ("Pero", n_quietos, "papel sello@.2")],
    "golpe": [(None, n_furgo, "whoosh"), ("rocía", n_spray, "flash whoosh@.2"), ("agarra", n_sacos, "boom")],
    "cuentas": [(None, n_30, "tictac"), ("Cuatrocientos", n_400, "papel ding@.15"), ("Trece", n_13000, "ding sello@.3")],
    "quien": [(None, n_persigue, "whoosh pop@.2"), ("Hay", n_doce, "boing")],
    "arroyo": [(None, n_corre, "whoosh"), ("flotador", n_flotador, "boing boom@.2")],
    "cable": [(None, n_cable, "whoosh toc@.3 pop@.7")],
    "nada": [(None, n_heli, "whoosh toc@.2"), ("Nada", n_nada, "nota sello@.15")],
    "giro": [(None, n_ensayo, "clac@.3 riser"), ("disfraz", n_disfraz, "boom@.3")],
    "testigo": [(None, n_vuelve, "whoosh boom@.9"), ("apuntó", n_matricula, "ding papel@.2")],
    "coche": [(None, n_mujer, "pop boing@.3")],
    "botella": [(None, n_botella, "whoosh sello@.75")],
    "carcel": [(None, n_carcel, "clac sello@.5"), ("sueldo", n_curro, "toc pop@.4"), ("siete", n_siete, "ding sello@.45")],
    "ironia": [(None, n_escondido, "whoosh pop@1"), ("Lo", n_cazo, "ding boom@.3")],
    "sigue": [(None, n_sus, "pop ding@.2"), ("invisible", n_limon, "nota pop@.2")],
    "bucle": [(None, n_ganga, "papel ding@.2"), ("demasiado", n_hook, "boom")],
}
