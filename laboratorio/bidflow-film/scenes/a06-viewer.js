// ACT 6 — VIEWER (≈32 s)
// Contact sheet of the 63 real sheets in space → a click opens ID-104 in the viewer → deep zoom on the
// slat wall (tiles resolve from blur) → pan → next sheet → "Search this sheet": W-2, real hits framed,
// Enter flies match to match → back to ID-104 with the evidence overlay.
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, hash, spring } from '../lib/core.js';
import { paper } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { ALL, sheet, words, drawReal, img } from '../lib/real.js';
import { viewerChrome, hitBox, pointer, pressAt, rippleAt } from '../lib/app.js';
import { headline, showing, chapter } from '../lib/type.js';
import * as S from '../lib/stage.js';

const FULL = 32;                                     // timeline as authored; the W-2 search (16.6–26.0) is cut — act 6b does search
const S104 = sheet('ID-104'), S105 = sheet('ID-105');
const I104 = ALL.findIndex(s => s.no === 'ID-104');

// ── layout ─────────────────────────────────────────────────────────────────
const V = { x: 90, y: 168, w: 1740, h: 830 };
const SA = { x: V.x + 16, y: V.y + 60, w: V.w - 32, h: V.h - 60 - 112 };
const fitK = s => Math.min((SA.w - 40) / s.pt[0], (SA.h - 40) / s.pt[1]);
function sheetView(ctx, s, cx, cy, zoom, dx = 0, { thumb = false } = {}) {
  const k = fitK(s) * zoom, ox = SA.x + SA.w / 2 - cx * k + dx, oy = SA.y + SA.h / 2 - cy * k;
  drawReal(ctx, s, ox, oy, s.pt[0] * k, { thumb });
  return { k, ox, oy, p: (a, b) => [ox + a * k, oy + b * k], r: ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k] };
}

// ── phase A: contact sheet in space ────────────────────────────────────────
const COLS = 9, TW = 360, TH = 300, GX = 392, GY = 334;
const tilePos = i => [((i % COLS) - (COLS - 1) / 2) * GX, (3 - Math.floor(i / COLS)) * GY, 0];
function tileCanvas(ctx, w, h, s) {
  const g = pen(ctx);
  g.box(6, 6, w - 12, h - 12, 10, '#ffffff', C.line);
  const im = img(s.thumb);
  if (im) { const k = Math.min((w - 36) / im.width, (h - 82) / im.height), iw = im.width * k, ih = im.height * k; ctx.drawImage(im, (w - iw) / 2, 18 + (h - 82 - ih) / 2, iw, ih); }
  g.line(6, h - 56, w - 6, h - 56, C.line);
  g.text(s.no, 22, h - 31, font(600, 19, 'mono'), C.ink);
  const col = s.cls === 'PLAN' ? C.brand : s.cls === 'ELEV' ? C.ok : C.violet;
  g.pill(s.cls, w - 20, h - 31, col, s.cls === 'PLAN' ? C.tint : s.cls === 'ELEV' ? C.okT : C.violetT, { align: 'right', size: 12, mono: true });
}
const CAM = [
  [0.0, [-1500, -2700, 1300], [-200, 400, 0], 34, .05, 2.4],
  [2.6, [-500, -1900, 2700], [0, 420, 0], 32, .02, 1.6],
  [5.4, [0, 452, 4211], [0, 452, 0], 30, 0, 0],
];
const OPEN = 7.0;                                   // click on ID-104
const LB = 8.2;                                     // lightbox fully open

