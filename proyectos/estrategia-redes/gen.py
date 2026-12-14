import html, subprocess, os
F="file:///home/dikay/Documentos/bizzcut/challenge/kit/recursos/fonts/"
CSS="""
@font-face{font-family:J;font-weight:400;src:url(%sjakarta-400.woff2)}
@font-face{font-family:J;font-weight:600;src:url(%sjakarta-600.woff2)}
@font-face{font-family:J;font-weight:800;src:url(%sjakarta-800.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;background:#f6f3ec;font-family:J,sans-serif;color:#1e2229;padding:64px 70px;position:relative;overflow:hidden}
.top{display:flex;align-items:center;gap:22px}
.ico{width:84px;height:84px;border-radius:24px;background:var(--c);color:#fff;font-weight:800;font-size:44px;display:flex;align-items:center;justify-content:center}
h1{font-size:62px;font-weight:800;letter-spacing:-1px;line-height:1}
.chip{margin-left:auto;background:#e9ebff;color:#5a63e8;font-weight:800;font-size:26px;padding:12px 24px;border-radius:40px}
.sub{font-size:30px;font-weight:600;color:#4b525c;margin:22px 0 28px;line-height:1.3}
.bar{height:6px;background:var(--c);width:120px;border-radius:3px;margin-bottom:26px}
.sec{background:#fff;border-radius:26px;padding:22px 30px;margin-bottom:18px;border:2px solid #ebe6da}
.sec h2{font-size:24px;font-weight:800;color:#5a63e8;letter-spacing:2px;text-transform:uppercase;margin-bottom:10px}
.sec li{font-size:29px;line-height:1.3;font-weight:600;list-style:none;padding-left:26px;position:relative;margin:6px 0}
.sec li:before{content:"";position:absolute;left:0;top:14px;width:11px;height:11px;border-radius:50%%;background:var(--c)}
.cta{background:#1e2229;color:#f6f3ec;border-radius:26px;padding:22px 30px;font-size:30px;font-weight:800}
.cta small{display:block;font-size:22px;font-weight:600;color:#b9bfd9;letter-spacing:2px;margin-bottom:6px}
.foot{position:absolute;bottom:34px;left:70px;right:70px;display:flex;justify-content:space-between;font-size:22px;font-weight:600;color:#7a808a}
.foot b{color:#5a63e8}
.flow{display:flex;flex-direction:column;gap:14px}
.row{display:flex;gap:14px}
.box{flex:1;background:#fff;border:2px solid #ebe6da;border-radius:22px;padding:18px 22px;font-size:27px;font-weight:600;line-height:1.28}
.box b{display:block;font-size:22px;letter-spacing:2px;color:var(--c);text-transform:uppercase;margin-bottom:6px;font-weight:800}
.arrow{text-align:center;font-size:34px;color:#5a63e8;font-weight:800;line-height:1}
"""%(F,F,F)
def li(x): return "".join("<li>%s</li>"%html.escape(i) for i in x)
def sec(t,x): return "<div class=sec><h2>%s</h2><ul style='padding:0'>%s</ul></div>"%(t,li(x))
def page(name,color,letter,title,role,sub,secs,cta,extra=None):
    body="".join(sec(t,x) for t,x in secs)
    h="<html><meta charset=utf-8><style>%s</style><body style='--c:%s'>"%(CSS,color)
    h+="<div class=top><div class=ico>%s</div><h1>%s</h1><div class=chip>%s</div></div><div class=sub>%s</div><div class=bar></div>"%(letter,title,role,html.escape(sub))
    h+=body+"<div class=cta><small>CTA QUE FUNCIONA</small>%s</div>"%html.escape(cta)
    h+="<div class=foot><span><b>BizzGrowth</b> · estrategia de contenido</span><span>%s</span></div></body></html>"%name
    return h
P=[]
P.append(("02_telegram","#229ED9","T","Telegram","Comunidad","Canal + grupo: el hogar sin algoritmo para aprendices y compradores.",
 [("Enfoque",["Nutrir y vender productos Bizz","Tono cercano, mensajes cortos, mucho recurso"]),
  ("Contenido en volumen",["Un truco al día: captura + prompt para copiar","Resumen de clase + drop semanal (viernes)","Grupo: reto semanal con entrega"]),
  ("Cadencia / semana",["Canal: 5 mensajes (3 trucos, 1 resumen, 1 drop)","Grupo: 1 reto + moderación diaria breve"]),
  ("Dinero",["Gratis: prompts, plantillas, muestras de sonidos","Packs Bizz USD 9-29 · comunidad USD 12-19/mes","Máximo 1 oferta cada 5 mensajes"])],
 "Comenta PROMPTS y te lo mando; te sumo al canal"))
