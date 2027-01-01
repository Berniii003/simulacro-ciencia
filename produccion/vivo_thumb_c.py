"""Miniaturas «una sola escena» (30/12/2026): se entienden en un segundo sin leer el título. Aprobadas por el dueño el 30/12/2026; las de antes quedan en videos/*_thumb_anterior*.jpg.
uso: python3 vivo_thumb_c.py [función…]"""
import os, sys
if __name__ == "__main__": os.environ["FORMAT"] = "16:9"
from vivo_thumb import *

def agua(cr, y, c0, c1):
    g = cairo.LinearGradient(0, y, 0, 1080); g.add_color_stop_rgb(0, *[v / 255 for v in c0]); g.add_color_stop_rgb(1, *[v / 255 for v in c1])
    cr.move_to(-20, y); [cr.line_to(x, y + 13 * math.sin(x / 95)) for x in range(0, 1941, 20)]; cr.line_to(1940, 1100); cr.line_to(-20, 1100); cr.close_path(); cr.set_source(g); cr.fill_preserve(); col(cr, BLANCO, .95); cr.set_line_width(12); cr.stroke()

def naufrago_c(cr):
    """Día 43: la balsa rajada, tú dentro y un tiburón enorme justo debajo."""
    import lg_naufrago as m
    m.cielo(cr, "dia", 600); halo(cr, 1330, 260, 620, (255, 240, 170), .7)
    m.balsa(cr, 1370, 565, .8, 0, -.07, True, lambda c: m.yo(c, 0, "panico", (-.4, .9), x=0, y=150, e=1.12, mi=(-215, -480), md=(215, -480)))
    agua(cr, 585, (40, 190, 230), (10, 30, 110))
    m.tiburon(cr, 900, 850, 2.05, 0, 1, "picaro")
    m.burbujas(cr, 1700, 900, .3, 8, 1.7)
    rotulo(cr, "DÍA 43", 470, 230, 270, "cuerpo", -.04, maxw=820)
    return "CUERPO_L3_naufrago_thumb"

def espacio_c(cr):
    """Los dos gemelos: Mark, el que se quedó, y Scott tras 340 días, con las piernas hinchadas."""
    import lg_espacio as m
    capa(cr, comedor, 830)
    cr.save(); poli(cr, [(1000, -20), (1940, -20), (1940, 1100), (880, 1100)]); cr.clip(); capa(cr, espacio, (30, 12, 100), (130, 40, 190), (255, 110, 160), 31); halo(cr, 1430, 560, 700, (255, 90, 90), .6); cr.restore()
    linea(cr, [(1000, -20), (880, 1100)], 34, BLANCO)
    m.gemelo_(cr, 450, 890, 1.08, 0, "duda", (.9, 0), mi=(-150, -230), md=(150, -230))
    X, Y, E_ = 1440, 890, 1.08
    m.cabezon(cr, X, Y, E_, 1.22, "panico", (-.2, .9), 0, mi=(-200, -190), md=(200, -190), pi=(-105, 0), pd=(105, 0))
    m.globos_piernas(cr, X, Y, E_, .85, 96); gotas(cr, X, 90, n=5, e=1.6)
    rotulo(cr, "EN LA TIERRA", 440, 985, 120, "cuerpo", -.03, maxw=640); rotulo(cr, "340 DÍAS", 1450, 985, 150, "cuerpo", .02, maxw=840)
    return "CUERPO_L2_espacio_thumb"

def extremos_c(cr):
    """Jean Hilliard: congelada en la nieve, dura como una tabla… y los médicos que no se lo creen."""
    import lg_extremos as m
    capa(cr, nieve, 800); halo(cr, 900, 640, 800, (160, 225, 255), .8); m.puerta_casa(cr, 1650, 850, .95, .3, (40, 170, 190))
    persona(cr, 1500, 1010, 1.2, "panico", (-.9, .4), 0, peinado="corto", pelo=(70, 50, 40), ropa=(200, 60, 50), barba=True, mi=(-190, -480), md=(190, -480), gi="abierta", gd="abierta", sombra_=False)
    with en(cr, 180, 900, 1.62, 0):
        persona(cr, 0, 0, 1, "susto", (.3, -.6), 0, peinado="largo", pelo=(150, 190, 235), ropa=(120, 150, 235), piel=(170, 215, 250), incl=1.57, cad=(200, -60), pi=(-60, -30), pd=(-60, 0), mi=(380, -40), md=(380, -10), sombra_=False)
    m.nevada(cr, .4, 60, 120)
    rotulo(cr, "¡ESTÁ VIVA!", 720, 250, 230, "cuerpo", -.04, maxw=1180); flecha(cr, 620, 390, 690, 600, .25, 64, AMARILLO)
    return "CUERPO_L1_extremos_thumb"