function contactSheet(ctx, t) {
  S.begin('#f3f1ec');
  const c = keysCam(t);
  ALL.forEach((s, i) => {
    const map = S.surface('vw-tile' + i, TW, TH, g => tileCanvas(g, TW, TH, s), 'v1');
    const [x, y] = tilePos(i), d = Math.hypot(x, y - 400) / 3000, rise = ease(prog(t, .1 + d * .9, 1.3 + d * .9));
    const pick = i === I104 ? ease(prog(t, OPEN - .25, OPEN + .05)) * (1 - prog(t, OPEN + .1, OPEN + .5)) : 0;
    S.plane('vw-tile' + i, map, { pos: [x, y, (1 - rise) * -600 + pick * 40], size: [TW, TH], opacity: rise, shadow: .55 + pick, order: i });
  });
  const frame = S.render(c);
  ctx.drawImage(frame, 0, 0);
  return c;
}
function keysCam(t) {
  let i = 0; while (i < CAM.length - 2 && t > CAM[i + 1][0]) i++;
  const [t0, p0, l0, f0, r0, a0] = CAM[i], [t1, p1, l1, f1, r1, a1] = CAM[i + 1], u = inOut(prog(t, t0, t1));
  return { pos: p0.map((v, k) => lerp(v, p1[k], u)), look: l0.map((v, k) => lerp(v, l1[k], u)), fov: lerp(f0, f1, u), roll: lerp(r0, r1, u), aperture: lerp(a0, a1, u), maxblur: .01 };
}
// screen rect of the ID-104 thumbnail when the camera has settled (computed once, camera is static then)
let tileRectCache = null;
function tileRect() {
  if (tileRectCache) return tileRectCache;
  const [x, y] = tilePos(I104), a = S.project([x - TW / 2 + 18, y + TH / 2 - 18, 0]), b = S.project([x + TW / 2 - 18, y - TH / 2 + 64, 0]);
  return (tileRectCache = [a[0], a[1], b[0] - a[0], b[1] - a[1]]);
}

// ── viewer camera (sheet, centre, zoom, slide offset) ──────────────────────
const SLATS = [1275, 262];
const NEXT = 15.6, BACK = 26.3;                      // arrow clicks
function viewAt(t) {
  if (t < NEXT + .1) {
    const zin = inOut(prog(t, 8.9, 10.9)), pan = inOut(prog(t, 12.6, 14.0)), zout = inOut(prog(t, 14.1, 15.2));
    let cx = lerp(1296, SLATS[0], zin), cy = lerp(864, SLATS[1], zin), z = Math.exp(lerp(0, Math.log(3.1), zin));
    cx = lerp(cx, 1585, pan); cy = lerp(cy, 228, pan);
    cx = lerp(cx, 1296, zout); cy = lerp(cy, 864, zout); z = Math.exp(lerp(Math.log(z), 0, zout));
    return { s: S104, cx, cy, z };
  }
  if (t < BACK) {
    const slide = inOut(prog(t, NEXT + .1, NEXT + .75));
    if (slide < 1) return { s: S105, from: S104, cx: 1296, cy: 864, z: 1, slide, dir: 1 };
    // fly between search matches
    let v = { s: S105, cx: 1296, cy: 864, z: 1 };
    HITS_ORDER.slice(0, 3).forEach((h, k) => {
      const u = inOut(prog(t, ENTER[k], ENTER[k] + 1.1)), d = Math.hypot(h.c[0] - v.cx, h.c[1] - v.cy);
      const dip = k > 0 ? Math.sin(u * Math.PI) * clamp(d / 1200) * .7 : 0;
      v = { s: S105, cx: lerp(v.cx, h.c[0] - 60, u), cy: lerp(v.cy, h.c[1], u), z: Math.exp(lerp(Math.log(v.z), Math.log(4.2), u) - dip) };
    });
    const back = inOut(prog(t, 25.0, 26.0));
    return { s: S105, cx: lerp(v.cx, 1296, back), cy: lerp(v.cy, 864, back), z: Math.exp(lerp(Math.log(v.z), 0, back)) };
  }
  const slide = inOut(prog(t, BACK + .1, BACK + .75));
  if (slide < 1) return { s: S104, from: S105, cx: 1296, cy: 864, z: 1, slide, dir: -1 };
  const z = inOut(prog(t, 28.6, 29.8));
  return { s: S104, cx: lerp(1296, 1290, z), cy: lerp(864, 1000, z), z: lerp(1, 1.45, z) };
}

// ── search: real W-2 hits on ID-105, in reading order ──────────────────────
const HITS = words(S105, 'W-2');
const HITS_ORDER = [...HITS].sort((a, b) => (a.box[1] - b.box[1]) || (a.box[0] - b.box[0]));
const ENTER = [19.9, 21.5, 23.1];
const where = ([x, y]) => `${y < 576 ? 'top' : y < 1152 ? 'middle' : 'bottom'} ${x < 864 ? 'left' : x < 1728 ? 'center' : 'right'}`.replace('middle center', 'center');
function context(s, h) {
  const near = s.words.filter(w => Math.abs((w[2] + w[4]) / 2 - h.c[1]) < 14 && w[1] > h.box[0] - 150 && w[3] < h.box[2] + 160).sort((a, b) => a[1] - b[1]);
  return near.map(w => w[0]).join(' ').slice(0, 30);
}
const RESULTS = HITS_ORDER.slice(0, 7).map(h => ({ h, where: where(h.c), ctx: context(S105, h) }));

