// SCENE 5 — MATRIX (41.0 → 53.12, 12.12 s).
// 0.6 "The engine checks each claim against the page. Only what's printed gets confirmed."
// 7.4 "Confirmed, over everything claimed. That's the number."
// The validation matrix: rows = scope lines, columns = Room · Element · Material · Sheet · Elevation (+ Qty apart).
// Each cell fires a ray to the quote on the real sheet; printed → green, not → amber (the real reception-desk
// conflict: elevation 5 sends the details to ID-113, the door schedule). Then the matrix transposes into the strip of
// every claim (scope lines + doors), a scan counts confirmed ÷ claimed, and the counter climbs, ticking on the beats,
// toward VERIFY.verified (95) — which lands on the music's impact, the first frame of the next scene.
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, keys, hash, TAU } from '../lib/core.js';
import { paper, cam, layer } from '../lib/flat.js';
import { pen } from '../lib/ui.js';
import { sheet } from '../lib/real.js';
import { FINISHES, VERIFY } from '../lib/data.js';
import {
  ITEMS, LINKS5, Q, TITLE_BLOCK, allQuotes, view, crop, frame, ray, pulse, cell, quoteChip,
  STATE, N_ITEMS, N_CLAIMS, N_OK, CUM, indexOfOk, qtyState, STRIP, stripXY, stripFrame, NUM, SUB_Y, bigPercent,
} from '../lib/matrix-kit.js';

const DUR = 12.12;
const S103 = sheet('ID-103'), S104 = sheet('ID-104'), S113 = sheet('ID-113');

// ── layout ─────────────────────────────────────────────────────────────────
const MX = { x: 64, y: 108, w: 972, h: 864 };
const ROW0 = MX.y + 168, PITCH = 68, CELL = 36;
const colX = j => j < 5 ? MX.x + 478 + j * 82 : MX.x + 912;
const rowY = i => ROW0 + i * PITCH;
const VP = { x: 1084, y: 108, w: 772, h: 864 };
const SA = { x: VP.x + 14, y: VP.y + 64, w: VP.w - 28, h: VP.h - 78 };
const SHORT = ['Lacquered slat feature wall', 'Reception desk', 'Walnut slat wall', 'Open storage wall', 'Kitchen base & tall cabinets',
  'Stone countertop & backsplash', 'Dining table', 'Walnut tambour wall', 'Felt acoustic wall panels', 'Vanity cabinet'];

// ── the detailed checks (rows 1 and 2), on real words ──────────────────────
const LQ = allQuotes(S104, 'LQ-1');
const LQBOX = [LQ[0].box[0], LQ[0].box[1], LQ[LQ.length - 1].box[2], LQ[0].box[3]];
const qE = Q('ID-103', 'ENTRANCE'), q78 = Q('ID-104', '7&8'), qEl2 = Q('ID-104', 'OFFICE ELEVATION', [600, 437]), q13 = Q('ID-104', "13'-0\"");
const qMill = Q('ID-104', 'MILLWORK', [1145, 1515]), qW2 = Q('ID-104', 'W-2', [1232, 1494]), qSee = Q('ID-104', 'SEE ID-113'), qDS = Q('ID-113', 'DOOR SCHEDULE');
const CK = [
  { i: 0, j: 0, t: .75, s: S103, box: qE.box, v: [1575, 560, .95], read: ['“ENTRANCE”', 'vector text · conf 1.00'] },
  { i: 0, j: 1, t: 1.3, s: S104, box: q78.box, v: [1250, 330, .82], read: ['“7&8 ID-112”', 'slat details · vector · 1.00'] },
  { i: 0, j: 2, t: 1.85, s: S104, box: LQBOX, many: LQ, v: [1290, 300, 1.05], read: ['“LQ-1” × 9', 'exact match · finish schedule'] },
  { i: 0, j: 3, t: 2.4, s: S104, box: TITLE_BLOCK, v: [2060, 1330, .5], read: ['ID-104 · ELEV', 'title block · drawing index'] },
  { i: 0, j: 4, t: 2.95, s: S104, box: [520, 429, 651, 455], v: [760, 360, .98], read: ['“OFFICE ELEVATION 2”', 'labelled on ID-104'] },
  { i: 0, j: 5, t: 3.45, s: S104, box: q13.box, v: [1270, 395, 1.3], read: ['“13\'-0\"”', 'printed dimension → 13 LF'] },
  { i: 1, j: 0, t: 3.85, s: S103, box: qE.box, v: [1575, 560, .95], read: ['“ENTRANCE”', 'vector text · conf 1.00'] },
  { i: 1, j: 1, t: 4.12, s: S104, box: qMill.box, v: [1175, 1528, 1.25], read: ['“MILLWORK”', 'elevation 5 · vector · 1.00'] },
  { i: 1, j: 2, t: 4.38, s: S104, box: qW2.box, v: [1175, 1528, 1.25], read: ['“W-2”', 'exact match · finish schedule'] },
  { i: 1, j: 3, t: 4.68, s: S104, box: qSee.box, v: [1150, 1525, 1.7], read: ['“SEE ID-113”', 'details are sent to ID-113 …'], hold: true },
  { i: 1, j: 3, t: 5.5, lead: .36, s: S113, box: qDS.box, v: [330, 250, 1.05], read: ['ID-113 · DOOR SCHEDULE', 'not the desk details'], res: 2 },
];
CK.forEach(c => { c.res ??= c.hold ? 0 : 1; });
const resolveT = c => c.t + .42;
const MOS0 = 6.05;                            // the viewport opens up into nine sheets
const WHY = [5.75, 6.55];

