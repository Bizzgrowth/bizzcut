// SCENE 3 — GEOMETRY (24.8 → 33.8, 9.0 s). Real ID-103 plan geometry, top-down first, then 3D with a 2D look.
// 0.00  hard cut: the plan's vectors race in as hairlines over the sheet (camera already gliding)
// 0.70  walls: each pair of parallel lines flashes and fills orange (219 walls, a wave from the core out)
// 1.80  doors: leaf + swing arc in blue (16)
// 2.60  rooms: a fill floods out from each printed room label (green), its area in SF from the sheet's scale
// 3.70  scale: the printed note "1'-0" = 1/4"" and a printed dimension (28'-6" = 513 pt → 18 pt/ft) agree
// 4.80  the layer becomes a model: the camera tilts and orbits, walls rise, doors stand and swing, rooms float
// 9.00  hard cut, close on the model, still orbiting
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, soft, keys, bezier, drift, TAU } from '../lib/core.js';
import { W, H } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { img } from '../lib/real.js';
import * as S from '../lib/stage.js';
import { S103, SCALE, PT_FT, CX, CY, W3, WALLS, WMAX, DOORS, ROOMS, ROOM_SF, SCALE_NOTE, DIM } from '../lib/geometry-plan.js';

const DUR = 9.0, FOV = 30, TANH = Math.tan(FOV / 2 * Math.PI / 180), D2R = Math.PI / 180;
const WALL_H = 9 * PT_FT, DOOR_H = 7 * PT_FT;               // 9'-0" partitions, 7'-0" doors
const T_VEC = [-.25, .95], T_WALL = [.7, 2.3], T_DOOR = [1.8, 3.0], T_ROOM = [2.6, 4.2], T_SCALE = [3.7, 4.8];
const T_TILT = [4.75, 7.0], T_RISE = [5.0, 6.7], T_FLOAT = [5.4, 6.8];

// ── timing per element ─────────────────────────────────────────────────────
const wallT = w => lerp(T_WALL[0], T_WALL[1] - .3, w.d / WMAX);
const riseT = w => lerp(T_RISE[0], T_RISE[1] - .7, w.d / WMAX);
const DMAXD = Math.max(...DOORS.map(d => d.d));
const doorT = d => lerp(T_DOOR[0], T_DOOR[1] - .5, d.d / DMAXD);
const roomT = (r, i) => T_ROOM[0] + i / ROOMS.length * 1.0;

// ── the 2D ink layer (sheet-space texture over the plan region) ───────────
const REG = [320, 150, 2000, 1570], K = 1.5;
const TW = Math.round((REG[2] - REG[0]) * K), TH = Math.round((REG[3] - REG[1]) * K);
const tp = (x, y) => [(x - REG[0]) * K, (y - REG[1]) * K];
function drawInk(g, t) {
  g.lineCap = 'round'; g.lineJoin = 'round';
  // 1 · vectors: hairlines sweep in left → right, then give way to the classes
  const vx = lerp(REG[0] - 40, REG[2] + 40, soft(prog(t, ...T_VEC)));
  const vecA = 1 - ease(prog(t, 2.2, 3.4));
  if (vecA > 0) {
    g.save(); g.beginPath(); g.rect(0, 0, tp(vx, 0)[0], TH); g.clip();
    g.strokeStyle = C.vec; g.lineWidth = 2.2; g.globalAlpha = vecA;
    g.beginPath();
    for (const w of WALLS) for (const [a, b] of w.edges) { g.moveTo(...tp(...a)); g.lineTo(...tp(...b)); }
    for (const r of ROOMS) if (r.src === 'fill') { r.pts.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](...tp(x, y))); g.closePath(); }
    g.stroke();
    for (const d of DOORS) {
      const [hx, hy] = tp(...d.hinge), r = d.r * K;
      g.beginPath(); g.arc(hx, hy, r, -d.a1, -d.a1 - d.da, d.da > 0); g.moveTo(hx, hy); g.lineTo(...tp(...d.open)); g.stroke();
    }
    g.restore();
    // the scan front
    if (vx < REG[2]) {
      g.globalAlpha = 1;
      const [sx] = tp(vx, 0), gr = g.createLinearGradient(sx - 220, 0, sx, 0);
      gr.addColorStop(0, 'rgba(194,24,91,0)'); gr.addColorStop(1, 'rgba(194,24,91,.16)');
      g.fillStyle = gr; g.fillRect(sx - 220, 0, 220, TH);
      g.fillStyle = 'rgba(194,24,91,.9)'; g.fillRect(sx - 1.5, 0, 3, TH);
    }
  }
  // 2 · walls: the paired parallel lines flash just before the wall fills
  g.globalAlpha = 1;
  for (const w of WALLS) {
    const f = prog(t, wallT(w) - .2, wallT(w) + .15);
    if (f <= 0 || f >= 1) continue;
    g.strokeStyle = C.wall; g.lineWidth = 4.5; g.globalAlpha = Math.sin(f * Math.PI);
    g.beginPath(); for (const [a, b] of w.long) { g.moveTo(...tp(...a)); g.lineTo(...tp(...b)); } g.stroke();
  }
  // 3 · doors: leaf, then the dashed swing
  g.globalAlpha = 1;
  for (const d of DOORS) {
    const q = prog(t, doorT(d), doorT(d) + .45);
    if (q <= 0) continue;
    const [hx, hy] = tp(...d.hinge), [ox, oy] = tp(...d.open), r = d.r * K;
    const lq = ease(clamp(q * 1.8));
    g.strokeStyle = C.door; g.lineWidth = 4.2;
    g.beginPath(); g.moveTo(hx, hy); g.lineTo(lerp(hx, ox, lq), lerp(hy, oy, lq)); g.stroke();
    const aq = ease(clamp(q * 1.8 - .7));
    if (aq > 0) { g.lineWidth = 2.4; g.setLineDash([9, 7]); g.beginPath(); g.arc(hx, hy, r, -d.a1, -d.a1 - d.da * aq, d.da > 0); g.stroke(); g.setLineDash([]); }
    g.fillStyle = C.door; g.beginPath(); g.arc(hx, hy, 5, 0, TAU); g.fill();
  }
  g.globalAlpha = 1;
}

