Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar("#cur", 0);
  // «Cuando la obra arranca, el maestro manda su parte del día con fotos»
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.2);
  msgOut(M, "o1", w("manda"));
  msgOut(M, "o2", w("fotos") - 0.2);
  msgIn(M, "w", "o3", w("Tú") - 0.1, 0.6);
  tl.to("#ph", { y: 1100, duration: 0.7, ease: "power2.in" }, w("plan") - 0.2);
  // «Tú ves el avance frente al plan»
  M.curIn("cur", w("ves"), pt(1150, 300));
  M.curTo("cur", w("ves") + 0.05, pt(960, 400), 0.9);
  marcar(tl, "#h1", w("avance"), w("hizo") - 0.2);
  // «lo que se hizo hoy»
  bajar(M, "#c1-s", w("lo") - 0.2, 430, 1.2);
  M.curTo("cur", w("lo"), pt(1300, 250), 0.9);
  marcar(tl, "#h2", w("hizo") + 0.3, w("alertas") - 0.2);
  // «y alertas como "Falta cemento"», con un zoom suave a la alerta (borde izquierdo en la barra lateral; arriba y abajo en blanco)
  bajar(M, "#c1-s", w("alertas") - 0.3, 1000, 1.2);
  M.curTo("cur", w("alertas"), pt(1250, 330), 0.9);
  marcar(tl, "#h3", w("Falta") - 0.1);
  M.tl.to("#cam", { scale: 1.317, x: -370 * 1.25 * 1.317, y: -(85 + 76) * 1.25 * 1.317, duration: 1.3, ease: "power2.inOut" }, w("cemento") - 0.3);
});
