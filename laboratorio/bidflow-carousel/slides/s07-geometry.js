// 07 — 2D reconstruction: the real ID-103 geometry pass (walls, doors, rooms with areas), lifted into an
// axonometric view over the sheet it was read from.
import { C, font } from '../lib/brand.js';
import { pen } from '../lib/ui.js';
import { drawReal } from '../lib/real.js';
import { S103, WALLS, DOORS, ROOMS, ROOM_SF, CX, CY } from '../lib/geometry-plan.js';
import { M, CW, paper, header, headline, footer, tag } from '../lib/kit.js';

const K = .4, CA = Math.cos(Math.PI / 6), SA = Math.sin(Math.PI / 6);
const O = [545, 1010], ZH = 24;                                     // screen origin of the plan centre, wall height (px)
const pr = (x, y, z = 0) => { const a = x - CX, b = y - CY; return [O[0] + (a - b) * CA * K, O[1] + (a + b) * SA * K - z]; };
const depth = (x, y) => (x - CX) + (y - CY);
const rgba = (hex, a) => { const v = parseInt(hex.slice(1), 16); return `rgba(${v >> 16},${(v >> 8) & 255},${v & 255},${a})`; };

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n);
    headline(ctx, { eyebrow: '06 · 2D reconstruction', title: 'Walls, doors, rooms.\nRebuilt from\nthe lines.', accent: 'Rebuilt', y: 200, size: 84 });

    // the sheet itself, lying flat and lowered: the source
    ctx.save();
    const LOW = 120;
    ctx.translate(0, LOW);
    ctx.transform(CA * K, SA * K, -CA * K, SA * K, O[0] - (CX * CA * K - CY * CA * K), O[1] - (CX * SA * K + CY * SA * K));
    ctx.shadowColor = 'rgba(20,22,26,.18)'; ctx.shadowBlur = 30; ctx.fillStyle = '#fff';
    ctx.fillRect(330, 200, 1690, 1330); ctx.shadowColor = 'transparent';
    ctx.globalAlpha = .55; ctx.beginPath(); ctx.rect(330, 200, 1690, 1330); ctx.clip();
    drawReal(ctx, S103, 0, 0, S103.pt[0]);
    ctx.restore();
    // drop lines from the model to its sheet (corners)
    ctx.save(); ctx.strokeStyle = 'rgba(27,77,143,.35)'; ctx.setLineDash([4, 6]); ctx.lineWidth = 1.2;
    for (const [x, y] of [[360, 230], [1990, 230], [360, 1500], [1990, 1500]]) { const [a, b] = pr(x, y); ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(a, b + LOW); ctx.stroke(); }
    ctx.restore();

    // floor slab
    ctx.fillStyle = 'rgba(255,255,255,.92)'; ctx.beginPath();
    [[355, 225], [1995, 225], [1995, 1505], [355, 1505]].forEach(([x, y], i) => { const [a, b] = pr(x, y); i ? ctx.lineTo(a, b) : ctx.moveTo(a, b); });
    ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(20,22,26,.25)'; ctx.lineWidth = 1; ctx.stroke();
    // rooms
    for (const r of ROOMS) {
      ctx.beginPath(); r.pts.forEach(([x, y], i) => { const [a, b] = pr(x, y); i ? ctx.lineTo(a, b) : ctx.moveTo(a, b); }); ctx.closePath();
      ctx.fillStyle = rgba(C.room, .2); ctx.fill(); ctx.strokeStyle = rgba(C.room, .7); ctx.lineWidth = 1.2; ctx.stroke();
    }
    // doors: swing arcs on the floor
    for (const d of DOORS) {
      const r = d.r, a0 = Math.atan2(d.closed[1] - d.hinge[1], d.closed[0] - d.hinge[0]), a1 = Math.atan2(d.open[1] - d.hinge[1], d.open[0] - d.hinge[0]);
      let da = a1 - a0; while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
      ctx.beginPath(); ctx.moveTo(...pr(d.hinge[0], d.hinge[1]));
      for (let i = 0; i <= 16; i++) { const a = a0 + da * i / 16; ctx.lineTo(...pr(d.hinge[0] + Math.cos(a) * r, d.hinge[1] + Math.sin(a) * r)); }
      ctx.closePath(); ctx.fillStyle = rgba(C.door, .18); ctx.fill(); ctx.strokeStyle = C.door; ctx.lineWidth = 1.6; ctx.stroke();
    }
    // walls, extruded, back to front
    const walls = WALLS.map(w => ({ q: w.q, d: depth(w.c[0], w.c[1]) })).sort((a, b) => a.d - b.d);
    for (const { q } of walls) {
      const base = q.map(([x, y]) => pr(x, y)), top = q.map(([x, y]) => pr(x, y, ZH));
      for (let i = 0; i < 4; i++) {
        const j = (i + 1) % 4, [ax, ay] = base[i], [bx, by] = base[j];
        // faces whose outward normal points toward the viewer (down the screen)
        const cxq = base.reduce((s, p) => s + p[0], 0) / 4, cyq = base.reduce((s, p) => s + p[1], 0) / 4;
        const nx = -(by - ay), ny = bx - ax, mx = (ax + bx) / 2 - cxq, my = (ay + by) / 2 - cyq, sgn = nx * mx + ny * my > 0 ? 1 : -1;
        if (ny * sgn <= 0) continue;
        ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.lineTo(...top[j]); ctx.lineTo(...top[i]); ctx.closePath();
        ctx.fillStyle = nx * sgn > 0 ? '#b65314' : '#e07a35'; ctx.fill();
      }
      ctx.beginPath(); top.forEach(([a, b], i) => i ? ctx.lineTo(a, b) : ctx.moveTo(a, b)); ctx.closePath();
      ctx.fillStyle = C.wall; ctx.fill();
    }
    // room labels with real areas
    const named = new Set();
    for (const r of ROOMS) {
      if (r.name === 'STAIRS' || named.has(r.name + r.sf) || r.sf < 140) continue; named.add(r.name + r.sf);
      const [a, b] = pr(r.seed[0], r.seed[1], 4);
      const label = `${r.sf} SF`;
      const w = g.width(label, font(700, 14, 'mono')) + 16;
      g.box(a - w / 2, b - 13, w, 26, 6, 'rgba(255,255,255,.95)', rgba(C.room, .6));
      g.text(label, a, b + .5, font(700, 14, 'mono'), C.room, 'center');
    }

    // legend
    const y = 1590, cw = CW / 4;
    [[C.wall, String(WALLS.length), 'Walls'], [C.door, String(DOORS.length), 'Doors'], [C.room, String(ROOMS.filter(r => r.name !== 'STAIRS').length), 'Rooms'], [C.ink, ROOM_SF.toLocaleString('en-US'), 'Sq ft']].forEach(([col, v, l], i) => {
      const x = M + i * cw;
      g.box(x, y - 24, 14, 14, 3, col);
      g.text(l.toUpperCase(), x + 24, y - 17, font(600, 13, 'mono'), C.ink3, 'left', 1.4);
      g.text(v, x, y + 30, font(700, 44, 'display'), C.ink, 'left', -1);
    });
    tag(ctx, 'SCALE 1/4" = 1\'-0" · CHECKED AGAINST A PRINTED DIMENSION', M, 1700, { bg: C.ink, size: 13.5, h: 36 });
    footer(ctx, n, { left: 'ID-103 · furniture plan · real geometry', next: 'The proof' });
  },
};
