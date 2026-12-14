// ACT 9 — DELIVERABLES (23 s)
// "Download Excel" grows into the workbook (DETAILED SCOPE OF WORK · Doors · Open Questions · Finish Schedule)
// → versions float in depth (rack focus), then the compare panel and a restore → company metrics →
// workspaces: each company sees only its own work.
import { C, font, logoMark } from '../lib/brand.js';
import { clamp, ease, inOut, keys, lerp, prog, countTo, hash, easeIn } from '../lib/core.js';
import { cam, layer, paper } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { headline, showing, chapter } from '../lib/type.js';
import * as S from '../lib/stage.js';
import { pointer, pressAt, rippleAt } from '../lib/app.js';
import { SOW, DOORS, FINISHES, OPEN_QUESTIONS, REQ, VERIFY } from '../lib/data.js';

const DUR = 23;
const XL = [128, 196, 1664, 820];                 // workbook window
const BTN_XL = [1268, 448, 212, 48];               // "Download Excel" on the request card
const TABS = ['DETAILED SCOPE OF WORK', 'Doors', 'Open Questions', 'Finish Schedule'];
const T_TAB = [0, 5.7, 6.9, 8.0];                  // when each tab becomes active
const XL_GREEN = '#1f6f45';

// ── workbook ───────────────────────────────────────────────────────────────
const SCOPE_COLS = [['#', 46], ['Description', 420], ['Spec', 150], ['Plan', 86], ['Elev', 86], ['Details', 86], ['Unit', 60], ['Qty', 64], ['Status', 128], ['What to check', 360], ['Answer', 178]];
const SCOPE_ROWS = SOW.flatMap(z => [{ zone: `${z.floor} · ${z.zone}` }, ...z.items.map(it => ({ cells: [String(it.n), it.desc, it.spec.join(' · '), it.plan, it.elev ?? '', it.detail ?? '', it.unit, String(it.qty), it.status === 'verified' ? 'Verified' : 'Needs review', it.why ?? '', ''], review: it.status !== 'verified' }))]);
const DOOR_COLS = [['Door', 90], ['Location', 300], ['Operation', 300], ['Finish', 360], ['Sheet', 120], ['Qty', 80], ['Status', 140]];
const DOOR_ROWS = DOORS.map(d => ({ cells: [d[0], d[1], d[2], d[3], 'ID-113', '1', 'Verified'] }));
const Q_COLS = [['#', 46], ['Group', 330], ['Question', 900], ['Answer', 300]];
const Q_ROWS = OPEN_QUESTIONS.map((o, i) => ({ cells: [String(i + 1), o.group, o.q, ''] }));
const F_COLS = [['Code', 90], ['Description', 420], ['Manufacturer', 280], ['Product', 380], ['Color / Finish', 300], ['Source', 120]];
const F_ROWS = FINISHES.map(f => ({ cells: [...f, 'ID-100'] }));
const SHEETS_XL = [[SCOPE_COLS, SCOPE_ROWS], [DOOR_COLS, DOOR_ROWS], [Q_COLS, Q_ROWS], [F_COLS, F_ROWS]];

