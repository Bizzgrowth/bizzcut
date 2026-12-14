// The board that scene "human" assembles and scene "loop" dives out of: the Verified ring (VERIFY.verified % of claims, one
// tick per percent), the breakdown per link, the Scope of Work (real SOW rows), the plan ID-103 with its 2D layer
// and the drawing set. Board units = px at zoom 1. Everything is a pure function of T = seconds since the start of
// scene "human" (scene "loop" continues the same clock at T = 18.5 + t, so the cut between them is invisible).
import { C, font } from './brand.js';
import { clamp, ease, inOut, lerp, prog, hash, spring, bezier } from './core.js';
import { pen, icon } from './ui.js';
import { layer } from './flat.js';
import { sheet, drawReal, img, HERO } from './real.js';
import { SOW, VERIFY, CHAIN, ROOMS, MILLWORK, WINDOWS, REQ } from './data.js';

export const BW = 2720, BH = 1530;
export const CARDS = {
  V: { id: 'V', x: 90, y: 96, w: 600, h: 1344, z: -.035, d: 0 },
  S: { id: 'S', x: 740, y: 96, w: 1080, h: 1344, z: 0, d: .07 },
  P: { id: 'P', x: 1870, y: 96, w: 760, h: 1344, z: .045, d: .14 },
};
const ORDER = [CARDS.V, CARDS.S, CARDS.P];
export const S103 = sheet('ID-103');
const ITEMS = SOW.flatMap(z => z.items);
export const WALNUT = '#c9b097';                         // the W-2 walnut panels as printed on ID-105

// ── colour helpers ─────────────────────────────────────────────────────────
const RGB = {};
const rgb = c => RGB[c] ??= c.startsWith('#') ? [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)).concat(1) : c.match(/[\d.]+/g).map(Number).concat(1).slice(0, 4);
export const mixC = (a, b, t) => { const p = rgb(a), q = rgb(b); return `rgba(${[0, 1, 2].map(i => Math.round(lerp(p[i], q[i], t))).join(',')},${lerp(p[3], q[3], t).toFixed(3)})`; };

// ── camera: Hermite spline through keys (Catmull-Rom tangents unless given), zoom in log space ──
// key = [T, [x, y, ln zoom, roll, focusZ, dof], tangent?]   tangent 0 = hold
function spline(T, K) {
  if (T <= K[0][0]) return K[0][1];
  if (T >= K[K.length - 1][0]) return K[K.length - 1][1];
  let i = 0; while (T > K[i + 1][0]) i++;
  const tan = j => {
    const m = K[j][2];
    if (m === 0 || j === 0 || j === K.length - 1) return m && m !== 0 ? m : K[j][1].map(() => 0);
    if (m) return m;
    return K[j][1].map((_, c) => (K[j + 1][1][c] - K[j - 1][1][c]) / (K[j + 1][0] - K[j - 1][0]));
  };
  const [t0, p0] = K[i], [t1, p1] = K[i + 1], h = t1 - t0, s = (T - t0) / h, m0 = tan(i), m1 = tan(i + 1);
  const h00 = 2 * s ** 3 - 3 * s ** 2 + 1, h10 = s ** 3 - 2 * s ** 2 + s, h01 = -2 * s ** 3 + 3 * s ** 2, h11 = s ** 3 - s ** 2;
  return p0.map((v, c) => h00 * v + h10 * h * m0[c] + h01 * p1[c] + h11 * h * m1[c]);
}
export const hermite = (t, t0, v0, m0, t1, v1, m1) => {
  const h = t1 - t0, s = clamp((t - t0) / h);
  return (2 * s ** 3 - 3 * s ** 2 + 1) * v0 + (s ** 3 - 2 * s ** 2 + s) * h * m0 + (-2 * s ** 3 + 3 * s ** 2) * v1 + (s ** 3 - s ** 2) * h * m1;
};

// the printed W-2 glyphs on ID-105, measured on the 12 px/pt macro (pt): centre and cap height
export const GLYPH = { dx: -1.5, dy: -.75, h: 8.5, w: 13.3 };
export const LOCK_T = 20.4, LOCK_ZOOM = 3.0, LOCK_SLOPE = .5;   // the camera reaches the chip (scene "loop" t = 1.9)

