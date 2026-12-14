// Subtítulos de dos niveles (estilo medido en el reel de referencia): palabra clave amarilla en degradado + palabras de
// apoyo blancas al ~50 %. El MISMO código pinta la vista previa del navegador y la capa con alfa de la exportación
// (motor/exportar.py la renderiza con kit/herramientas/render.js --alfa), así lo que se ve es lo que sale.
// Coordenadas en px del formato de salida (1080x1920 en vertical). Cada grupo: {antes, clave, despues, x, y_clave,
// alin: izq|der|centro, tam_clave, pildora, halo, v0, v1}.
(function (raiz) {
  const base = (document.currentScript && document.currentScript.src) ? document.currentScript.src.replace(/[^/]*$/, '') : '';
  if (!document.getElementById('sub-estilo')) {
    const st = document.createElement('style');
    st.id = 'sub-estilo';
    st.textContent = `
@font-face { font-family: "Montserrat"; src: url("${base}fuentes/montserrat-var.ttf"); font-weight: 100 900; }
.kg { position: absolute; opacity: 0; transform: translateX(-50%); pointer-events: auto; }
.kg-in { display: flex; flex-direction: column; gap: 0; }
.kg-in.pild { background: rgba(12, 12, 14, .58); border-radius: 28px; padding: 10px 26px 14px; margin: -10px -26px -14px; }
.kg-k { font-family: "Montserrat"; font-weight: 800; letter-spacing: -0.025em; white-space: nowrap;
  background: linear-gradient(180deg, #FED174 0%, #F6C03C 55%, #EFB31B 100%); -webkit-background-clip: text; background-clip: text; color: transparent;
  filter: drop-shadow(0 2px 2px rgba(0, 0, 0, .55)) drop-shadow(0 4px 12px rgba(0, 0, 0, .55)); padding: 0 4px; }
.kg-s { font-family: "Montserrat"; font-weight: 600; color: #fff; white-space: nowrap; text-shadow: 0 1px 2px rgba(0, 0, 0, .6), 0 2px 10px rgba(0, 0, 0, .6); padding: 0 4px; }
.kg-in.halo .kg-k { filter: drop-shadow(0 2px 2px rgba(0, 0, 0, .65)) drop-shadow(0 0 14px rgba(0, 0, 0, .8)) drop-shadow(0 0 28px rgba(0, 0, 0, .55)); }
.kg-in.halo .kg-s { text-shadow: 0 1px 2px rgba(0, 0, 0, .7), 0 0 12px rgba(0, 0, 0, .85), 0 0 24px rgba(0, 0, 0, .6); }`;
    document.head.appendChild(st);
  }
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const E = {
    p2o: u => 1 - (1 - u) ** 2,
    p3o: u => 1 - (1 - u) ** 3,
    back: (u, s = 2) => 1 + (s + 1) * (u - 1) ** 3 + s * (u - 1) ** 2,
  };
  const esc = s => String(s || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

  /** Crea los grupos dentro de `cont` (un div de W x H px). Devuelve { en(t), grupos, el(id) }. */
  function montar(cont, grupos, { W = 1080 } = {}) {
    cont.querySelectorAll('.kg').forEach(e => e.remove());
    const els = grupos.map((g, i) => {
      let tk = g.tam_clave || 118;
      const tp = () => Math.round(tk * 0.5), hp = () => tp() * 1.08;
      const d = document.createElement('div');
      d.className = 'kg';
      d.dataset.id = g.id || 'g' + i;
      const al = { izq: 'flex-start', der: 'flex-end', centro: 'center' }[g.alin || 'centro'];
      const ta = { izq: 'left', der: 'right', centro: 'center' }[g.alin || 'centro'];
      const linea = (txt, cls, tam, lh) => (txt ? `<div class="${cls}" style="font-size:${tam}px;line-height:${lh}px">${esc(txt)}</div>` : '');
      const pintar = () => {
        d.innerHTML = `<div class="kg-in${g.pildora ? ' pild' : ''}${g.halo ? ' halo' : ''}" style="align-items:${al};text-align:${ta};transform-origin:50% 60%">` +
          linea(g.antes, 'kg-s', tp(), hp()) + linea(g.clave, 'kg-k', tk, tk) + linea(g.despues, 'kg-s', tp(), hp()) + '</div>';
        d.style.left = (g.x ?? W / 2) + 'px';
        d.style.top = ((g.y_clave ?? 1150) - (g.antes ? hp() : 0)) + 'px';
      };
      pintar();
      cont.appendChild(d);
      const k = d.querySelector('.kg-k');                 // la clave nunca pasa del 80 % del ancho: se reduce hasta caber
      if (k && k.getBoundingClientRect().width / (cont.getBoundingClientRect().width / W || 1) > 0.8 * W) {
        const w = k.offsetWidth; tk = Math.floor(tk * 0.8 * W / w); pintar();
      }
      return { g, d, inn: d.querySelector('.kg-in'), k: d.querySelector('.kg-k') };
    });
    function en(t) {
      for (const { g, d, inn, k } of els) {
        const vis = t >= g.v0 && t < g.v1;
        d.style.opacity = vis ? 1 : 0;
        d.style.pointerEvents = vis ? 'auto' : 'none';
        if (!vis) continue;
        const u = clamp((t - g.v0) / 0.1, 0, 1), e = E.p3o(u);
        inn.style.transform = `scale(${0.86 + 0.14 * e})`;
        inn.style.opacity = e;
        inn.style.filter = u < 1 ? `blur(${10 * (1 - e)}px)` : 'none';
        if (k) {
          const r = t - g.v0;                              // pop de la clave: 0,92 → 1,06 (70 ms) → 1 (90 ms)
          const s = r < 0.07 ? 0.92 + 0.14 * E.p2o(clamp(r / 0.07, 0, 1)) : r < 0.16 ? 1.06 - 0.06 * E.back(clamp((r - 0.07) / 0.09, 0, 1)) : 1;
          k.style.transform = `scale(${s})`;
        }
      }
    }
    return { en, grupos: els, el: id => (els.find(x => x.g.id === id) || {}).d };
  }
  raiz.Subtitulos = { montar };
})(window);
