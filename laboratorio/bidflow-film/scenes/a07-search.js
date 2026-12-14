// ACT 7 — SEARCH (≈30.6 s)
// "Find any request." → Inbox: search "office" filters the list, Sort "Needs attention first" reorders,
// Type "Doors & Millwork" narrows it → open the request → "Detected by category": only tags printed on
// the drawings, search "D0" → doors with the sheets they're printed on (real counts) → Finish Schedule
// rises in 3D and settles flat → search "walnut" → W-1, W-2. Ends on paper with the payoff line.
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, keys, lerp, prog, typed } from '../lib/core.js';
import { cam, paper } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { chapter, headline, showing } from '../lib/type.js';
import { appFrame, sidebar, pageHead, inboxHeader, inboxRow, SB_W } from '../lib/app.js';
import { INBOX, DOORS, FINISHES } from '../lib/data.js';
import { occurrences } from '../lib/real.js';
import * as S from '../lib/stage.js';

const DUR = 30.6;

// ── helpers (local) ────────────────────────────────────────────────────────
const ic = (ctx, f) => (x, y, s, c) => icon[f](ctx, x, y, s, c);
function pointer(ks, t) {
  let i = 0;
  while (i < ks.length - 2 && t > ks[i + 1][0]) i++;
  const [t0, x0, y0] = ks[i], [t1, x1, y1] = ks[i + 1], u = inOut(prog(t, t0, t1));
  const arc = Math.sin(u * Math.PI) * Math.min(50, Math.hypot(x1 - x0, y1 - y0) * .07);
  return [lerp(x0, x1, u) + arc * .35, lerp(y0, y1, u) - arc];
}
const pressAt = (t, cs) => Math.max(0, ...cs.map(c => prog(t, c - .07, c) * (1 - prog(t, c + .05, c + .24))));
const clampCam = ({ x, y, zoom }) => { const hw = 960 / zoom, hh = 540 / zoom; return { x: clamp(x, hw, 1920 - hw), y: clamp(y, hh, 1080 - hh), zoom }; };
function caption(ctx, s, p, y = 990) {
  if (p <= 0 || p >= 2) return;
  const a = p <= 1 ? ease(p) : Math.pow(1 - ease(p - 1), 2), g = pen(ctx), f = font(600, 26, 'display');
  const w = g.width(s, f, -.3) + 64;
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * 18);
  ctx.shadowColor = `rgba(20,22,26,${.28 * a})`; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
  g.box(960 - w / 2, y - 31, w, 62, 31, 'rgba(21,24,28,.94)'); ctx.shadowColor = 'transparent';
  g.text(s, 960, y + 1, f, '#f7f6f3', 'center', -.3);
  ctx.restore();
}
// dropdown button "Label: value ▾"
function dropBtn(g, x, y, w, label, value, { open = false, active = false } = {}) {
  g.box(x, y, w, 44, 6, active ? C.tint : C.card, open || active ? C.brand : C.lineS, open ? 1.5 : 1);
  const f1 = font(500, 14), f2 = font(600, 14), lw = g.width(label + ' ', f1);
  g.text(label + ' ', x + 14, y + 22.5, f1, C.ink3); g.text(value, x + 14 + lw, y + 22.5, f2, active ? C.brandInk : C.ink);
  icon.chevron(g.ctx, x + w - 20, y + 22, 14, C.ink3);
}
function menu(g, x, y, w, items, hover, a) {
  if (a <= 0) return;
  const ctx = g.ctx; ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * -8);
  g.card(x, y, w, items.length * 40 + 12, 8, { lift: .9 });
  items.forEach((it, i) => {
    if (i === hover) g.box(x + 6, y + 6 + i * 40, w - 12, 40, 6, C.tint);
    g.text(it, x + 18, y + 26 + i * 40, font(i === hover ? 600 : 500, 14), i === hover ? C.brandInk : C.ink2);
  });
  ctx.restore();
}

