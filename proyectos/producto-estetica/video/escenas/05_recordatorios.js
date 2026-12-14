Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.2, pt(1250, 560));
  marcar(tl, "#hR", w("reserva") - 0.2, w("Y") - 0.1);
  M.curTo("cur", 0.4, pt(700, 690), 1.2);
  encuadreBorde(tl, 0.4, 1.32, 106, 160, 1.4);
  M.camReset("cam", w("recibida") + 0.1, 0.8);
  // la agenda: una cita del sábado por confirmar → sus recordatorios
  estado(tl, "#c1", "#c2", w("Y") - 0.05);
  M.curTo("cur", w("Y"), pt(1340, 645), 0.7);
  M.clic("cur", w("programa") + 0.05);
  estado(tl, "#c2", "#c3", w("programa") + 0.15);
  M.curTo("cur", w("programa") + 0.3, pt(1180, 560), 0.8);
  marcar(tl, "#hC", w("recordatorios"), DUR + 1);
});
