// SCENE 1 — READ (0 → 15.62 s)
// 0.0–1.5   the loop seam: only drawSheetCam(HOOK.sheet, hookCamAt(t)) — the macro W-2 keeps pushing in
// 1.5–7.0   the pull-back across real ID-105: the row of W-2 panels, the elevation, the whole sheet
// 6.2–8.2   the sheet glides left, the reader card arrives (vector text, counters at zero)
// 7.7–11.3  a beam reads the sheet: every printed word becomes its box (real word layer, bbox in pt)
// 9.4–13.9  loupe on the hook W-2: characters → one word → its record (text, bbox, sheet)
// 10.2–13.6 a scanned page is read tile by tile (1800 px tiles, 120 px overlap)
// 13.6–15.62 the paper fades under the 226 blue boxes; the camera pushes in, still moving at the cut
import { C, font } from '../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, hash, soft, bezier } from '../lib/core.js';
import { pen } from '../lib/ui.js';
import { ARCH, img } from '../lib/real.js';
import { HOOK, drawSheetCam, hookCamAt } from '../lib/loop.js';
import { drawSheetSoft } from '../lib/read-cam.js';

const S = HOOK.sheet;                                        // ID-105
const SEAM = 1.5;                                            // only the hook shot before this
const TAG = /^(LQ|W|P|MP|G|M|T|ST|WF)-\d$/;

// ── camera ─────────────────────────────────────────────────────────────────
const K_HOOK = hookCamAt(SEAM).k;
const PULL = [SEAM, 7.0], K1 = .56, C1 = [S.pt[0] / 2, S.pt[1] / 2];       // whole sheet, centred
const GLIDE = [5.8, 7.8], K2 = .5, C2 = [(960 - 64) / K2, S.pt[1] / 2];     // sheet left, card on the right
const PUSH = [13.5, 15.62], K3 = .82, C3 = [1240, 900];                    // into the constellation
const pullE = bezier(.42, 0, .18, 1);
const pushE = bezier(.55, 0, .9, .55);                       // accelerating, still fast at the cut

function camAt(t) {
  if (t <= SEAM) return { ...hookCamAt(t), roll: 0 };
  const h = hookCamAt(t), q = pullE(prog(t, ...PULL));
  // log-zoom blend: the hook's push-in velocity carries through the seam, then reverses into the pull-back
  let lk = lerp(Math.log(h.k), Math.log(K1), q);
  let k = Math.exp(lk);
  // centre follows zoom so the W-2 slides smoothly to its place in the sheet
  const w = clamp((1 / k - 1 / K_HOOK) / (1 / K1 - 1 / K_HOOK));
  let cx = lerp(h.cx, C1[0], w), cy = lerp(h.cy, C1[1], w);
  // glide: sheet moves left to make room for the reader card
  const g = inOut(prog(t, ...GLIDE));
  lk = Math.log(k) + (Math.log(K2) - Math.log(K1)) * g; cx += (C2[0] - C1[0]) * g; cy += (C2[1] - C1[1]) * g;
  // slow breathing push while reading
  lk += .045 * soft(prog(t, 8.0, 14.5));
  cx += 40 * soft(prog(t, 8.0, 14.5));
  // final push into the constellation
  const p = pushE(prog(t, ...PUSH));
  lk += (Math.log(K3) - Math.log(K2)) * p; cx = lerp(cx, C3[0], inOut(prog(t, PUSH[0], PUSH[1] + .6))); cy = lerp(cy, C3[1], p);
  k = Math.exp(lk);
  // a slight roll through the pull-back (zero at the seam, zero again when the card arrives)
  const r = prog(t, SEAM, 6.8), roll = -.028 * Math.sin(Math.PI * r) ** 2 + .012 * Math.sin(Math.PI * prog(t, PUSH[0], PUSH[1] + 1.2)) ** 2;
  return { cx, cy, k, roll };
}

