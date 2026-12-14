// Shared machinery for scenes 4–6 (agents · matrix · second look): real quotes on real sheets, rays,
// sheet crops, abstract agent nodes, and the claim strip whose confirmed ÷ claimed lands on VERIFY.verified.
import { C, F, font } from './brand.js';
import { clamp, ease, inOut, lerp, prog, hash, TAU } from './core.js';
import { pen } from './ui.js';
import { sheet, drawReal } from './real.js';
import { SOW, VERIFY } from './data.js';

export const ITEMS = SOW.flatMap(z => z.items.map(it => ({ ...it, zone: z.zone })));
export const LINKS5 = ['Room', 'Element', 'Material', 'Sheet', 'Elevation'];

// ── real quotes ────────────────────────────────────────────────────────────
// find a printed phrase on a sheet: consecutive words on one line, or a callout that wraps onto the next line
export function allQuotes(s, phrase) {
  const toks = phrase.split(' '), W = s.words, out = [];
  for (const w0 of W) {
    if (w0[0] !== toks[0]) continue;
    const seq = [w0];
    for (let k = 1; k < toks.length; k++) {
      const p = seq[seq.length - 1];
      const nx = W.find(w => w[0] === toks[k] && Math.abs(w[2] - p[2]) < 3 && w[1] > p[3] - 2 && w[1] - p[3] < 22)
        ?? W.find(w => w[0] === toks[k] && w[2] - p[4] > -1 && w[2] - p[4] < 9 && Math.abs(w[1] - seq[0][1]) < 14);
      if (!nx) break;
      seq.push(nx);
    }
    if (seq.length !== toks.length) continue;
    const box = [Math.min(...seq.map(w => w[1])), Math.min(...seq.map(w => w[2])), Math.max(...seq.map(w => w[3])), Math.max(...seq.map(w => w[4]))];
    out.push({ text: phrase, box, c: [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2] });
  }
  return out;
}
export function findQuote(s, phrase, near = null) {
  const out = allQuotes(s, phrase);
  if (!out.length) return null;
  if (near) out.sort((a, b) => Math.hypot(a.c[0] - near[0], a.c[1] - near[1]) - Math.hypot(b.c[0] - near[0], b.c[1] - near[1]));
  return out[0];
}
// quote on sheet `no` (falls back to a region so a typo never breaks the film)
export function Q(no, phrase, near = null, cite = null) {
  const s = sheet(no), f = findQuote(s, phrase, near);
  if (!f) console.warn('quote not printed:', no, phrase);
  return { s, no, cite: cite ?? no, ...(f ?? { text: phrase, box: [0, 0, 40, 12], c: [20, 6] }), found: !!f };
}
export const TITLE_BLOCK = [2316, 1636, 2561, 1697];      // sheet number in the (neutral) title block, pt

// ── sheet crops / views ────────────────────────────────────────────────────
// sheet region [x0,y0,x1,y1] (pt) drawn into a screen rect of width w at (x, y); returns pt → px mapping
export function crop(ctx, s, [x0, y0, x1, y1], x, y, w, { r = 0, thumb = false, bg = '#fff' } = {}) {
  const k = w / (x1 - x0), h = (y1 - y0) * k;
  ctx.save(); ctx.beginPath(); r ? ctx.roundRect(x, y, w, h, r) : ctx.rect(x, y, w, h); ctx.clip();
  ctx.fillStyle = bg; ctx.fillRect(x, y, w, h);
  drawReal(ctx, s, x - x0 * k, y - y0 * k, s.pt[0] * k, { thumb });
  ctx.restore();
  return mapping(x - x0 * k, y - y0 * k, k, h);
}
// sheet seen through a rect R with (cx, cy) in pt at the rect centre, k px per pt
export function view(ctx, s, R, cx, cy, k, { thumb = false } = {}) {
  const ox = R.x + R.w / 2 - cx * k, oy = R.y + R.h / 2 - cy * k;
  ctx.save(); ctx.beginPath(); ctx.rect(R.x, R.y, R.w, R.h); ctx.clip();
  ctx.fillStyle = '#fff'; ctx.fillRect(Math.max(R.x, ox), Math.max(R.y, oy), Math.min(R.w, s.pt[0] * k), Math.min(R.h, s.pt[1] * k));
  drawReal(ctx, s, ox, oy, s.pt[0] * k, { thumb });
  ctx.restore();
  return mapping(ox, oy, k);
}
const mapping = (ox, oy, k, h) => ({ ox, oy, k, h, p: (a, b) => [ox + a * k, oy + b * k], r: ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k], c: ([a, b, c, d]) => [ox + (a + c) / 2 * k, oy + (b + d) / 2 * k] });

