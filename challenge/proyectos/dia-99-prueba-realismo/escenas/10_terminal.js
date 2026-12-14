Motor.iniciar("escena", (M) => {
  const pt = M.medir({ win: ["#tt-win", 0.5, 0.5], izq: ["#tt-win", 0, 0] });
  const T = M.terminal("tt-tm");
  M.curIn("cur", 0.2, { x: 1180, y: 640 });
  M.curTo("cur", 0.3, { x: pt.win.x + 120, y: pt.win.y + 60 }, 0.6);
  M.clic("cur", 1.0);
  const a = T.ejecutar("cd tienda-luna", [], 1.3, { resaltar: false, carpeta: "tienda-luna", promptTras: 0.15 });
  const salida = [
    "", "> tienda-luna@1.0.0 test", "> vitest run", "",
    { texto: " RUN  v2.1.4 ~/Proyectos/tienda-luna", pausa: 0.3 }, "",
    { texto: " ✓ src/carrito.test.js (6 tests) 14ms", pausa: 0.35 },
    " ✓ src/precios.test.js (5 tests) 9ms",
    " ✓ src/inventario.test.js (7 tests) 21ms",
    { texto: " ✓ src/pedidos.test.js (8 tests) 33ms", pausa: 0.2 },
    " ✓ src/clientes.test.js (4 tests) 8ms",
    " ✓ src/envios.test.js (5 tests) 17ms",
    { texto: " warn  src/cupones.test.js: 1 prueba marcada como lenta (812ms)", cls: "warn", pausa: 0.25 },
    " ✓ src/cupones.test.js (3 tests) 812ms",
    " ✓ src/reportes.test.js (4 tests) 26ms", "",
    { texto: " Test Files  8 passed (8)", cls: "ok", pausa: 0.3 },
    { texto: "      Tests  42 passed (42)", cls: "ok b" },
    "   Start at  09:42:15",
    "   Duration  1.42s (transform 88ms, setup 0ms, collect 210ms, tests 940ms)", "",
  ];
  const r = T.ejecutar("npm test", salida, a.fin + 0.9, { gap: 0.07, resaltar: -4 });
  const p = T.punto(r.resultado, 0.25);
  M.camL("cam", r.resultado.__t + 0.35, 1.35, pt.izq.x - 12, p.y - 40, 0.8);   // anclado al borde izquierdo de la ventana
});
