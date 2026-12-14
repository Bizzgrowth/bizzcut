// ACT 8 — BIZZ (50 s)
// Intro: Bizz big on paper, eyes following the drawings that drift past ("Meet Bizz." / "It knows every sheet.").
// Bizz flies into the dock beside a dark viewer on a real sheet. A cursor-driven conversation:
// what needs review → where W-2 appears (+ Show me on ID-105) → quantity from a printed dimension →
// what changed v1→v2 → draft email to the client. The viewer answers each question on the real drawing.
import { C, font, bizz, blinkAt } from '../lib/brand.js';
import { clamp, ease, inOut, keys, lerp, prog, typed, hash, drift, outBack } from '../lib/core.js';
import { cam, layer, paper } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { headline, showing, chapter, caption } from '../lib/type.js';
import { sheet, words, occurrences, HERO, drawReal } from '../lib/real.js';
import { viewerChrome, viewerSheet, hitBox, bizzHeader, userBubble, workingDots, pointer, pressAt, rippleAt } from '../lib/app.js';
import { OPEN_QUESTIONS } from '../lib/data.js';

const DUR = 50;
const VX = 56, VY = 96, VW = 1190, VH = 930;          // viewer
const DX = 1270, DY = 96, DW = 594, DH = 930;         // dock
const LOG_TOP = DY + 104, LOG_BOT = DY + DH - 100;    // conversation viewport
const IX = DX + 26, IW = DW - 52;                     // inner column
const INPUT = [DX + 22, DY + DH - 78, DW - 44, 56];

const S104 = sheet('ID-104'), S105 = sheet('ID-105');
const W2_105 = words(S105, 'W-2');
const DIM = words(S104, `13'-0"`)[0];
const SEE113 = [1122, 1509, 1170, 1535];
const OCC = occurrences('W-2');
const titleCase = s => s.toLowerCase().replace(/\b\w/g, c => c.toUpperCase()).replace(' And ', ' and ');

const CHIPS = ['What still needs review here?', 'Why is this request in this status?', 'What do we need from the client?', 'Where does a material code appear in the plans?'];
const WELCOME = "I'm Bizz. I answer questions about BidFlow — your requests, their scope and plans, and I can take you to any page you can open.";

// ── answer blocks: draw(g, x, y, w, u) → height. u = seconds since the answer started (Infinity = full) ──
const WPS = 16;                                   // words per second while an answer is written
const reveal = (u, after, d = .35) => ease(prog(u, after, after + d));
function sources(g, x, y, list, a) {
  g.alpha(a, () => {
    g.label('Sources', x, y + 14, C.ink3, 11);
    let cx = x + 78;
    list.forEach(s => { cx += g.pill(s, cx, y + 14, C.brand, C.tint, { size: 12, mono: true, w: 600 }) + 8; });
  });
  return 34;
}
function howFound(g, x, y, w, steps, a, open = 0) {
  g.alpha(a, () => {
    icon.chevron(g.ctx, x + 6, y + 12, 12, C.ink3, open > .5 ? 'down' : 'right');
    g.text(`How I found this · ${steps.length} step${steps.length > 1 ? 's' : ''}`, x + 20, y + 12, font(600, 13), C.ink3);
    if (open > 0) g.alpha(open, () => steps.forEach((s, i) => {
      const yy = y + 38 + i * 26; g.dot(x + 8, yy, 3, C.light); g.line(x + 8, yy + 4, x + 8, yy + 22, i < steps.length - 1 ? C.line : 'transparent');
      g.text(s, x + 22, yy, font(500, 13.5), C.ink2);
    }));
  });
  return 26 + (open > 0 ? steps.length * 26 + 10 : 0) * Math.min(1, open * 1.5);
}
function para(g, s, x, y, w, u, size = 16) {
  return g.rich(s, x, y + 10, w, size, C.ink, { shown: Math.floor(u * WPS), boldColor: C.ink });
}
const done = (s, start = 0) => start + s.split(' ').length / WPS;

