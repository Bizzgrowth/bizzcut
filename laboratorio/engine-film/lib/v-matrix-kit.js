// Vertical cut (1080×1920) — layout shared by scenes/v/e5-matrix.js and scenes/v/e6-second.js: the big Verified %
// and the claim strip (59 items × 5 links, qty apart) wrapped into three bands of 20 items, so the last frame of
// "matrix" and the first frame of "second" are the same picture (the % lands on the music's impact).
import { C, font } from './brand.js';
import { pen } from './ui.js';
import { LINKS5, N_ITEMS } from './matrix-kit.js';

export const V_NUM = { x: 540, y: 404, size: 300 };          // the big percentage (centre)
export const V_LABEL_Y = 184;                                 // "Verified" above it
export const V_SUB_Y = 614;                                   // "281 confirmed / 295 claimed"
// camera at the end of "matrix" = at the start of "second" (before its impact kick)
export const V_CAM_END = { x: 540, y: 960, zoom: 1.04 };

// the strip card: band b holds items 20b … 20b+19; inside a band, rows = the five links, then Qty (measured apart)
export const V_STRIP = {
  x: 60, y: 700, w: 960, h: 800,
  per: 20, x0: 234, pitch: 38.3, cell: 28,
  y0: 772, row: 34, qtyGap: 18, band: 254, labelX: 94,
};
export const vBandY = b => V_STRIP.y0 + b * V_STRIP.band;
export const vStripXY = (i, j) => {
  const b = Math.floor(i / V_STRIP.per), c = i % V_STRIP.per;
  return [V_STRIP.x0 + c * V_STRIP.pitch, vBandY(b) + j * V_STRIP.row + (j === 5 ? V_STRIP.qtyGap : 0)];
};
export const V_BANDS = Math.ceil(N_ITEMS / V_STRIP.per);

// the strip card + its row labels
export function vStripFrame(ctx, a = 1, { qty = 1, labels = 1 } = {}) {
  const g = pen(ctx), S = V_STRIP;
  g.alpha(a, () => {
    g.card(S.x, S.y, S.w, S.h, 16, { lift: .8 });
    g.alpha(labels, () => {
      g.label(`${N_ITEMS} items × 5 links`, S.labelX - 4, S.y + 34, C.brand, 18);
      g.text('every claim', S.x + S.w - 34, S.y + 34, font(500, 20), C.ink3, 'right');
      for (let b = 0; b < V_BANDS; b++) {
        const y = vBandY(b);
        LINKS5.forEach((l, j) => g.text(l, S.labelX, y + j * S.row, font(600, 18), b ? C.ink3 : C.ink2));
        g.alpha(qty, () => {
          ctx.save(); ctx.setLineDash([4, 6]);
          const ly = y + 4 * S.row + (S.row + S.qtyGap) / 2;
          g.line(S.labelX, ly, S.x + S.w - 30, ly, C.lineS); ctx.restore();
          g.text('Qty', S.labelX, y + 5 * S.row + S.qtyGap, font(600, 18), C.ink4);
        });
      }
    });
  });
}
