Motor.iniciar("escena", (M) => {
  // y(0) ejecutamos(1) Claude(2) Code(3) Aquí(4) es(5) donde(6) empieza(7) la(8) magia(9) Le(10) pedimos(11) que(12) lea(13) el(14)
  // proyecto(15) instale(16) las(17) dependencias(18) y(19) ponga(20) a(21) funcionar(22) el(23) CRM(24) utilizando(25) Docker(26)
  // Claude(27) analiza(28) el(29) código(30) identifica(31) los(32) requisitos(33) y(34) nos(35) ayuda(36) a(37) resolver(38)
  // los(39) errores(40) de(41) instalación(42)
  const A = AY(M), { tl } = M;
  M.ocultar("#cur", 0);
  const LH = 15, VH = 864;
  const m = M.medir({ main: ["#v .v-main", 0, 0], tg: ["#tg-off", 0.5, 0.5] }, { mostrar: ["#v-panel"] });
  const L = m.main.x + 18;
  const enPanel = (tt, s = 1.62, d = 0.8) => M.camL("cam", tt, s, L, VH - 22 - (VH / s) / 2 + 6, d);
  // «y ejecutamos Claude Code»: abre la terminal integrada y arranca claude
  M.cam("cam", 0, 1.0, { x: 768, y: 432 }, 0.01);
  M.curIn("cur", 0, { x: m.tg.x - 120, y: m.tg.y + 110 });
  M.curTo("cur", 0.02, m.tg, Math.max(0.2, t(1) - 0.1));
  const tOpen = t(1) + 0.05;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  M.fout("#cur", tOpen + 0.25, 0.2);
  enPanel(tOpen + 0.05, 2.15, 0.6);
  const fc = M.type("#tw-cl", tOpen + 0.3, 0.06);
  M.enter(fc + 0.12);
  M.off("#zk", fc + 0.12);
  M.on("#ban", Math.max(fc + 0.3, t(2))); M.on("#inw", Math.max(fc + 0.3, t(2)));
  M.sonido(Math.max(fc + 0.3, t(2)), "respuesta");
  // «Aquí es donde empieza la magia: le pedimos que lea el proyecto, instale las dependencias y ponga a funcionar el CRM…»
  M.off("#in-vacio", t(10) - 0.2); M.on("#in-tx", t(10) - 0.2);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", t(10) - 0.15, (t(26) + 0.2 - t(10)) / largo);
  const tE = fp + 0.2;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, t(28));
  // «Claude analiza el código»: lee el README
  const tR = Math.max(tE + 0.25, t(27));
  M.lineas(["#r1"], tR);
  tl.set("#rd-code", { y: 0 }, 0);
  const top = (n) => document.querySelector(`#rd-l${n}`).offsetTop;
  const bot = (n) => { const e = document.querySelector(`#rd-l${n}`); return e.offsetTop + e.offsetHeight; };
  tl.to("#rd-code", { y: -top(88), duration: 0.8, ease: "power2.inOut" }, tR + 0.1);
  const edP = M.medir({ c: ["#rd", 0, 0] }).c;
  M.camL("cam", tR + 0.1, 1.7, edP.x + 10, edP.y + 190, 0.6);
  M.clase("#r1-d", tR + 0.4, "dot ok"); M.on("#r1-r", tR + 0.4);
  // «identifica los requisitos»: Docker con Compose v2 y openssl
  tl.set("#rd-box", { left: 60, top: top(93) - 2, width: 50 * 7.22, height: bot(93) - top(93) + 4 }, 0);
  tl.to("#rd-box", { opacity: 1, duration: 0.25 }, t(31));
  M.camL("cam", t(31) - 0.2, 2.0, edP.x + 10, edP.y + 34 + top(93) - top(88), 0.5);
  // corre el instalador
  tl.to("#rd-box", { opacity: 0, duration: 0.2 }, t(34) - 0.1);
  enPanel(t(34) - 0.15, 1.95, 0.5);
  M.respuesta("#x1", t(34) - 0.1);
  M.on("#b1", t(35) + 0.1);
  M.off("#sp-a", t(35)); M.on("#sp-b", t(35), "inline");
  tl.set("#x-_env", { display: "flex" }, t(36)); M.archivo("#x-_env", t(36));
  // «nos ayuda a resolver los errores de instalación»: falla la red de Docker → subred propia → en marcha
  const tErr = t(38) - 0.15;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  M.camL("cam", tErr, 2.05, L, VH - 22 - 6.5 * LH - 4 * 15, 0.4);
  M.on("#b2", t(40) - 0.05);
  M.spin("sp", t(40) - 0.05, t(42) + 0.1);
  M.off("#t-spin", t(42) + 0.15);
  M.clase("#b2-d", t(42) + 0.15, "dot ok"); M.on("#b2-r", t(42) + 0.15); M.exito(t(42) + 0.15);
  enPanel(t(42), 1.95, 0.5);
});
