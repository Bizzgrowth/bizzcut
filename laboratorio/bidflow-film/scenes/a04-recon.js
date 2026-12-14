// ACT 4 — 2D RECONSTRUCTION (≈28 s)
// Real ID-103 with the product's own reconstruction (walls and doors from the plan-geometry pass,
// rooms / millwork / windows traced on the sheet). The sheet fades, every class draws on, then the
// layers separate in space while the camera orbits, and settle back.
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, keys, lerp, prog, hash, soft } from '../lib/core.js';
import { paper, W, H } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { headline, showing, chapter } from '../lib/type.js';
import { sheet, img, words } from '../lib/real.js';
import { ROOMS, MILLWORK, WINDOWS, PT_PER_FT } from '../lib/data.js';
import * as S from '../lib/stage.js';

const DUR = 28;
const S103 = sheet('ID-103'), G = S103.geom;
const SWW = 1296, SWH = 864, TEX = 2048, K = TEX / S103.pt[0];
const toW = (px, py, z = 0) => [px * .5 - SWW / 2, SWH / 2 - py * .5, z];
const frontal = (worldW, screenW, fov = 30) => worldW * H / (2 * Math.tan(fov / 2 * Math.PI / 180) * screenW);
const D0 = frontal(SWW, 1300), LX = 270;

// classes as the product names them
const TAGS = words(S103, /^(CH|ST|T|S)-\d$/);
const VIEW = (() => {
  const ws = S103.words.filter(w => w[2] > 1540 && w[1] < 520);
  return ws.length ? [Math.min(...ws.map(w => w[1])), Math.min(...ws.map(w => w[2])), Math.max(...ws.map(w => w[3])), Math.max(...ws.map(w => w[4]))] : [270, 1560, 520, 1600];
})();
const CLASSES = [
  { id: 'walls', name: 'Walls', color: C.wall, n: G.walls.length, t: 3.0 },
  { id: 'doors', name: 'Doors (leaf and swing)', color: C.door, n: G.doors.length, t: 5.6 },
  { id: 'rooms', name: 'Rooms (with name)', color: C.room, n: ROOMS.length, t: 7.6 },
  { id: 'mill', name: 'Millwork runs', color: C.mill, n: MILLWORK.length, t: 10.2 },
  { id: 'win', name: 'Windows', color: C.win, n: WINDOWS.length, t: 10.8 },
  { id: 'view', name: 'Views (title and scale)', color: C.view, n: 1, t: 11.3 },
  { id: 'tags', name: 'Tags with leader and target', color: C.tag, n: TAGS.length, t: 11.6 },
];
const ROOM_SF = ROOMS.filter(r => r.name !== 'STAIRS').reduce((a, r) => a + r.sf, 0);
const EXPLODE = [12.6, 15.0, 20.6, 23.0];
const LAYER_Z = { walls: 150, doors: 290, rooms: 430, mill: 570, tags: 570 };
const explodeAt = t => inOut(prog(t, EXPLODE[0], EXPLODE[1])) * (1 - inOut(prog(t, EXPLODE[2], EXPLODE[3])));

// walls revealed as a wave from the core outwards
const WALLS = G.walls.map(poly => {
  const c = poly.reduce((a, p) => [a[0] + p[0] / poly.length, a[1] + p[1] / poly.length], [0, 0]);
  return { poly, d: Math.hypot(c[0] - 1180, c[1] - 860) };
}).sort((a, b) => a.d - b.d);
const DMAX = WALLS[WALLS.length - 1]?.d ?? 1;

