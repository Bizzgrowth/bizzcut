#!/bin/bash
# Música y SFX con ElevenLabs (la key viene de ~/.config/elevenlabs.env; no se imprime)
set -e; cd "$(dirname "$0")"; set -a; . ~/.config/elevenlabs.env; set +a
K="${ELEVENLABS_API_KEY:-$XI_API_KEY}"
sfx() { curl -s -X POST https://api.elevenlabs.io/v1/sound-generation -H "xi-api-key: $K" -H "Content-Type: application/json" \
  -d "{\"text\": \"$2\", \"duration_seconds\": $3, \"prompt_influence\": 0.6}" -o "$1.mp3"; file "$1.mp3"; }
if [ "$1" = musica ]; then
  curl -s -X POST "https://api.elevenlabs.io/v1/music" -H "xi-api-key: $K" -H "Content-Type: application/json" \
    -d '{"prompt": "Modern minimal deep house instrumental beat for a fast social media reel, 118 bpm, warm punchy kick, crisp hats, soft plucky synth, subtle bass, clean and bright, no vocals, constant groove from the first second, no long intro, ends on a beat that can loop", "music_length_ms": 25000}' -o musica.mp3
  file musica.mp3; exit
fi
sfx obturador "camera shutter click, single, crisp, short, modern mirrorless camera" 0.6
sfx grave "soft deep cinematic bass hit, short low boom, clean, no reverb tail" 1.0
sfx tijera "single scissors snip, crisp, close" 0.5
sfx sello "rubber stamp thud on paper, single hit" 0.6
sfx glitch "short soft digital glitch, subtle data stutter" 0.5
sfx tic "single soft UI tick, very short click" 0.5
