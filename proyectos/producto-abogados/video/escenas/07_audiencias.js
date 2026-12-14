Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const S = 1196;
  M.curIn("cur", 0.2, pt(1250, 520));
  pista(tl, "#c1-s", "y", 0, [[0.4, 1.9, -S]]);
  marcar(tl, "#hM", w("Marta") - 0.3, w("y") - 0.2);
  M.curTo("cur", w("Marta") - 0.6, pt(1150, 1352 + 32 - S + 75 - 75), 0.8);
  // una consulta por confirmar → sus recordatorios automáticos
  marcar(tl, "#hC", w("consultas") - 0.2, w("reciben") - 0.1);
  M.curTo("cur", w("consultas"), pt(760, 1733 + 32 - S), 0.7);
  M.clic("cur", w("reciben") - 0.15);
  estado(tl, "#c1", "#c2", w("reciben") - 0.05);
  M.curTo("cur", w("reciben") + 0.1, pt(1350, 700), 0.8);
  marcar(tl, "#hR", w("recordatorios"), DUR + 1);
});
