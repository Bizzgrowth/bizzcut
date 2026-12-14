# BidFlow — "From ink to evidence" (85.4 s loop, 1920×1080, 60 fps)

How BidFlow's engine turns a drawing set into a verified scope. English and Spanish versions with a cheerful
female narrator (audio is mixed separately — scenes are silent). Same visual language as ../bidflow-film:
light paper #f7f6f3, ink #15181c, brand blue #1b4d8f, light blue #7fa8dd; green = confirmed (C.ok), amber = needs
review (C.amber), violet = AI agents (C.violet). Fonts: Archivo (display), Hanken Grotesk (UI), JetBrains Mono (data),
Fraunces (serif accents). Premium, Apple-keynote calm; cinematic 2D camera, rack focus (lib/flat.js layer blur),
some 3D with a 2D look (lib/stage.js), motion blur via the act's mb(t). The user dislikes dark palettes.

## Rules (non-negotiable)
- Never show or say costs of any kind, and never name a provider or model (no Gemini, Claude, OpenAI…). Say "AI agents".
- Real material only: real sheets (lib/real.js: HERO sheets, their `words` with bboxes in pt, occurrences()),
  real geometry (assets/real/data.js `geometry` for ID-103: walls, doors, rooms, dims), real scope (lib/data.js SOW,
  FINISHES, DOORS, VERIFY {verified: 95}). No invented plans. Project/client names are the fictional ones in data.js.
- Product UI labels stay in English in both versions. Narrative on-screen words (rare — the narrator carries the
  story) must exist in both languages: define a local `{ en, es }` table in your scene and pick with LANG (lib/lang.js).
