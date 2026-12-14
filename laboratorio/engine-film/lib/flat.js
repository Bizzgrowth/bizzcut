// 2D camera, depth layers with focus blur, and the final grade (vignette + film grain).
import { hash } from './core.js';
import { W, H } from './format.js';
export { W, H };

// camera over a 1920×1080 design space: (x, y) = point at screen centre, zoom, roll (rad)
export function cam(ctx, { x = W / 2, y = H / 2, zoom = 1, roll = 0 } = {}, fn) {
  ctx.save();
  ctx.translate(W / 2, H / 2); if (roll) ctx.rotate(roll); ctx.scale(zoom, zoom); ctx.translate(-x, -y);
  fn(); ctx.restore();
}

// draw fn into a scratch layer, then composite it with blur (px) and alpha — used for rack focus
const pool = [];
let depth = 0;
export function layer(ctx, blur, fn, alpha = 1) {
  if (blur < .35) { if (alpha >= 1) return fn(ctx); ctx.save(); ctx.globalAlpha *= alpha; fn(ctx); ctx.restore(); return; }
  const c = pool[depth] ??= Object.assign(document.createElement('canvas'), { width: W, height: H });
  const g = c.getContext('2d'); depth++;
  g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H); g.globalAlpha = 1; g.filter = 'none';
  g.setTransform(ctx.getTransform());
  fn(g);
  depth--;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= alpha; ctx.filter = `blur(${blur.toFixed(2)}px)`;
  ctx.drawImage(c, 0, 0); ctx.restore();
}

// paper background with a faint drafting grid that drifts with the camera
export function paper(ctx, { color = '#f3f1ec', grid = .5, ox = 0, oy = 0, zoom = 1 } = {}) {
  ctx.fillStyle = color; ctx.fillRect(0, 0, W, H);
  if (grid <= 0) return;
  const step = 48 * zoom, x0 = ((-ox * zoom) % step + step) % step, y0 = ((-oy * zoom) % step + step) % step;
  ctx.save(); ctx.globalAlpha = grid;
  ctx.strokeStyle = 'rgba(27,77,143,.07)'; ctx.lineWidth = 1; ctx.beginPath();
  for (let x = x0; x < W; x += step) { ctx.moveTo(Math.round(x) + .5, 0); ctx.lineTo(Math.round(x) + .5, H); }
  for (let y = y0; y < H; y += step) { ctx.moveTo(0, Math.round(y) + .5); ctx.lineTo(W, Math.round(y) + .5); }
  ctx.stroke();
  ctx.strokeStyle = 'rgba(27,77,143,.06)'; ctx.beginPath();
  for (let x = x0; x < W; x += step * 5) { ctx.moveTo(Math.round(x) + .5, 0); ctx.lineTo(Math.round(x) + .5, H); }
  for (let y = y0; y < H; y += step * 5) { ctx.moveTo(0, Math.round(y) + .5); ctx.lineTo(W, Math.round(y) + .5); }
  ctx.stroke(); ctx.restore();
}

// soft radial vignette + animated grain, applied to the finished frame
let grainTiles = null;
function makeGrain() {
  grainTiles = Array.from({ length: 8 }, (_, k) => {
    const c = Object.assign(document.createElement('canvas'), { width: 256, height: 256 }), g = c.getContext('2d'), d = g.createImageData(256, 256);
    for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (hash(i * .37 + k * 91.7) - .5) * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
    g.putImageData(d, 0, 0); return c;
  });
}
export function grade(ctx, t, { vignette = .16, grain = .035 } = {}) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  if (vignette > 0) {
    const v = ctx.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, H * 1.12);
    v.addColorStop(0, 'rgba(20,22,26,0)'); v.addColorStop(1, `rgba(20,22,26,${vignette})`);
    ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  }
  if (grain > 0) {
    if (!grainTiles) makeGrain();
    const tile = grainTiles[Math.floor(t * 24) % 8];
    ctx.globalAlpha = grain; ctx.globalCompositeOperation = 'overlay';
    ctx.fillStyle = ctx.createPattern(tile, 'repeat'); ctx.fillRect(0, 0, W, H);
  }
  ctx.restore();
}
