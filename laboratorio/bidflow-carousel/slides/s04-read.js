// 04 — Reading: every printed word becomes text + its exact box on the sheet; the set is sorted by type.
import { C, font } from '../lib/brand.js';
import { pen } from '../lib/ui.js';
import { sheet, HERO, ARCH, img } from '../lib/real.js';
import { M, CW, paper, header, headline, footer, crop, detect, tag, leader, imageOnPaper } from '../lib/kit.js';

const S = sheet('ID-104');
const BOX = [985, 70, 1565, 470];

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n);
    headline(ctx, { eyebrow: '03 · Reading', title: 'Every word read,\nexactly where\nit\'s printed.', accent: 'exactly where', y: 200, size: 84 });

    const m = crop(ctx, S, BOX, M, 610, CW, { r: 10 });
    // every word on this part of the sheet, boxed
    ctx.save(); ctx.beginPath(); ctx.rect(M, 610, CW, m.h); ctx.clip();
    for (const [t, a, b, c, d] of S.words) {
      if (c < BOX[0] || a > BOX[2] || d < BOX[1] || b > BOX[3]) continue;
      const [x, y, w, h] = m.r([a, b, c, d]);
      const hot = t === 'LQ-1' || t === 'W-2', dim = t === `13'-0"`;
      if (hot) detect(ctx, [x, y, w, h], { pad: 3, lw: 1.8, tick: 5, fill: 'rgba(27,77,143,.14)' });
      else if (dim) detect(ctx, [x, y, w, h], { color: C.ok, pad: 3, lw: 1.8, tick: 5, fill: 'rgba(31,111,69,.14)' });
      else { ctx.strokeStyle = 'rgba(27,77,143,.55)'; ctx.lineWidth = 1; ctx.strokeRect(x - 2, y - 2, w + 4, h + 4); }
    }
    ctx.restore();
    // inspector for one word
    const lq = S.words.find(w => w[0] === 'LQ-1');
    const [lx, ly, lw] = m.r(lq.slice(1));
    const ix = M + CW - 430, iy = 610 + m.h - 120, iw = 450;
    leader(ctx, [lx + lw / 2, ly - 4], [lx + lw / 2, iy], { elbow: 'v', lw: 2, dot: 4 });
    g.card(ix, iy, iw, 250, 14, { lift: 1.5 });
    g.label('Word', ix + 28, iy + 38, C.ink3, 13);
    g.pill('Vector text · exact', ix + iw - 26, iy + 38, C.ok, C.okT, { align: 'right', size: 13, mono: true });
    g.text('LQ-1', ix + 28, iy + 92, font(700, 42, 'mono'), C.ink, 'left', -.5);
    const rows = [['Sheet', 'ID-104 · Elevation 2'], ['Box (pt)', `${lq[1].toFixed(0)}, ${lq[2].toFixed(0)} → ${lq[3].toFixed(0)}, ${lq[4].toFixed(0)}`], ['Means', 'SW 6055 Fiery Brown lacquer']];
    rows.forEach(([a, b], i) => {
      const ry = iy + 144 + i * 34;
      g.text(a, ix + 28, ry, font(500, 16), C.ink3);
      g.text(b, ix + iw - 28, ry, font(600, 16, i === 1 ? 'mono' : 'body'), C.ink, 'right');
    });
    tag(ctx, `${S.words.length} WORDS ON THIS SHEET`, M + 18, 610 + 30, { bg: C.ink, size: 13, h: 30 });

    // the whole set, sorted
    const y0 = 1440;
    g.label('63 sheets, sorted by what they are', M, y0, C.ink3, 14);
    const cols = [['PLAN', 26, C.brand, ARCH.filter(s => s.cls === 'PLAN').slice(0, 4).map(s => s.thumb)],
      ['ELEV', 34, C.ok, HERO.filter(s => s.cls === 'ELEV').slice(0, 4).map(s => s.thumb)],
      ['SCHED', 3, C.violet, [...HERO.filter(s => s.cls === 'SCHED'), ...ARCH.filter(s => s.cls === 'SCHED')].map(s => s.thumb)]];
    const cw = (CW - 40) / 3;
    cols.forEach(([k, v, col, thumbs], i) => {
      const cx = M + i * (cw + 20);
      thumbs.slice(0, 4).reverse().forEach((src, j, arr) => imageOnPaper(ctx, img(src), cx + cw / 2 + (arr.length - 1 - j) * 0 - j * 0, y0 + 150 - (arr.length - 1 - j) * 16 + 0, cw - 30 - (arr.length - 1 - j) * 10, { rot: 0, lift: .6 }));
      tag(ctx, k, cx, y0 + 270, { bg: col, size: 14, h: 30 });
      g.text(String(v), cx + cw, y0 + 274, font(700, 46, 'display'), C.ink, 'right', -1);
    });
    footer(ctx, n, { left: 'ID-104 · elevations · real word layer', next: 'Find anything' });
  },
};
