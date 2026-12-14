Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.1, pt(900, 420));
  // 1 · selector de versión → v1
  const tM = Math.max(0.7, w("versión") - 1.1);
  M.curTo("cur", tM - 0.8, C.d_select, 0.75);
  M.clic("cur", tM); M.menu("#menu", tM + 0.05);
  M.curTo("cur", tM + 0.35, pt(1300, 316 + 5 + 23 * 2 + 11), 0.45);
  M.resaltar("#m1", tM + 0.65);
  const tV = tM + 0.95;
  M.clic("cur", tV); M.cerrar("#menu", tV + 0.03, 0);
  M.cargar("sf", tV + 0.05, 0.35);
  estado(tl, "#d0", "#d1", tV + 0.35);
  M.curTo("cur", tV + 0.5, pt(640, 470), 0.8);                       // la comparación con la versión actual
  // 2 · cuando el alcance está listo: vuelve a la actual y lo exporta a Excel
  const tB = Math.max(tV + 1.5, w("alcance") - 0.1);
  M.curTo("cur", tB - 0.7, C.v1_back, 0.65);
  M.clic("cur", tB);
  M.cargar("sf", tB + 0.05, 0.35);
  estado(tl, "#d1", "#d2", tB + 0.35);
  const tX = Math.max(tB + 0.95, w("descargas"));
  M.curTo("cur", tB + 0.45, C.d_excel, Math.max(0.5, tX - tB - 0.6));
  M.clic("cur", tX);
  M.descarga("sf", tX + 0.2, 1.6);
  M.curTo("cur", tX + 0.4, pt(700, 300), 0.9);
});
