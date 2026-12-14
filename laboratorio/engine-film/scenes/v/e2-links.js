// SCENE 2 — LINKS, vertical 9:16 (15.62 → 24.8, 9.18 s). Same beats, clock and real data as scenes/e2-links.js,
// re-composed for a tall frame: the drawing index sits ABOVE the sheet network, the W-2 per-sheet chart BELOW it,
// and every link runs vertically between them.
// 0.00  macro on ID-105's title block: the sheet number is boxed (pattern ID-###), read-out card above it
// 0.25  the camera rushes back through a tall unsorted cloud; the index card drops in on top and every title-block
//       number is matched to its row (ID-100's printed index); the sheets land in PLAN 2×2 · SCHED · ELEV 3×3
// 2.15  the index folds into PLAN 4 · ELEV 9 · SCHED 1; the inverted-index card rises from the bottom: token "W-2",
//       a column per sheet with the real counts (×27 ×20 ×12 …), each column wired up to its sheet's hub
// 3.30  push in on ID-105: "SEE ID-113" links to the door schedule (the References section opens on top)
// 4.40  the key-plan callout (2 / ID-105) links to the title of view 2
// 5.30  pull back: every material code in the set joins the network (47 codes, 654 boxes)
import { C, font } from '../../lib/brand.js';
import { clamp, ease, lerp, prog, hash, soft, keys, bezier, inOut, TAU } from '../../lib/core.js';
import { W, H } from '../../lib/flat.js';
import { pen, icon } from '../../lib/ui.js';
import { HERO, img } from '../../lib/real.js';
import * as S from '../../lib/stage.js';
import { TB, CLS, INDEX, ORDER, TOKENS, TOTAL_BOXES, W2, TOKEN_LINKS, SEE, CALLOUT, onSheet, SW, SH } from '../../lib/links-net.js';
import { VSLOT, VGROUPS, VCLOUD } from '../../lib/v-links-net.js';

const FOV = 30, TANH = Math.tan(FOV / 2 * Math.PI / 180), D2R = Math.PI / 180;
const RUSH = bezier(.5, 0, .12, 1);
const TEAL = '#2f8f8a';

// ── timing (identical to the horizontal scene) ─────────────────────────────
const MATCH = Object.fromEntries(ORDER.map((no, k) => [no, k === 0 ? 0 : .64 + (k - 1) * .07]));
const FLY = no => no === 'ID-105' ? [.78, 1.7] : [MATCH[no] + .22, MATCH[no] + .95];
const T_COLLAPSE = [2.15, 2.55], T_TOKEN = 2.3;
const W2T = Object.fromEntries(W2.map((o, i) => [o.no, 2.5 + i * .07]));
const T_SEE = 3.72, T_SEE_ARC = [3.88, 4.6], T_CALL = 4.6, T_CALL_ARC = [4.72, 5.12], T_ALL = [5.5, 7.6];

// ── sheet placement ───────────────────────────────────────────────────────
function placeAt(no, t) {
  const c = VCLOUD[no], e = VSLOT[no], [a, b] = FLY(no), q = inOut(prog(t, a, b));
  const lift = Math.sin(q * Math.PI) * 300;
  return { pos: [lerp(c.pos[0], e[0], q), lerp(c.pos[1], e[1], q), lerp(c.pos[2], e[2], q) + lift], rot: c.rot.map(r => r * (1 - q)), q };
}

