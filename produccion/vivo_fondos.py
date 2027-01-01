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

# ---------- CUERPO EN JAQUE (C4 en adelante) ----------
def carretera(cr, y=None):
    """Campo de día visto de lado: cielo, colinas, praderas. La carretera y lo que pasa se dibuja en la escena (se mueve)."""
    y = y or H * .64; grad(cr, 0, y, (40, 130, 245), (110, 205, 255), (220, 245, 255)); halo(cr, W * .8, y * .28, 300, (255, 246, 190), .9); elipse(cr, W * .8, y * .28, 80, 80); plano(cr, (255, 244, 190))
    [nube(cr, W * a, y * b, e) for a, b, e in ((.18, .22, 1.1), (.55, .12, .8), (.9, .48, 1.3), (.35, .5, .7))]
    g = np.random.default_rng(8)
    for k, (c, h) in enumerate((((120, 200, 120), 330), ((70, 180, 90), 190))):
        suave(cr, [(-W, 2 * H)] + [(-.3 * W + i * W * 1.6 / 8, y - h + 90 * g.random() + 60 * (i % 2)) for i in range(9)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03, som=.25)
    for i in range(9): x = g.uniform(-.1, 1.1) * W; s = g.uniform(.5, .9); linea(cr, [(x, y - 40), (x, y - 40 - 70 * s)], 16 * s, (120, 70, 40)); elipse(cr, x, y - 60 - 110 * s, 60 * s, 74 * s); vol(cr, (40, 150, 70), 7)
    cr.rectangle(-W, y - 40, 3 * W, 2 * H); vol(cr, (110, 200, 80), 9, som=0, brillo=False)
def salon(cr, y=None, pared=(120, 30, 70)):
    """Salón de banquete de un castillo: tapices, ventanas en arco y candelabros."""
    y = y or H * .62; grad(cr, 0, y, osc(pared, .55), pared, cla(pared, .15)); u = min(W, H) / 1080
    for i in range(-1, int(W / 120) + 2): caja(cr, i * 120, -H, 112, y + H, 4); plano(cr, cla(pared, .08), 0, .25)
    for i, x in enumerate((W * .2, W * .8)):
        vy = y - 760 * u; cr.move_to(x - 110 * u, vy + 420 * u); cr.line_to(x - 110 * u, vy + 110 * u); cr.curve_to(x - 110 * u, vy - 40 * u, x + 110 * u, vy - 40 * u, x + 110 * u, vy + 110 * u); cr.line_to(x + 110 * u, vy + 420 * u); cr.close_path(); vol(cr, (30, 30, 110), 12, brillo=False)
        halo(cr, x + 30, vy + 120 * u, 140 * u, (255, 240, 180), .7); elipse(cr, x + 30, vy + 120 * u, 34 * u, 34 * u); plano(cr, (255, 244, 200)); linea(cr, [(x, vy + 20 * u), (x, vy + 420 * u)], 14, (210, 160, 60))
    with en(cr, W * .5, y - 640 * u, u):
        caja(cr, -150, -260, 300, 380, 10); vol(cr, (40, 120, 90), 10); caja(cr, -120, -230, 240, 320, 8); vol(cr, (230, 180, 60), 7); corazon(cr, 0, -80, 1.1, "feliz"); [linea(cr, [(q, 120), (q, 170)], 12, (230, 180, 60)) for q in range(-130, 150, 40)]
    for x in (W * .35, W * .65):
        with en(cr, x, y - 300 * u, u): caja(cr, -14, -40, 28, 140, 6); vol(cr, (230, 180, 60), 6); [(caja(cr, q - 9, -110, 18, 70, 6), vol(cr, BLANCO, 5), halo(cr, q, -130, 60, (255, 210, 120), .8), elipse(cr, q, -126, 9, 16), plano(cr, NARANJA)) for q in (-50, 0, 50)]; linea(cr, [(-50, -40), (50, -40)], 12, (230, 180, 60))
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (150, 90, 60), 9, som=0, brillo=False); [linea(cr, [(-W, y + 60 + i * i * 22), (2 * W, y + 60 + i * i * 22)], 5, osc((150, 90, 60), .4), .7) for i in range(1, 9)]
def laboratorio(cr, y=None, pared=(40, 180, 190)):
    """Laboratorio: azulejos turquesa, estanterías con frascos de colores y una pizarra."""
    y = y or H * .64; grad(cr, 0, y, osc(pared, .3), pared, cla(pared, .2)); u = min(W, H) / 1080
    for i in range(-1, int(W / 90) + 2):
        for j in range(int(y / 90) + 1): caja(cr, i * 90 + 4, j * 90 + 4, 82, 82, 8); plano(cr, cla(pared, .15), 0, .35)
    for k, sy in enumerate((y - 760 * u, y - 520 * u)):
        caja(cr, -40, sy, W + 80, 26, 6); vol(cr, MADERA, 7)
        for i in range(9):
            x = 60 + i * W / 8.5 + 30 * k; c = ((255, 90, 120), (255, 200, 40), (120, 220, 90), (150, 110, 255))[(i + k) % 4]; h = 70 + 30 * ((i * 7 + k) % 3)
            if i % 2: elipse(cr, x, sy - 40, 38, 40); vol(cr, cla(c, .3), 7); caja(cr, x - 12, sy - 96, 24, 30, 5); vol(cr, BLANCO, 5)
            else: caja(cr, x - 24, sy - h, 48, h, 10); vol(cr, cla(c, .3), 7); caja(cr, x - 24, sy - h * .55, 48, h * .55, 10); plano(cr, c, 0, .8)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (230, 232, 250), 9, som=0, brillo=False); damas(cr, y, (236, 238, 252), (180, 200, 236))
def bano(cr, y=None, pared=(90, 200, 230)):
    """Cuarto de baño: azulejos, espejo redondo y la puerta con el muñequito."""
    y = y or H * .64; grad(cr, 0, y, osc(pared, .25), pared, cla(pared, .25)); u = min(W, H) / 1080
    for i in range(-1, int(W / 110) + 2):
        for j in range(int(y / 110) + 1): caja(cr, i * 110 + 5, j * 110 + 5, 100, 100, 10); plano(cr, BLANCO, 0, .22)
    dx = W * .72
    caja(cr, dx - 190 * u, y - 760 * u, 380 * u, 770 * u, 16); vol(cr, (200, 120, 70), 12); caja(cr, dx - 150 * u, y - 720 * u, 300 * u, 330 * u, 10); vol(cr, (220, 140, 86), 7); caja(cr, dx - 150 * u, y - 350 * u, 300 * u, 300 * u, 10); vol(cr, (220, 140, 86), 7)
    elipse(cr, dx + 120 * u, y - 380 * u, 22 * u, 22 * u); vol(cr, AMARILLO, 6)
    with en(cr, dx, y - 560 * u, u): elipse(cr, 0, 0, 90, 90); vol(cr, BLANCO, 9); texto(cr, "WC", 0, 0, 74, "cuerpo", AZUL, fondo=.05)
    elipse(cr, W * .22, y - 560 * u, 130 * u, 160 * u); vol(cr, (255, 200, 40), 10); elipse(cr, W * .22, y - 560 * u, 104 * u, 134 * u); vol(cr, (200, 240, 255), 7, som=.15)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, BLANCO, 9, som=0, brillo=False); damas(cr, y, (250, 250, 255), (120, 200, 230))
def cocina(cr, y=None, pared=(255, 170, 60)):
    """Cocina de colores: azulejos naranja, nevera turquesa, ventana de día y encimera."""
    y = y or H * .64; grad(cr, 0, y, osc(pared, .2), pared, cla(pared, .3)); u = min(W, H) / 1080
    for i in range(-1, int(W / 80) + 2):
        for j in range(int(y / 80) + 1): caja(cr, i * 80 + 4, j * 80 + 4, 72, 72, 8); plano(cr, BLANCO, 0, .16 if (i + j) % 2 else .06)
    vx, vy = W * .3, y - 700 * u; caja(cr, vx - 190 * u, vy, 380 * u, 300 * u, 12); vol(cr, BLANCO, 10); caja(cr, vx - 160 * u, vy + 30 * u, 320 * u, 240 * u, 8); vol(cr, CIELO, 7, brillo=False)
    cr.save(); caja(cr, vx - 160 * u, vy + 30 * u, 320 * u, 240 * u, 8); cr.clip(); nube(cr, vx - 40, vy + 110 * u, .6 * u); elipse(cr, vx + 100 * u, vy + 80 * u, 36 * u, 36 * u); plano(cr, (255, 240, 150)); suave(cr, [(vx - 200, vy + 300 * u), (vx - 60, vy + 200 * u), (vx + 80, vy + 240 * u), (vx + 220, vy + 190 * u), (vx + 260, vy + 320 * u)]); plano(cr, VERDE); cr.restore()
    linea(cr, [(vx, vy + 30 * u), (vx, vy + 270 * u)], 14, BLANCO)
    fx = W * .82; caja(cr, fx - 150 * u, y - 900 * u, 300 * u, 900 * u, 30); vol(cr, (60, 200, 200), 11); linea(cr, [(fx - 150 * u, y - 560 * u), (fx + 150 * u, y - 560 * u)], 9); [caja(cr, fx - 120 * u, yy, 22 * u, 110 * u, 10) for yy in (y - 780 * u, y - 480 * u)]; plano(cr, BLANCO, 6)
    with en(cr, fx + 20 * u, y - 720 * u, u * .9, .1): caja(cr, -60, -40, 120, 80, 10); vol(cr, AMARILLO, 6); corazon(cr, 0, 0, .45, "feliz")
    caja(cr, -W, y - 240 * u, W * 1.62, 240 * u, 10); vol(cr, (240, 90, 80), 10); caja(cr, -W, y - 270 * u, W * 1.64, 40 * u, 10); vol(cr, (250, 240, 220), 8)
    for i in range(4): caja(cr, 40 + i * 150 * u, y - 200 * u, 120 * u, 160 * u, 12); vol(cr, (250, 120, 100), 6); elipse(cr, 100 + i * 150 * u, y - 170 * u, 14, 8); plano(cr, BLANCO, 4)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (240, 200, 150), 9, som=0, brillo=False); damas(cr, y, (250, 230, 190), (230, 150, 110))

# ---------- BILLETE SOLO IDA: Europa de 1518 y Boston de 1919 ----------
def calle_medieval(cr, y=None, cielo="dia", semilla=7):
    """Calle de una ciudad del siglo XVI (Estrasburgo): casas de entramado, aguja de catedral rosa al fondo y adoquines."""
    y = y or H * .68; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    C = {"dia": ((40, 120, 240), (120, 200, 255), (255, 230, 170)), "ocaso": ((80, 60, 190), (255, 120, 110), (255, 214, 120)), "tormenta": ((40, 30, 80), (90, 70, 130), (170, 120, 150))}[cielo]
    grad(cr, 0, y, *C)
    if cielo != "tormenta": halo(cr, W * .82, y * .22, 380 * u, (255, 246, 190), .9); elipse(cr, W * .82, y * .22, 80 * u, 80 * u); plano(cr, (255, 250, 214)); [nube(cr, W * q, y * r, e * u, cla(C[1], .6)) for q, r, e in ((.1, .18, 1.1), (.55, .1, .8))]
    cx = W * .66; cb = (232, 132, 116)                                   # catedral de arenisca rosa
    caja(cr, cx - 110 * u, y - 1000 * u, 220 * u, 1000 * u, 6); vol(cr, cb, 8, d=.05); [(caja(cr, cx - 70 * u + i * 52 * u, y - 900 * u, 32 * u, 150 * u, 14 * u), plano(cr, osc(cb, .45))) for i in range(3)]
    elipse(cr, cx, y - 640 * u, 62 * u, 62 * u); vol(cr, (110, 60, 150), 7); poli(cr, [(cx - 80 * u, y - 1000 * u), (cx, y - 1420 * u), (cx + 80 * u, y - 1000 * u)]); vol(cr, cb, 8, d=.05); elipse(cr, cx, y - 1430 * u, 14 * u, 14 * u); vol(cr, AMARILLO, 4)
    M2 = (90, 50, 36); pared = [(255, 236, 196), (255, 214, 150), (250, 196, 190), (196, 226, 214), (255, 246, 226)]; techo = [(200, 60, 50), (170, 80, 50), (214, 96, 60)]
    x = -60 * u; i = 0
    while x < W + 60:
        w = (230 + 60 * g.random()) * u; h = (420 + 260 * g.random()) * u; c = pared[i % 5]; i += 1
        caja(cr, x, y - h, w, h + 20, 4); vol(cr, c, 8, d=.04)
        for q in (.0, .33, .66, 1.0): linea(cr, [(x + w * q, y - h), (x + w * q, y)], 13 * u, M2)
        for q in (.36, .7): linea(cr, [(x, y - h * q), (x + w, y - h * q)], 13 * u, M2)
        for k in range(3): linea(cr, [(x + w * k / 3, y - h * .36), (x + w * (k + 1) / 3, y - h * .7)], 9 * u, M2)
        for k in range(3):
            for r in (.18, .53, .86):
                if r > .8 and k != 1: continue
                wx, wy = x + w * (k + .5) / 3, y - h * r
                caja(cr, wx - 26 * u, wy - 34 * u, 52 * u, 66 * u, 6); plano(cr, (60, 110, 170) if (k + i) % 3 else (255, 230, 140), 5); [(caja(cr, wx + sg * 32 * u - 12 * u, wy - 34 * u, 24 * u, 66 * u, 4), plano(cr, (40, 130, 90) if i % 2 else (190, 60, 60), 4)) for sg in (-1, 1)]
        poli(cr, [(x - 24 * u, y - h + 6), (x + w / 2, y - h - w * .78), (x + w + 24 * u, y - h + 6)]); vol(cr, techo[i % 3], 9, d=.06)
        x += w - 4
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (176, 150, 130), 9, som=0, brillo=False)
    for j in range(9):
        f = (j / 8) ** 1.5; yy = y + 20 + f * (H * 1.12 - y); r = (18 + 60 * f) * u
        for k in range(-2, int(W / (2.2 * r)) + 3): elipse(cr, k * 2.2 * r + (j % 2) * r, yy, r, r * .42); plano(cr, mez((200, 176, 150), (150, 120, 104), (k * 7 + j) % 3 / 2), 3)
def calle_boston(cr, y=None, semilla=9):
    """Muelle de Boston en 1919: almacenes de ladrillo, el tren elevado sobre pilares y adoquines. El depósito se dibuja aparte."""
    y = y or H * .68; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (60, 120, 220), (150, 200, 250), (240, 236, 220)); [nube(cr, W * q, y * r, e * u) for q, r, e in ((.18, .16, 1.0), (.78, .26, 1.3))]
    for k in range(3): poli(cr, [(W * (.1 + .3 * k), y - 520 * u), (W * (.1 + .3 * k) + 20 * u, y - 760 * u), (W * (.1 + .3 * k) + 40 * u, y - 520 * u)]); plano(cr, (150, 170, 210))   # mástiles del puerto
    x = -40 * u; i = 0
    while x < W + 40:
        w = (250 + 80 * g.random()) * u; h = (380 + 300 * g.random()) * u; c = ((190, 80, 60), (170, 70, 56), (210, 110, 70))[i % 3]; i += 1
        caja(cr, x, y - h, w, h + 20, 4); vol(cr, c, 8, d=.04); cr.rectangle(x - 10 * u, y - h - 26 * u, w + 20 * u, 30 * u); vol(cr, osc(c, .3), 6, som=0)
        for k in range(int(h / (110 * u))):
            for q in range(3): caja(cr, x + w * (q + .5) / 3 - 22 * u, y - h + 40 * u + k * 110 * u, 44 * u, 60 * u, 18 * u); plano(cr, (70, 110, 160) if (k + q + i) % 4 else (255, 226, 150), 4)
        x += w + 6
    yt = y - 330 * u; cr.rectangle(-W, yt - 50 * u, 3 * W, 70 * u); vol(cr, (70, 80, 110), 8, som=.2)   # tren elevado
    for k in range(-1, int(W / (220 * u)) + 2): cr.rectangle(k * 220 * u, yt + 20 * u, 26 * u, 330 * u); vol(cr, (80, 90, 120), 6, som=0); poli(cr, [(k * 220 * u - 30 * u, yt + 20 * u), (k * 220 * u + 56 * u, yt + 20 * u), (k * 220 * u + 13 * u, yt + 90 * u)]); plano(cr, (70, 80, 110), 5)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (150, 140, 140), 9, som=0, brillo=False)
    for j in range(8):
        f = (j / 7) ** 1.5; yy = y + 20 + f * (H * 1.12 - y); r = (16 + 56 * f) * u
        for k in range(-2, int(W / (2.3 * r)) + 3): caja(cr, k * 2.3 * r + (j % 2) * r - r, yy - r * .35, 2 * r, r * .7, r * .2); plano(cr, mez((170, 160, 160), (120, 112, 120), (k * 5 + j) % 3 / 2), 3)

# ---------- CUERPO EN JAQUE: largo L1_extremos ----------
def nieve(cr, y=None, semilla=11):
    """Noche de invierno en un pueblo nevado: cielo morado con aurora, casas de colores con luz y suelo de nieve azulada."""
    y = y or H * .72; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (20, 16, 90), (70, 50, 170), (150, 110, 230))
    for k in range(3): suave(cr, [(-W * .1, y * (.3 + .1 * k)), (W * .3, y * (.12 + .1 * k)), (W * .7, y * (.34 + .08 * k)), (W * 1.1, y * (.18 + .1 * k)), (W * 1.1, y * (.26 + .1 * k)), (W * .7, y * (.42 + .08 * k)), (W * .3, y * (.2 + .1 * k)), (-W * .1, y * (.38 + .1 * k))]); plano(cr, ((80, 255, 190), (60, 220, 255), (190, 120, 255))[k], 0, .22)
    for i in range(120): r = 1.5 + 3 * g.random() ** 3; elipse(cr, g.random() * W, g.random() * y * .8, r, r); plano(cr, (255, 250, 230), 0, .8)
    for k in range(2): suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 8, y - (180 - 80 * k) * u - 90 * g.random() * u) for i in range(9)] + [(2 * W, 2 * H)]); vol(cr, ((120, 140, 230), (170, 190, 250))[k], 9, d=.03, som=.25)
    x = -60 * u; i = 0
    while x < W + 60:
        w = (200 + 90 * g.random()) * u; h = (220 + 120 * g.random()) * u; c = ((40, 170, 190), (240, 90, 110), (255, 170, 50), (90, 120, 230))[i % 4]; i += 1
        caja(cr, x, y - h, w, h + 10, 6); vol(cr, c, 8, d=.04); poli(cr, [(x - 24 * u, y - h + 6), (x + w / 2, y - h - 110 * u), (x + w + 24 * u, y - h + 6)]); vol(cr, (250, 252, 255), 8)
        for q in range(2): caja(cr, x + w * (q + .5) / 2 - 26 * u, y - h * .7, 52 * u, 62 * u, 8); plano(cr, (255, 220, 120), 5); halo(cr, x + w * (q + .5) / 2, y - h * .7 + 30 * u, 80 * u, (255, 210, 120), .35)
        x += w + 120 * u * g.random() + 40 * u
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (226, 236, 255), 9, som=0, brillo=False)
    for i in range(18): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 30 + f * (H - y), 60 + 120 * f, 12 + 20 * f); plano(cr, (190, 205, 250), 0, .6)
def desierto(cr, y=None, semilla=12):
    """Desierto a mediodía: cielo blanco de calor, sol enorme, dunas naranjas, cactus y aire que ondula."""
    y = y or H * .7; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (255, 150, 60), (255, 200, 110), (255, 240, 190)); s = W * .74; rayos(cr, s, y * .3, BLANCO, .14, 20); halo(cr, s, y * .3, 520 * u, (255, 250, 200), 1); elipse(cr, s, y * .3, 120 * u, 120 * u); plano(cr, (255, 252, 214))
    for k, c in enumerate(((240, 140, 70), (250, 170, 80))): suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 7, y - (160 - 70 * k) * u - 90 * g.random() * u) for i in range(8)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03, som=.3)
    for x, e in ((W * .12, 1.0), (W * .9, .8), (W * .38, .55)):
        with en(cr, x, y - 10, e * u):
            caja(cr, -34, -330, 68, 340, 34); vol(cr, (60, 170, 80), 9); caja(cr, -110, -230, 50, 120, 25); vol(cr, (60, 170, 80), 8); caja(cr, -110, -130, 90, 40, 20); vol(cr, (60, 170, 80), 7)
            caja(cr, 60, -280, 50, 140, 25); vol(cr, (60, 170, 80), 8); caja(cr, 20, -160, 90, 40, 20); vol(cr, (60, 170, 80), 7); elipse(cr, 0, -340, 22, 18); vol(cr, (255, 90, 140), 5)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (255, 196, 110), 9, som=0, brillo=False)
    for i in range(30): f = g.random(); x = g.uniform(-.05, 1.05) * W; yy = y + 20 + f * (H - y); linea(cr, [(x, yy), (x + 40 + 120 * f, yy - 6), (x + 80 + 220 * f, yy)], 4 + 5 * f, (235, 160, 80), .6, curva=True)
def fondo_marino(cr, prof=0.5, semilla=13):
    """Agua azul que se oscurece con la profundidad (prof 0–1), rayos de luz desde arriba, burbujas y fondo con algas y corales."""
    g = np.random.default_rng(semilla); a = mez((40, 200, 240), (20, 40, 150), prof); b = mez((20, 120, 220), (16, 14, 90), prof)
    grad(cr, 0, H, cla(a, .25), a, b)
    for i in range(7): x = g.uniform(0, W); cr.move_to(x - 40, -50); cr.line_to(x + 40, -50); cr.line_to(x + 260 + 200 * g.random(), H); cr.line_to(x + 60, H); cr.close_path(); plano(cr, BLANCO, 0, .07 * (1 - prof * .7))
    for i in range(60): r = 3 + 9 * g.random() ** 2; elipse(cr, g.random() * W, g.random() * H, r, r); col(cr, BLANCO, .35); cr.set_line_width(3); cr.stroke()
    y = H * .86; suave(cr, [(-W, 2 * H), (-.1 * W, y), (W * .3, y - 40), (W * .7, y + 10), (W * 1.1, y - 30), (2 * W, 2 * H)]); vol(cr, mez((240, 200, 140), (70, 60, 130), prof), 9, d=.03, som=.3)
    for i in range(9):
        x = g.uniform(0, W); h = 120 + 200 * g.random(); c = ((255, 90, 140), (255, 170, 60), (110, 230, 120))[i % 3]
        if i % 2: linea(cr, [(x, y + 20), (x + 30, y - h * .5), (x - 20, y - h)], 22, osc(c, .1), curva=True); linea(cr, [(x, y + 20), (x + 30, y - h * .5), (x - 20, y - h)], 10, c, curva=True)
        else: [(elipse(cr, x + 40 * math.cos(q), y - 30 - 40 * math.sin(q) - h * .2, 30, 30), vol(cr, mez(c, (40, 30, 110), prof * .6), 7)) for q in (.4, 1.3, 2.2, 2.9)]
def cumbre(cr, y=None, semilla=14):
    """Cima nevada por encima de las nubes: cielo azul oscuro casi espacial, cordillera, mar de nubes y la arista de roca y nieve."""
    y = y or H * .76; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (10, 20, 90), (40, 90, 210), (140, 200, 255))
    for i in range(50): r = 1 + 2.5 * g.random() ** 3; elipse(cr, g.random() * W, g.random() * y * .35, r, r); plano(cr, BLANCO, 0, .7)
    halo(cr, W * .15, y * .22, 260 * u, (255, 250, 210), .9); elipse(cr, W * .15, y * .22, 60 * u, 60 * u); plano(cr, (255, 252, 230))
    for k, c in enumerate(((150, 160, 230), (190, 200, 245))):
        pts = [(-W, 2 * H)]; x = -W * .2
        while x < W * 1.3: pts += [(x, y - (300 - 120 * k) * u + 60 * g.random() * u), (x + 120 * u, y - (420 - 140 * k) * u - 120 * g.random() * u)]; x += 260 * u
        poli(cr, pts + [(2 * W, 2 * H)]); vol(cr, c, 8, d=.03, som=.3)
    for i in range(14): nube(cr, g.uniform(-.1, 1.1) * W, y - 120 * u + 60 * g.random() * u, (1.2 + g.random()) * u, (245, 248, 255))
    poli(cr, [(-W, 2 * H), (-W * .1, y + 10), (W * .25, y - 40 * u), (W * .5, y - 90 * u), (W * .72, y - 30 * u), (W * 1.1, y + 30), (2 * W, 2 * H)]); vol(cr, (120, 110, 150), 10, som=.3)
    poli(cr, [(-W, 2 * H), (-W * .1, y + 40), (W * .25, y - 10 * u), (W * .5, y - 60 * u), (W * .72, y), (W * 1.1, y + 60), (2 * W, 2 * H)]); vol(cr, (245, 248, 255), 9, d=.03, som=.2)
def celda(cr, y=None, semilla=15):
    """Celda de un sótano de los años 70: bloques de cemento verdes, ventanuco alto con rejas, catre y paredes húmedas (sin miseria ni sangre)."""
    y = y or H * .74; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (40, 90, 110), (70, 150, 150), (120, 190, 170))
    for j in range(int(y / (70 * u)) + 1):
        for i in range(-1, int(W / (160 * u)) + 2): caja(cr, i * 160 * u + (j % 2) * 80 * u + 4, j * 70 * u + 4, 152 * u, 62 * u, 8); plano(cr, BLANCO, 0, .08 + .05 * ((i + j) % 2))
    vx, vy = W * .5, y - 640 * u; caja(cr, vx - 160 * u, vy, 320 * u, 150 * u, 10); vol(cr, (110, 120, 140), 9); caja(cr, vx - 140 * u, vy + 16 * u, 280 * u, 118 * u, 6); plano(cr, (150, 210, 255)); halo(cr, vx, vy + 70 * u, 260 * u, (210, 240, 255), .6)
    for q in range(5): linea(cr, [(vx - 112 * u + q * 56 * u, vy + 10 * u), (vx - 112 * u + q * 56 * u, vy + 140 * u)], 14 * u, (70, 70, 90))
    cr.move_to(vx - 140 * u, vy + 134 * u); cr.line_to(vx + 140 * u, vy + 134 * u); cr.line_to(vx + 320 * u, y + 200); cr.line_to(vx - 320 * u, y + 200); cr.close_path(); plano(cr, (220, 240, 255), 0, .12)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (110, 120, 130), 9, som=0, brillo=False); [linea(cr, [(-W, y + 40 + i * i * 18), (2 * W, y + 40 + i * i * 18)], 4, (90, 100, 110), .6) for i in range(1, 9)]
def hospital(cr, y=None):
    """Urgencias de colores: pared turquesa, cruz roja, monitor, cortina rosa y suelo de damero."""
    y = y or H * .72; u = min(W, H) / 1080
    grad(cr, 0, y, (30, 150, 170), (60, 200, 200), (170, 240, 230)); [(caja(cr, i * 120 * u, -H, 60 * u, y + H, 0), plano(cr, BLANCO, 0, .06)) for i in range(-1, int(W / (120 * u)) + 2)]
    with en(cr, W * .2, y - 620 * u, u): caja(cr, -120, -120, 240, 240, 20); vol(cr, BLANCO, 9); caja(cr, -30, -90, 60, 180, 8); vol(cr, ROJO, 6); caja(cr, -90, -30, 180, 60, 8); vol(cr, ROJO, 6)
    for sg in (-1, 1): cr.move_to(W * .78 + sg * 20, y - 760 * u); [cr.line_to(W * .78 + sg * (40 + 40 * (i % 2)) + sg * i * 30, y - 760 * u + i * 90 * u) for i in range(9)]; cr.line_to(W * .78, y); cr.close_path(); vol(cr, (255, 120, 170), 9)
    linea(cr, [(W * .6, y - 770 * u), (W * .96, y - 770 * u)], 16, METAL)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, BLANCO, 9, som=0, brillo=False); damas(cr, y, (245, 250, 255), (150, 220, 220))

# ---------- GOLPE MAESTRO: escenarios y atrezzo (Fortaleza 2005 y Hatton Garden 2015) ----------
def palmera(cr, x, y, e=1.0):
    with en(cr, x, y, e):
        tubo(cr, [(0, 0), (26, -260), (-10, -520)], 34, (180, 120, 70), 8); [linea(cr, [(2 + 14 * math.sin(i * .5), -60 - i * 62), (30 + 10 * math.sin(i * .5), -66 - i * 62)], 7, osc((180, 120, 70), .4)) for i in range(7)]
        for a in (-2.9, -2.3, -1.6, -.9, -.3, .25, 2.95): q = (math.cos(a) * 210, math.sin(a) * 130 + 60); suave(cr, [(-10, -520), (q[0] * .5 - 10, -560 + q[1] * .4), (q[0], -520 + q[1]), (q[0] * .55 - 10, -510 + q[1] * .5)]); vol(cr, (40, 170, 80), 8)
        [(elipse(cr, q, -500, 18, 18), vol(cr, (150, 90, 50), 6)) for q in (-24, 10)]
def calle_brasil(cr, y=None):
    """Calle de Fortaleza a pleno sol: casas bajas de colores, palmeras y mar al fondo."""
    y = y or H * .64; grad(cr, 0, y, (20, 130, 250), (90, 210, 255), (240, 250, 220)); halo(cr, W * .8, 330, 420, (255, 240, 150), .9); elipse(cr, W * .8, 330, 84, 84); vol(cr, AMARILLO, 9); [nube(cr, W * a, b, e) for a, b, e in ((.2, 380, 1.1), (.55, 520, .8))]
    cr.rectangle(-W, y - 300, 3 * W, 300); vol(cr, (30, 160, 210), 8, som=0); palmera(cr, W * .06, y, 1.25); palmera(cr, W * .95, y, 1.1)
    for i in range(-1, int(W / 230) + 2): x = i * 230 - 20; h = 270 + (i * 71) % 130; c = ((255, 120, 90), (255, 200, 60), (90, 200, 190), (240, 120, 180), (120, 170, 255))[i % 5]; caja(cr, x, y - h, 224, h + 30, 6); vol(cr, c, 9, d=.06); poli(cr, [(x - 12, y - h + 8), (x + 20, y - h - 54), (x + 204, y - h - 54), (x + 236, y - h + 8)]); vol(cr, (214, 92, 56), 8); caja(cr, x + 34, y - h + 60, 60, 84, 6); vol(cr, (60, 110, 170), 7); caja(cr, x + 134, y - h + 60, 60, 84, 6); vol(cr, (60, 110, 170), 7)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (232, 196, 140), 10, som=0, brillo=False); [linea(cr, [(W / 2 + i * 180, y + 6), (W / 2 + i * 420, H * 1.12)], 5, (190, 150, 100)) for i in range(-7, 8)]; [linea(cr, [(-W, y + 50 + k * k * 26), (2 * W, y + 50 + k * k * 26)], 5, (190, 150, 100)) for k in range(6)]
def subsuelo(cr, y=600):
    """Corte del terreno: tierra con capas, piedras, raíces y algún hueso. La calle, en y; lo de arriba se dibuja en la escena."""
    grad(cr, 0, y, (30, 24, 100), (110, 60, 180), (250, 130, 150)); g = np.random.default_rng(21)
    for i in range(26): elipse(cr, g.uniform(-60, W + 60), g.uniform(0, y * .6), 4, 4); plano(cr, BLANCO, 0, .8)
    for q, c in ((y, (176, 104, 58)), (y + 330, (150, 82, 50)), (y + 700, (120, 62, 50))): suave(cr, [(-W, q)] + [(i * 160, q + (18 * (-1) ** i if q > y else 0)) for i in range(-2, int(W / 160) + 4)] + [(2 * W, 3 * H), (-W, 3 * H)]); vol(cr, c, 10, som=0, brillo=False, d=.02)
    for i in range(60): x, yy, r = g.uniform(-80, W + 80), g.uniform(y + 60, H * 1.08), g.uniform(8, 32); elipse(cr, x, yy, r * 1.3, r); vol(cr, ((210, 150, 100), (150, 130, 140), (110, 70, 60))[i % 3], 5)
    for x, yy, r in ((W * .12, y + 560, -.4), (W * .86, y + 640, .5)): 
        with en(cr, x, yy, 1, r): linea(cr, [(-50, 0), (50, 0)], 34); linea(cr, [(-50, 0), (50, 0)], 20, BLANCO); [(elipse(cr, sx * 58, sy * 13, 17, 15), vol(cr, BLANCO, 6)) for sx in (-1, 1) for sy in (-1, 1)]
def galeria(cr, y=None):
    """Túnel de tierra por dentro: puntales de madera, plástico, bombillas y punto de fuga."""
    y = y or H * .66; X, Y = W * .5, y - 330; grad(cr, 0, H, (96, 48, 40), (150, 80, 50)); g = np.random.default_rng(8)
    for i in range(70): x, yy, r = g.uniform(-60, W + 60), g.uniform(-40, H), g.uniform(10, 36); elipse(cr, x, yy, r * 1.3, r); vol(cr, ((180, 108, 66), (130, 70, 50))[i % 2], 5)
    for k in range(6):
        f = .74 ** k; w, h = W * .56 * f, 620 * f; yb = Y + 330 * f + 60 * (1 - k / 6); c = mez((206, 134, 70), (120, 62, 60), k / 6)
        if k: caja(cr, X - w, yb - h * 1.2, 2 * w, h * 1.2, 40 * f); plano(cr, mez((150, 80, 50), (70, 30, 50), k / 6), 7)
        for sg in (-1, 1): caja(cr, X + sg * w - 30 * f, yb - h * 1.2, 60 * f, h * 1.2 + 14, 6); vol(cr, c, 9 * f + 2)
        caja(cr, X - w - 50 * f, yb - h * 1.2 - 34 * f, 2 * w + 100 * f, 66 * f, 6); vol(cr, c, 9 * f + 2)
        bx = X + (60 if k % 2 else -60) * f; linea(cr, [(bx, yb - h * 1.2), (bx, yb - h * 1.2 + 90 * f)], 6); halo(cr, bx, yb - h * 1.2 + 120 * f, 260 * f, (255, 230, 130), .75); elipse(cr, bx, yb - h * 1.2 + 116 * f, 30 * f, 36 * f); vol(cr, (255, 240, 150), 6)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (164, 94, 56), 10, som=0, brillo=False, d=.02); [(elipse(cr, g.uniform(0, W), g.uniform(y + 30, H), 22, 12), vol(cr, (200, 130, 80), 5)) for _ in range(26)]
def boveda(cr, y=None, pared=(70, 96, 190), cajas=True, n=0):
    """Cámara acorazada: pared de cajas de seguridad, foco y suelo brillante. n = cajas abiertas."""
    y = y or H * .64; grad(cr, 0, y, osc(pared, .5), pared, cla(pared, .2)); g = np.random.default_rng(4)
    if cajas:
        nx = int(W / 118) + 3; ab = set(g.permutation(nx * 9)[:n].tolist())
        for j in range(9):
            for i in range(nx):
                x, yy = -110 + i * 118, y - 60 - (9 - j) * 100
                caja(cr, x, yy, 108, 90, 8); a = j * nx + i in ab; vol(cr, (40, 26, 66) if a else (166, 182, 216), 6, som=.2)
                if a: caja(cr, x + 80, yy - 8, 60, 90, 8); vol(cr, (190, 204, 232), 6)
                else: elipse(cr, x + 80, yy + 45, 9, 9); vol(cr, AMARILLO, 4); caja(cr, x + 18, yy + 22, 36, 16, 3); plano(cr, BLANCO, 3)
    for x in (W * .25, W * .75): poli(cr, [(x - 40, -40), (x + 40, -40), (x + 330, y), (x - 330, y)]); col(cr, (255, 250, 200), .13); cr.fill()
    cr.rectangle(-W, y - 40, 3 * W, 46); vol(cr, (244, 178, 30), 8, som=0); damas(cr, y, (200, 216, 250), (110, 130, 210))
def oficina(cr, y=None, pared=(250, 150, 60)):
    """Despacho u oficina alegre: ventana, archivador, planta y corcho."""
    y = y or H * .64; grad(cr, 0, y, osc(pared, .15), pared, cla(pared, .3)); [(caja(cr, i * 140, -H, 70, y + H, 0), plano(cr, BLANCO, 0, .09)) for i in range(-1, int(W / 140) + 2)]
    caja(cr, 90, y - 800, 340, 360, 14); vol(cr, BLANCO, 10); caja(cr, 114, y - 776, 292, 312, 8); vol(cr, (110, 210, 255), 8, brillo=False); nube(cr, 250, y - 590, .5); linea(cr, [(260, y - 776), (260, y - 464)], 14, BLANCO)
    caja(cr, W - 430, y - 790, 340, 250, 10); vol(cr, (190, 116, 60), 10); [(caja(cr, W - 400 + a * 104, y - 762 + b * 110, 82, 78, 4), vol(cr, ((255, 240, 150), (255, 170, 190), (170, 230, 255))[(a + b) % 3], 5)) for a in range(3) for b in range(2)]
    caja(cr, W - 250, y - 380, 190, 400, 10); vol(cr, METAL, 10); [(caja(cr, W - 232, y - 360 + q * 122, 154, 108, 6), vol(cr, cla(METAL, .2), 6), caja(cr, W - 180, y - 316 + q * 122, 50, 16, 6), vol(cr, AMARILLO, 4)) for q in range(3)]
    cr.rectangle(-W, y - 26, 3 * W, 34); vol(cr, BLANCO, 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (196, 110, 70), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 170, y + 6), (W / 2 + i * 400, H * 1.1)], 6, (150, 76, 56)) for i in range(-6, 7)]