function searchPanel(ctx, t, cur) {
  const g = pen(ctx), o = ease(prog(t, 17.2, 17.8)) * (1 - ease(prog(t, 25.2, 25.8)));
  if (o <= 0) return;
  const P = { x: SA.x + SA.w - 418, y: SA.y + 18, w: 400, h: 536 };
  ctx.save(); ctx.translate((1 - o) * 40, 0); ctx.globalAlpha *= o;
  ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
  g.box(P.x, P.y, P.w, P.h, 10, 'rgba(29,33,39,.97)'); ctx.shadowColor = 'transparent';
  g.text('Search this sheet', P.x + 20, P.y + 28, font(600, 14), '#f3f1ec');
  g.kbd('Ctrl', P.x + P.w - 110, P.y + 28, 10); g.kbd('F', P.x + P.w - 68, P.y + 28, 10); g.kbd('/', P.x + P.w - 38, P.y + 28, 10);
  const q = t < 17.6 ? '' : 'W-2'.slice(0, Math.floor((t - 17.6) * 6));
  g.box(P.x + 16, P.y + 52, P.w - 32, 44, 7, 'rgba(255,255,255,.07)', C.light, 1.5);
  icon.search(ctx, P.x + 38, P.y + 74, 16, 'rgba(243,241,236,.7)');
  g.text(q, P.x + 60, P.y + 74.5, font(600, 17, 'mono'), '#fff');
  if (Math.floor(t * 2.4) % 2 === 0 && t < 19.8) { ctx.fillStyle = C.light; ctx.fillRect(P.x + 61 + g.width(q, font(600, 17, 'mono')), P.y + 63, 1.6, 22); }
  const shown = ease(prog(t, 18.2, 18.7));
  g.alpha(shown, () => {
    g.text(`${HITS.length} matches`, P.x + 20, P.y + 122, font(500, 13), 'rgba(243,241,236,.6)');
    g.text(`${cur + 1} / ${HITS.length}`, P.x + P.w - 20, P.y + 122, font(600, 14, 'mono'), C.light, 'right');
    g.text('Enter ↵  next   ·   Shift+Enter  previous', P.x + 20, P.y + P.h - 22, font(500, 11, 'mono'), 'rgba(243,241,236,.42)');
    RESULTS.forEach((r, i) => {
      const y = P.y + 146 + i * 50, a = ease(prog(t, 18.3 + i * .06, 18.7 + i * .06)), on = i === cur;
      g.alpha(a, () => {
        if (on) g.box(P.x + 10, y, P.w - 20, 44, 6, 'rgba(255,122,0,.16)');
        if (on) { ctx.fillStyle = C.hitNow; ctx.fillRect(P.x + 10, y + 8, 3, 28); }
        g.text('W-2', P.x + 26, y + 15, font(700, 13, 'mono'), on ? '#ffb066' : '#f3f1ec');
        g.text(r.ctx || 'wall finish', P.x + 70, y + 15, font(500, 13, 'mono'), 'rgba(243,241,236,.62)');
        g.text(r.where, P.x + 26, y + 33, font(500, 12), 'rgba(243,241,236,.45)');
      });
    });
  });
  ctx.restore();
}

