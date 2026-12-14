// Scene "read", vertical cut: the same feathered drawSheetSoft as lib/read-cam.js, but centred at (W/2, H/2) of the
// current format (lib/format.js) instead of the hard-coded 960/540. Inside the macro crop (minus the feather) it
// draws exactly what drawSheetCam (lib/loop.js) draws, so the pull-back from the hook stays seamless.
import { drawReal } from './real.js';
import { HOOK } from './loop.js';
import { W, H } from './format.js';
import MACRO from '../assets/macro/id105-w2.json' with { type: 'json' };

const macro = new Image(); macro.src = 'assets/macro/id105-w2.png';
macro.decode().catch(() => {});
let L = null;

// camera {cx, cy, k} (sheet point at screen centre, px per pt) or {ox, oy, k} (sheet top-left on screen)
export function drawSheetSoftV(ctx, s, cam, { paper = '#ffffff', feather = 34 } = {}) {
  const k = cam.k, ox = cam.ox ?? W / 2 - cam.cx * k, oy = cam.oy ?? H / 2 - cam.cy * k;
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
