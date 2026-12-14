// ACT 3 — READING THE DRAWINGS (≈56 s)
// A  0.0–9.8   live processing: progress card (Step k of 10) beside the sheet being read; camera pushes into the sheet
// B  9.8–22.4  3D scanner over real ID-104: the beam crosses the sheet, real words get boxed, material tags fly into a list
// C 22.4–34.4  classification: 63 real sheets stream through a reader gate into PLAN / ELEV / SCHED stacks; dive into ID-103
// D 34.4–45.4  zones: rooms on real ID-103 light up one by one, the zone list builds
// E 45.4–56.0  extraction: lines leave the plan and land in the Scope of Work → "SOW ready" → back to paper
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, keys, lerp, prog, hash, soft, drift, countTo } from '../lib/core.js';
import { paper, cam, W, H } from '../lib/flat.js';
import { pen, icon } from '../lib/ui.js';
import { headline, showing, chapter } from '../lib/type.js';
import { ALL, sheet, img, drawReal, place, words } from '../lib/real.js';
import { STEPS, VERIFY, ROOMS, SOW, FINISHES, REQ } from '../lib/data.js';
import { scopeItem } from '../lib/app.js';
import * as S from '../lib/stage.js';

const DUR = 56;
const TB = [0, 9.8, 22.4, 34.4, 45.4, 56];        // segment boundaries
const S104 = sheet('ID-104'), S103 = sheet('ID-103');
const SWW = 1296, SWH = 864;                     // sheet plane in world units (0.5 per pt)
const toW = (px, py) => [px * .5 - SWW / 2, SWH / 2 - py * .5, 0];
const TAN = Math.tan(15 * Math.PI / 180);
const frontal = (worldW, screenW, fov = 30) => worldW * H / (2 * Math.tan(fov / 2 * Math.PI / 180) * screenW);

