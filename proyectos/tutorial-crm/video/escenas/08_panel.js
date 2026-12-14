const VOZ0 = 0.0, DUR = 10.6;
const PAL = [[0.307, 0.387, "Una"], [0.387, 0.547, "vez"], [0.547, 0.847, "tenemos"], [0.847, 1.027, "el"], [1.027, 1.307, "sistema"], [1.307, 2.027, "funcionando,"], [2.327, 2.507, "entramos"], [2.507, 2.647, "al"], [2.647, 2.987, "panel."], [3.387, 3.547, "Aquí"], [3.547, 3.947, "podemos"], [3.947, 4.547, "visualizar"], [4.547, 4.747, "los"], [4.747, 5.127, "leads,"], [5.507, 5.987, "organizarlos"], [5.987, 6.227, "según"], [6.227, 6.407, "su"], [6.407, 6.687, "etapa"], [6.687, 7.227, "comercial,"], [7.607, 7.987, "gestionar"], [7.987, 8.687, "conversaciones"], [8.687, 9.007, "y"], [9.007, 9.547, "administrar"], [9.547, 9.747, "las"], [9.747, 9.947, "citas"], [9.947, 10.167, "del"], [10.167, 10.467, "equipo."]];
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
  // Una(0) vez(1) tenemos(2) el(3) sistema(4) funcionando(5) entramos(6) al(7) panel(8) Aquí(9) podemos(10) visualizar(11) los(12)
  // leads(13) organizarlos(14) según(15) su(16) etapa(17) comercial(18) gestionar(19) conversaciones(20) y(21) administrar(22)
  // las(23) citas(24) del(25) equipo(26)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  // «entramos al panel» con el usuario de prueba
  // solo el formulario: el borde izquierdo cae en el fondo del panel de marca, sin cortar su texto
  M.camL("cam", 0, 1.5, 1536 - 1536 / 1.5 + 36 / (1.25 * 1.5), P(0, 393).y, 0.01);
  M.curIn("cur", 0.2, P(1200, 690));
  M.curTo("cur", 0.3, P(1090, 514), 0.9);
  M.mano("cur", 1.25);
  M.clic("cur", t(6));
  M.cargar("sf", t(6) + 0.05, 0.5);
  // entra directo a los leads (el tablero de hoy está vacío: no se muestra)
  A.capa("#c3", t(6) + 0.35, "#c1");
  M.mano("cur", t(6) + 0.35, false);
  M.cam("cam", t(6) + 0.35, 1.15, P(800, 330), 0.01);
  M.curTo("cur", t(6) + 0.5, P(700, 420), 0.7);
  // «visualizar los leads»: por canal
  M.cam("cam", t(11) - 0.2, 1.5, P(1150, 330), 0.6);
  M.curTo("cur", t(11), P(980, 470), 0.5);
  A.caja("#k1", t(13) - 0.1); A.caja("#k2", t(13) + 0.1); A.caja("#k3", t(13) + 0.3);
  tl.to(["#k1", "#k2", "#k3"], { opacity: 0, duration: 0.25 }, t(14) - 0.1);
  // «organizarlos según su etapa comercial»
  tl.to("#c3-s", { y: -560, duration: 0.8, ease: "power2.inOut" }, t(14));
  M.cam("cam", t(14), 1.2, P(900, 390), 0.8);
  A.caja("#k5", t(17) - 0.1, t(19) - 0.2);
  A.caja("#k6", t(18));
  // «gestionar conversaciones» → la bandeja
  M.fout("#cur", t(19) - 0.3, 0.2);
  A.capa("#c5", t(19) - 0.1, "#c3", 0.2);
  tl.set("#fv1", { display: "none" }, t(19)); tl.set("#fv2", { display: "inline" }, t(19));
  M.cam("cam", t(19) - 0.1, 1.35, P(880, 330), 0.7);
  A.caja("#q1", t(20) + 0.1, t(22) - 0.2);
  // «administrar las citas del equipo» → la agenda
  A.capa("#c4", t(22) - 0.15, "#c5", 0.2);
  tl.set("#fv2", { display: "none" }, t(22)); tl.set("#fv1", { display: "inline" }, t(22));
  M.cam("cam", t(22) - 0.15, 1.3, P(700, 330), 0.6);
  A.caja("#a1", t(24) - 0.1);
  A.caja("#a2", t(26) - 0.1);
});