def calle_londres(cr, y=None, joyas=True, luna=True):
    """Hatton Garden de noche: ladrillo rojo, escaparates con la persiana echada, farolas, la torre del reloj y la luna."""
    y = y or H * .64; grad(cr, 0, y, (16, 14, 84), (60, 50, 170), (190, 110, 210)); (halo(cr, W * .2, 300, 330, (255, 250, 200), .8), elipse(cr, W * .2, 300, 86, 86), vol(cr, (255, 246, 196), 8)) if luna else None; g = np.random.default_rng(5); [(elipse(cr, g.uniform(0, W), g.uniform(0, 520), 4, 4), plano(cr, BLANCO)) for _ in range(26)]
    with en(cr, W * .74, y - 300, 1): caja(cr, -60, -520, 120, 560, 6); vol(cr, (214, 160, 90), 9); elipse(cr, 0, -430, 46, 46); vol(cr, (255, 250, 210), 7); linea(cr, [(0, -462), (0, -430), (24, -416)], 7); poli(cr, [(-74, -516), (0, -690), (74, -516)]); vol(cr, (70, 90, 150), 9)
    for i in range(-1, int(W / 300) + 2):
        x = i * 300 - 40; h = 640 + (i * 83) % 120; c = ((196, 70, 60), (220, 120, 70), (170, 60, 90))[i % 3]; caja(cr, x, y - h, 294, h + 20, 5); vol(cr, c, 10, d=.05)
        [linea(cr, [(x + 20 + (k * 67) % 230, y - h + 40 + k * 38), (x + 56 + (k * 67) % 230, y - h + 40 + k * 38)], 5, osc(c, .3), .7) for k in range(9)]; [(caja(cr, x + 40 + a * 130, y - h + 60 + b * 150, 84, 104, 6), vol(cr, (255, 226, 120) if (a + b + i) % 3 == 0 else (60, 70, 150), 7), linea(cr, [(x + 82 + a * 130, y - h + 62 + b * 150), (x + 82 + a * 130, y - h + 162 + b * 150)], 6)) for a in range(2) for b in range(2)]
        caja(cr, x + 24, y - 250, 246, 250, 6); vol(cr, (150, 160, 190), 9); [linea(cr, [(x + 32, y - 228 + k * 28), (x + 262, y - 228 + k * 28)], 5, (100, 108, 150)) for k in range(8)]; caja(cr, x + 14, y - 312, 266, 70, 8); vol(cr, ((30, 120, 110), (40, 60, 150), (120, 40, 110))[i % 3], 8)
        if joyas: texto(cr, "JOYAS", x + 147, y - 277, 48, "golpe", AMARILLO, fondo=.04)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (100, 92, 150), 10, som=0, brillo=False); cr.rectangle(-W, y, 3 * W, 40); vol(cr, (160, 156, 206), 8, som=0); [(caja(cr, i * 280 - 120, y + 230, 160, 24, 6), plano(cr, BLANCO, 0, .6)) for i in range(7)]
def sotano(cr, y=None, pared=(60, 150, 150)):
    """Pasillo del sótano: muro de hormigón, tuberías y bombilla."""
    y = y or H * .64; grad(cr, 0, y, osc(pared, .45), pared, cla(pared, .2)); u = min(W, H) / 1080
    for j in range(9):
        for i in range(-1, int(W / 240) + 2): caja(cr, i * 240 + (j % 2) * 120, y - (j + 1) * 130, 232, 122, 6); vol(cr, mez(pared, (200, 210, 210), .25 + .06 * ((i + j) % 3)), 5, som=.14, d=.05)
    for q, c in ((210, (240, 120, 60)), (270, (90, 190, 90))): cr.rectangle(-W, q, 3 * W, 36); vol(cr, c, 8); [(caja(cr, x, q - 10, 36, 56, 6), vol(cr, METAL, 6)) for x in (150, 620, 980)]
    linea(cr, [(W * .5, 0), (W * .5, 330)], 8); halo(cr, W * .5, 390, 500, (255, 240, 160), .7); elipse(cr, W * .5, 380, 40, 48); vol(cr, (255, 246, 170), 8); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (110, 112, 150), 10, som=0, brillo=False); [linea(cr, [(W / 2 + i * 200, y + 6), (W / 2 + i * 450, H * 1.1)], 5, (76, 76, 116)) for i in range(-6, 7)]

def fajo_(cr, x, y, r=0.0, e=1.0, c=(96, 200, 110)):
    """Fajo de billetes."""
    with en(cr, x, y, e, r): caja(cr, -62, -30, 124, 60, 8); vol(cr, c, 7); caja(cr, -48, -19, 96, 38, 4); plano(cr, cla(c, .4)); elipse(cr, 0, 0, 14, 15); vol(cr, c, 4); caja(cr, -40, -31, 18, 62, 3); vol(cr, (255, 226, 120), 5)
def monton(cr, x, y, w, h, semilla=3, e=1.0, k=1.0):
    """Montaña de fajos con la base en y. k = 0–1 lo que ha crecido."""
    g = np.random.default_rng(semilla); f = [(j, i) for j in range(int(h / (46 * e))) for i in range(int(w * (1 - j * 46 * e / h) / (92 * e)) + 1)]
    for j, i in f[:max(1, int(len(f) * k))]: n = int(w * (1 - j * 46 * e / h) / (92 * e)) + 1; fajo_(cr, x + (i - (n - 1) / 2) * 92 * e + g.uniform(-8, 8), y - 28 * e - j * 46 * e, g.uniform(-.22, .22), e, ((96, 200, 110), (80, 184, 120))[(i + j) % 2])
def saco(cr, x, y, e=1.0, r=0.0, c=(214, 160, 96), tierra=True):
    """Saco de tierra con la base en (x, y)."""
    with en(cr, x, y, e, r):
        if tierra: elipse(cr, 0, -168, 56, 30); vol(cr, (130, 72, 46), 7)
        suave(cr, [(-70, 0), (-92, -60), (-64, -130), (-66, -176), (0, -160), (66, -176), (64, -130), (92, -60), (70, 0), (0, 8)]); vol(cr, c, 9); linea(cr, [(-56, -128), (0, -118), (56, -128)], 9, (150, 96, 50), curva=True); [linea(cr, [(-30 + 24 * q, -80), (-20 + 24 * q, -50)], 5, osc(c, .3), .7) for q in range(4)]
def auto(cr, x, y, e=1.0, c=ROJO, t=0.0, flip=False, techo=None, dentro=None):
    """Coche de lado con las ruedas en y (mira a la derecha)."""
    with en(cr, x, y, e, 0, -1 if flip else 1):
        sombra(cr, 0, 4, 260); poli(cr, [(-130, -118), (-84, -206), (66, -206), (138, -118)]); vol(cr, techo or c, 9); poli(cr, [(-104, -122), (-70, -188), (-8, -188), (-8, -122)]); vol(cr, (160, 230, 255), 6, som=.15); poli(cr, [(8, -122), (8, -188), (56, -188), (106, -122)]); vol(cr, (160, 230, 255), 6, som=.15)
        dentro(cr) if dentro else None
        suave(cr, [(-226, -40), (-226, -112), (-120, -128), (130, -128), (220, -104), (232, -40), (0, -34)]); vol(cr, c, 10); elipse(cr, 212, -84, 16, 16); vol(cr, (255, 246, 170), 6); caja(cr, -224, -92, 22, 26, 6); vol(cr, (255, 90, 60), 5); linea(cr, [(0, -124), (0, -48)], 5); caja(cr, 20, -100, 34, 10, 5); plano(cr, INK)
        for q in (-128, 134):
            elipse(cr, q, -40, 46, 46); vol(cr, (52, 44, 72), 9)
            with en(cr, q, -40, 1, t * 9): elipse(cr, 0, 0, 22, 22); vol(cr, METAL, 5); linea(cr, [(-18, 0), (18, 0)], 5); linea(cr, [(0, -18), (0, 18)], 5)
def camaravig(cr, x, y, e=1.0, r=0.0, on=True, t=0.0, ex=1):
    """Cámara de vigilancia con ojo."""
    with en(cr, x, y, e, 0, ex):
        caja(cr, -16, -110, 32, 80, 6); vol(cr, METAL, 7); caja(cr, -50, -124, 100, 26, 8); vol(cr, METAL, 7)
        with en(cr, 0, -10, 1, r): caja(cr, -100, -46, 180, 92, 18); vol(cr, (236, 240, 252), 9); elipse(cr, 84, 0, 50, 50); vol(cr, (52, 44, 80), 8); elipse(cr, 88, 0, 34, 34); vol(cr, (130, 220, 255) if on else (90, 90, 120), 6); (elipse(cr, 94, 0, 15, 17), plano(cr, INK)) if on else (caja(cr, 52, -34, 72, 34, 6), vol(cr, (190, 196, 214), 6)); elipse(cr, -72, -20, 10, 10); plano(cr, ROJO if on and math.sin(t * 8) > 0 else (110, 60, 80), 4)
def bocadillo(cr, s, x, y, tam=70, k=1.0, cola=(-60, 120), c=INK, piensa=False):
    """Globo de cómic con texto corto; cola = punta relativa al centro."""
    if k <= 0: return
    e = _anch(cr, s, tam); w, h = e + tam * 1.1, tam * 1.9
    with en(cr, x, y, rebote(k)):
        if piensa: [(elipse(cr, cola[0] * q, cola[1] * q, r, r * .8), vol(cr, BLANCO, 7, som=.15)) for q, r in ((.75, 20), (1.0, 12))]
        else: poli(cr, [(-28, h * .3), (28, h * .3), cola]); vol(cr, BLANCO, 8, som=0, brillo=False)
        caja(cr, -w / 2, -h / 2, w, h, h * .42); vol(cr, BLANCO, 8, som=.12)
        if not piensa: poli(cr, [(-23, h * .28), (23, h * .28), (cola[0] * .5, cola[1] * .62)]); plano(cr, BLANCO)
        texto(cr, s, 0, 0, tam, "golpe", c, borde=0, fondo=0)
def _anch(cr, s, tam): cr.select_font_face("Bangers"); cr.set_font_size(tam); return cr.text_extents(s)[2]

# ---------- BILLETE SOLO IDA: Shorts B6 (gladiador) y B7 (Potosí) ----------
def coliseo(cr, y=None, semilla=16, gente=True):
    """Arena del Coliseo a pleno sol: gradas de arcos de travertino llenas de público de colores, toldos rojos y arena dorada."""
    y = y or H * .68; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (30, 110, 230), (110, 190, 255), (255, 230, 170)); halo(cr, W * .18, y * .12, 300 * u, (255, 246, 200), .9)
    for k in range(5):                                                   # toldos (velarium) en abanico
        x0 = W * (k / 4); poli(cr, [(x0 - 160 * u, -40), (x0 + 160 * u, -40), (x0 + 90 * u, y * .22), (x0 - 90 * u, y * .22)]); vol(cr, ((220, 50, 50), (255, 214, 120))[k % 2], 7, d=.04)
    piedra = (238, 206, 160)
    for n, (h, ar) in enumerate(((y * .36, 150), (y * .27, 120), (y * .2, 96))):   # tres pisos de arcos, de arriba abajo
        top = y - (y * .63) + sum((y * .36, y * .27, y * .2)[:n]) - 20 * u
        cr.rectangle(-W, top, 3 * W, h); vol(cr, mez(piedra, (200, 150, 110), n * .2), 8, d=.03, som=.25)
        a = ar * u
        for i in range(-1, int(W / a) + 2):
            ax = i * a + (n % 2) * a / 2; caja(cr, ax + a * .16, top + h * .3, a * .68, h * .62, a * .34); plano(cr, (120, 60, 70), 4)
            if gente:
                for j in range(2): elipse(cr, ax + a * (.33 + .34 * j), top + h * .6, a * .13, a * .16); plano(cr, ((255, 90, 80), (60, 150, 255), (255, 210, 60), (120, 220, 120), (240, 130, 220))[g.integers(5)], 3)
        linea(cr, [(-W, top + h * .14), (2 * W, top + h * .14)], 10 * u, osc(piedra, .3))
    cr.rectangle(-W, y - 110 * u, 3 * W, 110 * u); vol(cr, (180, 60, 50), 9, som=.2, d=.03)       # muro del podio
    for i in range(-1, int(W / (200 * u)) + 2): caja(cr, i * 200 * u + 40 * u, y - 90 * u, 120 * u, 60 * u, 8); plano(cr, (255, 214, 120), 4)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (240, 196, 120), 9, som=0, brillo=False)
    for i in range(40): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 20 + f * (H - y), 30 + 80 * f, 6 + 12 * f); plano(cr, (220, 170, 100), 0, .55)
def cerro_rico(cr, y=None, semilla=17):
    """Potosí hacia 1600: el Cerro Rico rojo y cónico detrás de la ciudad de tejados y torres, cielo andino muy azul y frío."""
    y = y or H * .68; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (20, 70, 200), (80, 160, 255), (220, 230, 255)); [nube(cr, W * q, y * r, e * u) for q, r, e in ((.15, .1, .9), (.85, .16, 1.1))]
    for k, c in enumerate(((150, 140, 210), (180, 170, 230))): suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 7, y - (260 - 90 * k) * u - 120 * g.random() * u) for i in range(8)] + [(2 * W, 2 * H)]); vol(cr, c, 8, d=.03, som=.3)
    cx = W * .55; poli(cr, [(cx - 620 * u, y - 120 * u), (cx - 40 * u, y - 1000 * u), (cx + 60 * u, y - 990 * u), (cx + 640 * u, y - 120 * u)]); vol(cr, (200, 80, 60), 10, d=.05)   # el Cerro Rico
    for i in range(7): q = g.uniform(-.7, .7); poli(cr, [(cx + q * 500 * u, y - 140 * u), (cx + q * 120 * u, y - 900 * u), (cx + q * 150 * u + 30 * u, y - 880 * u), (cx + q * 520 * u + 60 * u, y - 140 * u)]); plano(cr, ((170, 60, 50), (230, 120, 80))[i % 2], 0, .5)
    for i in range(9): bx, by = cx + g.uniform(-380, 380) * u, y - g.uniform(240, 700) * u; caja(cr, bx - 18 * u, by - 22 * u, 36 * u, 30 * u, 14 * u); plano(cr, (50, 20, 40), 3)   # bocaminas
    x = -40 * u; i = 0
    while x < W + 40:
        w = (180 + 90 * g.random()) * u; h = (150 + 120 * g.random()) * u; c = ((255, 236, 200), (250, 200, 150), (230, 240, 255), (255, 214, 170))[i % 4]; i += 1
        caja(cr, x, y - h, w, h + 10, 4); vol(cr, c, 8, d=.04); poli(cr, [(x - 16 * u, y - h + 4), (x + w / 2, y - h - 70 * u), (x + w + 16 * u, y - h + 4)]); vol(cr, (200, 90, 60), 8)
        for q in range(2): caja(cr, x + w * (q + .5) / 2 - 18 * u, y - h * .62, 36 * u, 52 * u, 14 * u); plano(cr, (80, 60, 90), 4)
        if i == 3:                                                       # torre de iglesia
            caja(cr, x + w * .3, y - h - 330 * u, w * .4, 330 * u, 4); vol(cr, (255, 240, 214), 8); caja(cr, x + w * .38, y - h - 290 * u, w * .24, 70 * u, 20 * u); plano(cr, (80, 60, 90), 4); elipse(cr, x + w * .5, y - h - 340 * u, w * .22, 50 * u, TAU / 2, TAU); vol(cr, (240, 180, 60), 7)
        x += w + 6
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (190, 150, 130), 9, som=0, brillo=False)
    for i in range(30): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 20 + f * (H - y), 20 + 50 * f, 8 + 14 * f); vol(cr, (160, 120, 110), 4)
def socavon(cr, y=None, semilla=18):
    """Dentro de la mina: roca roja con vetas de plata brillante, puntales de madera, velas encendidas y una escalera de palos que sube a la luz."""
    y = y or H * .68; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, H, (70, 30, 60), (130, 50, 60), (90, 34, 50))
    for i in range(90): x, yy, r = g.uniform(-60, W + 60), g.uniform(-40, H), g.uniform(14, 46); elipse(cr, x, yy, r * 1.3, r); vol(cr, ((180, 80, 64), (140, 60, 60), (200, 110, 80))[i % 3], 5)
    for i in range(6): x0, y0 = g.uniform(0, W), g.uniform(0, y); linea(cr, [(x0, y0), (x0 + 120 * u, y0 + 40 * u), (x0 + 260 * u, y0 + 10 * u)], 12 * u, (220, 230, 255), .9, curva=True); halo(cr, x0 + 130 * u, y0 + 30 * u, 90 * u, (220, 230, 255), .35)
    for sx in (W * .12, W * .88):                                         # puntales
        caja(cr, sx - 30 * u, y - 900 * u, 60 * u, 920 * u, 8); vol(cr, (170, 100, 50), 8)
    caja(cr, W * .06, y - 930 * u, W * .88, 64 * u, 8); vol(cr, (170, 100, 50), 8)
    for vx, vy in ((W * .2, y - 520 * u), (W * .8, y - 600 * u)):        # velas en la roca
        halo(cr, vx, vy - 40 * u, 220 * u, (255, 190, 90), .8); caja(cr, vx - 12 * u, vy - 30 * u, 24 * u, 60 * u, 6); vol(cr, BLANCO, 5); elipse(cr, vx, vy - 48 * u, 9 * u, 18 * u); plano(cr, AMARILLO)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (120, 50, 50), 10, som=0, brillo=False, d=.02)
    for i in range(26): elipse(cr, g.uniform(0, W), g.uniform(y + 30, H), 26, 14); vol(cr, (160, 80, 64), 5)

# ---------- SIMULACRO (L2: 5 formas de borrar la Tierra) ----------
def cocina_sim(cr, y=None, pared=(150, 70, 220), noche=False):
    """SIMULACRO: cocina violeta con ventanal a la ciudad (de día o de noche), estantes, tostadora y mesa a la derecha."""
    y = y or H * .74; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .35), pared, cla(pared, .25))
    for i in range(-1, int(W / 96) + 2):
        for j in range(int(y / 96) + 1): caja(cr, i * 96 + 5, j * 96 + 5, 86, 86, 10); plano(cr, BLANCO, 0, .1 if (i + j) % 2 else .04)
    vx, vy, vw, vh = W * .36, y - 760 * u, 620 * u, 440 * u
    caja(cr, vx - vw / 2 - 24, vy - 24, vw + 48, vh + 48, 16); vol(cr, (255, 236, 214), 10); caja(cr, vx - vw / 2, vy, vw, vh, 8); plano(cr, (24, 20, 96) if noche else (90, 200, 255), 7)
    cr.save(); caja(cr, vx - vw / 2, vy, vw, vh, 8); cr.clip(); grad(cr, vy, vy + vh, *(((20, 16, 90), (90, 40, 170)) if noche else ((60, 160, 255), (200, 236, 255))))
    if not noche: nube(cr, vx - 120 * u, vy + 90 * u, .7 * u); nube(cr, vx + 200 * u, vy + 150 * u, .5 * u)
    g = np.random.default_rng(21)
    for i in range(9): h = (120 + 160 * g.random()) * u; x = vx - vw / 2 + i * vw / 8 - 20; caja(cr, x, vy + vh - h, vw / 8 + 6, h + 20, 4); vol(cr, ((255, 120, 170), (80, 160, 255), (255, 190, 90))[i % 3], 5, brillo=False); [(caja(cr, x + 14, vy + vh - h + 20 + 46 * b, 16, 22, 3), plano(cr, (255, 226, 130) if noche else (220, 240, 255))) for b in range(int(h / (46 * u)))]
    cr.restore(); linea(cr, [(vx, vy), (vx, vy + vh)], 22); linea(cr, [(vx, vy), (vx, vy + vh)], 10, (255, 236, 214))
    for k in range(2): caja(cr, W * .66, y - (720 - 170 * k) * u, 520 * u, 22 * u, 6); vol(cr, MADERA, 7)
    for i in range(5): c = ((255, 90, 120), (255, 200, 40), (60, 200, 200), (255, 140, 40), (120, 220, 90))[i]; caja(cr, W * .68 + i * 96 * u, y - 800 * u, 64 * u, 80 * u, 14); vol(cr, c, 7)
    for i in range(4): elipse(cr, W * .70 + i * 120 * u, y - 590 * u, 42 * u, 40 * u); vol(cr, cla(((255, 90, 120), (60, 200, 200), (255, 200, 40), (150, 110, 255))[i], .2), 7)
    caja(cr, -W, y - 230 * u, W * .78 + W, 230 * u, 10); vol(cr, (60, 190, 200), 10); caja(cr, -W, y - 262 * u, W * .8 + W, 40 * u, 10); vol(cr, (250, 240, 225), 8)
    for i in range(3): caja(cr, 40 + i * 190 * u, y - 196 * u, 160 * u, 150 * u, 12); vol(cr, (90, 210, 220), 6); elipse(cr, 120 + i * 190 * u, y - 170 * u, 16, 8); plano(cr, BLANCO, 4)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (240, 200, 160), 9, som=0, brillo=False); damas(cr, y, (250, 226, 190), (220, 150, 190))
def ciudad_nieve(cr, y=None, semilla=23):
    """SIMULACRO: ciudad de bloques de colores un día de invierno: cielo azul pálido, tejados nevados, calle con nieve."""
    y = y or H * .76; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (70, 140, 250), (140, 200, 255), (225, 240, 255)); [nube(cr, W * q, y * r, e * u, (250, 252, 255)) for q, r, e in ((.15, .2, 1.2), (.55, .12, .9), (.88, .28, 1.4))]
    for k, (cc, h0) in enumerate((((150, 150, 230), 420), ((255, 140, 120), 300))):
        x = -60 - 90 * k
        while x < W + 60:
            w = (180 + 80 * g.random()) * u; h = (h0 + 160 * g.random()) * u; c = mez(cc, ((60, 200, 200), (255, 200, 60), (120, 120, 255), (255, 110, 150))[int(g.random() * 4)], .45)
            caja(cr, x, y - h + 40 * k, w - 12, h + 20, 6); vol(cr, c, 8, d=.05, brillo=False); caja(cr, x - 8, y - h + 40 * k - 16, w + 4, 30 * u, 14); vol(cr, (250, 252, 255), 7)
            for a in range(max(1, int((w - 40) / (50 * u)))):
                for b in range(int((h - 60) / (64 * u))): caja(cr, x + 22 * u + a * 50 * u, y - h + 40 * k + 40 * u + b * 64 * u, 28 * u, 36 * u, 4); plano(cr, (200, 236, 255) if (a + b) % 3 else (255, 236, 160), 4)
            x += w
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (232, 240, 255), 9, som=0, brillo=False)
    for i in range(16): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 30 + f * (H - y), 70 + 120 * f, 12 + 18 * f); plano(cr, (196, 210, 250), 0, .6)
def pueblo_blanco(cr, y=None, semilla=25):
    """SIMULACRO: pueblo de casas blancas y tejas rojas, de noche, con una aurora rosa y verde en el cielo (mayo de 2024 en España)."""
    y = y or H * .74; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (20, 14, 80), (90, 40, 150), (200, 80, 160))
    for k in range(4): suave(cr, [(-W * .1, y * (.15 + .08 * k)), (W * .25, y * (.05 + .1 * k)), (W * .55, y * (.3 + .06 * k)), (W * .85, y * (.1 + .08 * k)), (W * 1.1, y * (.2 + .08 * k)), (W * 1.1, y * (.32 + .08 * k)), (W * .85, y * (.24 + .08 * k)), (W * .55, y * (.42 + .06 * k)), (W * .25, y * (.18 + .1 * k)), (-W * .1, y * (.3 + .08 * k))]); plano(cr, ((255, 90, 190), (120, 255, 170), (255, 130, 220), (90, 220, 255))[k], 0, .26)
    for i in range(110): r = 1.4 + 3 * g.random() ** 3; elipse(cr, g.random() * W, g.random() * y * .7, r, r); plano(cr, (255, 250, 230), 0, .8)
    suave(cr, [(-W, 2 * H), (-.1 * W, y - 200 * u), (W * .3, y - 300 * u), (W * .6, y - 220 * u), (W * 1.1, y - 320 * u), (2 * W, 2 * H)]); vol(cr, (70, 50, 130), 8, d=.03, som=.3)
    x = -40 * u
    while x < W + 60:
        w = (170 + 90 * g.random()) * u; h = (150 + 110 * g.random()) * u
        caja(cr, x, y - h, w, h + 10, 4); vol(cr, (236, 232, 250), 7, d=.04); poli(cr, [(x - 14, y - h + 4), (x + w * .5, y - h - 60 * u), (x + w + 14, y - h + 4)]); vol(cr, (220, 90, 60), 7)
        caja(cr, x + w * .5 - 22 * u, y - h * .62, 44 * u, 54 * u, 6); plano(cr, (255, 220, 130) if g.random() > .4 else (60, 50, 110), 5); x += w + 30 * u * g.random()
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (150, 110, 150), 9, som=0, brillo=False); damas(cr, y, (170, 130, 170), (130, 100, 150))
def selva(cr, y=None, semilla=27):
    """SIMULACRO: selva prehistórica con volcán humeante, helechos gigantes y cielo naranja."""
    y = y or H * .76; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (255, 120, 90), (255, 180, 110), (255, 230, 170))
    poli(cr, [(W * .55, y), (W * .72, y - 520 * u), (W * .8, y - 520 * u), (W * .98, y)]); vol(cr, (150, 80, 110), 9); caja(cr, W * .71, y - 540 * u, W * .1, 40 * u, 16); vol(cr, (255, 90, 40), 7)
    for i in range(6): elipse(cr, W * .76 + 40 * math.sin(i) * u, y - (620 + 80 * i) * u, (60 + 20 * i) * u, (44 + 14 * i) * u); plano(cr, (200, 170, 190), 0, .55)
    for k, c in enumerate(((60, 150, 90), (40, 180, 90))):
        for i in range(12):
            x = g.uniform(-.05, 1.05) * W; h = (240 + 220 * g.random()) * u * (1 - .3 * k)
            linea(cr, [(x, y + 20), (x + 20, y - h)], 26, osc(c, .3)); [linea(cr, [(x + 20, y - h), (x + 20 + 150 * math.cos(a) * u, y - h + 90 * math.sin(a) * u)], 30, c, curva=False) for a in (-2.8, -2.2, -1.6, -1.0, -.4)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (120, 170, 80), 9, som=0, brillo=False)
    for i in range(20): f = g.random(); x = g.uniform(-.05, 1.05) * W; yy = y + 20 + f * (H - y); linea(cr, [(x, yy), (x + 30, yy - 40 - 50 * f)], 12, (60, 150, 70))

# ---------- SIMULACRO: Short Y13 (el agujero negro despierta) ----------
def pino(cr, x, y, e=1.0, c=(40, 130, 110)):
    with en(cr, x, y, e):
        caja(cr, -16, -60, 32, 70, 4); vol(cr, (120, 70, 50), 6)
        for i, w in enumerate((130, 104, 74)): poli(cr, [(-w, -50 - i * 100), (w, -50 - i * 100), (0, -210 - i * 100)]); vol(cr, c, 8)
def tienda(cr, x, y, e=1.0, c=(255, 120, 60), luz=True):
    """Tienda de campaña de dos aguas con la puerta abierta."""
    with en(cr, x, y, e):
        poli(cr, [(-210, 0), (-20, -270), (120, -270), (290, 0)]); vol(cr, osc(c, .25), 9); poli(cr, [(-210, 0), (-20, -270), (170, 0)]); vol(cr, c, 9)
        poli(cr, [(-80, 0), (-20, -190), (45, 0)]); vol(cr, (255, 226, 130) if luz else (50, 30, 90), 7, brillo=False)
        for s in (-1, 1): linea(cr, [(-20, -270), (-20 + s * 14, -300)], 9, METAL)
        linea(cr, [(290, 0), (340, 14)], 5, BLANCO); linea(cr, [(-210, 0), (-260, 14)], 5, BLANCO)
def camping(cr, y=None, semilla=31):
    """SIMULACRO: camping de noche: Vía Láctea en diagonal, montañas violeta, pinos, tiendas de colores y guirnalda de bombillas."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); grad(cr, 0, y, (18, 20, 92), (50, 50, 170), (150, 90, 210))
    for i in range(34): f = i / 33; halo(cr, W * (1.05 - 1.1 * f), y * (.02 + .72 * f) + 30 * math.sin(i), (120 + 60 * g.random()) * u, ((190, 170, 255), (255, 170, 220), (140, 210, 255))[i % 3], .3)
    for i in range(260): f = g.random(); r = 1.3 + 4 * g.random() ** 4; dentro = i % 2; px, py = (W * (1.05 - 1.1 * f) + g.normal(0, 70), y * (.02 + .72 * f) + g.normal(0, 50)) if dentro else (g.random() * W, g.random() * y); elipse(cr, px, py, r, r); plano(cr, (255, 250, 225), 0, .5 + .5 * g.random())
    for k, (c, h) in enumerate((((92, 70, 180), 330), ((66, 60, 150), 210))): poli(cr, [(-W, 2 * H)] + [(-.15 * W + i * W * 1.3 / 8, y - (h * (.55 + .6 * (i % 2)) + 50 * g.random()) * u) for i in range(9)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03, som=.25)
    for i in range(9): pino(cr, (-30 + i * 145) * W / 1080, y + 6, (.62 + .3 * g.random()) * u, mez((40, 130, 110), (60, 70, 160), .4 * g.random()))
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (70, 150, 110), 10, som=0, brillo=False)
    tienda(cr, W * .16, y + 40, .8 * u, (255, 110, 70)); tienda(cr, W * .8, y + 30, .7 * u, (60, 190, 230))
    pts = [(W * i / 8, y - (420 - 60 * math.sin(math.pi * (i % 4) / 4)) * u) for i in range(-1, 10)]; linea(cr, pts, 6, INK, curva=True)
    for i, (a, b) in enumerate(pts): halo(cr, a, b + 22, 60 * u, (255, 220, 120), .7); elipse(cr, a, b + 22, 14 * u, 18 * u); vol(cr, ((255, 230, 110), (255, 120, 120), (120, 230, 255))[i % 3], 4)
    for i in range(26): f = g.random(); x = g.uniform(-.05, 1.05) * W; yy = y + 30 + f * (H - y); [linea(cr, [(x + q, yy), (x + q * 1.8, yy - 22 - 24 * f)], 7, (100, 190, 130)) for q in (-8, 0, 8)]
def camping_futuro(cr, y=None, semilla=32):
    """SIMULACRO: el mismo valle en el año 28.000: cúpulas de cristal, caravanas que flotan y torres turquesa."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); grad(cr, 0, y, (10, 40, 100), (20, 120, 160), (255, 150, 190))
    for i in range(170): r = 1.3 + 4 * g.random() ** 4; elipse(cr, g.random() * W, g.random() * y * .8, r, r); plano(cr, (255, 250, 225), 0, .8)
    poli(cr, [(-W, 2 * H)] + [(-.15 * W + i * W * 1.3 / 8, y - (300 * (.4 + .5 * (i % 2))) * u) for i in range(9)] + [(2 * W, 2 * H)]); vol(cr, (40, 100, 150), 9, d=.03, som=.25)
    for i in range(6): x = W * (.04 + .19 * i); h = (300 + 280 * g.random()) * u; caja(cr, x - 30 * u, y - h, 60 * u, h + 20, 30 * u); vol(cr, ((60, 210, 200), (255, 140, 190), (150, 130, 255))[i % 3], 8); elipse(cr, x, y - h + 10, 74 * u, 26 * u); vol(cr, BLANCO, 7); [(elipse(cr, x, y - h + (70 + 60 * b) * u, 13 * u, 13 * u), plano(cr, (255, 240, 150), 4)) for b in range(int(h / (80 * u)))]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (110, 90, 200), 10, som=0, brillo=False)
    for x, c in ((W * .14, (255, 170, 60)), (W * .86, (120, 230, 120))): elipse(cr, x, y + 30, 170 * u, 170 * u, TAU / 2, TAU); cr.close_path(); vol(cr, (130, 230, 240), 9); tienda(cr, x - 10, y + 26, .38 * u, c)
    for i in range(12): f = i / 11; elipse(cr, W * (.05 + .9 * ((i * .37) % 1)), y + 60 + f * (H - y - 60), 60 + 60 * f, 12 + 12 * f); plano(cr, (150, 130, 240), 0, .7)
def taller_pintor(cr, y=None):
    """SIMULACRO: taller de un pintor hacia 1820: pared ocre, ventanal, lienzos, vigas y suelo de tarima."""
    y = y or H * .64; u = min(W, H) / 1080; p = (226, 150, 70); grad(cr, 0, y, osc(p, .35), p, cla(p, .3))
    for i in range(4): cr.rectangle(-W, 60 * u + i * 6, 3 * W, 1); plano(cr, p)
    for x in (W * .08, W * .5, W * .92): caja(cr, x - 24 * u, -40, 48 * u, 300 * u, 6); vol(cr, (120, 66, 44), 8)
    cr.rectangle(-W, 150 * u, 3 * W, 54 * u); vol(cr, (130, 72, 46), 9)
    vx, vy, vw, vh = W * .7, y - 800 * u, 440 * u, 560 * u; caja(cr, vx - vw / 2 - 24, vy - 24, vw + 48, vh + 48, 14); vol(cr, (250, 226, 190), 10); caja(cr, vx - vw / 2, vy, vw, vh, 6); plano(cr, (120, 200, 255), 7)
    cr.save(); caja(cr, vx - vw / 2, vy, vw, vh, 6); cr.clip(); grad(cr, vy, vy + vh, (70, 150, 250), (220, 240, 255)); nube(cr, vx - 60, vy + 330 * u, .7 * u); [(caja(cr, vx - vw / 2 + i * 120 * u, vy + vh - (90 + 40 * (i % 2)) * u, 110 * u, 300, 3), vol(cr, (250, 236, 214), 5), poli(cr, [(vx - vw / 2 + i * 120 * u - 8, vy + vh - (88 + 40 * (i % 2)) * u), (vx - vw / 2 + (i * 120 + 55) * u, vy + vh - (140 + 40 * (i % 2)) * u), (vx - vw / 2 + (i * 120 + 118) * u, vy + vh - (88 + 40 * (i % 2)) * u)]), vol(cr, (220, 90, 60), 5)) for i in range(4)]; cr.restore()
    linea(cr, [(vx, vy), (vx, vy + vh)], 20); linea(cr, [(vx, vy), (vx, vy + vh)], 10, (250, 226, 190)); linea(cr, [(vx - vw / 2, vy + vh * .45), (vx + vw / 2, vy + vh * .45)], 20); linea(cr, [(vx - vw / 2, vy + vh * .45), (vx + vw / 2, vy + vh * .45)], 10, (250, 226, 190))
    for i, (a, b, c) in enumerate(((.13, 700, (60, 150, 170)), (.3, 560, (190, 60, 80)))): caja(cr, W * a - 90 * u, y - b * u, 180 * u, 220 * u, 6); vol(cr, (240, 180, 50), 9); caja(cr, W * a - 66 * u, y - (b - 24) * u, 132 * u, 172 * u, 4); vol(cr, c, 6); elipse(cr, W * a, y - (b - 100) * u, 36 * u, 44 * u); vol(cr, PIEL, 6); ojos(cr, W * a, y - (b - 92) * u, 12 * u, "duda", (1, 0))
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (176, 104, 64), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 120, y + 4), (W / 2 + i * 310, H * 1.2)], 6, osc((176, 104, 64), .4), .8) for i in range(-9, 10)]
def tienda_dentro(cr, y=None, c=(255, 130, 60)):
    """SIMULACRO: interior de la tienda de campaña, con farolillo y la puerta abierta a la noche."""
    y = y or H * .66; grad(cr, 0, H, osc(c, .45), c, osc(c, .2)); X = W / 2
    for i in range(-6, 7): linea(cr, [(X, -200), (X + i * 260, y + 40)], 7, osc(c, .35), .6)
    poli(cr, [(X, 330), (X - 330, y), (X + 330, y)]); vol(cr, (30, 24, 110), 12, brillo=False); cr.save(); poli(cr, [(X, 336), (X - 326, y), (X + 326, y)]); cr.clip(); g = np.random.default_rng(4); grad(cr, 330, y, (24, 20, 100), (110, 60, 190)); [(elipse(cr, X + g.uniform(-300, 300), g.uniform(400, y), 4, 4), plano(cr, BLANCO)) for _ in range(50)]; pino(cr, X - 190, y + 10, .8); pino(cr, X + 220, y + 10, .7); cr.restore()
    for s in (-1, 1): suave(cr, [(X, 320), (X + s * 120, 700), (X + s * 330, y), (X + s * 440, y), (X + s * 250, 700)]); vol(cr, cla(c, .2), 9)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (90, 60, 160), 10, som=0, brillo=False)

# ---------- CUERPO EN JAQUE: Short C8 (chile) ----------
def matachile(cr, x, y, e=1.0, c=(236, 190, 40), n=6, semilla=1):
    """Planta de chiles con frutos colgando; (x, y) = donde sale de la tierra."""
    g = np.random.default_rng(semilla)
    with en(cr, x, y, e):
        sombra(cr, 0, 4, 120); linea(cr, [(0, 0), (6, -110), (-4, -230)], 26, INK, curva=True); linea(cr, [(0, 0), (6, -110), (-4, -230)], 14, (90, 130, 50), curva=True)
        for i in range(11):
            a = TAU * i / 11 + g.random() * .4; q = 60 + 70 * g.random(); px, py = math.cos(a) * q, -210 + math.sin(a) * q * .9
            with en(cr, px, py, .8 + .4 * g.random(), a): cr.move_to(-60, 0); cr.curve_to(-20, -44, 40, -34, 74, 0); cr.curve_to(40, 34, -20, 44, -60, 0); cr.close_path(); vol(cr, ((60, 170, 80), (80, 190, 90), (44, 148, 74))[i % 3], 7); linea(cr, [(-44, 0), (52, 0)], 4, (30, 110, 60))
        for i in range(n):
            px, py = -110 + 220 * (i + .5) / n, -170 + 60 * g.random() - 40 * (i % 2)
            with en(cr, px, py, 1, .2 * (g.random() - .5)): linea(cr, [(0, -34), (0, -8)], 9, (50, 130, 60)); cr.move_to(-20, -8); cr.curve_to(-32, 20, -20, 44, 4, 74); cr.curve_to(18, 44, 34, 18, 20, -8); cr.close_path(); vol(cr, c, 6)
