// ACT 6b — FIND ON THE SHEET (≈31 s)
// The viewer full-frame. Ctrl+F, the camera leans into the search box while a word is typed, then pulls back
// as the sheet flies and zooms to exactly where that word is printed. Three real searches on three real sheets:
// "dishwasher" (1 match, ID-101) → "D10" (6 door tags, Enter hops between them, ID-102) → "CH-1" (41 tags, ID-103).
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, keys, lerp, prog, typed } from '../lib/core.js';
import { cam, layer, paper } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { ALL, sheet, drawReal } from '../lib/real.js';
import { viewerChrome, hitBox } from '../lib/app.js';
import { caption, chapter, showing } from '../lib/type.js';

const DUR = 31;
const V = { x: 64, y: 104, w: 1792, h: 936 };
const SA = { x: V.x + 14, y: V.y + 58, w: V.w - 28, h: V.h - 58 - 14 };
const fitK = s => Math.min((SA.w - 40) / s.pt[0], (SA.h - 40) / s.pt[1]);
function sheetView(ctx, s, cx, cy, z, dx = 0) {
  const k = fitK(s) * z, ox = SA.x + SA.w / 2 - cx * k + dx, oy = SA.y + SA.h / 2 - cy * k;
  drawReal(ctx, s, ox, oy, s.pt[0] * k);
  return { k, r: ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k] };
}

// ── the three searches (real words printed on the real sheets) ─────────────
const hitsOf = (s, q) => s.words.filter(w => w[0].toUpperCase() === q.toUpperCase()).map(([text, x0, y0, x1, y1]) => ({ text, box: [x0, y0, x1, y1], c: [(x0 + x1) / 2, (y0 + y1) / 2] }));
const where = (s, [x, y]) => `${y < s.pt[1] / 3 ? 'top' : y < s.pt[1] * 2 / 3 ? 'middle' : 'bottom'} ${x < s.pt[0] / 3 ? 'left' : x < s.pt[0] * 2 / 3 ? 'centre' : 'right'}`.replace('middle centre', 'centre');
function near(s, h) {
  const ws = s.words.filter(w => w[0] !== h.text && Math.abs((w[2] + w[4]) / 2 - h.c[1]) < 40 && Math.abs((w[1] + w[3]) / 2 - h.c[0]) < 160)
    .sort((a, b) => Math.hypot((a[1] + a[3]) / 2 - h.c[0], (a[2] + a[4]) / 2 - h.c[1]) - Math.hypot((b[1] + b[3]) / 2 - h.c[0], (b[2] + b[4]) / 2 - h.c[1]));
  return ws.slice(0, 2).map(w => w[0]).join(' · ');
}
const Q = [
  { s: sheet('ID-101'), q: 'dishwasher', type: 2.9, show: 4.2 },
  { s: sheet('ID-102'), q: 'D10', type: 10.95, show: 11.55 },
  { s: sheet('ID-103'), q: 'CH-1', type: 20.6, show: 21.2 },
];
Q.forEach(o => {
  o.hits = hitsOf(o.s, o.q);
  // reading order: upper rows first, left to right
  o.hits.sort((a, b) => (Math.floor(a.c[1] / 500) - Math.floor(b.c[1] / 500)) || (a.c[0] - b.c[0]));
  o.rows = o.hits.slice(0, 4).map(h => ({ h, where: where(o.s, h.c), near: near(o.s, h) }));
  o.idx = ALL.findIndex(a => a.no === o.s.no);
});
const [Q1, Q2, Q3] = Q;
const ENTER = [14.5, 16.4];                       // Enter presses on the D10 search
const CH_FOCUS = Q3.hits[0];                     // the first CH-1 in reading order (row 1 in the panel)

// which search is live, and which match is current
const qAt = t => t < 9.9 ? 0 : t < 19.5 ? 1 : 2;
const curOf = (t, qi = qAt(t)) => qi !== 1 ? 0 : t < ENTER[0] + .1 ? 0 : t < ENTER[1] + .1 ? 1 : 2;

