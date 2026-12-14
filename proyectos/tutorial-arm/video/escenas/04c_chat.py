# 04c · El Empleado IA atiende por WhatsApp. iPhone en primer plano (ilustrativo, a la izquierda) con el chat de una interesada
# ficticia; en el Mac, a pantalla completa, la Bandeja real del panel (captura al 125 %, reloj fijado a las 8:05 p. m.) con
# la misma conversación: cada mensaje aparece en los dos a la vez. Luego el celular sale y queda el lead con toda la conversación.
from v3 import *  # noqa: F403
from telefono import *  # noqa: F403
T = "04c_chat"
DUR = voz(T, 0)
PAG = (img("bt", "v3a_bandeja_top") + img("bb", "v3a_bandeja")
       + '<div id="cov" style="position:absolute;left:772px;width:752px;top:325px;height:329px;background:rgb(246,248,251)"></div>'
       # vista previa y hora de la fila de Valentina en la lista: siguen al último mensaje (la captura trae el final)
       + '<div id="pv" class="pv">' + "".join(f'<span id="pv{i}"{" style=display:none" if i > 1 else ""}>{t}</span>' for i, t in enumerate([
           "", "Hola 👋 Vi el apartamento para estrenar en Laureles. ¿Sigue disponible?",
           "<i>✓✓</i> ¡Hola Valentina! Soy el asistente de Andina Propiedades. Sí, sigue disponible 😊",
           "<i>✓✓</i> *Apartamento en Laureles para estrenar* — $620.000.000 · 2 habitaciones",
           "¡Me encanta! ¿Puedo verlo el sábado?"]) if i) + '</div>'
       + '<div id="pt" class="pt">8:03 p. m.</div>'
       + hl3("h-row", 330, 276, 422, 80) + hl3("h-chat", 778, 106, 748, 552))
MSG = ('<div class="ch-day" id="dy">Hoy</div>'
       + burbuja("b1", "out", "Hola 👋 Vi el apartamento para estrenar en Laureles. ¿Sigue disponible?", "8:03 p. m.", True)
       + '<div class="ch-typ" id="ty1"><i></i><i></i><i></i></div>'
       + burbuja("b2", "in", "¡Hola Valentina! Soy el asistente de Andina Propiedades. Sí, sigue disponible 😊", "8:03 p. m.")
       + burbuja("b3", "in", "<b>Apartamento en Laureles para estrenar</b> — $620.000.000 · 2 habitaciones, 2 baños, 72 m², estrato 5. "
                 "Proyecto nuevo con acabados de lujo, coworking y terraza común. ¿Te envío las fotos o agendamos una visita?", "8:03 p. m.")
       + burbuja("b4", "out", "¡Me encanta! ¿Puedo verlo el sábado?", "8:04 p. m.", True)
       + '<div class="ch-typ" id="ty2"><i></i><i></i><i></i></div>'
       + burbuja("b5", "in", "Claro. El sábado tengo disponible a las 10:00 a. m. o a las 3:00 p. m. ¿Cuál te queda mejor?", "8:04 p. m."))
# perfil sin foto (la identidad por defecto del repo, antes de personalizar): silueta gris de WhatsApp
AV = ('<svg viewBox="0 0 38 38" style="width:38px;height:38px;border-radius:50%;display:block"><rect width="38" height="38" fill="#dfe5e7"/>'
      '<circle cx="19" cy="15" r="7" fill="#fff"/><path d="M5 36c2-8 8-12 14-12s12 4 14 12z" fill="#fff"/></svg>')
PH = telefono("ph", wa_chat("cw", "Andina Propiedades", AV, MSG, "est"), "8:03", 60, 70)
CSS = CSS_PH + """
.ph { transform: scale(1.1); transform-origin: 0 0; z-index: 60; }
#b1, #b2, #b3, #b4, #b5, #ty1, #ty2 { display: none; }
.pv { position:absolute; left:404px; top:315px; width:344px; height:24px; padding-left:6px; box-sizing:border-box; background:rgb(234,238,244); overflow:hidden;
      font: 400 16.2px Inter, var(--ui); color: rgb(100,108,122); line-height:20px; }
.pv span { display:block; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.pv i { font-style:normal; color:#2b8ac9; letter-spacing:-.18em; margin-right:.35em; }
.pt { position:absolute; left:654px; top:290px; width:86px; height:20px; background:rgb(234,238,244); text-align:right;
      font: 400 15.5px Inter, var(--ui); color: rgb(100,108,122); line-height:20px; }
"""
cuerpo = escena("s", 0, DUR, mac_safari("localhost", PAG, "8:03 p. m.") + PH)
escribir_v3("04c_chat", T, cuerpo, css=CSS)
