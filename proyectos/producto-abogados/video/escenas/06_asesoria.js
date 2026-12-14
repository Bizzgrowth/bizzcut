Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.0, pt(700, 560));
  tl.to("#hM", { opacity: 0, duration: 0.35 }, w("asesoría") - 0.2);
  burbuja(M, "#t3", w("preguntan") - 0.1);
  M.on("#w-typ", w("ganar?»,") + 0.2, "block"); tl.set("#w-st", { textContent: "escribiendo…" }, w("ganar?»,") + 0.2);
  M.off("#w-typ", w("opina") - 0.15); tl.set("#w-st", { textContent: "en línea" }, w("opina") - 0.15);
  burbuja(M, "#t4", w("opina") - 0.15);
  // le pasa la conversación al abogado: la bandeja del equipo
  tl.to("#ph", { y: 1100, duration: 0.7, ease: "power2.in" }, w("pasa") - 0.35);
  funde(tl, "#c1", "#c2", w("pasa") - 0.05, 0.25);
  marcar(tl, "#hN", w("pasa") + 0.25, w("abogado.") + 0.45);
  M.curTo("cur", w("pasa"), pt(1180, 520), 0.8);
  marcar(tl, "#hE", w("abogado.") - 0.1, DUR + 1);
});
