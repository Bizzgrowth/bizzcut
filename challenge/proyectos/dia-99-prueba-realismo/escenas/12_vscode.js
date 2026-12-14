Motor.iniciar("escena", (M) => {
  const pt = M.medir({ term: ["#v-term", 0.4, 0.4], tl: ["#v-term", 0, 0] });
  const T = M.terminal("vt");
  M.curIn("cur", 0.2, { x: 900, y: 300 });
  M.curTo("cur", 0.3, pt.term, 0.7);
  M.clic("cur", 1.1);
  M.camL("cam", 1.0, 1.45, pt.tl.x, pt.tl.y + 120, 0.9);
  const r = T.ejecutar("python3 informe.py", [
    "Leyendo ventas.csv…",
    { texto: "warn: 3 filas sin monto (se omiten)", pausa: 0.35 },
    "", "2026-08  $4.820.000", "2026-09  $5.130.500", "2026-10  $6.085.950", "",
    { texto: "✓ Informe listo: informe-ventas/resumen.csv", pausa: 0.3 },
  ], 1.6, { gap: 0.12 });
  M.exito(r.resultado.__t);
});
