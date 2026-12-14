const DUR = 6.6667;
const PAL = [[0.18, 0.34, "Así"], [0.34, 0.76, "pasas"], [0.76, 0.8, "de"], [0.8, 1.24, "cotizar"], [1.24, 1.48, "de"], [1.48, 1.66, "noche"], [1.66, 1.82, "en"], [1.82, 2.14, "Excel"], [2.14, 2.42, "a"], [2.42, 2.86, "cotizar"], [2.86, 3.14, "desde"], [3.14, 3.48, "la"], [3.48, 3.7, "obra,"], [3.92, 4.06, "con"], [4.06, 4.32, "tus"], [4.32, 4.72, "precios"], [4.72, 4.96, "y"], [4.96, 5.14, "tu"], [5.14, 5.4, "marca."]];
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
  // «Así pasas de cotizar de noche en Excel a cotizar desde la obra, con tus precios y tu marca.»
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  tl.fromTo("#rA", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.1);
  // «a cotizar desde la obra»: la misma pantalla pasa a Pinturas Medina
  const tD = w("desde") - 0.2;
  tl.to("#d0", { opacity: 1, duration: 0.9, ease: "sine.inOut" }, tD);
  tl.set("#fvA", { display: "none" }, tD + 0.45); tl.set("#fvD", { display: "" }, tD + 0.45);
  tl.to("#rA", { opacity: 0, duration: 0.3 }, tD); tl.to("#rD", { opacity: 1, duration: 0.4 }, tD + 0.3);
  // «con tus precios»: los precios unitarios en pesos
  W.resalte("#hc1", w("precios") - 0.25, w("marca") - 0.3);
  // «y tu marca»: el PDF con el logo
  const tP = w("marca") - 0.25;
  tl.to("#pdf", { opacity: 1, duration: 0.5, ease: "sine.inOut" }, tP);
  W.resalte("#hc2", tP + 0.5, null);
});
