const VOZ0 = 0.0, DUR = 3.6;
const PAL = [[0.107, 0.347, "El"], [0.347, 0.907, "repositorio"], [0.907, 1.107, "es"], [1.107, 1.427, "open"], [1.427, 1.727, "source"], [1.727, 1.907, "y"], [1.907, 2.067, "te"], [2.067, 2.247, "dejo"], [2.247, 2.687, "enlace"], [2.687, 2.847, "en"], [2.847, 3.087, "la"], [3.087, 4.227, "descripción"]];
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
  // El(0) repositorio(1) es(2) open(3) source(4) y(5) te(6) dejo(7) enlace(8) en(9) la(10) descripción(11)
  const { tl } = M;
  M.ocultar(["#k1", "#bu", "#lk"], 0);
  M.up("#bu", 0.02);
  const f = M.type("#tw-r", 0.15, { pegar: true });
  M.parpadeo("#bk", f + 0.05, DUR + 1, 1);
  tl.to("#bu", { scale: 1.03, duration: 0.25, yoyo: true, repeat: 1 }, t(1));
  M.pop("#k1", t(3) - 0.1);
  M.pop("#lk", t(8) - 0.1);
  tl.to("#lk .flecha", { y: 8, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, t(8) + 0.2);
  tl.to(".cz", { scale: 1.025, duration: DUR, ease: "none" }, 0);
});
