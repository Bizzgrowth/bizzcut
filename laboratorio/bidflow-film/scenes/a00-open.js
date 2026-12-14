// ACT 0 — THE STACK (≈21 s)
// Macro on a real elevation (lacquered slats, rack focus) → pull back: it sits on a pile of drawings →
// the pile spreads, bid-request emails float above it → everything snaps into a grid → the grid
// collapses into one white sheet, which becomes the brand card of act 1.
import { C, F, font } from '../lib/brand.js';
import { clamp, ease, inOut, keys, lerp, prog, hash, soft, easeIn, drift } from '../lib/core.js';
import { HERO, ARCH, sheet, img } from '../lib/real.js';
import * as S from '../lib/stage.js';
import { pen } from '../lib/ui.js';
import { headline, showing } from '../lib/type.js';

export const SW = 1296, SH = 864;                       // sheet size in world units (0.5 per pt)
const toWorld = (px, py) => [px * .5 - SW / 2, SH / 2 - py * .5];
const DUR = 21.2;
export const HANDOFF = { dist: 2374 };           // camera distance at the end: one sheet ≈ 1100 px wide

// the pile: hero sheets on top, base-building sheets below
export const PILE = (() => {
  const top = sheet('ID-104');
  const rest = [...HERO.filter(s => s !== top), ...ARCH];
  const list = [top, ...rest].slice(0, 63);
  return list.map((s, i) => ({
    s, i,
    pile: i === 0 ? [0, 0, 0] : [(hash(i * 3.1) - .5) * 220, (hash(i * 7.7) - .5) * 160, -i * 1.6],
    pileRot: i === 0 ? 0 : (hash(i * 5.3) - .5) * .26,
    spread: [(hash(i * 11.3) - .5) * 9000, (hash(i * 13.7) - .5) * 5600, (hash(i * 2.9)) * 40],
    spreadRot: (hash(i * 17.1) - .5) * 1.1,
    grid: [((i % 9) - 4) * SW * 1.1, (3.5 - Math.floor(i / 9)) * SH * 1.12, 0],
  }));
})();

// stray sheets that glide onto the table during the reveal
const STRAYS = [[-1700, 700, .3], [1750, -500, -.22], [-1500, -900, .5], [1600, 950, -.4], [200, -1300, .15], [-200, 1250, -.1]];

const EMAILS = [
  { from: 'Northline Builders', subj: 'Bid request — Office fit-out, 4th floor', meta: '2 attachments · 56 MB', t: 10.2 },
  { from: 'Northline Builders', subj: 'Addendum 01 — revised elevations', meta: 'ID-104 · ID-105 · ID-112', t: 10.8 },
  { from: 'Project Manager', subj: 'Bid due Friday, 5:00 PM — no extensions', meta: 'High priority', t: 11.4 },
  { from: 'Architect', subj: 'FW: Door schedule updated (D01–D10)', meta: '1 attachment', t: 12.0 },
];
// camera path: [t, pos, look, fov, roll, aperture(×1e-5)]
const CAM = [
  [0.0, [-330, 140, 150], [-70, 300, 0], 36, .04, 7],
  [4.4, [-120, 175, 175], [60, 298, 0], 34, .02, 6],
  [9.4, [700, -1850, 2350], [0, -40, 0], 32, -.05, 1.6],
  [14.6, [450, -2900, 6600], [0, 0, 0], 32, -.09, 1.2],
  [17.4, [0, 0, 14200], [0, 0, 0], 30, 0, 0],
  [18.6, [0, 0, 14200], [0, 0, 0], 30, 0, 0],
  [20.6, [0, 0, HANDOFF.dist], [0, 0, 0], 30, 0, 0],
];
function camAt(t) {
  const k = CAM.map(([t, pos, look, fov, roll, ap]) => [t, [...pos, ...look, fov, roll, ap]]);
  // the first move is a slow macro track; later moves ease in and out
  const v = keys(t, k, inOut);
  return { pos: v.slice(0, 3), look: v.slice(3, 6), fov: v[6], roll: v[7], aperture: v[8] };
}

