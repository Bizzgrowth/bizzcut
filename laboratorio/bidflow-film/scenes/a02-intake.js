// ACT 2 — INTAKE (≈29.6 s)
// Window-blue from act 1 contracts into a bid-request email → the attachments fly into BidFlow's inbox,
// a new request lands (Pending → Processing) → the camera pushes through the app window → sidebar
// "Upload" → the Upload board: drop two PDFs, fill the project, pick "Millwork + doors", Upload and
// process. Screen-studio zooms follow the cursor. Ends back on paper.
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, keys, lerp, prog, typed } from '../lib/core.js';
import { cam, paper } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { chapter, headline, showing } from '../lib/type.js';
import { appFrame, sidebar, pageHead, inboxHeader, inboxRow, SB_W } from '../lib/app.js';
import { REQ, INBOX, CATEGORIES } from '../lib/data.js';

const DUR = 29.6;
const T_BOARD = 10.7;                       // upload board starts building in

// ── local helpers ──────────────────────────────────────────────────────────
const ic = (ctx, f) => (x, y, s, c) => icon[f](ctx, x, y, s, c);
const rectLerp = (a, b, q) => a.map((v, i) => lerp(v, b[i], q));
function pointer(ks, t) {
  let i = 0;
  while (i < ks.length - 2 && t > ks[i + 1][0]) i++;
  const [t0, x0, y0] = ks[i], [t1, x1, y1] = ks[i + 1], u = inOut(prog(t, t0, t1));
  const arc = Math.sin(u * Math.PI) * Math.min(50, Math.hypot(x1 - x0, y1 - y0) * .07);
  return [lerp(x0, x1, u) + arc * .35, lerp(y0, y1, u) - arc];
}
const pressAt = (t, cs) => Math.max(0, ...cs.map(c => prog(t, c - .07, c) * (1 - prog(t, c + .05, c + .24))));
function ripples(g, t, cs, pos) { cs.forEach(c => { const p = prog(t, c, c + .55); if (p > 0 && p < 1) g.ripple(...pos(c), p, C.brand, 30); }); }
// keep a zoomed camera inside the 1920×1080 page
const clampCam = ({ x, y, zoom }) => { const hw = 960 / zoom, hh = 540 / zoom; return { x: clamp(x, hw, 1920 - hw), y: clamp(y, hh, 1080 - hh), zoom }; };

// caption chip: ink pill, bottom centre, rises in and sinks out
export function caption(ctx, s, p, y = 990) {
  if (p <= 0 || p >= 2) return;
  const a = p <= 1 ? ease(p) : Math.pow(1 - ease(p - 1), 2), g = pen(ctx), f = font(600, 26, 'display');
  const w = g.width(s, f, -.3) + 64;
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * 18);
  ctx.shadowColor = `rgba(20,22,26,${.28 * a})`; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
  g.box(960 - w / 2, y - 31, w, 62, 31, 'rgba(21,24,28,.94)');
  ctx.shadowColor = 'transparent';
  g.text(s, 960, y + 1, f, '#f7f6f3', 'center', -.3);
  ctx.restore();
}
function pdfTile(g, x, y, s = 1) {
  g.box(x, y, 40 * s, 48 * s, 5 * s, C.clayT);
  g.text('PDF', x + 20 * s, y + 25 * s, font(700, 12 * s, 'mono'), C.clay, 'center');
}

