// BidFlow look, taken from the product (web/app/globals.css, components/brand/Logo.tsx,
// components/AvatarArchitect.tsx). Paper, blueprint indigo, ink; Archivo / Hanken Grotesk / JetBrains Mono.

export const C = {
  paper: '#f7f6f3', paper2: '#f3f1ec', air: '#fbfaf8', card: '#ffffff', line: '#e3e0d9', lineS: '#cfcbc2',
  ink: '#15181c', ink2: '#434a52', ink3: '#6a7179', ink4: '#9aa0a6',
  brand: '#1b4d8f', brand2: '#143a6d', tint: '#e6edf7', brandInk: '#13406f', light: '#7fa8dd', pale: '#9cc0ec',
  rail: '#171a1f', railTop: '#1d2127', railBot: '#11141a',
  amber: '#8a5a0b', amberT: '#f6ecd6', clay: '#9e3b2e', clayT: '#f3ddd8', slate: '#4f6070', slateT: '#e3e8ec',
  ok: '#1f6f45', okT: '#e2efe8', blue: '#2d5a86', blueT: '#dde7f1', violet: '#5b3f8c', violetT: '#ece6f5',
  gold: '#b8862b', danger: '#b3453c',
  d1: '#2f6ba4', d2: '#3d8f73', d3: '#a3691a', track: '#e8ecef',
  // search hit on a sheet
  hit: 'rgba(255,176,0,.12)', hitLine: 'rgba(230,140,0,.8)', hitNow: '#ff7a00',
  // 2D reconstruction layer (src/intake/plan_geometry/palette.py)
  wall: '#D55E00', door: '#0072B2', room: '#009E73', mill: '#B07800', win: '#56B4E9', view: '#767676', tag: '#CC79A7', vec: '#C2185B',
  // drawing ink on sheets
  sheet: '#fdfdfb', draft: '#24282e', draft2: '#5b626b', draft3: '#a4aab0', poche: '#c9ccd0',
};

export const F = {
  display: '"BF Display", Arial, sans-serif',
  body: '"BF Body", "Segoe UI", sans-serif',
  mono: '"BF Mono", Consolas, monospace',
  serif: '"BF Serif", Georgia, serif',
};
export const font = (w, px, fam = 'body') => `${w} ${px}px ${F[fam]}`;

// ── logo ───────────────────────────────────────────────────────────────────
const WIN_L = [
  'M10.03 14.66 7.86 15.07 7.83 17.93 10.02 17.76ZM6.29 15.37 4.12 15.78 4.06 18.22 6.25 18.05Z',
  'M10.05 10.1 7.9 10.87 7.88 13.39 10.04 12.84ZM6.34 11.42 4.2 12.18 4.15 14.34 6.31 13.79Z',
  'M10.07 5.91 7.94 7 7.92 9.19 10.06 8.28ZM6.4 7.79 4.27 8.88 4.23 10.75 6.37 9.84Z',
];
const WIN_R = [
  'M13.97 14.66 16.14 15.07 16.17 17.93 13.98 17.76ZM17.71 15.37 19.88 15.78 19.94 18.22 17.75 18.05Z',
  'M13.95 10.1 16.1 10.87 16.12 13.39 13.96 12.84ZM17.66 11.42 19.8 12.18 19.85 14.34 17.69 13.79Z',
  'M13.93 5.91 16.06 7 16.08 9.19 13.94 8.28ZM17.6 7.79 19.73 8.88 19.77 10.75 17.63 9.84Z',
];
export const LOGO = {
  FACADE_L: 'M12 2 2.4 7.9 2 21 12 21.5Z', FACADE_R: 'M12 2 21.6 7.9 22 21 12 21.5Z', WIN_L, WIN_R,
  TYPE_BID: 'M0 700V14h392q55 0 98 21t69 59q25 38 25 89 0 41-15 73-16 32-41 53-26 21-58 31v4q38 8 68 30t47 57q17 34 17 81 0 62-28 104t-75 63-105 21Zm150-122h214q37 0 61-21t24-65q0-26-10-45t-31-29q-20-11-50-11H150Zm0-287h197q27 0 46-10 18-11 28-28 9-18 9-41 0-39-21-59-22-20-56-20H150Zm506-180V14h139v97Zm0 589V174h139v526Zm405 12q-65 0-113-29-48-30-73-91-26-61-26-156t26-155q26-61 73-90 47-27 107-27 35 0 64 6 29 7 52 23t39 39h6V14h139v686h-115l-10-71h-7q-26 42-68 62-43 21-94 21m43-114q40 0 64-18 25-18 37-52 11-34 11-81v-18q0-35-6-64-7-29-20-48-14-20-35-31-22-10-51-10-42 0-67 16-25 17-35 50-11 34-11 84v23q0 50 11 83 10 33 35 49 25 17 67 17',
  TYPE_FLOW: 'M1377 700V14h489v96h-378v203h342v95h-342v292Zm497 0V14h104v686Zm404 12q-82 0-139-30-56-29-85-90-28-61-28-155 0-95 28-155 29-61 85-90 57-30 139-30 84 0 140 30 55 29 84 90 28 60 28 155 0 94-28 155-29 61-84 90-56 30-140 30m0-86q50 0 82-19 32-20 47-60 16-40 16-101v-18q0-61-16-101-15-40-47-60-32-19-82-19t-81 19q-32 20-48 60-15 40-15 101v18q0 61 15 101 16 40 48 60 31 19 81 19m392 74-158-526h108l77 288q6 21 11 44 4 23 8 41 5 18 7 25h5q5-18 9-41 5-23 9-42l6-30 70-285h112l72 286 9 36q4 21 8 41 5 20 8 35h5q3-14 8-33 4-20 9-40t9-37l76-288h100l-158 526h-108l-64-262q-4-19-10-44t-11-50-8-44h-6q-2 11-5 32-4 21-10 48t-14 58l-65 262Z',
  TYPE_W: 3238, TYPE_H: 714,
};
const P = {};
const path = k => P[k] ??= new Path2D(k);

