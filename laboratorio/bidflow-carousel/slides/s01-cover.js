// 01 — Cover. A macro of a real elevation (ID-105, office elevation 3: walnut panels tagged W-2), with what
// BidFlow reads on it: every W-2 tag found, the finish it points to, the printed dimension.
import { C, font, logoMark, logoType } from '../lib/brand.js';
import { pen } from '../lib/ui.js';
import { W, M, CW, MACRO, macroImg, paper, footer, detect, tag, leader } from '../lib/kit.js';
import { sheet, words } from '../lib/real.js';

const S = sheet('ID-105');
const VIEW = [415.5, 826.3, 880.5, 1306.1];                       // pt window shown (the whole macro height)
const k = W / (VIEW[2] - VIEW[0]), IH = Math.round((VIEW[3] - VIEW[1]) * k);
const R = ([a, b, c, d]) => [(a - VIEW[0]) * k, (b - VIEW[1]) * k, (c - a) * k, (d - b) * k];
const TAGS = words(S, 'W-2').filter(w => w.c[0] > VIEW[0] && w.c[0] < VIEW[2] && w.c[1] > VIEW[1] && w.c[1] < VIEW[3]);
const DIM = words(S, `29'-11"`)[0];
const sym = t => R([t.box[0] - 13, t.box[1] - 14, t.box[2] + 13, t.box[3] + 14]);   // the circled tag symbol

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx);
    // the drawing, edge to edge
    const im = macroImg();
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, IH); ctx.clip();
    ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, W, IH);
    ctx.drawImage(im, 0, 0, W, IH);
    TAGS.forEach(t => detect(ctx, sym(t), { pad: 0, fill: 'rgba(27,77,143,.10)', lw: 2.4, tick: 12 }));
    {
      const [x, y, w, h] = R(DIM.box);
      detect(ctx, [x, y, w, h], { color: C.ok, fill: 'rgba(31,111,69,.10)', pad: 7, lw: 2.4, tick: 10 });
      tag(ctx, `29'-11"  PRINTED`, x + w / 2 - 40, y - 30, { bg: C.ok, size: 14, align: 'center', h: 30 });
    }
    // the finish the middle tag points to
    const [mx, my, mw] = sym(TAGS[2]);
    const cx = 572, cy = 286, cw = 432, ch = 226;
    leader(ctx, [mx + mw / 2, my], [mx + mw / 2, cy + ch], { lw: 2.2, dot: 0 });
    ctx.fillStyle = C.brand; ctx.beginPath(); ctx.arc(mx + mw / 2, my, 5, 0, Math.PI * 2); ctx.fill();
    g.card(cx, cy, cw, ch, 14, { lift: 1.4 });
    g.text('W-2', cx + 30, cy + 54, font(700, 44, 'mono'), C.ink, 'left', -.5);
    g.pill('FINISH SCHEDULE · ID-100', cx + cw - 26, cy + 52, C.brand, C.tint, { align: 'right', size: 12.5, mono: true });
    g.text('Walnut wood · Natural', cx + 30, cy + 112, font(600, 25), C.ink);
    g.text('Wood throughout office', cx + 30, cy + 146, font(500, 19), C.ink3);
    g.line(cx + 30, cy + 174, cx + cw - 30, cy + 174, C.line);
    g.text('27× on ID-105', cx + 30, cy + 202, font(600, 17, 'mono'), C.ink2);
    g.text('89× across the set', cx + cw - 30, cy + 202, font(600, 17, 'mono'), C.brand, 'right');
    ctx.restore();
    tag(ctx, 'ID-105 · ELEVATIONS', M - 20, 76, { bg: C.ink, size: 14, h: 34 });
    tag(ctx, '01 / 10', W - M + 20, 76, { bg: 'rgba(255,255,255,.95)', fg: C.ink, size: 14, h: 34, align: 'right' });
    // band edge + drawing metadata
    ctx.fillStyle = C.ink; ctx.fillRect(0, IH, W, 2);
    g.text('ID-105 — OFFICE ELEVATION 3 — SCALE 3/8" = 1\'-0"', M, IH + 30, font(600, 13, 'mono'), C.ink3, 'left', 1.4);
    g.text('REAL DRAWING', W - M, IH + 30, font(600, 13, 'mono'), C.ink3, 'right', 1.4);

    // brand + promise
    const y0 = IH + 96;
    logoMark(ctx, M, y0, 56, [1, 1, 1]); logoType(ctx, M + 72, y0 + 13, 32);
    ctx.font = `700 88px "BF Display"`; ctx.letterSpacing = '-2.4px'; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    ctx.fillStyle = C.ink; ctx.fillText('Read every sheet.', M - 4, y0 + 196);
    ctx.fillStyle = C.brand; ctx.fillText('Prove every line.', M - 4, y0 + 290); ctx.letterSpacing = '0px';
    g.text('From a stack of drawings to a verified scope of work.', M, y0 + 352, font(500, 27), C.ink2);
    // three facts
    const fy = y0 + 440;
    [['63', 'sheets read'], ['89', 'W-2 tags traced'], ['95%', 'claims verified']].forEach(([v, l], i) => {
      const x = M + i * (CW / 3);
      if (i) { ctx.fillStyle = C.lineS; ctx.fillRect(x - 24, fy - 34, 1, 74); }
      g.text(v, x, fy, font(700, 46, 'display'), i === 2 ? C.ok : C.ink, 'left', -1);
      g.text(l.toUpperCase(), x, fy + 38, font(600, 13, 'mono'), C.ink3, 'left', 1.4);
    });
    footer(ctx, n, { left: 'Bid intake for contractors', next: 'Swipe' });
  },
};