const A1T = '**2 lines** still need review before quoting:';
function answer1(g, x, y, w, u) {
  let h = para(g, A1T, x, y, w, u) + 6;
  const t0 = done(A1T);
  [['02', 'Reception desk', 'ID-104 elevation 5 sends its details to ID-113 — that sheet is the door schedule.'],
   ['06', 'Stone backsplash', 'No elevation dimensions its height on the window wall.']].forEach(([n, title, why], i) => {
    const a = reveal(u, t0 + i * .35);
    const bh = 22 + g.rich(why, 0, 0, w - 44, 14, C.ink2, { shown: 0 }) + 20;
    g.alpha(a, () => {
      g.ctx.save(); g.ctx.translate((1 - a) * 18, 0);
      g.box(x, y + h, w, bh, 8, C.amberT); g.box(x, y + h, 3, bh, 1.5, '#c48a2c');
      g.text(n, x + 16, y + h + 20, font(700, 13, 'mono'), C.amber);
      g.text(title, x + 46, y + h + 20, font(700, 15), C.ink);
      g.rich(why, x + 16, y + h + 44, w - 44, 14, C.ink2);
      g.ctx.restore();
    });
    h += bh + 10;
  });
  h += 6;
  h += sources(g, x, y + h, ['ID-104 ↗', 'ID-113 ↗', 'ID-106 ↗'], reveal(u, t0 + .9));
  h += howFound(g, x, y + h + 4, w, ['Read the scope of this request', 'Checked every link of each line'], reveal(u, t0 + 1.1));
  return h + 4;
}
const A2T = '**W-2** — walnut wood throughout the office — is printed on **10 sheets** in this set.';
function answer2(g, x, y, w, u, showP = 0) {
  let h = para(g, A2T, x, y, w, u) + 8;
  const t0 = done(A2T), max = OCC[0].n;
  OCC.slice(0, 5).forEach((o, i) => {
    const a = reveal(u, t0 + i * .12), yy = y + h + i * 40;
    g.alpha(a, () => {
      g.box(x, yy, w, 34, 6, i === 0 ? C.tint : C.paper, i === 0 ? null : C.line);
      g.text(o.no, x + 14, yy + 17, font(600, 13, 'mono'), C.brand);
      g.text(titleCase(o.title), x + 82, yy + 17, font(500, 13.5), C.ink2);
      g.bar(x + w - 150, yy + 14, 90 * ease(a), 6, o.n / max, C.brand, C.track);
      g.text(`×${o.n}`, x + w - 14, yy + 17, font(600, 13, 'mono'), C.ink, 'right');
    });
  });
  h += 5 * 40;
  g.alpha(reveal(u, t0 + .8), () => g.text(`+ ${OCC.length - 5} more sheets`, x + 2, y + h + 8, font(500, 13), C.ink3));
  h += 30;
  const ba = reveal(u, t0 + 1);
  g.alpha(ba, () => g.button('Show me on ID-105', x, y + h, 210, 40, { primary: showP > 0, pressed: 0, icon: (ix, iy, s, col) => icon.eye(g.ctx, ix, iy, s, col), size: 14 }));
  BTN.show = [x + 105, y + h + 20];
  h += 52;
  h += howFound(g, x, y + h, w, ['Searched every sheet for W-2', 'Matched W-2 and W2 — never W-20'], reveal(u, t0 + 1.2), ease(prog(u, t0 + 1.6, t0 + 2.2)));
  return h + 4;
}
const A3T = `Elevation 2 on **ID-104** prints **13'-0"** for the slat wall:`;
function answer3(g, x, y, w, u) {
  let h = para(g, A3T, x, y, w, u) + 8;
  const t0 = done(A3T), a = reveal(u, t0, .5);
  g.alpha(a, () => {
    g.card(x, y + h, w, 96, 10, { lift: .35 });
    g.text(`13`, x + 22, y + h + 50, font(700, 46, 'display'), C.ink);
    g.text('LF', x + 22 + g.width('13', font(700, 46, 'display')) + 8, y + h + 60, font(600, 18, 'mono'), C.ink3);
    g.text('LQ-1 slats · W-2 end panels', x + 140, y + h + 36, font(600, 15), C.ink);
    g.text(`13'-0"  →  13 LF`, x + 140, y + h + 62, font(500, 13, 'mono'), C.brand);
  });
  h += 108;
  g.alpha(reveal(u, t0 + .4), () => { g.check(x + 9, y + h + 12, 12, C.ok); g.text('Taken from the printed dimension — never scaled.', x + 24, y + h + 12, font(500, 13.5), C.ink2); });
  h += 30;
  h += sources(g, x, y + h, ['ID-104 · Elev. 2 ↗'], reveal(u, t0 + .6));
  return h + 4;
}
const A4T = "Changes from **v1** to **v2** of this scope.";
function answer4(g, x, y, w, u) {
  let h = para(g, A4T, x, y, w, u) + 8;
  const t0 = done(A4T);
  [['Line items', '35', '38', '+3', C.ok, C.okT], ['Doors', '21', '21', '=', C.slate, C.slateT], ['Verified', '72%', '86%', '+14 pts', C.ok, C.okT]].forEach(([k, a1, b1, d, fg, bg], i) => {
    const a = reveal(u, t0 + i * .15), yy = y + h + i * 40;
    g.alpha(a, () => {
      g.text(k, x + 4, yy + 18, font(500, 14), C.ink2);
      g.text(a1, x + 220, yy + 18, font(500, 15, 'mono'), C.ink3, 'right');
      g.text('→', x + 246, yy + 18, font(500, 14), C.ink4, 'center');
      g.text(b1, x + 300, yy + 18, font(700, 15, 'mono'), C.ink, 'right');
      g.pill(d, x + w - 4, yy + 18, fg, bg, { align: 'right', size: 12, mono: true });
      g.line(x, yy + 36, x + w, yy + 36, C.line);
    });
  });
  h += 3 * 40 + 8;
  g.alpha(reveal(u, t0 + .6), () => {
    g.rich('**+3 added:** felt wall panels, WC vanity, dining table. **1 removed:** a duplicate base-cabinet line.', x, y + h + 8, w, 13.5, C.ink2);
  });
  h += 52;
  h += sources(g, x, y + h, ['SOW v1', 'SOW v2'], reveal(u, t0 + .8));
  h += howFound(g, x, y + h + 4, w, ['Compared the scope versions'], reveal(u, t0 + 1));
  return h + 4;
}
const A5T = "Here's a draft for **Northline Builders** — I won't send anything. Copy it when you're ready.";
const EMAIL_Q = OPEN_QUESTIONS.map(o => o.q);
function answer5(g, x, y, w, u, copied = 0) {
  let h = para(g, A5T, x, y, w, u) + 10;
  const t0 = done(A5T), a = reveal(u, t0, .5);
  const bodyH = EMAIL_Q.reduce((s, q) => s + g.rich(q, 0, 0, w - 64, 13, C.ink2, { shown: 0 }) + 6, 0);
  const ch = 132 + bodyH + 64;
  g.alpha(a, () => {
    g.ctx.save(); g.ctx.translate(0, (1 - a) * 16);
    g.card(x, y + h, w, ch, 10, { lift: .4 });
    g.label('To', x + 18, y + h + 24, C.ink3, 11); g.text('Northline Builders', x + 56, y + h + 24, font(600, 14), C.ink);
    g.label('Subject', x + 18, y + h + 52, C.ink3, 11); g.text('Open questions — Office fit-out, 4th floor', x + 92, y + h + 52, font(600, 14), C.ink);
    g.line(x + 18, y + h + 72, x + w - 18, y + h + 72, C.line);
    g.text('Hi team — before we finalize our quote, please confirm:', x + 18, y + h + 96, font(500, 13.5), C.ink);
    let yy = y + h + 122;
    EMAIL_Q.forEach((q, i) => {
      const qa = reveal(u, t0 + .3 + i * .18);
      g.alpha(qa, () => { g.text(`${i + 1}.`, x + 20, yy, font(700, 13, 'mono'), C.brand); g.rich(q, x + 44, yy, w - 64, 13, C.ink2); });
      yy += g.rich(q, 0, 0, w - 64, 13, C.ink2, { shown: 0 }) + 6;
    });
    const by = y + h + ch - 52;
    g.button(copied > 0 ? 'Copied' : 'Copy email draft', x + 18, by, 186, 38, { primary: copied > 0, size: 13.5, color: copied > 0 ? C.ok : C.brand, icon: copied > 0 ? (ix, iy, s, col) => g.check(ix, iy, s * .8, col) : null });
    BTN.copy = [x + 18 + 93, by + 19];
    g.text('Bizz never sends email.', x + w - 18, by + 19, font(500, 12.5), C.ink3, 'right');
    g.ctx.restore();
  });
  h += ch + 8;
  return h;
}
const BTN = { show: [0, 0], copy: [0, 0] };

