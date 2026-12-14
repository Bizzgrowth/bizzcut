// Vertical cut (1080×1920) of the board that scene "human" assembles and scene "loop" dives out of. Same story as
// lib/human-board.js, re-composed for a phone: one tall column of cards, read at 1:1 — the Verified ring on top
// (hero number), the Scope of Work below it (real SOW rows, Verified / Needs review), the plan ID-103 with its 2D
// layer and the drawing set at the bottom. The camera travels DOWN the board. Board units = screen px at zoom 1.
// Everything is a pure function of T = seconds since the start of scene "human" (scene "loop" continues the same
// clock at T = 18.5 + t, so the cut between them is invisible).
import { C, font } from './brand.js';
import { clamp, ease, lerp, prog, hash, spring, bezier } from './core.js';
import { pen, icon } from './ui.js';
import { layer, W, H } from './flat.js';
import { drawReal, img, HERO } from './real.js';
import { SOW, VERIFY, CHAIN, ROOMS, MILLWORK, WINDOWS, REQ } from './data.js';
import { S103, WALNUT, mixC, GLYPH, hermite } from './human-board.js';
export { WALNUT, mixC, GLYPH, hermite };

// ── the column of cards ────────────────────────────────────────────────────
const CX = 60, CW = 960, GAP = 56, VH = 1540, SH = 1786, PH = 1500;
export const CARDS = {
  V: { id: 'V', x: CX, y: 0, w: CW, h: VH, z: -.02, d: 0 },
  S: { id: 'S', x: CX, y: VH + GAP, w: CW, h: SH, z: 0, d: .07 },
  P: { id: 'P', x: CX, y: VH + GAP + SH + GAP, w: CW, h: PH, z: .02, d: .14 },
};
const ORDER = [CARDS.V, CARDS.S, CARDS.P];
const ITEMS = SOW.flatMap(z => z.items);
export const AY = 815;                                  // screen anchor of the tour: the centre of the content zone

// ── camera: Hermite spline through keys (Catmull-Rom tangents unless given), zoom in log space ──
// key = [T, [x, y, ln zoom, roll, focusZ, dof, anchorY], tangent?]
function spline(T, K) {
  if (T <= K[0][0]) return K[0][1];
  if (T >= K[K.length - 1][0]) return K[K.length - 1][1];
  let i = 0; while (T > K[i + 1][0]) i++;
  const tan = j => {
    const m = K[j][2];
    if (m) return m;
    if (j === 0 || j === K.length - 1) return K[j][1].map(() => 0);
    return K[j][1].map((_, c) => (K[j + 1][1][c] - K[j - 1][1][c]) / (K[j + 1][0] - K[j - 1][0]));
  };
  const [t0, p0] = K[i], [t1, p1] = K[i + 1], h = t1 - t0, s = (T - t0) / h, m0 = tan(i), m1 = tan(i + 1);
  const h00 = 2 * s ** 3 - 3 * s ** 2 + 1, h10 = s ** 3 - 2 * s ** 2 + s, h01 = -2 * s ** 3 + 3 * s ** 2, h11 = s ** 3 - s ** 2;
  return p0.map((v, c) => h00 * v + h10 * h * m0[c] + h01 * p1[c] + h11 * h * m1[c]);
}

// the camera reaches row 01's W-2 chip at LOCK_T (scene "loop" t = 1.9); the sheet behind it then reads at K_LOCK px/pt
export const LOCK_T = 20.4, LOCK_SLOPE = .5, K_LOCK = 3.6;
let KEYS = null;
function camKeys() {
  if (KEYS) return KEYS;
  const L = layout(), c = L.chipGlyph, ln = Math.log, S = CARDS.S.y, P = CARDS.P.y, mid = W / 2;
  KEYS = [
    [2.7, [mid, 1270, ln(.6), -.03, 0, 0, AY]],
    [4.5, [mid, 1130, ln(.7), -.008, 0, 0, AY]],
    // tangents: slow drifts where the eye reads, quick moves in between
    [5.7, [mid, 520, ln(1.05), .006, -.02, 1, AY], [0, 40, .015, 0, 0, 0, 0]],          // the Verified ring, hero
    [6.7, [mid, 1000, ln(1.0), -.004, -.02, 1, AY], [0, 90, -.01, 0, 0, 0, 0]],         // breakdown per link + stats
    [7.6, [mid, S + 560, ln(1.0), .006, 0, 1, AY], [0, 330, 0, .002, 0, 0, 0]],         // the Scope of Work, reading down
    [9.4, [mid, S + 1180, ln(1.02), .01, 0, 1, AY], [0, 330, .01, 0, 0, 0, 0]],
    [10.5, [mid, P + 520, ln(1.0), -.006, .02, 1, AY], [0, -10, .035, -.004, 0, 0, 0]], // the plan with its 2D layer
    [11.6, [mid, P + 500, ln(1.04), -.012, .02, 1, AY], [0, -30, .04, -.004, 0, 0, 0]],
    [12.7, [mid, 2160, ln(.4), 0, 0, 0, AY]],                   // the whole board steps back
    [13.7, [mid, 2080, ln(.37), -.01, 0, 0, AY]],
    [17.2, [mid, 1880, ln(.52), -.004, 0, .6, AY]],
    [LOCK_T, [c[0] - GLYPH.dx * L.kappa, c[1] - GLYPH.dy * L.kappa, ln(L.lockZoom), 0, 0, 1, H / 2], [0, 0, LOCK_SLOPE, 0, 0, 0, 0]],
  ];
  return KEYS;
}
export function camAt(T) {
  const [x, y, lz, roll, fz, dof, ay] = spline(T, camKeys());
  return { x, y, zoom: Math.exp(lz), roll, fz, dof, ay };
}
// screen speed of the camera (px/s), for motion blur
export function camSpeed(T) {
  const a = camAt(T - .02), b = camAt(T + .02), z = (a.zoom + b.zoom) / 2;
  return (Math.hypot(b.x - a.x, b.y - a.y) * z + Math.abs(Math.log(b.zoom / a.zoom)) * 900 + Math.abs(b.ay - a.ay)) / .04;
}

