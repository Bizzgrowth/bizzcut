// ACT 5 — PROOF (≈36 s)
// One line of the scope, proven link by link on the real drawings: Room → Element → Material → Sheet →
// Elevation → Qty. The camera travels to each piece of printed evidence and frames it. The proven line
// folds into the Scope of Work; the verification picture builds beside it; then the one line that can't be
// proven opens "Where to look" — a real document conflict in the set — and the open questions gather.
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, hash, spring, countTo } from '../lib/core.js';
import { paper, cam, layer } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { sheet, words, drawReal } from '../lib/real.js';
import { SOW, CHAIN, FINISHES, VERIFY, OPEN_QUESTIONS } from '../lib/data.js';
import { chainDots, scopeItem, hitBox, pointer, pressAt, rippleAt } from '../lib/app.js';
import { headline, showing, chapter } from '../lib/type.js';

const DUR = 36;
const S103 = sheet('ID-103'), S104 = sheet('ID-104');
const ITEM = SOW[0].items[0], DESK = SOW[0].items[1];
const LQ = words(S104, 'LQ-1');
const ENTR = words(S103, 'ENTRANCE')[0].box;
const DIM = words(S104, "13'-0\"")[0].box;
const SEE113 = [1120, 1507, 1172, 1537];                     // "MILLWORK / SEE ID-113" on elevation 5
const ELEV2 = [512, 427, 656, 464];                          // "2  OFFICE ELEVATION / SCALE 1'-0"=3/8""
const SLATS = [1010, 126, 1540, 400];                        // the slat feature wall on elevation 2
const SHEETNO = [2316, 1636, 2561, 1697];                    // sheet number in the title block
const LQBOX = [LQ[0].box[0], LQ[0].box[1], LQ[LQ.length - 1].box[2], LQ[0].box[3]];

// ── the six links: when each is checked, what the evidence window shows, what gets framed ──
const T0 = 2.6, STEP = 2.25;
const LINKS = [
  { s: S103, view: [1575, 505, 4.2], box: ENTR, tag: 'ROOM', text: 'ENTRANCE', where: 'ID-103 · Furniture plan' },
  { s: S104, view: [1275, 262, 2.35], box: SLATS, tag: 'ELEMENT', text: 'Slat feature wall', where: 'ID-104 · Elevation 2' },
  { s: S104, view: [1277, 246, 4.3], box: LQBOX, tag: 'MATERIAL', text: 'LQ-1 × 9 · W-2 × 2', where: 'Finish schedule · ID-100', many: true },
  { s: S104, view: [1296, 864, 1], box: SHEETNO, tag: 'SHEET', text: 'ID-104 · Elevations', where: 'Title block' },
  { s: S104, view: [590, 445, 5.2], box: ELEV2, tag: 'ELEVATION', text: 'Office elevation 2', where: 'Scale 1\'-0" = 3/8"' },
  { s: S104, view: [1272, 405, 5.6], box: DIM, tag: 'QTY', text: '13\'-0" printed → 13 LF', where: 'Dimension, never scaled' },
];
const linkT = i => T0 + i * STEP;           // the camera arrives; the frame draws; the dot turns green ~1.1 s later
const doneT = i => linkT(i) + 1.15;

// evidence window geometry
const EV = { x: 770, y: 118, w: 1040, h: 872 };
const SA = { x: EV.x + 14, y: EV.y + 62, w: EV.w - 28, h: EV.h - 76 };

