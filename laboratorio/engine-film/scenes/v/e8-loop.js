// SCENE 8 — LOOP, vertical cut (80.5 → 85.4, 4.9 s, 1080×1920)
// The camera keeps the move scene "human" started: it finds row 01 of the Scope of Work and its "W-2" chip (walnut
// end panels), centring it in the frame. The chip takes the walnut of the finish and its letters condense to the
// drawing's lettering; at 1.9 s the chip becomes a window onto ID-105, the printed W-2 tag sitting exactly where the
// chip's letters were. The board flies past the camera (a near plane, faster) while the sheet (far plane) eases into
// the hook's slow push-in. The last 0.5 s are only drawSheetCam(HOOK.sheet, hookCamAt(t − 4.9)): frame 4.9 is frame 0.
import { HOOK, drawSheetCam, hookCamAt } from '../../lib/loop.js';
import { ease, inOut, prog } from '../../lib/core.js';
import { layer, W, H } from '../../lib/flat.js';
import { drawSheetSoftVH } from '../../lib/v-human-sheet.js';
import { drawBoard, camAt, boardFx, layout, hermite, LOCK_T, LOCK_SLOPE, GLYPH } from '../../lib/v-human-board.js';

const DUR = 4.9, T0 = 18.5;                 // board clock: scene "human" started 18.5 s earlier
const OPEN = LOCK_T - T0;                   // 1.9 — the chip opens onto the sheet
const PURE = DUR - .5;                      // 4.4 — from here on, only the hook frame
const kEnd = hookCamAt(PURE - DUR).k, SLOPE_END = .045;

// sheet zoom (px per pt): locked to the chip's letters at OPEN, then decelerating into hookCamAt's push-in
const sheetK = t => Math.exp(hermite(t, OPEN, Math.log(layout().lockZoom * layout().kappa), LOCK_SLOPE, PURE, Math.log(kEnd), SLOPE_END));
// the board is a nearer plane: after the lock it zooms faster than the sheet and passes the camera
const passAt = t => 3.2 * prog(t, OPEN, 3.4) ** 2;

function draw(ctx, t) {
  if (t >= PURE) { drawSheetCam(ctx, HOOK.sheet, hookCamAt(t - DUR)); return; }
  const T = T0 + t, L = layout();
  const fx = {
    hl: ease(prog(t, .15, .75)),
    ring: prog(t, .55, 1.35),
    walnut: ease(prog(t, .5, 1.4)),
    squeeze: ease(prog(t, 1.0, 1.85)),
  };
  if (t < OPEN) {
    const b = boardFx(T);
    layer(ctx, b.blur, c => drawBoard(c, T, camAt(T), fx));
    if (b.veil > 0) { ctx.fillStyle = `rgba(247,246,243,${b.veil})`; ctx.fillRect(0, 0, W, H); }
    return;
  }
  // the drawing underneath, its W-2 centred where the chip's letters are
  const k = sheetK(t);
  drawSheetSoftVH(ctx, HOOK.sheet, { cx: HOOK.c[0], cy: HOOK.c[1], k });
  // the board above it, with the chip cut out as a window, flying past and dissolving
  const P = passAt(t), zoom = k / L.kappa * Math.exp(P), off = L.kappa * Math.exp(-P);
  const cam = { x: L.chipGlyph[0] - GLYPH.dx * off, y: L.chipGlyph[1] - GLYPH.dy * off, zoom, roll: 0, fz: 0, dof: 1, ay: H / 2 };
  // the window grows a little faster than the pass itself, so the UI rushes outward around it
  const alpha = 1 - inOut(prog(t, 2.85, 3.4)), blur = 12 * prog(t, 2.05, 3.2) ** 1.5, E = 1 + 1.4 * prog(t, 2.1, 3.4) ** 2;
  if (alpha > 0) layer(ctx, blur, c => drawBoard(c, T, cam, { ...fx, hole: E, chipApart: true, chipAlpha: 1 - ease(prog(t, OPEN, OPEN + .6)) }), alpha);
}

export default { draw, mb: t => t > OPEN + .25 && t < 3.7 ? 5 : 1 };
