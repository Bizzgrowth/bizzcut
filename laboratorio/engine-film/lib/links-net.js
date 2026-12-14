// Data + 3D layout for scene 2 (links). Everything here is derived from the real hero sheets:
// title-block cells, the drawing index printed on ID-100, every material code with its box (inverted index),
// the "SEE ID-113" note and the elevation callout on ID-105.
import { HERO, words, occurrences } from './real.js';
import { hash } from './core.js';
import { THREE } from './stage.js';

export const U = .5, SW = 1296, SH = 864;                  // world units per pt, sheet plane size
export const TB = [2316, 1637, 2562, 1695];                // neutral title block: the sheet-number cell (pt)
export const CLS = { PLAN: '#1b4d8f', ELEV: '#3d8f73', SCHED: '#6a5a8c' };

// ── the drawing index as printed on ID-100 (number + title words on the same row) ──
const S100 = HERO.find(s => s.no === 'ID-100');
export const INDEX = HERO.filter(s => words(S100, s.no).some(w => w.box[0] < 200)).map(s => ({ no: s.no, title: s.title, cls: s.cls }));

// ── board layout: PLAN column · ELEV 3×3 · SCHED ──
const CW = 1446, RH = 994, G = 280;
const colX = [0, CW + G, 2 * CW + G, 3 * CW + G, 4 * CW + 2 * G], MID = colX[4] / 2;
const byCls = c => HERO.filter(s => s.cls === c);
export const SLOT = {};
byCls('PLAN').forEach((s, i) => { SLOT[s.no] = [colX[0] - MID, (1.5 - i) * RH, 0]; });
byCls('ELEV').forEach((s, i) => { SLOT[s.no] = [colX[1 + (i % 3)] - MID, (1 - Math.floor(i / 3)) * RH, 0]; });
byCls('SCHED').forEach(s => { SLOT[s.no] = [colX[4] - MID, 0, 0]; });
export const GROUPS = [
  { cls: 'PLAN', n: byCls('PLAN').length, at: [colX[0] - MID, 1.5 * RH + SH / 2 + 300, 0] },
  { cls: 'ELEV', n: byCls('ELEV').length, at: [colX[2] - MID, RH + SH / 2 + 300, 0] },
  { cls: 'SCHED', n: byCls('SCHED').length, at: [colX[4] - MID, SH / 2 + 300, 0] },
];
export const BOARD = { w: colX[4] + SW, h: 4 * RH };

// ── the unsorted set at the cut: a loose cloud; matching order (ID-105 first) ──
export const CLOUD = {};
HERO.forEach((s, i) => {
  CLOUD[s.no] = s.no === 'ID-105' ? { pos: [-500, 260, 260], rot: [0, 0, 0] } : {
    pos: [(hash(i * 3.17 + 1) - .5) * 6400, (hash(i * 7.31 + 2) - .5) * 3600, -1100 + hash(i * 1.73 + 3) * 1200],
    rot: [(hash(i * 2.9) - .5) * .5, (hash(i * 4.1) - .5) * .5, (hash(i * 5.7) - .5) * .32],
  };
});
export const ORDER = ['ID-105', ...HERO.map(s => s.no).filter(n => n !== 'ID-105').map((n, i) => [n, hash(i * 9.7 + 5)]).sort((a, b) => a[1] - b[1]).map(a => a[0])];

// ── inverted index: material codes → every (sheet, box) ──
const CODE = /^[A-Z]{1,3}-\d{1,2}$/;
export const TOKENS = (() => {
  const m = new Map();
  HERO.forEach(s => s.words.forEach(([t, x0, y0, x1, y1]) => {
    if (!CODE.test(t)) return;
    if (!m.has(t)) m.set(t, []);
    m.get(t).push({ no: s.no, box: [x0, y0, x1, y1], c: [(x0 + x1) / 2, (y0 + y1) / 2] });
  }));
  return m;
})();
export const TOTAL_BOXES = [...TOKENS.values()].reduce((a, v) => a + v.length, 0);
export const W2 = occurrences('W-2').map(o => ({ ...o, boxes: words(HERO.find(s => s.no === o.no), 'W-2') }));
export const W2_TOTAL = W2.reduce((a, o) => a + o.n, 0);
// per token, per sheet centroid → a chain of cross-sheet links (sheets in set order)
export const TOKEN_LINKS = (() => {
  const out = [];
  for (const [t, occ] of TOKENS) {
    const per = new Map();
    occ.forEach(o => { const a = per.get(o.no) ?? [0, 0, 0]; a[0] += o.c[0]; a[1] += o.c[1]; a[2]++; per.set(o.no, a); });
    const nodes = [...per].map(([no, a]) => ({ no, c: [a[0] / a[2], a[1] / a[2]] })).sort((a, b) => a.no.localeCompare(b.no));
    for (let i = 1; i < nodes.length; i++) out.push({ t, a: nodes[i - 1], b: nodes[i] });
  }
  return out;
})();

// ── references on ID-105 ──
const S105 = HERO.find(s => s.no === 'ID-105');
const span = ws => [Math.min(...ws.map(w => w.box[0])), Math.min(...ws.map(w => w.box[1])), Math.max(...ws.map(w => w.box[2])), Math.max(...ws.map(w => w.box[3]))];
const near = (ws, x, y, r) => ws.filter(w => Math.abs(w.c[0] - x) < r && Math.abs(w.c[1] - y) < r);
export const SEE = (() => {   // "MILLWORK / SEE ID-113" printed on elevation 2
  const id = words(S105, 'ID-113')[0], see = near(words(S105, 'SEE'), id.c[0] - 25, id.c[1], 30), mw = near(words(S105, 'MILLWORK'), id.c[0] - 10, id.c[1] - 15, 30);
  return { box: span([id, ...see, ...mw]), target: 'ID-113' };
})();
export const CALLOUT = (() => { // key-plan elevation marker (ID-105 with views 1-4 around it) → view 2's title
  const tag = near(words(S105, 'ID-105'), 352, 192, 20)[0], two = near(words(S105, '2'), 350, 178, 12)[0];
  const r = 26;
  const title = near(words(S105, '2'), 548, 442, 20)[0], el = near(S105.words.filter(w => /^(OFFICE|ELEVATION|SCALE|1'-0"=3\/8")$/.test(w[0])).map(([t, a, b, c, d]) => ({ text: t, box: [a, b, c, d], c: [(a + c) / 2, (b + d) / 2] })), 610, 442, 70);
  return { c: tag.c, r, num: two.box, title: span([title, ...el]) };
})();

// sheet point → world (sheet placed at pos with Euler rot); lift = height above the sheet plane
const _e = new THREE.Euler(), _v = new THREE.Vector3();
export function onSheet(p, px, py, lift = 0) {
  _e.set(p.rot[0], p.rot[1], p.rot[2]);
  _v.set(px * U - SW / 2, SH / 2 - py * U, lift).applyEuler(_e);
  return [_v.x + p.pos[0], _v.y + p.pos[1], _v.z + p.pos[2]];
}
