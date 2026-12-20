"""Marca de cada canal: úsala en los módulos de escenas (from canales import CANALES; C = CANALES["simulacro"])."""
CANALES = {
    "simulacro": dict(PREFIX="SIMULACRO", LABEL="SIMULACRO", ACCENT=(255, 176, 32), SUB=(63, 211, 230),
                      ENDCARD="SUSCRÍBETE: CADA SEMANA CAEMOS EN UN SITIO NUEVO", VOICE="em_santa",
                      upload="vidiq", categoryId=28),
    "cuerpo": dict(PREFIX="CUERPO", LABEL="CUERPO EN JAQUE", ACCENT=(235, 52, 64), SUB=(255, 255, 255),
                   ENDCARD="SUSCRÍBETE: TU CUERPO TIENE MÁS LÍMITES DE LOS QUE CREES", VOICE="em_santa",
                   upload="studio", categoryId=28,
                   aviso="Divulgación con fuentes; no es consejo médico."),
    "billete": dict(PREFIX="BILLETE", LABEL="BILLETE SOLO IDA", ACCENT=(232, 196, 120), SUB=(200, 60, 40),
                    ENDCARD="SUSCRÍBETE: EL PRÓXIMO VIAJE TAMPOCO TIENE VUELTA", VOICE="em_santa",
                    upload="windsor", categoryId=27),
}
