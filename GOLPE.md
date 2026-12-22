# GOLPE MAESTRO (@golpemaestrotv): Shorts y largos de robos reales

**Todo lo visual (animación y miniaturas) sigue ESTILO.md desde el 22/12/2026: léelo entero antes de dibujar. Si choca con este documento o con tu tarea, manda ESTILO.md.**

**Lee también ORIGINALIDAD.md y cúmplelo: es lo que mantiene los canales monetizables. Si choca con este documento, manda ORIGINALIDAD.md.**

**Antes de elegir idea y escribir el título lee FORMULA.md y cúmplelo: decide el tema, el ángulo, el orden de las ideas, el título, la imagen de entrada y la razón para suscribirse.**

Canal de robos reales. Tres productos:
- **Serie en Blender** (documental neo-noir): la hace el dueño en su PC. Las tareas automáticas NO la tocan, y sus casos (Gardner 1990, México 1985) quedan reservados para ella.
- **Largos en caricatura** (sección «Largos» de este documento): 2 a la semana, miércoles y domingo 21:00, 8–10 min, horizontal, mismo estilo y misma voz que los Shorts.
- **Shorts**: 1 al día, 60–68 s, caricatura 2D. Empujan hacia los largos.

Reglas del dueño: todo gratuito (nada de voces ni vídeo de pago) y voz distinta de la de los otros canales (`voz_golpe.py`; nunca `voz.py`).

## Estilo
Referencia: Shorts tipo «Comandante Porqué». Copiamos el formato, nunca sus dibujos, textos ni personajes.
- Caricatura VIVO (ESTILO.md): volumen, colores saturados, escenarios llenos y personajes de cuerpo entero. `VIVO = True` en el módulo; dibujos con `vivo.py` y `vivo_fondos.py`.
- Mapas reales con flechas y fichas como puente entre escenas. Onomatopeyas, rótulos de fecha o nombre, sellos y bocadillos.
- Un plano nuevo cada 1–2,5 s (32–38 por Short), siempre clavado a una palabra del guion. Efecto de sonido en cada corte.
- Subtítulos automáticos de 1–3 palabras; las palabras de CLAVE salen en rojo o amarillo.
- La mascota del canal es «El Maestro» (`maestro` en `vivo.py`): antifaz, bombín con cinta dorada y traje morado.

## Guion (cumple también RETENCION.md)
1. **Gancho:** «¿Por qué…?» chocante, en ≤ 14 palabras, con una imagen absurda en el primer fotograma.
2. **Escalada** en orden cronológico, 3 o 4 golpes cómicos, un dato por frase.
3. **Giro** al 45 %: «Pero…» (escena GIRO: la música se corta y vuelve más fuerte).
4. **Cómo cayeron** (o por qué no) y **la ironía histórica real**.
5. **Bucle:** la última frase empalma con la primera, y el último plano repite el primero. Sin tarjeta final.
- 15–17 frases. Narrador en tercera persona. Cada dato con dos fuentes fiables; lo que sea leyenda o versión de parte se dice («se cuenta que…»).
- Nada de violencia gráfica, ni instrucciones útiles para robar, ni burla de víctimas. A personas vivas no condenadas no se las nombra como culpables. Las personas reales son caricaturas genéricas, no retratos.
- Los casos de la serie en Blender (Gardner 1990, México 1985) solo como Short-gancho que invite al largo.

## Pasos
1. `bash setup.sh; export MODELS=$HOME/models`
2. Guion en `produccion/guiones.py` como `MONALISA`: `name` "G<n>_<tema>", `lines` [(escena, frase[, pausa en s])], `titles_yt`. Deja 0,4–0,55 s de pausa tras las palabras que llevan sello o susto.
3. `cd produccion && python3 voz_golpe.py CLAVE` (60–68 s).
4. `produccion/g_<tema>.py` copiando la estructura de datos de `g_monalisa.py` (NAME, GIRO, CLAVE y PLANOS) más `VIVO = True`. Dibujos con `vivo.py` y `vivo_fondos.py` (ver `gol_delante` y `gol_huye` en `vivo_demo.py`); de `golpe.py`, solo los mapas. Añade a `vivo_fondos.py` lo nuevo que pueda servir otra vez. No recicles escenas enteras de otro Short.
   - Lo importante entre y=200 y y=1420. Subtítulos en 1500. Nada relevante por debajo de 1560. Los rótulos no tapan caras.
