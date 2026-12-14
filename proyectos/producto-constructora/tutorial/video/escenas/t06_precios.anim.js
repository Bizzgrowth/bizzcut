Motor.iniciar("escena", (M) => {
  // «Supongamos que tienes una empresa de pintura: Pinturas Medina. Le pasas a Claude tu lista de precios, como la
  //  tengas, y le pides: «Reemplaza las partidas de ejemplo por estas: preparación de superficie, estuco, pintura de
  //  muros y techos, por metro cuadrado».»
  const W = V3(M), { tl } = M;
  JS_PREV_AQUI;
  M.ocultar("#cur", 0);
  tl.set("#v-panel", { height: "150px" }, 0);
  // «Supongamos…»: de Safari a VS Code, con la lista de precios del pintor abierta
  M.cambiarApp(0.1, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", 0.4, 4.4);
  // «Le pasas a Claude tu lista de precios»: sube la terminal y se menciona el archivo con @
  tl.to("#v-panel", { height: "330px", duration: 0.45, ease: "power2.inOut" }, w("pasas") - 0.3);
  M.off("#in-vacio", w("pasas") + 0.3); M.on("#in-tx", w("pasas") + 0.3);
  M.type("#tw-p1", w("pasas") + 0.35, 0.04);
  // «Reemplaza las partidas de ejemplo por estas…por metro cuadrado»
  const t2 = w("Reemplaza") - 0.05;
  const largo = document.querySelector("#tw-p2").textContent.length;
  const f2 = M.type("#tw-p2", t2, (wf("cuadrado") - 0.1 - t2) / largo);
  const tE = Math.min(f2 + 0.12, DUR - 0.35);
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u-precios", "#t-spin"], tE);
  M.spin("sp", tE, DUR);
});
