const VOZ0 = 0, DUR = 7.8;
const PAL = [[0.073, 0.173, "Y"], [0.173, 0.373, "la"], [0.373, 0.693, "ponemos"], [0.693, 0.873, "a"], [0.873, 1.093, "prueba:"], [1.393, 1.513, "«Quiero"], [1.513, 1.673, "un"], [1.673, 2.033, "masaje"], [2.033, 2.633, "relajante"], [2.633, 2.893, "el"], [2.893, 3.233, "sábado"], [3.233, 3.313, "en"], [3.313, 3.513, "la"], [3.513, 3.833, "mañana»."], [4.133, 4.393, "Responde"], [4.393, 4.593, "con"], [4.593, 4.853, "el"], [4.853, 5.113, "precio,"], [5.373, 5.473, "los"], [5.473, 5.773, "horarios"], [5.773, 6.213, "libres"], [6.213, 6.733, "reales"], [6.733, 6.853, "y"], [6.853, 7.073, "te"], [7.073, 7.213, "pide"], [7.213, 7.473, "la"], [7.473, 7.693, "seña."]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
const _n = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
function w(q, k = 1, fin = false) { const qq = _n(q); let c = 0; for (const p of PAL) { if (_n(p[2]).startsWith(qq) && ++c === k) return fin ? p[1] : p[0]; } throw new Error('palabra ' + q + ' #' + k); }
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

Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  const m = M.medir({ caja: [".tecleo", 0.3, 0.5], env: ["#btn", 0.5, 0.5] });
  // «Y la ponemos a prueba»: IA › Probar
  M.curIn("cur", 0.05, { x: 1000, y: 560 });
  W.rotulo("#rot", 0.3, DUR - 0.3);
  M.curTo("cur", 0.45, m.caja, 0.7);
  M.clic("cur", w("quiero") - 0.2);
  // el mensaje del cliente, mientras la voz lo dice
  const tT = w("quiero") - 0.05;
  const largo = document.querySelector("#tw-cli").textContent.length;
  const fT = M.type("#tw-cli", tT, (w("manana", 1, true) - tT) / largo);
  M.curTo("cur", fT - 0.1, m.env, 0.35);
  M.clic("cur", fT + 0.3);
  // la respuesta: precio, horas libres reales, seña
  const tR = fT + 0.45;
  tl.set("#c2", { opacity: 1 }, tR); tl.set("#c1", { opacity: 0 }, tR + 0.05);
  tl.set("#c2-s", { y: -SCR.r0 }, 0);
  M.sonido(tR, "respuesta");
  M.fout("#cur", tR + 0.1, 0.2);
  W.zoom(tR + 0.15, 1.12, { x: 590, y: 600 }, 0.8);   // borde izquierdo quieto: barra lateral y panel derecho enteros
  W.resalte("#h-pre", w("precio") - 0.15, w("horarios") - 0.15);
  W.resalte("#h-hor", w("horarios") - 0.15, w("pide") - 0.3);
  W.scroll("#c2-s", w("reales") - 0.1, SCR.r1, 0.7);
  W.resalte("#h-sen", w("pide") - 0.2);
});