5. `python3 short_golpe.py g_<tema> cortes` (ningún plano < 0,55 s) y `python3 short_golpe.py g_<tema> stills` → mira `/tmp/<NAME>_sheet*.jpg` y corrige.
6. `python3 short_golpe.py g_<tema>` → `videos/GOLPE_<NAME>.mp4` (~1 min de render).
7. **Doblaje a inglés y latino (obligatorio):** sigue DOBLAJE.md y súbelo en el mismo commit.
8. Commit y push a `main`. URL: `https://raw.githubusercontent.com/Berniii003/simulacro-ciencia/main/videos/GOLPE_<NAME>.mp4`

## Largos (miércoles y domingo 21:00, 1920×1080, 8–10 min)
Ejemplo completo: `BANCORIO` en `guiones.py` + `gl_bancorio.py`. Cumple RETENCION.md (sección 6) y ORIGINALIDAD.md (dos aportaciones propias).
1. **Guion** en `guiones.py`: `name` "L<n>_<tema>", `speed` 1.08, `lines` con una escena distinta por frase (letra de capítulo + número: f1, a1, b3…), `titles_yt`, `desc_yt` y `tags`. 88–100 frases, unas 1.300 palabras.
   - Arranque en frío de 35 s con la pregunta que no se responde hasta el final. 8–9 capítulos con título corto. Giro grande hacia el 60 %. Suscripción a mitad, después de un clímax. Un capítulo que se pone serio (víctimas). Cómo cayeron, dónde están hoy, conclusión propia y anzuelo al caso siguiente.
   - Lo que sea versión de parte se dice en el vídeo. En `desc_yt`: qué está documentado, qué es versión de parte, en qué no coinciden las fuentes, nuestras cuentas y las fuentes con enlace.
2. `python3 originalidad.py CLAVE` → OK. Después `python3 voz_golpe.py CLAVE` (guarda cada frase: al retocar solo regraba lo cambiado). Voz + 9 s de cierre tienen que pasar de 8:00.
3. `gl_<tema>.py`: NAME, GIRO, CLAVE = {}, CAPITULOS, MUSICA {escena: misterio|tension|fuga|triste|silencio} y PLANOS (130–150 planos, uno cada 3 s de media, clavados a palabras del guion).
   - Inventa un **hilo visual** para cada caso, como el corte transversal del banco en L1. `gl_bancorio.py` es el ejemplo de estructura y ritmo, no de dibujo: todo se dibuja en estilo VIVO.
   - Personajes con un color de ropa fijo para reconocerlos. Poco texto en pantalla (el vídeo se dobla a otros idiomas). Libre abajo (120 px, rótulo de capítulo) y arriba a la derecha (marca).
4. `export FORMAT=16:9`; `python3 largo_golpe.py gl_<tema> cortes` (ninguno < 0,7 s ni > 10 s) → `… stills` (hojas en `/tmp/<NAME>_sheetNN.jpg`: míralas TODAS y corrige) → `… audio` (0 frases con la voz a menos de 8 dB del fondo) → `… video` (en segundo plano: tarda unos 10 min).
5. Miniatura `videos/GOLPE_<NAME>_thumb.jpg` con la receta de ESTILO.md (ejemplo: `golpe_bancorio` en `vivo_thumb.py`): el momento más absurdo del robo. Traduce el rótulo en `rotulos.py`: sale también `…_thumb_en.jpg`, que va en el mismo commit.
6. **Doblaje a inglés y latino (obligatorio):** sigue DOBLAJE.md con `gl_<tema>` (ejemplo: `doblajes/L1_bancorio.py`).
7. Commit y push de vídeo, miniatura, `<NAME>_voz.json`, srt, capítulos y código. Item en la oficina con `formato:"largo"`, `thumbUrl` y `srtUrl`.

Descripción del vídeo: gancho + qué está documentado y qué es leyenda + fuentes con enlace + #historia #robos #shorts.
Subida: YouTube Studio en el PC del dueño (como CUERPO EN JAQUE), siempre con su OK en la oficina (channel "canal4").
Perfil y banner: `marca/` (se regeneran con `produccion/marca_golpe.py`).