def neutrones_c(cr):
    """Lo que pesas allí: el astronauta aplastado bajo una montaña de pirámides."""
    import lg_neutrones as n
    capa(cr, suelo_neutrones, 880); halo(cr, 1080, 420, 800, (150, 230, 255), .8)
    m = 0
    for j, f in enumerate((4, 3, 2, 1)):
        for i in range(f): m += 1; n.piramide(cr, 1090 + (i - (f - 1) / 2) * 345, 800 - 196 * j, 430, ((240, 186, 90), (255, 206, 110), (226, 160, 80))[m % 3])
    grietas(cr, 1090, 960, 700, 13, 6, 1)
    with en(cr, 1090, 985, 1, 0):
        cr.scale(2.5, .72); n.astro(cr, 0, 0, .62, "panico", (-.2, .4), 0, mi=(-190, -60), md=(190, -60), cad=(0, -120), sombra_=False)
    rotulo(cr, "TU PESO", 430, 250, 230, "simulacro", -.04, maxw=780); flecha(cr, 330, 400, 640, 620, -.25, 64, AMARILLO)
    rotulo(cr, "SIM 10", 1740, 92, 74, "simulacro", .02); return "SIMULACRO_L3_neutrones_thumbC"

def neutrones_plano(cr):
    """Tú en casa y tú allí: de pie a la izquierda, una capa finísima a la derecha."""
    import lg_neutrones as n
    capa(cr, comedor, 830); cr.save(); poli(cr, [(860, -20), (1940, -20), (1940, 1100), (740, 1100)]); cr.clip(); capa(cr, suelo_neutrones, 800); halo(cr, 1360, 760, 620, (150, 230, 255), .8); grietas(cr, 1350, 880, 560, 13, 6, 1); cr.restore()
    linea(cr, [(860, -20), (740, 1100)], 34, BLANCO)
    n.astro(cr, 400, 900, 1.12, "feliz", (.9, .2), 0, mi=(-150, -230), md=(150, -230), sombra_=False)
    X, Y = 1350, 880
    elipse(cr, X, Y, 500, 92); vol(cr, (245, 248, 255), 16, d=.1); elipse(cr, X, Y - 16, 330, 56); vol(cr, (255, 132, 20), 11); elipse(cr, X, Y - 30, 215, 42); vol(cr, (255, 200, 30), 11)
    [(elipse(cr, X + q * 470, Y + 34, 86, 30), vol(cr, (255, 132, 20), 10)) for q in (-1, 1)]; ojos(cr, X, Y - 96, 74, "panico", (-.7, -.2), 0, (255, 200, 30))
    rotulo(cr, "EN CASA", 370, 990, 125, "simulacro", -.03, maxw=620); rotulo(cr, "ALLÍ", 1270, 400, 260, "simulacro", .03, maxw=760); rotulo(cr, "SIM 10", 1740, 92, 74, "simulacro", .02)
    return "SIMULACRO_L3_neutrones_opA"
def neutrones_madrid(cr):
    """Del tamaño de Madrid y con más masa que el Sol: la estrella encima de la ciudad."""
    import lg_neutrones as n
    capa(cr, n.madrid, 900); X, Y = 1130, 430; halo(cr, X, Y, 760, (150, 230, 255), .9)
    n.estrella(cr, X, Y, 390, 0, "enfado", ang=-.9, mira=(-.5, .6)); 
    n.astro(cr, 330, 1040, 1.0, "panico", (.8, -.6), 0, mi=(-215, -500), md=(215, -500), sombra_=False)
    rotulo(cr, "PESA MÁS QUE EL SOL", 1200, 970, 120, "simulacro", -.02, maxw=1320); rotulo(cr, "SIM 10", 1740, 92, 74, "simulacro", .02)
    return "SIMULACRO_L3_neutrones_opB"
def neutrones_terron(cr):
    """Un terrón de estrella hunde la balanza y levanta una montaña entera."""
    import lg_neutrones as n
    capa(cr, pueblo_blanco, 860); X = 900; a, b = (X - 520, 620), (X + 560, 330)
    poli(cr, [(X - 110, 1040), (X + 20, 480), (X + 150, 1040)]); vol(cr, MORADO, 14); linea(cr, [a, b], 60); linea(cr, [a, b], 34, AMARILLO)
    for x, y in (a, b): linea(cr, [(x, y), (x - 170, y + 220)], 11); linea(cr, [(x, y), (x + 170, y + 220)], 11); suave(cr, [(x - 250, y + 220), (x + 250, y + 220), (x + 160, y + 310), (x - 160, y + 310)]); vol(cr, METAL, 13)
    n.terron_(cr, a[0], a[1] + 112, 1.12, 0, "chulo")
    x, y = b[0], b[1] + 226; n.pico(cr, x, y, 470, (120, 180, 130)); ojos(cr, x, y - 170, 44, "susto", (-.8, .3), 0, (120, 180, 130)); boca(cr, x, y - 78, 36, "susto", 0)
    rotulo(cr, "PESA MÁS", 470, 190, 200, "simulacro", -.04, maxw=860); flecha(cr, 210, 330, 300, 620, -.3, 62, AMARILLO); rotulo(cr, "SIM 10", 1740, 1000, 74, "simulacro", .02)
    return "SIMULACRO_L3_neutrones_opC"
