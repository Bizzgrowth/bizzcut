const VOZ0 = 0, DUR = 9.6;
const PAL = [[0.167, 0.547, "Ahora"], [0.547, 0.747, "viene"], [0.747, 0.987, "lo"], [0.987, 1.507, "interesante,"], [1.727, 2.027, "vamos"], [2.027, 2.327, "a"], [2.327, 3.027, "personalizarlo."], [3.167, 3.367, "Le"], [3.367, 3.647, "pedimos"], [3.647, 3.927, "a"], [3.927, 4.087, "Cloud"], [4.087, 4.387, "que"], [4.387, 4.727, "adapte"], [4.727, 5.027, "toda"], [5.027, 5.287, "la"], [5.287, 5.647, "identidad"], [5.647, 5.947, "visual"], [5.947, 6.167, "a"], [6.167, 6.367, "nuestra"], [6.367, 6.787, "empresa,"], [7.087, 7.547, "nombre,"], [7.787, 8.127, "logo,"], [8.407, 8.767, "colores"], [8.767, 9.047, "y"], [9.047, 9.727, "estructura."]];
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

Motor.iniciar("escena", (M) => {
  // Ahora(0) viene(1) lo(2) interesante(3) vamos(4) a(5) personalizarlo(6) Le(7) pedimos(8) a(9) Claude(10) que(11) adapte(12)
  // toda(13) la(14) identidad(15) visual(16) a(17) nuestra(18) empresa(19) nombre(20) logo(21) colores(22) y(23) estructura(24)
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // «Ahora viene lo interesante»: el panel original sigue en Safari; se pasa a VS Code, donde sigue la sesión de Claude Code
  const tV = t(3) + 0.2;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", tV + 0.4, tV + 4.4);
  // «vamos a personalizarlo. Le pedimos a Claude que adapte toda la identidad visual…»
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = tV + 0.5;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const f1 = M.type("#tw-p", t0, (t(12) - t0) / largo);
  const e1 = f1 + 0.15;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, t(24) + 0.3);
  const paso = (id, tt, d = 0.35) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("e1", t(15) - 0.1);           // «identidad visual» → la paleta
  paso("e2", t(19) - 0.1);           // tipografía
  paso("e3", t(20) - 0.05);          // «nombre, logo» → el logotipo
  paso("e4", t(21) + 0.1);           // estructura: el menú de la agencia
  paso("w1", t(22) - 0.05);          // el campo nuevo
  paso("b1", t(22) + 0.4, 0.4);      // reconstruye el panel
  M.off("#t-spin", t(24) - 0.2);
  M.respuesta("#x1", t(24) - 0.2); M.exito(t(24) - 0.2);
});
