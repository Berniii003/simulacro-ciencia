# GOLPE MAESTRO (@golpemaestrotv): Shorts de robos reales

**Lee también ORIGINALIDAD.md y cúmplelo: es lo que mantiene los canales monetizables. Si choca con este documento, manda ORIGINALIDAD.md.**

Canal de robos reales. Dos productos:
- **Largos** (serie documental neo-noir en Blender): los hace el dueño en su PC. Las tareas automáticas NO los tocan.
- **Shorts** (este documento): 1 al día, 60–68 s, caricatura 2D. Empujan hacia los largos.

Reglas del dueño: todo gratuito (nada de voces ni vídeo de pago) y voz distinta de la de los otros canales (`voz_golpe.py`; nunca `voz.py`).

## Estilo
Referencia: Shorts tipo «Comandante Porqué». Copiamos el formato, nunca sus dibujos, textos ni personajes.
- Caricatura plana: cabezones de trazo negro grueso, gestos exagerados, colores vintage apagados. Paleta en `golpe.py`.
- Mapas reales con flechas y fichas como puente entre escenas. Onomatopeyas, rótulos de fecha o nombre, sellos y bocadillos.
- Un plano nuevo cada 1–2,5 s (32–38 por Short), siempre clavado a una palabra del guion. Efecto de sonido en cada corte.
- Subtítulos automáticos de 1–3 palabras; las palabras de CLAVE salen en rojo o amarillo.
- La mascota del canal es «El Maestro» (`ladron`): antifaz y bombín con cinta dorada.

## Guion (cumple también RETENCION.md)
1. **Gancho:** «¿Por qué…?» chocante, en ≤ 14 palabras, con una imagen absurda en el primer fotograma.
2. **Escalada** en orden cronológico, 3 o 4 golpes cómicos, un dato por frase.
3. **Giro** al 45 %: «Pero…» (escena GIRO: la música se corta y vuelve más fuerte).
4. **Cómo cayeron** (o por qué no) y **la ironía histórica real**.
5. **Bucle:** la última frase empalma con la primera, y el último plano repite el primero. Sin tarjeta final.
- 15–17 frases. Narrador en tercera persona. Cada dato con dos fuentes fiables; lo que sea leyenda o versión de parte se dice («se cuenta que…»).
- Nada de violencia gráfica, ni instrucciones útiles para robar, ni burla de víctimas. A personas vivas no condenadas no se las nombra como culpables. Las personas reales son caricaturas genéricas, no retratos.
- Los casos de los largos (Gardner 1990, México 1985) solo como Short-gancho que invite al largo.

## Pasos
1. `bash setup.sh; export MODELS=$HOME/models`
2. Guion en `produccion/guiones.py` como `MONALISA`: `name` "G<n>_<tema>", `lines` [(escena, frase[, pausa en s])], `titles_yt`. Deja 0,4–0,55 s de pausa tras las palabras que llevan sello o susto.
3. `cd produccion && python3 voz_golpe.py CLAVE` (60–68 s).
4. `produccion/g_<tema>.py` copiando la estructura de `g_monalisa.py`: NAME, GIRO, CLAVE y PLANOS. Dibujos con `golpe.py` (`toon`, `ladron`, `mapa`, `flecha`, `boom`, `stamp`, `plate`, `bubble`, `lupa`, `huella`, `papel`, `rejas`, `coche`, `barco`, `tren`…). Añade a `golpe.py` los objetos nuevos que puedan servir otra vez. No recicles escenas enteras de otro Short.
   - Lo importante entre y=250 y y=1250. Subtítulos en 1345. Nada relevante por debajo de 1560. Los rótulos no tapan caras.
5. `python3 short_golpe.py g_<tema> cortes` (ningún plano < 0,55 s) y `python3 short_golpe.py g_<tema> stills` → mira `/tmp/<NAME>_sheet*.jpg` y corrige.
6. `python3 short_golpe.py g_<tema>` → `videos/GOLPE_<NAME>.mp4` (~1 min de render).
7. **Doblaje a inglés y latino (obligatorio):** sigue DOBLAJE.md y súbelo en el mismo commit.
8. Commit y push a `main`. URL: `https://raw.githubusercontent.com/Berniii003/simulacro-ciencia/main/videos/GOLPE_<NAME>.mp4`

Descripción del vídeo: gancho + qué está documentado y qué es leyenda + fuentes con enlace + #historia #robos #shorts.
Subida: YouTube Studio en el PC del dueño (como CUERPO EN JAQUE), siempre con su OK en la oficina (channel "canal4").
Perfil y banner: `marca/` (se regeneran con `produccion/marca_golpe.py`).
