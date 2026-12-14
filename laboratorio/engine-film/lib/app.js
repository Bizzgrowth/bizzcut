// Shared BidFlow product surfaces, faithful to web/ (Sidebar.tsx + shell.css, InboxView, Lightbox,
// AskWidget, ScopeItem). Every act that shows the app uses these so the product looks the same throughout.
import { C, F, font, logoMark, bizz, blinkAt } from './brand.js';
import { clamp, ease, inOut, lerp, prog } from './core.js';
import { pen, icon } from './ui.js';
import { drawReal } from './real.js';
import { CHAIN } from './data.js';

export const SB_W = 252;

// ── sidebar (dark band) ────────────────────────────────────────────────────
const NAV = [
  ['Intake', [['Inbox', 'inbox'], ['Upload', 'upload']]],
  ['Pipeline', [['Trigger', 'spark'], ['Connections', 'drive'], ['Workflow', 'layers']]],
  ['Insights', [['Metrics', 'chart']]],
  ['Admin', [['Administration', 'gear']]],
];
export function sidebar(ctx, { x = 0, y = 0, h = 1080, active = 'Inbox', lit = [1, 1, 1], w = SB_W } = {}) {
  const g = pen(ctx);
  const band = ctx.createLinearGradient(0, y, 0, y + h);
  band.addColorStop(0, C.railTop); band.addColorStop(1, C.railBot);
  ctx.fillStyle = band; ctx.fillRect(x, y, w, h);
  g.clip(x, y, w, h, () => {
    logoMark(ctx, x + 22, y + 26, 26, lit, { dark: true });
    ctx.font = `600 22px ${F.serif}`; ctx.letterSpacing = '-0.7px'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
    ctx.fillStyle = '#f3f1ec'; ctx.fillText('Bid', x + 60, y + 40); const bw = ctx.measureText('Bid').width;
    ctx.fillStyle = C.light; ctx.fillText('Flow', x + 60 + bw, y + 40); ctx.letterSpacing = '0px';
    g.text('PLANS IN · SCOPE OUT', x + 23, y + 70, font(500, 9.5, 'mono'), 'rgba(243,241,236,.46)', 'left', 1.7);
    g.line(x + 12, y + 90, x + w - 12, y + 90, 'rgba(243,241,236,.09)');
    let yy = y + 116;
    NAV.forEach(([title, links]) => {
      g.text(title.toUpperCase(), x + 23, yy, font(500, 9.5, 'mono'), 'rgba(243,241,236,.46)', 'left', 1.7); yy += 22;
      links.forEach(([label, ic]) => {
        const on = label === active;
        if (on) {
          const gr = ctx.createLinearGradient(x + 12, 0, x + w - 12, 0); gr.addColorStop(0, 'rgba(127,168,221,.16)'); gr.addColorStop(1, 'rgba(127,168,221,.04)');
          g.box(x + 12, yy - 17, w - 24, 34, 7, gr); ctx.fillStyle = C.light; ctx.fillRect(x + 12, yy - 9, 2, 18);
        }
        icon[ic](ctx, x + 35, yy, 17, on ? C.light : 'rgba(243,241,236,.62)');
        g.text(label, x + 58, yy + .5, font(500, 14), on ? '#f3f1ec' : 'rgba(243,241,236,.72)');
        yy += 36;
      });
      yy += 14;
    });
    g.line(x + 12, y + h - 132, x + w - 12, y + h - 132, 'rgba(243,241,236,.09)');
    icon.user(ctx, x + 35, y + h - 104, 17, 'rgba(243,241,236,.62)'); g.text('Account', x + 58, y + h - 104, font(500, 14), 'rgba(243,241,236,.72)');
    g.text('DOORS · MILLWORK · MOLDINGS', x + 23, y + h - 56, font(500, 9, 'mono'), 'rgba(243,241,236,.3)', 'left', 1.4);
    g.text('SCHEDULES · ELEVATIONS · SOW', x + 23, y + h - 40, font(500, 9, 'mono'), 'rgba(243,241,236,.3)', 'left', 1.4);
  });
}

// app frame: sidebar + paper workspace. Returns the content rect.
export function appFrame(ctx, { active = 'Inbox', lit = [1, 1, 1] } = {}) {
  ctx.fillStyle = C.paper; ctx.fillRect(0, 0, 1920, 1080);
  sidebar(ctx, { active, lit });
  return { x: SB_W + 48, y: 40, w: 1920 - SB_W - 96, h: 1000 };
}

// page heading: eyebrow (mono) + title + optional right meta
export function pageHead(ctx, x, y, eyebrow, title, meta = '') {
  const g = pen(ctx);
  g.label(eyebrow, x, y, C.ink3, 12);
  g.text(title, x, y + 40, font(700, 32, 'display'), C.ink, 'left', -.4);
  if (meta) g.text(meta, 1920 - 48, y + 40, font(500, 14), C.ink3, 'right');
}