// conversation: question, when it is sent, when the answer starts, how it was asked
const EX = [
  { q: CHIPS[0], ask: 11.5, ans: 12.9, chip: true, draw: answer1 },
  { q: 'Where else does W-2 appear?', ask: 18.7, ans: 19.8, type: [17.2, 18.4], draw: answer2 },
  { q: 'How much slat wall is on ID-104?', ask: 27.5, ans: 28.5, type: [26.0, 27.2], draw: answer3 },
  { q: 'What changed between v1 and v2?', ask: 33.3, ans: 34.2, type: [31.9, 33.0], draw: answer4 },
  { q: 'Draft an email to the client with the open questions', ask: 39.1, ans: 40.0, type: [36.7, 38.8], draw: answer5 },
];
const T_SHOW = 23.6, T_COPY = 44.6;

// layout (measured once fonts are in): y of each block inside the log, before scrolling
let LAYOUT = null;
function layout() {
  if (LAYOUT) return LAYOUT;
  const m = pen(Object.assign(document.createElement('canvas'), { width: 4, height: 4 }).getContext('2d'));
  const welcomeH = m.rich(WELCOME, 0, 0, IW, 16, C.ink, { shown: 0 }) + 16 + CHIPS.length * 46 + 10;
  let y = welcomeH + 22;
  const blocks = EX.map(e => {
    const qy = y; y += 44 + 18;
    const ay = y; const ah = e.draw(m, 0, 0, IW, Infinity, 1); y += ah + 26;
    return { qy, ay, ah };
  });
  // scroll targets: keep the newest answer fully in view, never push its question above the top
  const view = LOG_BOT - LOG_TOP;
  let prev = 0;
  const scrolls = EX.map((e, i) => {
    const b = blocks[i], bottom = b.ay + b.ah;
    const target = Math.max(prev, Math.min(bottom - view + 10, b.qy - 8));
    const r = [e.ask - .2, target - prev]; prev = target; return r;
  });
  LAYOUT = { welcomeH, blocks, scrolls };
  return LAYOUT;
}
const scrollAt = t => layout().scrolls.reduce((s, [t0, d]) => s + d * inOut(prog(t, t0, t0 + .8)), 0);

