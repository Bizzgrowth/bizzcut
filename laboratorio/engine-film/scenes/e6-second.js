// SCENE 6 — SECOND LOOK (53.12 → 62.0, 8.88 s). Opens on the impact: the Verified % has just landed.
// 1.08 "Doubtful links get a second look — and the engine checks the checker, too."
// The amber claims leave the strip for a review queue; a review agent (violet) gets them with real sheet crops and
// returns verdicts (confirm / refute / abstain) with quote + sheet + confidence. Then the engine searches each quote on
// that sheet: printed → the verdict is backed; not printed → struck through, it loses authority and stays in review.
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, spring, TAU } from '../lib/core.js';
import { paper, cam } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { sheet } from '../lib/real.js';
import { hitBox } from '../lib/app.js';
import { LANG, T } from '../lib/lang.js';
import { VERIFY } from '../lib/data.js';
import {
  ITEMS, Q, crop, ray, pulse, agentNode, cell, STATE, N_ITEMS, N_CLAIMS, N_OK, qtyState,
  STRIP, stripXY, stripFrame, NUM, SUB_Y, bigPercent,
} from '../lib/matrix-kit.js';

const DUR = 8.88;
const L = { en: { reviewer: 'Review agent' }, es: { reviewer: 'Agente revisor' } }[LANG];

// ── the amber claims, in scan order ────────────────────────────────────────
const AMB = [];
for (let i = 0; i < N_ITEMS; i++) for (let j = 0; j < 5; j++) if (STATE[i][j] === 2) AMB.push([i, j]);

// ── layout ─────────────────────────────────────────────────────────────────
const QP = { x: 66, y: 196, w: 560, h: 820 };
const gridXY = n => [QP.x + 40 + (n % 14) * 22, QP.y + 96 + Math.floor(n / 14) * 22];
const CARD_Y = k => QP.y + 196 + k * 150, CARD_H = 134;
const AGT = [912, 600], AGR = 64;
const VX = 1104, VW = 752, VY = k => 186 + k * 196, VH = 176;
const CW = { w: 252, h: 150 }, cwXY = k => [VX + VW - CW.w - 18, VY(k) + (VH - CW.h) / 2];

const CASES = [
  { row: 'D06', item: 'Kitchen · double pocket door', link: 'Room', claim: '“Kitchen”', ref: 'ID-113',
    verdict: 'Confirm', quote: 'KITCHEN', sheet: 'ID-113', conf: .88, region: [1180, 100, 1340, 196], q: Q('ID-113', 'KITCHEN', [1258, 137]), found: true, after: 'ok' },
  { row: '02', item: ITEMS[1].desc.split(',')[0], link: 'Sheet', claim: 'details on ID-113', ref: 'ID-104 · elev 5',
    verdict: 'Refute', quote: 'SEE ID-113', sheet: 'ID-104', conf: .93, region: [1066, 1482, 1226, 1578], q: Q('ID-104', 'SEE ID-113'), found: true, after: 'conflict', note: 'ID-113 is the door schedule' },
  { row: '06', item: 'Stone countertop & backsplash', link: 'Elevation', claim: 'backsplash height, window wall', ref: 'ID-106',
    verdict: 'Confirm', quote: 'FULL-HEIGHT BACKSPLASH', sheet: 'ID-106', conf: .74, region: [1760, 868, 2220, 1142], found: false, after: 'review' },
  { row: '09', item: 'Felt acoustic wall panels', link: 'Qty', claim: '180 SF', ref: 'ID-110',
    verdict: 'Abstain', quote: null, sheet: 'ID-110', conf: null, region: [1080, 430, 1500, 682], found: null, after: 'review' },
];
const CHECK = [3.2, 4.1, 5.0, 6.35];          // the engine re-checks each verdict
const OUT = k => 2.25 + k * .28;              // verdicts leave the agent
const IN = k => 1.5 + k * .16;                // crops go in

