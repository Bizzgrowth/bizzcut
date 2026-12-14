// VERTICAL · SCENE 6 — SECOND LOOK (53.12 → 62.0, 8.88 s). Portrait re-composition of scenes/e6-second.js.
// Opens on the impact: the Verified % has just landed (same picture as the last frame of v/e5-matrix).
// 1.08 "Doubtful links get a second look — and the engine checks the checker, too."
//   0–1.5  the % punches, then shrinks into a Verified badge (top-left, it stays); green claims fall away, the 14 amber
//          claims fly up into the review queue (top card) with the four claims we follow.
//   1.5–2.7 sheet crops go down into the review agent (violet, middle).
//   2.25–  the camera cranes down: verdicts (confirm / refute / abstain + quote + sheet + confidence) drop out of the
//          agent into a stack of cards; the engine re-checks each one on the real sheet — printed → backed;
//          "FULL-HEIGHT BACKSPLASH" is not printed on ID-106 → struck through, it stays in review.
import { C, font } from '../../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog } from '../../lib/core.js';
import { paper, cam } from '../../lib/flat.js';
import { pen, icon } from '../../lib/ui.js';
import { sheet } from '../../lib/real.js';
import { hitBox } from '../../lib/app.js';
import { LANG, T } from '../../lib/lang.js';
import { VERIFY } from '../../lib/data.js';
import { ITEMS, Q, crop, ray, agentNode, cell, STATE, N_ITEMS, N_CLAIMS, N_OK, D06, qtyState, bigPercent } from '../../lib/matrix-kit.js';
import { V_NUM, V_LABEL_Y, V_SUB_Y, V_STRIP, V_CAM_END, vStripXY, vStripFrame } from '../../lib/v-matrix-kit.js';

const DUR = 8.88;
const L = { en: { reviewer: 'Review agent' }, es: { reviewer: 'Agente revisor' } }[LANG];

// ── the amber claims, in scan order ────────────────────────────────────────
const AMB = [];
for (let i = 0; i < N_ITEMS; i++) for (let j = 0; j < 5; j++) if (STATE[i][j] === 2) AMB.push([i, j]);
const K_D06 = AMB.findIndex(([i, j]) => i === D06 && j === 0);      // the claim the review confirms

// ── layout (world; the camera cranes down from y 960 to ~1760) ─────────────
const QP = { x: 60, y: 236, w: 960, h: 672 };
const GP = 56, GC = 36;
const gridXY = n => [540 - (AMB.length - 1) * GP / 2 + n * GP, QP.y + 136];
const CARD_Y = k => QP.y + 194 + k * 116, CARD_H = 104, CARD_X = QP.x + 24, CARD_W = QP.w - 48;
const AGT = [540, 1072], AGR = 76;
const HEAD_Y = 1262;
const VX = 60, VW = 960, VH = 236, VY = k => 1300 + k * 254;
const WIN = { w: 330, h: 198 }, winXY = k => [VX + VW - WIN.w - 20, VY(k) + (VH - WIN.h) / 2];
// the Verified badge (screen space, top-left)
const BADGE = { x: 156, y: 182, s: .3, lx: 84, ly: 126 };

