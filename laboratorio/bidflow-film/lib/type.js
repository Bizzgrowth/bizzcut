// Film typography: headlines that rise out of a mask line, eyebrows, and the act lower-third.
import { C, F, font } from './brand.js';
import { clamp, ease, prog } from './core.js';

// headline: p in/out 0..1..2 (0→1 rises in, 1→2 leaves upward). lines split on '\n'
export function headline(ctx, s, x, y, p, { size = 64, color = C.ink, align = 'left', fam = 'display', weight = 700, lh = 1.12, stagger = .12, spacing = -.02, accent = null } = {}) {
  if (p <= 0 || p >= 2) return;
  const lines = s.split('\n'), f = `${weight} ${size}px ${F[fam]}`;
  ctx.save(); ctx.font = f; ctx.textAlign = align; ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = spacing * size + 'px';
  // leaving lines also fade, so no sliver of a glyph lingers at the mask edge
  if (p > 1) ctx.globalAlpha *= 1 - ease(clamp((p - 1) * 1.15));
  lines.forEach((line, i) => {
    const q = p <= 1 ? ease(clamp(p * (1 + stagger * (lines.length - 1)) - i * stagger)) : 1 + ease(clamp((p - 1) * (1 + stagger * (lines.length - 1)) - i * stagger));
    const ly = y + i * size * lh, w = ctx.measureText(line).width + size, x0 = align === 'center' ? x - w / 2 : align === 'right' ? x - w + size / 2 : x - size / 2;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, ly - size * 1.05, w, size * 1.38); ctx.clip();
    const off = q <= 1 ? (1 - q) * size * 1.25 : -(q - 1) * size * 1.25;
    if (accent && line.includes(accent)) {
      // colour one phrase in brand blue
      const [a, b] = line.split(accent), wa = ctx.measureText(a).width, wb = ctx.measureText(accent).width, wl = ctx.measureText(line).width;
      const sx = align === 'center' ? x - wl / 2 : align === 'right' ? x - wl : x;
      ctx.textAlign = 'left';
      ctx.fillStyle = color; ctx.fillText(a, sx, ly + off);
      ctx.fillStyle = C.brand; ctx.fillText(accent, sx + wa, ly + off);
      ctx.fillStyle = color; ctx.fillText(b, sx + wa + wb, ly + off);
      ctx.textAlign = align;
    } else { ctx.fillStyle = color; ctx.fillText(line, x, ly + off); }
    ctx.restore();
  });
  ctx.restore();
}

// in/out progress for a headline shown from a to b (in over din, out over dout)
export const showing = (t, a, b, din = .9, dout = .6) => t < b - dout ? prog(t, a, a + din) : 1 + prog(t, b - dout, b);

export function eyebrow(ctx, s, x, y, p, { color = C.brand, size = 15, align = 'left' } = {}) {
  if (p <= 0 || p >= 2) return;
  const a = p <= 1 ? ease(p) : 1 - ease(p - 1);
  ctx.save(); ctx.globalAlpha *= a; ctx.font = font(600, size, 'mono'); ctx.fillStyle = color; ctx.textAlign = align; ctx.textBaseline = 'middle';
  ctx.letterSpacing = size * .22 + 'px';
  const tx = x + (align === 'left' ? (1 - a) * -12 : 0);
  ctx.fillText(s.toUpperCase(), tx, y);
  // short rule before the label
  if (align === 'left') { ctx.fillRect(x - 46, y - 1, 30 * a, 2); }
  ctx.restore();
}

// lower-third caption in a brand-blue pill, readable over both paper and the dark viewer. p as in showing()
export function caption(ctx, s, p, { y = 1000, size = 28, x = 960 } = {}) {
  if (p <= 0 || p >= 2) return;
  const a = p <= 1 ? ease(p) : Math.pow(1 - ease(p - 1), 2), f = font(600, size, 'display');
  ctx.save(); ctx.font = f; ctx.letterSpacing = -.01 * size + 'px';
  const w = ctx.measureText(s).width + size * 2.4, h = size * 2.3;
  ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * 20);
  ctx.shadowColor = `rgba(16,24,40,${.32 * a})`; ctx.shadowBlur = 36; ctx.shadowOffsetY = 12;
  ctx.fillStyle = C.brand; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, h / 2); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, x, y + 1);
  ctx.restore();
}

// act marker in the corner: "03 — READING THE DRAWINGS"
export function chapter(ctx, n, s, p, { dark = false } = {}) {
  if (p <= 0 || p >= 2) return;
  const a = p <= 1 ? ease(p) : 1 - ease(p - 1);
  ctx.save(); ctx.globalAlpha *= a * .9; ctx.font = font(600, 13, 'mono'); ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.letterSpacing = '2.6px';
  ctx.fillStyle = dark ? 'rgba(255,255,255,.7)' : C.ink3; ctx.fillText(String(n).padStart(2, '0'), 64, 58);
  ctx.fillStyle = dark ? '#fff' : C.ink; ctx.fillText(s.toUpperCase(), 104, 58);
  ctx.fillStyle = dark ? 'rgba(255,255,255,.5)' : C.lineS; ctx.fillRect(92, 51, 1, 14);
  ctx.restore();
}
