const VOZ0 = 0, DUR = 8.9;
const PAL = [[0.167, 0.227, "Y"], [0.227, 0.507, "así,"], [0.507, 0.707, "tu"], [0.707, 0.967, "spa"], [0.967, 1.247, "tiene"], [1.247, 1.547, "su"], [1.547, 1.847, "propio"], [1.847, 2.327, "sistema:"], [2.947, 3.147, "agenda,"], [3.487, 3.667, "seña"], [3.667, 3.947, "y"], [3.947, 4.687, "recordatorios,"], [4.687, 5.067, "con"], [5.067, 5.247, "tu"], [5.247, 5.687, "marca,"], [6.067, 6.447, "funcionando"], [6.447, 6.847, "incluso"], [6.847, 7.207, "mientras"], [7.207, 7.747, "duermes."]];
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
  // antes → después: «Y así, tu spa tiene su propio sistema»
  tl.fromTo("#e-antes", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.1);
  tl.to("#c-ser", { clipPath: "inset(0 0 0 0%)", duration: 1.3, ease: "power2.inOut" }, w("spa") - 0.1);
  tl.set("#fv1", { display: "none" }, w("spa") + 0.5); tl.set("#fv2", { display: "inline" }, w("spa") + 0.5);
  tl.to("#e-antes", { opacity: 0, duration: 0.3 }, w("spa") + 0.4);
  tl.fromTo("#e-desp", { opacity: 0 }, { opacity: 1, duration: 0.3 }, w("spa") + 0.9);
  tl.to("#e-desp", { opacity: 0, duration: 0.3 }, w("agenda") - 0.35);
  M.sonido(w("spa"), "zoom_suave");
  // «agenda, seña y recordatorios»
  const ver = (id, t, quita) => { M.cargar("sf", t - 0.22, 0.22); tl.set(id, { opacity: 1 }, t); if (quita) tl.set(quita, { opacity: 0 }, t + 0.05); };
  ver("#c-age", w("agenda") - 0.1, "#c-ser");
  ver("#c-pag", w("seña") - 0.1, "#c-age"); W.resalte("#h-pag", w("seña") + 0.05, w("recordatorios") - 0.15);
  ver("#c-seg", w("recordatorios") - 0.1, "#c-pag"); W.resalte("#h-seg", w("recordatorios") + 0.1, w("marca") - 0.3);
  // «con tu marca»
  ver("#c-ent", w("marca") - 0.35, "#c-seg");
  // «funcionando incluso mientras duermes»: de noche, el Inicio sigue sumando citas que agenda la IA
  const tN = w("funcionando") - 0.1;
  tl.set("#c-ser", { opacity: 1 }, tN); tl.set("#c-ent", { opacity: 0 }, tN + 0.05);
  M.cargar("sf", tN - 0.22, 0.22);
  tl.to("#mb-d", { opacity: 0, duration: 0.4 }, tN); tl.to("#mb-n", { opacity: 1, duration: 0.4 }, tN);
  W.resalte("#h-ia", w("mientras") - 0.2);
});
