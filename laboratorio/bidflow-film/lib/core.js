// Time, easing and interpolation. Everything in the film is a pure function of t.

export const TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const prog = (t, a, b) => clamp((t - a) / (b - a));
export const mix = (a, b, t) => Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], t)) : lerp(a, b, t);
export const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const smooth = x => x * x * (3 - 2 * x);

// cubic-bezier(x1, y1, x2, y2) as an easing function (Newton + bisection)
export function bezier(x1, y1, x2, y2) {
  const cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx;
  const cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
  const sx = u => ((ax * u + bx) * u + cx) * u, sy = u => ((ay * u + by) * u + cy) * u, dx = u => (3 * ax * u + 2 * bx) * u + cx;
  return x => {
    if (x <= 0) return 0; if (x >= 1) return 1;
    let u = x;
    for (let i = 0; i < 6; i++) { const e = sx(u) - x, d = dx(u); if (Math.abs(e) < 1e-6) return sy(u); if (Math.abs(d) < 1e-6) break; u -= e / d; }
    let lo = 0, hi = 1; u = x;
    for (let i = 0; i < 20; i++) { const v = sx(u); if (Math.abs(v - x) < 1e-6) break; if (x > v) lo = u; else hi = u; u = (lo + hi) / 2; }
    return sy(u);
  };
}
// the house curve: fast start, long confident settle
export const ease = bezier(0.16, 1, 0.3, 1);
export const easeIn = bezier(0.7, 0, 0.84, 0);
export const inOut = bezier(0.65, 0, 0.35, 1);
export const soft = bezier(0.45, 0, 0.2, 1);
export const outExpo = x => x >= 1 ? 1 : 1 - Math.pow(2, -10 * x);
export const outBack = (x, s = 1.2) => x >= 1 ? 1 : 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);

// eased progress between a and b
export const ep = (t, a, b, fn = ease) => fn(prog(t, a, b));

// keyframes: [[time, value, easeIntoThisKey?], ...] → value at t (numbers or arrays)
export function keys(t, ks, defEase = inOut) {
  if (t <= ks[0][0]) return ks[0][1];
  for (let i = 1; i < ks.length; i++) {
    if (t <= ks[i][0]) {
      const [t0, v0] = ks[i - 1], [t1, v1, e] = ks[i];
      return mix(v0, v1, (e ?? defEase)(prog(t, t0, t1)));
    }
  }
  return ks[ks.length - 1][1];
}

// a value that holds at each key and glides into the next one (camera moves)
export const glide = keys;

// typed text: first n chars after t0 at cps chars/second
export const typed = (s, t, t0, cps = 30) => s.slice(0, clamp(Math.floor((t - t0) * cps), 0, s.length));

// count-up number
export const countTo = (n, t, a, b, fn = ease) => Math.round(n * fn(prog(t, a, b)));

// critically damped-ish closed-form spring settle (0→1) for tiny overshoots
export function spring(x, k = 7, zeta = .72) {
  if (x <= 0) return 0;
  const w = k, d = Math.sqrt(1 - zeta * zeta);
  return 1 - Math.exp(-zeta * w * x) * (Math.cos(w * d * x) + zeta / d * Math.sin(w * d * x));
}

// smooth 1D value noise for gentle handheld drift
export function noise1(x) {
  const i = Math.floor(x), f = x - i, u = smooth(f);
  return lerp(hash(i), hash(i + 1), u) * 2 - 1;
}
export const drift = (t, speed = .25, amp = 1, seed = 0) => noise1(t * speed + seed * 17.3) * amp;