// ── scene A: the inbox ─────────────────────────────────────────────────────
const T_TYPE = 3.7, T_CLEAR = 6.4, T_SORT = 7.4, T_SORTPICK = 8.2, T_TYPEBTN = 9.4, T_TYPEPICK = 10.1, T_OPEN = 11.35;
const RANK = { review: 0, choose: 1, error: 2, pending: 3, processing: 4, done: 5 };
const SORTED = INBOX.map((r, i) => i).sort((a, b) => RANK[INBOX[a].status] - RANK[INBOX[b].status] || a - b);
const QUERY = 'office';
const matchQ = r => [r.project, r.client].some(s => s.toLowerCase().includes(QUERY));

function inboxScene(ctx, lt) {
  const g = pen(ctx);
  const q = typed(QUERY, lt, T_TYPE, 9), cleared = lt >= T_CLEAR;
  const value = cleared ? '' : q;
  // per-row visibility (search, then type filter) and order (sort)
  const fSearch = ease(prog(lt, T_TYPE + .55, T_TYPE + 1.2)) * (1 - ease(prog(lt, T_CLEAR + .05, T_CLEAR + .7)));
  const fType = ease(prog(lt, T_TYPEPICK + .1, T_TYPEPICK + .8));
  const sortQ = k => inOut(prog(lt, T_SORTPICK + .1 + k * .025, T_SORTPICK + .9 + k * .025));
  const vis = INBOX.map(r => {
    let v = 1;
    if (!matchQ(r)) v *= 1 - fSearch;
    if (r.type !== 'Doors & Millwork') v *= 1 - fType;
    return v;
  });
  const visible = INBOX.filter((r, i) => vis[i] > .5);
  const need = visible.filter(r => ['review', 'choose', 'error', 'pending'].includes(r.status)).length;
  // once the type filter leaves nothing to act on, the heading counts the filtered requests instead of "0 need attention"
  const head = need ? `${need} request${need === 1 ? '' : 's'} need${need === 1 ? 's' : ''} your attention` : `${visible.length} Doors & Millwork requests`;
  pageHead(ctx, 300, 66, 'Intake · Inbox', head, 'Updated just now');

  // toolbar
  g.input(300, 128, 520, 44, value, 'Search client, project, address or email', { focus: lt > T_TYPE - .25 && lt < T_CLEAR + .2, caret: lt > T_TYPE - .25 && lt < T_CLEAR && Math.floor(lt * 2.6) % 2 === 0, size: 15, icon: ic(ctx, 'search') });
  if (value) { g.dot(796, 150, 10, C.paper2); icon.close(ctx, 796, 150, 10, C.ink3); }
  const sorted = lt >= T_SORTPICK, typed2 = lt >= T_TYPEPICK;
  dropBtn(g, 1228, 128, 150, 'Source:', 'All');
  dropBtn(g, 1390, 128, 250, 'Type:', typed2 ? 'Doors & Millwork' : 'All', { open: lt > T_TYPEBTN && lt < T_TYPEPICK, active: typed2 });
  dropBtn(g, 1652, 128, 220, 'Sort:', sorted ? 'Needs attention' : 'Newest first', { open: lt > T_SORT && lt < T_SORTPICK, active: sorted });

  // status tabs with live counts
  const count = st => visible.filter(r => r.status === st).length;
  const tabs = [['All', visible.length], ['Choose scope', count('choose')], ['Needs review', count('review')], ['Error', count('error')], ['Pending', count('pending')], ['Processing', count('processing')], ['Done', count('done')]];
  let tx = 300;
  tabs.forEach(([n, c], i) => {
    const f = font(i === 0 ? 600 : 500, 14), w = g.width(n, f), dim = c === 0 && i > 0;
    g.text(n, tx, 222, f, i === 0 ? C.ink : dim ? C.ink4 : C.ink3);
    g.pill(String(c), tx + w + 8, 222, i === 0 ? C.brand : dim ? C.ink4 : C.ink3, i === 0 ? C.tint : C.paper2, { size: 11, mono: true, h: 20 });
    if (i === 0) { ctx.fillStyle = C.brand; ctx.fillRect(tx, 240, w + 40, 2); }
    tx += w + 70;
  });
  g.line(300, 242, 1872, 242, C.line);
  inboxHeader(ctx, 300, 268, 1572);

  // rows: heights collapse with visibility; y follows the sort
  const order = INBOX.map((_, i) => i);
  const yOf = new Array(INBOX.length);
  // stacked y before and after sorting, each using the live heights
  const stack = seq => { let y = 0; const out = {}; seq.forEach(i => { out[i] = y; y += 56 * vis[i]; }); return out; };
  const a = stack(order), b = stack(SORTED);
  INBOX.forEach((_, i) => { yOf[i] = lerp(a[i], b[i], sortQ(SORTED.indexOf(i))); });
  g.clip(300, 288, 1572, 760, () => {
    // rows that are moving during the sort ride above the others, like cards sliding past
    const moving = i => { const q = sortQ(SORTED.indexOf(i)); return q > 0 && q < 1 && Math.abs(a[i] - b[i]) > 1; };
    const drawOrder = INBOX.map((_, i) => i).sort((x, y) => moving(x) - moving(y));
    drawOrder.forEach(i => {
      const r = INBOX[i];
      if (vis[i] < .02) return;
      const y = 288 + yOf[i], hl = i === 0 ? ease(prog(lt, T_OPEN - .25, T_OPEN)) : 0;
      ctx.save(); ctx.globalAlpha *= clamp(vis[i] * 1.4 - .4);
      if (moving(i)) { const lift = Math.sin(sortQ(SORTED.indexOf(i)) * Math.PI); ctx.save(); ctx.shadowColor = `rgba(20,22,26,${.16 * lift})`; ctx.shadowBlur = 24 * lift; ctx.shadowOffsetY = 8 * lift; g.box(300, y, 1572, 56, 6, C.card); ctx.restore(); }
      else { ctx.fillStyle = C.paper; ctx.fillRect(300, y, 1572, 56); }
      inboxRow(ctx, 300, y, 1572, r, { hl });
      // the query is marked in the project name
      if (value && fSearch > .5 && matchQ(r)) {
        const f = font(600, 15), idx = r.project.toLowerCase().indexOf(value);
        if (idx >= 0) { const x0 = 468 + g.width(r.project.slice(0, idx), f), w = g.width(r.project.slice(idx, idx + value.length), f); ctx.fillStyle = 'rgba(255,176,0,.28)'; ctx.fillRect(x0 - 1, y + 16, w + 2, 24); }
      }
      ctx.restore();
    });
  });
  if (typed2) g.alpha(ease(prog(lt, T_TYPEPICK + .2, T_TYPEPICK + .6)), () => g.pill('Type: Doors & Millwork  ✕', 1872, 196, C.brandInk, C.tint, { align: 'right', size: 12 }));
  // menus
  menu(g, 1652, 178, 220, ['Newest first', 'Oldest first', 'Needs attention first'], lt > T_SORT + .35 ? 2 : -1, ease(prog(lt, T_SORT + .05, T_SORT + .3)) * (1 - prog(lt, T_SORTPICK + .05, T_SORTPICK + .25)));
  menu(g, 1390, 178, 250, ['Millwork', 'Doors', 'Doors & Millwork', 'Unknown'], lt > T_TYPEBTN + .35 ? 2 : -1, ease(prog(lt, T_TYPEBTN + .05, T_TYPEBTN + .3)) * (1 - prog(lt, T_TYPEPICK + .05, T_TYPEPICK + .25)));
}