let KEYS = null;
function camKeys() {
  if (KEYS) return KEYS;
  const L = layout(), c = L.chipGlyph, ln = Math.log;
  KEYS = [
    [2.7, [1360, 790, ln(.58), -.038, 0, 0]],
    [4.5, [1360, 772, ln(.69), -.008, 0, 0]],
    [5.9, [1270, 500, ln(1.34), .01, 0, 1]],
    [7.3, [1300, 690, ln(1.27), .016, 0, 1]],
    [8.6, [700, 480, ln(1.3), -.012, -.035, 1]],
    [9.5, [690, 700, ln(1.24), -.017, -.035, 1]],
    [10.7, [2250, 560, ln(1.48), .012, .045, 1]],
    [11.6, [2236, 532, ln(1.6), .018, .045, 1]],
    [12.7, [1360, 772, ln(.685), 0, 0, 0]],
    [13.7, [1250, 700, ln(.62), -.012, 0, 0]],
    [17.2, [1060, 560, ln(.8), -.004, 0, .6]],
    [LOCK_T, [c[0] - GLYPH.dx * L.kappa, c[1] - GLYPH.dy * L.kappa, ln(LOCK_ZOOM), 0, 0, 1], [0, 0, LOCK_SLOPE, 0, 0, 0]],
  ];
  return KEYS;
}
export function camAt(T) {
  const [x, y, lz, roll, fz, dof] = spline(T, camKeys());
  return { x, y, zoom: Math.exp(lz), roll, fz, dof };
}

// card transform: perspective parallax for cards that float above (z > 0) or below the board plane
export const cardScale = (card, cam) => cam.zoom / (1 - card.z * cam.zoom);
export function cardSpace(ctx, card, cam) {
  const s = cardScale(card, cam);
  ctx.translate(960, 540); if (cam.roll) ctx.rotate(cam.roll); ctx.scale(s, s); ctx.translate(-cam.x + card.x, -cam.y + card.y);
}
export function toScreen(card, cam, px, py) {
  const s = cardScale(card, cam), bx = (card.x + px - cam.x) * s, by = (card.y + py - cam.y) * s;
  const c = Math.cos(cam.roll), n = Math.sin(cam.roll);
  return [960 + bx * c - by * n, 540 + bx * n + by * c];
}

// ── layout (measured once fonts are loaded) ────────────────────────────────
const MC = document.createElement('canvas').getContext('2d');
const tw = (s, f) => { MC.font = f; MC.letterSpacing = '0px'; return MC.measureText(s).width; };
const PV = { x: 24, y: 80, w: 712, h: 560, cx: 1155, cy: 845, k: .418 };           // plan view inside card P
PV.ox = PV.x + PV.w / 2 - PV.cx * PV.k; PV.oy = PV.y + PV.h / 2 - PV.cy * PV.k;
const pp = (x, y) => [PV.ox + x * PV.k, PV.oy + y * PV.k];
const RING = { cx: 300, cy: 296, r0: 166, r1: 204 };
const TICK_GOLD = '#dcb46a';