// evidence frame on a word: soft fill + crisp outline that draws itself
export function frame(ctx, r, p, col = C.brand, { pad = 5, lw = 2.5, fill = .13, radius = 3 } = {}) {
  if (p <= 0) return;
  const [x, y, w, h] = [r[0] - pad, r[1] - pad, r[2] + pad * 2, r[3] + pad * 2], per = 2 * (w + h);
  ctx.save();
  ctx.globalAlpha *= clamp(p * 3);
  ctx.fillStyle = col; ctx.globalAlpha *= fill; ctx.beginPath(); ctx.roundRect(x, y, w, h, radius); ctx.fill();
  ctx.globalAlpha /= fill;
  ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.setLineDash([per * ease(clamp(p)), per]); ctx.beginPath(); ctx.roundRect(x, y, w, h, radius); ctx.stroke();
  ctx.restore();
}

// ── rays ───────────────────────────────────────────────────────────────────
const bez = (a, c1, c2, b, u) => { const v = 1 - u; return [v * v * v * a[0] + 3 * v * v * u * c1[0] + 3 * v * u * u * c2[0] + u * u * u * b[0], v * v * v * a[1] + 3 * v * v * u * c1[1] + 3 * v * u * u * c2[1] + u * u * u * b[1]]; };
// a ray from a to b, drawn up to p (0..1); tail (0..1) erases from the start; a glowing head while travelling
export function ray(ctx, a, b, p, { color = C.brand, lw = 2, bend = .42, tail = 0, alpha = 1, head = true, glow = true, vertical = false } = {}) {
  if (p <= 0 || tail >= 1 || alpha <= 0) return;
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const c1 = vertical ? [a[0], a[1] + dy * bend] : [a[0] + dx * bend, a[1]], c2 = vertical ? [b[0], b[1] - dy * bend] : [b[0] - dx * bend, b[1]];
  const N = 40, u0 = tail, u1 = clamp(p);
  if (u1 <= u0) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.lineCap = 'round';
  const pts = []; for (let i = 0; i <= N; i++) pts.push(bez(a, c1, c2, b, lerp(u0, u1, i / N)));
  const path = () => { ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); };
  if (glow) { ctx.strokeStyle = color; ctx.globalAlpha *= .16; ctx.lineWidth = lw * 5; path(); ctx.stroke(); ctx.globalAlpha /= .16; }
  ctx.strokeStyle = color; ctx.lineWidth = lw; path(); ctx.stroke();
  if (head && p < 1) {
    const [hx, hy] = pts[pts.length - 1];
    const gr = ctx.createRadialGradient(hx, hy, 0, hx, hy, lw * 9); gr.addColorStop(0, color); gr.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = gr; ctx.globalAlpha *= .55; ctx.beginPath(); ctx.arc(hx, hy, lw * 9, 0, TAU); ctx.fill(); ctx.globalAlpha /= .55;
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(hx, hy, lw * 1.3, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
// a light pulse running along the full a→b ray at position u
export function pulse(ctx, a, b, u, { color = C.brand, r = 5, bend = .42, vertical = false } = {}) {
  if (u <= 0 || u >= 1) return;
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const c1 = vertical ? [a[0], a[1] + dy * bend] : [a[0] + dx * bend, a[1]], c2 = vertical ? [b[0], b[1] - dy * bend] : [b[0] - dx * bend, b[1]];
  const [x, y] = bez(a, c1, c2, b, u);
  const gr = ctx.createRadialGradient(x, y, 0, x, y, r * 3); gr.addColorStop(0, color); gr.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.save(); ctx.fillStyle = gr; ctx.globalAlpha *= Math.sin(u * Math.PI); ctx.beginPath(); ctx.arc(x, y, r * 3, 0, TAU); ctx.fill(); ctx.restore();
}

// ── AI agent: an abstract violet node (no face, no brand) ──────────────────
export function agentNode(ctx, x, y, r, t, { e = 1, seed = 0, a = 1, busy = 1 } = {}) {
  if (a <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= a;
  const breathe = 1 + Math.sin(t * 2.3 + seed * 2.1) * .025 * busy;
  // halo
  const hr = r * (2.2 + .5 * e) * breathe, halo = ctx.createRadialGradient(x, y, r * .6, x, y, hr);
  halo.addColorStop(0, `rgba(123,92,184,${.22 * e + .06})`); halo.addColorStop(1, 'rgba(123,92,184,0)');
  ctx.fillStyle = halo; ctx.beginPath(); ctx.arc(x, y, hr, 0, TAU); ctx.fill();
  // orbits
  for (let k = 0; k < 2; k++) {
    const rot = t * (k ? -.55 : .4) * busy + seed * 1.7 + k * 1.2, rx = r * (1.55 + k * .38), ry = r * (.62 + k * .2);
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot);
    ctx.strokeStyle = `rgba(91,63,140,${.22 + .12 * e})`; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, TAU); ctx.stroke();
    const sa = t * (1.3 + k * .5) * busy + seed * 3 + k * 2.4;
    ctx.fillStyle = k ? '#7b5cb8' : C.violet; ctx.beginPath(); ctx.arc(Math.cos(sa) * rx, Math.sin(sa) * ry, r * .085 + 1.5, 0, TAU); ctx.fill();
    ctx.restore();
  }
  // core
  const core = ctx.createRadialGradient(x - r * .35, y - r * .4, r * .05, x, y, r * breathe);
  core.addColorStop(0, '#b9a3e3'); core.addColorStop(.55, '#7b5cb8'); core.addColorStop(1, C.violet);
  ctx.shadowColor = 'rgba(60,40,100,.28)'; ctx.shadowBlur = r * .6; ctx.shadowOffsetY = r * .18;
  ctx.fillStyle = core; ctx.beginPath(); ctx.arc(x, y, r * breathe, 0, TAU); ctx.fill(); ctx.shadowColor = 'transparent';
  // processing arc
  ctx.strokeStyle = 'rgba(255,255,255,.85)'; ctx.lineWidth = Math.max(1.5, r * .07); ctx.lineCap = 'round';
  const a0 = t * 3.2 * busy + seed; ctx.beginPath(); ctx.arc(x, y, r * .62, a0, a0 + 1.1 + .9 * e); ctx.stroke();
  ctx.globalAlpha *= .45; ctx.beginPath(); ctx.arc(x, y, r * .62, a0 + Math.PI, a0 + Math.PI + .5 + .5 * e); ctx.stroke();
  ctx.restore();
}

// ── quote chip: “TEXT”  cite ───────────────────────────────────────────────
export function quoteChip(ctx, x, y, text, cite, { a = 1, size = 14, struck = 0, tone = 'violet', h = null } = {}) {
  const g = pen(ctx), fq = font(600, size, 'mono'), fc = font(500, size - 2.5);
  const qs = `“${text}”`, wq = g.width(qs, fq), wc = cite ? g.width(cite, fc) : 0, ph = h ?? size * 2.1;
  const w = wq + (cite ? wc + size * 1.2 : 0) + size * 1.4;
  if (a <= 0) return w;
  const [fg, bg, bd] = tone === 'violet' ? [C.violet, '#f4f0fa', 'rgba(91,63,140,.28)'] : tone === 'ok' ? [C.ok, C.okT, 'rgba(31,111,69,.3)'] : tone === 'amber' ? [C.amber, C.amberT, 'rgba(138,90,11,.3)'] : [C.ink2, C.slateT, C.lineS];
  g.alpha(a, () => {
    g.box(x, y - ph / 2, w, ph, 6, bg, bd, 1);
    g.text(qs, x + size * .7, y + .5, fq, fg);
    if (cite) g.text(cite, x + size * .7 + wq + size * .6, y + .5, fc, C.ink3);
    if (struck > 0) { ctx.strokeStyle = C.clay; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x + 6, y + 1); ctx.lineTo(x + 6 + (w - 12) * ease(clamp(struck)), y + 1); ctx.stroke(); }
  });
  return w;
}