// ── inbox table ────────────────────────────────────────────────────────────
export const INBOX_COLS = [['Status', 0], ['Project', 168], ['Client', 520], ['Source', 760], ['Type', 860], ['Files', 1040], ['Received', 1110], ['Next step', 1230]];
export function inboxRow(ctx, x, y, w, r, { hl = 0, h = 56 } = {}) {
  const g = pen(ctx);
  if (hl > 0) g.alpha(hl, () => g.box(x, y, w, h, 6, C.tint));
  g.status(r.status, x + 16, y + h / 2, { size: 12 });
  g.text(r.project, x + 168, y + h / 2 - 1, font(600, 15), C.ink);
  g.text(r.client, x + 520, y + h / 2, font(500, 14), C.ink2);
  g.text(r.source, x + 760, y + h / 2, font(500, 14), C.ink2);
  g.text(r.type, x + 860, y + h / 2, font(500, 14), C.ink2);
  g.text(String(r.files), x + 1040, y + h / 2, font(500, 13, 'mono'), C.ink2);
  g.text(r.received, x + 1110, y + h / 2, font(500, 14), C.ink3);
  g.text(r.next, x + 1230, y + h / 2, font(600, 14), r.status === 'error' ? C.clay : r.status === 'done' ? C.ok : C.brand);
  g.line(x, y + h, x + w, y + h, C.line);
}
export function inboxHeader(ctx, x, y, w) {
  const g = pen(ctx);
  INBOX_COLS.forEach(([n, cx]) => g.label(n, x + 16 + (cx ? cx - 16 : 0), y, C.ink3, 11));
  g.line(x, y + 18, x + w, y + 18, C.lineS);
}

// ── chain dots: Room → Element → Material → Sheet → Elevation → Qty ────────
// states: 1 verified (green) · 2 needs review (amber) · 0 not confirmed (grey); q = how many have resolved
export function chainDots(ctx, x, y, states, { size = 22, gap = 8, q = 6, labels = false } = {}) {
  const g = pen(ctx);
  states.forEach((st, i) => {
    const cx = x + i * (size + gap) + size / 2, on = i < q;
    const [fg, bg] = !on ? [C.ink4, C.track] : st === 1 ? ['#fff', C.ok] : st === 2 ? ['#fff', '#c48a2c'] : [C.ink3, C.slateT];
    g.dot(cx, y, size / 2, bg);
    g.text(CHAIN[i][0], cx, y + .5, font(700, size * .5, 'mono'), fg, 'center');
    if (labels) g.text(CHAIN[i], cx, y + size, font(500, 11), C.ink3, 'center');
  });
  return states.length * (size + gap) - gap;
}

// ── scope item row (ScopeItem.tsx) ─────────────────────────────────────────
export function scopeItem(ctx, x, y, w, it, { q = 6, hl = 0 } = {}) {
  const g = pen(ctx), h = 92;
  if (hl > 0) g.alpha(hl, () => g.box(x - 10, y - 6, w + 20, h + 4, 8, C.tint));
  g.text(String(it.n).padStart(2, '0'), x, y + 22, font(600, 13, 'mono'), C.ink3);
  g.text(it.desc, x + 38, y + 22, font(600, 17), C.ink);
  let cx = x + 38;
  it.spec.forEach(s => { cx += g.pill(s, cx, y + 56, C.ink2, C.slateT, { mono: true, size: 12, w: 600 }) + 8; });
  g.text(`${it.qty}`, cx + 10, y + 56, font(600, 15, 'mono'), C.ink); const qw = g.width(`${it.qty}`, font(600, 15, 'mono'));
  g.text(it.unit, cx + 16 + qw, y + 57, font(500, 12, 'mono'), C.ink3);
  g.text(`${it.plan} ↗`, cx + 70 + qw, y + 56, font(600, 14), C.brand);
  if (it.elev) g.text(`${it.elev} ↗`, cx + 150 + qw, y + 56, font(600, 14), C.brand);
  if (it.vif) g.pill('VIF', cx + 236 + qw, y + 56, C.amber, C.amberT, { size: 11, mono: true });
  const st = q < 6 ? 'notchecked' : it.status === 'verified' ? 'verified' : 'review';
  g.status(st, x + w, y + 22, { align: 'right', size: 12, label: q < 6 ? 'Checking…' : undefined });
  chainDots(ctx, x + w - 6 * 30 + 8, y + 58, it.chain, { size: 20, gap: 10, q });
  g.line(x, y + h - 4, x + w, y + h - 4, C.line);
  return h;
}