// camera inside the evidence window: fly between views; a different sheet pushes in from the right
function viewAt(t) {
  let i = 0;
  while (i < LINKS.length - 1 && t >= linkT(i + 1) - .9) i++;
  const cur = LINKS[i];
  const v = { s: cur.s, cx: cur.view[0], cy: cur.view[1], zoom: cur.view[2], push: 0 };
  if (t < linkT(0) - .9) return { s: S103, cx: 1296, cy: 864, zoom: 1, push: 0, intro: true };
  const prev = i > 0 ? LINKS[i - 1] : { s: S103, view: [1296, 864, 1] };
  const u = prog(t, linkT(i) - .9, linkT(i) - .05);
  if (u >= 1) return v;
  if (prev.s !== cur.s) {
    // zoom out on the old sheet, push to the new one, zoom in
    if (u < .38) { const q = inOut(u / .38); return { s: prev.s, cx: lerp(prev.view[0], 1296, q), cy: lerp(prev.view[1], 864, q), zoom: Math.exp(lerp(Math.log(prev.view[2]), 0, q)), push: 0 }; }
    if (u < .62) { const q = inOut((u - .38) / .24); return { s: cur.s, prevS: prev.s, cx: 1296, cy: 864, zoom: 1, push: q }; }
    const q = inOut((u - .62) / .38); return { s: cur.s, cx: lerp(1296, cur.view[0], q), cy: lerp(864, cur.view[1], q), zoom: Math.exp(lerp(0, Math.log(cur.view[2]), q)), push: 1 };
  }
  const q = inOut(u), d = Math.hypot(cur.view[0] - prev.view[0], cur.view[1] - prev.view[1]);
  const dip = clamp(d / 900) * .9 * Math.sin(q * Math.PI);
  return { s: cur.s, cx: lerp(prev.view[0], cur.view[0], q), cy: lerp(prev.view[1], cur.view[1], q), zoom: Math.exp(lerp(Math.log(prev.view[2]), Math.log(cur.view[2]), q) - dip), push: 1 };
}

// draw a sheet into a rect at a view; returns the pt → px mapping
function sheetIn(ctx, s, R, cx, cy, zoom) {
  const fit = Math.min((R.w - 24) / s.pt[0], (R.h - 24) / s.pt[1]), k = fit * zoom;
  const ox = R.x + R.w / 2 - cx * k, oy = R.y + R.h / 2 - cy * k;
  drawReal(ctx, s, ox, oy, s.pt[0] * k);
  return { k, p: (a, b) => [ox + a * k, oy + b * k], r: ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k] };
}

// evidence frame: a blue rectangle that draws itself, then settles green with a tag
function evidenceFrame(ctx, r, p, done, tag, pad = 8) {
  if (p <= 0) return;
  const g = pen(ctx), [x, y, w, h] = [r[0] - pad, r[1] - pad, r[2] + pad * 2, r[3] + pad * 2];
  const col = done > 0 ? C.ok : C.brand, per = 2 * (w + h), len = per * ease(clamp(p * 1.3));
  ctx.save();
  g.alpha(ease(clamp(p * 2)) * .14, () => g.box(x, y, w, h, 4, col));
  ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.setLineDash([len, per]); ctx.beginPath(); ctx.roundRect(x, y, w, h, 4); ctx.stroke(); ctx.setLineDash([]);
  ctx.restore();
  if (tag && p > .5) {
    const f = font(700, 12, 'mono'), tw = g.width(tag, f, 1.4) + 22, a = ease(prog(p, .5, 1));
    g.alpha(a, () => { g.box(x, y - 30, tw, 24, 4, col); g.text(tag, x + 11, y - 17.5, f, '#fff', 'left', 1.4); });
  }
}

