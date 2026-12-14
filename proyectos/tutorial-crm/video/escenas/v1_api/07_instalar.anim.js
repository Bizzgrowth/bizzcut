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
