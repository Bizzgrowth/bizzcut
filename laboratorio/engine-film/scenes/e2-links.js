// SCENE 2 — LINKS (15.62 → 24.8, 9.18 s). Hard cut on the sub-bass hit.
// 0.00  macro on ID-105's title block: the sheet number is boxed (pattern ID-###)
// 0.25  the camera rushes back through the unsorted set; every title-block number is matched to its row in the
//       drawing index printed on ID-100, and each sheet lands in PLAN / ELEV / SCHED (real classes)
// 2.10  inverted index: token "W-2" → every (sheet, box) where it is printed — real per-sheet counts, a hub over
//       each sheet with a line to every box
// 3.30  push in on ID-105: the printed "SEE ID-113" note links to the door schedule sheet
// 4.40  the key-plan elevation callout (2 / ID-105) links to the title of view 2
// 5.30  pull back: every material code in the set joins the network (47 codes, 654 boxes)
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, hash, soft, keys, bezier, TAU } from '../lib/core.js';
import { W, H } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { HERO, img } from '../lib/real.js';
import * as S from '../lib/stage.js';
import { U, SW, SH, TB, CLS, INDEX, SLOT, GROUPS, CLOUD, ORDER, TOKENS, TOTAL_BOXES, W2, W2_TOTAL, TOKEN_LINKS, SEE, CALLOUT, onSheet } from '../lib/links-net.js';

const DUR = 9.18;
const FOV = 30, TANH = Math.tan(FOV / 2 * Math.PI / 180);
const D2R = Math.PI / 180;
const RUSH = bezier(.5, 0, .12, 1);

// ── timing ─────────────────────────────────────────────────────────────────
const MATCH = Object.fromEntries(ORDER.map((no, k) => [no, k === 0 ? 0 : .64 + (k - 1) * .07]));
const FLY = no => no === 'ID-105' ? [.78, 1.7] : [MATCH[no] + .22, MATCH[no] + .95];
const T_COLLAPSE = [2.15, 2.55], T_TOKEN = 2.3;
const W2T = Object.fromEntries(W2.map((o, i) => [o.no, 2.5 + i * .07]));
const T_SEE = 3.72, T_SEE_ARC = [3.88, 4.6], T_CALL = 4.6, T_CALL_ARC = [4.72, 5.12], T_ALL = [5.5, 7.6];

// ── sheet placement ───────────────────────────────────────────────────────
const SHEETS = HERO.map(s => ({ s, no: s.no }));
function placeAt(no, t) {
  const c = CLOUD[no], e = SLOT[no], [a, b] = FLY(no), q = inOut(prog(t, a, b));
  const lift = Math.sin(q * Math.PI) * 260;
  return { pos: [lerp(c.pos[0], e[0], q), lerp(c.pos[1], e[1], q), lerp(c.pos[2], e[2], q) + lift], rot: c.rot.map(r => r * (1 - q)), q };
}

// ── camera rig: subject point, distance, elevation, azimuth; the subject sits at screen x = sx ──
const SUBJ = {
  tb105: onSheet(CLOUD['ID-105'], (TB[0] + TB[2]) / 2, (TB[1] + TB[3]) / 2),
  board: [250, 420, 0],
  see: onSheet({ pos: SLOT['ID-105'], rot: [0, 0, 0] }, 1690, 330),
  call: onSheet({ pos: SLOT['ID-105'], rot: [0, 0, 0] }, 470, 330),
};
const CAMK = [
  [0, [...SUBJ.tb105, Math.log(500), 90, 0, 960]],
  [.42, [...SUBJ.tb105, Math.log(452), 90, 0, 960]],
  [2.05, [...SUBJ.board, Math.log(12200), 57, 7, 1225], RUSH],
  [3.25, [...SUBJ.board, Math.log(11500), 60, 3, 1220], soft],
  [4.02, [...SUBJ.see, Math.log(900), 70, -3, 1190], inOut],
  [4.55, [...SUBJ.see, Math.log(860), 70, -5, 1190], soft],
  [5.25, [...SUBJ.call, Math.log(980), 68, -8, 1170], inOut],
  [7.6, [...SUBJ.board, Math.log(12600), 53, 5, 1215], inOut],
  [10.6, [...SUBJ.board, Math.log(10600), 47, 16, 1215], inOut],
];
function camAt(t) {
  const v = keys(t, CAMK, inOut);
  const [sx, sy, sz, ld, el, az, px] = v, d = Math.exp(ld), e = el * D2R, a = az * D2R;
  // forward (screen up) and right on the board for this azimuth; shift the look so the subject lands at px
  const wpp = 2 * d * TANH / H, off = (px - 960) * wpp;
  const look = [sx - Math.cos(a) * off, sy - Math.sin(a) * off, sz];
  const pos = [look[0] + d * Math.cos(e) * Math.sin(a), look[1] - d * Math.cos(e) * Math.cos(a), look[2] + d * Math.sin(e)];
  return { pos, look, fov: FOV, roll: -a, d };
}