// ── the bulk pass (rows 2–10) on a mosaic of nine real sheets ──────────────
const MOS = ['ID-103', 'ID-104', 'ID-105', 'ID-106', 'ID-107', 'ID-108', 'ID-109', 'ID-110', 'ID-111'];
const TILE_W = 232, TILE_H = TILE_W * 1728 / 2592;
const tileXY = k => [SA.x + 9 + (k % 3) * (TILE_W + 11), SA.y + 150 + Math.floor(k / 3) * (TILE_H + 44)];
const ROOMW = { ENTRANCE: 'ENTRANCE', 'CONFERENCE ROOM': 'CONFERENCE ROOM', KITCHEN: 'KITCHEN', 'PRINCIPAL OFFICES': 'PRINCIPAL', 'OPEN DESK AREA': 'OPEN DESK AREA', WC: 'WC' };
const pick = (no, phrase, n = 0, near = null) => { const s = sheet(no); const all = allQuotes(s, phrase); if (near) return Q(no, phrase, near); return all.length ? { no, s, ...all[Math.min(n, all.length - 1)] } : null; };
const BULK = [];
ITEMS.forEach((it, i) => {
  if (i === 0) return;
  const E = it.elev, t0 = i === 1 ? 6.35 : 6.42 + (i - 2) * .1;
  const tg = [
    pick('ID-103', ROOMW[it.zone] ?? 'ENTRANCE'),
    pick(E, it.spec[0], 0) ?? pick(E, 'ELEVATION'),
    pick(E, it.spec[it.spec.length - 1], 1) ?? pick(E, it.spec[0], 1),
    { no: E, box: TITLE_BLOCK },
    i === 5 ? pick(E, 'KITCHEN ELEVATION', 0, [1880, 1276]) : i === 1 ? pick(E, 'OFFICE ELEVATION', 0, [600, 1672]) : pick(E, 'ELEVATION', 0),
  ];
  for (let j = i === 1 ? 4 : 0; j < 5; j++) BULK.push({ i, j, t: t0 + j * .045, tg: tg[j], res: STATE[i][j] });
  if (i > 1) BULK.push({ i, j: 5, t: t0 + .3, tg: null, res: qtyState(i) });
});

// state of a matrix cell at t (detailed phase): 0 pending, 3 checking, 1/2 resolved; q = resolve progress
function cellAt(i, j, t) {
  const all = [...CK.filter(c => c.i === i && c.j === j), ...BULK.filter(b => b.i === i && b.j === j)];
  if (i === 1 && j === 4) all.splice(0, all.length, BULK.find(b => b.i === 1 && b.j === 4));
  if (!all.length || t < all[0].t) return [0, 0];
  const last = all[all.length - 1], end = last.tg !== undefined ? last.t + .34 : resolveT(last);
  if (t < end) return [3, 0];
  return [last.res === 2 ? 2 : 1, prog(t, end, end + .5)];
}

