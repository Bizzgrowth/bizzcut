// Línea de tiempo del Estudio: matemática compartida por el navegador (vista previa), el servidor y el CLI.
// El proyecto guarda los tramos en tiempo de la FUENTE; el tiempo editado se calcula aquí, siempre en fotogramas enteros
// (igual que kit/editor/mlt.py: sin solapes por redondeo). motor/proyecto.py replica estas mismas funciones en Python.
(function (raiz) {
  const L = {};
  L.CURVAS = {
    out: u => 1 - (1 - u) ** 3,
    inout: u => (u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2),
    lineal: u => u,
  };
  L.ADELANTO = 2 / 30;          // los subtítulos entran 2 f antes de oírse (medido en la referencia)

  /** Tramos con e_in/e_out (s editados) y fotogramas, en orden. */
  L.tramos = (p) => {
    const fps = p.fps || 30;
    let n = 0;
    return (p.tramos || []).map((t, k) => {
      const largo = Math.max(1, Math.round(t.out * fps) - Math.round(t.in * fps));
      const r = { ...t, k, f_in: n, f_out: n + largo, e_in: n / fps, e_out: (n + largo) / fps };
      n += largo;
      return r;
    });
  };
  L.duracion = (p) => { const ts = L.tramos(p); return ts.length ? ts[ts.length - 1].e_out : 0; };

  /** Tramo activo en el instante editado t. */
  L.tramoEn = (ts, t) => ts.find(d => t >= d.e_in && t < d.e_out) || (t >= (ts[ts.length - 1] || {}).e_out ? ts[ts.length - 1] : null);

  /** Tiempo de la fuente → tiempo editado (null si ese instante está cortado). */
  L.aEditado = (ts, medio, tb) => {
    const d = ts.find(d => d.medio === medio && tb >= d.in - 0.02 && tb <= d.out + 0.02);
    return d ? d.e_in + Math.min(Math.max(tb - d.in, 0), d.e_out - d.e_in) : null;
  };

  /** Escala del tramo en el instante relativo tr (lista [[t, s, curva], ...] como mlt.Edicion). */
  L.escala = (esc, tr) => {
    if (!esc || !esc.length) return 1;
    let s = esc[0][1];
    for (let i = 1; i < esc.length; i++) {
      const [t0, s0] = esc[i - 1], [t1, s1, cv] = esc[i];
      if (tr >= t1) { s = s1; continue; }
      if (tr <= t0) break;
      s = cv === 'corte' ? s0 : s0 + (s1 - s0) * (L.CURVAS[cv] || L.CURVAS.lineal)((tr - t0) / Math.max(1e-6, t1 - t0));
      break;
    }
    return s;
  };

  /** Grupos de subtítulos con t0/t1 editados (a partir de sus palabras) e intervalo visible [v0, v1). */
  L.grupos = (p, palabras) => {
    const ts = L.tramos(p);
    const gs = ((p.subtitulos || {}).grupos || []).map(g => {
      const ws = (palabras[g.medio] || []);
      const a = ws[g.p0], b = ws[g.p1];
      let t0 = g.t0, t1 = g.t1;                         // grupos libres (sin palabras) traen su tiempo editado
      if (a && b) { t0 = L.aEditado(ts, g.medio, a.start); t1 = L.aEditado(ts, g.medio, b.end); }
      return { ...g, t0, t1 };
    }).filter(g => g.t0 != null && g.t1 != null).sort((x, y) => x.t0 - y.t0);
    gs.forEach((g, i) => {
      const sig = gs[i + 1];
      g.v0 = g.t0 - L.ADELANTO;
      g.v1 = Math.min(sig ? sig.t0 - L.ADELANTO : g.t1 + 0.5, g.t1 + 0.6);
    });
    return gs;
  };

  /** Palabras de un medio con su estado: dentro de qué tramo quedan (o cortadas). */
  L.palabrasEstado = (p, medio, ws) => {
    const ts = L.tramos(p).filter(d => d.medio === medio);
    return ws.map((w, i) => {
      const mid = (w.start + w.end) / 2;
      const d = ts.find(d => mid >= d.in && mid <= d.out);
      return { ...w, i, vivo: !!d, e: d ? d.e_in + (w.start - d.in) : null };
    });
  };

  L.fmt = (t) => {
    t = Math.max(0, t || 0);
    const cs = Math.floor(t * 100 + 1e-6), m = Math.floor(cs / 6000), s = Math.floor(cs / 100) % 60;
    return `${m}:${String(s).padStart(2, '0')}.${String(cs % 100).padStart(2, '0')}`;
  };

  if (typeof module !== 'undefined') module.exports = L; else raiz.Linea = L;
})(typeof window !== 'undefined' ? window : globalThis);
