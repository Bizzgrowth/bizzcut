Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#g2"], 0);
  // plano 1 · el Empleado IA responde por WhatsApp con un inmueble real y propone la visita (un zoom lento)
  M.cam("cam", 0, 2.85, { x: 890, y: 630 }, 0);
  M.cam("cam", 0.02, 3.0, { x: 890, y: 632 }, w("responde") - 0.2);
  // plano 2 · la ficha en el portal con la marca y el botón para agendar la visita (un desplazamiento lento)
  const tB = w("responde") - 0.1;
  tl.set("#g2", { opacity: 1 }, tB);
  tl.set("#u1", { display: "none" }, tB); tl.set("#u2", { display: "inline" }, tB);
  M.camReset("cam", tB, 0);
  pista(tl, "#g2", "y", 0, [[tB + 0.02, DUR - tB - 0.05, -330, "sine.inOut"]]);
});