// ── phase A: the chain ─────────────────────────────────────────────────────
function chainCard(ctx, t, x, y, w, h) {
  const g = pen(ctx);
  g.card(x, y, w, h, 12);
  g.label('Line 01 · Entrance · 4th floor', x + 34, y + 40, C.ink3, 12);
  const allDone = t >= doneT(5) + .25;
  allDone ? g.status('verified', x + w - 30, y + 40, { align: 'right', size: 13 }) : g.status('notchecked', x + w - 30, y + 40, { align: 'right', size: 13, label: 'Checking…' });
  g.text('Lacquered slat feature wall', x + 32, y + 92, font(700, 28, 'display'), C.ink, 'left', -.3);
  g.text('with walnut end panels', x + 32, y + 128, font(700, 28, 'display'), C.ink, 'left', -.3);
  let cx = x + 34;
  ITEM.spec.forEach(s => { cx += g.pill(s, cx, y + 178, C.ink2, C.slateT, { mono: true, size: 13 }) + 10; });
  const qFlash = prog(t, doneT(5) - .2, doneT(5) + .6);
  g.alpha(1, () => {
    if (qFlash > 0 && qFlash < 1) g.alpha(Math.sin(qFlash * Math.PI), () => g.box(cx + 4, y + 162, 92, 32, 6, C.okT));
    g.text('13', cx + 16, y + 178, font(700, 19, 'mono'), C.ink); g.text('LF', cx + 46, y + 179, font(500, 13, 'mono'), C.ink3);
  });
  g.text('ID-103 ↗', x + 34, y + 222, font(600, 15), C.brand); g.text('ID-104 ↗', x + 120, y + 222, font(600, 15), C.brand); g.text('ID-112 ↗', x + 206, y + 222, font(600, 15), C.brand);
  g.line(x + 30, y + 256, x + w - 30, y + 256, C.line);
  g.label('Validation chain', x + 34, y + 290, C.brand, 12);
  // six rows
  LINKS.forEach((L, i) => {
    const ry = y + 330 + i * 66, active = t >= linkT(i) - .6 && t < doneT(i) + .35, done = t >= doneT(i);
    const hl = clamp(prog(t, linkT(i) - .6, linkT(i) - .2)) * (1 - prog(t, doneT(i) + .1, doneT(i) + .5));
    if (hl > 0) g.alpha(hl, () => g.box(x + 18, ry - 27, w - 36, 54, 8, C.tint));
    const pop = spring(prog(t, doneT(i), doneT(i) + .6) * 1.2, 9, .8);
    const r = 15 * (done ? .85 + .15 * pop : 1);
    g.dot(x + 50, ry, r, done ? C.ok : active ? C.brand : C.track);
    g.text(CHAIN[i][0], x + 50, ry + .5, font(700, 13, 'mono'), done || active ? '#fff' : C.ink4, 'center');
    g.text(CHAIN[i], x + 80, ry - 10, font(600, 16), done || active ? C.ink : C.ink3);
    const reveal = ease(prog(t, linkT(i) + .2, linkT(i) + .8));
    g.alpha(reveal, () => {
      g.text(L.text, x + 80, ry + 13, font(500, 14, L.tag === 'QTY' || L.tag === 'MATERIAL' ? 'mono' : 'body'), C.ink2);
      g.text(L.where, x + w - 64, ry + 13, font(500, 12), C.ink3, 'right');
    });
    if (done) g.check(x + w - 44, ry - 8, 16, C.ok, ease(prog(t, doneT(i), doneT(i) + .45)));
    else if (active) { ctx.save(); ctx.globalAlpha *= .6 + .4 * Math.sin(t * 6); g.ring(x + w - 44, ry - 8, 7, C.brand, 2, t * 5, .7); ctx.restore(); }
    if (i < 5) g.line(x + 50, ry + r + 4, x + 50, ry + 66 - 19, done ? C.ok : C.line, 2);
  });
}