// ── room floors: one texture per room, flooded from its label ──────────────
const RK = 1.2;
function drawRoom(g, r, q, w, h) {
  const [x0, y0] = r.bbox, P = (x, y) => [(x - x0) * RK + 4, (y - y0) * RK + 4];
  g.save();
  g.beginPath(); r.pts.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](...P(x, y))); g.closePath();
  g.clip();
  const [sx, sy] = P(...r.seed), R = Math.hypot(w, h) * ease(q);
  g.beginPath(); g.arc(sx, sy, R, 0, TAU);
  g.fillStyle = 'rgba(0,158,115,.26)'; g.fill();
  // flood front
  if (q < 1) { g.strokeStyle = 'rgba(0,158,115,.9)'; g.lineWidth = 3; g.stroke(); }
  g.restore();
  if (q > .6) {
    g.globalAlpha = ease(prog(q, .6, 1));
    g.beginPath(); r.pts.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](...P(x, y))); g.closePath();
    g.strokeStyle = C.room; g.lineWidth = 3; g.stroke(); g.globalAlpha = 1;
  }
}

// ── camera ────────────────────────────────────────────────────────────────
const C0 = [40, -70, 0];
const CAMK = [
  [0, [...C0, Math.log(2650), 90, 0, 1230, -3]],
  [1.4, [...C0, Math.log(3380), 90, 0, 1200, 0], ease],
  [4.75, [...C0, Math.log(3080), 90, 0, 1200, 0], soft],
  [7.0, [60, 40, 40, Math.log(2900), 44, 32, 1040, 0], bezier(.45, 0, .25, 1)],
  [10.4, [170, 20, 60, Math.log(1250), 30, 80, 960, 0], bezier(.4, 0, .6, 1)],
];
function camAt(t) {
  const [sx, sy, sz, ld, el, az, px, rl] = keys(t, CAMK, inOut);
  const d = Math.exp(ld), e = el * D2R, a = (az + drift(t, .2, 1.2, 3)) * D2R;
  const off = (px - 960) * 2 * d * TANH / H;
  const look = [sx - Math.cos(a) * off, sy - Math.sin(a) * off, sz];
  const pos = [look[0] + d * Math.cos(e) * Math.sin(a), look[1] - d * Math.cos(e) * Math.cos(a), look[2] + d * Math.sin(e)];
  return { pos, look, fov: FOV, roll: -a + rl * D2R, d };
}