// ── layer textures (sheet space, transparent) ─────────────────────────────
const P = (x, y) => [x * K, y * K];
function drawWalls(g, p) {
  g.fillStyle = C.wall;
  WALLS.forEach(w => {
    const a = clamp((p * 1.15 - w.d / DMAX) * 6);
    if (a <= 0) return;
    g.globalAlpha = .9 * a; g.beginPath(); w.poly.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](...P(x, y))); g.closePath(); g.fill();
    g.strokeStyle = '#a84600'; g.lineWidth = 1.2; g.stroke();
  });
  g.globalAlpha = 1;
}
function drawDoors(g, p) {
  G.doors.forEach((d, i) => {
    const q = clamp(p * 1.6 - i / G.doors.length * .6);
    if (q <= 0) return;
    const [hx, hy] = P(...d.hinge), [ox, oy] = P(...d.open), [cx, cy] = P(...d.closed), r = d.r * K;
    const a0 = Math.atan2(cy - hy, cx - hx), a1 = Math.atan2(oy - hy, ox - hx);
    let da = a1 - a0; while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
    g.strokeStyle = C.door; g.lineWidth = 3.2; g.lineCap = 'round';
    const lq = ease(clamp(q * 2));
    g.beginPath(); g.moveTo(hx, hy); g.lineTo(lerp(hx, ox, lq), lerp(hy, oy, lq)); g.stroke();
    const aq = ease(clamp(q * 2 - .6));
    if (aq > 0) { g.lineWidth = 1.8; g.setLineDash([7, 5]); g.beginPath(); g.arc(hx, hy, r, a1, a1 - da * aq, da > 0); g.stroke(); g.setLineDash([]); }
    g.fillStyle = C.door; g.beginPath(); g.arc(hx, hy, 4, 0, Math.PI * 2); g.fill();
  });
}
function drawRooms(g, p) {
  ROOMS.forEach((r, i) => {
    const q = ease(clamp(p * 1.5 - i / ROOMS.length * .5));
    if (q <= 0) return;
    g.beginPath(); r.pts.forEach(([x, y], j) => g[j ? 'lineTo' : 'moveTo'](...P(x, y))); g.closePath();
    g.globalAlpha = q; g.fillStyle = 'rgba(0,158,115,.22)'; g.fill(); g.strokeStyle = C.room; g.lineWidth = 3; g.stroke();
  });
  g.globalAlpha = 1;
}
function drawMisc(g, pm, pw, pv, pt) {
  // millwork runs: thick amber bars along the run
  MILLWORK.forEach((m, i) => {
    const q = ease(clamp(pm * 1.4 - i * .1)); if (q <= 0) return;
    const [a, b] = m.pts.map(pp => P(...pp));
    g.strokeStyle = C.mill; g.globalAlpha = .9; g.lineWidth = m.d * K; g.lineCap = 'butt';
    g.beginPath(); g.moveTo(...a); g.lineTo(lerp(a[0], b[0], q), lerp(a[1], b[1], q)); g.stroke();
  });
  WINDOWS.forEach(([x1, y1, x2, y2], i) => {
    const q = ease(clamp(pw * 1.4 - i * .05)); if (q <= 0) return;
    g.globalAlpha = q; g.strokeStyle = C.win; g.lineWidth = 9; g.lineCap = 'round';
    g.beginPath(); g.moveTo(...P(x1, y1)); g.lineTo(...P(x2, y2)); g.stroke();
  });
  if (pv > 0) { g.globalAlpha = ease(pv); g.strokeStyle = C.view; g.lineWidth = 2.5; g.setLineDash([10, 7]); const [a, b] = P(VIEW[0] - 12, VIEW[1] - 10), [c, d] = P(VIEW[2] + 12, VIEW[3] + 10); g.strokeRect(a, b, c - a, d - b); g.setLineDash([]); }
  TAGS.forEach((tg, i) => {
    const q = ease(clamp(pt * 1.5 - (i / TAGS.length) * .5)); if (q <= 0) return;
    const [x, y] = P(...tg.c), r = Math.max(10, (tg.box[2] - tg.box[0]) * K * .75);
    g.globalAlpha = q; g.strokeStyle = C.tag; g.lineWidth = 2.2; g.beginPath(); g.arc(x, y, r * (1.6 - .6 * q), 0, Math.PI * 2); g.stroke();
  });
  g.globalAlpha = 1;
}

