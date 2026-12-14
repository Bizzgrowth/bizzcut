Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = 1.25, L = (v) => v * E;
  // abre en el README (título y lema) y baja despacio, como con el trackpad, hasta la tabla de dolores
  const tT = w("Esto") - 0.15;
  pista(tl, "#c1-s", "y", -L(1300), [[1.0, 2.0, -L(1990)], [tT, 1.6, -L(1300)]]);
  M.curIn("cur", 0.3, pt(1230, 330));
  M.curTo("cur", 1.0, pt(1180, 460), 2.0);
  marcar(tl, "#h1", w("noche") - 0.2, w("cuántas", 2) - 0.1);
  M.curTo("cur", w("cuántas", 2) - 0.2, pt(1120, 600), 0.9);
  marcar(tl, "#h2", w("citas") - 0.2, tT - 0.05);
  // «Esto es Bizzgrowth Estética»: vuelve al título; acercamiento suave a la cabecera del README, con contexto
  M.curTo("cur", tT + 0.2, pt(1210, 300), 1.2);
  M.cam("cam", w("Bizzgrowth") + 0.3, 1.16, { x: 600, y: 330 }, 1.8);
  marcar(tl, "#h3", w("CRM") - 0.2, DUR - 0.2);
});
