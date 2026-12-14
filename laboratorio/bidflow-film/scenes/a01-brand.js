// ACT 1 — BRAND (≈9.5 s)
// The white sheet from act 0 opens into the page; the building mark rises, its windows light floor by
// floor, the wordmark wipes in, the promise lands. Then the camera dives into a lit window.
import { C, F, font, logoMark, logoType, floorsAt, LOGO } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, spring } from '../lib/core.js';
import { paper, cam } from '../lib/flat.js';
import { headline, showing, eyebrow } from '../lib/type.js';

const DUR = 9.6;
const MARK = 230, TH = 118, TW = TH * LOGO.TYPE_W / LOGO.TYPE_H, GAP = 54;
const X0 = (1920 - (MARK + GAP + TW)) / 2, CY = 450;
// centre of the top-right window of the mark (in its 24-unit box)
const WIN = [18.7, 9.3];

function draw(ctx, t) {
  // camera dive into the window at the end
  const dive = easeIn(prog(t, 8.2, 9.6));
  const markX = lerp(960 - MARK / 2, X0, inOut(prog(t, 2.5, 3.5)));
  const wx = markX + WIN[0] / 24 * MARK, wy = CY - MARK / 2 + WIN[1] / 24 * MARK;
  const zoom = Math.pow(80, dive);

  cam(ctx, { x: lerp(960, wx, Math.min(1, dive * 3)), y: lerp(540, wy, Math.min(1, dive * 3)), zoom }, () => {
    paper(ctx, { color: C.paper, grid: .55 * ease(prog(t, .6, 2)) });
    // the white card from act 0 grows into the page
    const open = inOut(prog(t, 0, 1.3));
    if (open < 1) {
      const w = lerp(1100, 2400, open), h = lerp(733, 1600, open);
      ctx.save(); ctx.globalAlpha = 1 - open;
      ctx.shadowColor = 'rgba(20,22,26,.22)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 24;
      ctx.fillStyle = '#ffffff'; ctx.fillRect(960 - w / 2, 540 - h / 2, w, h); ctx.restore();
      if (open < .5) { ctx.fillStyle = `rgba(255,255,255,${1 - open * 2})`; ctx.fillRect(0, 0, 1920, 1080); }
    }
    // mark: rises with a tiny settle, windows light bottom → top
    const m = prog(t, .9, 2.0);
    if (m > 0) {
      const s = .6 + .4 * spring(m * 1.4, 9, .78);
      ctx.save(); ctx.translate(markX + MARK / 2, CY + (1 - ease(m)) * 40); ctx.scale(s, s); ctx.globalAlpha = ease(Math.min(1, m * 2));
      logoMark(ctx, -MARK / 2, -MARK / 2, MARK, floorsAt(t, 1.6, .32, .35));
      ctx.restore();
    }
    // wordmark wipes out from behind the mark
    const wipe = ease(prog(t, 2.9, 4.0));
    if (wipe > 0) {
      ctx.save(); ctx.beginPath(); ctx.rect(X0 + MARK + GAP - 10, CY - 120, (TW + 30) * wipe, 240); ctx.clip();
      logoType(ctx, X0 + MARK + GAP - (1 - wipe) * 60, CY - TH / 2 + 4, TH);
      ctx.restore();
    }
  });
  if (dive < .02) {
    headline(ctx, 'Read every sheet. Prove every line.', 960, 700, showing(t, 4.2, 8.3, 1, .5), { size: 62, align: 'center', accent: 'Prove every line.' });
    eyebrow(ctx, 'Bid intake for contractors', 960, 790, showing(t, 4.9, 8.2, .8, .5), { align: 'center', color: C.ink2, size: 19 });
  }
  // the window fills the frame with its light
  if (dive > .55) { ctx.fillStyle = C.light; ctx.globalAlpha = clamp((dive - .55) / .45); ctx.fillRect(0, 0, 1920, 1080); ctx.globalAlpha = 1; }
}

export default { name: 'brand', dur: DUR, overlap: .02, draw, mb: t => t > 8.4 ? 4 : 1 };
