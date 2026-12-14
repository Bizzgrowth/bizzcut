// VERTICAL · SCENE 4 — AGENTS (33.8 → 41.0, 7.2 s). "AI agents propose the scope… and every line has to point to its proof."
// Portrait re-composition of scenes/e4-agents.js: one continuous crane shot, top → bottom.
//   0–2.1  real sheet crops on top are read; their words lift into the evidence package below ("Evidence, not truth"),
//          the finish-schedule codes join, the package seals.
//   2.1–3  the package drops into the AI agents (violet nodes) while the camera travels down.
//   3–4.5  proposed scope lines (real SOW items) fall out of the agents and stack, each carrying quoted evidence.
//   4.5–   a column of the cited sheets appears on the right; every quote points at the spot where it must be printed.
import { C, font } from '../../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog } from '../../lib/core.js';
import { paper, cam } from '../../lib/flat.js';
import { pen } from '../../lib/ui.js';
import { HERO, sheet } from '../../lib/real.js';
import { VERIFY } from '../../lib/data.js';
import { LANG, T } from '../../lib/lang.js';
import { ITEMS, Q, crop, frame, ray, agentNode, quoteChip } from '../../lib/matrix-kit.js';

const L = { en: { agents: 'AI agents' }, es: { agents: 'Agentes de IA' } }[LANG];
const S100 = sheet('ID-100'), S104 = sheet('ID-104'), S106 = sheet('ID-106');
const WORDS = HERO.reduce((a, s) => a + s.words.length, 0);

// ── sources: three real crops across the top of the world ─────────────────
const SRC = [
  { s: S104, r: [930, 70, 1570, 470], x: 60, y: 170, w: 470, label: 'ID-104 · Elevations' },
  { s: S106, r: [40, 930, 680, 1330], x: 550, y: 170, w: 470, label: 'ID-106 · Elevations' },
  { s: S100, r: [20, 1222, 640, 1332], x: 60, y: 528, w: 960, label: 'ID-100 · Finish schedule' },
];
const LIFT = [
  [0, 'LQ-1', [1116, 246]], [0, 'W-2', [1060, 246]], [0, "13'-0\"", null], [0, 'RECEPTION', null], [0, '7&8', null],
  [1, 'ST-1 BACKSPLASH', [380, 1110]], [1, 'ST-1 COUNTERTOP', [380, 1125]], [1, 'W-2 OPEN SHELVES', [380, 1048]], [1, 'L-K1', [100, 1170]],
  [2, 'ST-1', [80, 1240]], [2, 'G-2', [80, 1320]], [2, 'ABC STONE', null],
].map(([k, p, near], i) => ({ k, q: Q(SRC[k].s.no, p, near), t0: .25 + i * .13 + (k === 2 ? .12 : 0) }));

// ── package ────────────────────────────────────────────────────────────────
const PK = { x: 60, y: 744, w: 960, h: 700 };
const PKC = [PK.x + PK.w / 2, PK.y + PK.h / 2];
const SEAL = 1.95, FLY0 = 2.15, FLY1 = 2.85;
const TICK = (() => { const out = []; for (const s of HERO.slice(3, 9)) s.words.filter((w, i) => i % 5 === 0 && w[0].length > 2).slice(0, 14).forEach(w => out.push([s.no, w[0], `${Math.round(w[1])},${Math.round(w[2])}`])); return out; })();
const CODES = ['ST-1', 'LQ-1', 'W-2', 'G-2', 'M-2', 'L-K1', 'W-1', 'P-1', 'MP-1', 'T-4'];

// ── agents ─────────────────────────────────────────────────────────────────
const AG = [[540, 1690, 74], [392, 1846, 52], [690, 1858, 58]];
const AGC = [540, 1800], AG_LABEL_Y = 1950;

