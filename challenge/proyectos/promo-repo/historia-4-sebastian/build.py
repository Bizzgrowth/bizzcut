#!/usr/bin/env python3
"""Construye todas las escenas del día (escenas/NN_nombre.py → NN_nombre.html). Uso: python3 build.py [NN_nombre ...]"""
import glob, os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
nombres = sys.argv[1:] or sorted(os.path.basename(p)[:-3] for p in glob.glob("escenas/[0-9]*.py"))
for n in nombres:
    subprocess.run([sys.executable, f"escenas/{n}.py"], check=True)
