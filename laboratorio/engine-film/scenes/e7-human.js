// SCENE 7 — HUMAN (62.0 → 80.5, 18.5 s)
// 0–2.6 a breath: the engine's data drifts, slows and settles in soft focus. 3.0 climax: every bit flies home and
// the data becomes what a person reads — the Verified ring (one tick per percent, VERIFY.verified green), the breakdown per link,
// the Scope of Work with Verified / Needs review, the plan ID-103 with its 2D layer, the drawing set. The camera
// tours it (scope → ring → plan → whole board). 13.0 the board steps back: BidFlow + "Read every sheet. Prove every
// line." Hold; from 17.5 the logo gives way and the camera heads for row 01 — scene "loop" picks up the same move.
import { C, font, logoMark, logoType, floorsAt, LOGO } from '../lib/brand.js';
import { clamp, ease, easeIn, prog, spring } from '../lib/core.js';
import { layer } from '../lib/flat.js';
import { T as tr } from '../lib/lang.js';
import { drawBoard, drawField, camAt, boardFx } from '../lib/human-board.js';

const DUR = 18.5;

function lockup(ctx, T) {
  const m = prog(T, 13.0, 13.9);
  if (m <= 0) return;
  const gone = ease(prog(T, 17.4, 18.15)), MARK = 150, TH = 82, TW = TH * LOGO.TYPE_W / LOGO.TYPE_H, x0 = (1920 - (MARK + 40 + TW)) / 2, cy = 452;
  ctx.save();
  ctx.globalAlpha *= 1 - gone; ctx.translate(0, -gone * 40);
  if (gone > 0) ctx.filter = `blur(${(gone * 8).toFixed(2)}px)`;
  const s = .72 + .28 * spring(m * 1.3, 9, .8);
  ctx.save(); ctx.translate(x0 + MARK / 2, cy); ctx.scale(s, s); ctx.globalAlpha *= ease(Math.min(1, m * 2));
  logoMark(ctx, -MARK / 2, -MARK / 2, MARK, floorsAt(T, 13.35, .28, .3)); ctx.restore();
  const wipe = ease(prog(T, 13.35, 14.3));
  ctx.save(); ctx.beginPath(); ctx.rect(x0 + MARK + 30, cy - 90, (TW + 30) * wipe, 180); ctx.clip();
  logoType(ctx, x0 + MARK + 40 - (1 - wipe) * 50, cy - TH / 2 + 3, TH); ctx.restore();
  // tagline: two phrases, the second in brand blue (narrated "Read every sheet." ~13.9, "Prove every line." ~15.4)
  const f = font(600, 58, 'display'), a = tr('tagline1'), b = tr('tagline2');
  ctx.font = f; ctx.letterSpacing = '-1px';
  const wa = ctx.measureText(a).width, wb = ctx.measureText(b).width, gap = 26, tx = 960 - (wa + gap + wb) / 2, ty = 664;
  [[a, tx, 13.85, C.ink], [b, tx + wa + gap, 15.35, C.brand]].forEach(([str, x, t0, col]) => {
    const p = ease(prog(T, t0, t0 + .8));
    if (p <= 0) return;
    ctx.save(); ctx.beginPath(); ctx.rect(x - 20, ty - 70, ctx.measureText(str).width + 40, 96); ctx.clip();
    ctx.fillStyle = col; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left'; ctx.globalAlpha *= p;
    ctx.fillText(str, x, ty + (1 - p) * 62); ctx.restore();
  });
  // a hairline rule that draws under the tagline
  const r = ease(prog(T, 15.9, 16.9));
  if (r > 0) { ctx.fillStyle = C.lineS; ctx.fillRect(960 - 200 * r, ty + 52, 400 * r, 1.5); }
  ctx.letterSpacing = '0px';
  ctx.restore();
}

function draw(ctx, t) {
  const T = t, cam = camAt(Math.max(T, 2.7)), fx = boardFx(T);
  ctx.fillStyle = C.paper; ctx.fillRect(0, 0, 1920, 1080);
  if (T > 2.9) layer(ctx, fx.blur, c => drawBoard(c, T, cam));
  if (fx.veil > 0) { ctx.fillStyle = `rgba(247,246,243,${fx.veil})`; ctx.fillRect(0, 0, 1920, 1080); }
  if (T < 4.6) drawField(ctx, T, cam);
  lockup(ctx, T);
}

export default {
  draw,
  mb: t => (t > 4.6 && t < 5.7) || (t > 7.4 && t < 8.4) || (t > 9.4 && t < 10.6) || (t > 11.7 && t < 12.6) ? 5 : t > 2.9 && t < 4.5 ? 3 : 1,
};