// card transform: gentle parallax for cards that float above (z > 0) or below the board plane
export const cardScale = (card, cam) => cam.zoom / (1 - card.z * cam.zoom);
export function cardSpace(ctx, card, cam) {
  const s = cardScale(card, cam);
  ctx.translate(W / 2, cam.ay ?? H / 2); if (cam.roll) ctx.rotate(cam.roll); ctx.scale(s, s); ctx.translate(-cam.x + card.x, -cam.y + card.y);
}
export function toScreen(card, cam, px, py) {
  const s = cardScale(card, cam), bx = (card.x + px - cam.x) * s, by = (card.y + py - cam.y) * s;
  const c = Math.cos(cam.roll), n = Math.sin(cam.roll);
  return [W / 2 + bx * c - by * n, (cam.ay ?? H / 2) + bx * n + by * c];
}

// ── layout (measured once fonts are loaded) ────────────────────────────────
const MC = document.createElement('canvas').getContext('2d');
const tw = (s, f) => { MC.font = f; MC.letterSpacing = '0px'; return MC.measureText(s).width; };
const PV = { x: 24, y: 100, w: 912, h: 700, cx: 1169, cy: 860, k: .52 };          // plan view inside card P
PV.ox = PV.x + PV.w / 2 - PV.cx * PV.k; PV.oy = PV.y + PV.h / 2 - PV.cy * PV.k;
const pp = (x, y) => [PV.ox + x * PV.k, PV.oy + y * PV.k];
const RING = { cx: 480, cy: 400, r0: 226, r1: 292 };
const BAR = { x: 250, w: 500, y0: 1028, dy: 56 };
const TICK_GOLD = '#dcb46a';
const CHIP = { size: 20, gap: 10 }, CHIP_F = font(600, CHIP.size, 'mono'), CHIP_PAD = CHIP.size * .9, CHIP_H = CHIP.size * 2;
const ROW = { h: 118, l1: 36, l2: 86 }, ZONE_H = 58, ROWS_Y = 240, LX = 40, LW = 880;
const DOT = { r: 15, dx: 38 };
const STATUS_SIZE = 18;
const barCol = v => v >= 90 ? C.ok : v >= 80 ? C.d1 : C.gold;
const STATS = [[VERIFY.lines, 'Scope lines'], [VERIFY.doors, 'Doors'], [VERIFY.codes, 'Material codes'], [VERIFY.zones, 'Zones']];
const THUMB = { w: 120, h: 80, dx: 132, dy: 124, x0: 24, y0: 1196 };
const thumbXY = i => [THUMB.x0 + (i % 7) * THUMB.dx, THUMB.y0 + Math.floor(i / 7) * THUMB.dy];