// ── viewport camera ────────────────────────────────────────────────────────
const VIEWS = [{ t: -.4, s: S103, v: [1500, 640, .62] }, ...CK.map(c => ({ t: c.t, s: c.s, v: c.v, lead: c.lead ?? .44 }))];
function viewAt(t) {
  let n = 0; while (n < VIEWS.length - 1 && t >= VIEWS[n + 1].t - VIEWS[n + 1].lead) n++;
  const cur = VIEWS[n], nxt = VIEWS[n + 1];
  const drift = 1 + (t - cur.t) * .012;
  if (!nxt || t < nxt.t - nxt.lead) return [{ s: cur.s, cx: cur.v[0], cy: cur.v[1], k: cur.v[2] * drift, a: 1 }];
  const u = inOut(prog(t, nxt.t - nxt.lead, nxt.t - .04));
  if (cur.s === nxt.s) {
    const d = Math.hypot(nxt.v[0] - cur.v[0], nxt.v[1] - cur.v[1]), dip = clamp(d / 1400) * .8 * Math.sin(u * Math.PI);
    return [{ s: cur.s, cx: lerp(cur.v[0], nxt.v[0], u), cy: lerp(cur.v[1], nxt.v[1], u), k: Math.exp(lerp(Math.log(cur.v[2] * drift), Math.log(nxt.v[2]), u) - dip), a: 1 }];
  }
  return [{ s: cur.s, cx: cur.v[0], cy: cur.v[1], k: cur.v[2] * drift * (1 - .25 * u), a: 1 }, { s: nxt.s, cx: nxt.v[0], cy: nxt.v[1], k: nxt.v[2] * (1.25 - .25 * u), a: u }];
}

// keep the view on the paper (no empty band past the sheet edge)
function clampView(V) {
  const hw = SA.w / 2 / V.k, hh = SA.h / 2 / V.k, [W, H] = V.s.pt;
  return [hw * 2 >= W ? W / 2 : clamp(V.cx, hw, W - hw), hh * 2 >= H ? H / 2 : clamp(V.cy, hh, H - hh)];
}

// ── matrix card ────────────────────────────────────────────────────────────
function matrixCard(ctx, t, { cells = true } = {}) {
  const g = pen(ctx), { x, y, w, h } = MX;
  g.card(x, y, w, h, 14);
  g.label('Validation matrix', x + 34, y + 42, C.brand, 12);
  g.text('Scope line × link · checked against the page', x + 34, y + 72, font(500, 15), C.ink3);
  g.text(`${ITEMS.length} lines · 5 links · qty apart`, x + w - 32, y + 42, font(500, 12.5, 'mono'), C.ink3, 'right');
  LINKS5.forEach((l, j) => g.text(l, colX(j), y + 122, font(600, 13), C.ink2, 'center'));
  g.text('Qty', colX(5), y + 122, font(600, 13), C.ink4, 'center');
  ctx.save(); ctx.setLineDash([3, 5]); g.line(colX(5) - 52, y + 104, colX(5) - 52, y + h - 26, C.lineS); ctx.restore();
  g.line(x + 24, y + 140, x + w - 24, y + 140, C.lineS);
  ITEMS.forEach((it, i) => {
    const ry = rowY(i), a = ease(prog(t, -.3 + i * .045, .35 + i * .045));
    if (a <= 0) return;
    const active = [...CK, ...BULK].some(c => c.i === i && t > c.t - .25 && t < c.t + .6);
    g.alpha(a, () => {
      ctx.save(); ctx.translate((1 - a) * 50, 0);
      const hl = active ? 1 : 0;
      if (hl) g.box(x + 16, ry - PITCH / 2 + 3, w - 32, PITCH - 6, 9, C.tint);
      g.text(String(it.n).padStart(2, '0'), x + 34, ry - 9, font(600, 13, 'mono'), C.ink3);
      g.text(SHORT[i], x + 70, ry - 10, font(600, 16.5), C.ink);
      g.text(`${it.spec.join(' · ')}   ${it.elev}`, x + 70, ry + 13, font(500, 12, 'mono'), C.ink3);
      for (let j = 0; j < 6; j++) {
        const [st, q] = cellAt(i, j, t);
        if (cells) cell(ctx, colX(j), ry, CELL, st, { q, t, a: j === 5 ? .8 : 1 });
      }
      if (i < ITEMS.length - 1) g.line(x + 24, ry + PITCH / 2, x + w - 24, ry + PITCH / 2, C.line);
      ctx.restore();
    });
  });
}

