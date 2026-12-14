# Vertical cut (9:16, 1080×1920) — native layout for phones

The horizontal film (scenes/*.js, 1920×1080) is approved and delivered. The client rejected a cropped/reframed
vertical: the vertical cut must be AUTHORED for portrait — every scene re-composed so everything is visible and
readable on a phone. Same story, same beats, same clock (lib/timeline.js), same music and narration, same real
data, same visual language (STORYBOARD.md rules all still apply: no costs, no provider names, real data only,
light palette, product UI in English, narrative words via { en, es } + LANG).

## How it runs
- `?vertical=1` → lib/format.js sets W = 1080, H = 1920 for the whole engine (flat.js cam/paper/layer/grade,
  stage.js three.js renderer + camera aspect, lib/loop.js drawSheetCam centre). main.js then loads scenes/v/*.js
  (same names as scenes/*.js) at the same windows, and draws the push transitions between scenes itself.
- main.js draws the narration captions on top in the CAPTION ZONE y 1560–1800 (lib/v-captions.js). Keep all
  important content inside the CONTENT ZONE: x 60–1020, y 110–1520. The area under 1560 may hold background /
  ambient continuation only. A soft paper wash is drawn behind captions while a line is spoken.
- QA: `node tools/render.mjs --sheet a:b:step --cols 6 --workers 1 --query "vertical=1&only=<scene>" --dir frames/v-<scene>`
  and `--stills ...` (add `&lang=es` to check Spanish). ALWAYS --workers 1. Never render MP4s or the whole film.

## Layout principles (portrait)
- Re-flow, don't shrink: side-by-side panels become stacked (top/bottom); wide strips become 2–3 rows or a
  vertical column; tables show fewer columns or rotate to cards; the camera travels vertically more than sideways.
- Phone readability: UI body text ≥ 22 px, labels ≥ 18 px mono, headings 40–64 px, hero numbers ≥ 200 px.
  Fewer, bigger elements beat many small ones. Cards span ~920–960 px wide.
- Sheets are landscape (2592×1728 pt): show them as a band across the width, or zoomed into a portrait detail,
  or tilted in 3D; never a tiny full sheet with unreadable detail when the point is a detail.
- Keep the horizontal scene's best ideas, timing and real numbers; adapt camera moves to portrait.
- New code: scenes/v/<scene>.js and helpers in lib/v-<scene>-*.js. You may IMPORT horizontal helpers
  (lib/matrix-kit.js, lib/human-board.js, lib/links-net.js, lib/geometry-plan.js, lib/read-cam.js, …) but must not
  change their behaviour for the horizontal film (backward-compatible additions only, e.g. an optional parameter).
  Never edit scenes/*.js (horizontal), main.js, tools/*, lib/format.js, lib/timeline.js.
- Helpers that hard-code 960/540/1920/1080 are horizontal-only — use W/H from lib/flat.js or write a v- version.

## The loop in portrait
Frame 0 = frame 85.4 = drawSheetCam(ctx, HOOK.sheet, hookCamAt(0)) — now centred at (540, 960); the macro crop is
square (480×480 pt at 12 px/pt) so it covers the tall frame. Same rule as horizontal: nothing else on screen in
the first 0.5 s of read and the last 0.5 s of loop; continuous push-in through the seam. (Note: lib/read-cam.js
drawSheetSoft may assume 960/540 — use a W/H-correct variant in portrait.)
