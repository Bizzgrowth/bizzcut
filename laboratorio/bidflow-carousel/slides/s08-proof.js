// 08 — Proof: one scope line and its chain Room → Element → Material → Sheet → Elevation → Qty, each link
// pinned to what the drawings print; the evidence crop below.
import { C, font } from '../lib/brand.js';
import { pen } from '../lib/ui.js';
import { sheet } from '../lib/real.js';
import { SOW } from '../lib/data.js';
import { M, CW, paper, header, headline, footer, crop, detect, tag } from '../lib/kit.js';

const IT = SOW[0].items[0];
const S = sheet('ID-104');
const LINKS = [
  ['Room', 'Entrance', 'ID-103'],
  ['Element', 'Slat feature wall', 'ID-104 · elev. 2'],
  ['Material', 'LQ-1 lacquer · W-2 walnut', 'ID-100'],
  ['Sheet', 'Elevations', 'ID-104'],
  ['Elevation', 'Elevation 2 is labelled', 'ID-104'],
  ['Qty', `13'-0" printed → 13 LF`, 'ID-104'],
];

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n);
    headline(ctx, { eyebrow: '07 · Proof', title: 'Every line points\nto its proof.', accent: 'its proof.', y: 200, size: 84 });

    // the scope line
    const x = M, w = CW; let y = 480;
    g.card(x, y, w, 680, 16, { lift: 1.4 });
    g.text('01', x + 32, y + 50, font(600, 16, 'mono'), C.ink3);
    g.status('verified', x + w - 32, y + 50, { align: 'right', size: 15 });
    g.text('Lacquered slat feature wall', x + 32, y + 100, font(700, 30), C.ink);
    g.text('with walnut end panels', x + 32, y + 138, font(700, 30), C.ink);
    let cx = x + 32;
    IT.spec.forEach(s => { cx += g.pill(s, cx, y + 190, C.ink2, C.slateT, { mono: true, size: 15 }) + 10; });
    g.text(`${IT.qty}`, cx + 10, y + 191, font(700, 22, 'mono'), C.ink); g.text(IT.unit, cx + 48, y + 192, font(500, 15, 'mono'), C.ink3);
    g.line(x + 32, y + 232, x + w - 32, y + 232, C.line);
    LINKS.forEach(([k, v, src], i) => {
      const ry = y + 280 + i * 66;
      g.dot(x + 50, ry, 16, C.ok); g.check(x + 50, ry, 15, '#fff');
      if (i < 5) { ctx.fillStyle = C.okT; ctx.fillRect(x + 49, ry + 17, 2, 32); }
      g.text(k.toUpperCase(), x + 84, ry + 1, font(600, 14, 'mono'), C.ink3, 'left', 1.3);
      g.text(v, x + 230, ry + 1, font(600, 21), C.ink);
      g.pill(src + ' ↗', x + w - 32, ry, C.brand, C.tint, { align: 'right', size: 14, mono: true });
    });

    // the evidence on the sheet
    y = 1210;
    g.label('The evidence, on the sheet', M, y, C.ink3, 14);
    const BOX = [1040, 215, 1520, 450];
    const m = crop(ctx, S, BOX, M, y + 28, CW, { r: 10 });
    ctx.save(); ctx.beginPath(); ctx.rect(M, y + 28, CW, m.h); ctx.clip();
    for (const wd of S.words) {
      if (wd[1] < BOX[0] || wd[3] > BOX[2] || wd[2] < BOX[1] || wd[4] > BOX[3]) continue;
      if (wd[0] === 'LQ-1' || wd[0] === 'W-2') detect(ctx, m.r(wd.slice(1)), { pad: 3, lw: 1.8, tick: 5, fill: 'rgba(27,77,143,.14)' });
      if (wd[0] === `13'-0"`) { const r = m.r(wd.slice(1)); detect(ctx, r, { color: C.ok, pad: 6, lw: 2.4, tick: 8, fill: 'rgba(31,111,69,.14)' }); tag(ctx, `13'-0" → 13 LF`, r[0] + r[2] / 2, r[1] - 26, { bg: C.ok, size: 14, h: 30, align: 'center' }); }
    }
    ctx.restore();
    tag(ctx, 'ID-104 · ELEVATION 2', M + 16, y + 28 + 28, { bg: C.ink, size: 13, h: 30 });
    footer(ctx, n, { left: 'Nothing confirmed unless it is printed', next: 'Ask Bizz' });
  },
};
