# Escena 01 · Hook. Bloque del guion: 1 · Gancho
#  0–5    "Tu IA es brillante… correo, plan, resumen en segundos"   → Clawd trabajando, salen correo, plan y resumen
#  5–10.5 "Pero hazle una prueba: pregúntale qué tienes mañana…"    → claude.ai en Safari: se escribe la pregunta, no tiene acceso
# 10.5–15 "No tiene idea… un genio encerrado en un cuarto sin ventanas" → Clawd encerrado; Gmail, Calendar, Drive, Notion, Slack apagados
# 15–21   "Hoy le abrimos las puertas… se conecta con tu mundo"     → paredes que se abren, líneas a cada app, íconos a color, "Conectado"
import sys; sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
from componentes import *  # noqa: E402,F403

DUR = 21
PREG = "¿Qué tengo mañana en mi calendario?"

# ---------------------------------------------------------------- beat 1 · Clawd brillante
ENV = ('<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#d9653b" stroke-width="2" stroke-linejoin="round">'
       '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/></svg>')
LIST = ('<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#3f8f6b" stroke-width="2" stroke-linecap="round">'
        '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M7 8.5h10M7 12h10M7 15.5h6"/></svg>')
DOCI = ('<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#b98a1f" stroke-width="2" stroke-linejoin="round">'
        '<path d="M6 2.5h8l5 5v14H6z"/><path d="M14 2.5v5h5"/><path d="M9 13h6M9 16.5h6" stroke-linecap="round"/></svg>')
CHECK = ('<svg width="18" height="18" viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" '
         'stroke-linejoin="round"><path d="M3.5 8.5l3 3 6-7"/></svg>')

barras = "".join(f'<i class="hk-bar" id="m-b{k}" style="width:{w}%"></i>' for k, w in enumerate([96, 88, 92, 70, 54]))
CARD_MAIL = (f'<div class="hk-card" id="card0"><div class="hk-ch">{ENV}<b>Nuevo mensaje</b></div>'
             f'<div class="hk-f"><span>Para</span>equipo@estudio.com</div><div class="hk-f"><span>Asunto</span>Propuesta</div>'
             f'<div class="hk-body">{barras}</div><div class="hk-send" id="m-send">Enviar</div></div>')

tareas = [("Lun", "Ideas"), ("Mar", "Guion"), ("Mié", "Grabar"), ("Jue", "Publicar")]
filas = "".join(f'<div class="hk-t"><span class="hk-cb" id="p-c{k}">{CHECK}</span><em>{d}</em>{t}</div>' for k, (d, t) in enumerate(tareas))
CARD_PLAN = f'<div class="hk-card" id="card1"><div class="hk-ch">{LIST}<b>Plan de la semana</b></div>{filas}</div>'

puntos = "".join(f'<div class="hk-pt" id="r-p{k}"><i></i><span style="width:{w}%"></span></div>' for k, w in enumerate([92, 78, 86]))
CARD_RES = (f'<div class="hk-card" id="card2"><div class="hk-ch">{DOCI}<b>Resumen</b></div>'
            f'<div class="hk-chip">Informe.pdf · 24 págs</div><div class="hk-pages" id="r-pages">{"".join("<i></i>" for _ in range(7))}</div>'
            f'<div class="hk-pts">{puntos}</div></div>')

B1 = f'''<div class="hk-l" id="b1">
  <div class="hk-spin1">{spinner("sp1", "Thinking…")}</div>
  <div class="hk-cw1" id="cw1">{clawd("ck1", 16)}</div>
  {CARD_MAIL}{CARD_PLAN}{CARD_RES}
</div>'''

# ---------------------------------------------------------------- beat 2 · claude.ai en Safari (réplica de la interfaz)
GREET = f'<div class="hk-greet" id="greet">{burst(34, "#d97757")}<span>Good morning, Dayanne</span></div>'
THINK = f'<div class="hk-think h" id="think"><span id="think-b">{burst(26, "#d97757")}</span></div>'
RESP = ('<p><span class="tw">No tengo acceso a tu calendario, así que no puedo ver qué tienes mañana.</span></p>'
        '<p><span class="tw">Si me cuentas tus planes, te ayudo a organizarlos.</span></p>')
