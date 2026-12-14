Motor.iniciar("escena", (M) => {
  // Ahora(0) viene(1) lo(2) interesante(3) vamos(4) a(5) personalizarlo(6) Le(7) pedimos(8) a(9) Claude(10) que(11) adapte(12)
  // toda(13) la(14) identidad(15) visual(16) a(17) nuestra(18) empresa(19) nombre(20) logo(21) colores(22) y(23) estructura(24)
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // «Ahora viene lo interesante»: el panel original sigue en Safari; se pasa a VS Code, donde sigue la sesión de Claude Code
  const tV = t(3) + 0.2;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", tV + 0.4, tV + 4.4);
  // «vamos a personalizarlo. Le pedimos a Claude que adapte toda la identidad visual…»
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = tV + 0.5;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const f1 = M.type("#tw-p", t0, (t(12) - t0) / largo);
  const e1 = f1 + 0.15;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, t(24) + 0.3);
  const paso = (id, tt, d = 0.35) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("e1", t(15) - 0.1);           // «identidad visual» → la paleta
  paso("e2", t(19) - 0.1);           // tipografía
  paso("e3", t(20) - 0.05);          // «nombre, logo» → el logotipo
  paso("e4", t(21) + 0.1);           // estructura: el menú de la agencia
  paso("w1", t(22) - 0.05);          // el campo nuevo
  paso("b1", t(22) + 0.4, 0.4);      // reconstruye el panel
  M.off("#t-spin", t(24) - 0.2);
  M.respuesta("#x1", t(24) - 0.2); M.exito(t(24) - 0.2);
});
