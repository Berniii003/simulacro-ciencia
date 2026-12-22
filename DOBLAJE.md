# Doblaje a inglés y español latino (los 4 canales, largos y Shorts)

El dueño quiere que todos los vídeos lleven, como mínimo, inglés y español latino. La herramienta es gratuita: no gastes créditos de vidIQ ni uses voces de pago.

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

La voz latina de cada canal es la misma que la española. No la cambies: está en `VOCES`, dentro de `doblaje.py`. Si cambia la de `canales.py`, cambia también esta.
El texto que ya está dibujado dentro del vídeo se queda en español: YouTube cambia el audio, no la imagen.