// ── sheet camera: sheet, centre (pt), zoom; slides between sheets ──────────
function viewAt(t) {
  const centre = s => [s.pt[0] / 2, s.pt[1] / 2];
  if (t < 10.0) {
    const [hx, hy] = Q1.hits[0].c, [mx, my] = centre(Q1.s);
    const v = keys(t, [[5.2, [mx, my, 1]], [7.0, [hx, hy - 30, 5.0]], [8.7, [hx, hy - 30, 5.0]], [9.8, [mx, my, 1]]], inOut);
    return { s: Q1.s, cx: v[0], cy: v[1], z: v[2] };
  }
  if (t < 10.75) return { s: Q2.s, from: Q1.s, slide: inOut(prog(t, 10.0, 10.75)) };
  if (t < 19.5) {
    const [mx, my] = centre(Q2.s), H = Q2.hits.map(h => [h.c[0], h.c[1], 4.4]);
    // fly to the first match, then hop on each Enter; long hops dip out a little so the move reads
    let v = keys(t, [[12.6, [mx, my, 1]], [13.8, H[0]]], inOut);
    [[ENTER[0], H[1]], [ENTER[1], H[2]]].forEach(([t0, to]) => {
      const u = inOut(prog(t, t0, t0 + 1.1)); if (u <= 0) return;
      const from = v, d = Math.hypot(to[0] - from[0], to[1] - from[1]), dip = Math.sin(u * Math.PI) * clamp(d / 900) * .8;
      v = [lerp(from[0], to[0], u), lerp(from[1], to[1], u), Math.exp(lerp(Math.log(from[2]), Math.log(to[2]), u) - dip)];
    });
    const back = inOut(prog(t, 18.3, 19.3));
    return { s: Q2.s, cx: lerp(v[0], mx, back), cy: lerp(v[1], my, back), z: Math.exp(lerp(Math.log(v[2]), 0, back)) };
  }
  if (t < 20.25) return { s: Q3.s, from: Q2.s, slide: inOut(prog(t, 19.5, 20.25)) };
  const [mx, my] = centre(Q3.s), [fx, fy] = CH_FOCUS.c;
  const v = keys(t, [[22.9, [mx, my, 1]], [24.3, [fx + 260, fy + 110, 2.6]], [25.6, [fx + 260, fy + 110, 2.6]], [26.7, [mx, my, 1]]], inOut);
  return { s: Q3.s, cx: v[0], cy: v[1], z: v[2] };
}

// ── outer camera: lean into the search box while typing ────────────────────
const PANEL = { x: SA.x + SA.w - 466, y: SA.y + 22, w: 444 };
const ON_PANEL = [1356, 336, 1.7], WIDE = [960, 540, 1], HALF = [1240, 420, 1.28];
const CAM = [[0, WIDE], [1.7, WIDE], [2.8, ON_PANEL], [4.7, ON_PANEL], [5.9, WIDE], [10.6, WIDE], [11.1, HALF], [11.9, HALF], [12.6, WIDE], [20.2, WIDE], [20.7, HALF], [21.4, HALF], [22.2, WIDE], [DUR, WIDE]];
const camAt = t => { const v = keys(t, CAM, inOut); return { x: v[0], y: v[1], zoom: v[2] }; };

