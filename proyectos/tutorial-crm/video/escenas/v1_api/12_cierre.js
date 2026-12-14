const VOZ0 = 0.5, DUR = 9.4;
const PAL = [[0.0, 0.28, "El"], [0.28, 0.52, "proyecto"], [0.52, 0.82, "es"], [0.82, 1.1, "open"], [1.1, 1.56, "source"], [1.63, 1.84, "y"], [1.91, 2.41, "está"], [2.48, 2.6, "en"], [2.6, 3.045, "GitHub:"], [3.115, 3.144, "te"], [3.152, 3.209, "dejo"], [3.217, 3.246, "el"], [3.254, 3.311, "link"], [3.319, 3.348, "en"], [3.356, 3.384, "la"], [3.392, 3.55, "descripción."], [3.62, 3.98, "Y"], [3.98, 4.14, "si"], [4.14, 4.38, "quieres"], [4.38, 4.54, "que"], [4.54, 4.64, "te"], [4.64, 4.86, "lo"], [4.86, 5.3, "implementemos"], [5.3, 5.46, "en"], [5.46, 5.58, "tu"], [5.58, 6.08, "negocio,"], [6.26, 6.26, "escríbenos."]];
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
  const { tl } = M;
  // índices: El(0) proyecto(1) es(2) open(3) source(4) y(5) está(6) en(7) GitHub(8) te(9) dejo(10) el(11) link(12) en(13) la(14)
  //          descripción(15) Y(16) si(17) quieres(18) que(19) te(20) lo(21) implementemos(22) en(23) tu(24) negocio(25) escríbenos(26)
  M.ocultar(["#k1", "#bu", "#lk", "#cta", "#esc"], 0);
  M.up("#bu", 0.2);
  M.pop("#k1", t(3) - 0.1);
  const f = M.type("#tw-r", t(8) - 0.1, Math.max(0.03, Math.min(0.07, (tf(10) - t(8)) / 25)));
  M.parpadeo("#bk", 0.3, t(8) - 0.1, 1); M.parpadeo("#bk", f + 0.1, DUR + 1, 1);
  tl.to("#bu", { scale: 1.03, duration: 0.25, yoyo: true, repeat: 1 }, f + 0.1);
  M.pop("#lk", t(12) - 0.05);
  tl.to("#lk .flecha", { y: 8, duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut" }, t(12) + 0.3);
  M.up("#cta", t(16) - 0.1);
  M.pop("#esc", Math.min(t(22), t(26) - 0.6));
  tl.to("#esc", { scale: 1.06, duration: 0.22, yoyo: true, repeat: 1 }, t(26));
  tl.to(".cz", { scale: 1.025, duration: DUR, ease: "none" }, 0);
});
