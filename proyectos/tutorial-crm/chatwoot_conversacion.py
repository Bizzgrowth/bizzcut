"""Crea en el Chatwoot LOCAL una conversación ficticia en la bandeja «WhatsApp» (API) para las capturas:
la cliente escribe (incoming) y el agente bot responde (outgoing con el token del bot). Sin datos reales."""
import json, os, sys, time, urllib.request
env = dict(l.split("=", 1) for l in open(os.path.join(os.path.dirname(__file__), "repo/.env")).read().splitlines() if "=" in l and not l.startswith("#"))
B = "http://localhost:3010/api/v1/accounts/" + env["CHATWOOT_CUENTA_ID"]
def api(m, ruta, cuerpo=None, tok=env["CHATWOOT_TOKEN"]):
    r = urllib.request.Request(B + ruta, method=m, data=json.dumps(cuerpo).encode() if cuerpo else None,
                               headers={"api_access_token": tok, "content-type": "application/json"})
    return json.load(urllib.request.urlopen(r))
inbox = int(env["CHATWOOT_INBOX_ID"])
import urllib.parse
ya = api("GET", "/contacts/search?q=" + urllib.parse.quote("+573000000001"))["payload"]
if ya:
    contacto = ya[0]; src = api("POST", f"/contacts/{contacto['id']}/contact_inboxes", {"inbox_id": inbox})["source_id"]
else:
    c = api("POST", "/contacts", {"inbox_id": inbox, "name": "Mariana Ríos", "phone_number": "+573000000001"})
    contacto = c["payload"]["contact"]; src = c["payload"]["contact_inbox"]["source_id"]
conv = api("POST", "/conversations", {"source_id": src, "inbox_id": inbox, "contact_id": contacto["id"]})
cid = conv["id"]; print("conversación", cid)
msgs = [("in", "¡Hola! Quiero lanzar mi tienda de ropa en redes. ¿Cómo me pueden ayudar?"),
        ("out", "¡Hola! Soy la asistente virtual del negocio 😊 Para un lanzamiento tenemos la Estrategia de lanzamiento y el Curso de redes sociales: uno lo hacemos contigo y en el otro aprendes a hacerlo tú. ¿Ya tienes fecha para lanzar?"),
        ("in", "En enero. ¿Podemos hablar esta semana?"),
        ("out", "¡Claro! Lo ideal es empezar con la Asesoría inicial, una conversación de 45 minutos para entender tu marca y armar el plan. ¿Qué día te queda mejor?")]
for tipo, txt in msgs:
    if tipo == "in": api("POST", f"/conversations/{cid}/messages", {"content": txt, "message_type": "incoming"})
    else: api("POST", f"/conversations/{cid}/messages", {"content": txt, "message_type": "outgoing"}, tok=env["CHATWOOT_BOT_TOKEN"])
    time.sleep(1.5)
open(os.path.join(os.path.dirname(__file__), "capturas/chatwoot/conversacion.txt"), "w").write(str(cid))
