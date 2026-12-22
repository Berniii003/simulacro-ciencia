"""Escenarios de VIVO: cada uno se dibuja UNA vez y se pega con capa(cr, fn, ...) → tres planos (lejos desenfocado, medio, suelo) que se mueven a distinta velocidad.
Todos admiten vertical y horizontal: y = línea del suelo. Añade aquí los escenarios nuevos que puedan servir otra vez."""
from vivo import *

def nube(cr, x, y, e=1.0, c=BLANCO, w=0):
    with en(cr, x, y, e):
        for cc, dy in ((mez(c, (120, 150, 235), .4), 12), (c, 0)):
            for a, b, q in ((-110, 6, 44), (-52, -26, 62), (24, -40, 74), (92, -4, 54), (140, 14, 34)): elipse(cr, a, b + dy, q, q * .86); plano(cr, cc)
            caja(cr, -150, 0 + dy, 320, 46, 23); plano(cr, cc)
def planeta(cr, x, y, r, c, anillo=None, bandas=()):
    halo(cr, x, y, r * 1.5, c, .5)
    if anillo:
        with en(cr, x, y, 1, -.32): elipse(cr, 0, 0, r * 1.95, r * .52); col(cr, INK); cr.set_line_width(r * .34); cr.stroke(); elipse(cr, 0, 0, r * 1.95, r * .52); col(cr, anillo); cr.set_line_width(r * .25); cr.stroke(); elipse(cr, 0, 0, r * 1.98, r * .54); col(cr, cla(anillo, .6)); cr.set_line_width(r * .06); cr.stroke()
    elipse(cr, x, y, r, r); vol(cr, c, max(6, r * .05), d=.2); cr.save(); elipse(cr, x, y, r * .96, r * .96); cr.clip(); cr.translate(x, y); cr.rotate(-.32)
    for q, g, cc in bandas: cr.rectangle(-2 * r, q * r, 4 * r, g * r); plano(cr, cc, 0, .55)
    cr.restore()
    if anillo:
        with en(cr, x, y, 1, -.32): elipse(cr, 0, 0, r * 1.95, r * .52, .06, TAU / 2 - .06); col(cr, INK); cr.set_line_width(r * .34); cr.stroke(); elipse(cr, 0, 0, r * 1.95, r * .52, .02, TAU / 2 - .02); col(cr, anillo); cr.set_line_width(r * .25); cr.stroke(); elipse(cr, 0, 0, r * 1.98, r * .54, .02, TAU / 2 - .02); col(cr, cla(anillo, .6)); cr.set_line_width(r * .06); cr.stroke()

# ---------- SIMULACRO ----------
def espacio(cr, c0=(36, 14, 110), c1=(150, 40, 190), c2=(255, 110, 160), semilla=3):
    grad(cr, 0, H, c0, c1, c2); g = np.random.default_rng(semilla)
    for i in range(16): halo(cr, g.random() * W, g.random() * H, 200 + 420 * g.random(), ((90, 70, 255), (255, 80, 190), (60, 200, 255))[i % 3], .28)
    for i in range(240): r = 1.5 + 5 * g.random() ** 4; elipse(cr, g.uniform(-.1, 1.1) * W, g.uniform(-.1, 1.1) * H, r, r); plano(cr, (255, 250, 220), 0, .5 + .5 * g.random())
    for i in range(14):
        x, y, r = g.random() * W, g.random() * H * .8, 14 + 22 * g.random(); cr.move_to(x, y - r)
        for k in range(4): a = -TAU / 4 + (k + 1) * TAU / 4; m = a - TAU / 8; cr.curve_to(x + math.cos(m) * r * .12, y + math.sin(m) * r * .12, x + math.cos(m) * r * .12, y + math.sin(m) * r * .12, x + math.cos(a) * r, y + math.sin(a) * r)
        plano(cr, BLANCO)
def roca(cr, x, y, r, c=(150, 110, 200), semilla=1):
    g = np.random.default_rng(semilla); suave(cr, [(x + math.cos(TAU * i / 11) * r * g.uniform(.82, 1.1), y + math.sin(TAU * i / 11) * r * g.uniform(.7, .95)) for i in range(11)]); vol(cr, c, 9, d=.2)
    for i in range(4): a, q = g.random() * TAU, g.random() * r * .55; k = r * g.uniform(.1, .2); elipse(cr, x + math.cos(a) * q, y + math.sin(a) * q * .8, k, k * .8); vol(cr, osc(c, .3), 5, som=0)
