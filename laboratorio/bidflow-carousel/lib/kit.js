// The carousel's page system: 1080×1920 (9:16) slides drawn at 2×, one grid, one type scale, one footer.
// Paper + drafting grid like the films; real sheets; brand blue for what BidFlow found.
import { C, F, font, logoMark, logoType } from './brand.js';
import { hash } from './core.js';
import { pen } from './ui.js';
import { drawReal } from './real.js';

export const W = 1080, H = 1920, DPR = 2, M = 84, N = 10;
export const CW = W - M * 2;                                   // content width

// the 12 px/pt macro of ID-105 (office elevation 3, walnut panels W-2)
export const MACRO = { src: 'assets/macro/cover.jpg', clip: [407.545, 826.211, 887.545, 1306.211] };
const macro = new Image(); macro.src = MACRO.src;
export const macroReady = macro.decode().catch(() => {});
export const macroImg = () => macro;

// ── background ─────────────────────────────────────────────────────────────
export function paper(ctx, { color = C.paper, grid = 1, ox = 0 } = {}) {
  ctx.fillStyle = color; ctx.fillRect(0, 0, W, H);
  if (grid <= 0) return;
  const step = 36;
  ctx.save(); ctx.globalAlpha = grid;
  ctx.strokeStyle = 'rgba(27,77,143,.055)'; ctx.lineWidth = .75; ctx.beginPath();
  for (let x = -ox % step; x <= W; x += step) { ctx.moveTo(x, 0); ctx.lineTo(x, H); }
  for (let y = 0; y <= H; y += step) { ctx.moveTo(0, y); ctx.lineTo(W, y); }
  ctx.stroke();
  ctx.strokeStyle = 'rgba(27,77,143,.075)'; ctx.beginPath();
  for (let x = -ox % (step * 5); x <= W; x += step * 5) { ctx.moveTo(x, 0); ctx.lineTo(x, H); }
  for (let y = 0; y <= H; y += step * 5) { ctx.moveTo(0, y); ctx.lineTo(W, y); }
  ctx.stroke(); ctx.restore();
}

// ── header: logo left, page count right ───────────────────────────────────
export function header(ctx, n, { dark = false, logo = true } = {}) {
  const g = pen(ctx);
  if (logo) { logoMark(ctx, M, 50, 30, [1, 1, 1], { dark }); logoType(ctx, M + 40, 57, 18, { dark }); }
  const f = font(600, 14, 'mono');
  g.text(String(n).padStart(2, '0'), W - M - 44, 66, f, dark ? '#fff' : C.ink, 'right', 1.5);
  g.text(`/ ${N}`, W - M, 66, f, dark ? 'rgba(255,255,255,.55)' : C.ink4, 'right', 1.5);
}

// ── headline block: eyebrow (mono, numbered) + display title; accent = phrase in brand blue ──
export function headline(ctx, { eyebrow, title, accent = null, y = 168, size = 66, color = C.ink, accentColor = C.brand, fam = 'display', weight = 700, lh = 1.08, x = M, align = 'left' }) {
  const g = pen(ctx);
  if (eyebrow) {
    ctx.fillStyle = accentColor; ctx.fillRect(x, y - 1, 22, 2);
    g.text(eyebrow.toUpperCase(), x + 34, y, font(600, 15, 'mono'), accentColor, 'left', 2.6);
  }
  const lines = title.split('\n'), f = `${weight} ${size}px ${F[fam]}`;
  ctx.font = f; ctx.letterSpacing = (-.025 * size) + 'px'; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
  let by = y + (eyebrow ? 30 : 0) + size * .92;
  for (const line of lines) {
    const w = ctx.measureText(line).width, x0 = align === 'center' ? x - w / 2 : x;
    if (accent && line.includes(accent)) {
      const [a, b] = line.split(accent), wa = ctx.measureText(a).width, wb = ctx.measureText(accent).width;
      ctx.fillStyle = color; ctx.fillText(a, x0, by);
      ctx.fillStyle = accentColor; ctx.fillText(accent, x0 + wa, by);
      ctx.fillStyle = color; ctx.fillText(b, x0 + wa + wb, by);
    } else { ctx.fillStyle = color; ctx.fillText(line, x0, by); }
    by += size * lh;
  }
  ctx.letterSpacing = '0px';
  return by - size * lh + size * .3;                           // a little under the last baseline
}