let LAY = null;
export function layout() {
  if (LAY) return LAY;
  const parts = [], A = {};
  const add = p => { parts.push(p); A[p.key] = p.a; };
  // ring ticks: VERIFY.verified green, the rest to manual review, arriving clockwise
  for (let k = 0; k < 100; k++) {
    const ang = -Math.PI / 2 + (k + .5) / 100 * Math.PI * 2, rm = (RING.r0 + RING.r1) / 2;
    add({ key: 't' + k, card: CARDS.V, c: [RING.cx + Math.cos(ang) * rm, RING.cy + Math.sin(ang) * rm], w: RING.r1 - RING.r0, h: 9, rot: ang, col: k < VERIFY.verified ? C.ok : TICK_GOLD, kind: 'dot', a: 3.16 + k * .0108 });
  }
  // breakdown bars and stats
  for (let i = 0; i < 6; i++) add({ key: 'b' + i, card: CARDS.V, c: [BAR.x + BAR.w * VERIFY.links[i] / 200, BAR.y0 + i * BAR.dy], w: BAR.w * VERIFY.links[i] / 100, h: 14, col: i === 5 ? C.ink4 : barCol(VERIFY.links[i]), kind: 'bar', a: 3.5 + i * .085 });
  STATS.forEach((s, i) => add({ key: 'st' + i, card: CARDS.V, c: [40 + i * 230 + 34, 1446], w: 70, h: 44, col: C.tint, kind: 'word', text: String(s[0]), a: 3.78 + i * .07 }));
  // scope rows
  const rows = []; let y = ROWS_Y;
  SOW.forEach(z => {
    rows.push({ zone: z, y }); y += ZONE_H;
    z.items.forEach(it => { rows.push({ it, y, r: ITEMS.indexOf(it) }); y += ROW.h; });
  });
  rows.forEach(row => {
    if (!row.it) return;
    const { it, r } = row, ry = row.y, a0 = 3.22 + r * .085;
    A['row' + r] = a0 - .1;
    const ok = it.status === 'verified', lab = ok ? 'Verified' : 'Needs review';
    const sw = tw(lab, font(600, STATUS_SIZE)) + STATUS_SIZE * 2.7;
    row.status = { lab, w: sw, ok };
    // the description keeps its words: it shrinks a little if it would touch the status pill
    const room = LW - 50 - sw - 26;
    row.dsz = Math.min(27, 27 * room / tw(it.desc, font(600, 27)));
    add({ key: 's' + r, card: CARDS.S, c: [LX + LW - sw / 2, ry + ROW.l1], w: sw, h: STATUS_SIZE * 2, col: ok ? C.okT : C.amberT, kind: 'dot', round: STATUS_SIZE, a: a0 + .3 });
    let cx = LX + 50;
    row.chips = it.spec.map((s, j) => {
      const w = tw(s, CHIP_F) + CHIP_PAD * 2, ch = { s, x: cx, w };
      add({ key: `c${r}_${j}`, card: CARDS.S, c: [cx + w / 2, ry + ROW.l2], w, h: CHIP_H, round: CHIP_H / 2, col: C.slateT, kind: 'word', text: s, a: a0 + .02 + j * .03 });
      cx += w + CHIP.gap; return ch;
    });
    const qs = String(it.qty), qw = tw(qs, font(600, 24, 'mono')), uw = tw(it.unit, font(500, 19, 'mono'));
    row.qx = cx + 12; row.qw = qw;
    add({ key: 'q' + r, card: CARDS.S, c: [row.qx + (qw + 7 + uw) / 2, ry + ROW.l2], w: qw + uw + 16, h: 26, col: C.track, kind: 'word', text: `${qs} ${it.unit}`, a: a0 + .08 });
    let lx = row.qx + qw + 7 + uw + 30;
    row.links = [`${it.plan} ↗`, `${it.elev} ↗`].map((s, j) => {
      const w = tw(s, font(600, 22)), at = lx; lx += w + 24;
      add({ key: `l${r}_${j}`, card: CARDS.S, c: [at + w / 2, ry + ROW.l2], w, h: 22, col: C.tint, kind: 'word', text: s.slice(0, 6), a: a0 + .11 + j * .03 });
      return [s, at];
    });
    const dx0 = LX + LW - 5 * DOT.dx - DOT.r;
    it.chain.forEach((st, i) => add({ key: `d${r}_${i}`, card: CARDS.S, c: [dx0 + i * DOT.dx, ry + ROW.l2], w: DOT.r * 2, h: DOT.r * 2, round: DOT.r, col: st === 1 ? C.ok : st === 2 ? '#c48a2c' : C.slateT, kind: 'dot', a: a0 + .14 + i * .028 }));
  });
  // the drawing set
  HERO.forEach((s, i) => { const [x, y] = thumbXY(i); add({ key: 'th' + i, card: CARDS.P, c: [x + THUMB.w / 2, y + THUMB.h / 2], w: THUMB.w, h: THUMB.h, col: '#ffffff', kind: 'sheet', a: 3.62 + i * .045 }); });
  // breath state of every particle: scattered across the tall frame, a little pulled towards where it will land
  parts.forEach((p, i) => {
    p.depth = hash(i * 1.37 + 3.1);
    p.sc = 1.05 + p.depth * 1.25;
    p.p0 = [-120 + hash(i * 3.17) * (W + 240), -120 + hash(i * 5.31) * (H + 240)];
    p.v = [(hash(i * 7.7) - .5) * 60 * (.5 + p.depth), (hash(i * 9.13) - .5) * 80 * (.5 + p.depth)];
    p.fd = .72 + hash(i * 4.4) * .34;
    p.arc = (hash(i * 6.6) - .5) * 2;
    p.ph = hash(i * 8.8) * 6.28;
    if (!p.text && p.kind === 'word') p.text = '';
  });
  // ambient data that never lands (fades as the board forms)
  const amb = [];
  const TOK = ['W-2', 'LQ-1', 'ID-104', 'ID-105', 'ST-1', 'M-2', 'G-2', '13\'-0"', 'ELEV 2', 'ID-112', 'T-4', 'SEE ID-113', 'W-1', 'L-K1', 'ID-100', 'MP-1'];
  for (let i = 0; i < 120; i++) {
    const kind = hash(i * 2.2) < .55 ? 'word' : 'dot';
    amb.push({ amb: true, kind, text: kind === 'word' ? TOK[i % TOK.length] : '', w: 14, h: 14, round: 7, col: hash(i * 3.9) < .78 ? C.ok : '#c48a2c', depth: hash(i * 1.9 + 7), p0: [-140 + hash(i * 3.71) * (W + 280), -140 + hash(i * 5.97) * (H + 280)], v: [(hash(i * 7.3) - .5) * 70, (hash(i * 9.7) - .5) * 90], ph: hash(i * 4.1) * 6.28 });
    const q = amb[amb.length - 1]; q.sc = 1.05 + q.depth * 1.35;
  }
  // the hero chip: row 01, "W-2" (walnut end panels)
  const r0 = rows.find(r => r.it && r.r === 0), chip = r0.chips[1], cy = r0.y + ROW.l2;
  MC.font = CHIP_F; MC.textBaseline = 'middle';
  const m = MC.measureText('W-2'), gx0 = chip.x + CHIP_PAD - m.actualBoundingBoxLeft, gx1 = chip.x + CHIP_PAD + m.actualBoundingBoxRight;
  const gy0 = cy + .5 - m.actualBoundingBoxAscent, gy1 = cy + .5 + m.actualBoundingBoxDescent;
  const glyph = { x0: gx0, x1: gx1, y0: gy0, y1: gy1, w: gx1 - gx0, h: gy1 - gy0, c: [(gx0 + gx1) / 2, (gy0 + gy1) / 2] };
  const kappa = glyph.h / GLYPH.h;                                       // board px per sheet pt when the letters match
  LAY = { parts, amb, A, rows, chip: { ...chip, y: cy - CHIP_H / 2, h: CHIP_H }, glyph, chipGlyph: [CARDS.S.x + glyph.c[0], CARDS.S.y + glyph.c[1]], kappa, lockZoom: K_LOCK / kappa, squeeze: (GLYPH.w / GLYPH.h) * glyph.h / glyph.w };
  return LAY;
}

