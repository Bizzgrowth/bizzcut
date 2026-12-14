Motor.iniciar("escena", (M) => {
  // «Para el agente que atiende a los clientes, le pedimos a Claude que le escriba qué datos pedir, en qué zonas
  //  trabajas y cómo agendar la visita.»
  const A = AY(M), W = V3(M), { tl } = M;
  JS_PREV_AQUI;
  tl.set("#v-panel", { height: "330px" }, 0);
  M.ocultar("#cur", 0);
  // del PDF (escena anterior) a VS Code, con la caja de Claude lista
  // estado inicial explícito: los fromTo posteriores sobre las mismas ventanas se pintan al construirse
  tl.set("#sf-app", { opacity: 1, scale: 1 }, 0); tl.set("#a-vs", { opacity: 0 }, 0);
  // continúa el encuadre con que termina la escena anterior (PDF ampliado en el logo, con su resalte) y se abre al cambiar de app
  const pg = A.pagina("sf"), S0 = 1.3;
  const x0 = Math.min(0, Math.max(1920 - 1920 * S0, 960 - (pg.x + 600) * 1.25 * S0));
  const y0 = Math.min(0, Math.max(1080 - 1080 * S0, 540 - (pg.y + 260) * 1.25 * S0));
  tl.set("#cam", { scale: S0, x: x0, y: y0 }, 0);
  tl.to("#cam", { scale: 1, x: 0, y: 0, duration: 0.45, ease: "power2.inOut" }, 0.05);
  tl.set("#hpdf", { opacity: 1 }, 0);
  M.cambiarApp(0.05, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", 0.3, 4.0);
  M.off("#in-vacio", 0.3); M.on("#in-tx", 0.3);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", 0.35, (w("escriba") - 0.45 - 0.35) / largo);
  const tE = fp + 0.1;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u-agente", tE);
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  M.spin("sp", tE + 0.05, tE + 0.6);
  paso("a-e1", tE + 0.1, 0.2);
  paso("a-b1", tE + 0.35, 0.2);
  M.respuesta("#a-x1", tE + 0.6);
  // Safari: Inteligencia artificial › Comportamiento, ya publicado
  const tS = w("datos") - 0.35;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  A.capa("#c1", tS, "#pdf");
  tl.set("#c1-s", { y: -680 }, 0);
  // «qué datos pedir»
  W.resalte("#ha1", w("datos") - 0.1, w("zonas") - 0.45);
  // «en qué zonas trabajas»
  W.scroll("#c1-s", w("en", 1) - 0.25, 1450, 0.7);
  W.resalte("#ha2", w("zonas") - 0.05, w("agendar") - 0.25);
  // «y cómo agendar la visita»
  W.resalte("#ha3", w("agendar") - 0.15, null);
});
