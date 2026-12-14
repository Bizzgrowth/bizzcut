# BidFlow — product film (≈5:57, 1920×1080, 60 fps, silent)

Premium, Apple-tier product film for construction companies. English. No audio.
Never mention costs, AI, models, APIs, "agent", tokens. Sell the product, not the machinery.
Real drawings only (assets/real, neutral title blocks). Project/client/company names are invented (lib/data.js).

## Arc
CHAOS (stack of drawings) → CONTROL (BidFlow reads, proves, organizes) → CLARITY (verified Scope of Work) → BRAND.

| # | file | dur | what we see |
|---|------|-----|-------------|
| 0 | a00-open | 21.2 | Macro rack-focus on real elevation ID-104 (LQ-1 slats) → pull back: pile of 63 real sheets → spread + bid emails floating (DOF) → sheets snap into a grid → collapse into one white sheet. Serif lines: "Every bid starts with a stack of drawings." / "63 sheets. Two PDFs. One deadline." / "What if every sheet read itself?" |
| 1 | a01-brand | 9.6 | White card opens to paper, BidFlow mark rises, windows light floor by floor, wordmark wipes. "Read every sheet. Prove every line." Camera dives into a lit window (screen fills with #7fa8dd). |
| 2 | a02-intake | ~30 | From window-blue → BidFlow app. Email arrives in the connected inbox → request row appears (Pending → Processing). Upload board: drop 2 PDFs, project fields, "What to extract" 18 categories, preset "Millwork + doors", steps Upload→Read→Draft→Review, "Upload and process". Screen-studio zooms following the cursor. |
| 3 | a03-reading | ~58 | Processing card (Step k of 10, live counters). Scanner sweeps real ID-104: real words light up as the beam passes, material tags pop as chips. Sheet classification: 63 thumbnails fly into PLAN / ELEV / SCHED columns (3D). Zones: rooms on real ID-103 light up with names; zone list. Items fly out into the Scope of Work. |
| 4 | a04-recon | ~28 | 2D reconstruction on ID-103: fade the sheet, walls (orange) trace, doors (blue) swing, rooms (green) fill with SF areas, millwork (amber) with LF, tags (pink). Layers separate in 3D (exploded stack) as camera orbits. Legend with counts. |
| 5 | a05-proof | ~36 | Validation chain on item 01 (LQ-1 slat wall, 13 LF): Room → Element → Material → Sheet → Elevation → Qty, each link flies to its real evidence. SOW with Verified / Needs review, Verified 86 %, breakdown bars, "Where to look", Open Questions (real document conflict). |
| 6 | a06-viewer | 22.6 | Contact sheet of real thumbnails (3D tilt) → lightbox → deep zoom on ID-104 (tiles sharpen) → strip / arrows → evidence overlay. (Its W-2 search, 16.6–26.0 of the authored timeline, is cut: 6b does search.) |
| 6b | a06b-find | 31 | Find on sheet, full-frame viewer. Ctrl+F; camera leans into the search box while typing, then the sheet flies and zooms to the exact printed word: "dishwasher" (1 match, ID-101) → "D10" (6 door tags, Enter hops, ID-102) → "CH-1" (41 tags, ID-103). Blue lower-third captions. |
| 7 | a07-search | ~30 | Inbox: search, status tabs with counts, Type / Source / Sort filters, rows reorder. Detected by category: search "D0", "Only tags found on drawings". Finish schedule search "walnut". |
| 8 | a08-bizz | 50 | Bizz avatar intro. Dock next to viewer. Q&A: what needs review (real conflict), where else W-2 appears (real counts per sheet) + "Show me", quantity from printed dimension (13'-0" → 13 LF), what changed v1→v2, draft email to client, analyze sheet. Captions stress that Bizz works on the open sheet and takes you there. |
| 9 | a09-deliver | ~20 | Excel export (DETAILED SCOPE OF WORK, Doors, Open Questions, Finish Schedule), SOW versions + restore, metrics, company workspaces & roles. |
| 10 | a10-finale | ~18 | Pile → one clean scope → logo. "Read every sheet. Prove every line. Bid with confidence." "Request a demo". Hold. |

## Conventions (all acts)
- Each act: `export default { name, dur, overlap?, draw(ctx, lt, env, t), mb?(lt) }`. `lt` = local time. Pure function of time — no state between frames.
- 1920×1080 design space. Fonts via `font(weight, px, 'display'|'body'|'mono'|'serif')`. Colours from `C` (lib/brand.js).
- 2D: `cam(ctx, {x, y, zoom, roll}, fn)`, `layer(ctx, blurPx, fn)` for focus blur, `paper(ctx, …)` background. UI primitives `pen(ctx)` (lib/ui.js), icons `icon.*`.
- 3D: lib/stage.js — `S.begin(bg)`, `S.plane(id, imageOrCanvas, {pos,size,rot,opacity,shadow,order})`, `S.surface(id,w,h,drawFn,key)` for UI drawn into textures, `S.render({pos,look,fov,roll,focus,aperture})` → canvas to drawImage. Plane ids must be unique per act (prefix them).
- Real sheets: lib/real.js — `drawReal(ctx, sheet, x, y, w)`, `place(sheet,x,y,w)` (pt→px), `words(sheet, 'W-2')` real word boxes in pt, `occurrences(code)`.
- Type: `headline(ctx, text, x, y, showing(lt, a, b), {size, fam, align, accent})`, `eyebrow`, `chapter(ctx, n, title, p)`.
- Motion: ease = cubic-bezier(.16,1,.3,1); inOut for camera; no linear moves; overlapping arrivals; no bouncing UI (overshoot ≤ 2 %).
- Copy: one short line per idea, max ~7 words. The product UI is the hero. English UI texts as in the product (see lib/data.js).
- Transitions are object-driven (a card becomes the next surface, camera pushes through an element). No crossfades between acts unless deliberate.
