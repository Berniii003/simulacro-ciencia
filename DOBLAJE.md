# Doblaje a inglés y español latino (los 4 canales, largos y Shorts)

**Norma fija del dueño (23/12/2026): todos los vídeos de los 4 canales llevan inglés y español latino en audio, subtítulos, título y descripción, y los largos también en la miniatura. Un vídeo no está terminado hasta que esos archivos están en el repositorio.** Las miniaturas traducidas se hacen como dice ESTILO.md («Miniatura en inglés y latino»). La herramienta es gratuita: no gastes créditos de vidIQ ni uses voces de pago.

## Al terminar el render de un vídeo
1. Crea `produccion/doblajes/<NAME>.py` (ejemplo: `L2_titanic.py` para largos, `C1_rayo.py` para Shorts):
   - `TITULO = dict(en=…, la=…)`: máximo 100 caracteres cada uno. En los Shorts, acaba en `#shorts`.
   - `DESC = dict(en=…)`: descripción traducida, con las mismas fuentes y capítulos. `la` es opcional: si falta, se usa la original.
   - `EN`: una línea por frase del guion, en el mismo orden y con el mismo número de líneas. Inglés natural y hablado, no literal, y tan corto como el original. Números y años escritos como se dicen («nineteen twelve»).
   - `LA = {nº de frase: texto}`: solo las frases que cambian en Latinoamérica (vosotros → ustedes, coger → tomar, coche → auto, billete → boleto…). El seseo se aplica solo en la voz: escribe con ortografía normal.
2. `cd produccion && python3 doblaje.py <módulo de escenas>` (`lg_…`, `sh_…`, `g_…` o `gl_…`). Necesita `<NAME>_voz.json`; en Golpe Maestro, también el `.wav` de `voz_golpe.py` de esa misma sesión.
   - Si avisa «no cabe (acórtala)», acorta esa frase y repite.
   - Tarda unos 10 minutos en un largo y 1 o 2 en un Short: lánzalo en segundo plano.
3. Commit y push de `doblajes/<NAME>*` (dos `.m4a`, dos `.srt`, `_meta.json` y el `.py`).

Las voces de los doblajes están en `VOCES`, dentro de `doblaje.py`: no las cambies. Desde el 22/12/2026 el español de SIMULACRO, CUERPO EN JAQUE y BILLETE SOLO IDA usa la voz natural (`voz_humana.py`); los doblajes siguen con las de antes hasta que el dueño decida.
El texto que ya está dibujado dentro del vídeo se queda en español: YouTube cambia el audio, no la imagen.

## Vídeos antiguos sin mezcla por separado
`python3 doblaje_viejo.py VIDEO GUION.json CANAL SALIDA` quita la voz del original y pone la latina. No lances más de dos a la vez (memoria). Hechos así: `SIM01_jupiter`, `SIM02_sol`, `SIM03_neutrones` y `T1_temporada` (`_la`). `SIM06_venus_la` ya existía.

**Shorts antiguos de SIMULACRO (cortes de los largos, sin escenas).** No hay que transcribirlos: el texto y los tiempos salen del `.srt` del largo. Crea `doblajes/guiones_viejos/<NOMBRE>.json` con `[inicio, fin, latino, inglés]` por frase, restando el segundo del largo en que empieza el corte, y lanza el mismo `doblaje_viejo.py`: hace los dos idiomas. **Todos** acaban con la voz de sistema («Simulación guardada. Suscríbete para la siguiente caída.»), 5 segundos antes del final: va siempre como última frase, aunque Whisper no la oiga. Hechos los 23 que hay: `doblajes/SHORT_*` (J y S = Júpiter y Sol, V05 = TON 618, V06 = Venus). Los de Júpiter y Sol llevan `_meta.json`; en los de TON 618 y Venus, traduce el título que tengan en YouTube. Faltan los de SIM 03 y SIM 04: sus vídeos no están en las carpetas del PC que hemos podido ver. `T1_temporada_en.srt` y `_pt.srt` son los subtítulos de la temporada, que en YouTube no los tiene.

## Subir las pistas a YouTube Studio
Hace falta el PC del dueño encendido y su permiso: la carga de archivos se hace con un script en la página, y sin su visto bueno no se hace.
1. Abre `https://studio.youtube.com/video/<ID>/translations` en el canal correcto. El idioma del vídeo debe ser «Español (España)».
2. «Añadir idioma» → «Español (Latinoamérica)» o «Inglés». Rellena título y descripción con `_meta.json`, después «Audio» (`.m4a`) y «Publicar», y «Subtítulos manuales» → «Subir archivo» → «Con tiempos» (`.srt`) y «Publicar». Si pregunta, «Guardar cambios».
3. Recarga y comprueba que la fila dice «Publicados» en título y descripción, «1 publicado» en subtítulos y que el audio pasa de «Procesando…» a publicado.
- La descripción no puede llevar `<` ni `>`: Studio no la guarda y no avisa.
- Si el vídeo no tiene idioma, elige «Español (España)» y desmarca la casilla que lo pone por defecto en el canal.
- Si el título del vídeo ha cambiado después de doblarlo, traduce el nuevo: no uses el de `_meta.json`.
- No cierres ni cambies de página hasta que se cierre el diálogo del audio. Si se corta, la fila acaba en «No se ha podido procesar»: quita esa pista y súbela otra vez.

El script es `produccion/herramientas/subir_pistas_studio.js` (instrucciones arriba del archivo). Pégalo entero en la página: Studio no deja cargarlo como texto. Con el panel del navegador oculto, los diálogos solo avanzan si haces una captura cada 5 segundos.

### Canales sin audio en otros idiomas
A 22 de diciembre de 2026 solo SIMULACRO tiene la columna «Audio». CUERPO EN JAQUE, BILLETE SOLO IDA y GOLPE MAESTRO muestran «Subtítulos del vídeo»: ahí solo caben títulos y subtítulos (`solotexto(...)`). En CUERPO EN JAQUE y BILLETE están sin activar las funciones intermedias y avanzadas (Configuración > Canal > Acceso a funciones), y las tiene que activar el dueño. Cuando lo haga, sube los `.m4a` de `doblajes/`, que ya están hechos.

### Miniatura por idioma
Solo en los largos y, a 22 de diciembre de 2026, solo en SIMULACRO: columna «Miniatura» de la misma página «Idiomas». Sube `…_thumb_en.jpg` en la fila «Inglés» y `…_thumb_la.jpg` en «Español (Latinoamérica)» si existe; si no existe, se deja vacía y YouTube enseña la española. En los otros tres canales aparecerá cuando el dueño active las funciones avanzadas.