// ── the impact (continuity with the end of scene 5) ────────────────────────
function impact(ctx, t) {
  const g = pen(ctx), m = inOut(prog(t, .5, 1.45));
  // bloom + label + number
  const k = Math.exp(-t * 7.5);
  const br = 340 + 260 * (1 - Math.exp(-t * 3)), bl = ctx.createRadialGradient(NUM.x, NUM.y, 0, NUM.x, NUM.y, br);
  bl.addColorStop(0, `rgba(31,111,69,${(.15 + .22 * k) * (1 - m)})`); bl.addColorStop(1, 'rgba(31,111,69,0)');
  ctx.fillStyle = bl; ctx.fillRect(NUM.x - br, NUM.y - br, br * 2, br * 2);
  // shock rings
  [0, .09].forEach((d, n) => {
    const p = prog(t, d, d + .85);
    if (p > 0 && p < 1) g.alpha((1 - p) * (n ? .45 : .8), () => g.ring(NUM.x, NUM.y, 170 + easeOutQ(p) * 620, C.ok, n ? 1.5 : 3));
  });
  // the number travels to the badge
  const x = lerp(NUM.x, 236, m), y = lerp(NUM.y, 118, m), s = lerp(1.04 + .09 * k * Math.cos(t * 26), .27, m);
  g.alpha(1 - m, () => g.label('Verified', NUM.x, NUM.y - 172, C.ink3, 14, 'center'));
  g.alpha(1 - ease(prog(t, .35, .8)), () => {
    const f = font(600, 22, 'mono');
    g.text(`${N_OK} confirmed  /  ${N_CLAIMS} claimed`, NUM.x, SUB_Y, f, C.ink2, 'center');
    g.text('unweighted · qty excluded', NUM.x, SUB_Y + 32, font(500, 13), C.ink4, 'center');
  });
  bigPercent(ctx, VERIFY.verified, { x, y, s });
  if (m > .6) g.alpha(ease(prog(m, .6, 1)), () => { g.label('Verified', 188, 70, C.ink3, 12); });
  // flash
  const fl = Math.exp(-t * 10) * .5;
  if (fl > .01) {
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const fg = ctx.createRadialGradient(NUM.x, NUM.y, 0, NUM.x, NUM.y, 520); fg.addColorStop(0, `rgba(90,150,110,${fl * .5})`); fg.addColorStop(1, 'rgba(90,150,110,0)');
    ctx.fillStyle = fg; ctx.fillRect(NUM.x - 520, NUM.y - 520, 1040, 1040); ctx.restore();
  }
}
const easeOutQ = x => 1 - Math.pow(1 - x, 3);

// the strip: green cells settle and fall away, amber cells fly to the queue
function stripOut(ctx, t) {
  const g = pen(ctx), fall = prog(t, .55, 1.25);
  if (fall < 1) g.alpha(1 - ease(fall), () => { ctx.save(); ctx.translate(0, ease(fall) * 50); stripFrame(ctx, 1); ctx.restore(); });
  let n = 0;
  for (let i = 0; i < N_ITEMS; i++) for (let j = 0; j < 6; j++) {
    const [sx, sy] = stripXY(i, j), st = j < 5 ? STATE[i][j] : qtyState(i);
    if (j < 5 && st === 2) {
      const k = n++, u = inOut(prog(t, .6 + k * .012, 1.35 + k * .012)), [gx, gy] = gridXY(k);
      const x = lerp(sx, gx, u), y = lerp(sy, gy, u) - Math.sin(u * Math.PI) * 90;
      const wait = t > 1.35 + k * .012 ? 0 : 1;
      if (wait || t < 1.6) cell(ctx, x, y, lerp(STRIP.cell, 16, u), 2, { solid: true, glyph: false });
      continue;
    }
    const d = prog(t, .5 + (i % 9) * .02, 1.1 + (i % 9) * .02);
    if (d >= 1) continue;
    const last = i === N_ITEMS - 1 && j === 4, flash = last ? Math.exp(-t * 6) : 0;
    g.alpha(1 - ease(d), () => {
      cell(ctx, sx, sy + easeIn(d) * 60, STRIP.cell * (1 + .4 * flash), st, { solid: j < 5, a: j === 5 ? .4 : 1, glyph: false });
    });
  }
}

