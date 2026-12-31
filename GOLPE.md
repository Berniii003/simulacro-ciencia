# GOLPE MAESTRO (@golpemaestrotv): Shorts y largos de robos reales

**SHORTS: estética CLÁSICA, la de los ya publicados (G1 Mona Lisa y G2 Códice). El dueño, 23/12/2026: «de golpe maestro me gusta la estética de los shorts que están publicados, no me la cambies».** En los Shorts de este canal no se usa ESTILO.md ni nada de `vivo*.py`: manda la sección «Estética de los Shorts», también sobre la tarea que te ha llamado.

**LARGOS y miniaturas: siguen ESTILO.md (estilo VIVO); léelo entero antes de dibujarlos.**

**Lee también ORIGINALIDAD.md y cúmplelo: es lo que mantiene los canales monetizables. Si choca con este documento, manda ORIGINALIDAD.md.**

**Antes de elegir idea y escribir el título lee FORMULA.md y cúmplelo: decide el tema, el ángulo, el orden de las ideas, el título, la imagen de entrada y la razón para suscribirse.**

Canal de robos reales. Tres productos:
- **Serie en Blender** (documental neo-noir): la hace el dueño en su PC. Las tareas automáticas NO la tocan, y sus casos (Gardner 1990, México 1985) quedan reservados para ella.
- **Largos en caricatura** (sección «Largos» de este documento): 1 a la semana, domingo 21:00 (OBJETIVOS.md), 8–10 min, horizontal, estilo VIVO (ESTILO.md) y misma voz que los Shorts.
- **Shorts**: 1 al día, 60–68 s, caricatura 2D clásica. Empujan hacia los largos.

Reglas del dueño: todo gratuito (nada de voces ni vídeo de pago) y voz distinta de la de los otros canales (`voz_golpe.py`; nunca `voz.py`).

## Estética de los Shorts (clásica, no se cambia)
Ejemplos buenos: `g_monalisa.py` y `g_codice.py`, con sus vídeos `videos/GOLPE_G1_monalisa.mp4` y `videos/GOLPE_G2_codice.mp4`. `g_fortaleza.py` y `g_abuelos.py` están en estilo VIVO: NO los copies.
Referencia: Shorts tipo «Comandante Porqué». Copiamos el formato, nunca sus dibujos, textos ni personajes.
- Caricatura plana: cabezones de trazo negro grueso, gestos exagerados, colores vintage apagados, fondos sencillos y textura de papel. Paleta y dibujos en `golpe.py`. Sin `VIVO = True` y sin importar `vivo.py` ni `vivo_fondos.py`: nada de volumen, brillos ni colores saturados.
- Mapas reales con flechas y fichas como puente entre escenas. Onomatopeyas, rótulos de fecha o nombre, sellos y bocadillos.
- Un plano nuevo cada 1–2,5 s (32–38 por Short), siempre clavado a una palabra del guion. Efecto de sonido en cada corte.
- Subtítulos automáticos de 1–3 palabras; las palabras de CLAVE salen en rojo o amarillo.
- La mascota del canal es «El Maestro»: en los Shorts, `ladron` de `golpe.py` (antifaz y bombín con cinta dorada); en los largos, `maestro` de `vivo.py`.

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
4. `produccion/g_<tema>.py` copiando la estructura de `g_monalisa.py`: `from golpe import *`, NAME, GIRO, CLAVE y PLANOS, sin `VIVO`. Dibujos con `golpe.py` (`toon`, `ladron`, `room`, `rays`, `mapa`, `flecha`, `boom`, `stamp`, `plate`, `bubble`, `lupa`, `huella`, `papel`, `rejas`, `coche`, `barco`, `tren`…). Añade a `golpe.py` los objetos nuevos que puedan servir otra vez, con el mismo trazo. No recicles escenas enteras de otro Short.
   - Lo importante entre y=250 y y=1250. Subtítulos en 1345. Nada relevante por debajo de 1560. Los rótulos no tapan caras.