// ── the bid-request email (native 900 × 500) ───────────────────────────────
const EM = { w: 900, h: 500 };
function email(ctx, lt) {
  const g = pen(ctx);
  g.label('Inbox · estimating@atlasinteriors.com', 36, 32, C.ink3, 11);
  g.alpha(ease(prog(lt, 1.3, 1.9)), () => {
    g.pill('Connected to BidFlow', EM.w - 28, 32, C.ok, C.okT, { align: 'right', size: 12, dot: true });
  });
  g.line(0, 60, EM.w, 60, C.line);
  g.dot(66, 112, 26, C.tint); g.text('NB', 66, 113, font(700, 17, 'display'), C.brand, 'center');
  g.text('Northline Builders', 108, 102, font(600, 18), C.ink);
  g.text('bids@northlinebuilders.com  ·  8:42 AM', 108, 126, font(500, 14), C.ink3);
  g.text('Bid request — Office fit-out, 4th floor', 40, 186, font(700, 30, 'display'), C.ink, 'left', -.4);
  g.text('Hi team — please send your price for millwork and doors.', 40, 238, font(500, 17), C.ink2);
  g.text('Drawings attached. Bid due Friday, 5:00 PM.', 40, 266, font(500, 17), C.ink2);
  REQ.files.forEach((f, i) => {
    const x = 40 + i * 420, y = 316;
    g.box(x, y, 400, 76, 8, C.paper, C.line);
    pdfTile(g, x + 16, y + 14);
    g.text(f.name, x + 70, y + 30, font(600, 15), C.ink);
    g.text(`${f.sheets} sheets · ${f.mb} MB`, x + 70, y + 54, font(500, 13, 'mono'), C.ink3);
  });
  // BidFlow reads the attachments: a soft blue pass, then a confirmation
  const sweep = prog(lt, 2.2, 3.0);
  if (sweep > 0 && sweep < 1) g.clip(40, 316, 820, 76, () => {
    const x = 40 + sweep * 900, gr = ctx.createLinearGradient(x - 160, 0, x, 0);
    gr.addColorStop(0, 'rgba(27,77,143,0)'); gr.addColorStop(1, 'rgba(27,77,143,.16)');
    ctx.fillStyle = gr; ctx.fillRect(x - 160, 316, 160, 76); g.line(x, 316, x, 392, C.brand, 2);
  });
  g.alpha(ease(prog(lt, 2.9, 3.4)), () => {
    g.pill('Picked up by BidFlow · 63 sheets', 40, 440, C.brand, C.tint, { size: 13, dot: true });
  });
}

// ── BidFlow inbox page (full 1920 × 1080, drawn into the app window too) ───
function inboxPage(ctx, lt, { hl = 0 } = {}) {
  const g = pen(ctx);
  pageHead(ctx, 300, 70, 'Intake · Inbox', `${lt > 6.2 ? 4 : 3} requests need your attention`, 'Updated just now');
  // status tabs
  const tabs = [['All', 12], ['Choose scope', 1], ['Needs review', 2], ['Error', 1], ['Pending', lt > 5.6 && lt < 6.9 ? 2 : 1], ['Processing', lt >= 6.9 ? 1 : 0], ['Done', 6]];
  let tx = 300;
  tabs.forEach(([n, c], i) => {
    const f = font(i === 0 ? 600 : 500, 14), w = g.width(n, f);
    g.text(n, tx, 164, f, i === 0 ? C.ink : C.ink3);
    g.pill(String(c), tx + w + 8, 164, i === 0 ? C.brand : C.ink3, i === 0 ? C.tint : C.paper2, { size: 11, mono: true, h: 20 });
    if (i === 0) { ctx.fillStyle = C.brand; ctx.fillRect(tx, 182, w + 40, 2); }
    tx += w + 70;
  });
  g.line(300, 184, 1872, 184, C.line);
  inboxHeader(ctx, 300, 214, 1572);
  const ins = ease(prog(lt, 5.4, 6.3)), rows = INBOX.slice(1, 13);
  // the new request slides in on top; the others make room
  g.clip(300, 234, 1572, 820, () => {
    rows.forEach((r, i) => inboxRow(ctx, 300, 234 + (i + ins) * 56, 1572, r));
    if (ins > 0) {
      const r = { ...INBOX[0], status: lt >= 6.9 ? 'processing' : 'pending', next: lt >= 6.9 ? 'Reading sheets' : 'Queued' };
      g.alpha(ins, () => inboxRow(ctx, 300, 234 + (ins - 1) * 56, 1572, r, { hl: Math.max(hl, 1 - prog(lt, 7.6, 9)) * .9 }));
      const flash = prog(lt, 6.9, 7.6);
      if (flash > 0 && flash < 1) g.alpha(1 - flash, () => g.box(300, 234, 1572, 56, 6, null, C.brand, 2));
    }
  });
}