// ── the search panel ───────────────────────────────────────────────────────
function searchPanel(ctx, t) {
  const g = pen(ctx), o = ease(prog(t, 1.85, 2.4));
  if (o <= 0) return;
  // the previous search stays up until its query is selected for replacement
  const live = qAt(t), qi = live > 0 && t < Q[live].type - .45 ? live - 1 : live, q = Q[qi], P = PANEL, rowsN = Math.min(4, q.hits.length);
  // the query: typed, then selected and replaced by the next one
  const sel = qi > 0 && t < q.type;
  // results; the panel grows to fit them and folds away while the next query is selected
  const shown = q === Q[live] ? ease(prog(t, q.show, q.show + .45)) * (sel ? 0 : 1) : 1;
  const fold = sel ? 1 - ease(prog(t, q.type - .45, q.type - .1)) : shown;
  const h = 120 + fold * (36 + rowsN * 56 + (q.hits.length > 4 ? 30 : 0) + 40);
  ctx.save(); ctx.globalAlpha *= o; ctx.translate((1 - o) * 30, 0);
  ctx.shadowColor = 'rgba(0,0,0,.4)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 14;
  g.box(P.x, P.y, P.w, h, 12, 'rgba(29,33,39,.97)', 'rgba(255,255,255,.08)'); ctx.shadowColor = 'transparent';
  g.text('Search this sheet', P.x + 22, P.y + 30, font(600, 15), '#f3f1ec');
  g.kbd('Ctrl', P.x + P.w - 76, P.y + 30, 10); g.kbd('F', P.x + P.w - 36, P.y + 30, 10);
  const text = qi === 0 && t < q.type ? '' : sel ? Q[qi - 1].q : typed(q.q, t, q.type, 10);
  const typing = t > q.type - .5 && t < q.show;
  g.box(P.x + 18, P.y + 54, P.w - 36, 50, 8, 'rgba(255,255,255,.07)', C.light, typing ? 2 : 1.2);
  icon.search(ctx, P.x + 42, P.y + 79, 17, 'rgba(243,241,236,.7)');
  const f = font(600, 20, 'mono'), tw = g.width(text, f);
  if (sel) g.box(P.x + 63, P.y + 66, tw + 4, 27, 3, 'rgba(127,168,221,.45)');
  g.text(text, P.x + 65, P.y + 80, f, '#fff');
  if (typing && !sel && Math.floor(t * 2.6) % 2 === 0) { ctx.fillStyle = C.light; ctx.fillRect(P.x + 67 + tw, P.y + 66, 1.8, 27); }
  g.alpha(shown, () => {
    const n = qi === 2 ? Math.round(q.hits.length * ease(prog(t, q.show, q.show + 1.3))) : q.hits.length, cur = curOf(t, qi);
    g.text(`${n} match${n === 1 ? '' : 'es'} on ${q.s.no}`, P.x + 22, P.y + 134, font(600, 14), 'rgba(243,241,236,.75)');
    g.text(`${cur + 1} / ${q.hits.length}`, P.x + P.w - 22, P.y + 134, font(600, 15, 'mono'), C.light, 'right');
    q.rows.slice(0, rowsN).forEach((r, i) => {
      const y = P.y + 156 + i * 56, a = ease(prog(t, q.show + .1 + i * .07, q.show + .5 + i * .07)), on = i === cur;
      g.alpha(a, () => {
        if (on) { g.box(P.x + 10, y, P.w - 20, 50, 7, 'rgba(255,122,0,.16)'); ctx.fillStyle = C.hitNow; ctx.fillRect(P.x + 10, y + 9, 3, 32); }
        g.text(r.h.text, P.x + 28, y + 17, font(700, 14, 'mono'), on ? '#ffb066' : '#f3f1ec');
        if (r.near) g.text(r.near, P.x + 34 + g.width(r.h.text, font(700, 14, 'mono')) + 10, y + 17, font(500, 13, 'mono'), 'rgba(243,241,236,.55)');
        g.text(r.where, P.x + 28, y + 37, font(500, 13), 'rgba(243,241,236,.45)');
      });
    });
    if (q.hits.length > 4) g.text(`+ ${q.hits.length - 4} more`, P.x + 28, P.y + 156 + 4 * 56 + 12, font(500, 13), 'rgba(243,241,236,.5)');
    g.text('Enter ↵  next   ·   Shift+Enter  previous', P.x + 22, P.y + h - 20, font(500, 12, 'mono'), 'rgba(243,241,236,.42)');
  });
  ctx.restore();
}

// keystroke chips (Ctrl+F at the start, Enter on each hop)
function keystroke(ctx, t) {
  const g = pen(ctx);
  const chip = (a, keysList, x, y) => g.alpha(a, () => {
    const kw = keysList.map(k => g.width(k, font(600, 18, 'mono')) + 18 * 1.1), w = kw.reduce((a, b) => a + b, 0) + (kw.length - 1) * 14 + 48;
    g.box(x - w / 2, y - 40, w, 80, 16, 'rgba(21,24,28,.88)');
    let kx = x - w / 2 + 24;
    keysList.forEach((k, i) => { g.kbd(k, kx, y, 18); kx += kw[i] + 14; });
  });
  chip(ease(prog(t, 1.2, 1.5)) * (1 - ease(prog(t, 2.2, 2.6))), ['Ctrl', 'F'], 960, 560);
  ENTER.forEach(e => chip(ease(prog(t, e - .25, e - .05)) * (1 - ease(prog(t, e + .5, e + .85))), ['Enter ↵'], 960, 900));
}

