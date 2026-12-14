Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.15, pt(1280, 420));
  // «Y no se queda olvidado: Gabriela pasa sola a "Presupuesto enviado"»
  M.curTo("cur", 0.4, pt(1250, 700), 1.2);
  marcar(tl, "#h1", w("Gabriela") - 0.1, w("sistema") - 0.1);
  // «y el sistema programa los seguimientos»: las reglas de la etapa
  M.curTo("cur", w("sistema") - 0.5, pt(1140, 184), 0.8);
  M.clic("cur", w("programa") - 0.2);
  tl.fromTo("#c2", { opacity: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, w("programa") - 0.1);
  M.curTo("cur", w("programa") + 0.3, pt(1060, 520), 0.9);
  // «a los dos y a los cinco días»
  marcar(tl, "#h2", w("dos") - 0.45, w("cinco") - 0.35);
  marcar(tl, "#h3", w("cinco") - 0.3);
});