// ── proposals (stacked under the agents) + the sheets they cite (column on the right) ──
const it = n => ITEMS.find(i => i.n === n);
const PROPS = [
  { it: it(1), q: [Q('ID-103', 'ENTRANCE', null, 'ID-103 · plan'), Q('ID-104', 'LQ-1', [1116, 246], 'ID-104 · elev 2'), Q('ID-104', 'W-2', [1060, 246], 'ID-104 · elev 2'), Q('ID-104', '7&8', null, 'ID-104 · elev 2'), Q('ID-104', "13'-0\"", null, 'ID-104 · elev 2')] },
  { it: it(2), q: [Q('ID-104', 'MILLWORK', [1145, 1515], 'ID-104 · elev 5'), Q('ID-104', 'SEE ID-113', null, 'ID-104 · elev 5'), Q('ID-104', 'W-2', [1230, 1494], 'ID-104 · elev 5')] },
  { it: it(6), q: [Q('ID-106', 'ST-1 BACKSPLASH', [380, 1110], 'ID-106 · elev 2'), Q('ID-106', 'ST-1 COUNTERTOP', [380, 1125], 'ID-106 · elev 2'), Q('ID-103', 'KITCHEN', null, 'ID-103 · plan')] },
  { it: it(4), q: [Q('ID-109', 'M-2 METAL PROFILE', [380, 960], 'ID-109 · open shelves'), Q('ID-109', 'OPEN SHELVES', [370, 1004], 'ID-109 · open shelves')] },
];
const CX = 60, CW = 694, CY0 = 2016, GAP = 18, CHIP = 20, ROWH = 48, CHIP0 = 154;
const birth = i => 3.0 + i * .34;
const TX = 786, TW = 234;
const TILE_NO = ['ID-104', 'ID-103', 'ID-106', 'ID-109'];
const tileK = s => TW / s.pt[0];
const pointT = (i, k) => 4.75 + i * .32 + k * .07;

// camera: one continuous crane move down (Catmull–Rom through keys, so it never stops) — [t, y, zoom]
const CAM = [[-1, 950, 1.0], [0, 972, 1.0], [1.9, 1004, 1.0], [3.1, 2110, .995], [4.5, 2548, 1.0], [7.2, 2604, 1.012], [8.4, 2634, 1.02]];
function camAt(t) {
  let i = 1; while (i < CAM.length - 2 && t > CAM[i + 1][0]) i++;
  const [p0, p1, p2, p3] = [CAM[i - 1], CAM[i], CAM[i + 1], CAM[i + 2]];
  const u = clamp((t - p1[0]) / (p2[0] - p1[0])), u2 = u * u, u3 = u2 * u;
  const cr = k => { const a = p0[k], b = p1[k], c = p2[k], d = p3[k]; return .5 * (2 * b + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u2 + (-a + 3 * b - 3 * c + d) * u3); };
  return { x: 540, y: cr(1), zoom: cr(2) };
}

// ── drawing ────────────────────────────────────────────────────────────────
function sources(ctx, t, maps) {
  const g = pen(ctx);
  SRC.forEach((S, k) => {
    const a = ease(prog(t, -.4 + k * .08, .3 + k * .08)) * (1 - ease(prog(t, 2.4, 3.2)) * .4);
    const h = (S.r[3] - S.r[1]) * S.w / (S.r[2] - S.r[0]);
    g.alpha(a, () => {
      g.card(S.x, S.y, S.w, h, 10, { lift: .7 });
      maps[k] = crop(ctx, S.s, S.r, S.x, S.y, S.w, { r: 10 });
      g.label(S.label, S.x + 2, S.y - 22, C.ink3, 18);
      const sw = prog(t, .05 + k * .2, 1.55 + k * .2);
      if (sw > 0 && sw < 1) {
        const sx = S.x + S.w * sw, gr = ctx.createLinearGradient(sx - 90, 0, sx, 0);
        gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, 'rgba(27,77,143,.13)');
        ctx.fillStyle = gr; ctx.fillRect(sx - 90, S.y, 90, h); g.line(sx, S.y, sx, S.y + h, 'rgba(27,77,143,.6)', 2);
      }
    });
  });
  LIFT.forEach(Lf => {
    const m = maps[Lf.k]; if (!m) return;
    const p = prog(t, Lf.t0 - .3, Lf.t0 + .1);
    g.alpha(1 - .55 * prog(t, Lf.t0 + .5, Lf.t0 + 1), () => frame(ctx, m.r(Lf.q.box), p, C.brand, { pad: 4, lw: 2.2 }));
  });
}

