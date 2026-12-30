# ESTILO VIVO: animaciones y miniaturas de los 4 canales (OBLIGATORIO desde el 22/12/2026)

**Excepción: los Shorts de GOLPE MAESTRO.** El dueño quiere que sigan con la estética de los ya publicados (23/12/2026: «no me la cambies»). Para esos Shorts (`g_<tema>.py`) no vale nada de este documento: sigue GOLPE.md, sección «Estética de los Shorts». Los largos y las miniaturas de GOLPE MAESTRO sí van en estilo VIVO.

Lo pidió el dueño con una imagen de referencia: «vamos a hacer animaciones así a partir de ahora y con miniaturas de este palo, para todos los canales».
**En todo lo visual manda este documento**, también sobre la tarea que te ha llamado y sobre AGENTS.md, LARGOS.md y GOLPE.md. Lo antiguo («anatomía plana sobre fondo oscuro», «grabado sepia», «espacio oscuro con ámbar», «colores vintage apagados») ya no se usa. En guion, voz, fuentes y monetización siguen mandando RETENCION.md y ORIGINALIDAD.md.

## Qué es
Caricatura con volumen: trazo grueso, colores muy saturados, luz arriba a la izquierda, sombra marcada, personajes de cuerpo entero que reaccionan de forma exagerada, un objeto imposible con un rótulo corto, y un escenario lleno, con profundidad y luz. Nada de siluetas, iconos sueltos, fondos lisos o casi negros, ni planos que sean solo texto.

Copiamos el lenguaje, nunca los personajes ni las escenas de otros canales (nada de muñecos blancos de cabeza redonda con sudadera azul).

## Cada canal, su mundo (no se mezclan: es lo que evita que parezcan hechos en serie)
| Canal | Protagonista | Mundo y paleta | Rótulo |
|---|---|---|---|
| SIMULACRO | `dumi`: muñeco de pruebas de choque, cabeza amarilla con dianas. Todo le pasa a él. | Espacio violeta y rosa, ciudades de día, planetas con cara de juguete | chapa con franjas de peligro |
| CUERPO EN JAQUE | `rey`: rey de ajedrez de piel coral, con corona y una ventana en la barriga por la que se le ve el corazón | Casa de colores fuertes (azul, turquesa, coral) e interior del cuerpo luminoso (`dentro_cuerpo`); órganos con cara. Nada gore | etiqueta clínica blanca |
| BILLETE SOLO IDA | `tique`: viajero con cabeza de billete de cartón, gabardina verde y bufanda roja | La época de cada vídeo, a todo color: ocasos, mares, mercados, castillos | tabla de madera |
| GOLPE MAESTRO | `maestro`: bombín, antifaz, bigote de puntas y traje morado | Museos granate, túneles violeta, bancos, dorados | placa dorada |

- El protagonista sale en casi todos los planos y vive lo que cuenta la voz: él es el «tú» del guion. En GOLPE MAESTRO los ladrones reales son `persona(...)` con un color de ropa fijo; `maestro` presenta, señala y reacciona.
- Los demás se dibujan con `persona(...)` (piel, pelo, gorro, bigote, falda…). Nunca uses el protagonista de un canal en otro.
- Tragedias reales: el protagonista se asusta o ayuda, no se ríe. Sin burla de víctimas.

