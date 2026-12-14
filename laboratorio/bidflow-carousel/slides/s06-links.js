// 06 — Cross-reference: one material tag, followed to every sheet that prints it (real counts).
import { C, font } from '../lib/brand.js';
import { pen } from '../lib/ui.js';
import { sheet, occurrences, img } from '../lib/real.js';
import { FINISHES } from '../lib/data.js';
import { M, CW, paper, header, headline, footer, tag } from '../lib/kit.js';

const OCC = occurrences('W-2');
const TOTAL = OCC.reduce((a, o) => a + o.n, 0);
const F = FINISHES.find(f => f[0] === 'W-2');

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n);
    headline(ctx, { eyebrow: '05 · Cross-reference', title: 'One tag.\nEvery sheet\nit\'s printed on.', accent: 'Every sheet', y: 200, size: 84 });

    // the material, from the finish schedule
    const x = M, y = 610, w = CW;
    g.card(x, y, w, 150, 14, { lift: 1.2 });
    g.box(x + 26, y + 30, 90, 90, 12, '#a87b52');
    g.text('W-2', x + 71, y + 76, font(700, 26, 'mono'), '#fff', 'center');
    g.text(`${F[3]} · ${F[4]}`, x + 140, y + 62, font(700, 28), C.ink);
    g.text(`${F[1]} · finish schedule, ID-100`, x + 140, y + 100, font(500, 18), C.ink3);
    g.text(`${TOTAL}×`, x + w - 30, y + 66, font(700, 40, 'display'), C.brand, 'right', -1);
    g.text(`ON ${OCC.length} SHEETS`, x + w - 30, y + 102, font(600, 13, 'mono'), C.ink3, 'right', 1.4);

    // every sheet, with its real count
    const top = 820, rh = 96, max = OCC[0].n, spine = x + 30;
    ctx.strokeStyle = C.brand; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(spine, y + 150); ctx.lineTo(spine, top + (Math.min(OCC.length, 9) - 1) * rh + 40); ctx.stroke();
    OCC.slice(0, 9).forEach((o, i) => {
      const ry = top + i * rh, s = sheet(o.no), tw = 120, th = 80;
      ctx.strokeStyle = C.brand; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(spine, ry + 40); ctx.lineTo(spine + 26, ry + 40); ctx.stroke();
      g.dot(spine, ry + 40, 5, C.brand);
      const tx = spine + 30;
      ctx.save(); ctx.shadowColor = 'rgba(20,22,26,.14)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 5;
      ctx.fillStyle = '#fff'; ctx.fillRect(tx, ry, tw, th); ctx.restore();
      const im = img(s.thumb); if (im) ctx.drawImage(im, tx, ry, tw, th);
      ctx.strokeStyle = 'rgba(20,22,26,.12)'; ctx.lineWidth = 1; ctx.strokeRect(tx + .5, ry + .5, tw - 1, th - 1);
      g.text(o.no, tx + tw + 24, ry + 28, font(700, 21, 'mono'), C.ink);
      g.text(s.title.charAt(0) + s.title.slice(1).toLowerCase(), tx + tw + 24, ry + 58, font(500, 17), C.ink3);
      const bx = x + 560, bw = w - 560 - 90;
      g.bar(bx, ry + 36, bw, 10, o.n / max, i === 0 ? C.brand : C.light);
      g.text(`×${o.n}`, x + w, ry + 42, font(700, 24, 'mono'), i === 0 ? C.brand : C.ink, 'right');
      if (i < 8) g.line(tx, ry + rh - 6, x + w, ry + rh - 6, C.line);
    });
    if (OCC.length > 9) g.text(`+ ${OCC.length - 9} more sheet`, spine + 30, top + 9 * rh + 14, font(500, 17), C.ink3);
    tag(ctx, 'COUNTED FROM THE PRINTED TEXT · NOT GUESSED', M, 1748, { bg: C.ink, size: 14, h: 36 });
    footer(ctx, n, { left: 'Every reference, connected', next: 'Plans in 3D' });
  },
};