// ── upload board (UploadBoard.tsx) ─────────────────────────────────────────
const L = { x: 300, y: 136, w: 940, h: 900 }, R = { x: 1272, w: 600 };
const DZ = [324, 220, 892, 170];
const FIELDS = [
  { label: 'Project name', x: 324, y: 540, w: 892, v: REQ.project, ph: 'Lobby renovation, 4th floor', t0: 17.25, click: 17.1 },
  { label: 'Client company', x: 324, y: 620, w: 436, v: REQ.client, ph: 'Company name', t0: 18.85, click: 18.7 },
  { label: 'Project address', x: 780, y: 620, w: 436, v: REQ.address, ph: 'Street, city', t0: 19.85, click: 19.7 },
];
const PRESETS = ['Millwork + doors', 'Millwork only', 'Doors only', 'All categories'];
const PICK = new Set(['Millwork & casework', 'Countertops', 'Finish carpentry & trim', 'Doors & frames', 'Door hardware']);
const T_PRESET = 22.0, T_GO = 25.0;

function presetLayout(g) {
  let x = 324; return PRESETS.map(p => { const w = g.width(p, font(600, 13)) + 32, o = { p, x, w }; x += w + 10; return o; });
}
function chipLayout(g) {
  const out = []; let x = 324, y = 782;
  CATEGORIES.forEach(c => {
    const w = g.width(c, font(500, 13)) + 46;
    if (x + w > 1216) { x = 324; y += 44; }
    out.push({ c, x, y, w }); x += w + 10;
  });
  return out;
}