function workbook(ctx, x, y, w, h, t, tab, rowsP) {
  const g = pen(ctx);
  g.card(x, y, w, h, 10, { lift: 1.2 });
  g.clip(x, y, w, h, () => {
    ctx.fillStyle = XL_GREEN; ctx.fillRect(x, y, w, 52);
    // workbook icon: white tile with a green X
    g.box(x + 19, y + 15, 22, 22, 4, '#ffffff'); ctx.strokeStyle = XL_GREEN; ctx.lineWidth = 2.8; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x + 25.5, y + 21.5); ctx.lineTo(x + 34.5, y + 30.5); ctx.moveTo(x + 34.5, y + 21.5); ctx.lineTo(x + 25.5, y + 30.5); ctx.stroke(); ctx.lineCap = 'butt';
    g.text(`Office_FitOut_SOW_v3.xlsx`, x + 54, y + 27, font(600, 15, 'mono'), '#fff');
    g.text('Exported from BidFlow', x + w - 24, y + 27, font(500, 13), 'rgba(255,255,255,.8)', 'right');
    // formula bar
    ctx.fillStyle = '#f6f7f6'; ctx.fillRect(x, y + 52, w, 34); g.line(x, y + 86, x + w, y + 86, C.line);
    g.text('fx', x + 20, y + 69, font(600, 13, 'mono'), C.ink3); g.text(tab === 0 ? 'DETAILED SCOPE OF WORK — Office fit-out, 4th floor' : TABS[tab], x + 56, y + 69, font(500, 13), C.ink2);
    const [cols, rows] = SHEETS_XL[tab], rh = 36, top = y + 86;
    // column letters
    ctx.fillStyle = '#eef1ef'; ctx.fillRect(x, top, w, 24);
    let cx = x + 40; cols.forEach(([, cw], i) => { g.text(String.fromCharCode(65 + i), cx + cw / 2, top + 12.5, font(500, 11, 'mono'), C.ink3, 'center'); cx += cw; });
    // header row
    ctx.fillStyle = '#dfeee5'; ctx.fillRect(x + 40, top + 24, w - 40, rh);
    cx = x + 40; cols.forEach(([n, cw]) => { g.text(n, cx + 10, top + 24 + rh / 2, font(700, 13), XL_GREEN); cx += cw; });
    // rows
    rows.forEach((r, i) => {
      const ry = top + 24 + rh * (i + 1), a = ease(clamp(rowsP * (rows.length + 4) - i));
      if (ry > y + h - 52) return;
      g.text(String(i + 2), x + 20, ry + rh / 2, font(500, 11, 'mono'), C.ink4, 'center');
      g.alpha(a, () => {
        if (r.zone) { ctx.fillStyle = '#f3f1ec'; ctx.fillRect(x + 40, ry, w - 40, rh); g.text(r.zone, x + 50, ry + rh / 2, font(700, 13, 'mono'), C.ink, 'left', .6); }
        else {
          let cx = x + 40;
          r.cells.forEach((c, j) => {
            const [, cw] = cols[j], isStatus = cols[j][0] === 'Status', isSheet = /^(Plan|Elev|Details|Sheet|Source)$/.test(cols[j][0]);
            g.clip(cx, ry, cw - 6, rh, () => {
              if (isStatus && c) g.status(c === 'Verified' ? 'verified' : 'review', cx + 8, ry + rh / 2, { size: 11 });
              else g.text(c, cx + 10, ry + rh / 2, j === 0 || isSheet || cols[j][0] === 'Qty' || cols[j][0] === 'Code' || cols[j][0] === 'Door' ? font(600, 13, 'mono') : font(500, 13.5), isSheet ? C.brand : r.review && cols[j][0] === 'What to check' ? C.amber : C.ink);
            });
            cx += cw;
          });
        }
      });
      g.line(x, ry + rh, x + w, ry + rh, '#e9ecea');
    });
    // empty rows keep the grid going to the tabs
    for (let i = rows.length + 1; top + 24 + rh * (i + 1) < y + h - 46; i++) { const ry = top + 24 + rh * (i + 1); g.line(x, ry, x + w, ry, '#eef0ee'); g.text(String(i + 1), x + 20, ry - rh / 2, font(500, 11, 'mono'), C.ink4, 'center'); }
    // grid verticals
    cx = x + 40; ctx.strokeStyle = '#e9ecea'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x + 40, top); ctx.lineTo(x + 40, y + h - 46); cols.forEach(([, cw]) => { cx += cw; ctx.moveTo(cx, top); ctx.lineTo(cx, y + h - 46); }); ctx.stroke();
    // tabs
    ctx.fillStyle = '#f6f7f6'; ctx.fillRect(x, y + h - 46, w, 46); g.line(x, y + h - 46, x + w, y + h - 46, C.line);
    let tx = x + 24;
    TABS.forEach((n, i) => {
      const f = font(i === tab ? 700 : 500, 13), tw = g.width(n, f) + 36;
      if (i === tab) { g.box(tx, y + h - 46, tw, 38, 4, '#ffffff', C.line); ctx.fillStyle = XL_GREEN; ctx.fillRect(tx + 8, y + h - 12, tw - 16, 3); }
      g.text(n, tx + tw / 2, y + h - 27, f, i === tab ? XL_GREEN : C.ink2, 'center');
      tx += tw + 6;
    });
  }, 10);
}
const TAB_X = [];
// tab centres, measured once (the cursor needs them before the workbook is first drawn)
function measureTabs() {
  if (TAB_X.length) return;
  const g = pen(Object.assign(document.createElement('canvas'), { width: 4, height: 4 }).getContext('2d'));
  let tx = XL[0] + 24;
  TABS.forEach((n, i) => { const tw = g.width(n, font(i === 0 ? 700 : 500, 13)) + 36; TAB_X[i] = tx + tw / 2; tx += tw + 6; });
}

