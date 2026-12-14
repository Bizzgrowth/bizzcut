#!/usr/bin/env python3
"""Música original para la edición (kit/sonido/musica.py: sintetizada desde cero, sin samples ajenos → sin copyright).
Dura lo que dura la edición y queda puesta como música del proyecto.

    python musica.py <proyecto> '{"bpm": 109, "semilla": 7, "db": -15}'
"""
import os, subprocess
from proyecto import KIT, args, carpeta, cargar, duracion, op

nombre, a = args()
p = cargar(nombre)
dur = round(duracion(p) + 0.1, 2)
bpm, sem = a.get("bpm", 109), a.get("semilla", 7)
sal = os.path.join(carpeta(nombre), "medios", f"musica_{int(bpm)}_{sem}.wav")
print(f"… sintetizando {dur} s a {bpm} BPM", flush=True)
subprocess.run([os.path.join(KIT, "sonido", ".venv", "bin", "python"), os.path.join(KIT, "sonido", "musica.py"), sal,
                "--dur", str(dur), "--bpm", str(bpm), "--semilla", str(sem)], check=True)
op(nombre, "fijar", {"campo": "musica", "valor": {"archivo": sal, "db": a.get("db", (p.get("musica") or {}).get("db", -15)), "desde": 0,
                                                 "origen": f"sintetizada {bpm} BPM, semilla {sem}"}}, f"música original a {bpm} BPM")
print(f"✓ {sal}", flush=True)
