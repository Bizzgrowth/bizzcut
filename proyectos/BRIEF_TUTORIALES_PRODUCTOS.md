# Tutoriales extendidos de los 4 productos (16:9, voz real de Dayanne)

The user is asleep. The 4 videos must be **finished, validated and delivered** by morning (Colombia; today the product launches on Whop). The user's words: "que realmente tenga todo sentido, que realmente sí modifiquen, que la modifiquen para bien, que se vean súper bien… que se vea realista todo el uso… 16:9, no formato celular". Treat this as a final deliverable, not a draft.

## Inputs (per product, `P` = ecommerce | estetica | constructora | abogados)
- Voice (one continuous block, ~2:02): `bizzcut/proyectos/producto-P/tutorial/voz/voz.mp3`
- Exact text spoken: `producto-P/tutorial/voz/texto.md` (the voice was generated from this; bracket tags were already removed).
- Word timestamps (faster-whisper): `producto-P/tutorial/voz/voz.json` (format `[{s,e,t,w:[[ini,fin,palabra,prob]…]}]`). Whisper may mis-hear words; the text is the truth, the timestamps give the timing.
- Your own short promo project for this product (`producto-P/video/`, captures, `capturar*.js`, scenes, `repo/`): reuse everything you can.
- **Approved reference for this exact format:** `bizzcut/proyectos/tutorial-crm/` (`guion.md` = what is on screen per voice block; `video/escenas/v3_*` + `video/v3_*.html` = the approved v3 scenes; `salida/tutorial_crm.mp4`). Look at its frames (`salida/hoja_1fps`, `v3_storyboard.jpg`) before you design anything.

## What the video is
A **real usage tutorial on a Mac at full screen**, following the voice line by line. "What it solves" was already covered by the promo; here we SEE it being installed, used and adapted to another business by asking Claude Code.

Rough arc (the voice dictates the exact order and timing; each product's text differs):
1. **GitHub:** Safari, the real repo page (open on the README, never on the repo root's commit row/CI marks), scroll, Code → copy URL.
2. **Terminal:** `git clone …`, `cd`, `code .` → VS Code with the repo.
3. **Claude Code in VS Code's terminal:** the user's exact request from the voice; Claude reads the README, runs the installer (real commands/output from the repo's `instalar.sh` and seed scripts for this product), hits and fixes a realistic error, ends with the URLs + where the passwords are (no real secrets shown).
4. **The demo panel (real captures):** the screens the voice names, in that order.
5. **The adaptation, done for real.** This is the heart of the video and must be REAL and must look GOOD:
   - Make a separate local working copy of the product for the adapted brand (e.g. `producto-P/tutorial/marca/` as a git worktree or clone on a local branch; never commit to main, never push, never touch GitHub).
   - Actually apply what the voice says Claude is asked to do: name, logo, palette, typography, renamed modules (via the repo's real mechanisms: `negocio.json`, i18n, styles, `public/marca`, PDF logo folder for constructora…), hidden modules, the new catalog/services/partidas/stages/team/hours loaded as real records, the AI's tone/knowledge/rules written in the real "Inteligencia artificial" screens. Then rebuild and capture the real result.
   - **Brand quality bar:** design a proper, professional brand per business: a clean logo (SVG, simple mark + wordmark, nothing childish or clip-art), a coherent palette that fits the industry, a good font. Plausible, believable catalog data (real-world product/service names and local Colombian prices in COP). It must look like a product someone would pay for, at least as polished as the original.
   - The Claude Code scenes show the requests from the voice and a plausible, accurate summary of the files Claude actually changed (the ones you really changed).
6. **The test** the voice describes (the Probar tab / simulator), with a reply consistent with the REAL adapted data (real prices, real stock, real free slots). If no LLM key is available in the stack, compose the reply from the real data and show it in the real UI; never invent numbers that contradict what is on screen.
7. **WhatsApp + AI provider:** the real connection screen (QR via Evolution/Chatwoot, or the Meta option), as in tutorial-crm. Mention of "base limpia" is just voice.
8. **Close:** the voice's last sentence over the adapted product looking its best (e.g. before → after). No repo-link scene is required (that line was removed), no forbidden phrase ("Porque el futuro de los negocios…").

## Visual rules (non-negotiable)
- 16:9 1920×1080, 30 fps. Real macOS screens at full screen (kit components: Safari, Terminal, VS Code, Claude Code in `ai_challenge/kit/`), cursor, clicks, gentle moderate zooms with context. No AI-Challenge style (no cream background, no cards/pills/lámina), no "phone format", no cropped fragments floating on a background.
- Every change on screen lands on the word that says it (use `voz.json`). Slow enough to understand what happens; no dead frozen stretches longer than ~3 s.
- Real captures over inventions. No personal data, fictitious but believable people/phones. Never mention or show Jonathan. Don't show real secrets/keys.
- Lessons already paid for: open on README not repo root; the iPhone (if any) must not cover the sidebar; zoom must not cut the sidebar mid-label; cursor must click the row that the dialog then shows.

## Audio and output
- Keep Dayanne's voice untouched and continuous (you may insert at most a few short silences ≤1 s at sentence boundaries if an action really needs room; prefer not to).
- Final: H.264 via `ai_challenge/kit/herramientas/render.js --workers 1` (static-frame reuse is on by default), then mux the voice: two-pass loudness to −14 LUFS (`volume` + `alimiter=limit=0.84`), AAC 192k 48 kHz, ~0.5 s lead-in and ~1 s tail.
- Deliver to `bizzcut/proyectos/producto-P/salida/P_tutorial.mp4` (ecommerce → `ecommerce_tutorial.mp4`, etc.), plus `salida/tutorial_hoja_1fps.jpg` (1 fps contact sheet) and a short `producto-P/tutorial/guion.md` like tutorial-crm's (time ranges, voice, what is on screen).

## Machine (RX 560, 15 GB RAM: be careful)
- Docker app stacks: **only one at a time on the whole machine**, under `flock /tmp/bizzcut-app.lock`. Other agents need it too: hold it only while capturing, do your captures in as few sessions as possible, `docker compose down` (keep volumes) before releasing. Don't start other projects' containers (academy, bizzchat, bidstimate, inmobiliaria… must stay stopped; `sr-postgres` is not ours).
- Renders: only `render.js --workers 1` under `flock /tmp/bizzcut-rend.lock` with `nice -n 15 ionice -c3`. Heavy builds also with nice/ionice.
- Never open videos in a player; review with ffmpeg frames/contact sheets.
- No commits/pushes/PRs on Bizzgrowth repos. CI red marks are ignored and never mentioned.

## Gates (report to the coordinator with SendMessage, then continue unless told otherwise)
1. **Adaptation gate:** after the adapted brand is captured, send the paths of a contact sheet with the original panel vs the adapted panel (main screens) + the logo. Wait for "OK" or corrections (the coordinator answers quickly; if no answer in 20 minutes, continue).
2. **Final:** after the full video is muxed and you checked it yourself frame by frame at every scene boundary and at each key word, report the final path, duration, LUFS, and anything you are unsure about. "Entregar sin pendientes": fix everything you see before reporting.

## Never delete
No rm / rm -rf / unlink / git clean / docker rm / volume rm / prune / find -delete: each delete pops a confirmation the user can't answer, and you'd be blocked. Overwrite, use new names, or `mv` to `/tmp/bizzcut-papelera/`. `docker compose down` without `-v`.