// ── evidence overlay on ID-104 ─────────────────────────────────────────────
const LQ = words(S104, 'LQ-1'), W2 = words(S104, 'W-2').slice(0, 2), DIM = words(S104, "13'-0\"")[0];
const EVID = [
  { n: '01', name: 'Slat feature wall', col: '#2f6ba4', boxes: [[LQ[0].box[0], LQ[0].box[1], LQ[8].box[2], LQ[0].box[3]], DIM.box, ...W2.map(w => w.box)], total: 3, quote: 'LQ-1  ·  13\'-0"' },
  { n: '02', name: 'Reception desk', col: '#a3691a', boxes: [[1120, 1507, 1172, 1537], [1036, 1470, 1112, 1545]], total: 2, quote: 'MILLWORK SEE ID-113' },
  { n: '08', name: 'Walnut tambour wall', col: '#3d8f73', boxes: words(S104, 'W-1').map(w => w.box), total: 3, quote: 'W-1' },
];
const EV0 = 27.4;
function evidence(ctx, t, P) {
  const g = pen(ctx);
  EVID.forEach((e, j) => e.boxes.forEach((b, k) => {
    const a = ease(prog(t, EV0 + .2 + j * .35 + k * .05, EV0 + .6 + j * .35 + k * .05));
    if (a <= 0) return;
    const [x, y, w, h] = P.r(b), focus = j === 1 ? ease(prog(t, 29.6, 30.1)) : 0, dim = 1 - ease(prog(t, 29.6, 30.1)) * (j === 1 ? 0 : .55);
    g.alpha(a * dim, () => { g.box(x - 4, y - 4, w + 8, h + 8, 3, e.col + '22', e.col, 2 + focus * 1.5); });
  }));
}
function evidenceLegend(ctx, t) {
  const g = pen(ctx), o = ease(prog(t, EV0 + .1, EV0 + .7));
  if (o <= 0) return;
  const x = SA.x + 18, y = SA.y + 18, w = 360;
  ctx.save(); ctx.globalAlpha *= o; ctx.translate((1 - o) * -30, 0);
  g.card(x, y, w, 64 + EVID.length * 54, 10, { lift: .8 });
  g.label('Evidence · this sheet', x + 20, y + 30, C.ink3, 11);
  EVID.forEach((e, j) => {
    const yy = y + 70 + j * 54, a = ease(prog(t, EV0 + .3 + j * .35, EV0 + .8 + j * .35)), hl = j === 1 ? ease(prog(t, 29.5, 29.9)) : 0;
    g.alpha(a, () => {
      if (hl > 0) g.alpha(hl, () => g.box(x + 10, yy - 22, w - 20, 44, 6, C.amberT));
      g.box(x + 20, yy - 7, 14, 14, 3, e.col);
      g.text(`${e.n} · ${e.name}`, x + 46, yy, font(600, 14), C.ink);
      g.text(`located ${e.total}/${e.total}`, x + w - 20, yy, font(600, 12, 'mono'), C.ok, 'right');
    });
  });
  ctx.restore();
}

// ── thumbnail strip ────────────────────────────────────────────────────────
function strip(ctx, t, active) {
  const g = pen(ctx), y = V.y + V.h - 96, h = 72, w = 106, gap = 10;
  const centre = active, x0 = V.x + V.w / 2 - centre * (w + gap) - w / 2;
  g.clip(V.x + 16, y - 6, V.w - 32, h + 18, () => {
    ALL.forEach((s, i) => {
      const x = x0 + i * (w + gap);
      if (x < V.x - w || x > V.x + V.w) return;
      const im = img(s.thumb), on = i === Math.round(active);
      g.box(x, y, w, h, 4, '#fff');
      if (im) { const k = Math.min((w - 6) / im.width, (h - 6) / im.height); ctx.drawImage(im, x + (w - im.width * k) / 2, y + (h - im.height * k) / 2, im.width * k, im.height * k); }
      if (!on) { ctx.fillStyle = 'rgba(21,24,28,.38)'; ctx.fillRect(x, y, w, h); }
      else g.box(x - 3, y - 3, w + 6, h + 6, 6, null, C.light, 2.5);
    });
  });
  // fade the ends
  const fl = ctx.createLinearGradient(V.x + 16, 0, V.x + 200, 0); fl.addColorStop(0, '#15181c'); fl.addColorStop(1, 'rgba(21,24,28,0)');
  ctx.fillStyle = fl; ctx.fillRect(V.x + 16, y - 6, 184, h + 18);
  const fr = ctx.createLinearGradient(V.x + V.w - 200, 0, V.x + V.w - 16, 0); fr.addColorStop(0, 'rgba(21,24,28,0)'); fr.addColorStop(1, '#15181c');
  ctx.fillStyle = fr; ctx.fillRect(V.x + V.w - 200, y - 6, 184, h + 18);
}
function arrows(ctx, a = 1, pressR = 0, pressL = 0) {
  const g = pen(ctx), cy = SA.y + SA.h / 2;
  g.alpha(a, () => {
    [[SA.x + 34, 'left', pressL], [SA.x + SA.w - 34, 'right', pressR]].forEach(([x, dir, p]) => {
      g.dot(x, cy, 24 * (1 - p * .08), 'rgba(21,24,28,.72)'); icon.chevron(ctx, x + (dir === 'left' ? -2 : 2), cy, 20, '#fff', dir);
    });
  });
}

