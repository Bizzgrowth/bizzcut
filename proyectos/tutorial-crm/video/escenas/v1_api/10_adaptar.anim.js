Motor.iniciar("escena", (M) => {
  const A = AY(M), { tl } = M;
  M.ocultar("#cur", 0);
  A.titulo("tt", 1.2);
  const L = M.medir({ m: ["#v .v-main", 0, 0] }).m.x + 18;
  const VH = 864, abajo = (s) => VH - 22 - (VH / s) / 2 + 6;
  const cam = (tt, s = 1.6, d = 0.8, sube = 0) => M.camL("cam", tt, s, L, abajo(s) - sube, d);
  M.camL("cam", 0, 1.6, L, abajo(1.6), 0.01);
  // pedido 1
  const escribe = (txt, t0, t1) => {
    tl.set("#tw-p", { innerHTML: "" }, 0);
    M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
    return M.type("#tw-p", t0, (t1 - t0) / txt.length);
  };
  // el mismo campo se usa dos veces: se arma el segundo texto en otro .tw
  const tw2 = document.createElement("span"); tw2.className = "tw"; tw2.id = "tw-p2";
  [..."ajusta el agente de IA para mi agencia de marketing: que se llame Luz"].forEach((ch) => { const c = document.createElement("span"); c.className = "c"; c.textContent = ch; tw2.appendChild(c); });
  document.querySelector("#tw-p").after(tw2);
  const f1 = escribe("cámbiale el nombre a Agencia Faro y ponle mis colores (#0f6e63)", t(7) - 0.1, t(16) + 0.2);
  const e1 = f1 + 0.25;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1); tl.set("#tw-p", { display: "none" }, e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, t(17));
  // encuentra dónde vive la marca
  M.lineas(["#r1"], t(17)); M.clase("#r1-d", t(17) + 0.4, "dot ok"); M.on("#r1-r", t(17) + 0.4);
  // cambia el logo y la paleta
  M.on("#e1", t(23) - 0.1); M.clase("#e1-d", t(24), "dot ok"); M.on("#e1-r", t(24)); M.sonido(t(24), "archivo");
  cam(t(24), 1.85, 0.7, 20);
  M.on("#e2", t(28) - 0.3); M.clase("#e2-d", t(28) + 0.1, "dot ok"); M.on("#e2-r", t(28) + 0.1); M.sonido(t(28) + 0.1, "archivo");
  // y reconstruye el panel
  M.on("#b1", t(30) - 0.1); M.clase("#b1-d", t(32) + 0.3, "dot ok"); M.on("#b1-r", t(32) + 0.3);
  cam(t(30), 1.6, 0.7);
  M.off("#t-spin", t(32) + 0.4);
  M.respuesta("#x1", t(33) - 0.2);
  // pedido 2
  tl.set("#tw-p2 .c", { display: "none" }, 0);
  M.off("#in-vacio", t(35) - 0.15); M.on("#in-tx", t(35) - 0.15);
  const f2 = M.type("#tw-p2", t(35) - 0.1, (t(44) + 0.4 - t(35)) / 68);
  const e2 = f2 + 0.2;
  M.enter(e2); M.off("#in-tx", e2); M.on("#in-vacio", e2);
  M.on(["#u2", "#t-spin"], e2); M.spin("sp", e2, t(46));
  M.on("#p1", t(46) - 0.1); M.clase("#p1-d", t(48), "dot ok"); M.on("#p1-r", t(48));
  M.on("#p2", t(53) - 0.2); M.clase("#p2-d", t(54), "dot ok"); M.on("#p2-r", t(54));
  M.off("#t-spin", t(54)); M.respuesta("#x2", t(54) + 0.35); M.exito(t(54) + 0.35);
  cam(t(54) + 0.3, 1.8, 0.7, 10);
});