// ── camera ─────────────────────────────────────────────────────────────────
function camAt(t) {
  const top = [LX, 0, D0, LX, 0, 0, 30, 0];
  const K_ = [
    [0, [LX, -80, D0 * 1.12, LX, 0, 0, 30, .015]],
    [2.6, top],
    [EXPLODE[0], top],
    [15.2, [-940, -1180, 1560, 60, 40, 290, 30, .04]],
    [20.2, [1040, -1040, 1500, 40, 60, 290, 30, -.035]],
    [22.8, [560, -560, 1880, 180, 20, 120, 30, -.01]],
    [24.4, top],
    [28, [LX, 40, D0 * 1.06, LX, 30, 0, 30, 0]],
  ];
  const v = keys(t, K_, inOut);
  return { pos: v.slice(0, 3), look: v.slice(3, 6), fov: v[6], roll: v[7] };
}

// ── 2D overlays ────────────────────────────────────────────────────────────
function legend(ctx, t) {
  const g = pen(ctx);
  const inP = ease(prog(t, 1.0, 2.0)) * (1 - inOut(prog(t, 12.6, 13.6))) + ease(prog(t, 23.2, 24.2)) * (1 - easeIn(prog(t, 26.2, 27.2)));
  if (inP <= 0) return;
  const x = 1432 + (1 - inP) * 480, y = 128, w = 430;
  g.card(x, y, w, 700, 10);
  icon.layers(ctx, x + 34, y + 40, 20, C.ink);
  g.text('2D reconstruction', x + 56, y + 40, font(700, 19, 'display'), C.ink);
  // mode switch
  g.box(x + 26, y + 74, w - 52, 38, 8, C.paper2, C.line);
  g.box(x + 30, y + 78, (w - 60) / 2, 30, 6, C.card, C.line);
  g.text('Interpretation', x + 30 + (w - 60) / 4, y + 93, font(600, 13.5), C.ink, 'center');
  g.text('Vector reading', x + 30 + (w - 60) * .75, y + 93, font(500, 13.5), C.ink3, 'center');
  // fade the sheet
  const fade = prog(t, 1.9, 2.4);
  g.checkbox(x + 28, y + 132, 18, fade > 0 ? Math.min(1, fade * 2) : false);
  g.text('Fade the sheet', x + 56, y + 141.5, font(500, 14.5), C.ink);
  g.line(x + 24, y + 172, x + w - 24, y + 172, C.line);
  CLASSES.forEach((c, i) => {
    const ry = y + 206 + i * 52, on = prog(t, c.t, c.t + .25);
    const n = Math.round(c.n * clamp(prog(t, c.t, c.t + (c.id === 'walls' ? 2.4 : 1.4))));
    g.checkbox(x + 28, ry - 9, 18, on > 0 ? on : false, c.color);
    g.box(x + 58, ry - 6, 12, 12, 3, c.color);
    g.text(c.name, x + 80, ry + .5, font(500, 14.5), on > 0 ? C.ink : C.ink3);
    g.text(String(n), x + w - 28, ry + .5, font(600, 14, 'mono'), on > 0 ? C.ink : C.ink4, 'right');
  });
  g.line(x + 24, y + 584, x + w - 24, y + 584, C.line);
  g.label('Measured at sheet scale', x + 28, y + 614, C.ink3, 11);
  g.text('1/4" = 1\'-0"', x + w - 28, y + 614, font(600, 13, 'mono'), C.ink2, 'right');
  const tot = Math.round(ROOM_SF * clamp(prog(t, 7.6, 10.4)));
  g.text(`${tot.toLocaleString('en-US')}`, x + 28, y + 660, font(700, 30, 'display'), C.ink);
  g.text('SF across 16 rooms', x + 36 + g.width(`${tot.toLocaleString('en-US')}`, font(700, 30, 'display')), y + 664, font(500, 14), C.ink3);
}
function roomLabels(ctx, t, ez) {
  const g = pen(ctx), a0 = ease(prog(t, 8.4, 9.6));
  if (a0 <= 0) return;
  ROOMS.forEach((r, i) => {
    if (r.sf < 150) return;
    const a = a0 * ease(prog(t, 8.4 + i * .05, 9.2 + i * .05)) * (1 - ease(prog(t, 25.6, 26.6)));
    const [sx, sy] = S.project(toW(...r.c, ez));
    g.alpha(a, () => {
      const nm = r.name.replace('PRINCIPAL ', 'PRINC. '), f = font(700, 12, 'mono'), w1 = g.width(nm, f) + 18, w2 = g.width(`${r.sf} SF`, font(600, 12.5, 'mono')) + 16;
      g.box(sx - (w1 + w2) / 2, sy - 13, w1 + w2, 26, 13, 'rgba(255,255,255,.96)', C.room, 1.2);
      g.text(nm, sx - (w1 + w2) / 2 + 9, sy + .5, f, C.room, 'left', .6);
      g.box(sx - (w1 + w2) / 2 + w1, sy - 13, w2, 26, [0, 13, 13, 0], C.room);
      g.text(`${r.sf} SF`, sx - (w1 + w2) / 2 + w1 + 8, sy + .5, font(600, 12.5, 'mono'), '#fff');
    });
  });
}
function millLabels(ctx, t, ez) {
  const g = pen(ctx);
  MILLWORK.forEach((m, i) => {
    const a = ease(prog(t, 10.6 + i * .12, 11.2 + i * .12)) * (1 - ease(prog(t, 25.6, 26.6)));
    if (a <= 0) return;
    const c = [(m.pts[0][0] + m.pts[1][0]) / 2, (m.pts[0][1] + m.pts[1][1]) / 2];
    const [sx, sy] = S.project(toW(c[0], c[1], ez));
    g.alpha(a, () => g.pill(`${m.lf} LF`, sx, sy - 24, '#fff', C.mill, { mono: true, size: 12, align: 'center' }));
  });
}
function layerLabels(ctx, t) {
  const g = pen(ctx), e = explodeAt(t);
  const a = ease(prog(t, 14.2, 15.2)) * (1 - ease(prog(t, 20.2, 21.0)));
  if (a <= 0) return;
  const rows = [['sheet', 0, 'SHEET · ID-103', C.ink2], ['walls', LAYER_Z.walls, `WALLS · ${G.walls.length}`, C.wall], ['doors', LAYER_Z.doors, `DOORS · ${G.doors.length}`, C.door], ['rooms', LAYER_Z.rooms, `ROOMS · ${ROOM_SF.toLocaleString('en-US')} SF`, C.room], ['mill', LAYER_Z.mill, `MILLWORK · ${MILLWORK.reduce((s, m) => s + m.lf, 0)} LF  ·  TAGS · ${TAGS.length}`, C.mill]];
  rows.forEach(([id, z, label, col], i) => {
    const [sx, sy] = S.project(toW(255, 1515, z * e));
    g.alpha(a * ease(prog(t, 14.2 + i * .1, 15 + i * .1)), () => {
      // labels hang off the sheet corner, on whichever side has room
      const dir = sx < 420 ? 1 : -1;
      g.line(sx, sy, sx + dir * 70, sy, col, 1.5); g.dot(sx, sy, 4, col);
      g.box(dir > 0 ? sx + 74 : sx - 80 - g.width(label, font(700, 13, 'mono'), 1.4) - 8, sy - 13, g.width(label, font(700, 13, 'mono'), 1.4) + 12, 26, 4, 'rgba(243,241,236,.85)');
      g.text(label, sx + dir * 80, sy, font(700, 13, 'mono'), col, dir > 0 ? 'left' : 'right', 1.4);
    });
  });
}
function veil(ctx, a) {
  if (a <= 0) return;
  const g = ctx.createRadialGradient(360, 960, 30, 360, 960, 820);
  g.addColorStop(0, `rgba(243,241,236,${.94 * a})`); g.addColorStop(.55, `rgba(243,241,236,${.65 * a})`); g.addColorStop(1, 'rgba(243,241,236,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function line(ctx, s, a, b, t) {
  const p = showing(t, a, b); if (p <= 0 || p >= 2) return;
  veil(ctx, Math.min(1, p < 1 ? p * 1.5 : 2 - p));
  headline(ctx, s, 128, 975, p, { size: 60 });
}

// ── act ────────────────────────────────────────────────────────────────────
function draw(ctx, t) {
  S.begin('#f3f1ec');
  const e = explodeAt(t), inP = ease(prog(t, 0, 1.6)), out = easeIn(prog(t, 25.8, 27.6));
  const sheetA = inP * (1 - out), lift = (1 - inP) * -60 - out * 80;
  S.plane('r4-sheet', img(S103.hi) ?? img(S103.img), { pos: [0, lift, 0], size: [SWW, SWH], shadow: .9 * sheetA, opacity: sheetA });
  const fade = ease(prog(t, 1.9, 2.8));
  S.plane('r4-fade', null, { pos: [0, lift, .4], size: [SWW, SWH], color: '#fbfaf8', opacity: .62 * fade * sheetA, order: 1, blend: true });
  // layers
  const pw = prog(t, 3.0, 5.4), pd = prog(t, 5.6, 7.4), pr = prog(t, 7.6, 9.6), pm = prog(t, 10.2, 11.2), pwin = prog(t, 10.8, 11.6), pv = prog(t, 11.3, 11.8), ptg = prog(t, 11.6, 12.6);
  const q = n => Math.round(n * 40);    // redraw a layer only while it animates
  const layer = (id, draw, key, z, order) => {
    const c = S.surface('r4-' + id, TEX, Math.round(TEX * S103.pt[1] / S103.pt[0]), draw, key);
    S.plane('r4-' + id, c, { pos: [0, lift, z + .8 + order * .2], size: [SWW, SWH], opacity: sheetA, order: 2 + order, blend: true, shadow: e > .05 ? .35 * e * sheetA : 0 });
  };
  if (pw > 0) layer('walls', g => drawWalls(g, pw), q(pw), LAYER_Z.walls * e, 1);
  if (pd > 0) layer('doors', g => drawDoors(g, pd), q(pd), LAYER_Z.doors * e, 2);
  if (pr > 0) layer('rooms', g => drawRooms(g, pr), q(pr), LAYER_Z.rooms * e, 3);
  if (pm > 0) layer('misc', g => drawMisc(g, pm, pwin, pv, 0), q(pm) * 1000 + q(pwin) * 10 + q(pv), LAYER_Z.mill * e, 4);
  if (ptg > 0) layer('tags', g => drawMisc(g, 0, 0, 0, ptg), q(ptg), LAYER_Z.tags * e, 5);
  const cam = camAt(t);
  const d = Math.hypot(cam.pos[0] - cam.look[0], cam.pos[1] - cam.look[1], cam.pos[2] - cam.look[2]);
  ctx.drawImage(S.render({ ...cam, focus: d, aperture: .35 * e, maxblur: .006 }), 0, 0);

  roomLabels(ctx, t, LAYER_Z.rooms * e);
  millLabels(ctx, t, LAYER_Z.mill * e);
  legend(ctx, t);
  line(ctx, 'Every wall, door and room — in 2D.', 3.4, 8.2, t);
  line(ctx, "Areas measured from the sheet's own scale.", 8.6, 12.4, t);
  line(ctx, 'Every layer, pulled apart.', 15.4, 20.2, t);
  layerLabels(ctx, t);  // above the headline veil
  ctx.textAlign = 'left';  // chapter() does not set its own alignment
  chapter(ctx, 3, '2D reconstruction', showing(t, .3, DUR - .4, .8, .6));
}

export default { name: 'recon', dur: DUR, draw, mb: t => (t > 12.6 && t < 15.4) || (t > 20.2 && t < 24.6) ? 3 : 1 };