// ── the review queue (left) ────────────────────────────────────────────────
function queue(ctx, t) {
  const g = pen(ctx), a = ease(prog(t, .75, 1.35));
  if (a <= 0) return;
  g.alpha(a, () => {
    ctx.save(); ctx.translate((1 - a) * -30, 0);
    g.card(QP.x, QP.y, QP.w, QP.h, 14);
    g.status('review', QP.x + 30, QP.y + 40, { size: 13 });
    g.text(`${AMB.length} claims`, QP.x + QP.w - 30, QP.y + 40, font(600, 14, 'mono'), C.amber, 'right');
    g.text('Doubtful links · second look', QP.x + 32, QP.y + 70, font(500, 14), C.ink3);
    ctx.restore();
  });
  // the queue grid (cells that arrived)
  AMB.forEach((_, k) => {
    if (t < 1.35 + k * .012) return;
    const [x, y] = gridXY(k), hi = k < 0 ? 1 : 0;
    cell(ctx, x, y, 16, 2, { solid: true, glyph: false });
  });
  // the four claims we follow
  CASES.forEach((cs, k) => {
    const y = CARD_Y(k), e = ease(prog(t, 1.2 + k * .12, 1.75 + k * .12));
    if (e <= 0) return;
    const res = resultAt(k, t);
    g.alpha(e, () => {
      ctx.save(); ctx.translate(0, (1 - e) * 24);
      const okNow = res === 'ok', tone = okNow ? C.ok : res === 'conflict' ? C.clay : '#c48a2c';
      g.box(QP.x + 22, y, QP.w - 44, CARD_H, 10, okNow ? C.okT : '#fbf8f1', okNow ? 'rgba(31,111,69,.3)' : C.line);
      g.box(QP.x + 22, y, 5, CARD_H, [10, 0, 0, 10], tone);
      g.text(cs.row, QP.x + 46, y + 32, font(600, 14, 'mono'), C.ink3);
      g.text(cs.item, QP.x + 92, y + 32, font(600, 16.5), C.ink);
      g.pill(cs.link, QP.x + 46, y + 70, okNow ? C.ok : C.amber, okNow ? '#fff' : C.amberT, { size: 12, mono: true });
      g.text(cs.claim, QP.x + 46 + 16 + g.width(cs.link, font(600, 12, 'mono')) + 22, y + 70.5, font(500, 15), C.ink2);
      g.text(cs.ref, QP.x + 46, y + 105, font(500, 12.5, 'mono'), C.ink4);
      const label = okNow ? 'Confirmed' : res === 'conflict' ? 'Document conflict' : 'Stays in review';
      const lc = okNow ? C.ok : res === 'conflict' ? C.clay : C.amber, lb = okNow ? '#fff' : res === 'conflict' ? C.clayT : C.amberT;
      const sw = prog(t, CHECK[k] + (cs.found === false ? 1.25 : .8), CHECK[k] + (cs.found === false ? 1.6 : 1.1));
      if (sw > 0) g.alpha(ease(sw), () => g.pill(label, QP.x + QP.w - 44, y + 105, lc, lb, { align: 'right', size: 12, dot: true }));
      ctx.restore();
    });
  });
}
const resultAt = (k, t) => t > CHECK[k] + (CASES[k].found === false ? 1.25 : .8) ? CASES[k].after : 'pending';

// ── the review agent ───────────────────────────────────────────────────────
function agent(ctx, t) {
  const g = pen(ctx), a = ease(prog(t, 1.0, 1.6));
  if (a <= 0) return;
  const busy = prog(t, 1.6, 2.1) * (1 - prog(t, 3.6, 4.6));
  g.alpha(a, () => {
    agentNode(ctx, AGT[0], AGT[1] + Math.sin(t * 1.3) * 5, AGR, t, { e: .35 + .65 * busy, seed: 2, busy: 1 + busy });
    g.label(L.reviewer, AGT[0], AGT[1] + 150, C.violet, 13, 'center');
  });
  // sheet crops travel into the agent with their claims
  CASES.forEach((cs, k) => {
    const u = prog(t, IN(k), IN(k) + .7);
    if (u <= 0 || u >= 1) return;
    const e = inOut(u), sx = QP.x + QP.w - 30, sy = CARD_Y(k) + CARD_H / 2;
    const x = lerp(sx, AGT[0], e), y = lerp(sy, AGT[1], e) - Math.sin(e * Math.PI) * 40, s = lerp(1, .15, easeIn(u));
    const w = 180 * s, s2 = sheet(cs.sheet), r = cs.region, h = w * (r[3] - r[1]) / (r[2] - r[0]);
    g.alpha(clamp(u * 5) * (1 - prog(u, .8, 1)), () => {
      ctx.save(); ctx.shadowColor = 'rgba(60,40,100,.25)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 5;
      g.box(x - w / 2, y - h / 2, w, h, 4, '#fff'); ctx.restore();
      crop(ctx, s2, r, x - w / 2, y - h / 2, w, { r: 4 });
      g.box(x - w / 2, y - h / 2, w, h, 4, null, '#7b5cb8', 1.5);
    });
  });
}

