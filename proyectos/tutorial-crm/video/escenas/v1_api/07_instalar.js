const VOZ0 = 1.4, DUR = 23.38;
const PAL = [[0.0, 0.34, "Aquí"], [0.34, 0.6, "viene"], [0.6, 0.82, "lo"], [0.82, 1.16, "bueno."], [1.48, 1.64, "Abre"], [1.64, 1.9, "Cloud"], [1.9, 2.2, "Code"], [2.2, 2.42, "en"], [2.42, 2.62, "la"], [2.62, 3.06, "carpeta"], [3.06, 3.22, "y"], [3.22, 3.54, "pídele"], [3.54, 3.72, "con"], [3.72, 3.9, "tus"], [3.9, 4.4, "palabras."], [5.04, 5.56, "Instálalo"], [5.56, 5.9, "y"], [5.9, 6.24, "córrelo"], [6.24, 6.44, "con"], [6.44, 6.66, "datos"], [6.66, 6.9, "de"], [6.9, 7.08, "prueba."], [7.42, 7.66, "Cloud"], [7.66, 8.06, "lee"], [8.06, 8.6, "el"], [8.6, 9.14, "readme."], [9.34, 9.42, "Ve"], [9.42, 9.58, "que"], [9.58, 9.8, "solo"], [9.8, 10.26, "necesita"], [10.26, 10.56, "Docker"], [10.56, 10.8, "y"], [10.8, 10.98, "corre"], [10.98, 11.32, "el"], [11.32, 11.68, "instalador."], [11.9, 12.1, "Mira"], [12.1, 12.44, "esto,"], [12.58, 12.74, "Docker"], [12.74, 12.9, "se"], [12.9, 13.1, "quedó"], [13.1, 13.28, "sin"], [13.28, 13.56, "redes."], [13.84, 14.24, "Cloud"], [14.24, 14.64, "lee"], [14.64, 14.96, "el"], [14.96, 15.22, "error"], [15.22, 15.62, "y"], [15.62, 15.8, "lo"], [15.8, 16.08, "resuelve"], [16.08, 16.38, "solo"], [16.38, 16.62, "con"], [16.62, 16.8, "una"], [16.8, 17.12, "subred"], [17.12, 17.52, "propia."], [17.92, 18.22, "Luego"], [18.22, 18.62, "carga"], [18.62, 18.84, "los"], [18.84, 19.08, "datos"], [19.08, 19.36, "de"], [19.36, 19.54, "demo"], [19.54, 19.8, "y"], [19.8, 19.94, "te"], [19.94, 20.08, "deja"], [20.08, 20.26, "el"], [20.26, 20.52, "panel"], [20.52, 21.06, "listo."]];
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
  M.ocultar("#cur", 0);
  A.titulo("tt", 1.2);
  const LH = 15, VH = 864;
  const m = M.medir({ term: ["#v-panel", 0, 0], ed: ["#rd", 0, 0], main: ["#v .v-main", 0, 0], tg: ["#tg-off", 0.5, 0.5] }, { mostrar: ["#v-panel"] });
  // panel abierto: arriba del panel quedan ~ 430 px de editor; el panel ocupa 316 + cabecera
  const PANEL_TOP = VH - 22 - 316;               // borde superior del panel (barra de estado de 22 px)
  const L = m.main.x + 18;
  const enPanel = (tt, s = 1.62, d = 0.8) => M.camL("cam", tt, s, L, VH - 22 - (VH / s) / 2 + 6, d);
  // 1 · abre la terminal integrada y arranca claude
  M.cam("cam", 0, 1.0, { x: 768, y: 432 }, 0.01);
  M.curIn("cur", 1.35, { x: m.tg.x - 200, y: m.tg.y + 160 });
  M.curTo("cur", 1.4, m.tg, 0.7);
  const tOpen = t(4) - 0.2;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  M.fout("#cur", tOpen + 0.3, 0.2);
  enPanel(tOpen + 0.1, 1.55, 0.9);
  const fc = M.type("#tw-cl", tOpen + 0.5, 0.07);
  M.enter(fc + 0.2);
  M.off("#zk", fc + 0.2);
  M.on("#ban", fc + 0.45); M.on("#inw", fc + 0.45);
  M.sonido(fc + 0.45, "respuesta");
  // 2 · el pedido con sus palabras
  M.off("#in-vacio", t(15) - 0.25); M.on("#in-tx", t(15) - 0.25);
  const fp = M.type("#tw-p", t(15) - 0.2, (t(21) + 0.4 - t(15)) / 40);
  const tE = fp + 0.3;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, tE + 0.7);
  // 3 · lee el README: el editor baja a «Instalación rápida»
  const tR = Math.max(tE + 0.5, t(22));
  M.lineas(["#r1"], tR);
  tl.set("#rd-code", { y: 0 }, 0);
  const top = (n) => document.querySelector(`#rd-l${n}`).offsetTop;
  const bot = (n) => { const e = document.querySelector(`#rd-l${n}`); return e.offsetTop + e.offsetHeight; };
  tl.to("#rd-code", { y: -top(91), duration: 0.9, ease: "power2.inOut" }, tR + 0.1);
  tl.set("#rd-box", { left: 60, top: top(95) - 2, width: 84 * 7.22, height: bot(100) - top(95) + 4 }, 0);
  tl.to("#rd-box", { opacity: 1, duration: 0.3 }, tR + 0.9);
  const edP = M.medir({ c: ["#rd", 0, 0] }).c;
  M.camL("cam", tR, 1.45, edP.x + 10, edP.y + 220, 0.8);
  M.clase("#r1-d", tR + 0.5, "dot ok"); M.on("#r1-r", tR + 0.5);
  // 4 · solo necesita Docker → corre el instalador
  enPanel(t(26) - 0.5, 1.62, 0.8);
  tl.to("#rd-box", { opacity: 0, duration: 0.3 }, t(26));
  M.respuesta("#x1", t(26) - 0.3);
  M.on("#b1", t(32) - 0.2);
  M.archivo("#x-_env", t(32) + 0.3);
  tl.set("#x-_env", { display: "flex" }, t(32) + 0.3);
  M.off("#sp-a", t(32) - 0.2); M.on("#sp-b", t(32) - 0.2, "inline");
  M.spin("sp", t(32) - 0.2, t(35) - 0.1);
  // 5 · «Mira esto: Docker se quedó sin redes»
  const tErr = t(35) - 0.1;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  M.off("#t-spin", tErr);
  M.camL("cam", tErr + 0.1, 2.05, L, VH - 22 - 6.5 * LH - 4 * 15, 0.7);
  // 6 · lo resuelve con una subred propia
  enPanel(t(42) - 0.3, 1.62, 0.7);
  M.respuesta("#x2", t(42) - 0.2);
  M.on("#b2", t(50) - 0.3);
  M.on("#t-spin", t(50) - 0.3);
  M.spin("sp", t(50) - 0.3, t(53) + 0.6);
  M.off("#t-spin", t(53) + 0.6);
  M.clase("#b2-d", t(53) + 0.6, "dot ok"); M.on("#b2-r", t(53) + 0.6); M.exito(t(53) + 0.6);
  // 7 · datos de demo
  M.on("#b3", t(54) - 0.1); M.clase("#b3-d", t(54) + 0.3, "dot ok"); M.on("#b3-r", t(54) + 0.3);
  M.on("#b4", t(56)); M.clase("#b4-d", t(59), "dot ok"); M.on("#b4-r", t(59));
  // 8 · panel listo
  M.respuesta("#x3", t(61) - 0.2);
  tl.fromTo("#url-ok", { backgroundColor: "rgba(63,143,107,0)" }, { backgroundColor: "rgba(63,143,107,.25)", duration: 0.4 }, t(64));
  M.camL("cam", t(61), 1.85, L, VH - 22 - 4.5 * LH - 4 * 15, 0.8);
});