let LAY = null;
export function layout() {
  if (LAY) return LAY;
  const parts = [], A = {};
  const add = (p) => { parts.push(p); A[p.key] = p.a; };
  // ring ticks: VERIFY.verified green, the rest to manual review, arriving clockwise
  for (let k = 0; k < 100; k++) {
    const ang = -Math.PI / 2 + (k + .5) / 100 * Math.PI * 2, rm = (RING.r0 + RING.r1) / 2;
    add({ key: 't' + k, card: CARDS.V, c: [RING.cx + Math.cos(ang) * rm, RING.cy + Math.sin(ang) * rm], w: RING.r1 - RING.r0, h: 6.4, rot: ang, col: k < VERIFY.verified ? C.ok : TICK_GOLD, kind: 'dot', a: 3.16 + k * .0108 });
  }
  // breakdown bars and stats
  for (let i = 0; i < 6; i++) add({ key: 'b' + i, card: CARDS.V, c: [190 + 150 * VERIFY.links[i] / 100, 768 + i * 62], w: 300 * VERIFY.links[i] / 100, h: 10, col: i === 5 ? C.ink4 : barCol(VERIFY.links[i]), kind: 'bar', a: 3.5 + i * .085 });
  STATS.forEach((s, i) => add({ key: 'st' + i, card: CARDS.V, c: [40 + i * 135 + 30, 1206], w: 56, h: 30, col: C.tint, kind: 'word', text: String(s[0]), a: 3.78 + i * .07 }));
  // scope rows
  const rows = []; let y = 176;
  SOW.forEach(z => {
    rows.push({ zone: z, y }); y += 38;
    z.items.forEach(it => { rows.push({ it, y, r: ITEMS.indexOf(it) }); y += 92; });
  });
  const LX = 40, LW = 1000;
  rows.forEach(row => {
    if (!row.it) return;
    const { it, r } = row, ry = row.y, a0 = 3.22 + r * .085;
    A['row' + r] = a0 - .1;
    let cx = LX + 38;
    row.chips = it.spec.map((s, j) => {
      const w = tw(s, font(600, 12, 'mono')) + 21.6, ch = { s, x: cx, w };
      add({ key: `c${r}_${j}`, card: CARDS.S, c: [cx + w / 2, ry + 56], w, h: 24, col: C.slateT, kind: 'word', text: s, a: a0 + .02 + j * .03 });
      cx += w + 8; return ch;
    });
    const qs = String(it.qty), qw = tw(qs, font(600, 15, 'mono'));
    row.qx = cx + 10; row.qw = qw;
    add({ key: 'q' + r, card: CARDS.S, c: [cx + 10 + qw / 2 + 10, ry + 56], w: qw + 24, h: 18, col: C.track, kind: 'word', text: `${qs} ${it.unit}`, a: a0 + .08 });
    row.links = [[`${it.plan} ↗`, cx + 70 + qw], [`${it.elev} ↗`, cx + 150 + qw]];
    row.links.forEach(([s, lx], j) => { const w = tw(s, font(600, 14)); add({ key: `l${r}_${j}`, card: CARDS.S, c: [lx + w / 2, ry + 56], w, h: 16, col: C.tint, kind: 'word', text: s.slice(0, 6), a: a0 + .11 + j * .03 }); });
    const ok = it.status === 'verified', lab = ok ? 'Verified' : 'Needs review', sw = tw(lab, font(600, 12)) + 21.6 + 10.8;
    row.status = { lab, w: sw, ok };
    add({ key: 's' + r, card: CARDS.S, c: [LX + LW - sw / 2, ry + 22], w: sw, h: 24, col: ok ? C.okT : C.amberT, kind: 'dot', a: a0 + .3 });
    const dx0 = LX + LW - 6 * 30 + 8;
    it.chain.forEach((st, i) => add({ key: `d${r}_${i}`, card: CARDS.S, c: [dx0 + i * 30 + 10, ry + 58], w: 20, h: 20, round: 10, col: st === 1 ? C.ok : st === 2 ? '#c48a2c' : C.slateT, kind: 'dot', a: a0 + .14 + i * .028 }));
  });
  // the printed words of ID-103 land on their own boxes
  const words = S103.words.filter(w => { const [x, y] = pp((w[1] + w[3]) / 2, (w[2] + w[4]) / 2); return x > PV.x + 4 && x < PV.x + PV.w - 4 && y > PV.y + 4 && y < PV.y + PV.h - 4; });
  words.forEach((w, i) => {
    const [x0, y0] = pp(w[1], w[2]), [x1, y1] = pp(w[3], w[4]), c = [(x0 + x1) / 2, (y0 + y1) / 2];
    const d = Math.hypot(c[0] - 380, c[1] - 360) / 420;
    add({ key: 'w' + i, card: CARDS.P, c, w: Math.max(3, x1 - x0), h: Math.max(2, y1 - y0), col: 'rgba(27,77,143,.12)', kind: 'word', text: w[0], a: 3.08 + d * .9 + hash(i * 2.3) * .12, plan: true });
  });
  // the drawing set
  HERO.forEach((s, i) => { const [x, y] = thumbXY(i); add({ key: 'th' + i, card: CARDS.P, c: [x + 44, y + 29.5], w: 88, h: 59, col: '#ffffff', kind: 'sheet', a: 3.62 + i * .045 }); });
  // breath state of every particle: scattered across the frame, a little pulled towards where it will land
  parts.forEach((p, i) => {
    p.depth = hash(i * 1.37 + 3.1);
    p.sc = .75 + p.depth * 1.05;
    p.p0 = [-140 + hash(i * 3.17) * 2200, -90 + hash(i * 5.31) * 1260];
    p.v = [(hash(i * 7.7) - .5) * 80 * (.5 + p.depth), (hash(i * 9.13) - .5) * 46 * (.5 + p.depth)];
    p.fd = .72 + hash(i * 4.4) * .34;
    p.arc = (hash(i * 6.6) - .5) * 2;
    p.ph = hash(i * 8.8) * 6.28;
    if (!p.text && p.kind === 'word') p.text = '';
  });
  // ambient data that never lands (fades as the board forms)
  const amb = [];
  const TOK = ['W-2', 'LQ-1', 'ID-104', 'ID-105', 'ST-1', 'M-2', 'G-2', '13\'-0"', 'ELEV 2', 'ID-112', 'T-4', 'SEE ID-113', 'W-1', 'L-K1', 'ID-100', 'MP-1'];
  for (let i = 0; i < 130; i++) {
    const kind = hash(i * 2.2) < .55 ? 'word' : 'dot';
    amb.push({ amb: true, kind, text: kind === 'word' ? TOK[i % TOK.length] : '', w: 14, h: 14, round: 7, col: hash(i * 3.9) < .78 ? C.ok : '#c48a2c', depth: hash(i * 1.9 + 7), p0: [-160 + hash(i * 3.71) * 2240, -100 + hash(i * 5.97) * 1280], v: [(hash(i * 7.3) - .5) * 90, (hash(i * 9.7) - .5) * 50], ph: hash(i * 4.1) * 6.28 });
    const q = amb[amb.length - 1]; q.sc = .75 + q.depth * 1.2;
  }
  // the hero chip: row 01, "W-2" (walnut end panels)
  const r0 = rows.find(r => r.it && r.r === 0), chip = r0.chips[1];
  MC.font = font(600, 12, 'mono'); MC.textBaseline = 'middle';
  const m = MC.measureText('W-2'), gx0 = chip.x + 10.8 - m.actualBoundingBoxLeft, gx1 = chip.x + 10.8 + m.actualBoundingBoxRight;
  const gy0 = r0.y + 56.5 - m.actualBoundingBoxAscent, gy1 = r0.y + 56.5 + m.actualBoundingBoxDescent;
  const glyph = { x0: gx0, x1: gx1, y0: gy0, y1: gy1, w: gx1 - gx0, h: gy1 - gy0, c: [(gx0 + gx1) / 2, (gy0 + gy1) / 2] };
  const kappa = glyph.h / GLYPH.h;                                       // board px per sheet pt when the letters match
  LAY = { parts, amb, A, rows, LX, LW, chip: { ...chip, y: r0.y + 44, h: 24 }, glyph, chipGlyph: [CARDS.S.x + glyph.c[0], CARDS.S.y + glyph.c[1]], kappa, squeeze: (GLYPH.w / GLYPH.h) * glyph.h / glyph.w };
  return LAY;
}
const barCol = v => v >= 90 ? C.ok : v >= 80 ? C.d1 : C.gold;
const STATS = [[VERIFY.lines, 'Scope lines'], [VERIFY.doors, 'Doors'], [VERIFY.codes, 'Material codes'], [VERIFY.zones, 'Zones']];
const thumbXY = i => [42 + (i % 7) * 98, 1040 + Math.floor(i / 7) * 86];