def huerto(cr, y=None, semilla=21):
    """Huerto de chiles a pleno sol: granero rojo, valla blanca y surcos con matas."""
    y = y or H * .64; u = min(W, H) / 1080; grad(cr, 0, y, (30, 140, 245), (110, 210, 255), (255, 244, 200)); s = W * .9
    rayos(cr, s, y * .34, BLANCO, .1, 18); halo(cr, s, y * .34, 380 * u, (255, 246, 170), 1); elipse(cr, s, y * .34, 90 * u, 90 * u); vol(cr, (255, 226, 70), 8); [nube(cr, W * a, y * b, e * u) for a, b, e in ((.14, .2, 1.0), (.6, .5, .9))]
    suave(cr, [(-W, 2 * H), (-.2 * W, y - 150 * u), (W * .3, y - 240 * u), (W * .7, y - 170 * u), (W * 1.2, y - 260 * u), (2 * W, 2 * H)]); vol(cr, (120, 200, 90), 9, d=.03, som=.25)
    with en(cr, W * .8, y - 60 * u, u):                                                    # granero
        poli(cr, [(-170, 60), (-170, -200), (-110, -300), (0, -360), (110, -300), (170, -200), (170, 60)]); vol(cr, (226, 60, 54), 11); linea(cr, [(-190, -190), (-120, -308), (0, -372), (120, -308), (190, -190)], 34); linea(cr, [(-190, -190), (-120, -308), (0, -372), (120, -308), (190, -190)], 18, BLANCO)
        caja(cr, -80, -130, 160, 190, 6); vol(cr, (190, 40, 46), 9); linea(cr, [(-74, -124), (74, 54)], 12, BLANCO); linea(cr, [(74, -124), (-74, 54)], 12, BLANCO); caja(cr, -34, -262, 68, 68, 8); vol(cr, (70, 40, 70), 8)
    for i in range(-1, int(W / (90 * u)) + 2): caja(cr, i * 90 * u, y - 130 * u, 34 * u, 140 * u, 10); vol(cr, BLANCO, 6)
    for q in (-100, -50): cr.rectangle(-W, y + q * u, 3 * W, 22 * u); vol(cr, BLANCO, 6, som=.2)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (176, 104, 62), 9, som=0, brillo=False)
    for i in range(-8, 9): linea(cr, [(W / 2 + i * 130, y + 6), (W / 2 + i * 340, H * 1.2)], 16, osc((176, 104, 62), .3), .7)
    for i, x in enumerate((.03, .24, .5, .74, .98)): matachile(cr, W * x, y + 40 * u, .8 * u, (236, 190, 40) if i % 2 else (226, 44, 40), 5, i + semilla)
def lluvia_noche(cr, y=None):
    """Jardín de noche con lluvia: cielo azul morado, nubarrones, farola y setos. Las gotas se animan en la escena."""
    y = y or H * .64; u = min(W, H) / 1080; grad(cr, 0, y, (26, 24, 100), (60, 60, 170), (120, 110, 220))
    for k, c in enumerate(((44, 110, 120), (40, 130, 110))): suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 9, y - (250 - 110 * k) * u - 70 * (i % 2) * u) for i in range(10)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03, som=.3)
    [nube(cr, W * a, H * b, e * u, (130, 130, 210)) for a, b, e in ((.1, .1, 1.6), (.5, .06, 1.9), (.92, .11, 1.6), (.3, .17, 1.2), (.72, .18, 1.3))]
    fx = W * .88; linea(cr, [(fx, y + 10), (fx, y - 520 * u)], 34); linea(cr, [(fx, y + 10), (fx, y - 520 * u)], 18, (90, 90, 130)); halo(cr, fx, y - 570 * u, 330 * u, (255, 226, 130), .9); caja(cr, fx - 44 * u, y - 630 * u, 88 * u, 110 * u, 20); vol(cr, (255, 232, 140), 9); caja(cr, fx - 60 * u, y - 656 * u, 120 * u, 34 * u, 12); vol(cr, (90, 90, 130), 8)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (80, 110, 170), 9, som=0, brillo=False); g = np.random.default_rng(4)
    for i in range(16): f = g.random(); elipse(cr, g.random() * W, y + 40 + f * (H - y), 60 + 120 * f, 10 + 18 * f); plano(cr, (150, 180, 240), 0, .5)

# ---------- BILLETE SOLO IDA · mar del siglo XVI (B8 y B9) ----------
def bodega_nao(cr, y=None, semilla=31):
    """Bodega de una nao: costillas curvas de madera, ventanuco con mar, hamacas, farol y toneles al fondo."""
    y = y or H * .64; g = np.random.default_rng(semilla); u = min(W, H) / 1080; M1 = (150, 80, 62)
    grad(cr, 0, y, (74, 34, 70), (150, 76, 66), (196, 108, 70))
    for i in range(int(y / (92 * u)) + 1): cr.rectangle(-W, i * 92 * u, 3 * W, 88 * u); vol(cr, mez(M1, (190, 104, 70), g.random() * .5), 6, d=.05, som=.2, brillo=False)
    vx, vy = W * .74, y - 640 * u; elipse(cr, vx, vy, 120 * u, 120 * u); vol(cr, (230, 170, 80), 11); elipse(cr, vx, vy, 90 * u, 90 * u); vol(cr, (110, 206, 255), 8, brillo=False); cr.save(); elipse(cr, vx, vy, 88 * u, 88 * u); cr.clip(); cr.rectangle(vx - 200, vy + 14 * u, 400, 300); plano(cr, (24, 130, 200), 6); cr.restore(); halo(cr, vx, vy, 330 * u, (220, 244, 255), .5)
    for i in range(-1, int(W / (300 * u)) + 2): x = i * 300 * u + 60 * u; tubo(cr, [(x, -60), (x + 34 * u, y * .5), (x, y + 30)], 46 * u, (120, 62, 50), 8)
    caja(cr, -W, y * .13, 3 * W, 60 * u, 8); vol(cr, (110, 56, 48), 9)
    for x0, c in ((W * .1, (240, 220, 180)), (W * .42, (200, 220, 230))): suave(cr, [(x0, y - 520 * u), (x0 + 80 * u, y - 400 * u), (x0 + 200 * u, y - 400 * u), (x0 + 280 * u, y - 520 * u), (x0 + 200 * u, y - 440 * u), (x0 + 80 * u, y - 440 * u)]); vol(cr, c, 7)
    lx = W * .5; linea(cr, [(lx, y * .16), (lx, y * .27)], 8); caja(cr, lx - 34 * u, y * .27, 68 * u, 92 * u, 14); vol(cr, (255, 214, 110), 9); halo(cr, lx, y * .27 + 46 * u, 420 * u, (255, 206, 120), .6)
    for x, e in ((W * .04, .9), (W * .93, 1.0), (W * .8, .75)): barril(cr, x, y + 6, e * u)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (196, 116, 68), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 150, y + 5), (W / 2 + i * 380, H * 1.12)], 6, (124, 64, 50), .8) for i in range(-8, 9)]
def playa_tropical(cr, y=None, semilla=32):
    """Playa del trópico a pleno día: mar turquesa, islas verdes, palmeras, nubes y arena con conchas."""
    y = y or H * .64; g = np.random.default_rng(semilla); u = min(W, H) / 1080
    cielo_mar(cr, y - 330 * u, "dia")
    for x, w, h, c in ((W * .2, 330, 190, (60, 160, 110)), (W * .66, 420, 130, (90, 190, 130))): suave(cr, [(x - w * u, y - 316 * u), (x - w * .5 * u, y - (330 + h) * u), (x + w * .2 * u, y - (330 + h * .7) * u), (x + w * u, y - 316 * u)]); vol(cr, c, 8)
    suave(cr, [(-W, 2 * H), (-.2 * W, y - 60 * u), (W * .25, y - 20 * u), (W * .6, y - 70 * u), (W * 1.2, y - 20 * u), (2 * W, 2 * H)]); vol(cr, (190, 240, 240), 8, som=0); suave(cr, [(-W, 2 * H), (-.2 * W, y - 24 * u), (W * .25, y + 14 * u), (W * .6, y - 30 * u), (W * 1.2, y + 16 * u), (2 * W, 2 * H)]); vol(cr, (255, 220, 150), 9, som=0, brillo=False)
    palmera(cr, W * .03, y + 20, 1.35 * u); palmera(cr, W * .97, y + 10, 1.2 * u)
    for i in range(26): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 40 + f * (H - y), 20 + 70 * f, 5 + 10 * f); plano(cr, (236, 190, 120), 0, .7)
    for i in range(8): x, yy = g.uniform(0, W), g.uniform(y + 60, H * .95); elipse(cr, x, yy, 16, 12); vol(cr, ((255, 150, 140), BLANCO, (255, 200, 90))[i % 3], 5)
def puerto_sur(cr, y=None, semilla=33):
    """Puerto andaluz del siglo XVI al atardecer: casas blancas, torre, río dorado y muelle de piedra."""
    y = y or H * .64; g = np.random.default_rng(semilla); u = min(W, H) / 1080; cielo_mar(cr, y - 260 * u, "ocaso"); x = -60 * u; i = 0
    while x < W * .52:
        w = (120 + 70 * g.random()) * u; h = (150 + 130 * g.random()) * u; caja(cr, x, y - 250 * u - h, w, h + 20, 4); vol(cr, (255, 244, 224), 8, d=.05); poli(cr, [(x - 12, y - 246 * u - h), (x + w / 2, y - 300 * u - h), (x + w + 12, y - 246 * u - h)]); vol(cr, (220, 96, 60), 7); caja(cr, x + w * .35, y - 200 * u - h, 34 * u, 50 * u, 17); plano(cr, (70, 60, 120), 5); x += w + 6; i += 1
    with en(cr, W * .28, y - 250 * u, u): caja(cr, -56, -560, 112, 570, 4); vol(cr, (250, 214, 160), 9); caja(cr, -30, -520, 60, 90, 30); plano(cr, (90, 60, 110), 6); poli(cr, [(-70, -556), (0, -690), (70, -556)]); vol(cr, (60, 140, 170), 8); linea(cr, [(0, -690), (0, -750)], 9); caja(cr, -46, -390, 92, 16, 4); vol(cr, (220, 120, 80), 5)
    cr.rectangle(-W, y - 60 * u, 3 * W, 70 * u); vol(cr, (190, 150, 130), 9, som=.3); [linea(cr, [(q * 150 * u, y - 56 * u), (q * 150 * u, y)], 5, (120, 84, 90)) for q in range(-2, int(W / 150) + 3)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (226, 180, 140), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 170, y + 5), (W / 2 + i * 400, H * 1.12)], 5, (170, 120, 104)) for i in range(-7, 8)]; [linea(cr, [(-W, y + 50 + k * k * 26), (2 * W, y + 50 + k * k * 26)], 5, (170, 120, 104)) for k in range(6)]
    for q in (W * .62, W * .95): caja(cr, q - 24, y - 150 * u, 48, 110 * u, 14); vol(cr, (110, 80, 90), 8)
def costa_irlanda(cr, y=None, tormenta=True, semilla=34):
    """Playa del noroeste de Irlanda en 1588: montaña de cima plana, acantilados verdes, mar gris con espuma y arena mojada."""
    y = y or H * .64; g = np.random.default_rng(semilla); u = min(W, H) / 1080
    grad(cr, 0, y, *(((44, 34, 110), (96, 84, 170), (190, 160, 210)) if tormenta else ((90, 150, 230), (170, 210, 240), (250, 236, 210))))
    for i in range(18): nube(cr, g.uniform(-.1, 1.1) * W, g.uniform(.02, .42) * y, g.uniform(1.1, 2.3) * u, mez((86, 72, 150), (160, 140, 210), g.random()) if tormenta else (236, 240, 252))
    cr.rectangle(-W, y - 300 * u, 3 * W, 2 * H); vol(cr, (50, 100, 150) if tormenta else (60, 150, 190), 8, som=0, brillo=False)
    poli(cr, [(W * .42, y - 290 * u), (W * .5, y - 560 * u), (W * .56, y - 610 * u), (W * 1.3, y - 640 * u), (W * 1.5, y - 290 * u)]); vol(cr, (70, 130, 110), 10, som=.35); [linea(cr, [(W * q, y - 596 * u), (W * (q - .03), y - 300 * u)], 7, (44, 90, 96), .8) for q in (.62, .7, .78, .87, .96)]
    suave(cr, [(-W, y - 280 * u), (-.1 * W, y - 470 * u), (W * .16, y - 440 * u), (W * .3, y - 290 * u), (0, y - 270 * u)]); vol(cr, (80, 160, 90), 9)
    for k in range(5): yy = y - (270 - 52 * k) * u; linea(cr, [(x, yy + 12 * math.sin(x / 70 + k * 2)) for x in range(-100, W + 140, 40)], (8 + 3 * k) * u, (220, 240, 250), .75, curva=True)
    suave(cr, [(-W, 2 * H), (-.2 * W, y - 30 * u), (W * .3, y + 6 * u), (W * .7, y - 26 * u), (W * 1.2, y + 10 * u), (2 * W, 2 * H)]); vol(cr, (206, 176, 150) if tormenta else (236, 206, 160), 9, som=0, brillo=False)
    for i in range(26): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 40 + f * (H - y), 20 + 80 * f, 5 + 10 * f); plano(cr, (170, 140, 140), 0, .55)
def castillo_lago(cr, y=None, nevado=False, semilla=35, torre=True):
    """Castillo irlandés en un lago: torre de piedra, colinas y orilla de hierba (o todo nevado). torre=False: solo el lago."""
    y = y or H * .64; g = np.random.default_rng(semilla); u = min(W, H) / 1080
    grad(cr, 0, y, *(((60, 70, 170), (140, 150, 230), (226, 226, 250)) if nevado else ((40, 120, 220), (130, 200, 245), (255, 236, 190)))); [nube(cr, W * a, y * b, e * u, (226, 230, 250) if nevado else BLANCO) for a, b, e in ((.14, .2, 1.4), (.8, .13, 1.2), (.9, .36, 1.0))]
    for k, c in enumerate(((90, 150, 130), (70, 170, 90))): suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 7, y - (380 - 110 * k) * u - 80 * g.random() * u) for i in range(8)] + [(2 * W, 2 * H)]); vol(cr, mez(c, (236, 240, 255), .8) if nevado else c, 9, d=.03, som=.25)
    cr.rectangle(-W, y - 180 * u, 3 * W, 2 * H); vol(cr, (150, 190, 240) if nevado else (50, 150, 210), 8, som=0, brillo=False)
    if torre:
        with en(cr, W * .5, y - 130 * u, u):
            P = (196, 186, 200); suave(cr, [(-330, 30), (-240, -50), (240, -50), (330, 30), (0, 60)]); vol(cr, (240, 244, 255) if nevado else (90, 170, 80), 8)
            for x, w, h in ((-190, 110, 330), (0, 270, 560), (190, 110, 390)):
                caja(cr, x - w / 2, -h, w, h - 20, 4); vol(cr, P, 10, d=.06)
                n = 3 if w < 200 else 5; [(caja(cr, x - w / 2 - 8 + j * (w + 16) / n, -h - 44, (w + 16) / n * .62, 52, 4), vol(cr, P, 7)) for j in range(n)]
                if nevado: caja(cr, x - w / 2 - 10, -h - 8, w + 20, 22, 11); vol(cr, BLANCO, 5)
                for j in range(int(h / 60)): q = x - w * .32 + (j * 67) % (w * .6); caja(cr, q, -h + 40 + j * 54, 38, 20, 4); plano(cr, osc(P, .22), 0, .8)
            caja(cr, -44, -130, 88, 120, 44); vol(cr, (110, 62, 44), 8); [(caja(cr, q - 13, w_, 26, 66, 13), plano(cr, (255, 214, 110), 6)) for q, w_ in ((-60, -430), (60, -430), (0, -290), (-190, -240), (190, -290))]
            ba = -640; linea(cr, [(0, -600), (0, ba - 90)], 10); poli(cr, [(4, ba - 90), (110, ba - 60), (4, ba - 24)]); vol(cr, (60, 170, 90), 7)
    suave(cr, [(-W, 2 * H), (-.2 * W, y - 10 * u), (W * .3, y + 16 * u), (W * .7, y - 14 * u), (W * 1.2, y + 10 * u), (2 * W, 2 * H)]); vol(cr, (232, 238, 255) if nevado else (110, 190, 90), 9, som=0, brillo=False)
    for i in range(24):
        f = g.random(); x, yy = g.uniform(-.05, 1.05) * W, y + 40 + f * (H - y)
        if nevado: elipse(cr, x, yy, 60 + 90 * f, 12 + 16 * f); plano(cr, (196, 208, 246), 0, .6)
        else: [linea(cr, [(x + q, yy), (x + q * 1.8, yy - 26 - 20 * f)], 6, (60, 140, 70)) for q in (-12, 0, 12)]
def nao(cr, x, y, e=1.0, r=0.0, t=0.0, c=(150, 84, 50), ex=1, velas=True, cruz=True):
    """Nao o galeón del siglo XVI de lado, con castillos altos y cruces rojas en las velas. (x, y) = línea de flotación; proa a la derecha."""
    with en(cr, x, y, e, r, ex):
        h = 10 * math.sin(t * 2.2)
        for mx, mh, w in ((-210, 400, 84), (0, 520, 128), (210, 420, 96)):
            linea(cr, [(mx, -90), (mx, -90 - mh)], 26); linea(cr, [(mx, -90), (mx, -90 - mh)], 13, (170, 104, 60))
            if velas:
                for j in range(2):
                    top = -70 - mh + j * mh * .42; hh = mh * .37; q = w * (.78 + .22 * j)
                    cr.move_to(mx - q, top); cr.line_to(mx + q, top); cr.curve_to(mx + q * 1.25 + h, top + hh * .4, mx + q * 1.2 + h, top + hh * .8, mx + q, top + hh); cr.curve_to(mx + q * .4, top + hh * .84, mx - q * .4, top + hh * .84, mx - q, top + hh); cr.curve_to(mx - q * .8 + h, top + hh * .7, mx - q * .8 + h, top + hh * .3, mx - q, top); cr.close_path(); vol(cr, (255, 244, 214), 8)
                    if cruz and j: linea(cr, [(mx + h * .5, top + hh * .16), (mx + h * .5, top + hh * .74)], 17, ROJO); linea(cr, [(mx - q * .5, top + hh * .44), (mx + q * .6, top + hh * .44)], 17, ROJO)
            else: linea(cr, [(mx - w, -10 - mh), (mx + w, 10 - mh)], 14)
            poli(cr, [(mx, -92 - mh), (mx - 70, -80 - mh + h), (mx, -62 - mh)]); vol(cr, ROJO, 5)
        cr.move_to(-350, -230); cr.line_to(-190, -210); cr.line_to(-170, -104); cr.line_to(170, -104); cr.line_to(196, -176); cr.line_to(330, -190); cr.curve_to(320, -60, 250, 50, 170, 62); cr.line_to(-240, 62); cr.curve_to(-310, 30, -340, -90, -350, -230); cr.close_path(); vol(cr, c, 10)
        linea(cr, [(-336, -140), (-170, -72), (180, -72), (312, -120)], 16, (255, 196, 80)); [(caja(cr, -230 + i * 80, -46, 36, 34, 5), vol(cr, (70, 34, 50), 5)) for i in range(6)]; linea(cr, [(320, -170), (450, -250)], 22); linea(cr, [(320, -170), (450, -250)], 11, (170, 104, 60))
def oleaje(cr, y, t, c=(24, 130, 200), amp=18, f=0.0, larga=360, a=1.0):
    """Banda de mar en movimiento que tapa lo que queda debajo de y."""
    l = cla(c, .7); p = [(x, y + amp * math.sin(x / larga * TAU + t * 1.8 + f) + amp * .4 * math.sin(x / larga * 2.6 * TAU - t * 2.4 + f)) for x in range(-160, W + 200, 40)]
    cr.move_to(-160, H * 1.3); [cr.line_to(*q) for q in p]; cr.line_to(W + 200, H * 1.3); cr.close_path(); g = cairo.LinearGradient(0, y - amp, 0, y + 420); A, B = mez(c, l, .2), osc(c, .32)
    g.add_color_stop_rgba(0, *[z / 255 for z in A], a); g.add_color_stop_rgba(1, *[z / 255 for z in B], a); cr.set_source(g); cr.fill(); linea(cr, p, 10, l, .9); linea(cr, [(x, yy + 22) for x, yy in p], 5, l, .35)
def rata(cr, x, y, e=1.0, t=0.0, expr="normal", mira=(0, 0), ex=1, corre=False, r=0.0):
    """Rata gris con cara, de lado (hocico a la derecha), patas en y."""
    with en(cr, x, y, e, r, ex):
        s = 16 * math.sin(t * 22) if corre else 0; G = (150, 140, 170); sombra(cr, 0, 2, 130, .4)
        tubo(cr, [(-110, -40), (-190, -30 + 14 * math.sin(t * 5)), (-230, -110 + 20 * math.sin(t * 5))], 14, ROSA, 6)
        for q, sg in ((-60, 1), (-20, -1), (40, 1), (74, -1)): tubo(cr, [(q, -30), (q + s * sg * .5, -14), (q + s * sg, -4)], 18, ROSA, 6)
        suave(cr, [(-130, -20), (-120, -110), (-30, -150), (70, -120), (110, -50), (60, -14)]); vol(cr, G, 9); elipse(cr, 20, -40, 60, 26); plano(cr, cla(G, .5), 0, .6)
        for a in (54, 128): elipse(cr, a, -190, 34, 36); vol(cr, G, 8); elipse(cr, a + 2, -188, 18, 20); plano(cr, ROSA)
        suave(cr, [(30, -110), (40, -180), (110, -190), (170, -130), (196, -96), (150, -70), (70, -64)]); vol(cr, G, 9); ojos(cr, 104, -134, 20, expr, mira, t, G); elipse(cr, 194, -98, 14, 12); vol(cr, ROSA, 5)
        caja(cr, 146, -76, 18, 22, 4); plano(cr, BLANCO, 4); [linea(cr, [(170, -92 + q * 8), (226, -100 + q * 22)], 4, INK, .8) for q in (-1, 0, 1)]

# ---------- SIMULACRO: Short Y14 (el anillo) ----------
def aseo(cr, y=None, pared=(255, 120, 160)):
    """SIMULACRO: cuarto de baño rosa: azulejos, espejo ovalado con bombillas, toallero, ventanuco y suelo de damas. El lavabo se dibuja en la escena."""
    y = y or H * .68; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .3), pared, cla(pared, .35))
    for i in range(-1, int(W / 120) + 2):
        for j in range(-1, int(y / 84) + 1): caja(cr, i * 120 + (j % 2) * 60 - 60, j * 84 + 5, 110, 74, 10); plano(cr, BLANCO, 0, .20 if (i * 3 + j) % 4 else .36)
    cr.rectangle(-W, y - 330 * u, 3 * W, 34 * u); vol(cr, (120, 60, 190), 8, som=0)
    mx, my = W * .64, y - 660 * u; elipse(cr, mx, my, 214 * u, 250 * u); vol(cr, (255, 200, 50), 11); elipse(cr, mx, my, 180 * u, 216 * u); vol(cr, (150, 220, 255), 8, som=.15)
    for q in (-60, 10): linea(cr, [(mx + (q - 60) * u, my + 60 * u), (mx + (q + 50) * u, my - 90 * u)], 20 * u, BLANCO, .55)
    for i in range(7): a = TAU * (.56 + i * .063); elipse(cr, mx + math.cos(a) * 214 * u, my + math.sin(a) * 250 * u, 20 * u, 20 * u); vol(cr, (255, 250, 200), 6)
    vx, vy = W * .16, y - 900 * u; caja(cr, vx - 120 * u, vy, 240 * u, 250 * u, 16); vol(cr, BLANCO, 10); caja(cr, vx - 94 * u, vy + 26 * u, 188 * u, 198 * u, 8); plano(cr, CIELO, 7); cr.save(); caja(cr, vx - 90 * u, vy + 30 * u, 180 * u, 190 * u, 6); cr.clip(); nube(cr, vx - 20 * u, vy + 130 * u, .5 * u); cr.restore(); linea(cr, [(vx, vy + 26 * u), (vx, vy + 224 * u)], 12, BLANCO)
    linea(cr, [(-10, y - 500 * u), (W * .24, y - 500 * u)], 24); linea(cr, [(-10, y - 500 * u), (W * .24, y - 500 * u)], 12, METAL)
    for x, w, c in ((W * .02, 100, (60, 200, 200)), (W * .13, 110, AMARILLO)): caja(cr, x, y - 506 * u, w * u, 260 * u, 10); vol(cr, c, 8); caja(cr, x, y - 310 * u, w * u, 22 * u, 2); plano(cr, BLANCO, 0, .7)
    damas(cr, y, (255, 240, 246), (150, 110, 230))
def magma(cr, y=None, semilla=41):
    """SIMULACRO: la Tierra recién hecha: cielo rojo y morado, volcanes, ríos de lava y suelo de roca negra agrietada."""
    y = y or H * .66; g = np.random.default_rng(semilla); grad(cr, 0, y, (60, 20, 100), (200, 50, 110), (255, 160, 70))
    for i in range(80): r = 1.5 + 3 * g.random(); elipse(cr, g.random() * W, g.random() * y * .5, r, r); plano(cr, BLANCO, 0, .7)
    for x, h, w in ((W * .16, 470, 330), (W * .84, 380, 300), (W * .52, 250, 260)):
        halo(cr, x, y - h, 260, (255, 180, 60), .8); poli(cr, [(x - w, y + 40), (x - 66, y - h), (x + 66, y - h), (x + w, y + 40)]); vol(cr, (110, 50, 110), 10, d=.06)
        suave(cr, [(x - 60, y - h - 8), (x + 60, y - h - 8), (x + 46, y - h * .6), (x + 70, y - h * .3), (x + 10, y - h * .42), (x - 20, y - h * .2), (x - 30, y - h * .6)]); vol(cr, (255, 120, 30), 8)
        for k in range(4): elipse(cr, x + 40 * math.sin(k * 2) + 24 * k, y - h - 60 - 70 * k, 60 + 16 * k, 46 + 12 * k); vol(cr, (150, 90, 150), 7, som=.2)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (90, 46, 100), 10, som=0, brillo=False)
    for i in range(9):
        f = g.random(); x, yy = g.uniform(-.05, 1.05) * W, y + 50 + f * (H - y); s = 60 + 90 * f; p = [(x + (k - 2) * s, yy + g.uniform(-26, 26)) for k in range(5)]; linea(cr, p, 26 + 14 * f); linea(cr, p, 12 + 9 * f, (255, 130, 30))
    for i in range(10): roca(cr, g.random() * W, y + 30 + g.random() * (H - y), 16 + 26 * g.random(), (130, 80, 140), i)
def recibidor(cr, y=None, pared=(60, 180, 200)):
    """SIMULACRO: entrada de casa: papel de rayas, perchero con abrigo, cuadro torcido, planta y felpudo. La puerta se dibuja en la escena (se abre)."""
    y = y or H * .68; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .3), pared, cla(pared, .3))
    for i in range(-1, int(W / 100) + 2): cr.rectangle(i * 100, -H, 46, y + H); plano(cr, BLANCO, 0, .13)
    with en(cr, W * .2, y - 700 * u, u, -.07): caja(cr, -120, -100, 240, 200, 10); vol(cr, (255, 190, 50), 10); caja(cr, -94, -74, 188, 148, 4); plano(cr, (60, 40, 150), 6); planeta(cr, 0, 0, 40, (255, 130, 100), (255, 220, 120))
    linea(cr, [(W * .06, y - 470 * u), (W * .34, y - 470 * u)], 34); linea(cr, [(W * .06, y - 470 * u), (W * .34, y - 470 * u)], 20, MADERA)
    for x, c in ((W * .11, (255, 90, 110)), (W * .27, (150, 100, 230))): suave(cr, [(x - 30, y - 470 * u), (x + 30, y - 470 * u), (x + 66, y - 180 * u), (x, y - 160 * u), (x - 66, y - 180 * u)]); vol(cr, c, 9)
    cr.rectangle(-W, y - 40 * u, 3 * W, 42 * u); vol(cr, BLANCO, 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (216, 130, 80), 9, som=0, brillo=False)
    for i in range(-9, 10): linea(cr, [(W / 2 + i * 130, y + 4), (W / 2 + i * 330, H * 1.2)], 6, osc((216, 130, 80), .4), .8)
    elipse(cr, W * .56, y + 170 * u, 380 * u, 80 * u); vol(cr, (240, 80, 120), 9, d=.04); elipse(cr, W * .56, y + 170 * u, 320 * u, 60 * u); col(cr, AMARILLO); cr.set_line_width(9); cr.stroke()
# ---------- GOLPE MAESTRO: largo L2 (Amberes, 2003) ----------
def bosque(cr, y=None, noche=False, semilla=41):
    """Bosque belga de invierno: troncos gruesos, niebla, barro y hojas secas."""
    y = y or H * .66; g = np.random.default_rng(semilla); C = ((26, 22, 90), (70, 50, 150), (150, 90, 180)) if noche else ((120, 200, 235), (190, 230, 220), (255, 236, 180)); grad(cr, 0, y, *C)
    halo(cr, W * .7, 260, 520, (255, 246, 190), .55); [(elipse(cr, g.uniform(0, W), g.uniform(0, 420), 4, 4), plano(cr, BLANCO)) for _ in range(30 if noche else 0)]
    for f, c in ((.45, (90, 90, 170) if noche else (130, 190, 180)), (.7, (64, 60, 130) if noche else (80, 150, 130))):
        for i in range(int(13 / f) - 6): x = -120 + i * 300 * f + g.uniform(-40, 40); w = 60 * f; tubo(cr, [(x, y + 20), (x + g.uniform(-20, 20), y - 400), (x + g.uniform(-40, 40), -60)], w, c, 6)
        suave(cr, [(-W, y + 60)] + [(i * 150, y - 60 * f - 40 * ((i * 7) % 3)) for i in range(-1, 16)] + [(2 * W, y + 60)]); vol(cr, mez(c, (60, 170, 90), .45), 8, som=0, brillo=False)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (92, 64, 110) if noche else (150, 98, 62), 10, som=0, brillo=False, d=.02)
    for i in range(9): elipse(cr, g.uniform(0, W), g.uniform(y + 60, H), g.uniform(70, 170), 18); plano(cr, (70, 46, 90) if noche else (118, 74, 52), 5)
    for i in range(70): x, yy = g.uniform(-60, W + 60), g.uniform(y + 12, H * 1.08); c = ((230, 130, 40), (214, 80, 50), (240, 180, 60), (120, 150, 60))[i % 4]; suave(cr, [(x - 20, yy), (x, yy - 11), (x + 22, yy - 2), (x, yy + 10)]); plano(cr, osc(c, .4) if noche else c, 4)
    for x, e in ((W * .02, 1.0), (W * .97, 1.15)):
        tubo(cr, [(x, y + 190), (x + 14, y - 300), (x - 10, -160)], 130 * e, (110, 70, 110) if noche else (160, 100, 66), 10); [linea(cr, [(x - 30 + 24 * (i % 3), y + 100 - i * 90), (x - 26 + 24 * (i % 3), y + 50 - i * 90)], 7, (70, 40, 60), .7) for i in range(9)]; tubo(cr, [(x, y - 330), (x + (90 if x < W / 2 else -90), y - 420), (x + (190 if x < W / 2 else -190), y - 520)], 40, (110, 70, 110) if noche else (160, 100, 66), 8)
def calle_amberes(cr, y=None, noche=False, semilla=42):
    """Barrio de los diamantes: casas flamencas con fachada escalonada, letreros con una gema, la torre de la catedral y adoquines."""
    y = y or H * .68; g = np.random.default_rng(semilla); grad(cr, 0, y, *(((20, 16, 86), (70, 50, 170), (210, 110, 200)) if noche else ((70, 170, 250), (150, 215, 255), (255, 240, 210))))
    if noche: halo(cr, W * .16, 190, 300, (255, 250, 200), .8); elipse(cr, W * .16, 190, 70, 70); vol(cr, (255, 246, 196), 8); [(elipse(cr, g.uniform(0, W), g.uniform(0, 380), 4, 4), plano(cr, BLANCO)) for _ in range(40)]
    else: [nube(cr, W * a, b, e) for a, b, e in ((.12, 150, .9), (.5, 90, .7), (.86, 170, .9))]
    with en(cr, W * .63, y - 330): caja(cr, -58, -260, 116, 300, 6); vol(cr, (214, 190, 170), 8); caja(cr, -42, -360, 84, 110, 6); vol(cr, (226, 204, 180), 8); poli(cr, [(-46, -356), (0, -520), (46, -356)]); vol(cr, (110, 120, 170), 8); elipse(cr, 0, -190, 34, 34); vol(cr, AMARILLO, 6); linea(cr, [(0, -212), (0, -190), (16, -182)], 6)
    x = -90; i = 0
    while x < W + 60:
        w = (230, 200, 260, 214)[i % 4]; h = (470, 400, 520, 440)[(i * 3) % 4]; c = ((226, 92, 76), (250, 190, 90), (90, 160, 190), (240, 150, 120), (150, 110, 190))[i % 5]; c = osc(c, .3) if noche else c; n = 4; p = [(x, y)]
        for k in range(n): p += [(x + w * .13 * k, y - h - k * 44), (x + w * .13 * (k + 1), y - h - k * 44)] if k < n - 1 else [(x + w * .13 * k, y - h - k * 44)]
        p += [(2 * x + w - a, b) for a, b in p[::-1]]; poli(cr, p); vol(cr, c, 9, d=.05); f = lambda q: (255, 226, 120) if noche and q % 3 else (110, 180, 220) if not noche else (50, 50, 120)
        [(caja(cr, x + w * .16 + a * w * .38, y - h + 34 + b * 130, w * .28, 88, 6), vol(cr, f(a + b + i), 7), linea(cr, [(x + w * .30 + a * w * .38, y - h + 38 + b * 130), (x + w * .30 + a * w * .38, y - h + 118 + b * 130)], 5)) for a in range(2) for b in range(int((h - 200) / 130) + 1)]
        caja(cr, x + 14, y - 150, w - 28, 150, 6); vol(cr, (250, 240, 214) if not noche else (150, 150, 200), 8); caja(cr, x + 6, y - 196, w - 12, 50, 8); vol(cr, ((40, 60, 150), (120, 30, 90), (20, 120, 110))[i % 3], 7)
        with en(cr, x + w / 2, y - 171, .34): poli(cr, [(-50, -18), (-28, -48), (28, -48), (50, -18), (0, 48)]); vol(cr, (150, 240, 255), 12)
        [linea(cr, [(x + 30 + q * (w - 60) / 4, y - 140), (x + 30 + q * (w - 60) / 4, y - 10)], 4, INK, .35) for q in range(5)]; x += w + 6; i += 1
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (110, 100, 160) if noche else (196, 184, 196), 10, som=0, brillo=False)
    for j in range(7): yy = y + 26 + j * j * 8 + j * 22; [(caja(cr, q * (90 + j * 16) + (j % 2) * 50 - 100, yy, 74 + j * 14, 14 + j * 5, 8), plano(cr, osc((110, 100, 160), .25) if noche else (172, 158, 178), 0, .8)) for q in range(24)]
def antesala(cr, y=None, pared=(120, 80, 200)):
    """Pasillo blindado del sótano: paneles, luces de tira, rayas de peligro y suelo de rejilla."""
    y = y or H * .72; grad(cr, 0, y, osc(pared, .55), pared, cla(pared, .15))
    for i in range(-1, 9): caja(cr, i * 250 - 60, 60, 238, y - 90, 14); vol(cr, mez(pared, (150, 150, 220), .18 + .1 * (i % 2)), 7, som=.15, d=.03); [(elipse(cr, i * 250 - 60 + a, 60 + b, 7, 7), plano(cr, osc(pared, .5))) for a in (20, 218) for b in (22, y - 112)]
    for x in (W * .2, W * .8): caja(cr, x - 170, 20, 340, 34, 16); vol(cr, (255, 250, 200), 7); poli(cr, [(x - 160, 54), (x + 160, 54), (x + 420, y), (x - 420, y)]); col(cr, (255, 246, 180), .13); cr.fill()
    cr.rectangle(-W, y - 40, 3 * W, 44); vol(cr, AMARILLO, 7, som=0); [(poli(cr, [(i * 80, y - 38), (i * 80 + 40, y - 38), (i * 80 + 16, y + 2), (i * 80 - 24, y + 2)]), plano(cr, INK)) for i in range(-4, 30)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (92, 84, 150), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 190, y + 6), (W / 2 + i * 430, H * 1.12)], 5, (60, 50, 110)) for i in range(-7, 8)]; [linea(cr, [(-W, y + 40 + k * k * 22), (2 * W, y + 40 + k * k * 22)], 5, (60, 50, 110)) for k in range(5)]