MSGS = cw_usuario("u1", PREG) + THINK + cw_claude("a1", RESP)
CHAT = claude_web("cw", claude_chat("cc", MSGS, composer_texto=PREG) + GREET)
B2 = f'''<div class="hk-scr" id="b2">{pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha="lun 26 oct")
    + f'<div class="app">{safari("sf", "claude.ai", CHAT, tinte="#f5f4ee", favicon=burst(14, "#d97757"))}</div>'
    + CURSOR("cur"))}</div>'''

# ---------------------------------------------------------------- beats 3 y 4 · el cuarto sin ventanas y las conexiones
APPS = [("gmail", "Gmail"), ("gcal", "Calendar"), ("gdrive", "Drive"), ("notion", "Notion"), ("slack", "Slack")]
tiles = "".join(f'<div class="hk-app" id="ap-{k}"><div class="hk-tile" id="tl-{k}">{marca(k, 96)}</div><span>{n}</span></div>' for k, n in APPS)
lineas = "".join(f'<line id="ln-{k}" class="hk-ln"/>' for k, _ in APPS)
pulsos = "".join(f'<circle id="pu-{k}" class="hk-pu" r="7"/>' for k, _ in APPS)
muros = "".join(f'<i class="hk-w {w}" id="w-{w}"></i>' for w in ["t1", "t2", "b1", "b2", "l1", "l2", "r1", "r2"])
B3 = f'''<div class="hk-l" id="b3">
  <svg class="hk-links" width="1920" height="1080" viewBox="0 0 1920 1080">{lineas}{pulsos}</svg>
  <div class="hk-room" id="room"><div class="hk-floor" id="floor"></div>{muros}</div>
  <div class="hk-cw2" id="cw2">{clawd("ck2", 14)}</div>
  <div class="hk-q" id="qm">?</div>
  {tiles}
  <div class="hk-kw" id="kw">Conectado</div>
</div>'''