// element reveal (0..1) keyed by particle arrival
const R = (T, key, d = .32) => { const a = LAY.A[key]; return a === undefined ? 1 : ease(prog(T, a - .1, a + d)); };
const cardIn = (T, card) => ease(prog(T, 2.95 + card.d, 3.6 + card.d));

// ── board paper with a drafting grid in board space ────────────────────────
function boardPaper(ctx, cam) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = C.paper; ctx.fillRect(0, 0, 1920, 1080); ctx.restore();
  ctx.save(); ctx.translate(960, 540); ctx.rotate(cam.roll); ctx.scale(cam.zoom, cam.zoom); ctx.translate(-cam.x, -cam.y);
  const half = Math.hypot(960, 540) / cam.zoom, x0 = Math.floor((cam.x - half) / 48) * 48, y0 = Math.floor((cam.y - half) / 48) * 48;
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
  g.label('Verification', 40, 52, C.ink3, 12);
  g.alpha(ease(prog(T, 4.3, 4.9)), () => g.status('ready', w - 40, 52, { align: 'right', size: 12 }));
  // ring of 100 ticks
  let n = 0;
  const sweep = prog(T, 8.3, 9.5);
  for (let k = 0; k < 100; k++) {
    const ang = -Math.PI / 2 + (k + .5) / 100 * Math.PI * 2, q = R(T, 't' + k, .25), on = k < VERIFY.verified;
    if (on && T >= LAY.A['t' + k]) n++;
    const pop = q > 0 ? .7 + .3 * spring(prog(T, LAY.A['t' + k] - .05, LAY.A['t' + k] + .5) * 1.3, 10, .7) : 1;
    const rm = (RING.r0 + RING.r1) / 2, half = (RING.r1 - RING.r0) / 2 * pop;
    const c = Math.cos(ang), s = Math.sin(ang);
    ctx.lineCap = 'round'; ctx.lineWidth = 6.4;
    ctx.strokeStyle = C.track; ctx.beginPath(); ctx.moveTo(RING.cx + c * (rm - 19), RING.cy + s * (rm - 19)); ctx.lineTo(RING.cx + c * (rm + 19), RING.cy + s * (rm + 19)); ctx.stroke();
    if (q > 0) {
      const glow = sweep > 0 && sweep < 1 ? Math.max(0, 1 - Math.abs(k / 100 - sweep * 1.2 + .1) * 9) : 0;
      ctx.globalAlpha *= q; ctx.strokeStyle = glow > 0 ? mixC(on ? C.ok : TICK_GOLD, on ? '#5fbf8a' : '#f0d49a', glow) : on ? C.ok : TICK_GOLD;
      ctx.beginPath(); ctx.moveTo(RING.cx + c * (rm - half), RING.cy + s * (rm - half)); ctx.lineTo(RING.cx + c * (rm + half), RING.cy + s * (rm + half)); ctx.stroke();
      ctx.globalAlpha /= q;
    }
  }
  ctx.lineCap = 'butt';
  const num = String(n), fN = font(700, 112, 'display'), nw = g.width(num, fN, -4), fP = font(700, 46, 'display'), pw = g.width('%', fP);
  g.alpha(ease(prog(T, 3.2, 3.5)), () => {
    g.text(num, RING.cx - pw / 2 - 2, RING.cy - 8, fN, C.ink, 'center', -4);
    g.text('%', RING.cx + nw / 2 - pw / 2 + 4, RING.cy - 26, fP, C.ok);
    g.text('VERIFIED', RING.cx, RING.cy + 62, font(600, 14, 'mono'), C.ok, 'center', 3);
  });
  g.alpha(ease(prog(T, 4.0, 4.6)), () => {
    g.text(`excl. quantity · ${100 - VERIFY.verified}% to manual review`, w / 2, 540, font(500, 15), C.ink3, 'center');
    g.dot(w / 2 - 150, 578, 5, C.ok); g.text(`Verified ${VERIFY.verified}`, w / 2 - 138, 578, font(600, 13), C.ink2);
    g.dot(w / 2 + 20, 578, 5, TICK_GOLD); g.text(`Manual review ${100 - VERIFY.verified}`, w / 2 + 32, 578, font(600, 13), C.ink2);
  });
  g.line(30, 626, w - 30, 626, C.line);
  g.alpha(ease(prog(T, 3.4, 4.0)), () => {
    g.text('Verification breakdown', 40, 674, font(700, 20, 'display'), C.ink);
    g.text('per link of the chain', 40, 700, font(500, 14), C.ink3);
  });
  CHAIN.forEach((name, i) => {
    const y = 768 + i * 62, val = VERIFY.links[i], a = LAY.A['b' + i], q = ease(prog(T, a - .05, a + .9)), qty = i === 5;
    g.alpha(ease(prog(T, 3.45 + i * .05, 3.9 + i * .05)), () => {
      g.text(name, 40, y, font(600, 16), qty ? C.ink3 : C.ink2);
      g.box(190, y - 5, 300, 10, 5, C.track);
    });
    if (T >= a - .1) {
      g.box(190, y - 5, Math.max(10, 300 * val / 100 * q), 10, 5, qty ? C.ink4 : barCol(val));
      g.text(`${Math.round(val * q)}%`, w - 40, y, font(600, 14, 'mono'), qty ? C.ink3 : C.ink2, 'right');
    }
    if (qty) g.alpha(ease(prog(T, 4.2, 4.8)), () => g.text('measured apart', 40, y + 22, font(500, 12), C.ink4));
  });
  g.line(30, 1132, w - 30, 1132, C.line);
  STATS.forEach(([v, lab], i) => {
    const a = LAY.A['st' + i], q = ease(prog(T, a - .1, a + .7));
    g.alpha(q, () => {
      g.text(String(Math.round(v * q)), 40 + i * 135, 1206, font(700, 34, 'display'), C.ink, 'left', -.5);
      g.text(lab, 40 + i * 135, 1244, font(500, 13), C.ink3);
    });
  });
}