// ── act ────────────────────────────────────────────────────────────────────
function drawFull(ctx, t) {
  const g = pen(ctx);
  paper(ctx, { color: C.paper, grid: .5 });

  // phase A: contact sheet (3D) until the lightbox covers it
  let tr = null;
  if (t < LB + .2) {
    contactSheet(ctx, t);
    // paper veil so the 3D contact sheet hands over to the flat page
    const veil = ease(prog(t, 7.6, 8.3));
    if (veil > 0) { ctx.fillStyle = `rgba(247,246,243,${veil})`; ctx.fillRect(0, 0, 1920, 1080); paper(ctx, { color: 'rgba(0,0,0,0)', grid: .5 * veil }); }
    if (t >= OPEN - .6) tr = tileRect();
    // contact sheet header (product UI label)
    const hd = ease(prog(t, 1.2, 2)) * (1 - ease(prog(t, OPEN, OPEN + .5)));
    g.alpha(hd, () => {
      g.box(1350, 92, 480, 46, 8, 'rgba(255,255,255,.92)', C.line);
      g.text('Contact Sheet', 1372, 115.5, font(700, 16, 'display'), C.ink); g.text('· the document at a glance', 1494, 115.5, font(500, 14), C.ink3);
      g.text('63 sheets', 1810, 115.5, font(600, 13, 'mono'), C.brand, 'right');
    });
  }

  // lightbox: grows out of the clicked thumbnail
  const open = inOut(prog(t, OPEN + .1, LB));
  const leave = easeIn(prog(t, FULL - 1.3, FULL - .2));
  if (open > 0) {
    const from = tr ?? [800, 300, 300, 200];
    const vx = lerp(from[0] - 20, V.x, open), vy = lerp(from[1] - 20, V.y, open), vw = lerp(from[2] + 40, V.w, open), vh = lerp(from[3] + 40, V.h, open);
    ctx.save();
    if (leave > 0) { ctx.translate(960, 583); ctx.scale(1 - leave * .06, 1 - leave * .06); ctx.translate(-960, -583); ctx.globalAlpha *= 1 - leave; }
    ctx.shadowColor = 'rgba(20,22,26,.35)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 24;
    g.box(vx, vy, vw, vh, 12, '#15181c'); ctx.shadowColor = 'transparent';
    if (open < 1) {
      // the thumbnail's sheet scales into the fitted sheet
      const k1 = fitK(S104), fw = S104.pt[0] * k1, fh = S104.pt[1] * k1, fx = SA.x + (SA.w - fw) / 2, fy = SA.y + (SA.h - fh) / 2;
      drawReal(ctx, S104, lerp(from[0], fx, open), lerp(from[1], fy, open), lerp(from[2], fw, open));
    } else viewer(ctx, t);
    ctx.restore();
  }

  // cursor
  cursorLayer(ctx, t, tr);

  // headlines in the top band
  headline(ctx, 'A viewer built for drawings.', 112, 128, showing(t, 1.6, 16.6, .9, .6), { size: 46 });
  headline(ctx, 'Search any sheet. Instantly.', 112, 128, showing(t, 17.0, 26.4, .9, .6), { size: 46, accent: 'Instantly.' });
  headline(ctx, 'Every line, pinned to its proof.', 112, 128, showing(t, 27.0, FULL - .9, .9, .6), { size: 46 });
  ctx.textAlign = 'left';   // chapter() inherits the current alignment
  chapter(ctx, 5, 'Viewer', showing(t, .2, FULL - .6, .8, .6));
}

