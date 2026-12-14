Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar("#cur", 0);
  // «Así funciona en Constructora Horizonte»: entra el iPhone de la clienta, a la izquierda del panel
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.2);
  // «Gabriela pregunta cuánto cuesta remodelar su baño»
  msgOut(M, "g1", w("pregunta") - 0.2);
  // «El agente le responde en segundos… precio orientativo… visita técnica gratis»
  msgIn(M, "w", "g2", w("responde") + 0.2, 0.9);
  // «Ella elige el martes a las diez»: la franja libre en la semana del maestro
  msgOut(M, "g3", w("elige"));
  marcar(tl, "#h0", w("martes"), w("apartada") - 0.3);
  // «la visita queda apartada en la agenda»: respuesta y, en el panel, «Lo que agenda la IA» › Reservas
  msgIn(M, "w", "g4", w("queda"), 0.6);
  M.curIn("cur", w("diez"), pt(1150, 430));
  M.curTo("cur", w("diez") + 0.05, pt(738, 182), 0.9);
  M.clic("cur", w("apartada") + 0.05);
  estado(tl, "#c1", "#c2", w("apartada") + 0.15);
  bajar(M, ["#c2-s", "#c3-s"], w("apartada") + 0.45, 452, 1.1);
  M.curTo("cur", w("apartada") + 0.5, pt(1180, 560), 1.0);
  marcar(tl, "#h1", w("agenda"), w("clic") - 0.3);
  // «y tu equipo la confirma con un clic»: sale el teléfono y clic en Confirmar
  tl.to("#ph", { y: 1100, duration: 0.7, ease: "power2.in" }, w("agenda") + 0.3);
  M.curTo("cur", w("equipo") + 0.1, pt(1423, 1125 - 452), 0.9);
  M.clic("cur", w("clic") - 0.3);
  estado(tl, "#c2", "#c3", w("clic") - 0.2);
  marcar(tl, "#h2", w("clic") - 0.05);
  M.curTo("cur", w("clic"), pt(1290, 760), 0.6);
});
