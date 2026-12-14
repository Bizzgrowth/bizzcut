// SCENE 4 — AGENTS (33.8 → 41.0, 7.2 s). "AI agents propose the scope… and every line has to point to its proof."
// The engine packs evidence — verbatim sheet text with its boxes + the finish-schedule dictionary — into a package
// marked "Evidence, not truth". It goes to the AI agents (abstract violet nodes). They return proposed scope lines
// (real SOW items), each carrying quoted evidence and cited sheets; every quote then points at the spot on the sheet
// where it must be printed. One lateral tracking shot, left → right.
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, hash, TAU } from '../lib/core.js';
import { paper, cam } from '../lib/flat.js';
import { pen } from '../lib/ui.js';
import { HERO, sheet } from '../lib/real.js';
import { VERIFY } from '../lib/data.js';
import { LANG, T } from '../lib/lang.js';
import { ITEMS, Q, crop, frame, ray, pulse, agentNode, quoteChip } from '../lib/matrix-kit.js';

const DUR = 7.2;
const L = { en: { agents: 'AI agents', propose: 'propose' }, es: { agents: 'Agentes de IA', propose: 'proponen' } }[LANG];
const S100 = sheet('ID-100'), S103 = sheet('ID-103'), S104 = sheet('ID-104'), S106 = sheet('ID-106'), S109 = sheet('ID-109');
const WORDS = HERO.reduce((a, s) => a + s.words.length, 0);

// ── sources: three real crops on the left of the world ─────────────────────
const SRC = [
  { s: S104, r: [930, 70, 1570, 470], x: 90, y: 128, w: 560, label: 'ID-104 · Elevations' },
  { s: S106, r: [40, 1000, 680, 1290], x: 90, y: 530, w: 560, label: 'ID-106 · Elevations and details' },
  { s: S100, r: [20, 1222, 640, 1332], x: 90, y: 842, w: 560, label: 'ID-100 · Finish schedule' },
];
// words lifted off the sheets into the package (real boxes)
const LIFT = [
  [0, 'LQ-1', [1116, 246]], [0, 'W-2', [1060, 246]], [0, "13'-0\"", null], [0, 'RECEPTION', null], [0, '7&8', null],
  [1, 'ST-1 BACKSPLASH', [380, 1110]], [1, 'ST-1 COUNTERTOP', [380, 1125]], [1, 'W-2 OPEN SHELVES', [380, 1048]], [1, 'L-K1', [100, 1170]],
  [2, 'ST-1', [80, 1240]], [2, 'G-2', [80, 1320]], [2, 'ABC STONE', null],
].map(([k, p, near], i) => ({ k, q: Q(SRC[k].s.no, p, near), t0: .25 + i * .13 + (k === 2 ? .12 : 0) }));

// ── package ────────────────────────────────────────────────────────────────
const PK = { x: 870, y: 250, w: 420, h: 580 };
const PKC = [PK.x + PK.w / 2, PK.y + PK.h / 2];
const SEAL = 1.95, FLY0 = 2.15, FLY1 = 2.85;
// a real ticker of the word layer: sheet · text · box
const TICK = (() => { const out = []; for (const s of HERO.slice(3, 9)) s.words.filter((w, i) => i % 5 === 0 && w[0].length > 2).slice(0, 14).forEach(w => out.push([s.no, w[0], `${Math.round(w[1])},${Math.round(w[2])}`])); return out; })();
const CODES = ['ST-1', 'LQ-1', 'W-2', 'G-2', 'M-2', 'L-K1', 'W-1', 'P-1', 'MP-1', 'T-4'];

// ── agents ─────────────────────────────────────────────────────────────────
const AG = [[1590, 430, 60], [1494, 648, 46], [1700, 660, 50]];
const AGC = [1594, 576];

