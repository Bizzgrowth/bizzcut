const DUR = 9.7;
const PAL = [[0.093, 0.313, "panel"], [0.313, 0.593, "vemos"], [0.593, 0.933, "a"], [0.933, 1.393, "Constructora"], [1.393, 1.793, "Horizonte,"], [2.013, 2.173, "la"], [2.173, 2.393, "empresa"], [2.393, 2.613, "de"], [2.613, 2.893, "ejemplo:"], [3.113, 3.313, "el"], [3.313, 3.653, "pipeline"], [3.653, 3.993, "con"], [3.993, 4.313, "cada"], [4.313, 4.653, "cliente"], [4.653, 4.753, "en"], [4.753, 4.893, "su"], [4.893, 5.233, "etapa,"], [5.513, 5.633, "las"], [5.633, 5.973, "visitas"], [5.973, 6.353, "técnicas"], [6.353, 6.533, "de"], [6.533, 6.673, "la"], [6.673, 7.013, "semana,"], [7.273, 7.513, "los"], [7.513, 8.073, "presupuestos"], [8.073, 8.333, "y"], [8.333, 8.593, "el"], [8.593, 8.893, "avance"], [8.893, 9.153, "de"], [9.153, 9.353, "cada"], [9.353, 9.613, "obra."]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
// Ayudas comunes (se anteponen a cada escena dentro de Motor.iniciar).
const AY = (M) => {
  const { tl } = M;
  // punto de una captura (coordenadas lógicas de la captura) → coordenadas lógicas de la pantalla
  const pagina = (sid) => M.medir({ p: [`#${sid}-page`, 0, 0] }).p;
  const capa = (a, t, de = null, d = 0) => {
    if (d) { tl.to(a, { opacity: 1, duration: d }, t); if (de) tl.to(de, { opacity: 0, duration: d }, t); }
    else { tl.set(a, { opacity: 1 }, t); if (de) tl.set(de, { opacity: 0 }, t); }
  };
  const caja = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.25 }, t1);
  };
  // título de sección: aparece desde 0, se va en t1
  const titulo = (id, t1) => {
    tl.fromTo(`#${id}-k`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.05);
    tl.fromTo(`#${id}-t`, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, 0.15);
    tl.to(`#${id}`, { opacity: 0, duration: 0.35, ease: "power1.in" }, t1);
    tl.set(`#${id}`, { display: "none" }, t1 + 0.36);
    M.sonido(0.1, "whoosh", { db: -10 });
  };
  return { pagina, capa, caja, titulo };
};

// v3 · ayudas: resaltado sutil, rótulo discreto, scroll suave de una captura (como la rueda del trackpad)
const V3 = (M) => {
  const { tl } = M;
  const resalte = (id, t0, t1) => {
    tl.fromTo(id, { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power1.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.45, ease: "power1.in" }, t1);
  };
  const rotulo = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.4 }, t1);
  };
  // scroll de la página: y lógico (positivo hacia abajo), con suavizado de inercia
  const scroll = (sel, t0, y, d) => tl.to(sel, { y: -y, duration: d, ease: "sine.inOut" }, t0);
  // zoom moderado y lento, centrado en un punto lógico de la pantalla (máx. ×1,5)
  const zoom = (t0, s, p, d = 1.4) => M.cam("cam", t0, Math.min(1.5, s), p, d);
  const plano = (t0, d = 1.4) => M.camReset("cam", t0, d);
  return { resalte, rotulo, scroll, zoom, plano };
};

const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → su final. */
function w(q, k = 1, fin = false) {
  const qq = _n(q); let c = 0;
  const exacta = PAL.some((p) => _n(p[2]) === qq);   // si la palabra existe tal cual, solo cuenta esa (no «si» → «simulador»)
  for (const p of PAL) { const n = _n(p[2]); if (exacta ? n === qq : n.startsWith(qq)) { c++; if (c === k) return fin ? p[1] : p[0]; } }
  throw new Error("palabra no encontrada: " + q + " #" + k);
}
const wf = (q, k = 1) => w(q, k, true);
Motor.iniciar("escena", (M) => {
  // «Ya en el panel vemos a Constructora Horizonte, la empresa de ejemplo: el pipeline con cada cliente en su etapa,
  //  las visitas técnicas de la semana, los presupuestos y el avance de cada obra.»
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  W.rotulo("#rot", 0.2, 3.6);
  // Safari ya trae el panel (el clic en la dirección que dejó Claude): autorrelleno y Entrar
  M.curIn("cur", 0.05, P(1150, 330));
  M.curTo("cur", 0.1, P(1080, 327), 0.35);
  M.clic("cur", 0.45);
  A.capa("#c1", 0.55, "#c0");
  M.curTo("cur", 0.6, P(1080, 557), 0.35);
  M.mano("cur", 0.95);
  const tIn = Math.max(1.05, w("Constructora") - 0.35);
  M.clic("cur", tIn);
  M.cargar("sf", tIn + 0.05, 0.4);
  A.capa("#c2", tIn + 0.35, "#c1");
  M.mano("cur", tIn + 0.35, false);
  // el menú lateral, al ritmo de la voz
  const ir = (k, y, x, tw) => {
    M.curTo("cur", tw - 0.75, P(x, y), 0.6);
    M.clic("cur", tw - 0.12);
    A.capa(`#c${k}`, tw - 0.02, `#c${k - 1}`);
  };
  M.curTo("cur", tIn + 0.5, P(140, 300), 0.8);
  ir(3, 248, 103, w("pipeline"));
  ir(4, 330, 136, w("visitas"));
  ir(5, 453, 164, w("presupuestos"));
  ir(6, 494, 95, w("avance"));
  M.curTo("cur", w("avance") + 0.2, P(900, 420), 1.0);
});
