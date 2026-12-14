// SCENE 3 — GEOMETRY, vertical 9:16 (24.8 → 33.8, 9.0 s). Same beats, clock and real ID-103 data as
// scenes/e3-geometry.js, re-composed for a tall frame: the plan is turned a quarter (sheet right → screen top) so
// its long side runs down the phone, the readout is a row of four stat tiles above it, and the 3D orbit starts
// from that tall view and keeps the model framed tall.
// 0.00  hard cut: the plan's vectors race in as hairlines over the sheet (camera already gliding)
// 0.70  walls: each pair of parallel lines flashes and fills orange (219 walls, a wave from the core out)
// 1.80  doors: leaf + swing arc in blue (16)
// 2.60  rooms: a fill floods out from each printed room label (green), its area in SF from the sheet's scale
// 3.70  scale: the printed note 1/4" = 1'-0" and a printed dimension (28'-6" = 513 pt → 18 pt/ft) agree
// 4.80  the layer becomes a model: the camera tilts and orbits, walls rise, doors stand and swing, rooms float
// 9.00  hard cut, close on the model, still orbiting
import { C, font } from '../../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, soft, keys, bezier, drift } from '../../lib/core.js';
import { W, H } from '../../lib/flat.js';
import { pen, icon } from '../../lib/ui.js';
import { img } from '../../lib/real.js';
import * as S from '../../lib/stage.js';
import { S103, SCALE, PT_FT, W3, WALLS, DOORS, ROOMS, ROOM_SF, SCALE_NOTE, DIM } from '../../lib/geometry-plan.js';
import { WALL_H, T_WALL, T_DOOR, T_ROOM, T_SCALE, T_TILT, T_RISE, T_FLOAT, roomT, REG, TW, TH, drawInk, RK, drawRoom, wallMeshes, doorMeshes } from '../../lib/v-geometry-kit.js';

const DUR = 9.0, FOV = 30, TANH = Math.tan(FOV / 2 * Math.PI / 180), D2R = Math.PI / 180;

// ── camera: subject, log distance, elevation, azimuth, screen y of the subject, extra roll ──
// azimuth −90° with the camera straight above puts the sheet's right edge at the top of the phone
const CAMK = [
  [0, [0, -14, 0, Math.log(4650), 90, -90, 950, -2.5]],
  [1.4, [0, -14, 0, Math.log(5300), 90, -90, 950, 0], ease],
  [4.75, [0, -14, 0, Math.log(5220), 90, -90, 950, 0], soft],
  [7.0, [30, 10, 40, Math.log(4900), 50, -77, 860, 0], bezier(.45, 0, .25, 1)],
  [10.4, [90, 40, 60, Math.log(2650), 36, -52, 820, 0], bezier(.4, 0, .6, 1)],
];
function camAt(t) {
  const [sx, sy, sz, ld, el, az, py, rl] = keys(t, CAMK, inOut);
  const d = Math.exp(ld), e = el * D2R, a = (az + drift(t, .2, 1.2, 3)) * D2R;
  const off = (H / 2 - py) * 2 * d * TANH / H / Math.max(.4, Math.sin(e));
  const look = [sx + Math.sin(a) * off, sy - Math.cos(a) * off, sz];
  const pos = [look[0] + d * Math.cos(e) * Math.sin(a), look[1] - d * Math.cos(e) * Math.cos(a), look[2] + d * Math.sin(e)];
  return { pos, look, fov: FOV, roll: -a + rl * D2R, d };
}

