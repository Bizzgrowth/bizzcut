# Reel "Editar con Claude" v4: Reel Studio + Claude

This brief replaces BRIEF_V3.md. PLAN_COMPLETO.md still holds for everything this brief does not change: rules, timings and safe zones.

## What happened with v3
Dayanne loved v3, and its quality is the standard to keep: `salida/editar_con_claude.mp4`, with scripts and layers in `v3/`. Two things change.

1. **The message.** The star is not "Claude" on its own. It is **our video editing tool, Reel Studio, driven by Claude**. Viewers have to see that the edit comes out of our editor, and how it works:
   - **It listens:** transcription, the waveform, words appearing with their timings.
   - **It detects:** silences and fillers, the best takes, her face and the safe zones.
   - **It cuts:** removes silences and bad takes on the timeline.
   - **It places subtitles:** in a spot that never covers her face.
   - **It crops** to 9:16 and follows her, adds zooms, transitions and effects.
   - **It reviews** the result frame by frame.

   It should look clearly promotional, with the same "buahhh" level as v3.
2. **The last second of Dayanne, 20.7–22.8 s,** shows her with her eyes closed: her worst moment. No shot of Dayanne may end, hold or have its key frame with her eyes closed or half closed. This applies to the whole reel, and especially to the closing shot.

## What NOT to do
- **Do not mention any audio tool.** It is a separate project we are not offering. No "clean audio", "remove noise", "voice enhancement" and the like.
- Listening, meaning transcription and finding where each word falls, is part of the editor and can be shown.
- Do not make it look like plain Claude does everything by itself. It is Claude + Reel Studio.
- Do not break anything v3 got right:
  - nothing over her face (0 frames);
  - never show the person in the background of the night takes;
  - subtle SFX, mix at −14 LUFS;
  - H.264 level 4.0 BT.709 via `kit/herramientas/render.js`;
  - "COMENTA «REEL»" CTA.

## Voice
Keep `voz/voz_reel.mp3` and its timings (`voz/voz_reel.json`), with no new voice. It still fits: "Lo editó Claude" (Claude, inside Reel Studio), "no abrí ni una sola app de edición" (she didn't touch anything; Claude drove the editor).

## How to show the editor (real captures first)
- **The tool is Reel Studio** (`/home/dikay/Documentos/reel-studio`):
  - React editor in `web/`;
  - API, MCP and CLI in `server/`;
  - read `AGENTS.md`, `docs/AI.md` and `docs/VISION.md` before you start.
- **Use the real interface,** with Dayanne's takes loaded in a **new project of your own**. Capture it with headless Chrome and animate the captures: 3D camera, zooms, cursor-free AI. Two ways to reach it:
  - the team VPS through the tunnel `http://127.0.0.1:5179`. The `reel-vps-tunnel` user service shows active, but it answered 000 just now, so check it;
  - the editor running locally.

  Constraints:
  - never touch other people's projects on the VPS;
  - never commit, push or deploy;
  - clean up any server or headless Chrome you start.
- **If a feature exists but has no visible UI** (for example face detection), draw it **as Reel Studio would show it**: same colours, fonts and brand (`web/src/brand`, `web/src/styles`), over the real capture. Do not invent a different style.
- **Visible product name:** "Reel Studio", as it appears in its own UI.
- **The Claude app is still the trigger.** Dayanne asks in the Claude app (Agent A's scenes in `escenas_app/`), Claude connects to Reel Studio, and the editor starts moving. Show the connection with tool calls visible in the chat (`reel_studio · transcribir`, `· cortar silencios`, `· subtitulos`…) and the editor reacting live.

## Shot-by-shot changes (adjust timings to the voice, ±80 ms)
| Time | v3 | v4 |
|---|---|---|
| 0–1.8 | REC + NO LO EDITÉ / YO | **Keep.** |
| 1.8–7.1 | Claude app → folder → reel_final | Same start, but Claude's reply shows the Reel Studio tool calls, and the zoom goes **into the Reel Studio editor** with the 14 takes loaded, not into a loose mp4 |
| 7.1–10.3 | 4 banners + AUTO-EDIT timeline (made up) | The AUTO-EDIT timeline becomes the **real Reel Studio timeline** (or a faithful reconstruction of it): words from the transcript appear as she says them, cuts close up the silences, the subtitle drops into its safe spot with a guide box around her face, and the 9:16 crop and zoom show visible guides. Keep the 1/4…4/4 counter and the banners |
| 10.3–13.4 | REFERENCIA + split MOODY/DUOTONO | Keep, framed as "Reel Studio copies the style" (style panel in the editor) |
| 13.4–15.1 | Wall of 48 + 80+ EFECTOS | Keep. Ideally the wall comes out of the Reel Studio effects catalogue |
| 15.1–17.4 | 0 APPS + crossed-out icons | Rethink: she didn't touch anything. Example: Reel Studio working on its own (cursor-free, items moving, "Claude editando…"), with "0 CLICS" or keep "0 APPS", whichever is clearer. Never put competitor brands on screen |
| 17.4–20.7 | Review 669 frames + APROBADO | Keep, but inside Reel Studio (review panel or frame strip in the editor) |
| 20.7–22.8 | CTA over Dayanne (eyes closed) | Same CTA, with a Dayanne shot where she has **her eyes open and looks good from start to finish**. Choose it with the detector (below) |

## Eye check (required)
`/tmp/bizzcut-tmp/isekai/puntuar.py` and `face_landmarker.task`, in the same folder, measure per frame:
- `eyeBlink` (closed eyes);
- `jawOpen`;
- head turn;
- sharpness.

Run it with `/home/dikay/Documentos/reel-studio/.venv/bin/python -I`. It already has scores for D1 and D3 every 0.5 s in `puntos.json`. Adapt it to cover every take you use.

**Rule:** in every Dayanne shot used, `eyeBlink < 0.35` on **all** frames of the stretch, not just on samples. Run it **on the final render** too, frame by frame over Dayanne's shots, and report the maximum per shot.

## Gates (before rendering the final)
1. **Storyboard first.** Full-resolution stills of every changed shot in `salida/storyboard_v4/`, plus a contact sheet. Send it to the coordinator and **wait for approval** before the final render.
2. **Final render** to `salida/editar_con_claude_v4.mp4`. Never overwrite the v3.
3. **Final checks:**
   - 2 fps sheet;
   - eyes check on Dayanne's shots;
   - face overlap = 0;
   - background person;
   - black or blank frames;
   - loudness.

## Machine (RX 560)
- Run heavy processes with `nice -n 15 ionice -c3`: render.js, ffmpeg, matting, mediapipe and Chrome. The user is working, and the last render left their browser unusable.
- Render with `kit/herramientas/render.js --workers 1` under `flock /tmp/bizzcut-rend.lock`.
- Never open videos in a player.
- When you finish, close every process you started: servers, Chrome, watchers, monitors.
