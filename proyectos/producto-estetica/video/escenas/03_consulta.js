Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // el iPhone de la clienta entra junto al panel
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.25);
  // escribe y envía su pregunta
  burbuja(M, "#m1", w("clienta") + 0.1);
  M.on("#w-typ", w("sábado") + 0.5, "block");
  tl.set("#w-st", { textContent: "escribiendo…" }, w("sábado") + 0.5);
  M.off("#w-typ", w("responde") - 0.1);
  tl.set("#w-st", { textContent: "en línea" }, w("responde") - 0.1);
  burbuja(M, "#m2", w("responde") - 0.1);
  // en el Mac, la agenda real: los huecos del sábado que ofreció Clara
  M.curIn("cur", 0.5, pt(1000, 330));
  M.curTo("cur", w("tres") - 0.6, pt(1385, 600), 1.0);
  marcar(tl, "#hA", w("tres"), DUR + 1);
  marcar(tl, "#hB", w("tres") + 0.25, DUR + 1);
});