const TY = PK.y + 262, TH = 244, TR = 36;
function flyingChips(ctx, t, maps) {
  const g = pen(ctx);
  LIFT.forEach(Lf => {
    const m = maps[Lf.k]; if (!m) return;
    const u = prog(t, Lf.t0, Lf.t0 + .72);
    if (u <= 0 || u >= 1) return;
    const [ax, ay] = m.c(Lf.q.box), e = inOut(u), bx = PK.x + 150, by = TY + 22;
    const x = lerp(ax, bx, e) + Math.sin(e * Math.PI) * 70, y = lerp(ay, by, e);
    const f = font(600, 20, 'mono'), w = g.width(Lf.q.text, f) + 26;
    g.alpha(clamp(u * 6) * (1 - prog(u, .85, 1)), () => {
      ctx.save(); ctx.shadowColor = 'rgba(27,77,143,.28)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 5;
      g.box(x - w / 2, y - 18, w, 36, 7, '#fff', C.brand, 1.6); ctx.restore();
      g.text(Lf.q.text, x, y + .5, f, C.brand, 'center');
    });
  });
}

function pack(ctx, t) {
  const g = pen(ctx);
  const enter = ease(prog(t, -.2, .6));
  const fly = prog(t, FLY0, FLY1), fe = inOut(fly);
  if (fly >= 1) return;
  const cx = lerp(PKC[0], AGC[0], fe) + Math.sin(fe * Math.PI) * 120, cy = lerp(PKC[1], AGC[1], fe);
  const s = lerp(1, .12, easeIn(fly)) * (.96 + .04 * enter), rot = Math.sin(fe * Math.PI) * .06;
  ctx.save(); ctx.translate(cx, cy + (1 - enter) * 60); ctx.rotate(rot); ctx.scale(s, s); ctx.translate(-PKC[0], -PKC[1]);
  ctx.globalAlpha *= enter * (1 - prog(fly, .8, 1));
  const { x, y, w, h } = PK;
  g.card(x, y, w, h, 18, { lift: 1.2 });
  g.box(x, y, w, 8, [4, 4, 0, 0], C.brand);
  g.label('Evidence package', x + 40, y + 50, C.ink3, 20);
  g.text(T('evidence'), x + 38, y + 112, font(600, 58, 'serif'), C.ink, 'left', -.6);
  g.line(x + 38, y + 158, x + w - 38, y + 158, C.line);
  g.text('Sheet text · verbatim', x + 40, y + 200, font(700, 28), C.ink);
  const nw = Math.round(WORDS * ease(prog(t, .1, 1.9)));
  g.text(`${nw.toLocaleString('en-US')} words · ${HERO.length} sheets`, x + w - 40, y + 200, font(500, 22, 'mono'), C.ink3, 'right');
  g.text('text + box (pt) + sheet', x + 40, y + 234, font(500, 22), C.ink3);
  // ticker window: lifted quotes stack on top (newest first); the word layer keeps streaming below
  g.box(x + 30, TY, w - 60, TH, 10, '#f6f7f9', C.line);
  g.clip(x + 30, TY + 2, w - 60, TH - 4, () => {
    const arrived = LIFT.map(Lf => ({ Lf, u: prog(t, Lf.t0 + .6, Lf.t0 + .82) })).filter(o => o.u > 0);
    let shift = 0; arrived.forEach(o => { shift += ease(o.u); });
    for (let k = arrived.length - 1; k >= 0; k--) {
      const o = arrived[k], newer = arrived.slice(k + 1).reduce((a, n) => a + ease(n.u), 0);
      const yy = TY + 26 + newer * TR;
      if (yy > TY + TH + 24) continue;
      g.alpha(ease(o.u), () => {
        g.box(x + 36, yy - 15, w - 72, 30, 6, C.tint);
        g.text(o.Lf.q.no, x + 52, yy, font(500, 19, 'mono'), C.brand);
        g.text(o.Lf.q.text, x + 170, yy, font(700, 21, 'mono'), C.brand);
        g.text(o.Lf.q.box.slice(0, 2).map(Math.round).join(','), x + w - 52, yy, font(500, 19, 'mono'), C.brand, 'right');
      });
    }
    const off = t * 9;
    for (let r = -1; r < 9; r++) {
      const k = Math.floor(off) + r, yy = TY + 26 + (shift + r - (off % 1)) * TR;
      if (yy > TY + TH + 18 || yy < TY + 26 + shift * TR - 1) continue;
      const [no, word, bx] = TICK[((k % TICK.length) + TICK.length) % TICK.length];
      g.text(no, x + 52, yy, font(500, 19, 'mono'), C.ink4);
      g.text(word.length > 26 ? word.slice(0, 25) + '…' : word, x + 170, yy, font(600, 21, 'mono'), C.ink2);
      g.text(bx, x + w - 52, yy, font(500, 19, 'mono'), C.ink4, 'right');
    }
    const fade = ctx.createLinearGradient(0, TY, 0, TY + TH);
    fade.addColorStop(0, 'rgba(246,247,249,1)'); fade.addColorStop(.06, 'rgba(246,247,249,0)'); fade.addColorStop(.84, 'rgba(246,247,249,0)'); fade.addColorStop(1, 'rgba(246,247,249,1)');
    ctx.fillStyle = fade; ctx.fillRect(x + 30, TY, w - 60, TH);
  });
  // finish-schedule dictionary
  const DY = y + 562;
  g.text('Finish schedule', x + 40, DY, font(700, 28), C.ink);
  g.text(`${VERIFY.codes} codes · ID-100`, x + w - 40, DY, font(500, 22, 'mono'), C.ink3, 'right');
  let px = x + 40, py = DY + 62;
  CODES.forEach((c, i) => {
    const a = ease(prog(t, 1.0 + i * .07, 1.3 + i * .07));
    const f = font(600, 21, 'mono'), pw = g.width(c, f) + 30;
    if (px + pw > x + w - 36) { px = x + 40; py += 50; }
    g.alpha(a, () => { g.box(px, py - 20 + (1 - a) * 10, pw, 40, 20, C.slateT); g.text(c, px + 15, py + .5 + (1 - a) * 10, f, C.ink2); });
    px += pw + 10;
  });
  // seal: a brand band closes the package
  const sl = ease(prog(t, SEAL, SEAL + .4));
  if (sl > 0) {
    ctx.save(); ctx.strokeStyle = C.brand; ctx.lineWidth = 4; const per = 2 * (w + h);
    ctx.setLineDash([per * sl, per]); ctx.beginPath(); ctx.roundRect(x - 8, y - 8, w + 16, h + 16, 24); ctx.stroke(); ctx.restore();
  }
  ctx.restore();
}