// ── helpers ───────────────────────────────────────────────────────────────
const P = S.project;
const mixP = (a, b, q) => [lerp(a[0], b[0], q), lerp(a[1], b[1], q), lerp(a[2], b[2], q)];
const vis = p => p[2] < 1 && p[2] > -1;
function poly3(ctx, pts) { let on = false; ctx.beginPath(); for (const w of pts) { const p = P(w); if (!vis(p)) { on = false; continue; } ctx[on ? 'lineTo' : 'moveTo'](p[0], p[1]); on = true; } }
// 3D arc between world points a, b bulging along +z
function arcPts(a, b, bulge, n = 28, q = 1) {
  const out = [];
  for (let i = 0; i <= n; i++) { const u = i / n * q; out.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + Math.sin(u * Math.PI) * bulge]); }
  return out;
}
// a sheet-space box drawn as its projected quad
function quad(ctx, pl, [x0, y0, x1, y1], pad = 0) {
  const c = [[x0 - pad, y0 - pad], [x1 + pad, y0 - pad], [x1 + pad, y1 + pad], [x0 - pad, y1 + pad]].map(([x, y]) => P(onSheet(pl, x, y)));
  ctx.beginPath(); c.forEach((p, i) => ctx[i ? 'lineTo' : 'moveTo'](p[0], p[1])); ctx.closePath();
  return c;
}
function glowDot(ctx, x, y, r, col, a = 1) {
  ctx.save(); ctx.globalAlpha *= a;
  const g = ctx.createRadialGradient(x, y, 0, x, y, r * 4); g.addColorStop(0, col + '55'); g.addColorStop(1, col + '00');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r * 4, 0, TAU); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x, y, r + 1.5, 0, TAU); ctx.fill();
  ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  ctx.restore();
}
// screen-space link out of the panel: horizontal tangent, then into the target
function link(ctx, ax, ay, bx, by, q, col, lw = 1.4, a = 1, rev = false) {
  if (q <= 0 || a <= 0) return;
  ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = col; ctx.lineWidth = lw;
  const N = 48, u0 = rev ? 1 - q : 0, u1 = rev ? 1 : q;
  ctx.beginPath();
  for (let i = 0; i <= N; i++) { const p = bez(ax, ay, bx, by, lerp(u0, u1, i / N)); ctx[i ? 'lineTo' : 'moveTo'](p[0], p[1]); }
  ctx.stroke(); ctx.restore();
}
const bez = (ax, ay, bx, by, u) => {
  const c1 = [ax + Math.max(120, (bx - ax) * .45), ay], c2 = [bx - (bx - ax) * .25, by], v = 1 - u;
  return [v * v * v * ax + 3 * v * v * u * c1[0] + 3 * v * u * u * c2[0] + u * u * u * bx, v * v * v * ay + 3 * v * v * u * c1[1] + 3 * v * u * u * c2[1] + u * u * u * by];
};