// ── versions ───────────────────────────────────────────────────────────────
const VERSIONS = [
  { v: 'v1', when: 'Mon 4:12 PM', items: 35, doors: 21, zones: 9, verified: 72, proven: 25, note: 'First draft' },
  { v: 'v2', when: 'Tue 9:30 AM', items: 38, doors: 21, zones: 9, verified: 86, proven: 33, note: 'After Addendum 01' },
  { v: 'v3', when: 'Today 10:12 AM', items: 38, doors: 21, zones: 9, verified: 86, proven: 33, note: 'Reviewed — 2 notes', current: true },
];
function versionCard(ctx, w, h, V) {
  const g = pen(ctx);
  g.card(14, 14, w - 28, h - 28, 16, { lift: .5 });
  g.text(V.v, 50, 74, font(700, 44, 'display'), V.current ? C.brand : C.ink);
  if (V.current) g.pill('Current', 140, 70, C.brand, C.tint, { size: 15, mono: true });
  g.text(V.when, w - 46, 72, font(500, 18), C.ink3, 'right');
  g.text(V.note, 50, 128, font(600, 22), C.ink2);
  g.line(46, 160, w - 46, 160, C.line);
  [['Line items', V.items], ['Doors', V.doors], ['Verified', V.verified + '%'], ['Fully proven', V.proven]].forEach(([k, v], i) => {
    const x = 50 + i * (w - 100) / 4;
    g.label(k, x, 196, C.ink3, 12); g.text(String(v), x, 238, font(700, 34, 'display'), C.ink);
  });
  g.bar(50, h - 64, w - 100, 8, V.verified / 100, C.ok);
}

function versionsPanel(ctx, x, y, w, t, restoreP) {
  const g = pen(ctx), h = 500;
  g.card(x, y, w, h, 12);
  g.label('Scope of Work', x + 32, y + 40, C.ink3, 12);
  g.text('Versions', x + 32, y + 78, font(700, 30, 'display'), C.ink);
  // list
  const rows = [...VERSIONS].reverse();
  const extra = ease(restoreP);
  if (extra > 0) rows.unshift({ v: 'v4', when: 'Just now', note: 'Restored from v2', items: 38, verified: 86, current: true, restored: true });
  let ry = y + 116;
  rows.forEach((V, i) => {
    const a = V.restored ? extra : 1, rh = 70 * (V.restored ? extra : 1);
    g.alpha(a, () => {
      const cur = V.restored || (V.current && !extra);
      g.box(x + 24, ry, 560, 62, 8, cur ? C.tint : C.paper, cur ? C.brand : C.line, 1);
      g.text(V.v, x + 46, ry + 31, font(700, 20, 'display'), cur ? C.brand : C.ink);
      g.text(V.note, x + 100, ry + 23, font(600, 15), C.ink); g.text(V.when, x + 100, ry + 44, font(500, 13), C.ink3);
      if (V.v === 'v2' && !V.restored) { g.button(restoreP > 0 ? 'Restored' : 'Restore', x + 470, ry + 14, 98, 34, { size: 13, pressed: pressAt(t, [14.35]) }); RESTORE_BTN[0] = x + 519; RESTORE_BTN[1] = ry + 31; }
      else if (cur) g.pill('Current', x + 568, ry + 31, C.brand, '#fff', { align: 'right', size: 12, mono: true, border: C.brand });
    });
    ry += rh;
  });
  // compare
  const cx = x + 628, cw = w - 660;
  g.label('Compare  v2 → v3', cx, y + 136, C.brand, 12);
  [['Line items', '35', '38', '+3'], ['Doors', '21', '21', '='], ['Zones', '9', '9', '='], ['Verified %', '72%', '86%', '+14 pts'], ['Items fully proven', '25', '33', '+8']].forEach(([k, a1, b1, d], i) => {
    const yy = y + 176 + i * 62, a = ease(prog(t, 12.4 + i * .12, 12.9 + i * .12));
    g.alpha(a, () => {
      g.text(k, cx, yy, font(500, 17), C.ink2);
      g.text(a1, cx + cw - 260, yy, font(500, 18, 'mono'), C.ink3, 'right'); g.text('→', cx + cw - 224, yy, font(500, 16), C.ink4, 'center');
      g.text(b1, cx + cw - 140, yy, font(700, 20, 'mono'), C.ink, 'right');
      g.pill(d, cx + cw, yy, d === '=' ? C.slate : C.ok, d === '=' ? C.slateT : C.okT, { align: 'right', size: 13, mono: true });
      g.line(cx, yy + 30, cx + cw, yy + 30, C.line);
    });
  });
}
const RESTORE_BTN = [0, 0];