// ── 2D overlays ───────────────────────────────────────────────────────────
const P = S.project;
const SHORT = { 'PRINCIPAL OFFICE': 'PRINC. OFFICE', 'CONFERENCE ROOM': 'CONF. ROOM' };
function roomChips(ctx, t, fl) {
  const g = pen(ctx), out = 1 - ease(prog(t, 6.9, 7.6));
  ROOMS.forEach((r, i) => {
    const a = ease(prog(t, roomT(r, i) + .45, roomT(r, i) + .8)) * out;
    if (a <= 0) return;
    const big = r.sf >= 100, at = big ? r.seed : r.c;
    const [sx, sy] = P(W3(at[0], at[1], 6 + fl));
    const sf = `${r.sf} SF`;
    g.at(sx, sy, () => {
      if (big) {
        const nm = SHORT[r.name] ?? r.name, f1 = font(700, 18, 'mono'), f2 = font(700, 22, 'mono');
        const w = Math.max(g.width(nm, f1, .4), g.width(sf, f2)) + 26, h1 = 30, h2 = 32;
        ctx.save(); ctx.shadowColor = 'rgba(20,22,26,.18)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 4;
        g.box(-w / 2, -(h1 + h2) / 2, w, h1 + h2, 10, '#fff'); ctx.restore();
        g.box(-w / 2, -(h1 + h2) / 2 + h1, w, h2, [0, 0, 10, 10], C.room);
        g.box(-w / 2, -(h1 + h2) / 2, w, h1 + h2, 10, null, C.room, 1.6);
        g.text(nm, 0, -(h1 + h2) / 2 + h1 / 2 + 1, f1, C.room, 'center', .4);
        g.text(sf, 0, -(h1 + h2) / 2 + h1 + h2 / 2 + 1, f2, '#fff', 'center');
      } else {
        const f = font(700, 19, 'mono'), w = g.width(sf, f) + 22;
        ctx.save(); ctx.shadowColor = 'rgba(20,22,26,.18)'; ctx.shadowBlur = 12; ctx.shadowOffsetY = 3;
        g.box(-w / 2, -16, w, 32, 16, C.room); ctx.restore();
        g.box(-w / 2, -16, w, 32, 16, null, '#fff', 1.6);
        g.text(sf, 0, 1, f, '#fff', 'center');
      }
    }, { a, s: .8 + .2 * a });
  });
}
// a printed dimension: line, 45° ticks and perpendicular extension marks at both ends (any screen direction)
function dimLine(ctx, p0, p1, q) {
  const ex = lerp(p0[0], p1[0], q), ey = lerp(p0[1], p1[1], q), L = Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) || 1;
  const ux = (p1[0] - p0[0]) / L, uy = (p1[1] - p0[1]) / L, nx = -uy, ny = ux;
  ctx.strokeStyle = C.ink; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(ex, ey); ctx.stroke();
  [p0, [ex, ey]].forEach(([x, y]) => {
    ctx.beginPath();
    ctx.moveTo(x - (ux + nx) * 8, y - (uy + ny) * 8); ctx.lineTo(x + (ux + nx) * 8, y + (uy + ny) * 8);
    ctx.moveTo(x - nx * 18, y - ny * 18); ctx.lineTo(x + nx * 18, y + ny * 18);
    ctx.stroke();
  });
}
function scaleProof(ctx, t, part) {
  const a = ease(prog(t, T_SCALE[0], T_SCALE[0] + .3)) * (1 - ease(prog(t, 4.9, 5.4)));
  if (a <= 0) return;
  const g = pen(ctx);
  // the printed scale note, boxed, with its reading
  const q = [[SCALE_NOTE[0] - 6, SCALE_NOTE[1] - 6], [SCALE_NOTE[2] + 6, SCALE_NOTE[1] - 6], [SCALE_NOTE[2] + 6, SCALE_NOTE[3] + 6], [SCALE_NOTE[0] - 6, SCALE_NOTE[3] + 6]].map(([x, y]) => P(W3(x, y)));
  const nx0 = Math.min(...q.map(p => p[0])), ny0 = Math.min(...q.map(p => p[1])), ny1 = Math.max(...q.map(p => p[1]));
  if (part === 'card') g.alpha(a, () => {
    ctx.beginPath(); q.forEach((p, i) => ctx[i ? 'lineTo' : 'moveTo'](p[0], p[1])); ctx.closePath();
    ctx.fillStyle = 'rgba(118,118,118,.12)'; ctx.fill(); ctx.strokeStyle = C.ink2; ctx.lineWidth = 2.4; ctx.stroke();
    g.pill(`1/4" = 1'-0"  ·  ${PT_FT} pt / ft`, nx0 - 14, (ny0 + ny1) / 2, '#fff', C.ink2, { mono: true, size: 19, h: 38, align: 'right' });
  });
  // the printed dimension (ID-101, same base and scale) drawn on, then its arithmetic
  const dq = ease(prog(t, T_SCALE[0] + .25, T_SCALE[0] + .8));
  const [a0, a1] = DIM.line, p0 = P(W3(...a0)), p1 = P(W3(...a1));
  g.alpha(a, () => {
    if (part === 'line') return dimLine(ctx, p0, p1, dq);
    const la = ease(prog(t, T_SCALE[0] + .6, T_SCALE[0] + .9));
    g.alpha(la, () => {
      const mx = (p0[0] + p1[0]) / 2, my = Math.min(p0[1], p1[1]) + 20, cx = mx + 44 + (1 - la) * 16, cw = 500, ch = 140;
      g.card(cx, my - ch / 2, cw, ch, 14);
      g.text(DIM.text, cx + 26, my - 30, font(700, 40, 'mono'), C.ink);
      g.text('printed · ID-101', cx + cw - 26, my - 30, font(500, 19, 'mono'), C.ink3, 'right');
      g.text(`${DIM.pt.toFixed(1)} pt ÷ ${DIM.ft} ft = ${DIM.ptPerFt.toFixed(1)} pt/ft`, cx + 26, my + 30, font(600, 22, 'mono'), C.ink2);
      g.dot(cx + cw - 40, my + 30, 15, C.okT); g.check(cx + cw - 40, my + 30, 16, C.ok, ease(prog(t, T_SCALE[0] + .8, T_SCALE[0] + 1.0)));
      // leader from the card to the line
      g.line(mx + 10, my, cx, my, C.ink3, 1.5);
    });
  });
}
// readout: four stat tiles over the plan + the area total
function hud(ctx, t) {
  const g = pen(ctx), inP = ease(prog(t, .15, .7)), out = easeIn(prog(t, 4.75, 5.35));
  if (inP <= 0 || out >= 1) return;
  const x = 60, w = 960, h = 290, y = 110 - (1 - inP) * 70 - out * 420;
  g.alpha(inP * (1 - out), () => {
    g.card(x, y, w, h, 16);
    icon.layers(ctx, x + 40, y + 44, 26, C.ink);
    g.text('Plan geometry', x + 68, y + 44, font(700, 32, 'display'), C.ink);
    g.text('ID-103 · vector reading', x + w - 30, y + 46, font(500, 20, 'mono'), C.vec, 'right');
    g.line(x + 24, y + 84, x + w - 24, y + 84, C.line);
    const tiles = [
      [C.wall, 'Walls', 'paired parallel lines', WALLS.length, T_WALL],
      [C.door, 'Doors', 'leaf + swing arc', DOORS.length, T_DOOR],
      [C.room, 'Rooms', 'flood fill per label', ROOMS.length, T_ROOM],
      [C.view, 'Scale', 'note + dimension', null, T_SCALE],
    ];
    const tw = (w - 48) / 4;
    tiles.forEach(([col, name, how, n, [a, b]], i) => {
      const tx = x + 24 + i * tw + (i ? 18 : 6), ty = y + 84, on = ease(prog(t, a - .1, a + .2));
      if (i) g.line(x + 24 + i * tw, ty + 18, x + 24 + i * tw, ty + 120, C.line);
      g.alpha(.35 + .65 * on, () => {
        g.box(tx, ty + 22, 18, 18, 4, col);
        g.text(name, tx + 28, ty + 32, font(600, 22), C.ink);
        if (n !== null) g.text(String(Math.round(n * clamp(prog(t, a, b)))), tx, ty + 74, font(700, 52, 'display'), on > 0 ? C.ink : C.ink4);
        else {
          g.text(String(PT_FT), tx, ty + 74, font(700, 52, 'display'), on > 0 ? C.ink : C.ink4);
          g.text('pt/ft', tx + g.width(String(PT_FT), font(700, 52, 'display')) + 8, ty + 82, font(600, 20, 'mono'), C.ink3);
        }
        g.text(how, tx, ty + 111, font(500, 18), C.ink3);
      });
    });
    // area formula and total
    const fy = y + 240, k = ease(prog(t, T_ROOM[0] + .3, T_ROOM[1]));
    g.line(x + 24, y + 216, x + w - 24, y + 216, C.line);
    g.label('Area', x + 30, fy, C.ink3, 19);
    g.text(`pt² × (${SCALE}/72)² ÷ 144`, x + 30, fy + 27, font(500, 20, 'mono'), C.ink2);
    const tot = Math.round(ROOM_SF * k).toLocaleString('en-US'), ft = font(700, 52, 'display');
    g.text('SF of rooms', x + w - 30, fy + 20, font(500, 22), C.ink3, 'right');
    g.text(tot, x + w - 44 - g.width('SF of rooms', font(500, 22)), fy + 14, ft, C.ink, 'right');
  });
}