function evidenceWindow(ctx, t) {
  const g = pen(ctx), v = viewAt(t);
  g.card(EV.x, EV.y, EV.w, EV.h, 12);
  // header
  const L = LINKS.findLast((_, i) => t >= linkT(i) - .9) ?? LINKS[0];
  g.pill(v.s.cls, EV.x + 26, EV.y + 31, '#fff', v.s.cls === 'PLAN' ? C.brand : C.ok, { size: 11, mono: true });
  g.text(v.s.no, EV.x + 96, EV.y + 31, font(600, 15, 'mono'), C.ink);
  g.text(v.s.title, EV.x + 166, EV.y + 31, font(500, 14), C.ink3);
  const n = LINKS.filter((_, i) => t >= doneT(i)).length;
  g.text(`Evidence ${n} / 6`, EV.x + EV.w - 26, EV.y + 31, font(600, 13, 'mono'), n === 6 ? C.ok : C.ink3, 'right');
  g.line(EV.x, EV.y + 58, EV.x + EV.w, EV.y + 58, C.line);
  g.clip(SA.x, SA.y, SA.w, SA.h, () => {
    ctx.fillStyle = '#eceae5'; ctx.fillRect(SA.x, SA.y, SA.w, SA.h);
    let P;
    if (v.prevS && v.push < 1) {
      const dx = SA.w * inOut(v.push);
      ctx.save(); ctx.translate(-dx, 0); sheetIn(ctx, v.prevS, SA, 1296, 864, 1); ctx.restore();
      ctx.save(); ctx.translate(SA.w - dx, 0); P = sheetIn(ctx, v.s, SA, 1296, 864, 1); ctx.restore();
      return;
    }
    P = sheetIn(ctx, v.s, SA, v.cx, v.cy, v.zoom);
    // frames for every link already reached on this sheet
    LINKS.forEach((Lk, i) => {
      if (Lk.s !== v.s || t < linkT(i) - .15) return;
      const p = prog(t, linkT(i) - .15, linkT(i) + .75), done = t >= doneT(i) ? 1 : 0;
      // older frames step back so the current one reads
      const older = t > linkT(i + 1 < 6 ? i + 1 : 6) - .4 && i < 5 ? .35 : 1;
      g.alpha(older, () => {
        if (Lk.many) LQ.forEach((w, k) => { const q = prog(t, linkT(i) - .1 + k * .07, linkT(i) + .5 + k * .07); hitBox(ctx, P.r(w.box), { a: ease(q), current: false, pad: 3, ping: t >= doneT(i) ? prog(t, doneT(i), doneT(i) + .7) : 0 }); });
        else evidenceFrame(ctx, P.r(Lk.box), p, done, Lk.tag, i === 3 ? 6 : 10);
      });
    });
    // the qty link: underline the printed dimension across the wall
    const q5 = prog(t, linkT(5) + .1, linkT(5) + .9);
    if (v.s === S104 && q5 > 0) {
      const [ax, ay] = P.p(1100, 412), [bx] = P.p(1446, 412), mid = (ax + bx) / 2;
      ctx.strokeStyle = C.ok; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(mid - (mid - ax) * ease(q5), ay); ctx.lineTo(mid + (bx - mid) * ease(q5), ay); ctx.stroke();
    }
  });
  // finish schedule card for the material link
  const fs = prog(t, linkT(2) + .5, linkT(2) + 1.1) * (1 - prog(t, linkT(3) - .9, linkT(3) - .5));
  if (fs > 0) {
    const f = FINISHES.find(r => r[0] === 'LQ-1'), x = EV.x + 60, y = EV.y + EV.h - 220 + (1 - ease(fs)) * 30;
    g.alpha(ease(fs), () => {
      g.card(x, y, 760, 150, 10, { lift: 1.2 });
      g.label('Finish Schedule · Project Material Dictionary', x + 26, y + 30, C.ink3, 11);
      g.text('ID-100 ↗', x + 734, y + 30, font(600, 13), C.brand, 'right');
      g.box(x + 20, y + 56, 720, 72, 8, C.okT);
      g.text(f[0], x + 40, y + 92, font(700, 18, 'mono'), C.ok);
      g.text(f[1], x + 120, y + 80, font(600, 16), C.ink); g.text(`${f[2]} · ${f[3]} · ${f[4]}`, x + 120, y + 106, font(500, 14), C.ink2);
      g.check(x + 712, y + 92, 16, C.ok, ease(prog(t, doneT(2), doneT(2) + .4)));
    });
  }
}

// ── phase B: the scope of work + the verification picture ─────────────────
const ROWS = (() => {
  const out = []; let y = 0;
  SOW.forEach(z => { out.push({ zone: z.zone, floor: z.floor, y }); y += 44; z.items.forEach(it => { out.push({ it, y }); y += 96; }); y += 10; });
  return out;
})();
const SOWP = { x: 110, y: 118, w: 1090, h: 872 };
const LIST = { x: SOWP.x + 34, y: SOWP.y + 176, w: SOWP.w - 68, h: SOWP.h - 196 };
const MET = { x: 1240, y: 118, w: 570, h: 872 };
const B0 = 17.4;                                         // phase B starts
const scrollAt = t => 360 * inOut(prog(t, 22.2, 25.6)) - 290 * inOut(prog(t, 26.2, 27.4));