// ── verdicts + the engine's re-check ───────────────────────────────────────
function verdicts(ctx, t) {
  const g = pen(ctx);
  // column header
  const ha = ease(prog(t, 2.9, 3.5));
  g.alpha(ha, () => {
    g.label(T('checksChecker'), VX + 4, 140, C.brand, 13);
    icon.search(ctx, VX + VW - 12, 140, 18, C.brand);
  });
  CASES.forEach((cs, k) => {
    const u = prog(t, OUT(k), OUT(k) + .75);
    if (u <= 0) return;
    const e = ease(u), y0 = VY(k);
    const cx = lerp(AGT[0], VX + VW / 2, e), cy = lerp(AGT[1], y0 + VH / 2, e), s = lerp(.2, 1, e);
    // violet trail out of the agent
    ray(ctx, [AGT[0] + AGR * .8, AGT[1]], [cx - VW / 2 * s, cy], prog(t, OUT(k), OUT(k) + .45), { color: '#7b5cb8', lw: 2, tail: prog(t, OUT(k) + .3, OUT(k) + 1), alpha: .8 });
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-VX - VW / 2, -y0 - VH / 2); ctx.globalAlpha *= clamp(u * 3);
    verdictCard(ctx, t, cs, k, VX, y0);
    ctx.restore();
  });
}