// ── camera rig: subject, log distance, elevation, azimuth; the subject lands at screen (540, py) ──
const SUBJ = {
  tb105: onSheet(VCLOUD['ID-105'], (TB[0] + TB[2]) / 2, (TB[1] + TB[3]) / 2),
  board: [0, 0, 0],
  see: onSheet({ pos: VSLOT['ID-105'], rot: [0, 0, 0] }, (SEE.box[0] + SEE.box[2]) / 2, (SEE.box[1] + SEE.box[3]) / 2 + 40),
  call: onSheet({ pos: VSLOT['ID-105'], rot: [0, 0, 0] }, 470, 330),
};
const CAMK = [
  [0, [...SUBJ.tb105, Math.log(760), 90, 0, 1060]],
  [.42, [...SUBJ.tb105, Math.log(700), 90, 0, 1060]],
  [2.05, [...SUBJ.board, Math.log(17800), 60, 6, 1010], RUSH],
  [3.25, [...SUBJ.board, Math.log(19600), 54, 3, 700], soft],
  [4.02, [...SUBJ.see, Math.log(980), 70, -3, 780], inOut],
  [4.55, [...SUBJ.see, Math.log(920), 70, -5, 780], soft],
  [5.25, [...SUBJ.call, Math.log(1350), 68, -8, 780], inOut],
  [7.6, [...SUBJ.board, Math.log(19800), 52, 5, 700], inOut],
  [10.6, [...SUBJ.board, Math.log(18200), 47, 13, 705], inOut],
];
function camAt(t) {
  const [sx, sy, sz, ld, el, az, py] = keys(t, CAMK, inOut);
  const d = Math.exp(ld), e = el * D2R, a = az * D2R;
  // forward on the board (screen up) for this azimuth; move the look point so the subject sits at py
  const wpp = 2 * d * TANH / H, off = (H / 2 - py) * wpp / Math.max(.4, Math.sin(e));
  const look = [sx + Math.sin(a) * off, sy - Math.cos(a) * off, sz];
  const pos = [look[0] + d * Math.cos(e) * Math.sin(a), look[1] - d * Math.cos(e) * Math.cos(a), look[2] + d * Math.sin(e)];
  return { pos, look, fov: FOV, roll: -a, d };
}

// ── helpers ───────────────────────────────────────────────────────────────
const P = S.project;
const mixP = (a, b, q) => [lerp(a[0], b[0], q), lerp(a[1], b[1], q), lerp(a[2], b[2], q)];
const vis = p => p[2] < 1 && p[2] > -1;
function poly3(ctx, pts) { let on = false; ctx.beginPath(); for (const w of pts) { const p = P(w); if (!vis(p)) { on = false; continue; } ctx[on ? 'lineTo' : 'moveTo'](p[0], p[1]); on = true; } }
function arcPts(a, b, bulge, n = 28, q = 1) {
  const out = [];
  for (let i = 0; i <= n; i++) { const u = i / n * q; out.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) + Math.sin(u * Math.PI) * bulge]); }
  return out;
}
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
// vertical-tangent link between a card and the board (cards are drawn over its start)
const bez = (ax, ay, bx, by, u) => {
  const c1 = [ax, ay + (by - ay) * .5], c2 = [bx, by - (by - ay) * .3], v = 1 - u;
  return [v * v * v * ax + 3 * v * v * u * c1[0] + 3 * v * u * u * c2[0] + u * u * u * bx, v * v * v * ay + 3 * v * v * u * c1[1] + 3 * v * u * u * c2[1] + u * u * u * by];
};
function link(ctx, ax, ay, bx, by, q, col, lw = 1.6, a = 1, rev = false) {
  if (q <= 0 || a <= 0) return;
  ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = col; ctx.lineWidth = lw;
  const N = 48, u0 = rev ? 1 - q : 0, u1 = rev ? 1 : q;
  ctx.beginPath();
  for (let i = 0; i <= N; i++) { const p = bez(ax, ay, bx, by, lerp(u0, u1, i / N)); ctx[i ? 'lineTo' : 'moveTo'](p[0], p[1]); }
  ctx.stroke(); ctx.restore();
}
function fit(g, s, f, maxW) {
  if (g.width(s, f) <= maxW) return s;
  while (s.length > 1 && g.width(s + '…', f) > maxW) s = s.slice(0, -1);
  return s.trimEnd() + '…';
}