// paragraph, wrapped; returns the y under it
export function para(ctx, s, x, y, maxW, { size = 24, color = C.ink2, weight = 500, lh = 1.42, fam = 'body' } = {}) {
  const f = font(weight, size, fam); ctx.font = f; ctx.letterSpacing = '0px';
  let line = '', yy = y;
  const flush = () => { ctx.fillStyle = color; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.fillText(line, x, yy); yy += size * lh; line = ''; };
  for (const w of s.split(' ')) {
    const t = line ? line + ' ' + w : w;
    if (ctx.measureText(t).width > maxW && line) { flush(); line = w; } else line = t;
  }
  if (line) flush();
  return yy;
}

// ── footer: hairline across the strip, a caption left, what's next right ──
export function footer(ctx, n, { left = '', next = '', dark = false } = {}) {
  const g = pen(ctx), y = H - 66, ink = dark ? 'rgba(255,255,255,.62)' : C.ink3;
  ctx.fillStyle = dark ? 'rgba(255,255,255,.18)' : C.lineS; ctx.fillRect(M, y - 26, CW, 1);
  // progress ticks
  for (let k = 0; k < N; k++) {
    const on = k < n;
    ctx.fillStyle = on ? (dark ? '#fff' : C.brand) : (dark ? 'rgba(255,255,255,.25)' : C.lineS);
    ctx.fillRect(M + k * 14, y - 30, 8, on && k === n - 1 ? 9 : 3);
  }
  if (left) g.text(left.toUpperCase(), M, y + 6, font(600, 12.5, 'mono'), ink, 'left', 1.6);
  if (next) {
    const f = font(600, 15, 'body'), w = g.width(next, f);
    g.text(next, W - M - 30, y + 6, f, dark ? '#fff' : C.ink, 'right');
    arrow(ctx, W - M - 10, y + 6, dark ? '#fff' : C.brand);
    void w;
  }
}
export function arrow(ctx, x, y, color, s = 16) {
  ctx.save(); ctx.strokeStyle = color; ctx.lineWidth = 2; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(x - s * .9, y); ctx.lineTo(x + s * .1, y); ctx.moveTo(x - s * .32, y - s * .42); ctx.lineTo(x + s * .1, y); ctx.lineTo(x - s * .32, y + s * .42); ctx.stroke();
  ctx.restore();
}

// ── sheets ─────────────────────────────────────────────────────────────────
// a crop of a real sheet: pt box [x0,y0,x1,y1] drawn into (x, y) at width w. Returns a pt → px mapper.
export function crop(ctx, s, [x0, y0, x1, y1], x, y, w, { r = 0, frame = true, shadow = 1 } = {}) {
  const k = w / (x1 - x0), h = (y1 - y0) * k;
  if (shadow > 0) {
    ctx.save();
    ctx.shadowColor = `rgba(20,22,26,${.07 * shadow})`; ctx.shadowBlur = 3; ctx.shadowOffsetY = 1;
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fill();
    ctx.shadowColor = `rgba(20,22,26,${.16 * shadow})`; ctx.shadowBlur = 50; ctx.shadowOffsetY = 22;
    ctx.fill(); ctx.restore();
  }
  ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.clip();
  ctx.fillStyle = '#fff'; ctx.fillRect(x, y, w, h);
  drawReal(ctx, s, x - x0 * k, y - y0 * k, s.pt[0] * k);
  ctx.restore();
  if (frame) { ctx.strokeStyle = 'rgba(20,22,26,.12)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.roundRect(x + .5, y + .5, w - 1, h - 1, r); ctx.stroke(); }
  return { k, h, p: (px, py) => [x + (px - x0) * k, y + (py - y0) * k], r: ([a, b, c, d]) => [x + (a - x0) * k, y + (b - y0) * k, (c - a) * k, (d - b) * k] };
}
// a whole sheet lying on the paper (optionally rotated about its centre)
export function sheetOnPaper(ctx, s, cx, cy, w, { rot = 0, lift = 1, thumb = false } = {}) {
  const h = w * s.pt[1] / s.pt[0];
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot);
  ctx.shadowColor = `rgba(20,22,26,${.08 * lift})`; ctx.shadowBlur = 2; ctx.shadowOffsetY = 1;
  ctx.fillStyle = '#fff'; ctx.fillRect(-w / 2, -h / 2, w, h);
  ctx.shadowColor = `rgba(20,22,26,${.14 * lift})`; ctx.shadowBlur = 28 * lift; ctx.shadowOffsetY = 12 * lift;
  ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
  drawReal(ctx, s, -w / 2, -h / 2, w, { thumb });
  ctx.strokeStyle = 'rgba(20,22,26,.1)'; ctx.lineWidth = 1; ctx.strokeRect(-w / 2 + .5, -h / 2 + .5, w - 1, h - 1);
  ctx.restore();
}
// any image as a sheet on the paper (thumbnails of the base-building set)
export function imageOnPaper(ctx, im, cx, cy, w, { rot = 0, lift = 1 } = {}) {
  if (!im) return;
  const h = w * im.height / im.width;
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot);
  ctx.shadowColor = `rgba(20,22,26,${.14 * lift})`; ctx.shadowBlur = 28 * lift; ctx.shadowOffsetY = 12 * lift;
  ctx.fillStyle = '#fff'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
  ctx.drawImage(im, -w / 2, -h / 2, w, h);
  ctx.strokeStyle = 'rgba(20,22,26,.1)'; ctx.lineWidth = 1; ctx.strokeRect(-w / 2 + .5, -h / 2 + .5, w - 1, h - 1);
  ctx.restore();
}