// ── shared bits ────────────────────────────────────────────────────────────
function veil(ctx, x, y, r, a) {
  if (a <= 0) return;
  const g = ctx.createRadialGradient(x, y, 30, x, y, r);
  g.addColorStop(0, `rgba(243,241,236,${.94 * a})`); g.addColorStop(.55, `rgba(243,241,236,${.65 * a})`); g.addColorStop(1, 'rgba(243,241,236,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function line(ctx, s, a, b, lt, opts = {}, withVeil = true) {
  const p = showing(lt, a, b);
  if (p <= 0 || p >= 2) return;
  if (withVeil) veil(ctx, 360, 960, 820, Math.min(1, p < 1 ? p * 1.5 : 2 - p));
  headline(ctx, s, 128, 975, p, { size: 60, ...opts });
}
const TAG = /^(LQ|W|P|MP|G|M|T|ST|WF)-\d$/;
const finishDesc = code => (FINISHES.find(f => f[0] === code) ?? [code, { 'MP-2': 'Metal profile baseboard', 'WF-1': 'Wall finish' }[code] ?? 'Finish'])[1];
const short = (s, n) => s.length > n ? s.slice(0, n - 1) + '…' : s;

// ── A · live processing ────────────────────────────────────────────────────
const PCARD = { x: 168, y: 196, w: 780, h: 690 };
const VCARD = { x: 988, y: 196, w: 764, h: 690 };
// sheet inside the analysis card
const VS = { x: VCARD.x + 22, y: VCARD.y + 88, w: VCARD.w - 44 };
const A_PUSH = [7.4, 9.8];
const B_D0 = frontal(SWW, 1840);

function progressCard(ctx, lt, x, y, w) {
  const g = pen(ctx);
  g.card(x, y, w, PCARD.h, 10);
  // header: request + live status
  g.label('Request · ' + REQ.received, x + 32, y + 40, C.ink3, 12);
  g.text(REQ.project, x + 32, y + 78, font(700, 26, 'display'), C.ink, 'left', -.3);
  g.status('processing', x + w - 30, y + 42, { align: 'right', size: 12 });
  g.line(x + 32, y + 112, x + w - 32, y + 112, C.line);
  // proc-head: Step k of 10 · label   done / total
  const step = lt < 2.4 ? 1 : 2, done = Math.min(63, 8 + Math.floor(Math.max(0, lt - 2.4) * 2.1));
  g.text(`Step ${step + 1} of 10`, x + 32, y + 148, font(600, 14, 'mono'), C.brand);
  g.text(STEPS[step], x + 32 + g.width(`Step ${step + 1} of 10`, font(600, 14, 'mono')) + 12, y + 148, font(600, 17), C.ink);
  if (step === 2) g.text(`${done} / 63`, x + w - 32, y + 148, font(600, 14, 'mono'), C.ink2, 'right');
  g.bar(x + 32, y + 170, w - 64, 6, step === 2 ? done / 63 : clamp((lt - .4) / 2), C.brand);
  const el = 134 + Math.floor(lt * 6);
  g.text(`${Math.floor(el / 60)}m ${String(el % 60).padStart(2, '0')}s elapsed  ·  about ${step === 2 ? 3 : 1}m left in this step`, x + 32, y + 198, font(500, 13), C.ink3);
  // the ten phases
  STEPS.forEach((s, i) => {
    const yy = y + 246 + i * 36, state = i < step ? 'done' : i === step ? 'run' : 'todo';
    const justDone = i === 1 ? prog(lt, 2.0, 2.4) : 1;
    if (state === 'done' || (i === 1 && lt >= 2.0)) { g.dot(x + 44, yy, 10, C.okT); g.check(x + 44, yy, 11, C.ok, justDone); }
    else if (state === 'run') { g.ring(x + 44, yy, 8, C.track, 2.5); g.ring(x + 44, yy, 8, C.brand, 2.5, lt * 5, .28); }
    else g.ring(x + 44, yy, 7, C.lineS, 1.5);
    g.text(s, x + 68, yy + .5, font(state === 'run' ? 600 : 500, 15), state === 'todo' ? C.ink4 : C.ink);
    if (state === 'run') g.text('in progress', x + w - 32, yy, font(500, 12, 'mono'), C.brand, 'right');
  });
  // So far: …
  const k = clamp(lt / 9.8) * .22;
  g.line(x + 32, y + PCARD.h - 62, x + w - 32, y + PCARD.h - 62, C.line);
  g.text(`So far: ${Math.round(VERIFY.lines * k)} line items · ${Math.round(VERIFY.doors * k)} doors · ${Math.round(VERIFY.codes * k * 1.8)} material codes`, x + 32, y + PCARD.h - 32, font(500, 14), C.ink2);
}
// AnalysisView: the sheet being read with its sweep
function analysisCard(ctx, lt, chrome = 1) {
  const g = pen(ctx), { x, y, w, h } = VCARD;
  g.alpha(chrome, () => {
    g.card(x, y, w, h, 10);
    g.label('Reading', x + 24, y + 34, C.brand, 12);
    g.text('Checking on the drawings', x + w - 24, y + 34, font(600, 12, 'mono'), C.ink4, 'right', 1.4);
    g.dot(x + 112, y + 34, 4, C.brand);
    g.line(x + 22, y + 62, x + w - 22, y + 62, C.line);
  });
  drawReal(ctx, S104, VS.x, VS.y, VS.w);
  const sh = VS.w * S104.pt[1] / S104.pt[0];
  ctx.save(); ctx.strokeStyle = C.line; ctx.lineWidth = 1; ctx.strokeRect(VS.x, VS.y, VS.w, sh); ctx.restore();
  // sweep (AnalysisView .anv-scan)
  const sx = VS.x + VS.w * ((lt * .23 + .1) % 1);
  const gr = ctx.createLinearGradient(sx - 120, 0, sx, 0);
  gr.addColorStop(0, 'rgba(28,148,210,0)'); gr.addColorStop(1, 'rgba(28,148,210,.26)');
  ctx.fillStyle = gr; ctx.fillRect(Math.max(VS.x, sx - 120), VS.y, Math.min(120, sx - VS.x), sh);
  ctx.fillStyle = 'rgba(28,148,210,.85)'; ctx.fillRect(sx - 1, VS.y, 2, sh);
  g.alpha(chrome, () => {
    g.dot(x + 30, y + h - 34, 4, C.brand);
    g.text('Reading sheet ', x + 44, y + h - 34, font(500, 14), C.ink2);
    g.text('ID-104', x + 44 + g.width('Reading sheet ', font(500, 14)), y + h - 34, font(600, 14, 'mono'), C.ink);
    g.text('OFFICE ELEVATIONS', x + w - 24, y + h - 34, font(500, 12, 'mono'), C.ink3, 'right', 1.2);
  });
}
function segA(ctx, lt) {
  paper(ctx, { grid: .5 });
  const push = inOut(prog(lt, ...A_PUSH));
  // target: the sheet fills 1840 px, centred (matches B's first 3D frame)
  const sh = VS.w * S104.pt[1] / S104.pt[0], scx = VS.x + VS.w / 2, scy = VS.y + sh / 2;
  const z0 = 1 + ease(prog(lt, 0, 7.4)) * .035, z1 = 1840 / VS.w;
  const zoom = Math.exp(lerp(Math.log(z0), Math.log(z1), push));
  const cx = lerp(960 + drift(lt, .3, 6, 1), scx, push), cy = lerp(540 + drift(lt, .3, 4, 2), scy, push);
  cam(ctx, { x: cx, y: cy, zoom }, () => {
    const pIn = ease(prog(lt, .3, 1.3)), vIn = ease(prog(lt, .6, 1.6));
    pen(ctx).alpha(pIn * (1 - push), () => progressCard(ctx, lt, PCARD.x, PCARD.y + (1 - pIn) * 40, PCARD.w));
    pen(ctx).alpha(vIn, () => { ctx.save(); ctx.translate(0, (1 - vIn) * 40); analysisCard(ctx, lt, 1 - push); ctx.restore(); });
  });
  if (push < .05) line(ctx, 'Processing starts on its own.', 1.6, 7.0, lt, {}, false);
}

// ── B · the scanner ────────────────────────────────────────────────────────
const B_SCAN = [1.4, 10.4];                       // beam crossing (local to B)
const BEAM_PT = bl => lerp(30, 2300, soft(prog(bl, ...B_SCAN)));
const W104 = S104.words.map(([text, x0, y0, x1, y1]) => ({ text, x0, y0, x1, y1, tag: TAG.test(text) }));
// codes in the order the beam meets them
const CODES = (() => {
  const m = new Map();
  W104.filter(w => w.tag).forEach(w => { const o = m.get(w.text); if (!o || w.x0 < o.x0) m.set(w.text, { code: w.text, x0: w.x0, y0: w.y0, x1: w.x1, y1: w.y1 }); });
  return [...m.values()].sort((a, b) => a.x0 - b.x0).map((c, i) => ({ ...c, i, n: W104.filter(w => w.text === c.code).length, tb: lerp(B_SCAN[0], B_SCAN[1], invSoft((c.x0 - 30) / 2270)) }));
})();
function invSoft(y) { // inverse of soft() by bisection, for timing when the beam reaches x
  let a = 0, b = 1; for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (soft(m) < y) a = m; else b = m; } return (a + b) / 2;
}
const PANEL = { x: 1452, y: 168, w: 410, row: 54 };
const CAM_B = bl => {
  const bx = BEAM_PT(clamp(bl, 1.4, 10.4)) * .5 - SWW / 2;
  const K = [
    [0, [0, 0, B_D0, 0, 0, 0, 30, 0, 0]],
    [1.8, [-560, -560, 600, -380, 40, 0, 33, .03, 2.2]],
    [10.2, [400, -600, 640, 520, 50, 0, 33, -.02, 2.2]],
    [12.6, [0, -1500, 1650, 0, -60, 0, 32, 0, .4]],
  ];
  const v = keys(bl, K, inOut);
  // during the crossing the look point follows the beam
  const follow = prog(bl, 1.2, 2.2) * (1 - prog(bl, 9.8, 11.2));
  v[3] = lerp(v[3], bx + 90, follow); v[0] = lerp(v[0], bx - 200, follow);
  return { pos: v.slice(0, 3), look: v.slice(3, 6), fov: v[6], roll: v[7], aperture: v[8] };
};
function drawOverlay(g2, w, h, bl) {
  const k = w / S104.pt[0], beam = BEAM_PT(bl);
  if (bl < B_SCAN[0] - .1 || bl > 11.2) return;
  const fade = 1 - prog(bl, 10.4, 11.2);
  g2.globalAlpha = fade;
  // band behind the beam
  const bx = beam * k, grd = g2.createLinearGradient(bx - 260, 0, bx, 0);
  grd.addColorStop(0, 'rgba(28,148,210,0)'); grd.addColorStop(1, 'rgba(28,148,210,.24)');
  g2.fillStyle = grd; g2.fillRect(bx - 260, 0, 260, h);
  g2.fillStyle = 'rgba(28,148,210,.9)'; g2.fillRect(bx - 2, 0, 4, h);
  // words the beam has passed
  for (const wd of W104) {
    if (wd.x0 > beam) continue;
    const age = (beam - wd.x0) / 260, a = wd.tag ? 1 : Math.max(.22, 1 - age * .8);
    const x = wd.x0 * k - 2, y = wd.y0 * k - 2, ww = (wd.x1 - wd.x0) * k + 4, hh = (wd.y1 - wd.y0) * k + 4;
    if (wd.tag) { g2.fillStyle = `rgba(255,176,0,${.22 * fade})`; g2.fillRect(x - 2, y - 2, ww + 4, hh + 4); g2.strokeStyle = `rgba(230,140,0,${.95 * fade})`; g2.lineWidth = 2.2; g2.strokeRect(x - 2, y - 2, ww + 4, hh + 4); }
    else { g2.strokeStyle = `rgba(28,148,210,${.75 * a * fade})`; g2.lineWidth = 1.3; g2.strokeRect(x, y, ww, hh); }
  }
}
function codesPanel(ctx, bl) {
  const g = pen(ctx), inP = ease(prog(bl, 1.8, 2.7)), out = easeIn(prog(bl, 10.4, 11.3));
  if (inP <= 0 || out >= 1) return;
  const x = PANEL.x + (1 - inP) * 480 + out * 520, y = PANEL.y, h = 96 + CODES.length * PANEL.row;
  g.card(x, y, PANEL.w, h, 10);
  g.label('Material codes', x + 26, y + 36, C.brand, 12);
  g.text('ID-104', x + PANEL.w - 26, y + 36, font(600, 13, 'mono'), C.ink3, 'right');
  const found = CODES.filter(c => bl >= c.tb + .85).length;
  g.text(`${found}`, x + 26, y + 70, font(700, 22, 'display'), C.ink); g.text('found on this sheet', x + 26 + g.width(`${found}`, font(700, 22, 'display')) + 8, y + 71, font(500, 14), C.ink3);
  g.line(x + 22, y + 92, x + PANEL.w - 22, y + 92, C.line);
  const beam = BEAM_PT(bl);
  CODES.forEach((c, i) => {
    const a = prog(bl, c.tb + .75, c.tb + 1.0);
    if (a <= 0) return;
    const ry = y + 92 + PANEL.row * (i + .5);
    g.alpha(a, () => {
      g.pill(c.code, x + 24, ry, C.amber, C.amberT, { mono: true, size: 12 });
      g.text(short(finishDesc(c.code), 26), x + 104, ry, font(500, 14), C.ink2);
      const n = W104.filter(w => w.text === c.code && w.x0 <= beam).length;
      g.text(`×${n}`, x + PANEL.w - 26, ry, font(600, 14, 'mono'), C.ink, 'right');
    });
    if (i < CODES.length - 1) g.alpha(a, () => g.line(x + 22, ry + PANEL.row / 2, x + PANEL.w - 22, ry + PANEL.row / 2, C.line));
  });
}
function segB3D(bl) {
  // the sheet; at the end it shrinks into a thumbnail at the reader gate (C's first frame)
  const shrink = inOut(prog(bl, 10.8, 12.6));
  const size = [lerp(SWW, 330, shrink), lerp(SWH, 220, shrink)];
  const pos = [0, lerp(0, -330, shrink), lerp(0, 2, shrink)];
  S.plane('r3-104', img(S104.hi) ?? img(S104.img), { pos, size, shadow: lerp(.8, .6, shrink) });
  if (bl < 11.3) {
    const ov = S.surface('r3-ov', 2048, 1365, (g2, w, h) => drawOverlay(g2, w, h, bl));
    S.plane('r3-ov', ov, { pos: [0, 0, .8], size: [SWW, SWH], blend: true, order: 2 });
  }
}
function segBOverlay(ctx, bl) {
  const g = pen(ctx), beam = BEAM_PT(bl);
  // chips pinned to their word, then flying into the list
  CODES.forEach((c, i) => {
    const p = prog(bl, c.tb, c.tb + .95);
    if (p <= 0 || p >= 1) return;
    const [sx, sy] = S.project(toW((c.x0 + c.x1) / 2, (c.y0 + c.y1) / 2));
    const inP = ease(prog(bl, PANEL.x ? 1.8 : 0, 2.7));
    const tx = PANEL.x + (1 - inP) * 480 + 24 + 30, ty = PANEL.y + 92 + PANEL.row * (i + .5);
    const q = inOut(prog(p, .25, 1)), pop = ease(prog(p, 0, .25));
    const x = lerp(sx, tx, q), y = lerp(sy, ty, q) - Math.sin(q * Math.PI) * 60;
    g.at(x, y, () => g.pill(c.code, 0, 0, '#fff', C.hitNow, { mono: true, size: 13, align: 'center' }), { s: .6 + .4 * pop });
  });
  codesPanel(ctx, bl);
  // live label
  const la = prog(bl, 1.6, 2.2) * (1 - prog(bl, 10.4, 11));
  g.alpha(la, () => {
    const sheetN = 5 + Math.floor(prog(bl, 1.6, 10.4) * 3);
    g.box(64, 88, 352, 40, 20, 'rgba(255,255,255,.92)', C.line);
    g.dot(88, 108, 5, C.brand); g.alpha(.35 + .35 * Math.sin(bl * 6), () => g.dot(88, 108, 10, C.light));
    g.text('Reading sheet', 104, 108.5, font(500, 15), C.ink2);
    g.text('ID-104', 210, 108.5, font(600, 15, 'mono'), C.ink);
    g.text(`· ${sheetN} of 63`, 276, 108.5, font(500, 14, 'mono'), C.ink3);
  });
  line(ctx, 'It reads every sheet.', 2.6, 6.4, bl);
  line(ctx, 'Every word. Every tag.', 6.6, 10.4, bl);
}