// ── evidence viewport ──────────────────────────────────────────────────────
function viewport(ctx, t, rays) {
  const g = pen(ctx), { x, y, w, h } = VP;
  const enter = ease(prog(t, -.3, .5));
  ctx.save(); ctx.translate((1 - enter) * 120, 0); ctx.globalAlpha *= enter;
  g.card(x, y, w, h, 14);
  const mos = ease(prog(t, MOS0, MOS0 + .55));
  const vs = viewAt(t), top = vs[vs.length - 1];
  // header
  if (mos < .5) g.alpha(1 - mos * 2, () => {
    g.pill(top.s.cls, x + 24, y + 32, '#fff', top.s.cls === 'PLAN' ? C.brand : top.s.cls === 'ELEV' ? C.ok : C.violet, { size: 11, mono: true });
    g.text(top.s.no, x + 92, y + 32, font(600, 15, 'mono'), C.ink);
    g.text(top.s.title, x + 162, y + 32, font(500, 14), C.ink3);
  });
  if (mos > .5) g.alpha(mos * 2 - 1, () => {
    g.text('9 sheets', x + 24, y + 32, font(600, 15, 'mono'), C.ink);
    g.text('every claim, against the page', x + 112, y + 32, font(500, 14), C.ink3);
  });
  // readout of the current check
  const cur = CK.findLast(c => t > c.t - .1);
  if (cur && mos < 1) {
    const a = ease(prog(t, cur.t + .05, cur.t + .3)) * clamp(1 - mos * 2), done = t > resolveT(cur);
    const col = !done ? C.brand : cur.res === 2 ? C.amber : cur.res === 0 ? C.brand : C.ok;
    g.alpha(a, () => {
      g.text(cur.read[0], x + w - 24, y + 24, font(700, 13.5, 'mono'), col, 'right');
      g.text(cur.read[1], x + w - 24, y + 44, font(500, 12), C.ink3, 'right');
    });
  }
  g.line(x, y + 58, x + w, y + 58, C.line);
  g.clip(SA.x, SA.y, SA.w, SA.h, () => {
    ctx.fillStyle = '#eceae5'; ctx.fillRect(SA.x, SA.y, SA.w, SA.h);
    if (mos < 1) {
      let M = null;
      g.alpha(1 - mos, () => {
        vs.forEach(V => g.alpha(V.a, () => { const [cx, cy] = clampView(V); M = view(ctx, V.s, SA, cx, cy, V.k); M.s = V.s; }));
        // frames for the checks on this sheet
        CK.forEach((c, n) => {
          if (c.s !== M.s || t < c.t + .12) return;
          const later = CK.find((d, m) => m > n && d.s === c.s && t > d.t - .3);
          const fa = later ? .3 : 1, done = t > resolveT(c), col = !done ? C.brand : c.res === 2 ? '#c48a2c' : c.res === 0 ? C.brand : C.ok;
          const p = prog(t, c.t + .12, c.t + .5);
          g.alpha(fa, () => {
            if (c.many) c.many.forEach((q, k) => frame(ctx, M.r(q.box), prog(t, c.t + .12 + k * .03, c.t + .45 + k * .03), col, { pad: 3, lw: 2 }));
            else frame(ctx, M.r(c.box), p, col, { pad: c.j === 3 ? 6 : 5, lw: 2.5 });
          });
          // the ray's end point (only for the current one)
          if (t < resolveT(c) + .55) rays.push({ c, b: M.c(c.box) });
        });
      });
    }
    if (mos > 0) mosaic(ctx, t, mos, rays);
  });
  // finish-schedule match for the material link
  const fs = ease(prog(t, 1.85, 2.15)) * (1 - ease(prog(t, 2.5, 2.75)));
  if (fs > 0) {
    const f = FINISHES.find(r => r[0] === 'LQ-1'), fx = x + 40, fy = y + h - 168 + (1 - fs) * 20;
    g.alpha(fs, () => {
      g.card(fx, fy, w - 80, 128, 10, { lift: 1.1 });
      g.label('Finish schedule · ID-100', fx + 24, fy + 28, C.ink3, 11);
      g.text('exact match', fx + w - 104, fy + 28, font(600, 12, 'mono'), C.ok, 'right');
      g.box(fx + 18, fy + 48, w - 116, 62, 8, C.okT);
      g.text(f[0], fx + 38, fy + 79, font(700, 18, 'mono'), C.ok);
      g.text(f[1], fx + 118, fy + 68, font(600, 15), C.ink);
      g.text(`${f[2]} · ${f[3]} · ${f[4]}`, fx + 118, fy + 91, font(500, 13), C.ink2);
    });
  }
  // the conflict, in the engine's words (real: SOW item 2 .why)
  const wy = ease(prog(t, WHY[0], WHY[0] + .4)) * (1 - ease(prog(t, WHY[1] - .35, WHY[1])));
  if (wy > 0) {
    const fx = x + 40, fy = y + h - 196 + (1 - wy) * 24;
    g.alpha(wy, () => {
      g.card(fx, fy, w - 80, 160, 10, { lift: 1.3 });
      g.box(fx, fy, 6, 160, [10, 0, 0, 10], '#c48a2c');
      g.status('review', fx + 28, fy + 32, { size: 12 });
      g.text('02 · Reception desk · Sheet', fx + 168, fy + 32, font(600, 14), C.ink2);
      g.rich(ITEMS[1].why + '.', fx + 28, fy + 74, w - 140, 18, C.ink, { weight: 600, lh: 1.4 });
      g.text('“SEE ID-113” on ID-104 → ID-113 · DOOR SCHEDULE', fx + 28, fy + 134, font(500, 12.5, 'mono'), C.ink3);
    });
  }
  ctx.restore();
}

