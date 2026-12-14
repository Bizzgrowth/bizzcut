Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.2, pt(1100, 420));
  M.curTo("cur", w("tratamiento:") - 0.3, pt(760, 538), 1.0);
  marcar(tl, "#hS", w("avisa") - 0.15, w("prepara") - 0.2);
  // a Campañas
  M.curTo("cur", w("paquete") - 0.2, pt(61, 657), 0.6);
  M.clic("cur", w("y") - 0.15);
  estado(tl, "#c1", "#cM", w("y") - 0.1);
  M.curTo("cur", w("y") - 0.05, pt(58, 398), 0.3);
  estado(tl, "#cM", "#cT", w("y") + 0.25);
  marcar(tl, "#hk", w("y") + 0.25, w("prepara") + 0.1);
  M.clic("cur", w("prepara") - 0.05);
  estado(tl, "#cT", "#c2", w("prepara") + 0.1);
  M.curTo("cur", w("prepara") + 0.2, pt(980, 300), 0.8);
  marcar(tl, "#h1", w("campañas"), DUR + 1);
  marcar(tl, "#h2", w("medias.") - 0.4, DUR + 1);
});
