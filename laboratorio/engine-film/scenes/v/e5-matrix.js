// VERTICAL · SCENE 5 — MATRIX (41.0 → 53.12, 12.12 s). Portrait re-composition of scenes/e5-matrix.js.
// 0.6 "The engine checks each claim against the page. Only what's printed gets confirmed."
// 7.4 "Confirmed, over everything claimed. That's the number."
// Top: the evidence viewport (a band of the real sheet). Below: the validation matrix as a tall card — rows = scope
// lines, columns = Room · Element · Material · Sheet · Elevation (+ Qty apart). Each cell fires a ray UP to the quote
// on the page; printed → green, not → amber (the real reception-desk conflict: elevation 5 sends the details to
// ID-113, the door schedule). Then the viewport lifts away, the matrix cells fly into the strip of every claim
// (59 items × 5 links, wrapped into three bands), a scan counts confirmed ÷ claimed under a huge %, and the
// counter ticks 92 · 93 · 94 on the beats and lands 95 exactly at 12.12 (the music's impact).
import { C, font } from '../../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, keys } from '../../lib/core.js';
import { paper, cam, layer } from '../../lib/flat.js';
import { pen } from '../../lib/ui.js';
import { sheet } from '../../lib/real.js';
import { FINISHES, VERIFY } from '../../lib/data.js';
import {
  ITEMS, LINKS5, Q, TITLE_BLOCK, allQuotes, view, crop, frame, ray, pulse, cell,
  STATE, N_ITEMS, N_CLAIMS, N_OK, CUM, indexOfOk, qtyState, bigPercent,
} from '../../lib/matrix-kit.js';
import { V_NUM, V_LABEL_Y, V_SUB_Y, V_STRIP, V_CAM_END, vStripXY, vBandY, vStripFrame } from '../../lib/v-matrix-kit.js';

const S103 = sheet('ID-103'), S104 = sheet('ID-104'), S113 = sheet('ID-113');

// ── layout ─────────────────────────────────────────────────────────────────
const VP = { x: 60, y: 110, w: 960, h: 590 };
const SA = { x: VP.x + 12, y: VP.y + 78, w: VP.w - 24, h: VP.h - 90 };
const MX = { x: 60, y: 730, w: 960, h: 770 };
const ROW0 = MX.y + 174, PITCH = 62, CELL = 40;
const colX = j => j < 5 ? MX.x + 512 + j * 80 : MX.x + 918;
const rowY = i => ROW0 + i * PITCH;
const SHORT = ['Lacquered slat feature wall', 'Reception desk', 'Walnut slat wall', 'Open storage wall', 'Kitchen base & tall cabinets',
  'Stone countertop & backsplash', 'Dining table', 'Walnut tambour wall', 'Felt acoustic wall panels', 'Vanity cabinet'];

