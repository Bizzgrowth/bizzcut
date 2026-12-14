Motor.iniciar("escena", (M) => {
  // ¿El(0) resultado(1) Un(2) CRM(3) personalizado(4) con(5) inteligencia(6) artificial(7) y(8) preparado(9) para(10)
  // convertirse(11) en(12) el(13) centro(14) de(15) operaciones(16) comerciales(17) de(18) tu(19) negocio(20)
  // Y(21) esto(22) es(23) solo(24) el(25) comienzo(26) Puedes(27) modificarlo(28) agregar(29) funcionalidades(30) e(31)
  // integrar(32) nuevas(33) automatizaciones(34)
  const AY_ = AY(M), W = V3(M), { tl } = M;
  const pg = AY_.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  const DIS = 0.9;   // fundido lento: la misma pantalla pasa del CRM original a Agencia Faro
  const par = (k, t0, tD, t1) => {
    if (k > 0) { tl.to(`#a${k}`, { opacity: 1, duration: 0.35 }, t0 - 0.35); tl.to(`#d${k - 1}`, { opacity: 0, duration: 0.35 }, t0 - 0.35);
                 tl.set("#fvA", { display: "" }, t0 - 0.2); tl.set("#fvD", { display: "none" }, t0 - 0.2);
                 tl.to("#rD", { opacity: 0, duration: 0.25 }, t0 - 0.45); tl.to("#rA", { opacity: 1, duration: 0.3 }, t0 - 0.1); }
    else tl.fromTo("#rA", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.1);
    tl.to(`#d${k}`, { opacity: 1, duration: DIS, ease: "sine.inOut" }, tD);
    tl.set("#fvA", { display: "none" }, tD + DIS / 2); tl.set("#fvD", { display: "" }, tD + DIS / 2);
    tl.to("#rA", { opacity: 0, duration: 0.3 }, tD); tl.to("#rD", { opacity: 1, duration: 0.4 }, tD + 0.3);
  };
  // «¿El resultado? Un CRM personalizado»: el inicio de sesión
  par(0, 0, t(3), null);
  // «con inteligencia artificial y preparado para convertirse en el centro de operaciones comerciales»: el tablero del día
  par(1, t(8) - 0.1, t(11) + 0.1, null);
  // «Y esto es solo el comienzo: puedes modificarlo, agregar funcionalidades e integrar nuevas automatizaciones»: el embudo
  par(2, t(21) - 0.05, t(27) - 0.1, null);
  M.curIn("cur", t(28), P(1100, 420));
  M.curTo("cur", t(32) - 0.7, P(816, 190), 1.0);   // Automatizaciones (botón del embudo)
  M.mano("cur", t(32) + 0.3);
});
