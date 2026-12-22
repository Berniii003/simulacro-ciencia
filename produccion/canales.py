"""Marca de cada canal: úsala en los módulos de escenas (from canales import CANALES; C = CANALES["simulacro"]).
VOICE: voz de RESPALDO de cada canal, distinta en todos. La normal es la natural de voz_humana.py (voces_ref/<canal>.flac); voz.py decide. GOLPE MAESTRO usa «supertonic:5» desde voz_golpe.py."""
CANALES = {
    "simulacro": dict(PREFIX="SIMULACRO", LABEL="SIMULACRO", ACCENT=(255, 176, 32), SUB=(63, 211, 230),
                      ENDCARD="SUSCRÍBETE: CADA SEMANA CAEMOS EN UN SITIO NUEVO", VOICE="em_santa",
                      upload="vidiq", categoryId=28),
    "cuerpo": dict(PREFIX="CUERPO", LABEL="CUERPO EN JAQUE", ACCENT=(235, 52, 64), SUB=(255, 255, 255),
                   ENDCARD="SUSCRÍBETE: TU CUERPO TIENE MÁS LÍMITES DE LOS QUE CREES", VOICE="ef_dora",
                   upload="studio", categoryId=28,
                   aviso="Divulgación con fuentes; no es consejo médico."),
    "billete": dict(PREFIX="BILLETE", LABEL="BILLETE SOLO IDA", ACCENT=(232, 196, 120), SUB=(200, 60, 40),
                    ENDCARD="SUSCRÍBETE: EL PRÓXIMO VIAJE TAMPOCO TIENE VUELTA", VOICE="supertonic:6",
                    upload="windsor", categoryId=27),
}