def supermercado(cr, y=None):
    """Tienda de barrio: estanterías llenas de botes, embutidos colgando y suelo claro."""
    y = y or H * .7; grad(cr, 0, y, (30, 150, 120), (90, 210, 170), (180, 240, 200)); g = np.random.default_rng(43)
    for s in range(3):
        x0 = 60 + s * 640; caja(cr, x0, 130, 560, y - 130, 10); vol(cr, (255, 246, 220), 9)
        for j in range(4):
            yy = 250 + j * 135; q = x0 + 24
            while q < x0 + 500: w = g.integers(38, 64); h = g.integers(60, 100); c = ((240, 80, 70), (255, 196, 50), (70, 150, 240), (150, 90, 210), (80, 190, 90), (255, 140, 60))[int(g.integers(6))]; caja(cr, q, yy - h, w, h, 8); vol(cr, c, 5); caja(cr, q + 6, yy - h * .62, w - 12, h * .3, 3); plano(cr, BLANCO); q += w + 8
            caja(cr, x0 - 6, yy, 572, 18, 4); vol(cr, (200, 130, 80), 6)
    cr.rectangle(-W, 34, 3 * W, 16); vol(cr, METAL, 6)
    for i in range(12): x = 90 + i * 165; linea(cr, [(x, 48), (x, 70)], 6); caja(cr, x - 20, 66, 40, 120, 20); vol(cr, (196, 50, 60), 7); [linea(cr, [(x - 18, 90 + 26 * k), (x + 18, 98 + 26 * k)], 4, (255, 226, 200)) for k in range(4)]
    damas(cr, y, (240, 250, 240), (150, 210, 190))
def juzgado(cr, y=None, c=(150, 84, 50)):
    """Sala de un tribunal: paneles de madera, balanza dorada y cortinas."""
    y = y or H * .7; grad(cr, 0, y, osc(c, .3), c, cla(c, .2))
    for i in range(-1, 9): caja(cr, i * 240 + 20, 90, 200, y - 190, 8); vol(cr, cla(c, .08), 8, d=.04); caja(cr, i * 240 + 50, 130, 140, y - 270, 6); vol(cr, osc(c, .12), 6, d=.04)
    for sg, x in ((1, 0), (-1, W)): poli(cr, [(x, -40), (x + sg * 230, -40), (x + sg * 150, y * .5), (x + sg * 70, y), (x, y)]); vol(cr, (190, 30, 60), 10, d=.1); [linea(cr, [(x + sg * (60 + 50 * k), -20), (x + sg * (30 + 26 * k), y - 20)], 6, (130, 14, 46), .8) for k in range(3)]
    with en(cr, W / 2, 210): linea(cr, [(0, -90), (0, 90)], 26); linea(cr, [(0, -90), (0, 90)], 13, AMARILLO); linea(cr, [(-130, -60), (130, -60)], 26); linea(cr, [(-130, -60), (130, -60)], 13, AMARILLO); [(linea(cr, [(sg * 130 - 44, 30), (sg * 130, -58), (sg * 130 + 44, 30)], 6), cr.new_sub_path(), cr.arc(sg * 130, 28, 54, 0, TAU / 2), cr.close_path(), vol(cr, AMARILLO, 7)) for sg in (-1, 1)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (120, 40, 70), 9, som=0, brillo=False); cr.rectangle(-W, y - 24, 3 * W, 30); vol(cr, (244, 178, 30), 7, som=0); [linea(cr, [(W / 2 + i * 200, y + 8), (W / 2 + i * 440, H * 1.1)], 5, (90, 26, 56)) for i in range(-6, 7)]
def aeropuerto(cr, y=None):
    """Terminal: ventanal con pista, aviones y torre de control."""
    y = y or H * .7; grad(cr, 0, y, (60, 150, 240), (140, 214, 255), (255, 226, 190)); [nube(cr, a, b, e) for a, b, e in ((260, 200, 1), (900, 150, .8), (1600, 230, 1.1))]; cr.rectangle(-W, y - 190, 3 * W, 260); vol(cr, (120, 190, 120), 7, som=0); cr.rectangle(-W, y - 130, 3 * W, 120); vol(cr, (110, 110, 150), 7, som=0); [(caja(cr, i * 200, y - 84, 110, 14, 4), plano(cr, BLANCO)) for i in range(11)]
    caja(cr, 1500, y - 470, 60, 300, 6); vol(cr, (230, 226, 240), 8); poli(cr, [(1450, y - 560), (1610, y - 560), (1580, y - 460), (1480, y - 460)]); vol(cr, (70, 190, 230), 8)
    with en(cr, 640, y - 150): suave(cr, [(-330, -60), (-250, -100), (200, -100), (320, -50), (240, -20), (-260, -20)]); vol(cr, BLANCO, 9); poli(cr, [(-320, -70), (-370, -210), (-290, -210), (-220, -92)]); vol(cr, ROJO, 8); poli(cr, [(-40, -50), (-150, 40), (-60, 40), (90, -50)]); vol(cr, (190, 200, 226), 8); [(elipse(cr, -180 + 46 * i, -66, 12, 12), vol(cr, (60, 120, 200), 4)) for i in range(9)]
    for x in range(-60, W + 200, 380): caja(cr, x, -40, 34, y + 40, 4); vol(cr, (226, 230, 244), 8)
    cr.rectangle(-W, y - 40, 3 * W, 44); vol(cr, (226, 230, 244), 8, som=0); damas(cr, y, (230, 236, 250), (190, 200, 230))
def autopista(cr, y=None):
    """Autopista de noche: quitamiedos, farolas y pinos."""
    y = y or H * .68; grad(cr, 0, y, (18, 14, 80), (60, 40, 150), (190, 90, 180)); g = np.random.default_rng(44); [(elipse(cr, g.uniform(0, W), g.uniform(0, 420), 4, 4), plano(cr, BLANCO)) for _ in range(50)]; elipse(cr, 1500, 200, 80, 80); vol(cr, (255, 246, 196), 8)
    [pino(cr, i * 150 - 30, y - 10 + 20 * (i % 2), .8 + .3 * ((i * 5) % 3) / 2, (50, 80, 130)) for i in range(15)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (74, 66, 120), 9, som=0, brillo=False); cr.rectangle(-W, y - 54, 3 * W, 34); vol(cr, (200, 206, 230), 8, som=0); [(caja(cr, i * 210, y - 50, 24, 70, 4), vol(cr, METAL, 6)) for i in range(-1, 11)]
    for x in (240, 1240): caja(cr, x, y - 520, 22, 500, 6); vol(cr, METAL, 7); caja(cr, x - 6, y - 534, 150, 26, 12); vol(cr, METAL, 7); halo(cr, x + 130, y - 490, 260, (255, 236, 150), .8); poli(cr, [(x + 90, y - 506), (x + 160, y - 506), (x + 400, y + 60), (x - 130, y + 60)]); col(cr, (255, 240, 160), .14); cr.fill()
    cr.rectangle(-W, H * .985, 3 * W, 16); plano(cr, BLANCO)
def comisaria(cr, y=None, pared=(40, 90, 180)):
    """Sala de detectives: corcho con fotos e hilos, persianas y flexos."""
    y = y or H * .7; grad(cr, 0, y, osc(pared, .4), pared, cla(pared, .15)); caja(cr, 90, 110, 330, 380, 8); vol(cr, (250, 214, 130), 9); [linea(cr, [(100, 140 + 32 * i), (410, 140 + 32 * i)], 12, BLANCO) for i in range(11)]
    caja(cr, 560, 80, 1060, 520, 10); vol(cr, (214, 150, 90), 14, d=.03); g = np.random.default_rng(45); q = [(660 + 215 * i, 190 + 210 * j + g.uniform(-16, 16)) for j in range(2) for i in range(5)]
    [linea(cr, [q[a], q[b]], 5, ROJO) for a, b in ((0, 6), (6, 2), (2, 8), (8, 4), (1, 7), (5, 1), (3, 9))]
    for i, (x, yy) in enumerate(q):
        with en(cr, x, yy, 1, g.uniform(-.1, .1)): caja(cr, -62, -68, 124, 140, 4); vol(cr, BLANCO, 6); caja(cr, -50, -56, 100, 90, 3); vol(cr, ((120, 200, 230), (255, 190, 120), (170, 220, 140))[i % 3], 4); elipse(cr, 0, 20, 34, 22); plano(cr, (90, 70, 130)); elipse(cr, 0, -14, 20, 23); plano(cr, PIEL, 3); elipse(cr, 0, -66, 9, 9); vol(cr, ROJO, 3)
    cr.rectangle(-W, y - 24, 3 * W, 30); vol(cr, BLANCO, 7, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (70, 80, 140), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 190, y + 6), (W / 2 + i * 430, H * 1.1)], 5, (46, 50, 104)) for i in range(-6, 7)]
def nave(cr, y=None):
    """Nave industrial abandonada: cerchas, cristales rotos, bidones y telarañas."""
    y = y or H * .7; grad(cr, 0, y, (60, 60, 110), (120, 120, 160), (220, 180, 150))
    for i in range(6): x = 40 + i * 320; caja(cr, x, 150, 250, 270, 6); vol(cr, (255, 206, 130), 9); [linea(cr, [(x + 62 * k, 154), (x + 62 * k, 416)], 7) for k in (1, 2, 3)]; linea(cr, [(x, 285), (x + 250, 285)], 7); poli(cr, [(x + 70, 160), (x + 120, 200), (x + 90, 260), (x + 66, 230)]); plano(cr, (70, 60, 120))
    for i in range(-1, 6): x = i * 400; [linea(cr, p, w, c) for w, c in ((34, INK), (20, (200, 90, 60))) for p in ([(x, 110), (x + 200, 20), (x + 400, 110)], [(x, 110), (x + 400, 110)], [(x + 200, 20), (x + 200, 110)])]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (140, 130, 150), 9, som=0, brillo=False); grietas(cr, 500, y + 130, 200, 7, 3); grietas(cr, 1500, y + 200, 240, 7, 5)
    for x, c in ((90, (40, 130, 200)), (210, (230, 120, 40)), (1810, (90, 170, 90))): caja(cr, x - 56, y - 130, 112, 170, 14); vol(cr, c, 9); [linea(cr, [(x - 54, y - 90 + 60 * k), (x + 54, y - 90 + 60 * k)], 7) for k in range(2)]
def lago_helado(cr, y=None, semilla=41):
    """Lago helado una mañana de sol: cielo turquesa y rosa, picos nevados, bosque, cabaña con humo, orilla de nieve y placa de hielo con marcas de patines."""
    y = y or H * .56; u = min(W, H) / 1080; g = np.random.default_rng(semilla)
    grad(cr, 0, y, (40, 150, 240), (120, 214, 255), (255, 206, 214)); s = W * .2; halo(cr, s, y * .34, 420 * u, (255, 244, 200), .95); elipse(cr, s, y * .34, 74 * u, 74 * u); plano(cr, (255, 250, 220))
    for q, r, e in ((.62, .22, 1.2), (.95, .4, 1.0), (.4, .48, .7)): nube(cr, W * q, y * r, e * u, (255, 250, 252))
    for x, h, c in ((.02, 430, (130, 130, 214)), (.5, 380, (150, 150, 230)), (.92, 500, (120, 124, 206))):
        a, b = W * x, y - h * u; poli(cr, [(a - 420 * u, y + 40), (a, b), (a + 430 * u, y + 40)]); vol(cr, c, 9, d=.04)
        poli(cr, [(a - 118 * u, b + 128 * u), (a, b), (a + 122 * u, b + 128 * u), (a + 60 * u, b + 104 * u), (a + 20 * u, b + 150 * u), (a - 30 * u, b + 104 * u), (a - 66 * u, b + 150 * u)]); vol(cr, (250, 252, 255), 7, d=.05)
    for i in range(12): pino(cr, (-40 + i * 106) * W / 1080, y + 4, (.44 + .26 * g.random()) * u, mez((30, 140, 120), (50, 90, 170), .5 * g.random()))
    with en(cr, W * .77, y + 14, u):                                          # cabaña
        caja(cr, -120, -150, 240, 160, 8); vol(cr, (214, 110, 60), 9); [linea(cr, [(-114, -110 + 38 * i), (114, -110 + 38 * i)], 5, (130, 60, 40), .7) for i in range(3)]
        caja(cr, 50, -290, 44, 90, 6); vol(cr, (170, 70, 70), 8); poli(cr, [(-156, -138), (0, -262), (156, -138)]); vol(cr, (252, 253, 255), 9); caja(cr, -84, -104, 66, 58, 8); vol(cr, (255, 226, 120), 7); caja(cr, 20, -96, 64, 106, 8); vol(cr, (150, 70, 40), 7)
        for i in range(4): elipse(cr, 74 + 26 * i, -320 - 46 * i, 24 + 10 * i, 20 + 8 * i); plano(cr, BLANCO, 0, .75 - .13 * i)
    suave(cr, [(-W, 2 * H), (-.2 * W, y - 8), (W * .2, y - 26), (W * .55, y + 4), (W * .9, y - 18), (1.3 * W, y), (2 * W, 2 * H)]); vol(cr, (250, 252, 255), 9, d=.02, som=.2)
    yy = y + 64 * u; suave(cr, [(-W, 2.2 * H), (-.3 * W, yy + 16), (W * .1, yy), (W * .5, yy + 14), (W * .9, yy - 4), (1.4 * W, yy + 14), (2 * W, 2.2 * H)]); vol(cr, (150, 220, 250), 9, d=.01, som=0, brillo=False)
    for i in range(16): f = g.random() ** 1.3; a = g.uniform(-.1, 1) * W; b = yy + 40 + f * (H * 1.05 - yy); poli(cr, [(a, b), (a + 180 + 200 * f, b - 14 - 20 * f), (a + 250 + 240 * f, b - 8), (a + 70 + 60 * f, b + 14 + 14 * f)]); plano(cr, (226, 248, 255), 0, .55)
    for i in range(11): f = g.random(); a = g.uniform(-.1, .9) * W; b = yy + 50 + f * (H - yy); linea(cr, [(a, b), (a + 130, b + 26 * (g.random() - .3)), (a + 300, b - 20)], 3 + 3 * f, (96, 170, 224), .55, curva=True)
def bajo_hielo(cr, semilla=42, techo=.2):
    """Debajo de la placa de hielo: techo de hielo con carámbanos, agujero de luz, agua turquesa que se oscurece, peces y piedras."""
    g = np.random.default_rng(semilla); T = H * techo; grad(cr, 0, H, (120, 236, 255), (30, 150, 220), (30, 60, 170))
    for x, w, a in ((.62, 200, .34), (.3, 90, .18), (.9, 70, .16)): poli(cr, [(W * x - w * .5, T), (W * x + w * .5, T), (W * x + w * 1.3, H * 1.1), (W * x - w * 1.7, H * 1.1)]); plano(cr, (225, 252, 255), 0, a)
    for i in range(46): r = 4 + 11 * g.random() ** 2; elipse(cr, g.random() * W, T + g.random() * (H - T), r, r); col(cr, BLANCO, .4); cr.set_line_width(3); cr.stroke()
    for x, y, e, c, k in ((.16, .5, 1, NARANJA, 1), (.88, .62, .8, ROSA, -1), (.1, .74, .7, AMARILLO, 1)):
        with en(cr, W * x, H * y, e, 0, k): poli(cr, [(-44, 0), (-96, -36), (-88, 38)]); vol(cr, osc(c, .1), 7); elipse(cr, 0, 0, 62, 40); vol(cr, c, 8); ojos(cr, 28, -8, 12, "susto", (.4, 0), 0, c)
    suave(cr, [(-W, 2 * H), (-.1 * W, H * .9), (W * .3, H * .87), (W * .7, H * .91), (W * 1.1, H * .87), (2 * W, 2 * H)]); vol(cr, (70, 90, 180), 9, d=.03)
    for i in range(9): roca(cr, W * (.04 + .12 * i), H * (.9 + .05 * g.random()), 34 + 40 * g.random(), (100, 120, 210), i)
    P = [(-W, -H), (-W, T)]; x = -140
    while x < W + 200: h = 30 + 80 * g.random(); P += [(x, T - 10), (x + 34, T + h), (x + 66, T - 6)]; x += 78 + 60 * g.random()
    poli(cr, P + [(2 * W, T), (2 * W, -H)]); vol(cr, (206, 244, 255), 10, d=.02, som=.25)
    for i in range(9): a = g.random() * W; b = T * g.uniform(.3, .85); linea(cr, [(a, b), (a + 90, b - 26), (a + 170, b + 10)], 5, (120, 190, 236), .7)
def meseta(cr, y=None, momento="dia", ciudad=0, semilla=51):
    """Meseta soriana: trigo, encinas y cerros. momento: dia, ocaso, noche. ciudad = escala de Numancia en lo alto del cerro del fondo (0 = sin ella)."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); n = momento == "noche"
    grad(cr, 0, y, *{"dia": ((36, 120, 230), (120, 200, 250), (255, 236, 180)), "ocaso": ((96, 50, 170), (250, 110, 110), (255, 206, 110)), "noche": ((18, 20, 80), (46, 48, 140), (110, 90, 180))}[momento])
    if n: [(elipse(cr, g.random() * W, g.random() * y * .6, 4 * u, 4 * u), plano(cr, BLANCO, 0, .8)) for _ in range(50)]
    else: halo(cr, W * .2, y * .3, 420 * u, (255, 244, 190), .9); elipse(cr, W * .2, y * .3, 74 * u, 74 * u); plano(cr, (255, 250, 214))
    for a, b, e in ((.1, .16, 1.2), (.62, .1, 1.4), (.95, .3, 1.1)): nube(cr, W * a, y * b, e * u, {"dia": BLANCO, "ocaso": (255, 190, 170), "noche": (80, 76, 160)}[momento])
    T = [mez(c, (40, 40, 120), .62) if n else mez(c, (230, 90, 70), .25) if momento == "ocaso" else c for c in ((150, 170, 120), (196, 190, 96), (240, 196, 96))]
    suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 7, y - 230 * u - 90 * g.random() * u) for i in range(8)] + [(2 * W, 2 * H)]); vol(cr, T[0], 9, d=.03, som=.25)
    if ciudad: numancia(cr, W * .5, y - 40 * u, ciudad * u, n)
    suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 7, y - 60 * u - 50 * g.random() * u) for i in range(8)] + [(2 * W, 2 * H)]); vol(cr, T[1], 9, d=.03, som=.25)
    for x in (.04, .2, .83, .97): elipse(cr, W * x, y - 70 * u, 70 * u, 52 * u); vol(cr, mez((60, 130, 60), (30, 30, 90), .5 if n else 0), 8); caja(cr, W * x - 8 * u, y - 30 * u, 16 * u, 40 * u, 4); vol(cr, (110, 70, 50), 5)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, T[2], 9, som=0, brillo=False)
    for i in range(60):
        f = g.random(); x, yy = g.uniform(-.05, 1.05) * W, y + 34 + f * (H - y); [linea(cr, [(x + q, yy), (x + q * 1.9, yy - (26 + 26 * f) * u)], 6 * u, osc(T[2], .22)) for q in (-12, 0, 12)]
def numancia(cr, x, y, e=1.0, noche=False):
    """La ciudad en su cerro, vista desde fuera: muralla de piedra y casas de adobe con techo de paja."""
    q = lambda c: mez(c, (40, 40, 120), .55) if noche else c
    with en(cr, x, y, e):
        suave(cr, [(-520, 60), (-400, -90), (-250, -190), (250, -190), (400, -90), (520, 60), (0, 90)]); vol(cr, q((176, 150, 84)), 10, d=.05)
        for i, (a, b) in enumerate(((-190, -290), (-70, -320), (60, -330), (190, -290), (-130, -240), (0, -250), (130, -240))):
            caja(cr, a - 50, b, 100, 100, 4); vol(cr, q(((226, 170, 110), (240, 196, 140), (206, 150, 100))[i % 3]), 7); caja(cr, a - 14, b + 34, 28, 66, 6); plano(cr, (90, 50, 50) if not noche else (255, 206, 90), 4)
            poli(cr, [(a - 70, b + 10), (a, b - 66), (a + 70, b + 10)]); vol(cr, q((222, 180, 70)), 7)
        cr.move_to(-300, -100); cr.curve_to(-200, -60, 200, -60, 300, -100); cr.line_to(300, -180); cr.curve_to(200, -140, -200, -140, -300, -180); cr.close_path(); vol(cr, q((190, 180, 176)), 9)
        for i in range(12): elipse(cr, -270 + i * 49, -128 + 22 * math.sin(math.pi * i / 11), 18, 13); plano(cr, q((160, 150, 150)), 3)
def calle_numancia(cr, y=None, momento="dia", semilla=52):
    """Dentro de Numancia: casas de piedra y adobe con techo de paja, tinajas y calle empedrada."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); n = momento == "noche"; q = lambda c: mez(c, (40, 40, 120), .5) if n else mez(c, (200, 70, 90), .2) if momento == "ocaso" else c
    grad(cr, 0, y, *{"dia": ((36, 120, 230), (130, 204, 250), (255, 236, 180)), "ocaso": ((96, 50, 170), (250, 110, 110), (255, 206, 110)), "noche": ((18, 20, 80), (46, 48, 140), (110, 90, 180))}[momento]); [nube(cr, W * a, y * b, e * u, {"dia": BLANCO, "ocaso": (255, 190, 170), "noche": (80, 76, 160)}[momento]) for a, b, e in ((.16, .16, 1.3), (.8, .24, 1.2))]
    def casa(x, yy, w, h, c):
        caja(cr, x - w / 2, yy - h, w, h + 20, 6); vol(cr, q(c), 10, d=.05)
        for i in range(int(w / 62 / u) + 1):
            for j in range(3): elipse(cr, x - w / 2 + 34 * u + i * 62 * u + (j % 2) * 22 * u if x - w / 2 + 34 * u + i * 62 * u + (j % 2) * 22 * u < x + w / 2 - 26 * u else x, yy - 24 * u - j * 40 * u, 27 * u, 18 * u); vol(cr, q((176, 160, 156)), 4, som=.2)
        caja(cr, x - 50 * u, yy - 220 * u, 100 * u, 226 * u, 10); vol(cr, q((116, 66, 46)), 9); caja(cr, x + w * .27, yy - h * .78, 54 * u, 54 * u, 6); plano(cr, (255, 200, 90) if momento != "dia" else (90, 50, 60), 7)
        poli(cr, [(x - w * .62, yy - h + 24 * u), (x - w * .1, yy - h - 200 * u), (x + w * .1, yy - h - 200 * u), (x + w * .62, yy - h + 24 * u)]); vol(cr, q((232, 186, 74)), 11, d=.05)
        for i in range(9): f = -.52 + i * .13; linea(cr, [(x + w * f * .2, yy - h - 180 * u), (x + w * f, yy - h + 10 * u)], 5 * u, q((190, 136, 50)), .8)
    casa(W * .5, y - 60 * u, 330 * u, 330 * u, (226, 180, 130)); casa(W * .1, y, 420 * u, 430 * u, (240, 190, 130)); casa(W * .92, y, 420 * u, 460 * u, (214, 156, 110))
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, q((206, 160, 110)), 9, som=0, brillo=False)
    for i in range(46): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 24 + f * (H - y), (24 + 44 * f) * u, (9 + 14 * f) * u); vol(cr, q((186, 150, 126)), 4, som=.2)
    for x, e in ((.3, .9), (.7, 1.0)):
        with en(cr, W * x, y + 20 * u, e * u): suave(cr, [(-60, 0), (-84, -90), (-40, -150), (40, -150), (84, -90), (60, 0)]); vol(cr, q((206, 100, 60)), 9); caja(cr, -44, -176, 88, 30, 12); vol(cr, q((206, 100, 60)), 7); linea(cr, [(-70, -84), (-24, -64), (24, -104), (70, -84)], 9, INK, .8)
def cerco_romano(cr, y=None, alto=300, torres=(.12, .88), c=(196, 180, 170)):
    """El muro de Escipión: piedra, empalizada encima y torres de madera con bandera."""
    y = y or H * .64; u = min(W, H) / 1080; h = alto * u
    for i in range(-3, int(W / (46 * u)) + 5): poli(cr, [(i * 46 * u, y - h + 30), (i * 46 * u, y - h - 60 * u), (i * 46 * u + 20 * u, y - h - 100 * u), (i * 46 * u + 40 * u, y - h - 60 * u), (i * 46 * u + 40 * u, y - h + 30)]); vol(cr, (176, 104, 58), 6)
    cr.rectangle(-W, y - h, 3 * W, h + 30); vol(cr, c, 10, d=.04)
    a, b = 104 * u, 52 * u
    for j in range(int(h / b) + 1): [(caja(cr, i * a + (j % 2) * a / 2 + 6, y - h + j * b + 8, a - 12, b - 10, 8), plano(cr, mez(osc(c, .12), cla(c, .2), ((i * 7 + j * 3) % 5) / 4), 3)) for i in range(-2, int(W / a) + 3)]
    for x in torres:
        with en(cr, W * x, y + 10, u):
            t = -alto - 330
            for sg in (-1, 1): linea(cr, [(sg * 90, 0), (sg * 74, t)], 40); linea(cr, [(sg * 90, 0), (sg * 74, t)], 24, (150, 86, 50))
            for q in range(0, alto + 300, 150): linea(cr, [(-84, -q), (80, -q - 140)], 26); linea(cr, [(-84, -q), (80, -q - 140)], 13, (190, 116, 62))
            caja(cr, -124, t - 10, 248, 130, 8); vol(cr, (190, 116, 62), 10); [linea(cr, [(q, t - 4), (q, t + 114)], 6) for q in (-80, -40, 0, 40, 80)]; poli(cr, [(-146, t - 150), (0, t - 250), (146, t - 150)]); vol(cr, (206, 60, 50), 10); [linea(cr, [(sg * 104, t - 150), (sg * 104, t)], 16) for sg in (-1, 1)]
def orilla_duero(cr, y=None, noche=True):
    """El Duero de noche entre dos torres romanas; el agua va aparte con oleaje()."""
    y = y or H * .5; meseta(cr, y, "noche" if noche else "dia", 0, 53); cerco_romano(cr, y, 150, (.13, .87), (120, 112, 160) if noche else (196, 180, 170))

# ---------- SIMULACRO: la estrella en la nevera (Y15) ----------
def cocina_menta(cr, y=None, pared=(40, 190, 170)):
    """SIMULACRO: cocina menta con zócalo de azulejo en espiga, campana extractora, fogones y ventana redonda. Deja libre la derecha para la nevera."""
    y = y or H * .68; grad(cr, 0, y, osc(pared, .3), pared, cla(pared, .35))
    for i in range(-2, 16):
        for j in range(12): cr.save(); cr.translate(i * 100, y - 60 - j * 100); cr.rotate(TAU / 8 * (1 if (i + j) % 2 else -1)); caja(cr, -58, -18, 116, 36, 6); plano(cr, BLANCO, 0, .11); cr.restore()
    elipse(cr, 250, y - 700, 150, 150); vol(cr, (255, 236, 214), 11); elipse(cr, 250, y - 700, 118, 118); vol(cr, (255, 190, 110), 8, brillo=False); cr.save(); elipse(cr, 250, y - 700, 114, 114); cr.clip(); elipse(cr, 290, y - 730, 44, 44); plano(cr, (255, 246, 170)); nube(cr, 200, y - 670, .5); suave(cr, [(90, y - 560), (170, y - 640), (250, y - 610), (340, y - 660), (420, y - 560)]); plano(cr, (236, 90, 120)); cr.restore(); linea(cr, [(250, y - 818), (250, y - 582)], 12, (255, 236, 214))
    caja(cr, -W, y - 250, W + 610, 250, 10); vol(cr, (255, 140, 80), 10); caja(cr, -W, y - 284, W + 630, 42, 10); vol(cr, (252, 244, 230), 8)
    for i in range(3): caja(cr, 20 + i * 196, y - 212, 172, 176, 12); vol(cr, (255, 164, 100), 6); caja(cr, 76 + i * 196, y - 190, 60, 14, 7); vol(cr, BLANCO, 4)
    for i, c in enumerate(((255, 90, 120), (255, 206, 60), (120, 90, 220))): caja(cr, 60 + i * 74, y - 366, 56, 84, 12); vol(cr, c, 7); caja(cr, 56 + i * 74, y - 384, 64, 24, 8); vol(cr, MADERA, 5)
    caja(cr, 396, y - 330, 150, 48, 10); vol(cr, METAL, 7); linea(cr, [(546, y - 306), (640, y - 312)], 24); linea(cr, [(546, y - 306), (640, y - 312)], 12, (60, 50, 80))
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (250, 214, 160), 9, som=0, brillo=False); damas(cr, y, (255, 236, 200), (120, 200, 190))
def huevo(cr, x, y, r=46, c=(255, 226, 190)): cr.move_to(x, y - r * 1.35); cr.curve_to(x + r * .9, y - r * 1.2, x + r * 1.25, y + r, x, y + r); cr.curve_to(x - r * 1.25, y + r, x - r * .9, y - r * 1.2, x, y - r * 1.35); cr.close_path(); vol(cr, c, 7)
def balda(cr, y): caja(cr, -200, y, 1480, 40, 8); vol(cr, (190, 236, 255), 8); caja(cr, -200, y + 6, 1480, 10, 4); plano(cr, BLANCO, 0, .8)
def dentro_nevera(cr, y=1240):
    """Interior de una nevera a tamaño gigante: luz fría, baldas de cristal, leche, queso, lechuga y botes. Balda principal en y."""
    grad(cr, 0, H, (150, 226, 255), (214, 246, 255), (120, 190, 250)); [(cr.rectangle(-W, k, 3 * W, 9), plano(cr, (90, 160, 230), 0, .35)) for k in range(-200, 2200, 120)]
    halo(cr, 540, 120, 700, (255, 250, 200), .8); caja(cr, 380, 60, 320, 70, 30); vol(cr, (255, 250, 210), 9)
    yy = y - 560; caja(cr, 100, yy - 260, 170, 260, 14); vol(cr, (60, 140, 250), 10); poli(cr, [(100, yy - 250), (130, yy - 330), (240, yy - 330), (270, yy - 250)]); vol(cr, BLANCO, 9); texto(cr, "LECHE", 185, yy - 130, 44, "simulacro", BLANCO, maxw=140)
    [(elipse(cr, 390 + 64 * math.cos(a), yy - 90 + 50 * math.sin(a), 74, 62), vol(cr, c, 8)) for a, c in ((3.4, (90, 200, 80)), (5.6, (70, 180, 70)), (1.6, (140, 230, 110)))]
    poli(cr, [(760, yy), (1040, yy), (1040, yy - 150)]); vol(cr, (255, 200, 60), 10); [(elipse(cr, a, b, 17, 15), vol(cr, (226, 150, 30), 5, som=0)) for a, b in ((930, yy - 30), (1000, yy - 70), (985, yy - 24))]
    caja(cr, 540, yy - 150, 120, 150, 18); vol(cr, (230, 50, 90), 9); caja(cr, 532, yy - 184, 136, 44, 10); vol(cr, (255, 240, 220), 8); balda(cr, yy); balda(cr, y)
    caja(cr, -100, y + 210, 1280, 500, 30); vol(cr, (130, 190, 246), 12); caja(cr, 380, y + 250, 320, 40, 20); vol(cr, BLANCO, 8)