function agents(ctx, t) {
  const g = pen(ctx);
  const on = ease(prog(t, 1.3, 2.3)), arrive = prog(t, FLY1 - .15, FLY1 + .5);
  const e = .25 + .75 * Math.max(Math.sin(clamp(arrive) * Math.PI) * 1.2, prog(t, FLY1, FLY1 + .4) * (1 - prog(t, 5.8, 7)) * .8);
  g.alpha(on, () => {
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const a = AG[i], b = AG[j];
      g.line(a[0], a[1], b[0], b[1], 'rgba(91,63,140,.22)', 2);
      if (t > FLY1 - .1) for (let k = 0; k < 2; k++) {
        const u = ((t - FLY1) * .9 + k * .5 + i * .23 + j * .17) % 1;
        g.alpha(Math.sin(u * Math.PI) * .9, () => g.dot(lerp(a[0], b[0], u), lerp(a[1], b[1], u), 4, '#7b5cb8'));
      }
    }
    const ring = prog(t, FLY1 - .05, FLY1 + .7);
    if (ring > 0 && ring < 1) g.alpha((1 - ring) * .7, () => g.ring(AGC[0], AGC[1], 70 + ring * 330, '#7b5cb8', 3));
    AG.forEach(([x, y, r], i) => agentNode(ctx, x, y + Math.sin(t * 1.4 + i * 2) * 5, r, t, { e, seed: i * 1.3, busy: 1 + e }));
    g.label(L.agents, AGC[0], AG_LABEL_Y, C.violet, 22, 'center', 700);
  });
}