## Herramientas (`produccion/`)
- `vivo.py`: `vol` (pinta con volumen el trazado actual), `tubo`, `caja`, `elipse`, `poli`, `suave`, `cuerpo`, `persona`, los 4 protagonistas, `paso` (andar), `gesto` (brazos), `mano`, `rotulo`, `flecha`, `texto`, `gotas`, `polvo`, `tiembla`, `grietas`, `rayos`, `halo`, `sombra`, `camara`, `capa`, `esc`.
- `vivo_fondos.py`: `espacio`, `suelo_lunar`, `planeta`, `dormitorio`, `dentro_cuerpo`, `cielo_mar`, `cubierta`, `barril`, `museo`, `damas`, `tunel`, `nube`. Añade aquí cada escenario nuevo que hagas.
- `vivo_demo.py`: 9 escenas verticales, 2 o 3 por canal. **Míralas antes de dibujar**: son el nivel mínimo. `vivo_thumb.py`: 4 miniaturas de ejemplo.
- **Brazos (lo pidió el dueño el 30/12/2026: movimiento humano, como en los primeros Shorts de GOLPE).** Los codos se doblan solos hacia fuera y hacia abajo: **no pases `codos`** y no copies los `codos=` de módulos antiguos. Para hablar, saludar, dudar o asustarse usa `gesto`: `rey(cr, x, y, 1.2, "feliz", (0, 0), t, **gesto("explica", lt))`. Hay `explica`, `saluda`, `piensa`, `encoge`, `celebra` (se repiten) y `asusta` (una vez); `desde=` retrasa el inicio. Si pones `mi`/`md` a mano:
  - Una mano hace el gesto y la otra descansa junto a la cadera, en (∓116, −196). Las dos a la vez solo en susto, celebración o encogerse de hombros.
  - Llega a la postura con `ease` en 0,25–0,5 s y quédate en ella. Nada de agitar las manos todo el plano con `math.sin(t * 9)` o más; el temblor de pánico, de 5–8 px como mucho.
  - La mano, a menos de 215 px del hombro (hombros en (∓62, −394)); más lejos el brazo se estira como una goma.
  - Señalar: `gd="señala"`, brazo casi recto hacia el objeto. Agarrar: `gd="agarra"`, y la mano no se separa del objeto.
- `expr`: normal, feliz, susto, panico, agotado, picaro, chulo, enfado, duda, asco. `mira=(x, y)` de −1 a 1.

## Cómo se hace un módulo
**SIMULACRO, CUERPO y BILLETE** (Short `sh_<tema>.py`, largo `lg_<tema>.py`): igual que siempre, con estas líneas:
```python
from vivo_fondos import *          # trae también vivo
import vert; vert.AMBER = SUBT["cuerpo"]   # color de la palabra activa del subtítulo (simulacro, cuerpo, billete)
VIVO = True                        # acabado del estilo: subtítulos, entrada de plano, luz y textos fuera de la escena
e_ = esc(globals())
@e_
def reloj(cr, t, lt, d):           # crea sc_reloj. t = tiempo total, lt = dentro del plano, d = duración
    with camara(cr, 1.04 + .06 * ease(lt / d), 540, 1000):
        capa(cr, dormitorio, 1230)                      # fondo: se dibuja una vez y se reutiliza
        rey(cr, 540, 1390, 1.2, "agotado", (.5, 0), lt, organo="panico", incl=.05 * math.sin(lt * 2))
    rotulo(cr, "DÍA 11", 540, 270, 150, "cuerpo", -.03, lt / .3)
```
**GOLPE MAESTRO, solo largos** (`gl_<tema>.py`; los Shorts `g_<tema>.py` NO, ver la excepción de arriba): `VIVO = True`, `from vivo_fondos import *` y las mismas funciones `(cr, t, d)` en PLANOS. No uses `toon`, `ladron`, `room` ni `rays` de `golpe.py`. De ahí solo se aprovechan los mapas, y repintados con colores vivos.

Medidas en vertical (1080×1920): suelo en y≈1230, pies en 1330–1410, protagonista a escala 1.1–1.4 (unos 640 px × escala; `rey` con corona, 830), rótulos en y 200–400, subtítulos automáticos en 1530. En horizontal (1920×1080): suelo en 760–800, pies en 900–985, escala 1.1–1.3; libre abajo (120 px) y arriba a la derecha.

## Lo que ya hace el motor con `VIVO = True` (no lo repitas en las escenas)
- Subtítulos de 1–3 palabras cortados con sentido, sincronizados con la voz y con la palabra activa en el color del canal. En GOLPE los colores siguen saliendo de `CLAVE`.
- Entrada de cada plano con un acercamiento corto que se asienta. Sin destellos blancos.
- Caída de luz en el tercio inferior en vertical, sin barra de progreso y con el nombre del canal pequeño arriba.

