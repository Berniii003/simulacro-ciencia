# Originalidad y monetización (OBLIGATORIO en los 4 canales)

YouTube no castiga usar IA. Deja fuera de la monetización a los canales que parecen hechos en serie, y mira el canal entero: tema principal, vídeos más vistos, vídeos más nuevos, títulos, miniaturas y descripción. Una sanción puede alcanzar a los demás canales del dueño.
Norma oficial: https://support.google.com/youtube/answer/1311392 · Etiqueta de IA: https://support.google.com/youtube/answer/14328491 (revisadas el 22/12/2026).

## 1. Que ningún vídeo sea intercambiable con otro
Antes de escribir, lee los 5 últimos guiones del mismo canal en `produccion/guiones.py`. El nuevo tiene que diferenciarse en al menos 3 de estos 5 puntos:
- **Arranque:** pregunta, escena en marcha, dato imposible, objeto, personaje. No más de 2 vídeos seguidos con el mismo tipo. La fórmula del canal («¿Y si…?», «¿Sobrevivirías…?») puede quedarse en el título aunque la primera frase sea otra. Esto manda sobre AGENTS.md, LARGOS.md, GOLPE.md y las tareas cuando piden que la primera frase sea siempre la pregunta.
- **Estructura:** cuenta atrás, minuto a minuto, comparación, misterio que se resuelve, mito desmontado, caso real de una persona.
- **Desenlace:** no siempre «mueres» o «casi nadie sobrevive».
- **Imagen:** composición, escenario y paleta propios. No reutilices una escena entera de otro vídeo.
- **Cierre:** ninguna frase de despedida repetida de otro guion.

Comprueba el guion con `python3 produccion/originalidad.py CLAVE`. Si dice REVISAR, reescribe esas frases antes de grabar la voz.

**Voz:** cada canal tiene la suya, fija y distinta (la eligió el dueño): SIMULACRO, CUERPO EN JAQUE y BILLETE SOLO IDA hablan con la voz natural de `voz_humana.py` (timbres en `produccion/voces_ref/`), que `voz.py` usa sola, Golpe Maestro usa `voz_golpe.py`. No las cambies ni las compartas entre canales.

## 2. Que se note un criterio propio
Cada guion lleva al menos dos de estas aportaciones, y no solo datos enlazados:
- un cálculo o una comparación hechos para este vídeo (se explica cómo en la descripción);
- una conclusión u opinión razonada («lo que de verdad te mataría no es X, es Y, porque…»);
- dos fuentes que se contradicen y por qué nos fiamos de una;
- un mito extendido desmontado con su fuente;
- lo que no se sabe todavía, dicho claramente.
No leas ni parafrasees un artículo de principio a fin: mínimo dos fuentes, y las palabras son nuestras.
En el `detail` del item de la oficina añade: «Aporta: <las dos aportaciones en una línea>».

## 3. Prohibido
- Personajes o avatares de IA que se presenten como médico, abogado, asesor financiero o experto. En CUERPO EN JAQUE habla un narrador que cita fuentes: nunca «como médico», ni diagnósticos, ni tratamientos.
- Drama inventado para manipular: desastres falsos, animales o niños sufriendo, tragedias sin contexto. Una tragedia real se cuenta con respeto y fuentes.
- Imitar la voz o la cara de una persona real.
- Clips, dibujos, textos o música de otros.
- Pases de imágenes fijas o texto en movimiento sin narración que aporte algo.

## 4. Etiqueta de contenido alterado o sintético
- Dibujo animado, mapas y esquemas que nadie confundiría con la realidad: no hace falta («No»).
- Imagen, vídeo o voz realista de una persona, un lugar o un hecho real, generada o alterada con IA: obligatorio marcar «Sí».
- Las tareas automáticas no usan material realista. Si un vídeo lo lleva, ponlo al principio del `detail` del item: «⚠ LLEVA IA REALISTA: marcar Sí en Contenido alterado», y deja el item en state "revisar".
- Ante la duda, se marca. Etiquetar no quita alcance ni ingresos; ocultarlo repetidamente puede costar la expulsión del programa de socios.

## 5. Calidad antes que cantidad
Si un guion no cumple los puntos 1 y 2, ese día no se produce el vídeo: deja la idea "aprobado" y explica en la oficina qué le falta. Un hueco en el calendario es mejor que un vídeo de relleno.