// ── metrics ────────────────────────────────────────────────────────────────
const KPI = [['Received', 128, '', 'this month'], ['Response rate', 98, '%', 'answered same day'], ['Review time', 18, ' min', 'median per request'], ['Turnaround', 4.2, ' h', 'email to SOW'], ['In queue now', 3, '', 'processing']];
const SERIES = [['Email', '#2f6ba4'], ['Upload', '#2a9370'], ['Drive link', '#a3691a']];   // validated: dataviz validator, light
const DAILY = Array.from({ length: 14 }, (_, i) => { const base = 4 + Math.round(hash(i * 3.3) * 5) + (i % 7 > 4 ? -3 : 0); return [Math.max(1, base), Math.max(0, Math.round(hash(i * 7.1) * 3)), Math.round(hash(i * 1.7) * 1.6)]; });
function metrics(ctx, x, y, w, t, t0) {
  const g = pen(ctx);
  const tw = (w - 4 * 20) / 5;
  KPI.forEach(([k, v, unit, sub], i) => {
    const a = ease(prog(t, t0 + i * .1, t0 + .6 + i * .1)), tx = x + i * (tw + 20);
    g.alpha(a, () => {
      g.card(tx, y + (1 - a) * 20, tw, 150, 10, { lift: .5 });
      g.label(k, tx + 24, y + 36 + (1 - a) * 20, C.ink3, 12);
      const q = ease(prog(t, t0 + .2 + i * .1, t0 + 1.4 + i * .1)), val = v % 1 ? (v * q).toFixed(1) : String(Math.round(v * q));
      g.text(val, tx + 24, y + 92 + (1 - a) * 20, font(700, 44, 'display'), C.ink);
      g.text(unit, tx + 28 + g.width(val, font(700, 44, 'display')), y + 100 + (1 - a) * 20, font(600, 18), C.ink3);
      g.text(sub, tx + 24, y + 128 + (1 - a) * 20, font(500, 13.5), C.ink3);
    });
  });
  // stacked daily bars
  const cy = y + 180, ch = 330, a = ease(prog(t, t0 + .5, t0 + 1));
  g.alpha(a, () => {
    g.card(x, cy, w, ch, 10, { lift: .5 });
    g.text('Requests per day', x + 28, cy + 38, font(700, 18, 'display'), C.ink);
    g.text('Last 14 days · by source', x + 28, cy + 64, font(500, 13.5), C.ink3);
    let lx = x + w - 28;
    [...SERIES].reverse().forEach(([n, col]) => { const tw2 = g.width(n, font(500, 13.5)); g.text(n, lx, cy + 40, font(500, 13.5), C.ink2, 'right'); g.box(lx - tw2 - 22, cy + 34, 12, 12, 3, col); lx -= tw2 + 46; });
    const bx = x + 70, bw = w - 110, by = cy + ch - 46, bh = 200, max = 12;
    [0, 4, 8, 12].forEach(v => { const yy = by - v / max * bh; g.line(bx, yy, bx + bw, yy, v ? '#eceae5' : C.lineS); g.text(String(v), bx - 14, yy, font(500, 12, 'mono'), C.ink3, 'right'); });
    const slot = bw / DAILY.length, barW = slot * .52;
    DAILY.forEach((d, i) => {
      const q = ease(prog(t, t0 + .8 + i * .05, t0 + 1.5 + i * .05));
      let yy = by;
      d.forEach((v, k) => {
        if (!v) return;
        const hh = v / max * bh * q, isTop = d.slice(k + 1).every(n => !n);
        ctx.fillStyle = SERIES[k][1]; ctx.beginPath();
        ctx.roundRect(bx + i * slot + (slot - barW) / 2, yy - hh, barW, Math.max(0, hh - 2), isTop ? [4, 4, 0, 0] : 0); ctx.fill();
        yy -= hh;
      });
      if (i % 2 === 0) g.text(['Oct 2', 'Oct 4', 'Oct 6', 'Oct 8', 'Oct 10', 'Oct 12', 'Oct 14'][i / 2], bx + i * slot + slot / 2, by + 20, font(500, 12, 'mono'), C.ink3, 'center');
    });
  });
}

