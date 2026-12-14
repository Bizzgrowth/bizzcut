const DUR = 14.2667;
const PAL = [[0.08, 0.54, "Supongamos"], [0.54, 0.68, "que"], [0.68, 0.88, "tienes"], [0.88, 1.08, "una"], [1.08, 1.34, "empresa"], [1.34, 1.62, "de"], [1.62, 2.0, "pintura:"], [2.14, 2.66, "Pinturas"], [2.66, 3.08, "Medina."], [3.26, 3.46, "Le"], [3.46, 3.74, "pasas"], [3.74, 3.8, "a"], [3.8, 4.1, "Claude"], [4.1, 4.28, "tu"], [4.28, 4.56, "lista"], [4.56, 4.8, "de"], [4.8, 5.1, "precios,"], [5.1, 5.34, "como"], [5.34, 5.6, "la"], [5.6, 5.98, "tengas,"], [5.98, 6.12, "y"], [6.12, 6.36, "le"], [6.36, 6.72, "pides:"], [6.92, 7.4, "«Reemplaza"], [7.4, 7.62, "las"], [7.62, 7.96, "partidas"], [7.96, 8.16, "de"], [8.16, 8.46, "ejemplo"], [8.46, 8.82, "por"], [8.82, 9.2, "estas:"], [9.44, 9.8, "preparación"], [9.8, 10.04, "de"], [10.04, 10.76, "superficie,"], [11.04, 11.46, "estuco,"], [11.7, 12.0, "pintura"], [12.0, 12.18, "de"], [12.18, 12.46, "muros"], [12.46, 12.72, "y"], [12.72, 13.06, "techos,"], [13.06, 13.32, "por"], [13.32, 13.62, "metro"], [13.62, 14.16, "cuadrado»."]];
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
  // «Supongamos que tienes una empresa de pintura: Pinturas Medina. Le pasas a Claude tu lista de precios, como la
  //  tengas, y le pides: «Reemplaza las partidas de ejemplo por estas: preparación de superficie, estuco, pintura de
  //  muros y techos, por metro cuadrado».»
  const W = V3(M), { tl } = M;
  
// lo ya hecho de la sesión: visible, con sus puntos en verde (el error del transcriptor queda en rojo)
document.querySelectorAll(".prev .h").forEach((e) => e.classList.remove("h"));
document.querySelectorAll(".prev .dot.run").forEach((e) => (e.className = "dot ok"));
{ const e = document.querySelector(".prev #i-b2-d"); if (e) e.className = "dot err"; }

  M.ocultar("#cur", 0);
  tl.set("#v-panel", { height: "150px" }, 0);
  // «Supongamos…»: de Safari a VS Code, con la lista de precios del pintor abierta
  M.cambiarApp(0.1, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", 0.4, 4.4);
  // «Le pasas a Claude tu lista de precios»: sube la terminal y se menciona el archivo con @
  tl.to("#v-panel", { height: "330px", duration: 0.45, ease: "power2.inOut" }, w("pasas") - 0.3);
  M.off("#in-vacio", w("pasas") + 0.3); M.on("#in-tx", w("pasas") + 0.3);
  M.type("#tw-p1", w("pasas") + 0.35, 0.04);
  // «Reemplaza las partidas de ejemplo por estas…por metro cuadrado»
  const t2 = w("Reemplaza") - 0.05;
  const largo = document.querySelector("#tw-p2").textContent.length;
  const f2 = M.type("#tw-p2", t2, (wf("cuadrado") - 0.1 - t2) / largo);
  const tE = Math.min(f2 + 0.12, DUR - 0.35);
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u-precios", "#t-spin"], tE);
  M.spin("sp", tE, DUR);
});
