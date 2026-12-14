Motor.iniciar("escena", (M) => {
  const { tl } = M;
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.2);
  // la pregunta llega al teléfono y a la bandeja a la vez
  burbuja(M, "#t1", w("estoy") - 0.1);
  tl.set("#tQ", { opacity: 0 }, w("estoy") + 0.15);
  M.on("#w-typ", w("puedo") + 0.2, "block"); M.off("#w-typ", w("Clara") - 0.05);
  burbuja(M, "#t2", w("Clara") - 0.05);
  tl.set("#tR", { opacity: 0 }, w("Clara") + 0.2);
  // Clara no da consejos: pasa la conversación a la profesional
  tl.to("#ph", { y: 1100, duration: 0.8, ease: "power2.in" }, w("pasa") - 0.3);
  M.curIn("cur", w("pasa"), pt(1250, 560));
  funde(tl, "#c1", "#c2", w("conversación"), 0.25);
  marcar(tl, "#hN", w("profesional") - 0.2, w("bandeja") - 0.3);
  M.curTo("cur", w("profesional"), pt(1160, 330), 0.8);
  M.curTo("cur", w("bandeja") - 0.4, pt(150, 267), 0.8);
  marcar(tl, "#hE", w("bandeja") - 0.2, DUR + 1);
});
