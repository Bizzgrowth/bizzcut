Motor.iniciar("escena", (M) => {
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  // antes / después: la marca nueva barre la vieja
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.pop("#et1", 0.1);
  const w0 = 0.35, w1 = 1.35;
  tl.fromTo("#c2", { clipPath: "inset(0 0 0 100%)" }, { clipPath: "inset(0 0 0 0%)", duration: w1 - w0, ease: "power2.inOut" }, w0);
  tl.fromTo("#corte", { left: 1920 }, { left: 0, duration: w1 - w0, ease: "power2.inOut" }, w0);
  tl.to("#corte", { opacity: 0, duration: 0.2 }, w1);
  M.sonido(w0, "whoosh", { db: -10 });
  M.pop("#et2", w1 - 0.3);
  tl.to(["#et1", "#et2"], { opacity: 0, duration: 0.3 }, t(5) - 0.3);
  // tu nombre, tus colores
  M.cam("cam", t(5) - 0.3, 1.7, P(330, 250), 0.6);
  A.caja("#r1", t(5), t(7) - 0.1);
  M.cam("cam", t(7) - 0.2, 1.5, P(1000, 420), 0.6);
  A.caja("#r2", t(7) + 0.05, t(10) - 0.1);
  // una asistente que ya sabe quién eres
  A.capa("#c3", t(10) - 0.15, "#c2", 0.25);
  M.cam("cam", t(10) - 0.15, 1.65, P(820, 520), 0.6);
  A.caja("#r3", t(11)); A.caja("#r4", t(14) - 0.1);
  // para que responda de verdad: la clave en .env
  const tV = t(17) - 0.2;
  M.cambiarApp(tV, { app: "#a-sf", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.35);
  const k = M.medir({ l: ["#ev-l74", 0, 0.5], e: ["#ev-l74 .e-k", 1, 0.5] });
  M.camL("cam", tV, 1.9, k.l.x - 20, k.l.y + 40, 0.7);
  const l74 = document.querySelector("#ev-l74");
  tl.set("#ev-box", { left: 62, top: l74.offsetTop - 2, width: 46 * 7.22, height: 22 }, 0);
  tl.to("#ev-box", { opacity: 1, duration: 0.3 }, t(26) - 0.1);
  M.curIn("cur", t(22), { x: k.e.x + 160, y: k.e.y + 90 });
  M.curTo("cur", t(22) + 0.05, { x: k.e.x + 14, y: k.e.y + 2 }, 0.6);
  M.clic("cur", t(25));
  M.parpadeo("#ek", t(25) + 0.05, DUR + 1, 1);
  M.fout("#cur", t(26) + 0.4, 0.3);
  M.cam("cam", t(28), 2.15, { x: k.e.x + 40, y: k.l.y }, 1.0);
});