// ── the panel (product UI, English) ────────────────────────────────────────
const PX = 56, PY = 160, PW = 440, PH = 760;
const short = (s, n) => s.length > n ? s.slice(0, n - 1).trimEnd() + '…' : s;
function panel(ctx, t, anchors) {
  const g = pen(ctx), inP = ease(prog(t, .3, .95));
  if (inP <= 0) return;
  const x = PX - (1 - inP) * 520, y = PY;
  g.alpha(inP, () => {
    g.card(x, y, PW, PH, 12);
    // header
    icon.grid(ctx, x + 34, y + 40, 18, C.brand);
    g.text('Linking the set', x + 54, y + 40, font(700, 19, 'display'), C.ink);
    g.text('63 sheets · 2 files', x + PW - 26, y + 41, font(500, 12.5, 'mono'), C.ink3, 'right');
    g.line(x + 22, y + 70, x + PW - 22, y + 70, C.line);

    // section 1 — drawing index; collapses into a one-line summary
    const col = ease(prog(t, ...T_COLLAPSE));
    let yy = y + 98;
    g.label('Drawing index · ID-100', x + 26, yy, C.ink3, 11.5);
    const matched = INDEX.filter(r => t >= MATCH[r.no] + .18).length;
    g.text(`${matched} / ${INDEX.length} matched`, x + PW - 26, yy, font(600, 12.5, 'mono'), matched === INDEX.length ? C.ok : C.ink2, 'right');
    yy += 22;
    const RH = 27 * (1 - col);
    if (col < 1) g.alpha(1 - col, () => {
      INDEX.forEach((r, i) => {
        const ry = yy + i * RH + 13, m = prog(t, MATCH[r.no] + .14, MATCH[r.no] + .3), sorted = prog(t, FLY(r.no)[1] - .2, FLY(r.no)[1] + .1);
        if (m > 0) { g.dot(x + 34, ry, 8, C.okT); g.check(x + 34, ry, 9, C.ok, m); } else g.ring(x + 34, ry, 6.5, C.lineS, 1.3);
        const hot = Math.max(0, 1 - Math.abs(t - MATCH[r.no] - .22) / .22);
        if (hot > 0) g.alpha(hot, () => g.box(x + 16, ry - 12, PW - 32, 24, 6, C.tint));
        g.text(r.no, x + 52, ry + .5, font(600, 13, 'mono'), m > 0 ? C.ink : C.ink3);
        g.text(short(r.title, 27), x + 116, ry + .5, font(500, 12.5), C.ink3);
        if (sorted > 0) g.alpha(ease(sorted), () => g.pill(r.cls, x + PW - 24, ry, '#fff', CLS[r.cls], { mono: true, size: 10, align: 'right', h: 18 }));
        anchors.index[r.no] = [x + PW, ry];
      });
    });
    yy += INDEX.length * RH;
    // summary pills
    g.alpha(col, () => {
      let px = x + 26;
      for (const gr of GROUPS) { px += g.pill(`${gr.cls}  ${gr.n}`, px, yy + 16, '#fff', CLS[gr.cls], { mono: true, size: 11.5, h: 26 }) + 8; }
    });
    yy += 22 + 30 * col;

    // section 2 — inverted index
    const s2 = ease(prog(t, T_TOKEN - .15, T_TOKEN + .35));
    if (s2 > 0) g.alpha(s2, () => {
      ctx.save(); ctx.translate(0, (1 - s2) * 16);
      g.line(x + 22, yy, x + PW - 22, yy, C.line); yy += 30;
      g.label('Inverted index · token → (sheet, box)', x + 26, yy, C.ink3, 11.5); yy += 22;
      const typedN = clamp(Math.floor((t - T_TOKEN) * 14), 0, 3);
      g.input(x + 22, yy, 150, 38, 'W-2'.slice(0, typedN), 'token', { focus: t < 2.6, caret: t < 2.6 && Math.floor(t * 3) % 2 === 0, mono: true, icon: (a, b, s, c) => icon.search(ctx, a, b, s, c), size: 15 });
      const lit = W2.filter(o => t >= W2T[o.no]);
      const n = Math.round(lit.reduce((a, o) => a + o.n * clamp(prog(t, W2T[o.no], W2T[o.no] + .45)), 0));
      g.text(String(n), x + 190, yy + 21, font(700, 34, 'display'), C.ink);
      g.text(`boxes · ${lit.length} sheets`, x + 196 + g.width(String(n), font(700, 34, 'display')), yy + 24, font(500, 13.5), C.ink3);
      anchors.token = [x + 150, yy + 19];
      yy += 56;
      // per-sheet bars — the real counts
      const max = W2[0].n;
      W2.forEach((o, i) => {
        const ry = yy + i * 23 + 10, a = ease(prog(t, W2T[o.no] - .05, W2T[o.no] + .3));
        g.text(o.no, x + 26, ry + .5, font(600, 12, 'mono'), a > 0 ? C.ink2 : C.ink4);
        g.box(x + 86, ry - 4, PW - 170, 8, 4, C.track);
        if (a > 0) g.box(x + 86, ry - 4, Math.max(8, (PW - 170) * o.n / max * a), 8, 4, C.hitNow);
        g.text(`×${Math.round(o.n * clamp(prog(t, W2T[o.no], W2T[o.no] + .45)))}`, x + PW - 26, ry + .5, font(600, 12.5, 'mono'), a > 0 ? C.ink : C.ink4, 'right');
        anchors.w2[o.no] = [x + PW, ry];
      });
      yy += W2.length * 23 + 12;
      ctx.restore();
    });

    // section 3 — references
    const s3 = ease(prog(t, T_SEE - .1, T_SEE + .35));
    if (s3 > 0) g.alpha(s3, () => {
      g.line(x + 22, yy, x + PW - 22, yy, C.line); yy += 28;
      g.label('References', x + 26, yy, C.ink3, 11.5); yy += 26;
      const row = (k, on, col, from, to, sub) => {
        const ry = yy + k * 44;
        g.alpha(on, () => {
          g.dot(x + 32, ry, 5, col);
          g.text(from, x + 46, ry - 7, font(600, 13, 'mono'), C.ink);
          g.text(sub, x + 46, ry + 11, font(500, 12), C.ink3);
          icon.chevron(ctx, x + 214, ry - 6, 12, C.ink4, 'right');
          g.text(to, x + PW - 26, ry - 7, font(600, 13, 'mono'), col, 'right');
        });
      };
      row(0, 1, C.brand, 'SEE ID-113', 'ID-113', 'note on ID-105 → door schedule');
      row(1, ease(prog(t, T_CALL - .1, T_CALL + .3)), '#2f8f8a', '2 / ID-105', 'VIEW 2', 'elevation callout → its view');
      yy += 88;
    });

    // footer — the whole set
    const s4 = ease(prog(t, T_ALL[0], T_ALL[0] + .6));
    if (s4 > 0) g.alpha(s4, () => {
      const fy = y + PH - 58;
      g.line(x + 22, fy - 30, x + PW - 22, fy - 30, C.line);
      const k = ease(prog(t, T_ALL[0], T_ALL[1]));
      const f = font(700, 26, 'display');
      const a1 = String(Math.round(TOKENS.size * k)), a2 = Math.round(TOTAL_BOXES * k).toLocaleString('en-US');
      g.text(a1, x + 26, fy + 4, f, C.ink); let px = x + 30 + g.width(a1, f);
      g.text('codes', px + 2, fy + 6, font(500, 13.5), C.ink3); px += 48 + 14;
      g.text(a2, px, fy + 4, f, C.ink); px += g.width(a2, f) + 6;
      g.text('boxes linked', px, fy + 6, font(500, 13.5), C.ink3);
      g.text('across 14 sheets', x + PW - 26, fy + 6, font(500, 12.5, 'mono'), C.ink3, 'right');
    });
  });
  return inP;
}