// layout of a proposal card (chips flow under the spec row)
const LAY = new Map();
function layout(g, P) {
  if (LAY.has(P)) return LAY.get(P);
  const chips = []; let cx = 30, cy = CHIP0;
  P.q.forEach(q => {
    const w = quoteChip(g.ctx, 0, 0, q.text, q.cite, { a: 0, size: CHIP });
    if (cx + w > CW - 26 && cx > 30) { cx = 30; cy += ROWH; }
    chips.push({ x: cx, y: cy, w }); cx += w + 12;
  });
  const out = { chips, h: cy + 40 };
  LAY.set(P, out); return out;
}
function layoutAll(ctx, pos) {
  const g = pen(ctx); let y = CY0;
  PROPS.forEach((P, i) => { const Ly = layout(g, P); pos[i] = { y, h: Ly.h, L: Ly }; y += Ly.h + GAP; });
  return y - GAP;
}
// sheet tiles: evenly spread along the stack
function tileXY(pos, k) {
  const y0 = pos[0].y + 40, y1 = pos[3].y + pos[3].h - TW * 1728 / 2592;
  return [TX, lerp(y0, y1, k / 3)];
}

function trails(ctx, t, pos) {
  // violet trails from the agents to the cards they drop (under every card)
  PROPS.forEach((P, i) => {
    const { y: yy, L: Ly } = pos[i], b = birth(i), u = prog(t, b, b + .8);
    if (u <= 0) return;
    const src = AG[i % 3], e = ease(u), s = lerp(.2, 1, e);
    const cxm = lerp(src[0], CX + CW / 2, e), cym = lerp(src[1], yy + Ly.h / 2, e);
    ray(ctx, [src[0], src[1] + src[2] * .8], [cxm, cym - Ly.h / 2 * s], prog(t, b, b + .5), { color: '#7b5cb8', lw: 2.5, tail: prog(t, b + .35, b + 1.1), alpha: .8, vertical: true });
  });
}
function proposals(ctx, t, pos) {
  const g = pen(ctx);
  PROPS.forEach((P, i) => {
    const { y: yy, L: Ly } = pos[i], b = birth(i), u = prog(t, b, b + .8);
    if (u <= 0) return;
    const src = AG[i % 3], e = ease(u), s = lerp(.2, 1, e);
    const cxm = lerp(src[0], CX + CW / 2, e), cym = lerp(src[1], yy + Ly.h / 2, e);
    ctx.save(); ctx.translate(cxm, cym); ctx.scale(s, s); ctx.translate(-CX - CW / 2, -yy - Ly.h / 2); ctx.globalAlpha *= clamp(u * 3);
    ctx.translate(CX, yy);
    g.card(0, 0, CW, Ly.h, 14, { lift: 1 });
    g.box(0, 0, 6, Ly.h, [14, 0, 0, 14], '#7b5cb8');
    const it = P.it;
    g.text(String(it.n).padStart(2, '0'), 30, 44, font(600, 20, 'mono'), C.ink3);
    let fs = 25; while (fs > 21 && g.width(it.desc, font(650, fs)) > CW - 102) fs -= .5;
    g.text(it.desc, 74, 44, font(650, fs), C.ink, 'left', -.15);
    let px = 74;
    it.spec.forEach(sp => { px += g.pill(sp, px, 92, C.ink2, C.slateT, { mono: true, size: 18 }) + 8; });
    const fq = font(600, 22, 'mono'), qw = g.width(String(it.qty), fq);
    g.text(String(it.qty), px + 8, 92, fq, C.ink); g.text(it.unit, px + 14 + qw, 93, font(500, 18, 'mono'), C.ink3);
    px += 14 + qw + g.width(it.unit, font(500, 18, 'mono')) + 22;
    const fr = font(600, 20);
    g.text(`${it.plan} ↗`, px, 92, fr, C.brand); px += g.width(`${it.plan} ↗`, fr) + 16;
    g.text(`${it.elev} ↗`, px, 92, fr, C.brand);
    g.pill('Proposed', CW - 26, 92, C.violet, C.violetT, { align: 'right', size: 18, dot: true });
    g.line(30, 122, CW - 30, 122, C.line);
    P.q.forEach((q, k) => {
      const c = Ly.chips[k], a = ease(prog(t, b + .5 + k * .09, b + .8 + k * .09));
      if (a <= 0) return;
      ctx.save(); ctx.translate((1 - a) * 16, 0);
      quoteChip(ctx, c.x, c.y, q.text, q.cite, { a, size: CHIP });
      ctx.restore();
    });
    ctx.restore();
  });
}