// ── C · classification ─────────────────────────────────────────────────────
const COLS = { PLAN: -700, ELEV: 0, SCHED: 700 };
const COLY = 250, GATE = [0, -330], TW3 = 330, TH3 = 220;
const STREAM = (() => {
  const rest = ALL.filter(s => s.no !== 'ID-104' && s.no !== 'ID-103');
  // a deterministic shuffle so classes interleave
  const sh = rest.map((s, i) => ({ s, k: hash(i * 9.13 + 4) })).sort((a, b) => a.k - b.k).map(o => o.s);
  const list = [ALL.find(s => s.no === 'ID-104'), ...sh, ALL.find(s => s.no === 'ID-103')];
  const count = { PLAN: 0, ELEV: 0, SCHED: 0 };
  return list.map((s, i) => {
    const e = i === 0 ? -1 : .3 + (i - 1) * .125, g = i === 0 ? 0 : e + .9, l = g + .8, k = count[s.cls]++;
    const last = i === list.length - 1;
    return { s, i, e, g, l, k, cls: s.cls, end: [COLS[s.cls] + (last ? 0 : (hash(i * 3.3) - .5) * 34), COLY + (last ? 0 : (hash(i * 5.1) - .5) * 26), 1 + k * 1.1], rot: last ? 0 : (hash(i * 7.7) - .5) * .09 };
  });
})();
const LAST = STREAM[STREAM.length - 1];
const D_DIST = frontal(330, 1700);
const C_DIVE = [9.9, 12.0];
const CAM_C = cl => {
  const K = [
    [0, [0, -1500, 1650, 0, -60, 0, 32, 0, .4]],
    [3.0, [-150, -1080, 1520, 0, -10, 0, 30, .012, .35]],
    [9.9, [150, -1020, 1440, -60, 30, 0, 30, -.01, .35]],
    [12.0, [LAST.end[0], LAST.end[1], LAST.end[2] + D_DIST, LAST.end[0], LAST.end[1], LAST.end[2], 30, 0, 0]],
  ];
  const v = keys(cl, K, inOut);
  return { pos: v.slice(0, 3), look: v.slice(3, 6), fov: v[6], roll: v[7], aperture: v[8] };
};
function sheetPos(o, cl) {
  if (cl < o.e) return null;
  if (cl < o.g) { const q = prog(cl, o.e, o.g); return { pos: [lerp(1500, GATE[0], q), GATE[1], 2], rot: 0 }; }
  const q = inOut(prog(cl, o.g, o.l));
  return { pos: [lerp(GATE[0], o.end[0], q), lerp(GATE[1], o.end[1], q), lerp(2, o.end[2], q) + Math.sin(q * Math.PI) * 110], rot: lerp(0, o.rot, q) };
}
function segC3D(cl) {
  STREAM.forEach(o => {
    const p = sheetPos(o, cl);
    if (!p) return;
    const hiRes = o === LAST && cl > C_DIVE[0];
    const map = o.i === 0 ? (cl < .3 ? img(S104.img) : img(o.s.thumb)) : hiRes ? img(o.s.img) : img(o.s.thumb);
    S.plane('r3-st' + o.i, map, { pos: p.pos, size: [TW3, TH3], rot: [0, 0, p.rot], shadow: .55, order: o.k });
  });
  // trays that hold each stack
  Object.entries(COLS).forEach(([cls, x]) => {
    const col = cls === 'PLAN' ? C.brand : cls === 'ELEV' ? C.ok : C.violet;
    const tray = S.surface('r3-tray' + cls, 520, 380, (g2, w, h) => {
      g2.fillStyle = 'rgba(255,255,255,.55)'; g2.beginPath(); g2.roundRect(4, 4, w - 8, h - 8, 22); g2.fill();
      g2.setLineDash([14, 10]); g2.strokeStyle = col; g2.globalAlpha = .55; g2.lineWidth = 3; g2.stroke();
    }, 'tray');
    S.plane('r3-tray' + cls, tray, { pos: [x, COLY, -.5], size: [430, 314], opacity: ease(prog(cl, .2, 1.2)) * (1 - prog(cl, 9.9, 10.6)), order: -5, blend: true });
  });
  // reader gate
  const gate = S.surface('r3-gate', 64, 512, (g2, w, h) => {
    const gr = g2.createLinearGradient(0, 0, w, 0);
    gr.addColorStop(0, 'rgba(28,148,210,0)'); gr.addColorStop(.5, 'rgba(28,148,210,.9)'); gr.addColorStop(1, 'rgba(28,148,210,0)');
    g2.fillStyle = gr; g2.fillRect(0, 0, w, h);
  }, 'g');
  const ga = 1 - prog(cl, 9.2, 10);
  S.plane('r3-gate', gate, { pos: [GATE[0], GATE[1], 40], size: [22, 330], opacity: ga, order: 100, blend: true });
  S.plane('r3-gatehalo', gate, { pos: [GATE[0], GATE[1], 39], size: [140, 330], opacity: .25 * ga, order: 99, blend: true });
}
function segCOverlay(ctx, cl) {
  const g = pen(ctx);
  const fade = 1 - prog(cl, 9.6, 10.4);
  // counters over the stacks
  Object.entries(COLS).forEach(([cls, x]) => {
    const n = STREAM.filter(o => o.cls === cls && cl >= o.l).length;
    const [sx, sy] = S.project([x, COLY + 215, 0]);
    const col = cls === 'PLAN' ? C.brand : cls === 'ELEV' ? C.ok : C.violet;
    g.alpha(fade * ease(prog(cl, .4, 1.2)), () => {
      g.pill(cls, sx, sy - 34, '#fff', col, { mono: true, size: 13, align: 'center' });
      g.text(String(n), sx, sy + 12, font(700, 46, 'display'), C.ink, 'center');
    });
  });
  // the class each sheet gets as it passes the gate
  STREAM.forEach(o => {
    const p = prog(cl, o.g - .05, o.g + .6);
    if (p <= 0 || p >= 1) return;
    const pos = sheetPos(o, cl); if (!pos) return;
    const [sx, sy] = S.project([pos.pos[0], pos.pos[1] + 125, pos.pos[2]]);
    const col = o.cls === 'PLAN' ? C.brand : o.cls === 'ELEV' ? C.ok : C.violet;
    g.alpha(fade * Math.sin(p * Math.PI) * 1.4, () => g.pill(o.cls, sx, sy, '#fff', col, { mono: true, size: 11, align: 'center' }));
  });
  const [gx, gy] = S.project([GATE[0], GATE[1] - 200, 0]);
  g.alpha(fade * ease(prog(cl, .3, 1)), () => g.label('Classifying', gx, gy, C.brand, 12, 'center'));
  line(ctx, 'Knows a plan from an elevation.', 1.4, 8.8, cl);
}