// element reveal (0..1) keyed by particle arrival
const R = (T, key, d = .32) => { const a = LAY.A[key]; return a === undefined ? 1 : ease(prog(T, a - .1, a + d)); };
const cardIn = (T, card) => ease(prog(T, 2.95 + card.d, 3.6 + card.d));

// ── board paper with a drafting grid in board space ────────────────────────
function boardPaper(ctx, cam) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = C.paper; ctx.fillRect(0, 0, W, H); ctx.restore();
  ctx.save(); ctx.translate(W / 2, cam.ay); ctx.rotate(cam.roll); ctx.scale(cam.zoom, cam.zoom); ctx.translate(-cam.x, -cam.y);
  const half = Math.hypot(W, H) / cam.zoom, x0 = Math.floor((cam.x - half) / 48) * 48, y0 = Math.floor((cam.y - half) / 48) * 48;
  ctx.lineWidth = 1 / cam.zoom;
  [[48, 'rgba(27,77,143,.035)'], [240, 'rgba(27,77,143,.03)']].forEach(([st, col]) => {
    ctx.strokeStyle = col; ctx.beginPath();
    for (let x = Math.floor(x0 / st) * st; x < cam.x + half; x += st) { ctx.moveTo(x, cam.y - half); ctx.lineTo(x, cam.y + half); }
    for (let y = Math.floor(y0 / st) * st; y < cam.y + half; y += st) { ctx.moveTo(cam.x - half, y); ctx.lineTo(cam.x + half, y); }
    ctx.stroke();
  });
  ctx.restore();
}

// ── card V: the Verified ring + breakdown ──────────────────────────────────
function cardV(ctx, T, card) {
  const g = pen(ctx), w = card.w;
  g.label('Verification', 40, 58, C.ink3, 20);
  g.alpha(ease(prog(T, 4.3, 4.9)), () => g.status('ready', w - 40, 58, { align: 'right', size: 18 }));
  // ring of 100 ticks; a highlight sweeps it when the camera arrives
  let n = 0;
  const sweep = prog(T, 5.15, 6.45), rm = (RING.r0 + RING.r1) / 2, len = (RING.r1 - RING.r0) / 2;
  ctx.lineCap = 'round'; ctx.lineWidth = 9;
  for (let k = 0; k < 100; k++) {
    const ang = -Math.PI / 2 + (k + .5) / 100 * Math.PI * 2, q = R(T, 't' + k, .25), on = k < VERIFY.verified;
    if (on && T >= LAY.A['t' + k]) n++;
    const pop = q > 0 ? .7 + .3 * spring(prog(T, LAY.A['t' + k] - .05, LAY.A['t' + k] + .5) * 1.3, 10, .7) : 1;
    const half = len * pop, c = Math.cos(ang), s = Math.sin(ang);
    ctx.strokeStyle = C.track; ctx.beginPath(); ctx.moveTo(RING.cx + c * (rm - len), RING.cy + s * (rm - len)); ctx.lineTo(RING.cx + c * (rm + len), RING.cy + s * (rm + len)); ctx.stroke();
    if (q > 0) {
      const glow = sweep > 0 && sweep < 1 ? Math.max(0, 1 - Math.abs(k / 100 - sweep * 1.2 + .1) * 9) : 0;
      ctx.globalAlpha *= q; ctx.strokeStyle = glow > 0 ? mixC(on ? C.ok : TICK_GOLD, on ? '#5fbf8a' : '#f0d49a', glow) : on ? C.ok : TICK_GOLD;
      ctx.beginPath(); ctx.moveTo(RING.cx + c * (rm - half), RING.cy + s * (rm - half)); ctx.lineTo(RING.cx + c * (rm + half), RING.cy + s * (rm + half)); ctx.stroke();
      ctx.globalAlpha /= q;
    }
  }
  ctx.lineCap = 'butt';
  const num = String(n), fN = font(700, 212, 'display'), nw = g.width(num, fN, -8), fP = font(700, 84, 'display'), pw = g.width('%', fP);
  g.alpha(ease(prog(T, 3.2, 3.5)), () => {
    g.text(num, RING.cx - pw / 2 - 4, RING.cy - 14, fN, C.ink, 'center', -8);
    g.text('%', RING.cx + nw / 2 - pw / 2 + 6, RING.cy - 58, fP, C.ok);
    g.text('VERIFIED', RING.cx, RING.cy + 108, font(600, 24, 'mono'), C.ok, 'center', 5);
  });
  g.alpha(ease(prog(T, 4.0, 4.6)), () => {
    g.text(`excl. quantity · ${100 - VERIFY.verified}% to manual review`, w / 2, 756, font(500, 24), C.ink3, 'center');
    g.dot(w / 2 - 232, 806, 8, C.ok); g.text(`Verified ${VERIFY.verified}`, w / 2 - 214, 806, font(600, 22), C.ink2);
    g.dot(w / 2 + 6, 806, 8, TICK_GOLD); g.text(`Manual review ${100 - VERIFY.verified}`, w / 2 + 24, 806, font(600, 22), C.ink2);
  });
  g.line(30, 858, w - 30, 858, C.line);
  g.alpha(ease(prog(T, 3.4, 4.0)), () => {
    g.text('Verification breakdown', 40, 916, font(700, 36, 'display'), C.ink, 'left', -.4);
    g.text('per link of the chain', 40, 958, font(500, 22), C.ink3);
  });
  CHAIN.forEach((name, i) => {
    const y = BAR.y0 + i * BAR.dy, val = VERIFY.links[i], a = LAY.A['b' + i], q = ease(prog(T, a - .05, a + .9)), qty = i === 5;
    g.alpha(ease(prog(T, 3.45 + i * .05, 3.9 + i * .05)), () => {
      g.text(name, 40, y, font(600, 24), qty ? C.ink3 : C.ink2);
      g.box(BAR.x, y - 7, BAR.w, 14, 7, C.track);
    });
    if (T >= a - .1) {
      g.box(BAR.x, y - 7, Math.max(14, BAR.w * val / 100 * q), 14, 7, qty ? C.ink4 : barCol(val));
      g.text(`${Math.round(val * q)}%`, w - 40, y, font(600, 22, 'mono'), qty ? C.ink3 : C.ink2, 'right');
    }
    if (qty) g.alpha(ease(prog(T, 4.2, 4.8)), () => g.text('measured apart', 40, y + 30, font(500, 19), C.ink4));
  });
  g.line(30, 1384, w - 30, 1384, C.line);
  STATS.forEach(([v, lab], i) => {
    const a = LAY.A['st' + i], q = ease(prog(T, a - .1, a + .7));
    g.alpha(q, () => {
      g.text(String(Math.round(v * q)), 40 + i * 230, 1446, font(700, 56, 'display'), C.ink, 'left', -1);
      g.text(lab, 40 + i * 230, 1496, font(500, 20), C.ink3);
    });
  });
}

