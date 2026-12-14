#!/usr/bin/env python3
"""Captura pantallas REALES de Claude Code (texto + colores) para usarlas en los videos con term_screen().

Corre `claude` en un pty aislado, envía teclas y guarda cada pantalla como <prefijo>_<nombre>.json (+ .txt para leerla).
No abre navegador (BROWSER=/bin/true) y, en modo onboarding, usa una configuración temporal: no toca la sesión real.

Ejemplos:
  # onboarding de un usuario nuevo (tema → login → URL de autorización)
  .venv/bin/python capturar_claude.py --modo onboarding --pasos "8:inicio,4:down:tema_light,4:enter:login,6:enter:url"
  # con la sesión real, en una carpeta nueva (pantalla de confianza → pantalla principal). NO envía prompts.
  .venv/bin/python capturar_claude.py --modo sesion --pasos "8:confianza,3:down:confianza_si,10:enter:principal"

  # con un MCP de proyecto ya declarado (.mcp.json en la carpeta aislada) para capturar /mcp
  .venv/bin/python capturar_claude.py --modo sesion --archivo '.mcp.json={"mcpServers":{"notion":{"type":"http","url":"https://mcp.notion.com/mcp"}}}' --pasos "8:confianza,..."

Pasos: "espera:nombre" o "espera:tecla:nombre". Teclas: enter, down, up, esc, tab, o texto=lo que sea.
Salida por defecto: ../recursos/capturas
"""
import argparse, fcntl, json, os, pty, select, struct, tempfile, termios, time
import pyte

KEYS = {"enter": b"\r", "down": b"\x1b[B", "up": b"\x1b[A", "esc": b"\x1b", "tab": b"\t"}
HERE = os.path.dirname(os.path.abspath(__file__))

ap = argparse.ArgumentParser()
ap.add_argument("--modo", choices=["onboarding", "sesion"], default="onboarding")
ap.add_argument("--pasos", required=True)
ap.add_argument("--cols", type=int, default=150)
ap.add_argument("--rows", type=int, default=42)
ap.add_argument("--salida", default=os.path.join(HERE, "..", "recursos", "capturas"))
ap.add_argument("--prefijo", default="cc")
ap.add_argument("--antes", action="append", default=[], help="comando de shell que corre en la carpeta aislada antes de abrir claude (p. ej. claude mcp add ...)")
ap.add_argument("--despues", action="append", default=[], help="comando de limpieza al terminar (p. ej. claude mcp remove notion -s local)")
ap.add_argument("--archivo", action="append", default=[], help='archivo previo en la carpeta aislada: "nombre=contenido" (p. ej. .mcp.json={...})')
a = ap.parse_args()

tmp = tempfile.mkdtemp(prefix="captura-claude-")
work = os.path.join(tmp, "ai-challenge")
os.makedirs(work)
for spec in a.archivo:
    nombre, contenido = spec.split("=", 1)
    open(os.path.join(work, nombre), "w").write(contenido)
env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC", "DISPLAY", "WAYLAND", "AWS_", "GOOGLE_"))}
env.update(BROWSER="/bin/true", TERM="xterm-256color", COLUMNS=str(a.cols), LINES=str(a.rows))
if a.modo == "onboarding":
    env["CLAUDE_CONFIG_DIR"] = os.path.join(tmp, "config")

import subprocess
for cmd in a.antes:
    subprocess.run(cmd, shell=True, cwd=work, env=env)

screen = pyte.Screen(a.cols, a.rows)
stream = pyte.ByteStream(screen)
pid, fd = pty.fork()
if pid == 0:
    os.chdir(work)
    os.execvpe("claude", ["claude"], env)
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", a.rows, a.cols, 0, 0))


def pump(sec):
    end = time.time() + sec
    while time.time() < end:
        r, _, _ = select.select([fd], [], [], 0.1)
        if r:
            try:
                stream.feed(os.read(fd, 65536))
            except OSError:
                return


os.makedirs(a.salida, exist_ok=True)
for paso in a.pasos.split(","):
    partes = paso.split(":")
    espera, nombre = float(partes[0]), partes[-1]
    if len(partes) == 3:
        k = partes[1]
        os.write(fd, k[6:].encode() if k.startswith("texto=") else KEYS[k])
    pump(espera)
    rows = [[[screen.buffer[y][x].data, screen.buffer[y][x].fg, screen.buffer[y][x].bold] for x in range(a.cols)] for y in range(a.rows)]
    base = os.path.join(a.salida, f"{a.prefijo}_{nombre}")
    json.dump(rows, open(base + ".json", "w"))
    texto = "\n".join("".join(c[0] for c in r).rstrip() for r in rows)
    open(base + ".txt", "w").write(texto.replace(work, "~/ai-challenge"))
    print(f"===== {nombre} → {base}.json\n{texto}\n")
os.kill(pid, 9)
for cmd in a.despues:
    subprocess.run(cmd, shell=True, cwd=work, env=env)