// ── D · zones ──────────────────────────────────────────────────────────────
const D_A0 = { x: 110, y: 540 - 1700 * 1728 / 2592 / 2, w: 1700 };
const D_A1 = { x: 30, y: 80, w: 1390 };
const E_A = { x: 24, y: 168, w: 1000 };
const ZORDER = ['CONFERENCE ROOM', 'KITCHEN', 'PRINCIPAL OFFICE', 'OPEN DESK AREA', 'OFFICE', 'SERVER', 'WC', 'STAIRS'];
const LIT = (() => {
  const rooms = ROOMS.map((r, i) => ({ ...r, i, grp: ZORDER.findIndex(z => r.name === z || (z === 'OFFICE' && /^OFFICE \d/.test(r.name))) }));
  rooms.sort((a, b) => a.grp - b.grp || a.c[0] - b.c[0]);
  return rooms.map((r, k) => ({ ...r, t: 2.3 + k * .3 }));
})();
const ENTRANCE = words(S103, 'ENTRANCE')[0];
const ZONES = [
  { name: 'Entrance', rooms: [], t: 1.9 },
  ...ZORDER.map(z => {
    const rs = LIT.filter(r => r.name === z || (z === 'OFFICE' && /^OFFICE \d/.test(r.name)));
    const nm = { 'CONFERENCE ROOM': 'Conference room', KITCHEN: 'Kitchen', 'PRINCIPAL OFFICE': 'Principal offices', 'OPEN DESK AREA': 'Open desk area', OFFICE: 'Offices 1–7', SERVER: 'Server', WC: 'WC', STAIRS: 'Stairs' }[z];
    return { name: nm, rooms: rs, t: Math.min(...rs.map(r => r.t)) };
  }),
];
function sheetPlacement(dl) {
  // A0 (matches the 3D dive) → A1 (zones layout) → E_A (beside the Scope of Work)
  const q = inOut(prog(dl, .2, 1.7)), r = inOut(prog(dl, 8.8, 11.0));
  const a = { x: lerp(D_A0.x, D_A1.x, q), y: lerp(D_A0.y, D_A1.y, q), w: lerp(D_A0.w, D_A1.w, q) };
  return { x: lerp(a.x, E_A.x, r), y: lerp(a.y, E_A.y, r), w: lerp(a.w, E_A.w, r) };
}
function roomsOn(ctx, P, dl, { labels = 1, dim = 1, pulse = null } = {}) {
  const g = pen(ctx);
  LIT.forEach(r => {
    const a = ease(prog(dl, r.t, r.t + .55)) * dim;
    if (a <= 0) return;
    const pul = pulse ? pulse(r) : 0;
    ctx.save(); ctx.beginPath(); r.pts.forEach(([x, y], i) => ctx[i ? 'lineTo' : 'moveTo'](...P.p(x, y))); ctx.closePath();
    ctx.globalAlpha *= a; ctx.fillStyle = `rgba(0,158,115,${.16 + .14 * pul})`; ctx.fill();
    ctx.strokeStyle = C.room; ctx.lineWidth = 2 + pul * 1.5; ctx.stroke(); ctx.restore();
    if (labels > 0 && r.sf >= 150) {
      const [cx, cy] = P.p(...r.c), la = a * labels * ease(prog(dl, r.t + .2, r.t + .7));
      g.alpha(la, () => {
        const nm = r.name.replace('PRINCIPAL ', 'PRINC. '), f = font(700, 11.5, 'mono'), w1 = g.width(nm, f) + 18, w2 = g.width(`${r.sf} SF`, font(600, 12, 'mono')) + 16;
        g.box(cx - (w1 + w2) / 2, cy - 13, w1 + w2, 26, 13, 'rgba(255,255,255,.95)', C.room, 1.2);
        g.text(nm, cx - (w1 + w2) / 2 + 9, cy + .5, f, C.room, 'left', .6);
        g.box(cx - (w1 + w2) / 2 + w1, cy - 13, w2, 26, [0, 13, 13, 0], C.room);
        g.text(`${r.sf} SF`, cx - (w1 + w2) / 2 + w1 + 8, cy + .5, font(600, 12, 'mono'), '#fff');
      });
    }
  });
  // entrance (an open area, no walls): a soft ring on its printed name
  const ea = ease(prog(dl, 1.9, 2.5)) * dim;
  if (ea > 0 && ENTRANCE) {
    const [ex, ey] = P.p(...ENTRANCE.c);
    ctx.save(); ctx.globalAlpha *= ea; ctx.setLineDash([6, 5]); ctx.strokeStyle = C.room; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.ellipse(ex, ey, 120 * P.k * 1.6, 70 * P.k * 1.6, 0, 0, Math.PI * 2); ctx.stroke(); ctx.restore();
    if (labels > 0) g.alpha(ea * labels, () => g.pill('ENTRANCE', ex, ey - 64 * P.k * 1.6 - 4, '#fff', C.room, { mono: true, size: 11, align: 'center' }));
  }
}
const ZP = { x: 1470, y: 140, w: 392 };
function zonePanel(ctx, dl, out = 0) {
  const g = pen(ctx), inP = ease(prog(dl, 1.0, 1.9));
  if (inP <= 0 || out >= 1) return;
  const x = ZP.x + (1 - inP) * 440 + easeIn(out) * 500, y = ZP.y, h = 120 + ZONES.length * 62;
  g.alpha(1 - out, () => {
    g.card(x, y, ZP.w, h, 10);
    g.label('Zones · 4th floor', x + 26, y + 36, C.room, 12);
    const n = ZONES.filter(z => dl >= z.t + .3).length;
    g.text(String(n), x + 26, y + 78, font(700, 34, 'display'), C.ink);
    g.text('zones found', x + 30 + g.width(String(n), font(700, 34, 'display')) + 6, y + 82, font(500, 15), C.ink3);
    g.line(x + 22, y + 108, x + ZP.w - 22, y + 108, C.line);
    ZONES.forEach((z, i) => {
      const a = ease(prog(dl, z.t + .2, z.t + .6)); if (a <= 0) return;
      const ry = y + 108 + 62 * (i + .5);
      g.alpha(a, () => {
        ctx.save(); ctx.translate((1 - a) * 18, 0);
        g.box(x + 24, ry - 7, 14, 14, 3, C.room);
        g.text(z.name, x + 50, ry - 7, font(600, 16), C.ink);
        const sf = z.rooms.reduce((s, r) => s + r.sf, 0);
        g.text(z.rooms.length > 1 ? `${z.rooms.length} rooms` : z.rooms.length ? 'room' : 'open area', x + 50, ry + 14, font(500, 12.5), C.ink3);
        if (sf) g.text(`${sf.toLocaleString('en-US')} SF`, x + ZP.w - 26, ry, font(600, 14, 'mono'), C.ink2, 'right');
        ctx.restore();
      });
      if (i < ZONES.length - 1) g.alpha(a, () => g.line(x + 22, ry + 31, x + ZP.w - 22, ry + 31, C.line));
    });
  });
}
function segD(ctx, dl) {
  paper(ctx, { grid: .5 });
  const A = sheetPlacement(dl), P = place(S103, A.x, A.y, A.w);
  // soft card shadow under the sheet once it settles
  const sa = prog(dl, .6, 1.6);
  if (sa > 0) { ctx.save(); ctx.globalAlpha = sa; ctx.shadowColor = 'rgba(20,22,26,.18)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 14; ctx.fillStyle = '#fff'; ctx.fillRect(P.x, P.y, P.w, P.h); ctx.restore(); }
  drawReal(ctx, S103, P.x, P.y, P.w);
  roomsOn(ctx, P, dl, { labels: 1 - prog(dl, 8.6, 9.6) });
  zonePanel(ctx, dl, prog(dl, 8.8, 9.8));
  line(ctx, 'Finds every room.', 2.4, 8.4, dl);
}

// ── E · extraction into the Scope of Work ─────────────────────────────────
const EP = { x: 1066, y: 64, w: 800, h: 952 };
const ITEMS = (() => {
  const out = []; let y = EP.y + 132;
  SOW.slice(0, 3).forEach((z, zi) => {
    const zy = y; y += 40;
    z.items.forEach(it => { out.push({ it, zone: z.zone, zy: out.find(o => o.zone === z.zone) ? null : zy, y, src: z.zone }); y += 94; });
    y += 8;
  });
  return out.map((o, j) => ({ ...o, j, a: 1.0 + j * .82 }));
})();
const SRC = {
  ENTRANCE: () => ENTRANCE.c,
  'CONFERENCE ROOM': () => ROOMS.find(r => r.name === 'CONFERENCE ROOM').c,
  KITCHEN: () => ROOMS.find(r => r.name === 'KITCHEN').c,
};
function segE(ctx, el) {
  paper(ctx, { grid: .5 });
  const end = ease(prog(el, 9.3, 10.6));
  const A = E_A, P = place(S103, A.x, A.y - end * 40, A.w);
  const g = pen(ctx);
  g.alpha(1 - end, () => {
    ctx.save(); ctx.shadowColor = 'rgba(20,22,26,.18)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 14; ctx.fillStyle = '#fff'; ctx.fillRect(P.x, P.y, P.w, P.h); ctx.restore();
    drawReal(ctx, S103, P.x, P.y, P.w);
    // rooms stay faintly lit; the source room pulses as its line leaves
    roomsOn(ctx, P, 99, { labels: 0, dim: .55, pulse: r => Math.max(0, ...ITEMS.filter(o => r.name === o.src).map(o => Math.sin(clamp(prog(el, o.a - .4, o.a + .5)) * Math.PI))) });
  });
  // the panel
  const inP = ease(prog(el, .1, 1.0));
  g.alpha(inP * (1 - end), () => {
    ctx.save(); ctx.translate((1 - inP) * 120, -end * 40);
    g.card(EP.x, EP.y, EP.w, EP.h, 10);
    g.text('Scope of Work', EP.x + 34, EP.y + 52, font(700, 30, 'display'), C.ink, 'left', -.3);
    g.pill('v1', EP.x + 34 + g.width('Scope of Work', font(700, 30, 'display')) + 14, EP.y + 53, C.brand, C.tint, { mono: true, size: 12 });
    const ready = el > 7.6, rp = prog(el, 7.6, 8.0);
    if (ready) g.at(EP.x + EP.w - 30, EP.y + 52, () => g.status('ready', 0, 0, { align: 'right', size: 13 }), { s: .9 + .1 * ease(rp) });
    else g.status('processing', EP.x + EP.w - 30, EP.y + 52, { align: 'right', size: 13, label: 'Drafting' });
    const k = ease(prog(el, .4, 7.6));
    g.text(`${Math.round(VERIFY.lines * (.22 + .78 * k))} line items · ${Math.round(VERIFY.doors * (.22 + .78 * k))} doors · ${VERIFY.zones} zones`, EP.x + 34, EP.y + 92, font(500, 14, 'mono'), C.ink3);
    g.line(EP.x + 24, EP.y + 114, EP.x + EP.w - 24, EP.y + 114, C.line);
    ITEMS.forEach(o => {
      if (o.zy !== null) g.alpha(ease(prog(el, o.a - .3, o.a + .2)), () => { g.label(`${o.zone} · 4th floor`, EP.x + 34, o.zy + 18, C.ink3, 11.5); });
      const ra = ease(prog(el, o.a + .55, o.a + .95));
      if (ra <= 0) return;
      g.alpha(ra, () => { ctx.save(); ctx.translate((1 - ra) * 24, 0); scopeItem(ctx, EP.x + 34, o.y, EP.w - 68, o.it, { q: Math.floor(6 * clamp(prog(el, o.a + .8, o.a + 1.9)) + .001), hl: Math.max(0, 1 - prog(el, o.a + .9, o.a + 2)) }); ctx.restore(); });
    });
    ctx.restore();
  });
  // flying chips: from the room on the plan to the row
  ITEMS.forEach(o => {
    const p = prog(el, o.a - .2, o.a + .7);
    if (p <= 0 || p >= 1 || end > 0) return;
    const [sx, sy] = P.p(...SRC[o.src]()), tx = EP.x + 34 + 60 + (1 - inP) * 120, ty = o.y + 22;
    const q = inOut(prog(p, .15, 1)), pop = ease(prog(p, 0, .2));
    const x = lerp(sx, tx, q), y = lerp(sy, ty, q) - Math.sin(q * Math.PI) * 80;
    g.at(x, y, () => g.pill(o.it.spec[0], 0, 0, '#fff', C.brand, { mono: true, size: 13, align: 'center' }), { s: .5 + .5 * pop, a: 1 - prog(p, .85, 1) });
  });
  line(ctx, 'Then builds the scope, line by line.', 1.2, 8.8, el);
}

// ── act ────────────────────────────────────────────────────────────────────
function draw(ctx, lt) {
  if (lt < TB[1]) segA(ctx, lt);
  else if (lt < TB[3]) {
    // B + C share one 3D stage
    S.begin('#f3f1ec');
    const bl = lt - TB[1], cl = lt - TB[2];
    let camState;
    if (lt < TB[2]) { segB3D(bl); camState = CAM_B(bl); }
    else { segC3D(cl); camState = CAM_C(cl); }
    // focus: on the beam during the scan, on the gate/stacks during classification, on the target during the dive
    const d = Math.hypot(camState.pos[0] - camState.look[0], camState.pos[1] - camState.look[1], camState.pos[2] - camState.look[2]);
    const frame = S.render({ ...camState, focus: d, maxblur: .012 });
    ctx.drawImage(frame, 0, 0);
    if (lt < TB[2]) segBOverlay(ctx, bl); else segCOverlay(ctx, cl);
  }
  else if (lt < TB[4]) segD(ctx, lt - TB[3]);
  else segE(ctx, lt - TB[4]);
  ctx.textAlign = 'left';  // chapter() does not set its own alignment
  chapter(ctx, 2, 'Reading the drawings', showing(lt, .3, DUR - .4, .8, .6));
}

export default {
  name: 'reading', dur: DUR, draw,
  mb: lt => (lt > A_PUSH[0] + .6 && lt < TB[1] + 2) || (lt > TB[2] + C_DIVE[0] && lt < TB[3]) || (lt > TB[1] + 10.8 && lt < TB[2]) ? 4 : 1,
};
