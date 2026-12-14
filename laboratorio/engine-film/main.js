// BidFlow — "From ink to evidence". An 85.4 s loop; every frame is a pure function of t.
// Scenes sit at fixed windows (lib/timeline.js) cut on musical events; frame LOOP equals frame 0.
import { loadFonts } from './lib/brand.js';
import { loadReal } from './lib/real.js';
import { initStage } from './lib/stage.js';
import { grade, W, H } from './lib/flat.js';
import { LOOP, SCENES } from './lib/timeline.js';
import { macroReady } from './lib/loop.js';
import { VERTICAL } from './lib/format.js';
import { drawCaptions } from './lib/v-captions.js';

import read from './scenes/e1-read.js';
import v_read from './scenes/v/e1-read.js';
import links from './scenes/e2-links.js';
import v_links from './scenes/v/e2-links.js';
import geometry from './scenes/e3-geometry.js';
import v_geometry from './scenes/v/e3-geometry.js';
import agents from './scenes/e4-agents.js';
import v_agents from './scenes/v/e4-agents.js';
import matrix from './scenes/e5-matrix.js';
import v_matrix from './scenes/v/e5-matrix.js';
import second from './scenes/e6-second.js';
import v_second from './scenes/v/e6-second.js';
import human from './scenes/e7-human.js';
import v_human from './scenes/v/e7-human.js';
import loop from './scenes/e8-loop.js';
import v_loop from './scenes/v/e8-loop.js';

const q = new URLSearchParams(location.search);
// ?vertical=1 → the 9:16 cut, authored natively for phones (scenes/v/); same clock, music and narration
const ALL = VERTICAL
  ? { read: v_read, links: v_links, geometry: v_geometry, agents: v_agents, matrix: v_matrix, second: v_second, human: v_human, loop: v_loop }
  : { read, links, geometry, agents, matrix, second, human, loop };
// ?only=<scene> plays one scene from its own t = 0
const ACTS = Object.entries(ALL).filter(([k]) => !q.has('only') || k === q.get('only'))
  .map(([k, a]) => ({ ...a, name: k, start: q.has('only') ? 0 : SCENES[k][0], dur: SCENES[k][1] - SCENES[k][0] }));
export const DURATION = q.has('only') ? ACTS[0].dur : LOOP;

const out = document.getElementById('out');
out.width = W; out.height = H; if (VERTICAL) document.body.classList.add('vertical');
const ctx = out.getContext('2d');
const acc = Object.assign(document.createElement('canvas'), { width: W, height: H }), actx = acc.getContext('2d');
const env = { stage: null };

// Push transitions: the incoming scene shoves the outgoing one off frame, centred on the cut's beat, each from a
// different side. Not used where the cut is a match (53.12, the Verified % lands on the impact) or where the
// camera is already continuous (80.5 into the loop scene, and the loop seam itself).
const PUSH = q.has('only') ? [] : [
  { at: SCENES.links[0], from: 'read', to: 'links', dir: [-1, 0] },          // next comes in from the right
  { at: SCENES.geometry[0], from: 'links', to: 'geometry', dir: [0, -1] },   // from below
  { at: SCENES.agents[0], from: 'geometry', to: 'agents', dir: [1, 0] },     // from the left
  { at: SCENES.matrix[0], from: 'agents', to: 'matrix', dir: [0, 1] },       // from above
  { at: SCENES.human[0], from: 'second', to: 'human', dir: [-.82, -.57] },  // diagonal, from the lower right
].map(p => ({ ...p, d: .6, a: ACTS.find(a => a.name === p.from), b: ACTS.find(a => a.name === p.to) }));
const pushAt = t => PUSH.find(p => t >= p.at - p.d / 2 && t < p.at + p.d / 2);