def suelo_lunar(cr, y=None, c=(178, 150, 232), semilla=4):
    y = y or H * .74; g = np.random.default_rng(semilla)
    for q, dy, a in ((.45, -70, 90), (.22, -26, 50)): suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 9, y + dy - a * g.random()) for i in range(10)] + [(2 * W, 2 * H)]); vol(cr, osc(c, q), 9, d=.03)
    suave(cr, [(-W, 2.4 * H), (-.6 * W, y + 30), (0, y + 8), (W * .5, y - 8), (W, y + 14), (1.6 * W, y + 30), (2 * W, 2.4 * H)]); vol(cr, c, 10, d=.02, som=.2)
    for i in range(13): f = g.random() ** 1.4; yy = y + 50 + f * (H * 1.1 - y); r = 34 + 100 * f; x = g.uniform(-.05, 1.05) * W; elipse(cr, x, yy, r, r * .3); vol(cr, osc(c, .28), 7, som=0, luz=0, brillo=False); elipse(cr, x + r * .08, yy + r * .07, r * .8, r * .2); plano(cr, osc(c, .48))
    for i in range(16): f = g.random(); roca(cr, g.random() * W, y + 40 + f * (H - y), 10 + 26 * f, osc(c, .15), i)

# ---------- CUERPO EN JAQUE ----------
def dormitorio(cr, y=None, noche=True, pared=(56, 84, 214)):
    y = y or H * .72; grad(cr, 0, y, mez(pared, (20, 10, 90), .5), pared, mez(pared, (220, 90, 220), .45))
    for i in range(-2, int(W / 110) + 3): cr.rectangle(i * 110, -H, 50, y + H); plano(cr, BLANCO, 0, .05)
    u = min(W, H) / 1080; vx, vy = W * .15, y - 640 * u; vw, vh = 300 * u, 380 * u     # ventana con luna
    caja(cr, vx - vw / 2 - 22, vy - 22, vw + 44, vh + 44, 14); vol(cr, (255, 236, 214), 9); caja(cr, vx - vw / 2, vy, vw, vh, 8); plano(cr, (24, 16, 92) if noche else CIELO, 7); cr.save(); caja(cr, vx - vw / 2, vy, vw, vh, 8); cr.clip()
    halo(cr, vx + 40, vy + 110, 230 * u, (255, 240, 170), .8); elipse(cr, vx + 40, vy + 110, 62 * u, 62 * u); vol(cr, (255, 240, 180), 6)
    for i in range(12): elipse(cr, vx - vw / 2 + (i * 83) % vw, vy + (i * 57) % vh, 4, 4); plano(cr, BLANCO)
    for i in range(5): cr.rectangle(vx - vw / 2 + i * vw / 5, vy + vh - (70 + (i * 67) % 90) * u, vw / 5, 400); plano(cr, (60, 34, 130), 5)
    cr.restore(); linea(cr, [(vx, vy), (vx, vy + vh)], 22); linea(cr, [(vx, vy), (vx, vy + vh)], 10, (255, 236, 214)); linea(cr, [(vx - vw / 2, vy + vh * .5), (vx + vw / 2, vy + vh * .5)], 22); linea(cr, [(vx - vw / 2, vy + vh * .5), (vx + vw / 2, vy + vh * .5)], 10, (255, 236, 214))
    for sg in (-1, 1): cr.move_to(vx + sg * (vw / 2 + 70 * u), vy - 50); cr.line_to(vx + sg * 40 * u, vy - 50); cr.curve_to(vx + sg * 60 * u, vy + vh * .5, vx + sg * (vw / 2 - 10), vy + vh * .7, vx + sg * (vw / 2 + 4), vy + vh + 50); cr.line_to(vx + sg * (vw / 2 + 80 * u), vy + vh + 50); cr.close_path(); vol(cr, (255, 80, 110), 9)
    linea(cr, [(vx - vw * .85, vy - 52), (vx + vw * .85, vy - 52)], 28); linea(cr, [(vx - vw * .85, vy - 52), (vx + vw * .85, vy - 52)], 14, AMARILLO)
    for i, (px, py, c) in enumerate(((.60, 600, (40, 200, 190)), (.80, 660, (255, 170, 40)))):      # láminas
        with en(cr, W * px, y - py * u, u, (-.04, .05)[i]): caja(cr, -95, -120, 190, 240, 10); vol(cr, BLANCO, 9); caja(cr, -76, -101, 152, 202, 6); vol(cr, c, 6); corazon(cr, 0, 6, .8, "feliz") if i == 0 else (elipse(cr, 0, -4, 52, 52), vol(cr, (255, 130, 120), 7), ojos(cr, 0, -14, 17, "feliz"), boca(cr, 0, 20, 18, "feliz"))
    cr.rectangle(-W, y - 40 * u, 3 * W, 42 * u); vol(cr, (255, 236, 214), 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (206, 116, 66), 9, som=0, brillo=False)
    for i in range(-9, 10): linea(cr, [(W / 2 + i * 130, y + 4), (W / 2 + i * 330, H * 1.2)], 6, osc((206, 116, 66), .4), .8)
    elipse(cr, W * .5, y + (H - y) * .55, W * .42, (H - y) * .34); vol(cr, (40, 190, 190), 9, d=.03); elipse(cr, W * .5, y + (H - y) * .55, W * .35, (H - y) * .25); col(cr, BLANCO); cr.set_line_width(10); cr.stroke()