// ── matrix cells ───────────────────────────────────────────────────────────
// st: 0 pending · 1 confirmed · 2 review · 3 checking. q = how resolved (0..1) for the pop
export function cell(ctx, x, y, s, st, { q = 1, t = 0, solid = true, a = 1, glyph = true } = {}) {
  if (a <= 0.001) return;
  const g = pen(ctx), r = Math.max(3, s * .22);
  ctx.save(); ctx.globalAlpha *= a;
  if (st === 0) g.box(x - s / 2, y - s / 2, s, s, r, C.track, C.lineS, 1);
  else if (st === 3) {
    g.box(x - s / 2, y - s / 2, s, s, r, C.tint, C.brand, 1.5);
    ctx.strokeStyle = C.brand; ctx.lineWidth = Math.max(1.5, s * .07); ctx.lineCap = 'round';
    ctx.beginPath(); ctx.arc(x, y, s * .22, t * 8, t * 8 + 4); ctx.stroke();
  } else {
    const pop = 1 + .18 * Math.sin(clamp(q) * Math.PI) ;
    const [fg, bg] = st === 1 ? [C.ok, C.okT] : ['#c48a2c', C.amberT];
    const sz = s * pop;
    g.box(x - sz / 2, y - sz / 2, sz, sz, r, solid ? fg : bg, solid ? null : fg, 1.2);
    if (glyph && s >= 14) {
      if (st === 1) g.check(x, y, s * .5, solid ? '#fff' : C.ok, ease(clamp(q * 1.4)));
      else { g.text('!', x, y + .5, font(800, s * .6, 'mono'), solid ? '#fff' : C.amber, 'center'); }
    }
  }
  ctx.restore();
}

