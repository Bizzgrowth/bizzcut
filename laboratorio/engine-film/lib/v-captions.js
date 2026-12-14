// Narration captions for the vertical cut, drawn by main.js on top of every scene in the caption zone (V_CAPTION).
// Scenes keep their content out of that zone.
import { C, font } from './brand.js';
import { ease, prog } from './core.js';
import { LANG } from './lang.js';
import { CAPTIONS } from './captions.js';
export const V_CAPTION = { y0: 1560, y1: 1800, cy: 1676, maxW: 940 };

function lines(o, s, maxW) {
  const words = s.split(' '), n = Math.max(1, Math.ceil(o.measureText(s).width / maxW));
  for (let target = o.measureText(s).width / n; ; target *= 1.04) {
    const out = []; let cur = '';
    for (const w of words) { const tryS = cur ? cur + ' ' + w : w; if (o.measureText(tryS).width > Math.min(maxW, target * 1.06) && cur) { out.push(cur); cur = w; } else cur = tryS; }
    if (cur) out.push(cur);
    if (out.length <= n || target > maxW) return out;
  }
}
export function drawCaptions(o, t) {
  for (const [a, b, s] of CAPTIONS[LANG]) {
    const p = t < a - .15 || t > b + .55 ? 0 : t < b ? ease(prog(t, a - .15, a + .2)) : 1 - ease(prog(t, b + .15, b + .55));
    if (p <= 0) continue;
    o.save(); o.font = font(600, 46, 'display'); o.letterSpacing = '-0.4px'; o.textAlign = 'center'; o.textBaseline = 'middle';
    const L = lines(o, s, V_CAPTION.maxW), lh = 58, y0 = V_CAPTION.cy - (L.length - 1) * lh / 2, rise = (1 - p) * 16;
    // a soft paper wash behind the text keeps it readable over any scene
    const wash = o.createLinearGradient(0, V_CAPTION.y0 - 60, 0, V_CAPTION.y1);
    wash.addColorStop(0, 'rgba(247,246,243,0)'); wash.addColorStop(.35, `rgba(247,246,243,${.9 * p})`); wash.addColorStop(1, `rgba(247,246,243,${.9 * p})`);
    o.fillStyle = wash; o.fillRect(0, V_CAPTION.y0 - 60, 1080, V_CAPTION.y1 - V_CAPTION.y0 + 120);
    o.globalAlpha = p; o.fillStyle = C.ink;
    L.forEach((l, k) => o.fillText(l, 540, y0 + k * lh + rise));
    o.restore();
  }
}