// ── the word layer ─────────────────────────────────────────────────────────
const SCAN = [7.7, 11.3], BX0 = -30, BX1 = S.pt[0] + 30;
const beamE = x => lerp(x, inOut(x), .55);
const beamAt = t => lerp(BX0, BX1, beamE(prog(t, ...SCAN)));
const beamTime = x => {                                      // when the beam reaches sheet-x (bisection)
  let a = SCAN[0], b = SCAN[1];
  for (let i = 0; i < 32; i++) { const m = (a + b) / 2; if (beamAt(m) < x) a = m; else b = m; }
  return (a + b) / 2;
};
const WORDS = S.words.map(([text, x0, y0, x1, y1], i) => ({ text, x0, y0, x1, y1, i, tag: TAG.test(text), tw: beamTime(x0), h: hash(i * 1.7 + 3) }))
  .sort((a, b) => a.tw - b.tw || a.y0 - b.y0);
const N_WORDS = WORDS.length, N_CHARS = WORDS.reduce((s, w) => s + w.text.length, 0), N_SHEETS = 63;
const HOOKW = WORDS.find(w => Math.abs(w.x0 - HOOK.box[0]) < .5 && Math.abs(w.y0 - HOOK.box[1]) < .5);

// ── sheet-space overlays ───────────────────────────────────────────────────
function overlays(ctx, P, t) {
  const k = P.k, sx0 = P.ox, sy0 = P.oy, sw = S.pt[0] * k, sh = S.pt[1] * k;
  const beam = beamAt(t), bx = sx0 + beam * k;
  const fadeEnd = ease(prog(t, 13.4, 15.2));
  // the read part of the page: ink steps back, data steps forward
  const read = clamp(beam * k, 0, sw);
  if (t > SCAN[0] && read > 0) {
    ctx.fillStyle = `rgba(250,250,248,${.42 + .4 * fadeEnd})`;
    ctx.fillRect(sx0, sy0, read, sh);
    if (fadeEnd > 0) { ctx.fillStyle = `rgba(243,246,251,${.5 * fadeEnd})`; ctx.fillRect(sx0, sy0, sw, sh); }
  }
  // word boxes
  const lw = clamp(.9 + k * .9, 1, 2) + .5 * fadeEnd;
  for (const w of WORDS) {
    const a = t - w.tw;
    if (a < 0) continue;
    const flash = Math.exp(-a * 3.2), pop = 1 + .6 * Math.exp(-a * 9);
    const pad = 1.2;
    let x = sx0 + (w.x0 - pad) * k, y = sy0 + (w.y0 - pad) * k, ww = (w.x1 - w.x0 + pad * 2) * k, hh = (w.y1 - w.y0 + pad * 2) * k;
    if (pop > 1.001) { const cx = x + ww / 2, cy = y + hh / 2; ww *= pop; hh *= pop; x = cx - ww / 2; y = cy - hh / 2; }
    const twinkle = fadeEnd * (.5 + .5 * Math.sin(t * 2.4 + w.h * 40)) * .25;
    const fillA = (w.tag ? .2 : .13) + .42 * flash + .16 * fadeEnd + twinkle * .5;
    ctx.fillStyle = `rgba(127,168,221,${fillA})`;
    ctx.fillRect(x, y, ww, hh);
    ctx.strokeStyle = `rgba(27,77,143,${clamp((w.tag ? .82 : .62) + .3 * flash + .2 * fadeEnd)})`;
    ctx.lineWidth = lw; ctx.strokeRect(x, y, ww, hh);
  }
  // the beam
  if (t > SCAN[0] - .1 && t < SCAN[1] + .4) {
    const ba = prog(t, SCAN[0] - .1, SCAN[0] + .2) * (1 - prog(t, SCAN[1] - .1, SCAN[1] + .4));
    ctx.save(); ctx.globalAlpha *= ba;
    ctx.beginPath(); ctx.rect(sx0, sy0, sw, sh); ctx.clip();
    const gr = ctx.createLinearGradient(bx - 220, 0, bx, 0);
    gr.addColorStop(0, 'rgba(28,148,210,0)'); gr.addColorStop(1, 'rgba(28,148,210,.2)');
    ctx.fillStyle = gr; ctx.fillRect(bx - 220, sy0, 220, sh);
    const glow = ctx.createLinearGradient(bx - 10, 0, bx + 10, 0);
    glow.addColorStop(0, 'rgba(28,148,210,0)'); glow.addColorStop(.5, 'rgba(28,148,210,.35)'); glow.addColorStop(1, 'rgba(28,148,210,0)');
    ctx.fillStyle = glow; ctx.fillRect(bx - 10, sy0, 20, sh);
    ctx.fillStyle = 'rgba(28,148,210,.95)'; ctx.fillRect(bx - 1, sy0, 2, sh);
    ctx.restore();
  }
  // where it sits: guides from the hook word to the sheet's edges (its x0 / y0 in pt)
  const gp = ease(prog(t, 11.8, 12.7)), gOut = 1 - ease(prog(t, 13.3, 13.9));
  if (gp > 0 && gOut > 0 && HOOKW) {
    const g = pen(ctx), [hx, hy] = P.p(HOOKW.x0, HOOKW.y0);
    ctx.save(); ctx.globalAlpha *= gOut;
    ctx.setLineDash([5, 4]); ctx.strokeStyle = C.brand; ctx.lineWidth = 1.4;
    ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(hx, lerp(hy, sy0, gp)); ctx.moveTo(hx, hy); ctx.lineTo(lerp(hx, sx0, gp), hy); ctx.stroke();
    ctx.setLineDash([]);
    g.dot(hx, hy, 3.5, C.brand);
    g.alpha(ease(prog(t, 12.4, 12.9)), () => {
      g.pill('x0  ' + HOOKW.x0.toFixed(1), hx, sy0 + 16, '#fff', C.brand, { mono: true, size: 11.5, align: 'center' });
      g.pill('y0  ' + HOOKW.y0.toFixed(1), sx0 + 10, hy, '#fff', C.brand, { mono: true, size: 11.5 });
    });
    ctx.restore();
  }
}

