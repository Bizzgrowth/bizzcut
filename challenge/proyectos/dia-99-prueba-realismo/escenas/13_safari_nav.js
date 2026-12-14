Motor.iniciar("escena", (M) => {
  const pt = M.medir({ a: "#sf-addr" });
  M.curIn("cur", 0.2, { x: 900, y: 400 });
  M.curTo("cur", 0.3, pt.a, 0.6);
  M.clic("cur", 1.0);
  const r = M.navegar("sf", 1.0, "docs.ejemplo.com/api/inicio-rapido", { sale: "#sp1", entra: "#sp2" });
  M.curTo("cur", r.cargada + 0.3, { x: 700, y: 420 }, 0.6);
});