// ── card S: the Scope of Work ──────────────────────────────────────────────
function cardS(ctx, T, card, fx) {
  const g = pen(ctx), w = card.w, L = LAY;
  g.alpha(ease(prog(T, 3.25, 3.85)), () => {
    const tw0 = g.width('Scope of Work', font(700, 44, 'display'), -.6);
    g.text('Scope of Work', 40, 64, font(700, 44, 'display'), C.ink, 'left', -.6);
    g.pill('v3', 40 + tw0 + 16, 66, C.brand, C.tint, { mono: true, size: 18 });
    g.text(REQ.project, w - 40, 64, font(600, 21), C.ink2, 'right');
    g.text(`${REQ.client} · Millwork & doors · ${REQ.sheets} sheets read`, 40, 116, font(500, 22), C.ink3);
    let cx = 40;
    ['All items', 'Verified', 'Needs review', 'Not checked'].forEach((l, i) => {
      const f = font(600, 20), bw = g.width(l, f) + 36;
      g.box(cx, 148, bw, 48, 9, i === 0 ? C.ink : C.card, i === 0 ? null : C.lineS); g.text(l, cx + 18, 172.5, f, i === 0 ? '#fff' : C.ink2); cx += bw + 8;
    });
  });
  g.line(0, 220, w, 220, C.line);
  L.rows.forEach(row => {
    if (row.zone) {
      g.alpha(ease(prog(T, 3.3 + row.y / 4000, 3.8 + row.y / 4000)), () => {
        g.label(`${row.zone.zone} · ${row.zone.floor}`, LX, row.y + 30, C.brand, 19);
        g.line(LX, row.y + 50, LX + LW, row.y + 50, C.lineS);
      });
      return;
    }
    sowRow(ctx, T, row, fx);
  });
}
function sowRow(ctx, T, row, fx) {
  const g = pen(ctx), { it, r } = row, x = LX, y = row.y, w = LW, base = R(T, 'row' + r, .5);
  if (r === 0 && fx.hl > 0) g.alpha(fx.hl, () => g.box(x - 16, y + 4, w + 32, ROW.h - 8, 12, C.tint));
  g.alpha(base, () => {
    ctx.save(); ctx.translate(0, (1 - base) * 14);
    g.text(String(it.n).padStart(2, '0'), x, y + ROW.l1, font(600, 22, 'mono'), C.ink3);
    g.text(it.desc, x + 50, y + ROW.l1, font(600, row.dsz), C.ink, 'left', -.1);
    ctx.restore();
  });
  row.chips.forEach((ch, j) => {
    if (r === 0 && j === 1) { if (!fx.chipApart) heroChip(ctx, T, fx); return; }
    g.alpha(R(T, `c${r}_${j}`), () => g.pill(ch.s, ch.x, y + ROW.l2, C.ink2, C.slateT, { mono: true, size: CHIP.size, w: 600 }));
  });
  g.alpha(R(T, 'q' + r), () => {
    g.text(String(it.qty), row.qx, y + ROW.l2, font(600, 24, 'mono'), C.ink);
    g.text(it.unit, row.qx + 7 + row.qw, y + ROW.l2 + 1, font(500, 19, 'mono'), C.ink3);
  });
  row.links.forEach(([s, lx], j) => g.alpha(R(T, `l${r}_${j}`), () => g.text(s, lx, y + ROW.l2, font(600, 22), C.brand)));
  const sq = R(T, 's' + r);
  if (sq > 0) g.alpha(sq, () => g.status(row.status.ok ? 'verified' : 'review', x + w, y + ROW.l1, { align: 'right', size: STATUS_SIZE }));
  const dx0 = x + w - 5 * DOT.dx - DOT.r;
  it.chain.forEach((st, i) => {
    const q = R(T, `d${r}_${i}`, .2), cx = dx0 + i * DOT.dx;
    g.dot(cx, y + ROW.l2, DOT.r, C.track);
    if (q > 0) g.alpha(q, () => {
      const [fg, bg] = st === 1 ? ['#fff', C.ok] : st === 2 ? ['#fff', '#c48a2c'] : [C.ink3, C.slateT];
      g.dot(cx, y + ROW.l2, DOT.r, bg); g.text(CHAIN[i][0], cx, y + ROW.l2 + .5, font(700, 15, 'mono'), fg, 'center');
    });
  });
  g.alpha(base, () => g.line(x, y + ROW.h - 2, x + w, y + ROW.h - 2, C.line));
}
// row 01's "W-2" chip. fx.walnut turns it into the printed finish; fx.squeeze condenses the letters to the drawing's
export function heroChip(ctx, T, fx = {}) {
  const g = pen(ctx), ch = LAY.chip, gl = LAY.glyph, wn = fx.walnut ?? 0, sq = fx.squeeze ?? 0;
  g.alpha(R(T, 'c0_1') * (fx.alpha ?? 1), () => {
    g.box(ch.x, ch.y, ch.w, ch.h, ch.h / 2, mixC(C.slateT, WALNUT, wn));
    if (fx.ring > 0 && fx.ring < 1) { ctx.save(); ctx.globalAlpha *= (1 - fx.ring) * .9; g.box(ch.x - fx.ring * 18, ch.y - fx.ring * 18, ch.w + fx.ring * 36, ch.h + fx.ring * 36, ch.h / 2 + fx.ring * 18, null, C.brand, 2.5); ctx.restore(); }
    ctx.save(); ctx.translate(gl.c[0], gl.c[1]); ctx.scale(lerp(1, LAY.squeeze, sq), 1); ctx.translate(-gl.c[0], -gl.c[1]);
    g.text('W-2', ch.x + CHIP_PAD, ch.y + ch.h / 2 + .5, font(lerp(600, 500, sq) | 0, CHIP.size, 'mono'), mixC(C.ink2, '#15181c', wn));
    ctx.restore();
  });
}