function sowPanel(ctx, t, build) {
  const g = pen(ctx), P = SOWP;
  g.card(P.x, P.y, P.w, P.h, 12);
  g.alpha(ease(prog(t, B0 + .5, B0 + 1.2)), () => {
    g.text('Scope of Work', P.x + 34, P.y + 50, font(700, 30, 'display'), C.ink, 'left', -.3);
    g.pill('v3', P.x + 254, P.y + 52, C.brand, C.tint, { mono: true, size: 12 });
    g.text('Office fit-out — 4th floor · Millwork & doors', P.x + P.w - 34, P.y + 52, font(500, 14), C.ink3, 'right');
    // filters
    const seg = (labels, x, on) => { let cx = x; labels.forEach((l, i) => { const f = font(600, 13), w = g.width(l, f) + 28; g.box(cx, P.y + 92, w, 34, 6, i === on ? C.ink : C.card, i === on ? null : C.lineS); g.text(l, cx + 14, P.y + 109.5, f, i === on ? '#fff' : C.ink2); cx += w + 6; }); return cx; };
    const e = seg(['All items · 10', 'Needs review · 2', 'Not checked · 0'], P.x + 34, 0);
    seg(['Whole scope', 'Requested scope', 'Outside requested scope'], e + 24, 1);
    g.line(P.x, P.y + 150, P.x + P.w, P.y + 150, C.line);
  });
  const scroll = scrollAt(t);
  g.clip(LIST.x - 14, LIST.y - 10, LIST.w + 28, LIST.h + 6, () => {
    ROWS.forEach((r, k) => {
      const y = LIST.y + r.y - scroll;
      if (y < LIST.y - 120 || y > LIST.y + LIST.h + 20) return;
      // rows arrive in sequence after the hero row lands (row 01 is the morphing card)
      const isHero = r.it && r.it.n === 1, a = isHero ? (t >= B0 + 1.05 ? 1 : 0) : ease(prog(t, B0 + .8 + k * .09, B0 + 1.3 + k * .09));
      if (a <= 0) return;
      g.alpha(a, () => {
        ctx.save(); ctx.translate(0, (1 - a) * 16);
        if (r.zone) { g.label(`${r.zone} · ${r.floor}`, LIST.x, y + 18, C.brand, 12); g.line(LIST.x, y + 34, LIST.x + LIST.w, y + 34, C.lineS); }
        else {
          // statuses resolve one after another
          const q = Math.floor(clamp(prog(t, B0 + 1.6 + k * .14, B0 + 2.6 + k * .14)) * 6);
          const hl = r.it.n === 2 ? build.hl2 : 0;
          scopeItem(ctx, LIST.x, y, LIST.w, r.it, { q: isHero ? 6 : q, hl });
        }
        ctx.restore();
      });
    });
  });
}

const REASONS = [['No elevation or detail sheet cited', 3], ['Finish schedule code is not printed on the drawings', 2], ['Quantity has no printed dimension behind it', 2]];
function metricsPanel(ctx, t) {
  const g = pen(ctx), M = MET, a0 = B0 + 1.4;
  const enter = ease(prog(t, a0, a0 + .9));
  ctx.save(); ctx.translate((1 - enter) * 60, 0); ctx.globalAlpha *= enter;
  g.card(M.x, M.y, M.w, M.h, 12);
  g.label('Verified', M.x + 34, M.y + 44, C.ink3, 12);
  const v = countTo(VERIFY.verified, t, a0 + .4, a0 + 2.4);
  g.text(String(v), M.x + 30, M.y + 122, font(700, 104, 'display'), C.ink, 'left', -3);
  const vw = g.width(String(v), font(700, 104, 'display'), -3);
  g.text('%', M.x + 36 + vw, M.y + 104, font(700, 44, 'display'), C.ok);
  g.text('excl. quantity · 14% to manual review', M.x + 34, M.y + 178, font(500, 15), C.ink3);
  g.bar(M.x + 34, M.y + 202, M.w - 68, 8, v / 100, C.ok);
  g.line(M.x + 30, M.y + 240, M.x + M.w - 30, M.y + 240, C.line);
  g.text('Verification breakdown', M.x + 34, M.y + 276, font(700, 18, 'display'), C.ink);
  g.text('where the proof is missing', M.x + 34, M.y + 300, font(500, 14), C.ink3);
  CHAIN.forEach((name, i) => {
    const y = M.y + 342 + i * 40, q = ease(prog(t, a0 + 1 + i * .12, a0 + 2.2 + i * .12)), val = VERIFY.links[i];
    g.text(name, M.x + 34, y, font(600, 14), C.ink2);
    g.bar(M.x + 150, y - 4, M.w - 260, 8, val / 100 * q, val >= 90 ? C.ok : val >= 80 ? C.d1 : C.gold);
    g.text(`${Math.round(val * q)}%`, M.x + M.w - 34, y, font(600, 13, 'mono'), C.ink2, 'right');
    if (i === 5) g.text('measured apart', M.x + 34, y + 18, font(500, 11), C.ink4);
  });
  g.line(M.x + 30, M.y + 610, M.x + M.w - 30, M.y + 610, C.line);
  g.text('Why checks went to manual review', M.x + 34, M.y + 646, font(700, 17, 'display'), C.ink);
  REASONS.forEach(([r, n], i) => {
    const y = M.y + 692 + i * 52, q = ease(prog(t, a0 + 2.4 + i * .2, a0 + 3 + i * .2));
    g.alpha(q, () => {
      g.box(M.x + 30, y - 21, M.w - 60, 42, 8, C.amberT);
      g.text(r, M.x + 48, y, font(500, 14), C.ink);
      g.text(`× ${n}`, M.x + M.w - 48, y, font(700, 13, 'mono'), C.amber, 'right');
    });
  });
  ctx.restore();
}

