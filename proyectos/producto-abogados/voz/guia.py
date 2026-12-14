#!/usr/bin/env python3
"""Voz GUÍA (solo para medir tiempos; no se entrega): una toma por bloque con texto anterior/siguiente.
Uso: python3 guia.py [escena ...]  → guia/<escena>.mp3 + .json (alineación por carácter)."""
import json, os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(f"{A}/bloques.json"))
sel = sys.argv[1:]
for i, (esc, txt) in enumerate(B):
    if sel and esc not in sel: continue
    prev = B[i - 1][1] if i else ""
    nxt = B[i + 1][1] if i + 1 < len(B) else ""
    cmd = [sys.executable, f"{A}/tts.py", txt, f"{A}/guia/{esc}.mp3", "--seed", "7"]
    if prev: cmd += ["--prev", prev]
    if nxt: cmd += ["--next", nxt]
    subprocess.run(cmd, check=True)