// ── reader card (screen space) ─────────────────────────────────────────────
const PX = 1404, PW = 452, PY = 108;
const COLS = [['TEXT', 26, 'left'], ['X0', 214, 'right'], ['Y0', 290, 'right'], ['X1', 358, 'right'], ['Y1', 428, 'right']];
const ROWS = 9, RH = 31;
function readerCard(ctx, t) {
  const inP = ease(prog(t, 7.0, 8.0)), out = easeIn(prog(t, 13.4, 14.2));
  if (inP <= 0 || out >= 1) return;
  const g = pen(ctx), x = PX + (1 - inP) * 120 + out * 260, y = PY, h = 74 + 112 + 52 + ROWS * RH + 22;
  g.alpha(inP * (1 - out), () => {
    g.card(x, y, PW, h, 12);
    // header
    g.dot(x + 30, y + 36, 4.5, C.brand);
    g.alpha(.25 + .25 * Math.sin(t * 6), () => g.dot(x + 30, y + 36, 9, C.light));
    g.label('Reading', x + 46, y + 36.5, C.brand, 12);
    g.text('ID-105', x + PW - 26, y + 36.5, font(700, 15, 'mono'), C.ink, 'right');
    g.text('ELEVATIONS', x + PW - 26 - g.width('ID-105', font(700, 15, 'mono')) - 12, y + 37, font(500, 11.5, 'mono'), C.ink3, 'right', 1.2);
    g.pill('VECTOR TEXT', x + 26, y + 70, C.brand, C.tint, { mono: true, size: 11 });
    g.text('read directly from the page', x + 26 + g.width('VECTOR TEXT', font(600, 11, 'mono')) + 30, y + 70.5, font(500, 14), C.ink2);
    g.line(x + 22, y + 96, x + PW - 22, y + 96, C.line);
    // counters (real counts)
    const n = WORDS.filter(w => t >= w.tw).length, ch = WORDS.reduce((s, w) => s + (t >= w.tw ? w.text.length : 0), 0);
    const stat = (v, lab, cx, color = C.ink) => {
      g.text(String(v), cx, y + 140, font(700, 36, 'display'), color, 'left', -.5);
      g.label(lab, cx, y + 174, C.ink3, 10.5);
    };
    stat(n, 'Words', x + 26, n === N_WORDS ? C.brand : C.ink);
    stat(ch, 'Characters', x + 170, ch === N_CHARS ? C.brand : C.ink);
    stat(N_SHEETS, 'Sheets in set', x + 318);
    g.line(x + 22, y + 196, x + PW - 22, y + 196, C.line);
    // the word layer as it is written: text + bbox in pt
    const hy = y + 220;
    COLS.forEach(([s, cx, al]) => g.text(s, x + cx, hy, font(600, 10.5, 'mono'), C.ink4, al, 1.2));
    const list = WORDS.filter(w => t >= w.tw);
    g.clip(x + 12, hy + 12, PW - 24, ROWS * RH + 6, () => {
      for (let j = 0; j < ROWS && j < list.length; j++) {
        const w = list[list.length - 1 - j], age = t - w.tw;
        const slide = 1 - ease(clamp(age / .18));
        const ry = hy + 12 + RH * (j + .5) - slide * RH;
        const hl = Math.exp(-age * 5);
        if (hl > .02) g.alpha(hl, () => g.box(x + 16, ry - RH / 2 + 2, PW - 32, RH - 4, 5, C.tint));
        const a = 1 - j / (ROWS + 1);
        g.alpha(a, () => {
          const tx = w.text.length > 11 ? w.text.slice(0, 10) + '…' : w.text;
          g.text(tx, x + COLS[0][1], ry, font(w.tag ? 700 : 600, 13.5, 'mono'), w.tag ? C.brand : C.ink);
          [w.x0, w.y0, w.x1, w.y1].forEach((v, c) => g.text(v.toFixed(1), x + COLS[c + 1][1], ry, font(500, 13, 'mono'), C.ink2, 'right'));
        });
      }
    });
    if (!list.length) g.text('waiting for the page…', x + 26, hy + 12 + RH * .5, font(500, 13, 'mono'), C.ink4);
  });
}

