Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const S = 420;
  M.curIn("cur", 0.3, pt(1180, 600));
  marcar(tl, "#hB", w("Vega") - 0.2, w("el") - 0.3);
  M.curTo("cur", w("día") - 0.6, pt(905, 330), 1.0);
  marcar(tl, "#hD", w("día") - 0.15, w("y", 3) - 0.1);
  // clic en Expedientes (menú lateral) → el tablero, que baja hasta las columnas
  M.curTo("cur", w("y", 3) - 0.1, pt(122, 260), 0.8);
  M.clic("cur", w("expediente") - 0.15);
  estado(tl, "#c1", "#c2", w("expediente") - 0.05);
  pista(tl, "#c2-s", "y", 0, [[w("expediente") + 0.35, 1.0, -S]]);
  M.curTo("cur", w("expediente") + 0.3, pt(760, 520), 0.8);
  marcar(tl, "#hC", w("consulta") - 0.2, (w("sentencia") - 0.25) - 0.1);
  // «a la sentencia»: Más etapas
  M.curTo("cur", w("consulta") + 0.1, pt(1432, 543 - S), 0.7);
  M.clic("cur", (w("sentencia") - 0.25) - 0.15);
  estado(tl, "#c2", "#c3", (w("sentencia") - 0.25) - 0.05);
  M.curTo("cur", (w("sentencia") - 0.25) + 0.1, pt(1300, 600), 0.8);
  marcar(tl, "#hS", w("sentencia") - 0.1, DUR + 1);
});
