const DUR = 8.2333;
const PAL = [[0.113, 0.313, "Pero"], [0.313, 0.553, "el"], [0.553, 0.993, "corazón"], [0.993, 1.213, "del"], [1.213, 1.573, "sistema"], [1.573, 1.893, "es"], [1.893, 2.113, "la"], [2.113, 2.373, "lista"], [2.373, 2.633, "de"], [2.633, 2.933, "partidas"], [2.933, 3.193, "y"], [3.193, 3.533, "precios."], [3.653, 3.833, "De"], [3.833, 4.093, "ahí"], [4.093, 4.413, "sale"], [4.413, 4.833, "cada"], [4.833, 5.433, "presupuesto."], [5.653, 5.773, "Así"], [5.773, 5.933, "que"], [5.933, 6.093, "lo"], [6.093, 6.373, "primero"], [6.373, 6.633, "para"], [6.633, 7.153, "adaptarlo"], [7.153, 7.353, "es"], [7.353, 7.673, "cargar"], [7.673, 7.873, "la"], [7.873, 8.173, "tuya."]];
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
  // «Pero el corazón del sistema es la lista de partidas y precios. De ahí sale cada presupuesto. Así que lo primero
  //  para adaptarlo es cargar la tuya.»
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  // el cursor viene de Obras (escena anterior)
  M.curIn("cur", 0, P(900, 420));
  M.curTo("cur", 0.6, P(150, 575), 1.0);
  const t1 = w("partidas") - 0.2;
  M.clic("cur", t1);
  M.cargar("sf", t1 + 0.05, 0.3);
  A.capa("#c1", t1 + 0.1, "#c0");
  W.resalte("#h1", w("precios") - 0.3, w("sale") - 0.1);
  // «De ahí sale cada presupuesto»: Presupuesto por audio, sus precios unitarios
  M.curTo("cur", w("precios") + 0.05, P(170, 453), 0.5);
  const t2 = w("ahi") - 0.1;
  M.clic("cur", t2);
  M.cargar("sf", t2 + 0.05, 0.3);
  A.capa("#c2", t2 + 0.1, "#c1");
  M.curTo("cur", t2 + 0.3, P(820, 520), 0.6);
  W.scroll("#c2-s", t2 + 0.35, 560, 1.0);
  W.resalte("#h2", w("presupuesto") - 0.15, w("cargar") - 0.5);
  // «lo primero para adaptarlo es cargar la tuya»: Partidas y precios → «Importar precios»
  M.curTo("cur", w("primero") - 0.35, P(150, 575), 0.6);
  const t3 = w("adaptarlo") - 0.05;
  M.clic("cur", t3);
  M.cargar("sf", t3 + 0.05, 0.3);
  A.capa("#c3", t3 + 0.1, "#c2");
  M.curTo("cur", t3 + 0.3, P(1200, 132), 0.8);
  M.mano("cur", w("cargar"));
});
