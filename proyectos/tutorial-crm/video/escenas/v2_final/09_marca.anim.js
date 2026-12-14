Motor.iniciar("escena", (M) => {
  // Ahora(0) viene(1) lo(2) interesante(3) vamos(4) a(5) personalizarlo(6) Le(7) pedimos(8) a(9) Claude(10) que(11) adapte(12)
  // toda(13) la(14) identidad(15) visual(16) a(17) nuestra(18) empresa(19) nombre(20) logo(21) colores(22) y(23) estructura(24)
  const A = AY(M), { tl } = M;
  M.ocultar("#cur", 0);
  A.titulo("tt", t(7) - 0.25);
  const L = M.medir({ m: ["#v .v-main", 0, 0] }).m.x + 18;
  const VH = 864, abajo = (s) => VH - 22 - (VH / s) / 2 + 6;
  const cam = (tt, s = 1.6, d = 0.8, sube = 0) => M.camL("cam", tt, s, L, abajo(s) - sube, d);
  M.camL("cam", 0, 1.95, L, abajo(1.95), 0.01);
  // «le pedimos a Claude que adapte toda la identidad visual a nuestra empresa»
  const largo = document.querySelector("#tw-p").textContent.length;
  M.off("#in-vacio", t(7) - 0.1); M.on("#in-tx", t(7) - 0.1);
  const f1 = M.type("#tw-p", t(7) - 0.05, (t(19) + 0.35 - t(7)) / largo);
  const e1 = f1 + 0.15;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, t(24) + 0.3);
  M.lineas(["#r1"], e1 + 0.15); M.clase("#r1-d", e1 + 0.4, "dot ok"); M.on("#r1-r", e1 + 0.4);
  // «nombre, logo» → el logotipo
  M.on("#e1", t(20) - 0.1); M.clase("#e1-d", t(21) - 0.1, "dot ok"); M.on("#e1-r", t(21) - 0.1); M.sonido(t(21) - 0.1, "archivo");
  cam(t(20), 1.85, 0.6, 20);
  // «colores» → la paleta
  M.on("#e2", t(22) - 0.15); M.clase("#e2-d", t(22) + 0.15, "dot ok"); M.on("#e2-r", t(22) + 0.15); M.sonido(t(22) + 0.15, "archivo");
  // «y estructura» → reconstruye el panel
  M.on("#b1", t(24) - 0.15); M.clase("#b1-d", t(24) + 0.35, "dot ok"); M.on("#b1-r", t(24) + 0.35);
  M.off("#t-spin", t(24) + 0.35); M.exito(t(24) + 0.35);
  cam(t(24) - 0.15, 1.7, 0.5);
});
