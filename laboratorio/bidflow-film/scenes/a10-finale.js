// ACT 10 — FINALE (≈19 s)
// The scattered sheets from the opening return, glide into one neat stack, and the top sheet becomes a
// verified Scope of Work. Three promises, then the brand lock-up and the call to action. Hold.
import { C, font, logoMark, logoType, floorsAt, LOGO } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, keys, lerp, prog, hash, spring } from '../lib/core.js';
import { img } from '../lib/real.js';
import * as S from '../lib/stage.js';
import { pen, icon } from '../lib/ui.js';
import { paper } from '../lib/flat.js';
import { headline, showing, eyebrow } from '../lib/type.js';
import { SOW, VERIFY, REQ } from '../lib/data.js';
import { PILE, SW, SH } from './a00-open.js';

const DUR = 19.5;

// the verified scope, drawn as a sheet-sized document
function scopeDoc(ctx, w, h) {
  const g = pen(ctx);
  ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, w, h);
  g.label('Scope of Work · v3', 120, 150, C.brand, 34);
  g.text(REQ.project, 116, 270, font(700, 104, 'display'), C.ink, 'left', -2);
  g.text(`${REQ.client} · Millwork & doors · ${REQ.sheets} sheets read`, 120, 370, font(500, 44), C.ink3);
  g.box(w - 640, 100, 520, 270, 26, C.okT);
  g.text(`${VERIFY.verified}%`, w - 380, 210, font(700, 130, 'display'), C.ok, 'center');
  g.text('VERIFIED', w - 380, 320, font(600, 30, 'mono'), C.ok, 'center', 5);
  g.line(120, 450, w - 120, 450, C.line, 3);
  const rows = SOW.flatMap(z => z.items).slice(0, 7);
  rows.forEach((it, i) => {
    const y = 540 + i * 150;
    g.text(String(it.n).padStart(2, '0'), 120, y, font(600, 40, 'mono'), C.ink3);
    g.text(it.desc.length > 44 ? it.desc.slice(0, it.desc.lastIndexOf(' ', 42)).replace(/,$/, '') : it.desc, 220, y, font(600, 50), C.ink);
    g.text(`${it.qty} ${it.unit}`, w - 560, y, font(600, 44, 'mono'), C.ink2, 'right');
    const ok = it.status === 'verified';
    g.pill(ok ? 'Verified' : 'Needs review', w - 120, y, ok ? C.ok : C.amber, ok ? C.okT : C.amberT, { align: 'right', size: 34, dot: true });
    g.line(120, y + 75, w - 120, y + 75, C.line, 2);
  });
}

const CAM = [
  [0.0, [450, -2900, 6600], [0, 0, 0], 32, -.06],
  [4.2, [260, -1500, 3300], [0, 60, 0], 32, -.03],
  [7.6, [0, 0, 2374], [0, 0, 0], 30, 0],
  [9.4, [0, 0, 2374], [0, 0, 0], 30, 0],
];

function draw(ctx, t) {
  const stageOut = ease(prog(t, 8.6, 9.6));
  if (stageOut < 1) {
    S.begin('#efede8');
    const v = keys(t, CAM.map(([t, p, l, f, r]) => [t, [...p, ...l, f, r]]), inOut);
    const stack = prog(t, .6, 4.4);
    PILE.forEach((p, i) => {
      const q = inOut(clamp(stack * 1.5 - hash(i * 3.3) * .5));
      let pos = p.spread.map((s, k) => lerp(s, k === 2 ? -i * 2.2 : 0, q));
      pos[2] += Math.sin(q * Math.PI) * (200 + hash(i) * 500);
      const rz = lerp(p.spreadRot, 0, q);
      // the stack sinks away once the scope is on top
      const sink = ease(prog(t, 5.2, 7.2));
      const op = i === 0 ? 1 : 1 - sink;
      S.plane('fin' + i, img(p.s.thumb), { pos: [pos[0], pos[1], pos[2] - sink * 40 * (i > 0)], size: [SW, SH], rot: [0, 0, rz], shadow: i < 4 || q < 1 ? .9 : .2, opacity: op, order: -i });
    });
    const doc = S.surface('finScope', 2592, 1728, g => scopeDoc(g, 2592, 1728), 'v2');
    const dIn = ease(prog(t, 4.2, 5.4));
    if (dIn > 0) S.plane('finDoc', doc, { pos: [0, 0, 6 + dIn * 30], size: [SW, SH], opacity: dIn, shadow: 1.2, order: 20 });
    const frame = S.render({ pos: v.slice(0, 3), look: v.slice(3, 6), fov: v[6], roll: v[7], aperture: t < 4 ? 1.4 : .6, maxblur: .008 });
    ctx.drawImage(frame, 0, 0);
    headline(ctx, '63 sheets in.\nOne verified scope out.', 128, 840, showing(t, 5.0, 8.4), { size: 68, fam: 'serif', weight: 600, spacing: -.01 });
    if (t < 1) { ctx.fillStyle = `rgba(243,241,236,${1 - ease(t)})`; ctx.fillRect(0, 0, 1920, 1080); }
  }
  if (stageOut > 0) {
    ctx.save(); ctx.globalAlpha = stageOut; paper(ctx, { color: C.paper, grid: .5 }); ctx.restore();
  }
  if (t > 9) {
    // three promises, one at a time
    const L = [['Read every sheet.', 9.4, 11.0], ['Prove every line.', 11.0, 12.6], ['Bid with confidence.', 12.6, 14.6]];
    L.forEach(([s, a, b], i) => headline(ctx, s, 960, 580, showing(t, a, b, .7, .45), { size: 108, align: 'center', accent: i === 2 ? 'confidence.' : null, spacing: -.025 }));
    // brand lock-up
    const m = prog(t, 14.6, 15.6), MARK = 168, TH = 92, TW = TH * LOGO.TYPE_W / LOGO.TYPE_H, x0 = (1920 - (MARK + 44 + TW)) / 2, cy = 430;
    if (m > 0) {
      const s = .7 + .3 * spring(m * 1.3, 9, .8);
      ctx.save(); ctx.translate(x0 + MARK / 2, cy); ctx.scale(s, s); ctx.globalAlpha = ease(Math.min(1, m * 2));
      logoMark(ctx, -MARK / 2, -MARK / 2, MARK, floorsAt(t, 15.0, .3, .3)); ctx.restore();
      const wipe = ease(prog(t, 15.4, 16.4));
      ctx.save(); ctx.beginPath(); ctx.rect(x0 + MARK + 34, cy - 90, (TW + 30) * wipe, 180); ctx.clip();
      logoType(ctx, x0 + MARK + 44 - (1 - wipe) * 50, cy - TH / 2 + 3, TH); ctx.restore();
      eyebrow(ctx, 'Plans in · Scope out', 960, 556, prog(t, 16.0, 16.8), { align: 'center', color: C.ink2, size: 18 });
      // call to action
      const c = ease(prog(t, 16.6, 17.5));
      if (c > 0) {
        const g = pen(ctx);
        g.alpha(c, () => {
          g.box(960 - 150, 640 + (1 - c) * 20, 300, 64, 32, C.brand);
          g.text('Request a demo', 960, 672 + (1 - c) * 20, font(600, 22), '#fff', 'center');
        });
        g.alpha(ease(prog(t, 17.2, 18)), () => g.text('Bid intake for contractors — millwork, doors and finishes.', 960, 770, font(500, 19), C.ink3, 'center'));
      }
    }
  }
}

export default { name: 'finale', dur: DUR, draw, mb: t => t > .6 && t < 4.4 ? 3 : 1 };