// ── cards (product UI, English) ────────────────────────────────────────────
const X = 60, CWD = 960;
// top card: header + drawing index (expanded) → sorted groups → references → the whole set
function topLayout(t) {
  const inP = ease(prog(t, .3, .9)), col = ease(prog(t, ...T_COLLAPSE));
  const refs = ease(prog(t, T_SEE - .1, T_SEE + .35)), tot = ease(prog(t, T_ALL[0], T_ALL[0] + .55));
  // sections hand over one after the other (no cross-fade of two texts in the same place)
  const idxOut = ease(prog(t, 2.1, 2.28)), pIn = ease(prog(t, 2.28, 2.52));
  const pOut = ease(prog(t, T_SEE - .3, T_SEE - .08)), rIn = ease(prog(t, T_SEE - .08, T_SEE + .3)), rOut = ease(prog(t, T_ALL[0] - .2, T_ALL[0])), tIn = ease(prog(t, T_ALL[0], T_ALL[0] + .5));
  const content = tot > 0 ? lerp(172, 120, tot) : lerp(78, 172, refs);
  const h = lerp(452, 92 + content, col);
  const y = 110 - (1 - inP) * 90;
  return { inP, col, refs, tot, h, y, idxOut, pIn, pOut, rIn, rOut, tIn };
}
const ROW_H = 40;
const rowPos = (i, L) => {
  const c = i < 7 ? 0 : 1, r = i % 7;
  return { x: X + 24 + c * 468, y: L.y + 168 + r * ROW_H, w: 444, c, r };
};
function topCard(ctx, t, L) {
  const g = pen(ctx);
  if (L.inP <= 0) return;
  const x = X, y = L.y;
  g.alpha(L.inP, () => {
    g.card(x, y, CWD, L.h, 16);
    icon.grid(ctx, x + 40, y + 46, 26, C.brand);
    g.text('Linking the set', x + 68, y + 46, font(700, 32, 'display'), C.ink);
    g.text('63 sheets · 2 files', x + CWD - 30, y + 48, font(500, 21, 'mono'), C.ink3, 'right');
    g.line(x + 24, y + 88, x + CWD - 24, y + 88, C.line);
    const yc = y + 92;
    g.clip(x, yc, CWD, L.h - 92, () => {
      // drawing index — folds away
      if (L.idxOut < 1) g.alpha(1 - L.idxOut, () => {
        ctx.save(); ctx.translate(0, -L.col * 60);
        const matched = INDEX.filter(r => t >= MATCH[r.no] + .18).length;
        g.label('Drawing index · ID-100', x + 30, yc + 34, C.ink3, 19);
        g.text(`${matched} / ${INDEX.length} matched`, x + CWD - 30, yc + 35, font(600, 21, 'mono'), matched === INDEX.length ? C.ok : C.ink2, 'right');
        INDEX.forEach((r, i) => {
          const R = rowPos(i, L), ry = R.y, m = prog(t, MATCH[r.no] + .14, MATCH[r.no] + .3), sorted = prog(t, FLY(r.no)[1] - .2, FLY(r.no)[1] + .1);
          const hot = Math.max(0, 1 - Math.abs(t - MATCH[r.no] - .22) / .22);
          if (hot > 0) g.alpha(hot, () => g.box(R.x - 8, ry - 18, R.w + 16, 36, 8, C.tint));
          if (m > 0) { g.dot(R.x + 14, ry, 12, C.okT); g.check(R.x + 14, ry, 13, C.ok, m); } else g.ring(R.x + 14, ry, 9, C.lineS, 1.6);
          g.text(r.no, R.x + 36, ry + .5, font(600, 22, 'mono'), m > 0 ? C.ink : C.ink3);
          const pw = sorted > 0 ? g.width(r.cls, font(600, 17, 'mono')) + 30 : 0;
          g.text(fit(g, r.title, font(500, 19), R.w - 128 - 86), R.x + 128, ry + .5, font(500, 19), C.ink3);
          if (sorted > 0) g.alpha(ease(sorted), () => g.pill(r.cls, R.x + R.w, ry, '#fff', CLS[r.cls], { mono: true, size: 17, align: 'right', h: 28 }));
          void pw;
        });
        ctx.restore();
      });
      // sorted groups
      const pa = L.pIn * (1 - L.pOut);
      if (pa > 0) g.alpha(pa, () => {
        const py = yc + 40;
        g.label('Sorted by title', x + 30, py, C.ink3, 19);
        let px = x + CWD - 30;
        for (const cls of ['SCHED', 'ELEV', 'PLAN']) {
          const gr = VGROUPS.find(v => v.cls === cls);
          const s = `${gr.cls}  ${gr.n}`;
          px -= g.pill(s, px, py, '#fff', CLS[gr.cls], { mono: true, size: 20, h: 40, align: 'right' }) + 12;
        }
      });
      // references
      const ra = L.rIn * (1 - L.rOut);
      if (ra > 0) g.alpha(ra, () => {
        g.label('References', x + 30, yc + 32, C.ink3, 19);
        const row = (k, on, colr, from, sub, to) => {
          const ry = yc + 80 + k * 56;
          g.alpha(on, () => {
            ctx.save(); ctx.translate((1 - on) * 30, 0);
            g.dot(x + 38, ry, 7, colr);
            g.text(from, x + 60, ry, font(700, 24, 'mono'), C.ink);
            g.text(sub, x + 60 + g.width(from, font(700, 24, 'mono')) + 18, ry + 1, font(500, 21), C.ink3);
            icon.chevron(ctx, x + CWD - 30 - g.width(to, font(700, 24, 'mono')) - 22, ry, 18, C.ink4, 'right');
            g.text(to, x + CWD - 30, ry, font(700, 24, 'mono'), colr, 'right');
            ctx.restore();
          });
        };
        row(0, 1, C.brand, 'SEE ID-113', 'note → door schedule', 'ID-113');
        row(1, ease(prog(t, T_CALL - .1, T_CALL + .3)), TEAL, '2 / ID-105', 'callout → its view', 'VIEW 2');
      });
      // the whole set
      if (L.tIn > 0) g.alpha(L.tIn, () => {
        const k = ease(prog(t, T_ALL[0], T_ALL[1])), by = yc + 62 + (1 - L.tIn) * 14;
        const f = font(700, 60, 'display');
        const a1 = String(Math.round(TOKENS.size * k)), a2 = Math.round(TOTAL_BOXES * k).toLocaleString('en-US');
        let px = x + 30;
        g.text(a1, px, by, f, C.ink); px += g.width(a1, f) + 12;
        g.text('codes', px, by + 10, font(500, 24), C.ink3); px += g.width('codes', font(500, 24)) + 40;
        g.text(a2, px, by, f, C.brand); px += g.width(a2, f) + 12;
        g.text('boxes linked', px, by + 10, font(500, 24), C.ink3);
        g.text('14 sheets', x + CWD - 30, by + 10, font(600, 22, 'mono'), C.ink2, 'right');
      });
    });
  });
}
// bottom card: the inverted index — token W-2 and one column per sheet with its real count
const BY1 = 1512, BH = 404;
function botLayout(t) {
  const s2 = ease(prog(t, T_TOKEN - .15, T_TOKEN + .4));
  return { s2, y: BY1 - BH + (1 - s2) * 120 };
}
const colX = i => X + 30 + (i + .5) * (CWD - 60) / W2.length;
const BAR_B = 336, BAR_H = 128;
function botCard(ctx, t, B) {
  const g = pen(ctx);
  if (B.s2 <= 0) return;
  const x = X, y = B.y;
  g.alpha(B.s2, () => {
    g.card(x, y, CWD, BH, 16);
    g.label('Inverted index · token → (sheet, box)', x + 30, y + 40, C.ink3, 19);
    const typedN = clamp(Math.floor((t - T_TOKEN) * 14), 0, 3);
    g.input(x + 24, y + 70, 200, 62, 'W-2'.slice(0, typedN), 'token', { focus: t < 2.6, caret: t < 2.6 && Math.floor(t * 3) % 2 === 0, mono: true, icon: (a, b, s, c) => icon.search(ctx, a, b, s, c), size: 28 });
    const lit = W2.filter(o => t >= W2T[o.no]);
    const n = Math.round(lit.reduce((a, o) => a + o.n * clamp(prog(t, W2T[o.no], W2T[o.no] + .45)), 0));
    const f = font(700, 66, 'display');
    g.text(String(n), x + 252, y + 103, f, C.ink);
    g.text('boxes', x + 262 + g.width(String(n), f), y + 92, font(600, 24), C.ink2);
    g.text(`on ${lit.length} sheets`, x + 262 + g.width(String(n), f), y + 120, font(500, 21), C.ink3);
    g.text('W-2 · walnut wall finish', x + CWD - 30, y + 103, font(500, 19, 'mono'), C.ink3, 'right');
    // the chart
    const max = W2[0].n;
    g.line(x + 24, y + BAR_B, x + CWD - 24, y + BAR_B, C.line);
    W2.forEach((o, i) => {
      const cx = colX(i), a = ease(prog(t, W2T[o.no] - .05, W2T[o.no] + .35)), cnt = Math.round(o.n * clamp(prog(t, W2T[o.no], W2T[o.no] + .45)));
      const bh = Math.max(6, BAR_H * o.n / max * a);
      g.box(cx - 25, y + BAR_B - BAR_H, 50, BAR_H, 8, 'rgba(232,236,239,.55)');
      if (a > 0) g.box(cx - 25, y + BAR_B - bh, 50, bh, 8, C.hitNow);
      g.text(`×${cnt}`, cx, y + BAR_B - bh - 18, font(700, 21, 'mono'), a > 0 ? C.ink : C.ink4, 'center');
      g.text(o.no, cx, y + BAR_B + 26, font(600, 18, 'mono'), a > 0 ? C.ink2 : C.ink4, 'center');
    });
  });
}

