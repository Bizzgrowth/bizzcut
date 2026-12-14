# Escena 04 · Conectar Google Calendar y Gmail desde claude.ai. Bloque del guion: 4 · Conecta tus herramientas
# Safari a pantalla completa: Settings → Connectors → Connect (Calendar) → Google: elegir cuenta → permisos → Continue
# → Connected; repetición corta con Gmail. Las páginas van superpuestas dentro de la misma pestaña (#pA..#pD).
import sys; sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
from componentes import *  # noqa: E402,F403

DUR = 22
CON = [("drive", "gdrive", "Google Drive", "Search and reference your files"),
       ("gmail", "gmail", "Gmail", "Search, read and draft emails"),
       ("gcal", "gcal", "Google Calendar", "View and manage your events"),
       ("notion", "notion", "Notion", "Search and update your pages")]

# Settings → General (estado inicial): se monta encima del panel de Connectors y se apaga al hacer clic en "Connectors".
GENERAL = ('<div class="gen" id="gen"><div class="cs-h">Profile</div>'
           '<div class="gen-f"><label>Full name</label><div class="gen-in">Dayanne</div></div>'
           '<div class="gen-f"><label>What should Claude call you?</label><div class="gen-in">Dayanne</div></div>'
           '<div class="gen-f"><label>What best describes your work?</label><div class="gen-in gen-sel">Content creation<i>⌄</i></div></div>'
           '<div class="gen-f"><label>What personal preferences should Claude consider in responses?</label>'
           '<div class="gen-in gen-ta">Reply in Spanish, short and practical.</div></div></div>')

ajustes = claude_ajustes("aj", CON).replace('<div class="cs-main">', '<div class="cs-main">' + GENERAL, 1)

CLAUDE_FAV = burst(14, "#d97757")
G_FAV = ('<svg width="14" height="14" viewBox="0 0 48 48"><path d="M44 24.5c0-1.6-.1-2.8-.4-4.1H24v7.5h11.3c-.5 2.8-2.1 5.1-4.6 6.7v5.5h7.4c4.3-4 5.9-9.8 5.9-15.6z" fill="#4285f4"/>'
         '<path d="M24 45c6.2 0 11.4-2 15.1-5.5l-7.4-5.5c-2 1.4-4.6 2.2-7.7 2.2-5.9 0-11-4-12.8-9.4H3.6v5.7C7.3 39.8 15 45 24 45z" fill="#34a853"/>'
         '<path d="M11.2 26.8a12.6 12.6 0 010-8V13H3.6a21 21 0 000 19z" fill="#fbbc04"/>'
         '<path d="M24 10.6c3.3 0 6.3 1.1 8.6 3.4l6.5-6.5A21.6 21.6 0 0024 3C15 3 7.3 8.2 3.6 15.8l7.6 5.8c1.8-5.5 6.9-11 12.8-11z" fill="#ea4335"/></svg>')
DOM = (f'<span class="dm" id="d0">{CLAUDE_FAV}claude.ai/settings/general</span>'
       f'<span class="dm h" id="d1">{CLAUDE_FAV}claude.ai/settings/connectors</span>'
       f'<span class="dm h" id="d2">{G_FAV}accounts.google.com</span>')

PERM_CAL = [("gcal", "See, edit, share, and permanently delete all the calendars you can access using Google Calendar"),
            ("gcal", "View and edit events on all your calendars")]
PERM_GM = [("gmail", "View your email messages and settings"),
           ("gmail", "Manage drafts and send emails")]

PAGINAS = (f'<div class="pg" id="pA">{claude_web("w1", ajustes)}</div>'
           f'<div class="pg" id="pB">{google_cuentas("gc")}</div>'
           f'<div class="pg" id="pC">{google_permisos("gp1", PERM_CAL)}</div>'
           f'<div class="pg" id="pD">{google_permisos("gp2", PERM_GM)}</div>')

CSS = """
.pg { position: absolute; inset: 0; }
#pB, #pC, #pD { opacity: 0; }
.dm { display: inline-flex; align-items: center; gap: 7px; } .dm.h { display: none; }
.cs-main { position: relative; }
.gen { position: absolute; left: 0; top: 0; right: 0; min-height: 520px; background: #faf9f5; z-index: 2; }
.gen-f { margin-top: 22px; display: flex; flex-direction: column; gap: 8px; font-size: 14px; color: #3d3d3a; }
.gen-in { width: 460px; padding: 10px 12px; border: 1px solid #dedad0; border-radius: 9px; background: #fff; font-size: 14px; color: #1f1e1d; }
.gen-sel { display: flex; justify-content: space-between; } .gen-sel i { font-style: normal; color: #8a877e; }
.gen-ta { width: 640px; min-height: 76px; }
.cs-ok { display: inline-flex; align-items: center; gap: 6px; padding: 7px 4px; }
.cs-ok.h { display: none; }
.cs-btn.press { background: #ece9e1; }
.gg-acc.hov { background: #f3f6fc; border-radius: 10px; }
.gg-ok.press { background: #0842a0; }
"""

escribir("04_conectar", DUR, escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha="lun 26 oct")
    + f'<div class="app">{safari("sf", DOM, PAGINAS)}</div>'
    + CURSOR("cur"))), css_extra=CSS)