// mark of `size` px at (x, y) top-left; lit[i] = floor i lit (0 = ground). dark = for dark backgrounds
export function logoMark(ctx, x, y, size, lit = [0, 0, 0], { dark = false, left, right, win } = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(size / 24, size / 24);
  ctx.fillStyle = left ?? (dark ? '#ffffff' : C.ink); ctx.fill(path(LOGO.FACADE_L + WIN_L.join('')), 'evenodd');
  ctx.fillStyle = right ?? (dark ? C.light : C.brand); ctx.fill(path(LOGO.FACADE_R + WIN_R.join('')), 'evenodd');
  WIN_L.forEach((d, i) => {
    const a = lit[i]; if (a <= 0) return;
    ctx.globalAlpha *= Math.min(1, a); ctx.fillStyle = win ?? (dark ? C.brand : C.light);
    ctx.fill(path(d)); ctx.fill(path(WIN_R[i])); ctx.globalAlpha /= Math.min(1, a);
  });
  ctx.restore();
}
// wordmark h px tall at (x, y) top-left; returns its width
export function logoType(ctx, x, y, h, { dark = false } = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(h / LOGO.TYPE_H, h / LOGO.TYPE_H);
  ctx.fillStyle = dark ? '#ffffff' : C.ink; ctx.fill(path(LOGO.TYPE_BID));
  ctx.fillStyle = dark ? C.light : C.brand; ctx.fill(path(LOGO.TYPE_FLOW));
  ctx.restore();
  return h * LOGO.TYPE_W / LOGO.TYPE_H;
}
// floors lighting up from t0, one every gap seconds
export const floorsAt = (t, t0, gap = .35, dur = .3) => [0, 1, 2].map(i => Math.min(1, Math.max(0, (t - t0 - i * gap) / dur)));