function uploadBoard(ctx, lt) {
  const g = pen(ctx), st = k => ease(prog(lt, T_BOARD + k * .12, T_BOARD + .7 + k * .12));
  const rise = (k, fn) => { const q = st(k); if (q <= 0) return; ctx.save(); ctx.globalAlpha *= q; ctx.translate(0, (1 - q) * 26); fn(); ctx.restore(); };

  rise(0, () => pageHead(ctx, 300, 70, 'Intake · Upload', 'Send plans straight to the pipeline', 'No email needed'));
  // main card
  rise(1, () => {
    g.card(L.x, L.y, L.w, L.h, 10, { lift: .5 });
    g.text('Files', 324, 176, font(600, 15), C.ink); ctx.fillStyle = C.brand; ctx.fillRect(324, 196, g.width('Files', font(600, 15)), 2);
    g.text('Drive link', 392, 176, font(500, 15), C.ink3);
    g.line(L.x, 198, L.x + L.w, 198, C.line);
    // drop zone
    const hover = prog(lt, 13.9, 14.25) * (1 - prog(lt, 14.6, 14.9));
    ctx.setLineDash([8, 6]); g.box(...DZ, 10, hover > 0 ? `rgba(230,237,247,${hover})` : C.air, hover > .5 ? C.brand : C.lineS, 1.5); ctx.setLineDash([]);
    g.dot(770, 268, 26, hover > .5 ? C.brand : C.tint); icon.upload(ctx, 770, 268, 26, hover > .5 ? '#fff' : C.brand);
    const f1 = font(600, 18), a = 'Drop plan files here', b = ' · or browse', wa = g.width(a, f1), wb = g.width(b, f1);
    g.text(a, 770 - (wa + wb) / 2, 320, f1, C.ink); g.text(b, 770 - (wa + wb) / 2 + wa, 320, f1, C.brand);
    g.text('DWG, JPEG, JPG, PDF, PNG, XLSX, ZIP · up to 20 files, 100 MB each', 770, 352, font(500, 12.5, 'mono'), C.ink3, 'center');
    // dropped files
    REQ.files.forEach((f, i) => {
      const q = ease(prog(lt, 14.6 + i * .12, 15.1 + i * .12)); if (q <= 0) return;
      const y = 410 + i * 50, up = inOut(prog(lt, 14.8 + i * .2, 15.9 + i * .3));
      g.alpha(q, () => {
        pdfTile(g, 334, y + 4, .7);
        g.text(f.name, 374, y + 21, font(600, 14), C.ink);
        g.text(`${f.sheets} sheets · ${f.mb} MB`, 600, y + 21, font(500, 12.5, 'mono'), C.ink3);
        g.bar(800, y + 18, 320, 6, up, up >= 1 ? C.ok : C.brand);
        if (up >= 1) { g.dot(1172, y + 21, 11, C.okT); g.check(1172, y + 21, 12, C.ok, ease(prog(lt, 15.9 + i * .3, 16.2 + i * .3))); }
        else g.text(`${Math.round(up * 100)}%`, 1182, y + 21, font(600, 12, 'mono'), C.brand, 'center');
      });
    });
    // fields
    FIELDS.forEach(fd => {
      g.label(fd.label, fd.x, fd.y - 16, C.ink3, 11);
      const v = typed(fd.v, lt, fd.t0, 24), focus = lt >= fd.click && lt < fd.t0 + fd.v.length / 24 + .35;
      g.input(fd.x, fd.y, fd.w, 44, v, fd.ph, { focus, caret: focus && Math.floor(lt * 2.6) % 2 === 0, size: 15 });
    });
    // what to extract
    g.text('What to extract', 324, 698, font(600, 16), C.ink);
    g.text(lt >= T_PRESET + .5 ? '5 categories selected' : 'Pick categories or a quick preset', 1216, 698, font(lt >= T_PRESET + .5 ? 600 : 500, 13), lt >= T_PRESET + .5 ? C.brand : C.ink3, 'right');
    const on = lt >= T_PRESET;
    presetLayout(g).forEach(({ p, x, w }, i) => {
      const sel = on && i === 0;
      g.box(x, 718, w, 34, 17, sel ? C.brand : C.card, sel ? C.brand : C.lineS, 1);
      g.text(p, x + w / 2, 735.5, font(600, 13), sel ? '#fff' : C.ink2, 'center');
    });
    chipLayout(g).forEach(({ c, x, y, w }, i) => {
      const q = PICK.has(c) ? ease(prog(lt, T_PRESET + .1 + [...PICK].indexOf(c) * .09, T_PRESET + .45 + [...PICK].indexOf(c) * .09)) : 0;
      g.box(x, y, w, 34, 8, q > 0 ? `rgba(230,237,247,${q})` : C.card, q > .5 ? C.brand : C.line, q > .5 ? 1.5 : 1);
      g.checkbox(x + 12, y + 10, 14, q > 0 ? q : false);
      g.text(c, x + 34, y + 17.5, font(500, 13), q > .5 ? C.brandInk : C.ink2);
    });
  });
  // right column: what gets read
  rise(2, () => {
    g.card(R.x, L.y, R.w, 318, 10, { lift: .5 });
    g.text('What gets read', R.x + 28, 178, font(600, 16), C.ink);
    [['PDF · JPG · PNG', C.ok, C.okT, 'Read', 'Plans, elevations and schedules feed the scope draft.'],
     ['ZIP', C.blue, C.blueT, 'Unzipped', 'The PDFs and images inside are read.'],
     ['DWG · XLSX', C.slate, C.slateT, 'Kept', 'Kept with the request. Export CAD sheets to PDF.']].forEach(([fmt, fg, bg, verb, d], i) => {
      const y = 228 + i * 76;
      const w = g.pill(fmt, R.x + 28, y, fg, bg, { mono: true, size: 11.5 });
      g.text(verb, R.x + 40 + w, y + .5, font(600, 14), C.ink);
      g.text(d, R.x + 28, y + 30, font(500, 13.5), C.ink3);
    });
  });
  // right column: how it works
  const stepNow = lt < T_GO + 1.7 ? 0 : 1;
  rise(3, () => {
    g.card(R.x, 474, R.w, 338, 10, { lift: .5 });
    g.text('How it works', R.x + 28, 514, font(600, 16), C.ink);
    [['Upload', 'Files are checked and stored'], ['Read', 'Each sheet is analysed'], ['Draft', 'Scope of work is generated'], ['Review', 'You confirm in the request']].forEach(([n, d], i) => {
      const y = 568 + i * 62, done = i < stepNow, act = i === stepNow;
      if (i < 3) g.line(R.x + 44, y + 16, R.x + 44, y + 46, done ? C.ok : C.line, 2);
      g.dot(R.x + 44, y, 15, done ? C.ok : act ? C.brand : C.paper2);
      if (done) g.check(R.x + 44, y, 13, '#fff');
      else g.text(String(i + 1), R.x + 44, y + .5, font(700, 13, 'mono'), act ? '#fff' : C.ink3, 'center');
      if (act && stepNow === 1) { const p = (lt * .9) % 1; ctx.save(); ctx.globalAlpha *= 1 - p; g.ring(R.x + 44, y, 15 + p * 12, C.brand, 2); ctx.restore(); }
      g.text(n, R.x + 74, y - 9, font(600, 15), C.ink);
      g.text(d, R.x + 74, y + 13, font(500, 13), C.ink3);
    });
  });
  // primary action
  rise(4, () => {
    const ready = ease(prog(lt, 20.4, 20.9)), press = pressAt(lt, [T_GO]), up = inOut(prog(lt, T_GO + .1, T_GO + 1.6));
    ctx.save(); ctx.globalAlpha *= .45 + .55 * ready;
    g.button(lt >= T_GO + 1.7 ? 'Processing started' : lt >= T_GO ? 'Uploading… 2 of 2' : 'Upload and process', R.x, 836, R.w, 60, { primary: true, size: 17, pressed: press, color: lt >= T_GO + 1.7 ? C.ok : C.brand });
    if (lt >= T_GO && up < 1) g.clip(R.x, 836, R.w, 60, () => { ctx.fillStyle = 'rgba(255,255,255,.16)'; ctx.fillRect(R.x, 836, R.w * up, 60); }, 6);
    ctx.restore();
    g.text(lt >= T_GO + 1.7 ? 'Reading has started — you can close this page.' : '63 sheets · 2 files · Millwork + doors', R.x + R.w / 2, 924, font(500, 13.5), C.ink3, 'center');
  });
}