// ── phase C: where to look + open questions ────────────────────────────────
const C0 = 27.2;
const WL = { x: 170, y: 470, w: 980, h: 452 };
const BTN = { plan: [WL.x + 210, WL.y + 238, 150, 40], elev: [WL.x + 370, WL.y + 238, 170, 40], det: [WL.x + 550, WL.y + 238, 120, 40] };
const CLICK = C0 + 2.6;
function whereToLook(ctx, t) {
  const g = pen(ctx), o = ease(prog(t, C0 + .5, C0 + 1.3)), gone = ease(prog(t, C0 + 3.9, C0 + 4.7));
  if (o <= 0 || gone >= 1) return;
  ctx.save(); ctx.translate(0, (1 - o) * 30 + gone * 40); ctx.globalAlpha *= o * (1 - gone);
  g.card(WL.x, WL.y, WL.w, WL.h, 12, { lift: 1.3 });
  g.box(WL.x, WL.y, 6, WL.h, 3, C.gold);
  g.label('Where to look', WL.x + 34, WL.y + 38, C.amber, 12);
  g.text('02 · Reception desk, walnut with fluted glass front', WL.x + 34, WL.y + 74, font(700, 20, 'display'), C.ink);
  const row = (label, y) => g.text(label, WL.x + 34, y, font(600, 13), C.ink3);
  row('Unconfirmed', WL.y + 124); g.pill('Sheet', WL.x + 210, WL.y + 124, C.amber, C.amberT, { size: 12, mono: true });
  row('What to check', WL.y + 172); g.text('Elevation 5 sends the desk details to ID-113 —', WL.x + 210, WL.y + 164, font(500, 15), C.ink);
  g.text('ID-113 is the door schedule.', WL.x + 210, WL.y + 186, font(500, 15), C.ink);
  row('Where to look', WL.y + 258);
  const pressed = t > CLICK;
  [['Plan · ID-103', BTN.plan], ['Elevation · ID-104', BTN.elev], ['Detail · —', BTN.det]].forEach(([l, [x, y, w, h]], i) => {
    const on = i === 1 && pressed;
    g.box(x, y, w, h, 7, on ? C.brand : i === 2 ? C.paper : C.tint, i === 2 ? C.line : C.brand, 1);
    g.text(l, x + w / 2, y + h / 2 + .5, font(600, 13), on ? '#fff' : i === 2 ? C.ink4 : C.brand, 'center');
  });
  row('Printed on sheet', WL.y + 330);
  g.box(WL.x + 210, WL.y + 308, 290, 44, 6, C.slateT); g.text('"MILLWORK  SEE ID-113"', WL.x + 226, WL.y + 330.5, font(500, 14, 'mono'), C.ink2);
  row('Open question', WL.y + 398);
  g.text('Which sheet details the reception desk?', WL.x + 210, WL.y + 398, font(600, 15), C.ink);
  // preview of the exact spot after "Elevation · ID-104" is clicked
  const pv = ease(prog(t, CLICK + .15, CLICK + .9));
  if (pv > 0) g.alpha(pv, () => {
    const R = { x: WL.x + 700, y: WL.y + 110, w: 252, h: 300 };
    g.box(R.x, R.y, R.w, R.h, 8, '#15181c');
    g.clip(R.x + 6, R.y + 6, R.w - 12, R.h - 12, () => {
      const z = lerp(2.2, 9.5, inOut(prog(t, CLICK + .3, CLICK + 1.7)));
      const P = sheetIn(ctx, S104, { x: R.x + 6, y: R.y + 6, w: R.w - 12, h: R.h - 12 }, 1146, 1522, z);
      hitBox(ctx, P.r(SEE113), { current: true, ping: prog(t, CLICK + 1.6, CLICK + 2.4), a: ease(prog(t, CLICK + 1.2, CLICK + 1.6)) });
    });
    g.text('ID-104 · elevation 5', R.x + 12, R.y + R.h + 18, font(500, 12, 'mono'), C.ink3);
  });
  ctx.restore();
}

