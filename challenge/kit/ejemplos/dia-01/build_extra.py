#!/usr/bin/env python3
"""Composiciones aparte del Día 1: hook.html (sigue la narración) e install.html (instalar VS Code en Mac).
Reutiliza los componentes de build.py. Ejecutar: python3 build_extra.py
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(ROOT, "build.py")).read()
exec(src.split("S.append(f\'\'\'\n<section id=\"s1\"")[0])  # componentes + piezas del hook


def page(cid, dur, body, js_file):
    css = open(os.path.join(ROOT, "style.css")).read() + open(os.path.join(ROOT, "extra.css")).read()
    js = open(os.path.join(ROOT, js_file)).read()
    return f'''<!doctype html>
<html lang="es" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>{cid}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
{css}
</style>
</head>
<body>
<div id="root" data-composition-id="{cid}" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
{body}
</div>
<script>
{js}
</script>
</body>
</html>
'''


COPY_IC = '<svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="#6b6a66" stroke-width="1.5"><rect x="6" y="6" width="10" height="10" rx="2"/><path d="M12 6V4a2 2 0 00-2-2H4a2 2 0 00-2 2v6a2 2 0 002 2h2"/></svg>'
BOLT = '<svg width="54" height="54" viewBox="0 0 24 24"><path d="M13.5 2L4 14h6.5L9 22l11-13h-7z" fill="#e2a535" stroke="#b9821b" stroke-width="1" stroke-linejoin="round"/></svg>'
MAG = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#8a857b" stroke-width="2.2" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>'
EMAIL = ["Asunto: Recordatorio de pago", "Hola Carlos, espero que estés muy bien.", "Te escribo para recordarte que la factura #1043",
         "sigue pendiente. ¿Me confirmas la fecha de pago?"]

# ============================================================ HOOK (22 s)
ghosts = "".join(f'<div class="gh" id="gh{i}">{"".join("<i></i>" for _ in range(3))}</div>' for i in range(7))
hook = f'''
<section class="clip scene paper" data-start="0" data-duration="22" data-track-index="0">
  <div class="cw" id="chatwin">
    <div class="cw-h">{LIGHTS}<span class="cw-t">{burst(20, "#d97757")}Claude</span></div>
    <div class="cw-b">
      <div class="hq" id="h-q">Escríbeme un correo para un cliente que no me ha pagado</div>
      <div class="hans" id="h-a"><div class="a-ic">{burst(26, "#d97757")}</div><div class="a-tx">
        {"".join(f'<p id="h-a{i}">{l}</p>' for i, l in enumerate(EMAIL))}
        <div class="copy" id="h-copy">{COPY_IC}<span id="h-cp1">Copiar</span><span id="h-cp2">✓ Copiado</span></div></div></div>
    </div>
    <div class="composer" id="h-comp"><span class="ph" id="h-ph">Escribe tu mensaje…</span><span class="tw" id="h-type">Escríbeme un correo para un cliente que no me ha pagado</span><span class="send"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M8 13V3M3.5 7.5L8 3l4.5 4.5"/></svg></span></div>
  </div>
  <div class="mw" id="mail2"></div><div class="mw" id="mail1"></div>
  <div class="mw" id="mailwin">
    <div class="mw-h">{LIGHTS}<b>Mensaje nuevo</b></div>
    <div class="mw-f"><span>Para:</span> carlos@cliente.com</div>
    <div class="mw-f"><span>Asunto:</span> Recordatorio de pago</div>
    <div class="mw-body" id="mw-body"><span class="icaret big" id="mw-caret"></span><div id="mw-paste">{"".join(f"<p>{l}</p>" for l in EMAIL[1:])}</div></div>
  </div>
  {ghosts}
  <div class="cnt" id="cnt"><div class="cnt-n">{"".join(f'<span class="n" id="n{k}">{k}</span>' for k in range(1, 21))}</div><div class="cnt-l">veces al día</div></div>
  <div class="search" id="search"><span class="s-mag">{MAG}</span><span class="s-t">correo para cliente que no pagó</span><span class="s-bolt" id="s-bolt">{BOLT}</span></div>
  <div class="hlabel" id="h-lA">Responde</div>
  <div class="hookB" id="hB">
    {spinner("h-spin", '<span id="h-t1">Thinking…</span><span id="h-t2" class="h">Organizing files…</span>')}
    <div class="clawd-wrap" id="h-cw">{clawd("ck1", 22)}</div>
    <div class="pileB">{pile("pb")}</div>
    <div class="folders" id="h-folders">{big_folder("hf0", "PDFs", "#d9653b", 4)}{big_folder("hf1", "Imágenes", "#3f8f6b", 3)}{big_folder("hf2", "Videos", "#c9962a", 2)}</div>
    <div class="hlabel acc" id="h-lB">Ejecuta</div>
  </div>
  <div class="stackrow" id="stackrow"><div id="sr0">{app_icon("code", 150)}</div><div id="sr1">{app_icon("terminal", 150)}</div><div id="sr2">{app_icon("claude", 150)}</div></div>
  <div class="stackt" id="stackt">Tu stack <span class="accent">IA</span></div>
  <div class="hcur" id="hc"><svg viewBox="0 0 17 25" width="26" height="38"><path d="M1.5 1.5v19.2l4.6-4.4 3 6.8 3.1-1.3-3-6.7h6.3z" fill="#000" stroke="#fff" stroke-width="1.3" stroke-linejoin="round"/></svg></div>
</section>'''

# ============================================================ INSTALAR VS CODE (17 s)
APPS = [("App Store", "#1b8cf5"), ("Calculadora", "#5d5d5d"), ("Calendario", "#fff"), ("FaceTime", "#34c759"), ("Mail", "#2f8cf6"),
        ("Mapas", "#5ac36b"), ("Notas", "#f7d34a"), ("Safari", "#2b8bf5"), ("Visual Studio Code", None)]
rows = ""
for i, (n, col) in enumerate(APPS):
    ic = (f'<img src="assets/code-icon.png" style="width:15px;height:15px" alt=""/>' if col is None
          else f'<span class="mini-ic" style="background:{col}"></span>')
    rid = ' id="row-vsc"' if col is None else ""
    kind = "Aplicación"
    date = "Hoy, 9:42" if col is None else "8 oct 2026, 7:12"
    size = "548,2 MB" if col is None else "—"
    rows += f'<div class="ls-r"{rid}><span class="ls-n">{ic}{n}</span><span>{date}</span><span>{size}</span><span>{kind}</span></div>'
FIND = '<svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="#0a7aff" stroke-width="1.8"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg>'
FINDER2 = (f'<div class="finder"><div class="fd-bar">{LIGHTS}<span class="fd-nav">{CHEVL}{CHEVR}</span><b><span id="f-t1">Descargas</span><span id="f-t2" class="h">Aplicaciones</span></b>'
           f'<span class="fd-r"><svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="#5f5f5f" stroke-width="1.5"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg></span></div>'
           f'<div class="fd-body">{finder_sidebar("Descargas", "fi")}<div class="fd-main" style="position:relative;padding:0">'
           f'<div class="fv" id="fv-dl" style="padding:26px 30px"><div class="fd-item" id="fi-app">{app_icon("code", 72)}<span>Visual Studio Code</span></div></div>'
           f'<div class="fv h" id="fv-apps"><div class="ls-hd"><span class="ls-n">Nombre</span><span>Fecha de modificación</span><span>Tamaño</span><span>Tipo</span></div>{rows}</div>'
           f'</div></div></div>')
GK = (f'<div class="gk" id="gk">{app_icon("code", 64)}<b>“Visual Studio Code” es una app descargada de Internet. ¿Seguro que quieres abrirla?</b>'
      f'<p>Safari descargó esta app hoy a las 9:41. Apple la analizó y no detectó software malicioso.</p>'
      f'<div class="gk-b"><span class="mbtn">Cancelar</span><span class="mbtn pri" id="gk-open">Abrir</span></div></div>')
VSS = '<img class="shot" src="assets/vscode-site.png" alt=""/><div class="hot" id="vss-btn" style="left:593px;top:334px;width:350px;height:52px"></div>'
POP = (f'<div class="dlpop" id="pop"><div class="dl-r">{app_icon("code", 34).replace("appico", "appico sm")}<div class="dl-t"><b>Visual Studio Code</b>'
       f'<div class="dl-bar" id="pop-barw"><i id="pop-bar"></i></div><span id="pop-s1">Descargando… 215,4 MB</span><span id="pop-s2" class="h">215,4 MB · Completado</span></div>'
       f'<span class="pop-find" id="pop-find">{FIND}</span></div></div>')
install = f'''
<section class="clip scene" data-start="0" data-duration="17" data-track-index="0">
  <div class="cam" id="cam"><div class="screen">
    <div class="wall"></div>
    <div id="mb1">{menubar("m1", "Safari", SAFARI_MENUS)}</div>
    <div class="app" id="app1">{safari("sf", "code.visualstudio.com", VSS, dl=True)}</div>
    {POP}
    <div id="mb2">{menubar("m2", "Finder", FINDER_MENUS)}</div>
    <div class="app" id="app2">{FINDER2}</div>
    <div class="ghost" id="ghost">{app_icon("code", 72)}</div>
    <div class="dim" id="dim"></div>{GK}
    <div id="mb3">{menubar("m3", "Code", VSCODE_MENUS)}</div>
    <div class="app" id="app3">{vscode("v", explorer("none"), WELCOME, f'<div class="v-tab on">{CODE_ICON}Welcome{ci("close")}</div>')}</div>
    {CURSOR("cur")}
  </div></div>
</section>'''

open(os.path.join(ROOT, "hook.html"), "w").write(page("hook", 22, hook, "hook.js"))
open(os.path.join(ROOT, "install.html"), "w").write(page("install", 17, install, "install.js"))
print("hook.html + install.html listos")
