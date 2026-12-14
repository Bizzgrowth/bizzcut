// Real drawing sheets (rendered by tools/prep.py with a neutral title block) and their word layer.
// Coordinates on a sheet are PDF points (hero set: 2592 × 1728 pt).
import { REAL } from '../assets/real/data.js';

export const HERO = REAL.hero;                       // the office fit-out set, 14 sheets
export const ARCH = REAL.arch;                       // base-building set, thumbnails only
export const ALL = [...HERO.map(s => ({ ...s, set: 'ID' })), ...ARCH.map(s => ({ ...s, set: 'ARCH', title: 'BASE BUILDING' }))];
export const sheet = no => HERO.find(s => s.no === no);

const IMG = {};
const load = src => IMG[src] ??= new Promise((ok, fail) => { const i = new Image(); i.onload = () => { IMG[src] = i; ok(i); }; i.onerror = () => fail(new Error('missing ' + src)); i.src = src; });
export const img = src => IMG[src] instanceof Image ? IMG[src] : null;

export function loadReal() {
  const srcs = [...HERO.flatMap(s => [s.img, s.thumb, s.hi].filter(Boolean)), ...ARCH.map(s => s.thumb)];
  return Promise.all(srcs.map(src => load(src).catch(() => null)));
}

// sheet s drawn with its top-left at (x, y) and width w px; pick the sharpest raster for the on-screen size
export function drawReal(ctx, s, x, y, w, { thumb = false } = {}) {
  const h = w * s.pt[1] / s.pt[0], pxPerPt = w / s.pt[0];
  let im = thumb ? img(s.thumb) : null;
  if (!im) {
    const want = pxPerPt * pixelScale(ctx);
    im = (s.hi && want > s.base * 1.05 && img(s.hi)) || img(s.img) || img(s.thumb);
  }
  if (!im) { ctx.fillStyle = '#fff'; ctx.fillRect(x, y, w, h); return; }
  // draw only the visible part of very large rasters
  const t = ctx.getTransform(), inv = t.inverse(), cw = ctx.canvas.width, ch = ctx.canvas.height;
  const corners = [[0, 0], [cw, 0], [0, ch], [cw, ch]].map(([a, b]) => [inv.a * a + inv.c * b + inv.e, inv.b * a + inv.d * b + inv.f]);
  const vx0 = Math.min(...corners.map(c => c[0])), vx1 = Math.max(...corners.map(c => c[0])), vy0 = Math.min(...corners.map(c => c[1])), vy1 = Math.max(...corners.map(c => c[1]));
  const cx0 = Math.max(x, vx0), cx1 = Math.min(x + w, vx1), cy0 = Math.max(y, vy0), cy1 = Math.min(y + h, vy1);
  if (cx1 <= cx0 || cy1 <= cy0) return;
  const sx = im.width / w, sy = im.height / h;
  ctx.drawImage(im, (cx0 - x) * sx, (cy0 - y) * sy, (cx1 - cx0) * sx, (cy1 - cy0) * sy, cx0, cy0, cx1 - cx0, cy1 - cy0);
}
// how many device pixels one user unit covers under the current transform
export const pixelScale = ctx => { const m = ctx.getTransform(); return Math.hypot(m.a, m.b); };

// placement helper: a sheet at (x, y, w) → pt to px mapping
export function place(s, x, y, w) {
  const k = w / s.pt[0];
  return { x, y, w, h: s.pt[1] * k, k, p: (px, py) => [x + px * k, y + py * k], r: ([a, b, c, d]) => [x + a * k, y + b * k, (c - a) * k, (d - b) * k] };
}

// words on a sheet matching a test (string = exact, regex = match)
export function words(s, test) {
  const f = typeof test === 'string' ? w => w[0] === test : test instanceof RegExp ? w => test.test(w[0]) : test;
  return s.words.filter(f).map(([text, x0, y0, x1, y1]) => ({ text, box: [x0, y0, x1, y1], c: [(x0 + x1) / 2, (y0 + y1) / 2] }));
}
// how many times a code is printed on each hero sheet
export function occurrences(code) {
  return HERO.map(s => ({ no: s.no, title: s.title, n: s.words.filter(w => w[0] === code).length })).filter(o => o.n > 0).sort((a, b) => b.n - a.n);
}