// ── the act ───────────────────────────────────────────────────────────────
function draw(ctx, t) {
  S.begin('#f3f1ec');
  const sheetPos = W3(S103.pt[0] / 2, S103.pt[1] / 2, 0);
  S.plane('vg3-sheet', img(S103.hi) ?? img(S103.img), { pos: sheetPos, size: [S103.pt[0], S103.pt[1]], order: 0 });
  const veil = lerp(.5, .86, ease(prog(t, T_TILT[0], T_TILT[0] + 1.2)));
  S.plane('vg3-veil', null, { pos: [sheetPos[0], sheetPos[1], .3], size: [S103.pt[0] + 4, S103.pt[1] + 4], color: '#f7f6f3', opacity: veil, order: 1, blend: true });
  const live = t < 3.5;
  const key = live ? Math.round(t * 120) : 'still';
  const ink = S.surface('vg3-ink', TW, TH, g => drawInk(g, live ? t : 3.5, { lw: 1.15 }), key);
  S.plane('vg3-ink', ink, { pos: W3((REG[0] + REG[2]) / 2, (REG[1] + REG[3]) / 2, .6), size: [REG[2] - REG[0], REG[3] - REG[1]], order: 2, blend: true });
  const fl = 34 * ease(prog(t, ...T_FLOAT));
  ROOMS.forEach((r, i) => {
    const q = prog(t, roomT(r, i), roomT(r, i) + .7);
    if (q <= 0) return;
    const w = Math.ceil((r.bbox[2] - r.bbox[0]) * RK) + 8, h = Math.ceil((r.bbox[3] - r.bbox[1]) * RK) + 8;
    const tex = S.surface('vg3-r' + i, w, h, (g, ww, hh) => drawRoom(g, r, q, ww, hh), q >= 1 ? 'done' : Math.round(q * 60));
    const rise = fl * (.7 + .3 * Math.sin(i * 1.7));
    S.plane('vg3-r' + i, tex, { pos: W3((r.bbox[0] + r.bbox[2]) / 2, (r.bbox[1] + r.bbox[3]) / 2, .9 + rise), size: [w / RK, h / RK], order: 2.5, blend: true });
  });
  wallMeshes(t);
  doorMeshes(t);
  const cam = camAt(t);
  ctx.drawImage(S.render({ ...cam, focus: cam.d, aperture: .25 * ease(prog(t, 6.2, 8)), maxblur: .006 }), 0, 0);

  scaleProof(ctx, t, 'line');
  roomChips(ctx, t, fl);
  scaleProof(ctx, t, 'card');
  hud(ctx, t);
}

export default {
  draw,
  // no sub-frames within 20 ms of either cut: they would sample the neighbouring scene
  mb: t => (t > .02 && t < .5) || (t > 4.9 && t < DUR - .02) ? 3 : 1,
};
