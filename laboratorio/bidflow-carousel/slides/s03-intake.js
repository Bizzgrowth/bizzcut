// 03 — Intake: the request lands in BidFlow from email and processing starts on its own.
import { C, font } from '../lib/brand.js';
import { pen, icon } from '../lib/ui.js';
import { REQ, STEPS, VERIFY } from '../lib/data.js';
import { M, CW, paper, header, headline, footer } from '../lib/kit.js';

export default {
  draw(ctx, n) {
    const g = pen(ctx);
    paper(ctx); header(ctx, n);
    headline(ctx, { eyebrow: '02 · Intake', title: 'Send the drawings.\nBidFlow takes it\nfrom there.', accent: 'BidFlow', y: 200, size: 84 });

    // the request, picked up from the inbox
    let x = M, y = 610, w = CW;
    g.card(x, y, w, 132, 14, { lift: 1 });
    g.status('processing', x + 28, y + 40, { size: 14 });
    g.text('Email · ' + REQ.received.replace('Today, ', ''), x + w - 28, y + 40, font(500, 15, 'mono'), C.ink3, 'right');
    g.text(REQ.project, x + 28, y + 88, font(700, 26), C.ink);
    g.text(REQ.client + ' · 2 PDFs · 63 sheets', x + 28, y + 116, font(500, 17), C.ink3);

    // processing card
    y = 790; const h = 880;
    g.card(x, y, w, h, 16, { lift: 1.5 });
    g.label('Processing', x + 36, y + 46, C.ink3, 14);
    g.text('Step 7 of 10', x + w - 36, y + 46, font(600, 16, 'mono'), C.brand, 'right');
    g.bar(x + 36, y + 76, w - 72, 8, .66);
    const active = 6;
    STEPS.forEach((s, i) => {
      const ry = y + 140 + i * 56, done = i < active, now = i === active;
      if (now) g.box(x + 18, ry - 25, w - 36, 50, 10, C.tint);
      if (done) { g.dot(x + 52, ry, 13, C.ok); g.check(x + 52, ry, 13, '#fff'); }
      else if (now) { g.ring(x + 52, ry, 12, C.track, 3); g.ring(x + 52, ry, 12, C.brand, 3, -Math.PI / 2, .3); }
      else g.ring(x + 52, ry, 12, C.lineS, 2);
      g.text(s, x + 84, ry + 1, font(now ? 700 : 500, 21), done ? C.ink2 : now ? C.ink : C.ink4);
      if (done) g.text('✓', x + w - 40, ry + 1, font(600, 16, 'mono'), C.ok, 'right');
      if (now) g.text('working…', x + w - 40, ry + 1, font(600, 15, 'mono'), C.brand, 'right');
    });
    // live counters
    const cy = y + h - 104;
    g.line(x + 36, cy - 40, x + w - 36, cy - 40, C.line);
    [['63', 'Sheets read'], [String(VERIFY.lines), 'Scope lines'], [String(VERIFY.doors), 'Doors'], [String(VERIFY.codes), 'Material codes']].forEach(([v, l], i) => {
      const cx = x + 36 + i * ((w - 72) / 4);
      g.text(v, cx, cy + 6, font(700, 44, 'display'), C.ink, 'left', -1);
      g.text(l.toUpperCase(), cx, cy + 46, font(600, 12, 'mono'), C.ink3, 'left', 1.2);
    });
    icon.inbox(ctx, M + 14, 1730, 22, C.brand);
    g.text('Email it in or upload it. Nobody has to start it.', M + 40, 1731, font(500, 21), C.ink2);
    footer(ctx, n, { left: 'Inbox → processing', next: 'How it reads' });
  },
};
