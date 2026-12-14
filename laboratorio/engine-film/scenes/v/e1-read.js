// SCENE 1 — READ, vertical cut (1080×1920, 0 → 15.62 s). Same beats as scenes/e1-read.js, re-composed for portrait.
// 0.0–1.5   the loop seam: only drawSheetCam(HOOK.sheet, hookCamAt(t)) — the macro W-2 keeps pushing in
// 1.5–6.6   the pull-back across real ID-105; in the tall frame the set appears as a column of real sheets
//           (ID-103 … ID-107) — "thousands of marks"
// 6.0–7.8   the column clears, ID-105 rises into a band across the top; the reading card + counters arrive below
// 7.7–11.3  a beam reads the sheet: every printed word becomes its box; the list shows text + bbox in pt
// 9.6–13.4  the list hands over to a big loupe that grows out of the hook W-2: characters → word → record;
//           beside it a scanned page is read tile by tile (1800 px tiles, 120 px overlap); x0 / y0 guides
// 13.4–15.62 cards leave, the paper fades under the 226 blue boxes; the camera pushes in, still moving at the cut
import { C, font } from '../../lib/brand.js';
import { clamp, ease, easeIn, inOut, lerp, prog, hash, soft, bezier } from '../../lib/core.js';
import { pen } from '../../lib/ui.js';
import { ARCH, HERO, img, drawReal } from '../../lib/real.js';
import { HOOK, drawSheetCam, hookCamAt } from '../../lib/loop.js';
import { drawSheetSoftV } from '../../lib/v-read-cam.js';
import { W, H } from '../../lib/flat.js';
import { LANG } from '../../lib/lang.js';

const S = HOOK.sheet;                                        // ID-105
const SEAM = 1.5;                                            // only the hook shot before this
const TAG = /^(LQ|W|P|MP|G|M|T|ST|WF)-\d$/;
const TXT = {
  en: { direct: 'read directly from the page', tiles: 'read tile by tile', waiting: 'waiting for the page…' },
  es: { direct: 'leído directo de la página', tiles: 'leída por mosaicos', waiting: 'esperando la página…' },
}[LANG];

// ── layout (content zone x 60–1020, y 110–1520) ────────────────────────────
const BAND = { x: 60, y: 122, k: 960 / S.pt[0] };            // ID-105 as a band across the width (960 × 640)
const CARD = { x: 60, y: 800, w: 960, h: 500 };              // reading list / loupe + scan slot
const CNT = { x: 60, y: 1320, w: 960, h: 196 };              // counters strip
const LOUPE = { x: 60, y: 800, w: 600, h: 500 };
const SCARD = { x: 680, y: 800, w: 340, h: 500 };

// ── camera → { ox, oy, k, roll } (sheet top-left on screen, px per pt) ─────
const K_HOOK = hookCamAt(SEAM).k;
const PULL = [SEAM, 6.6], K1 = .315, C1 = [S.pt[0] / 2, S.pt[1] / 2];     // whole sheet in a column of sheets
const GLIDE = [5.9, 7.35];
const PUSH = [13.2, 15.62], K3 = 1.3, T3 = [1010, 870];                  // into the constellation
const pullE = bezier(.42, 0, .18, 1);
const pushE = bezier(.4, 0, .6, .85);                       // accelerating, still fast at the cut

