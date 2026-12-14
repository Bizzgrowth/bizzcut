// Data for scene 3 (geometry): the real ID-103 plan-geometry pass (assets/real/data.js → hero ID-103 .geom).
// Walls are quads made of paired parallel lines, doors are hinge + leaf + swing arc, rooms come from the flood fill
// (geom.rooms, stored y-up → flipped here) completed with the rooms traced on the sheet (lib/data.js ROOMS) where the
// fill found none. Areas: area_pt² × (scale/72)² / 144 with scale 48 (1/4" = 1'-0").
import { sheet, words } from './real.js';
import { ROOMS as TRACED } from './data.js';

export const S103 = sheet('ID-103');
const G = S103.geom;
export const SCALE = G.scale;                                   // 48 → 1/4" = 1'-0"
export const PT_FT = 72 / SCALE * 12;                           // 18 pt per foot
const sfOf = a2 => Math.round(a2 * (SCALE / 72) ** 2 / 144);
export const CX = 1160, CY = 865;                               // plan centre (pt) → world origin
export const W3 = (x, y, z = 0) => [x - CX, CY - y, z];           // sheet pt → world (z up)

// walls: centre, long direction, length, thickness, the four edges
export const WALLS = G.walls.map(q => {
  const c = q.reduce((a, p) => [a[0] + p[0] / 4, a[1] + p[1] / 4], [0, 0]);
  const e = [0, 1, 2, 3].map(i => [q[i], q[(i + 1) % 4]]);
  const len = ([a, b]) => Math.hypot(b[0] - a[0], b[1] - a[1]);
  const lng = len(e[0]) >= len(e[1]) ? [e[0], e[2]] : [e[1], e[3]];
  const [a, b] = lng[0];
  return {
    q, c, edges: e, long: lng,
    L: (len(lng[0]) + len(lng[1])) / 2, T: len(lng[0]) >= len(e[1]) ? (len(e[1]) + len(e[3])) / 2 : (len(e[0]) + len(e[2])) / 2,
    ang: Math.atan2(-(b[1] - a[1]), b[0] - a[0]),
    d: Math.hypot(c[0] - CX, c[1] - CY),
  };
});
export const WMAX = Math.max(...WALLS.map(w => w.d));

export const DOORS = G.doors.map(d => {
  const a0 = Math.atan2(-(d.closed[1] - d.hinge[1]), d.closed[0] - d.hinge[0]);   // world angles (y up)
  const a1 = Math.atan2(-(d.open[1] - d.hinge[1]), d.open[0] - d.hinge[0]);
  let da = a0 - a1; while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
  return { ...d, a0, a1, da, d: Math.hypot(d.hinge[0] - CX, d.hinge[1] - CY) };
});

// rooms: flood fill (flipped) + traced rooms the fill did not reach
const NAMES = { 'CH-1OFFICEC5H-1': 'OFFICE 5', 'COH-F1 FICE 6': 'OFFICE 6', OFFICE2: 'OFFICE 2', 'OFFICE1 ACCOUNTINGAREA': 'OFFICE 1', OFFICE3: 'OFFICE 3', OFFICE4: 'OFFICE 4', 'S TAIRS': 'STAIRS' };
const H = S103.pt[1];
const filled = G.rooms.map(r => ({ name: NAMES[r.name] ?? r.name, pts: r.outline.map(([x, y]) => [x, H - y]), cg: [r.centroid[0], H - r.centroid[1]], sf: sfOf(r.area_pt2), src: 'fill' }));
const inside = (pts, [x, y]) => { let o = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, yi] = pts[i], [xj, yj] = pts[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) o = !o; } return o; };
const cen = pts => pts.reduce((a, p) => [a[0] + p[0] / pts.length, a[1] + p[1] / pts.length], [0, 0]);
const traced = TRACED.filter(r => !filled.some(f => inside(r.pts, f.cg))).map(r => ({ name: r.name, pts: r.pts, sf: r.sf, src: 'traced' }));
// seed = the printed room label (the flood fill starts there)
const LABELS = words(S103, /^(CONFERENCE|KITCHEN|PRINCIPAL|OFFICE|SERVER|OPEN|WC|STAIRS)$/);
export const ROOMS = [...filled, ...traced].map(r => {
  const xs = r.pts.map(p => p[0]), ys = r.pts.map(p => p[1]);
  const bbox = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
  const lab = LABELS.find(l => inside(r.pts, l.c));
  const seed = lab ? lab.c : cen(r.pts);
  return { ...r, bbox, seed, c: cen(r.pts), d: Math.hypot(seed[0] - CX, seed[1] - CY) };
}).sort((a, b) => a.d - b.d);
export const ROOM_SF = ROOMS.filter(r => r.name !== 'STAIRS').reduce((a, r) => a + r.sf, 0);

// scale: the printed note on ID-103, and a printed dimension on the same floor plan (ID-101, same base, same scale)
const ws = S103.words.filter(w => w[2] > 1580 && w[1] < 420 && w[1] > 300);
export const SCALE_NOTE = [Math.min(...ws.map(w => w[1])), Math.min(...ws.map(w => w[2])), Math.max(...ws.map(w => w[3])), Math.max(...ws.map(w => w[4]))];
export const DIM = (() => {
  const d = sheet('ID-101').geom.dims.find(d => d.text.replace(/\s/g, '') === `28'-6"`);
  const L = Math.hypot(d.line[1][0] - d.line[0][0], d.line[1][1] - d.line[0][1]);
  return { text: `28'-6"`, line: d.line, bbox: d.bbox, pt: L, ft: 28.5, ptPerFt: L / 28.5 };
})();
