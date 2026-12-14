// Drawing primitives for the BidFlow interface, bound to a 2D context: pen(ctx).text(...)
import { C, F, font } from './brand.js';
import { clamp, lerp, TAU } from './core.js';

export function pen(ctx) {
  // icon callbacks may be icon.* (ctx first) or (x, y, s, c) closures
  const callIcon = (fn, x, y, s, c) => fn.length >= 5 ? fn(ctx, x, y, s, c) : fn(x, y, s, c);
  const g = {
    ctx,
    alpha(a, fn) {
      if (a <= 0.001) return;
      const prev = ctx.globalAlpha; ctx.globalAlpha = prev * Math.min(1, a); fn(); ctx.globalAlpha = prev;
    },
    save(fn) { ctx.save(); fn(); ctx.restore(); },
    // translate/scale/rotate around a point, then fn
    at(x, y, fn, { s = 1, r = 0, a = 1 } = {}) {
      if (a <= 0.001) return;
      ctx.save(); ctx.translate(x, y); if (r) ctx.rotate(r); if (s !== 1) ctx.scale(s, s);
      ctx.globalAlpha *= Math.min(1, a); fn(); ctx.restore();
    },
    clip(x, y, w, h, fn, r = 0) { ctx.save(); ctx.beginPath(); r ? ctx.roundRect(x, y, w, h, r) : ctx.rect(x, y, w, h); ctx.clip(); fn(); ctx.restore(); },

    text(s, x, y, f, color, align = 'left', spacing = 0, base = 'middle') {
      ctx.font = f; ctx.fillStyle = color; ctx.textAlign = align; ctx.textBaseline = base;
      ctx.letterSpacing = spacing + 'px'; ctx.fillText(s, x, y); ctx.letterSpacing = '0px';
    },
    width(s, f, spacing = 0) { ctx.font = f; ctx.letterSpacing = spacing + 'px'; const w = ctx.measureText(s).width; ctx.letterSpacing = '0px'; return w; },
    // eyebrow label: mono caps with tracking
    label(s, x, y, color = C.ink3, size = 13, align = 'left', w = 600) { g.text(s.toUpperCase(), x, y, font(w, size, 'mono'), color, align, size * .12); },
    // text that rises out of a mask line
    rise(s, x, y, f, color, p, align = 'left', spacing = 0, dist = null) {
      if (p <= 0) return;
      ctx.font = f; const m = ctx.measureText('Hg'), h = (m.actualBoundingBoxAscent + m.actualBoundingBoxDescent) * 1.35;
      const d = dist ?? h, w = g.width(s, f, spacing) + 40;
      const x0 = align === 'center' ? x - w / 2 : align === 'right' ? x - w + 20 : x - 20;
      ctx.save(); ctx.beginPath(); ctx.rect(x0, y - h * .75, w, h * 1.5); ctx.clip();
      g.text(s, x, y + (1 - p) * d, f, color, align, spacing);
      ctx.restore();
    },
    // wrapped paragraph with **bold** runs. Returns height. shown = words visible
    rich(s, x, y, maxW, size, color, { shown = Infinity, lh = 1.5, weight = 500, boldColor = null, fam = 'body' } = {}) {
      let cx = x, cy = y, bold = false, n = 0;
      for (let word of s.split(' ')) {
        if (word === '\n') { cx = x; cy += size * lh; continue; }
        if (word.startsWith('**')) { bold = true; word = word.slice(2); }
        const closes = word.endsWith('**'); if (closes) word = word.slice(0, -2);
        const f = font(bold ? 700 : weight, size, fam), w = g.width(word, f);
        if (cx + w > x + maxW && cx > x) { cx = x; cy += size * lh; }
        if (n++ < shown) g.text(word, cx, cy, f, bold && boldColor ? boldColor : color);
        cx += w + size * .28;
        if (closes) bold = false;
      }
      return cy - y + size * lh;
    },
    wordsIn: s => s.split(' ').length,

    box(x, y, w, h, r, fill, stroke, lw = 1) {
      ctx.beginPath(); ctx.roundRect(x, y, w, h, r);
      if (fill) { ctx.fillStyle = fill; ctx.fill(); }
      if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); }
    },
    // product card: white, hairline, soft layered shadow (globals.css --shadow-*)
    card(x, y, w, h, r = 8, { lift = 1, fill = C.card, stroke = C.line } = {}) {
      ctx.save();
      ctx.shadowColor = `rgba(20,22,26,${.06 * lift})`; ctx.shadowBlur = 3; ctx.shadowOffsetY = 1;
      g.box(x, y, w, h, r, fill);
      ctx.shadowColor = `rgba(20,22,26,${.16 * lift})`; ctx.shadowBlur = 44 * lift; ctx.shadowOffsetY = 18 * lift;
      g.box(x, y, w, h, r, fill);
      ctx.restore();
      if (stroke) g.box(x + .5, y + .5, w - 1, h - 1, r, null, stroke, 1);
    },
    line(x1, y1, x2, y2, color = C.line, lw = 1, q = 1) {
      ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(lerp(x1, x2, q), lerp(y1, y2, q)); ctx.stroke();
    },
    dot(x, y, r, color) { ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); },
    ring(x, y, r, color, lw = 2, a0 = -Math.PI / 2, q = 1) { ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.beginPath(); ctx.arc(x, y, r, a0, a0 + TAU * q); ctx.stroke(); },

    // status pill; returns width. align right anchors right edge
    pill(s, x, y, fg, bg, { align = 'left', size = 12, h = null, mono = false, w: weight = 600, dot = false, border = null } = {}) {
      const f = font(weight, size, mono ? 'mono' : 'body'), ph = h ?? size * 2, pad = size * .9;
      const w = g.width(s, f) + pad * 2 + (dot ? size * .9 : 0), x0 = align === 'right' ? x - w : align === 'center' ? x - w / 2 : x;
      g.box(x0, y - ph / 2, w, ph, ph / 2, bg, border, 1);
      if (dot) g.dot(x0 + pad + size * .25, y, size * .25, fg);
      g.text(s, x0 + pad + (dot ? size * .9 : 0), y + .5, f, fg);
      return w;
    },
    // status styles from the inbox
    status(kind, x, y, opts = {}) {
      const S = {
        done: ['Done', C.ok, C.okT], review: ['Needs review', C.amber, C.amberT], processing: ['Processing', C.blue, C.blueT],
        pending: ['Pending', C.slate, C.slateT], error: ['Error', C.clay, C.clayT], choose: ['Choose scope', C.violet, C.violetT],
        verified: ['Verified', C.ok, C.okT], notchecked: ['Not checked', C.slate, C.slateT], ready: ['SOW ready', C.ok, C.okT],
      }[kind];
      return g.pill(opts.label ?? S[0], x, y, S[1], S[2], { dot: true, ...opts });
    },
    button(s, x, y, w, h, { primary = false, ghost = false, size = 14, pressed = 0, icon = null, color = C.brand } = {}) {
      const f = font(600, size, 'body');
      ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(1 - pressed * .04, 1 - pressed * .04); ctx.translate(-x - w / 2, -y - h / 2);
      if (primary) { g.box(x, y, w, h, 6, color); }
      else g.box(x, y, w, h, 6, ghost ? null : C.card, ghost ? null : C.lineS, 1);
      const tw = g.width(s, f) + (icon ? size * 1.5 : 0);
      if (icon) callIcon(icon, x + w / 2 - tw / 2 + size * .5, y + h / 2, size, primary ? '#fff' : color);
      g.text(s, x + w / 2 + (icon ? size * .75 : 0), y + h / 2 + .5, f, primary ? '#fff' : C.ink, 'center');
      ctx.restore();
    },
    // text input with caret and placeholder
    input(x, y, w, h, value, placeholder, { focus = false, caret = false, size = 14, icon = null, mono = false } = {}) {
      g.box(x, y, w, h, 6, C.card, focus ? C.brand : C.lineS, focus ? 1.5 : 1);
      if (focus) { ctx.save(); ctx.globalAlpha *= .18; g.box(x - 3, y - 3, w + 6, h + 6, 8, null, C.brand, 3); ctx.restore(); }
      const tx = x + (icon ? size * 2.4 : size * .9), f = font(500, size, mono ? 'mono' : 'body');
      if (icon) callIcon(icon, x + size * 1.2, y + h / 2, size, C.ink3);
      g.text(value || placeholder, tx, y + h / 2 + .5, f, value ? C.ink : C.ink4);
      if (caret) { ctx.fillStyle = C.brand; ctx.fillRect(tx + (value ? g.width(value, f) : 0) + 1, y + h * .25, 1.5, h * .5); }
    },
    checkbox(x, y, s, on, color = C.brand) {
      g.box(x, y, s, s, 3, on ? color : C.card, on ? color : C.lineS, 1);
      if (on) g.check(x + s / 2, y + s / 2, s * .55, '#fff', on === true ? 1 : on);
    },
    check(x, y, s, color, q = 1) {
      ctx.strokeStyle = color; ctx.lineWidth = s * .2; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      const a = clamp(q / .4), b = clamp((q - .4) / .6);
      ctx.beginPath(); ctx.moveTo(x - s * .45, y); ctx.lineTo(lerp(x - s * .45, x - s * .1, a), lerp(y, y + s * .35, a));
      if (b > 0) ctx.lineTo(lerp(x - s * .1, x + s * .5, b), lerp(y + s * .35, y - s * .35, b));
      ctx.stroke(); ctx.lineCap = 'butt';
    },
    // progress track
    bar(x, y, w, h, q, color = C.brand, track = C.track) {
      g.box(x, y, w, h, h / 2, track);
      if (q > 0) g.box(x, y, Math.max(h, w * clamp(q)), h, h / 2, color);
    },
    kbd(s, x, y, size = 11) {
      const f = font(600, size, 'mono'), w = g.width(s, f) + size * 1.1;
      g.box(x, y - size, w, size * 2, 4, C.paper, C.lineS, 1); g.text(s, x + w / 2, y + .5, f, C.ink2, 'center'); return w;
    },
    cursor(x, y, s = 1, press = 0) {
      ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 - .12 * press), s * (1 - .12 * press));
      ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 3;
      ctx.beginPath(); [[0, 0], [0, 21], [5.6, 16], [9.6, 25], [13.4, 23.3], [9.6, 14.6], [16.6, 14.6]].forEach(([px, py]) => ctx.lineTo(px, py)); ctx.closePath();
      ctx.fillStyle = C.ink; ctx.fill(); ctx.shadowColor = 'transparent';
      ctx.strokeStyle = '#fff'; ctx.lineWidth = 1.8; ctx.lineJoin = 'round'; ctx.stroke();
      ctx.restore();
    },
    ripple(x, y, p, color = C.brand, r = 34) {
      if (p <= 0 || p >= 1) return;
      ctx.save(); ctx.globalAlpha *= (1 - p) * .9; g.ring(x, y, 6 + p * r, color, 2.5); ctx.restore();
    },
  };
  return g;
}

