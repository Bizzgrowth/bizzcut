const { W, abrir, clic } = require('./comun_cap');
const B = 'http://127.0.0.1:5190', P = 'tomas-dayanne-363cf0b1';
const api = async (m, u, b) => { const r = await fetch(B + u, { method: m, headers: { 'content-type': 'application/json' }, body: b ? JSON.stringify(b) : undefined }); return r.json(); };
const espera = async () => { for (let i = 0; i < 120; i++) { const p = (await api('GET', '/api/projects'))[0]; if (!p.job || p.job.state === 'done') return; await W(2000); } };
async function foto(page, nombre, t, tab = /^Transcript$/) {
  await abrir(page, B); await page.keyboard.press('Escape'); await W(300);
  await clic(page, tab); await W(1200);
  const g = await page.evaluate(() => { const r = document.querySelector('.ruler-canvas').getBoundingClientRect(); const p = document.querySelector('.ruler-pps'); return { x: r.x, y: r.y, h: r.height, pps: parseFloat(p.textContent) }; });
  await page.mouse.click(g.x + t * g.pps + 1, g.y + g.h / 2); await page.mouse.move(5, 5); await W(3500);
  const geo = await page.evaluate(() => { const q = s => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height].map(Math.round); };
    return { stage: q('.stage'), timeline: q('.timeline'), chat: q('.chat-column'), wave: q('.wave-canvas'), ruler: q('.ruler-canvas') }; });
  require('fs').writeFileSync(`cap/${nombre}.json`, JSON.stringify({ t, pps: g.pps, ...geo }));
  await shot_(nombre);
}
let shot_;
module.exports = async (page, shot, base) => {
  shot_ = shot;
  const solo = process.env.SOLO;
  await api('POST', `/api/projects/${P}/revert`, { rev: 4 }); await W(1500); await espera();
  await foto(page, 'e0', 4.72);
  await api('POST', `/api/projects/${P}/revert`, { rev: 5 }); await W(1500); await espera();
  await foto(page, 'e1', 1.0);
  await api('POST', `/api/projects/${P}/edits`, { summary: 'subtitulos', ops: [{ op: 'add', fx: 'captions', start: 0, end: 27.5 }] });
  await foto(page, 'e2', 1.0);
  await api('POST', `/api/projects/${P}/edits`, { summary: 'zooms', ops: [[2.1, 3.6], [9.2, 10.4], [16.9, 18.4], [22.1, 23.6]].map(([a, b]) => ({ op: 'add', fx: 'punch-in', start: a, end: b })) });
  await foto(page, 'e3', 1.0);
  await api('POST', `/api/projects/${P}/edits`, { summary: 'transiciones', snap: true, ops: [['zoom-through', 4.733], ['zoom-out', 6.5], ['crash-zoom', 11.2], ['zoom-in', 14.133], ['zoom-through', 21.3]].map(([fx, at]) => ({ op: 'add', fx, start: at - 0.25, end: at + 0.25, params: { at } })) });
  await foto(page, 'e4', 1.0);
  await foto(page, 'e4_fx', 1.0, /^Effects$/);
  for (const t of [3.0, 5.2, 7.6]) await foto(page, 'e4_t' + t.toFixed(1), t);
};