function tiles(ctx, t, pos, layer) {
  const g = pen(ctx);
  if (layer === 'tiles') TILE_NO.forEach((no, k) => {
    const s = sheet(no), a = ease(prog(t, 4.45 + k * .12, 5.1 + k * .12)), [x, y] = tileXY(pos, k), h = s.pt[1] * tileK(s);
    if (a <= 0) return;
    g.alpha(a, () => {
      ctx.save(); ctx.translate((1 - a) * 50, 0);
      g.card(x, y, TW, h, 8, { lift: .7 });
      crop(ctx, s, [0, 0, s.pt[0], s.pt[1]], x, y, TW, { r: 8, thumb: true });
      const pw = g.pill(s.cls, x, y - 24, '#fff', s.cls === 'PLAN' ? C.brand : C.ok, { size: 16, mono: true });
      g.text(no, x + pw + 10, y - 24, font(600, 20, 'mono'), C.ink);
      ctx.restore();
    });
  });
  if (layer === 'tiles') return;
  // every quote points at its spot on the sheet — dashed, not yet checked
  PROPS.forEach((P, i) => {
    const ps = pos[i];
    P.q.forEach((q, k) => {
      const t0 = pointT(i, k), p = prog(t, t0, t0 + .7);
      if (p <= 0) return;
      const c = ps.L.chips[k], n = P.q.length, a = [CX + CW, ps.y + 40 + (n > 1 ? k * (ps.h - 80) / (n - 1) : (ps.h - 80) / 2)];
      const [tx, ty] = tileXY(pos, TILE_NO.indexOf(q.no)), kk = tileK(q.s), b = [tx + q.c[0] * kk, ty + q.c[1] * kk];
      if (layer === 'lines') {
        ctx.save(); ctx.setLineDash([6, 6]);
        ray(ctx, a, b, ease(p), { color: C.brand, lw: 2, glow: false, alpha: .75, bend: .55 });
        ctx.restore();
        return;
      }
      g.dot(a[0], a[1], 5, C.brand); g.dot(a[0], a[1], 2, '#fff');
      g.alpha(1 - prog(t, t0 + .5, t0 + 1.4), () => g.box(CX + c.x - 3, ps.y + c.y - 23, c.w + 6, 46, 9, null, C.brand, 2.5));
      if (p >= 1) {
        const pr = prog(t, t0 + .7, t0 + 1.3);
        g.box(b[0] - 7, b[1] - 7, 14, 14, 3, 'rgba(255,255,255,.75)', C.brand, 2);
        if (pr < 1) g.alpha(1 - pr, () => g.ring(b[0], b[1], 7 + pr * 22, C.brand, 2));
      }
    });
  });
}

function draw(ctx, t) {
  const cv = camAt(t);
  paper(ctx, { color: C.paper, grid: .55, ox: cv.x - 540, oy: cv.y - 960, zoom: cv.zoom });
  const maps = [], pos = [];
  cam(ctx, cv, () => {
    layoutAll(ctx, pos);
    sources(ctx, t, maps);
    agents(ctx, t);
    tiles(ctx, t, pos, 'tiles');
    tiles(ctx, t, pos, 'lines');
    trails(ctx, t, pos);
    proposals(ctx, t, pos);
    tiles(ctx, t, pos, 'ports');
    pack(ctx, t);
    flyingChips(ctx, t, maps);
  });
}

export default { draw, mb: t => (t > FLY0 && t < FLY1 + .2) || (t > 3.0 && t < 4.6) ? 3 : 1 };