// ── the act ───────────────────────────────────────────────────────────────
let gridTex = null;
function draw(ctx, t) {
  S.begin('#f3f1ec');
  gridTex ??= S.surface('vl-grid', 1024, 1024, (g) => {
    g.fillStyle = 'rgba(27,77,143,.22)';
    for (let i = 0; i < 32; i++) for (let j = 0; j < 32; j++) { g.beginPath(); g.arc(i * 32 + 16, j * 32 + 16, 1.6, 0, TAU); g.fill(); }
  }, 'grid');
  S.plane('vl-grid', gridTex, { pos: [0, 0, -60], size: [30000, 30000], opacity: .7 * ease(prog(t, .5, 1.8)), order: -10, blend: true });

  const PL = {};
  for (const s of HERO) {
    const no = s.no, pl = placeAt(no, t); PL[no] = pl;
    const map = no === 'ID-105' ? (img(s.hi) ?? img(s.img)) : no === 'ID-113' ? img(s.img) : (img(s.thumb) ?? img(s.img));
    S.plane('vl-' + no, map, { pos: pl.pos, size: [SW, SH], rot: pl.rot, shadow: .55 });
  }
  const cam = camAt(t);
  const ap = .5 * prog(t, .5, 1.0) * (1 - prog(t, 1.35, 1.95));
  ctx.drawImage(S.render({ ...cam, focus: cam.d, aperture: ap, maxblur: .01 }), 0, 0);

  const g = pen(ctx);
  const closeK = clamp((2800 - cam.d) / 1700);
  ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const L = topLayout(t), B = botLayout(t);

  // 1 · title blocks → index
  for (const no of ORDER) {
    const pl = PL[no], m = MATCH[no], a = ease(prog(t, m, m + .14)) * (1 - ease(prog(t, FLY(no)[1] + .1, FLY(no)[1] + .6)));
    if (a <= 0) continue;
    ctx.save(); ctx.globalAlpha = a;
    const pop = 1 + (1 - ease(prog(t, m, m + .18))) * .35;
    quad(ctx, pl, TB, (1 - pop) * -60 + 6);
    ctx.fillStyle = 'rgba(27,77,143,.08)'; ctx.fill(); ctx.strokeStyle = C.brand; ctx.lineWidth = no === 'ID-105' && t < .9 ? 5 : 2.4; ctx.stroke();
    ctx.restore();
  }
  // the opening: read-out on ID-105's title block
  if (t < 1.1) {
    const pl = PL['ID-105'];
    const a = 1 - ease(prog(t, .5, .78));
    g.alpha(a, () => {
      const q = quad(ctx, pl, TB, 0).map(p => p.slice(0, 2));
      const [x0, y0] = q[0], [x1, y1] = q[2], bh = y1 - y0;
      const s = 1 - ease(prog(t, 0, .2)), ex = 40 + s * 160, ey = 30 + s * 140, BL = 46;
      ctx.save(); ctx.strokeStyle = C.brand; ctx.lineWidth = 5; ctx.lineCap = 'square';
      [[x0 - ex, y0 - ey, 1, 1], [x1 + ex, y0 - ey, -1, 1], [x1 + ex, y1 + ey, -1, -1], [x0 - ex, y1 + ey, 1, -1]].forEach(([x, y, dx, dy]) => {
        ctx.beginPath(); ctx.moveTo(x + dx * BL, y); ctx.lineTo(x, y); ctx.lineTo(x, y + dy * BL); ctx.stroke();
      });
      const sc = prog(t, .02, .3);
      if (sc > 0 && sc < 1) {
        const sx = lerp(x0, x1, soft(sc)), gr = ctx.createLinearGradient(sx - 200, 0, sx, 0);
        gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, 'rgba(27,77,143,.22)');
        ctx.fillStyle = gr; ctx.fillRect(Math.max(x0, sx - 200), y0, Math.min(200, sx - x0), bh);
        ctx.fillStyle = C.brand; ctx.fillRect(sx - 2, y0 - 12, 4, bh + 24);
      }
      ctx.restore();
      const la = ease(prog(t, .1, .32)), cx = 540, cy = y0 - ey - 300 - (1 - la) * 20;
      g.alpha(la, () => {
        g.card(cx - 330, cy - 104, 660, 208, 16);
        g.label('Title block · sheet number', cx - 296, cy - 58, C.ink3, 20);
        g.text('ID-105', cx - 296, cy + 26, font(700, 76, 'mono'), C.brand);
        g.text('pattern  ID-###', cx + 296, cy + 6, font(500, 23, 'mono'), C.ink3, 'right');
        g.text('→ drawing index', cx + 296, cy + 44, font(600, 23, 'mono'), C.ok, 'right');
        g.line(cx, cy + 104, cx, y0 - ey - 6, C.brand, 2.5);
      });
    });
  }

  // 2 · group labels
  for (const gr of VGROUPS) {
    const a = ease(prog(t, 1.55, 2.1));
    if (a <= 0) continue;
    const p = P(gr.at);
    g.alpha(a * (1 - closeK) * (1 - ease(prog(t, 3.22, 3.45)) * (1 - ease(prog(t, 5.7, 6.3)))), () => {
      const w = g.pill(gr.cls, p[0], p[1], '#fff', CLS[gr.cls], { mono: true, size: 18, h: 34 });
      g.text(String(gr.n), p[0] + w + 10, p[1] + 1, font(700, 32, 'display'), C.ink);
    });
  }

  // 5 · every code in the set (under the W-2 network)
  const allA = ease(prog(t, T_ALL[0], T_ALL[1]));
  if (allA > 0) {
    ctx.save();
    ctx.strokeStyle = C.brand; ctx.lineWidth = 1.1;
    TOKEN_LINKS.forEach((l, i) => {
      if (l.t === 'W-2') return;
      const q = clamp(allA * 1.6 - (i / TOKEN_LINKS.length) * .6);
      if (q <= 0) return;
      const a = onSheet(PL[l.a.no], ...l.a.c), b = onSheet(PL[l.b.no], ...l.b.c);
      ctx.globalAlpha = .22 + .1 * hash(i);
      poly3(ctx, arcPts(a, b, 300 + Math.hypot(b[0] - a[0], b[1] - a[1]) * .18, 24, ease(q))); ctx.stroke();
    });
    ctx.globalAlpha = 1; ctx.fillStyle = C.brand;
    let k = 0;
    for (const [tk, occ] of TOKENS) {
      if (tk === 'W-2') { k += occ.length; continue; }
      for (const o of occ) {
        const q = clamp(allA * 1.5 - (k++ / TOTAL_BOXES) * .5); if (q <= 0) continue;
        const p = P(onSheet(PL[o.no], ...o.c));
        ctx.globalAlpha = .8 * q; ctx.beginPath(); ctx.arc(p[0], p[1], 2.6, 0, TAU); ctx.fill();
      }
    }
    ctx.restore();
  }

  // 3 · W-2: a hub over each sheet, a line to every printed box
  const hubs = {};
  for (const o of W2) {
    const t0 = W2T[o.no]; if (t < t0) continue;
    const pl = PL[o.no], hub = onSheet(pl, 1296, 864, 150), hp = P(hub); hubs[o.no] = hp;
    const k = ease(prog(t, t0, t0 + .5));
    ctx.save();
    o.boxes.forEach((b, i) => {
      const q = clamp((k - i / o.boxes.length * .5) * 2); if (q <= 0) return;
      const end = onSheet(pl, ...b.c);
      ctx.globalAlpha = (.6 - .3 * closeK) * q; ctx.strokeStyle = C.hitNow; ctx.lineWidth = 1.3;
      poly3(ctx, [hub, mixP(hub, end, ease(q))]); ctx.stroke();
      if (q >= 1) {
        ctx.globalAlpha = 1;
        const c = quad(ctx, pl, b.box, 3);
        const sz = Math.hypot(c[1][0] - c[0][0], c[1][1] - c[0][1]);
        if (sz > 7) { ctx.fillStyle = C.hit; ctx.fill(); ctx.strokeStyle = C.hitNow; ctx.lineWidth = 2.4; ctx.stroke(); }
        else { const p = P(end); ctx.fillStyle = C.hitNow; ctx.beginPath(); ctx.arc(p[0], p[1], 3, 0, TAU); ctx.fill(); }
      }
    });
    ctx.restore();
  }

  // 4a · SEE ID-113 → the door schedule sheet
  const seeA = ease(prog(t, T_SEE, T_SEE + .2));
  if (seeA > 0) {
    const pl = PL['ID-105'], tgt = PL['ID-113'];
    ctx.save(); ctx.globalAlpha = seeA;
    quad(ctx, pl, SEE.box, 5 + (1 - seeA) * 20); ctx.fillStyle = 'rgba(27,77,143,.1)'; ctx.fill(); ctx.strokeStyle = C.brand; ctx.lineWidth = 3; ctx.stroke();
    const a = onSheet(pl, (SEE.box[0] + SEE.box[2]) / 2, SEE.box[1] - 6), b = onSheet(tgt, (TB[0] + TB[2]) / 2, TB[1]);
    const q = ease(prog(t, ...T_SEE_ARC));
    if (q > 0) {
      const pts = arcPts(a, b, 900, 48, q);
      ctx.strokeStyle = C.brand; ctx.lineWidth = 3; poly3(ctx, pts); ctx.stroke();
      const head = P(pts[pts.length - 1]); if (vis(head) && q < 1) glowDot(ctx, head[0], head[1], 6, C.brand);
    }
    const hit = ease(prog(t, T_SEE_ARC[1] - .05, T_SEE_ARC[1] + .3));
    if (hit > 0) {
      ctx.globalAlpha = hit; quad(ctx, tgt, [0, 0, 2592, 1728], 0); ctx.strokeStyle = C.brand; ctx.lineWidth = 2.4; ctx.stroke();
      quad(ctx, tgt, TB, 6); ctx.fillStyle = 'rgba(27,77,143,.12)'; ctx.fill(); ctx.lineWidth = 2.4; ctx.stroke();
    }
    ctx.restore();
    const lp = P(onSheet(pl, (SEE.box[0] + SEE.box[2]) / 2, SEE.box[3]));
    g.alpha(seeA * ease(prog(t, T_SEE + .1, T_SEE + .35)) * (1 - prog(t, 5.6, 6.2)), () => {
      g.pill('SEE ID-113  →  DOOR SCHEDULE', lp[0], lp[1] + 44, '#fff', C.brand, { mono: true, size: 21, h: 44, align: 'center' });
    });
    if (hit > 0) {
      const tp = P(onSheet(tgt, 1296, 1728 + 60));
      g.alpha(hit, () => g.pill('ID-113 · DOOR SCHEDULE', tp[0], tp[1] + 18, '#fff', C.brand, { mono: true, size: 18, align: 'center', h: 34 }));
    }
  }
  // 4b · elevation callout → its view
  const ca = ease(prog(t, T_CALL, T_CALL + .2));
  if (ca > 0) {
    const pl = PL['ID-105'];
    ctx.save(); ctx.globalAlpha = ca;
    const c = P(onSheet(pl, ...CALLOUT.c)), e = P(onSheet(pl, CALLOUT.c[0] + CALLOUT.r, CALLOUT.c[1]));
    const r = Math.hypot(e[0] - c[0], e[1] - c[1]) * (1 + (1 - ca) * .8);
    ctx.strokeStyle = TEAL; ctx.lineWidth = 3; ctx.fillStyle = 'rgba(47,143,138,.1)';
    ctx.beginPath(); ctx.arc(c[0], c[1], r, 0, TAU); ctx.fill(); ctx.stroke();
    quad(ctx, pl, CALLOUT.num, 3); ctx.fillStyle = 'rgba(47,143,138,.25)'; ctx.fill(); ctx.stroke();
    const a = onSheet(pl, (CALLOUT.num[0] + CALLOUT.num[2]) / 2, CALLOUT.num[1] - 4), b = onSheet(pl, CALLOUT.title[0], (CALLOUT.title[1] + CALLOUT.title[3]) / 2);
    const q = ease(prog(t, ...T_CALL_ARC));
    if (q > 0) { const pts = arcPts(a, b, 90, 32, q); poly3(ctx, pts); ctx.lineWidth = 3; ctx.stroke(); const hd = P(pts[pts.length - 1]); if (q < 1) glowDot(ctx, hd[0], hd[1], 5.5, TEAL); }
    const v = ease(prog(t, T_CALL_ARC[1] - .05, T_CALL_ARC[1] + .2));
    if (v > 0) { ctx.globalAlpha = ca * v; quad(ctx, pl, CALLOUT.title, 6); ctx.fillStyle = 'rgba(47,143,138,.1)'; ctx.fill(); ctx.lineWidth = 3; ctx.stroke(); }
    ctx.restore();
    const lp = P(onSheet(pl, (CALLOUT.title[0] + CALLOUT.title[2]) / 2, CALLOUT.title[3]));
    g.alpha(v * (1 - prog(t, 5.6, 6.2)), () => g.pill('VIEW 2 · OFFICE ELEVATION', lp[0], lp[1] + 44, '#fff', TEAL, { mono: true, size: 21, h: 44, align: 'center' }));
  }

  // W-2 hub chips
  for (const o of W2) {
    const hp = hubs[o.no]; if (!hp) continue;
    const a = ease(prog(t, W2T[o.no], W2T[o.no] + .25));
    const n = Math.round(o.n * clamp(prog(t, W2T[o.no], W2T[o.no] + .45)));
    g.at(hp[0], hp[1], () => {
      glowDot(ctx, 0, 0, 6, C.hitNow);
      g.pill(`W-2 ×${n}`, 0, -28, '#fff', C.hitNow, { mono: true, size: 18, align: 'center', h: 32 });
    }, { s: .7 + .3 * a, a: a * (1 - closeK * .6) });
  }

  // links from the cards into the board — drawn under the cards, so they emerge from the card edges
  if (L.inP > 0) {
    for (const no of ORDER) {
      const i = INDEX.findIndex(r => r.no === no); if (i < 0 || no === 'ID-105' && t < .3) continue;
      const m = MATCH[no];
      const q = ease(prog(t, Math.max(m, .3), Math.max(m, .3) + .22)), a = 1 - ease(prog(t, FLY(no)[1] - .1, FLY(no)[1] + .4));
      if (q <= 0 || a <= 0) continue;
      const R = rowPos(i, L), ax = R.x + 40 + R.r * 58, p = P(onSheet(PL[no], (TB[0] + TB[2]) / 2, TB[1]));
      link(ctx, ax, R.y, p[0], p[1], q, C.brand, 2, a * L.inP * .9, true);
      const head = bez(ax, R.y, p[0], p[1], 1 - q);
      if (q < 1) glowDot(ctx, head[0], head[1], 4.5, C.brand, a);
    }
  }
  if (B.s2 > 0) {
    W2.forEach((o, i) => {
      const hp = hubs[o.no]; if (!hp) return;
      const q = ease(prog(t, W2T[o.no], W2T[o.no] + .4)), ax = colX(i), ay = B.y + BAR_B - 40;
      link(ctx, ax, ay, hp[0], hp[1] + 6, q, C.hitNow, 1.8, .6 * B.s2 * (1 - closeK * .75));
      if (q > 0 && q < 1) { const hd = bez(ax, ay, hp[0], hp[1] + 6, q); glowDot(ctx, hd[0], hd[1], 4, C.hitNow); }
    });
  }
  topCard(ctx, t, L);
  botCard(ctx, t, B);
}

export default {
  draw,
  mb: t => (t > .44 && t < 1.9) || (t > 3.28 && t < 4.0) ? 8 : (t > 4.5 && t < 6.4) ? 5 : 1,
};
