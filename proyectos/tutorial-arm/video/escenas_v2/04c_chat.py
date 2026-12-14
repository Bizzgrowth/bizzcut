# 04c · El Empleado IA atiende por WhatsApp. Celular (ilustrativo): chat de una interesada ficticia con la inmobiliaria,
# con los mensajes que la demo tiene en su bandeja (inmueble real del seed: PROP-00010, Laureles). Mac (captura real):
# el lead aparece en Leads y la conversación completa en la Bandeja.
from comun import *  # noqa: F403
from telefono import *  # noqa: F403
T, OFF = "04c_chat", 0
DUR = voz(T, OFF)
PAG = (shot("l1", "wa_leads.png", extra='<div id="cov" style="position:absolute;left:286px;top:395px;width:395px;height:184px;background:#f8fafd;z-index:2"></div>'
            '<div id="card" style="position:absolute;left:288px;top:397px;width:391px;height:180px;overflow:hidden;border-radius:12px;z-index:3">'
            '<img src="capturas/wa_leads.png" style="position:absolute;left:-288px;top:-397px;width:1536px"/></div>')
       + shot("l2", "wa_bandeja.png"))
MAC = pantalla("cam", menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora="8:04 p. m.")
               + f'<div class="app">{safari("sf", "localhost", PAG, favicon=FAV_ARM, tinte="#f9fafb")}</div>')
MSG = ('<div class="ch-day" id="dy">Hoy</div>'
       + burbuja("b1", "out", "Hola 👋 Vi el apartamento para estrenar en Laureles. ¿Sigue disponible?", "8:03 p. m.", True)
       + '<div class="ch-typ" id="ty1"><i></i><i></i><i></i></div>'
       + burbuja("b2", "in", "¡Hola Valentina! Soy el asistente de Ceiba Propiedades. Sí, sigue disponible 😊", "8:03 p. m.")
       + burbuja("b3", "in", "<b>Apartamento en Laureles para estrenar</b> — $620.000.000 · 2 habitaciones, 2 baños, 72 m², estrato 5. "
                 "Proyecto nuevo con acabados de lujo, coworking y terraza común. ¿Te envío las fotos o agendamos una visita?", "8:03 p. m.")
       + burbuja("b4", "out", "¡Me encanta! ¿Puedo verlo el sábado?", "8:04 p. m.", True)
       + '<div class="ch-typ" id="ty2"><i></i><i></i><i></i></div>'
       + burbuja("b5", "in", "Claro. El sábado tengo disponible a las 10:00 a. m. o a las 3:00 p. m. ¿Cuál te queda mejor?", "8:04 p. m."))
AV = '<img src="assets/arm-isotipo-color.svg" alt=""/>'
PH = telefono("ph", wa_chat("cw", "Ceiba Propiedades", AV, MSG, "est"), "8:03", 1440, 158)
CSS = CSS_PH + """
#macw { position:absolute; left:70px; top:158px; width:1267px; height:713px; border-radius:16px; overflow:hidden;
        box-shadow: 0 30px 80px rgba(60,45,30,.22), 0 0 0 1px rgba(0,0,0,.08); }
#macin { width:1920px; height:1080px; transform: scale(.66); transform-origin: 0 0; }
#b1, #b2, #b3, #b4, #b5, #ty1, #ty2 { display: none; }
#card { box-shadow: 0 0 0 0 rgba(217,101,59,0); }
#l2 { z-index: 6; }
"""
cuerpo = escena("s", 0, DUR,
    f'<div class="ph-lbl" style="left:72px;top:108px">Tu panel</div><div class="ph-lbl" style="left:1446px;top:108px">El celular de tu cliente</div>'
    f'<div id="macw"><div id="macin">{MAC}</div></div>{PH}', grafica=True)
escribir_escena("04c_chat", T, OFF, cuerpo, css=CSS)