// ── 3D model pieces ───────────────────────────────────────────────────────
const TOP = '#d55e00', SIDE_A = '#f2ae80', SIDE_B = '#f8d3b8';
function wallMeshes(t) {
  WALLS.forEach((w, i) => {
    const a = ease(prog(t, wallT(w), wallT(w) + .3));
    if (a <= 0) return;
    const hq = ease(prog(t, riseT(w), riseT(w) + .7));
    const h = 1.2 + (WALL_H - 1.2) * hq, op = a >= 1 ? 1 : a * .92;
    const [cx, cy] = W3(...w.c);
    S.plane('g3-wt' + i, null, { pos: [cx, cy, h], size: [w.L, Math.max(w.T, 1.2)], rot: [0, 0, w.ang], color: TOP, opacity: op, order: 3 });
    if (hq <= .002) return;
    w.edges.forEach(([p, q], k) => {
      const L = Math.hypot(q[0] - p[0], q[1] - p[1]); if (L < .5) return;
      const ang = Math.atan2(-(q[1] - p[1]), q[0] - p[0]), [mx, my] = W3((p[0] + q[0]) / 2, (p[1] + q[1]) / 2);
      const shade = Math.abs(Math.cos(ang)) > .7 ? SIDE_A : SIDE_B;
      S.plane(`g3-ws${i}-${k}`, null, { pos: [mx, my, h / 2], size: [L, h], rot: [Math.PI / 2, ang, 0], color: shade, opacity: op, order: 2 });
    });
  });
}
function doorMeshes(t) {
  DOORS.forEach((d, i) => {
    const q = ease(prog(t, riseT({ d: d.d * WMAX / DMAXD }) + .35, riseT({ d: d.d * WMAX / DMAXD }) + 1.0));
    if (q <= 0) return;
    // stand up, then a slow swing toward closed and back
    const sw = Math.max(0, Math.sin(clamp((t - 6.5 - i * .06) / 2.6) * Math.PI)) * .45;
    const ang = d.a1 + d.da * sw, h = DOOR_H * q;
    const [hx, hy] = W3(...d.hinge);
    S.plane('g3-d' + i, null, { pos: [hx + Math.cos(ang) * d.r / 2, hy + Math.sin(ang) * d.r / 2, h / 2], size: [d.r, Math.max(h, .5)], rot: [Math.PI / 2, ang, 0], color: C.door, opacity: .88, order: 4 });
  });
}