const CASES = [
  { row: 'D06', item: 'Kitchen · double pocket door', link: 'Room', claim: '“Kitchen”', ref: 'ID-113',
    verdict: 'Confirm', quote: 'KITCHEN', sheet: 'ID-113', conf: .88, region: [1180, 100, 1340, 196], q: Q('ID-113', 'KITCHEN', [1258, 137]), found: true, after: 'ok' },
  { row: '02', item: ITEMS[1].desc.split(',')[0], link: 'Sheet', claim: 'details on ID-113', ref: 'ID-104 · elev 5',
    verdict: 'Refute', quote: 'SEE ID-113', sheet: 'ID-104', conf: .93, region: [1066, 1482, 1226, 1578], q: Q('ID-104', 'SEE ID-113'), found: true, after: 'conflict', note: 'ID-113 is the door schedule' },
  { row: '06', item: 'Stone countertop & backsplash', link: 'Elevation', claim: 'backsplash height', ref: 'ID-106',
    verdict: 'Confirm', quote: 'FULL-HEIGHT BACKSPLASH', sheet: 'ID-106', conf: .74, region: [1760, 868, 2220, 1142], found: false, after: 'review' },
  { row: '09', item: 'Felt acoustic wall panels', link: 'Qty', claim: '180 SF', ref: 'ID-110',
    verdict: 'Abstain', quote: null, sheet: 'ID-110', conf: null, region: [1080, 430, 1500, 682], found: null, after: 'review' },
];
const CHECK = [3.2, 4.1, 5.0, 6.35];
const OUT = k => 2.25 + k * .28;
const IN = k => 1.5 + k * .16;
const doneAt = k => CHECK[k] + (CASES[k].found === false ? 1.25 : .8);
const resultAt = (k, t) => t > doneAt(k) ? CASES[k].after : 'pending';
const OUTCOME = { ok: ['Confirmed', C.ok, C.okT], conflict: ['Document conflict', C.clay, C.clayT], review: ['Stays in review', C.amber, C.amberT] };

function camAt(t) {
  const m = inOut(prog(t, .45, 1.5)), kick = Math.exp(-t * 6) * .018;
  const down = inOut(prog(t, 1.95, 3.75));
  return { x: V_CAM_END.x, y: lerp(V_CAM_END.y, 1738, down) + 28 * prog(t, 3.0, DUR), zoom: lerp(V_CAM_END.zoom, 1, m) + kick + .018 * prog(t, 3.75, DUR) };
}
const toScreen = (cv, x, y) => [540 + (x - cv.x) * cv.zoom, 960 + (y - cv.y) * cv.zoom];
const easeOutQ = x => 1 - Math.pow(1 - x, 3);

// ── the impact (continuity with the end of v/e5-matrix) — world part ──────
function impactWorld(ctx, t) {
  const g = pen(ctx), m = inOut(prog(t, .5, 1.45)), N = V_NUM;
  const k = Math.exp(-t * 7.5);
  const br = 420 + 300 * (1 - Math.exp(-t * 3)), bl = ctx.createRadialGradient(N.x, N.y, 0, N.x, N.y, br);
  bl.addColorStop(0, `rgba(31,111,69,${(.15 + .22 * k) * (1 - m)})`); bl.addColorStop(1, 'rgba(31,111,69,0)');
  ctx.fillStyle = bl; ctx.fillRect(N.x - br, N.y - br, br * 2, br * 2);
  [0, .09].forEach((d, n) => {
    const p = prog(t, d, d + .85);
    if (p > 0 && p < 1) g.alpha((1 - p) * (n ? .45 : .8), () => g.ring(N.x, N.y, 210 + easeOutQ(p) * 700, C.ok, n ? 2 : 4));
  });
  g.alpha(1 - m, () => g.label('Verified', N.x, V_LABEL_Y, C.ink3, 22, 'center'));
  g.alpha(1 - ease(prog(t, .35, .8)), () => {
    const f = font(600, 32, 'mono'), fw = font(500, 24), s1 = `${N_OK}`, s2 = ' confirmed  /  ', s3 = `${N_CLAIMS}`, s4 = ' claimed';
    const w1 = g.width(s1, f), w2 = g.width(s2, fw), w3 = g.width(s3, f), w4 = g.width(s4, fw);
    let x0 = N.x - (w1 + w2 + w3 + w4) / 2;
    g.text(s1, x0, V_SUB_Y, f, C.ok); x0 += w1;
    g.text(s2, x0, V_SUB_Y + 1, fw, C.ink3); x0 += w2;
    g.text(s3, x0, V_SUB_Y, f, C.ink); x0 += w3;
    g.text(s4, x0, V_SUB_Y + 1, fw, C.ink3);
    g.text('unweighted · qty excluded', N.x, V_SUB_Y + 40, font(500, 20), C.ink4, 'center');
  });
  const fl = Math.exp(-t * 10) * .5;
  if (fl > .01) {
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const fg = ctx.createRadialGradient(N.x, N.y, 0, N.x, N.y, 620); fg.addColorStop(0, `rgba(90,150,110,${fl * .5})`); fg.addColorStop(1, 'rgba(90,150,110,0)');
    ctx.fillStyle = fg; ctx.fillRect(N.x - 620, N.y - 620, 1240, 1240); ctx.restore();
  }
}
// the number itself travels in screen space into the badge, which then stays while the camera cranes down
function impactScreen(ctx, t, cv) {
  const g = pen(ctx), m = inOut(prog(t, .5, 1.45)), k = Math.exp(-t * 7.5);
  const [nx, ny] = toScreen(cv, V_NUM.x, V_NUM.y);
  const x = lerp(nx, BADGE.x, m), y = lerp(ny, BADGE.y, m), s = lerp(cv.zoom * (1.04 + .09 * k * Math.cos(t * 26)), BADGE.s, m);
  bigPercent(ctx, VERIFY.verified, { x, y, size: V_NUM.size, s });
  if (m > .6) g.alpha(ease(prog(m, .6, 1)), () => g.label('Verified', BADGE.lx, BADGE.ly, C.ink3, 18));
}