function drawAct(c, a, t, x = 0, y = 0, s = 1) {
  c.save();
  c.beginPath(); c.rect(x + W / 2 * (1 - s), y + H / 2 * (1 - s), W * s, H * s); c.clip();
  c.translate(x + W / 2, y + H / 2); c.scale(s, s); c.translate(-W / 2, -H / 2);
  a.draw(c, Math.min(a.dur - 1e-3, Math.max(0, t - a.start)), env, t);   // scenes are only defined inside their window
  c.restore();
}
function draw(c, t) {
  t = ((t % DURATION) + DURATION) % DURATION;            // the film is a loop
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none'; c.globalCompositeOperation = 'source-over';
  c.fillStyle = '#f3f1ec'; c.fillRect(0, 0, W, H);
  const p = pushAt(t);
  if (p) {
    const e = inOutPush((t - (p.at - p.d / 2)) / p.d), [dx, dy] = p.dir;
    // outgoing: slides away and sinks a little; incoming: arrives from the opposite side with a soft leading shadow
    drawAct(c, p.a, t, dx * W * e, dy * H * e, 1 - .05 * e);
    c.save(); c.globalAlpha = .18 * e; c.fillStyle = '#15181c'; c.fillRect(0, 0, W, H); c.restore();
    const bx = -dx * W * (1 - e), by = -dy * H * (1 - e);
    c.save(); c.shadowColor = `rgba(20,22,26,${.35 * (1 - e)})`; c.shadowBlur = 60; c.shadowOffsetX = dx * 24; c.shadowOffsetY = dy * 24;
    c.fillStyle = '#f7f6f3'; c.fillRect(bx, by, W, H); c.restore();
    drawAct(c, p.b, t, bx, by);
  } else {
    for (const a of ACTS) {
      const lt = t - a.start;
      if (lt < 0 || lt >= a.dur) continue;
      c.save(); a.draw(c, lt, env, t); c.restore();
    }
  }
  if (VERTICAL) drawCaptions(c, t);                     // narration as captions on phones
  grade(c, t);
}
// fast in, soft landing — a push that feels physical
function inOutPush(x) { x = Math.min(1, Math.max(0, x)); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
function samplesAt(t) {
  t = ((t % DURATION) + DURATION) % DURATION;
  if (pushAt(t)) return 7;                               // pushes are fast: heavy motion blur
  let n = 1;
  for (const a of ACTS) { const lt = t - a.start; if (lt >= 0 && lt < a.dur && a.mb) n = Math.max(n, a.mb(lt)); }
  return n;
}
function renderAt(t) { draw(ctx, t); }
async function frameAt(t, dt = 1 / 60) {
  const n = samplesAt(t);
  if (n <= 1) return draw(ctx, t);
  // sub-frames never leave the frame's own scene, so a cut stays a clean cut
  const w = ((t % DURATION) + DURATION) % DURATION, a = pushAt(w) ? null : ACTS.find(a => w >= a.start && w < a.start + a.dur);
  const lo = a ? t - (w - a.start) : -Infinity, hi = a ? lo + a.dur - 1e-4 : Infinity;
  for (let k = 0; k < n; k++) {
    draw(ctx, Math.min(hi, Math.max(lo, t + (k / (n - 1) - .5) * dt * .5)));
    actx.globalAlpha = 1 / (k + 1); actx.drawImage(out, 0, 0);
  }
  ctx.globalAlpha = 1; ctx.drawImage(acc, 0, 0);
}

Object.assign(window, { renderAt, frameAt, DURATION, ACTS });
window.READY = Promise.all([loadFonts(), loadReal(), macroReady]).then(() => {
  env.stage = initStage();
  if (q.has('capture')) return;
  const bar = document.getElementById('bar'), info = document.getElementById('info');
  let t = q.has('t') ? parseFloat(q.get('t')) : 0, playing = !q.has('t'), last = performance.now();
  bar.max = DURATION; bar.step = .01;
  bar.oninput = () => { t = +bar.value; };
  addEventListener('keydown', e => {
    if (e.code === 'Space') playing = !playing;
    if (e.code === 'ArrowRight') t += e.shiftKey ? 5 : 1;
    if (e.code === 'ArrowLeft') t -= e.shiftKey ? 5 : 1;
    t = Math.max(0, Math.min(DURATION, t));
  });
  (function tick(now) {
    if (playing) t = (t + (now - last) / 1000) % DURATION;
    last = now; renderAt(t); bar.value = t;
    const a = ACTS.findLast(a => t >= a.start);
    info.textContent = `${t.toFixed(2)} s / ${DURATION.toFixed(1)} · ${a?.name ?? ''} +${(t - (a?.start ?? 0)).toFixed(2)}`;
    requestAnimationFrame(tick);
  })(last);
});
