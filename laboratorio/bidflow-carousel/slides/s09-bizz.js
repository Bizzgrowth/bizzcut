// 09 — Bizz: the assistant works on the sheet that is open, answers from what is printed and takes you there.
import { C, font, bizz } from '../lib/brand.js';
import { pen, icon } from '../lib/ui.js';
import { sheet, words, drawReal } from '../lib/real.js';
import { M, CW, paper, header, headline, footer, detect, tag } from '../lib/kit.js';

const S = sheet('ID-104');

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n);
    headline(ctx, { eyebrow: '08 · Meet Bizz', title: 'Ask the drawings.\nBizz shows you where.', accent: 'shows you where.', y: 200, size: 78 });

    // the open sheet (viewer), zoomed on elevation 2
    const vx = 48, vy = 470, vw = 984, vh = 640;
    g.box(vx, vy, vw, vh, 18, '#15181c');
    g.pill('ELEV', vx + 26, vy + 34, '#fff', C.ok, { size: 13, mono: true });
    g.text('ID-104', vx + 96, vy + 34, font(600, 17, 'mono'), '#f3f1ec');
    g.text('Elevations', vx + 172, vy + 34, font(500, 16), 'rgba(243,241,236,.7)');
    g.text('Open with Bizz', vx + vw - 30, vy + 34, font(600, 15), C.light, 'right');
    const ax = vx + 16, ay = vy + 66, aw = vw - 32, ah = vh - 82, k = 1.62, ccx = 1290, ccy = 255;
    const ox = ax + aw / 2 - ccx * k, oy = ay + ah / 2 - ccy * k, R = ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k];
    ctx.save(); ctx.beginPath(); ctx.roundRect(ax, ay, aw, ah, 8); ctx.clip();
    ctx.fillStyle = '#fff'; ctx.fillRect(ax, ay, aw, ah);
    drawReal(ctx, S, ox, oy, S.pt[0] * k);
    const dim = words(S, `13'-0"`)[0];
    detect(ctx, R(dim.box), { color: C.ok, pad: 6, lw: 2.6, tick: 9, fill: 'rgba(31,111,69,.16)' });
    // the slat wall the answer is about
    detect(ctx, R([1088, 105, 1462, 405]), { color: C.brand, pad: 0, lw: 2.6, tick: 18, fill: 'rgba(27,77,143,.06)' });
    ctx.restore();

    // Bizz dock over the sheet
    const x = M, y = 960, w = CW, h = 790;
    g.card(x, y, w, h, 18, { lift: 1.8 });
    bizz(ctx, x + 60, y + 62, 92, { look: [x + 600, y + 300] });
    g.text('Bizz', x + 120, y + 50, font(700, 28, 'display'), C.ink);
    g.text('Your BidFlow assistant', x + 120, y + 82, font(500, 17), C.ink3);
    g.pill('Looking at: ID-104', x + w - 28, y + 62, C.brand, C.tint, { align: 'right', size: 14, mono: true });
    g.line(x, y + 124, x + w, y + 124, C.line);
    // question
    const q = 'How much slat wall is on ID-104?', qf = font(600, 21), qw = g.width(q, qf) + 44;
    g.box(x + w - 28 - qw, y + 152, qw, 56, 18, C.brand); g.text(q, x + w - 28 - qw + 22, y + 181, qf, '#fff');
    // answer
    g.text('Elevation 2 on ID-104 prints 13\'-0" for the slat wall:', x + 32, y + 256, font(500, 21), C.ink);
    g.box(x + 32, y + 288, w - 64, 128, 14, C.card, C.line);
    g.text('13', x + 64, y + 354, font(700, 72, 'display'), C.ink, 'left', -2);
    g.text('LF', x + 152, y + 368, font(600, 20, 'mono'), C.ink3);
    g.text('LQ-1 slats · W-2 end panels', x + 230, y + 336, font(600, 21), C.ink);
    g.text(`13'-0"  →  13 LF`, x + 230, y + 372, font(500, 18, 'mono'), C.ink3);
    g.check(x + 44, y + 458, 16, C.ok);
    g.text('Taken from the printed dimension — never scaled.', x + 64, y + 458, font(500, 18), C.ink2);
    g.label('Sources', x + 32, y + 510, C.ink3, 13);
    g.pill('ID-104 · Elev. 2 ↗', x + 140, y + 510, C.brand, C.tint, { size: 15, mono: true });
    g.button('Show me on ID-104', x + 32, y + 560, 330, 60, { primary: true, size: 19, icon: icon.eye });
    // input
    g.input(x + 32, y + h - 104, w - 64, 66, '', 'Ask about this request…', { size: 19 });
    g.box(x + w - 90, y + h - 92, 42, 42, 10, C.brand); icon.send(ctx, x + w - 69, y + h - 71, 20, '#fff');
    tag(ctx, 'WORKS ON THE SHEET YOU HAVE OPEN', 540, 1790, { bg: C.ink, size: 14, h: 36, align: 'center' });
    footer(ctx, n, { left: 'Answers with sources', next: 'The result' });
  },
};