// ── scene B: Detected by category ──────────────────────────────────────────
const DET = { x: 300, y: 140, w: 1572, h: 880 };
const T_DET = 12.2, T_CHECK = 14.4, T_D0 = 15.9;
const printed = (code, defined) => occurrences(code).filter(o => o.no !== defined);
const fmtPrinted = list => list.length ? list.slice(0, 2).map(o => `${o.no} ×${o.n}`).join('  ·  ') + (list.length > 2 ? `  ·  +${list.length - 2}` : '') : 'Not printed on any sheet';
const TAGS = [
  ...DOORS.slice(0, 2).map(([id, loc, op]) => ({ tag: id, desc: `${loc} · ${op}`, def: 'Door schedule', defNo: 'ID-113' })),
  { tag: 'W-2', desc: 'Wood throughout office', def: 'Finish schedule', defNo: 'ID-100' },
  { tag: 'LQ-1', desc: 'Lacquer @ reception and conference', def: 'Finish schedule', defNo: 'ID-100' },
  { tag: 'ST-1', desc: 'Stone counter @ kitchen, dining', def: 'Finish schedule', defNo: 'ID-100' },
  { tag: 'B-K1', desc: 'Baseboard @ kitchen', def: 'Finish schedule', defNo: 'ID-100' },
  { tag: 'L-K1', desc: 'Kitchen cabinets', def: 'Finish schedule', defNo: 'ID-100' },
  { tag: 'T-CR1', desc: 'Tiles @ conference room, island', def: 'Finish schedule', defNo: 'ID-100' },
].map(r => ({ ...r, printed: printed(r.tag, r.defNo) }));
const DOOR_ROWS = DOORS.slice(0, 9).map(([id, loc, op]) => ({ tag: id, desc: `${loc} · ${op}`, def: 'Door schedule', defNo: 'ID-113', printed: printed(id, 'ID-113') }));