function mosaic(ctx, t, mos, rays) {
  const g = pen(ctx);
  MOS.forEach((no, k) => {
    const s = sheet(no), [tx, ty] = tileXY(k), a = ease(prog(t, MOS0 + k * .04, MOS0 + .45 + k * .04)) * mos;
    g.alpha(a, () => {
      ctx.save(); ctx.translate(0, (1 - a) * 16);
      g.text(no, tx, ty - 14, font(600, 12.5, 'mono'), C.ink2);
      g.text(s.cls, tx + TILE_W, ty - 14, font(500, 11, 'mono'), C.ink4, 'right');
      g.box(tx - 1, ty - 1, TILE_W + 2, TILE_H + 2, 4, null, C.lineS);
      const M = crop(ctx, s, [0, 0, s.pt[0], s.pt[1]], tx, ty, TILE_W, { r: 3 });
      BULK.forEach(b => {
        if (!b.tg || b.tg.no !== no || t < b.t + .2) return;
        const done = t > b.t + .34, col = !done ? C.brand : b.res === 2 ? '#c48a2c' : C.ok;
        frame(ctx, M.r(b.tg.box), prog(t, b.t + .2, b.t + .4), col, { pad: 3, lw: 1.6, fill: .25 });
        if (t < b.t + .7) rays.push({ c: b, b: M.c(b.tg.box), bulk: true });
      });
      ctx.restore();
    });
  });
}

// rays from cells to the page
function drawRays(ctx, t, rays) {
  rays.forEach(({ c, b, bulk }) => {
    const cl = [colX(c.j), rowY(c.i)];
    const a = [cl[0] + CELL / 2 + 2, cl[1]];
    const end = bulk ? c.t + .34 : resolveT(c), done = t > end;
    const col = !done ? C.brand : c.res === 2 ? '#c48a2c' : c.res === 0 ? C.brand : C.ok;
    const p = ease(prog(t, c.t, c.t + (bulk ? .2 : .28))), tail = prog(t, end + .05, end + (bulk ? .35 : .5));
    const out = Math.max(SA.x - b[0], b[0] - SA.x - SA.w, SA.y - b[1], b[1] - SA.y - SA.h, 0), vis = clamp(1 - out / 50);
    if (vis <= 0) return;
    ray(ctx, a, b, p, { color: col, lw: bulk ? 1.5 : 2.2, tail, bend: .5, alpha: (bulk ? .85 : 1) * vis });
    if (!bulk) pulse(ctx, a, b, prog(t, c.t + .28, end), { color: col, bend: .5 });
  });
}

