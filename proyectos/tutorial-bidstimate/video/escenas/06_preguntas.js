Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const S0 = -4420, S1 = -4800;
  M.curIn("cur", 0.1, pt(900, 420));
  const tS = Math.max(0.8, w("adivina") - 0.6);
  pista(tl, "#pa-c", "y", S0, [[tS, 1.2, S1]]);
  M.curTo("cur", 0.4, pt(1050, 260), tS);
  marcar(tl, "#h-q", Math.max(tS + 1.2, w("pregunta") - 0.1), Math.max(tS + 2.6, w("resolverla") - 0.2));
  M.curTo("cur", Math.max(tS + 2.4, w("resolverla") - 0.6), pt(560, 5098 + S1), 0.7);
  M.curTo("cur", Math.max(tS + 3.4, w("cotizar") - 0.5), pt(600, 5182 + S1), 0.6);
});
