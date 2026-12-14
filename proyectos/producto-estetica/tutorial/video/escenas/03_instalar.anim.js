Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5] });
  W.rotulo("#rot", 0.3, 5.5);
  // «Ahora le damos el trabajo a Claude Code»: abre la terminal integrada y arranca claude
  M.curIn("cur", 0, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.05, m.tg, 0.45);
  const tOpen = 0.55;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  tl.set("#v-panel", { height: "318px" }, tOpen + 0.05);
  M.fout("#cur", tOpen + 0.3, 0.2);
  const fc = M.type("#tw-cl", tOpen + 0.35, 0.05);
  M.enter(fc + 0.08); M.off("#zk", fc + 0.08);
  const tBan = fc + 0.1;
  M.on("#ban", tBan); M.on("#inw", tBan); M.sonido(tBan, "respuesta");
  // el pedido, escrito mientras la voz lo dice
  const tP = Math.max(tBan + 0.2, w("instala") - 0.1);
  M.off("#in-vacio", tP); M.on("#in-tx", tP);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", tP, (w("panel") + 0.35 - tP) / largo);
  const tE = Math.max(fp + 0.2, w("claude", 2) - 0.2);
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  tl.set("#v-panel", { height: "560px" }, tE);                         // más espacio para lo que hace Claude
  M.spin("sp", tE, w("contrasenas") + 0.2);
  // «revisa qué necesita»
  M.lineas(["#r1"], w("revisa") - 0.1);
  M.clase("#r1-d", w("revisa") + 0.3, "dot ok"); M.on("#r1-r", w("revisa") + 0.3);
  M.on("#b0", w("necesita"));
  M.clase("#b0-d", w("necesita") + 0.45, "dot ok"); M.on("#b0-r", w("necesita") + 0.45);
  // «levanta el CRM, la asistente y la bandeja del equipo»: el instalador falla por la red de Docker
  M.on("#b1", w("levanta"));
  M.off("#sp-a", w("levanta")); M.on("#sp-b", w("levanta"), "inline");
  const tErr = w("bandeja") - 0.1;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  // «y resuelve lo que se atraviese»
  M.respuesta("#x2", w("resuelve") - 0.15);
  M.on("#b2", w("atraviese"));
  const tOk = w("final") - 0.05;
  M.clase("#b2-d", tOk, "dot ok"); M.on("#b2-r", tOk); M.exito(tOk);
  M.on("#b3", tOk + 0.15);
  M.clase("#b3-d", w("direccion") - 0.1, "dot ok"); M.on("#b3-r", w("direccion") - 0.1);
  // «Al final nos da la dirección y las contraseñas»
  M.off("#t-spin", w("contrasenas") + 0.2);
  M.respuesta("#x3", w("direccion") + 0.15);
  // acerca el resumen final para leer la dirección y dónde están las contraseñas
  M.camL("cam", w("direccion") - 0.3, 1.4, 448, 560, 1.0);   // borde izquierdo justo en el panel de la terminal
});