// ── viewer (Lightbox.tsx): dark chrome, sheet, toolbar, thumbnail strip ────
// view = { cx, cy, zoom } in sheet points (centre of the screen area) — zoom 1 = fit
export function viewerChrome(ctx, x, y, w, h, s, { index = 12, total = 63, zoom = 1, search = null } = {}) {
  const g = pen(ctx);
  g.box(x, y, w, h, 12, '#15181c');
  // top bar
  g.pill(s.cls, x + 22, y + 30, '#fff', s.cls === 'PLAN' ? C.brand : s.cls === 'ELEV' ? C.ok : C.violet, { size: 11, mono: true });
  g.text(s.no, x + 92, y + 30, font(600, 15, 'mono'), '#f3f1ec');
  g.text(s.title, x + 162, y + 30, font(500, 14), 'rgba(243,241,236,.72)');
  g.text(`${index} / ${total}`, x + w - 300, y + 30, font(500, 13, 'mono'), 'rgba(243,241,236,.6)', 'right');
  g.text('Open PDF ↗', x + w - 196, y + 30, font(600, 13), C.light);
  icon.close(ctx, x + w - 34, y + 30, 16, 'rgba(243,241,236,.8)');
  // zoom controls bottom-right
  const zx = x + w - 236, zy = y + h - 130;
  g.box(zx, zy, 206, 38, 19, 'rgba(255,255,255,.08)');
  icon.minus(ctx, zx + 26, zy + 19, 16, '#f3f1ec'); icon.plus(ctx, zx + 180, zy + 19, 16, '#f3f1ec');
  g.text(`${zoom.toFixed(2)}×`, zx + 103, zy + 19.5, font(600, 13, 'mono'), '#f3f1ec', 'center');
}
// the sheet inside the viewer at a given zoom/centre (pt). Returns the placement for overlays.
export function viewerSheet(ctx, x, y, w, h, s, { cx = s.pt[0] / 2, cy = s.pt[1] / 2, zoom = 1, blur = 0 } = {}) {
  const fit = Math.min((w - 40) / s.pt[0], (h - 40) / s.pt[1]), k = fit * zoom;
  const ox = x + w / 2 - cx * k, oy = y + h / 2 - cy * k;
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
  if (blur > .3) ctx.filter = `blur(${blur}px)`;
  drawReal(ctx, s, ox, oy, s.pt[0] * k);
  ctx.restore();
  return { k, ox, oy, p: (px, py) => [ox + px * k, oy + py * k], r: ([a, b, c, d]) => [ox + a * k, oy + b * k, (c - a) * k, (d - b) * k] };
}

// search hit frame on a sheet: amber fill, orange border; current = thick orange with ping
export function hitBox(ctx, r, { current = false, ping = 0, a = 1, pad = 4 } = {}) {
  const g = pen(ctx), [x, y, w, h] = r;
  g.alpha(a, () => {
    g.box(x - pad, y - pad, w + pad * 2, h + pad * 2, 3, current ? 'rgba(255,122,0,.14)' : C.hit, current ? C.hitNow : C.hitLine, current ? 3 : 1.5);
    if (ping > 0 && ping < 1) { ctx.save(); ctx.globalAlpha *= 1 - ping; g.box(x - pad - ping * 24, y - pad - ping * 24, w + (pad + ping * 24) * 2, h + (pad + ping * 24) * 2, 6, null, C.hitNow, 2.5); ctx.restore(); }
  });
}

// ── Bizz dock (AskWidget.tsx) ──────────────────────────────────────────────
export function bizzHeader(ctx, x, y, w, t, { busy = false, look = null, talk = 0 } = {}) {
  const g = pen(ctx);
  bizz(ctx, x + 44, y + 44, 74, { look, talk, blink: blinkAt(t) });
  g.text('Bizz', x + 92, y + 32, font(700, 22, 'display'), C.ink);
  g.text(busy ? 'Working on it…' : 'Your BidFlow assistant', x + 92, y + 58, font(500, 14), C.ink3);
  g.pill('Looking at: this request', x + w - 18, y + 44, C.brand, C.tint, { align: 'right', size: 11, mono: true });
  g.line(x, y + 88, x + w, y + 88, C.line);
}
export function userBubble(ctx, x, w, y, s, a = 1) {
  const g = pen(ctx), f = font(600, 16), bw = Math.min(w - 60, g.width(s, f) + 36);
  g.alpha(a, () => { g.box(x + w - bw, y, bw, 44, 14, C.brand); g.text(s, x + w - bw + 18, y + 23, f, '#fff'); });
  return 44;
}
export function workingDots(ctx, x, y, t) {
  const g = pen(ctx);
  for (let k = 0; k < 3; k++) g.dot(x + k * 16, y - Math.max(0, Math.sin(t * 7 - k * .9)) * 6, 4.5, C.light);
  g.text('Working on it…', x + 56, y, font(500, 15), C.ink3);
}

// ── cursor path helper: keys [t, x, y]; holds at each key, glides between ──
export function pointer(keys, t) {
  let i = 0;
  while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
  const [t0, x0, y0] = keys[i], [t1, x1, y1] = keys[i + 1], u = inOut(prog(t, t0, t1));
  // slight arc so the path feels hand-driven
  const arc = Math.sin(u * Math.PI) * Math.min(60, Math.hypot(x1 - x0, y1 - y0) * .08);
  return [lerp(x0, x1, u) + arc * .3, lerp(y0, y1, u) - arc];
}
export const pressAt = (t, clicks) => Math.max(0, ...clicks.map(c => prog(t, c - .06, c) * (1 - prog(t, c + .05, c + .22))));
export const rippleAt = (t, clicks) => { for (const c of clicks) { const p = prog(t, c, c + .55); if (p > 0 && p < 1) return [p, c]; } return null; };