// ── camera: [t, cx, cy, zoom, focus(0 viewer · .5 both · 1 dock)] ─────────
const CAM = [
  [0, 960, 470, 1.22, .5], [6.6, 960, 520, 1.0, .5], [8.6, 960, 540, 1, .5],
  [12.6, 960, 540, 1, .5], [13.8, 900, 560, 1.06, .5], [17.0, 960, 540, 1, .5],
  [19.8, 1460, 560, 1.32, 1], [22.6, 1460, 560, 1.32, 1], [23.8, 680, 560, 1.18, 0], [26.2, 680, 560, 1.18, 0],
  [28.4, 1000, 540, 1.06, .5], [31.6, 1000, 540, 1.06, .5],
  [34.2, 1470, 560, 1.3, 1], [37.4, 1470, 560, 1.3, 1],
  [40.2, 1567, 600, 1.42, 1], [44.9, 1567, 600, 1.42, 1], [46.4, 960, 540, 1, .5], [50, 960, 540, 1, .5],
];
const camAt = t => { const v = keys(t, CAM.map(([t, ...r]) => [t, r]), inOut); return { x: v[0], y: v[1], zoom: v[2], focus: v[3] }; };

// ── viewer state: which sheet, centre (pt), zoom ───────────────────────────
function viewAt(t) {
  const s = t < T_SHOW + .25 || t > 28.4 ? S104 : S105;
  const base = { cx: s.pt[0] / 2, cy: s.pt[1] / 2, zoom: 1 };
  let v;
  if (s === S104 && t < 20) v = keys(t, [[13.4, [1296, 864, 1]], [14.6, [1146, 1500, 3.4]], [17.0, [1146, 1500, 3.4]], [18.2, [1296, 864, 1]]], inOut);
  else if (s === S105) v = keys(t, [[T_SHOW + .25, [1296, 864, 1]], [T_SHOW + 1.4, [1250, 1020, 1.75]], [29, [1250, 1020, 1.75]]], inOut);
  else v = keys(t, [[28.5, [1296, 864, 1]], [29.8, [1274, 423, 3.8]], [32.6, [1274, 423, 3.8]], [34.0, [1296, 864, 1]]], inOut);
  return { s, cx: v[0], cy: v[1], zoom: v[2] };
}

