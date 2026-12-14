Motor.iniciar("escena", (M) => {
  const { tl } = M;
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.2);
  burbuja(M, "#t1", w("pregunta") - 0.1);
  M.on("#w-typ", w("caso?") + 0.5, "block"); tl.set("#w-st", { textContent: "escribiendo…" }, w("caso?") + 0.5);
  M.off("#w-typ", w("responde") - 0.1); tl.set("#w-st", { textContent: "en línea" }, w("responde") - 0.1);
  burbuja(M, "#t2", w("responde") - 0.1);
  // en el Mac, el expediente real: Demanda radicada
  M.curIn("cur", 0.4, pt(1250, 360));
  M.curTo("cur", w("etapa") - 0.7, pt(700, 560), 1.0);
  marcar(tl, "#hD", w("etapa") - 0.15, w("expediente") - 0.05);
  marcar(tl, "#hM", w("expediente"), DUR + 1);
});