function detRow(g, r, y, { a = 1, warn = 0 } = {}) {
  const ctx = g.ctx; if (a <= 0) return;
  ctx.save(); ctx.globalAlpha *= a;
  if (warn > 0) g.alpha(warn, () => g.box(DET.x + 12, y + 4, DET.w - 24, 52, 6, C.clayT));
  g.pill(r.tag, DET.x + 36, y + 30, C.ink, C.slateT, { mono: true, size: 13, w: 700 });
  g.text(r.desc, DET.x + 190, y + 30, font(500, 15), C.ink2);
  g.text(r.def, DET.x + 700, y + 30, font(500, 14), C.ink2);
  g.text(r.defNo + ' ↗', DET.x + 700 + g.width(r.def + '  ', font(500, 14)), y + 30, font(600, 14), C.brand);
  const none = !r.printed.length;
  g.text(fmtPrinted(r.printed), DET.x + 1000, y + 30, font(none ? 600 : 500, 14, none ? 'body' : 'mono'), none ? C.clay : C.ink);
  g.line(DET.x + 24, y + 60, DET.x + DET.w - 24, y + 60, C.line);
  ctx.restore();
}

function detectedCard(ctx, lt, grow = 1) {
  const g = pen(ctx), st = k => ease(prog(lt, T_DET + k * .1, T_DET + .6 + k * .1));
  g.card(DET.x, DET.y, DET.w, DET.h, 10, { lift: .5 });
  ctx.save(); ctx.globalAlpha *= st(0);
  const f1 = font(700, 21, 'display'); g.text('Detected by category', DET.x + 36, DET.y + 44, f1, C.ink);
  g.text('·  what the drawings print', DET.x + 46 + g.width('Detected by category', f1), DET.y + 45, font(500, 15), C.ink3);
  const q = typed('D0', lt, T_D0 + .15, 6), focus = lt > T_D0 - .1;
  g.input(DET.x + DET.w - 476, DET.y + 22, 440, 44, q, 'Search tag, description, sheet…', { focus, caret: focus && lt < T_D0 + 1.6 && Math.floor(lt * 2.6) % 2 === 0, size: 15, icon: ic(ctx, 'search'), mono: !!q });
  ctx.restore();
  ctx.save(); ctx.globalAlpha *= st(1);
  let px = DET.x + 36;
  [['All', 40], ['Doors & frames', 10], ['Wall finishes & tile', 12], ['Millwork & casework', 6], ['Countertops', 3], ['Glazing', 2]].forEach(([n, c], i) => {
    const on = i === 0 && lt < T_D0 + .6 || i === 1 && lt >= T_D0 + .6;
    px += g.pill(`${n}  ${c}`, px, DET.y + 104, on ? '#fff' : C.ink2, on ? C.brand : C.paper2, { size: 13, h: 32 }) + 10;
  });
  const chk = lt >= T_CHECK;
  g.checkbox(DET.x + DET.w - 262, DET.y + 96, 18, chk ? ease(prog(lt, T_CHECK, T_CHECK + .25)) || 1 : false);
  g.text('Only tags found on drawings', DET.x + DET.w - 234, DET.y + 105, font(500, 14), chk ? C.ink : C.ink2);
  ctx.restore();
  ctx.save(); ctx.globalAlpha *= st(2);
  [['Tag', 36], ['Description', 190], ['Defined on', 700], ['Printed on', 1000]].forEach(([n, x]) => g.label(n, DET.x + x, DET.y + 160, C.ink3, 11));
  g.line(DET.x + 24, DET.y + 176, DET.x + DET.w - 24, DET.y + 176, C.lineS);
  ctx.restore();

  // rows: mixed tags → (checkbox) schedule-only row leaves → (search D0) doors
  const swapQ = ease(prog(lt, T_D0 + .45, T_D0 + 1.0));
  const warn = prog(lt, T_CHECK + .1, T_CHECK + .35) * (1 - prog(lt, T_CHECK + .9, T_CHECK + 1.1));
  const gone = ease(prog(lt, T_CHECK + .8, T_CHECK + 1.4));
  g.clip(DET.x, DET.y + 178, DET.w, DET.h - 190, () => {
    let y = DET.y + 180;
    TAGS.forEach((r, i) => {
      const a = st(3 + i * .5) * (1 - swapQ), sched = !r.printed.length, h = sched ? 62 * (1 - gone) : 62;
      if (a > 0) detRow(g, r, y + swapQ * -30, { a: sched ? a * (1 - gone) : a, warn: sched ? warn : 0 });
      y += h;
    });
    DOOR_ROWS.forEach((r, i) => {
      const a = ease(prog(lt, T_D0 + .6 + i * .07, T_D0 + 1.1 + i * .07));
      if (a > 0) detRow(g, r, DET.y + 180 + i * 62 + (1 - a) * 24, { a });
    });
  });
  if (lt >= T_D0 + 1.0) g.alpha(ease(prog(lt, T_D0 + 1.0, T_D0 + 1.4)), () => g.text('9 tags · all printed on the drawings', DET.x + 36, DET.y + DET.h - 36, font(500, 14), C.ink3));
}

