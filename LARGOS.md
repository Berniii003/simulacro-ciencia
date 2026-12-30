# Vídeos LARGOS horizontales (1920×1080) — los 3 canales

**Todo lo visual (animación y miniaturas) sigue ESTILO.md desde el 22/12/2026: léelo entero antes de dibujar. Si choca con este documento o con tu tarea, manda ESTILO.md.**

**Lee también ORIGINALIDAD.md y cúmplelo: es lo que mantiene los canales monetizables. Si choca con este documento, manda ORIGINALIDAD.md.**

**Antes de elegir idea y escribir el título lee FORMULA.md y cúmplelo: decide el tema, el ángulo, el orden de las ideas, el título, la imagen de entrada y la razón para suscribirse.**

Canales (marca en `produccion/canales.py`):
- **simulacro** → SIMULACRO (@simulacro.ciencia): espacio y física, «¿Qué pasaría si…?». Largo: viernes 21:00.
- **cuerpo** → CUERPO EN JAQUE (@cuerpoenjaque): cuerpo humano, «¿Qué le pasa a tu cuerpo si…?». Largo: lunes 21:00. Nunca consejos médicos; la descripción lleva el aviso «Divulgación con fuentes; no es consejo médico».
- **billete** → BILLETE SOLO IDA (@billetesoloida): historia, «¿Sobrevivirías en…?». Largo: sábado 21:00.

GOLPE MAESTRO tiene su propio motor y 1 largo a la semana (domingo 21:00): sigue GOLPE.md, sección «Largos», no este documento.

Desde el 30/12/2026 hay UN largo por semana y canal. Lee antes OBJETIVOS.md: manda en ritmo, tema y formato. Los formatos posibles son dos y lo decide el tema, sin cuota:
- **HISTORIA** (por defecto; antes «SERIE»): un solo viaje en 2ª persona, 8–10 min, ~30 bloques, gancho en los 10 primeros segundos, dos giros, cierre que presenta el siguiente episodio.
- **5 ESCENARIOS** (solo si el tema lo pide): «5 escenarios que…» / «¿Y si…? 5 veces»: intro de 20 s + 5 capítulos de ~100 s, cada uno con su pregunta, su imagen brutal y su giro + cierre de 20 s. 9–10 min.

## Cómo hacer un largo
0. Lee RETENCION.md (sección 6: estructura de un largo) y pasa su autoexamen antes de grabar la voz.
1. `bash setup.sh` y `export MODELS=$HOME/models`.
2. Guion en `produccion/guiones.py` como dict nuevo (CLAVE en mayúsculas): `name` ("L<n>_<tema>"), `canal` ("simulacro"/"cuerpo"/"billete": decide la voz), `lines` [(escena, frase)…], `titles_yt` (máx. 100 caracteres, estilo «¿QUÉ pasaría si…?»), `desc_yt` (2–3 frases + fuentes + hashtags; los capítulos se añaden solos), `tags`.
   - 1.300–1.500 palabras (8–10 min a velocidad 0.9). Cada dato verificado con fuentes fiables (búsqueda web). Números escritos como se pronuncian. Frases cortas.
   - Nombres de escena en minúscula. Usa los mismos nombres para frases seguidas de la misma escena; cambia de escena cada 10–25 s.
3. `cd produccion && python3 voz.py CLAVE` **en segundo plano** (la voz natural tarda cerca de 1 h en un largo; escríbela a un log y ve dibujando mientras) → comprueba la duración (8–10 min). Si con la voz natural se queda algo por debajo de 8 min, `voz.py` alarga solo las pausas; si aun así no llega, faltan frases. Si se corta, repite el comando: sigue donde estaba. Si el log dice AVISO … RESPALDO, lee «Voz natural» en AGENTS.md.
4. Crea `produccion/lg_<tema>.py`: NAME, VOZ, CANAL ("simulacro"/"cuerpo"/"billete"), CAPITULOS {escena: "Título corto"} (la escena donde empieza cada capítulo; 5–8 capítulos), SFX {escena: "boom"|"hit"|"whoosh"}, ROOT (nota grave de la música, 40–60) y una función `sc_<escena>(t, lt, s)` por escena que devuelve un frame BGR 1920×1080 dibujado con cairo (`from vert import W, H, surf, to_bgr, glow, ramp, ease, lerp`; dibujos con `vivo.py` y `vivo_fondos.py`, ver ESTILO.md; `VIVO = True`).
   - Escenas propias y variadas, con movimiento continuo (cámara que se acerca, partículas, objetos que caen). Nada estático más de 4 s.
   - Texto en pantalla corto y grande; nada importante en los 120 px de abajo (ahí van los rótulos de capítulo) ni arriba a la derecha (la marca). Sin subtítulos quemados: van en el .srt.
   - Estilo por canal: el de ESTILO.md (protagonista, mundo y rótulo propios de cada canal).
5. `FORMAT=16:9 python3 largo.py lg_<tema> stills <12–20 tiempos repartidos>` → mira `/tmp/<NAME>_sheet.jpg` (textos que se pisan, escenas vacías o feas) y corrige. Repite hasta que esté bien.
6. `FORMAT=16:9 python3 largo.py lg_<tema>` → `videos/<PREFIX>_<NAME>.mp4` (≤ 90 MB automáticamente), `produccion/<NAME>_capitulos.txt` y `produccion/<NAME>_es.srt`. Tarda ~2–4 min por minuto de vídeo.
7. Miniatura 1280×720 en `videos/<PREFIX>_<NAME>_thumb.jpg` con la receta de ESTILO.md (función nueva en `vivo_thumb.py`), con su rótulo traducido en `rotulos.py`: salen también `…_thumb_en.jpg` y, si cambia, `…_thumb_la.jpg`. Súbelas en el mismo commit.
8. **Doblaje a inglés y latino (obligatorio):** sigue DOBLAJE.md y súbelo en el mismo commit.
9. `git add` del vídeo, miniatura, srt, capítulos y código; commit y push a `main`. URL pública:
   `https://raw.githubusercontent.com/Berniii003/simulacro-ciencia/main/videos/<PREFIX>_<NAME>.mp4`

## Shorts de los canales nuevos
Igual que en AGENTS.md, pero el módulo `sh_<tema>.py` define además `PREFIX` ("CUERPO" o "BILLETE") y usa LABEL/ENDCARD/colores de `canales.py`. Salida: `videos/<PREFIX>_<NAME>.mp4`.

## Subida por canal (nunca sin el OK del dueño en la oficina)
- simulacro: vidIQ (`vidiq_video_upload` con la URL + borrador `vidiq_social_post_draft_create`). **En los largos, el borrador lleva SIEMPRE la miniatura:** súbela con `vidiq_upload_image` y pon su imageId en `thumbnailImageId`; si falta, YouTube elige un fotograma (le pasó a «5 formas», 25/12/2026). Después de publicar, comprueba que se ve la nuestra.
- billete: los Shorts por Windsor `youtube_upload_video` (account "236567", privacy_status "private" + publish_at, made_for_kids false, category_id "27"; máximo 1 al día en el plan gratis) y los largos por YouTube Studio, como cuerpo.
- cuerpo: YouTube Studio desde el navegador integrado de la app (necesita el PC del dueño encendido).