- No narrative captions/subtitles. Numbers, data labels and UI are welcome.
- Do not edit shared files (lib/*, main.js, tools/*, other scenes). New helpers go in lib/<scene>-*.js.
- QA renders: `node tools/render.mjs --sheet a:b:step --cols 4 --workers 1 --query only=<scene> --dir frames/<scene>`
  (and `--stills t1,t2 ...` for full-size checks). ALWAYS --workers 1 (the machine is short on memory). Never render
  the whole film or MP4s. With ?only=<scene> the scene's local t starts at 0.

## Clock (lib/timeline.js) — cuts land on music events
Video time v (s). Beat = 0.5805 s (103.4 BPM). Cuts are hard cuts on the beat; each scene starts and ends in motion.

| scene file | window (v) | music | narration (EN, start time) |
|---|---|---|---|
| e1-read | 0 → 15.62 | felt-piano intro, first note 0.62 | 1.0 "Every drawing set holds thousands of marks." · 7.9 "BidFlow reads every single one — exactly as it's printed, and exactly where it sits." |
| e2-links | 15.62 → 24.8 | sub-bass hit at 15.62, build | 16.2 "Then it connects them: every tag, every reference, every elevation, across the whole set." |
| e3-geometry | 24.8 → 33.8 | main groove | 25.4 "Walls, doors and rooms are rebuilt straight from the lines." |
| e4-agents | 33.8 → 41.0 | accent at 33.8 | 34.4 "AI agents propose the scope… and every line has to point to its proof." |
| e5-matrix | 41.0 → 53.12 | tension build; BIG IMPACT at 53.12 | 41.6 "The engine checks each claim against the page. Only what's printed gets confirmed." · 48.4 "Confirmed, over everything claimed. That's the number." |
| e6-second | 53.12 → 62.0 | full groove after the impact | 54.2 "Doubtful links get a second look — and the engine checks the checker, too." |
| e7-human | 62.0 → 80.5 | 62–64.6 near-silent breath; CLIMAX from 65.0 | 65.8 "What's left is a scope your whole team can trust." · 75.0 "BidFlow. Read every sheet. Prove every line." |
| e8-loop | 80.5 → 85.4 | climax tail, final chord 84.6 rings over the seam | — |

Spanish lines run 0.3–1.4 s longer; keep the key visual of each line on screen for the longer version.

## The loop (lib/loop.js)
Frame 0 = frame 85.4 = `drawSheetCam(ctx, HOOK.sheet, hookCamAt(0))`: a 12 px/pt macro of a real "W-2" tag in a
row of walnut panels on ID-105. Through the seam the camera is a slow push-in `hookCamAt(tau)` (tau = time from the
seam), so e8 ends with hookCamAt(tau → 0 from below) and e1 starts with hookCamAt(tau ≥ 0) — identical framing and
velocity, nothing else on screen at the seam (no overlays, no text) for the last 0.5 s of e8 and first 0.5 s of e1.

## Scenes — what the engine really does (from Prime's code; show it, don't explain it with text)
1. **read** (0–15.62). Macro W-2 (push-in continues ~1.5 s) → the camera pulls back across ID-105: the row of W-2,
   the elevation, the whole sheet, "thousands of marks". Then the ink turns into data: every printed word becomes
   its box (bbox in pt) with coordinates; characters group into words/spans (text + bbox + sheet). A sweep reads the
   sheet; counters tick (words on this sheet = real count; sheets 63). Page modes: vector text is read directly; a
   scanned page is read tile by tile (1800 px tiles, 120 px overlap) — show a scan being tiled. Ends: the sheet's
   words as a constellation of blue boxes, the paper image fading underneath.
2. **links** (15.62–24.8). Sheet numbers are read from title blocks (pattern like ID-105) and matched to the drawing
   index; pages sort into PLAN / ELEV / SCHED by their titles. Then the inverted index: token → every (sheet, box)
   where it is printed. "W-2" lights up across sheets with the real per-sheet counts (occurrences('W-2'): ID-105 ×27,
   ID-112 ×20, ID-110 ×12…), lines connect each occurrence; a "SEE ID-113" note links to the door schedule sheet;
   elevation callouts link a number to its view. Feels like a network forming.
3. **geometry** (24.8–33.8). Real ID-103 vector reading: thousands of line segments → paired parallel lines become
   walls (orange), arc + leaf become doors (blue swing), a flood fill from each room label becomes a room (green)
   with its area in SF (area_pt² × (scale/72)² / 144), a printed dimension confirms the scale. Then the 2D layer
   extrudes into 3D (walls rise, doors swing, rooms float as tinted floors) with an orbiting camera — 3D with a
   2D look. Ends close on the 3D model.
4. **agents** (33.8–41.0). The engine packs evidence — verbatim sheet text + the finish-schedule dictionary — into
   a package labelled "Evidence, not truth" (localized). It goes to the AI agents (abstract violet nodes, no faces,
   no brand). Agents return proposed scope lines (real SOW items), each carrying 2–5 quoted evidence strings,
   cited sheets and elevations.
5. **matrix** (41.0–53.12). The validation matrix: rows = scope items, columns = Room · Element · Material · Sheet ·
   Elevation (Qty separately). For each cell the engine checks the page: a ray runs from the cell to the quote on
   the real sheet; the quote must be printed there (vector text, conf ≥ 0.9 = strong evidence); material codes must
   match the finish schedule exactly; the elevation must be labelled on that sheet; quantities need a printed
   dimension. Cells resolve green (confirmed) or amber (review). One amber example. Then the number:
   confirmed ÷ all applicable claims, unweighted (qty excluded) — a counter climbs and LANDS "95%" exactly at 53.12.
6. **second** (53.12–62.0). Amber/doubtful claims go to a review agent with sheet crops. It returns verdicts
   (confirm / refute / abstain) with a quote + sheet + confidence. The engine re-checks the agent: the quote is
   searched on that sheet — found → the verdict holds (backed: quote, sheet, confidence ≥ 0.7); not printed →
   the verdict loses authority (struck through, stays in review). "The engine checks the checker."
7. **human** (62.0–80.5). 62–64.6: a breath — everything slows, data particles drift and settle. 65.0 (climax):
   the data assembles into what a person reads — the Verified ring (95%), breakdown bars per link, the Scope of
   Work list with Verified / Needs review pills, the plan with its 2D layer. Big, confident, beautiful. 75.0:
   BidFlow logo + "Read every sheet. Prove every line." (localized) — hold until ~79.5.
8. **loop** (80.5–85.4). Out of the logo/UI, the camera finds the "W-2" material chip on a scope line (walnut wall
   finish), dives into it; the chip's letters become the printed W-2 tag on ID-105; ends exactly on hookCamAt(tau → 0).