// ── line icons (centered at x, y, size s) ──────────────────────────────────
export const icon = {
  mail(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.roundRect(x - s * .5, y - s * .36, s, s * .72, s * .08); ctx.moveTo(x - s * .5, y - s * .3); ctx.lineTo(x, y + s * .05); ctx.lineTo(x + s * .5, y - s * .3); ctx.stroke(); },
  upload(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x, y + s * .2); ctx.lineTo(x, y - s * .38); ctx.moveTo(x - s * .22, y - s * .16); ctx.lineTo(x, y - s * .38); ctx.lineTo(x + s * .22, y - s * .16); ctx.moveTo(x - s * .45, y + s * .1); ctx.lineTo(x - s * .45, y + s * .42); ctx.lineTo(x + s * .45, y + s * .42); ctx.lineTo(x + s * .45, y + s * .1); ctx.stroke(); },
  search(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.arc(x - s * .08, y - s * .08, s * .3, 0, TAU); ctx.moveTo(x + s * .14, y + s * .14); ctx.lineTo(x + s * .42, y + s * .42); ctx.stroke(); },
  file(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .32, y - s * .45); ctx.lineTo(x + s * .12, y - s * .45); ctx.lineTo(x + s * .34, y - s * .23); ctx.lineTo(x + s * .34, y + s * .45); ctx.lineTo(x - s * .32, y + s * .45); ctx.closePath(); ctx.stroke(); },
  filter(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .45, y - s * .35); ctx.lineTo(x + s * .45, y - s * .35); ctx.lineTo(x + s * .1, y + s * .05); ctx.lineTo(x + s * .1, y + s * .4); ctx.lineTo(x - s * .1, y + s * .3); ctx.lineTo(x - s * .1, y + s * .05); ctx.closePath(); ctx.stroke(); },
  chevron(ctx, x, y, s, c, dir = 'down') { stroke(ctx, c, s); ctx.save(); ctx.translate(x, y); ctx.rotate({ down: 0, right: -Math.PI / 2, left: Math.PI / 2, up: Math.PI }[dir]); ctx.beginPath(); ctx.moveTo(-s * .25, -s * .1); ctx.lineTo(0, s * .15); ctx.lineTo(s * .25, -s * .1); ctx.stroke(); ctx.restore(); },
  layers(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x, y - s * .4); ctx.lineTo(x + s * .45, y - s * .15); ctx.lineTo(x, y + s * .1); ctx.lineTo(x - s * .45, y - s * .15); ctx.closePath(); ctx.moveTo(x - s * .45, y + s * .1); ctx.lineTo(x, y + s * .35); ctx.lineTo(x + s * .45, y + s * .1); ctx.stroke(); },
  spark(ctx, x, y, s, c) { ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(x, y - s * .5); ctx.quadraticCurveTo(x + s * .08, y - s * .08, x + s * .5, y); ctx.quadraticCurveTo(x + s * .08, y + s * .08, x, y + s * .5); ctx.quadraticCurveTo(x - s * .08, y + s * .08, x - s * .5, y); ctx.quadraticCurveTo(x - s * .08, y - s * .08, x, y - s * .5); ctx.fill(); },
  grid(ctx, x, y, s, c) { stroke(ctx, c, s); for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { ctx.beginPath(); ctx.roundRect(x - s * .42 + i * s * .48, y - s * .42 + j * s * .48, s * .36, s * .36, s * .06); ctx.stroke(); } },
  inbox(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .45, y + s * .05); ctx.lineTo(x - s * .3, y - s * .38); ctx.lineTo(x + s * .3, y - s * .38); ctx.lineTo(x + s * .45, y + s * .05); ctx.lineTo(x + s * .45, y + s * .4); ctx.lineTo(x - s * .45, y + s * .4); ctx.closePath(); ctx.moveTo(x - s * .45, y + s * .05); ctx.lineTo(x - s * .15, y + s * .05); ctx.lineTo(x - s * .08, y + s * .17); ctx.lineTo(x + s * .08, y + s * .17); ctx.lineTo(x + s * .15, y + s * .05); ctx.lineTo(x + s * .45, y + s * .05); ctx.stroke(); },
  chart(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .45, y + s * .42); ctx.lineTo(x + s * .45, y + s * .42); [[-.28, .2], [0, -.05], [.28, -.35]].forEach(([dx, top]) => { ctx.moveTo(x + dx * s, y + s * .42); ctx.lineTo(x + dx * s, y + top * s); }); ctx.stroke(); },
  gear(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.arc(x, y, s * .16, 0, TAU); ctx.stroke(); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * s * .3, y + Math.sin(a) * s * .3); ctx.lineTo(x + Math.cos(a) * s * .44, y + Math.sin(a) * s * .44); ctx.stroke(); } ctx.beginPath(); ctx.arc(x, y, s * .3, 0, TAU); ctx.stroke(); },
  user(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.arc(x, y - s * .15, s * .2, 0, TAU); ctx.moveTo(x - s * .38, y + s * .42); ctx.quadraticCurveTo(x - s * .35, y + s * .08, x, y + s * .08); ctx.quadraticCurveTo(x + s * .35, y + s * .08, x + s * .38, y + s * .42); ctx.stroke(); },
  lock(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.roundRect(x - s * .34, y - s * .05, s * .68, s * .48, s * .08); ctx.moveTo(x - s * .2, y - s * .05); ctx.lineTo(x - s * .2, y - s * .2); ctx.arc(x, y - s * .2, s * .2, Math.PI, 0); ctx.lineTo(x + s * .2, y - s * .05); ctx.stroke(); },
  eye(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .48, y); ctx.quadraticCurveTo(x, y - s * .5, x + s * .48, y); ctx.quadraticCurveTo(x, y + s * .5, x - s * .48, y); ctx.stroke(); ctx.beginPath(); ctx.arc(x, y, s * .14, 0, TAU); ctx.stroke(); },
  arrowUR(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .3, y + s * .3); ctx.lineTo(x + s * .3, y - s * .3); ctx.moveTo(x - s * .1, y - s * .3); ctx.lineTo(x + s * .3, y - s * .3); ctx.lineTo(x + s * .3, y + s * .1); ctx.stroke(); },
  send(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x, y + s * .38); ctx.lineTo(x, y - s * .36); ctx.moveTo(x - s * .26, y - s * .1); ctx.lineTo(x, y - s * .38); ctx.lineTo(x + s * .26, y - s * .1); ctx.stroke(); },
  plus(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .35, y); ctx.lineTo(x + s * .35, y); ctx.moveTo(x, y - s * .35); ctx.lineTo(x, y + s * .35); ctx.stroke(); },
  minus(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .35, y); ctx.lineTo(x + s * .35, y); ctx.stroke(); },
  close(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .3, y - s * .3); ctx.lineTo(x + s * .3, y + s * .3); ctx.moveTo(x + s * .3, y - s * .3); ctx.lineTo(x - s * .3, y + s * .3); ctx.stroke(); },
  sort(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .4, y - s * .3); ctx.lineTo(x + s * .4, y - s * .3); ctx.moveTo(x - s * .4, y); ctx.lineTo(x + s * .2, y); ctx.moveTo(x - s * .4, y + s * .3); ctx.lineTo(x, y + s * .3); ctx.stroke(); },
  drive(ctx, x, y, s, c) { stroke(ctx, c, s); ctx.beginPath(); ctx.moveTo(x - s * .15, y - s * .4); ctx.lineTo(x + s * .15, y - s * .4); ctx.lineTo(x + s * .48, y + s * .18); ctx.lineTo(x + s * .32, y + s * .42); ctx.lineTo(x - s * .32, y + s * .42); ctx.lineTo(x - s * .48, y + s * .18); ctx.closePath(); ctx.stroke(); },
  xls(ctx, x, y, s, c) { ctx.fillStyle = c; ctx.beginPath(); ctx.roundRect(x - s * .45, y - s * .45, s * .9, s * .9, s * .14); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = s * .13; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x - s * .18, y - s * .2); ctx.lineTo(x + s * .18, y + s * .2); ctx.moveTo(x + s * .18, y - s * .2); ctx.lineTo(x - s * .18, y + s * .2); ctx.stroke(); ctx.lineCap = 'butt'; },
};
function stroke(ctx, c, s) { ctx.strokeStyle = c; ctx.lineWidth = Math.max(1.2, s * .09); ctx.lineCap = 'round'; ctx.lineJoin = 'round'; }