// ── the act ───────────────────────────────────────────────────────────────
let gridTex = null;
function draw(ctx, t) {
  S.begin('#f3f1ec');
  // faint data grid under the board
  gridTex ??= S.surface('ln-grid', 1024, 1024, (g, w, h) => {
    g.fillStyle = 'rgba(27,77,143,.22)';
    for (let i = 0; i < 32; i++) for (let j = 0; j < 32; j++) { g.beginPath(); g.arc(i * 32 + 16, j * 32 + 16, 1.6, 0, TAU); g.fill(); }
  }, 'grid');
  S.plane('ln-grid', gridTex, { pos: [0, 0, -60], size: [24000, 24000], opacity: .7 * ease(prog(t, .5, 1.8)), order: -10, blend: true });

  const PL = {};
  for (const { s, no } of SHEETS) {
    const pl = placeAt(no, t); PL[no] = pl;
    const map = no === 'ID-105' ? (img(s.hi) ?? img(s.img)) : no === 'ID-113' ? img(s.img) : (img(s.thumb) ?? img(s.img));
    S.plane('ln-' + no, map, { pos: pl.pos, size: [SW, SH], rot: pl.rot, shadow: .55 });
  }
  const cam = camAt(t);
  const ap = .5 * prog(t, .5, 1.0) * (1 - prog(t, 1.35, 1.95));
  ctx.drawImage(S.render({ ...cam, focus: cam.d, aperture: ap, maxblur: .01 }), 0, 0);

  const g = pen(ctx);
  const closeK = clamp((2600 - cam.d) / 1600);     // 1 when the camera is close to a sheet
  ctx.lineJoin = 'round'; ctx.lineCap = 'round';

  // 1 · title blocks → index
  const anchors = { index: {}, w2: {}, token: null };
  for (const no of ORDER) {
    const pl = PL[no], m = MATCH[no], a = ease(prog(t, m, m + .14)) * (1 - ease(prog(t, FLY(no)[1] + .1, FLY(no)[1] + .6)));
    if (a <= 0) continue;
    ctx.save(); ctx.globalAlpha = a;
    const pop = 1 + (1 - ease(prog(t, m, m + .18))) * .35;
    quad(ctx, pl, TB, (1 - pop) * -60 + 6);
    ctx.fillStyle = 'rgba(27,77,143,.08)'; ctx.fill(); ctx.strokeStyle = C.brand; ctx.lineWidth = no === 'ID-105' && t < .9 ? 4 : 2; ctx.stroke();
    ctx.restore();
  }
  // the opening: read-out on ID-105's title block + ping
  if (t < 1.1) {
    const pl = PL['ID-105'], c = P(onSheet(pl, TB[0], TB[1]));
    const a = 1 - ease(prog(t, .5, .78));
    g.alpha(a, () => {
      const q = quad(ctx, pl, TB, 0).map(p => p.slice(0, 2));
      const [x0, y0] = q[0], [x1, y1] = q[2], bw = x1 - x0, bh = y1 - y0;
      // corner brackets snap in from wide, a scan line crosses the cell once
      const s = 1 - ease(prog(t, 0, .2)), ex = 60 + s * 220, ey = 26 + s * 120, L = 34;
      ctx.save(); ctx.strokeStyle = C.brand; ctx.lineWidth = 4; ctx.lineCap = 'square';
      [[x0 - ex, y0 - ey, 1, 1], [x1 + ex, y0 - ey, -1, 1], [x1 + ex, y1 + ey, -1, -1], [x0 - ex, y1 + ey, 1, -1]].forEach(([x, y, dx, dy]) => {
        ctx.beginPath(); ctx.moveTo(x + dx * L, y); ctx.lineTo(x, y); ctx.lineTo(x, y + dy * L); ctx.stroke();
      });
      const sc = prog(t, .02, .3);
      if (sc > 0 && sc < 1) {
        const sx = lerp(x0, x1, soft(sc)), gr = ctx.createLinearGradient(sx - 160, 0, sx, 0);
        gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, 'rgba(27,77,143,.22)');
        ctx.fillStyle = gr; ctx.fillRect(Math.max(x0, sx - 160), y0, Math.min(160, sx - x0), bh);
        ctx.fillStyle = C.brand; ctx.fillRect(sx - 1.5, y0 - 10, 3, bh + 20);
      }
      ctx.restore();
      // read-out card above the cell
      const la = ease(prog(t, .1, .32)), cx = (x0 + x1) / 2, cy = y0 - 150 - (1 - la) * 16;
      g.alpha(la, () => {
        g.card(cx - 210, cy - 62, 420, 124, 12);
        g.label('Title block · sheet number', cx - 184, cy - 32, C.ink3, 12.5);
        g.text('ID-105', cx - 184, cy + 14, font(700, 40, 'mono'), C.brand);
        g.text('pattern  ID-###', cx + 184, cy + 6, font(500, 15, 'mono'), C.ink3, 'right');
        g.text('→ drawing index', cx + 184, cy + 30, font(600, 15, 'mono'), C.ok, 'right');
        g.line(cx, cy + 62, cx, y0 - ey - 4, C.brand, 2);
      });
    });
  }

  // 2 · group labels
  for (const gr of GROUPS) {
    const a = ease(prog(t, 1.55, 2.1));
    if (a <= 0) continue;
    const p = P(gr.at);
    g.alpha(a * (1 - closeK) * (1 - ease(prog(t, 3.22, 3.45)) * (1 - ease(prog(t, 5.7, 6.3)))), () => {
      g.pill(gr.cls, p[0], p[1] - 4, '#fff', CLS[gr.cls], { mono: true, size: 13, align: 'center', h: 28 });
      g.text(String(gr.n), p[0], p[1] - 40, font(700, 30, 'display'), C.ink, 'center');
    });
  }

  // 5 · every code in the set (drawn under the W-2 network)
  const allA = ease(prog(t, T_ALL[0], T_ALL[1]));
  if (allA > 0) {
    ctx.save();
    ctx.strokeStyle = C.brand; ctx.lineWidth = 1;
    TOKEN_LINKS.forEach((l, i) => {
      if (l.t === 'W-2') return;
      const q = clamp(allA * 1.6 - (i / TOKEN_LINKS.length) * .6);
      if (q <= 0) return;
      const a = onSheet(PL[l.a.no], ...l.a.c), b = onSheet(PL[l.b.no], ...l.b.c);
      ctx.globalAlpha = .2 + .1 * hash(i);
      poly3(ctx, arcPts(a, b, 260 + Math.hypot(b[0] - a[0], b[1] - a[1]) * .18, 24, ease(q))); ctx.stroke();
    });
    ctx.globalAlpha = 1; ctx.fillStyle = C.brand;
    let k = 0;
    for (const [tk, occ] of TOKENS) {
      if (tk === 'W-2') { k += occ.length; continue; }
      for (const o of occ) {
        const q = clamp(allA * 1.5 - (k++ / TOTAL_BOXES) * .5); if (q <= 0) continue;
        const p = P(onSheet(PL[o.no], ...o.c));
        ctx.globalAlpha = .75 * q; ctx.beginPath(); ctx.arc(p[0], p[1], 2.2, 0, TAU); ctx.fill();
      }
    }
    ctx.restore();
  }

  // 3 · W-2: hub over each sheet, a line to every printed box
  const hubs = {};
  for (const o of W2) {
    const t0 = W2T[o.no]; if (t < t0) continue;
    const pl = PL[o.no], hub = onSheet(pl, 1296, 864, 260), hp = P(hub); hubs[o.no] = hp;
    const k = ease(prog(t, t0, t0 + .5));
    ctx.save();
    o.boxes.forEach((b, i) => {
      const q = clamp((k - i / o.boxes.length * .5) * 2); if (q <= 0) return;
      const end = onSheet(pl, ...b.c);
      ctx.globalAlpha = (.55 - .3 * closeK) * q; ctx.strokeStyle = C.hitNow; ctx.lineWidth = 1.1;
      poly3(ctx, [hub, mixP(hub, end, ease(q))]); ctx.stroke();
      if (q >= 1) {
        ctx.globalAlpha = 1;
        const c = quad(ctx, pl, b.box, 3);
        const sz = Math.hypot(c[1][0] - c[0][0], c[1][1] - c[0][1]);
        if (sz > 7) { ctx.fillStyle = C.hit; ctx.fill(); ctx.strokeStyle = C.hitNow; ctx.lineWidth = 2; ctx.stroke(); }
        else { const p = P(end); ctx.fillStyle = C.hitNow; ctx.beginPath(); ctx.arc(p[0], p[1], 2.6, 0, TAU); ctx.fill(); }
      }
    });
    ctx.restore();
  }

  // 4a · SEE ID-113 → the door schedule sheet
  const seeA = ease(prog(t, T_SEE, T_SEE + .2));
  if (seeA > 0) {
    const pl = PL['ID-105'], tgt = PL['ID-113'];
    ctx.save(); ctx.globalAlpha = seeA;
    quad(ctx, pl, SEE.box, 5 + (1 - seeA) * 20); ctx.fillStyle = 'rgba(27,77,143,.1)'; ctx.fill(); ctx.strokeStyle = C.brand; ctx.lineWidth = 2.4; ctx.stroke();
    const a = onSheet(pl, (SEE.box[0] + SEE.box[2]) / 2, SEE.box[1] - 6), b = onSheet(tgt, (TB[0] + TB[2]) / 2, TB[1]);
    const q = ease(prog(t, ...T_SEE_ARC));
    if (q > 0) {
      const pts = arcPts(a, b, 900, 48, q);
      ctx.strokeStyle = C.brand; ctx.lineWidth = 2.6; ctx.setLineDash([]); poly3(ctx, pts); ctx.stroke();
      const head = P(pts[pts.length - 1]); if (vis(head) && q < 1) glowDot(ctx, head[0], head[1], 5, C.brand);
    }
    // the target lights up
    const hit = ease(prog(t, T_SEE_ARC[1] - .05, T_SEE_ARC[1] + .3));
    if (hit > 0) {
      ctx.globalAlpha = hit; quad(ctx, tgt, [0, 0, 2592, 1728], 0); ctx.strokeStyle = C.brand; ctx.lineWidth = 2; ctx.stroke();
      quad(ctx, tgt, TB, 6); ctx.fillStyle = 'rgba(27,77,143,.12)'; ctx.fill(); ctx.lineWidth = 2; ctx.stroke();
    }
    ctx.restore();
    const lp = P(onSheet(pl, SEE.box[2] + 14, (SEE.box[1] + SEE.box[3]) / 2));
    g.alpha(seeA * ease(prog(t, T_SEE + .1, T_SEE + .35)) * (1 - prog(t, 5.6, 6.2)), () => {
      g.pill('SEE ID-113  →  DOOR SCHEDULE', lp[0] + 10, lp[1], '#fff', C.brand, { mono: true, size: 13, h: 30 });
    });
    if (hit > 0) {
      const tp = P(onSheet(tgt, 1296, 1728 + 70));
      g.alpha(hit * (1 - closeK * .0), () => g.pill('ID-113 · DOOR SCHEDULE', tp[0], tp[1] + 14, '#fff', C.brand, { mono: true, size: 12, align: 'center', h: 26 }));
    }
  }
  // 4b · elevation callout → its view
  const ca = ease(prog(t, T_CALL, T_CALL + .2));
  if (ca > 0) {
    const pl = PL['ID-105'], TEAL = '#2f8f8a';
    ctx.save(); ctx.globalAlpha = ca;
    const c = P(onSheet(pl, ...CALLOUT.c)), e = P(onSheet(pl, CALLOUT.c[0] + CALLOUT.r, CALLOUT.c[1]));
    const r = Math.hypot(e[0] - c[0], e[1] - c[1]) * (1 + (1 - ca) * .8);
    ctx.strokeStyle = TEAL; ctx.lineWidth = 2.4; ctx.fillStyle = 'rgba(47,143,138,.1)';
    ctx.beginPath(); ctx.arc(c[0], c[1], r, 0, TAU); ctx.fill(); ctx.stroke();
    quad(ctx, pl, CALLOUT.num, 3); ctx.fillStyle = 'rgba(47,143,138,.25)'; ctx.fill(); ctx.stroke();
    const a = onSheet(pl, (CALLOUT.num[0] + CALLOUT.num[2]) / 2, CALLOUT.num[1] - 4), b = onSheet(pl, CALLOUT.title[0], (CALLOUT.title[1] + CALLOUT.title[3]) / 2);
    const q = ease(prog(t, ...T_CALL_ARC));
    if (q > 0) { const pts = arcPts(a, b, 90, 32, q); poly3(ctx, pts); ctx.lineWidth = 2.4; ctx.stroke(); const hd = P(pts[pts.length - 1]); if (q < 1) glowDot(ctx, hd[0], hd[1], 4.5, TEAL); }
    const v = ease(prog(t, T_CALL_ARC[1] - .05, T_CALL_ARC[1] + .2));
    if (v > 0) { ctx.globalAlpha = ca * v; quad(ctx, pl, CALLOUT.title, 6); ctx.fillStyle = 'rgba(47,143,138,.1)'; ctx.fill(); ctx.lineWidth = 2.4; ctx.stroke(); }
    ctx.restore();
    const lp = P(onSheet(pl, CALLOUT.title[2] + 12, (CALLOUT.title[1] + CALLOUT.title[3]) / 2));
    g.alpha(v * (1 - prog(t, 5.6, 6.2)), () => g.pill('VIEW 2 · OFFICE ELEVATION', lp[0] + 8, lp[1], '#fff', TEAL, { mono: true, size: 13, h: 30 }));
  }

  // W-2 hub chips (over everything on the board)
  for (const o of W2) {
    const hp = hubs[o.no]; if (!hp) continue;
    const a = ease(prog(t, W2T[o.no], W2T[o.no] + .25));
    const n = Math.round(o.n * clamp(prog(t, W2T[o.no], W2T[o.no] + .45)));
    g.at(hp[0], hp[1], () => {
      glowDot(ctx, 0, 0, 5, C.hitNow);
      g.pill(`W-2 ×${n}`, 0, -24, '#fff', C.hitNow, { mono: true, size: 12, align: 'center', h: 24 });
    }, { s: .7 + .3 * a, a: a * (1 - closeK * .6) });
  }

  // panel + its links into the board (drawn last: UI on top)
  const pa = panel(ctx, t, anchors);
  if (pa > 0) {
    // index lines: title block → row
    for (const no of ORDER) {
      const m = MATCH[no], an = anchors.index[no]; if (!an || no === 'ID-105' && t < .3) continue;
      const q = ease(prog(t, Math.max(m, .3), Math.max(m, .3) + .22)), a = 1 - ease(prog(t, FLY(no)[1] - .1, FLY(no)[1] + .4));
      if (q <= 0 || a <= 0) continue;
      const p = P(onSheet(PL[no], TB[0], (TB[1] + TB[3]) / 2));
      link(ctx, an[0], an[1], p[0], p[1], q, C.brand, 1.5, a * pa * .9, true);
      const head = bez(an[0], an[1], p[0], p[1], 1 - q);
      if (q < 1) glowDot(ctx, head[0], head[1], 3.5, C.brand, a);
    }
    // W-2 rows → hubs
    for (const o of W2) {
      const an = anchors.w2[o.no], hp = hubs[o.no]; if (!an || !hp) continue;
      const q = ease(prog(t, W2T[o.no], W2T[o.no] + .35));
      link(ctx, an[0], an[1], hp[0], hp[1] + 4, q, C.hitNow, 1.3, .55 * pa * (1 - closeK * .7));
      g.dot(an[0], an[1], 3.5, C.hitNow);
    }
  }
}

export default {
  draw,
  mb: t => (t > .44 && t < 1.9) || (t > 3.28 && t < 4.0) ? 8 : (t > 4.5 && t < 6.4) ? 5 : 1,
};