5. `python3 short_golpe.py g_<tema> cortes` (ningún plano < 0,55 s) y `python3 short_golpe.py g_<tema> stills` → mira `/tmp/<NAME>_sheet*.jpg` y corrige. Compáralas con un fotograma de `GOLPE_G2_codice.mp4`: tienen que parecer del mismo vídeo.
6. `python3 short_golpe.py g_<tema>` → `videos/GOLPE_<NAME>.mp4` (~1 min de render).
7. **Doblaje a inglés y latino (obligatorio):** sigue DOBLAJE.md y súbelo en el mismo commit.
8. Commit y push a `main`. URL: `https://raw.githubusercontent.com/Berniii003/simulacro-ciencia/main/videos/GOLPE_<NAME>.mp4`

## Largos (domingo 21:00, 1920×1080, 8–10 min)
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
   **El canal no puede subir miniatura propia** (sin verificar por teléfono y sin fecha: no se le pide más al dueño). YouTube la saca del vídeo: mira un fotograma por segundo y premia los que tienen un sujeto claro, centrado, nítido y bien encuadrado, según lo que contó Google en 2015 (https://research.google/blog/improving-youtube-video-thumbnails-with-deep-neural-nets/). Por eso, cada largo lleva **de 4 a 6 «planos portada»** repartidos por todo el vídeo, no solo al principio:
   - Dura cada uno al menos 3 s y la composición se queda quieta 2 s, sin fundidos ni sacudidas en ese rato.
   - Un solo personaje u objeto grande y centrado, con cara visible y gesto claro, contraste fuerte y fondo limpio. Como mucho una cifra o 2 palabras enormes.
   - Es una escena real de la historia y cuadra con la voz: nada de insertar la miniatura como cartel. No destripan el final.
   - Mira cada uno a 320×180. Si no se entiende en un segundo, se redibuja.
   - En el detail del item escribe «Miniatura automática: elegir la que se parezca a <plano> (min m:ss)».
   No es seguro que YouTube coja uno de esos planos, solo más probable. La miniatura del paso 5 se sigue haciendo, por si el canal se verifica algún día.
6. **Doblaje a inglés y latino (obligatorio):** sigue DOBLAJE.md con `gl_<tema>` (ejemplo: `doblajes/L1_bancorio.py`).
7. Commit y push de vídeo, miniatura, `<NAME>_voz.json`, srt, capítulos y código. Item en la oficina con `formato:"largo"`, `thumbUrl` y `srtUrl`.

Descripción del vídeo: gancho + qué está documentado y qué es leyenda + fuentes con enlace + #historia #robos #shorts.
Subida: YouTube Studio en el PC del dueño (como CUERPO EN JAQUE), siempre con su OK en la oficina (channel "canal4").
Perfil y banner: `marca/` (se regeneran con `produccion/marca_golpe.py`).


## G3 y G4 en estética clásica (23/12)
Por la norma de Miquel sobre la estética de los Shorts, `g_fortaleza_clasico.py` y `g_abuelos_clasico.py` redibujan los dos episodios con el mismo guion, cortes y audio. Salen en `videos/GOLPE_G3_fortaleza_clasico.mp4` y `videos/GOLPE_G4_abuelos_clasico.mp4`; las versiones VIVO se conservan sin `_clasico`. Miquel dijo que sí el 23/12 y están programadas en YouTube: Fortaleza `yohI_G14mhs` (24 dic 17:00) y jubilados `W4nPBS30IpA` (25 dic 17:00). Los VIVO (`WnOMDkLp_XE` y `ARAhjD3yTL8`) quedan en privado, sin borrar. En `short_golpe.py`, `SALIDA` cambia el nombre del vídeo y `AUDIO` copia la mezcla de otro ya montado. Usar estos dos módulos como modelo de robos modernos.

## Cambiar solo el final de un Short ya montado (31/12)
Si cambia el orden de publicación y un Short anuncia como próximo un caso que ya salió: añade `CLAVE_V2 = _final(CLAVE, "frase nueva")` al final de `guiones.py`, crea `g_<tema>_v2.py` (ejemplo: `g_limon_v2.py`) y usa `final_nuevo.py`, que explica sus pasos arriba. El vídeo anterior al final se copia sin recomprimir y el original no se toca. G6, G7 y G9 tienen su `_v2`; no sustituyen a los aprobados hasta que Miquel lo diga.
