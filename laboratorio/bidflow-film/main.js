// BidFlow — product film. Every frame is a pure function of t.
// Acts are concatenated; an act may start `overlap` seconds before the previous one ends (both are drawn,
// the later one on top) so transitions can be built from shared objects.
import { loadFonts } from './lib/brand.js';
import { loadReal } from './lib/real.js';
import { initStage } from './lib/stage.js';
import { grade, W, H } from './lib/flat.js';

import act00 from './scenes/a00-open.js';
import act01 from './scenes/a01-brand.js';
import act02 from './scenes/a02-intake.js';
import act03 from './scenes/a03-reading.js';
import act04 from './scenes/a04-recon.js';
import act05 from './scenes/a05-proof.js';
import act06 from './scenes/a06-viewer.js';
import act06b from './scenes/a06b-find.js';
import act07 from './scenes/a07-search.js';
import act08 from './scenes/a08-bizz.js';
import act09 from './scenes/a09-deliver.js';
import act10 from './scenes/a10-finale.js';

const q = new URLSearchParams(location.search);
// ?only=<name> plays a single act from t = 0 (for working on one act in isolation)
const ACTS = [act00, act01, act02, act03, act04, act05, act06, act06b, act07, act08, act09, act10].filter(a => a && a.dur && (!q.has('only') || a.name === q.get('only')));
let at = 0;
for (const a of ACTS) { a.start = Math.max(0, at - (q.has('only') ? 0 : a.overlap ?? 0)); at = a.start + a.dur; }
export const DURATION = at;

const out = document.getElementById('out');
const ctx = out.getContext('2d');
const acc = Object.assign(document.createElement('canvas'), { width: W, height: H }), actx = acc.getContext('2d');
const env = { stage: null };

function draw(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none'; c.globalCompositeOperation = 'source-over';
  c.fillStyle = '#f3f1ec'; c.fillRect(0, 0, W, H);
  for (const a of ACTS) {
    const lt = t - a.start;
    if (lt < 0 || lt > a.dur) continue;
    c.save(); a.draw(c, lt, env, t); c.restore();
  }
  grade(c, t);
}
// motion-blur samples wanted at time t (acts may ask for more during fast camera moves)
function samplesAt(t) {
  let n = 1;
  for (const a of ACTS) { const lt = t - a.start; if (lt >= 0 && lt <= a.dur && a.mb) n = Math.max(n, a.mb(lt)); }
  return n;
}

function renderAt(t) { draw(ctx, t); }
// a finished frame: average n sub-frames over half the frame interval (180° shutter)
async function frameAt(t, dt = 1 / 60) {
  const n = samplesAt(t);
  if (n <= 1) return draw(ctx, t);
  actx.globalAlpha = 1;
  for (let k = 0; k < n; k++) {
    draw(ctx, t + (k / (n - 1) - .5) * dt * .5);
    actx.globalAlpha = 1 / (k + 1); actx.drawImage(out, 0, 0);
  }
  ctx.globalAlpha = 1; ctx.drawImage(acc, 0, 0);
}

Object.assign(window, { renderAt, frameAt, DURATION, ACTS });
window.READY = Promise.all([loadFonts(), loadReal()]).then(() => {
  env.stage = initStage();
  if (q.has('capture')) return;
  // ── preview player ──
  const bar = document.getElementById('bar'), info = document.getElementById('info');
  let t = q.has('t') ? parseFloat(q.get('t')) : q.has('act') ? ACTS[+q.get('act')]?.start ?? 0 : 0;
  let playing = !q.has('t'), last = performance.now();
  bar.max = DURATION; bar.step = .01;
  bar.oninput = () => { t = +bar.value; };
  addEventListener('keydown', e => {
    if (e.code === 'Space') playing = !playing;
    if (e.code === 'ArrowRight') t += e.shiftKey ? 5 : 1;
    if (e.code === 'ArrowLeft') t -= e.shiftKey ? 5 : 1;
    if (/^Digit\d$/.test(e.code)) t = ACTS[+e.code.slice(5)]?.start ?? t;
    t = Math.max(0, Math.min(DURATION, t));
  });
  (function loop(now) {
    if (playing) t += (now - last) / 1000;
    if (t > DURATION) t = 0;
    last = now; renderAt(t); bar.value = t;
    const a = ACTS.findLast(a => t >= a.start);
    info.textContent = `${t.toFixed(2)} s / ${DURATION.toFixed(1)} · ${a?.name ?? ''} +${(t - (a?.start ?? 0)).toFixed(2)}`;
    requestAnimationFrame(loop);
  })(last);
});