// ── Bizz (AvatarArchitect.tsx, viewBox 0 0 320 320) ────────────────────────
// head centred on (x, y); look = [x, y] the eyes follow; talk 0..1; blink 0..1 closed; smile 0..1 blush
export function bizz(ctx, x, y, size, { look = null, talk = 0, blink = 0, blush = 0, tilt = 0, bob = 0 } = {}) {
  const s = size / 320;
  ctx.save(); ctx.translate(x, y + bob); ctx.rotate(tilt); ctx.scale(s, s); ctx.translate(-160, -172);
  let px = 0, py = 0;
  if (look) {
    // look is in screen space: bring it into avatar space roughly
    const dx = (look[0] - x) / s, dy = (look[1] - y) / s, d = Math.hypot(dx, dy) || 1, m = Math.min(1, d / 400) * 6.5;
    px = dx / d * m; py = dy / d * m;
  }
  const dot = (cx, cy, r, f) => { ctx.fillStyle = f; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill(); };
  dot(90, 196, 11, '#e6b183'); dot(230, 196, 11, '#e6b183');
  const skin = ctx.createRadialGradient(138, 137, 0, 138, 137, 130);
  skin.addColorStop(0, '#ffdcbb'); skin.addColorStop(.52, '#f6c69a'); skin.addColorStop(1, '#dfa273');
  dot(160, 172, 74, skin);
  if (blush > 0) {
    ctx.globalAlpha *= blush; ctx.fillStyle = '#ff7a7a';
    ctx.beginPath(); ctx.ellipse(116, 218, 12, 7.5, 0, 0, Math.PI * 2); ctx.ellipse(204, 218, 12, 7.5, 0, 0, Math.PI * 2); ctx.fill();
    ctx.globalAlpha /= blush;
  }
  ctx.strokeStyle = '#5d3a24'; ctx.lineWidth = 5.5; ctx.lineCap = 'round';
  [[116, 148], [172, 204]].forEach(([a, b]) => { ctx.beginPath(); ctx.moveTo(a, 183 - talk * 2); ctx.quadraticCurveTo((a + b) / 2, 173 - talk * 3, b, 183 - talk * 2); ctx.stroke(); });
  const open = 1 - blink;
  [132, 188].forEach(ex => {
    ctx.save(); ctx.translate(ex, 200); ctx.scale(1, Math.max(.08, open));
    dot(0, 0, 17, '#ffffff'); dot(px, py, 8.5, '#2a2f45'); ctx.globalAlpha *= .92; dot(px - 3, py - 3, 2.7, '#ffffff');
    ctx.restore();
  });
  if (talk > .2) {
    ctx.save(); ctx.translate(160, 226); ctx.scale(1, .35 + talk * .75); ctx.translate(-160, -226);
    ctx.fillStyle = '#7d3b2c'; ctx.beginPath(); ctx.moveTo(143, 226); ctx.quadraticCurveTo(160, 232, 177, 226); ctx.bezierCurveTo(177, 248, 143, 248, 143, 226); ctx.fill();
    ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.moveTo(144.5, 227); ctx.quadraticCurveTo(160, 232.5, 175.5, 227); ctx.lineTo(175.5, 232); ctx.quadraticCurveTo(160, 237, 144.5, 232); ctx.fill();
    ctx.restore();
  } else {
    ctx.strokeStyle = '#8a4a35'; ctx.lineWidth = 4.5; ctx.beginPath(); ctx.moveTo(149, 229); ctx.quadraticCurveTo(160, 236, 171, 229); ctx.stroke();
  }
  ctx.lineCap = 'butt';
  const helm = ctx.createLinearGradient(0, 86, 0, 164);
  helm.addColorStop(0, '#ffe98f'); helm.addColorStop(.42, '#f9cb3f'); helm.addColorStop(1, '#d59410');
  ctx.fillStyle = helm; ctx.fill(path('M 82,164 A 78,78 0 0 1 238,164 Z'));
  const crest = ctx.createLinearGradient(0, 86, 0, 164);
  crest.addColorStop(0, '#fff6c4'); crest.addColorStop(.6, '#ffd95c'); crest.addColorStop(1, '#eeb524');
  ctx.fillStyle = crest; ctx.beginPath(); ctx.roundRect(152, 86, 16, 78, 8); ctx.fill();
  const brim = ctx.createLinearGradient(0, 155, 0, 171);
  brim.addColorStop(0, '#f8c02b'); brim.addColorStop(.55, '#e0a014'); brim.addColorStop(1, '#a9720a');
  ctx.fillStyle = brim; ctx.beginPath(); ctx.roundRect(66, 155, 188, 16, 8); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,.22)'; ctx.beginPath(); ctx.ellipse(124, 122, 24, 13, -28 * Math.PI / 180, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,.14)'; ctx.beginPath(); ctx.ellipse(196, 142, 12, 6, 24 * Math.PI / 180, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
}
// natural blink: closed for a short moment every few seconds
export const blinkAt = (t, seed = 0) => { const p = (t + seed) % 3.7; return p > 3.52 ? Math.sin((p - 3.52) / .18 * Math.PI) : 0; };

// ── fonts ──────────────────────────────────────────────────────────────────
export function loadFonts() {
  const list = [['BF Display', 'archivo-latin', '400 700'], ['BF Body', 'hanken-grotesk-latin', '400 700'], ['BF Mono', 'jetbrains-mono-latin', '400 700'], ['BF Serif', 'fraunces-600-latin', '600']];
  return Promise.all(list.map(([fam, file, weight]) => new FontFace(fam, `url(fonts/${file}.woff2)`, { weight }).load().then(f => document.fonts.add(f))));
}
