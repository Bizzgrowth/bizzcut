Motor.iniciar("escena", (M) => {
  const pt = M.medir({ term: ["#v-term", 0, 0.15] });
  M.camL("cam", 0.3, 1.6, pt.term.x, pt.term.y + 40, 1.0);
  const fin = M.type("#t-cmd", 1.4, 0.1);   // suena la cama de tecleo real durante todo el tramo
  M.enter(fin + 0.3);                        // Enter: una tecla real (solo sonido)
  M.off("#t-k", fin + 0.3);
  M.off("#t-p", fin + 0.4);
  M.on("#t-b", fin + 0.4);
});
