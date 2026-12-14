# 06 · También en tu terminal: VS Code → claude mcp add (salida real) → claude → /mcp (panel real) → Notion → Authenticate
import sys; sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
from componentes import *  # noqa

DUR = 16
CMD = "claude mcp add --transport http notion https://mcp.notion.com/mcp"
SUBS = (("/tmp/captura-claude-ih4ll_x7/ai-challenge", "/Users/dayanne/Documents/ai-challenge"), ("/home/dikay/.claude.json", "/Users/dayanne/.claude.json"), ("~/ai-challenge", "~/Documents/ai-challenge"))
GRIS = '<span style="color:#8a8a8a">'
# shell: comando pegado + salida real capturada de `claude mcp add`
SHELL = (tl_(f'{PROMPT} <span class="paste" id="t-c1">{CMD}</span><span class="caret" id="t-k1"></span>')
         + tl_("Added HTTP MCP server notion with URL: https://mcp.notion.com/mcp to local config", "h", "t-o1")
         + tl_("File modified: /Users/dayanne/.claude.json [project: /Users/dayanne/Documents/ai-challenge]", "h", "t-o2")
         + tl_("", "h", "t-o3")
         + tl_(f'{PROMPT} <span class="tw" id="t-cl">claude</span><span class="caret" id="t-k2"></span>', "h", "t-p2"))
BAN = banner_claude()
PRINCIPAL = (f'<div class="scr h" id="t-s1">{BAN}{tl_("")}'
             + input_box(f'❯ <span class="tw" id="t-mcp">/mcp</span><span class="caret"></span><span id="t-ph">{GRIS}Try &quot;edit &lt;filepath&gt; to...&quot;</span></span>') + '</div>')
PANEL = f'<div class="scr h" id="t-s2">{BAN}{tl_("")}<div id="t-panel">{term_screen("mcp_panel", subs=SUBS)}</div></div>'
NOTION = f'<div class="scr h" id="t-s3">{BAN}{tl_("")}<div id="t-not">{term_screen("mcp_notion", subs=SUBS)}</div></div>'
TERM = f'<div class="scr" id="t-s0" style="display:flex">{SHELL}</div>' + PRINCIPAL + PANEL + NOTION

cuerpo = escena("s6", 0, DUR, pantalla("cam6", menubar("m6", "Code", VSCODE_MENUS, fecha="lun 26 oct")
    + f'<div class="app">{vscode("v6", explorer("folder", ["index.html"]), "", "", panel_html=TERM, maxed=True)}</div>'))
escribir("06_terminal_mcp", DUR, cuerpo)
