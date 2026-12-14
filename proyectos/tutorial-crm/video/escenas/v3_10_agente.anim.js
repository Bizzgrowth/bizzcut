Motor.iniciar("escena", (M) => {
  // Segundo(0) configuramos(1) nuestro(2) agente(3) de(4) inteligencia(5) artificial(6) para(7) que(8) conozca(9) negocio(10)
  // entienda(11) los(12) servicios(13) y(14) tenga(15) instrucciones(16) para(17) atender(18) a(19) nuestros(20) clientes(21)
  const A = AY(M), W = V3(M), { tl } = M;
  // la sesión de Claude Code tal como terminó en el paso 4 (todo a la vista, sin el cursor de escritura)
  document.querySelectorAll("#flow .h").forEach((e) => { if (!["t-spin", "in-tx"].includes(e.id)) e.classList.remove("h"); });
  document.querySelectorAll("#flow .dot.run").forEach((e) => (e.className = "dot ok"));
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  // «Segundo»: a Safari, al panel ya personalizado → Inteligencia artificial › Comportamiento
  const tS = t(0) + 0.35;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  W.rotulo("#rot", tS + 0.3, tS + 4.3);
  M.curIn("cur", tS + 0.4, P(1250, 420));
  // «configuramos nuestro agente de inteligencia artificial»: Luz, su tono y su identidad
  W.resalte("#h1", t(3) - 0.1, t(8));
  M.curTo("cur", t(5), P(1000, 470), 0.9);
  // «para que conozca el negocio»
  M.curTo("cur", t(8) - 0.2, P(530, 282), 0.8);
  M.clic("cur", t(10) - 0.25);
  A.capa("#c2", t(10) - 0.1, "#c1");
  // «entienda los servicios y tenga instrucciones para atender a nuestros clientes»: lo que Luz sabe
  M.curTo("cur", t(11) + 0.1, P(530, 326), 0.6);
  M.clic("cur", t(13) - 0.2);
  A.capa("#c3", t(13) - 0.05, "#c2");
  M.curTo("cur", t(16), P(1200, 700), 1.0);
});
