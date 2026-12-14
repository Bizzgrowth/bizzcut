// 02 — The problem: a real pile of drawings and the bid request that comes with it.
import { C, font } from '../lib/brand.js';
import { hash } from '../lib/core.js';
import { pen, icon } from '../lib/ui.js';
import { HERO, ARCH, img } from '../lib/real.js';
import { REQ } from '../lib/data.js';
import { W, M, CW, paper, header, headline, footer, imageOnPaper } from '../lib/kit.js';

const PILE = [...ARCH.slice(0, 16).map(s => s.thumb), ...HERO.map(s => s.thumb)];

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n);
    headline(ctx, { eyebrow: '01 · The problem', title: 'Every bid starts\nwith a stack\nof drawings.', accent: 'a stack', y: 200, size: 84 });
    // the pile: base-building sheets underneath, the fit-out set on top
    PILE.forEach((src, i) => {
      const r = k => hash(i * 7.3 + k);
      const cx = 540 + (r(1) - .5) * 760, cy = 1010 + (r(2) - .5) * 420 + (i < 16 ? 0 : 40), w = 430 + r(3) * 110;
      imageOnPaper(ctx, img(src), cx, cy, w, { rot: (r(4) - .5) * .6, lift: .7 + i / PILE.length * .6 });
    });
    // the bid request on top
    const x = M + 40, y = 1290, w = CW - 80, h = 300;
    g.card(x, y, w, h, 14, { lift: 1.6 });
    icon.mail(ctx, x + 44, y + 50, 26, C.brand);
    g.text(REQ.client, x + 76, y + 44, font(700, 21), C.ink);
    g.text(REQ.received, x + w - 30, y + 44, font(500, 16, 'mono'), C.ink3, 'right');
    g.text('Bid request — ' + REQ.project, x + 30, y + 98, font(600, 25), C.ink);
    g.text('Please send your price for millwork and doors.', x + 30, y + 136, font(500, 19), C.ink2);
    let ax = x + 30;
    REQ.files.forEach(f => {
      const fw = 300; g.box(ax, y + 170, fw, 58, 8, C.paper, C.line);
      icon.file(ctx, ax + 26, y + 199, 22, C.clay);
      g.text(f.name.replace('.pdf', ''), ax + 46, y + 190, font(600, 14), C.ink);
      g.text(`PDF · ${f.sheets} sheets`, ax + 46, y + 211, font(500, 13, 'mono'), C.ink3);
      ax += fw + 14;
    });
    g.pill(`Due ${REQ.due}`, x + 30, y + 262, C.clay, C.clayT, { size: 15, dot: true });
    // the facts
    const fy = 1700;
    [['63', 'sheets'], ['2', 'PDFs'], ['1', 'deadline']].forEach(([v, l], i) => {
      const fx = M + i * (CW / 3);
      if (i) { ctx.fillStyle = C.lineS; ctx.fillRect(fx - 24, fy - 40, 1, 80); }
      g.text(v, fx, fy, font(700, 56, 'display'), i === 2 ? C.clay : C.ink, 'left', -1.5);
      g.text(l.toUpperCase(), fx, fy + 42, font(600, 14, 'mono'), C.ink3, 'left', 1.6);
    });
    footer(ctx, n, { left: 'Real drawings · names changed', next: 'Now watch' });
    void W;
  },
};