def congelador(cr, y=1260):
    """Congelador: cueva de hielo azul con carámbanos, guisantes, un polo y escarcha."""
    g = np.random.default_rng(77); grad(cr, 0, H, (40, 80, 200), (90, 170, 250), (200, 240, 255))
    for i in range(14): x = i * 90 - 60; h = 160 + 260 * g.random(); poli(cr, [(x - 60, -300), (x + 60, -300), (x + 8, h), (x - 8, h)]); vol(cr, (190, 236, 255), 8)
    for i in range(9): x = i * 140 - 40; h = 150 + 170 * g.random(); poli(cr, [(x - 110, y + 20), (x - 30, y - h), (x + 50, y - h * .7), (x + 110, y + 20)]); vol(cr, mez((110, 190, 255), (180, 130, 255), g.random()), 9)
    caja(cr, 770, y - 330, 250, 300, 24); vol(cr, (70, 190, 90), 10); [(elipse(cr, 820 + 50 * (i % 4), y - 120 + 44 * (i // 4), 24, 24), vol(cr, (150, 240, 90), 5)) for i in range(8)]; texto(cr, "GUISANTES", 895, y - 240, 50, "simulacro", BLANCO, maxw=220)
    suave(cr, [(-W, 2 * H), (-300, y), (200, y - 20), (540, y + 20), (900, y - 14), (1400, y + 10), (2 * W, 2 * H)]); vol(cr, (232, 248, 255), 11, d=.02)
    for i in range(70): r = 3 + 8 * g.random(); elipse(cr, g.random() * W, g.random() * H, r, r); plano(cr, BLANCO, 0, .8)
def centro_tierra(cr):
    """El centro de la Tierra: capas concéntricas al rojo, con la bola del núcleo interno abajo."""
    grad(cr, 0, H, (110, 20, 70), (200, 40, 60), (255, 120, 40)); g = np.random.default_rng(79)
    for r, c in ((1500, (170, 36, 70)), (1240, (222, 66, 50)), (980, (255, 120, 40)), (720, (255, 176, 60))): elipse(cr, 540, 1900, r, r); vol(cr, c, 12, d=.02, som=.15)
    for i in range(34): a = -g.uniform(.2, 2.94); r = g.uniform(760, 1450); b = 14 + 26 * g.random(); elipse(cr, 540 + math.cos(a) * r, 1900 + math.sin(a) * r, b, b * .8); vol(cr, (255, 214, 100), 5, som=0)
    halo(cr, 540, 1900, 900, (255, 240, 150), .8); elipse(cr, 540, 1900, 580, 580); vol(cr, (255, 232, 130), 13, d=.05)
def centro_sol(cr):
    """El centro del Sol: burbujas de plasma amarillas y naranjas, sin un solo hueco."""
    g = np.random.default_rng(80); grad(cr, 0, H, (255, 90, 40), (255, 170, 40), (255, 110, 40))
    P = [(g.uniform(-100, 1180), g.uniform(-150, 2050), g.uniform(60, 190)) for _ in range(90)]
    for x, y, r in sorted(P, key=lambda q: -q[2]): elipse(cr, x, y, r, r * .9); vol(cr, ((255, 206, 60), (255, 150, 40), (255, 236, 130), (255, 120, 50))[int(x) % 4], 8, d=.08)
    halo(cr, 540, 960, 900, (255, 250, 190), .75)
def orbita(cr, y=None, semilla=61):
    """CUERPO EN JAQUE: el espacio visto desde la órbita: azul tinta con estrellas, sol coral y la Tierra enorme y curva abajo, con nubes y halo. y = borde de la Tierra."""
    y = y or H * .7; g = np.random.default_rng(semilla); grad(cr, 0, H, (8, 22, 92), (20, 60, 170), (40, 150, 220))
    for i in range(5): halo(cr, g.random() * W, g.random() * y * .8, 260 + 300 * g.random(), ((40, 190, 220), (255, 120, 120), (80, 110, 255))[i % 3], .3)
    for i in range(170): r = 1.5 + 6 * g.random() ** 4; elipse(cr, g.uniform(-.1, 1.1) * W, g.uniform(-.1, 1) * y, r, r); plano(cr, (255, 250, 220), 0, .5 + .5 * g.random())
    halo(cr, W * .86, H * .15, 420, (255, 170, 110), .9); elipse(cr, W * .86, H * .15, 92, 92); vol(cr, (255, 150, 90), 9); R = W * 1.5; cy = y + R
    for k, a in ((90, .18), (54, .28), (24, .5)): elipse(cr, W / 2, cy, R + k, R + k); plano(cr, (150, 236, 255), 0, a)
    elipse(cr, W / 2, cy, R, R); vol(cr, (30, 130, 226), 10, d=.02); cr.save(); elipse(cr, W / 2, cy, R - 5, R - 5); cr.clip()
    for x, yy, e in ((W * .14, y + 250, 1.0), (W * .74, y + 190, 1.25), (W * .45, y + 480, 1.3)): suave(cr, [(x + math.cos(TAU * i / 12) * 210 * e * g.uniform(.6, 1.15), yy + math.sin(TAU * i / 12) * 84 * e * g.uniform(.6, 1.2)) for i in range(12)]); vol(cr, (70, 196, 110), 8, som=.25)
    for i in range(11): x, yy = g.uniform(0, 1) * W, y + 70 + 480 * g.random(); suave(cr, [(x - 130, yy), (x - 50, yy - 26), (x + 60, yy - 16), (x + 150, yy + 4), (x + 30, yy + 18)]); plano(cr, BLANCO, 0, .8)
    cr.restore()
def estratosfera(cr, y=None, semilla=62):
    """CUERPO EN JAQUE: a 31 km de altura: arriba casi negro azulado con estrellas, una franja turquesa brillante, horizonte curvo y desierto con nubes muy abajo."""
    y = y or H * .72; g = np.random.default_rng(semilla); grad(cr, 0, y + 40, (10, 14, 70), (16, 50, 160), (40, 150, 235), (190, 244, 255))
    for i in range(110): r = 1.5 + 4 * g.random() ** 3; elipse(cr, g.uniform(-.1, 1.1) * W, g.random() * y * .5, r, r); plano(cr, BLANCO, 0, .85)
    halo(cr, W * .14, H * .16, 380, (255, 240, 190), .9); elipse(cr, W * .14, H * .16, 74, 74); plano(cr, (255, 252, 226)); R = W * 2.2; elipse(cr, W / 2, y + R, R, R); vol(cr, (236, 164, 96), 9, d=.015); cr.save(); elipse(cr, W / 2, y + R, R - 5, R - 5); cr.clip()
    for i in range(9): x, yy = g.uniform(-.1, 1.1) * W, y + 60 + 520 * g.random(); suave(cr, [(x - 220, yy), (x - 60, yy - 34), (x + 110, yy - 20), (x + 240, yy + 10), (x + 20, yy + 30)]); plano(cr, ((214, 128, 74), (250, 196, 130))[i % 2], 0, .8)
    cr.restore()
    for i in range(12): nube(cr, g.uniform(-.05, 1.05) * W, y + 60 + 440 * g.random(), .5 + .8 * g.random(), (250, 252, 255))

# ---------- CUERPO EN JAQUE: largo L2 (un año en el espacio) ----------
def estacion(cr, pared=(120, 190, 236), semilla=71, ventana=True):
    """Dentro de la estación espacial: módulo en fuga con paneles blancos, armarios de colores, cables, asideros amarillos y ventanilla con la Tierra."""
    g = np.random.default_rng(semilla); u = min(W, H) / 1080; X, Y = W * .5, H * .46; grad(cr, 0, H, cla(pared, .3), pared, osc(pared, .3))
    a, b, c, d = 330 * u, 230 * u, W * .72, H * .74                    # boca del fondo y boca cercana
    q = lambda k: (lerp(c, a, k), lerp(d, b, k)); K = (0, .34, .58, .76, .9, 1)
    for i in range(5):
        (x0, y0), (x1, y1) = q(K[i]), q(K[i + 1])
        for lado, cc in enumerate(((238, 244, 252), osc(pared, .12), (226, 236, 248), osc(pared, .2))):
            P4 = [[(-x0, -y0), (x0, -y0), (x1, -y1), (-x1, -y1)], [(x0, -y0), (x0, y0), (x1, y1), (x1, -y1)], [(-x0, y0), (x0, y0), (x1, y1), (-x1, y1)], [(-x0, -y0), (-x0, y0), (-x1, y1), (-x1, -y1)]][lado]
            poli(cr, [(X + p, Y + r) for p, r in P4]); vol(cr, cc, 7, som=.12, brillo=False)
        for sg in (-1, 1):                                               # armarios de las paredes
            for j in range(3):
                f0, f1 = -.86 + j * .6, -.34 + j * .6; m0, m1 = lerp(x0, x1, .12), lerp(x0, x1, .88); n0, n1 = lerp(y0, y1, .12), lerp(y0, y1, .88)
                poli(cr, [(X + sg * m0, Y + f0 * n0), (X + sg * m1, Y + f0 * n1), (X + sg * m1, Y + f1 * n1), (X + sg * m0, Y + f1 * n0)]); vol(cr, ((250, 250, 255), (255, 170, 60), (90, 210, 200), (255, 120, 130), (150, 200, 255))[int(g.integers(0, 5))], 6, som=.2)
                xm = lerp(m0, m1, .5); ym = lerp(n0, n1, .5); [(elipse(cr, X + sg * (xm + (k - 1) * 26 * (1 - K[i])), Y + (f0 + .16) * ym, 7 * (1.1 - K[i]), 7 * (1.1 - K[i])), plano(cr, ((90, 255, 140), ROJO, AMARILLO)[k], 0)) for k in range(3)]
        cw = lerp(x0, x1, .5) * .34; yy = lerp(y0, y1, .5); poli(cr, [(X - x0 * .3, Y - y0 * .97), (X + x0 * .3, Y - y0 * .97), (X + x1 * .3, Y - y1 * .99), (X - x1 * .3, Y - y1 * .99)]); plano(cr, (255, 255, 230), 5)
        for sg in (-1, 1): linea(cr, [(X + sg * x0 * .55, Y + y0 * .93), (X + sg * lerp(x0, x1, .8) * .55, Y + lerp(y0, y1, .8) * .95)], 24 * (1.1 - K[i])); linea(cr, [(X + sg * x0 * .55, Y + y0 * .93), (X + sg * lerp(x0, x1, .8) * .55, Y + lerp(y0, y1, .8) * .95)], 12 * (1.1 - K[i]), AMARILLO)
    halo(cr, X, Y, 420 * u, (255, 255, 230), .7); caja(cr, X - a, Y - b, 2 * a, 2 * b, 40); vol(cr, osc(pared, .35), 9)
    if ventana:
        elipse(cr, X, Y, 190 * u, 190 * u); vol(cr, (240, 246, 255), 10); cr.save(); elipse(cr, X, Y, 156 * u, 156 * u); cr.clip(); cr.rectangle(X - 200, Y - 200, 400, 400); plano(cr, (14, 24, 90))
        [(elipse(cr, X + g.uniform(-150, 150), Y + g.uniform(-150, 60), 3, 3), plano(cr, BLANCO)) for _ in range(16)]; elipse(cr, X, Y + 230 * u, 260 * u, 240 * u); vol(cr, (40, 150, 236), 6); suave(cr, [(X - 90, Y + 60), (X, Y + 30), (X + 60, Y + 70), (X - 10, Y + 110)]); plano(cr, (80, 200, 110)); cr.restore(); elipse(cr, X, Y, 156 * u, 156 * u); plano_borde(cr, 8)
    for i in range(4): x = X + (-.6 + i * .4) * W * .9; linea(cr, [(x, -140), (x + 120, 60 + 30 * (i % 2)), (x + 260, -140)], 20, INK, curva=True); linea(cr, [(x, -140), (x + 120, 60 + 30 * (i % 2)), (x + 260, -140)], 10, ((255, 90, 90), (60, 200, 190), (255, 200, 40), (120, 110, 240))[i], curva=True)
def estepa(cr, y=None, semilla=72, noche=False):
    """Estepa de Kazajistán en marzo: cielo frío, lomas doradas, manchas de nieve y hierba seca."""
    y = y or H * .72; g = np.random.default_rng(semilla); grad(cr, 0, y, *(((14, 20, 90), (60, 50, 170), (255, 150, 150)) if noche else ((40, 130, 230), (120, 200, 250), (255, 232, 200))))
    if noche: [(elipse(cr, g.random() * W, g.random() * y * .7, 3, 3), plano(cr, BLANCO, 0, .8)) for _ in range(90)]
    else: halo(cr, W * .82, y * .3, 380, (255, 244, 200), .9); elipse(cr, W * .82, y * .3, 66, 66); vol(cr, (255, 226, 120), 7); [nube(cr, W * q, y * r, e) for q, r, e in ((.12, .24, 1.2), (.46, .14, .9), (.7, .5, .8))]
    for k, (cc, h) in enumerate((((150, 150, 200), 120), ((196, 170, 130), 70))): suave(cr, [(-300, y + 60)] + [(-200 + i * 260, y - h * g.uniform(.4, 1.2)) for i in range(int(W / 260) + 4)] + [(W + 400, y + 60)]); vol(cr, cc, 8, d=.05)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (222, 182, 96), 9, som=0, brillo=False)
    for i in range(12): x, yy = g.uniform(-.1, 1.1) * W, y + 24 + (H - y) * g.random(); elipse(cr, x, yy, 130 * g.uniform(.5, 1.3), 18); plano(cr, (246, 250, 255), 0, .9)
    for i in range(46): x, yy = g.uniform(-.1, 1.1) * W, y + 20 + (H - y) * g.random(); [linea(cr, [(x, yy), (x + k * 12, yy - 34)], 5, osc((222, 182, 96), .35)) for k in (-1, 0, 1)]
def comedor(cr, y=None, pared=(30, 150, 170)):
    """CUERPO: comedor de casa: papel turquesa con rombos, ventana de noche, lámpara, aparador con platos, cuadro y tarima."""
    y = y or H * .72; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .25), pared, cla(pared, .3))
    for i in range(-1, int(W / 120) + 2):
        for j in range(int(y / 120) + 1): q, r = i * 120 + 60 * (j % 2), j * 120 + 40; poli(cr, [(q, r - 26), (q + 18, r), (q, r + 26), (q - 18, r)]); plano(cr, BLANCO, 0, .09)
    vx, vy = W * .2, y - 560 * u; caja(cr, vx - 190 * u, vy - 20, 380 * u, 340 * u, 14); vol(cr, (255, 236, 214), 9); caja(cr, vx - 164 * u, vy + 4, 328 * u, 290 * u, 8); plano(cr, (30, 24, 104), 7); halo(cr, vx + 60, vy + 90, 160 * u, (255, 240, 180), .8); elipse(cr, vx + 60, vy + 90, 40 * u, 40 * u); vol(cr, (255, 240, 180), 5); [(elipse(cr, vx - 140 + (i * 67) % 280, vy + 20 + (i * 43) % 200, 4, 4), plano(cr, BLANCO)) for i in range(10)]; linea(cr, [(vx, vy + 6), (vx, vy + 290 * u)], 14, (255, 236, 214))
    for sg in (-1, 1): poli(cr, [(vx + sg * 250 * u, vy - 50), (vx + sg * 90 * u, vy - 50), (vx + sg * 180 * u, vy + 340 * u), (vx + sg * 260 * u, vy + 340 * u)]); vol(cr, (255, 170, 50), 8)
    with en(cr, W * .82, y, u):                                           # aparador
        caja(cr, -210, -330, 420, 330, 16); vol(cr, (190, 100, 60), 9); caja(cr, -210, -350, 420, 36, 10); vol(cr, (220, 130, 80), 8); [(caja(cr, q, -280, 170, 240, 10), vol(cr, (206, 116, 70), 7), elipse(cr, q + (140 if q < 0 else 30), -160, 10, 10), vol(cr, AMARILLO, 4)) for q in (-190, 20)]
        for i, cc in enumerate(((255, 120, 130), (255, 250, 240), (255, 200, 60))): elipse(cr, -130 + i * 130, -412, 56, 56); vol(cr, cc, 7); elipse(cr, -130 + i * 130, -412, 32, 32); plano(cr, cla(cc, .4), 4)
    with en(cr, W * .56, y - 520 * u, u, .03): caja(cr, -120, -90, 240, 180, 10); vol(cr, AMARILLO, 9); caja(cr, -98, -68, 196, 136, 6); vol(cr, (90, 180, 250), 6); cr.save(); caja(cr, -98, -68, 196, 136, 6); cr.clip(); elipse(cr, 0, 80, 110, 70); vol(cr, VERDE, 5); cr.restore()
    cr.rectangle(-W, y - 34 * u, 3 * W, 36 * u); vol(cr, (255, 236, 214), 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (196, 110, 70), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 150, y + 4), (W / 2 + i * 360, H * 1.2)], 6, osc((196, 110, 70), .4), .7) for i in range(-9, 10)]
    elipse(cr, W * .5, y + (H - y) * .6, W * .4, (H - y) * .36); vol(cr, (110, 80, 200), 9, d=.03); elipse(cr, W * .5, y + (H - y) * .6, W * .34, (H - y) * .27); col(cr, (255, 200, 60)); cr.set_line_width(9); cr.stroke()
def patio(cr, y=None):
    """CUERPO: patio trasero con piscina: cielo de tarde, valla blanca, casa coral, tumbona y palmera. El agua ocupa la derecha, de y a abajo."""
    y = y or H * .72; u = min(W, H) / 1080; grad(cr, 0, y, (40, 120, 230), (120, 190, 250), (255, 210, 170)); [nube(cr, W * q, y * r, 1.1) for q, r in ((.5, .2), (.86, .34))]
    cr.rectangle(-W, y - 180 * u, 3 * W, 190 * u); vol(cr, (70, 170, 90), 8); [(poli(cr, [(i * 74, y), (i * 74, y - 150 * u), (i * 74 + 28, y - 186 * u), (i * 74 + 56, y - 150 * u), (i * 74 + 56, y)]), vol(cr, BLANCO, 6, som=.2)) for i in range(-3, int(W / 74) + 3)]
    palmera(cr, W * .93, y + 20, 1.0 * u); caja(cr, -W * .2, y - 620 * u, W * .46, 630 * u, 10); vol(cr, (255, 150, 120), 10); poli(cr, [(-W * .3, y - 600 * u), (W * .3, y - 600 * u), (W * .2, y - 760 * u), (-W * .3, y - 760 * u)]); vol(cr, (120, 70, 160), 10); caja(cr, W * .06, y - 430 * u, 250 * u, 440 * u, 10); vol(cr, (255, 240, 214), 9); caja(cr, W * .06 + 24, y - 404 * u, 202 * u, 404 * u, 6); plano(cr, (255, 214, 130), 6)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (250, 214, 160), 9, som=0, brillo=False); [linea(cr, [(-W, y + 60 + i * 80), (W * 2, y + 60 + i * 80)], 5, osc((250, 214, 160), .3), .5) for i in range(5)]
    poli(cr, [(W * .46, y + 50), (W * 1.3, y + 50), (W * 1.4, H * 1.3), (W * .34, H * 1.3)]); vol(cr, (255, 250, 240), 12); poli(cr, [(W * .49, y + 80), (W * 1.3, y + 80), (W * 1.4, H * 1.3), (W * .39, H * 1.3)]); vol(cr, (50, 200, 236), 9, d=.03)
def cancha(cr, y=None):
    """CUERPO: pabellón de baloncesto: gradas de colores, ventanales, focos y parqué con líneas. La canasta va en la escena."""
    y = y or H * .72; u = min(W, H) / 1080; grad(cr, 0, y, (70, 50, 170), (120, 80, 220), (255, 150, 170)); [(caja(cr, W * (.06 + i * .19), 60, W * .14, 170 * u, 10), vol(cr, (170, 230, 255), 8)) for i in range(5)]
    for k in range(5): cr.rectangle(-W, y - 380 * u + k * 76 * u, 3 * W, 80 * u); vol(cr, ((60, 190, 200), (255, 190, 60))[k % 2], 7, som=.2, brillo=False)
    g = np.random.default_rng(73)
    for k in range(4):
        for i in range(int(W / 92) + 2):
            if g.random() < .6: x, yy = i * 92 + 40 * (k % 2), y - 330 * u + k * 76 * u; cc = ((255, 110, 110), (90, 150, 255), (255, 220, 90), (160, 100, 220))[int(g.integers(0, 4))]; caja(cr, x - 26, yy, 52, 60, 18); vol(cr, cc, 5); elipse(cr, x, yy - 16, 23, 24); vol(cr, (PIEL, (190, 130, 90), (120, 80, 60))[int(g.integers(0, 3))], 5)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (236, 160, 84), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 120, y + 4), (W / 2 + i * 300, H * 1.2)], 5, osc((236, 160, 84), .3), .6) for i in range(-10, 11)]; elipse(cr, W * .5, y + (H - y) * .55, W * .3, (H - y) * .3); col(cr, BLANCO); cr.set_line_width(12); cr.stroke(); linea(cr, [(-W, y + 26), (2 * W, y + 26)], 12, BLANCO)
def marte_suelo(cr, y=None, semilla=74):
    """CUERPO: superficie de Marte: cielo salmón con la Tierra diminuta, mesetas rojas, rocas y huellas."""
    y = y or H * .72; g = np.random.default_rng(semilla); grad(cr, 0, y, (150, 70, 110), (240, 140, 110), (255, 214, 160)); elipse(cr, W * .2, y * .24, 13, 13); vol(cr, (120, 210, 255), 4); halo(cr, W * .2, y * .24, 70, (170, 230, 255), .8); halo(cr, W * .75, y * .3, 260, (255, 250, 230), .8); elipse(cr, W * .75, y * .3, 40, 40); plano(cr, (255, 252, 236))
    for x, w, h in ((W * .1, 420, 250), (W * .52, 330, 170), (W * .92, 460, 300)): poli(cr, [(x - w / 2, y + 30), (x - w * .36, y - h), (x + w * .3, y - h * 1.04), (x + w / 2, y + 30)]); vol(cr, (200, 80, 60), 9); [linea(cr, [(x - w * .36, y - h * q), (x + w * .38, y - h * (q + .03))], 7, osc((200, 80, 60), .35), .7) for q in (.3, .6, .84)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (226, 100, 62), 9, som=0, brillo=False); [roca(cr, g.uniform(0, 1) * W, y + 30 + (H - y) * g.random(), g.uniform(16, 52), (176, 70, 56), i) for i in range(13)]
def orilla_mar(cr, y=None):
    """CUERPO: alta mar al amanecer, sin tierra a la vista: cielo coral, sol bajo y horizonte turquesa. El oleaje va en la escena con oleaje()."""
    y = y or H * .6; grad(cr, 0, y, (60, 80, 190), (255, 130, 130), (255, 214, 140)); halo(cr, W * .7, y - 60, 520, (255, 240, 170), .9); elipse(cr, W * .7, y - 60, 100, 100); vol(cr, (255, 226, 110), 9); [nube(cr, W * q, y * r, e, (255, 226, 220)) for q, r, e in ((.14, .3, 1.3), (.44, .18, 1.0), (.9, .36, 1.2))]; cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (30, 160, 190), 8, som=0, brillo=False)

# ---------- SIMULACRO: largo L3 (la estrella de la camiseta) ----------
def suelo_neutrones(cr, y=None, semilla=81):
    """Superficie de una estrella de neutrones: suelo liso como un cristal azul, con la red de núcleos marcada, y un cielo violeta con las estrellas estiradas en arcos por la gravedad."""
    y = y or H * .74; g = np.random.default_rng(semilla); grad(cr, 0, y + 40, (24, 12, 96), (90, 40, 200), (90, 190, 255)); X = W * .5
    for i in range(9): halo(cr, g.random() * W, g.random() * y, 200 + 300 * g.random(), ((255, 80, 200), (60, 200, 255), (130, 90, 255))[i % 3], .28)
    for i in range(90):                                              # estrellas convertidas en arcos alrededor del horizonte
        r = g.uniform(300, 1250); a = g.uniform(math.pi * 1.06, math.pi * 1.94); q = g.uniform(.015, .07); cr.new_path(); cr.save(); cr.translate(X, y + 160); cr.scale(1.15, .86); cr.arc(0, 0, r, a, a + q); cr.restore(); cr.set_line_cap(cairo.LINE_CAP_ROUND); col(cr, (255, 250, 226), g.uniform(.4, .95)); cr.set_line_width(g.uniform(3, 7)); cr.stroke()
    halo(cr, X, y, W * .6, (150, 240, 255), .7); suave(cr, [(-W, 2.4 * H), (-.6 * W, y + 70), (0, y + 14), (X, y - 10), (W, y + 14), (1.6 * W, y + 70), (2 * W, 2.4 * H)]); vol(cr, (70, 176, 236), 11, d=.02, som=.2)
    for j in range(8):                                               # la red de la corteza, en perspectiva
        f = (j / 7) ** 1.7; yy = y + 26 + f * (H * 1.12 - y); s = 50 + 130 * f
        for k in range(-int(W / s) - 1, int(W / s) + 2): x = X + (k + .5 * (j % 2)) * s * 1.5; elipse(cr, x, yy, s * .2, s * .075); plano(cr, (190, 246, 255), 0, .75); linea(cr, [(x + s * .3, yy), (x + s * 1.2, yy)], 2 + 3 * f, (30, 110, 200), .55)
def campo_antena(cr, y=None, semilla=82):
    """Prado de Cambridge en 1967: cielo de verano, seto, caseta del receptor y el prado vacío (los postes van en la escena)."""
    y = y or H * .6; g = np.random.default_rng(semilla); grad(cr, 0, y, (50, 130, 240), (130, 205, 255), (255, 240, 205)); halo(cr, W * .16, y * .3, 380, (255, 246, 190), .9); elipse(cr, W * .16, y * .3, 74, 74); plano(cr, (255, 246, 200))
    [nube(cr, W * a, y * b, e) for a, b, e in ((.36, .2, 1.0), (.63, .34, 1.3), (.9, .16, .9))]
    for k, c in enumerate(((150, 200, 170), (80, 170, 110))): suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 10, y - (110 - 60 * k) - 60 * g.random()) for i in range(11)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03, som=.25)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (120, 200, 84), 9, som=0, brillo=False)
    for i in range(90): f = g.random(); x = g.uniform(-.1, 1.1) * W; yy = y + 14 + f * (H * 1.08 - y); [linea(cr, [(x + q * 7, yy), (x + q * 13, yy - 16 - 16 * f)], 4, (70, 150, 60)) for q in (-1, 0, 1)]
    with en(cr, W * .88, y + 60, 1.0): caja(cr, -150, -210, 300, 210, 6); vol(cr, (255, 170, 90), 9); poli(cr, [(-180, -200), (0, -310), (180, -200)]); vol(cr, (210, 70, 80), 9); caja(cr, -30, -140, 76, 140, 6); vol(cr, (110, 70, 160), 7); caja(cr, -120, -160, 66, 60, 6); plano(cr, (190, 236, 255), 6)
def despacho67(cr, y=None, pared=(52, 170, 170)):
    """Cuarto del radiotelescopio, 1967: panel de aparatos con agujas y luces, corcho con notas y suelo de madera."""
    y = y or H * .7; grad(cr, 0, y, osc(pared, .35), pared, cla(pared, .25))
    for i in range(0, W + 90, 90): cr.rectangle(i, -H, 44, y + H); plano(cr, BLANCO, 0, .06)
    for i in range(3):                                               # armarios de aparatos
        x = 1230 + i * 225; caja(cr, x, y - 560, 205, 560, 12); vol(cr, (236, 226, 206), 9)
        for j in range(3): yy = y - 530 + j * 170; caja(cr, x + 18, yy, 169, 140, 8); vol(cr, ((90, 70, 170), (240, 110, 90), (70, 80, 130))[(i + j) % 3], 6, brillo=False); elipse(cr, x + 62, yy + 56, 36, 36); vol(cr, BLANCO, 5); linea(cr, [(x + 62, yy + 56), (x + 62 + 24 * math.cos(i * 2 + j - 2.4), yy + 56 + 24 * math.sin(i * 2 + j - 2.4))], 5, ROJO); [(elipse(cr, x + 126 + 30 * (k % 2), yy + 36 + 34 * (k // 2), 10, 10), vol(cr, (AMARILLO, VERDE, ROJO, CIELO)[(k + i + j) % 4], 4)) for k in range(4)]
    caja(cr, 90, y - 600, 460, 300, 10); vol(cr, (214, 150, 90), 11); g = np.random.default_rng(4)
    for i in range(6):
        with en(cr, 170 + (i % 3) * 145, y - 525 + (i // 3) * 140, 1, g.uniform(-.12, .12)): caja(cr, -52, -48, 104, 96, 4); vol(cr, ((255, 250, 220), (255, 214, 110), (190, 236, 255))[i % 3], 5); [linea(cr, [(-34, -20 + 18 * k), (30 - 12 * k, -20 + 18 * k)], 4, (120, 100, 150)) for k in range(3)]; elipse(cr, 0, -42, 8, 8); plano(cr, ROJO, 3)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (206, 130, 74), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 130, y + 4), (W / 2 + i * 330, H * 1.2)], 6, osc((206, 130, 74), .4), .8) for i in range(-9, 10)]
def tasmania(cr, y=None, semilla=83):
    """Colina de Tasmania de noche: Vía Láctea, monte azul al fondo, eucaliptos y hierba (la antena va en la escena)."""
    y = y or H * .72; g = np.random.default_rng(semilla); grad(cr, 0, y, (16, 12, 84), (50, 50, 170), (220, 110, 180))
    for i in range(26): f = i / 25; halo(cr, lerp(-100, W * 1.05, f), lerp(y * .85, -40, f) + 40 * math.sin(i), 150 + 90 * g.random(), ((190, 150, 255), (255, 170, 220), (140, 200, 255))[i % 3], .22)
    for i in range(260): r = 1.4 + 4 * g.random() ** 4; elipse(cr, g.random() * W, g.random() * y, r, r); plano(cr, (255, 250, 226), 0, .5 + .5 * g.random())
    for k, c in enumerate(((90, 80, 190), (50, 90, 140))): suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 8, y - (200 - 120 * k) - 110 * g.random()) for i in range(9)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03, som=.25)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (56, 130, 110), 9, som=0, brillo=False)
    for x, e in ((90, 1.1), (1840, 1.3)): tubo(cr, [(x, y + 60), (x + 14, y - 130 * e), (x - 6, y - 300 * e)], 34, (190, 150, 170), 7); [(elipse(cr, x + a * e, y - b * e, 92 * e, 62 * e), vol(cr, c, 7)) for a, b, c in ((-60, 320, (40, 120, 110)), (60, 360, (50, 140, 120)), (0, 430, (60, 160, 130)))]
    for i in range(70): f = g.random(); x = g.uniform(-.1, 1.1) * W; yy = y + 14 + f * (H * 1.08 - y); [linea(cr, [(x + q * 7, yy), (x + q * 13, yy - 14 - 16 * f)], 4, (30, 90, 90)) for q in (-1, 0, 1)]
def pub(cr, y=None, pared=(150, 50, 60)):
    """Pub inglés: friso de madera, estantes con botellas, diana, lámparas verdes y ventanal con vidrieras."""
    y = y or H * .7; grad(cr, 0, y, osc(pared, .45), pared, cla(pared, .15)); g = np.random.default_rng(51)
    for i in range(-1, 12): caja(cr, i * 190, y - 230, 180, 236, 6); vol(cr, (130, 70, 44), 8, d=.05); caja(cr, i * 190 + 28, y - 196, 124, 160, 6); vol(cr, (156, 88, 52), 6, d=.05)
    caja(cr, 1120, 110, 720, 400, 10); vol(cr, (100, 54, 40), 12, d=.04)
    for j in range(2):
        for i in range(10): x = 1160 + 66 * i; h = 96 + g.uniform(-14, 22); c = ((60, 170, 110), (230, 150, 40), (190, 50, 70), (90, 140, 230))[(i + j) % 4]; caja(cr, x, 292 + 186 * j - h, 42, h, 10); vol(cr, c, 6); caja(cr, x + 13, 268 + 186 * j - h, 16, 32, 4); vol(cr, c, 5); caja(cr, x + 4, 292 + 186 * j - h * .6, 34, 28, 3); plano(cr, BLANCO)
        caja(cr, 1130, 292 + 186 * j, 700, 24, 4); vol(cr, (170, 98, 54), 8)
    caja(cr, 110, 90, 430, 390, 14); vol(cr, (100, 54, 40), 12)
    for i in range(4):
        for j in range(3): caja(cr, 132 + 98 * i, 112 + 118 * j, 90, 108, 4); vol(cr, ((255, 220, 120), (255, 170, 90), (120, 210, 190), (255, 240, 190))[(i * 2 + j) % 4], 6, som=.12)
    with en(cr, 830, 270): [(elipse(cr, 0, 0, r, r), vol(cr, c, 7)) for r, c in ((130, (50, 40, 60)), (108, (240, 226, 190)), (76, (200, 50, 50)), (46, (240, 226, 190)), (20, (50, 160, 80)))]
    for x in (420, 960, 1500): linea(cr, [(x, -40), (x, 26)], 10); poli(cr, [(x - 40, 20), (x + 40, 20), (x + 86, 84), (x - 86, 84)]); vol(cr, (30, 140, 90), 9); halo(cr, x, 110, 260, (255, 236, 150), .5)
    cr.rectangle(-W, y - 14, 3 * W, 28); vol(cr, (190, 110, 60), 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (170, 60, 80), 9, som=0, brillo=False); [(poli(cr, [(i * 160 - 100 + 80 * (j % 2), y + 50 + 100 * j), (i * 160 - 60 + 80 * (j % 2), y + 26 + 100 * j), (i * 160 - 20 + 80 * (j % 2), y + 50 + 100 * j), (i * 160 - 60 + 80 * (j % 2), y + 74 + 100 * j)]), plano(cr, (220, 160, 70))) for i in range(14) for j in range(4)]
def lapida(cr, x, y, e=1.0, s="", c=(170, 176, 200), r=0.0):
    """Lápida sencilla con la base en (x, y)."""
    with en(cr, x, y, e, r):
        sombra(cr, 0, 4, 130); cr.move_to(-100, 0); cr.line_to(-100, -190); cr.curve_to(-100, -300, 100, -300, 100, -190); cr.line_to(100, 0); cr.close_path(); vol(cr, c, 10, d=.07); caja(cr, -124, -26, 248, 34, 8); vol(cr, osc(c, .12), 8)
        texto(cr, s, 0, -190, 52, "golpe", (90, 90, 130), borde=0, fondo=0, maxw=170) if s else None; [linea(cr, [(-60 + 10 * i, -136 + 34 * i), (60 - 10 * i, -136 + 34 * i)], 7, (120, 122, 160)) for i in range(3)]
def cementerio(cr, y=None, semilla=52):
    """Cementerio inglés de día, tranquilo: verja, cipreses, capilla y césped."""
    y = y or H * .62; g = np.random.default_rng(semilla); grad(cr, 0, y, (120, 170, 220), (180, 210, 235), (240, 236, 220)); [nube(cr, W * a, b, e) for a, b, e in ((.16, 150, 1.0), (.55, 100, .8), (.85, 190, 1.0))]
    with en(cr, 1360, y + 10): caja(cr, -170, -230, 340, 240, 6); vol(cr, (206, 190, 176), 10); poli(cr, [(-196, -224), (0, -360), (196, -224)]); vol(cr, (120, 90, 120), 10); caja(cr, 110, -440, 100, 450, 6); vol(cr, (220, 204, 186), 10); poli(cr, [(96, -434), (160, -560), (224, -434)]); vol(cr, (120, 90, 120), 10); cr.new_path(); cr.move_to(-50, 6); cr.line_to(-50, -90); cr.curve_to(-50, -150, 30, -150, 30, -90); cr.line_to(30, 6); cr.close_path(); vol(cr, (110, 64, 50), 8)
    for x, e in ((110, 1.1), (430, .8), (800, .95), (1080, .75), (1720, 1.15)): caja(cr, x - 14, y - 60, 28, 70, 4); vol(cr, (120, 74, 50), 7); suave(cr, [(x, y - 430 * e), (x + 70 * e, y - 200 * e), (x + 50 * e, y - 30), (x - 50 * e, y - 30), (x - 70 * e, y - 200 * e)]); vol(cr, (40, 130, 100), 10)
    for i in range(-1, 34): linea(cr, [(i * 60, y - 100), (i * 60, y + 10)], 9, (60, 60, 90))
    linea(cr, [(-60, y - 78), (W + 60, y - 78)], 11, (60, 60, 90)); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (96, 180, 90), 10, som=0, brillo=False)
    [lapida(cr, x, y + 60, .5, "", c) for x, c in ((230, (180, 184, 206)), (560, (160, 166, 194)), (960, (190, 190, 206)), (1560, (166, 172, 200)))]
    for i in range(60): x, yy = g.uniform(-60, W + 60), g.uniform(y + 90, H * 1.05); linea(cr, [(x - 12, yy - 20), (x, yy), (x + 10, yy - 22)], 6, (60, 140, 70))
def hueco_ascensor(cr, y=None):
    """Hueco de un ascensor: vigas, raíles y puertas cerradas a los lados. Sin suelo, para que la cámara baje."""
    grad(cr, -H * .2, H * 1.2, (70, 60, 130), (44, 40, 100), (30, 24, 74))
    for j in range(-1, 9):
        for i in range(-1, 13): caja(cr, i * 180 + (j % 2) * 90 - 60, j * 150 - 40, 172, 142, 6); vol(cr, mez((70, 70, 140), (130, 120, 180), .2 * ((i + j) % 3)), 5, som=.2, d=.04)
    for x in (420, 1500): cr.rectangle(x - 26, -H, 52, 3 * H); vol(cr, METAL, 10); [(elipse(cr, x, 40 + 160 * k, 9, 9), plano(cr, INK)) for k in range(-2, 9)]
def ferreteria(cr, y=None, pared=(60, 150, 200)):
    """Tienda de herramientas: panel perforado con llaves, sierras y martillos, y estanterías de botes."""
    y = y or H * .7; grad(cr, 0, y, osc(pared, .3), pared, cla(pared, .2)); caja(cr, 80, 70, 1760, 470, 14); vol(cr, (240, 190, 110), 12, d=.04); [(elipse(cr, 120 + 60 * i, 110 + 60 * j, 6, 6), plano(cr, (180, 126, 70))) for i in range(29) for j in range(7)]
    for i in range(9):
        x = 190 + 196 * i; k = i % 4
        with en(cr, x, 300, 1.15, .1 * ((i % 3) - 1)):
            if k == 0: caja(cr, -12, -60, 24, 180, 8); vol(cr, MADERA, 7); caja(cr, -58, -104, 116, 52, 10); vol(cr, METAL, 8)
            elif k == 1: linea(cr, [(0, -80), (0, 100)], 40); linea(cr, [(0, -80), (0, 100)], 24, METAL); elipse(cr, 0, -90, 44, 44); vol(cr, METAL, 8); elipse(cr, 0, -106, 18, 26); plano(cr, (240, 190, 110), 5)
            elif k == 2: poli(cr, [(-26, -110), (26, -110), (16, 70), (-26, 70)]); vol(cr, (210, 220, 236), 8); caja(cr, -44, 66, 88, 64, 14); vol(cr, ROJO, 8)
            else: caja(cr, -20, -10, 40, 130, 14); vol(cr, (255, 200, 40), 8); caja(cr, -7, -110, 14, 106, 3); vol(cr, METAL, 6)
    for i in range(20): c = ((240, 80, 70), (70, 180, 110), (255, 200, 60), (120, 110, 220))[i % 4]; caja(cr, 20 + 98 * i, y - 146, 76, 100, 10); vol(cr, c, 7); caja(cr, 14 + 98 * i, y - 158, 88, 22, 6); vol(cr, METAL, 6); caja(cr, 28 + 98 * i, y - 112, 60, 36, 3); plano(cr, BLANCO)
    cr.rectangle(-W, y - 48, 3 * W, 40); vol(cr, (150, 90, 60), 9, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (120, 110, 160), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 190, y + 6), (W / 2 + i * 430, H * 1.1)], 5, (86, 78, 126)) for i in range(-6, 7)]
def muro_camara(cr, y=None, pared=(120, 150, 190)):
    """Pared de hormigón de la cámara acorazada, vista desde el pasillo: paneles lisos con marcas de encofrado y zócalo de peligro."""
    y = y or H * .78; g = np.random.default_rng(53); grad(cr, 0, y, osc(pared, .35), pared, cla(pared, .12))
    for i in range(-1, 5):
        for j in range(2): x0, y0 = i * 520 - 200 + 260 * (j % 2), -60 + j * 460; caja(cr, x0, y0, 510, 450, 4); vol(cr, mez(pared, (200, 200, 210), .1 + .1 * ((i + j) % 3)), 6, som=.12, d=.02); [(elipse(cr, x0 + a, y0 + b, 13, 13), plano(cr, osc(pared, .3))) for a in (60, 450) for b in (70, 380)]
    for i in range(70): x, yy = g.uniform(-60, W + 60), g.uniform(0, y); elipse(cr, x, yy, g.uniform(3, 9), g.uniform(3, 7)); plano(cr, osc(pared, .2), 0, .6)
    cr.rectangle(-W, y - 52, 3 * W, 52); vol(cr, AMARILLO, 7, som=0); [(poli(cr, [(i * 90, y - 50), (i * 90 + 45, y - 50), (i * 90 + 15, y - 2), (i * 90 - 30, y - 2)]), plano(cr, INK)) for i in range(-4, 28)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (96, 96, 140), 10, som=0, brillo=False); [linea(cr, [(W / 2 + i * 200, y + 6), (W / 2 + i * 450, H * 1.1)], 5, (66, 66, 106)) for i in range(-6, 7)]

# ---------- BILLETE SOLO IDA: largo L4 (cinco días): estación, Londres 1666, Roma 64, Leningrado 1941, Tenochtitlan 1520 y el Somme 1916 ----------
def fuego(cr, x, y, w, h, t=0.0, s=0, cara=None, mira=(0, 0)):
    """Llama animada con la base en (x, y): tres capas de lenguas. cara = expresión, si la llama es un personaje."""
    for j, (c, q, a) in enumerate((((236, 54, 40), 1.0, 1.0), ((255, 138, 24), .74, .74), ((255, 222, 70), .46, .46))):
        n = 5; p = [(x - w * q / 2, y)]
        for i in range(n):
            f = (i + .5) / n; al = h * a * (.55 + .45 * math.sin(math.pi * f)) * (.84 + .16 * math.sin(t * 9 + i * 2.1 + s + j)); d = w * .06 * math.sin(t * 6 + i + s)
            p += [(x + w * q * (f - .5) + d, y - al), (x + w * q * (f - .5 + .5 / n), y - al * .52)]
        p[-1] = (x + w * q / 2, y - h * .1); suave(cr, p + [(x + w * q * .4, y + 8), (x - w * q * .4, y + 8)]); vol(cr, c, 8 if j == 0 else 0, som=.12, d=.05, brillo=j == 0)
    if cara: ojos(cr, x, y - h * .34, w * .13, cara, mira, t, (255, 190, 50)); boca(cr, x, y - h * .13, w * .13, cara, t)
def humo(cr, x, y, t, n=5, e=1.0, c=(90, 74, 110), a=1.0):
    """Columna de humo que sube."""
    for i in range(n): f = (t * .22 + i / n) % 1; r = (34 + 90 * f) * e; elipse(cr, x + 60 * e * math.sin(f * 5 + i), y - 420 * e * f, r, r * .86); plano(cr, mez(c, (190, 170, 200), f * .5), 0, a * (1 - f) * .85)