// ── the detailed checks (rows 1 and 2), on real words ──────────────────────
const LQ = allQuotes(S104, 'LQ-1');
const LQBOX = [LQ[0].box[0], LQ[0].box[1], LQ[LQ.length - 1].box[2], LQ[0].box[3]];
const qE = Q('ID-103', 'ENTRANCE'), q78 = Q('ID-104', '7&8'), q13 = Q('ID-104', "13'-0\"");
const qMill = Q('ID-104', 'MILLWORK', [1145, 1515]), qW2 = Q('ID-104', 'W-2', [1232, 1494]), qSee = Q('ID-104', 'SEE ID-113'), qDS = Q('ID-113', 'DOOR SCHEDULE');
const CK = [
  { i: 0, j: 0, t: .75, s: S103, box: qE.box, v: [1575, 560, 1.1], read: ['“ENTRANCE”', 'vector text · conf 1.00'] },
  { i: 0, j: 1, t: 1.3, s: S104, box: q78.box, v: [1250, 360, 1.0], read: ['“7&8 ID-112”', 'slat details · vector · 1.00'] },
  { i: 0, j: 2, t: 1.85, s: S104, box: LQBOX, many: LQ, v: [1250, 305, 1.3], read: ['“LQ-1” × 9', 'exact match · finish schedule'] },
  { i: 0, j: 3, t: 2.4, s: S104, box: TITLE_BLOCK, lead: .28, v: [2160, 1480, .75], read: ['ID-104 · ELEV', 'title block · drawing index'] },
  { i: 0, j: 4, t: 2.95, s: S104, box: [520, 429, 651, 455], v: [700, 400, 1.2], read: ['“OFFICE ELEVATION 2”', 'labelled on ID-104'] },
  { i: 0, j: 5, t: 3.45, s: S104, box: q13.box, v: [1270, 405, 1.6], read: ['“13\'-0\"”', 'printed dimension → 13 LF'] },
  { i: 1, j: 0, t: 3.85, s: S103, box: qE.box, v: [1575, 560, 1.1], read: ['“ENTRANCE”', 'vector text · conf 1.00'] },
  { i: 1, j: 1, t: 4.12, s: S104, box: qMill.box, v: [1175, 1520, 1.45], read: ['“MILLWORK”', 'elevation 5 · vector · 1.00'] },
  { i: 1, j: 2, t: 4.38, s: S104, box: qW2.box, v: [1175, 1520, 1.45], read: ['“W-2”', 'exact match · finish schedule'] },
  { i: 1, j: 3, t: 4.68, s: S104, box: qSee.box, v: [1150, 1525, 2.0], read: ['“SEE ID-113”', 'details are sent to ID-113 …'], hold: true },
  { i: 1, j: 3, t: 5.5, lead: .36, s: S113, box: qDS.box, v: [330, 240, 1.25], read: ['ID-113 · DOOR SCHEDULE', 'not the desk details'], res: 2 },
];
CK.forEach(c => { c.res ??= c.hold ? 0 : 1; });
const resolveT = c => c.t + .42;
const MOS0 = 6.05;
const WHY = [5.75, 6.55];

// ── the bulk pass (rows 2–10) on a mosaic of nine real sheets ──────────────
const MOS = ['ID-103', 'ID-104', 'ID-105', 'ID-106', 'ID-107', 'ID-108', 'ID-109', 'ID-110', 'ID-111'];
const TGX = 14, TGY = 10, TILE_H = (SA.h - 24 - 2 * TGY) / 3, TILE_W = TILE_H * 2592 / 1728;
const tileXY = k => [SA.x + (SA.w - 3 * TILE_W - 2 * TGX) / 2 + (k % 3) * (TILE_W + TGX), SA.y + 12 + Math.floor(k / 3) * (TILE_H + TGY)];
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

function cellAt(i, j, t) {
  const all = [...CK.filter(c => c.i === i && c.j === j), ...BULK.filter(b => b.i === i && b.j === j)];
  if (i === 1 && j === 4) all.splice(0, all.length, BULK.find(b => b.i === 1 && b.j === 4));
  if (!all.length || t < all[0].t) return [0, 0];
  const last = all[all.length - 1], end = last.tg !== undefined ? last.t + .34 : resolveT(last);
  if (t < end) return [3, 0];
  return [last.res === 2 ? 2 : 1, prog(t, end, end + .5)];
}

