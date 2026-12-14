#!/usr/bin/env bash
# generar.sh [escena ...] → tomas/<escena>.mp3 con previous_text/next_text de las vecinas
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p tomas
set -a; . ~/.config/elevenlabs.env; set +a
python3 - "$@" <<'PY'
import json, subprocess, sys
t = json.load(open("textos.json")); quien = sys.argv[1:] or [k for k, _ in t]
for i, (k, v) in enumerate(t):
    if k not in quien: continue
    args = ["python3", "tts.py", v, f"tomas/{k}.mp3"]
    if i > 0: args += ["--prev", t[i - 1][1]]
    if i < len(t) - 1: args += ["--next", t[i + 1][1]]
    subprocess.run(args, check=True)
PY