function verdictCard(ctx, t, cs, k, x, y) {
  const g = pen(ctx), c0 = CHECK[k];
  const found = cs.found, lost = found === false ? ease(prog(t, c0 + .95, c0 + 1.35)) : 0;
  g.card(x, y, VW, VH, 12, { lift: .9 });
  g.box(x, y, 5, VH, [12, 0, 0, 12], '#7b5cb8');
  // verdict (the agent's)
  const vc = cs.verdict === 'Abstain' ? [C.slate, C.slateT] : [C.violet, C.violetT];
  const pw = g.pill(cs.verdict, x + 28, y + 34, vc[0], vc[1], { size: 13, mono: true, w: 700 });
  g.text(`${cs.row} · ${cs.link}`, x + 40 + pw, y + 34.5, font(500, 13.5), C.ink3);
  if (cs.quote) {
    const f = font(650, 19, 'mono'), qs = `“${cs.quote}”`, qw = g.width(qs, f);
    g.text(qs, x + 28, y + 80, f, lost > 0 ? lerpCol(lost) : C.ink);
    g.text(`${cs.sheet}  ·  conf ${cs.conf.toFixed(2)}`, x + 28, y + 112, font(500, 14, 'mono'), C.ink3);
    if (cs.note) g.text(cs.note, x + 28, y + 142, font(500, 13.5), C.ink3);
    // strike-through: the verdict loses its authority
    if (lost > 0) {
      ctx.strokeStyle = C.clay; ctx.lineWidth = 2.5; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(x + 24, y + 81); ctx.lineTo(x + 24 + (qw + 8) * lost, y + 81); ctx.stroke();
      const l2 = ease(prog(t, c0 + 1.15, c0 + 1.45));
      if (l2 > 0) { ctx.beginPath(); ctx.moveTo(x + 24, y + 35); ctx.lineTo(x + 24 + (pw + 8) * l2, y + 35); ctx.stroke(); }
      ctx.lineCap = 'butt';
    }
  } else {
    g.text('no quote given', x + 28, y + 80, font(500, 17), C.ink4);
    g.text(`${cs.sheet}  ·  conf —`, x + 28, y + 112, font(500, 14, 'mono'), C.ink3);
  }
  // the engine's search window (real crop)
  const [wx, wy] = cwXY(k), s = sheet(cs.sheet), on = ease(prog(t, c0 - .25, c0 + .1));
  g.box(wx - 1, wy - 1, CW.w + 2, CW.h + 2, 6, null, C.lineS);
  const M = crop(ctx, s, cs.region, wx, wy, CW.w, { r: 5 });
  { const f = font(600, 11, 'mono'), tw = g.width(cs.sheet, f) + 14; g.box(wx + CW.w - tw - 6, wy + CW.h - 26, tw, 20, 4, 'rgba(21,24,28,.78)'); g.text(cs.sheet, wx + CW.w - 13, wy + CW.h - 15.5, f, '#fff', 'right'); }
  if (on > 0 && cs.quote) {
    // query + sweep
    const sweep = prog(t, c0, c0 + (found ? .5 : .9));
    g.alpha(on, () => {
      g.box(wx + 8, wy + 8, Math.min(CW.w - 16, g.width(cs.quote, font(600, 11, 'mono')) + 34), 22, 11, 'rgba(255,255,255,.94)', C.brand, 1);
      icon.search(ctx, wx + 20, wy + 19, 11, C.brand);
      g.text(cs.quote, wx + 30, wy + 19.5, font(600, 11, 'mono'), C.brand);
    });
    if (sweep > 0 && sweep < 1) {
      const sx = wx + CW.w * sweep, gr = ctx.createLinearGradient(sx - 60, 0, sx, 0);
      gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, 'rgba(27,77,143,.18)');
      ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, CW.w, CW.h); ctx.clip();
      ctx.fillStyle = gr; ctx.fillRect(sx - 60, wy, 60, CW.h); g.line(sx, wy, sx, wy + CW.h, C.brand, 2);
      ctx.restore();
    }
    if (found && t > c0 + .45) {
      ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, CW.w, CW.h); ctx.clip();
      hitBox(ctx, M.r(cs.q.box), { current: true, ping: prog(t, c0 + .45, c0 + 1.05), a: ease(prog(t, c0 + .45, c0 + .6)), pad: 3 });
      ctx.restore();
    }
  }
  // the engine's result line
  const rx = x + 28 + 0, ry = y + VH - 22;
  if (cs.quote && t > c0 + (found ? .6 : 1.0)) {
    const a = ease(prog(t, c0 + (found ? .6 : 1.0), c0 + (found ? .9 : 1.3)));
    g.alpha(a, () => {
      const right = wx - 18;
      if (found) {
        g.pill('Backed', right, y + 34, C.ok, C.okT, { align: 'right', size: 12, dot: true });
        const items = ['quote', 'sheet', 'conf ≥ 0.7'];
        let cx = right - 220;
        items.forEach((s2, n) => { const q = ease(prog(t, c0 + .7 + n * .1, c0 + 1 + n * .1)); g.check(cx + 6, y + 112, 11, C.ok, q); g.text(s2, cx + 16, y + 112, font(500, 12.5, 'mono'), C.ok); cx += 22 + g.width(s2, font(500, 12.5, 'mono')) + 4; });
      } else {
        g.pill('Not printed', right, y + 34, C.clay, C.clayT, { align: 'right', size: 12, dot: true });
        g.text(`0 hits on ${cs.sheet}`, right, y + 112, font(600, 13, 'mono'), C.clay, 'right');
      }
    });
  }
  if (!cs.quote && t > c0) g.alpha(ease(prog(t, c0, c0 + .4)), () => {
    g.pill('Nothing to check', wx - 18, y + 34, C.slate, C.slateT, { align: 'right', size: 12 });
  });
  // a struck verdict greys out
  if (lost > 0) g.alpha(lost * .35, () => g.box(x, y, VW, VH, 12, 'rgba(247,246,243,1)'));
}
const lerpCol = q => q > .5 ? C.ink4 : C.ink;

function draw(ctx, t) {
  paper(ctx, { color: C.paper, grid: .5 });
  const m = inOut(prog(t, .45, 1.5));
  const kick = Math.exp(-t * 6) * .018;
  // after the morph: a slow push that never stops
  const drift = prog(t, 1.5, DUR + 1);
  const cv = { x: lerp(960, 975, drift), y: lerp(520, 540, m) + drift * 6, zoom: lerp(1.06, 1, m) + kick + drift * .035 };
  cam(ctx, cv, () => {
    if (t < 1.7) stripOut(ctx, t);
    queue(ctx, t);
    agent(ctx, t);
    verdicts(ctx, t);
    impact(ctx, t);
  });
}

export default { draw, mb: t => (t > .02 && t < 1.5) || (t > 2.2 && t < 3.3) ? 3 : 1 };