// ── card P: the plan with its 2D layer + the drawing set ──────────────────
const G = S103.geom;
const ROOM_SF = ROOMS.filter(r => r.name !== 'STAIRS').reduce((a, r) => a + r.sf, 0);
const LEGEND = [['Walls', C.wall, G.walls.length], ['Doors', C.door, G.doors.length], ['Rooms', C.room, `${ROOMS.length} · ${ROOM_SF.toLocaleString('en-US')} SF`], ['Millwork runs', C.mill, MILLWORK.length], ['Windows', C.win, WINDOWS.length]];
const WALLS = G.walls.map(poly => { const c = poly.reduce((a, p) => [a[0] + p[0] / poly.length, a[1] + p[1] / poly.length], [0, 0]); return { poly, d: Math.hypot(c[0] - 1160, c[1] - 850) }; });
const DMAX = Math.max(...WALLS.map(w => w.d));
// the 2D layer is drawn as the camera arrives on the plan (T 10.5)
const LAYER_T = { walls: [9.85, 10.85], doors: [10.15, 11.0], rooms: [10.55, 11.45], mill: [10.95, 11.6], win: [11.1, 11.7] };
function cardP(ctx, T, card) {
  const g = pen(ctx), w = card.w;
  g.alpha(ease(prog(T, 3.3, 3.9)), () => {
    const pw0 = g.pill('PLAN', 24, 54, '#fff', C.brand, { size: 18, mono: true });
    g.text('ID-103', 24 + pw0 + 16, 54, font(600, 26, 'mono'), C.ink);
    g.text('Furniture plan', 24 + pw0 + 132, 55, font(500, 22), C.ink3);
    const pw = g.pill('2D layer', w - 24, 54, C.brand, C.tint, { align: 'right', size: 18 });
    icon.layers(ctx, w - 24 - pw - 22, 54, 24, C.brand);
  });
  // the plan
  g.box(PV.x, PV.y, PV.w, PV.h, 10, C.sheet, C.line);
  const sheetA = ease(prog(T, 3.7, 4.6));
  g.clip(PV.x, PV.y, PV.w, PV.h, () => {
    if (sheetA > 0) g.alpha(sheetA, () => drawReal(ctx, S103, PV.ox, PV.oy, S103.pt[0] * PV.k));
    const lay = ease(prog(T, LAYER_T.walls[0] - .2, LAYER_T.walls[0] + .5));
    if (lay > 0) { ctx.fillStyle = `rgba(253,253,251,${.5 * lay})`; ctx.fillRect(PV.x, PV.y, PV.w, PV.h); }
    planLayer(ctx, T);
  }, 10);
  // legend
  LEGEND.forEach(([name, col, n], i) => {
    const y = 858 + i * 54, key = ['walls', 'doors', 'rooms', 'mill', 'win'][i], on = prog(T, ...LAYER_T[key]);
    g.alpha(ease(prog(T, 3.6 + i * .06, 4.1 + i * .06)), () => {
      g.box(40, y - 11, 22, 22, 5, on > 0 ? col : C.track);
      g.text(name, 80, y, font(600, 24), on > 0 ? C.ink : C.ink3);
      g.text(String(n), w - 40, y, font(600, 22, 'mono'), on > 0 ? C.ink2 : C.ink4, 'right');
    });
  });
  g.line(30, 1110, w - 30, 1110, C.line);
  g.alpha(ease(prog(T, 3.6, 4.2)), () => {
    g.label('Drawing set', 40, 1156, C.ink3, 19);
    g.text(`${REQ.sheets} sheets read`, w - 40, 1156, font(600, 22), C.ok, 'right');
  });
  HERO.forEach((s, i) => {
    const [x, y] = thumbXY(i), q = R(T, 'th' + i);
    if (q <= 0) return;
    g.alpha(q, () => {
      g.box(x, y, THUMB.w, THUMB.h, 5, '#fff', C.line);
      const im = img(s.thumb); if (im) ctx.drawImage(im, x + 3, y + 3, THUMB.w - 6, THUMB.h - 6);
      g.text(s.no, x, y + THUMB.h + 18, font(600, 18, 'mono'), C.ink3);
      const ck = ease(prog(T, LAY.A['th' + i] + .2, LAY.A['th' + i] + .6));
      if (ck > 0) { g.dot(x + THUMB.w - 12, y + 12, 11 * ck, C.ok); g.check(x + THUMB.w - 12, y + 12, 11, '#fff', ck); }
    });
  });
  g.alpha(ease(prog(T, 4.2, 4.8)), () => g.text('ID set · 14 sheets  ·  Base building · 49 sheets', 40, 1460, font(500, 20), C.ink3));
}
function planLayer(ctx, T) {
  const P = pp, k = PV.k;
  const pw = prog(T, ...LAYER_T.walls);
  if (pw > 0) {
    ctx.fillStyle = C.wall;
    WALLS.forEach(wl => {
      const a = clamp((pw * 1.2 - wl.d / DMAX) * 5); if (a <= 0) return;
      ctx.globalAlpha = .9 * a; ctx.beginPath(); wl.poly.forEach(([x, y], i) => ctx[i ? 'lineTo' : 'moveTo'](...P(x, y))); ctx.closePath(); ctx.fill();
    });
    ctx.globalAlpha = 1;
  }
  const pd = prog(T, ...LAYER_T.doors);
  if (pd > 0) G.doors.forEach((d, i) => {
    const q = ease(clamp(pd * 1.6 - i / G.doors.length * .6)); if (q <= 0) return;
    const [hx, hy] = P(...d.hinge), [ox, oy] = P(...d.open), [cx, cy] = P(...d.closed), r = d.r * k;
    const a0 = Math.atan2(cy - hy, cx - hx), a1 = Math.atan2(oy - hy, ox - hx);
    let da = a1 - a0; while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
    ctx.strokeStyle = C.door; ctx.lineWidth = 2; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(lerp(hx, ox, q), lerp(hy, oy, q)); ctx.stroke();
    ctx.lineWidth = 1.1; ctx.setLineDash([4, 3]); ctx.beginPath(); ctx.arc(hx, hy, r, a1, a1 - da * q, da > 0); ctx.stroke(); ctx.setLineDash([]);
    ctx.lineCap = 'butt';
  });
  const pr = prog(T, ...LAYER_T.rooms);
  if (pr > 0) ROOMS.forEach((rm, i) => {
    const q = ease(clamp(pr * 1.6 - i / ROOMS.length * .6)); if (q <= 0) return;
    ctx.beginPath(); rm.pts.forEach(([x, y], j) => ctx[j ? 'lineTo' : 'moveTo'](...P(x, y))); ctx.closePath();
    ctx.globalAlpha = q; ctx.fillStyle = 'rgba(0,158,115,.2)'; ctx.fill(); ctx.strokeStyle = C.room; ctx.lineWidth = 1.8; ctx.stroke();
    if (rm.sf > 120 && rm.name !== 'STAIRS') {
      const [cx, cy] = P(...rm.c), g = pen(ctx);
      g.text(`${rm.sf} SF`, cx, cy, font(700, rm.sf > 500 ? 19 : 14, 'mono'), '#0b6e52', 'center');
    }
    ctx.globalAlpha = 1;
  });
  const pm = prog(T, ...LAYER_T.mill);
  if (pm > 0) MILLWORK.forEach((m, i) => {
    const q = ease(clamp(pm * 1.4 - i * .1)); if (q <= 0) return;
    const [a, b] = m.pts.map(p => P(...p));
    ctx.strokeStyle = C.mill; ctx.globalAlpha = .85; ctx.lineWidth = m.d * k;
    ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(lerp(a[0], b[0], q), lerp(a[1], b[1], q)); ctx.stroke(); ctx.globalAlpha = 1;
  });
  const pn = prog(T, ...LAYER_T.win);
  if (pn > 0) WINDOWS.forEach(([x1, y1, x2, y2], i) => {
    const q = ease(clamp(pn * 1.4 - i * .05)); if (q <= 0) return;
    ctx.globalAlpha = q; ctx.strokeStyle = C.win; ctx.lineWidth = 4.4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(...P(x1, y1)); ctx.lineTo(...P(x2, y2)); ctx.stroke(); ctx.globalAlpha = 1; ctx.lineCap = 'butt';
  });
}

