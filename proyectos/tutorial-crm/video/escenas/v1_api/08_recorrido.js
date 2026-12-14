const VOZ0 = 0.5, DUR = 19.3;
const PAL = [[0.0, 0.44, "entras"], [0.44, 0.62, "con"], [0.62, 0.72, "el"], [0.72, 1.02, "usuario"], [1.02, 1.2, "de"], [1.2, 1.42, "prueba"], [1.42, 1.7, "y"], [1.7, 1.86, "ya"], [1.86, 2.06, "tienes"], [2.06, 2.28, "tu"], [2.28, 2.74, "CRM"], [2.74, 3.7, "funcionando."], [3.9, 4.04, "Tus"], [4.04, 4.28, "leads"], [4.28, 4.76, "llegan"], [4.76, 4.9, "de"], [4.9, 5.34, "WhatsApp,"], [5.7, 6.0, "Instagram"], [6.0, 6.18, "o"], [6.18, 6.6, "Facebook"], [6.6, 6.78, "y"], [6.78, 6.96, "los"], [6.96, 7.12, "ves"], [7.12, 7.3, "por"], [7.3, 7.9, "temperatura"], [7.9, 8.38, "para"], [8.38, 8.62, "saber"], [8.62, 8.88, "a"], [8.88, 9.04, "quién"], [9.04, 9.64, "escribirle"], [9.64, 10.0, "primero."], [10.36, 10.52, "La"], [10.52, 10.76, "agenda"], [10.76, 11.22, "organiza"], [11.22, 11.46, "las"], [11.46, 11.84, "citas"], [11.84, 12.08, "de"], [12.08, 12.32, "cada"], [12.32, 12.88, "profesional"], [12.88, 13.42, "sin"], [13.42, 13.84, "choques"], [13.84, 14.2, "y"], [14.2, 14.36, "en"], [14.36, 14.78, "Inteligencia"], [14.78, 15.3, "Artificial"], [15.3, 15.8, "defines"], [15.8, 16.06, "cómo"], [16.06, 16.28, "habla"], [16.28, 16.46, "tu"], [16.46, 17.18, "asistente"], [17.18, 17.48, "sin"], [17.48, 18.04, "programar."]];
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
  // 1 · entrar con el usuario de prueba
  M.cam("cam", 0, 1.25, P(1000, 420), 0.01);
  M.curIn("cur", 0.3, P(1200, 690));
  M.curTo("cur", 0.45, P(1090, 514), 0.8);
  M.mano("cur", 1.2);
  M.clic("cur", t(5));
  M.cargar("sf", t(5) + 0.05, 0.6);
  A.capa("#c2", t(5) + 0.4, "#c1");
  M.mano("cur", t(5) + 0.4, false);
  M.camL("cam", t(5) + 0.4, 1.12, 0, P(0, 380).y, 0.8);
  M.curTo("cur", t(5) + 0.6, P(560, 420), 0.8);
  // 2 · tus leads, por canal
  M.curTo("cur", t(11) - 0.3, P(75, 163), 0.7);
  M.clic("cur", t(12) + 0.1);
  A.capa("#c3", t(12) + 0.3, "#c2");
  M.cam("cam", t(13), 1.55, P(1150, 330), 0.8);
  M.curTo("cur", t(13) + 0.2, P(980, 470), 0.6);
  A.caja("#k1", t(16)); A.caja("#k2", t(17)); A.caja("#k3", t(19));
  tl.to(["#k1", "#k2", "#k3"], { opacity: 0, duration: 0.25 }, t(22) - 0.1);
  // 3 · por temperatura
  M.cam("cam", t(22) - 0.1, 1.45, P(600, 280), 0.7);
  A.caja("#k4", t(24) - 0.1, t(25) + 0.3);
  tl.to("#c3-s", { y: -560, duration: 0.9, ease: "power2.inOut" }, t(25));
  M.cam("cam", t(25), 1.2, P(900, 390), 0.9);
  A.caja("#k5", t(25) + 0.7, t(28));
  A.caja("#k6", t(28) + 0.05);
  M.cam("cam", t(29), 1.6, P(1250, 300), 0.7);
  // 4 · la agenda, por profesional y sin choques
  M.curTo("cur", t(29) + 0.5, P(81, 262), 0.7);
  M.cam("cam", t(30), 1.15, P(700, 380), 0.6);
  M.clic("cur", t(31));
  A.capa("#c4", t(31) + 0.2, "#c3");
  M.curTo("cur", t(31) + 0.4, P(520, 330), 0.6);
  M.cam("cam", t(33), 1.4, P(700, 330), 0.8);
  A.caja("#a1", t(37) - 0.1, t(42) - 0.3);
  A.caja("#a2", t(39) + 0.1, t(42) - 0.3);
  // 5 · inteligencia artificial: cómo habla tu asistente
  M.cam("cam", t(41), 1.15, P(500, 400), 0.6);
  M.curTo("cur", t(41) - 0.1, P(123, 655), 0.6);
  M.clic("cur", t(43));
  A.capa("#c5", t(43) + 0.2, "#c4");
  M.curTo("cur", t(43) + 0.4, P(1150, 480), 0.7);
  M.cam("cam", t(44), 1.5, P(820, 520), 0.8);
  A.caja("#i1", t(47) - 0.15, t(49) - 0.1);
  A.caja("#i2", t(49));
});
