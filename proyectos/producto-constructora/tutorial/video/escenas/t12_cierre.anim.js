Motor.iniciar("escena", (M) => {
  // «Así pasas de cotizar de noche en Excel a cotizar desde la obra, con tus precios y tu marca.»
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  tl.fromTo("#rA", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.1);
  // «a cotizar desde la obra»: la misma pantalla pasa a Pinturas Medina
  const tD = w("desde") - 0.2;
  tl.to("#d0", { opacity: 1, duration: 0.9, ease: "sine.inOut" }, tD);
  tl.set("#fvA", { display: "none" }, tD + 0.45); tl.set("#fvD", { display: "" }, tD + 0.45);
  tl.to("#rA", { opacity: 0, duration: 0.3 }, tD); tl.to("#rD", { opacity: 1, duration: 0.4 }, tD + 0.3);
  // «con tus precios»: los precios unitarios en pesos
  W.resalte("#hc1", w("precios") - 0.25, w("marca") - 0.3);
  // «y tu marca»: el PDF con el logo
  const tP = w("marca") - 0.25;
  tl.to("#pdf", { opacity: 1, duration: 0.5, ease: "sine.inOut" }, tP);
  W.resalte("#hc2", tP + 0.5, null);
});