function viewer(ctx, t) {
  const g = pen(ctx), v = viewAt(t), qi = qAt(t), q = Q[qi];
  const c = camAt(t), focusPanel = clamp((c.zoom - 1) / .7);
  viewerChrome(ctx, V.x, V.y, V.w, V.h, v.s, { index: ALL.findIndex(a => a.no === v.s.no) + 1, total: ALL.length, zoom: v.z ?? 1 });
  // the sheet softens while the camera is on the search box (rack focus)
  layer(ctx, focusPanel * 3.5, gg => {
    const gp = pen(gg);
    gp.clip(SA.x, SA.y, SA.w, SA.h, () => {
      gg.fillStyle = '#1d2026'; gg.fillRect(SA.x, SA.y, SA.w, SA.h);
      if (v.from) {
        const D = fitK(v.s) * v.s.pt[0] + 120, dx = D * v.slide;
        sheetView(gg, v.from, v.from.pt[0] / 2, v.from.pt[1] / 2, 1, -dx);
        sheetView(gg, v.s, v.s.pt[0] / 2, v.s.pt[1] / 2, 1, D - dx);
        return;
      }
      const P = sheetView(gg, v.s, v.cx, v.cy, v.z);
      // hits: all of them light up when the results land, the current one in orange with a ping
      const sel = qi > 0 && t < q.show;
      if (!sel && t > q.show) {
        const cur = curOf(t), pingAt = qi === 0 ? 7.0 : qi === 1 ? [13.8, ENTER[0] + 1.1, ENTER[1] + 1.1][cur] : 24.3;
        const endFade = qi === 0 ? 1 - prog(t, 9.4, 9.9) : qi === 1 ? 1 - prog(t, 19.0, 19.5) : 1;
        q.hits.forEach((h, i) => {
          const d = qi === 2 ? Math.hypot(h.c[0] - 1296, h.c[1] - 864) / 1500 : i * .06;
          const a = ease(prog(t, q.show + d, q.show + d + .3)) * endFade;
          const isCur = qi === 2 ? h === CH_FOCUS && t > 23.4 : i === cur && t > (qi === 0 ? 6.4 : 13.2);
          const intro = prog(t, q.show + d, q.show + d + .8);
          hitBox(gg, P.r(h.box), { current: isCur, ping: isCur ? prog(t, pingAt, pingAt + .9) : intro, a, pad: 2 + 2 * Math.min(2.5, v.z) });
        });
        // a label on the current match
        if (qi < 2 || t > 23.4) {
          const h = qi === 2 ? CH_FOCUS : q.hits[curOf(t)], r = P.r(h.box), la = ease(prog(t, qi === 0 ? 6.9 : qi === 1 ? pingAt - .1 : 24.2, (qi === 0 ? 7.3 : qi === 1 ? pingAt + .3 : 24.6))) * endFade;
          gp.alpha(la, () => gp.pill(`${curOf(t) + 1} of ${q.hits.length}  ·  ${q.s.no}`, r[0] + r[2] / 2, r[1] - 26 - 2 * v.z, '#fff', C.hitNow, { align: 'center', size: 14, mono: true }));
        }
      }
    });
  });
  // zoom readout over the sheet
  const z = v.z ?? 1, zx = V.x + V.w - 236, zy = V.y + V.h - 66;
  g.box(zx, zy, 206, 40, 20, 'rgba(21,24,28,.86)');
  icon.minus(ctx, zx + 26, zy + 20, 16, '#f3f1ec'); icon.plus(ctx, zx + 180, zy + 20, 16, '#f3f1ec');
  g.text(`${z.toFixed(2)}×`, zx + 103, zy + 20.5, font(600, 14, 'mono'), '#f3f1ec', 'center');
  searchPanel(ctx, t);
}

function draw(ctx, t) {
  paper(ctx, { color: C.paper, grid: .5 });
  const inn = ease(prog(t, .1, 1.3)), out = easeIn(prog(t, DUR - 1.5, DUR - .3));
  cam(ctx, camAt(t), () => {
    ctx.save();
    const s = lerp(.94, 1, inn) * (1 - out * .05);
    ctx.translate(960, 572); ctx.scale(s, s); ctx.translate(-960, -572);
    ctx.globalAlpha *= inn * (1 - out);
    ctx.shadowColor = 'rgba(20,22,26,.3)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 24;
    pen(ctx).box(V.x, V.y, V.w, V.h, 14, '#15181c'); ctx.shadowColor = 'transparent';
    viewer(ctx, t);
    ctx.restore();
  });
  keystroke(ctx, t);
  caption(ctx, 'Type what you’re looking for.', showing(t, 2.7, 5.3, .7, .5), { y: 1000 });
  caption(ctx, 'It finds it on the sheet — and takes you there.', showing(t, 5.9, 9.6, .7, .5), { y: 1000 });
  caption(ctx, 'Every match framed. Enter jumps to the next.', showing(t, 12.0, 18.4, .7, .5), { y: 1000 });
  caption(ctx, '41 tags found. One keystroke.', showing(t, 21.8, 25.8, .7, .5), { y: 1000 });
  caption(ctx, 'Search any sheet. Instantly.', showing(t, 26.6, DUR - .6, .7, .6), { y: 1000 });
  ctx.textAlign = 'left';
  chapter(ctx, 5, 'Viewer · Find on sheet', showing(t, .3, DUR - .7, .8, .6));
}

export default {
  name: 'find', dur: DUR, draw,
  mb: t => (t > 5.2 && t < 7.0) || (t > 10 && t < 10.75) || (t > 12.6 && t < 13.8) || ENTER.some(e => t > e && t < e + 1.1) || (t > 19.5 && t < 20.25) || (t > 22.9 && t < 24.3) ? 3 : 1,
};