function viewer(ctx, t) {
  const g = pen(ctx), v = viewAt(t);
  const s = v.s, idx = ALL.findIndex(a => a.no === s.no);
  let P = null;
  // chrome first (it paints the whole dark frame), the sheet on top
  viewerChrome(ctx, V.x, V.y, V.w, V.h, s, { index: idx + 1, total: ALL.length, zoom: v.z });
  g.clip(SA.x, SA.y, SA.w, SA.h, () => {
    ctx.fillStyle = '#1d2026'; ctx.fillRect(SA.x, SA.y, SA.w, SA.h);
    if (v.from) {
      const D = fitK(s) * s.pt[0] + 90, dx = D * v.slide * v.dir;
      sheetView(ctx, v.from, 1296, 864, 1, -dx);
      sheetView(ctx, s, 1296, 864, 1, D * v.dir - dx);
      return;
    }
    // deep zoom: stretched preview while moving, tiles resolve when the camera stops
    const deep = s === S104 && t > 8.9 && t < 15.3;
    const blurred = deep ? clamp(prog(t, 8.9, 9.25)) * (1 - tilesDone(t)) : 0;
    if (deep && t < 12.6) {
      P = sheetView(ctx, s, v.cx, v.cy, v.z);
      if (blurred > 0) {
        ctx.save(); ctx.globalAlpha *= blurred; ctx.filter = 'blur(2.5px)'; sheetView(ctx, s, v.cx, v.cy, v.z, 0, { thumb: true }); ctx.restore();
        tiles(ctx, t, v);
      }
    } else P = sheetView(ctx, s, v.cx, v.cy, v.z);
    // search hits
    if (s === S105 && t > 18.2 && t < 25.8) {
      const cur = curHit(t), fade = 1 - ease(prog(t, 25.0, 25.7));
      HITS_ORDER.forEach((h, i) => {
        const a = ease(prog(t, 18.2 + i * .025, 18.6 + i * .025)) * fade, isCur = i === cur && t > 19.0;
        const ping = isCur ? prog(t, i === 0 ? 19.0 : ENTER[i] + .9, (i === 0 ? 19.0 : ENTER[i] + .9) + .8) : 0;
        hitBox(ctx, P.r(h.box), { current: isCur, ping, a, pad: 3 * Math.min(2, v.z) });
      });
    }
    if (s === S104 && t > EV0) evidence(ctx, t, P);
  });
  // a quote on hover over the reception-desk evidence
  if (P && s === S104 && t > 29.8) {
    const [x, y] = P.p(1146, 1505), a = ease(prog(t, 29.9, 30.3));
    g.alpha(a, () => {
      const f = font(500, 14, 'mono'), w = g.width('"MILLWORK SEE ID-113"', f) + 30;
      g.box(x - w / 2, y - 64, w, 40, 8, '#ffffff', C.line); g.text('"MILLWORK SEE ID-113"', x, y - 43.5, f, C.ink, 'center');
      g.text('Printed on sheet', x, y - 78, font(600, 11, 'mono'), C.ink3, 'center');
    });
  }
  // zoom control over the sheet
  const zx = V.x + V.w - 236, zy = V.y + V.h - 130;
  g.box(zx, zy, 206, 38, 19, 'rgba(21,24,28,.82)');
  icon.minus(ctx, zx + 26, zy + 19, 16, '#f3f1ec'); icon.plus(ctx, zx + 180, zy + 19, 16, '#f3f1ec');
  g.text(`${v.z.toFixed(2)}×`, zx + 103, zy + 19.5, font(600, 13, 'mono'), '#f3f1ec', 'center');
  // resolution · zoom indicator next to the zoom control
  const px = s === S104 ? '6221×4147px' : '5184×3456px';
  { const f = font(500, 12, 'mono'), label = `${px} · ${v.z.toFixed(2)}×`, w = g.width(label, f) + 24;
    g.box(V.x + V.w - 30 - w, V.y + V.h - 164, w, 28, 14, 'rgba(21,24,28,.82)'); g.text(label, V.x + V.w - 42, V.y + V.h - 149.5, f, 'rgba(243,241,236,.75)', 'right'); }
  // evidence toggle in the top bar
  const evOn = t > EV0;
  g.box(V.x + V.w - 660, V.y + 16, 160, 30, 15, evOn ? C.light : 'rgba(255,255,255,.08)');
  g.text('Show evidence', V.x + V.w - 580, V.y + 31.5, font(600, 12), evOn ? C.ink : 'rgba(243,241,236,.75)', 'center');
  strip(ctx, t, lerp(idx - (v.from ? (v.dir * (1 - v.slide)) : 0), idx, 1));
  arrows(ctx, ease(prog(t, LB, LB + .6)) * (1 - ease(prog(t, 17, 17.4))) + ease(prog(t, 25.6, 26)) * (1 - ease(prog(t, 27, 27.4))), pressAt(t, [NEXT]), pressAt(t, [BACK]));
  searchPanel(ctx, t, curHit(t));
  if (s === S104 && t > EV0 && !v.from) evidenceLegend(ctx, t);
  // Ctrl+F keystroke hint
  const kh = ease(prog(t, 16.8, 17.1)) * (1 - ease(prog(t, 17.6, 18)));
  g.alpha(kh, () => { g.box(960 - 92, 560, 184, 64, 12, 'rgba(21,24,28,.85)'); g.kbd('Ctrl', 960 - 58, 592, 15); g.text('+', 960 + 4, 592, font(600, 18), '#fff', 'center'); g.kbd('F', 960 + 26, 592, 15); });
}
const curHit = t => t < ENTER[1] + .55 ? 0 : t < ENTER[2] + .55 ? 1 : 2;
const tilesDone = t => clamp(prog(t, 11.0, 12.4));
function tiles(ctx, t, v) {
  // sharp tiles land one by one, centre first; unloaded tiles show a faint grid
  const cols = 8, rows = 5, tw = SA.w / cols, th = SA.h / rows;
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const d = Math.hypot(c - (cols - 1) / 2, (r - (rows - 1) / 2) * 1.4) / 5 + hash(r * 13 + c) * .25;
    const a = ease(prog(t, 10.95 + d * 1.1, 11.2 + d * 1.1));
    const x = SA.x + c * tw, y = SA.y + r * th;
    if (a > 0) { ctx.save(); ctx.beginPath(); ctx.rect(x, y, tw, th); ctx.clip(); ctx.globalAlpha *= a; sheetView(ctx, v.s, v.cx, v.cy, v.z); ctx.restore(); }
    if (a < 1 && t > 9.2) { ctx.strokeStyle = `rgba(127,168,221,${.35 * (1 - a)})`; ctx.lineWidth = 1; ctx.strokeRect(x + .5, y + .5, tw - 1, th - 1); }
  }
}

