Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.1, pt(1000, 300));
  M.curTo("cur", 0.3, pt(780, 375), Math.max(0.6, w("solicitud") - 0.5));          // las solicitudes
  M.curTo("cur", Math.max(1.2, w("estado") - 0.5), pt(330, 430), 0.5);              // su estado
  const tA = Math.max(2.4, w("revisión") - 0.6);
  M.curTo("cur", tA - 0.3, C.chip_review, 0.6);                                     // lo que necesita atención
  marcar(tl, "#h-r", tA + 0.1, DUR);
});