function draw(ctx, t) {
  S.begin('#efede8');
  const c = camAt(t);
  // handheld micro-drift during the macro
  const dz = (1 - prog(t, 4, 6)) * 1;
  c.pos = [c.pos[0] + drift(t, .5, 4 * dz, 1), c.pos[1] + drift(t, .4, 3 * dz, 2), c.pos[2]];

  // phases
  const spreadP = ease(prog(t, 9.6, 13.4)), gridP = inOut(prog(t, 14.6, 17.0)), collapse = prog(t, 18.4, 20.4);

  PILE.forEach((p, i) => {
    let pos = p.pile, rz = p.pileRot;
    if (spreadP > 0) { const q = clamp(spreadP * 1.25 - hash(i) * .25); pos = p.pile.map((v, k) => lerp(v, p.spread[k], q)); rz = lerp(p.pileRot, p.spreadRot, q); }
    if (gridP > 0) {
      const q = inOut(clamp(gridP * 1.4 - (Math.hypot(p.grid[0], p.grid[1]) / 7000) * .4));
      pos = pos.map((v, k) => lerp(v, p.grid[k], q)); rz = lerp(rz, 0, q);
      // lift during the flight so sheets pass over each other
      pos = [pos[0], pos[1], pos[2] + Math.sin(q * Math.PI) * (300 + hash(i) * 600)];
    }
    let opacity = 1;
    if (collapse > 0) {
      const d = Math.hypot(p.grid[0], p.grid[1]), q = inOut(clamp(collapse * 1.6 - d / 7600 * .6));
      pos = pos.map((v, k) => lerp(v, k === 2 ? i * .4 : 0, q));
      if (i > 0) opacity = 1 - clamp((q - .85) / .15);
    }
    const map = (t < 9 || i < 14) ? (img(p.s.hi) && t < 5.5 && i === 0 ? img(p.s.hi) : img(p.s.img) || img(p.s.thumb)) : img(p.s.thumb);
    S.plane('pile' + i, map, { pos, size: [SW, SH], rot: [0, 0, rz], shadow: i === 0 || spreadP > 0 ? 1 : .35, opacity, order: -i });
  });
  // the last sheet turns white: it becomes the brand card
  const white = prog(t, 19.4, 20.6);
  if (white > 0) S.plane('whiteout', null, { pos: [0, 0, 30], size: [SW, SH], opacity: ease(white), color: '#ffffff', order: 10 });

  // strays glide onto the table during the reveal
  STRAYS.forEach(([x, y, r], k) => {
    const q = ease(prog(t, 5.2 + k * .35, 7.6 + k * .35)), s = PILE[(20 + k) % PILE.length].s;
    if (q <= 0) return;
    const from = [x * 2.4, y * 2.4, 900];
    let pos = from.map((v, j) => lerp(v, [x, y, -2][j], q)), rz = lerp(r + 1, r, q);
    const sp = ease(prog(t, 9.6, 13)), gp = inOut(prog(t, 14.6, 16.2));
    pos = [pos[0] * (1 + sp * 1.6), pos[1] * (1 + sp * 1.6), pos[2]];
    S.plane('stray' + k, img(s.thumb), { pos, size: [SW, SH], rot: [0, 0, rz], shadow: 1, opacity: 1 - gp, order: -100 });
  });

  // focus: macro on the slats, then on the pile, then on the emails while they're up
  let focus = null;
  // while the notifications are up, focus pulls forward and the table falls soft
  const emailFocus = ease(prog(t, 10.2, 11.4)) * (1 - ease(prog(t, 14.0, 15)));
  if (t > 9.4 && emailFocus > 0) { const d = Math.hypot(...c.pos); focus = lerp(d, d * .45, emailFocus); c.aperture = lerp(c.aperture, 2.2, emailFocus); }
  // rack focus at the start: from too-near to the slats
  if (t < 3.2) { const d = Math.hypot(c.pos[0] - c.look[0], c.pos[1] - c.look[1], c.pos[2] - c.look[2]); focus = lerp(d * .55, d, soft(prog(t, .3, 2.8))); }

  const frame = S.render({ ...c, focus, aperture: c.aperture, maxblur: t < 5 ? .016 : .01 });
  ctx.drawImage(frame, 0, 0);

  // bid-request notifications stack up on the right, sharp over the soft table
  EMAILS.forEach((e, k) => {
    const inP = ease(prog(t, e.t, e.t + .8)), out = ease(prog(t, 14.0 + k * .08, 14.8 + k * .08));
    if (inP <= 0 || out >= 1) return;
    const W2 = 600, H2 = 132, x = 1920 - 64 - W2 + (1 - inP) * 90 + out * 140, y = 96 + k * (H2 + 18);
    ctx.save(); ctx.globalAlpha = inP * (1 - out);
    const g = pen(ctx);
    g.card(x, y, W2, H2, 16, { lift: .8 });
    g.dot(x + 44, y + 44, 22, C.tint); g.text(e.from.split(' ').map(w => w[0]).join('').slice(0, 2), x + 44, y + 45, font(700, 16, 'display'), C.brand, 'center');
    g.text(e.from, x + 80, y + 36, font(600, 16), C.ink); g.text(['8:42 AM', '8:47 AM', '8:53 AM', '9:01 AM'][k], x + W2 - 24, y + 36, font(500, 13), C.ink3, 'right');
    g.text(e.subj, x + 80, y + 64, font(700, 18, 'display'), C.ink);
    g.box(x + 80, y + 86, 38, 26, 5, C.clayT); g.text('PDF', x + 99, y + 99.5, font(700, 11, 'mono'), C.clay, 'center');
    g.text(e.meta, x + 130, y + 99.5, font(500, 14, 'mono'), C.ink2);
    ctx.restore();
  });

  // type, over a soft paper veil so it reads above busy drawings
  const low = Math.max(prog(t, 5.0, 5.8) * (1 - prog(t, 9.2, 9.8)), prog(t, 10.2, 11) * (1 - prog(t, 14.2, 14.8)));
  if (low > 0) { const g = ctx.createRadialGradient(330, 870, 40, 330, 870, 760); g.addColorStop(0, `rgba(243,241,236,${.92 * low})`); g.addColorStop(.55, `rgba(243,241,236,${.6 * low})`); g.addColorStop(1, 'rgba(243,241,236,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, 1920, 1080); }
  headline(ctx, 'Every bid starts\nwith a stack of drawings.', 128, 830, showing(t, 5.4, 9.6), { size: 74, fam: 'serif', weight: 600, spacing: -.01 });
  headline(ctx, '63 sheets. Two PDFs.\nOne deadline.', 128, 830, showing(t, 10.6, 14.6), { size: 74, fam: 'serif', weight: 600, spacing: -.01 });
  headline(ctx, 'What if every sheet\nread itself?', 960, 470, showing(t, 16.0, 18.8, .9, .7), { size: 84, fam: 'serif', weight: 600, align: 'center', spacing: -.01 });
  // a soft paper veil behind the centred question so it reads over the grid
  const veil = prog(t, 15.6, 16.4) * (1 - prog(t, 18.4, 19));
  if (veil > 0) { const g = ctx.createRadialGradient(960, 520, 50, 960, 520, 760); g.addColorStop(0, `rgba(243,241,236,${.88 * veil})`); g.addColorStop(1, 'rgba(243,241,236,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, 1920, 1080); headline(ctx, 'What if every sheet\nread itself?', 960, 470, showing(t, 16.0, 18.8, .9, .7), { size: 84, fam: 'serif', weight: 600, align: 'center', spacing: -.01 }); }
  // fade in from black-paper at the very start
  if (t < .8) { ctx.fillStyle = `rgba(239,237,232,${1 - ease(t / .8)})`; ctx.fillRect(0, 0, 1920, 1080); }
}

export default {
  name: 'open', dur: DUR, draw,
  mb: t => (t > 9.6 && t < 12) || (t > 14.6 && t < 17) || (t > 18.4 && t < 20.6) ? 4 : 1,
};
