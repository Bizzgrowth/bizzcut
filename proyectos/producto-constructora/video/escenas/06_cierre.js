Motor.iniciar("escena", (M) => {
  const { tl } = M;
  bajarYa(M, "#c1-s", 0, 2650);
  M.curIn("cur", 0.1, pt(1250, 520));
  // «Responder rápido, cotizar desde la obra y saber cómo va cada proyecto»: las filas de «Qué resuelve»
  marcar(tl, "#r1", w("Responder") - 0.1, w("cotizar") - 0.15);
  marcar(tl, "#r2", w("cotizar") - 0.1, w("saber") - 0.15);
  marcar(tl, "#r4", w("saber") - 0.1, w("Bizzgrowth") - 0.3);
  M.curTo("cur", 0.3, pt(1180, 600), 2.2);
  // «Bizzgrowth Constructora: el CRM con inteligencia artificial para tu constructora»
  bajar(M, "#c1-s", w("Bizzgrowth") - 0.3, 1625, 1.4);
  marcar(tl, "#h1", w("Bizzgrowth") + 1.0);
  M.curTo("cur", w("Bizzgrowth"), pt(1200, 560), 1.6);
});