// floating sheet thumbnails drifting behind Bizz in the intro (depth + blur)
const FLOAT = Array.from({ length: 9 }, (_, i) => ({ s: HERO[(i * 5) % HERO.length], a: hash(i) * Math.PI * 2, r: 520 + hash(i + 7) * 260, z: .55 + hash(i + 3) * .9, sp: .05 + hash(i + 11) * .05 }));

// cursor path through the conversation (screen coordinates in the 1920×1080 design space)
function cursorKeys() {
  const L = layout(), chip0Y = LOG_TOP + L.welcomeH - CHIPS.length * 46 - 10 + 28;
  const sendX = INPUT[0] + INPUT[2] - 28, sendY = INPUT[1] + 28, inX = INPUT[0] + 200, inY = INPUT[1] + 28;
  const showY = BTN.show[1] - scrollAt(T_SHOW) , copyY = BTN.copy[1] - scrollAt(T_COPY);
  return [
    [9.6, 1100, 980], [11.2, IX + 140, chip0Y], [12.4, IX + 140, chip0Y],
    [17.0, inX, inY], [18.4, sendX, sendY], [19.4, sendX, sendY],
    [22.8, IX + 105, showY], [24.4, IX + 105, showY],
    [25.8, inX, inY], [27.2, sendX, sendY], [28.6, sendX, sendY],
    [31.7, inX, inY], [33.0, sendX, sendY], [34.0, sendX, sendY],
    [36.5, inX, inY], [38.8, sendX, sendY], [40.4, sendX, sendY],
    [44.2, BTN.copy[0], copyY], [45.6, BTN.copy[0], copyY], [47.5, 1500, 1120],
  ];
}