def dentro_cuerpo(cr, c=(214, 40, 84), semilla=5):
    """Interior del cuerpo: túnel carnoso y luminoso, limpio (nada gore)."""
    grad(cr, 0, H, osc(c, .55), c, osc(c, .4)); g = np.random.default_rng(semilla); X, Y, R = W / 2, H * .45, math.hypot(W, H) * .62
    for i in range(7):
        r = R * (1 - i / 7.6); suave(cr, [(X + math.cos(TAU * k / 14) * r * g.uniform(.93, 1.07), Y + math.sin(TAU * k / 14) * r * g.uniform(.93, 1.07)) for k in range(14)]); vol(cr, mez(osc(c, .45), (255, 150, 130), i / 6.5), 9, d=.03, som=.3)
    halo(cr, X, Y, R * .7, (255, 240, 190), .85)

# ---------- BILLETE SOLO IDA ----------
def cielo_mar(cr, y=None, momento="ocaso"):
    y = y or H * .5; C = {"ocaso": ((70, 60, 190), (255, 110, 110), (255, 214, 110)), "dia": ((30, 130, 245), (90, 200, 255), (214, 246, 255)), "noche": ((8, 14, 74), (22, 60, 150), (40, 150, 200))}[momento]
    grad(cr, 0, y, *C); g = np.random.default_rng(6)
    if momento == "noche": [(elipse(cr, g.random() * W, g.random() * y * .95, *(2 * (1.5 + 3 * g.random() ** 3,))), plano(cr, (255, 250, 220), 0, .9)) for _ in range(170)]
    else: s = W * .7; rayos(cr, s, y - 60, BLANCO, .12, 18); halo(cr, s, y - 60, 520, (255, 246, 190), 1); elipse(cr, s, y - 60, 96, 96); plano(cr, (255, 250, 214)); [nube(cr, W * q, y * r, e, cla(C[1], .55)) for q, r, e in ((.12, .35, 1.3), (.5, .2, .9), (.92, .42, 1.5), (.33, .68, .8))]
    cr.rectangle(-W, y, 3 * W, 3 * H); m = {"ocaso": (40, 110, 180), "dia": (20, 150, 220), "noche": (14, 60, 130)}[momento]; vol(cr, m, 0, som=0, brillo=False)
    for i in range(70): f = g.random(); yy = y + 8 + f * f * (H * 1.1 - y); l = 20 + 130 * f; x = g.uniform(-.1, 1.1) * W; linea(cr, [(x, yy), (x + l, yy)], 3 + 6 * f, cla(m, .5) if i % 3 else C[2], .55)
def cubierta(cr, y=None):
    """Cubierta de madera de un barco de vela, con borda, barriles y jarcias."""
    y = y or H * .68; M2 = (214, 134, 66)
    for i in range(-1, int(W / 96) + 2): caja(cr, i * 96 + 20, y - 128, 34, 136, 12); vol(cr, osc(M2, .12), 7)
    cr.rectangle(-W, y - 156, 3 * W, 40); vol(cr, cla(M2, .1), 9, som=.2); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, M2, 9, som=0, brillo=False); g = np.random.default_rng(2)
    for i in range(-10, 11): linea(cr, [(W / 2 + i * 110, y + 4), (W / 2 + i * 300, H * 1.2)], 6, osc(M2, .45), .8)
    for i in range(16): f = g.random(); x = W / 2 + (g.integers(-8, 8) + .5) * lerp(110, 300, f); linea(cr, [(x - 40, y + 20 + f * (H - y)), (x + 40, y + 20 + f * (H - y))], 5, osc(M2, .45), .7)
