Motor.iniciar("escena", (M) => {
  // Y(0) si(1) pudieras(2) tener(3) tu(4) propio(5) CRM(6) con(7) inteligencia(8) artificial(9) con(10) tu(11) marca(12) tus(13)
  // colores(14) y(15) funcionando(16) en(17) tu(18) computador(19) sin(20) construirlo(21) desde(22) cero(23)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const adr = M.medir({ a: ["#sf-addr", 0.5, 0.5], al: ["#sf-addr", 0, 0], ar: ["#sf-addr", 1, 1] });
  M.ocultar("#cur", 0);
  // plano 1 · «tu propio CRM con inteligencia artificial»: los leads de Faro, con datos
  const p2 = t(10) - 0.1, p3 = t(17) - 0.15;
  M.camL("cam", 0, 1.04, 0, 432 / 1.04, 0.01);
  M.camL("cam", 0.02, 1.17, 0, 432 / 1.17, p2 - 0.05);
  // plano 2 · «con tu marca, tus colores»: el panel de marca del inicio de sesión de Faro, entero (corte)
  A.capa("#c2", p2, "#c1");
  M.camL("cam", p2, 1.92, 36 / (1.25 * 1.92), P(0, 362).y, 0.01);
  M.camL("cam", p2 + 0.02, 2.0, 36 / (1.25 * 2.0), P(0, 362).y, p3 - p2 - 0.05);
  A.caja("#b1", t(12) - 0.05, p3 - 0.1);
  // plano 3 · «funcionando en tu computador, sin construirlo desde cero»: la barra con localhost (corte)
  tl.set("#bar", { left: adr.al.x - 6, top: adr.al.y - 5, width: adr.ar.x - adr.al.x + 12, height: adr.ar.y - adr.al.y + 10 }, 0);
  const cx = adr.a.x;
  // borde izquierdo después del menú «Ayuda», borde inferior antes del formulario: ningún texto partido
  const izq3 = Math.max(625, cx - 150);
  M.camL("cam", p3, 4.5, izq3 + 36 / (1.25 * 4.5), 864 / 4.5 / 2, 0.01);
  M.camL("cam", p3 + 0.02, 4.6, izq3 + 36 / (1.25 * 4.6), 864 / 4.6 / 2, DUR - p3 - 0.05);
  A.caja("#bar", t(19));
});