// ── viewport camera ────────────────────────────────────────────────────────
const VIEWS = [{ t: -.4, s: S103, v: [1500, 640, .72] }, ...CK.map(c => ({ t: c.t, s: c.s, v: c.v, lead: c.lead ?? .44 }))];
function viewAt(t) {
  // hold each view until the next one's lead-in, then glide (same sheet) or cross-zoom (new sheet) into it
  let n = 0; while (n < VIEWS.length - 1 && t >= VIEWS[n + 1].t - .04) n++;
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
function clampView(V) {
  const hw = SA.w / 2 / V.k, hh = SA.h / 2 / V.k, [W, H] = V.s.pt;
  return [hw * 2 >= W ? W / 2 : clamp(V.cx, hw, W - hw), hh * 2 >= H ? H / 2 : clamp(V.cy, hh, H - hh)];
}

// ── matrix card ────────────────────────────────────────────────────────────
function matrixCard(ctx, t, { cells = true, a: ca = 1 } = {}) {
  const g = pen(ctx), { x, y, w, h } = MX;
  const enter = ease(prog(t, -.3, .45));
  g.alpha(enter * ca, () => {
    ctx.save(); ctx.translate(0, (1 - enter) * 60);
    g.card(x, y, w, h, 16);
    g.label('Validation matrix', x + 34, y + 44, C.brand, 20);
    g.text(`${ITEMS.length} lines · 5 links · qty apart`, x + w - 34, y + 44, font(500, 19, 'mono'), C.ink3, 'right');
    g.text('Scope line × link · checked against the page', x + 34, y + 80, font(500, 22), C.ink3);
    LINKS5.forEach((l, j) => g.text(l, colX(j), y + 122, font(600, 18), C.ink2, 'center'));
    g.text('Qty', colX(5), y + 122, font(600, 18), C.ink4, 'center');
    ctx.save(); ctx.setLineDash([3, 6]); g.line(colX(5) - 46, y + 104, colX(5) - 46, y + h - 22, C.lineS); ctx.restore();
    g.line(x + 24, y + 142, x + w - 24, y + 142, C.lineS);
    ctx.restore();
  });
  ITEMS.forEach((it, i) => {
    const ry = rowY(i), a = ease(prog(t, -.2 + i * .045, .45 + i * .045)) * ca;
    if (a <= 0) return;
    const active = [...CK, ...BULK].some(c => c.i === i && t > c.t - .25 && t < c.t + .6);
    g.alpha(a, () => {
      ctx.save(); ctx.translate((1 - a) * 50, 0);
      if (active) g.box(x + 14, ry - PITCH / 2 + 3, w - 28, PITCH - 6, 10, C.tint);
      g.text(String(it.n).padStart(2, '0'), x + 32, ry - 11, font(600, 19, 'mono'), C.ink3);
      g.text(SHORT[i], x + 72, ry - 11, font(600, 23), C.ink);
      g.text(`${it.spec.join(' · ')}   ${it.elev}`, x + 72, ry + 16, font(500, 18, 'mono'), C.ink3);
      for (let j = 0; j < 6; j++) {
        const [st, q] = cellAt(i, j, t);
        if (cells) cell(ctx, colX(j), ry, CELL, st, { q, t, a: j === 5 ? .8 : 1 });
      }
      if (i < ITEMS.length - 1) g.line(x + 24, ry + PITCH / 2, x + w - 24, ry + PITCH / 2, C.line);
      ctx.restore();
    });
  });
}

// ── evidence viewport (sheet band above the matrix) ────────────────────────
function viewport(ctx, t, rays) {
  const g = pen(ctx), { x, y, w, h } = VP;
  const enter = ease(prog(t, -.3, .5));
  ctx.save(); ctx.translate(0, (1 - enter) * -80); ctx.globalAlpha *= enter;
  g.card(x, y, w, h, 16);
  const mos = ease(prog(t, MOS0, MOS0 + .55));
  const vs = viewAt(t), top = vs[vs.length - 1];
  if (mos < .5) g.alpha(1 - mos * 2, () => {
    const pw = g.pill(top.s.cls, x + 26, y + 40, '#fff', top.s.cls === 'PLAN' ? C.brand : top.s.cls === 'ELEV' ? C.ok : C.violet, { size: 17, mono: true });
    g.text(top.s.no, x + 38 + pw, y + 40, font(600, 24, 'mono'), C.ink);
    g.text(top.s.title.length > 18 ? top.s.title.split(' ').slice(0, 2).join(' ') : top.s.title, x + 50 + pw + g.width(top.s.no, font(600, 24, 'mono')), y + 41, font(500, 19), C.ink3);
  });
  if (mos > .5) g.alpha(mos * 2 - 1, () => {
    g.text('9 sheets', x + 26, y + 40, font(600, 24, 'mono'), C.ink);
    g.text('every claim, against the page', x + 160, y + 41, font(500, 21), C.ink3);
  });
  const cur = CK.findLast(c => t > c.t - .1);
  if (cur && mos < 1) {
    const a = ease(prog(t, cur.t + .05, cur.t + .3)) * clamp(1 - mos * 2), done = t > resolveT(cur);
    const col = !done ? C.brand : cur.res === 2 ? C.amber : cur.res === 0 ? C.brand : C.ok;
    g.alpha(a, () => {
      g.text(cur.read[0], x + w - 26, y + 28, font(700, 22, 'mono'), col, 'right');
      g.text(cur.read[1], x + w - 26, y + 56, font(500, 18), C.ink3, 'right');
    });
  }
  g.line(x, y + 74, x + w, y + 74, C.line);
  g.clip(SA.x, SA.y, SA.w, SA.h, () => {
    ctx.fillStyle = '#eceae5'; ctx.fillRect(SA.x, SA.y, SA.w, SA.h);
    if (mos < 1) {
      let M = null;
      g.alpha(1 - mos, () => {
        vs.forEach(V => g.alpha(V.a, () => { const [cx, cy] = clampView(V); M = view(ctx, V.s, SA, cx, cy, V.k); M.s = V.s; }));
        CK.forEach((c, n) => {
          if (c.s !== M.s || t < c.t + .12) return;
          const later = CK.find((d, m) => m > n && d.s === c.s && t > d.t - .3);
          const fa = later ? .3 : 1, done = t > resolveT(c), col = !done ? C.brand : c.res === 2 ? '#c48a2c' : c.res === 0 ? C.brand : C.ok;
          const p = prog(t, c.t + .12, c.t + .5);
          g.alpha(fa, () => {
            if (c.many) c.many.forEach((q, k) => frame(ctx, M.r(q.box), prog(t, c.t + .12 + k * .03, c.t + .45 + k * .03), col, { pad: 3, lw: 2.2 }));
            else frame(ctx, M.r(c.box), p, col, { pad: c.j === 3 ? 6 : 5, lw: 2.8 });
          });
          if (t < resolveT(c) + .55) rays.push({ c, b: M.c(c.box) });
        });
      });
    }
    if (mos > 0) mosaic(ctx, t, mos, rays);
  });
  ctx.restore();
}

// cards over the viewport (drawn after the rays, so a ray never crosses their text)
function overlays(ctx, t) {
  const g = pen(ctx), { x, y, w, h } = VP;
  // finish-schedule match for the material link
  const fs = ease(prog(t, 1.85, 2.15)) * (1 - ease(prog(t, 2.5, 2.75)));
  if (fs > 0) {
    const f = FINISHES.find(r => r[0] === 'LQ-1'), fx = x + 30, fw = w - 60, fh = 150, fy = y + h - fh - 24 + (1 - fs) * 24;
    g.alpha(fs, () => {
      g.card(fx, fy, fw, fh, 12, { lift: 1.1 });
      g.label('Finish schedule · ID-100', fx + 26, fy + 32, C.ink3, 18);
      g.text('exact match', fx + fw - 26, fy + 32, font(600, 20, 'mono'), C.ok, 'right');
      g.box(fx + 18, fy + 58, fw - 36, 76, 10, C.okT);
      g.text(f[0], fx + 40, fy + 96, font(700, 28, 'mono'), C.ok);
      g.text(f[1], fx + 150, fy + 82, font(600, 23), C.ink);
      g.text(`${f[2]} · ${f[3]} · ${f[4]}`, fx + 150, fy + 112, font(500, 20), C.ink2);
    });
  }
  // the conflict, in the engine's words (real: SOW item 2 .why)
  const wy = ease(prog(t, WHY[0], WHY[0] + .4)) * (1 - ease(prog(t, WHY[1] - .35, WHY[1])));
  if (wy > 0) {
    const fx = x + 30, fw = w - 60, fh = 218, fy = y + h - fh - 24 + (1 - wy) * 28;
    g.alpha(wy, () => {
      g.card(fx, fy, fw, fh, 12, { lift: 1.3 });
      g.box(fx, fy, 7, fh, [12, 0, 0, 12], '#c48a2c');
      const pw = g.status('review', fx + 30, fy + 40, { size: 19 });
      g.text('02 · Reception desk · Sheet', fx + 46 + pw, fy + 41, font(600, 21), C.ink2);
      g.rich(ITEMS[1].why + '.', fx + 30, fy + 92, fw - 60, 26, C.ink, { weight: 600, lh: 1.32 });
      g.text('“SEE ID-113” on ID-104 → ID-113 · DOOR SCHEDULE', fx + 30, fy + 186, font(500, 19, 'mono'), C.ink3);
    });
  }
}

function mosaic(ctx, t, mos, rays) {
  const g = pen(ctx);
  MOS.forEach((no, k) => {
    const s = sheet(no), [tx, ty] = tileXY(k), a = ease(prog(t, MOS0 + k * .04, MOS0 + .45 + k * .04)) * mos;
    g.alpha(a, () => {
      ctx.save(); ctx.translate(0, (1 - a) * 18);
      g.box(tx - 1, ty - 1, TILE_W + 2, TILE_H + 2, 5, null, C.lineS);
      const M = crop(ctx, s, [0, 0, s.pt[0], s.pt[1]], tx, ty, TILE_W, { r: 4 });
      BULK.forEach(b => {
        if (!b.tg || b.tg.no !== no || t < b.t + .2) return;
        const done = t > b.t + .34, col = !done ? C.brand : b.res === 2 ? '#c48a2c' : C.ok;
        frame(ctx, M.r(b.tg.box), prog(t, b.t + .2, b.t + .4), col, { pad: 3, lw: 1.8, fill: .25 });
        if (t < b.t + .7) rays.push({ c: b, b: M.c(b.tg.box), bulk: true });
      });
      const f = font(600, 18, 'mono'), tw = g.width(no, f) + 16;
      g.box(tx + 6, ty + TILE_H - 32, tw, 26, 5, 'rgba(21,24,28,.78)');
      g.text(no, tx + 14, ty + TILE_H - 18.5, f, '#fff');
      ctx.restore();
    });
  });
}

// rays from cells UP to the page
function drawRays(ctx, t, rays) {
  rays.forEach(({ c, b, bulk }) => {
    const a = [colX(c.j), rowY(c.i) - CELL / 2 - 3];
    const end = bulk ? c.t + .34 : resolveT(c), done = t > end;
    const col = !done ? C.brand : c.res === 2 ? '#c48a2c' : c.res === 0 ? C.brand : C.ok;
    const p = ease(prog(t, c.t, c.t + (bulk ? .2 : .28))), tail = prog(t, end + .05, end + (bulk ? .35 : .5));
    const out = Math.max(SA.x - b[0], b[0] - SA.x - SA.w, SA.y - b[1], b[1] - SA.y - SA.h, 0), vis = clamp(1 - out / 50);
    if (vis <= 0) return;
    ray(ctx, a, b, p, { color: col, lw: bulk ? 1.8 : 2.6, tail, bend: .5, alpha: (bulk ? .85 : 1) * vis, vertical: true });
    if (!bulk) pulse(ctx, a, b, prog(t, c.t + .28, end), { color: col, bend: .5, vertical: true, r: 6 });
  });
}

// ── transpose to the strip, count ──────────────────────────────────────────
const TR0 = 7.8;
const SCAN = [[9.05, -1], [10.706, indexOfOk(N_OK - 9)], [11.286, indexOfOk(N_OK - 6)], [11.867, indexOfOk(N_OK - 3)], [12.12, indexOfOk(N_OK)]];   // ticks 92 · 93 · 94, lands on VERIFY.verified
const TICKS = [10.706, 11.286, 11.867];
const idxAt = t => keys(t, SCAN.map(([a, b]) => [a, b, inOut]));
const scanT = (() => { const out = new Array(N_CLAIMS).fill(99); for (let tt = 9.0; tt <= 12.13; tt += 1 / 480) { const k = Math.floor(idxAt(tt)); for (let m = 0; m <= k; m++) if (out[m] === 99) out[m] = tt; } return out; })();
const okAt = t => { const k = Math.floor(idxAt(t)); return k < 0 ? 0 : CUM[Math.min(k, N_CLAIMS - 1)]; };
const depart = i => TR0 + .08 + i * .04;

function strip(ctx, t) {
  const g = pen(ctx), S = V_STRIP;
  const fr = ease(prog(t, TR0 + .1, TR0 + .7));
  if (fr > 0) vStripFrame(ctx, fr, { labels: ease(prog(t, TR0 + .4, TR0 + .9)) });
  const idx = idxAt(t);
  // scan bar (reads band by band)
  if (t > 9.0 && idx >= 0) {
    const i = Math.min(N_ITEMS - 1, Math.floor(clamp(idx, 0, N_CLAIMS - 1) / 5)), [fx, by] = vStripXY(i, 0);
    const glow = .5 + .5 * prog(t, 10.6, 12.1), y0 = by - 26, y1 = by + 4 * S.row + 26;
    const gr = ctx.createLinearGradient(fx - 90, 0, fx + 4, 0); gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, `rgba(27,77,143,${.1 + .08 * glow})`);
    ctx.fillStyle = gr; ctx.fillRect(Math.max(S.x0 - 20, fx - 90), y0, Math.min(94, fx + 4 - S.x0 + 20), y1 - y0);
    g.line(fx + S.cell / 2 + 4, y0, fx + S.cell / 2 + 4, y1, C.brand, 2.5);
  }
  for (let i = 0; i < N_ITEMS; i++) for (let j = 0; j < 6; j++) {
    const [sx, sy] = vStripXY(i, j), st = j < 5 ? STATE[i][j] : qtyState(i);
    const k = i * 5 + j, scanned = j < 5 && k <= idx;
    const qs = j < 5 ? prog(t, scanT[k], scanT[k] + .35) : 0;
    if (i < ITEMS.length) {
      const src = [colX(j), rowY(i)];
      const d0 = depart(i) + j * .022, u = inOut(prog(t, d0, d0 + .62));
      const x = lerp(src[0], sx, u), y = lerp(src[1], sy, u) - Math.sin(u * Math.PI) * 40;
      if (u <= 0) { const [st0, q0] = cellAt(i, j, t); cell(ctx, x, y, CELL, st0, { q: q0, t, a: j === 5 ? .8 : 1 }); continue; }
      cell(ctx, x, y, lerp(CELL, S.cell, u), st, { q: scanned ? qs : 1, solid: u < .5 || scanned, a: j === 5 ? lerp(.8, .4, u) : 1, glyph: u < .5 });
    } else {
      const a = ease(prog(t, 8.45 + (i - 10) * .012, 8.8 + (i - 10) * .012));
      if (a <= 0) continue;
      cell(ctx, sx + (1 - a) * 60, sy, S.cell, st, { q: scanned ? qs : 1, solid: scanned, a: j === 5 ? .4 * a : a, glyph: false });
    }
  }
  // confirmed claims fly up into the counter
  const tgt = [V_NUM.x, V_NUM.y + 120];
  for (let k = 0; k < N_CLAIMS; k++) {
    const st0 = scanT[k]; if (st0 > t || t > st0 + .55) continue;
    const [i, j] = [Math.floor(k / 5), k % 5]; if (STATE[i][j] !== 1) continue;
    const [sx, sy] = vStripXY(i, j), u = easeIn(prog(t, st0, st0 + .55));
    const x = lerp(sx, tgt[0], u) + Math.sin(u * Math.PI) * 50, y = lerp(sy, tgt[1], u);
    g.alpha((1 - u) * .9, () => g.dot(x, y, 4, C.ok));
  }
}

