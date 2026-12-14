Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.0, pt(990, 650));
  // elige el miércoles a las 9:00
  burbuja(M, "#s5", w("elige") - 0.1);
  marcar(tl, "#hA", w("miércoles") - 0.1, w("Inés") - 0.3);
  M.on("#w-typ", w("nueve.") + 0.2, "block"); M.off("#w-typ", w("aparta") - 0.1);
  // Inés aparta la consulta y pide el pago: la reserva real, en Lo que agenda la IA
  burbuja(M, "#s6", w("aparta") - 0.1);
  tl.set("#ph-hora", { textContent: "23:05" }, w("aparta") - 0.1);
  estado(tl, "#c1", "#c2", w("aparta") - 0.05);
  M.curTo("cur", w("aparta"), pt(1000, 690), 0.9);
  marcar(tl, "#hR", w("aparta") + 0.2, w("Llega") - 0.2);
  burbuja(M, "#s7", w("documentos") - 0.1);
  // llega la foto del comprobante; Inés la recibe
  burbuja(M, "#s8", w("foto") - 0.3);
  tl.set("#ph-hora", { textContent: "23:06" }, w("foto") - 0.3);
  M.on("#w-typ", w("foto") + 0.1, "block"); M.off("#w-typ", w("comprobante,") + 0.4);
  burbuja(M, "#s9", w("comprobante,") + 0.4);
  // el estudio lo valida: Honorarios y cuotas → Validar → diálogo → Pago validado
  tl.to("#ph", { y: 1100, duration: 0.7, ease: "power2.in" }, w("y", 2) - 0.2);
  funde(tl, "#c2", "#c3", w("y", 2) + 0.2, 0.2);
  marcar(tl, "#hP", w("y", 2) + 0.3, w("valida") - 0.1);
  M.curTo("cur", w("y", 2) + 0.3, pt(1356, 527), 0.7);   // «Validar» de la fila de Sebastián (la primera)
  M.clic("cur", w("lo", 2) - 0.05);
  estado(tl, "#c3", "#c4", w("lo", 2) + 0.05);
  M.curTo("cur", w("lo", 2) + 0.2, pt(953, 506), 0.45);
  M.clic("cur", (w("clic.") - 0.4) - 0.05);
  estado(tl, "#c4", "#c5", (w("clic.") - 0.4) + 0.05);
  M.curTo("cur", (w("clic.") - 0.4) + 0.2, pt(1150, 640), 0.6);
  marcar(tl, "#hV", (w("clic.") - 0.4) + 0.2, DUR + 1);
  marcar(tl, "#hQ", w("clic.") , DUR + 1);
});
