const VOZ0 = 0.5, DUR = 16.43;
const PAL = [[0.0, 0.2, "Es"], [0.2, 0.38, "un"], [0.38, 0.72, "CRM"], [0.72, 1.06, "para"], [1.06, 1.26, "cualquier"], [1.26, 1.62, "negocio"], [1.62, 1.78, "que"], [1.78, 2.02, "vende"], [2.02, 2.26, "por"], [2.26, 2.48, "chat,"], [2.7, 2.8, "una"], [2.8, 3.54, "inmobiliaria,"], [3.72, 3.86, "una"], [3.86, 4.28, "academia,"], [4.52, 4.68, "una"], [4.68, 5.0, "tienda"], [5.0, 5.22, "o"], [5.22, 5.48, "una"], [5.48, 5.88, "agencia."], [6.42, 6.68, "Reúne"], [6.68, 6.86, "tus"], [6.86, 7.08, "leads,"], [7.28, 7.36, "tu"], [7.36, 7.58, "agenda"], [7.58, 7.74, "y"], [7.74, 7.98, "tus"], [7.98, 8.24, "cobros"], [8.24, 8.54, "en"], [8.54, 8.66, "un"], [8.66, 8.84, "solo"], [8.84, 9.18, "panel"], [9.18, 9.46, "con"], [9.46, 9.58, "un"], [9.58, 9.88, "agente"], [9.88, 10.12, "de"], [10.12, 10.34, "IA"], [10.34, 10.54, "que"], [10.54, 10.86, "atiende"], [10.86, 11.1, "por"], [11.1, 11.54, "WhatsApp,"], [11.84, 12.14, "Instagram"], [12.14, 12.38, "y"], [12.38, 12.78, "Facebook"], [12.78, 13.0, "y"], [13.0, 13.2, "le"], [13.2, 13.32, "pasa"], [13.32, 13.4, "a"], [13.4, 13.5, "tu"], [13.5, 13.9, "equipo"], [13.9, 14.16, "lo"], [14.16, 14.38, "que"], [14.38, 14.62, "necesita"], [14.62, 14.84, "una"], [14.84, 15.18, "persona."]];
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
  // tablero: sirve para cualquier negocio que vende por chat
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.cam("cam", 0.2, 1.12, P(800, 330), 5.6);
  [11, 13, 15, 17].forEach((i, k) => M.pop(`#n${k}`, t(i) - 0.05));
  tl.to("#negs", { opacity: 0, y: 20, duration: 0.35 }, t(19) - 0.1);
  // tus leads (por temperatura)
  A.capa("#c2", t(21) - 0.15, "#c1", 0.2);
  tl.set("#c2-s", { y: -330 }, 0);
  M.cam("cam", t(21) - 0.15, 1.2, P(900, 400), 0.6);
  A.caja("#b2", t(21) + 0.1, t(23) - 0.2);
  // tu agenda
  A.capa("#c3", t(23) - 0.15, "#c2", 0.2);
  M.cam("cam", t(23) - 0.15, 1.2, P(900, 380), 0.5);
  // y tus cobros (el grupo Ventas y cobros del menú)
  M.cam("cam", t(26) - 0.2, 1.75, P(170, 370), 0.6);
  A.caja("#b3", t(26) + 0.1, t(29) + 0.2);
  // en un solo panel
  M.camReset("cam", t(29) - 0.1, 0.8);
  // con un agente de IA: la bandeja de Chatwoot, la IA respondiendo
  A.capa("#c4", t(31) - 0.1, "#c3", 0.25);
  tl.set("#fv1", { display: "none" }, t(31)); tl.set("#fv2", { display: "inline" }, t(31));
  M.cam("cam", t(31) - 0.1, 1.45, P(880, 300), 0.8);
  A.caja("#b4", t(33) + 0.1, t(39) - 0.3);
  // por WhatsApp…
  M.cam("cam", t(39) - 0.3, 1.7, P(250, 250), 0.6);
  A.caja("#b5", t(39), t(43));
  // …y le pasa a tu equipo lo que necesita una persona
  A.caja("#b6", t(44));
  A.caja("#b7", t(51) - 0.2);
  M.cam("cam", t(51) - 0.3, 1.95, P(300, 225), 0.8);
});