// the strip: green cells settle and fall away, amber cells fly up to the queue
function stripOut(ctx, t, part) {
  const g = pen(ctx), fall = prog(t, .55, 1.25);
  if (fall < 1 && part === 'base') g.alpha(1 - ease(fall), () => { ctx.save(); ctx.translate(0, ease(fall) * 60); vStripFrame(ctx, 1); ctx.restore(); });
  let n = 0;
  for (let i = 0; i < N_ITEMS; i++) for (let j = 0; j < 6; j++) {
    const [sx, sy] = vStripXY(i, j), st = j < 5 ? STATE[i][j] : qtyState(i);
    if (j < 5 && st === 2) {
      const k = n++, u = inOut(prog(t, .6 + k * .02, 1.35 + k * .02)), [gx, gy] = gridXY(k);
      const x = lerp(sx, gx, u) + Math.sin(u * Math.PI) * (k % 2 ? 60 : -60), y = lerp(sy, gy, u);
      if (part === 'amber' && t < 1.35 + k * .02) cell(ctx, x, y, lerp(V_STRIP.cell, GC, u), 2, { solid: true, glyph: false });
      continue;
    }
    const d = prog(t, .5 + (i % 9) * .02, 1.1 + (i % 9) * .02);
    if (d >= 1 || part !== 'base') continue;
    const last = i === N_ITEMS - 1 && j === 4, flash = last ? Math.exp(-t * 6) : 0;
    g.alpha(1 - ease(d), () => cell(ctx, sx, sy + easeIn(d) * 80, V_STRIP.cell * (1 + .4 * flash), st, { solid: j < 5, a: j === 5 ? .4 : 1, glyph: false }));
  }
}

