Motor.iniciar("escena", (M) => {
  // y(0) ejecutamos(1) Claude(2) Code(3) Aquí(4) … magia(9) Le(10) pedimos(11) … Docker(26) Claude(27) analiza(28) el(29)
  // código(30) identifica(31) los(32) requisitos(33) y(34) nos(35) ayuda(36) a(37) resolver(38) los(39) errores(40) de(41) instalación(42)
  const W = V3(M), { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5] });
  W.rotulo("#rot", 0.4, 4.4);
  // «y ejecutamos Claude Code»: abre la terminal integrada, la maximiza y arranca claude
  M.curIn("cur", 0, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.05, m.tg, 0.5);
  const tOpen = 0.6;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  // vista natural: README arriba y la terminal abajo a media altura mientras hay poco texto
  tl.set("#v-panel", { height: "318px" }, tOpen + 0.05);
  M.fout("#cur", tOpen + 0.35, 0.2);
  const tMax = 99;
  const fc = M.type("#tw-cl", tOpen + 0.45, 0.06);
  M.enter(fc + 0.1);
  M.off("#zk", fc + 0.1);
  const tBan = fc + 0.12;
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // «Le pedimos que lea el proyecto, instale las dependencias y ponga a funcionar el CRM utilizando Docker»
  M.off("#in-vacio", t(10) - 0.2); M.on("#in-tx", t(10) - 0.2);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", t(10) - 0.15, (t(26) - 0.1 - t(10)) / largo);
  const tE = fp + 0.25;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, t(42) + 0.3);
  // «Claude analiza el código, identifica los requisitos»
  const tR = Math.max(tE + 0.35, t(27));
  M.lineas(["#r1"], tR);
  M.clase("#r1-d", tR + 0.5, "dot ok"); M.on("#r1-r", tR + 0.5);
  M.respuesta("#x1", t(31));
  M.on("#b1", t(34) - 0.2);
  M.off("#sp-a", t(34)); M.on("#sp-b", t(34), "inline");
  // «y nos ayuda a resolver los errores de instalación»: falla la red de Docker → subred propia → en marcha
  const tErr = t(36) - 0.1;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  M.respuesta("#x2", t(38) - 0.1);
  M.on("#b2", t(40) - 0.2);
  const tOk = t(42) - 0.05;
  M.off("#t-spin", tOk);
  M.clase("#b2-d", tOk, "dot ok"); M.on("#b2-r", tOk); M.exito(tOk);
});