function camAt(t) {
  const h = hookCamAt(t), q = pullE(prog(t, ...PULL));
  // log-zoom blend: the hook's push-in velocity carries through the seam, then reverses into the pull-back
  let k = Math.exp(lerp(Math.log(h.k), Math.log(K1), q));
  const w = clamp((1 / k - 1 / K_HOOK) / (1 / K1 - 1 / K_HOOK));
  const cx = lerp(h.cx, C1[0], w), cy = lerp(h.cy, C1[1], w);
  // sheet centre on screen
  let sx = W / 2 + (C1[0] - cx) * k, sy = H / 2 + (C1[1] - cy) * k;
  // glide: the sheet rises into the band, a touch bigger; then a slow breathing push while reading
  const g = inOut(prog(t, ...GLIDE));
  k = Math.exp(lerp(Math.log(k), Math.log(BAND.k), g)) * Math.exp(.03 * soft(prog(t, 8.0, 13.6)));
  sy = lerp(sy, BAND.y + C1[1] * k, g);
  let ox = sx - C1[0] * k, oy = sy - C1[1] * k;
  // final push: T3 travels to the frame centre while the zoom accelerates
  const p = pushE(prog(t, ...PUSH));
  if (p > 0) {
    const s0x = ox + T3[0] * k, s0y = oy + T3[1] * k;
    k = Math.exp(lerp(Math.log(k), Math.log(K3), p));
    const mx = inOut(prog(t, PUSH[0], PUSH[1] + .7)), my = soft(prog(t, PUSH[0] + .1, PUSH[1] - .7));
    ox = lerp(s0x, W / 2, mx) - T3[0] * k; oy = lerp(s0y, H / 2, my) - T3[1] * k;
  }
  const roll = -.02 * Math.sin(Math.PI * prog(t, SEAM, 6.8)) ** 2 + .01 * Math.sin(Math.PI * prog(t, PUSH[0], PUSH[1] + 1.2)) ** 2;
  return { ox, oy, k, roll };
}

// ── the word layer ─────────────────────────────────────────────────────────
const SCAN = [7.7, 11.3], BX0 = -30, BX1 = S.pt[0] + 30;
const beamE = x => lerp(x, inOut(x), .55);
const beamAt = t => lerp(BX0, BX1, beamE(prog(t, ...SCAN)));
const beamTime = x => {
  let a = SCAN[0], b = SCAN[1];
  for (let i = 0; i < 32; i++) { const m = (a + b) / 2; if (beamAt(m) < x) a = m; else b = m; }
  return (a + b) / 2;
};
const WORDS = S.words.map(([text, x0, y0, x1, y1], i) => ({ text, x0, y0, x1, y1, i, tag: TAG.test(text), tw: beamTime(x0), h: hash(i * 1.7 + 3) }))
  .sort((a, b) => a.tw - b.tw || a.y0 - b.y0);
const N_WORDS = WORDS.length, N_CHARS = WORDS.reduce((s, w) => s + w.text.length, 0), N_SHEETS = 63;
const HOOKW = WORDS.find(w => Math.abs(w.x0 - HOOK.box[0]) < .5 && Math.abs(w.y0 - HOOK.box[1]) < .5);

// ── the set as a column of real sheets (seen only while the camera is far out) ─
const IDX = HERO.indexOf(S), GAP = 150;
function column(ctx, P, t) {
  const a = ease(prog(t, 3.2, 4.8)) * (1 - inOut(prog(t, 5.8, 6.9)));
  if (a <= 0) return;
  for (const d of [-2, -1, 1, 2]) {
    const s = HERO[IDX + d]; if (!s) continue;
    const drift = (1 - a) * 220 * Math.sign(d);              // they slide apart as they leave
    const x = P.ox, y = P.oy + d * (S.pt[1] + GAP) * P.k + drift, w = s.pt[0] * P.k, hh = s.pt[1] * P.k;
    if (y > H || y + hh < 0) continue;
    ctx.save(); ctx.globalAlpha *= a * (Math.abs(d) === 1 ? 1 : .8);
    ctx.shadowColor = 'rgba(20,22,26,.16)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 14;
    ctx.fillStyle = '#fff'; ctx.fillRect(x, y, w, hh); ctx.restore();
    ctx.save(); ctx.globalAlpha *= a * (Math.abs(d) === 1 ? 1 : .8);
    drawReal(ctx, s, x, y, w);
    ctx.restore();
  }
}

