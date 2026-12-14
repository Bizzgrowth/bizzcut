// SCENE 7 — HUMAN, vertical cut (62.0 → 80.5, 18.5 s, 1080×1920)
// 0–2.6 a breath: the engine's data drifts, slows and settles in soft focus. 3.0 climax: every bit flies home and the
// data becomes one tall board a person reads on a phone — the Verified ring on top (one tick per percent, 95 green),
// the breakdown per link, the Scope of Work with Verified / Needs review, the plan ID-103 with its 2D layer and the
// drawing set. The camera travels DOWN it (ring 5.9 → scope 8.1–9.3 → plan 10.5–11.6), then the whole board steps
// back. 13.0: BidFlow + "Read every sheet. / Prove every line." centred, large. Hold; from 17.4 the logo gives way
// and the camera heads for row 01's W-2 chip — scene "loop" picks up the same move.
import { C, font, logoMark, logoType, floorsAt, LOGO } from '../../lib/brand.js';
import { ease, prog, spring } from '../../lib/core.js';
import { layer, W, H } from '../../lib/flat.js';
import { T as tr } from '../../lib/lang.js';
import { drawBoard, drawField, camAt, camSpeed, boardFx } from '../../lib/v-human-board.js';

const CY = 815;                                         // centre of the content zone

function lockup(ctx, T) {
  const m = prog(T, 13.0, 13.9);
  if (m <= 0) return;
  const gone = ease(prog(T, 17.4, 18.15)), MARK = 168, TH = 104, TW = TH * LOGO.TYPE_W / LOGO.TYPE_H;
  const x0 = (W - (MARK + 40 + TW)) / 2, cy = CY - 190;
  ctx.save();
  ctx.globalAlpha *= 1 - gone; ctx.translate(0, -gone * 50);
  if (gone > 0) ctx.filter = `blur(${(gone * 8).toFixed(2)}px)`;
  const s = .72 + .28 * spring(m * 1.3, 9, .8);
  ctx.save(); ctx.translate(x0 + MARK / 2, cy); ctx.scale(s, s); ctx.globalAlpha *= ease(Math.min(1, m * 2));
  logoMark(ctx, -MARK / 2, -MARK / 2, MARK, floorsAt(T, 13.35, .28, .3)); ctx.restore();
  const wipe = ease(prog(T, 13.35, 14.3));
  ctx.save(); ctx.beginPath(); ctx.rect(x0 + MARK + 30, cy - 110, (TW + 40) * wipe, 220); ctx.clip();
  logoType(ctx, x0 + MARK + 40 - (1 - wipe) * 60, cy - TH / 2 + 4, TH); ctx.restore();
  // tagline: two phrases on two lines, the second in brand blue (narrated "Read every sheet." ~13.9, "Prove every line." ~15.4)
  const a = tr('tagline1'), b = tr('tagline2');
  ctx.letterSpacing = '-2px';
  ctx.font = font(600, 96, 'display');
  const fit = Math.min(1, 940 / Math.max(ctx.measureText(a).width, ctx.measureText(b).width)), size = 96 * fit;
  ctx.font = font(600, size, 'display');
  [[a, CY + 70, 13.85, C.ink], [b, CY + 70 + size * 1.18, 15.35, C.brand]].forEach(([str, ty, t0, col]) => {
    const p = ease(prog(T, t0, t0 + .8));
    if (p <= 0) return;
    const w = ctx.measureText(str).width;
    ctx.save(); ctx.beginPath(); ctx.rect(W / 2 - w / 2 - 30, ty - size * 1.05, w + 60, size * 1.4); ctx.clip();
    ctx.fillStyle = col; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'center'; ctx.globalAlpha *= p;
    ctx.fillText(str, W / 2, ty + (1 - p) * size * 1.05); ctx.restore();
  });
  // a hairline rule that draws under the tagline
  const r = ease(prog(T, 15.9, 16.9));
  if (r > 0) { ctx.fillStyle = C.lineS; ctx.fillRect(W / 2 - 220 * r, CY + 70 + size * 1.18 + 64, 440 * r, 2); }
  ctx.letterSpacing = '0px';
  ctx.restore();
}

function draw(ctx, t) {
  const T = t, cam = camAt(Math.max(T, 2.7)), fx = boardFx(T);
  ctx.fillStyle = C.paper; ctx.fillRect(0, 0, W, H);
  if (T > 2.9) layer(ctx, fx.blur, c => drawBoard(c, T, cam));
  if (fx.veil > 0) { ctx.fillStyle = `rgba(247,246,243,${fx.veil})`; ctx.fillRect(0, 0, W, H); }
  if (T < 4.6) drawField(ctx, T, cam);
  lockup(ctx, T);
}

export default {
  draw,
  // motion blur follows the camera's screen speed; the assembly (particles in flight) gets a little too
  mb: t => { if (t > 2.9 && t < 4.5) return 3; const v = t > 2.7 ? camSpeed(t) : 0; return v > 900 ? 5 : v > 450 ? 3 : 1; },
};
