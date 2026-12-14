Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // filas medidas para encuadrar: primera línea del shell, fila "notion" del panel y opción Authenticate
  const pt = M.medir({ top: ["#t-s0", 0, 0], notion: "#t-panel .tr:nth-child(4)", gmail: "#t-panel .tr:nth-child(7)", auth: "#t-not .tr:nth-child(10)" },
    { mostrar: ["#t-s2", "#t-s3"] });
  const L = pt.top.x, Y = pt.top.y + 200;   // borde izquierdo y zona alta de la terminal

  M.off("#t-c1", 0);
  M.camL("cam6", 0.4, 1.7, L, Y, 1.0);
  // 1 · pega el comando y lo ejecuta → salida real
  M.pegar("#t-c1", 1.4);
  M.enter(2.2); M.off("#t-k1", 2.2);
  M.lineas(["#t-o1", "#t-o2", "#t-o3"], 2.5, 0.25);
  M.on("#t-p2", 3.4);
  // 2 · abre Claude Code
  const fin = M.type("#t-cl", 4.0, 0.07);
  M.enter(fin + 0.25);
  M.off("#t-s0", fin + 0.45); M.on("#t-s1", fin + 0.45, "flex");
  // 3 · /mcp → panel con notion (y los conectores de claude.ai)
  M.off("#t-ph", 6.0);
  const fin2 = M.type("#t-mcp", 6.0, 0.09);
  M.enter(fin2 + 0.3);
  M.off("#t-s1", fin2 + 0.5); M.on("#t-s2", fin2 + 0.5, "flex");
  M.camL("cam6", fin2 + 0.6, 1.8, L, (pt.notion.y + pt.gmail.y) / 2, 0.9);
  // 4 · Enter sobre notion → detalle con "Authenticate"
  M.enter(11.0);
  M.off("#t-s2", 11.15); M.on("#t-s3", 11.15, "flex");
  M.camL("cam6", 11.2, 1.9, L, (pt.notion.y + pt.gmail.y) / 2, 0.8);
});