// ── sheet-space overlays ───────────────────────────────────────────────────
function overlays(ctx, P, t) {
  const k = P.k, sx0 = P.ox, sy0 = P.oy, sw = S.pt[0] * k, sh = S.pt[1] * k;
  const beam = beamAt(t), bx = sx0 + beam * k;
  const fadeEnd = ease(prog(t, 13.4, 15.2));
  const read = clamp(beam * k, 0, sw);
  if (t > SCAN[0] && read > 0) {
    ctx.fillStyle = `rgba(250,250,248,${.42 + .42 * fadeEnd})`;
    ctx.fillRect(sx0, sy0, read, sh);
    if (fadeEnd > 0) { ctx.fillStyle = `rgba(243,246,251,${.5 * fadeEnd})`; ctx.fillRect(sx0, sy0, sw, sh); }
  }
  // word boxes — padded so they stay legible at band scale
  const lw = clamp(.9 + k * 1.1, 1.2, 2.2) + .5 * fadeEnd, pad = Math.max(1.2, 2 / k);
  for (const w of WORDS) {
    const a = t - w.tw;
    if (a < 0) continue;
    const flash = Math.exp(-a * 3.2), pop = 1 + .8 * Math.exp(-a * 9);
    let x = sx0 + (w.x0 - pad) * k, y = sy0 + (w.y0 - pad) * k, ww = (w.x1 - w.x0 + pad * 2) * k, hh = (w.y1 - w.y0 + pad * 2) * k;
    if (pop > 1.001) { const cx = x + ww / 2, cy = y + hh / 2; ww *= pop; hh *= pop; x = cx - ww / 2; y = cy - hh / 2; }
    const twinkle = fadeEnd * (.5 + .5 * Math.sin(t * 2.4 + w.h * 40)) * .25;
    ctx.fillStyle = `rgba(127,168,221,${(w.tag ? .22 : .15) + .42 * flash + .16 * fadeEnd + twinkle * .5})`;
    ctx.fillRect(x, y, ww, hh);
    ctx.strokeStyle = `rgba(27,77,143,${clamp((w.tag ? .85 : .66) + .3 * flash + .2 * fadeEnd)})`;
    ctx.lineWidth = lw; ctx.strokeRect(x, y, ww, hh);
  }
  // the beam
  if (t > SCAN[0] - .1 && t < SCAN[1] + .4) {
    const ba = prog(t, SCAN[0] - .1, SCAN[0] + .2) * (1 - prog(t, SCAN[1] - .1, SCAN[1] + .4));
    ctx.save(); ctx.globalAlpha *= ba;
    ctx.beginPath(); ctx.rect(sx0, sy0, sw, sh); ctx.clip();
    const gr = ctx.createLinearGradient(bx - 170, 0, bx, 0);
    gr.addColorStop(0, 'rgba(28,148,210,0)'); gr.addColorStop(1, 'rgba(28,148,210,.22)');
    ctx.fillStyle = gr; ctx.fillRect(bx - 170, sy0, 170, sh);
    const glow = ctx.createLinearGradient(bx - 10, 0, bx + 10, 0);
    glow.addColorStop(0, 'rgba(28,148,210,0)'); glow.addColorStop(.5, 'rgba(28,148,210,.4)'); glow.addColorStop(1, 'rgba(28,148,210,0)');
    ctx.fillStyle = glow; ctx.fillRect(bx - 10, sy0, 20, sh);
    ctx.fillStyle = 'rgba(28,148,210,.95)'; ctx.fillRect(bx - 1.25, sy0, 2.5, sh);
    ctx.restore();
  }
  // where it sits: guides from the hook word to the sheet's edges (its x0 / y0 in pt)
  const gp = ease(prog(t, 11.8, 12.7)), gOut = 1 - ease(prog(t, 13.3, 13.9));
  if (gp > 0 && gOut > 0 && HOOKW) {
    const g = pen(ctx), [hx, hy] = P.p(HOOKW.x0, HOOKW.y0);
    ctx.save(); ctx.globalAlpha *= gOut;
    ctx.setLineDash([7, 5]); ctx.strokeStyle = C.brand; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(hx, lerp(hy, sy0, gp)); ctx.moveTo(hx, hy); ctx.lineTo(lerp(hx, sx0, gp), hy); ctx.stroke();
    ctx.setLineDash([]);
    g.dot(hx, hy, 5, C.brand);
    g.alpha(ease(prog(t, 12.4, 12.9)), () => {
      g.pill('x0  ' + HOOKW.x0.toFixed(1), hx, sy0 + 2, '#fff', C.brand, { mono: true, size: 19, align: 'center', w: 700 });
      g.pill('y0  ' + HOOKW.y0.toFixed(1), sx0 + 4, hy, '#fff', C.brand, { mono: true, size: 19, w: 700 });
    });
    ctx.restore();
  }
}