// ── proposals ──────────────────────────────────────────────────────────────
const it = n => ITEMS.find(i => i.n === n);
const PROPS = [
  { it: it(1), q: [Q('ID-103', 'ENTRANCE', null, 'ID-103 · plan'), Q('ID-104', 'LQ-1', [1116, 246], 'ID-104 · elev 2'), Q('ID-104', 'W-2', [1060, 246], 'ID-104 · elev 2'), Q('ID-104', '7&8', null, 'ID-104 · elev 2'), Q('ID-104', "13'-0\"", null, 'ID-104 · elev 2')] },
  { it: it(2), q: [Q('ID-104', 'MILLWORK', [1145, 1515], 'ID-104 · elev 5'), Q('ID-104', 'SEE ID-113', null, 'ID-104 · elev 5'), Q('ID-104', 'W-2', [1230, 1494], 'ID-104 · elev 5')] },
  { it: it(6), q: [Q('ID-106', 'ST-1 BACKSPLASH', [380, 1110], 'ID-106 · elev 2'), Q('ID-106', 'ST-1 COUNTERTOP', [380, 1125], 'ID-106 · elev 2'), Q('ID-103', 'KITCHEN', null, 'ID-103 · plan')] },
  { it: it(4), q: [Q('ID-109', 'M-2 METAL PROFILE', [380, 960], 'ID-109 · open shelves'), Q('ID-109', 'OPEN SHELVES', [370, 1004], 'ID-109 · open shelves')] },
];
const CX = 1930, CW = 790;
const birth = i => 3.0 + i * .34;
// proof tiles: the sheets the quotes must be printed on
const TILES = { 'ID-104': [2850, 150], 'ID-103': [2850, 372], 'ID-106': [2850, 594], 'ID-109': [2850, 816] };
const TW = 230;
const tileK = s => TW / s.pt[0];
const pointT = (i, k) => 4.75 + i * .32 + k * .07;

// camera: one continuous move through keys (Catmull–Rom, so it never stops)
const CAM = [[-1, 760, 540, 1.08], [0, 860, 540, 1.06], [1.9, 1060, 540, 1.0], [3.1, 1560, 548, .97], [4.7, 2150, 540, 1.0], [7.2, 2420, 548, 1.1], [8.4, 2530, 552, 1.15]];
function camAt(t) {
  let i = 1; while (i < CAM.length - 2 && t > CAM[i + 1][0]) i++;
  const [p0, p1, p2, p3] = [CAM[i - 1], CAM[i], CAM[i + 1], CAM[i + 2]];
  const u = clamp((t - p1[0]) / (p2[0] - p1[0])), u2 = u * u, u3 = u2 * u;
  const cr = k => { const a = p0[k], b = p1[k], c = p2[k], d = p3[k]; return .5 * (2 * b + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u2 + (-a + 3 * b - 3 * c + d) * u3); };
  return { x: cr(1), y: cr(2), zoom: cr(3) };
}

// ── drawing ────────────────────────────────────────────────────────────────
function sources(ctx, t, maps) {
  const g = pen(ctx);
  SRC.forEach((S, k) => {
    const a = ease(prog(t, -.4 + k * .08, .3 + k * .08)) * (1 - ease(prog(t, 2.6, 3.4)) * .35);
    const h = (S.r[3] - S.r[1]) * S.w / (S.r[2] - S.r[0]);
    g.alpha(a, () => {
      g.card(S.x, S.y, S.w, h, 8, { lift: .7 });
      maps[k] = crop(ctx, S.s, S.r, S.x, S.y, S.w, { r: 8 });
      g.label(S.label, S.x + 2, S.y - 16, C.ink3, 11);
      // a reading sweep over each crop
      const sw = prog(t, .05 + k * .2, 1.55 + k * .2);
      if (sw > 0 && sw < 1) {
        const sx = S.x + S.w * sw, gr = ctx.createLinearGradient(sx - 80, 0, sx, 0);
        gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, 'rgba(27,77,143,.12)');
        ctx.fillStyle = gr; ctx.fillRect(sx - 80, S.y, 80, h); g.line(sx, S.y, sx, S.y + h, 'rgba(27,77,143,.55)', 1.5);
      }
    });
  });
  // frames on the lifted words
  LIFT.forEach(Lf => {
    const m = maps[Lf.k]; if (!m) return;
    const p = prog(t, Lf.t0 - .3, Lf.t0 + .1);
    g.alpha(1 - .55 * prog(t, Lf.t0 + .5, Lf.t0 + 1), () => frame(ctx, m.r(Lf.q.box), p, C.brand, { pad: 3, lw: 1.8 }));
  });
}