function openQuestions(ctx, t) {
  const g = pen(ctx), o = ease(prog(t, C0 + 4.3, C0 + 5.2));
  if (o <= 0) return;
  const x = 1240 + (1 - o) * 80, y = 118, w = 570, h = 872;
  ctx.save(); ctx.globalAlpha *= o;
  g.card(x, y, w, h, 12, { lift: 1.2 });
  g.text('Open Questions', x + 34, y + 50, font(700, 26, 'display'), C.ink);
  g.text('resolve before quoting', x + 34, y + 80, font(500, 15), C.ink3);
  g.pill('4', x + w - 34, y + 52, C.amber, C.amberT, { align: 'right', mono: true, size: 13 });
  OPEN_QUESTIONS.forEach((q, i) => {
    const yy = y + 140 + i * 172, a = ease(prog(t, C0 + 4.8 + i * .22, C0 + 5.5 + i * .22));
    g.alpha(a, () => {
      ctx.save(); ctx.translate((1 - a) * 24, 0);
      g.label(q.group, x + 34, yy, i === 0 ? C.clay : C.ink3, 11);
      g.box(x + 30, yy + 18, w - 60, 120, 8, i === 0 ? C.clayT : C.paper, i === 0 ? null : C.line);
      g.rich(q.q, x + 50, yy + 50, w - 100, 15, C.ink, { weight: 500, lh: 1.45 });
      ctx.restore();
    });
  });
  ctx.restore();
}