// ── scanned page: read tile by tile ────────────────────────────────────────
const SCANNED = ARCH[3] ?? ARCH[0];
// tiles of 1800 px with 120 px overlap over a page raster (stride 1680)
const RASTER = [9000, 6960], TILE = 1800, OVER = 120, STRIDE = TILE - OVER;
const TCOLS = Math.ceil((RASTER[0] - OVER) / STRIDE), TROWS = Math.ceil((RASTER[1] - OVER) / STRIDE), NT = TCOLS * TROWS;
const TILES = [10.6, 13.1];
function scanCard(ctx, t) {
  const inP = ease(prog(t, 10.0, 10.9)), out = easeIn(prog(t, 13.5, 14.3));
  if (inP <= 0 || out >= 1) return;
  const g = pen(ctx), y0 = PY + 74 + 112 + 52 + ROWS * RH + 22 + 18, h = 232;
  const x = PX + (1 - inP) * 120 + out * 260, y = y0 + (1 - inP) * 30;
  g.alpha(inP * (1 - out), () => {
    g.card(x, y, PW, h, 12);
    g.pill('SCANNED PAGE', x + 26, y + 32, C.slate, C.slateT, { mono: true, size: 11 });
    g.text('read tile by tile', x + 26 + g.width('SCANNED PAGE', font(600, 11, 'mono')) + 30, y + 32.5, font(500, 14), C.ink2);
    // page thumbnail
    const tw = 196, th = tw * 495 / 640, tx = x + 26, ty = y + 58;
    const im = img(SCANNED.thumb);
    ctx.save(); ctx.shadowColor = 'rgba(20,22,26,.12)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 3; ctx.fillStyle = '#fff'; ctx.fillRect(tx, ty, tw, th); ctx.restore();
    if (im) ctx.drawImage(im, tx, ty, tw, th);
    ctx.strokeStyle = C.line; ctx.lineWidth = 1; ctx.strokeRect(tx + .5, ty + .5, tw - 1, th - 1);
    // tiles
    const sc = tw / RASTER[0], cur = (NT) * prog(t, ...TILES), done = Math.floor(cur);
    for (let i = 0; i < NT && i <= done; i++) {
      const c = i % TCOLS, r = Math.floor(i / TCOLS);
      const rx = tx + c * STRIDE * sc, ry = ty + r * STRIDE * sc, rw = Math.min(TILE, RASTER[0] - c * STRIDE) * sc, rh = Math.min(TILE, RASTER[1] - r * STRIDE) * sc;
      const live = i === done && done < NT;
      ctx.fillStyle = live ? 'rgba(27,77,143,.22)' : 'rgba(127,168,221,.16)';
      ctx.fillRect(rx, ry, rw, rh);
      ctx.strokeStyle = live ? C.brand : 'rgba(27,77,143,.38)'; ctx.lineWidth = live ? 1.6 : 1;
      ctx.strokeRect(rx + .5, ry + .5, rw - 1, rh - 1);
    }
    // facts
    const fx = tx + tw + 26;
    g.text(String(Math.min(NT, done + (done < NT ? 1 : 0))), fx, ty + 22, font(700, 30, 'display'), C.ink);
    g.text(`/ ${NT} tiles`, fx + g.width(String(Math.min(NT, done + (done < NT ? 1 : 0))), font(700, 30, 'display')) + 8, ty + 25, font(500, 14, 'mono'), C.ink3);
    g.line(fx, ty + 50, x + PW - 26, ty + 50, C.line);
    const fact = (a, b, yy) => { g.label(a, fx, yy, C.ink3, 10.5); g.text(b, x + PW - 26, yy, font(600, 14, 'mono'), C.ink, 'right'); };
    fact('Tile', '1800 px', ty + 76);
    fact('Overlap', '120 px', ty + 104);
    // overlap swatch
    const ox = fx, oy = ty + 124, sw = 40;
    ctx.fillStyle = 'rgba(127,168,221,.22)'; ctx.fillRect(ox, oy, sw, 18); ctx.fillRect(ox + sw - 10, oy, sw, 18);
    ctx.strokeStyle = 'rgba(27,77,143,.5)'; ctx.strokeRect(ox + .5, oy + .5, sw, 17); ctx.strokeRect(ox + sw - 9.5, oy + .5, sw, 17);
  });
}

