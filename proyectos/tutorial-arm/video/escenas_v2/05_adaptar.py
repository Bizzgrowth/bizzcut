# 05 · Personalízalo con Claude: el pedido en lenguaje natural → Update(theme.css) con el diff real → UPDATE del nombre y el
# texto del portal (salida real: UPDATE 1) → antes/después con capturas reales del portal.
from vs import *  # noqa: F403
T, OFF = "05_adaptar", 0
DUR = voz(T, OFF)
ASK = "Mi inmobiliaria es Ceiba Propiedades, en el Valle de Aburrá. Color verde. Adáptalo."
DIFF = [("23", "-", "--primary: oklch(0.4 0.095 260);"), ("23", "+", "--primary: oklch(0.42 0.09 158);"),
        ("29", "-", "--accent: oklch(0.938 0.022 255);"), ("29", "+", "--accent: oklch(0.94 0.025 158);"),
        ("42", "-", "--ring: oklch(0.5 0.1 259);"), ("42", "+", "--ring: oklch(0.52 0.1 158);")]
dl = [f'<span class="{"dl-del" if s == "-" else "dl-add"}">{G}{n:>6}</span> <span class="{"dfr" if s == "-" else "dfa"}">{s}   {H.escape(t)}</span>' for n, s, t in DIFF]
SQL = ("docker compose … exec db psql … -c &quot;UPDATE tenants SET name = 'Ceiba Propiedades', "
       "public_settings = … 'Tu próximo hogar en el Valle de Aburrá.' …&quot;")
TRANS = ('<div class="h" id="g-ban">' + banner() + '</div>'
         + tl_(f'<span class="umsg" id="t-umsg">❯ Instálalo y córrelo en local con datos de ejemplo</span>')
         + tl_("") + tl_(f'● Listo. Ya está corriendo en local con datos de ejemplo.')
         + '<div class="h" id="t-u2">' + tl_("") + w(f'<span class="umsg">❯ {ASK}</span>') + '</div>'
         + herramienta("g-up", "Update", "apps/web/src/styles/theme.css",
                       [f"{G}Updated apps/web/src/styles/theme.css with 5 additions and 5 removals</span>"] + dl + [f"{G}       …</span>"], "d-up")
         + '<div class="h" id="g-sql">' + tl_("") + w(f'{dot("d-sql")} <b>Bash</b>({SQL})', "", "g-sql-1")
         + f'<div class="h" id="g-sql-res">' + tl_(f'  {G}└</span>  UPDATE 1', "", "g-sql-r0") + '</div></div>'
         + '<div class="h" id="g-ans">' + tl_("")
         + w('● Listo. La marca ahora es <b>verde</b> en todo el panel y el portal, la inmobiliaria se llama <b>Ceiba Propiedades</b> '
             'y el portal habla del <b>Valle de Aburrá</b>. Recarga <span class="icode">http://localhost:5280</span> para verlo.', "", "a-0")
         + '</div>'
         + f'<div class="h" id="t-spin">{tl_("")}{tl_(spinner("sp", "Adapting… <span class=gr>(esc to interrupt)</span>"))}</div>'
         + '<div id="t-inw">' + tl_("")
         + input_box(f'❯ <span class="tw" id="t-ask">{ASK}</span><span class="caret"></span>', "t-in") + '</div>')
TERM = f'<div class="scr" id="t-scr" style="display:flex">{TRANS}</div>'
VS = vscode("v", arbol(), "", "", panel_html=TERM, maxed=True, title="bizzgrowth-arm").replace("<em>zsh</em>", "<em>claude</em>")
AD = (f'<div class="shotw" id="aa"><img src="capturas/antes_tenant_portal_top.png"/></div>'
      f'<div class="shotw" id="dd"><img src="capturas/tenant_portal_top.png"/></div>'
      '<div id="lin"></div><div class="et" id="et1">Antes</div><div class="et" id="et2">Después</div>')
cuerpo = escena("s", 0, DUR, pantalla("cam",
    f'<div id="mb-c">{menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora="7:52 p. m.")}</div><div class="app" id="a-vs">{VS}</div>'
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora="7:53 p. m.")}</div>'
    f'<div class="app" id="a-sf">{safari("sf", "localhost:5280/p/ceiba-propiedades", AD, favicon=FAV_ARM, tinte="#f9fafb")}</div>')
    + titulo("tt", 4, "Personalízalo", ""))
CSS = CSS_VS + """
#t-ask, #t-u2 .umsg { white-space: pre-wrap; display: inline-block; max-width: 640px; vertical-align: top; }
#v .term { font-size: 18px; line-height: 23px; } #v .tr { min-height: 23px; } #v .caret { width: 10px; height: 20px; }
#t-u2, #g-up, #g-sql, #g-ans, #t-spin { display: none; }
#dd { clip-path: inset(0 100% 0 0); }
#lin { position:absolute; top:0; bottom:0; left:0; width:4px; margin-left:-2px; background:#fff; box-shadow: 0 0 0 1px rgba(0,0,0,.15), 0 0 18px rgba(0,0,0,.25); opacity:0; }
.et { position:absolute; top: 600px; padding: 14px 32px; border-radius: 999px; background: rgba(255,255,255,.95); font: 800 48px var(--font); color:#1e2229;
      box-shadow: 0 8px 24px rgba(0,0,0,.18); opacity:0; }
#et1 { left: 40px; } #et2 { right: 40px; color:#2f6b55; }
"""
escribir_escena("05_adaptar", T, OFF, cuerpo, css=CSS, dur=DUR)