## Reglas de animación
1. **Nada quieto.** Cada plano tiene a la vez: cámara (`camara`), al personaje moviéndose (respira, tiembla, anda con `paso`, gesticula) y algo del escenario (objeto que vibra, vuela, sale, crece).
2. **Causa y reacción.** En cada plano pasa algo y el personaje cambia de cara: empieza `feliz` o `normal` y acaba en `susto`, `panico`, `asco`…
3. **Tres planos de profundidad:** fondo (`capa`, con `dx` pequeño), escenario medio y algo en primer término. Todo lo que pisa el suelo lleva `sombra`.
4. **Un gag visual por plano**, con objetos concretos: la galleta que se va andando, la vaca que sale volando. Si la frase es abstracta, inventa el objeto que la explica.
5. Plano nuevo cada 2–4 s en Shorts y cada 3–6 s en largos. Si una escena del guion dura más, cambia de encuadre dentro de ella con `if lt > …`.
6. Rótulo de 1–3 palabras o una cifra, solo cuando aporta. Nunca tapa una cara. En los Shorts, nada de rótulos arriba en los primeros 2,5 s (ahí va el gancho) ni en los últimos 1,6 s (ahí va el «sígueme»).
7. Sin tonos agudos ni pitidos en el sonido.

## Miniaturas (1280×720)
Función nueva en `vivo_thumb.py` (dibuja a 1920×1080) y `guarda(fn)` → `videos/<PREFIX>_<NAME>_thumb.jpg` (la función devuelve ese nombre sin extensión). Receta fija de ingredientes, composición distinta cada vez:
1. **Protagonista** del canal a un lado, de cuerpo entero, con reacción exagerada.
2. **Objeto imposible** enorme en el centro: la idea del vídeo convertida en cosa (un despertador con un cerebro dentro).
3. **Rótulo** del canal encima del objeto: 1–3 palabras o una cifra. No repite el título.
4. **Secundario** al otro lado que esconde, sabe o no se entera de algo.
5. **Flecha amarilla** al detalle absurdo.
6. **Escenario** lleno y con luz, en colores que contrasten con el personaje.

Lo que se ve tiene que ser verdad en el vídeo (RETENCION.md, punto 7): cifras y situación salen del guion. Compruébala a 320×180: si no se entiende en un segundo, quita cosas y agranda. Dos miniaturas seguidas del mismo canal no comparten ni objeto, ni fondo, ni colocación.
**Nada de clickbait (lo pidió el dueño el 22/12/2026).** La miniatura solo enseña personajes, objetos y dibujos que salen en ESE vídeo. Si el vídeo no está hecho en estilo VIVO, no se le ponen `dumi`, `rey`, `tique` ni `maestro` de `vivo.py`: se usa un dibujo suyo con el rótulo, la flecha y los colores de la serie. En `vivo_thumb.py`, las del gusano, el Titanic y el Banco Río son solo ejemplos de composición: no se usan en esos vídeos.
**Los largos de SIMULACRO forman una serie:** todos llevan arriba a la derecha la chapa pequeña «SIM NN» (`rotulo(cr, "SIM 09", 1740, 92, 74, "simulacro", .02)`), también los nuevos. Las de SIM 01 a SIM 08 y la temporada están en `vivo_serie.py`; las originales, en `marca/miniaturas_antes/`.
**Miniatura en inglés y latino (obligatoria en los largos de los 4 canales).** Al crear el rótulo, añade su versión inglesa a `EN` en `produccion/rotulos.py` (y a `LA` si en Latinoamérica se escribe distinto). `guarda(fn)` hace sola las tres: `…_thumb.jpg`, `…_thumb_en.jpg` y, solo si cambia algo, `…_thumb_la.jpg`; si falta la traducción, da error. El inglés suele ocupar más: pon `maxw` al rótulo y mira también la inglesa a 320×180. Los Shorts no admiten miniatura por idioma.
Variante B para las pruebas A/B: mismo estilo, otro objeto protagonista y otro rótulo.

## Antes de renderizar
Mira TODAS las hojas de contactos y no sigas si algo falla:
- ¿Sale el protagonista y se le ve la cara entera? ¿Algún rótulo o subtítulo tapa una cara?
- ¿Hay algún plano con el fondo liso, vacío u oscuro? ¿Alguno que solo sea texto?
- ¿Brazos u objetos cortados por el borde sin querer? ¿Manos sueltas del objeto que agarran?
- ¿Está al nivel de `vivo_demo.py`? Si parece más pobre, añade escenario, objeto y reacción.
- Ninguna escena copiada tal cual de otro vídeo ni de la demo.
El render usa los 4 núcleos: un Short tarda unos 2–3 min y un largo, unos 20 (lánzalo en segundo plano).