function draw(ctx, lt) {
  const t = lt, g = pen(ctx), L = layout();
  paper(ctx, { color: C.paper, grid: .5 });
  const c = camAt(t);
  const fly = inOut(prog(t, 7.2, 8.7));                   // Bizz flies into the dock
  const ui = ease(prog(t, 7.7, 9.0));                     // viewer + dock assemble
  const exit = inOut(prog(t, 46.8, 48.2));                 // panels leave

  // pointer keys need the measured layout (and button positions from a first full pass)
  if (!BTN.measured) { const m = pen(Object.assign(document.createElement('canvas'), { width: 4, height: 4 }).getContext('2d')); answer2(m, IX, LOG_TOP + L.blocks[1].ay, IW, Infinity); answer5(m, IX, LOG_TOP + L.blocks[4].ay, IW, Infinity); BTN.measured = true; }
  const P = pointer(cursorKeys(), t);
  const clicks = [11.3, 17.05, 18.5, 23.6, 25.85, 27.3, 31.75, 33.1, 36.55, 38.9, 44.6];
  const typingIdx = EX.findIndex(e => e.type && t >= e.type[0] - .3 && t < e.ask);

  cam(ctx, c, () => {
    // ── intro: Bizz on paper ──
    if (fly < 1) {
      FLOAT.forEach((f, i) => {
        const a = f.a + t * f.sp, px = 960 + Math.cos(a) * f.r * 1.5, py = 500 + Math.sin(a) * f.r * .55, w = 300 * f.z;
        const op = ease(prog(t, .2 + i * .1, 1.2 + i * .1)) * (1 - fly) * .9;
        layer(ctx, Math.abs(f.z - 1) * 7, gg => { gg.save(); gg.globalAlpha = op; gg.shadowColor = 'rgba(20,22,26,.18)'; gg.shadowBlur = 24; gg.shadowOffsetY = 10; gg.fillStyle = '#fff'; gg.fillRect(px - w / 2, py - w / 3, w, w * 2 / 3); gg.shadowColor = 'transparent'; drawReal(gg, f.s, px - w / 2, py - w / 3, w, { thumb: true }); gg.restore(); });
      });
    }
    // the avatar: centre → dock header
    const ax = lerp(960, DX + 44 + (1 - ui) * 60, fly), ay = lerp(470, DY + 44, fly), as = lerp(640, 74, fly);
    const lookIntro = [960 + Math.cos(t * .9) * 600, 470 + Math.sin(t * .6) * 220];
    const talkIntro = (t > 1.4 && t < 3.0) || (t > 4.6 && t < 6.6) ? .5 + .5 * Math.sin(t * 15) : 0;

    // ── viewer ──
    const viewerFocus = c.focus > .5 ? (c.focus - .5) * 2 * 4 : 0, dockFocus = c.focus < .5 ? (.5 - c.focus) * 2 * 3 : 0;
    if (ui > 0) {
      const vx = VX - (1 - ui) * 120 - exit * 1300;
      layer(ctx, viewerFocus, gg => {
        gg.save(); gg.globalAlpha = ui * (1 - exit);
        const gp = pen(gg);
        gg.shadowColor = 'rgba(20,22,26,.25)'; gg.shadowBlur = 50; gg.shadowOffsetY = 22; gp.box(vx, VY, VW, VH, 12, '#15181c'); gg.shadowColor = 'transparent';
        const v = viewAt(t), idx = v.s === S104 ? 5 : 6;
        const sw = prog(t, T_SHOW + .05, T_SHOW + .45), swap = Math.sin(sw * Math.PI);   // a quick soft swap between sheets
        viewerChrome(gg, vx, VY, VW, VH, v.s, { index: idx, total: 63, zoom: v.zoom });
        const Pv = viewerSheet(gg, vx, VY + 56, VW, VH - 196, v.s, { cx: v.cx, cy: v.cy, zoom: v.zoom, blur: swap * 6 + (prog(t, 28.35, 28.5) * (1 - prog(t, 28.5, 28.75))) * 6 });
        gg.save(); gg.beginPath(); gg.rect(vx, VY + 56, VW, VH - 196); gg.clip();
        // evidence: Q1 → "MILLWORK SEE ID-113" on elevation 5
        if (v.s === S104 && t > 14.4 && t < 18.2) hitBox(gg, Pv.r(SEE113), { current: true, ping: prog(t, 14.6, 15.4), a: ease(prog(t, 14.3, 14.7)) * (1 - prog(t, 17.6, 18.1)) });
        // Q2 → every W-2 on ID-105, staggered
        if (v.s === S105) W2_105.forEach((w, i) => { const t0 = T_SHOW + 1.3 + (w.c[0] / 2592) * 1.2; hitBox(gg, Pv.r(w.box), { current: false, ping: prog(t, t0, t0 + .7), a: ease(prog(t, t0 - .1, t0 + .2)), pad: 3 }); });
        // Q3 → the printed dimension
        if (v.s === S104 && t > 29.6 && t < 34) { const r = Pv.r(DIM.box); hitBox(gg, r, { current: true, ping: prog(t, 29.9, 30.7), a: ease(prog(t, 29.5, 29.9)) * (1 - prog(t, 33.2, 33.8)) });
          pen(gg).alpha(ease(prog(t, 30.2, 30.6)) * (1 - prog(t, 33.2, 33.8)), () => { pen(gg).pill('13 LF', r[0] + r[2] / 2, r[1] - 34, '#fff', C.hitNow, { align: 'center', size: 15, mono: true }); }); }
        gg.restore();
        // search pill in the viewer while W-2 is shown
        if (v.s === S105) pen(gg).alpha(ease(prog(t, T_SHOW + 1.2, T_SHOW + 1.6)), () => { pen(gg).pill('W-2 · 27 on this sheet', vx + 24, VY + VH - 111, '#15181c', '#ffb000', { size: 13, mono: true }); });
        // thumbnail strip
        const sx0 = vx + 24, sy = VY + VH - 72;
        for (let k = 0; k < 14; k++) { const s = HERO[k], on = s === v.s, x = sx0 + k * 74; gg.globalAlpha = ui * (1 - exit) * (on ? 1 : .55); drawReal(gg, s, x, sy, 64, { thumb: true }); if (on) pen(gg).box(x - 2, sy - 2, 68, 64 * 2 / 3 + 4, 3, null, C.light, 2); }
        gg.restore();
      });
    }

    // ── dock ──
    if (ui > 0) {
      const dx = DX + (1 - ui) * 120 + exit * 700;
      layer(ctx, dockFocus, gg => {
        gg.save(); gg.globalAlpha = ui * (1 - exit);
        const gp = pen(gg);
        gp.card(dx, DY, DW, DH, 14, { lift: 1.1 });
        const busyNow = EX.some(e => t > e.ask + .1 && t < e.ans);
        const answering = EX.find(e => t > e.ans && t < e.ans + 2.4);
        if (fly >= 1) bizzHeader(gg, dx, DY, DW, t, { busy: busyNow, look: answering ? [VX + 600, 540] : P, talk: answering ? .5 + .5 * Math.sin(t * 15) : 0 });
        else { gp.alpha(ease(prog(t, 8.2, 8.8)), () => { gp.text('Bizz', dx + 92, DY + 32, font(700, 22, 'display'), C.ink); gp.text('Your BidFlow assistant', dx + 92, DY + 58, font(500, 14), C.ink3); gp.pill('Looking at: this request', dx + DW - 18, DY + 44, C.brand, C.tint, { align: 'right', size: 11, mono: true }); gp.line(dx, DY + 88, dx + DW, DY + 88, C.line); }); }

        // the log
        const ix = IX + (dx - DX), sc = scrollAt(t);
        gg.save(); gg.beginPath(); gg.rect(dx, DY + 89, DW, LOG_BOT - DY - 89 + 6); gg.clip(); gg.translate(0, -sc);
        const wA = ease(prog(t, 8.9, 9.5));
        gp.alpha(wA, () => gp.rich(WELCOME, ix, LOG_TOP + 10, IW, 16, C.ink2));
        const chipTop = LOG_TOP + L.welcomeH - CHIPS.length * 46 - 10;
        CHIPS.forEach((s, i) => {
          const a = ease(prog(t, 9.4 + i * .12, 9.9 + i * .12)), hit = i === 0 && t > 11.3;
          gp.alpha(a * (hit ? 1 : 1 - .5 * prog(t, 11.4, 11.8)), () => {
            const w = gp.width(s, font(600, 14)) + 32, y = chipTop + i * 46 + 10;
            gp.box(ix + (1 - a) * 14, y, w, 36, 18, hit ? C.brand : C.tint, C.brand, 1); gp.text(s, ix + 16 + (1 - a) * 14, y + 18.5, font(600, 14), hit ? '#fff' : C.brand);
          });
        });
        EX.forEach((e, i) => {
          if (t < e.ask) return;
          const b = L.blocks[i], qa = ease(prog(t, e.ask, e.ask + .35));
          gg.save(); gg.translate(0, (1 - qa) * 14); userBubble(gg, ix, IW, LOG_TOP + b.qy, e.q, qa); gg.restore();
          if (t > e.ask + .25 && t < e.ans) workingDots(gg, ix + 6, LOG_TOP + b.ay + 16, t);
          if (t >= e.ans) {
            const extra = i === 1 ? prog(t, T_SHOW, T_SHOW + .1) : i === 4 ? prog(t, T_COPY, T_COPY + .1) : 0;
            e.draw(gp, ix, LOG_TOP + b.ay, IW, t - e.ans, extra);
          }
        });
        gg.restore();
        // fade at the top of the log
        const fg = gg.createLinearGradient(0, DY + 89, 0, DY + 130); fg.addColorStop(0, 'rgba(255,255,255,1)'); fg.addColorStop(1, 'rgba(255,255,255,0)');
        gg.fillStyle = fg; gg.fillRect(dx + 2, DY + 89, DW - 4, 41);

        // input
        const typing = typingIdx >= 0 ? EX[typingIdx] : null, draft = typing ? typed(typing.q, t, typing.type[0], typing.q.length / (typing.type[1] - typing.type[0])) : '';
        const [ix0, iy0, iw0, ih0] = INPUT, ix1 = ix0 + (dx - DX);
        gp.line(dx, iy0 - 20, dx + DW, iy0 - 20, C.line);
        gp.box(ix1, iy0, iw0, ih0, 10, C.card, typing ? C.brand : C.lineS, typing ? 1.5 : 1);
        gg.save(); gg.beginPath(); gg.rect(ix1 + 12, iy0, iw0 - 76, ih0); gg.clip();
        const dw = gp.width(draft, font(500, 15)), shift = Math.max(0, dw - (iw0 - 100));
        gp.text(draft || 'Ask about this request…', ix1 + 18 - shift, iy0 + ih0 / 2, font(500, 15), draft ? C.ink : C.ink4);
        if (typing && Math.floor(t * 2.6) % 2 === 0) { gg.fillStyle = C.brand; gg.fillRect(ix1 + 19 + dw - shift, iy0 + 16, 1.5, ih0 - 32); }
        gg.restore();
        gp.box(ix1 + iw0 - 50, iy0 + 8, 40, 40, 8, draft ? C.brand : C.lineS); icon.send(gg, ix1 + iw0 - 30, iy0 + 28, 18, '#fff');
        gg.restore();
      });
    }

    // the avatar on top while it flies
    if (fly < 1) {
      const lk = lookIntro, bob = Math.sin(t * 1.6) * 6 * (1 - fly);
      // soft floor shadow under the head during the intro
      g.alpha((1 - fly) * ease(prog(t, .1, .8)), () => { const sy = ay + as * .36, sg = ctx.createRadialGradient(ax, sy, 0, ax, sy, as * .3); sg.addColorStop(0, 'rgba(20,22,26,.14)'); sg.addColorStop(1, 'rgba(20,22,26,0)'); ctx.fillStyle = sg; ctx.save(); ctx.translate(ax, sy); ctx.scale(1, .18); ctx.translate(-ax, -sy); ctx.fillRect(ax - as, sy - as, as * 2, as * 2); ctx.restore(); });
      const pop = outBack(clamp(prog(t, .15, .9)), 1.1);
      g.alpha(ease(prog(t, .1, .5)), () => bizz(ctx, ax, ay + bob, as * (fly > 0 ? 1 : pop), { look: fly > .3 ? [VX + 600, 540] : lk, talk: talkIntro * (1 - fly), blink: blinkAt(t, .7), tilt: drift(t, .3, .03, 4) * (1 - fly) }));
    }

    // cursor (in camera space so it scales with the zoom, screen-studio style)
    const cur = ease(prog(t, 9.4, 9.9)) * (1 - prog(t, 46.6, 47.2));
    if (cur > 0) {
      const rp = rippleAt(t, clicks); if (rp) g.ripple(...pointer(cursorKeys(), rp[1]), rp[0]);
      g.alpha(cur, () => g.cursor(P[0], P[1], 1.15, pressAt(t, clicks)));
    }
  });

  // type
  headline(ctx, 'Meet Bizz.', 960, 850, showing(t, 1.2, 4.4, .8, .5), { size: 76, align: 'center' });
  headline(ctx, 'It knows every sheet.', 960, 850, showing(t, 4.4, 7.4, .8, .5), { size: 76, align: 'center', accent: 'every sheet.' });
  headline(ctx, 'It answers — and shows you where.', 960, 560, showing(t, 47.6, 50.2, .8, .6), { size: 64, align: 'center', accent: 'shows you where.' });
  // what Bizz is doing with the open sheet, said plainly
  caption(ctx, 'Bizz works on the sheet you have open.', showing(t, 12.2, 17.0, .7, .5), { x: 651, y: 1000 });
  caption(ctx, 'Ask where — Bizz takes you there.', showing(t, 24.0, 26.8, .7, .5), { y: 1000 });
  caption(ctx, 'Straight to the printed dimension.', showing(t, 29.7, 32.6, .7, .5), { x: 651, y: 1000 });
  chapter(ctx, 7, 'Bizz', showing(t, .4, 46.8, .6, .6));
}

export default { name: 'bizz', dur: DUR, draw, mb: t => (t > 7.2 && t < 8.8) || (t > 23.5 && t < 25) ? 3 : 1 };