// ── annotation marks (what BidFlow found) ──────────────────────────────────
// detection frame: hairline box with corner brackets
export function detect(ctx, [x, y, w, h], { color = C.brand, pad = 5, fill = 'rgba(27,77,143,.08)', lw = 1.6, tick = 7 } = {}) {
  x -= pad; y -= pad; w += pad * 2; h += pad * 2;
  ctx.save();
  if (fill) { ctx.fillStyle = fill; ctx.fillRect(x, y, w, h); }
  ctx.strokeStyle = color; ctx.globalAlpha *= .55; ctx.lineWidth = 1; ctx.strokeRect(x + .5, y + .5, w - 1, h - 1); ctx.globalAlpha /= .55;
  ctx.lineWidth = lw; ctx.lineCap = 'square'; ctx.beginPath();
  const t = Math.min(tick, w / 2.5, h / 2.5);
  [[x, y, 1, 1], [x + w, y, -1, 1], [x, y + h, 1, -1], [x + w, y + h, -1, -1]].forEach(([cx, cy, sx, sy]) => { ctx.moveTo(cx + sx * t, cy); ctx.lineTo(cx, cy); ctx.lineTo(cx, cy + sy * t); });
  ctx.stroke(); ctx.restore();
}
// small label tag (mono) with a fill; returns its width
export function tag(ctx, s, x, y, { fg = '#fff', bg = C.brand, size = 12, align = 'left', h = null, w: weight = 600, r = 4 } = {}) {
  const g = pen(ctx), f = font(weight, size, 'mono'), tw = g.width(s, f, .4) + size * 1.2, th = h ?? size * 1.9;
  const x0 = align === 'right' ? x - tw : align === 'center' ? x - tw / 2 : x;
  g.box(x0, y - th / 2, tw, th, r, bg);
  g.text(s, x0 + size * .6, y + .5, f, fg, 'left', .4);
  return tw;
}
// drafting leader: elbow line with a dot at the start
export function leader(ctx, [x0, y0], [x1, y1], { color = C.brand, lw = 1.4, elbow = 'h', dot = 3.2 } = {}) {
  ctx.save(); ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = lw;
  ctx.beginPath(); ctx.moveTo(x0, y0);
  if (elbow === 'h') ctx.lineTo(x1, y0); else if (elbow === 'v') ctx.lineTo(x0, y1);
  ctx.lineTo(x1, y1); ctx.stroke();
  if (dot) { ctx.beginPath(); ctx.arc(x0, y0, dot, 0, Math.PI * 2); ctx.fill(); }
  ctx.restore();
}

// ── finishing: very light paper grain on device pixels ─────────────────────
let grain = null;
export function finish(ctx, n) {
  if (!grain) {
    grain = Object.assign(document.createElement('canvas'), { width: 384, height: 384 });
    const g = grain.getContext('2d'), d = g.createImageData(384, 384);
    for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (hash(i * .37 + 3.1) - .5) * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
    g.putImageData(d, 0, 0);
  }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalAlpha = .028; ctx.globalCompositeOperation = 'overlay';
  ctx.translate((n * 97) % 384, (n * 61) % 384);
  ctx.fillStyle = ctx.createPattern(grain, 'repeat'); ctx.fillRect(-384, -384, W * DPR + 768, H * DPR + 768);
  ctx.restore();
}
