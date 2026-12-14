Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const Y = 76;
  M.ocultar(["#fi"], 0);
  // el portal público con tu nombre y tus colores
  M.cam("cam", 0.05, 1.12, { x: 500, y: 380 }, 0.9);
  M.cam("cam", w("nombre") - 0.25, 1.9, { x: 260, y: 26 + Y }, 0.5);
  M.cam("cam", w("colores") - 0.15, 1.4, { x: 420, y: 330 + Y }, 0.5);
  // tus inmuebles
  const tI = w("inmuebles") - 0.15;
  M.camReset("cam", tI, 0.5);
  pista(tl, "#pt", "y", 0, [[tI, 0.7, -690]]);
  // cada propiedad tiene su ficha: abre el penthouse de El Poblado
  M.curIn("cur", tI + 0.2, { x: 700, y: 640 });
  M.curTo("cur", w("Cada") - 0.05, { x: 930, y: 1090 - 690 + Y }, 0.6);
  M.clic("cur", w("ficha") - 0.3);
  const tF = w("ficha") - 0.1;
  M.cargar("sf", tF - 0.1, 0.35);
  tl.set("#fi", { opacity: 1 }, tF + 0.2);
  tl.set("#u1", { display: "none" }, tF - 0.1); tl.set("#u2", { display: "inline" }, tF - 0.1);
  M.fout("#cur", tF + 0.2, 0.2);
  // con fotos
  M.cam("cam", w("fotos") - 0.2, 1.3, { x: 760, y: 420 + Y }, 0.5);
  // y un botón para agendar la visita por WhatsApp
  const tB = w("botón") - 0.25;
  M.camReset("cam", tB, 0.4);
  pista(tl, "#fi", "y", 0, [[tB, 0.45, -420]]);
  M.cam("cam", tB + 0.4, 1.9, { x: 1250, y: 938 - 420 + Y - 60 }, 0.6);
  M.curIn("cur", w("agendar") - 0.1, { x: 1150, y: 700 });
  M.curTo("cur", w("agendar"), { x: 1300, y: 938 - 420 + Y }, 0.45);
  M.clic("cur", w("WhatsApp") - 0.05);
});