// ── phase E/F: transpose to the strip, count ───────────────────────────────
const TR0 = 7.8;
const SCAN = [[9.05, -1], [10.706, indexOfOk(N_OK - 9)], [11.286, indexOfOk(N_OK - 6)], [11.867, indexOfOk(N_OK - 3)], [12.12, indexOfOk(N_OK)]];   // ticks 92 · 93 · 94, lands on VERIFY.verified
const TICKS = [10.706, 11.286, 11.867];
const idxAt = t => keys(t, SCAN.map(([a, b], n) => [a, b, n === 1 ? inOut : inOut]));
const scanT = (() => { const out = new Array(N_CLAIMS).fill(99); for (let tt = 9.0; tt <= 12.13; tt += 1 / 480) { const k = Math.floor(idxAt(tt)); for (let m = 0; m <= k; m++) if (out[m] === 99) out[m] = tt; } return out; })();
const okAt = t => { const k = Math.floor(idxAt(t)); return k < 0 ? 0 : CUM[Math.min(k, N_CLAIMS - 1)]; };

function strip(ctx, t) {
  const g = pen(ctx);
  const fr = ease(prog(t, TR0 + .25, TR0 + .8));
  // the matrix card morphs into the strip card
  if (fr > 0) { ctx.save(); ctx.translate(0, (1 - fr) * 30); stripFrame(ctx, fr); ctx.restore(); }
  const idx = idxAt(t);
  // scan line
  if (t > 9.0) {
    const k = Math.max(0, Math.floor(idx)), [sx] = stripXY(Math.floor(clamp(idx, 0, N_CLAIMS - 1) / 5), 0);
    const fx = lerp(sx, stripXY(Math.min(N_ITEMS - 1, Math.floor(clamp(idx + 1, 0, N_CLAIMS - 1) / 5)), 0)[0], 0);
    const glow = .5 + .5 * prog(t, 10.6, 12.1);
    const gr = ctx.createLinearGradient(fx - 70, 0, fx + 4, 0); gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, `rgba(27,77,143,${.1 + .08 * glow})`);
    ctx.fillStyle = gr; ctx.fillRect(fx - 70, STRIP.y0 - 24, 74, STRIP.rowGap * 4 + 48);
    g.line(fx + STRIP.cell / 2 + 3, STRIP.y0 - 26, fx + STRIP.cell / 2 + 3, STRIP.y0 + STRIP.rowGap * 4 + 26, C.brand, 2);
  }
  for (let i = 0; i < N_ITEMS; i++) for (let j = 0; j < 6; j++) {
    const [sx, sy] = stripXY(i, j), st = j < 5 ? STATE[i][j] : qtyState(i);
    const k = i * 5 + j, scanned = j < 5 && k <= idx;
    const qs = j < 5 ? prog(t, scanT[k], scanT[k] + .35) : 0;
    if (i < ITEMS.length) {
      const src = [colX(j), rowY(i)];
      const d0 = depart(i) + j * .022, u = inOut(prog(t, d0, d0 + .58));
      const x = lerp(src[0], sx, u), y = lerp(src[1], sy, u);
      if (u <= 0) { const [st0, q0] = cellAt(i, j, t); cell(ctx, x, y, CELL, st0, { q: q0, t, a: j === 5 ? .8 : 1 }); continue; }
      cell(ctx, x, y, lerp(CELL, STRIP.cell, u), st, { q: scanned ? qs : 1, solid: u < .5 || scanned, a: j === 5 ? lerp(.8, .4, u) : 1, glyph: u < .5 });
    } else {
      const a = ease(prog(t, 8.45 + (i - 10) * .012, 8.8 + (i - 10) * .012));
      if (a <= 0) continue;
      cell(ctx, sx + (1 - a) * 90, sy, STRIP.cell, st, { q: scanned ? qs : 1, solid: scanned, a: j === 5 ? .4 * a : a, glyph: false });
    }
  }
  // confirmed claims fly up to the counter
  const tgt = [NUM.x, NUM.y + 104];
  for (let k = 0; k < N_CLAIMS; k++) {
    const st0 = scanT[k]; if (st0 > t || t > st0 + .55) continue;
    const [i, j] = [Math.floor(k / 5), k % 5]; if (STATE[i][j] !== 1) continue;
    const [sx, sy] = stripXY(i, j), u = easeIn(prog(t, st0, st0 + .55));
    const x = lerp(sx, tgt[0], u), y = lerp(sy, tgt[1], u) - Math.sin(u * Math.PI) * 60;
    g.alpha((1 - u) * .9, () => g.dot(x, y, 3.2, C.ok));
  }
}