def estacion(cr, y=None):
    """Estación de los billetes: bóveda de cristal, reloj, ventanales de colores, andén y baldosas."""
    y = y or H * .72; grad(cr, 0, y, (250, 150, 90), (255, 190, 110), (255, 226, 160)); g = np.random.default_rng(61)
    for i in range(5):
        x = W * (i + .5) / 5; caja(cr, x - 150, 120, 300, y - 60, 150); vol(cr, (126, 70, 60), 10, d=.03); caja(cr, x - 122, 150, 244, y - 90, 122); vol(cr, ((90, 200, 230), (255, 214, 110), (120, 220, 170))[i % 3], 7, brillo=False)
        [linea(cr, [(x + q, 150), (x + q, y)], 9, (126, 70, 60)) for q in (-60, 0, 60)]; [linea(cr, [(x - 122, q), (x + 122, q)], 9, (126, 70, 60)) for q in (300, 450, 600)]
    for i in range(9): linea(cr, [(W * i / 8, 96), (W * (i + .5) / 8, 10)], 12, (110, 60, 60)); linea(cr, [(W * (i + 1) / 8, 96), (W * (i + .5) / 8, 10)], 12, (110, 60, 60))
    cr.rectangle(-W, 78, 3 * W, 40); vol(cr, (190, 80, 60), 9, som=.3); damas(cr, y, (236, 180, 120), (196, 110, 80)); cr.rectangle(-W, y - 22, 3 * W, 34); vol(cr, (150, 70, 60), 8, som=.2)
def londres1666(cr, y=None, arde=1, semilla=62):
    """Londres de noche en septiembre de 1666: casas de madera que casi se tocan, la torre cuadrada de San Pablo y el cielo naranja."""
    y = y or H * .72; g = np.random.default_rng(semilla); grad(cr, 0, y, *(((40, 20, 90), (170, 50, 100), (255, 140, 60)) if arde else ((20, 22, 96), (50, 50, 160), (130, 90, 190))))
    [(elipse(cr, g.uniform(0, W), g.uniform(0, 300), 4, 4), plano(cr, BLANCO, 0, .8)) for _ in range(30)]
    P = (150, 110, 150); caja(cr, 860, y - 520, 520, 540, 6); vol(cr, P, 9, d=.04); caja(cr, 1050, y - 700, 160, 260, 4); vol(cr, cla(P, .1), 9); [(caja(cr, 900 + i * 90, y - 440, 46, 150, 23), vol(cr, (255, 200, 110), 6)) for i in range(5)]
    if arde: [halo(cr, W * q, y - 160, 460, (255, 170, 60), .55) for q in (.1, .4, .7, .95)]
    x = -40; i = 0
    while x < W + 60:
        if 800 < x < 1120: x = 1330
        w = g.uniform(210, 270); h = g.uniform(430, 560); c = ((250, 220, 170), (240, 190, 140), (226, 200, 190), (250, 206, 120))[i % 4]; d = 26
        for n in range(3):                                                # cada piso sale un poco más que el de abajo
            a = d * n; y1 = y - h * n / 3; caja(cr, x - a / 2, y1 - h / 3, w + a, h / 3 + 6, 4); vol(cr, c, 8, d=.05); [linea(cr, [(x - a / 2 + (w + a) * q, y1), (x - a / 2 + (w + a) * q, y1 - h / 3)], 12, (92, 48, 40)) for q in (0, .5, 1)]; linea(cr, [(x - a / 2, y1 - h / 3), (x + w + a / 2, y1 - h / 3)], 14, (92, 48, 40))
            for q in (.25, .75): caja(cr, x - a / 2 + (w + a) * q - 28, y1 - h / 3 + 34, 56, 70, 5); vol(cr, (255, 206, 90) if g.random() > .4 else (80, 80, 150), 6)
        poli(cr, [(x - 60, y - h + 4), (x + w / 2, y - h - 150), (x + w + 60, y - h + 4)]); vol(cr, (170, 70, 60), 9); x += w + 44; i += 1
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (150, 104, 110), 9, som=0, brillo=False)
    for j in range(7):
        f = (j / 6) ** 1.4; yy = y + 22 + f * (H * 1.1 - y); r = 22 + 52 * f
        for k in range(-2, int(W / (2.2 * r)) + 3): elipse(cr, k * 2.2 * r + (j % 2) * r, yy, r, r * .4); plano(cr, mez((176, 124, 120), (126, 84, 104), (k * 5 + j) % 3 / 2), 3)
def roma64(cr, y=None, arde=1, semilla=63):
    """Roma, julio del 64: bloques de pisos de ladrillo y estuco, soportales, un templo en la colina y cielo de fuego."""
    y = y or H * .72; g = np.random.default_rng(semilla); grad(cr, 0, y, *(((60, 20, 80), (210, 60, 70), (255, 170, 70)) if arde else ((40, 120, 230), (130, 200, 255), (255, 232, 180))))
    suave(cr, [(-200, y + 40), (200, y - 260), (900, y - 440), (1500, y - 300), (2200, y - 160), (2200, y + 60), (-200, y + 60)]); vol(cr, (130, 60, 90) if arde else (120, 180, 90), 9, d=.03)
    X, Y = 930, y - 420; caja(cr, X - 230, Y - 10, 460, 40, 4); vol(cr, (255, 232, 200), 8); [(caja(cr, X - 205 + i * 74, Y - 170, 34, 165, 8), vol(cr, (255, 240, 214), 7)) for i in range(6)]; caja(cr, X - 230, Y - 200, 460, 34, 4); vol(cr, (255, 232, 200), 8); poli(cr, [(X - 250, Y - 198), (X, Y - 300), (X + 250, Y - 198)]); vol(cr, (240, 120, 80), 9)
    if arde: [halo(cr, W * q, y - 180, 480, (255, 190, 60), .5) for q in (.05, .45, .85)]
    x = -60; i = 0
    while x < W + 60:
        if 640 < x < 960: x = 1230
        w = g.uniform(270, 350); h = g.uniform(470, 640); c = ((226, 120, 80), (250, 190, 130), (206, 96, 70), (240, 160, 110))[i % 4]; i += 1
        caja(cr, x, y - h, w, h + 20, 4); vol(cr, c, 9, d=.04); poli(cr, [(x - 26, y - h + 6), (x + 20, y - h - 66), (x + w - 20, y - h - 66), (x + w + 26, y - h + 6)]); vol(cr, (190, 70, 50), 9)
        for j in range(4):
            for k in range(3):
                wx, wy = x + w * (k + .5) / 3, y - h + 60 + j * (h - 190) / 4; caja(cr, wx - 27, wy - 20, 54, 68, 27 if j % 2 else 6); vol(cr, (255, 210, 90) if g.random() > .45 else (90, 40, 80), 6)
            linea(cr, [(x, y - h + 130 + j * (h - 190) / 4), (x + w, y - h + 130 + j * (h - 190) / 4)], 7, osc(c, .35))
        for k in range(2): caja(cr, x + 22 + k * w / 2, y - 130, w / 2 - 44, 150, 50); vol(cr, (92, 40, 70), 7); poli(cr, [(x + 10 + k * w / 2, y - 130), (x + w / 2 - 10 + k * w / 2, y - 130), (x + w / 2 + k * w / 2, y - 96), (x + k * w / 2, y - 96)]); vol(cr, ((230, 60, 60), (255, 210, 90))[(k + i) % 2], 6)
        x += w + 26
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (222, 160, 120), 9, som=0, brillo=False)
    for j in range(16): f = (j // 4) / 3; suave(cr, [(q[0] + (j % 4) * 540 - 120 + (j // 4 % 2) * 260, q[1] + y + 60 + f * 220) for q in ((0, 0), (150, -18), (300, 6), (280, 46), (120, 58), (-20, 36))]); vol(cr, (240, 186, 146), 6, d=.06)
def leningrado(cr, y=None, noche=False, semilla=64):
    """Leningrado, invierno de 1941: fachadas de color pastel con columnas, la cúpula dorada, nieve en todo y ventanas apagadas."""
    y = y or H * .72; g = np.random.default_rng(semilla); grad(cr, 0, y, *(((16, 20, 86), (50, 60, 160), (120, 130, 220)) if noche else ((90, 130, 220), (160, 190, 245), (236, 226, 250))))
    X = 1180; caja(cr, X - 190, y - 420, 380, 430, 6); vol(cr, (214, 190, 210), 9, d=.04); caja(cr, X - 110, y - 560, 220, 150, 6); vol(cr, (226, 204, 220), 9); [linea(cr, [(X - 84 + i * 42, y - 540), (X - 84 + i * 42, y - 420)], 12, (160, 130, 170)) for i in range(5)]
    cr.move_to(X - 120, y - 556); cr.curve_to(X - 130, y - 740, X + 130, y - 740, X + 120, y - 556); cr.close_path(); vol(cr, (250, 190, 50), 10); caja(cr, X - 16, y - 770, 32, 70, 8); vol(cr, (250, 190, 50), 7)
    x = -80; i = 0
    while x < W + 60:
        if 880 < x < 1300: x = 1400
        w = g.uniform(300, 380); h = g.uniform(360, 480); c = ((250, 206, 120), (130, 190, 200), (240, 160, 150), (170, 200, 160))[i % 4]; i += 1
        caja(cr, x, y - h, w, h + 20, 4); vol(cr, c, 9, d=.04); [(caja(cr, x + w * (k + .5) / 4 - 24, y - h + 50 + j * 130, 48, 84, 6), vol(cr, (70, 80, 140), 6), linea(cr, [(x + w * (k + .5) / 4 - 18, y - h + 58 + j * 130), (x + w * (k + .5) / 4 + 18, y - h + 126 + j * 130)], 5, BLANCO, .7), linea(cr, [(x + w * (k + .5) / 4 + 18, y - h + 58 + j * 130), (x + w * (k + .5) / 4 - 18, y - h + 126 + j * 130)], 5, BLANCO, .7)) for k in range(4) for j in range(3)]
        suave(cr, [(x - 24, y - h + 14), (x, y - h - 40), (x + w * .3, y - h - 56), (x + w * .7, y - h - 40), (x + w + 20, y - h - 30), (x + w + 24, y - h + 18), (x + w * .6, y - h + 6), (x + w * .3, y - h + 22)]); vol(cr, (246, 250, 255), 8); x += w + 20
    suave(cr, [(-W, 2 * H), (-W, y + 20), (0, y - 6), (500, y + 14), (1000, y - 10), (1500, y + 12), (2100, y - 6), (2 * W, y + 20), (2 * W, 2 * H)]); vol(cr, (222, 232, 255), 10, d=.02, som=.12)
    for j in range(9): xx = g.uniform(-60, W); yy = g.uniform(y + 60, H); suave(cr, [(xx, yy), (xx + 120, yy - 26), (xx + 260, yy), (xx + 130, yy + 16)]); plano(cr, BLANCO, 0, .8)
def tenochtitlan(cr, y=None, momento="dia", semilla=65):
    """Tenochtitlan sobre el lago: volcanes nevados, el Templo Mayor con sus dos santuarios, casas blancas, calzada y agua turquesa."""
    y = y or H * .6; g = np.random.default_rng(semilla); grad(cr, 0, y, *dict(dia=((30, 130, 235), (110, 210, 250), (255, 240, 200)), ocaso=((90, 40, 140), (240, 100, 100), (255, 200, 110)), noche=((16, 20, 90), (50, 50, 150), (120, 80, 180)))[momento])
    for a, b, h in ((120, 620, 300), (1320, 700, 360)): poli(cr, [(a, y), (a + b * .42, y - h), (a + b * .58, y - h), (a + b, y)]); vol(cr, (120, 110, 190), 9); poli(cr, [(a + b * .3, y - h * .72), (a + b * .42, y - h), (a + b * .58, y - h), (a + b * .7, y - h * .72), (a + b * .58, y - h * .62), (a + b * .5, y - h * .74), (a + b * .4, y - h * .6)]); vol(cr, BLANCO, 7)
    for i in range(15): x = -40 + i * 136; h = g.uniform(60, 130); caja(cr, x, y - h, 128, h + 20, 4); vol(cr, ((255, 246, 226), (250, 226, 190), (246, 200, 160))[i % 3], 7); caja(cr, x + 44, y - 56, 36, 60, 4); vol(cr, (120, 60, 60), 5)
    X = 960
    for j in range(5): q = 360 - j * 58; caja(cr, X - q, y - 76 - j * 74, 2 * q, 82, 4); vol(cr, mez((240, 200, 150), (226, 150, 110), j * .15), 9, d=.06)
    poli(cr, [(X - 90, y + 4), (X - 62, y - 372), (X + 62, y - 372), (X + 90, y + 4)]); vol(cr, (255, 226, 180), 8); [linea(cr, [(X - 88 + j * 1.2, y - 12 - j * 22), (X + 88 - j * 1.2, y - 12 - j * 22)], 5, (190, 120, 90)) for j in range(16)]
    for sg, c in ((-1, (40, 150, 220)), (1, (220, 50, 60))): caja(cr, X + sg * 70 - 54, y - 470, 108, 104, 4); vol(cr, (255, 240, 210), 8); caja(cr, X + sg * 70 - 20, y - 430, 40, 64, 4); vol(cr, (90, 40, 60), 6); poli(cr, [(X + sg * 70 - 64, y - 466), (X + sg * 70 - 44, y - 560), (X + sg * 70 + 44, y - 560), (X + sg * 70 + 64, y - 466)]); vol(cr, c, 8)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (20, 160, 180) if momento == "dia" else (50, 90, 170), 8, som=0, brillo=False); [linea(cr, [(x_, y_), (x_ + g.uniform(60, 160), y_)], 6, BLANCO, .3) for x_, y_ in ((g.uniform(-40, W), y + 20 + (H - y) * g.random()) for _ in range(46))]
def chinampa(cr, y=None):
    """Orilla de la ciudad: suelo de estuco claro y maceteros de maíz, para poner delante de tenochtitlan."""
    y = y or H * .78; cr.rectangle(-W, y, 3 * W, H); vol(cr, (246, 210, 160), 10, som=.12, brillo=False); [linea(cr, [(-100 + j * 220, y + 6), (-260 + j * 254, H * 1.2)], 6, (206, 150, 110), .8) for j in range(11)]
def somme(cr, y=None, momento="alba", semilla=66):
    """Campo del Somme: cielo de amanecer, colinas verdes, alambradas y hierba con amapolas."""
    y = y or H * .55; g = np.random.default_rng(semilla); grad(cr, 0, y, *(((60, 130, 235), (150, 210, 255), (255, 226, 150)) if momento == "alba" else ((70, 50, 110), (170, 100, 130), (250, 170, 110)))); halo(cr, 1420, y - 120, 460, (255, 244, 180), .95); elipse(cr, 1420, y - 120, 74, 74); vol(cr, (255, 236, 130), 7); [nube(cr, W * a, y * b, e) for a, b, e in ((.14, .3, 1.1), (.52, .18, .8), (.95, .24, 1.0))]
    suave(cr, [(-W, 2 * H), (-300, y + 10), (300, y - 60), (900, y - 14), (1500, y - 70), (2300, y), (2 * W, 2 * H)]); vol(cr, (110, 170, 90), 9, d=.03); suave(cr, [(-W, 2 * H), (-300, y + 90), (400, y + 56), (1000, y + 90), (1700, y + 50), (2300, y + 90), (2 * W, 2 * H)]); vol(cr, (150, 190, 80), 9, d=.03, som=.15)
    for j in range(8): elipse(cr, g.uniform(0, W), g.uniform(y + 130, H), g.uniform(60, 130), g.uniform(16, 34)); vol(cr, (150, 110, 80), 7)
    for j in range(60): xx, yy = g.uniform(-20, W + 20), g.uniform(y + 80, H + 20); f = .5 + (yy - y) / (H - y); linea(cr, [(xx, yy), (xx + 3, yy - 26 * f)], 5, (60, 130, 60)); elipse(cr, xx + 3, yy - 30 * f, 12 * f, 9 * f); vol(cr, (236, 40, 46), 4)
def alambrada(cr, y=700):
    for x in range(-100, W + 200, 230): tubo(cr, [(x - 40, y + 60), (x + 4, y), (x + 50, y - 66)], 14, (130, 80, 50), 5); tubo(cr, [(x + 40, y + 60), (x, y), (x - 44, y - 66)], 14, (130, 80, 50), 5)
    for q in (-40, 0, 40): linea(cr, [(x, y + q + 14 * math.sin(x / 38)) for x in range(-160, W + 200, 26)], 7, INK); linea(cr, [(x, y + q + 14 * math.sin(x / 38)) for x in range(-160, W + 200, 26)], 3, METAL)
def trinchera(cr, y=300, semilla=67):
    """Dentro de la trinchera: cielo de mañana arriba, sacos terreros, pared de tablones y suelo de barro con pasarela."""
    g = np.random.default_rng(semilla); grad(cr, 0, y + 40, (70, 150, 245), (170, 220, 255), (255, 236, 190)); halo(cr, 1500, 60, 420, (255, 246, 200), .9)
    cr.rectangle(-W, y + 70, 3 * W, 2 * H); vol(cr, (166, 104, 70), 9, som=0, brillo=False)
    for i in range(16): caja(cr, -60 + i * 128, y + 110, 118, 560, 4); vol(cr, ((200, 134, 80), (180, 112, 66), (214, 150, 92))[i % 3], 7, d=.04); [(elipse(cr, i * 128, y + q, 6, 6), plano(cr, INK)) for q in (140, 560)]
    for r in range(3):
        for i in range(-1, 14): x = i * 156 + (r % 2) * 78; suave(cr, [(x, y + 104 - r * 52), (x + 6, y + 52 - r * 52), (x + 76, y + 42 - r * 52), (x + 148, y + 54 - r * 52), (x + 150, y + 100 - r * 52), (x + 76, y + 112 - r * 52)]); vol(cr, mez((220, 190, 130), (190, 150, 100), float(g.random())), 7)
    cr.rectangle(-W, 860, 3 * W, H); vol(cr, (130, 78, 60), 9, som=0, brillo=False); [(caja(cr, -40 + i * 124, 900, 112, 130, 6), vol(cr, (190, 124, 76), 7)) for i in range(17)]
def tierra_corte(cr, y=420):
    """El campo en corte: arriba, hierba y cráteres; abajo, tierra con un refugio y su escalera."""
    somme(cr, y - 40); g = np.random.default_rng(68); suave(cr, [(-W, 2 * H), (-300, y + 6), (400, y - 10), (1000, y + 12), (1600, y - 8), (2300, y + 6), (2 * W, 2 * H)]); vol(cr, (150, 92, 64), 11, som=.1)
    for i in range(50): x, yy, r = g.uniform(-40, W + 40), g.uniform(y + 60, H), g.uniform(8, 28); elipse(cr, x, yy, r * 1.3, r); vol(cr, ((180, 116, 80), (220, 206, 190), (120, 70, 56))[i % 3], 4)
    poli(cr, [(1530, y - 10), (1640, y - 10), (1330, 700), (1220, 700)]); vol(cr, (70, 40, 60), 9); caja(cr, 420, 660, 940, 330, 26); vol(cr, (92, 56, 72), 12); [linea(cr, [(1600 - j * 42, y + 26 + j * 44), (1540 - j * 42, y + 26 + j * 44)], 12, (200, 130, 80)) for j in range(6)]
    for x in (450, 760, 1070, 1330): caja(cr, x, 672, 26, 316, 4); vol(cr, (190, 120, 70), 7)
    caja(cr, 430, 664, 920, 26, 4); vol(cr, (190, 120, 70), 7); caja(cr, 420, 966, 940, 40, 6); vol(cr, (160, 98, 62), 8)

# ---------- SIMULACRO: el cinturón (Y16) ----------
def vestidor(cr, y=None, pared=(120, 90, 235)):
    """SIMULACRO: vestidor lila: papel de lunares, armario abierto con ropa colgada, espejo de pie, lámpara rosa y tarima con alfombra."""
    y = y or H * .68; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .3), pared, cla(pared, .4))
    for i in range(-1, int(W / 90) + 2):
        for j in range(int(y / 90) + 1): elipse(cr, i * 90 + (j % 2) * 45, j * 90 + 20, 13, 13); plano(cr, BLANCO, 0, .2)
    x0, x1, t = W * .47, W * 1.02, y - 900 * u                       # armario
    caja(cr, x0, t, x1 - x0, 920 * u, 18); vol(cr, (255, 150, 70), 12); caja(cr, x0 + 34 * u, t + 40 * u, x1 - x0 - 68 * u, 830 * u, 10); vol(cr, (110, 40, 110), 9, brillo=False)
    linea(cr, [(x0 + 36 * u, t + 110 * u), (x1 - 36 * u, t + 110 * u)], 24); linea(cr, [(x0 + 36 * u, t + 110 * u), (x1 - 36 * u, t + 110 * u)], 12, METAL)
    for i, c in enumerate(((255, 90, 120), (60, 210, 200), (255, 214, 60), (90, 150, 255), (250, 250, 255))):
        x = x0 + (96 + 100 * i) * u; linea(cr, [(x, t + 104 * u), (x, t + 150 * u)], 8); poli(cr, [(x - 22 * u, t + 150 * u), (x + 22 * u, t + 150 * u), (x + 74 * u, t + 220 * u), (x + 52 * u, t + 260 * u), (x + 46 * u, t + (440 + 50 * (i % 2)) * u), (x - 46 * u, t + (440 + 50 * (i % 2)) * u), (x - 52 * u, t + 260 * u), (x - 74 * u, t + 220 * u)]); vol(cr, c, 8)
        [(elipse(cr, x, t + (250 + 56 * k) * u, 6 * u, 6 * u), plano(cr, INK)) for k in range(3)]
    cr.rectangle(x0 + 34 * u, t + 620 * u, x1 - x0 - 68 * u, 26 * u); vol(cr, (255, 170, 90), 7)
    for i, c in enumerate(((230, 60, 80), (50, 60, 150), (90, 200, 100))): caja(cr, x0 + (70 + 160 * i) * u, t + 740 * u, 130 * u, 110 * u, 10); vol(cr, c, 8); caja(cr, x0 + (62 + 160 * i) * u, t + 716 * u, 146 * u, 36 * u, 8); vol(cr, cla(c, .25), 7)
    ex, ey = W * .17, y - 420 * u; linea(cr, [(ex - 110 * u, y + 20), (ex, ey), (ex + 110 * u, y + 20)], 26, MADERA); elipse(cr, ex, ey, 142 * u, 330 * u); vol(cr, (255, 200, 60), 11); elipse(cr, ex, ey, 112 * u, 298 * u); vol(cr, (176, 230, 255), 8, som=.15); [linea(cr, [(ex + (q - 50) * u, ey + 80 * u), (ex + (q + 50) * u, ey - 100 * u)], 18 * u, BLANCO, .6) for q in (-30, 24)]
    cr.rectangle(-W, y - 34 * u, 3 * W, 36 * u); vol(cr, BLANCO, 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (232, 150, 96), 9, som=0, brillo=False)
    for i in range(-9, 10): linea(cr, [(W / 2 + i * 130, y + 4), (W / 2 + i * 330, H * 1.2)], 6, osc((232, 150, 96), .4), .8)
    elipse(cr, W * .46, y + 190 * u, 440 * u, 100 * u); vol(cr, (60, 200, 200), 9, d=.04); elipse(cr, W * .46, y + 190 * u, 370 * u, 76 * u); col(cr, BLANCO); cr.set_line_width(10); cr.stroke()
def salita(cr, y=None, pared=(40, 170, 160)):
    """SIMULACRO: la salita de la vecina: papel de flores, tele antigua, lámpara de pie, cuadros de gatos, tapete y alfombra."""
    y = y or H * .68; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .35), pared, cla(pared, .3))
    for i in range(-1, int(W / 130) + 2):
        for j in range(int(y / 130) + 1):
            x, yy = i * 130 + (j % 2) * 65, j * 130 + 30; [(elipse(cr, x + 15 * math.cos(TAU * k / 5), yy + 15 * math.sin(TAU * k / 5), 11, 11), plano(cr, (255, 230, 200), 0, .3)) for k in range(5)]
    for x, yy, c in ((.17, 700, (255, 150, 70)), (.42, 780, (170, 130, 255))):
        with en(cr, W * x, y - yy * u, u, .04 if x < .3 else -.05): elipse(cr, 0, 0, 116, 136); vol(cr, (255, 200, 60), 10); elipse(cr, 0, 0, 90, 110); vol(cr, (255, 240, 220), 7, som=.15); [(poli(cr, [(s * 56, -10), (s * 50, -70), (s * 12, -42)]), vol(cr, c, 6)) for s in (-1, 1)]; elipse(cr, 0, 14, 62, 56); vol(cr, c, 7); ojos(cr, 0, 4, 19, "picaro", (.4, 0)); boca(cr, 0, 42, 15, "sonrisa")
    lx = W * .9; linea(cr, [(lx, y + 30), (lx, y - 560 * u)], 24); linea(cr, [(lx, y + 30), (lx, y - 560 * u)], 11, (255, 200, 60)); halo(cr, lx, y - 560 * u, 420 * u, (255, 236, 160), .8); poli(cr, [(lx - 80 * u, y - 700 * u), (lx + 80 * u, y - 700 * u), (lx + 140 * u, y - 520 * u), (lx - 140 * u, y - 520 * u)]); vol(cr, (255, 110, 130), 10)
    caja(cr, W * .56, y - 180 * u, 270 * u, 190 * u, 12); vol(cr, (170, 90, 60), 10); caja(cr, W * .57, y - 410 * u, 250 * u, 230 * u, 30); vol(cr, (255, 130, 60), 11); caja(cr, W * .57 + 26 * u, y - 380 * u, 160 * u, 170 * u, 24); vol(cr, (150, 230, 255), 8); [(elipse(cr, W * .57 + 218 * u, y - (350 - 50 * k) * u, 13 * u, 13 * u), vol(cr, AMARILLO, 5)) for k in range(2)]; [linea(cr, [(W * .57 + 125 * u, y - 410 * u), (W * .57 + (125 + s * 80) * u, y - 510 * u)], 9) for s in (-1, 1)]
    cr.rectangle(-W, y - 34 * u, 3 * W, 36 * u); vol(cr, (255, 240, 220), 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (176, 90, 70), 9, som=0, brillo=False); damas(cr, y, (240, 170, 130), (190, 96, 90))
    elipse(cr, W * .45, y + 200 * u, 460 * u, 104 * u); vol(cr, (150, 70, 170), 9, d=.04); elipse(cr, W * .45, y + 200 * u, 390 * u, 78 * u); col(cr, (255, 200, 90)); cr.set_line_width(12); cr.stroke()
def clase(cr, y=None, pared=(255, 170, 80)):
    """SIMULACRO: aula: pared naranja, pizarra verde enorme en el centro (de y−900 a y−330), globo terráqueo, libros y suelo de tarima."""
    y = y or H * .68; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .25), pared, cla(pared, .35)); [(cr.rectangle(i * 120, -H, 58, y + H), plano(cr, BLANCO, 0, .1)) for i in range(-1, 18)]
    caja(cr, W * .5 - 490 * u, y - 900 * u, 980 * u, 600 * u, 16); vol(cr, (190, 110, 60), 13); caja(cr, W * .5 - 450 * u, y - 862 * u, 900 * u, 522 * u, 8); vol(cr, (30, 120, 100), 9, som=.2, brillo=False)
    g = np.random.default_rng(91); [(elipse(cr, W * .5 + g.uniform(-380, 380) * u, y - g.uniform(400, 800) * u, 90 * u, 34 * u), plano(cr, BLANCO, 0, .05)) for _ in range(12)]; caja(cr, W * .5 - 200 * u, y - 306 * u, 400 * u, 26 * u, 6); vol(cr, (220, 140, 80), 7); [(caja(cr, W * .5 + (q - 30) * u, y - 324 * u, 54 * u, 18 * u, 6), vol(cr, c, 4)) for q, c in ((-120, BLANCO), (0, (255, 230, 110)), (110, (255, 140, 170)))]
    cr.rectangle(-W, y - 30 * u, 3 * W, 32 * u); vol(cr, BLANCO, 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (150, 100, 190), 9, som=0, brillo=False); damas(cr, y, (200, 170, 240), (130, 90, 200))

# ---------- BILLETE SOLO IDA: Perú inca (B11) y la España de 1985 (B12) ----------
def andes(cr, y=None, momento="dia", semilla=91):
    """Valle andino: picos nevados, terrazas de cultivo, casas incas de piedra con techo de paja y hierba. momento: dia, ocaso."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); o = momento == "ocaso"
    grad(cr, 0, y, *(((90, 50, 170), (250, 110, 120), (255, 210, 120)) if o else ((20, 110, 230), (90, 190, 255), (220, 246, 255))))
    sx = W * .8; halo(cr, sx, y * .24, 420 * u, (255, 246, 190), .95); elipse(cr, sx, y * .24, 84 * u, 84 * u); plano(cr, (255, 250, 214)); [nube(cr, W * a, y * b, e * u, (255, 200, 180) if o else BLANCO) for a, b, e in ((.14, .14, 1.2), (.56, .2, .9), (.95, .42, 1.1))]
    for x, h, c in ((.1, 640, (120, 110, 190)), (.52, 780, (140, 126, 206)), (.94, 600, (112, 104, 184))):
        a, b = W * x, y - h * u; poli(cr, [(a - 380 * u, y + 40), (a, b), (a + 390 * u, y + 40)]); vol(cr, mez(c, (240, 90, 110), .3) if o else c, 10, d=.05)
        poli(cr, [(a - 105 * u, b + 215 * u), (a, b), (a + 108 * u, b + 215 * u), (a + 60 * u, b + 170 * u), (a + 14 * u, b + 236 * u), (a - 40 * u, b + 172 * u)]); vol(cr, (250, 252, 255), 8, d=.05)
    for k in range(5):                                                   # terrazas
        yy = y - (300 - 64 * k) * u; c = ((90, 180, 80), (150, 200, 70), (70, 160, 90), (190, 200, 80), (110, 190, 80))[k]
        suave(cr, [(-W, 2 * H), (-.2 * W, yy + 30), (W * .25, yy - 24 * (k % 2) * u), (W * .6, yy + 26 * u), (W * 1.2, yy - 30 * u), (2 * W, 2 * H)]); vol(cr, c, 8, d=.03, som=.2)
        for i in range(-1, int(W / (74 * u)) + 2): elipse(cr, i * 74 * u + 20 * k, yy + (30 + 6 * math.sin(i)) * u, 34 * u, 15 * u); vol(cr, (190, 176, 170), 4, som=.2)
    for x, e in ((.13, 1.0), (.88, 1.15)):
        with en(cr, W * x, y + 16 * u, e * u):
            poli(cr, [(-150, 0), (-134, -220), (134, -220), (150, 0)]); vol(cr, (206, 190, 186), 10, d=.05); [(caja(cr, -132 + i * 68 + (j % 2) * 20, -52 - j * 52, 58, 42, 10), plano(cr, (186 + 12 * ((i + j) % 3), 170, 170), 4)) for i in range(4) for j in range(4) if -132 + i * 68 + (j % 2) * 20 < 80]
            poli(cr, [(-44, 0), (-32, -140), (32, -140), (44, 0)]); vol(cr, (92, 50, 60), 8); poli(cr, [(-184, -204), (-70, -360), (70, -360), (184, -204)]); vol(cr, (236, 184, 70), 10); [linea(cr, [(q * .5, -346), (q * 1.05, -212)], 6, (190, 130, 50)) for q in range(-140, 160, 40)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (128, 190, 76), 9, som=0, brillo=False)
    for i in range(60): f = g.random(); x, yy = g.uniform(-.05, 1.05) * W, y + 30 + f * (H - y); [linea(cr, [(x + q, yy), (x + q * 1.8, yy - (22 + 24 * f) * u)], 6 * u, (84, 150, 60)) for q in (-11, 0, 11)]
def sala_inca(cr, y=None, c=(206, 150, 120)):
    """Dentro de una casa inca: muro de piedras encajadas, hornacinas en trapecio con vasijas y un disco de oro, tejidos y suelo de esteras."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(92); grad(cr, 0, y, osc(c, .35), c, cla(c, .2)); yy = -40; j = 0
    while yy < y:
        h = (92 + 30 * (j % 2)) * u; x = -100 - 60 * (j % 3)
        while x < W + 80: w = (120 + 100 * g.random()) * u; caja(cr, x + 4, yy + 4, w - 8, h - 8, 20); vol(cr, mez(c, ((236, 190, 150), (180, 120, 120), (214, 160, 140))[int(g.random() * 3)], .5), 6, d=.07, som=.28); x += w
        yy += h; j += 1
    for i, x in enumerate((.16, .84)):
        with en(cr, W * x, y - 480 * u, u): poli(cr, [(-112, 150), (-88, -150), (88, -150), (112, 150)]); vol(cr, (96, 44, 70), 12, brillo=False); suave(cr, [(-46, 146), (-74, 60), (-26, 6), (26, 6), (74, 60), (46, 146)]); vol(cr, ((230, 90, 50), (60, 160, 170))[i], 9); linea(cr, [(-56, 70), (-20, 90), (20, 60), (56, 84)], 10, AMARILLO); caja(cr, -28, -20, 56, 34, 10); vol(cr, ((230, 90, 50), (60, 160, 170))[i], 7)
    with en(cr, W * .5, y - 690 * u, u): halo(cr, 0, 0, 260, (255, 230, 120), .7); [(poli(cr, [(math.cos(a - .1) * 96, math.sin(a - .1) * 96), (math.cos(a) * 158, math.sin(a) * 158), (math.cos(a + .1) * 96, math.sin(a + .1) * 96)]), vol(cr, (255, 190, 30), 6)) for a in [TAU * i / 14 for i in range(14)]]; elipse(cr, 0, 0, 104, 104); vol(cr, (255, 206, 40), 10); ojos(cr, 0, -14, 25, "feliz"); boca(cr, 0, 38, 32, "sonrisa")
    cr.rectangle(-W, y - 26, 3 * W, 34); vol(cr, osc(c, .3), 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (226, 176, 104), 9, som=0, brillo=False)
    for j in range(9): b = y + 30 + j * j * 9 * u + j * 26 * u; [linea(cr, [(i * 90 * u + (j % 2) * 45 * u, b), (i * 90 * u + (j % 2) * 45 * u + 56 * u, b)], 9 * u, (186, 130, 66)) for i in range(-2, int(W / (90 * u)) + 2)]
def campamento1863(cr, y=None):
    """Hospital de campaña de la guerra civil de EE. UU.: tiendas de lona, carro, faroles, cajas y barro, al atardecer."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(93); grad(cr, 0, y, (60, 50, 130), (200, 90, 110), (255, 186, 110)); [nube(cr, W * a, y * b, e * u, (190, 110, 140)) for a, b, e in ((.16, .16, 1.4), (.7, .1, 1.7), (.95, .34, 1.2))]
    suave(cr, [(-W, 2 * H)] + [(-.2 * W + i * W * 1.4 / 7, y - 210 * u - 80 * g.random() * u) for i in range(8)] + [(2 * W, 2 * H)]); vol(cr, (110, 90, 130), 9, d=.03)
    for i in range(13): pino(cr, (-30 + i * 96) * u, y - 60 * u + 20 * (i % 2), .7 * u, (56, 90, 110))
    for x, e in ((.1, .95), (.94, 1.0), (.52, 1.3)):
        with en(cr, W * x, y + 20 * u, e * u): poli(cr, [(-250, 0), (-210, -230), (0, -420), (210, -230), (250, 0)]); vol(cr, (250, 232, 200), 11, d=.05); poli(cr, [(-70, 0), (0, -330), (70, 0)]); vol(cr, (110, 60, 70), 9, brillo=False); [linea(cr, [(sg * 120, -310), (sg * 150, -10)], 6, (200, 170, 140)) for sg in (-1, 1)]; linea(cr, [(0, -420), (0, -500)], 12); caja(cr, 0, -500, 90, 56, 4); vol(cr, (255, 214, 60), 7)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (170, 110, 80), 9, som=0, brillo=False)
    for i in range(26): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 30 + f * (H - y), (50 + 80 * f) * u, (12 + 16 * f) * u); plano(cr, (134, 82, 70), 0, .7)
def campo85(cr, y=None, semilla=94):
    """Castilla en agosto: sol, trigo amarillo, un toro negro en el cerro y postes de teléfono. La carretera se dibuja en la escena."""
    y = y or H * .6; u = min(W, H) / 1080; g = np.random.default_rng(semilla); grad(cr, 0, y, (30, 140, 240), (110, 206, 250), (255, 240, 190)); halo(cr, W * .2, y * .22, 460 * u, (255, 246, 180), 1); elipse(cr, W * .2, y * .22, 92 * u, 92 * u); plano(cr, (255, 246, 190)); [nube(cr, W * a, y * b, e * u) for a, b, e in ((.62, .14, 1.0), (.95, .3, 1.2))]
    for c, h, s in (((190, 160, 110), 300, 1), ((224, 186, 90), 170, 2)): suave(cr, [(-W, 2 * H)] + [(-.3 * W + i * W * 1.6 / 7, y - h * u - 90 * g.random() * u) for i in range(8)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03, som=.25)
    for i in range(4): x = W * (.05 + .31 * i); linea(cr, [(x, y + 6), (x, y - 420 * u)], 20 * u); linea(cr, [(x, y + 6), (x, y - 420 * u)], 10 * u, (150, 96, 60)); linea(cr, [(x - 50 * u, y - 380 * u), (x + 50 * u, y - 380 * u)], 14 * u); [linea(cr, [(x + q * u, y - 384 * u), (x + W * .155 + q * u, y - 340 * u), (x + W * .31 + q * u, y - 384 * u)], 4 * u, INK, .8, True) for q in (-40, 40)]
    for i in range(7): x = W * g.uniform(0, 1); elipse(cr, x, y - 30 * u, 60 * u, 46 * u); vol(cr, (80, 140, 70), 8)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (244, 200, 84), 9, som=0, brillo=False)
    for i in range(80): f = g.random(); x, yy = g.uniform(-.05, 1.05) * W, y + 30 + f * (H - y); [linea(cr, [(x + q, yy), (x + q * 1.6, yy - (30 + 30 * f) * u)], 6 * u, (214, 154, 50)) for q in (-11, 0, 11)]
def plaza_pueblo(cr, y=None, semilla=95):
    """Plaza de un pueblo español en fiestas: iglesia con campana, casas encaladas, banderines y suelo empedrado."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); grad(cr, 0, y, (250, 130, 110), (255, 184, 110), (255, 232, 170)); [nube(cr, W * a, y * b, e * u, (255, 226, 200)) for a, b, e in ((.14, .12, 1.1), (.88, .2, 1.3))]
    with en(cr, W * .5, y, u):
        caja(cr, -120, -880, 240, 900, 6); vol(cr, (240, 206, 160), 11, d=.05); poli(cr, [(-150, -870), (0, -1060), (150, -870)]); vol(cr, (206, 90, 60), 10); cr.new_path(); cr.move_to(-54, -640); cr.line_to(-54, -740); cr.curve_to(-54, -810, 54, -810, 54, -740); cr.line_to(54, -640); cr.close_path(); vol(cr, (110, 60, 90), 9); suave(cr, [(-34, -650), (-26, -730), (26, -730), (34, -650)]); vol(cr, (255, 196, 50), 7); elipse(cr, 0, -540, 56, 56); vol(cr, BLANCO, 9); linea(cr, [(0, -540), (0, -580)], 8); linea(cr, [(0, -540), (26, -528)], 8)
    for x, w, h, c in ((-.02, 300, 430, (255, 250, 240)), (.24, 250, 350, (255, 226, 190)), (.76, 260, 380, (250, 240, 250)), (1.0, 300, 450, (255, 236, 200))):
        a = W * x; caja(cr, a - w * u / 2, y - h * u, w * u, h * u + 10, 4); vol(cr, c, 10, d=.04); poli(cr, [(a - w * u * .58, y - h * u + 10), (a - w * u * .42, y - h * u - 80 * u), (a + w * u * .42, y - h * u - 80 * u), (a + w * u * .58, y - h * u + 10)]); vol(cr, (216, 92, 60), 9)
        for q in (-.24, .24): caja(cr, a + (q * w - 28) * u, y - (h - 60) * u, 56 * u, 84 * u, 6); vol(cr, (60, 130, 170), 7); [(elipse(cr, a + (q * w - 24 + 16 * k) * u, y - (h - 150) * u, 14 * u, 13 * u), vol(cr, ((240, 60, 90), (90, 180, 80))[k % 2], 4)) for k in range(4)]
        caja(cr, a - 34 * u, y - 170 * u, 68 * u, 176 * u, 8); vol(cr, (150, 84, 56), 8)
    for j in range(2):
        for i in range(13): x = (i * 90 - 30) * u; yy = y - (760 - 170 * j - 80 * math.sin(math.pi * i / 12) * -1) * u; poli(cr, [(x, yy), (x + 62 * u, yy), (x + 31 * u, yy + 66 * u)]); vol(cr, (ROJO, AMARILLO, (60, 180, 200), (120, 200, 80))[(i + j) % 4], 6)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (226, 184, 146), 9, som=0, brillo=False)
    for i in range(60): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 24 + f * (H - y), (26 + 40 * f) * u, (9 + 13 * f) * u); vol(cr, (206, 160, 130), 4, som=.2)