// stream slot for lifted chip i inside the package
const slotY = () => PK.y + 208;
function flyingChips(ctx, t, maps) {
  const g = pen(ctx);
  LIFT.forEach((Lf, i) => {
    const m = maps[Lf.k]; if (!m) return;
    const u = prog(t, Lf.t0, Lf.t0 + .72);
    if (u <= 0 || u >= 1) return;
    const [ax, ay] = m.c(Lf.q.box), bx = PK.x + 30, by = slotY(i), e = inOut(u);
    const x = lerp(ax, bx, e), y = lerp(ay, by, e) - Math.sin(e * Math.PI) * 60;
    const f = font(600, 13, 'mono'), w = g.width(Lf.q.text, f) + 18;
    g.alpha(clamp(u * 6) * (1 - prog(u, .85, 1)), () => {
      ctx.save(); ctx.shadowColor = 'rgba(27,77,143,.25)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 4;
      g.box(x, y - 12, w, 24, 5, '#fff', C.brand, 1.2); ctx.restore();
      g.text(Lf.q.text, x + 9, y + .5, f, C.brand);
    });
  });
}

function pack(ctx, t) {
  const g = pen(ctx);
  const enter = ease(prog(t, -.2, .6));
  const fly = prog(t, FLY0, FLY1), fe = inOut(fly);
  if (fly >= 1) return;
  const cx = lerp(PKC[0], AGC[0], fe), cy = lerp(PKC[1], AGC[1], fe) - Math.sin(fe * Math.PI) * 110;
  const s = lerp(1, .16, easeIn(fly)) * (.96 + .04 * enter), rot = Math.sin(fe * Math.PI) * -.05;
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s); ctx.translate(-PKC[0], -PKC[1]);
  ctx.globalAlpha *= enter * (1 - prog(fly, .78, 1));
  const { x, y, w, h } = PK;
  g.card(x, y, w, h, 14, { lift: 1.2 });
  g.box(x, y, w, 6, [3, 3, 0, 0], C.brand);
  g.label('Evidence package', x + 30, y + 40, C.ink3, 11.5);
  g.text(T('evidence'), x + 28, y + 88, font(600, LANG === 'es' ? 30 : 33, 'serif'), C.ink, 'left', -.4);
  g.line(x + 28, y + 118, x + w - 28, y + 118, C.line);
  // verbatim sheet text
  g.text('Sheet text · verbatim', x + 30, y + 146, font(700, 15), C.ink);
  const nw = Math.round(WORDS * ease(prog(t, .1, 1.9)));
  g.text(`${nw.toLocaleString('en-US')} words · ${HERO.length} sheets`, x + w - 30, y + 146, font(500, 13, 'mono'), C.ink3, 'right');
  g.text('text + box (pt) + sheet', x + 30, y + 170, font(500, 12.5), C.ink3);
  // ticker window: quotes that arrive stack on top (newest first); the word layer keeps streaming below
  const TY = y + 190, TH = 186;
  g.box(x + 22, TY, w - 44, TH, 8, '#f6f7f9', C.line);
  g.clip(x + 22, TY + 2, w - 44, TH - 4, () => {
    const arrived = LIFT.map((Lf, i) => ({ Lf, i, u: prog(t, Lf.t0 + .6, Lf.t0 + .82) })).filter(o => o.u > 0);
    let shift = 0; arrived.forEach(o => { shift += ease(o.u); });
    // newest first
    let row = 0;
    for (let k = arrived.length - 1; k >= 0; k--) {
      const o = arrived[k], newer = arrived.slice(k + 1).reduce((a, n) => a + ease(n.u), 0);
      const yy = TY + 18 + newer * 25;
      if (yy > TY + TH + 20) continue;
      g.alpha(ease(o.u), () => {
        g.box(x + 26, yy - 11, w - 52, 22, 4, C.tint);
        g.text(o.Lf.q.no, x + 36, yy, font(500, 11.5, 'mono'), C.brand);
        g.text(o.Lf.q.text, x + 104, yy, font(700, 12.5, 'mono'), C.brand);
        g.text(o.Lf.q.box.slice(0, 2).map(Math.round).join(','), x + w - 36, yy, font(500, 11.5, 'mono'), C.brand, 'right');
      });
      row++;
    }
    const off = t * 9;
    for (let r = -1; r < 9; r++) {
      const k = Math.floor(off) + r, yy = TY + 18 + (shift + r - (off % 1)) * 25;
      if (yy > TY + TH + 14 || yy < TY + 18 + shift * 25 - 1) continue;
      const [no, word, bx] = TICK[((k % TICK.length) + TICK.length) % TICK.length];
      g.text(no, x + 36, yy, font(500, 11.5, 'mono'), C.ink4);
      g.text(word.length > 16 ? word.slice(0, 15) + '…' : word, x + 104, yy, font(600, 12.5, 'mono'), C.ink2);
      g.text(bx, x + w - 36, yy, font(500, 11.5, 'mono'), C.ink4, 'right');
    }
    const fade = ctx.createLinearGradient(0, TY, 0, TY + TH);
    fade.addColorStop(0, 'rgba(246,247,249,1)'); fade.addColorStop(.07, 'rgba(246,247,249,0)'); fade.addColorStop(.85, 'rgba(246,247,249,0)'); fade.addColorStop(1, 'rgba(246,247,249,1)');
    ctx.fillStyle = fade; ctx.fillRect(x + 22, TY, w - 44, TH);
  });
  // finish-schedule dictionary
  const DY = y + 410;
  g.text('Finish schedule', x + 30, DY, font(700, 15), C.ink);
  g.text(`${VERIFY.codes} codes · ID-100`, x + w - 30, DY, font(500, 13, 'mono'), C.ink3, 'right');
  let px = x + 30, py = DY + 36;
  CODES.forEach((c, i) => {
    const a = ease(prog(t, 1.0 + i * .07, 1.3 + i * .07));
    const f = font(600, 12, 'mono'), pw = g.width(c, f) + 20;
    if (px + pw > x + w - 26) { px = x + 30; py += 32; }
    g.alpha(a, () => { g.box(px, py - 12 + (1 - a) * 8, pw, 24, 12, C.slateT); g.text(c, px + 10, py + .5 + (1 - a) * 8, f, C.ink2); });
    px += pw + 7;
  });
  // seal: a brand band closes the package
  const sl = ease(prog(t, SEAL, SEAL + .4));
  if (sl > 0) {
    ctx.save(); ctx.strokeStyle = C.brand; ctx.lineWidth = 3; const per = 2 * (w + h);
    ctx.setLineDash([per * sl, per]); ctx.beginPath(); ctx.roundRect(x - 6, y - 6, w + 12, h + 12, 18); ctx.stroke(); ctx.restore();
  }
  ctx.restore();
}