// ── the review queue (top) ─────────────────────────────────────────────────
function queue(ctx, t) {
  const g = pen(ctx), a = ease(prog(t, .75, 1.35)), gone = 1 - prog(t, 2.5, 3.3);
  if (a <= 0 || gone <= 0) return;
  ctx.save(); ctx.globalAlpha *= gone;
  g.alpha(a, () => {
    ctx.save(); ctx.translate(0, (1 - a) * -40);
    g.card(QP.x, QP.y, QP.w, QP.h, 16);
    g.status('review', QP.x + 34, QP.y + 44, { size: 20 });
    g.text(`${AMB.length} claims`, QP.x + QP.w - 34, QP.y + 44, font(600, 24, 'mono'), C.amber, 'right');
    g.text('Doubtful links · second look', QP.x + 36, QP.y + 86, font(500, 22), C.ink3);
    ctx.restore();
  });
  AMB.forEach((_, k) => {
    if (t < 1.35 + k * .02) return;
    const [x, y] = gridXY(k), back = k === K_D06 && resultAt(0, t) === 'ok';
    cell(ctx, x, y, GC, back ? 1 : 2, { solid: true, glyph: true, q: back ? prog(t, doneAt(0), doneAt(0) + .5) : 1 });
  });
  CASES.forEach((cs, k) => {
    const y = CARD_Y(k), e = ease(prog(t, 1.2 + k * .12, 1.75 + k * .12));
    if (e <= 0) return;
    const res = resultAt(k, t), x = CARD_X, w = CARD_W;
    g.alpha(e, () => {
      ctx.save(); ctx.translate(0, (1 - e) * 26);
      const okNow = res === 'ok', tone = okNow ? C.ok : res === 'conflict' ? C.clay : '#c48a2c';
      g.box(x, y, w, CARD_H, 12, okNow ? C.okT : '#fbf8f1', okNow ? 'rgba(31,111,69,.3)' : C.line);
      g.box(x, y, 6, CARD_H, [12, 0, 0, 12], tone);
      g.text(cs.row, x + 28, y + 34, font(600, 20, 'mono'), C.ink3);
      g.text(cs.item, x + 88, y + 34, font(600, 24), C.ink);
      const pw = g.pill(cs.link, x + 28, y + 74, okNow ? C.ok : C.amber, okNow ? '#fff' : C.amberT, { size: 18, mono: true });
      g.text(cs.claim, x + 42 + pw, y + 75, font(500, 22), C.ink2);
      g.text(cs.ref, x + w - 26, y + 75, font(500, 19, 'mono'), C.ink4, 'right');
      if (res !== 'pending') g.alpha(ease(prog(t, doneAt(k), doneAt(k) + .3)), () => { const [s, fg, bg] = OUTCOME[res]; g.pill(s, x + w - 26, y + 34, fg, bg, { align: 'right', size: 17, dot: true }); });
      ctx.restore();
    });
  });
  ctx.restore();
}

// ── the review agent ───────────────────────────────────────────────────────
function agent(ctx, t) {
  const g = pen(ctx), a = ease(prog(t, 1.0, 1.6));
  if (a <= 0) return;
  const busy = prog(t, 1.6, 2.1) * (1 - prog(t, 3.6, 4.6));
  g.alpha(a, () => {
    agentNode(ctx, AGT[0], AGT[1] + Math.sin(t * 1.3) * 5, AGR, t, { e: .35 + .65 * busy, seed: 2, busy: 1 + busy });
    g.label(L.reviewer, AGT[0], AGT[1] + 128, C.violet, 22, 'center', 700);
  });
  CASES.forEach((cs, k) => {
    const u = prog(t, IN(k), IN(k) + .7);
    if (u <= 0 || u >= 1) return;
    const e = inOut(u), sx = CARD_X + CARD_W - 150, sy = CARD_Y(k) + CARD_H / 2;
    const x = lerp(sx, AGT[0], e) + Math.sin(e * Math.PI) * 90, y = lerp(sy, AGT[1], e), s = lerp(1, .15, easeIn(u));
    const w = 240 * s, s2 = sheet(cs.sheet), r = cs.region, h = w * (r[3] - r[1]) / (r[2] - r[0]);
    g.alpha(clamp(u * 5) * (1 - prog(u, .8, 1)), () => {
      ctx.save(); ctx.shadowColor = 'rgba(60,40,100,.25)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 6;
      g.box(x - w / 2, y - h / 2, w, h, 5, '#fff'); ctx.restore();
      crop(ctx, s2, r, x - w / 2, y - h / 2, w, { r: 5 });
      g.box(x - w / 2, y - h / 2, w, h, 5, null, '#7b5cb8', 2);
    });
  });
}