// ── 2D overlays ───────────────────────────────────────────────────────────
const P = S.project;
function roomChips(ctx, t, fl) {
  const g = pen(ctx), out = 1 - ease(prog(t, 6.9, 7.6));
  ROOMS.forEach((r, i) => {
    const a = ease(prog(t, roomT(r, i) + .45, roomT(r, i) + .8)) * out;
    if (a <= 0) return;
    const [sx, sy] = P(W3(r.seed[0], r.seed[1], 6 + fl + (WALL_H + 30) * ease(prog(t, T_RISE[0], T_RISE[1])) * 0));
    const nm = r.name.replace('PRINCIPAL ', 'PRINC. ').replace('CONFERENCE ', 'CONF. '), big = r.sf >= 150;
    const f1 = font(700, big ? 12 : 10.5, 'mono'), f2 = font(600, big ? 12.5 : 11, 'mono');
    const w1 = g.width(nm, f1, .5) + 14, w2 = g.width(`${r.sf} SF`, f2) + 14, hh = big ? 24 : 20;
    g.at(sx, sy, () => {
      g.box(-(w1 + w2) / 2, -hh / 2, w1 + w2, hh, hh / 2, 'rgba(255,255,255,.96)', C.room, 1.1);
      g.text(nm, -(w1 + w2) / 2 + 7, .5, f1, C.room, 'left', .5);
      g.box(-(w1 + w2) / 2 + w1, -hh / 2, w2, hh, [0, hh / 2, hh / 2, 0], C.room);
      g.text(`${r.sf} SF`, -(w1 + w2) / 2 + w1 + 7, .5, f2, '#fff');
    }, { a, s: .85 + .15 * a });
  });
}
function scaleProof(ctx, t) {
  const a = ease(prog(t, T_SCALE[0], T_SCALE[0] + .3)) * (1 - ease(prog(t, 4.9, 5.4)));
  if (a <= 0) return;
  const g = pen(ctx);
  // the printed scale note, boxed
  const q = [[SCALE_NOTE[0] - 6, SCALE_NOTE[1] - 6], [SCALE_NOTE[2] + 6, SCALE_NOTE[1] - 6], [SCALE_NOTE[2] + 6, SCALE_NOTE[3] + 6], [SCALE_NOTE[0] - 6, SCALE_NOTE[3] + 6]].map(([x, y]) => P(W3(x, y)));
  g.alpha(a, () => {
    ctx.beginPath(); q.forEach((p, i) => ctx[i ? 'lineTo' : 'moveTo'](p[0], p[1])); ctx.closePath();
    ctx.fillStyle = 'rgba(118,118,118,.1)'; ctx.fill(); ctx.strokeStyle = C.ink2; ctx.lineWidth = 2; ctx.stroke();
    g.pill(`1/4" = 1'-0"  ·  ${PT_FT} pt / ft`, q[1][0] + 14, (q[1][1] + q[2][1]) / 2, '#fff', C.ink2, { mono: true, size: 12.5, h: 28 });
  });
  // the printed dimension: extension ticks, line drawing on, value
  const dq = ease(prog(t, T_SCALE[0] + .25, T_SCALE[0] + .8));
  const [a0, a1] = DIM.line, p0 = P(W3(...a0)), p1 = P(W3(...a1));
  g.alpha(a, () => {
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2.2;
    const ex = lerp(p0[0], p1[0], dq), ey = lerp(p0[1], p1[1], dq);
    ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(ex, ey); ctx.stroke();
    [p0, [ex, ey]].forEach(([x, y]) => { ctx.beginPath(); ctx.moveTo(x - 7, y + 7); ctx.lineTo(x + 7, y - 7); ctx.moveTo(x, y - 14); ctx.lineTo(x, y + 14); ctx.stroke(); });
    const la = ease(prog(t, T_SCALE[0] + .6, T_SCALE[0] + .9));
    g.alpha(la, () => {
      const mx = (p0[0] + p1[0]) / 2, my = (p0[1] + p1[1]) / 2;
      g.card(mx - 190, my + 26, 380, 70, 10);
      g.text(DIM.text, mx - 170, my + 52, font(700, 22, 'mono'), C.ink);
      g.text('printed · ID-101', mx + 170, my + 52, font(500, 12, 'mono'), C.ink3, 'right');
      g.text(`${DIM.pt.toFixed(1)} pt ÷ ${DIM.ft} ft = ${DIM.ptPerFt.toFixed(1)} pt/ft`, mx - 170, my + 78, font(500, 13.5, 'mono'), C.ink2);
      g.dot(mx + 160, my + 77, 9, C.okT); g.check(mx + 160, my + 77, 10, C.ok, ease(prog(t, T_SCALE[0] + .8, T_SCALE[0] + 1.0)));
    });
  });
}
function hud(ctx, t) {
  const g = pen(ctx), inP = ease(prog(t, .15, .7)), out = easeIn(prog(t, 4.75, 5.35));
  if (inP <= 0 || out >= 1) return;
  const x = 64 - (1 - inP) * 70 - out * 140, y = 214, w = 392, h = 560;
  g.alpha(inP * (1 - out), () => {
    g.card(x, y, w, h, 12);
    icon.layers(ctx, x + 32, y + 40, 20, C.ink);
    g.text('Plan geometry', x + 54, y + 40, font(700, 19, 'display'), C.ink);
    g.text('ID-103', x + w - 26, y + 41, font(600, 13, 'mono'), C.ink3, 'right');
    g.label('Vector reading · Furniture plan', x + 26, y + 80, C.vec, 11.5);
    g.line(x + 22, y + 102, x + w - 22, y + 102, C.line);
    const rows = [
      [C.wall, 'Walls', 'paired parallel lines', WALLS.length, T_WALL],
      [C.door, 'Doors', 'leaf + swing arc', DOORS.length, T_DOOR],
      [C.room, 'Rooms', 'flood fill from each label', ROOMS.length, T_ROOM],
      [C.view, 'Scale', 'printed note + dimension', null, T_SCALE],
    ];
    rows.forEach(([col, name, how, n, [a, b]], i) => {
      const ry = y + 142 + i * 70, on = ease(prog(t, a - .1, a + .2));
      g.alpha(.35 + .65 * on, () => {
        g.box(x + 26, ry - 9, 18, 18, 4, col);
        g.text(name, x + 58, ry - 6, font(600, 17), C.ink);
        g.text(how, x + 58, ry + 16, font(500, 13), C.ink3);
        if (n !== null) g.text(String(Math.round(n * clamp(prog(t, a, b)))), x + w - 26, ry, font(700, 22, 'display'), on > 0 ? C.ink : C.ink4, 'right');
        else g.text(`${PT_FT} pt/ft`, x + w - 26, ry, font(600, 15, 'mono'), on > 0 ? C.ink : C.ink4, 'right');
      });
      if (i < 3) g.line(x + 22, ry + 35, x + w - 22, ry + 35, C.line);
    });
    // area formula and total
    const fy = y + 440, k = ease(prog(t, T_ROOM[0] + .3, T_ROOM[1]));
    g.line(x + 22, fy - 16, x + w - 22, fy - 16, C.line);
    g.label('Area', x + 26, fy + 8, C.ink3, 11.5);
    g.text(`pt² × (${SCALE}/72)² ÷ 144`, x + w - 26, fy + 8, font(500, 13, 'mono'), C.ink2, 'right');
    const tot = Math.round(ROOM_SF * k).toLocaleString('en-US');
    g.text(tot, x + 26, fy + 62, font(700, 40, 'display'), C.ink);
    g.text('SF of rooms', x + 34 + g.width(tot, font(700, 40, 'display')), fy + 66, font(500, 14), C.ink3);
  });
}

