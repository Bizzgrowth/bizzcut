# Conversaciones (ficticias) tal como quedaron en el Chatwoot local de Vega & Andrade: lo que escribe el cliente y lo
# que responde Inés (textos con la voz configurada en scripts/ia-vega.mjs: precio y duración de la consulta, franjas
# libres reales del miércoles 16 de /interno/agente/agenda-ia/franjas, pedirAbono, graciasComprobante, alPasarAPersona,
# y la etapa y próxima fecha reales de la ficha de Marta Lucía).
import json, os
_T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../herramientas/textos_chat.json"), encoding="utf-8"))
_neg = lambda s, *xs: [s := s.replace(x, f"<b>{x}</b>") for x in xs][-1] if xs else s
SB = [t for _, t in _T["sebastian"]]
M2 = _neg(SB[1], "$150.000", "45 minutos")
M4 = _neg(SB[3], "9:00 a. m.", "12:00 m.", "1:00 p. m.")
M6 = _neg(SB[5], "($150.000)", "612-458903-27")
FOTO = '<img class="wa-foto" src="assets/comprobante.png" alt=""/>'
SEBASTIAN = [("s1", "out", SB[0], "23:02"), ("s2", "in", M2, "23:02"), ("s3", "out", SB[2], "23:03"),
             ("s4", "in", M4, "23:03"), ("s5", "out", SB[4], "23:04"), ("s6", "in", M6, "23:05"),
             ("s7", "in", SB[6], "23:05"), ("s8", "out", FOTO, "23:06"), ("s9", "in", SB[8], "23:06")]
MT = [t for _, t in _T["marta"]]
MARTA = [("t1", "out", MT[0], "23:14"), ("t2", "in", _neg(MT[1], "Demanda radicada", "jueves 17 de diciembre a las 9:00 a. m."), "23:14"),
         ("t3", "out", MT[2], "23:15"), ("t4", "in", MT[3], "23:15")]
