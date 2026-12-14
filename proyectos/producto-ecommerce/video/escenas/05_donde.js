Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar("#cur", 0);
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.15);
  // «Y cuando alguien escribe "¿dónde está mi pedido?"»
  msgOut(M, "d0", w("dónde"));
  // «el agente lo consulta»: en el panel, Envíos › Despachado
  M.curIn("cur", w("agente") - 0.6, pt(1200, 380));
  M.curTo("cur", w("agente") - 0.5, pt(1078, 523), 0.7);
  M.clic("cur", w("consulta"));
  estado(tl, "#c1", "#c2", w("consulta") + 0.1);
  M.curTo("cur", w("consulta") + 0.3, pt(1360, 820), 0.8);
  // «y responde con el estado, la transportadora y el número de guía»
  msgIn(M, "w", "d1", w("responde"), 0.8);
  marcar(tl, "#h1", w("estado"));
});