// ── the act ───────────────────────────────────────────────────────────────
function draw(ctx, t) {
  S.begin('#f3f1ec');
  const sheetPos = W3(S103.pt[0] / 2, S103.pt[1] / 2, 0);
  S.plane('g3-sheet', img(S103.hi) ?? img(S103.img), { pos: sheetPos, size: [S103.pt[0], S103.pt[1]], order: 0 });
  // veil: the sheet softens under the vectors, then becomes a pale floor for the model
  const veil = lerp(.5, .86, ease(prog(t, T_TILT[0], T_TILT[0] + 1.2)));
  S.plane('g3-veil', null, { pos: [sheetPos[0], sheetPos[1], .3], size: [S103.pt[0] + 4, S103.pt[1] + 4], color: '#f7f6f3', opacity: veil, order: 1, blend: true });
  // ink layer (redrawn while it animates)
  const live = t < 3.5;
  const key = live ? Math.round(t * 120) : 'still';
  const ink = S.surface('g3-ink', TW, TH, g => drawInk(g, live ? t : 3.5), key);
  S.plane('g3-ink', ink, { pos: W3((REG[0] + REG[2]) / 2, (REG[1] + REG[3]) / 2, .6), size: [REG[2] - REG[0], REG[3] - REG[1]], order: 2, blend: true });
  // rooms: flood, then float as tinted floors
  const fl = 34 * ease(prog(t, ...T_FLOAT));
  ROOMS.forEach((r, i) => {
    const q = prog(t, roomT(r, i), roomT(r, i) + .7);
    if (q <= 0) return;
    const w = Math.ceil((r.bbox[2] - r.bbox[0]) * RK) + 8, h = Math.ceil((r.bbox[3] - r.bbox[1]) * RK) + 8;
    const tex = S.surface('g3-r' + i, w, h, (g, ww, hh) => drawRoom(g, r, q, ww, hh), q >= 1 ? 'done' : Math.round(q * 60));
    const rise = fl * (.7 + .3 * Math.sin(i * 1.7));
    S.plane('g3-r' + i, tex, { pos: W3((r.bbox[0] + r.bbox[2]) / 2, (r.bbox[1] + r.bbox[3]) / 2, .9 + rise), size: [w / RK, h / RK], order: 2.5, blend: true });
  });
  wallMeshes(t);
  doorMeshes(t);
  const cam = camAt(t);
  ctx.drawImage(S.render({ ...cam, focus: cam.d, aperture: .25 * ease(prog(t, 6.2, 8)), maxblur: .006 }), 0, 0);

  roomChips(ctx, t, fl);
  scaleProof(ctx, t);
  hud(ctx, t);
}

export default {
  draw,
  // no sub-frames within 20 ms of either cut: they would sample the neighbouring scene
  mb: t => (t > .02 && t < .5) || (t > 4.9 && t < DUR - .02) ? 3 : 1,
};