function counter(ctx, t) {
  const g = pen(ctx);
  const on = ease(prog(t, TR0 + .75, TR0 + 1.25));
  if (on <= 0) return;
  const ok = okAt(t), v = Math.floor(ok * 100 / N_CLAIMS);
  const lastTick = TICKS.findLast(x => t >= x), kick = lastTick ? Math.exp(-(t - lastTick) * 7) : 0;
  const tension = prog(t, 10.4, 12.12);
  // a soft green bloom builds behind the number
  const br = 260 + 80 * tension, bl = ctx.createRadialGradient(NUM.x, NUM.y, 0, NUM.x, NUM.y, br);
  bl.addColorStop(0, `rgba(31,111,69,${(.05 + .1 * tension + .08 * kick) * on})`); bl.addColorStop(1, 'rgba(31,111,69,0)');
  ctx.fillStyle = bl; ctx.fillRect(NUM.x - br, NUM.y - br, br * 2, br * 2);
  g.alpha(on, () => g.label('Verified', NUM.x, NUM.y - 172, C.ink3, 14, 'center'));
  const roll = prog(t, 12.0, 12.135);
  ctx.save(); ctx.translate(0, (1 - on) * 40);
  bigPercent(ctx, roll > 0 ? VERIFY.verified : v, { a: on * (t < 9.05 ? .3 : lerp(.3, 1, ease(prog(t, 9.05, 9.4)))), s: 1 + .035 * kick + .03 * tension, roll: roll > 0 ? roll : 0 });
  ctx.restore();
  if (kick > .02) g.alpha(kick * .6, () => g.ring(NUM.x, NUM.y, 150 + (1 - kick) * 120, C.ok, 2));
  // confirmed / claimed
  const claimed = t < 9.05 ? Math.round(lerp(50, N_CLAIMS, prog(t, 8.45, 9.03))) : N_CLAIMS;
  const f = font(600, 22, 'mono'), s1 = `${ok}`, s2 = ' confirmed  /  ', s3 = `${claimed}`, s4 = ' claimed';
  const w1 = g.width(s1, f), w2 = g.width(s2, font(500, 18)), w3 = g.width(s3, f), w4 = g.width(s4, font(500, 18));
  let x0 = NUM.x - (w1 + w2 + w3 + w4) / 2;
  g.alpha(ease(prog(t, TR0 + .8, TR0 + 1.2)), () => {
    g.text(s1, x0, SUB_Y, f, C.ok); x0 += w1;
    g.text(s2, x0, SUB_Y + 1, font(500, 18), C.ink3); x0 += w2;
    g.text(s3, x0, SUB_Y, f, C.ink); x0 += w3;
    g.text(s4, x0, SUB_Y + 1, font(500, 18), C.ink3);
    g.text('unweighted · qty excluded', NUM.x, SUB_Y + 32, font(500, 13), C.ink4, 'center');
  });
}

function draw(ctx, t) {
  paper(ctx, { color: C.paper, grid: .5 });
  const push = inOut(prog(t, 9.2, 12.12));
  const cv = { x: 960, y: lerp(540, 520, push), zoom: lerp(1, 1.06, easeIn(prog(t, 9.6, 12.12))) * (1 + .012 * Math.sin(clamp(t / 7.6) * Math.PI)) };
  cam(ctx, cv, () => {
    const out = ease(prog(t, TR0 - .3, TR0 + .4)), rays = [];
    // the viewport leaves to the right, defocusing
    if (out < 1) layer(ctx, out * 10, c => { c.save(); c.translate(out * 260, 0); c.globalAlpha *= 1 - out; viewport(c, t, rays); c.restore(); });
    if (t < TR0) matrixCard(ctx, t);
    else if (t < TR0 + .4) { ctx.save(); ctx.globalAlpha *= 1 - ease(prog(t, TR0, TR0 + .4)); matrixCard(ctx, t, { cells: false }); ctx.restore(); }
    if (out < 1) drawRays(ctx, t, rays);
    if (t >= TR0) { strip(ctx, t); counter(ctx, t); }
  });
}

// the matrix's text alone (while its cells fly into the strip): each row lets go in turn
const depart = i => TR0 + .08 + i * .04;
export default { draw, mb: t => (t > TR0 && t < TR0 + 1.2) || (t > 5.5 && t < 6.2) ? 3 : 1 };
