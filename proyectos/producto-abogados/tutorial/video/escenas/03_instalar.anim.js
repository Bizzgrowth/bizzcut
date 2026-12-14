Motor.iniciar("escena", (M) => {
  // A(55) Claude Code le pedimos(59) «Instala(60) … WhatsApp(76) Luego dime cómo entro(80)» Claude(81) lee(82) el proyecto(84)
  // instala(85) lo que hace falta(89) y deja(91) corriendo el CRM(94) la asistente(96) y la bandeja del equipo(101)
  // Si(102) algo falla(104) en el camino(107) lo resuelve(109) Al(110) final nos entrega(113) la dirección(115) y las contraseñas(118)
  const { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5] });
  // abre la terminal integrada y arranca claude
  M.curIn("cur", 0.05, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.1, m.tg, 0.45);
  const tOpen = 0.6;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  tl.set("#v-panel", { height: "318px" }, tOpen + 0.05);
  M.fout("#cur", tOpen + 0.3, 0.2);
  const fc = M.type("#tw-cl", tOpen + 0.35, 0.06);
  M.enter(fc + 0.1); M.off("#zk", fc + 0.1);
  const tBan = fc + 0.12;
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // el pedido, al ritmo de la voz
  const t0 = Math.max(tBan + 0.3, t(60) - 0.15);
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", t0, (tf(80) - 0.1 - t0) / largo);
  const tE = fp + 0.2;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  tl.to("#v-panel", { height: "560px", duration: 0.5, ease: "power2.inOut" }, tE + 0.1);   // la terminal crece con la sesión
  M.spin("sp", tE, t(113));
  const paso = (id, tt, d = 0.4) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); };
  // «Claude lee el proyecto»
  paso("r1", Math.max(tE + 0.3, t(82)));
  paso("r2", Math.max(tE + 0.9, t(84)));
  // «instala lo que hace falta»
  M.respuesta("#x1", t(85));
  M.on("#b1", t(88));
  M.off("#sp-a", t(88)); M.on("#sp-b", t(88), "inline");
  // «y deja corriendo el CRM, la asistente y la bandeja del equipo»: las imágenes se construyen…
  const filas = [...document.querySelectorAll("#b1-r > .tr")];
  tl.set("#b1-r", { display: "block" }, t(91));
  filas.forEach((f, k) => tl.set(f, { display: k < 4 ? "block" : "none" }, 0));
  filas.forEach((f, k) => { if (k < 4) tl.fromTo(f, { opacity: 0 }, { opacity: 1, duration: 0.15 }, [t(92), t(94), t(96), t(99)][k]); });
  // «Si algo falla en el camino»: la red de Docker
  const tErr = t(104) - 0.1;
  filas.forEach((f, k) => { if (k >= 4) tl.set(f, { display: "block" }, tErr); });
  M.clase("#b1-d", tErr, "dot err"); M.error(tErr);
  M.respuesta("#x2", t(105) + 0.2);
  // «lo resuelve»
  M.on("#b2", t(107) + 0.1);
  const tOk = t(109);
  M.clase("#b2-d", tOk, "dot ok"); M.on("#b2-r", tOk); M.exito(tOk);
  paso("b3", t(110), 0.7);
  // «Al final nos entrega la dirección y las contraseñas»
  M.off("#t-spin", t(113) - 0.1);
  M.respuesta("#x3", t(113) - 0.1);
  tl.set(["#x3-a", "#x3-b", "#x3-c", "#x3-d"], { opacity: 0 }, 0);
  tl.to(["#x3-a", "#x3-b", "#x3-c"], { opacity: 1, duration: 0.25, stagger: 0.25 }, t(115) - 0.2);
  tl.to("#x3-d", { opacity: 1, duration: 0.3 }, t(118) - 0.3);
  M.camL("cam", t(115) - 0.3, 1.38, 443, 700, 1.2);
});
