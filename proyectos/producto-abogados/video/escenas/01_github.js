Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = 1.25, L = (v) => v * E;
  const tB = w("Bizzgrowth") - 0.5;
  // abre en la portada del README (título y lema marcados) y baja despacio, como con el trackpad, hasta «Qué resuelve»
  pista(tl, "#c1-s", "y", -L(1300), [[w("esto") - 0.1, 2.3, -L(3340)], [tB, 1.7, -L(1300)]]);
  marcar(tl, "#hT", 0.3, w("esto") - 0.15);
  marcar(tl, "#hL", 0.55, w("esto") - 0.15);
  M.curIn("cur", 0.3, pt(1230, 330));
  M.curTo("cur", w("esto"), pt(1150, 420), 2.2);
  // las tres filas que nombra la voz
  marcar(tl, "#r1", w("WhatsApp") - 0.2, w("gente") - 0.15);
  marcar(tl, "#r2", w("gente") - 0.05, w("clientes") - 0.25);
  M.curTo("cur", w("clientes") - 0.3, pt(1120, 300), 0.8);
  marcar(tl, "#r3", w("clientes") - 0.1, tB);
  // «Bizzgrowth Abogados es…»: vuelve al título; acercamiento suave a la cabecera del README, con contexto
  M.curTo("cur", tB + 0.3, pt(1230, 330), 1.2);
  marcar(tl, "#hT", w("Bizzgrowth") + 0.2, DUR + 1);
  marcar(tl, "#hL", w("CRM") - 0.2, DUR + 1);
  M.cam("cam", w("Abogados") + 0.2, 1.14, { x: 600, y: 330 }, DUR - w("Abogados") - 0.4);
});