// ── scene C: finish schedule ───────────────────────────────────────────────
const FS = { x: 300, y: 140, w: 1572, h: 880 };
const T_FS = 19.9, T_FLAT = 22.6, T_WAL = 23.5;
const FCOLS = [['Code', 36], ['Description', 160], ['Manufacturer', 600], ['Product', 860], ['Color / finish', 1180], ['Source', 1430]];
const isWalnut = r => r.some(c => c.toLowerCase().includes('walnut'));
function finishCard(ctx, lt, { flat = true } = {}) {
  const g = pen(ctx), x = flat ? FS.x : 0, y = flat ? FS.y : 0;
  if (flat) g.card(x, y, FS.w, FS.h, 10, { lift: .5 });
  else { g.box(0, 0, FS.w, FS.h, 10, C.card, C.line); }
  const f1 = font(700, 21, 'display'); g.text('Finish Schedule', x + 36, y + 44, f1, C.ink);
  g.text('·  Project Material Dictionary', x + 46 + g.width('Finish Schedule', f1), y + 45, font(500, 15), C.ink3);
  const q = typed('walnut', lt, T_WAL + .15, 10), focus = lt > T_WAL - .1;
  g.input(x + FS.w - 476, y + 22, 440, 44, q, 'Search code, manufacturer, color…', { focus, caret: focus && lt < T_WAL + 1.3 && Math.floor(lt * 2.6) % 2 === 0, size: 15, icon: ic(ctx, 'search') });
  FCOLS.forEach(([n, cx]) => g.label(n, x + cx, y + 104, C.ink3, 11));
  g.line(x + 24, y + 120, x + FS.w - 24, y + 120, C.lineS);
  const filt = ease(prog(lt, T_WAL + .8, T_WAL + 1.5));
  let ry = y + 124;
  g.clip(x, y + 122, FS.w, FS.h - 130, () => {
    FINISHES.forEach(r => {
      const hit = isWalnut(r), h = hit ? 50 : 50 * (1 - filt), a = hit ? 1 : 1 - filt;
      if (a > .01) {
        ctx.save(); ctx.globalAlpha *= a;
        if (hit && filt > 0) g.alpha(filt, () => g.box(x + 12, ry + 3, FS.w - 24, 44, 6, C.tint));
        g.pill(r[0], x + 36, ry + 25, C.ink, C.slateT, { mono: true, size: 12.5, w: 700 });
        [r[1], r[2], r[3], r[4]].forEach((c, k) => {
          const cx = x + FCOLS[k + 1][1], f = font(k === 0 ? 600 : 500, 14), idx = c.toLowerCase().indexOf('walnut');
          if (hit && filt > 0 && idx >= 0) { const x0 = cx + g.width(c.slice(0, idx), f), w = g.width(c.slice(idx, idx + 6), f); g.alpha(filt, () => { ctx.fillStyle = 'rgba(255,176,0,.32)'; ctx.fillRect(x0 - 1, ry + 13, w + 2, 24); }); }
          g.text(c, cx, ry + 25, f, k === 0 ? C.ink : C.ink2);
        });
        g.text('ID-100 ↗', x + 1430, ry + 25, font(600, 14), C.brand);
        g.line(x + 24, ry + 49, x + FS.w - 24, ry + 49, C.line);
        ctx.restore();
      }
      ry += h;
    });
  });
  if (filt > 0) g.alpha(ease(prog(lt, T_WAL + 1.4, T_WAL + 1.9)), () => {
    g.text('2 materials · walnut', x + 36, y + FS.h - 36, font(600, 14), C.brandInk);
    g.text('W-2 is printed on 10 sheets — ID-105 ×27 · ID-112 ×20', x + 220, y + FS.h - 36, font(500, 14), C.ink3);
  });
}