// ── loupe: characters → word → record ──────────────────────────────────────
const L = { x: 92, y: 742, w: 452, h: 236 }, LK = 5.4;
const CHAR_W = [.47, .2, .33];                               // W - 2 advance ratios in the drawing's font
function loupe(ctx, t, P) {
  if (!HOOKW) return;
  const inP = ease(prog(t, 9.4, 10.1)), out = easeIn(prog(t, 13.4, 13.9));
  if (inP <= 0 || out >= 1) return;
  const g = pen(ctx), a = inP * (1 - out);
  const [hx, hy] = P.p((HOOKW.x0 + HOOKW.x1) / 2, HOOKW.y1);
  const imgH = L.h - 76, lx = L.x, ly = L.y + (1 - inP) * 24;
  ctx.save(); ctx.globalAlpha *= a;
  // leader from the word on the sheet to the loupe
  ctx.strokeStyle = C.brand; ctx.lineWidth = 1.5;
  const [rx, ry, rw, rh] = P.r([HOOKW.x0 - 2, HOOKW.y0 - 2, HOOKW.x1 + 2, HOOKW.y1 + 2]);
  ctx.strokeRect(rx, ry, rw, rh);
  ctx.beginPath(); ctx.moveTo(hx, ry + rh); ctx.lineTo(hx, ly); ctx.stroke();
  g.dot(hx, ly, 3.5, C.brand);
  g.card(lx, ly, L.w, L.h, 12, { lift: 1.1 });
  // the macro view, through the same camera function as the hook
  const cxs = lx + L.w / 2, cys = ly + imgH / 2;
  g.clip(lx + 1, ly + 1, L.w - 2, imgH, () => {
    ctx.save(); ctx.translate(cxs - 960, cys - 540);
    const Q = drawSheetCam(ctx, S, { cx: (HOOKW.x0 + HOOKW.x1) / 2, cy: (HOOKW.y0 + HOOKW.y1) / 2, k: LK });
    // characters, then the word
    const merge = inOut(prog(t, 10.6, 11.1));
    const tot = HOOKW.x1 - HOOKW.x0; let acc = HOOKW.x0;
    [...HOOKW.text].forEach((chr, i) => {
      const cw = tot * (CHAR_W[i] ?? 1 / HOOKW.text.length), cA = ease(prog(t, 9.9 + i * .2, 10.2 + i * .2));
      const b0 = [acc, HOOKW.y0, acc + cw, HOOKW.y1]; acc += cw;
      const b = b0.map((v, j) => lerp(v, [HOOKW.x0, HOOKW.y0, HOOKW.x1, HOOKW.y1][j], merge));
      const [qx, qy, qw, qh] = Q.r(b);
      ctx.save(); ctx.globalAlpha *= cA * (1 - merge * .999);
      ctx.fillStyle = 'rgba(127,168,221,.18)'; ctx.fillRect(qx + 2, qy, qw - 4, qh);
      ctx.strokeStyle = C.brand; ctx.lineWidth = 1.6; ctx.strokeRect(qx + 2, qy, qw - 4, qh);
      g.text(chr, qx + qw / 2, qy - 14, font(700, 12, 'mono'), C.brand, 'center');
      ctx.restore();
    });
    if (merge > 0) {
      const [qx, qy, qw, qh] = Q.r([HOOKW.x0 - 1, HOOKW.y0 - 1, HOOKW.x1 + 1, HOOKW.y1 + 1]);
      ctx.save(); ctx.globalAlpha *= merge;
      ctx.fillStyle = 'rgba(127,168,221,.22)'; ctx.fillRect(qx, qy, qw, qh);
      ctx.strokeStyle = C.brand; ctx.lineWidth = 2.4; ctx.strokeRect(qx, qy, qw, qh);
      // corner ticks
      ctx.lineWidth = 3; ctx.beginPath();
      [[qx, qy, 1, 1], [qx + qw, qy, -1, 1], [qx, qy + qh, 1, -1], [qx + qw, qy + qh, -1, -1]].forEach(([px, py, dx, dy]) => { ctx.moveTo(px + dx * 12, py); ctx.lineTo(px, py); ctx.lineTo(px, py + dy * 12); });
      ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
  });
  g.line(lx + 1, ly + imgH + .5, lx + L.w - 1, ly + imgH + .5, C.line);
  // the record: text exactly as printed, bbox exactly where it sits, the sheet
  const r1 = ease(prog(t, 10.9, 11.4)), r2 = ease(prog(t, 11.9, 12.4));
  const ry1 = ly + imgH + 26, ry2 = ly + imgH + 54;
  g.label('text', lx + 24, ry1, C.ink4, 10.5); g.label('bbox', lx + 24, ry2, C.ink4, 10.5);
  g.alpha(r1, () => {
    g.text('"' + HOOKW.text + '"', lx + 76, ry1, font(700, 17, 'mono'), C.ink);
    const pw = g.pill('ID-105', lx + L.w - 22, ry1, C.brand, C.tint, { mono: true, size: 11, align: 'right' });
    g.label('sheet', lx + L.w - 22 - pw - 12, ry1, C.ink4, 10.5, 'right');
  });
  g.alpha(r2, () => {
    const vals = [HOOKW.x0, HOOKW.y0, HOOKW.x1, HOOKW.y1].map(v => v.toFixed(1));
    g.text(`[ ${vals.join(',  ')} ]`, lx + 76, ry2, font(600, 14.5, 'mono'), C.brand);
    g.text('pt', lx + L.w - 22, ry2, font(500, 12, 'mono'), C.ink3, 'right');
  });
  ctx.restore();
}

// ── act ────────────────────────────────────────────────────────────────────
function draw(ctx, t) {
  // the loop seam: nothing but the hook shot
  if (t <= SEAM) { drawSheetCam(ctx, HOOK.sheet, hookCamAt(t)); return; }
  const V = camAt(t);
  ctx.save();
  if (V.roll) { ctx.translate(960, 540); ctx.rotate(V.roll); ctx.translate(-960, -540); }
  // soft paper shadow once the sheet's edges come into view
  const sa = clamp((1.1 - V.k) / .5);
  if (sa > 0) {
    const ox = 960 - V.cx * V.k, oy = 540 - V.cy * V.k;
    ctx.save(); ctx.globalAlpha *= sa * (1 - .6 * ease(prog(t, 13.6, 15.2)));
    ctx.shadowColor = 'rgba(20,22,26,.2)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 18;
    ctx.fillStyle = '#fff'; ctx.fillRect(ox, oy, S.pt[0] * V.k, S.pt[1] * V.k); ctx.restore();
  }
  const P = drawSheetSoft(ctx, S, V);
  overlays(ctx, P, t);
  ctx.restore();
  loupe(ctx, t, P);
  readerCard(ctx, t);
  scanCard(ctx, t);
}

export default {
  draw,
  mb: t => (t > 2.2 && t < 6.6) || t > 13.9 ? 8 : 1,
};
