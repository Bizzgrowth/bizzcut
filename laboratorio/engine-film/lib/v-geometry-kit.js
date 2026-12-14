// Scene 3 (geometry) building blocks for the vertical cut. The horizontal scene keeps these private, so they are
// mirrored here unchanged (same timing, colours and real ID-103 data from lib/geometry-plan.js): the 2D ink layer
// (vectors → walls → doors), the per-room flood fill, and the 3D wall / door meshes. Mesh ids use the 'vg3-' prefix.
import { C } from './brand.js';
import { clamp, ease, lerp, prog, soft, TAU } from './core.js';
import * as S from './stage.js';
import { PT_FT, W3, WALLS, WMAX, DOORS, ROOMS } from './geometry-plan.js';

export const WALL_H = 9 * PT_FT, DOOR_H = 7 * PT_FT;                 // 9'-0" partitions, 7'-0" doors
export const T_VEC = [-.25, .95], T_WALL = [.7, 2.3], T_DOOR = [1.8, 3.0], T_ROOM = [2.6, 4.2], T_SCALE = [3.7, 4.8];
export const T_TILT = [4.75, 7.0], T_RISE = [5.0, 6.7], T_FLOAT = [5.4, 6.8];

export const wallT = w => lerp(T_WALL[0], T_WALL[1] - .3, w.d / WMAX);
export const riseT = w => lerp(T_RISE[0], T_RISE[1] - .7, w.d / WMAX);
const DMAXD = Math.max(...DOORS.map(d => d.d));
export const doorT = d => lerp(T_DOOR[0], T_DOOR[1] - .5, d.d / DMAXD);
export const roomT = (r, i) => T_ROOM[0] + i / ROOMS.length * 1.0;

// ── the 2D ink layer (sheet-space texture over the plan region) ───────────
export const REG = [320, 150, 2000, 1570], K = 1.5;
export const TW = Math.round((REG[2] - REG[0]) * K), TH = Math.round((REG[3] - REG[1]) * K);
const tp = (x, y) => [(x - REG[0]) * K, (y - REG[1]) * K];
export function drawInk(g, t, { lw = 1 } = {}) {
  g.lineCap = 'round'; g.lineJoin = 'round';
  const vx = lerp(REG[0] - 40, REG[2] + 40, soft(prog(t, ...T_VEC)));
  const vecA = 1 - ease(prog(t, 2.2, 3.4));
  if (vecA > 0) {
    g.save(); g.beginPath(); g.rect(0, 0, tp(vx, 0)[0], TH); g.clip();
    g.strokeStyle = C.vec; g.lineWidth = 2.2 * lw; g.globalAlpha = vecA;
    g.beginPath();
    for (const w of WALLS) for (const [a, b] of w.edges) { g.moveTo(...tp(...a)); g.lineTo(...tp(...b)); }
    for (const r of ROOMS) if (r.src === 'fill') { r.pts.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](...tp(x, y))); g.closePath(); }
    g.stroke();
    for (const d of DOORS) {
      const [hx, hy] = tp(...d.hinge), r = d.r * K;
      g.beginPath(); g.arc(hx, hy, r, -d.a1, -d.a1 - d.da, d.da > 0); g.moveTo(hx, hy); g.lineTo(...tp(...d.open)); g.stroke();
    }
    g.restore();
    if (vx < REG[2]) {
      g.globalAlpha = 1;
      const [sx] = tp(vx, 0), gr = g.createLinearGradient(sx - 220, 0, sx, 0);
      gr.addColorStop(0, 'rgba(194,24,91,0)'); gr.addColorStop(1, 'rgba(194,24,91,.16)');
      g.fillStyle = gr; g.fillRect(sx - 220, 0, 220, TH);
      g.fillStyle = 'rgba(194,24,91,.9)'; g.fillRect(sx - 2, 0, 4, TH);
    }
  }
  g.globalAlpha = 1;
  for (const w of WALLS) {
    const f = prog(t, wallT(w) - .2, wallT(w) + .15);
    if (f <= 0 || f >= 1) continue;
    g.strokeStyle = C.wall; g.lineWidth = 4.5 * lw; g.globalAlpha = Math.sin(f * Math.PI);
    g.beginPath(); for (const [a, b] of w.long) { g.moveTo(...tp(...a)); g.lineTo(...tp(...b)); } g.stroke();
  }
  g.globalAlpha = 1;
  for (const d of DOORS) {
    const q = prog(t, doorT(d), doorT(d) + .45);
    if (q <= 0) continue;
    const [hx, hy] = tp(...d.hinge), [ox, oy] = tp(...d.open), r = d.r * K;
    const lq = ease(clamp(q * 1.8));
    g.strokeStyle = C.door; g.lineWidth = 4.2 * lw;
    g.beginPath(); g.moveTo(hx, hy); g.lineTo(lerp(hx, ox, lq), lerp(hy, oy, lq)); g.stroke();
    const aq = ease(clamp(q * 1.8 - .7));
    if (aq > 0) { g.lineWidth = 2.4 * lw; g.setLineDash([9, 7]); g.beginPath(); g.arc(hx, hy, r, -d.a1, -d.a1 - d.da * aq, d.da > 0); g.stroke(); g.setLineDash([]); }
    g.fillStyle = C.door; g.beginPath(); g.arc(hx, hy, 5 * lw, 0, TAU); g.fill();
  }
  g.globalAlpha = 1;
}