// ── camera, cursor ─────────────────────────────────────────────────────────
const CAM = [
  [2.9, [960, 540, 1]], [3.4, [640, 330, 1.45]], [5.0, [640, 330, 1.45]], [5.8, [1000, 500, 1.12]],
  [7.1, [1000, 500, 1.12]], [7.6, [1400, 400, 1.3]], [10.6, [1400, 400, 1.3]], [11.2, [960, 540, 1]],
  [12.8, [960, 540, 1]], [13.6, [1450, 330, 1.45]], [15.2, [1450, 330, 1.45]], [15.8, [1300, 300, 1.35]],
  [16.6, [900, 440, 1.25]], [17.4, [900, 440, 1.25]], [18.6, [1300, 460, 1.25]], [19.4, [1300, 460, 1.25]], [20.2, [960, 540, 1]],
  [22.9, [960, 540, 1]], [23.4, [1500, 330, 1.45]], [24.2, [1500, 330, 1.45]], [25.0, [900, 330, 1.3]], [26.6, [900, 330, 1.3]], [27.3, [960, 540, 1]],
];
const CUR = [
  [2.8, 1400, 900], [3.45, 560, 150], [5.6, 560, 150], [6.3, 796, 150], [6.6, 796, 150], [7.3, 1760, 150], [7.6, 1760, 150],
  [8.1, 1740, 274], [8.6, 1740, 274], [9.3, 1515, 150], [9.6, 1515, 150], [10.0, 1500, 274], [10.5, 1500, 274],
  [11.25, 640, 316], [11.8, 640, 316], [13.7, 1580, 260], [14.25, 1621, 245], [15.0, 1621, 245], [15.8, 1500, 184], [17.0, 1500, 184], [17.6, 1700, 560],
  [19.6, 1700, 560], [23.1, 1500, 184], [24.3, 1500, 184], [25.1, 1300, 520], [26.9, 1300, 520], [27.5, 1750, 1020],
];
const CLICKS = [3.5, 6.4, T_SORT, T_SORTPICK, T_TYPEBTN, T_TYPEPICK, T_OPEN, T_CHECK, T_D0, T_WAL];