// ── verdicts + the engine's re-check ───────────────────────────────────────
function verdicts(ctx, t) {
  const g = pen(ctx);
  g.alpha(ease(prog(t, 2.6, 3.3)), () => {
    g.label(T('checksChecker'), VX + 4, HEAD_Y, C.brand, 22, 'left', 700);
    icon.search(ctx, VX + VW - 14, HEAD_Y, 26, C.brand);
  });
  CASES.forEach((cs, k) => {
    const u = prog(t, OUT(k), OUT(k) + .75);
    if (u <= 0) return;
    const e = ease(u), y0 = VY(k);
    const cx = lerp(AGT[0], VX + VW / 2, e), cy = lerp(AGT[1], y0 + VH / 2, e), s = lerp(.2, 1, e);
    ray(ctx, [AGT[0], AGT[1] + AGR * .8], [cx, cy - VH / 2 * s], prog(t, OUT(k), OUT(k) + .45), { color: '#7b5cb8', lw: 2.5, tail: prog(t, OUT(k) + .3, OUT(k) + 1), alpha: .8, vertical: true });
  });
  CASES.forEach((cs, k) => {
    const u = prog(t, OUT(k), OUT(k) + .75);
    if (u <= 0) return;
    const e = ease(u), y0 = VY(k);
    const cx = lerp(AGT[0], VX + VW / 2, e), cy = lerp(AGT[1], y0 + VH / 2, e), s = lerp(.2, 1, e);
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-VX - VW / 2, -y0 - VH / 2); ctx.globalAlpha *= clamp(u * 3);
    verdictCard(ctx, t, cs, k, VX, y0);
    ctx.restore();
  });
}