function cursorLayer(ctx, t, tr) {
  const g = pen(ctx);
  const tile = tr ? [tr[0] + tr[2] * .55, tr[1] + tr[3] * .6] : [980, 300];
  const right = [SA.x + SA.w - 34, SA.y + SA.h / 2], left = [SA.x + 34, SA.y + SA.h / 2], evBtn = [V.x + V.w - 580, V.y + 31];
  const segs = [
    [5.6, 7.9, [[5.6, 1300, 900], [OPEN - .15, ...tile], [7.9, ...tile]], [OPEN]],
    [14.6, 16.5, [[14.6, 1500, 860], [NEXT - .15, ...right], [16.5, right[0] - 10, right[1] + 30]], [NEXT]],
    [25.95, 28.4, [[25.95, 300, 640], [BACK - .15, ...left], [EV0 - .55, ...left], [EV0 - .12, ...evBtn], [28.4, evBtn[0] + 40, evBtn[1] + 60]], [BACK, EV0 - .1]],
  ];
  for (const [a, b, keys, clicks] of segs) {
    if (t < a || t > b) continue;
    const p = pointer(keys, t), fade = ease(prog(t, a, a + .3)) * (1 - ease(prog(t, b - .3, b)));
    g.alpha(fade, () => { const r = rippleAt(t, clicks); if (r) g.ripple(p[0], p[1], r[0], C.light); g.cursor(p[0], p[1], 1.3, pressAt(t, clicks)); });
  }
}

const CUT_A = 16.6, CUT_B = 26.0, DUR = FULL - (CUT_B - CUT_A);
const full = t => t < CUT_A ? t : t + CUT_B - CUT_A;
const draw = (ctx, t) => drawFull(ctx, full(t));

export default {
  name: 'viewer', dur: DUR, draw,
  mb: lt => { const t = full(lt); return (t > 2.6 && t < 5.4) || (t > OPEN && t < LB) || (t > 8.9 && t < 10.9) || (t > NEXT && t < NEXT + .8) || (t > BACK && t < BACK + .8) ? 3 : 1; },
};