function counter(ctx, t) {
  const g = pen(ctx), N = V_NUM;
  const on = ease(prog(t, TR0 + .35, TR0 + .95));
  if (on <= 0) return;
  const ok = okAt(t), v = Math.floor(ok * 100 / N_CLAIMS);
  const lastTick = TICKS.findLast(x => t >= x), kick = lastTick ? Math.exp(-(t - lastTick) * 7) : 0;
  const tension = prog(t, 10.4, 12.12);
  const br = 330 + 100 * tension, bl = ctx.createRadialGradient(N.x, N.y, 0, N.x, N.y, br);
  bl.addColorStop(0, `rgba(31,111,69,${(.05 + .1 * tension + .08 * kick) * on})`); bl.addColorStop(1, 'rgba(31,111,69,0)');
  ctx.fillStyle = bl; ctx.fillRect(N.x - br, N.y - br, br * 2, br * 2);
  g.alpha(on, () => g.label('Verified', N.x, V_LABEL_Y, C.ink3, 22, 'center'));
  const roll = prog(t, 12.0, 12.135);
  ctx.save(); ctx.translate(0, (1 - on) * 50);
  bigPercent(ctx, roll > 0 ? VERIFY.verified : v, { x: N.x, y: N.y, size: N.size, a: on * (t < 9.05 ? .3 : lerp(.3, 1, ease(prog(t, 9.05, 9.4)))), s: 1 + .035 * kick + .03 * tension, roll: roll > 0 ? roll : 0 });
  ctx.restore();
  if (kick > .02) g.alpha(kick * .6, () => g.ring(N.x, N.y, 190 + (1 - kick) * 140, C.ok, 2.5));
  const claimed = t < 9.05 ? Math.round(lerp(50, N_CLAIMS, prog(t, 8.45, 9.03))) : N_CLAIMS;
  const f = font(600, 32, 'mono'), fw = font(500, 24), s1 = `${ok}`, s2 = ' confirmed  /  ', s3 = `${claimed}`, s4 = ' claimed';
  const w1 = g.width(s1, f), w2 = g.width(s2, fw), w3 = g.width(s3, f), w4 = g.width(s4, fw);
  let x0 = N.x - (w1 + w2 + w3 + w4) / 2;
  g.alpha(ease(prog(t, TR0 + .5, TR0 + 1.0)), () => {
    g.text(s1, x0, V_SUB_Y, f, C.ok); x0 += w1;
    g.text(s2, x0, V_SUB_Y + 1, fw, C.ink3); x0 += w2;
    g.text(s3, x0, V_SUB_Y, f, C.ink); x0 += w3;
    g.text(s4, x0, V_SUB_Y + 1, fw, C.ink3);
    g.text('unweighted · qty excluded', N.x, V_SUB_Y + 40, font(500, 20), C.ink4, 'center');
  });
}

