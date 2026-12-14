const VOZ0 = 0.0, DUR = 20.6667;
const PAL = [[0.22, 0.46, "Este"], [0.46, 1.2, "CRM"], [1.2, 1.38, "está"], [1.38, 1.8, "pensado"], [1.8, 2.04, "para"], [2.04, 2.46, "negocios"], [2.46, 2.62, "que"], [2.62, 2.86, "venden"], [2.86, 3.08, "por"], [3.08, 3.58, "WhatsApp,"], [3.9, 4.26, "Instagram"], [4.26, 4.46, "y"], [4.46, 4.98, "Facebook,"], [5.32, 6.12, "inmobiliarias,"], [6.32, 6.88, "agencias,"], [7.26, 7.56, "clínicas,"], [7.96, 8.28, "academias"], [8.28, 8.5, "y"], [8.5, 8.72, "e"], [8.72, 9.08, "-commerce."], [9.42, 9.9, "Centraliza"], [9.9, 10.14, "tus"], [10.14, 10.58, "clientes"], [10.58, 11.42, "potenciales,"], [11.7, 12.34, "conversaciones,"], [12.7, 12.98, "citas"], [12.98, 13.2, "y"], [13.2, 13.68, "procesos"], [13.68, 14.28, "comerciales"], [14.28, 14.56, "en"], [14.56, 14.72, "un"], [14.72, 14.94, "solo"], [14.94, 15.2, "lugar."], [15.2, 15.52, "Y"], [15.52, 15.76, "lo"], [15.76, 16.04, "mejor,"], [16.3, 16.52, "puedes"], [16.52, 17.02, "integrar"], [17.02, 17.4, "agentes"], [17.4, 17.66, "de"], [17.66, 17.86, "IA"], [17.86, 18.12, "para"], [18.12, 18.72, "automatizar"], [18.72, 18.88, "la"], [18.88, 19.26, "atención"], [19.26, 19.52, "y"], [19.52, 19.96, "gestionar"], [19.96, 20.18, "tus"], [20.18, 20.5, "leads."]];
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
  // Este(0) CRM(1) está(2) pensado(3) para(4) negocios(5) que(6) venden(7) por(8) WhatsApp(9) Instagram(10) y(11) Facebook(12)
  // inmobiliarias(13) agencias(14) clínicas(15) academias(16) y(17) e(18) -commerce(19) Centraliza(20) tus(21) clientes(22)
  // potenciales(23) conversaciones(24) citas(25) y(26) procesos(27) comerciales(28) en(29) un(30) solo(31) lugar(32) Y(33) lo(34)
  // mejor(35) puedes(36) integrar(37) agentes(38) de(39) IA(40) para(41) automatizar(42) la(43) atención(44) y(45) gestionar(46)
  // tus(47) leads(48)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const corte = (a, de, tt) => { A.capa(a, tt, de); };
  const favCw = (tt, cw) => { tl.set(cw ? "#fv1" : "#fv2", { display: "none" }, tt); tl.set(cw ? "#fv2" : "#fv1", { display: "inline" }, tt); };
  M.ocultar("#cur", 0);
  tl.set("#c2-s", { y: -560 }, 0);
  // los leads con datos: un CRM para negocios que venden por chat
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.cam("cam", 0.02, 1.12, P(820, 470), t(9) - 0.3);
  // «por WhatsApp, Instagram y Facebook»: el canal de cada lead
  M.cam("cam", t(9) - 0.25, 1.5, P(900, 520), 0.6);
  A.caja("#k1", t(9) - 0.05, t(13) - 0.3);
  A.caja("#k2", t(9) + 0.1, t(13) - 0.3); A.caja("#k3", t(10), t(13) - 0.3);
  // «inmobiliarias, agencias, clínicas, academias y e-commerce»: fichas grandes sobre los leads
  M.cam("cam", t(13) - 0.3, 1.05, P(768, 360), 0.6);
  [13, 14, 15, 16, 19].forEach((i, k) => M.pop(`#n${k}`, t(i) - 0.05));
  tl.to("#negs", { opacity: 0, y: 20, duration: 0.3 }, t(20) - 0.35);
  // «centraliza tus clientes potenciales»: los leads
  M.cam("cam", t(20) - 0.1, 1.35, P(700, 560), 0.6);
  A.caja("#k4", t(22) - 0.05, t(24) - 0.05);
  // «conversaciones» → el chat (corte)
  corte("#c4", "#c1", t(24) - 0.05); favCw(t(24) - 0.05, true);
  M.cam("cam", t(24) - 0.05, 1.3, P(880, 330), 0.01);
  // «citas» → la agenda (corte)
  corte("#c3", "#c4", t(25) - 0.05); favCw(t(25) - 0.05, false);
  M.cam("cam", t(25) - 0.05, 1.35, P(850, 400), 0.01);
  A.caja("#b3", t(25) + 0.15, t(27) - 0.1);
  // «procesos comerciales» → las etapas (corte)
  corte("#c2", "#c3", t(27) - 0.05);
  M.cam("cam", t(27) - 0.05, 1.2, P(900, 390), 0.01);
  A.caja("#b2", t(27) + 0.15, t(29) - 0.1);
  // «en un solo lugar» → todo el panel (corte)
  corte("#c1", "#c2", t(29) - 0.05);
  M.cam("cam", t(29) - 0.05, 1.0, P(768, 394), 0.01);
  M.cam("cam", t(29), 1.08, P(780, 420), t(37) - t(29) - 0.3);
  // «agentes de IA para automatizar la atención» → la IA respondiendo (corte)
  corte("#c4", "#c1", t(37) - 0.1); favCw(t(37) - 0.1, true);
  M.cam("cam", t(37) - 0.1, 1.45, P(880, 300), 0.01);
  A.caja("#b4", t(40), t(46) - 0.2);
  // «y gestionar tus leads»: la ficha del lead
  M.cam("cam", t(46) - 0.25, 1.8, P(1330, 200), 0.6);
  A.caja("#b5", t(46) + 0.1);
});