def barril(cr, x, y, e=1.0, c=(186, 104, 48)):
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 110); cr.move_to(-62, 0); cr.curve_to(-92, -60, -92, -130, -62, -190); cr.line_to(62, -190); cr.curve_to(92, -130, 92, -60, 62, 0); cr.close_path(); vol(cr, c, 9); [linea(cr, [(q, -182), (q * 1.4, -95), (q, -8)], 4, osc(c, .5), curva=True) for q in (-34, 0, 34)]
        for yy, w in ((-152, 79), (-46, 80)): caja(cr, -w, yy, 2 * w, 24, 6); vol(cr, METAL, 6)
        elipse(cr, 0, -190, 62, 16); vol(cr, osc(c, .25), 8)

# ---------- GOLPE MAESTRO ----------
def museo(cr, y=None, pared=(150, 30, 66)):
    """Sala de museo de noche: cuadros con foco, zócalo dorado y suelo de damas."""
    y = y or H * .72; grad(cr, 0, y, osc(pared, .6), pared, cla(pared, .1)); u = min(W, H) / 1080
    for i in range(-1, int(W / 90) + 2):
        for j in range(-2, int(y / 120) + 1): q = i * 90 + (j % 2) * 45; yy = j * 120 + 40; poli(cr, [(q, yy - 24), (q + 15, yy), (q, yy + 24), (q - 15, yy)]); plano(cr, cla(pared, .2), 0, .4)
    n = 4 if W > H else 2
    for i in range(n):
        x = W * (i + .5) / n; yy = y - (470 + 30 * (i % 2)) * u; w, h = (150, 190) if i % 2 else (190, 140); w *= u; h *= u
        poli(cr, [(x - 24, yy - h - 100), (x + 24, yy - h - 100), (x + w * 1.6, y), (x - w * 1.6, y)]); col(cr, (255, 236, 150), .16); cr.fill(); caja(cr, x - 40, yy - h - 112, 80, 24, 12); vol(cr, AMARILLO, 7)
        caja(cr, x - w - 26, yy - h - 26, 2 * w + 52, 2 * h + 52, 8); vol(cr, (244, 178, 30), 9); caja(cr, x - w, yy - h, 2 * w, 2 * h, 4); vol(cr, ((60, 170, 220), (240, 120, 70), (90, 180, 90), (170, 100, 220))[i % 4], 7); cr.save(); caja(cr, x - w, yy - h, 2 * w, 2 * h, 4); cr.clip()
        if i % 2: elipse(cr, x, yy + h, w * .8, h * .7); vol(cr, (60, 40, 90), 7); elipse(cr, x, yy - 10, w * .42, h * .42); vol(cr, PIEL, 7); ojos(cr, x, yy - 20, 17 * u, "duda", (.6 if x < W / 2 else -.6, .2)); boca(cr, x, yy + 24, 16 * u)
        else: elipse(cr, x + w * .5, yy - h * .45, 30, 30); vol(cr, AMARILLO, 6); suave(cr, [(x - w * 1.5, yy + h * 1.4), (x - w * .6, yy - h * .4), (x, yy + h * .35), (x + w * .6, yy - h * .1), (x + w * 1.5, yy + h * 1.4)]); vol(cr, (50, 140, 80), 7)
        cr.restore()
    cr.rectangle(-W, y - 90 * u, 3 * W, 92 * u); vol(cr, osc(pared, .35), 8, som=0); cr.rectangle(-W, y - 100 * u, 3 * W, 20 * u); vol(cr, (244, 178, 30), 7, som=0)
    damas(cr, y, (255, 226, 176), (190, 90, 60))
