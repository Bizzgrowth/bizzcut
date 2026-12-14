const VOZ0 = 0, DUR = 13.9333;
const PAL = [[0.18, 0.42, "Ahora"], [0.48, 0.62, "tu"], [0.62, 0.88, "carta"], [0.88, 1.12, "de"], [1.12, 1.52, "servicios:"], [1.96, 2.44, "masajes,"], [2.68, 3.24, "faciales,"], [3.5, 3.86, "manicure…"], [4.04, 4.26, "cada"], [4.26, 4.46, "uno"], [4.46, 4.66, "con"], [4.66, 4.88, "su"], [4.88, 5.22, "precio,"], [5.42, 5.56, "su"], [5.56, 6.02, "duración"], [6.02, 6.22, "y"], [6.22, 6.46, "sus"], [6.46, 7.0, "paquetes."], [7.14, 7.26, "Se"], [7.26, 7.42, "la"], [7.42, 7.7, "pasas"], [7.7, 7.82, "a"], [7.82, 8.04, "Claude"], [8.04, 8.26, "como"], [8.26, 8.54, "la"], [8.54, 8.9, "tengas,"], [9.0, 9.1, "en"], [9.1, 9.34, "una"], [9.34, 9.6, "foto"], [9.6, 9.82, "o"], [9.82, 9.88, "en"], [9.88, 10.08, "un"], [10.08, 10.34, "Excel,"], [10.34, 10.58, "y"], [10.58, 10.82, "la"], [10.82, 11.04, "carga."], [11.28, 11.54, "También"], [11.54, 11.76, "le"], [11.76, 12.04, "dices"], [12.04, 12.3, "quién"], [12.3, 12.74, "atiende"], [12.74, 12.96, "y"], [12.96, 13.12, "en"], [13.12, 13.22, "qué"], [13.22, 13.74, "horarios."]];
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
  // «Ahora tu carta de servicios»: VS Code con la foto de la carta
  const tV = 0.3;
  M.cambiarApp(tV, { menubar: "#mb-s", app: "#sf-app" }, { menubar: "#mb-v", app: "#a-vs" }, 0.3);
  W.rotulo("#rot", 0.6, w("pasas") - 0.4);
  // zoom del visor de imágenes de VS Code (dentro del editor: no corta la barra lateral ni ningún texto de la ventana)
  const zi = (t, k, fx, fy, d = 0.6) => { M.sonido(t + d * 0.5, "zoom_suave");
    return tl.to("#vi-carta > div", { scale: k, x: 300 - k * fx, y: 225 - k * fy, transformOrigin: "0 0", duration: d, ease: "power2.inOut" }, t); };
  zi(w("carta") + 0.1, 1.3, 300, 225, 0.9);
  // «masajes, faciales, manicure…»
  W.resalte("#hc-mas", w("masajes") - 0.15, w("faciales") - 0.1); zi(w("masajes") - 0.2, 1.6, 221, 169);
  W.resalte("#hc-fac", w("faciales") - 0.1, w("manicure") - 0.1); zi(w("faciales") - 0.2, 1.6, 219, 231);
  W.resalte("#hc-man", w("manicure") - 0.1, w("precio") - 0.2); zi(w("manicure") - 0.2, 1.6, 380, 167);
  // «cada uno con su precio, su duración y sus paquetes»
  zi(w("cada") - 0.1, 1.6, 240, 172);
  W.resalte("#hc-pre", w("precio") - 0.1, w("duracion") - 0.1);
  W.resalte("#hc-dur", w("duracion") - 0.1, w("paquetes") - 0.15);
  W.resalte("#hc-paq", w("paquetes") - 0.15, w("pasas") - 0.2); zi(w("paquetes") - 0.3, 1.5, 298, 326);
  // «Se la pasas a Claude como la tengas»: la terminal crece y se escribe el pedido con la foto adjunta
  zi(w("pasas") - 0.45, 1, 300, 225, 0.5);
  tl.to("#v-panel", { height: 330, duration: 0.35, ease: "power2.inOut" }, w("pasas") - 0.15);
  const tP = w("claude") - 0.05;
  M.off("#in-vacio", tP); M.on("#in-tx", tP);
  const largo = document.querySelector("#tw-p").textContent.length;
  M.type("#tw-p", tP, (w("excel", 1, true) - tP) / largo);
  const tE = w("excel", 1, true) + 0.06;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u6", tE);
  ["#r6", "#w6", "#b6"].forEach((p, i) => { const t = tE + 0.05 + i * 0.12; M.on(p, t); M.clase(p + "-d", t + 0.06, "dot ok"); M.on(p + "-r", t + 0.06); });
  M.respuesta("#x6", w("carga") - 0.35);
  // «y la carga»: Servicios en el panel
  const tS = w("carga") + 0.2;
  M.sonido(tS + 0.15, "cambiar_app");
  tl.set("#mb-v", { opacity: 0 }, tS); tl.set("#mb-s", { opacity: 1 }, tS);
  tl.to("#a-vs", { opacity: 0, duration: 0.3 }, tS);
  tl.to("#sf-app", { opacity: 1, scale: 1, duration: 0.3 }, tS);
  tl.set("#c0", { opacity: 0 }, tS); tl.set("#c1", { opacity: 1 }, tS);
  W.resalte("#hs-pre", tS + 0.3, w("quien") - 0.1);
  // «También le dices quién atiende y en qué horarios»: el horario de cada profesional
  const tH = w("quien") - 0.1;
  M.cargar("sf", tH, 0.3);
  tl.set("#c2", { opacity: 1 }, tH + 0.25); tl.set("#c1", { opacity: 0 }, tH + 0.3);
  W.resalte("#hh-1", w("atiende") - 0.05, w("horarios") - 0.15);
  W.resalte("#hh-2", w("horarios") - 0.15);
});
