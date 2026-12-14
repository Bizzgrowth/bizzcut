Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const Y = 76;
  M.ocultar(["#ghc", "#copied"], 0);
  tl.set("#tt", { opacity: 0 }, w("entramos") - 0.2);
  // la página pública del proyecto
  M.cam("cam", w("entramos") - 0.25, 1.25, { x: 900, y: 360 }, 0.7);
  // buscamos el repositorio: su nombre
  M.cam("cam", w("buscamos") - 0.15, 1.9, { x: 330, y: 205 + Y }, 0.55);
  M.curIn("cur", w("buscamos"), { x: 700, y: 560 });
  // Code → copiar la dirección
  M.curTo("cur", w("repositorio") + 0.1, { x: 1010, y: 277 + Y }, 0.5);
  M.cam("cam", w("repositorio") + 0.15, 1.6, { x: 980, y: 380 }, 0.5);
  M.clic("cur", w("y") - 0.05);
  tl.set("#ghc", { opacity: 1 }, w("y"));
  M.curTo("cur", w("y") + 0.15, { x: 1032, y: 401 + Y }, 0.4);
  M.cam("cam", w("copiamos") - 0.1, 1.9, { x: 960, y: 400 }, 0.5);
  M.clic("cur", w("copiamos") + 0.15);
  M.fin("#copied", w("copiamos") + 0.2, 0.15);
});