// ── the whole board ────────────────────────────────────────────────────────
// fx: { hl, walnut, squeeze, ring, chipApart, hole: true|scale → leave the hero chip's pill empty (a window), chipAlpha }
export function drawBoard(ctx, T, cam, fx = {}) {
  layout();
  ctx.save();
  if (fx.hole) {
    ctx.save(); cardSpace(ctx, CARDS.S, cam);
    const ch = LAY.chip, E = typeof fx.hole === 'number' ? fx.hole : 1, w = ch.w * E, h = ch.h * E, cx = ch.x + ch.w / 2, cy = ch.y + ch.h / 2;
    ctx.beginPath(); ctx.rect(-1e5, -1e5, 2e5, 2e5); ctx.roundRect(cx - w / 2, cy - h / 2, w, h, h / 2);
    ctx.restore(); ctx.clip('evenodd');
  }
  boardPaper(ctx, cam);
  ORDER.forEach(card => {
    const a = cardIn(T, card); if (a <= 0) return;
    // skip cards that are entirely off screen
    const s = cardScale(card, cam), top = toScreen(card, cam, card.w / 2, 0)[1], bot = toScreen(card, cam, card.w / 2, card.h)[1];
    if (Math.max(top, bot) < -200 * s || Math.min(top, bot) > H + 200 * s) return;
    const blur = cam.dof > 0 ? Math.abs(card.z - cam.fz) * cam.zoom * 120 * cam.dof : 0;
    layer(ctx, blur, c => {
      c.save(); cardSpace(c, card, cam);
      const sc = .975 + .025 * a; c.translate(card.w / 2, card.h / 2 + (1 - a) * 40); c.scale(sc, sc); c.translate(-card.w / 2, -card.h / 2);
      c.globalAlpha *= a;
      pen(c).card(0, 0, card.w, card.h, 18, { lift: 1 + card.z * 8 });
      if (card === CARDS.V) cardV(c, T, card);
      else if (card === CARDS.S) cardS(c, T, card, fx);
      else cardP(c, T, card);
      c.restore();
    });
  });
  ctx.restore();
  if (fx.chipApart && fx.chipAlpha > 0) {
    ctx.save(); cardSpace(ctx, CARDS.S, cam); heroChip(ctx, T, { ...fx, alpha: fx.chipAlpha }); ctx.restore();
  }
}