// ── the claim strip: every applicable claim (scope lines + doors) × 5 links; qty measured apart ──
// rows of the scope: VERIFY.lines lines then VERIFY.doors doors. The first ten are the real SOW items (their
// chains); the rest are resolved deterministically so that confirmed ÷ claimed = VERIFY.verified exactly.
export const N_ITEMS = VERIFY.lines + VERIFY.doors;                 // 59
export const N_CLAIMS = N_ITEMS * 5;                                // 295
export const N_OK = Math.ceil(N_CLAIMS * VERIFY.verified / 100);    // 254 → 86.1 %
export const D06 = VERIFY.lines + 5;                                // index of door D06 (kitchen, double pocket)
export const STATE = (() => {
  const st = Array.from({ length: N_ITEMS }, () => [1, 1, 1, 1, 1]);
  ITEMS.forEach((it, i) => it.chain.slice(0, 5).forEach((v, j) => { st[i][j] = v === 1 ? 1 : 2; }));
  st[D06][0] = 2;
  let amb = st.flat().filter(v => v === 2).length;
  const weight = [.5, .8, 1.1, .45, 1.6];
  const pool = [];
  for (let i = ITEMS.length; i < N_ITEMS; i++) for (let j = 0; j < 5; j++) if (st[i][j] === 1 && !(i === N_ITEMS - 1)) pool.push([hash(i * 7.31 + j * 13.7) * weight[j], i, j]);
  pool.sort((a, b) => b[0] - a[0]);
  for (const [, i, j] of pool) { if (amb >= N_CLAIMS - N_OK) break; st[i][j] = 2; amb++; }
  return st;
})();
// scan order: item by item, link by link
export const ORDER = Array.from({ length: N_CLAIMS }, (_, k) => [Math.floor(k / 5), k % 5]);
export const CUM = (() => { let c = 0; return ORDER.map(([i, j]) => (c += STATE[i][j] === 1 ? 1 : 0)); })();
// scan index (float) at which the g-th confirmed claim is counted
export const indexOfOk = g => g <= 0 ? -1 : CUM.findIndex(c => c >= g);
export const qtyState = i => i < ITEMS.length ? (ITEMS[i].chain[5] === 1 ? 1 : 2) : (hash(i * 3.17) < .26 ? 2 : 1);

