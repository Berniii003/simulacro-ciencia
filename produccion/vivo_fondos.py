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