CSS = """
.hk-l { position: absolute; inset: 0; }
/* beat 1 */
.hk-cw1 { position: absolute; left: 292px; top: 560px; }
.hk-spin1 { position: absolute; left: 180px; width: 400px; top: 470px; display: flex; justify-content: center; font-size: 32px; }
.hk-spin1 .sgw { width: 22px; height: 38px; }
.hk-card { position: absolute; top: 300px; width: 340px; height: 440px; background: #fff; border: 2px solid var(--line); border-radius: 26px;
  padding: 26px 26px; box-shadow: 0 14px 40px rgba(60, 45, 30, .08); font-family: var(--font); color: var(--ink); }
#card0 { left: 700px; } #card1 { left: 1080px; } #card2 { left: 1460px; }
.hk-ch { display: flex; align-items: center; gap: 12px; font-size: 25px; font-weight: 800; padding-bottom: 18px; border-bottom: 2px solid #f0ebe1; margin-bottom: 16px; }
.hk-f { font-size: 19px; font-weight: 600; padding: 7px 0; border-bottom: 1px solid #f0ebe1; white-space: nowrap; overflow: hidden; }
.hk-f span { color: #9a958b; font-weight: 600; margin-right: 10px; }
.hk-body { display: flex; flex-direction: column; gap: 13px; margin-top: 22px; }
.hk-bar { display: block; height: 12px; border-radius: 6px; background: #e8e2d6; }
.hk-send { position: absolute; left: 26px; bottom: 24px; padding: 10px 26px; border-radius: 999px; background: var(--accent); color: #fff; font-size: 19px; font-weight: 800; }
.hk-t { display: flex; align-items: center; gap: 14px; font-size: 24px; font-weight: 600; padding: 15px 0; border-bottom: 1px solid #f0ebe1; }
.hk-t em { font-style: normal; color: #9a958b; width: 50px; }
.hk-cb { width: 30px; height: 30px; border-radius: 8px; border: 2.5px solid #d9d2c4; display: grid; place-items: center; }
.hk-cb svg { opacity: 0; }
.hk-chip { display: inline-block; padding: 6px 14px; border-radius: 999px; background: #f6efdc; color: #8a6514; font-size: 17px; font-weight: 700; }
.hk-pages { display: flex; flex-direction: column; gap: 9px; margin-top: 18px; transform-origin: 50% 0; }
.hk-pages i { display: block; height: 8px; border-radius: 4px; background: #ece6da; }
.hk-pts { position: absolute; left: 26px; right: 26px; top: 190px; display: flex; flex-direction: column; gap: 26px; }
.hk-pt { display: flex; align-items: center; gap: 14px; }
.hk-pt i { width: 14px; height: 14px; border-radius: 50%; background: var(--sun); flex: none; }
.hk-pt span { display: block; height: 14px; border-radius: 7px; background: #e2dccf; }
/* beat 2 */
.hk-scr { position: absolute; inset: 0; }
.hk-greet { position: absolute; left: 0; right: 0; top: 34%; display: flex; justify-content: center; align-items: center; gap: 14px;
  font-family: "Serif"; font-size: 40px; color: #3d3d3a; letter-spacing: -.01em; }
.hk-think { padding-top: 4px; }
#think-b { display: inline-block; }
/* beats 3 y 4 */
.hk-links { position: absolute; left: 0; top: 0; }
.hk-ln { stroke: var(--accent); stroke-width: 6; stroke-linecap: round; fill: none; }
.hk-pu { fill: var(--accent); opacity: 0; }
.hk-room { position: absolute; left: 760px; top: 330px; width: 400px; height: 400px; }
.hk-floor { position: absolute; inset: 0; border-radius: 18px; background: #ebe4d6; }
.hk-w { position: absolute; background: #bfb4a1; border-radius: 6px; }
.hk-w.t1, .hk-w.t2, .hk-w.b1, .hk-w.b2 { width: 211px; height: 22px; }
.hk-w.l1, .hk-w.l2, .hk-w.r1, .hk-w.r2 { width: 22px; height: 211px; }
.hk-w.t1 { left: 0; top: 0; } .hk-w.t2 { right: 0; top: 0; } .hk-w.b1 { left: 0; bottom: 0; } .hk-w.b2 { right: 0; bottom: 0; }
.hk-w.l1 { left: 0; top: 0; } .hk-w.l2 { left: 0; bottom: 0; } .hk-w.r1 { right: 0; top: 0; } .hk-w.r2 { right: 0; bottom: 0; }
.hk-cw2 { position: absolute; left: 883px; top: 474px; }
.hk-q { position: absolute; left: 1010px; top: 392px; font-size: 64px; font-weight: 800; color: var(--sun); }
.hk-app { position: absolute; width: 200px; display: flex; flex-direction: column; align-items: center; gap: 12px; font-size: 26px; font-weight: 700; color: #6b7078; }
.hk-app span { position: relative; background: var(--ground); padding: 0 10px; border-radius: 8px; }
.hk-tile { width: 160px; height: 160px; border-radius: 38px; background: #fff; border: 2px solid var(--line); display: grid; place-items: center;
  box-shadow: 0 10px 30px rgba(60, 45, 30, .07); }
#ap-gmail { left: 350px; top: 250px; } #ap-gcal { left: 860px; top: 40px; } #ap-gdrive { left: 1370px; top: 250px; }
#ap-notion { left: 460px; top: 660px; } #ap-slack { left: 1260px; top: 660px; }
.hk-kw { position: absolute; left: 0; right: 0; top: 930px; text-align: center; font-size: 72px; font-weight: 800; letter-spacing: -.03em; color: var(--accent); }
"""

escribir("01_hook", DUR, escena("s", 0, DUR, B1 + B3 + B2, grafica=True), css_extra=CSS)
