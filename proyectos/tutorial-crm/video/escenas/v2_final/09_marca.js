const VOZ0 = 0.0, DUR = 9.6;
const PAL = [[0.167, 0.547, "Ahora"], [0.547, 0.747, "viene"], [0.747, 0.987, "lo"], [0.987, 1.507, "interesante,"], [1.727, 2.027, "vamos"], [2.027, 2.327, "a"], [2.327, 3.027, "personalizarlo."], [3.167, 3.367, "Le"], [3.367, 3.647, "pedimos"], [3.647, 3.927, "a"], [3.927, 4.087, "Cloud"], [4.087, 4.387, "que"], [4.387, 4.727, "adapte"], [4.727, 5.027, "toda"], [5.027, 5.287, "la"], [5.287, 5.647, "identidad"], [5.647, 5.947, "visual"], [5.947, 6.167, "a"], [6.167, 6.367, "nuestra"], [6.367, 6.787, "empresa,"], [7.087, 7.547, "nombre,"], [7.787, 8.127, "logo,"], [8.407, 8.767, "colores"], [8.767, 9.047, "y"], [9.047, 9.727, "estructura."]];
const t = (i) => VOZ0 + PAL[i][0], tf = (i) => VOZ0 + PAL[i][1];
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

Motor.iniciar("escena", (M) => {
  // Ahora(0) viene(1) lo(2) interesante(3) vamos(4) a(5) personalizarlo(6) Le(7) pedimos(8) a(9) Claude(10) que(11) adapte(12)
  // toda(13) la(14) identidad(15) visual(16) a(17) nuestra(18) empresa(19) nombre(20) logo(21) colores(22) y(23) estructura(24)
  const A = AY(M), { tl } = M;
  M.ocultar("#cur", 0);
  A.titulo("tt", t(7) - 0.25);
  const L = M.medir({ m: ["#v .v-main", 0, 0] }).m.x + 18;
  const VH = 864, abajo = (s) => VH - 22 - (VH / s) / 2 + 6;
  const cam = (tt, s = 1.6, d = 0.8, sube = 0) => M.camL("cam", tt, s, L, abajo(s) - sube, d);
  M.camL("cam", 0, 1.95, L, abajo(1.95), 0.01);
  // «le pedimos a Claude que adapte toda la identidad visual a nuestra empresa»
  const largo = document.querySelector("#tw-p").textContent.length;
  M.off("#in-vacio", t(7) - 0.1); M.on("#in-tx", t(7) - 0.1);
  const f1 = M.type("#tw-p", t(7) - 0.05, (t(19) + 0.35 - t(7)) / largo);
  const e1 = f1 + 0.15;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, t(24) + 0.3);
  M.lineas(["#r1"], e1 + 0.15); M.clase("#r1-d", e1 + 0.4, "dot ok"); M.on("#r1-r", e1 + 0.4);
  // «nombre, logo» → el logotipo
  M.on("#e1", t(20) - 0.1); M.clase("#e1-d", t(21) - 0.1, "dot ok"); M.on("#e1-r", t(21) - 0.1); M.sonido(t(21) - 0.1, "archivo");
  cam(t(20), 1.85, 0.6, 20);
  // «colores» → la paleta
  M.on("#e2", t(22) - 0.15); M.clase("#e2-d", t(22) + 0.15, "dot ok"); M.on("#e2-r", t(22) + 0.15); M.sonido(t(22) + 0.15, "archivo");
  // «y estructura» → reconstruye el panel
  M.on("#b1", t(24) - 0.15); M.clase("#b1-d", t(24) + 0.35, "dot ok"); M.on("#b1-r", t(24) + 0.35);
  M.off("#t-spin", t(24) + 0.35); M.exito(t(24) + 0.35);
  cam(t(24) - 0.15, 1.7, 0.5);
});