// ── camera & cursor for the board ──────────────────────────────────────────
const CAM = [
  [T_BOARD, [960, 540, 1]], [12.4, [960, 540, 1]], [13.2, [790, 330, 1.5]], [16.3, [790, 330, 1.5]],
  [17.1, [770, 600, 1.55]], [20.6, [770, 600, 1.55]], [21.4, [770, 840, 1.45]], [23.5, [770, 840, 1.45]],
  [24.4, [1085, 600, 1.15]], [26.8, [1085, 600, 1.15]], [27.6, [960, 540, 1]],
];
const presetX = (() => { const c = document.createElement('canvas').getContext('2d'); return 324 + (pen(c).width(PRESETS[0], font(600, 13)) + 32) / 2; })();
const CUR = [
  [9.2, 1500, 760], [10.25, 118, 175], [12.6, 118, 175], [12.65, 1780, 1060], [14.3, 770, 300], [14.9, 770, 300],
  [16.95, 560, 562], [18.6, 560, 562], [18.65, 540, 642], [19.6, 540, 642], [19.65, 1000, 642], [21.75, 1000, 642],
  [21.9, presetX, 735], [22.25, presetX, 735], [22.9, presetX + 330, 930], [24.5, presetX + 330, 930], [24.9, 1572, 866], [26.6, 1572, 866], [27.4, 1700, 1000],
];
const CLICKS = [10.4, 17.1, 18.7, 19.7, T_PRESET, T_GO];