P.append(("03_whatsapp","#25D366","W","WhatsApp","Comunidad + servicios","Comunidad para dueños de negocio de LatAm: donde sí abren los mensajes.",
 [("Enfoque",["Convertir a servicios de agencia","Tono sobrio, de colega que ahorra tiempo"]),
  ("Contenido en volumen",["Automatización de la semana (audio 30-45 s)","Caso demostrativo marcado como demo","Plantilla útil + encuesta de una pregunta"]),
  ("Cadencia / semana",["3 avisos (lun, mié, vie) + 1 plantilla","Más que eso cansa y la gente sale"]),
  ("Dinero",["Gratis: checklist de qué automatizar primero","Diagnóstico de 1 h ≈ USD 30, descontable","Agente, sitio web, automatización (en COP)"])],
 "Responde DIAGNÓSTICO y lo revisamos en tu negocio"))
P.append(("04_linkedin","#0A66C2","in","LinkedIn","Confianza B2B","Para quien decide y compra servicios: criterio y casos, no relleno.",
 [("Enfoque",["Conversión B2B, tono profesional y cercano","Se premia profundidad: guardados y lectura"]),
  ("Contenido en volumen",["Documento PDF de 6-10 láminas (sale del carrusel de IG)","Texto: lo que aprendí armando un agente","Video corto con subtítulos · 10 comentarios útiles"]),
  ("Cadencia / semana",["3 publicaciones: 1 documento, 1 texto, 1 video","+ 10 comentarios en publicaciones de tu sector"]),
  ("Dinero",["Gratis: plantilla del documento","Diagnóstico ≈ USD 30 → servicios en COP","Prompts y skills USD 15-29"])],
 "Comenta CHECKLIST y te envío la plantilla"))
P.append(("05_instagram","#E1306C","IG","Instagram","Alcance + DM","Donde ya funciona el comentario con palabra clave y el DM automático.",
 [("Enfoque",["Alcance y captura por DM","Dayanne a cámara: directo, sin promesas exageradas"]),
  ("Contenido en volumen",["Serie fija «IA en 60 segundos»","Reel de resultado, de un paso y «error común»","Carrusel de pasos + stories con encuesta"]),
  ("Cadencia / semana",["4-5 reels · 2 carruseles","3-5 stories diarias"]),
  ("Dinero",["DM entrega el recurso gratis + invitación al canal","1 de cada 5 piezas vende un producto Bizz","DM = puerta del agente de IA para negocios"])],
 "Comenta AGENTE y te cuento cómo. Sin URL en pantalla"))
P.append(("06_facebook","#1877F2","f","Facebook","Alcance + confianza","Dueños de negocio locales; premia contenido original.",
 [("Enfoque",["Explicado y paso a paso, más que en IG","Contenido propio: lo reciclado pierde alcance"]),
  ("Contenido en volumen",["Reels del mismo archivo, sin marcas ajenas","Serie «3 cosas que una IA hace en tu restaurante / hotel / academia»","Clase larga de 3-8 min"]),
  ("Cadencia / semana",["4-5 reels · 2 posts con imagen · 1 clase larga"]),
  ("Dinero",["Gratis: checklist de atención al cliente","Mensajes → diagnóstico ≈ USD 30","Servicios para pymes tradicionales"])],
 "Comenta RESTAURANTE y te mando la lista"))
P.append(("07_tiktok","#fe2c55","Tk","TikTok","Alcance","Público más frío y joven: un concepto por video y gancho en la primera frase.",
 [("Enfoque",["Alcance puro: curiosos de IA y creadores","Rápido e informal, texto en pantalla como buscador"]),
  ("Contenido en volumen",["Reutilizar reels con gancho nuevo","Serie «IA que no sabías que existía»","Respuesta a comentario con video"]),
  ("Cadencia / semana",["5-7 videos; los reels de IG son la base"]),
  ("Dinero",["Entrada a Telegram → packs USD 9-29","Sonidos Bizz y prompts de entrada","Poco peso en servicios"])],
 "Comenta EDITA y te lo mando. Nunca la URL en el video"))
