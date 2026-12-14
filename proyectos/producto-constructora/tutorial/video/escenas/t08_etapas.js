const DUR = 11.2667;
const PAL = [[0.08, 0.2, "Y"], [0.2, 0.4, "las"], [0.4, 0.7, "etapas"], [0.7, 0.9, "de"], [0.9, 1.26, "venta:"], [1.36, 1.5, "para"], [1.5, 1.92, "pintura"], [1.92, 2.28, "quizá"], [1.92, 2.62, "sean"], [2.62, 3.48, "contacto,"], [3.64, 4.16, "visita,"], [4.38, 4.74, "presupuesto"], [4.74, 5.28, "enviado,"], [5.5, 5.98, "aprobado"], [5.98, 6.18, "y"], [6.18, 6.38, "en"], [6.38, 6.92, "ejecución."], [7.06, 7.2, "Se"], [7.2, 7.34, "las"], [7.34, 7.6, "dices"], [7.63, 7.702, "a"], [7.732, 7.99, "Claude"], [8.02, 8.22, "y"], [8.22, 8.56, "las"], [8.56, 8.84, "crea,"], [8.92, 9.06, "con"], [9.06, 9.3, "los"], [9.3, 9.82, "recordatorios"], [9.82, 9.96, "de"], [9.96, 10.44, "seguimiento"], [10.44, 10.68, "que"], [10.68, 11.16, "quieras."]];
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
  // «Y las etapas de venta: para pintura quizá sean contacto, visita, presupuesto enviado, aprobado y en ejecución.
  //  Se las dices a Claude y las crea, con los recordatorios de seguimiento que quieras.»
  const A = AY(M), W = V3(M), { tl } = M;
  
// lo ya hecho de la sesión: visible, con sus puntos en verde (el error del transcriptor queda en rojo)
document.querySelectorAll(".prev .h").forEach((e) => e.classList.remove("h"));
document.querySelectorAll(".prev .dot.run").forEach((e) => (e.className = "dot ok"));
{ const e = document.querySelector(".prev #i-b2-d"); if (e) e.className = "dot err"; }

  tl.set("#v-panel", { height: "330px" }, 0);
  tl.set("#c1-s", { y: -250 }, 0);
  // Claude termina la marca (pedido anterior) mientras se escribe el nuevo
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  M.spin("sp", 0, 2.6);
  paso("m-e1", 0.05, 0.2);
  paso("m-e2", 0.4);
  paso("m-e3", 0.8);
  paso("m-b1", 1.15, 0.35);
  paso("m-e4", 1.6);
  paso("m-b2", 1.95, 0.45);
  M.respuesta("#m-x1", 2.6);
  // la caja de Claude: «las etapas de venta…»
  const caja = M.medir({ c: ["#in-vacio", 0.3, 0.5] }).c;
  M.curIn("cur", 0.1, { x: caja.x + 160, y: caja.y - 120 });
  M.curTo("cur", 0.15, caja, 0.45);
  M.clic("cur", 0.62);
  M.fout("#cur", 0.8, 0.2);
  M.off("#in-vacio", 0.7); M.on("#in-tx", 0.7);
  const tramo = (i, t0, t1) => {
    const n = document.querySelector(`#tw-p${i}`).textContent.length;
    return M.type(`#tw-p${i}`, t0, Math.max(0.012, (t1 - t0) / n));
  };
  tramo(0, 0.75, w("contacto") - 0.05);
  tramo(1, w("contacto"), w("visita") - 0.05);
  tramo(2, w("visita"), w("presupuesto") - 0.05);
  tramo(3, w("presupuesto"), w("aprobado") - 0.05);
  tramo(4, w("aprobado"), w("en", 1) - 0.05);
  tramo(5, w("en", 1), wf("ejecucion") - 0.02);
  // «Se las dices a Claude»: el seguimiento y Enter
  const f6 = tramo(6, wf("ejecucion") + 0.05, w("crea") - 0.25);
  const tE = f6 + 0.1;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u-etapas", tE);
  // «y las crea»
  M.spin("sp", tE + 0.05, tE + 1.0);
  paso("e-w1", tE + 0.2, 0.25);
  paso("e-b1", tE + 0.5, 0.35);
  // Safari: el pipeline «Pintura» ya creado
  const tS = Math.max(tE + 0.95, w("recordatorios") - 0.35);
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  W.resalte("#hp1", tS + 0.25, w("seguimiento") - 0.35);
  // «los recordatorios de seguimiento»: clic en las 3 reglas de «Presupuesto enviado»
  const pg = A.pagina("sf");
  const R = { x: pg.x + 1140, y: pg.y + 767 - 250 };
  M.curIn("cur", tS + 0.2, { x: R.x + 150, y: R.y + 120 });
  M.curTo("cur", tS + 0.25, R, 0.45);
  const tR = w("seguimiento") - 0.3;
  M.clic("cur", tR);
  A.capa("#c2", tR + 0.1, "#c1");
  M.fout("#cur", tR + 0.3, 0.2);
  // baja la ventana: aviso a la hora, seguimiento a los 2 y a los 5 días
  tl.to("#c3", { opacity: 1, duration: 0.6, ease: "sine.inOut" }, Math.min(w("quieras") - 0.2, DUR - 0.9));
  W.rotulo("#rot", 0.3, 4.2);
});