// ── reading card: the word layer as it is written (text + bbox in pt) ──────
const COLS = [['TEXT', 36, 'left'], ['X0', 520, 'right'], ['Y0', 658, 'right'], ['X1', 790, 'right'], ['Y1', 924, 'right']];
const ROWS = 6, RH = 50;
function readerCard(ctx, t) {
  const inP = ease(prog(t, 6.55, 7.6)), out = easeIn(prog(t, 9.4, 9.95));
  if (inP <= 0 || out >= 1) return;
  const g = pen(ctx), { x, w, h } = CARD, y = CARD.y + (1 - inP) * 70 + out * 40;
  g.alpha(inP * (1 - out), () => {
    g.card(x, y, w, h, 18);
    // header
    g.dot(x + 40, y + 46, 7, C.brand);
    g.alpha(.25 + .25 * Math.sin(t * 6), () => g.dot(x + 40, y + 46, 14, C.light));
    g.label('Reading', x + 64, y + 47, C.brand, 21);
    const idf = font(700, 28, 'mono');
    g.text('ID-105', x + w - 36, y + 47, idf, C.ink, 'right');
    g.label('Elevations', x + w - 36 - g.width('ID-105', idf) - 18, y + 48, C.ink3, 19, 'right', 500);
    const pw = g.pill('VECTOR TEXT', x + 36, y + 104, C.brand, C.tint, { mono: true, size: 19, w: 700 });
    g.text(TXT.direct, x + 36 + pw + 18, y + 105, font(500, 25), C.ink2);
    g.line(x + 28, y + 148, x + w - 28, y + 148, C.line, 1.5);
    const hy = y + 182;
    COLS.forEach(([s, cx, al]) => g.text(s, x + cx, hy, font(600, 19, 'mono'), C.ink4, al, 2));
    const list = WORDS.filter(w => t >= w.tw);
    g.clip(x + 14, hy + 16, w - 28, ROWS * RH + 4, () => {
      for (let j = 0; j < ROWS && j < list.length; j++) {
        const wd = list[list.length - 1 - j], age = t - wd.tw;
        const slide = 1 - ease(clamp(age / .18));
        const ry = hy + 18 + RH * (j + .5) - slide * RH;
        const hl = Math.exp(-age * 5);
        if (hl > .02) g.alpha(hl, () => g.box(x + 18, ry - RH / 2 + 3, w - 36, RH - 6, 8, C.tint));
        g.alpha(1 - j / (ROWS + 1.5), () => {
          const tx = wd.text.length > 13 ? wd.text.slice(0, 12) + '…' : wd.text;
          g.text(tx, x + COLS[0][1], ry, font(wd.tag ? 700 : 600, 27, 'mono'), wd.tag ? C.brand : C.ink);
          [wd.x0, wd.y0, wd.x1, wd.y1].forEach((v, c) => g.text(v.toFixed(1), x + COLS[c + 1][1], ry, font(500, 26, 'mono'), C.ink2, 'right'));
        });
      }
    });
    if (!list.length) g.text(TXT.waiting, x + 36, hy + 18 + RH * .5, font(500, 25, 'mono'), C.ink4);
  });
}

