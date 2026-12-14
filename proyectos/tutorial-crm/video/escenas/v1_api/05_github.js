const VOZ0 = 1.4, DUR = 6.7;
const PAL = [[0.0, 0.32, "Este"], [0.32, 0.52, "es"], [0.52, 0.68, "el"], [0.68, 0.8, "repo"], [0.8, 0.98, "en"], [0.98, 1.28, "GitHub."], [1.62, 1.62, "Para"], [1.62, 2.24, "llevártelo"], [2.24, 2.44, "toca"], [2.44, 2.6, "el"], [2.6, 2.88, "botón"], [2.88, 3.14, "Code"], [3.14, 3.38, "y"], [3.38, 3.62, "copia"], [3.62, 3.84, "la"], [3.84, 4.16, "dirección."]];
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
  M.ocultar("#cur", 0);
  A.titulo("tt", 1.25);
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  // el repo: nombre y descripción
  M.cam("cam", 1.3, 1.35, P(560, 300), 1.2);
  A.caja("#b1", t(1), t(6));
  // botón Code
  const code = P(1010, 277), copiar = P(1031, 401);
  M.curIn("cur", t(6) - 0.2, { x: code.x - 260, y: code.y + 300 });
  M.curTo("cur", t(6), code, 0.65);
  M.cam("cam", t(6), 1.55, P(880, 320), 0.8);
  M.clic("cur", t(10));
  A.capa("#c2", t(10) + 0.08, "#c1");
  // copiar la dirección
  A.caja("#b2", t(11) + 0.1);
  M.curTo("cur", t(12), copiar, 0.5);
  M.clic("cur", t(14));
  M.sonido(t(14) + 0.05, "copiar", { db: -4 });
  tl.set("#ok", { opacity: 1 }, t(14) + 0.08);
  tl.fromTo("#tip", { opacity: 0, y: 4 }, { opacity: 1, y: 0, duration: 0.2 }, t(14) + 0.1);
  M.cam("cam", t(14) - 0.1, 1.9, P(860, 395), 0.7);
});
