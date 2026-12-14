// The shared frame that closes the loop: a macro on a real "W-2" tag in a row of walnut panels on ID-105.
// Frame 0 (scene read) and frame LOOP (scene loop) must both draw exactly drawSheetCam(ctx, HOOK.sheet, HOOK_CAM).
import { sheet, drawReal } from './real.js';
import { W, H } from './format.js';
import MACRO from '../assets/macro/id105-w2.json' with { type: 'json' };

export const HOOK = { sheet: sheet(MACRO.sheet), box: MACRO.box, c: [(MACRO.box[0] + MACRO.box[2]) / 2, (MACRO.box[1] + MACRO.box[3]) / 2] };
export const HOOK_CAM = { cx: HOOK.c[0], cy: HOOK.c[1], k: 6 };          // centre in sheet pt, screen px per pt

const macro = new Image(); macro.src = 'assets/macro/id105-w2.png';
export const macroReady = macro.decode().catch(() => {});

// a real sheet filling the screen through a 2D camera {cx, cy, k}; uses the 12 px/pt crop wherever it covers
export function drawSheetCam(ctx, s, { cx, cy, k }, { paper = '#ffffff' } = {}) {
  const ox = W / 2 - cx * k, oy = H / 2 - cy * k;
  ctx.fillStyle = paper; ctx.fillRect(Math.max(0, ox), Math.max(0, oy), Math.min(W, s.pt[0] * k), Math.min(H, s.pt[1] * k));
  drawReal(ctx, s, ox, oy, s.pt[0] * k);
  if (s === HOOK.sheet && k > 2.2 && macro.complete && macro.naturalWidth) {
    const [x0, y0, x1, y1] = MACRO.clip;
    ctx.save(); ctx.globalAlpha *= Math.min(1, (k - 2.2) / 1.2);
    ctx.drawImage(macro, ox + x0 * k, oy + y0 * k, (x1 - x0) * k, (y1 - y0) * k);
    ctx.restore();
  }
  return { ox, oy, k, p: (x, y) => [ox + x * k, oy + y * k], r: ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k] };
}

// Camera through the loop seam. tau = seconds relative to the seam (negative: end of scene "loop", positive: start
// of scene "read"). A slow, steady push-in that never stops at the seam, so the cut is invisible. Valid for |tau| <= 2.
export const hookCamAt = tau => ({ cx: HOOK_CAM.cx, cy: HOOK_CAM.cy, k: HOOK_CAM.k * Math.exp(.045 * tau) });