// ── counters strip (real counts) ───────────────────────────────────────────
function counters(ctx, t) {
  const inP = ease(prog(t, 6.75, 7.8)), out = easeIn(prog(t, 13.4, 14.1));
  if (inP <= 0 || out >= 1) return;
  const g = pen(ctx), { x, w, h } = CNT, y = CNT.y + (1 - inP) * 70 + out * 60;
  g.alpha(inP * (1 - out), () => {
    g.card(x, y, w, h, 18);
    const n = WORDS.filter(wd => t >= wd.tw).length, ch = WORDS.reduce((s, wd) => s + (t >= wd.tw ? wd.text.length : 0), 0);
    const cw = w / 3;
    const stat = (v, lab, i, color) => {
      const cx = x + cw * i + 44;
      g.text(String(v), cx, y + 88, font(700, 100, 'display'), color, 'left', -2);
      g.label(lab, cx + 4, y + 158, C.ink3, 20);
      if (i) g.line(x + cw * i, y + 34, x + cw * i, y + h - 34, C.line, 1.5);
    };
    stat(n, 'Words', 0, n === N_WORDS ? C.brand : C.ink);
    stat(ch, 'Characters', 1, ch === N_CHARS ? C.brand : C.ink);
    stat(N_SHEETS, 'Sheets in set', 2, C.ink);
  });
}

// ── scanned page: read tile by tile ────────────────────────────────────────
const SCANNED = ARCH[3] ?? ARCH[0];
const RASTER = [9000, 6960], TILE = 1800, OVER = 120, STRIDE = TILE - OVER;
const TCOLS = Math.ceil((RASTER[0] - OVER) / STRIDE), TROWS = Math.ceil((RASTER[1] - OVER) / STRIDE), NT = TCOLS * TROWS;
const TILES = [10.9, 13.1];
function scanCard(ctx, t) {
  const inP = ease(prog(t, 10.2, 11.0)), out = easeIn(prog(t, 13.35, 14.0));
  if (inP <= 0 || out >= 1) return;
  const g = pen(ctx), { w, h } = SCARD, x = SCARD.x + (1 - inP) * 90, y = SCARD.y + out * 70;
  g.alpha(inP * (1 - out), () => {
    g.card(x, y, w, h, 18);
    g.pill('SCANNED PAGE', x + 28, y + 46, C.slate, C.slateT, { mono: true, size: 19, w: 700 });
    g.text(TXT.tiles, x + 28, y + 92, font(500, 25), C.ink2);
    // page thumbnail
    const tw = w - 76, th = tw * 495 / 640, tx = x + 38, ty = y + 116;
    const im = img(SCANNED.thumb);
    ctx.save(); ctx.shadowColor = 'rgba(20,22,26,.14)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 4; ctx.fillStyle = '#fff'; ctx.fillRect(tx, ty, tw, th); ctx.restore();
    if (im) ctx.drawImage(im, tx, ty, tw, th);
    ctx.strokeStyle = C.line; ctx.lineWidth = 1; ctx.strokeRect(tx + .5, ty + .5, tw - 1, th - 1);
    const sc = tw / RASTER[0], cur = NT * prog(t, ...TILES), done = Math.floor(cur);
    for (let i = 0; i < NT && i <= done; i++) {
      const c = i % TCOLS, r = Math.floor(i / TCOLS);
      const rx = tx + c * STRIDE * sc, ry = ty + r * STRIDE * sc, rw = Math.min(TILE, RASTER[0] - c * STRIDE) * sc, rh = Math.min(TILE, RASTER[1] - r * STRIDE) * sc;
      const live = i === done && done < NT;
      ctx.fillStyle = live ? 'rgba(27,77,143,.24)' : 'rgba(127,168,221,.17)';
      ctx.fillRect(rx, ry, rw, rh);
      ctx.strokeStyle = live ? C.brand : 'rgba(27,77,143,.4)'; ctx.lineWidth = live ? 2.2 : 1.2;
      ctx.strokeRect(rx + .5, ry + .5, rw - 1, rh - 1);
    }
    // facts
    const nShown = String(Math.min(NT, done + (done < NT ? 1 : 0))), nf = font(700, 64, 'display');
    const fy = ty + th + 46;
    g.text(nShown, x + 28, fy, nf, C.ink, 'left', -1);
    g.text(`/ ${NT} tiles`, x + 28 + g.width(nShown, nf, -1) + 12, fy + 8, font(500, 24, 'mono'), C.ink3);
    g.line(x + 28, fy + 40, x + w - 28, fy + 40, C.line, 1.5);
    const fact = (a, b, yy) => { g.label(a, x + 28, yy, C.ink3, 19); g.text(b, x + w - 28, yy, font(600, 24, 'mono'), C.ink, 'right'); };
    fact('Tile', '1800 px', fy + 70);
    fact('Overlap', '120 px', fy + 100);
  });
}

