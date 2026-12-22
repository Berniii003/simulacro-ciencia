# Estudio · producción automática (4 canales)

**Todo lo visual (animación y miniaturas) sigue ESTILO.md desde el 22/12/2026: léelo entero antes de dibujar. Si choca con este documento o con tu tarea, manda ESTILO.md.**

**Lee también ORIGINALIDAD.md y cúmplelo: es lo que mantiene los canales monetizables. Si choca con este documento, manda ORIGINALIDAD.md.**

**Antes de elegir idea y escribir el título lee FORMULA.md y cúmplelo: decide el tema, el ángulo, el orden de las ideas, el título, la imagen de entrada y la razón para suscribirse.**

**ANTES DE ESCRIBIR CUALQUIER GUION lee RETENCION.md y cúmplelo (gancho, bucles, escalada, autoexamen).**
Vídeos LARGOS horizontales y Shorts de CUERPO EN JAQUE / BILLETE SOLO IDA: lee también LARGOS.md.
**GOLPE MAESTRO (robos reales) usa otro motor, otra voz y otro estilo: sigue GOLPE.md, no los pasos de abajo.**

## Shorts «¿Y si…?» de SIMULACRO

Canal: YouTube @simulacro.ciencia (UCOkjWIlBW9j4JKuea-llhUA) y TikTok @simulacro.ciencia. Todo en español de España.

## Cómo hacer un Short nuevo
1. `bash setup.sh` y `export MODELS=$HOME/models`.
2. Añade el guion a `produccion/guiones.py` como un dict nuevo (CLAVE en mayúsculas) con `name` ("Y<n>_<tema>"), `lines` [(escena, frase)…], `titles_yt` y `text_tt`.
   - 14–21 frases y 980–1.050 caracteres en total, ~62–65 s con la voz natural (TikTok paga a partir de 60 s). La primera frase ES la pregunta «¿Y si…?».
   - Trae el espacio a tu casa o a la Tierra, en 2ª persona, con una imagen brutal y concreta; un giro a mitad («Pero no le daría tiempo»); final que enlaza con el principio.
   - Cada dato verificado con fuentes fiables (NASA, ESA, papers). Números escritos como se pronuncian.
   - Pasa el autoexamen de RETENCION.md (todo ≥ 4) antes de seguir.
3. `cd produccion && python3 voz.py CLAVE` → comprueba que dura 60–65 s; si no, ajusta frases.
   - **Voz natural:** `voz.py` habla con la voz que eligió el dueño para cada canal. Tarda unos 6–10 min por Short: lánzalo en segundo plano con salida a un log. Guarda los trozos hechos, así que al retocar un guion solo regraba lo cambiado, y si se corta puedes repetir el comando.
   - Cada trozo se escucha con Whisper y se repite si se dice mal. Si queda un «⚠ escúchala», cambia esa frase por otra más fácil de pronunciar.
   - Si dice «AVISO … RESPALDO», ejecuta `bash setup_voz.sh` y repite `voz.py` una vez. Si vuelve a pasar, sigue con la de respaldo (el vídeo no se queda sin hacer) y cuéntalo en el informe y en el `detail` del item.
   - La voz sale ya con sonido de estudio (`estudio.py`: volumen igualado, ecualización por canal, compresión y brillo) y la mezcla va a 44,1 kHz. No añadas más filtros a la voz.
4. Crea `produccion/sh_<tema>.py` con el estilo VIVO (plantilla en ESTILO.md, ejemplos en `vivo_demo.py`): NAME, VOZ, HOOK (la pregunta en mayúsculas), ACCENT, LABEL, ENDCARD, ROOT, SFX y una función `sc_<escena>(t, lt, s)` por cada escena del guion, dibujada con `vivo.py` y `vivo_fondos.py`.
   - Zona segura 1080×1920: nada importante en el 11 % superior ni por debajo de 1700 px. Con `VIVO = True` los subtítulos van en 1530 px y los rótulos (`rotulo`) entre 200 y 400 px.
5. `python3 short.py sh_<tema> stills 1 6 12 …` → revisa `/tmp/<NAME>_sheet.jpg` (textos que se pisan, escenas vacías) y corrige.
6. `python3 short.py sh_<tema>` → `videos/SIMULACRO_<NAME>.mp4` (~40 MB). CRF 22, maxrate 7M.
7. **Doblaje a inglés y latino (obligatorio):** sigue DOBLAJE.md y súbelo en el mismo commit.
8. `git add` del vídeo y el código, commit y push a `main`. URL pública del vídeo:
   `https://raw.githubusercontent.com/Berniii003/simulacro-ciencia/main/videos/SIMULACRO_<NAME>.mp4`

## Reglas
- No subas archivos de más de 95 MB a GitHub (rechaza los de más de 100 MB).
- Nunca publicar en YouTube/TikTok sin que el dueño lo haya aprobado (en la oficina: items con state "aprobado").
- Oficina del equipo: artifact slug 0dce5846-48de-49f2-a1bb-a58551153009 (colecciones channels, agents, items, calendar).
