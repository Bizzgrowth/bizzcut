Motor.iniciar("escena", (M) => {
  const { tl } = M;
  rot(tl, "#r5", 0, 3.5);
  M.curIn("cur", 0.2, { x: 900, y: 330 });
  // 1 · el pedido, escrito a ritmo legible
  const tA = M.type("#t-ask", 0.4, 0.02);
  const tE = Math.max(tA + 0.25, w("adapte") + 0.1);
  M.enter(tE);
  M.off("#t-inw", tE); M.on("#t-u", tE); M.on("#t-spin", tE);
  // 2 · los archivos que toca, cada uno con su diff, al ritmo de la voz
  const paso = (g, d, t, dt = 0.3) => { M.lineas([g], t); M.lineas([g + "-res"], t + dt); M.clase(d, t + dt, "dot ok"); };
  paso("#g-rd", "#d-rd", tE + 0.25);
  paso("#g-lg", "#d-lg", w("nombre") - 0.1);
  paso("#g-th", "#d-th", w("colores") - 0.1);
  maximizar(M, tl, w("zona") - 0.3);   // la salida ya llena el panel: se maximiza
  paso("#g-he", "#d-he", w("zona") - 0.1);
  paso("#g-fi", "#d-fi", w("marca") - 0.2);
  paso("#g-db", "#d-db", w("ajusta") - 0.2);
  const tF = w("portal") - 0.4;
  M.spin("sp", tE, tF); M.off("#t-spin", tF);
  M.respuesta("#g-ans", tF);
  M.on("#t-inw", tF); M.off("#t-ask", tF);
});