P.append(("08_youtube","#e62117","Sh","YouTube Shorts","Alcance + confianza","Los Shorts descubren; la clase completa retiene.",
 [("Enfoque",["Shorts de hasta 3 min; el mismo corte de los reels","Audio de la biblioteca solo hasta 1 min"]),
  ("Contenido en volumen",["Short de 30-60 s apuntando a la clase","Clase de 6-8 min con capítulos, 1 por semana","Listas por tema: Claude Code, prompts, agentes"]),
  ("Cadencia / semana",["4-5 Shorts + 1 clase completa"]),
  ("Dinero",["Recursos gratis en descripción y comentario fijado","Productos y servicios en enlaces del canal","Afiliados solo con programa oficial"])],
 "La clase completa está en el canal; comenta CLASE"))
# embudo
def box(t,x,c="#5a63e8"): return "<div class=box style='--c:%s'><b>%s</b>%s</div>"%(c,t,x)
e="<html><meta charset=utf-8><style>%s</style><body style='--c:#5a63e8'>"%CSS
e+="<div class=top><div class=ico>B</div><h1>El embudo</h1><div class=chip>Vista completa</div></div><div class=sub>De dónde entra la gente, dónde se nutre y dónde compra.</div><div class=bar></div><div class=flow>"
e+=box("1 · Alcance","TikTok · Reels · Shorts · Facebook Reels<br>Un video de la clase = 5 cortes")
e+="<div class=arrow>↓ Comenta [PALABRA]</div>"
e+=box("2 · Captura","DM o respuesta con el recurso gratis. Nunca la URL en pantalla.")
e+="<div class=arrow>↓</div>"
e+="<div class=row>"+box("Confianza","YouTube: clase completa<br>LinkedIn: criterio y casos","#0A66C2")+box("3 · Comunidad propia","Telegram: aprendices<br>WhatsApp: dueños de negocio","#229ED9")+"</div>"
e+="<div class=arrow>↓</div>"
e+="<div class=row>"+box("4 · Compra · creadores","Packs Bizz USD 9-59<br>Comunidad USD 12-19/mes")+box("4 · Compra · negocios","Diagnóstico ≈ USD 30<br>Sitio, agente, automatización")+"</div></div>"
e+="<div class=cta style='margin-top:20px'><small>REGLA</small>Entra por video corto, se captura por comentario, se nutre donde no hay algoritmo.</div>"
e+="<div class=foot><span><b>BizzGrowth</b> · estrategia de contenido</span><span>01_embudo</span></div></body></html>"
# ofertas
o="<html><meta charset=utf-8><style>%s</style><body style='--c:#5a63e8'>"%CSS
o+="<div class=top><div class=ico>$</div><h1>Regalo y venta</h1></div><div class=sub>Productos digitales solo en USD. Precios orientativos, por validar.</div><div class=bar></div>"
o+=sec("Gratis (a cambio de contacto)",["10 prompts para tu negocio · checklist de automatización","Plantilla de brief para agente · AI Challenge","3-5 sonidos de muestra"])
o+=sec("Productos de entrada (USD)",["Sonidos Bizz (en evaluación): 9-15","Skills y prompts de Claude Code: 15-29","Herramienta de edición con IA: 19-49 · bundle 39-59"])
o+=sec("Comunidad de pago",["Retos, plantillas nuevas, dudas: USD 12-19 al mes"])
o+=sec("Servicios de agencia (en COP, antes de IVA)",["Sitio $4.200.000 · Agente IA $3.800.000","Automatización $2.200.000 por flujo","Operación del agente $1.400.000 al mes","Diagnóstico de 1 h ≈ USD 30, descontable"])
o+="<div class=foot><span><b>BizzGrowth</b> · estrategia de contenido</span><span>09_ofertas</span></div></body></html>"
out=[("01_embudo",e),("09_ofertas",o)]+[(p[0],page(*p)) for p in P]
os.makedirs("html",exist_ok=True)
for n,h in out:
    open("html/%s.html"%n,"w").write(h)
    subprocess.run(["google-chrome","--headless","--disable-gpu","--no-sandbox","--hide-scrollbars","--allow-file-access-from-files","--window-size=1080,1350","--screenshot=%s.png"%n,"file://%s/html/%s.html"%(os.getcwd(),n)],capture_output=True)