function draw(ctx, lt) {
  const g = pen(ctx);
  paper(ctx, { color: C.paper, grid: .55 });
  // opening line on paper, then the app rises into frame
  const rise = inOut(prog(lt, 1.9, 3.0));
  chapter(ctx, 6, 'Search', showing(lt, .2, 2.6, .7, .5));
  headline(ctx, 'Find any request.', 960, 560, showing(lt, .3, 2.5, .9, .45), { size: 84, align: 'center' });
  const end = lt > 27.2;
  if (rise <= 0) return;

  const c = clampCam((o => ({ x: o[0], y: o[1], zoom: o[2] }))(keys(lt, CAM.map(([t, v]) => [t, v]), inOut)));
  const leave = k => easeIn(prog(lt, 27.3 + k * .15, 28.3 + k * .15));
  // 3D rise of the finish schedule (before it settles flat)
  const fsIn = prog(lt, T_FS, T_FLAT);
  ctx.save();
  // the app window rises at the start
  if (rise < 1) {
    const s = lerp(.86, 1, rise), y = lerp(420, 0, rise);
    ctx.translate(960, 540 + y); ctx.scale(s, s); ctx.translate(-960, -540);
    ctx.globalAlpha = ease(prog(lt, 1.9, 2.2));
    ctx.shadowColor = `rgba(20,22,26,${.3 * (1 - rise)})`; ctx.shadowBlur = 80; ctx.shadowOffsetY = 30;
    g.box(0, 0, 1920, 1080, 18 * (1 - rise), C.paper); ctx.shadowColor = 'transparent';
    ctx.beginPath(); ctx.roundRect(0, 0, 1920, 1080, 18 * (1 - rise)); ctx.clip();
  }
  cam(ctx, c, () => {
    // workspace
    const wsA = 1 - ease(prog(lt, 27.9, 29.0));
    g.alpha(wsA, () => { ctx.fillStyle = C.paper; ctx.fillRect(SB_W, 0, 1920 - SB_W, 1080); });

    if (lt < 12.6) {
      const open = ease(prog(lt, T_OPEN + .1, 12.4));
      g.alpha(1 - open, () => inboxScene(ctx, lt));
      // the opened row grows into the next card
      if (open > 0 && open < 1) {
        const r = [lerp(300, DET.x, open), lerp(288, DET.y, open), 1572, lerp(56, DET.h, open)];
        ctx.save(); ctx.globalAlpha *= Math.min(1, open * 3); g.card(...r, lerp(6, 10, open), { lift: .5 * open }); ctx.restore();
      }
    }
    if (lt >= 12.1 && lt < 20.9) {
      const out = inOut(prog(lt, 19.9, 20.8));
      ctx.save(); ctx.globalAlpha *= 1 - out; ctx.translate(-out * 260, 0);
      pageHead(ctx, 300, 66, 'Inbox · Request', 'Office fit-out — 4th floor', 'Northline Builders · 63 sheets');
      detectedCard(ctx, lt);
      ctx.restore();
    }
    if (lt >= T_FLAT - .25) {
      const a = lt < T_FLAT ? prog(lt, T_FLAT - .25, T_FLAT) : 1;
      ctx.save(); ctx.globalAlpha *= a * (1 - leave(1)); ctx.translate(0, leave(1) * 60);
      if (lt >= T_FLAT) pageHead(ctx, 300, 66, 'Inbox · Request', 'Office fit-out — 4th floor', 'Northline Builders · 63 sheets');
      finishCard(ctx, lt);
      ctx.restore();
    }
    const sb = easeIn(prog(lt, 27.9, 28.9));
    if (sb < 1) { ctx.save(); ctx.translate(-sb * (SB_W + 20), 0); sidebar(ctx, { active: 'Inbox' }); ctx.restore(); }

    // cursor
    const ca = prog(lt, 2.8, 3.1) * (1 - prog(lt, 27.0, 27.4)) * (lt > 20.1 && lt < 22.9 ? 1 - prog(lt, 20.1, 20.3) + prog(lt, 22.7, 22.9) : 1);
    if (ca > 0) {
      const pos = pointer(CUR, lt);
      CLICKS.forEach(k => { const p = prog(lt, k, k + .55); if (p > 0 && p < 1) g.ripple(...pointer(CUR, k), p, C.brand, 30); });
      g.alpha(ca, () => g.cursor(pos[0], pos[1], 1.25, pressAt(lt, CLICKS)));
    }
  });
  ctx.restore();

  // the finish schedule rises in 3D, then hands over to the flat card
  if (fsIn > 0 && lt < T_FLAT) {
    const q = inOut(fsIn);
    S.begin(C.paper);
    const surf = S.surface('srch-fs', FS.w, FS.h, s => finishCard(s, lt, { flat: false }), 'v' + Math.floor(lt * 30));
    const D = 540 / Math.tan(15 * Math.PI / 180);
    S.plane('srch-fs', surf, { pos: [FS.x + FS.w / 2 - 960, 540 - (FS.y + FS.h / 2) + lerp(-420, 0, q), lerp(-900, 0, q)], size: [FS.w, FS.h], rot: [lerp(-.95, 0, q), lerp(.32, 0, q), lerp(.06, 0, q)], shadow: 1 - q * .4, opacity: Math.min(1, fsIn * 5) });
    const frame = S.render({ pos: [0, 0, D], look: [0, 0, 0], fov: 30, aperture: lerp(1.4, 0, q), focus: D, maxblur: .008 });
    // stage background is opaque paper: draw it under the sidebar and heading
    ctx.save(); ctx.beginPath(); ctx.rect(SB_W, 0, 1920 - SB_W, 1080); ctx.clip();
    ctx.globalAlpha = lt > T_FLAT - .25 ? 1 - prog(lt, T_FLAT - .25, T_FLAT) : 1;
    // keep the outgoing detected card visible over the stage while it slides away
    ctx.drawImage(frame, 0, 0);
    ctx.restore();
    if (lt < 20.9) {
      const out = inOut(prog(lt, 19.9, 20.8));
      ctx.save(); ctx.beginPath(); ctx.rect(SB_W, 0, 1920 - SB_W, 1080); ctx.clip(); ctx.globalAlpha = 1 - out; ctx.translate(-out * 260, 0); detectedCard(ctx, lt); ctx.restore();
    }
    g.alpha(ease(prog(lt, T_FS + .6, T_FLAT)), () => pageHead(ctx, 300, 66, 'Inbox · Request', 'Office fit-out — 4th floor', 'Northline Builders · 63 sheets'));
    sidebar(ctx, { active: 'Inbox' });
  }

  // captions
  caption(ctx, 'Search every request.', showing(lt, 3.4, 6.3, .6, .45));
  caption(ctx, 'Filter. Sort. Focus.', showing(lt, 7.3, 11.0, .6, .45));
  caption(ctx, 'Every tag, traced to its sheet.', showing(lt, 13.6, 19.4, .6, .45));
  caption(ctx, 'Any material, in seconds.', showing(lt, 23.2, 27.0, .6, .45));
  // closing line on paper
  if (end) headline(ctx, 'Any tag. Any material.\nAny sheet.', 960, 500, showing(lt, 28.2, DUR - .05, .9, .55), { size: 76, align: 'center', accent: 'Any sheet.' });
}

export default {
  name: 'search', dur: DUR, draw,
  mb: lt => (lt > 1.9 && lt < 3.0) || (lt > 11.4 && lt < 12.4) || (lt > 19.9 && lt < 22.6) || (lt > 27.3 && lt < 28.9) ? 6 : 1,
};