// ── loupe: characters → word → record; grows out of the word on the sheet ──
const LK = 8.2;
const CHAR_W = [.47, .2, .33];                               // W - 2 advance ratios in the drawing's font
function loupe(ctx, t, P) {
  if (!HOOKW) return;
  const inP = ease(prog(t, 9.6, 10.35)), out = easeIn(prog(t, 13.35, 13.95));
  if (inP <= 0 || out >= 1) return;
  const g = pen(ctx), a = clamp(inP * 2.5) * (1 - out);
  const [wx, wy, ww, wh] = P.r([HOOKW.x0 - 2, HOOKW.y0 - 2, HOOKW.x1 + 2, HOOKW.y1 + 2]);
  // the card's rect grows from the word's box to its slot
  const L = { x: lerp(wx, LOUPE.x, inP), y: lerp(wy, LOUPE.y, inP) + out * 70, w: lerp(ww, LOUPE.w, inP), h: lerp(wh, LOUPE.h, inP) };
  const imgH = 318, dx = L.x - LOUPE.x + (L.w - LOUPE.w) / 2, dy = L.y - LOUPE.y + (L.h - LOUPE.h) / 2;
  const hx = wx + ww / 2;
  ctx.save(); ctx.globalAlpha *= a;
  // the word on the sheet and the leader down to the loupe
  ctx.strokeStyle = C.brand; ctx.lineWidth = 2.4; ctx.strokeRect(wx, wy, ww, wh);
  if (inP > .6) {
    const la = prog(inP, .6, 1);
    ctx.save(); ctx.globalAlpha *= la; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(hx, wy + wh); ctx.lineTo(hx, L.y); ctx.stroke();
    g.dot(hx, L.y, 5, C.brand);
    ctx.restore();
  }
  g.card(L.x, L.y, L.w, L.h, lerp(4, 18, inP), { lift: 1.15 });
  g.clip(L.x + 1, L.y + 1, L.w - 2, L.h - 2, () => {
    ctx.translate(dx, dy);
    const X = LOUPE.x, Y = LOUPE.y, LW = LOUPE.w;
    ctx.globalAlpha *= clamp((inP - .25) / .5);
    // the macro view, through the same camera function as the hook
    g.clip(X + 1, Y + 1, LW - 2, imgH, () => {
      ctx.save(); ctx.translate(X + LW / 2 - W / 2, Y + imgH / 2 - H / 2);
      const Q = drawSheetCam(ctx, S, { cx: (HOOKW.x0 + HOOKW.x1) / 2, cy: (HOOKW.y0 + HOOKW.y1) / 2 - 1.2, k: LK });
      const merge = inOut(prog(t, 10.85, 11.35));
      const tot = HOOKW.x1 - HOOKW.x0; let acc = HOOKW.x0;
      [...HOOKW.text].forEach((chr, i) => {
        const cw = tot * (CHAR_W[i] ?? 1 / HOOKW.text.length), cA = ease(prog(t, 10.15 + i * .2, 10.45 + i * .2));
        const b0 = [acc, HOOKW.y0, acc + cw, HOOKW.y1]; acc += cw;
        const b = b0.map((v, j) => lerp(v, [HOOKW.x0, HOOKW.y0, HOOKW.x1, HOOKW.y1][j], merge));
        const [qx, qy, qw, qh] = Q.r(b);
        ctx.save(); ctx.globalAlpha *= cA * (1 - merge * .999);
        ctx.fillStyle = 'rgba(127,168,221,.2)'; ctx.fillRect(qx + 3, qy, qw - 6, qh);
        ctx.strokeStyle = C.brand; ctx.lineWidth = 2.6; ctx.strokeRect(qx + 3, qy, qw - 6, qh);
        g.pill(chr, qx + qw / 2, i % 2 ? qy + qh + 26 : qy - 26, '#fff', C.brand, { mono: true, size: 20, w: 700, align: 'center' });
        ctx.restore();
      });
      if (merge > 0) {
        const [qx, qy, qw, qh] = Q.r([HOOKW.x0 - 1, HOOKW.y0 - 1, HOOKW.x1 + 1, HOOKW.y1 + 1]);
        ctx.save(); ctx.globalAlpha *= merge;
        ctx.fillStyle = 'rgba(127,168,221,.24)'; ctx.fillRect(qx, qy, qw, qh);
        ctx.strokeStyle = C.brand; ctx.lineWidth = 3.4; ctx.strokeRect(qx, qy, qw, qh);
        ctx.lineWidth = 5; ctx.beginPath();
        [[qx, qy, 1, 1], [qx + qw, qy, -1, 1], [qx, qy + qh, 1, -1], [qx + qw, qy + qh, -1, -1]].forEach(([px, py, ex, ey]) => { ctx.moveTo(px + ex * 20, py); ctx.lineTo(px, py); ctx.lineTo(px, py + ey * 20); });
        ctx.stroke();
        ctx.restore();
      }
      ctx.restore();
    });
    g.line(X + 1, Y + imgH + .5, X + LW - 1, Y + imgH + .5, C.line, 1.5);
    // the record: text exactly as printed, bbox exactly where it sits, the sheet
    const r1 = ease(prog(t, 11.1, 11.6)), r2 = ease(prog(t, 11.9, 12.4));
    const ry1 = Y + imgH + 42, ry2 = Y + imgH + 112;
    g.label('Text', X + 30, ry1 - 4, C.ink4, 18);
    g.label('Bbox  ·  pt', X + 30, ry2 - 14, C.ink4, 18);
    g.alpha(r1, () => {
      g.text('"' + HOOKW.text + '"', X + 110, ry1 - 3, font(700, 32, 'mono'), C.ink);
      const pw = g.pill('ID-105', X + LW - 30, ry1 - 4, C.brand, C.tint, { mono: true, size: 19, w: 700, align: 'right' });
      g.label('Sheet', X + LW - 30 - pw - 16, ry1 - 4, C.ink4, 18, 'right');
    });
    g.alpha(r2, () => {
      const vals = [HOOKW.x0, HOOKW.y0, HOOKW.x1, HOOKW.y1].map(v => v.toFixed(1));
      g.text(`[ ${vals.join(',  ')} ]`, X + 30, ry2 + 24, font(600, 27, 'mono'), C.brand);
    });
  });
  ctx.restore();
}