// ── room floors: one texture per room, flooded from its label ──────────────
export const RK = 1.2;
export function drawRoom(g, r, q, w, h) {
  const [x0, y0] = r.bbox, P = (x, y) => [(x - x0) * RK + 4, (y - y0) * RK + 4];
  g.save();
  g.beginPath(); r.pts.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](...P(x, y))); g.closePath();
  g.clip();
  const [sx, sy] = P(...r.seed), R = Math.hypot(w, h) * ease(q);
  g.beginPath(); g.arc(sx, sy, R, 0, TAU);
  g.fillStyle = 'rgba(0,158,115,.26)'; g.fill();
  if (q < 1) { g.strokeStyle = 'rgba(0,158,115,.9)'; g.lineWidth = 3; g.stroke(); }
  g.restore();
  if (q > .6) {
    g.globalAlpha = ease(prog(q, .6, 1));
    g.beginPath(); r.pts.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](...P(x, y))); g.closePath();
    g.strokeStyle = C.room; g.lineWidth = 3; g.stroke(); g.globalAlpha = 1;
  }
}

// ── 3D model pieces ───────────────────────────────────────────────────────
const TOP = '#d55e00', SIDE_A = '#f2ae80', SIDE_B = '#f8d3b8';
export function wallMeshes(t) {
  WALLS.forEach((w, i) => {
    const a = ease(prog(t, wallT(w), wallT(w) + .3));
    if (a <= 0) return;
    const hq = ease(prog(t, riseT(w), riseT(w) + .7));
    const h = 1.2 + (WALL_H - 1.2) * hq, op = a >= 1 ? 1 : a * .92;
    const [cx, cy] = W3(...w.c);
    S.plane('vg3-wt' + i, null, { pos: [cx, cy, h], size: [w.L, Math.max(w.T, 1.2)], rot: [0, 0, w.ang], color: TOP, opacity: op, order: 3 });
    if (hq <= .002) return;
    w.edges.forEach(([p, q], k) => {
      const L = Math.hypot(q[0] - p[0], q[1] - p[1]); if (L < .5) return;
      const ang = Math.atan2(-(q[1] - p[1]), q[0] - p[0]), [mx, my] = W3((p[0] + q[0]) / 2, (p[1] + q[1]) / 2);
      const shade = Math.abs(Math.cos(ang)) > .7 ? SIDE_A : SIDE_B;
      S.plane(`vg3-ws${i}-${k}`, null, { pos: [mx, my, h / 2], size: [L, h], rot: [Math.PI / 2, ang, 0], color: shade, opacity: op, order: 2 });
    });
  });
}
export function doorMeshes(t) {
  DOORS.forEach((d, i) => {
    const q = ease(prog(t, riseT({ d: d.d * WMAX / DMAXD }) + .35, riseT({ d: d.d * WMAX / DMAXD }) + 1.0));
    if (q <= 0) return;
    const sw = Math.max(0, Math.sin(clamp((t - 6.5 - i * .06) / 2.6) * Math.PI)) * .45;
    const ang = d.a1 + d.da * sw, h = DOOR_H * q;
    const [hx, hy] = W3(...d.hinge);
    S.plane('vg3-d' + i, null, { pos: [hx + Math.cos(ang) * d.r / 2, hy + Math.sin(ang) * d.r / 2, h / 2], size: [d.r, Math.max(h, .5)], rot: [Math.PI / 2, ang, 0], color: C.door, opacity: .88, order: 4 });
  });
}