// ── card S: the Scope of Work ──────────────────────────────────────────────
function cardS(ctx, T, card, fx) {
  const g = pen(ctx), w = card.w, L = LAY;
  g.alpha(ease(prog(T, 3.25, 3.85)), () => {
    g.text('Scope of Work', 40, 52, font(700, 30, 'display'), C.ink, 'left', -.3);
    g.pill('v3', 262, 54, C.brand, C.tint, { mono: true, size: 12 });
    g.text(REQ.project, w - 40, 52, font(600, 15), C.ink2, 'right');
    g.text(`${REQ.client} · Millwork & doors · ${REQ.sheets} sheets read`, 40, 90, font(500, 15), C.ink3);
    let cx = 40;
    ['All items', 'Verified', 'Needs review', 'Not checked'].forEach((l, i) => {
      const f = font(600, 13), bw = g.width(l, f) + 28;
      g.box(cx, 114, bw, 34, 6, i === 0 ? C.ink : C.card, i === 0 ? null : C.lineS); g.text(l, cx + 14, 131.5, f, i === 0 ? '#fff' : C.ink2); cx += bw + 6;
    });
  });
  g.line(0, 160, w, 160, C.line);
  L.rows.forEach(row => {
    if (row.zone) {
      g.alpha(ease(prog(T, 3.3 + row.y / 4000, 3.8 + row.y / 4000)), () => {
        g.label(`${row.zone.zone} · ${row.zone.floor}`, L.LX, row.y + 18, C.brand, 12);
        g.line(L.LX, row.y + 32, L.LX + L.LW, row.y + 32, C.lineS);
      });
      return;
    }
    sowRow(ctx, T, row, fx);
  });
}
function sowRow(ctx, T, row, fx) {
  const g = pen(ctx), { it, r } = row, x = LAY.LX, y = row.y, w = LAY.LW, base = R(T, 'row' + r, .5);
  if (r === 0 && fx.hl > 0) g.alpha(fx.hl, () => g.box(x - 12, y - 4, w + 24, 90, 8, C.tint));
  g.alpha(base, () => {
    ctx.save(); ctx.translate(0, (1 - base) * 10);
    g.text(String(it.n).padStart(2, '0'), x, y + 22, font(600, 13, 'mono'), C.ink3);
    g.text(it.desc, x + 38, y + 22, font(600, 17), C.ink);
    ctx.restore();
  });
  row.chips.forEach((ch, j) => {
    if (r === 0 && j === 1) { if (!fx.chipApart) heroChip(ctx, T, fx); return; }
    g.alpha(R(T, `c${r}_${j}`), () => g.pill(ch.s, ch.x, y + 56, C.ink2, C.slateT, { mono: true, size: 12, w: 600 }));
  });
  g.alpha(R(T, 'q' + r), () => {
    g.text(String(it.qty), row.qx, y + 56, font(600, 15, 'mono'), C.ink);
    g.text(it.unit, row.qx + 6 + row.qw, y + 57, font(500, 12, 'mono'), C.ink3);
  });
  row.links.forEach(([s, lx], j) => g.alpha(R(T, `l${r}_${j}`), () => g.text(s, lx, y + 56, font(600, 14), C.brand)));
  const sq = R(T, 's' + r);
  if (sq > 0) g.alpha(sq, () => g.status(row.status.ok ? 'verified' : 'review', x + w, y + 22, { align: 'right', size: 12 }));
  const dx0 = x + w - 6 * 30 + 8;
  it.chain.forEach((st, i) => {
    const q = R(T, `d${r}_${i}`, .2), cx = dx0 + i * 30 + 10;
    g.dot(cx, y + 58, 10, C.track);
    if (q > 0) g.alpha(q, () => {
      const [fg, bg] = st === 1 ? ['#fff', C.ok] : st === 2 ? ['#fff', '#c48a2c'] : [C.ink3, C.slateT];
      g.dot(cx, y + 58, 10, bg); g.text(CHAIN[i][0], cx, y + 58.5, font(700, 10, 'mono'), fg, 'center');
    });
  });
  g.alpha(base, () => g.line(x, y + 88, x + w, y + 88, C.line));
}
// row 01's "W-2" chip. fx.walnut turns it into the printed finish; fx.squeeze condenses the letters to the drawing's
export function heroChip(ctx, T, fx = {}) {
  const g = pen(ctx), ch = LAY.chip, gl = LAY.glyph, wn = fx.walnut ?? 0, sq = fx.squeeze ?? 0;
  g.alpha(R(T, 'c0_1') * (fx.alpha ?? 1), () => {
    g.box(ch.x, ch.y, ch.w, ch.h, ch.h / 2, mixC(C.slateT, WALNUT, wn));
    if (fx.ring > 0 && fx.ring < 1) { ctx.save(); ctx.globalAlpha *= (1 - fx.ring) * .9; g.box(ch.x - fx.ring * 14, ch.y - fx.ring * 14, ch.w + fx.ring * 28, ch.h + fx.ring * 28, ch.h / 2 + fx.ring * 14, null, C.brand, 2); ctx.restore(); }
    ctx.save(); ctx.translate(gl.c[0], gl.c[1]); ctx.scale(lerp(1, LAY.squeeze, sq), 1); ctx.translate(-gl.c[0], -gl.c[1]);
    g.text('W-2', ch.x + 10.8, ch.y + 12.5, font(lerp(600, 500, sq) | 0, 12, 'mono'), mixC(C.ink2, '#15181c', wn));
    ctx.restore();
  });
}