// ── the data field: breath → assembly ──────────────────────────────────────
const FLY = bezier(.6, 0, .16, 1);
const travel = T => .9 * (1 - Math.exp(-Math.max(0, T) / .9));           // drift that slows and settles
function breathPos(p, T) {
  const d = travel(T);
  return [p.p0[0] + p.v[0] * d + Math.sin(T * .55 + p.ph) * 6 * p.depth, p.p0[1] + p.v[1] * d + Math.cos(T * .47 + p.ph) * 5 * p.depth];
}
function breathSize(p) {
  if (p.kind === 'word') { MC.font = font(500, 11, 'mono'); const w = p.text ? MC.measureText(p.text).width + 10 : 26; return [w * p.sc, 17 * p.sc]; }
  if (p.kind === 'sheet') return [42 * p.sc, 28 * p.sc];
  if (p.kind === 'bar') return [46 * p.sc, 7 * p.sc];
  return [9 * p.sc, 9 * p.sc];
}
function drawBit(ctx, x, y, w, h, rot, fill, stroke, round, text, textA, sc) {
  ctx.save(); ctx.translate(x, y); if (rot) ctx.rotate(rot);
  ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, Math.min(round, w / 2, h / 2));
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 1.2; ctx.stroke(); }
  if (text && textA > .02) { ctx.globalAlpha *= textA; ctx.font = font(500, 11 * sc, 'mono'); ctx.fillStyle = C.ink2; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(text, 0, .5); }
  ctx.restore();
}
const BREATH_FILL = { word: 'rgba(27,77,143,.07)', dot: null, sheet: '#ffffff', bar: 'rgba(127,168,221,.75)' };
export function drawField(ctx, T, cam) {
  const L = layout(), focus = ease(prog(T, 2.1, 3.25));
  const buckets = [[], [], []];
  [...L.amb, ...L.parts].forEach(p => buckets[p.depth < .38 ? 0 : p.depth < .78 ? 1 : 2].push(p));
  const BL = [3, 1.2, 7];
  buckets.forEach((list, b) => layer(ctx, BL[b] * (1 - focus), c => {
    for (const p of list) {
      if (p.amb) {
        const fade = 1 - ease(prog(T, 2.9, 3.7)); if (fade <= 0) continue;
        const [x, y] = breathPos(p, T), out = ease(prog(T, 2.9, 3.9)) * 160, dx = x - W / 2, dy = y - H / 2, dd = Math.hypot(dx, dy) || 1;
        const [w, h] = breathSize(p);
        c.globalAlpha = fade * (b === 2 ? .45 : .7);
        drawBit(c, x + dx / dd * out, y + dy / dd * out, w, h, 0, p.kind === 'word' ? BREATH_FILL.word : p.col, p.kind === 'word' ? 'rgba(27,77,143,.6)' : null, p.kind === 'word' ? 3 : 99, p.text, 1, p.sc);
        continue;
      }
      if (T >= p.a) continue;
      const sI = p.a - p.fd, [w0, h0] = breathSize(p);
      const fill0 = p.kind === 'dot' ? p.col : BREATH_FILL[p.kind], stroke0 = p.kind === 'word' ? 'rgba(27,77,143,.62)' : p.kind === 'sheet' ? C.lineS : null;
      const appear = ease(prog(T, -.4, .5));
      if (T < sI) {
        let [x, y] = breathPos(p, T);
        const ant = ease(prog(T, 2.45, sI)) * 12;
        if (ant > 0) { const [tx, ty] = toScreen(p.card, cam, ...p.c), d = Math.hypot(tx - x, ty - y) || 1; x -= (tx - x) / d * ant; y -= (ty - y) / d * ant; }
        c.globalAlpha = appear * (b === 2 ? .5 : .82);
        drawBit(c, x, y, w0, h0, 0, fill0, stroke0, p.kind === 'dot' ? 99 : 3, p.text, 1, p.sc);
        continue;
      }
      const u = prog(T, sI, p.a), e = FLY(u), [x0, y0] = breathPos(p, sI), [x1, y1] = toScreen(p.card, cam, ...p.c);
      const s = cardScale(p.card, cam), dx = x1 - x0, dy = y1 - y0, dist = Math.hypot(dx, dy) || 1, arc = Math.sin(e * Math.PI) * Math.min(190, dist * .16) * p.arc;
      const x = lerp(x0, x1, e) - dy / dist * arc, y = lerp(y0, y1, e) + dx / dist * arc;
      const w = lerp(w0, p.w * s, e), h = lerp(h0, p.h * s, e), rot = (p.rot ?? 0) * e + cam.roll * e;
      c.globalAlpha = (1 - prog(u, .86, 1)) * lerp(b === 2 ? .5 : .82, 1, e);
      drawBit(c, x, y, w, h, rot, fill0 ? mixC(fill0, p.col, e) : p.col, stroke0 ? mixC(stroke0, 'rgba(27,77,143,0)', e) : null, lerp(p.kind === 'dot' ? 99 : 3, (p.round ?? 3) * s, e), p.text, 1 - prog(u, 0, .45), lerp(p.sc, s, e));
    }
    c.globalAlpha = 1;
  }));
}

// board blur + paper veil behind the logo (scene "human" 12.75–18.7, tail continues into scene "loop")
export const boardFx = T => {
  const back = ease(prog(T, 12.75, 13.7)) * (1 - ease(prog(T, 17.45, 18.7)));
  return { blur: 9 * back, veil: .78 * back };
};