// ── act ────────────────────────────────────────────────────────────────────
function draw(ctx, t) {
  const g = pen(ctx);
  paper(ctx, { color: C.paper, grid: .5 });
  ctx.textAlign = 'left';   // chapter() inherits the current alignment
  chapter(ctx, 4, 'Proof', showing(t, .2, DUR - .6, .8, .6));

  // global camera: a slow push during the chain, a push onto "Where to look" at the end
  const push = inOut(prog(t, C0, C0 + 1.6)) * (1 - inOut(prog(t, C0 + 3.9, C0 + 5.1)));
  const out = easeIn(prog(t, DUR - 1.2, DUR - .1));
  const camv = { x: lerp(960, 660, push), y: lerp(540, 640, push), zoom: lerp(1, 1.42, push) * (1 - out * .04) + 0 };

  cam(ctx, camv, () => {
    ctx.save(); ctx.globalAlpha *= 1 - out; ctx.translate(0, out * 40);
    if (t < B0 + 1.3) {
      // phase A
      const enter = ease(prog(t, .5, 1.5)), leave = inOut(prog(t, B0 - .2, B0 + 1.1));
      // evidence window slides away to the right as the chain folds
      if (leave < 1) g.alpha((1 - leave) * enter, () => { ctx.save(); ctx.translate(leave * 260 + (1 - enter) * 80, 0); evidenceWindow(ctx, t); ctx.restore(); });
      // the hero card morphs into row 01 of the scope
      const x = lerp(110, LIST.x - 4, leave), y = lerp(250, LIST.y + 44 - 6, leave), w = lerp(600, LIST.w + 8, leave), h = lerp(740, 92, leave);
      if (leave > 0) { g.alpha(ease(prog(t, B0 + .1, B0 + .7)), () => sowPanel(ctx, t, { hl2: 0 })); }
      if (leave < 1) {
        g.alpha(enter, () => {
          ctx.save(); ctx.translate((1 - enter) * -60, 0);
          if (leave <= 0) chainCard(ctx, t, x, y, w, h);
          else {
            g.card(x, y, w, h, lerp(12, 8, leave));
            g.clip(x, y, w, h, () => {
              g.alpha(1 - clamp(leave * 2.2), () => chainCard(ctx, t, x, y, 600, 740));
              g.alpha(clamp(leave * 2 - 1), () => scopeItem(ctx, x + 4, y + 6, w - 8, ITEM, { q: 6 }));
            }, 8);
          }
          ctx.restore();
        });
      }
    } else {
      sowPanel(ctx, t, { hl2: ease(prog(t, C0 - .2, C0 + .4)) * (1 - ease(prog(t, C0 + 4, C0 + 5))) });
      // metrics, then replaced by open questions
      const swap = ease(prog(t, C0 + 3.9, C0 + 4.6));
      if (swap < 1) g.alpha(1 - swap, () => metricsPanel(ctx, t));
      // dim the scope behind the popover
      const dim = ease(prog(t, C0 + .3, C0 + 1.1)) * .5 * (1 - ease(prog(t, C0 + 3.9, C0 + 4.7)));
      if (dim > 0) { ctx.fillStyle = `rgba(243,241,236,${dim})`; ctx.fillRect(0, 0, 1920, 1080); }
      whereToLook(ctx, t);
      openQuestions(ctx, t);
    }
    ctx.restore();
  });

  // cursor during "Where to look"
  if (t > C0 + .9 && t < C0 + 4.4) {
    const toScreen = ([x, y]) => [(x - camv.x) * camv.zoom + 960, (y - camv.y) * camv.zoom + 540];
    const target = [BTN.elev[0] + 90, BTN.elev[1] + 22];
    const p = pointer([[C0 + .9, 980, 990], [CLICK - .2, ...toScreen(target)], [C0 + 4.4, ...toScreen(target)]], t);
    const fade = ease(prog(t, C0 + .9, C0 + 1.2)) * (1 - prog(t, C0 + 3.9, C0 + 4.4));
    g.alpha(fade, () => { const r = rippleAt(t, [CLICK]); if (r) g.ripple(p[0], p[1], r[0]); g.cursor(p[0], p[1], 1.3, pressAt(t, [CLICK])); });
  }

  // headlines (with a soft paper veil when they sit over content)
  const h1 = showing(t, .9, 6.4, .9, .6);
  headline(ctx, 'Every line,\nproven on the drawings.', 112, 150, h1, { size: 44, lh: 1.12 });
  const h2 = showing(t, C0 + 5.6, DUR - 1.1, .9, .6);
  if (h2 > 0 && h2 < 2) {
    const a = h2 <= 1 ? ease(h2) : 1 - ease(h2 - 1);
    const vg = ctx.createLinearGradient(0, 640, 0, 1080); vg.addColorStop(0, 'rgba(243,241,236,0)'); vg.addColorStop(.45, `rgba(243,241,236,${.94 * a})`); vg.addColorStop(1, `rgba(243,241,236,${.97 * a})`);
    ctx.fillStyle = vg; ctx.fillRect(0, 640, 1180, 440);
    headline(ctx, 'When proof is missing,\nit shows you where to look.', 112, 900, h2, { size: 52, accent: 'where to look.' });
  }
}

export default {
  name: 'proof', dur: DUR, draw,
  mb: t => (t > B0 - .2 && t < B0 + 1.1) || (t > C0 && t < C0 + 1.6) ? 3 : 1,
};