function agents(ctx, t) {
  const g = pen(ctx);
  const on = ease(prog(t, .2, 1.4)), arrive = prog(t, FLY1 - .15, FLY1 + .5);
  const e = .25 + .75 * Math.max(Math.sin(clamp(arrive) * Math.PI) * 1.2, prog(t, FLY1, FLY1 + .4) * (1 - prog(t, 5.8, 7)) * .8);
  // links between agents with pulses
  g.alpha(on, () => {
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const a = AG[i], b = AG[j];
      g.line(a[0], a[1], b[0], b[1], 'rgba(91,63,140,.22)', 1.5);
      if (t > FLY1 - .1) for (let k = 0; k < 2; k++) {
        const u = ((t - FLY1) * .9 + k * .5 + i * .23 + j * .17) % 1;
        const x = lerp(a[0], b[0], u), y = lerp(a[1], b[1], u);
        g.alpha(Math.sin(u * Math.PI) * .9, () => g.dot(x, y, 3, '#7b5cb8'));
      }
    }
    // shock ring when the package arrives
    const ring = prog(t, FLY1 - .05, FLY1 + .7);
    if (ring > 0 && ring < 1) g.alpha((1 - ring) * .7, () => g.ring(AGC[0], AGC[1], 60 + ring * 260, '#7b5cb8', 2.5));
    AG.forEach(([x, y, r], i) => agentNode(ctx, x, y + Math.sin(t * 1.4 + i * 2) * 4, r, t, { e, seed: i * 1.3, busy: 1 + e }));
    g.label(L.agents, AGC[0], 772, C.violet, 14, 'center');
  });
}