function draw(ctx, t) {
  paper(ctx, { color: C.paper, grid: .5 });
  const zoom = lerp(1, V_CAM_END.zoom, easeIn(prog(t, 9.6, 12.12))) * (1 + .01 * Math.sin(clamp(t / 7.6) * Math.PI));
  const cv = { x: V_CAM_END.x, y: V_CAM_END.y, zoom };
  cam(ctx, cv, () => {
    const out = ease(prog(t, TR0 - .3, TR0 + .4)), rays = [];
    // the viewport lifts away, defocusing, to make room for the number
    if (out < 1) layer(ctx, out * 10, c => { c.save(); c.translate(0, -out * 220); c.globalAlpha *= 1 - out; viewport(c, t, rays); c.restore(); });
    if (t < TR0) matrixCard(ctx, t);
    else if (t < TR0 + .45) matrixCard(ctx, t, { cells: false, a: 1 - ease(prog(t, TR0, TR0 + .45)) });
    if (out < 1) drawRays(ctx, t, rays);
    if (t < 7) overlays(ctx, t);
    if (t >= TR0) { strip(ctx, t); counter(ctx, t); }
  });
}

export default { draw, mb: t => (t > TR0 && t < TR0 + 1.2) || (t > 5.5 && t < 6.2) ? 3 : 1 };
