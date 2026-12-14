Motor.iniciar("escena", (M) => {
  const pt = M.medir({ link: "#p-link" });
  M.curIn("cur", 0.3, { x: 1100, y: 650 });
  M.cam("cam", 0.4, 1.5, pt.link, 0.9);
  M.curTo("cur", 0.6, pt.link, 0.9);
  M.mano("cur", 1.4);
  M.clic("cur", 1.9);
  M.cargar("sf", 2.0, 0.9);
  M.camReset("cam", 3.2, 0.8);
});
