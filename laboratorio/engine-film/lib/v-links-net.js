// Portrait (9:16) layout for scene 2 (links). The data (title blocks, drawing index, inverted index, W-2 counts,
// SEE ID-113, the elevation callout) comes unchanged from lib/links-net.js; only the board is re-flowed for a tall
// frame: PLAN 2×2 and SCHED side by side on top, ELEV 3×3 underneath — a board about as tall as it is wide.
import { HERO } from './real.js';
import { hash } from './core.js';
import { SW, SH } from './links-net.js';

const CW = 1446, RH = 994, G = 300;
const byCls = c => HERO.filter(s => s.cls === c);
const ROW = [2 * RH + G, RH + G, 0, -RH, -2 * RH].map(y => y - G / 2);   // row centres, board centred on y = 0
export const VSLOT = {};
byCls('PLAN').forEach((s, i) => { VSLOT[s.no] = [(i % 2 ? 0 : -CW) - G / 2, ROW[Math.floor(i / 2)], 0]; });
byCls('SCHED').forEach(s => { VSLOT[s.no] = [CW + G / 2, (ROW[0] + ROW[1]) / 2, 0]; });
byCls('ELEV').forEach((s, i) => { VSLOT[s.no] = [(i % 3 - 1) * CW, ROW[2 + Math.floor(i / 3)], 0]; });
// group labels sit on each group's top-left corner (world, y up)
export const VGROUPS = [
  { cls: 'PLAN', n: byCls('PLAN').length, at: [-CW - G / 2 - SW / 2, ROW[0] + SH / 2 + 250, 0] },
  { cls: 'SCHED', n: byCls('SCHED').length, at: [CW + G / 2 - SW / 2, (ROW[0] + ROW[1]) / 2 + SH / 2 + 250, 0] },
  { cls: 'ELEV', n: byCls('ELEV').length, at: [-CW - SW / 2, ROW[2] + SH / 2 + 150, 0] },
];
export const VBOARD = { w: 2 * CW + G + SW, h: 4 * RH + G + SH };

// the unsorted set at the cut: a tall loose cloud, ID-105 in front
export const VCLOUD = {};
HERO.forEach((s, i) => {
  VCLOUD[s.no] = s.no === 'ID-105' ? { pos: [0, -200, 300], rot: [0, 0, 0] } : {
    pos: [(hash(i * 3.17 + 1) - .5) * 4200, (hash(i * 7.31 + 2) - .5) * 6400, -1200 + hash(i * 1.73 + 3) * 1200],
    rot: [(hash(i * 2.9) - .5) * .5, (hash(i * 4.1) - .5) * .5, (hash(i * 5.7) - .5) * .32],
  };
});
