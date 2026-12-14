// BidFlow — 10-slide carousel (9:16, 1080×1920 design space, drawn at 2×). renderAt(n) draws slide n (1…10).
// Slides sit side by side on one strip: anything a slide draws in `over` also shows on its neighbours, so
// objects can cross the swipe seam.
import { loadFonts } from './lib/brand.js';
import { loadReal } from './lib/real.js';
import { macroReady } from './lib/kit.js';
import { W, H, DPR, finish } from './lib/kit.js';

import s01 from './slides/s01-cover.js';
import s02 from './slides/s02-stack.js';
import s03 from './slides/s03-intake.js';
import s04 from './slides/s04-read.js';
import s05 from './slides/s05-find.js';
import s06 from './slides/s06-links.js';
import s07 from './slides/s07-geometry.js';
import s08 from './slides/s08-proof.js';
import s09 from './slides/s09-bizz.js';
import s10 from './slides/s10-scope.js';

const SLIDES = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10];
export const DURATION = SLIDES.length;
const out = document.getElementById('out'), ctx = out.getContext('2d');

function renderAt(n) {
  const i = Math.min(SLIDES.length, Math.max(1, Math.round(n))) - 1;
  ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none'; ctx.globalCompositeOperation = 'source-over';
  ctx.save(); SLIDES[i].draw(ctx, i + 1); ctx.restore();
  for (const j of [i - 1, i, i + 1]) {
    if (!SLIDES[j]?.over) continue;
    ctx.save(); ctx.translate((j - i) * W, 0); SLIDES[j].over(ctx, j + 1); ctx.restore();
  }
  finish(ctx, i + 1);
}
const frameAt = async t => renderAt(t);

Object.assign(window, { renderAt, frameAt, DURATION });
window.READY = Promise.all([loadFonts(), loadReal(), macroReady]).then(() => {
  if (location.search.includes('capture')) return;
  let n = +(new URLSearchParams(location.search).get('n') ?? 1);
  const show = () => { renderAt(n); document.getElementById('info').textContent = `slide ${n} / ${DURATION}  ← →`; };
  addEventListener('keydown', e => {
    if (e.code === 'ArrowRight') n = Math.min(DURATION, n + 1);
    if (e.code === 'ArrowLeft') n = Math.max(1, n - 1);
    show();
  });
  show();
});