// layout of a proposal card (chips flow under the description)
const LAY = new Map();
function layout(g, P) {
  if (LAY.has(P)) return LAY.get(P);
  const chips = []; let cx = 34, cy = 128;
  P.q.forEach(q => {
    const w = quoteChip(g.ctx, 0, 0, q.text, q.cite, { a: 0, size: 14 });
    if (cx + w > CW - 34) { cx = 34; cy += 40; }
    chips.push({ x: cx, y: cy, w }); cx += w + 10;
  });
  const out = { chips, h: cy + 36 };
  LAY.set(P, out); return out;
}

function layoutOnly(ctx, pos) {
  const g = pen(ctx); let y = 132;
  PROPS.forEach((P, i) => { const Ly = layout(g, P); pos[i] = { y, h: Ly.h, L: Ly }; y += Ly.h + 22; });
}
function proposals(ctx, t, pos) {
  const g = pen(ctx);
  let y = 132;
  PROPS.forEach((P, i) => {
    const Ly = layout(g, P), b = birth(i), u = prog(t, b, b + .8);
    const yy = y; y += Ly.h + 22;
    pos[i] = { y: yy, h: Ly.h, L: Ly };
    if (u <= 0) return;
    const src = AG[i % 3], e = ease(u), s = lerp(.22, 1, e);
    const tx = CX, ty = yy, cxm = lerp(src[0], tx + CW / 2, e), cym = lerp(src[1], ty + Ly.h / 2, e);
    // violet trail from the agent
    const tr = prog(t, b, b + .5);
    ray(ctx, [src[0] + src[2] * .8, src[1]], [cxm - CW / 2 * s, cym], tr, { color: '#7b5cb8', lw: 2, tail: prog(t, b + .35, b + 1.1), alpha: .8 });
    ctx.save(); ctx.translate(cxm, cym); ctx.scale(s, s); ctx.translate(-CW / 2, -Ly.h / 2); ctx.globalAlpha *= clamp(u * 3);
    g.card(0, 0, CW, Ly.h, 12, { lift: 1 });
    g.box(0, 0, 5, Ly.h, [12, 0, 0, 12], '#7b5cb8');
    const it = P.it;
    g.text(String(it.n).padStart(2, '0'), 34, 38, font(600, 14, 'mono'), C.ink3);
    g.text(it.desc, 70, 38, font(650, 20), C.ink, 'left', -.1);
    g.pill('Proposed', CW - 30, 38, C.violet, C.violetT, { align: 'right', size: 12, dot: true });
    let px = 70;
    it.spec.forEach(sp => { px += g.pill(sp, px, 80, C.ink2, C.slateT, { mono: true, size: 12 }) + 8; });
    g.text(String(it.qty), px + 10, 80, font(600, 15, 'mono'), C.ink); const qw = g.width(String(it.qty), font(600, 15, 'mono'));
    g.text(it.unit, px + 16 + qw, 81, font(500, 12, 'mono'), C.ink3);
    g.text(`${it.plan} ↗`, px + 70 + qw, 80, font(600, 14), C.brand); g.text(`${it.elev} ↗`, px + 150 + qw, 80, font(600, 14), C.brand);
    g.label('Evidence', CW - 30, 80, C.ink4, 10.5, 'right');
    g.line(34, 104, CW - 34, 104, C.line);
    P.q.forEach((q, k) => {
      const c = Ly.chips[k], a = ease(prog(t, b + .5 + k * .09, b + .8 + k * .09));
      if (a <= 0) return;
      ctx.save(); ctx.translate((1 - a) * 14, 0);
      quoteChip(ctx, c.x, c.y, q.text, q.cite, { a, size: 14 });
      ctx.restore();
    });
    ctx.restore();
  });
}