# ---------- CUERPO EN JAQUE: Short C12 (aguantarse un pedo) ----------
def triclinio(cr, y=None, semilla=97):
    """Comedor romano: muro rojo pompeyano con frescos, columnas de mármol, guirnaldas, ventana al ocaso y suelo de mosaico."""
    y = y or H * .64; u = min(W, H) / 1080; grad(cr, 0, y, (120, 16, 40), (206, 44, 50), (236, 96, 70))
    for i in range(3):
        x = W * (.2 + .3 * i); caja(cr, x - 130 * u, y - 800 * u, 260 * u, 420 * u, 8); vol(cr, (250, 190, 60), 10); caja(cr, x - 106 * u, y - 776 * u, 212 * u, 372 * u, 6)
        if i == 1:
            cr.save(); cr.clip_preserve(); vol(cr, (255, 170, 110), 0); halo(cr, x, y - 520 * u, 170 * u, (255, 240, 170), .9); elipse(cr, x, y - 520 * u, 52 * u, 52 * u); plano(cr, (255, 246, 200)); suave(cr, [(x - 200 * u, y - 380 * u), (x - 110 * u, y - 500 * u), (x, y - 440 * u), (x + 90 * u, y - 520 * u), (x + 200 * u, y - 380 * u)]); vol(cr, (130, 70, 160), 7); cr.restore(); cr.new_path()
        else: vol(cr, (60, 150, 160), 7); elipse(cr, x, y - 560 * u, 62 * u, 50 * u); vol(cr, (214, 120, 60), 7); caja(cr, x - 26 * u, y - 650 * u, 52 * u, 60 * u, 8); vol(cr, (214, 120, 60), 7); elipse(cr, x, y - 660 * u, 40 * u, 14 * u); vol(cr, (240, 150, 80), 6); [(elipse(cr, x + q * u, y - 700 * u - abs(q) * -.5 * u, 22 * u, 22 * u), vol(cr, (150, 60, 170), 5)) for q in (-34, 0, 34)]
    cr.rectangle(-W, y - 330 * u, 3 * W, 40 * u); vol(cr, (250, 190, 60), 8, som=0); [(caja(cr, i * 72 * u, y - 324 * u, 36 * u, 28 * u, 3), plano(cr, (150, 30, 50))) for i in range(-2, int(W / (72 * u)) + 3)]
    for x in (W * .045, W * .955):
        caja(cr, x - 62 * u, y - 900 * u, 124 * u, 900 * u, 8); vol(cr, (250, 240, 226), 11); [linea(cr, [(x + q * u, y - 850 * u), (x + q * u, y - 40 * u)], 7 * u, (214, 196, 200), .9) for q in (-32, 0, 32)]; caja(cr, x - 92 * u, y - 940 * u, 184 * u, 60 * u, 12); vol(cr, (250, 240, 226), 10); caja(cr, x - 86 * u, y - 40 * u, 172 * u, 56 * u, 8); vol(cr, (250, 240, 226), 10)
    for i in range(3):
        a, b = W * (.08 + .28 * i), W * (.36 + .28 * i)
        for k in range(11): f = k / 10; elipse(cr, lerp(a, b, f), y - 920 * u + 300 * u * f * (1 - f), 26 * u, 22 * u); vol(cr, (VERDE, (60, 150, 60), (230, 60, 110))[k % 3], 5)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (240, 210, 170), 9, som=0, brillo=False); damas(cr, y, (250, 226, 186), (196, 110, 90))
def sala_gas(cr, y=None, pared=(140, 96, 226)):
    """Sala de un estudio clínico: pared lila a rayas, póster del intestino, bombonas de colores, estante con tarros y suelo de damero."""
    y = y or H * .64; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .35), pared, cla(pared, .3)); [(caja(cr, i * 120 * u, -H, 60 * u, y + H, 0), plano(cr, BLANCO, 0, .07)) for i in range(-1, int(W / (120 * u)) + 2)]
    with en(cr, W * .74, y - 620 * u, u, .02):
        caja(cr, -170, -220, 340, 430, 14); vol(cr, (255, 246, 226), 10); caja(cr, -190, -240, 380, 34, 12); vol(cr, MADERA, 8); P = [(-90, -130), (100, -130), (110, -70), (-90, -60), (-100, 0), (100, 10), (96, 74), (-70, 80), (-40, 150), (30, 160)]
        linea(cr, P, 62, INK, 1, True); linea(cr, P, 44, (255, 128, 150), 1, True); linea(cr, [(a - 6, b - 8) for a, b in P], 9, (255, 214, 214), .8, True)
    caja(cr, W * .04, y - 560 * u, 420 * u, 28 * u, 8); vol(cr, MADERA, 8)
    for i, c in enumerate(((120, 220, 90), (255, 200, 40), (90, 200, 255), (255, 110, 150))): x = W * .04 + (56 + 102 * i) * u; caja(cr, x - 38 * u, y - 680 * u, 76 * u, 120 * u, 14); vol(cr, cla(c, .5), 7); caja(cr, x - 38 * u, y - 630 * u, 76 * u, 70 * u, 12); plano(cr, c, 0, .85); caja(cr, x - 42 * u, y - 700 * u, 84 * u, 28 * u, 8); vol(cr, (90, 70, 130), 6)
    for i, c in enumerate(((240, 70, 80), (60, 190, 180), (255, 180, 40))): x = W * (.06 + .1 * i); caja(cr, x - 44 * u, y - 280 * u, 88 * u, 300 * u, 40); vol(cr, c, 9); caja(cr, x - 14 * u, y - 326 * u, 28 * u, 50 * u, 6); vol(cr, METAL, 6); caja(cr, x - 44 * u, y - 150 * u, 88 * u, 40 * u, 2); plano(cr, BLANCO, 5)
    cr.rectangle(-W, y - 26 * u, 3 * W, 28 * u); vol(cr, BLANCO, 8, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, BLANCO, 9, som=0, brillo=False); damas(cr, y, (250, 244, 255), (255, 176, 120))

# ---------- SIMULACRO: Short Y17 (el radar) ----------
def calle_sim(cr, y=None, momento="dia", semilla=101):
    """SIMULACRO: tu calle: casas adosadas de colores a los dos lados, en fuga, árboles, farolas y la calzada que viene hacia ti. momento: dia, noche."""
    y = y or 1010; n = momento == "noche"; grad(cr, 0, y, *(((26, 14, 96), (92, 40, 170), (240, 100, 160)) if n else ((40, 130, 250), (120, 210, 255), (255, 236, 200))))
    g = np.random.default_rng(semilla)
    if n: [(elipse(cr, g.random() * W, g.random() * y * .8, 3, 3), plano(cr, BLANCO)) for _ in range(90)]
    else: [nube(cr, W * a, y * b, e) for a, b, e in ((.25, .3, 1.0), (.72, .22, 1.2), (.5, .5, .7))]
    suave(cr, [(-W, y + 60), (-100, y - 60), (250, y - 120), (560, y - 70), (860, y - 130), (1200, y - 50), (2 * W, y + 60)]); vol(cr, (90, 80, 190) if n else (90, 200, 130), 9)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (110, 90, 170) if n else (150, 214, 110), 9, som=0, brillo=False)
    C = ((255, 120, 90), (255, 200, 70), (90, 200, 220), (240, 130, 200), (140, 120, 240))
    for sg in (-1, 1):
        for i in range(4):                                         # de lejos a cerca
            f = (.24, .42, .7, 1.12)[i]; x = W / 2 + sg * (110 + 560 * f); b = y + 300 * f; w, h = 300 * f, 620 * f; c = C[(i + (2 if sg > 0 else 0)) % 5]; c = osc(c, .3) if n else c
            caja(cr, x - w / 2, b - h, w, h, 8); vol(cr, c, 10); poli(cr, [(x - w * .6, b - h + 6), (x, b - h - w * .5), (x + w * .6, b - h + 6)]); vol(cr, osc((220, 60, 80), .25 if n else 0), 10)
            [(caja(cr, x + q * w - w * .13, b - h * r, w * .26, h * .2, 6), vol(cr, (255, 226, 120) if n else (190, 236, 255), 7)) for q in (-.24, .24) for r in (.86, .56)]
            caja(cr, x - w * .14, b - h * .28, w * .28, h * .28, 6); vol(cr, (110, 60, 50), 7)
    poli(cr, [(W / 2 - 60, y), (W / 2 + 60, y), (W * 1.35, 2 * H), (-W * .35, 2 * H)]); vol(cr, (84, 76, 130) if n else (120, 116, 160), 12, som=0, brillo=False)
    for sg in (-1, 1): linea(cr, [(W / 2 + sg * 60, y), (W / 2 + sg * W * .85, 2 * H)], 26, BLANCO)
    for i in range(6): a, b = (i / 6) ** 1.8, ((i + .5) / 6) ** 1.8; p = lambda u, s: (W / 2 + s * (5 + 34 * u), y + u * H * .8); poli(cr, [p(a, -1), p(a, 1), p(b, 1), p(b, -1)]); plano(cr, (255, 226, 100))
def azotea(cr, y=1290):
    """SIMULACRO: tu azotea de noche: la ciudad violeta detrás, murete, antena, macetas y baldosas."""
    noche_ciudad(cr, 1180); caja(cr, -200, y - 170, 1500, 190, 10); vol(cr, (240, 120, 120), 11); caja(cr, -200, y - 200, 1500, 44, 10); vol(cr, (255, 200, 170), 9)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (190, 110, 170), 10, som=0, brillo=False); [linea(cr, [(540 + i * 150, y + 4), (540 + i * 380, H * 1.15)], 6, (120, 60, 130)) for i in range(-8, 9)]; [linea(cr, [(-300, y + q), (1400, y + q)], 6, (120, 60, 130)) for q in (70, 170, 310, 500)]
    for x, c in ((90, (255, 90, 120)), (985, AMARILLO)):
        [(elipse(cr, x + 40 * math.cos(a), y - 270 + 40 * math.sin(a), 30, 30), vol(cr, (50, 180, 90), 6)) for a in (.3, 1.7, 3.0, 4.3, 5.4)]; [(elipse(cr, x + q, y - 290 + abs(q), 15, 15), vol(cr, c, 5)) for q in (-34, 4, 36)]; poli(cr, [(x - 52, y - 240), (x + 52, y - 240), (x + 38, y - 150), (x - 38, y - 150)]); vol(cr, (220, 100, 50), 8)
def dos_ciudades(cr, y=1230):
    """SIMULACRO: Madrid (puerta de tres arcos) a la izquierda y Barcelona (torres de panal y grúa) a la derecha, con campos en medio."""
    grad(cr, 0, y, (30, 110, 240), (110, 200, 255), (255, 226, 170)); [nube(cr, a, b, e) for a, b, e in ((220, 520, 1.0), (840, 600, .8), (560, 440, .6))]
    for q, c, a in ((-190, (120, 150, 230), 90), (-90, (90, 190, 130), 60)): suave(cr, [(-W, 2 * H)] + [(-200 + 190 * i, y + q - a * (i % 2)) for i in range(9)] + [(2 * W, 2 * H)]); vol(cr, c, 9, d=.03)
    cr.rectangle(-W, y - 30, 3 * W, 2 * H); vol(cr, (250, 200, 90), 9, som=0, brillo=False); [linea(cr, [(540 + i * 90, y - 24), (540 + i * 330, H * 1.1)], 9, (220, 150, 50)) for i in range(-9, 10)]
    X = 190; caja(cr, X - 190, y - 250, 380, 260, 8); vol(cr, (236, 214, 200), 11); caja(cr, X - 80, y - 340, 160, 110, 8); vol(cr, (236, 214, 200), 9); caja(cr, X - 206, y - 270, 412, 34, 6); vol(cr, BLANCO, 8)
    for q, w, h in ((-126, 64, 150), (0, 84, 190), (126, 64, 150)): cr.new_path(); cr.move_to(X + q - w / 2, y + 8); cr.line_to(X + q - w / 2, y - h + w / 2); cr.arc(X + q, y - h + w / 2, w / 2, TAU / 2, TAU); cr.line_to(X + q + w / 2, y + 8); cr.close_path(); vol(cr, (110, 80, 150), 8, som=0)
    X = 880
    for q, h in ((-120, 380), (120, 400), (-44, 520), (44, 500)):
        cr.move_to(X + q - 44, y + 8); cr.curve_to(X + q - 46, y - h * .6, X + q - 22, y - h * .9, X + q, y - h); cr.curve_to(X + q + 22, y - h * .9, X + q + 46, y - h * .6, X + q + 44, y + 8); cr.close_path(); vol(cr, (236, 170, 110), 9)
        [(caja(cr, X + q - 14, y - h * r, 28, 34, 10), plano(cr, (130, 70, 70), 4)) for r in (.72, .56, .4, .24)]; elipse(cr, X + q, y - h - 12, 16, 16); vol(cr, (255, 90, 90), 5)

# ---------- BILLETE SOLO IDA: Short B13 (casa vikinga) ----------
def casa_vikinga(cr, y=None, noche=True):
    """Dentro de una casa larga: tejado a dos aguas con vigas y agujero para el humo, postes tallados, escudos, bancos con pieles y suelo de tierra. El fuego se dibuja en la escena."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(131); c = (150, 86, 60); grad(cr, 0, y, (70, 34, 60), (150, 74, 60), (230, 130, 70))
    for i in range(int(W / (86 * u)) + 3): x = (i - 1) * 86 * u; caja(cr, x, y - 640 * u, 82 * u, 660 * u, 6); vol(cr, mez(c, ((190, 110, 70), (120, 66, 56), (170, 100, 60))[int(g.random() * 3)], .6), 6, d=.06, som=.3); linea(cr, [(x + 30 * u, y - 600 * u), (x + (36 + 10 * g.random()) * u, y - 330 * u), (x + 30 * u, y - 40 * u)], 5 * u, osc(c, .4), .6, True)
    for sg in (-1, 1):                                                    # tejado de paja por dentro
        poli(cr, [(W / 2, y - 1330 * u), (W / 2 + sg * W * .75, y - 540 * u), (W / 2 + sg * W * .75, -400), (W / 2, -400)]); vol(cr, (204, 146, 66), 11, d=.03)
        for k in range(1, 7): f = k / 7; linea(cr, [(W / 2 + sg * W * .75 * f, y - (1330 - 790 * f) * u), (W / 2 + sg * W * .75 * f, -400)], 7 * u, (160, 100, 44), .7)
        linea(cr, [(W / 2, y - 1322 * u), (W / 2 + sg * W * .75, y - 532 * u)], 48 * u); linea(cr, [(W / 2, y - 1322 * u), (W / 2 + sg * W * .75, y - 532 * u)], 28 * u, (120, 66, 44))
    cr.save(); cr.translate(W / 2, y - 1090 * u); caja(cr, -120 * u, -150 * u, 240 * u, 190 * u, 16); vol(cr, (110, 60, 44), 12); caja(cr, -96 * u, -128 * u, 192 * u, 146 * u, 8); plano(cr, (34, 30, 120) if noche else (130, 206, 250), 8); [(elipse(cr, a * u, b * u, 5 * u, 5 * u), plano(cr, BLANCO)) for a, b in ((-60, -90), (-10, -40), (50, -100), (66, -30))] if noche else None; cr.restore()
    cr.rectangle(-W, y - 700 * u, 3 * W, 46 * u); vol(cr, (120, 66, 44), 10, som=.2)
    for i, x in enumerate((.12, .88)):
        with en(cr, W * x, y - 440 * u, u): cc = ((230, 60, 60), (50, 150, 200))[i]; elipse(cr, 0, 0, 104, 104); vol(cr, cc, 11); cr.save(); elipse(cr, 0, 0, 98, 98); cr.clip(); [(cr.move_to(0, 0), cr.arc(0, 0, 100, a, a + TAU / 8), cr.close_path(), plano(cr, (255, 226, 150), 5)) for a in [TAU * k / 4 for k in range(4)]]; cr.restore(); elipse(cr, 0, 0, 30, 30); vol(cr, METAL, 8)
    for x in (.27, .73):                                                  # postes tallados
        caja(cr, W * x - 34 * u, y - 720 * u, 68 * u, 740 * u, 10); vol(cr, (176, 100, 56), 10); [linea(cr, [(W * x - 20 * u, y - (640 - 100 * k) * u), (W * x + 20 * u, y - (600 - 100 * k) * u), (W * x - 20 * u, y - (560 - 100 * k) * u)], 8 * u, (110, 56, 40), .9, True) for k in range(6)]
    for sg in (0, 1):                                                     # bancos con pieles
        x = -60 * u if not sg else W - 280 * u; caja(cr, x, y - 130 * u, 340 * u, 150 * u, 8); vol(cr, (140, 78, 50), 10); suave(cr, [(x - 10 * u, y - 170 * u), (x + 120 * u, y - 190 * u), (x + 350 * u, y - 168 * u), (x + 340 * u, y - 70 * u), (x + 270 * u, y - 96 * u), (x + 200 * u, y - 60 * u), (x + 120 * u, y - 98 * u), (x + 40 * u, y - 62 * u)]); vol(cr, ((236, 220, 200), (150, 110, 96))[sg], 9)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (166, 104, 76), 9, som=0, brillo=False)
    for i in range(34): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 26 + f * (H - y), (30 + 60 * f) * u, (8 + 12 * f) * u); plano(cr, (136, 80, 66), 0, .6)
def casa_larga(cr, x, y, e=1.0, nieve_=True, cara=None, t=0.0):
    """Casa larga vikinga por fuera: tejado de paja curvo como un barco, puerta en el centro. cara = la casa es un personaje."""
    with en(cr, x, y, e):
        sombra(cr, 0, 8, 520); caja(cr, -430, -190, 860, 200, 10); vol(cr, (170, 98, 60), 11); [linea(cr, [(q, -180), (q, 0)], 7, (110, 60, 46)) for q in range(-380, 400, 70)]
        cr.move_to(-500, -160); cr.curve_to(-440, -330, -360, -400, -300, -410); cr.curve_to(-100, -470, 100, -470, 300, -410); cr.curve_to(360, -400, 440, -330, 500, -160); cr.curve_to(200, -200, -200, -200, -500, -160); cr.close_path(); vol(cr, (226, 170, 80), 13, d=.05)
        for q in range(-400, 440, 80): linea(cr, [(q * .74, -418 + abs(q) * .06), (q * 1.06, -196)], 7, (184, 124, 50), .8)
        if nieve_: suave(cr, [(-400, -330), (-300, -430), (-90, -476), (90, -476), (300, -430), (400, -330), (300, -350), (210, -310), (110, -366), (0, -320), (-110, -370), (-220, -312), (-310, -352)]); vol(cr, (246, 250, 255), 10)
        caja(cr, -66, -176, 132, 186, 14); vol(cr, (90, 44, 50) if not cara else BOCA, 11)
        for sg in (-1, 1): linea(cr, [(sg * 300, -404), (sg * 360, -500), (sg * 330, -548)], 26, curva=True); linea(cr, [(sg * 300, -404), (sg * 360, -500), (sg * 330, -548)], 13, (190, 112, 60), curva=True)
        if cara: ojos(cr, 0, -270, 62, cara, (0, .5), t, (226, 170, 80), 1.5); [(poli(cr, [(q, -172), (q + 34, -172), (q + 17, -134)]), vol(cr, BLANCO, 6)) for q in (-56, -17, 22)]
def fiordo(cr, y=None, momento="noche", semilla=132, montes=True):
    """Orilla de un fiordo: montañas con nieve, agua, abetos y suelo nevado. momento: noche (aurora) o dia. montes=False: costa llana (Dinamarca)."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); n = momento == "noche"; q = lambda c: mez(c, (50, 40, 150), .45) if n else c
    grad(cr, 0, y, *(((16, 14, 84), (50, 50, 170), (120, 120, 230)) if n else ((40, 140, 240), (130, 210, 255), (240, 250, 255))))
    if n:
        for k in range(3): suave(cr, [(-W * .1, y * (.22 + .1 * k)), (W * .3, y * (.06 + .1 * k)), (W * .7, y * (.26 + .08 * k)), (W * 1.1, y * (.1 + .1 * k)), (W * 1.1, y * (.18 + .1 * k)), (W * .7, y * (.36 + .08 * k)), (W * .3, y * (.14 + .1 * k)), (-W * .1, y * (.32 + .1 * k))]); plano(cr, ((80, 255, 190), (60, 220, 255), (190, 120, 255))[k], 0, .26)
        for i in range(90): r = 1.5 + 3 * g.random() ** 3; elipse(cr, g.random() * W, g.random() * y * .7, r, r); plano(cr, BLANCO, 0, .8)
    else: halo(cr, W * .8, y * .2, 380 * u, (255, 246, 190), 1); elipse(cr, W * .8, y * .2, 78 * u, 78 * u); plano(cr, (255, 246, 200)); [nube(cr, W * a, y * b, e * u) for a, b, e in ((.2, .16, 1.2), (.6, .3, .9))]
    for x, h, c in ((.02, 560, (96, 120, 200)), (.42, 430, (120, 140, 214)), (.95, 640, (86, 106, 190))) if montes else ():
        a, b = W * x, y - 90 * u - h * u; poli(cr, [(a - 370 * u, y), (a, b), (a + 370 * u, y)]); vol(cr, q(c), 10, d=.05); poli(cr, [(a - 128 * u, b + 226 * u), (a, b), (a + 128 * u, b + 226 * u), (a + 56 * u, b + 170 * u), (a, b + 240 * u), (a - 56 * u, b + 176 * u)]); vol(cr, q((250, 252, 255)), 8)
    cr.rectangle(-W, y - 120 * u, 3 * W, 200 * u); vol(cr, q((40, 130, 210)), 9, som=0); [linea(cr, [(g.random() * W, y - (100 - 9 * i) * u), (g.random() * W, y - (100 - 9 * i) * u)], 5 * u, BLANCO, .25) for i in range(8)]
    for i in range(9): pino(cr, (20 + i * 138) * u + 20 * (i % 2), y + 6, (.62 + .2 * (i % 3) / 2) * u, q((40, 130, 110)))
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, q((240, 246, 255)) if n else (240, 246, 255), 9, som=0, brillo=False)
    for i in range(18): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 30 + f * (H - y), (60 + 120 * f) * u, (12 + 20 * f) * u); plano(cr, q((200, 216, 250)), 0, .6)
def humito(cr, x, y, e=1.0, expr="picaro", t=0.0, mira=(0, 0), c=(150, 134, 176)):
    """Nube de humo con cara: el malo de la casa."""
    with en(cr, x, y, e):
        P = ((-150, 20, 78), (-84, -50, 92), (10, -84, 108), (104, -44, 92), (160, 24, 74), (80, 56, 84), (-10, 62, 92), (-90, 54, 80)); b = lambda i: 7 * math.sin(t * 3 + i * 1.9)
        [(elipse(cr, a, q + b(i), r + 10, r * .94 + 10), plano(cr, INK)) for i, (a, q, r) in enumerate(P)]; [(elipse(cr, a, q + b(i), r, r * .94), plano(cr, osc(c, .25))) for i, (a, q, r) in enumerate(P)]; [(elipse(cr, a - 8, q - 12 + b(i), r * .88, r * .8), plano(cr, c)) for i, (a, q, r) in enumerate(P)]; [(elipse(cr, a - 24, q - 36 + b(i), r * .34, r * .24), plano(cr, cla(c, .5))) for i, (a, q, r) in enumerate(P[1:4])]
        if expr: ojos(cr, 0, -26, 36, expr, mira, t, c); boca(cr, 0, 48, 38, expr, t)
def hogar(cr, x, y, e=1.0, t=0.0, cara=None, llama=1.0, mira=(0, 0)):
    """Fuego en el suelo rodeado de piedras, con troncos."""
    with en(cr, x, y, e):
        halo(cr, 0, -90, 420, (255, 170, 60), .5 * llama); elipse(cr, 0, 6, 220, 46); vol(cr, (70, 40, 60), 9); [(tubo(cr, [(-130 * sg, 6), (110 * sg, -34)], 40, (130, 74, 44)), elipse(cr, 110 * sg, -34, 17, 20), vol(cr, (236, 180, 110), 6)) for sg in (-1, 1)]
        if llama > .03: fuego(cr, 0, -6, 270 * (.5 + .5 * llama), 330 * llama, t, 0, cara, mira)
        [(elipse(cr, 216 * math.cos(a), 20 + 44 * math.sin(a), 44, 30), vol(cr, (166, 156, 180), 8)) for a in [TAU * i / 14 for i in range(0, 8)]]

# ---------- LA ANTÁRTIDA (BILLETE L5) ----------
CIELOS_HIELO = dict(dia=((40, 130, 240), (130, 210, 255), (255, 232, 214)), ocaso=((84, 60, 180), (255, 120, 140), (255, 210, 130)), noche=((10, 12, 70), (40, 50, 160), (120, 110, 220)), gris=((90, 110, 190), (150, 170, 226), (220, 220, 246)))
def _tinte(c, m): return mez(c, *{"dia": ((255, 255, 255), 0), "ocaso": ((255, 120, 150), .2), "noche": ((50, 50, 170), .42), "gris": ((130, 130, 210), .2)}[m])
def _cielo_hielo(cr, y, m, g):
    grad(cr, 0, y, *CIELOS_HIELO[m])
    if m == "noche":
        for k in range(3): suave(cr, [(-W * .1, y * (.2 + .13 * k)), (W * .3, y * (.05 + .12 * k)), (W * .7, y * (.3 + .1 * k)), (W * 1.1, y * (.1 + .12 * k)), (W * 1.1, y * (.2 + .12 * k)), (W * .7, y * (.42 + .1 * k)), (W * .3, y * (.15 + .12 * k)), (-W * .1, y * (.32 + .12 * k))]); plano(cr, ((80, 255, 190), (60, 220, 255), (190, 120, 255))[k], 0, .26)
        for _ in range(130): r = 1.5 + 3 * g.random() ** 3; elipse(cr, g.random() * W, g.random() * y * .85, r, r); plano(cr, (255, 250, 230), 0, .85)
    elif m != "gris": halo(cr, W * .2, y * .62, 420, (255, 246, 200), 1); elipse(cr, W * .2, y * .62, 66, 66); plano(cr, (255, 250, 222))
    if m != "noche":
        for q, r, e in ((.1, .22, 1.2), (.46, .12, .9), (.83, .3, 1.5)): nube(cr, W * q, y * r, e, _tinte((252, 252, 255), m))
def banquisa(cr, y=None, momento="dia", semilla=121):
    """Mar helado hasta el horizonte: crestas de presión, bloques levantados y placas."""
    y = y or H * .6; g = np.random.default_rng(semilla); _cielo_hielo(cr, y, momento, g)
    for k, c in enumerate(((150, 176, 240), (190, 214, 252))):
        P = [(-W, 2 * H)]; x = -.2 * W
        while x < W * 1.25: P += [(x, y - 10 + 30 * k - 26 * g.random()), (x + 40, y - 40 + 34 * k - 70 * g.random()), (x + 90, y - 6 + 30 * k)]; x += 120 + 90 * g.random()
        poli(cr, P + [(2 * W, 2 * H)]); vol(cr, _tinte(c, momento), 8, d=.02, som=.2)
    poli(cr, [(-W, y + 44), (2 * W, y + 36), (2 * W, 2 * H), (-W, 2 * H)]); vol(cr, _tinte((206, 226, 250), momento), 8, som=0, brillo=False)
    for i in range(15): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 70 + f * (H - y), 70 + 150 * f, 10 + 18 * f); plano(cr, _tinte((240, 248, 255), momento), 0, .7)
    for i in range(6): f = g.random(); a, b = g.uniform(-.1, .9) * W, y + 80 + f * (H - y); linea(cr, [(a, b), (a + 120, b + 20), (a + 230, b - 8), (a + 380, b + 16)], 6, _tinte((110, 170, 226), momento), .7)
    for i in range(7): f = g.random(); a, b = (g.uniform(-.05, .2) if i % 2 else g.uniform(.82, 1.05)) * W, y + 60 + f * 160; h = 60 + 90 * f; poli(cr, [(a - h * .7, b), (a - h * .2, b - h), (a + h * .5, b - h * .8), (a + h * .8, b)]); vol(cr, _tinte((186, 224, 255), momento), 8, d=.16)
def barrera(cr, y=None, momento="dia", semilla=122):
    """Lado del mar de Ross: el volcán Erebus humeando, montañas y la llanura de nieve."""
    y = y or H * .6; g = np.random.default_rng(semilla); _cielo_hielo(cr, y, momento, g)
    for x, h, w in ((.95, 300, 520), (.12, 210, 420)): poli(cr, [(W * x - w, y + 30), (W * x - w * .2, y - h), (W * x + w * .1, y - h * .8), (W * x + w, y + 30)]); vol(cr, _tinte((150, 160, 226), momento), 9, d=.05)
    X = W * .62; poli(cr, [(X - 620, y + 30), (X - 90, y - 350), (X + 80, y - 356), (X + 660, y + 30)]); vol(cr, _tinte((206, 220, 252), momento), 10, d=.05); poli(cr, [(X - 90, y - 350), (X + 80, y - 356), (X + 130, y - 320), (X + 40, y - 290), (X - 30, y - 316), (X - 140, y - 306)]); vol(cr, _tinte((120, 100, 160), momento), 7)
    for i in range(6): elipse(cr, X + 10 + i * 46, y - 390 - i * 30, 36 + 12 * i, 28 + 8 * i); plano(cr, _tinte((250, 236, 240), momento), 0, .85 - .1 * i)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, _tinte((210, 226, 250), momento), 9, som=0, brillo=False)
    for i in range(20): f = g.random(); a, b = g.uniform(-.1, 1) * W, y + 24 + f * (H - y); suave(cr, [(a, b), (a + 90 + 120 * f, b - 10 - 12 * f), (a + 230 + 200 * f, b), (a + 110 + 100 * f, b + 8 + 8 * f)]); plano(cr, _tinte((240, 247, 255), momento), 0, .7)
def isla_elefante(cr, y=None, momento="gris", semilla=123):
    """Isla Elefante: acantilados negros con glaciares, mar picado y playa de guijarros."""
    y = y or H * .68; g = np.random.default_rng(semilla); _cielo_hielo(cr, y - 160, momento, g)
    for x, h, w, c in ((.05, 560, 420, (110, 104, 160)), (.36, 440, 380, (130, 124, 180)), (.7, 620, 460, (96, 92, 150)), (1.02, 420, 380, (124, 116, 172))):
        a, b = W * x, y - h; poli(cr, [(a - w, y), (a - w * .5, b + h * .4), (a - w * .1, b), (a + w * .16, b + h * .14), (a + w * .5, b + h * .5), (a + w, y)]); vol(cr, _tinte(c, momento), 10, d=.05)
        poli(cr, [(a - w * .26, b + h * .18), (a - w * .1, b), (a + w * .16, b + h * .14), (a + w * .3, b + h * .32), (a + w * .06, b + h * .26), (a - w * .06, b + h * .44)]); vol(cr, _tinte((246, 250, 255), momento), 8)
    for a in (.21, .54, .88): suave(cr, [(W * a - 90, y - 230), (W * a + 80, y - 250), (W * a + 150, y + 6), (W * a - 150, y + 6)]); vol(cr, _tinte((176, 226, 255), momento), 9); [linea(cr, [(W * a - 70 + j * 50, y - 190), (W * a - 90 + j * 66, y - 30)], 6, (110, 180, 236), .7) for j in range(4)]
    cr.rectangle(-W, y - 34, 3 * W, 2 * H); vol(cr, _tinte((150, 140, 176), momento), 9, som=0, brillo=False)
    for i in range(130): f = g.random(); r = 7 + 26 * f; elipse(cr, g.uniform(-.1, 1.1) * W, y - 14 + f * (H * 1.08 - y), r * 1.3, r * .7); c = ((190, 180, 206), (120, 112, 156), (220, 206, 214))[i % 3]; plano(cr, _tinte(c, momento), 4 if f > .3 else 2)
def montes_georgia(cr, y=None, momento="dia", semilla=124):
    """Interior de Georgia del Sur: agujas de roca y glaciares; el suelo es una ladera de nieve."""
    y = y or H * .66; g = np.random.default_rng(semilla); _cielo_hielo(cr, y, momento, g)
    for k in range(2):
        for i in range(6):
            a = W * (-.05 + .21 * i + .1 * k); h = (520 - 190 * k) * g.uniform(.7, 1.1); w = 230 - 30 * k; b = y - h; poli(cr, [(a - w, y + 40), (a - w * .4, b + h * .45), (a, b), (a + w * .35, b + h * .4), (a + w, y + 40)]); vol(cr, _tinte(((120, 126, 200), (150, 150, 216))[k], momento), 9, d=.05)
            poli(cr, [(a - w * .32, b + h * .36), (a, b), (a + w * .27, b + h * .31), (a + w * .1, b + h * .26), (a, b + h * .42), (a - w * .14, b + h * .27)]); vol(cr, _tinte((250, 252, 255), momento), 7)
    suave(cr, [(-W, 2 * H), (-.2 * W, y - 10), (W * .3, y + 26), (W * .7, y - 8), (1.2 * W, y + 20), (2 * W, 2 * H)]); vol(cr, _tinte((210, 226, 250), momento), 9, som=0, brillo=False)
    for i in range(14): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 50 + f * (H - y), 80 + 140 * f, 10 + 18 * f); plano(cr, _tinte((240, 247, 255), momento), 0, .6)
def factoria(cr, y=None, semilla=125):
    """Stromness: naves de chapa roja, chimenea, muelle y barcos balleneros al pie de los montes."""
    y = y or H * .7; montes_georgia(cr, y - 130, "dia", 126); cr.rectangle(-W, y - 150, 3 * W, 170); vol(cr, (40, 130, 200), 8, som=0, brillo=False)
    for x, w, h, c in ((60, 330, 230, (220, 80, 60)), (430, 260, 180, (250, 190, 80)), (720, 380, 270, (200, 66, 60)), (1300, 300, 200, (240, 236, 224)), (1630, 340, 250, (214, 90, 70))):
        caja(cr, x, y - h, w, h + 10, 4); vol(cr, c, 9, d=.04); poli(cr, [(x - 18, y - h + 6), (x + w / 2, y - h - 90), (x + w + 18, y - h + 6)]); vol(cr, (250, 252, 255), 8); [(caja(cr, x + 34 + j * 88, y - h * .66, 48, 56, 5), vol(cr, (255, 226, 130), 6)) for j in range(int((w - 40) / 88))]; [linea(cr, [(x + j * 40, y - h + 14), (x + j * 40, y - h * .72)], 4, osc(c, .4), .6) for j in range(1, int(w / 40))]
    caja(cr, 1130, y - 480, 76, 490, 8); vol(cr, (190, 80, 70), 9); caja(cr, 1118, y - 500, 100, 36, 8); vol(cr, (90, 60, 90), 8)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (226, 214, 220), 9, som=0, brillo=False); g = np.random.default_rng(semilla)
    for i in range(16): f = g.random(); elipse(cr, g.uniform(-.05, 1.05) * W, y + 30 + f * (H - y), 70 + 120 * f, 9 + 16 * f); plano(cr, BLANCO, 0, .7)
