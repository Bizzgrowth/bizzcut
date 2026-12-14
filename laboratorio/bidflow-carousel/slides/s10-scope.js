// 10 — The result and the call to action: a verified Scope of Work, exported, and the brand.
import { C, font, logoMark, logoType } from '../lib/brand.js';
import { pen, icon } from '../lib/ui.js';
import { SOW, VERIFY, REQ } from '../lib/data.js';
import { M, CW, paper, header, headline, footer } from '../lib/kit.js';

const ITEMS = SOW.flatMap(z => z.items).slice(0, 7);

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n, { logo: false });
    headline(ctx, { eyebrow: '09 · The result', title: 'One verified scope.\nReady to bid.', accent: 'Ready to bid.', y: 200, size: 84 });

    // Scope of Work card
    const x = M, w = CW; let y = 480;
    g.card(x, y, w, 880, 16, { lift: 1.5 });
    g.label('Scope of Work', x + 32, y + 44, C.ink3, 14);
    g.text(REQ.project, x + 32, y + 90, font(700, 28), C.ink);
    g.text(`${REQ.client} · Millwork + doors`, x + 32, y + 124, font(500, 17), C.ink3);
    // verified ring
    const rx = x + w - 100, ry = y + 104, rr = 62, q = VERIFY.verified / 100;
    g.ring(rx, ry, rr, C.track, 12); g.ring(rx, ry, rr, C.ok, 12, -Math.PI / 2, q);
    g.text(`${VERIFY.verified}%`, rx, ry - 4, font(700, 34, 'display'), C.ink, 'center', -1);
    g.text('VERIFIED', rx, ry + 26, font(600, 11, 'mono'), C.ok, 'center', 1.4);
    g.line(x + 32, y + 196, x + w - 32, y + 196, C.line);
    ITEMS.forEach((it, i) => {
      const iy = y + 246 + i * 82;
      g.text(String(it.n).padStart(2, '0'), x + 32, iy, font(600, 15, 'mono'), C.ink3);
      const d = it.desc.length > 36 ? it.desc.slice(0, 35).replace(/[ ,]+\S*$/, '') + '…' : it.desc;
      g.text(d, x + 76, iy - 2, font(600, 20), C.ink);
      g.text(`${it.spec.join(' · ')}   ${it.qty} ${it.unit}`, x + 76, iy + 28, font(500, 15, 'mono'), C.ink3);
      g.status(it.status === 'verified' ? 'verified' : 'review', x + w - 32, iy + 8, { align: 'right', size: 14 });
      if (i < ITEMS.length - 1) g.line(x + 76, iy + 52, x + w - 32, iy + 52, C.line);
    });
    // export
    y = 1400;
    g.card(x, y, w, 110, 14, { lift: .9 });
    icon.xls(ctx, x + 56, y + 55, 44, C.ok);
    g.text('Office_FitOut_SOW.xlsx', x + 100, y + 42, font(700, 21), C.ink);
    g.text('Scope of Work · Doors · Open questions · Finish schedule', x + 100, y + 74, font(500, 16), C.ink3);
    g.text('Export ↓', x + w - 32, y + 56, font(600, 18), C.brand, 'right');

    // brand + call to action
    y = 1580;
    logoMark(ctx, M, y, 54, [1, 1, 1]); logoType(ctx, M + 70, y + 12, 31);
    g.text('Read every sheet. Prove every line.', M, y + 104, font(600, 22), C.ink2);
    g.button('Request a demo', W_ - M - 330, y + 10, 330, 76, { primary: true, size: 23 });
    footer(ctx, n, { left: 'BidFlow · bid intake for contractors' });
  },
};
const W_ = 1080;
