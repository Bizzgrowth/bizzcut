const VOZ0 = 0.0, DUR = 4.9667;
const PAL = [[0.267, 0.687, "Primero,"], [0.967, 1.087, "entramos"], [1.087, 1.247, "a"], [1.247, 1.667, "GitHub,"], [1.987, 2.207, "buscamos"], [2.207, 2.427, "el"], [2.427, 3.067, "repositorio"], [3.067, 3.327, "y"], [3.327, 3.687, "copiamos"], [3.687, 3.887, "su"], [3.887, 5.027, "dirección."]];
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
  // Primero(0) entramos(1) a(2) GitHub(3) buscamos(4) el(5) repositorio(6) y(7) copiamos(8) su(9) dirección(10)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  A.titulo("tt", t(1) - 0.1);
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  // «entramos a GitHub, buscamos el repositorio»: nombre y descripción
  M.cam("cam", t(1), 1.35, P(560, 300), 0.9);
  A.caja("#b1", t(6) - 0.1, t(8));
  // botón Code
  const code = P(1010, 277), copiar = P(1031, 401);
  M.curIn("cur", t(4), { x: code.x - 260, y: code.y + 300 });
  M.curTo("cur", t(4) + 0.05, code, 0.8);
  M.cam("cam", t(7), 1.55, P(880, 320), 0.6);
  M.clic("cur", t(8) - 0.1);
  A.capa("#c2", t(8) - 0.02, "#c1");
  // «copiamos su dirección»
  A.caja("#b2", t(8) + 0.15);
  M.curTo("cur", t(8) + 0.1, copiar, 0.4);
  M.clic("cur", t(10));
  M.sonido(t(10) + 0.05, "copiar", { db: -4 });
  tl.set("#ok", { opacity: 1 }, t(10) + 0.08);
  tl.fromTo("#tip", { opacity: 0, y: 4 }, { opacity: 1, y: 0, duration: 0.2 }, t(10) + 0.1);
  M.cam("cam", t(10) - 0.1, 1.9, P(860, 395), 0.6);
});