// ── card P: the plan with its 2D layer + the drawing set ──────────────────
const G = S103.geom;
const ROOM_SF = ROOMS.filter(r => r.name !== 'STAIRS').reduce((a, r) => a + r.sf, 0);
const LEGEND = [['Walls', C.wall, G.walls.length], ['Doors', C.door, G.doors.length], ['Rooms', C.room, `${ROOMS.length} · ${ROOM_SF.toLocaleString('en-US')} SF`], ['Millwork runs', C.mill, MILLWORK.length], ['Windows', C.win, WINDOWS.length]];
const WALLS = G.walls.map(poly => { const c = poly.reduce((a, p) => [a[0] + p[0] / poly.length, a[1] + p[1] / poly.length], [0, 0]); return { poly, d: Math.hypot(c[0] - 1160, c[1] - 850) }; });
const DMAX = Math.max(...WALLS.map(w => w.d));
const LAYER_T = { walls: [4.0, 5.3], doors: [4.6, 5.5], rooms: [9.9, 11.0], mill: [10.6, 11.3], win: [10.8, 11.4] };
function cardP(ctx, T, card) {
  const g = pen(ctx), w = card.w;
  g.alpha(ease(prog(T, 3.3, 3.9)), () => {
    g.pill('PLAN', 24, 46, '#fff', C.brand, { size: 11, mono: true });
    g.text('ID-103', 92, 46, font(600, 16, 'mono'), C.ink);
    g.text('Furniture plan', 164, 46, font(500, 15), C.ink3);
    const pw = g.pill('2D layer', w - 24, 46, C.brand, C.tint, { align: 'right', size: 12 });
    icon.layers(ctx, w - 24 - pw - 16, 46, 16, C.brand);
  });
  // the plan
  g.box(PV.x, PV.y, PV.w, PV.h, 8, C.sheet, C.line);
  const sheetA = ease(prog(T, 3.7, 4.6));
  g.clip(PV.x, PV.y, PV.w, PV.h, () => {
    if (sheetA > 0) g.alpha(sheetA, () => drawReal(ctx, S103, PV.ox, PV.oy, S103.pt[0] * PV.k));
    const lay = ease(prog(T, 3.95, 4.6));
    if (lay > 0) { ctx.fillStyle = `rgba(253,253,251,${.5 * lay})`; ctx.fillRect(PV.x, PV.y, PV.w, PV.h); }
    planLayer(ctx, T);
    // landed word boxes, then they give way to the sheet
    const wb = 1 - ease(prog(T, 4.3, 5.2));
    if (wb > 0) LAY.parts.forEach(p => {
      if (!p.plan) return; const q = R(T, p.key, .2) * wb; if (q <= 0) return;
      ctx.globalAlpha = q; ctx.strokeStyle = C.brand; ctx.lineWidth = .8; ctx.fillStyle = 'rgba(27,77,143,.1)';
      ctx.fillRect(p.c[0] - p.w / 2 - 1, p.c[1] - p.h / 2 - 1, p.w + 2, p.h + 2); ctx.strokeRect(p.c[0] - p.w / 2 - 1, p.c[1] - p.h / 2 - 1, p.w + 2, p.h + 2);
      ctx.globalAlpha = 1;
    });
  }, 8);
  // legend
  LEGEND.forEach(([name, col, n], i) => {
    const y = 690 + i * 52, key = ['walls', 'doors', 'rooms', 'mill', 'win'][i], on = prog(T, ...LAYER_T[key]);
    g.alpha(ease(prog(T, 3.6 + i * .06, 4.1 + i * .06)), () => {
      g.box(40, y - 8, 16, 16, 4, on > 0 ? col : C.track);
      g.text(name, 70, y, font(600, 15), on > 0 ? C.ink : C.ink3);
      g.text(String(n), w - 40, y, font(600, 14, 'mono'), on > 0 ? C.ink2 : C.ink4, 'right');
    });
  });
  g.line(30, 966, w - 30, 966, C.line);
  g.alpha(ease(prog(T, 3.6, 4.2)), () => {
    g.label('Drawing set', 40, 1008, C.ink3, 12);
    g.text(`${REQ.sheets} sheets read`, w - 40, 1008, font(600, 13), C.ok, 'right');
  });
  HERO.forEach((s, i) => {
    const [x, y] = thumbXY(i), q = R(T, 'th' + i);
    if (q <= 0) return;
    g.alpha(q, () => {
      g.box(x, y, 88, 59, 4, '#fff', C.line);
      const im = img(s.thumb); if (im) ctx.drawImage(im, x + 2, y + 2, 84, 55);
      g.text(s.no, x, y + 70, font(600, 10, 'mono'), C.ink3);
      const ck = ease(prog(T, LAY.A['th' + i] + .2, LAY.A['th' + i] + .6));
      if (ck > 0) { g.dot(x + 80, y + 8, 8 * ck, C.ok); g.check(x + 80, y + 8, 8, '#fff', ck); }
    });
  });
  g.alpha(ease(prog(T, 4.2, 4.8)), () => g.text('ID set · 14 sheets  ·  Base building · 49 sheets', 40, 1232, font(500, 13), C.ink3));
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
    ctx.strokeStyle = C.door; ctx.lineWidth = 1.6; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(lerp(hx, ox, q), lerp(hy, oy, q)); ctx.stroke();
    ctx.lineWidth = .9; ctx.setLineDash([3, 2.5]); ctx.beginPath(); ctx.arc(hx, hy, r, a1, a1 - da * q, da > 0); ctx.stroke(); ctx.setLineDash([]);
    ctx.lineCap = 'butt';
  });
  const pr = prog(T, ...LAYER_T.rooms);
  if (pr > 0) ROOMS.forEach((rm, i) => {
    const q = ease(clamp(pr * 1.6 - i / ROOMS.length * .6)); if (q <= 0) return;
    ctx.beginPath(); rm.pts.forEach(([x, y], j) => ctx[j ? 'lineTo' : 'moveTo'](...P(x, y))); ctx.closePath();
    ctx.globalAlpha = q; ctx.fillStyle = 'rgba(0,158,115,.2)'; ctx.fill(); ctx.strokeStyle = C.room; ctx.lineWidth = 1.4; ctx.stroke();
    if (rm.sf > 120 && rm.name !== 'STAIRS') {
      const [cx, cy] = P(...rm.c), g = pen(ctx);
      g.text(`${rm.sf} SF`, cx, cy, font(700, rm.sf > 500 ? 12 : 9.5, 'mono'), '#0b6e52', 'center');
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
    ctx.globalAlpha = q; ctx.strokeStyle = C.win; ctx.lineWidth = 3.4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(...P(x1, y1)); ctx.lineTo(...P(x2, y2)); ctx.stroke(); ctx.globalAlpha = 1; ctx.lineCap = 'butt';
  });
}

