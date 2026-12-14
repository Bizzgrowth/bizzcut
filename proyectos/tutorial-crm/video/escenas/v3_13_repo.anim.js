Motor.iniciar("escena", (M) => {
  // El(0) repositorio(1) es(2) open(3) source(4) y(5) te(6) dejo(7) enlace(8) en(9) la(10) descripción(11)
  const W = V3(M), { tl } = M;
  const a = M.medir({ i: ["#sf-addr", 0, 0], f: ["#sf-addr", 1, 1] });
  tl.set("#hu", { left: a.i.x - 5, top: a.i.y - 4, width: a.f.x - a.i.x + 10, height: a.f.y - a.i.y + 8 }, 0);
  M.curIn("cur", 0, { x: 1010, y: 520 });
  M.curTo("cur", t(3) - 0.2, { x: 1222, y: 786 }, 1.1);    // «open source»: junto a «MIT license» (About)
  W.resalte("#hu", t(7) - 0.1);                       // «te dejo el enlace»: la dirección en la barra de Safari
});
