# 03 · Las palabras se vuelven pantallas (19,6–42,4 s). La persona pasa a un "dock" arriba con su onda; cada frase que dice
# sale de la onda como una píldora y se convierte en pantalla: abre la terminal → terminal; crea una página → Claude Code
# escribe el código; pruébala con un cliente → el formulario se llena solo; publícalo → Claude Code publica y el navegador
# abre la dirección propia.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

CAJA_T3 = (60, 470, 660, 500)
CAJA_N3 = (60, 452, 660, 520)


def ventana_tc(sid, caja):
    cuerpo = (f'<div class="mterm dk" id="{sid}"><div class="mt-bar">{LIGHTS}<div class="mt-title" id="{sid}-title">{USUARIO} — -zsh</div>'
              f'<div class="mt-title" id="{sid}-title2" style="opacity:0">{USUARIO} — claude — {PROYECTO}</div></div>'
              + terminal_vivo(f"{sid}-tm", USUARIO, HOST, "~/proyectos", 19, "mac", True,
                              "Last login: Tue Nov 10 09:41:07 on ttys002", (8, 6), f"{sid}-title")
              + f'<div class="t3-cc" id="{sid}-ccl">{cc_cuerpo("c3")}</div></div><i class="dimv" id="{sid}-dim"></i>')
    return ventana(cuerpo, caja, True, f"{sid}-win")


TC = ventana_tc("t3", CAJA_T3)
NAV = ventana_nav("n3", CAJA_N3, "localhost:3000",
                  f'<div id="pgL" style="position:absolute;inset:0">{pagina_reservas("rnL", "rfL")}</div>'
                  f'<div class="h" id="pgP" style="position:absolute;inset:0">{pagina_reservas("rnP", "rfP", True)}</div>',
                  titulo="Studio Nube")
LLAMADA = ('<div class="p3-call" id="p3-call">'
           '<span class="p3-b"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0013 0M12 17.5V21"/></svg></span>'
           '<span class="p3-b"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="M15.5 10.5l5-3v9l-5-3z"/></svg></span>'
           '<span class="p3-b rojo"><svg width="28" height="28" viewBox="0 0 24 24" fill="#fff"><path d="M3.2 13.6c4.9-4.4 12.7-4.4 17.6 0 .6.6.6 1.5 0 2.1l-1.4 1.3c-.5.5-1.3.5-1.9.1l-1.8-1.3c-.4-.3-.6-.7-.6-1.2v-1.3c-2-.7-4.2-.7-6.2 0v1.3c0 .5-.2.9-.6 1.2l-1.8 1.3c-.6.4-1.4.4-1.9-.1l-1.4-1.3c-.6-.6-.6-1.5 0-2.1z"/></svg></span></div>')
PILDORAS = "".join(f'<div class="pill" id="pl{k}"><i></i>{t}</div>' for k, t in enumerate(
    ["abre la terminal", "crea una página de reservas", "pruébala con un cliente", "publícalo"]))
x, y, w, h = WAVE
cuerpo = (tarjeta_cam("tc", tc="00:00:20") + pantalla("cam", f'<div class="p3-stack">{NAV}{TC}</div>' + CURSOR("cur") + CURSOR("cur2"))
          + f'<div class="p3-onda" id="p3-onda" style="left:{x}px;top:{y}px">{onda("ondc", w, h, centro=True)}</div>'
          + f'<div class="p3-onda" id="p3-ond2" style="left:300px;top:351px;opacity:0">{onda("ondl", 600, 100)}</div>'
          + PILDORAS)
cuerpo = cuerpo.replace('<div class="tc-esq"', LLAMADA + '<div class="tc-esq"', 1)
CSS3 = """
#tc, #tc-glow { z-index: 60; }
#tc-glow { opacity: 1; }
#tc-rec, #tc-tc, .tc-e { opacity: 1; }
.p3-onda { position: absolute; z-index: 61; }
.p3-stack .ventana { opacity: 0; }
.t3-cc { position: absolute; left: 0; right: 0; top: 28px; bottom: 0; display: none; overflow: hidden; }
.t3-cc .cc { height: 100%; box-sizing: border-box; }
.p3-call { position: absolute; left: 0; right: 0; bottom: 28px; display: flex; justify-content: center; gap: 22px; z-index: 5; }
.p3-b { width: 64px; height: 64px; border-radius: 50%; display: grid; place-items: center; background: rgba(255,255,255,.14);
  border: 1px solid rgba(255,255,255,.18); opacity: 0; }
.p3-b.rojo { background: #ff4d4d; border-color: #ff6b6b; }
.wf-in.af { background: #e8f0fe; }
"""
escribir_v("03_palabras", cuerpo, CSS3)
