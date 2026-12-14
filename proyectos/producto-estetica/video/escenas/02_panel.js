Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.3, pt(1180, 560));
  M.curTo("cur", 0.6, pt(1120, 500), 2.4);
  // baja a «Tareas y llamadas» y «Citas de hoy»; sube a «Lo más urgente»
  pista(tl, "#c1-s", "y", 0, [[w("tareas") - 0.4, 1.0, -620], [w("lo") - 0.35, 0.9, -180], [w("todo") - 0.2, 0.7, 0]]);
  marcar(tl, "#h1", w("tareas") - 0.05, w("citas") - 0.15);
  marcar(tl, "#h2", w("citas") - 0.1, w("lo") - 0.3);
  marcar(tl, "#h3", w("urgente") - 0.1, w("todo") - 0.25);
  // todo habla como la clínica: los nombres reales del menú
  M.curTo("cur", w("clínica:") - 0.2, pt(58, 415), 0.8);
  estado(tl, "#c1", "#cT1", w("clientas") - 0.1);
  marcar(tl, "#hc", w("clientas") - 0.05, w("tratamientos") - 0.45);
  M.curTo("cur", w("clientas") + 0.2, pt(61, 657), 0.3);
  M.clic("cur", w("tratamientos") - 0.45);
  estado(tl, "#cT1", "#cM", w("tratamientos") - 0.4);
  M.curTo("cur", w("tratamientos") - 0.35, pt(58, 485), 0.3);
  estado(tl, "#cM", "#cT2", w("tratamientos") - 0.05);
  marcar(tl, "#ht", w("tratamientos"), w("con", 2) - 0.1);
  M.clic("cur", w("con", 2) - 0.05);
  estado(tl, "#cT2", "#c2", w("con", 2) + 0.05);
  marcar(tl, "#h4", w("precios") - 0.15, w("paquetes") - 0.1);
  M.curTo("cur", w("y", 3) - 0.1, pt(58, 435), 0.35);
  estado(tl, "#c2", "#c3", w("paquetes") - 0.1);
  tl.set("#h5", { opacity: 1 }, w("paquetes") - 0.1); tl.to("#h5", { opacity: 0, duration: 0.3 }, w("paquetes"));
  marcar(tl, "#hp", w("paquetes") - 0.05, DUR + 1);
});
