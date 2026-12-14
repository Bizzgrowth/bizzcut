// 05 — Find on sheet: type a tag in the viewer, every printed match lights up, and it takes you to each one.
import { C, font } from '../lib/brand.js';
import { pen, icon } from '../lib/ui.js';
import { sheet, words, drawReal } from '../lib/real.js';
import { M, CW, paper, header, headline, footer, tag } from '../lib/kit.js';
import { hitBox } from '../lib/app.js';

const S = sheet('ID-103');
const HITS = words(S, 'CH-1');

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n);
    headline(ctx, { eyebrow: '04 · Find on sheet', title: 'Type a tag.\nLand right on it.', accent: 'Land right on it.', y: 200, size: 84 });

    // the viewer
    const vx = 48, vy = 520, vw = 984, vh = 1180;
    g.box(vx, vy, vw, vh, 18, '#15181c');
    g.pill('PLAN', vx + 26, vy + 36, '#fff', C.brand, { size: 13, mono: true });
    g.text('ID-103', vx + 98, vy + 36, font(600, 17, 'mono'), '#f3f1ec');
    g.text('Furniture plan', vx + 176, vy + 36, font(500, 16), 'rgba(243,241,236,.7)');
    g.text('4 / 63', vx + vw - 30, vy + 36, font(500, 15, 'mono'), 'rgba(243,241,236,.6)', 'right');
    const ax = vx + 16, ay = vy + 72, aw = vw - 32, ah = vh - 88;
    const k = .62, ccx = 1180, ccy = 860, ox = ax + aw / 2 - ccx * k, oy = ay + ah / 2 - ccy * k;
    const P = ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k];
    ctx.save(); ctx.beginPath(); ctx.roundRect(ax, ay, aw, ah, 8); ctx.clip();
    ctx.fillStyle = '#fff'; ctx.fillRect(ax, ay, aw, ah);
    drawReal(ctx, S, ox, oy, S.pt[0] * k);
    const cur = HITS.reduce((b, h) => Math.hypot(h.c[0] - 1240, h.c[1] - 1000) < Math.hypot(b.c[0] - 1240, b.c[1] - 1000) ? h : b);
    HITS.forEach(h => hitBox(ctx, P(h.box), { pad: 3 }));
    hitBox(ctx, P(cur.box), { current: true, pad: 4 });
    // loupe on the current match
    const [hx, hy, hw, hh] = P(cur.box), lcx = hx + hw / 2, lcy = hy + hh / 2, LR = 150, LK = 2.6;
    const lx = lcx + 40, ly = lcy - 330;
    ctx.save();
    ctx.shadowColor = 'rgba(16,24,40,.35)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 16;
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(lx, ly, LR, 0, Math.PI * 2); ctx.fill(); ctx.shadowColor = 'transparent';
    ctx.beginPath(); ctx.arc(lx, ly, LR, 0, Math.PI * 2); ctx.clip();
    const lox = lx - cur.c[0] * LK, loy = ly - cur.c[1] * LK;
    drawReal(ctx, S, lox, loy, S.pt[0] * LK);
    HITS.forEach(h => { const b = h.box; hitBox(ctx, [lox + b[0] * LK, loy + b[1] * LK, (b[2] - b[0]) * LK, (b[3] - b[1]) * LK], { pad: 5, current: h === cur }); });
    ctx.restore();
    g.ring(lx, ly, LR, C.hitNow, 4);
    ctx.strokeStyle = C.hitNow; ctx.lineWidth = 2; ctx.setLineDash([5, 5]); ctx.beginPath(); ctx.moveTo(lcx, lcy - hh); ctx.lineTo(lx - LR * .35, ly + LR * .94); ctx.stroke(); ctx.setLineDash([]);
    ctx.restore();

    // search panel (top right of the viewer)
    const sx = vx + vw - 470, sy = vy + 96, sw = 440, sh = 168;
    ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12;
    g.box(sx, sy, sw, sh, 14, '#1d2127'); ctx.restore();
    g.box(sx + .5, sy + .5, sw - 1, sh - 1, 14, null, 'rgba(255,255,255,.1)');
    g.text('Search this sheet', sx + 24, sy + 34, font(600, 16), 'rgba(243,241,236,.8)');
    g.text('Ctrl F', sx + sw - 24, sy + 34, font(600, 13, 'mono'), 'rgba(243,241,236,.5)', 'right');
    g.box(sx + 20, sy + 60, sw - 40, 56, 10, '#111418', C.light, 2);
    icon.search(ctx, sx + 48, sy + 88, 22, C.light);
    g.text('CH-1', sx + 74, sy + 89, font(600, 24, 'mono'), '#fff');
    ctx.fillStyle = C.light; ctx.fillRect(sx + 74 + g.width('CH-1', font(600, 24, 'mono')) + 4, sy + 74, 2, 30);
    g.text(`${HITS.indexOf(cur) + 1} of ${HITS.length}`, sx + sw - 40, sy + 89, font(600, 17, 'mono'), C.hitNow, 'right');
    g.text('Enter jumps to the next one', sx + 24, sy + 144, font(500, 15), 'rgba(243,241,236,.6)');

    tag(ctx, `${HITS.length} TAGS FOUND · ONE KEYSTROKE`, 540, vy + vh - 60, { bg: C.brand, size: 17, h: 52, align: 'center', r: 26 });
    footer(ctx, n, { left: 'Exactly what is printed', next: 'Follow a tag' });
    void CW; void M;
  },
};