// ── workspaces ─────────────────────────────────────────────────────────────
function workspaces(ctx, t, t0) {
  const g = pen(ctx);
  const cards = [['Atlas Interiors', 'Your workspace', 0], ['Hudson Millwork Co.', 'Another company', 1], ['Keystone Doors', 'Another company', 1]];
  cards.forEach(([name, sub, other], i) => {
    const a = ease(prog(t, t0 + i * .14, t0 + .7 + i * .14)), x = 190 + i * 530, y = 380 + (1 - a) * 30;
    g.alpha(a, () => {
      layer(ctx, other ? 2.2 : 0, gg => {
        const p = pen(gg);
        p.card(x, y, 480, 340, 14, { lift: other ? .4 : 1 });
        p.box(x + 28, y + 30, 48, 48, 10, other ? C.slateT : C.tint); p.text(name.split(' ').map(s => s[0]).join('').slice(0, 2), x + 52, y + 55, font(700, 18, 'display'), other ? C.slate : C.brand, 'center');
        p.text(name, x + 92, y + 46, font(700, 20, 'display'), C.ink); p.text(sub, x + 92, y + 70, font(500, 14), C.ink3);
        p.line(x + 28, y + 104, x + 452, y + 104, C.line);
        [['Owner', 'M. Alvarez'], ['Admin', 'J. Chen'], ['Estimator', 'R. Patel']].forEach(([role, who], k) => {
          const yy = y + 146 + k * 58;
          p.dot(x + 44, yy, 15, ['#dde7f1', '#e2efe8', '#f6ecd6'][k]); p.text(who.split(' ').map(s => s[0]).join(''), x + 44, yy + .5, font(700, 11, 'mono'), C.ink2, 'center');
          p.text(who, x + 70, yy, font(600, 15), C.ink); p.pill(role, x + 452, yy, C.ink2, C.slateT, { align: 'right', size: 12, mono: true });
        });
      });
      if (other) {
        // locked: the other companies' work is out of reach
        const la = ease(prog(t, t0 + .8 + i * .15, t0 + 1.2 + i * .15));
        g.alpha(la, () => { g.box(x, y, 480, 340, 14, 'rgba(243,241,236,.55)'); g.dot(x + 240, y + 170, 38, '#fff'); g.ring(x + 240, y + 170, 38, C.lineS, 1); icon.lock(ctx, x + 240, y + 170, 32, C.ink2); });
      }
    });
  });
}