function verdictCard(ctx, t, cs, k, x, y) {
  const g = pen(ctx), c0 = CHECK[k];
  const found = cs.found, lost = found === false ? ease(prog(t, c0 + .95, c0 + 1.35)) : 0;
  const [wx, wy] = winXY(k), right = wx - 24;
  g.card(x, y, VW, VH, 14, { lift: .9 });
  g.box(x, y, 6, VH, [14, 0, 0, 14], '#7b5cb8');
  // the agent's verdict
  const vc = cs.verdict === 'Abstain' ? [C.slate, C.slateT] : [C.violet, C.violetT];
  const pw = g.pill(cs.verdict, x + 30, y + 40, vc[0], vc[1], { size: 20, mono: true, w: 700 });
  g.text(`${cs.row} · ${cs.link}`, x + 44 + pw, y + 41, font(500, 21), C.ink3);
  if (cs.quote) {
    const f = font(650, 28, 'mono'), qs = `“${cs.quote}”`, qw = g.width(qs, f);
    g.text(qs, x + 30, y + 94, f, lost > .5 ? C.ink4 : C.ink);
    g.text(`${cs.sheet}  ·  conf ${cs.conf.toFixed(2)}`, x + 30, y + 136, font(500, 21, 'mono'), C.ink3);
    if (cs.note) g.text(cs.note, x + 30, y + 168, font(500, 20), C.ink3);
    if (lost > 0) {
      ctx.strokeStyle = C.clay; ctx.lineWidth = 3; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(x + 26, y + 95); ctx.lineTo(x + 26 + (qw + 8) * lost, y + 95); ctx.stroke();
      const l2 = ease(prog(t, c0 + 1.15, c0 + 1.45));
      if (l2 > 0) { ctx.beginPath(); ctx.moveTo(x + 26, y + 41); ctx.lineTo(x + 26 + (pw + 8) * l2, y + 41); ctx.stroke(); }
      ctx.lineCap = 'butt';
    }
  } else {
    g.text('no quote given', x + 30, y + 94, font(500, 26), C.ink4);
    g.text(`${cs.sheet}  ·  conf —`, x + 30, y + 136, font(500, 21, 'mono'), C.ink3);
  }
  // the engine's search window (real crop)
  const s = sheet(cs.sheet), on = ease(prog(t, c0 - .25, c0 + .1));
  g.box(wx - 1, wy - 1, WIN.w + 2, WIN.h + 2, 8, null, C.lineS);
  const M = crop(ctx, s, cs.region, wx, wy, WIN.w, { r: 7 });
  { const f = font(600, 18, 'mono'), tw = g.width(cs.sheet, f) + 18; g.box(wx + WIN.w - tw - 8, wy + WIN.h - 34, tw, 26, 5, 'rgba(21,24,28,.78)'); g.text(cs.sheet, wx + WIN.w - 17, wy + WIN.h - 20.5, f, '#fff', 'right'); }
  if (on > 0 && cs.quote) {
    const sweep = prog(t, c0, c0 + (found ? .5 : .9));
    g.alpha(on, () => {
      const f = font(600, 18, 'mono');
      g.box(wx + 10, wy + 10, Math.min(WIN.w - 20, g.width(cs.quote, f) + 46), 32, 16, 'rgba(255,255,255,.95)', C.brand, 1.5);
      icon.search(ctx, wx + 28, wy + 26, 16, C.brand);
      g.text(cs.quote, wx + 42, wy + 26.5, f, C.brand);
    });
    if (sweep > 0 && sweep < 1) {
      const sx = wx + WIN.w * sweep, gr = ctx.createLinearGradient(sx - 70, 0, sx, 0);
      gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, 'rgba(27,77,143,.2)');
      ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, WIN.w, WIN.h); ctx.clip();
      ctx.fillStyle = gr; ctx.fillRect(sx - 70, wy, 70, WIN.h); g.line(sx, wy, sx, wy + WIN.h, C.brand, 2.5);
      ctx.restore();
    }
    if (found && t > c0 + .45) {
      ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, WIN.w, WIN.h); ctx.clip();
      hitBox(ctx, M.r(cs.q.box), { current: true, ping: prog(t, c0 + .45, c0 + 1.05), a: ease(prog(t, c0 + .45, c0 + .6)), pad: 4 });
      ctx.restore();
    }
  }
  // the engine's result
  const RY = y + VH - 30;
  if (cs.quote && t > c0 + (found ? .6 : 1.0)) {
    const a = ease(prog(t, c0 + (found ? .6 : 1.0), c0 + (found ? .9 : 1.3)));
    g.alpha(a, () => {
      if (found) {
        const bw = g.pill('Backed', x + 30, RY, C.ok, C.okT, { size: 18, dot: true });
        let cx = x + 48 + bw;
        ['quote', 'sheet', 'conf ≥ 0.7'].forEach((s2, n) => {
          const q = ease(prog(t, c0 + .7 + n * .1, c0 + 1 + n * .1)), f = font(500, 19, 'mono');
          g.check(cx + 8, RY, 15, C.ok, q); g.text(s2, cx + 22, RY + .5, f, C.ok); cx += 40 + g.width(s2, f);
        });
      } else {
        const bw = g.pill('Not printed', x + 30, RY, C.clay, C.clayT, { size: 18, dot: true });
        g.text(`0 hits on ${cs.sheet}`, x + 48 + bw, RY + .5, font(600, 20, 'mono'), C.clay);
      }
    });
  }
  if (!cs.quote && t > c0) g.alpha(ease(prog(t, c0, c0 + .4)), () => g.pill('Nothing to check', x + 30, RY, C.slate, C.slateT, { size: 18 }));
  // the outcome of the second look
  const res = resultAt(k, t);
  if (res !== 'pending') {
    const q = ease(prog(t, doneAt(k), doneAt(k) + .35)), [s2, fg, bg] = OUTCOME[res];
    g.alpha(q, () => g.pill(s2, right, y + 40, fg, bg, { align: 'right', size: 18, dot: true }));
  }
  if (lost > 0) g.alpha(lost * .3, () => g.box(x, y, VW, VH, 14, 'rgba(247,246,243,1)'));
}

function draw(ctx, t) {
  const cv = camAt(t);
  paper(ctx, { color: C.paper, grid: .5, ox: cv.x - 540, oy: cv.y - 960 });
  cam(ctx, cv, () => {
    if (t < 1.75) stripOut(ctx, t, 'base');
    queue(ctx, t);
    if (t < 1.75) stripOut(ctx, t, 'amber');
    agent(ctx, t);
    verdicts(ctx, t);
    impactWorld(ctx, t);
  });
  // a soft paper band under the badge once the queue has scrolled away beneath it
  const band = prog(t, 2.6, 3.4);
  if (band > 0) {
    const gr = ctx.createLinearGradient(0, 0, 0, 250);
    gr.addColorStop(0, `rgba(247,246,243,${.97 * band})`); gr.addColorStop(.6, `rgba(247,246,243,${.85 * band})`); gr.addColorStop(1, 'rgba(247,246,243,0)');
    ctx.fillStyle = gr; ctx.fillRect(0, 0, 1080, 250);
  }
  impactScreen(ctx, t, cv);
}

export default { draw, mb: t => (t > .02 && t < 1.5) || (t > 2.2 && t < 3.3) ? 3 : 1 };