// layout of the strip (design space, also used by scene "second" for its first frames)
export const STRIP = { x0: 312, pitch: 25.6, cell: 19, y0: 664, rowGap: 27, qtyY: 818, labelX: 128 };
export const stripXY = (i, j) => [STRIP.x0 + i * STRIP.pitch, j === 5 ? STRIP.qtyY : STRIP.y0 + j * STRIP.rowGap];
export const NUM = { x: 960, y: 372, size: 236 };            // the big percentage (centre)
export const SUB_Y = 532;

// the strip card + row labels
export function stripFrame(ctx, a = 1, { qty = 1 } = {}) {
  const g = pen(ctx);
  g.alpha(a, () => {
    g.card(92, 600, 1736, 266, 14, { lift: .8 });
    LINKS5.forEach((l, j) => g.text(l, STRIP.labelX, STRIP.y0 + j * STRIP.rowGap, font(600, 14), C.ink2));
    g.alpha(qty, () => {
      ctx.save(); ctx.setLineDash([4, 5]); g.line(STRIP.labelX, STRIP.qtyY - 22, 1800, STRIP.qtyY - 22, C.lineS); ctx.restore();
      g.text('Qty', STRIP.labelX, STRIP.qtyY, font(600, 14), C.ink4);
      g.text('measured apart', STRIP.labelX + 34, STRIP.qtyY + 1, font(500, 11.5), C.ink4);
    });
  });
}

// the big number: value with a small "%"; s = scale about its centre
export function bigPercent(ctx, v, { x = NUM.x, y = NUM.y, size = NUM.size, s = 1, a = 1, color = C.ink, roll = 0 } = {}) {
  if (a <= 0.001) return;
  const g = pen(ctx), f = font(700, size, 'display'), fp = font(700, size * .4, 'display');
  const str = String(v), w = g.width(str, f, -size * .03), wp = g.width('%', fp), tot = w + wp + size * .04;
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.scale(s, s);
  const x0 = -tot / 2;
  if (roll > 0 && roll < 1) {
    // the last digit rolls in from below
    const prev = String(v - 1), keep = str.slice(0, -1), wk = g.width(keep, f, -size * .03);
    g.text(keep, x0, 0, f, color, 'left', -size * .03, 'middle');
    ctx.save(); ctx.beginPath(); ctx.rect(x0 + wk - 10, -size * .44, w - wk + 20, size * .88); ctx.clip();
    const u = ease(roll), d = size * .8;
    g.text(prev.slice(-1), x0 + wk, -u * d, f, color, 'left', -size * .03, 'middle');
    g.text(str.slice(-1), x0 + wk, (1 - u) * d, f, color, 'left', -size * .03, 'middle');
    ctx.restore();
  } else g.text(str, x0, 0, f, color, 'left', -size * .03, 'middle');
  g.text('%', x0 + w + size * .04, -size * .19, fp, C.ok, 'left', 0, 'middle');
  ctx.restore();
}

// soft paper veil for type over busy content
export function veil(ctx, x, y, w, h, a = .9, col = '243,241,236') {
  const gr = ctx.createRadialGradient(x + w / 2, y + h / 2, 0, x + w / 2, y + h / 2, Math.max(w, h) / 2);
  gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  ctx.fillStyle = gr; ctx.fillRect(x, y, w, h);
}
export { F };