function draw(ctx, lt) {
  const g = pen(ctx);
  // ── scene A: email → BidFlow inbox (0–9.2) ──
  if (lt < 9.3) {
    paper(ctx, { color: C.paper, grid: .55 });
    const morph = ease(prog(lt, 0, .85));
    const home = [960 - EM.w / 2, 190, EM.w, EM.h];
    // email card: blue fill contracts into it, then it steps aside for the app window
    const side = inOut(prog(lt, 3.3, 4.6)), out = easeIn(prog(lt, 7.9, 8.8));
    const es = lerp(1, .62, side), ecx = lerp(960, 390, side) - out * 500, ecy = lerp(440, 445, side);
    const target = [ecx - EM.w * es / 2, ecy - EM.h * es / 2, EM.w * es, EM.h * es];
    const r = rectLerp([0, 0, 1920, 1080], target, morph);
    ctx.save(); ctx.globalAlpha = 1 - out;
    if (morph < 1) {
      const blue = 1 - ease(prog(lt, .25, .85));
      ctx.shadowColor = `rgba(20,22,26,${.18 * morph})`; ctx.shadowBlur = 50 * morph; ctx.shadowOffsetY = 20 * morph;
      g.box(...r, 16 * morph, '#ffffff'); ctx.shadowColor = 'transparent';
      g.alpha(blue, () => g.box(...r, 16 * morph, C.light));
    } else g.card(...r, 16, { lift: .8 });
    const ca = ease(prog(lt, .55, 1.05));
    if (ca > 0) { ctx.save(); ctx.globalAlpha *= ca; ctx.translate(r[0], r[1]); ctx.scale(r[2] / EM.w, r[2] / EM.w); email(ctx, lt); ctx.restore(); }
    ctx.restore();

    // app window enters from the right, then fills the screen
    const win = ease(prog(lt, 3.6, 4.8)), push = inOut(prog(lt, 8.0, 9.2));
    if (win > 0) {
      const wr = rectLerp([760 + (1 - win) * 260, 150, 1040, 585], [0, 0, 1920, 1080], push), s = wr[2] / 1920;
      ctx.save(); ctx.globalAlpha = Math.min(1, win * 1.4);
      if (push < 1) { ctx.shadowColor = `rgba(20,22,26,${.3 * (1 - push)})`; ctx.shadowBlur = 70; ctx.shadowOffsetY = 26; g.box(...wr, 14 * (1 - push), C.paper); ctx.shadowColor = 'transparent'; }
      g.clip(...wr, () => { ctx.translate(wr[0], wr[1]); ctx.scale(s, s); appFrame(ctx, { active: 'Inbox' }); inboxPage(ctx, lt); }, 14 * (1 - push));
      ctx.restore();
      // the two PDFs travel from the email into the inbox
      REQ.files.forEach((f, i) => {
        const q = inOut(prog(lt, 4.6 + i * .15, 5.7 + i * .15)); if (q <= 0 || q >= 1) return;
        const ax = target[0] + (40 + i * 420 + 36) * es, ay = target[1] + 354 * es, bx = wr[0] + 470 * s, by = wr[1] + 262 * s;
        const x = lerp(ax, bx, q), y = lerp(ay, by, q) - Math.sin(q * Math.PI) * 120;
        ctx.save(); ctx.globalAlpha = Math.sin(q * Math.PI) * .6 + .4; ctx.shadowColor = 'rgba(20,22,26,.25)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 6;
        pdfTile(g, x - 20 * (1 - q * .4), y - 24, 1 - q * .4); ctx.restore();
      });
    }
    chapter(ctx, 1, 'Intake', showing(lt, .9, 8.2, .8, .6));
    headline(ctx, 'Bid requests arrive by email.\nBidFlow picks them up.', 960, 840, showing(lt, 1.1, 8.1, 1.0, .6), { size: 50, align: 'center', accent: 'BidFlow picks them up.', lh: 1.2 });
    return;
  }

  // ── scene B/C: the app, inbox → upload board (9.2–29.6) ──
  const exit = prog(lt, 27.3, 29.2);
  const c = clampCam({ ...(o => ({ x: o[0], y: o[1], zoom: o[2] }))(keys(lt, CAM.map(([t, v]) => [t, v]), inOut)) });
  paper(ctx, { color: C.paper, grid: .55 * ease(exit) });
  cam(ctx, c, () => {
    const swap = lt >= 10.4;
    // workspace paper (drops away at the end)
    const wsA = 1 - ease(prog(lt, 27.9, 29.0));
    g.alpha(wsA, () => { ctx.fillStyle = C.paper; ctx.fillRect(SB_W, 0, 1920 - SB_W, 1080); });
    if (!swap || lt < 11.0) {
      const q = ease(prog(lt, 10.4, 10.9));
      g.alpha(1 - q, () => { ctx.save(); ctx.translate(0, -q * 30); inboxPage(ctx, lt); ctx.restore(); });
    }
    if (lt >= T_BOARD) {
      // the board leaves in a staggered drop at the end
      const leave = k => ease(prog(lt, 27.3 + k * .12, 28.3 + k * .12));
      ctx.save();
      const l0 = leave(0);
      ctx.globalAlpha = 1 - l0; ctx.translate(0, l0 * 60);
      uploadBoard(ctx, lt);
      ctx.restore();
    }
    // sidebar slides away last
    const sb = easeIn(prog(lt, 27.9, 28.9));
    if (sb < 1) { ctx.save(); ctx.translate(-sb * (SB_W + 20), 0); sidebar(ctx, { active: swap ? 'Upload' : 'Inbox' }); ctx.restore(); }

    // files being dragged in from off-screen
    const pos = pointer(CUR, lt);
    if (lt > 12.65 && lt < 14.65) {
      const q = 1 - prog(lt, 14.45, 14.65);
      REQ.files.forEach((f, i) => g.alpha(q, () => {
        const x = pos[0] + 18 + i * 14, y = pos[1] + 14 + i * 12;
        ctx.save(); ctx.shadowColor = 'rgba(20,22,26,.22)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 8;
        g.box(x, y, 230, 54, 8, C.card, C.line); ctx.restore();
        pdfTile(g, x + 10, y + 9, .75);
        g.text(f.name.replace('.pdf', ''), x + 50, y + 22, font(600, 12.5), C.ink);
        g.text(`${f.sheets} sheets`, x + 50, y + 39, font(500, 11, 'mono'), C.ink3);
      }));
      if (lt > 13.2) g.pill('+ 2 files', pos[0] + 22, pos[1] - 16, '#fff', C.brand, { size: 12, mono: true });
    }
    // cursor
    const ca = prog(lt, 9.2, 9.5) * (1 - prog(lt, 26.9, 27.3));
    if (ca > 0) {
      ripples(g, lt, CLICKS, t => pointer(CUR, t));
      g.alpha(ca, () => g.cursor(pos[0], pos[1], 1.25, pressAt(lt, CLICKS)));
    }
  });

  // captions (screen space)
  caption(ctx, 'Or drop the drawings in.', showing(lt, 12.6, 16.6, .6, .45));
  caption(ctx, 'Name it once.', showing(lt, 17.0, 20.7, .6, .45));
  caption(ctx, 'Choose what to extract.', showing(lt, 21.1, 24.3, .6, .45));
  caption(ctx, 'One click. Reading starts.', showing(lt, 24.6, 27.4, .6, .45));
}

export default {
  name: 'intake', dur: DUR, draw,
  mb: lt => (lt > 8.0 && lt < 9.2) || (lt > 12.4 && lt < 13.2) || (lt > 27.3 && lt < 28.9) ? 6 : 1,
};
