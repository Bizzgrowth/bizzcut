Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.0, pt(1385, 640));
  // elige 10:30 y da sus datos; Clara aparta el cupo y pide la seña
  burbuja(M, "#m3", w("elige") - 0.1);
  marcar(tl, "#hA", w("aparta") - 0.2, w("La", 1) - 0.4);
  M.on("#w-typ", w("uno") + 0.1, "block"); M.off("#w-typ", w("aparta") - 0.05);
  burbuja(M, "#m4", w("aparta") - 0.05);
  // manda la foto del comprobante: en ese momento la seña aparece en el panel «Por validar»
  burbuja(M, "#m5", w("foto") - 0.3);
  M.on("#w-typ", w("foto") + 0.15, "block"); M.off("#w-typ", w("comprobante") + 0.3);
  burbuja(M, "#m6", w("comprobante") + 0.3);
  estado(tl, "#c1", "#c2", w("foto") - 0.15);
  marcar(tl, "#hP", w("foto") - 0.05, w("y", 2) - 0.05);
  // recepción la valida
  M.curTo("cur", w("foto") + 0.1, pt(1294, 553), 0.9);
  M.clic("cur", w("y", 2));
  estado(tl, "#c2", "#c3", w("y", 2) + 0.1);
  M.curTo("cur", w("y", 2) + 0.25, pt(997, 546), 0.55);
  M.clic("cur", w("recepción") - 0.1);
  estado(tl, "#c3", "#c4", w("recepción"));
  M.curTo("cur", w("recepción") + 0.15, pt(1250, 700), 0.7);
  marcar(tl, "#hV", w("recepción") + 0.1, DUR + 1);
});
