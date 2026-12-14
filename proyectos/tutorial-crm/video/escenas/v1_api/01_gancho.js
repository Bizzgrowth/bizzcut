const VOZ0 = 0.5, DUR = 6.81;
const PAL = [[0.0, 0.44, "En"], [0.44, 0.66, "tres"], [0.66, 1.02, "minutos"], [1.02, 1.24, "vas"], [1.24, 1.38, "a"], [1.38, 1.58, "tener"], [1.58, 1.76, "tu"], [1.76, 2.08, "propio"], [2.08, 2.6, "CRM"], [2.6, 2.78, "con"], [2.78, 3.02, "IA"], [3.02, 3.7, "funcionando"], [3.7, 3.88, "con"], [3.88, 4.06, "tu"], [4.06, 4.32, "marca"], [4.32, 4.66, "y"], [4.66, 4.74, "en"], [4.74, 4.94, "tu"], [4.94, 5.4, "computador."]];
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
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const adr = M.medir({ a: ["#sf-addr", 0.5, 0.5], al: ["#sf-addr", 0, 0], ar: ["#sf-addr", 1, 1] });
  M.ocultar("#cur", 0);
  // tablero: arranca cerca y se acerca despacio mientras baja hasta «Cómo va el negocio»
  M.camL("cam", 0, 1.12, 0, P(0, 380).y, 0.01);
  M.camL("cam", 0.1, 1.3, 0, P(0, 430).y, 2.6);
  tl.to("#c1-s", { y: -380, duration: 2.4, ease: "power2.inOut" }, 0.4);
  A.caja("#b1", 2.0, t(9) - 0.1);
  // «con IA» → la asistente
  A.capa("#c2", t(9) - 0.05, "#c1", 0.25);
  M.cam("cam", t(9) - 0.05, 1.75, P(800, 520), 0.7);
  A.caja("#b2", t(10)); A.caja("#b3", t(11), t(12));
  // «con tu marca» → el logo
  M.cam("cam", t(12), 2.3, P(120, 40), 0.7);
  A.caja("#b4", t(13) + 0.1, t(16) - 0.1);
  // «en tu computador» → localhost
  tl.set("#bar", { left: adr.al.x - 6, top: adr.al.y - 5, width: adr.ar.x - adr.al.x + 12, height: adr.ar.y - adr.al.y + 10 }, 0);
  M.cam("cam", t(16) - 0.15, 1.9, adr.a, 0.7);
  A.caja("#bar", t(17));
});