// ── act ────────────────────────────────────────────────────────────────────
function draw(ctx, t) {
  // the loop seam: nothing but the hook shot
  if (t <= SEAM) { drawSheetCam(ctx, HOOK.sheet, hookCamAt(t)); return; }
  const V = camAt(t);
  ctx.save();
  if (V.roll) { ctx.translate(W / 2, H / 2); ctx.rotate(V.roll); ctx.translate(-W / 2, -H / 2); }
  column(ctx, V, t);
  // soft paper shadow once the sheet's edges come into view
  const sa = clamp((1.15 - V.k) / .5);
  if (sa > 0) {
    ctx.save(); ctx.globalAlpha *= sa * (1 - .6 * ease(prog(t, 13.6, 15.2)));
    ctx.shadowColor = 'rgba(20,22,26,.2)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 18;
    ctx.fillStyle = '#fff'; ctx.fillRect(V.ox, V.oy, S.pt[0] * V.k, S.pt[1] * V.k); ctx.restore();
  }
  const P = drawSheetSoftV(ctx, S, V);
  overlays(ctx, P, t);
  ctx.restore();
  readerCard(ctx, t);
  counters(ctx, t);
  scanCard(ctx, t);
  loupe(ctx, t, P);
}

export default {
  draw,
  mb: t => (t > 2.2 && t < 7.4) || t > 13.7 ? 8 : 1,
};