def damas(cr, y, a, b, n=9):
    """Suelo de baldosas en perspectiva."""
    cr.rectangle(-W, y, 3 * W, 2 * H); plano(cr, a, 9); hs = [y + (H * 1.13 - y) * (k / 6) ** 1.6 for k in range(7)]; f = lambda yy: 1 + 1.7 * (yy - y) / (H * 1.13 - y); paso = W / 9
    for j in range(6):
        for i in range(-n, n + 1):
            if (i + j) % 2 == 0: p, q = hs[j], hs[j + 1]; poli(cr, [(W / 2 + i * paso * f(p), p), (W / 2 + (i + 1) * paso * f(p), p), (W / 2 + (i + 1) * paso * f(q), q), (W / 2 + i * paso * f(q), q)]); plano(cr, b, 4)
    g = cairo.LinearGradient(0, y, 0, y + 160); g.add_color_stop_rgba(0, .15, .02, .25, .5); g.add_color_stop_rgba(1, .15, .02, .25, 0); cr.rectangle(-W, y, 3 * W, 160); cr.set_source(g); cr.fill()
def tunel(cr, y=None, c=(70, 120, 170)):
    """Desagüe de ladrillo con luz al fondo y agua verde."""
    y = y or H * .7; bg = osc(c, .6); grad(cr, 0, H, bg, osc(c, .3)); X, Y = W * .5, y - H * .16; R = math.hypot(W, H) * .62
    for j in range(8):
        r = R * (.86 ** j) * (1 - j * .045); elipse(cr, X, Y, r, r * .86); vol(cr, mez(osc(c, .35), cla(c, .35), j / 8), 8, d=.02, som=.25); n = 22
        for i in range(n): a = TAU * (i + (j % 2) * .5) / n; linea(cr, [(X + math.cos(a) * r, Y + math.sin(a) * r * .86), (X + math.cos(a) * r * .8, Y + math.sin(a) * r * .69)], 6, osc(c, .55), .8)
    halo(cr, X, Y, R * .5, (255, 240, 170), 1); elipse(cr, X, Y, R * .16, R * .14); plano(cr, (255, 248, 214))
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (40, 170, 130), 9, som=0, brillo=False); g = np.random.default_rng(3); [linea(cr, [(x, yy), (x + 40 + 90 * f, yy)], 4 + 5 * f, (170, 250, 200), .6) for f, x in ((g.random(), g.uniform(-.1, 1) * W) for _ in range(40)) for yy in (y + 14 + f * (H * 1.1 - y),)]

def noche_ciudad(cr, y=None, c0=(30, 16, 100), c1=(96, 40, 170), c2=(230, 90, 160), semilla=7):
    """SIMULACRO: cielo violeta de noche sobre tejados de colores con ventanas encendidas (sin luna: la pones tú). y = línea de los tejados cercanos."""
    y = y or H * .62; grad(cr, 0, y + 80, c0, c1, c2); g = np.random.default_rng(semilla)
    for i in range(9): halo(cr, g.random() * W, g.random() * y * .9, 180 + 300 * g.random(), ((90, 70, 255), (255, 80, 190), (60, 200, 255))[i % 3], .22)
    for i in range(200): r = 1.4 + 4 * g.random() ** 4; elipse(cr, g.random() * W, g.random() * y * .95, r, r); plano(cr, (255, 250, 220), 0, .45 + .55 * g.random())
    u = min(W, H) / 1080
    for j, (cc, h0, w0) in enumerate((((90, 60, 170), 330, 150), ((140, 70, 190), 210, 190))):
        x = -80 * j - 40
        while x < W + 40:
            w = (w0 + (int(x) * 37 + j * 11) % 70) * u; h = (h0 + (int(x) * 53 + j * 29) % 160) * u; yy = y - h + 60 * j * u
            caja(cr, x, yy, w - 10, H, 8); vol(cr, mez(cc, ((255, 120, 170), (80, 160, 255), (255, 190, 90))[int(x) % 3], .18), 8, d=.06, brillo=False)
            if j == 0 and (int(x) // 7) % 3 == 0: linea(cr, [(x + w * .5, yy), (x + w * .5, yy - 70 * u)], 7); elipse(cr, x + w * .5, yy - 74 * u, 9, 9); plano(cr, ROJO, 4)
            for a in range(max(1, int((w - 40) / (46 * u)))):
                for b in range(int(h / (70 * u))):
                    if (a * 7 + b * 3 + int(x)) % 4: caja(cr, x + 20 * u + a * 46 * u, yy + 30 * u + b * 70 * u, 26 * u, 36 * u, 4); plano(cr, (255, 226, 130) if (a + b + j) % 3 else (120, 200, 255), 4)
            x += w
    halo(cr, W / 2, y + 40, W * .7, (255, 150, 190), .25)