// ── act ────────────────────────────────────────────────────────────────────
function draw(ctx, t) {
  const g = pen(ctx);
  measureTabs();
  paper(ctx, { color: C.paper, grid: .5 });

  // Scene A: request card → workbook
  const grow = inOut(prog(t, 1.75, 2.75)), aOut = inOut(prog(t, 9.0, 10.0));
  const clicksA = [1.7, T_TAB[1], T_TAB[2], T_TAB[3]];
  if (t < 10.2) {
    // camera: close on the request card, back for the workbook, a push onto the rows, back for the tabs
    const ck = keys(t, [[0, [960, 470, 1.32]], [1.5, [1040, 480, 1.32]], [2.8, [960, 540, 1]], [3.2, [960, 540, 1]], [4.2, [760, 420, 1.38]], [5.1, [760, 420, 1.38]], [5.7, [960, 540, 1]]], inOut);
    cam(ctx, { x: ck[0], y: ck[1] + aOut * 40, zoom: ck[2] * (1 - aOut * .12) }, () => {
      g.alpha(1 - aOut, () => {
        // the request card the export comes from
        const ra = ease(prog(t, .3, 1)) * (1 - ease(prog(t, 2.0, 2.8)));
        g.alpha(ra, () => {
          const y = 400 + (1 - ease(prog(t, .3, 1))) * 26;
          g.card(300, y, 1320, 150, 14, { lift: .8 });
          g.status('ready', 340, y + 44, { size: 13 });
          g.text(REQ.project, 340, y + 92, font(700, 30, 'display'), C.ink);
          g.text(`${REQ.client} · ${VERIFY.lines} line items · ${VERIFY.doors} doors · Verified ${VERIFY.verified}%`, 340, y + 124, font(500, 15), C.ink3);
          g.box(BTN_XL[0], y + 48, BTN_XL[2], BTN_XL[3], 8, C.okT, XL_GREEN, 1.5);
          icon.xls(ctx, BTN_XL[0] + 30, y + 72, 20, XL_GREEN); g.text('Download Excel', BTN_XL[0] + 50, y + 72.5, font(700, 15), XL_GREEN);
        });
        // the button's rectangle grows into the workbook
        if (grow > 0) {
          const r = [lerp(BTN_XL[0], XL[0], grow), lerp(448, XL[1], grow), lerp(BTN_XL[2], XL[2], grow), lerp(BTN_XL[3], XL[3], grow)];
          if (grow < 1) { g.card(r[0], r[1], r[2], r[3], 10, { fill: grow < .5 ? C.okT : '#fff', lift: grow }); ctx.fillStyle = XL_GREEN; ctx.fillRect(r[0], r[1], r[2], Math.min(52, r[3])); }
          else {
            const tab = T_TAB.reduce((a, tt, i) => t >= tt && tt > 0 ? i : a, 0);
            const since = t - (tab ? T_TAB[tab] : 2.6);
            workbook(ctx, ...XL, t, tab, clamp(since / (tab ? .6 : 2.2)));
          }
        }
        // cursor
        const P = pointer([[.6, 1500, 860], [1.5, BTN_XL[0] + 110, 472], [2.3, BTN_XL[0] + 110, 472], [5.2, TAB_X[1], XL[1] + XL[3] - 23], [6.5, TAB_X[2], XL[1] + XL[3] - 23], [7.6, TAB_X[3], XL[1] + XL[3] - 23], [8.6, 1200, 1000]], t);
        const rp = rippleAt(t, clicksA); if (rp) { const p = pointer([[.6, 1500, 860], [1.5, BTN_XL[0] + 110, 472], [2.3, BTN_XL[0] + 110, 472], [5.2, TAB_X[1], XL[1] + XL[3] - 23], [6.5, TAB_X[2], XL[1] + XL[3] - 23], [7.6, TAB_X[3], XL[1] + XL[3] - 23]], rp[1]); g.ripple(p[0], p[1], rp[0], XL_GREEN); }
        g.alpha(ease(prog(t, .5, .9)) * (1 - prog(t, 8.6, 9)), () => g.cursor(P[0], P[1], 1.1, pressAt(t, clicksA)));
      });
    });
    headline(ctx, 'Export a scope your team trusts.', 128, 140, showing(t, 2.4, 9.4, .9, .6), { size: 50 });
  }

  // Scene B: versions in depth (3D), then the compare panel
  if (t > 9.4 && t < 16.2) {
    const inB = ease(prog(t, 9.5, 10.4)), outB = inOut(prog(t, 11.9, 12.6));
    if (outB < 1) {
      S.begin('#f7f6f3');
      VERSIONS.forEach((V, i) => {
        const tex = S.surface('dlv-ver' + i, 1000, 330, c => versionCard(c, 1000, 330, V), 'v1');
        const z = (i - 2) * 420, x = (i - 1) * 380, y = (1 - i) * 120;
        S.plane('dlv-ver' + i, tex, { pos: [x + (1 - inB) * 300, y, z], size: [1000, 330], rot: [-.06, .2, .02], shadow: .9, opacity: inB, order: i });
      });
      const ck = keys(t, [[9.4, [640, 60, 1750, 2.2]], [10.8, [380, -60, 1250, 1.8]], [11.9, [-60, 200, 1150, 1.1]]], inOut);
      // rack focus: v3 (front) → v1 (back)
      const focusTo = keys(t, [[9.8, 0], [10.6, 0], [11.6, 1]], inOut);
      const front = [380, -120, 0], back = [-380, 120, -840], fp = front.map((v, k) => lerp(v, back[k], focusTo));
      const pos = [ck[0], ck[1], ck[2]], look = [0, 0, -400].map((v, k) => lerp(v, fp[k], .7));
      // focus = depth of the target along the view axis (what the depth-of-field pass measures)
      const dir = look.map((v, k) => v - pos[k]), dl = Math.hypot(...dir), focus = fp.reduce((a, v, k) => a + (v - pos[k]) * dir[k] / dl, 0);
      const frame = S.render({ pos, look, fov: 32, roll: -.03, focus, aperture: ck[3], maxblur: .009 });
      g.alpha(1 - outB, () => ctx.drawImage(frame, 0, 0));
      headline(ctx, 'Every version kept.', 128, 140, showing(t, 9.9, 12.6, .9, .5), { size: 50 });
    }
    if (outB > 0) {
      const pa = ease(prog(t, 12.0, 12.9)), pOut = inOut(prog(t, 15.4, 16.2));
      g.alpha(pa * (1 - pOut), () => {
        layer(ctx, (1 - pa) * 8, gg => {
          versionsPanel(gg, 200, 300 + (1 - pa) * 30 - pOut * 30, 1520, t, prog(t, 14.4, 14.9));
        });
        const P = pointer([[12.4, 1400, 900], [13.8, RESTORE_BTN[0], RESTORE_BTN[1]], [14.8, RESTORE_BTN[0], RESTORE_BTN[1]], [15.4, 1200, 1000]], t);
        const rp = rippleAt(t, [14.35]); if (rp) g.ripple(RESTORE_BTN[0], RESTORE_BTN[1], rp[0]);
        g.cursor(P[0], P[1], 1.1, pressAt(t, [14.35]));
        // toast
        const ta = ease(prog(t, 14.6, 15)) * (1 - prog(t, 15.6, 16));
        g.alpha(ta, () => { g.box(760, 940 + (1 - ta) * 20, 400, 52, 10, C.ink); g.check(796, 966 + (1 - ta) * 20, 16, '#7fd1a3'); g.text('Restored from v2 · saved as v4', 820, 966 + (1 - ta) * 20, font(600, 15), '#fff'); });
      });
      headline(ctx, 'Every version kept.', 128, 140, showing(t, 9.9, 15.9, .9, .5), { size: 50 });
    }
  }

  // Scene C: metrics, then workspaces
  if (t > 15.6) {
    const mOut = inOut(prog(t, 19.0, 19.8));
    g.alpha(1 - mOut, () => cam(ctx, { x: 960, y: 560 - mOut * 30, zoom: 1 + mOut * .05 }, () => metrics(ctx, 128, 250, 1664, t, 15.9)));
    headline(ctx, 'See the whole pipeline.', 128, 140, showing(t, 16.0, 19.6, .9, .5), { size: 50 });
    if (t > 19.3) {
      const wOut = ease(prog(t, 22.1, 22.9));
      g.alpha(1 - wOut, () => workspaces(ctx, t, 19.5));
      headline(ctx, 'Each company sees only its own work.', 960, 260, showing(t, 19.7, 22.8, .9, .5), { size: 50, align: 'center', accent: 'only its own work.' });
    }
  }
  chapter(ctx, 8, 'Deliverables', showing(t, .3, 22.6, .6, .5));
}

export default { name: 'deliver', dur: DUR, draw, mb: t => (t > 1.75 && t < 2.75) || (t > 9.4 && t < 12) ? 3 : 1 };
