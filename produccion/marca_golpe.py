"""Foto de perfil (800×800) y banner (2560×1440, zona segura 1546×423 al centro) de GOLPE MAESTRO."""
import golpe as G; from golpe import *
def save(s, p): s.write_to_png(p)
s = cairo.ImageSurface(cairo.FORMAT_RGB24, 800, 800); cr = cairo.Context(s)
rays(cr, GOLD, light(GOLD, .3), .1, 400, 400, 12); ell(cr, 400, 400, 372, 372); col(cr, INK); cr.set_line_width(16); cr.stroke()
cr.save(); ell(cr, 400, 400, 364, 364); cr.clip(); ladron(cr, 392, 1105, 1.72, piernas=False, look=(.55, 0), hl=(-150, -90), hr=(150, -90), sombrero="bombin"); cr.restore()
save(s, "../marca/golpemaestro_perfil.png")
BW, BH = 2560, 1440
s = cairo.ImageSurface(cairo.FORMAT_RGB24, BW, BH); cr = cairo.Context(s); cr.rectangle(0, 0, BW, BH); g = cairo.LinearGradient(0, 0, 0, BH); g.add_color_stop_rgb(0, 8/255, 12/255, 22/255); g.add_color_stop_rgb(.65, 31/255, 58/255, 95/255); g.add_color_stop_rgb(1, 58/255, 84/255, 116/255); cr.set_source(g); cr.fill()
rng = np.random.default_rng(5)
for i in range(120): ell(cr, rng.random() * BW, rng.random() * 720, 1.5 + rng.random() * 2.5, 1.5 + rng.random() * 2.5); col(cr, BONE, .7); cr.fill()
ell(cr, 2200, 300, 130, 130); ink(cr, BONE, 10); [(ell(cr, 2200 + a, 300 + b, r, r), col(cr, dark(BONE, .86)), cr.fill()) for a, b, r in ((-40, -30, 26), (40, 30, 34), (30, -60, 14))]
for x, a in ((260, .32), (2330, -.42)):
    with at(cr, x, 1100, 1, a): poly(cr, [(-14, 0), (14, 0), (170, -1500), (-170, -1500)]); col(cr, GOLD, .22); cr.fill()
x = -20
for i in range(22):  # tejados
    w = 110 + rng.random() * 90; h = 150 + rng.random() * 170; poly(cr, [(x, 1100), (x, 1100 - h), (x + w * .5, 1100 - h - 50 * (i % 2)), (x + w, 1100 - h), (x + w, 1100)]); ink(cr, (20, 28, 46), 6)
    for q in range(2):
        if rng.random() > .45 and not 520 < x < 1420: cr.rectangle(x + 24 + q * 48, 1100 - h + 40, 24, 34); ink(cr, GOLD, 4)
    x += w
torre(cr, 2060 + 270, 1080, .9, (28, 38, 60)); louvre(cr, 240, 1080, .55, (120, 108, 92))
cr.rectangle(0, 945, BW, 500); ink(cr, (70, 66, 74), 10); [line(cr, [(0, 945 + 60 * i), (BW, 945 + 60 * i)], 5, (52, 49, 57)) for i in range(1, 9)]; [line(cr, [((j * 170 + (i % 2) * 85), 945 + 60 * i), ((j * 170 + (i % 2) * 85), 1005 + 60 * i)], 4, (52, 49, 57)) for i in range(8) for j in range(16)]
text(cr, "GOLPE MAESTRO", 975, 660, 172, "Anton", GOLD, 14, maxw=850); cr.rectangle(550, 772, 850, 74); ink(cr, RED, 8); text(cr, "ROBOS REALES QUE PARECEN MENTIRA", 975, 809, 50, "Anton", WHITE, maxw=840)
text(cr, "UN SHORT CADA DÍA", 975, 893, 40, "Anton", BONE, 6)
ladron(cr, 1840, 935, .66, walk=.8, look=(-.8, 0), hl=(-150, -330), hr=(110, -190), expr="feliz"); mona(cr, 1945, 800, .42, .25, look=(-1, 0), expr="susto")
toon(cr, 1580, 935, .62, traje="policia", sombrero="kepi", bigote="morsa", walk=2.2, expr="enfado", look=(1, 0), hl=(-150, -340), hr=(190, -330))
save(s, "../marca/golpemaestro_banner.png")
c = cairo.ImageSurface.create_from_png("../marca/golpemaestro_banner.png"); q = cairo.ImageSurface(cairo.FORMAT_RGB24, 1546, 423); k = cairo.Context(q); k.set_source_surface(c, -507, -508); k.paint(); q.write_to_png("/tmp/safe.png")