// ── the whole board ────────────────────────────────────────────────────────
// fx: { hl, walnut, squeeze, ring, chipApart, hole: true → leave the hero chip's pill empty (a window), chipAlpha }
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
    const blur = cam.dof > 0 ? Math.abs(card.z - cam.fz) * cam.zoom * 58 * cam.dof : 0;
    layer(ctx, blur, c => {
      c.save(); cardSpace(c, card, cam);
      const s = .975 + .025 * a; c.translate(card.w / 2, card.h / 2 + (1 - a) * 30); c.scale(s, s); c.translate(-card.w / 2, -card.h / 2);
      c.globalAlpha *= a;
      pen(c).card(0, 0, card.w, card.h, 14, { lift: 1 + card.z * 8 });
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
  return [p.p0[0] + p.v[0] * d + Math.sin(T * .55 + p.ph) * 5 * p.depth, p.p0[1] + p.v[1] * d + Math.cos(T * .47 + p.ph) * 4 * p.depth];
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
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 1.1; ctx.stroke(); }
  if (text && textA > .02) { ctx.globalAlpha *= textA; ctx.font = font(500, 11 * sc, 'mono'); ctx.fillStyle = C.ink2; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(text, 0, .5); }
  ctx.restore();
}
const BREATH_FILL = { word: 'rgba(27,77,143,.07)', dot: null, sheet: '#ffffff', bar: 'rgba(127,168,221,.75)' };
// focus: 0 = soft (breath), 1 = sharp
export function drawField(ctx, T, cam) {
  const L = layout(), focus = ease(prog(T, 2.1, 3.25));
  const buckets = [[], [], []];
  [...L.amb, ...L.parts].forEach(p => buckets[p.depth < .38 ? 0 : p.depth < .78 ? 1 : 2].push(p));
  const BL = [3, 1.2, 6.5];
  buckets.forEach((list, b) => layer(ctx, BL[b] * (1 - focus), c => {
    for (const p of list) {
      if (p.amb) {
        const fade = 1 - ease(prog(T, 2.9, 3.7)); if (fade <= 0) continue;
        const [x, y] = breathPos(p, T), out = ease(prog(T, 2.9, 3.9)) * 140, dx = x - 960, dy = y - 540, dd = Math.hypot(dx, dy) || 1;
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
        const ant = ease(prog(T, 2.45, sI)) * 10;
        if (ant > 0) { const [tx, ty] = toScreen(p.card, cam, ...p.c), d = Math.hypot(tx - x, ty - y) || 1; x -= (tx - x) / d * ant; y -= (ty - y) / d * ant; }
        c.globalAlpha = appear * (b === 2 ? .5 : .82);
        drawBit(c, x, y, w0, h0, 0, fill0, stroke0, p.kind === 'dot' ? 99 : 3, p.text, 1, p.sc);
        continue;
      }
      const u = prog(T, sI, p.a), e = FLY(u), [x0, y0] = breathPos(p, sI), [x1, y1] = toScreen(p.card, cam, ...p.c);
      const s = cardScale(p.card, cam), dx = x1 - x0, dy = y1 - y0, dist = Math.hypot(dx, dy) || 1, arc = Math.sin(e * Math.PI) * Math.min(170, dist * .16) * p.arc;
      const x = lerp(x0, x1, e) - dy / dist * arc, y = lerp(y0, y1, e) + dx / dist * arc;
      const w = lerp(w0, p.w * s, e), h = lerp(h0, p.h * s, e), rot = (p.rot ?? 0) * e + cam.roll * e;
      c.globalAlpha = (1 - prog(u, .86, 1)) * lerp(b === 2 ? .5 : .82, 1, e);
      const tgt = p.col;
      drawBit(c, x, y, w, h, rot, fill0 ? mixC(fill0, tgt, e) : tgt, stroke0 ? mixC(stroke0, 'rgba(27,77,143,0)', e) : null, lerp(p.kind === 'dot' ? 99 : 3, (p.round ?? 3) * s, e), p.text, 1 - prog(u, 0, .45), lerp(p.sc, s, e));
    }
    c.globalAlpha = 1;
  }));
}

// board blur + paper veil behind the logo (scene "human" 12.75–18.7, tail continues into scene "loop")
export const boardFx = T => {
  const back = ease(prog(T, 12.75, 13.7)) * (1 - ease(prog(T, 17.45, 18.7)));
  return { blur: 9 * back, veil: .74 * back };
};