def fines_c(cr):
    """La tercera forma: un estallido de rayos gamma le da de lleno a la Tierra. Llega a la velocidad de la luz: no avisa."""
    from lg_cinco_fines import tierra_c, estrella_c
    capa(cr, espacio, (20, 8, 70), (90, 30, 160), (220, 70, 150), 31)
    X, Y = 1330, 610
    for w, c, a in ((300, (190, 120, 255), .5), (190, (225, 190, 255), .75), (90, (255, 255, 245), 1)): poli(cr, [(120, 190 - w * .1), (X + 40, Y - w), (X - 90, Y + w), (100, 200 + w * .1)]); col(cr, c, a); cr.fill()
    estrella_c(cr, 130, 190, 80, (255, 235, 150), 0, "enfado"); halo(cr, 130, 190, 330, (255, 240, 220), .9)
    tierra_c(cr, X, Y, 400, 0, "panico", (-.8, -.5), atm=1); halo(cr, X - 330, Y - 190, 330, (255, 255, 240), 1)
    rotulo(cr, "SIN AVISO", 560, 880, 230, "simulacro", -.04, maxw=980); rotulo(cr, "SIM 09", 1740, 92, 74, "simulacro", .02)
    return "SIMULACRO_L2_cinco_fines_thumb"
def titanic_c():
    """El Titanic hundiéndose de proa y tú, abajo, en la popa de tercera clase. Dibujo del propio vídeo (lg_titanic.py), sin personajes VIVO."""
    import lg_titanic as L
    s, cr = L.begin(.75); L.stars(cr, 0, 1)
    L.titanic(cr, 1010, 640, 1.32, 0, .35, .2, 1, smoke=False); L.sea(cr, 720, 0, .75)
    L.lifeboat(cr, 330, 850, 1.7, 5, 12, .1, lantern=True); fr = cv2.resize(L.finish(s, .1), (W, H))
    fr = np.clip(fr.astype(np.float32) * 1.35 + np.array([78, 14, -14], np.float32), 0, 255).astype(np.uint8)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); np.ndarray((H, W, 4), np.uint8, s.get_data())[:] = np.dstack([fr, np.full((H, W), 255, np.uint8)]); s.mark_dirty(); cr = cairo.Context(s)
    rotulo(cr, "ESTÁS AQUÍ", 1330, 170, 190, "billete", -.03, maxw=1000); flecha(cr, 900, 270, 560, 440, .3, 74, AMARILLO)
    s.flush(); return cv2.resize(np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy(), (1280, 720), interpolation=cv2.INTER_AREA)
def shackleton_c(cr):
    """L5: el hielo mastica el Endurance con dientes enormes y tú sales corriendo."""
    import lg_shackleton as m
    capa(cr, banquisa, 560, "ocaso"); X, Y = 800, 660; halo(cr, X, 420, 760, (255, 236, 170), .8)
    for x, h, w, r in ((250, 700, 170, .2), (560, 790, 170, .08), (900, 720, 170, 0), (1230, 640, 160, -.12)): m.diente(cr, x, 1100, h, w, r, (150, 200, 246))
    with en(cr, X, Y, 1.32, .2, -1): m.barco(cr, 0, 0, 1, 0, 1, False, band=False)
    with en(cr, X, Y, 1.32, .2): ojos(cr, -300, -46, 92, "panico", (.6, .5), 0, m.NEGRO, ceja=BLANCO); boca(cr, -310, 78, 66, "panico", 0)
    for x, h, w, r in ((90, 420, 140, .16), (300, 300, 125, .05), (510, 270, 125, .02), (720, 300, 130, 0), (940, 370, 130, -.03), (1160, 440, 130, -.08), (1370, 380, 130, -.16)): m.diente(cr, x, 1080, h, w, r, (206, 238, 255))
    tique(cr, 1660, 1060, 1.08, "panico", (-.9, -.2), 0, mi=(-200, -500), md=(190, -500), sombra_=False); gotas(cr, 1650, 380, n=4, e=1.6)
    rotulo(cr, "497 DÍAS", 1400, 170, 220, "billete", .03, maxw=900)
    return "BILLETE_L5_shackleton_thumb"
TODAS_C = [shackleton_c, naufrago_c, espacio_c, extremos_c, neutrones_c, neutrones_plano, neutrones_madrid, neutrones_terron, fines_c]
if __name__ == "__main__":
    [guarda(f) for f in TODAS_C if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]]
    if len(sys.argv) < 2 or "titanic_c" in sys.argv: idiomas(titanic_c, SAL + "BILLETE_L2_titanic_thumb.jpg")