function tiles(ctx, t, pos, layer) {
  const g = pen(ctx);
  const tileOn = no => ease(prog(t, 4.45 + Object.keys(TILES).indexOf(no) * .12, 5.1 + Object.keys(TILES).indexOf(no) * .12));
  if (layer === 'tiles') Object.entries(TILES).forEach(([no, [x, y]]) => {
    const s = sheet(no), a = tileOn(no), h = s.pt[1] * tileK(s);
    if (a <= 0) return;
    g.alpha(a, () => {
      ctx.save(); ctx.translate((1 - a) * 40, 0);
      g.card(x, y, TW, h, 6, { lift: .7 });
      crop(ctx, s, [0, 0, s.pt[0], s.pt[1]], x, y, TW, { r: 6, thumb: true });
      g.pill(s.cls, x, y - 20, '#fff', s.cls === 'PLAN' ? C.brand : C.ok, { size: 10, mono: true });
      g.text(no, x + 52, y - 20, font(600, 13, 'mono'), C.ink);
      ctx.restore();
    });
  });
  if (layer === 'tiles') return;
  // every quote points at its spot on the sheet — dashed, unchecked
  PROPS.forEach((P, i) => {
    const ps = pos[i]; if (!ps) return;
    P.q.forEach((q, k) => {
      const t0 = pointT(i, k), p = prog(t, t0, t0 + .7);
      if (p <= 0) return;
      const c = ps.L.chips[k], a = [CX + CW, ps.y + 24 + k * ((ps.h - 48) / Math.max(1, P.q.length - 1))];
      const [tx, ty] = TILES[q.no], kk = tileK(q.s), b = [tx + q.c[0] * kk, ty + q.c[1] * kk];
      if (layer === 'lines') {
        ctx.save(); ctx.setLineDash([5, 5]);
        ray(ctx, a, b, ease(p), { color: C.brand, lw: 1.6, glow: false, alpha: .7, bend: .5 });
        ctx.restore();
        return;
      }
      g.dot(a[0], a[1], 4, C.brand); g.dot(a[0], a[1], 1.6, '#fff');
      // the chip that points lights up blue
      g.alpha(1 - prog(t, t0 + .5, t0 + 1.4), () => { const cc = ps.L.chips[k]; g.box(CX + cc.x - 2, ps.y + cc.y - 17, cc.w + 4, 34, 7, null, C.brand, 2); });
      if (p >= 1) {
        const pr = prog(t, t0 + .7, t0 + 1.3);
        g.box(b[0] - 6, b[1] - 6, 12, 12, 3, 'rgba(255,255,255,.7)', C.brand, 1.6);
        if (pr < 1) g.alpha(1 - pr, () => g.ring(b[0], b[1], 6 + pr * 18, C.brand, 1.5));
      }
    });
  });
}

function draw(ctx, t) {
  paper(ctx, { color: C.paper, grid: .5 });
  const cv = camAt(t);
  paper(ctx, { color: C.paper, grid: .55, ox: cv.x - 960, oy: cv.y - 540, zoom: cv.zoom });
  const maps = [], pos = [];
  cam(ctx, cv, () => {
    sources(ctx, t, maps);
    agents(ctx, t);
    tiles(ctx, t, pos, 'tiles');
    layoutOnly(ctx, pos);
    tiles(ctx, t, pos, 'lines');
    proposals(ctx, t, pos);
    tiles(ctx, t, pos, 'ports');
    pack(ctx, t);
    flyingChips(ctx, t, maps);
  });
}

export default { draw, mb: t => (t > FLY0 && t < FLY1 + .2) || (t > 3.0 && t < 4.6) ? 3 : 1 };