def camarote(cr, y=None, pared=(176, 104, 60)):
    """Camarote de madera de un barco: cuadernas, literas, lámpara y ojo de buey."""
    y = y or H * .8; grad(cr, 0, y, osc(pared, .45), pared); [linea(cr, [(-W, j * 78), (2 * W, j * 78)], 5, osc(pared, .5), .7) for j in range(14)]
    for x in (-.02, .33, .67, 1.02): cr.move_to(W * x - 46, -200); cr.curve_to(W * x - 20, y * .4, W * x - 20, y * .7, W * x - 46, y); cr.line_to(W * x + 46, y); cr.curve_to(W * x + 20, y * .7, W * x + 20, y * .4, W * x + 46, -200); cr.close_path(); vol(cr, osc(pared, .22), 10)
    for x in (.5,): elipse(cr, W * x, y * .36, 130, 130); vol(cr, (230, 180, 70), 12); elipse(cr, W * x, y * .36, 96, 96); vol(cr, (190, 230, 255), 9); poli(cr, [(W * x - 86, y * .36 + 40), (W * x - 30, y * .36 - 20), (W * x + 24, y * .36 + 26), (W * x + 84, y * .36 - 6), (W * x + 60, y * .36 + 74), (W * x - 60, y * .36 + 74)]); vol(cr, (244, 250, 255), 6); [(elipse(cr, W * x + 113 * math.cos(a), y * .36 + 113 * math.sin(a), 8, 8), plano(cr, INK)) for a in [TAU * j / 8 for j in range(8)]]
    for yy in (y * .52, y * .9): caja(cr, W * .72, yy, W * .4, 40, 8); vol(cr, osc(pared, .1), 9); caja(cr, W * .73, yy - 46, W * .4, 54, 22); vol(cr, (70, 110, 180) if yy < y * .6 else (200, 80, 80), 8); caja(cr, W * .74, yy - 80, 150, 50, 22); vol(cr, BLANCO, 7)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, osc(pared, .12), 9, som=0, brillo=False); [linea(cr, [(-300 + j * 210, y), (-600 + j * 270, H * 1.2)], 6, osc(pared, .5), .8) for j in range(14)]
def cabana_polar(cr, y=None, pared=(150, 96, 74)):
    """Cabaña de la expedición de Scott: tablones, estantes con latas, estufa de grasa y ropa tendida."""
    y = y or H * .78; grad(cr, 0, y, osc(pared, .4), pared, cla(pared, .12)); [linea(cr, [(j * 120, -100), (j * 120, y)], 5, osc(pared, .5), .7) for j in range(-1, 18)]
    caja(cr, 180, 170, 330, 250, 8); vol(cr, (240, 220, 190), 11); caja(cr, 204, 194, 282, 202, 4); vol(cr, (110, 170, 240), 8); poli(cr, [(204, 396), (204, 320), (300, 280), (400, 330), (486, 300), (486, 396)]); vol(cr, BLANCO, 6); linea(cr, [(345, 194), (345, 396)], 14)
    for yy in (260, 430):
        caja(cr, 1240, yy, 560, 26, 5); vol(cr, (196, 130, 80), 8)
        for j in range(7): c = ((230, 70, 70), (250, 200, 70), (70, 170, 190), (240, 236, 224))[(j + yy) % 4]; caja(cr, 1262 + j * 76, yy - 84 + 14 * (j % 2), 54, 84 - 14 * (j % 2), 8); vol(cr, c, 7); caja(cr, 1262 + j * 76, yy - 54, 54, 22, 2); plano(cr, BLANCO, 0, .85)
    linea(cr, [(560, 150), (860, 200), (1180, 150)], 7, (240, 220, 170), curva=True); [(poli(cr, [(q, 180), (q + 74, 184), (q + 66, 300), (q + 42, 300), (q + 38, 230), (q + 32, 300), (q + 4, 300)]), vol(cr, c, 7)) for q, c in ((640, (90, 120, 170)), (800, (200, 90, 70)), (980, (90, 150, 110)))]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, osc(pared, .15), 9, som=0, brillo=False); [linea(cr, [(-300 + j * 210, y), (-600 + j * 270, H * 1.2)], 6, osc(pared, .5), .8) for j in range(14)]
def bajo_botes(cr, y=None):
    """La «casa» de Isla Elefante por dentro: dos botes boca abajo de techo, muro de piedras y lona."""
    y = y or H * .78; cr.rectangle(-W, -H, 3 * W, 3 * H); plano(cr, (66, 50, 96)); g = np.random.default_rng(5)
    for j in range(5):
        for i in range(16): q = g.uniform(56, 80); elipse(cr, -30 + i * 130 + 60 * (j % 2), y - 20 - j * 92, q, 50); vol(cr, mez((140, 128, 170), (110, 100, 146), float(g.random())), 8)
    for x0, c in ((-160, (150, 90, 60)), (940, (170, 104, 66))):
        cr.move_to(x0, y * .52); cr.curve_to(x0 + 60, -60, x0 + 1040, -60, x0 + 1100, y * .52); cr.curve_to(x0 + 900, y * .4, x0 + 200, y * .4, x0, y * .52); cr.close_path(); vol(cr, c, 13, d=.05)
        for j in range(7): a = x0 + 130 + j * 140; linea(cr, [(a, y * .455 - 16 * math.sin(j / 6 * TAU / 2)), (lerp(a, x0 + 550, .25), 60)], 20, osc(c, .35), .9)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (124, 112, 150), 9, som=0, brillo=False); [(elipse(cr, g.uniform(0, W), y + 20 + g.random() * (H - y), 34, 16), plano(cr, (156, 144, 184), 4)) for _ in range(40)]

# ---------- SIMULACRO: Short Y18 (la tecla más grave) ----------
def sala_piano(cr, y=1250, pared=(24, 120, 190)):
    """SIMULACRO: tu salón con piano: pared azul con cenefa, estantería de vinilos, lámpara colgante, póster de una clave de sol y suelo de espiga. El centro queda libre para el piano."""
    grad(cr, 0, y, osc(pared, .35), pared, cla(pared, .35)); [(poli(cr, [(i * 120, 0), (i * 120 + 60, 0), (i * 120 + 60, y), (i * 120, y)]), plano(cr, BLANCO, 0, .06)) for i in range(-2, 12)]
    for k, yy in enumerate((560, 760)):
        caja(cr, -60, yy, 400, 24, 6); vol(cr, (255, 190, 90), 8); g = np.random.default_rng(180 + k)
        for i in range(11): h = 110 + 34 * g.random(); caja(cr, -40 + i * 33, yy - h, 29, h, 4); vol(cr, ((255, 90, 120), (255, 210, 60), (110, 230, 190), (180, 120, 255), (255, 140, 60))[int(g.integers(5))], 6)
    with en(cr, 860, 690, 1, .04):
        caja(cr, -130, -180, 260, 360, 10); vol(cr, (255, 246, 226), 11); caja(cr, -104, -154, 208, 308, 6); vol(cr, (255, 110, 110), 7); [linea(cr, [(-92, q), (92, q)], 5, (255, 226, 200)) for q in range(-60, 80, 32)]
        linea(cr, [(10, 110), (-30, 96), (-10, 70), (14, 90), (-4, -110), (36, -120), (40, -70), (-50, 0), (-40, 50), (20, 50), (40, 10), (0, -8), (-16, 20)], 17, INK, curva=True)
    linea(cr, [(540, -300), (540, 430)], 12); poli(cr, [(470, 430), (610, 430), (680, 540), (400, 540)]); vol(cr, (255, 200, 40), 11); halo(cr, 540, 560, 420, (255, 240, 170), .6)
    cr.rectangle(-W, y - 40, 3 * W, 44); vol(cr, (255, 246, 226), 9, som=0); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (214, 130, 80), 9, som=0, brillo=False)
    for j in range(7):
        a, b = y + 10 + 120 * j * (1 + j * .12), y + 10 + 120 * (j + 1) * (1 + (j + 1) * .12)
        for i in range(-7, 15): linea(cr, [(540 + (i - 4) * 150 * (1 + j * .16), a), (540 + (i - 4 + (.5 if j % 2 else -.5)) * 150 * (1 + (j + 1) * .16), b)], 6, (150, 80, 60), .7)
        linea(cr, [(-400, b), (1500, b)], 5, (150, 80, 60), .6)
    elipse(cr, 540, y + 210, 520, 110); vol(cr, (130, 70, 200), 10, d=.04); elipse(cr, 540, y + 210, 440, 82); col(cr, (255, 210, 90)); cr.set_line_width(12); cr.stroke()
def salon_vecino(cr, y=1250, pared=(255, 120, 130)):
    """SIMULACRO: el salón del vecino, con un boquete a cada lado de la pared, cuadro del mar, planta y suelo de losetas."""
    grad(cr, 0, y, osc(pared, .3), pared, cla(pared, .3)); [(elipse(cr, i * 110 + (j % 2) * 55, j * 110, 16, 16), plano(cr, BLANCO, 0, .16)) for i in range(-1, 11) for j in range(12)]
    caja(cr, 330, 480, 420, 260, 10); vol(cr, (255, 210, 80), 11); caja(cr, 362, 512, 356, 196, 6); vol(cr, (110, 210, 255), 7); cr.save(); caja(cr, 362, 512, 356, 196, 6); cr.clip(); elipse(cr, 640, 570, 34, 34); plano(cr, AMARILLO); cr.rectangle(360, 630, 400, 100); plano(cr, (30, 110, 200), 5); poli(cr, [(480, 626), (540, 626), (510, 540)]); plano(cr, BLANCO, 5); poli(cr, [(460, 634), (560, 634), (540, 662), (480, 662)]); plano(cr, ROJO, 5); cr.restore()
    for s, X in ((1, -20), (-1, 1100)):
        g = np.random.default_rng(18 + s); p = [(X + s * (150 + 60 * g.random()) * math.cos(a), 900 + 290 * math.sin(a)) for a in np.linspace(-TAU / 4, TAU / 4, 11)]
        poli(cr, [(X - s * 200, 610)] + p + [(X - s * 200, 1190)]); vol(cr, (70, 36, 90), 13, som=.1); [caja(cr, X + s * (60 + 46 * i) - 26, y - 30 - 22 * (i % 2), 56, 36, 6) or vol(cr, (255, 150, 120), 7) for i in range(4)]
    cr.rectangle(-W, y - 30, 3 * W, 34); vol(cr, BLANCO, 8, som=0); damas(cr, y, (255, 236, 200), (120, 200, 190))
def cumulo(cr, semilla=18):
    """SIMULACRO: un cúmulo de galaxias: gas naranja y rosa que brilla y docenas de galaxias pequeñas."""
    espacio(cr, (60, 14, 100), (200, 50, 130), (255, 150, 80), semilla); g = np.random.default_rng(semilla); [halo(cr, 540 + g.normal(0, 260), 820 + g.normal(0, 330), g.uniform(240, 460), ((255, 150, 60), (255, 90, 140), (255, 210, 110))[i % 3], .32) for i in range(16)]
    for i in range(20):
        x, y, r, c = g.random() * W, g.random() * H, g.uniform(20, 52), ((255, 236, 190), (190, 220, 255), (255, 190, 220))[i % 3]
        with en(cr, x, y, 1, g.random() * 3): halo(cr, 0, 0, r * 2, c, .6); elipse(cr, 0, 0, r * 1.5, r * .5); vol(cr, c, 6); elipse(cr, 0, 0, r * .5, r * .34); vol(cr, (255, 250, 220), 4)
def teatro(cr, y=1120):
    """SIMULACRO: teatro: telón rojo, cenefa dorada, focos, escenario de madera y filas de butacas vistas desde atrás."""
    grad(cr, 0, H, (70, 20, 90), (120, 30, 110), (50, 14, 80)); caja(cr, 60, 330, 960, 800, 20); vol(cr, (60, 30, 130), 12); [halo(cr, x, 620, 420, (255, 220, 130), .5) for x in (300, 780)]
    for s in (-1, 1):
        for i in range(4): x = 540 + s * (500 - 74 * i); cr.move_to(x - 44, 300); cr.line_to(x + 44, 300); cr.curve_to(x + 52, 700, x + 40, 900, x + 30 + s * 20, y + 6); cr.line_to(x - 30 + s * 20, y + 6); cr.curve_to(x - 40, 900, x - 52, 700, x - 44, 300); cr.close_path(); vol(cr, (226, 36, 70), 10)
    for i in range(7): x = 30 + i * 170; cr.move_to(x - 90, 250); cr.line_to(x + 90, 250); cr.curve_to(x + 80, 460, x - 80, 460, x - 90, 250); cr.close_path(); vol(cr, (240, 50, 80), 10)
    caja(cr, -100, 214, 1300, 56, 10); vol(cr, (255, 200, 50), 10); cr.rectangle(-W, y, 3 * W, 110); vol(cr, (220, 130, 70), 10, som=.2); [(elipse(cr, 60 + 160 * i, y + 90, 30, 30), vol(cr, (255, 230, 130), 7)) for i in range(7)]
    cr.rectangle(-W, y + 110, 3 * W, H); vol(cr, (80, 30, 110), 9, som=0, brillo=False)
def plato_tele(cr, y=1250):
    """SIMULACRO: plató de debate: paneles de luz turquesa y morados, focos y suelo brillante."""
    grad(cr, 0, y, (30, 20, 110), (90, 40, 190), (40, 190, 210))
    for i in range(6): caja(cr, 20 + i * 178, 430 + 50 * (i % 2), 150, y - 430, 20); vol(cr, ((60, 200, 220), (150, 80, 240), (255, 110, 170))[i % 3], 10, d=.06); [(elipse(cr, 95 + i * 178, 520 + 90 * k + 50 * (i % 2), 20, 20), plano(cr, (255, 250, 210), 5)) for k in range(7)]
    for x in (200, 540, 880): linea(cr, [(x, -100), (x, 210)], 14); poli(cr, [(x - 46, 200), (x + 46, 200), (x + 66, 290), (x - 66, 290)]); vol(cr, (60, 54, 90), 9); poli(cr, [(x - 60, 292), (x + 60, 292), (x + 260, y), (x - 260, y)]); plano(cr, (255, 250, 200), 0, .13)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (110, 60, 200), 10, som=0, brillo=False); [(elipse(cr, 540, y + 230 + 30 * k, 620 - 150 * k, 130 - 34 * k), vol(cr, ((70, 210, 230), (255, 120, 180), (255, 220, 90))[k], 8, d=.03, som=.1)) for k in range(3)]


def salita(cr, y=None, pared=(70, 190, 150)):
    """CUERPO: salón de casa de día: papel a rayas, ventana con sol, sofá mostaza, lámpara de pie, fotos de familia y alfombra."""
    y = y or H * .64; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .25), pared, cla(pared, .35)); [(cr.rectangle(i * 130 * u, -H, 54 * u, y + H), plano(cr, BLANCO, 0, .1)) for i in range(-2, int(W / (130 * u)) + 3)]
    vx, vy = W * .24, y - 800 * u; caja(cr, vx - 180 * u, vy, 360 * u, 330 * u, 14); vol(cr, BLANCO, 10); caja(cr, vx - 150 * u, vy + 28 * u, 300 * u, 274 * u, 8); plano(cr, CIELO, 7); cr.save(); caja(cr, vx - 150 * u, vy + 28 * u, 300 * u, 274 * u, 8); cr.clip(); halo(cr, vx + 70 * u, vy + 100 * u, 170 * u, AMARILLO, .7); elipse(cr, vx + 70 * u, vy + 100 * u, 44 * u, 44 * u); vol(cr, AMARILLO, 6); nube(cr, vx - 70 * u, vy + 150 * u, .55 * u); elipse(cr, vx, vy + 360 * u, 220 * u, 110 * u); vol(cr, VERDE, 6); cr.restore(); cr.new_path(); linea(cr, [(vx, vy + 30 * u), (vx, vy + 300 * u)], 14, BLANCO)
    for i, (q, r, c) in enumerate(((.56, 700, ROSA), (.72, 760, (120, 120, 240)), (.88, 690, NARANJA))):
        with en(cr, W * q, y - r * u, u, (-.05, .03, .06)[i]): caja(cr, -72, -88, 144, 176, 10); vol(cr, AMARILLO, 8); caja(cr, -54, -70, 108, 140, 6); vol(cr, c, 5); elipse(cr, 0, 6, 36, 38); vol(cr, (255, 128, 108), 6); ojos(cr, 0, 0, 12, "feliz"); boca(cr, 0, 22, 12, "feliz")
    with en(cr, W * .9, y, u): linea(cr, [(0, 0), (0, -430)], 24); linea(cr, [(0, 0), (0, -430)], 11, METAL); poli(cr, [(-60, -560), (60, -560), (104, -410), (-104, -410)]); vol(cr, (255, 110, 120), 9); halo(cr, 0, -400, 190, (255, 240, 170), .5)
    with en(cr, W * .42, y + 24 * u, u): caja(cr, -380, -330, 760, 300, 70); vol(cr, (240, 160, 30), 11); [(caja(cr, q, -190, 330, 130, 36), vol(cr, (255, 184, 50), 9)) for q in (-335, 5)]; [(caja(cr, q, -240, 110, 240, 46), vol(cr, (250, 170, 36), 10)) for q in (-430, 320)]
    cr.rectangle(-W, y + 20 * u, 3 * W, 2 * H); vol(cr, (150, 96, 190), 9, som=0, brillo=False); [linea(cr, [(W / 2 + i * 150, y + 24), (W / 2 + i * 360, H * 1.2)], 6, osc((150, 96, 190), .4), .7) for i in range(-9, 10)]
    elipse(cr, W * .5, y + (H - y) * .6, W * .44, (H - y) * .36); vol(cr, (255, 110, 100), 9, d=.03); elipse(cr, W * .5, y + (H - y) * .6, W * .37, (H - y) * .27); col(cr, BLANCO); cr.set_line_width(10); cr.stroke()
def despacho50(cr, y=None, pared=(60, 120, 200)):
    """CUERPO: consulta de médico de los años 50: librería, diploma, esqueleto con sombrero, radio y suelo de damas."""
    y = y or H * .64; u = min(W, H) / 1080; grad(cr, 0, y, osc(pared, .3), pared, cla(pared, .3)); cr.rectangle(-W, y - 250 * u, 3 * W, 260 * u); vol(cr, (190, 110, 70), 9, som=0); [linea(cr, [(i * 120 * u, y - 240 * u), (i * 120 * u, y)], 7, osc((190, 110, 70), .4)) for i in range(-3, 14)]
    with en(cr, W * .17, y, u):                                                # librería
        caja(cr, -210, -860, 400, 870, 14); vol(cr, (150, 76, 46), 11); g = np.random.default_rng(6)
        for k in range(4):
            caja(cr, -186, -836 + 208 * k, 352, 186, 6); plano(cr, (84, 40, 40), 6); x = -180
            while x < 130: w, h = g.integers(28, 46), g.integers(110, 168); caja(cr, x, -652 + 208 * k - h, w, h, 5); vol(cr, ((240, 80, 80), (250, 190, 50), (80, 190, 160), (110, 120, 230), (255, 240, 220))[g.integers(5)], 5); x += w + 3
    with en(cr, W * .56, y - 640 * u, u, -.02): caja(cr, -150, -110, 300, 220, 10); vol(cr, AMARILLO, 10); caja(cr, -124, -84, 248, 168, 6); vol(cr, (255, 248, 226), 6); [linea(cr, [(-80 + 10 * i, -40 + 34 * i), (80 - 10 * i, -40 + 34 * i)], 8, (150, 130, 150)) for i in range(3)]; elipse(cr, 80, 56, 24, 24); vol(cr, ROJO, 6)
    with en(cr, W * .9, y + 10, 1.0 * u):                                      # esqueleto de pie
        B = (255, 246, 226); linea(cr, [(0, 0), (0, -560)], 26); linea(cr, [(0, 0), (0, -560)], 12, METAL); [(linea(cr, [(-q, -400 + 42 * i), (0, -420 + 42 * i), (q, -400 + 42 * i)], 24, INK, 1, True), linea(cr, [(-q, -400 + 42 * i), (0, -420 + 42 * i), (q, -400 + 42 * i)], 12, B, 1, True)) for i, q in enumerate((70, 76, 66))]
        elipse(cr, 0, -540, 74, 80); vol(cr, B, 9); caja(cr, -38, -490, 76, 44, 12); vol(cr, B, 7); [(elipse(cr, q, -548, 20, 24), plano(cr, INK)) for q in (-28, 28)]; caja(cr, -96, -612, 192, 24, 10); vol(cr, (110, 60, 50), 8); caja(cr, -60, -682, 120, 78, 20); vol(cr, (110, 60, 50), 8)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (240, 224, 200), 9, som=0, brillo=False); damas(cr, y, (255, 240, 214), (220, 120, 90))
def teatro_ig(cr, y=None):
    """CUERPO: teatro universitario de madera: telón rojo recogido, guirnalda de bombillas, palcos y escenario."""
    y = y or H * .64; grad(cr, 0, y, (90, 20, 60), (200, 60, 80), (255, 150, 90)); rayos(cr, W / 2, y - 300, (255, 230, 150), .2, 18)
    for sg in (-1, 1):
        for i in range(4): x = W / 2 + sg * (W * .5 - i * 66); cr.move_to(x + sg * 60, -300); cr.line_to(x - sg * 40, -300); cr.curve_to(x - sg * 60, y * .5, x + sg * (30 + i * 26), y * .7, x + sg * (10 + i * 40), y + 30); cr.line_to(x + sg * 130, y + 30); cr.close_path(); vol(cr, mez((210, 30, 50), (250, 70, 70), (i % 2) * .7), 8, som=.5)
    for i in range(-1, 6): elipse(cr, 110 + i * 216, 60, 130, 130); vol(cr, (230, 40, 60), 9)
    [(halo(cr, 54 + 108 * i, 236 + 16 * math.sin(i * 1.6), 60, AMARILLO, .7), elipse(cr, 54 + 108 * i, 236 + 16 * math.sin(i * 1.6), 17, 20), vol(cr, (255, 236, 140), 5)) for i in range(-1, int(W / 108) + 2)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (196, 110, 60), 10, som=0, brillo=False); [linea(cr, [(W / 2 + i * 130, y), (W / 2 + i * 340, H * 1.2)], 6, osc((196, 110, 60), .4), .8) for i in range(-9, 10)]

# ---------- EL VALLE DE LOS REYES (BILLETE B14) ----------
def _farallon(cr, y, u, g, c=(246, 176, 96), alto=520):
    """Pared de caliza en escalones con vetas: el fondo de todo el Valle de los Reyes."""
    for k in range(3):
        h = (alto - 150 * k) * u; cc = mez(c, (255, 220, 150), .22 * k); x = -W * .25; p = [(-W * .25, 2 * H)]
        while x < W * 1.25: a = (90 + 130 * g.random()) * u; b = y - h * (.78 + .3 * g.random()); p += [(x, b), (x + a * .8, b - 14 * u)]; x += a
        poli(cr, p + [(W * 1.25, 2 * H)]); vol(cr, cc, 10, d=.03, som=.28)
        for i in range(12): xx = g.uniform(-.1, 1.1) * W; yy = y - h * g.uniform(.1, .62); linea(cr, [(xx, yy), (xx + 8 * u, yy + 60 * u), (xx - 4 * u, yy + 120 * u)], 7 * u, osc(cc, .3), .5)
def puerta_tumba(cr, x, y, e=1.0):
    """Entrada de una tumba real: marco de caliza tallada, disco solar y escalones que bajan a lo oscuro."""
    with en(cr, x, y, e):
        poli(cr, [(-210, 10), (-190, -430), (190, -430), (210, 10)]); vol(cr, (250, 226, 176), 12); poli(cr, [(-130, 10), (-122, -320), (122, -320), (130, 10)]); vol(cr, (70, 34, 70), 10, brillo=False); [caja(cr, -124 + 12 * i, -18 - 34 * i, 248 - 24 * i, 30, 5) or vol(cr, mez((226, 170, 110), (70, 34, 70), .2 * i), 6) for i in range(4)]
        elipse(cr, 0, -374, 32, 32); vol(cr, (240, 80, 50), 7); [(suave(cr, [(sg * 34, -388), (sg * 110, -404), (sg * 176, -384), (sg * 110, -364), (sg * 36, -356)]), vol(cr, (40, 130, 210), 6)) for sg in (-1, 1)]
        for sg in (-1, 1):
            for i in range(5): a = sg * 166; b = -290 + i * 56; (elipse(cr, a, b, 13, 13) if i % 2 else caja(cr, a - 15, b - 10, 30, 20, 5)); vol(cr, ((40, 130, 210), (230, 80, 50), (50, 160, 100))[i % 3], 4)
def valle_reyes(cr, y=None, momento="dia", puerta=.72, semilla=141):
    """Valle de los Reyes: el pico en forma de pirámide, farallones dorados, la puerta de una tumba y suelo de cascotes. momento: dia, ocaso. puerta = x de la tumba (0–1; None, sin ella)."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); o = momento == "ocaso"
    grad(cr, 0, y, *(((90, 50, 170), (255, 110, 120), (255, 200, 110)) if o else ((30, 130, 235), (110, 200, 255), (255, 236, 190)))); sx = W * (.2 if o else .16); halo(cr, sx, y * .3, 420 * u, (255, 240, 170), 1); elipse(cr, sx, y * .3, 92 * u, 92 * u); plano(cr, (255, 246, 190))
    c = (236, 130, 96) if o else (240, 164, 92); a = W * .6; poli(cr, [(a - 620 * u, y), (a - 150 * u, y - 660 * u), (a, y - 850 * u), (a + 170 * u, y - 650 * u), (a + 640 * u, y)]); vol(cr, mez(c, (190, 130, 190), .25), 11, d=.05); [linea(cr, [(a + q * u, y - 640 * u), (a + q * 1.7 * u, y - 460 * u), (a + q * 2.0 * u, y - 380 * u)], 8 * u, osc(c, .3), .5) for q in (-120, -30, 90)]
    _farallon(cr, y, u, g, c)
    if puerta is not None: puerta_tumba(cr, W * puerta, y + 8, 1.05 * u)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (255, 190, 130) if o else (255, 214, 140), 9, som=0, brillo=False)
    for i in range(34): f = g.random(); xx = g.uniform(-.1, 1.1) * W; r = (10 + 26 * f) * u; suave(cr, [(xx - r * 1.4, 0 + y + 30 + f * (H - y)), (xx - r, y + 30 + f * (H - y) - r), (xx + r, y + 30 + f * (H - y) - r * .9), (xx + r * 1.4, y + 30 + f * (H - y)), (xx, y + 30 + f * (H - y) + r * .4)]); vol(cr, (250, 228, 184), 6 * u, som=.3)
def tumba_dentro(cr, y=None, semilla=142, media=False):
    """Dentro de una tumba real: techo azul de estrellas, paredes pintadas con figuras y franjas, lámparas de aceite. media = media pared aún en blanco, con la cuadrícula roja."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); cr.rectangle(-W, -H, 3 * W, 3 * H); vol(cr, (255, 222, 156), 0, som=0, brillo=False)
    cr.rectangle(-W, -H, 3 * W, H + 330 * u); plano(cr, (28, 50, 150)); 
    for j in range(5):
        for i in range(12): x = (i * 104 - 60 + 52 * (j % 2)) * u; yy = (-20 + j * 74) * u; poli(cr, [(x + (22 if q % 2 == 0 else 9) * u * math.cos(TAU * q / 10 - TAU / 4), yy + (22 if q % 2 == 0 else 9) * u * math.sin(TAU * q / 10 - TAU / 4)) for q in range(10)]); plano(cr, (255, 210, 70))
    for k, cc in enumerate(((230, 80, 50), (255, 250, 230), (40, 150, 170), (255, 190, 50))): cr.rectangle(-W, (330 + 24 * k) * u, 3 * W, 24 * u); plano(cr, cc, 5 * u)
    for i in range(5):                                                             # figuras pintadas de perfil, de colores
        x = (70 + 236 * i) * u; b = y - 30 * u; s = (b - 470 * u) / 640
        if media and i > 2: [linea(cr, [(x - 110 * u + q * 44 * u, 440 * u), (x - 110 * u + q * 44 * u, b)], 4 * u, (230, 80, 60), .5) for q in range(6)]; [linea(cr, [(x - 120 * u, 460 * u + q * 60 * u), (x + 120 * u, 460 * u + q * 60 * u)], 4 * u, (230, 80, 60), .5) for q in range(int((b - 460 * u) / (60 * u)) + 1)]; continue
        with en(cr, x, b, s, 0, 1 if i % 2 else -1):
            P = ((196, 100, 60), (60, 160, 110), (214, 130, 70), (60, 110, 200), (196, 100, 60))[i]; [linea(cr, p, 30, P) for p in ([(-20, -190), (-46, -6), (0, -6)], [(20, -190), (50, -6), (96, -6)])]; poli(cr, [(-52, -330), (52, -330), (76, -150), (-70, -150)]); plano(cr, BLANCO, 7); poli(cr, [(-80, -500), (80, -500), (48, -320), (-48, -320)]); plano(cr, P, 7); linea(cr, [(76, -484), (116, -380), (150, -450)], 24, P); linea(cr, [(-76, -484), (-96, -330)], 24, P); linea(cr, [(150, -600), (150, -20)], 10, (120, 70, 40)); elipse(cr, 6, -566, 46, 52); plano(cr, P, 7); suave(cr, [(-50, -500), (-58, -630), (20, -640), (40, -600), (-10, -580), (-14, -500)]); plano(cr, (30, 40, 90), 6); elipse(cr, 22, -572, 11, 7); plano(cr, BLANCO, 4)
            if i % 2: elipse(cr, 0, -680, 36, 36); plano(cr, (240, 90, 50), 7)
        [((elipse(cr, x + 118 * u, (500 + q * 70) * u, 15 * u, 15 * u) if (q + i) % 3 else caja(cr, x + 100 * u, (488 + q * 70) * u, 36 * u, 24 * u, 5)), plano(cr, ((40, 130, 210), (230, 80, 50), (50, 160, 100), INK)[(q * 3 + i) % 4], 4 * u)) for q in range(int((b - 560 * u) / (70 * u)))]
    cr.rectangle(-W, y - 34 * u, 3 * W, 40 * u); vol(cr, (150, 60, 60), 8 * u); cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (232, 170, 104), 9, som=0, brillo=False); [linea(cr, [(g.uniform(-.1, 1) * W, q), (g.uniform(0, 1.1) * W, q)], 6 * u, (200, 130, 80), .5) for q in np.linspace(y + 50, H, 8)]
def poblado_deir(cr, y=None, momento="dia", semilla=143):
    """Deir el-Medina: casas blancas pegadas, azoteas con toldo, puertas rojas, tinajas y los farallones detrás. momento: dia, ocaso."""
    y = y or H * .64; u = min(W, H) / 1080; g = np.random.default_rng(semilla); o = momento == "ocaso"
    grad(cr, 0, y, *(((80, 50, 170), (255, 120, 130), (255, 210, 130)) if o else ((40, 150, 240), (130, 214, 255), (255, 240, 200)))); halo(cr, W * .8, y * .24, 380 * u, (255, 244, 180), 1); elipse(cr, W * .8, y * .24, 84 * u, 84 * u); plano(cr, (255, 246, 200)); _farallon(cr, y - 300 * u, u, g, (240, 140, 100) if o else (244, 170, 100), 420)
    for i in range(5):
        w = 250 * u; x = -40 * u + i * 244 * u; h = (420 + 110 * g.random()) * u; cc = ((255, 246, 226), (255, 226, 180), (250, 236, 214))[i % 3]; cc = mez(cc, (255, 150, 140), .25) if o else cc; caja(cr, x, y - h, w, h + 20, 8); vol(cr, cc, 11, d=.06); caja(cr, x - 8 * u, y - h - 20 * u, w + 16 * u, 36 * u, 6); vol(cr, cla(cc, .3), 9)
        caja(cr, x + 84 * u, y - 236 * u, 92 * u, 244 * u, 6); vol(cr, ((210, 60, 50), (40, 120, 180), (210, 60, 50))[i % 3], 9); caja(cr, x + 40 * u, y - h + 50 * u, 56 * u, 44 * u, 5); plano(cr, (80, 50, 90), 7 * u)
        if i % 2: [linea(cr, [(x + q * u, y - h - 10 * u), (x + q * u, y - h - 130 * u)], 12 * u, MADERA) for q in (30, 220)]; suave(cr, [(x, y - h - 130 * u), (x + w / 2, y - h - 170 * u), (x + w, y - h - 130 * u), (x + w / 2, y - h - 110 * u)]); vol(cr, (240, 90, 70), 8)
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (250, 196, 140) if o else (255, 216, 150), 9, som=0, brillo=False); [tinaja(cr, xx * u, y + 60 * u, .6 * u) for xx in (30, 960, 1050)]
def tinaja(cr, x, y, e=1.0, c=(214, 110, 60)):
    """Tinaja de barro con cenefa azul; (x, y) = base."""
    with en(cr, x, y, e): sombra(cr, 0, 2, 130); suave(cr, [(-60, 0), (-130, -130), (-96, -250), (-50, -280), (50, -280), (96, -250), (130, -130), (60, 0)]); vol(cr, c, 11); caja(cr, -66, -312, 132, 42, 14); vol(cr, cla(c, .2), 9); linea(cr, [(-104, -170), (0, -150), (104, -170)], 20, (40, 120, 190), curva=True)
def casa_obrero(cr, y=None):
    """Dentro de una casa de Deir el-Medina: pared blanca con zócalo rojo, hornacina, estera, tinajas, techo de troncos y ventanuco con los farallones."""
    y = y or H * .64; u = min(W, H) / 1080; cr.rectangle(-W, -H, 3 * W, 3 * H); vol(cr, (255, 226, 176), 0, som=0, brillo=False); cr.rectangle(-W, -H, 3 * W, H + 250 * u); plano(cr, (150, 84, 50)); [(elipse(cr, (i * 130 - 40) * u, 250 * u, 48 * u, 46 * u), vol(cr, (190, 116, 62), 9 * u), elipse(cr, (i * 130 - 40) * u, 250 * u, 22 * u, 21 * u), plano(cr, (230, 170, 100), 4 * u)) for i in range(10)]
    caja(cr, 640 * u, 480 * u, 300 * u, 260 * u, 12); cr.save(); cr.clip_preserve(); plano(cr, (90, 190, 255)); poli(cr, [(600 * u, 760 * u), (700 * u, 620 * u), (800 * u, 560 * u), (980 * u, 700 * u), (980 * u, 760 * u)]); plano(cr, (244, 170, 100), 7 * u); cr.restore(); caja(cr, 640 * u, 480 * u, 300 * u, 260 * u, 12); plano_borde(cr, 30 * u); caja(cr, 640 * u, 480 * u, 300 * u, 260 * u, 12); col(cr, (200, 120, 70)); cr.set_line_width(16 * u); cr.stroke()
    caja(cr, 110 * u, 520 * u, 200 * u, 250 * u, 90 * u); vol(cr, (226, 150, 100), 10 * u, som=.5, brillo=False); tinaja(cr, 210 * u, 760 * u, .5 * u, (60, 150, 190)); cr.rectangle(-W, y - 250 * u, 3 * W, 260 * u); vol(cr, (216, 84, 60), 9, som=0, brillo=False); [(poli(cr, [((i * 90 - 90) * u, y - 250 * u), ((i * 90 - 45) * u, y - 200 * u), ((i * 90) * u, y - 250 * u)]), plano(cr, ((255, 200, 70), (40, 130, 190))[i % 2], 5 * u)) for i in range(16)]
    cr.rectangle(-W, y, 3 * W, 2 * H); vol(cr, (240, 180, 116), 9, som=0, brillo=False); [(caja(cr, -60 * u, y + (70 + 120 * i) * u, 1200 * u, 66 * u, 20), vol(cr, ((250, 214, 130), (70, 160, 170), (250, 214, 130), (220, 90, 60))[i % 4], 7 * u, som=.15)) for i in range(5)]; [tinaja(cr, a * u, y + 10 * u, b * u) for a, b in ((40, .9), (1030, 1.0))]
def ladera(cr, semilla=144):
    """La cuesta de vuelta: ladera dorada con escalones tallados que sube de abajo a la izquierda a arriba a la derecha y el valle muy abajo."""
    u = min(W, H) / 1080; g = np.random.default_rng(semilla); grad(cr, 0, H, (90, 60, 190), (255, 120, 120), (255, 210, 120)); halo(cr, W * .22, H * .2, 420 * u, (255, 240, 170), 1); elipse(cr, W * .22, H * .2, 100 * u, 100 * u); plano(cr, (255, 246, 190)); _farallon(cr, H * .62, u, g, (230, 120, 120), 420)
    poli(cr, [(-400, H * 1.3), (-400, 1760 * u)] + [q for i in range(-3, 14) for q in ((i * 110 * u, (1560 - 86 * i) * u), (i * 110 * u + 110 * u, (1560 - 86 * i) * u))] + [(W * 1.5, H * 1.3)]); vol(cr, (250, 180, 104), 12, d=.03)
    for i in range(40): x = g.uniform(0, 1.1) * W; yy = (1690 - .78 * x / u + 900 * g.random()) * u; suave(cr, [(x - 40 * u, yy), (x - 20 * u, yy - 34 * u), (x + 26 * u, yy - 30 * u), (x + 44 * u, yy), (x, yy + 14 * u)]); vol(cr, (255, 222, 160), 6 * u, som=.3)
