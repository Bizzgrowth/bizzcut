const VOZ0 = 0.5, DUR = 10.99;
const PAL = [[0.0, 0.34, "Y"], [0.34, 0.44, "este"], [0.44, 0.72, "es"], [0.72, 0.86, "el"], [0.86, 1.22, "resultado,"], [1.5, 1.56, "tu"], [1.56, 1.9, "nombre,"], [2.16, 2.26, "tus"], [2.26, 2.64, "colores"], [2.64, 2.86, "y"], [2.86, 3.08, "una"], [3.08, 3.58, "asistente"], [3.58, 3.74, "que"], [3.74, 3.92, "ya"], [3.92, 4.1, "sabe"], [4.1, 4.34, "quién"], [4.34, 4.58, "eres."], [4.9, 5.02, "Para"], [5.02, 5.26, "que"], [5.26, 5.64, "responda"], [5.64, 5.8, "de"], [5.8, 6.2, "verdad,"], [6.46, 6.54, "solo"], [6.54, 6.7, "te"], [6.7, 6.92, "falta"], [6.92, 7.24, "pegar"], [7.24, 7.64, "aquí"], [7.64, 8.04, "la"], [8.04, 8.48, "clave"], [8.48, 8.68, "de"], [8.68, 8.84, "tu"], [8.84, 9.26, "proveedor"], [9.26, 9.46, "de"], [9.46, 9.46, "Y"], [9.46, 9.46, "ya"], [9.46, 9.46, "sabéis,"], [9.48, 9.48, "nos"], [9.48, 9.48, "vemos"], [9.48, 9.5, "en"], [9.5, 9.5, "el"], [9.5, 9.58, "próximo"], [9.58, 9.6, "video."]];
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
  // antes / después: la marca nueva barre la vieja
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.pop("#et1", 0.1);
  const w0 = 0.35, w1 = 1.35;
  tl.fromTo("#c2", { clipPath: "inset(0 0 0 100%)" }, { clipPath: "inset(0 0 0 0%)", duration: w1 - w0, ease: "power2.inOut" }, w0);
  tl.fromTo("#corte", { left: 1920 }, { left: 0, duration: w1 - w0, ease: "power2.inOut" }, w0);
  tl.to("#corte", { opacity: 0, duration: 0.2 }, w1);
  M.sonido(w0, "whoosh", { db: -10 });
  M.pop("#et2", w1 - 0.3);
  tl.to(["#et1", "#et2"], { opacity: 0, duration: 0.3 }, t(5) - 0.3);
  // tu nombre, tus colores
  M.cam("cam", t(5) - 0.3, 1.7, P(330, 250), 0.6);
  A.caja("#r1", t(5), t(7) - 0.1);
  M.cam("cam", t(7) - 0.2, 1.5, P(1000, 420), 0.6);
  A.caja("#r2", t(7) + 0.05, t(10) - 0.1);
  // una asistente que ya sabe quién eres
  A.capa("#c3", t(10) - 0.15, "#c2", 0.25);
  M.cam("cam", t(10) - 0.15, 1.65, P(820, 520), 0.6);
  A.caja("#r3", t(11)); A.caja("#r4", t(14) - 0.1);
  // para que responda de verdad: la clave en .env
  const tV = t(17) - 0.2;
  M.cambiarApp(tV, { app: "#a-sf", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.35);
  const k = M.medir({ l: ["#ev-l74", 0, 0.5], e: ["#ev-l74 .e-k", 1, 0.5] });
  M.camL("cam", tV, 1.9, k.l.x - 20, k.l.y + 40, 0.7);
  const l74 = document.querySelector("#ev-l74");
  tl.set("#ev-box", { left: 62, top: l74.offsetTop - 2, width: 46 * 7.22, height: 22 }, 0);
  tl.to("#ev-box", { opacity: 1, duration: 0.3 }, t(26) - 0.1);
  M.curIn("cur", t(22), { x: k.e.x + 160, y: k.e.y + 90 });
  M.curTo("cur", t(22) + 0.05, { x: k.e.x + 14, y: k.e.y + 2 }, 0.6);
  M.clic("cur", t(25));
  M.parpadeo("#ek", t(25) + 0.05, DUR + 1, 1);
  M.fout("#cur", t(26) + 0.4, 0.3);
  M.cam("cam", t(28), 2.15, { x: k.e.x + 40, y: k.l.y }, 1.0);
});
