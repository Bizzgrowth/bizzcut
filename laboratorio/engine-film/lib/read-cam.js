// Scene "read": drawSheetCam (lib/loop.js) with a feathered edge on the 12 px/pt macro crop, so the
// pull-back from the hook never shows the crop's border against the base raster. Inside the crop (minus the
// feather) it draws exactly what drawSheetCam draws; the paper rect is not clamped so a rolled camera stays covered.
import { drawReal } from './real.js';
import { HOOK } from './loop.js';
import MACRO from '../assets/macro/id105-w2.json' with { type: 'json' };

const macro = new Image(); macro.src = 'assets/macro/id105-w2.png';
macro.decode().catch(() => {});
let L = null;

export function drawSheetSoft(ctx, s, { cx, cy, k }, { paper = '#ffffff', feather = 34 } = {}) {
  const ox = 960 - cx * k, oy = 540 - cy * k;
  ctx.fillStyle = paper; ctx.fillRect(ox, oy, s.pt[0] * k, s.pt[1] * k);
  drawReal(ctx, s, ox, oy, s.pt[0] * k);
  if (s === HOOK.sheet && k > 2.2 && macro.complete && macro.naturalWidth) {
    const [x0, y0, x1, y1] = MACRO.clip, a = Math.min(1, (k - 2.2) / 1.2);
    const X0 = ox + x0 * k, Y0 = oy + y0 * k, X1 = ox + x1 * k, Y1 = oy + y1 * k, F = feather * k;
    L ??= Object.assign(document.createElement('canvas'), { width: ctx.canvas.width, height: ctx.canvas.height });
    const g = L.getContext('2d');
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.filter = 'none';
    g.clearRect(0, 0, L.width, L.height);
    g.setTransform(ctx.getTransform());
    g.drawImage(macro, X0, Y0, X1 - X0, Y1 - Y0);
    // separable feather: four linear ramps multiplied into the crop's alpha
    g.globalCompositeOperation = 'destination-in';
    const ramp = (ax, ay, bx, by) => {
      const gr = g.createLinearGradient(ax, ay, bx, by);
      gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)');
      g.fillStyle = gr; g.fillRect(X0 - 2, Y0 - 2, X1 - X0 + 4, Y1 - Y0 + 4);
    };
    ramp(X0, 0, X0 + F, 0); ramp(X1, 0, X1 - F, 0); ramp(0, Y0, 0, Y0 + F); ramp(0, Y1, 0, Y1 - F);
    g.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= a; ctx.drawImage(L, 0, 0); ctx.restore();
  }
  return { ox, oy, k, p: (x, y) => [ox + x * k, oy + y * k], r: ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k] };
}
