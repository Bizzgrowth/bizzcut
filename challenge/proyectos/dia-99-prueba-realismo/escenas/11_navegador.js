Motor.iniciar("escena", (M) => {
  const pt = M.medir({ url: ["#nv-addr", 0.3, 0.5], nombre: ["#rf-nombre", 0.3, 0.5], correo: ["#rf-correo", 0.3, 0.5], btn: "#rf-btn", form: "#rf" },
    { mostrar: ["#pg2"] });
  M.curIn("cur", 0.2, { x: 1000, y: 520 });
  M.curTo("cur", 0.4, pt.url, 0.7);
  M.clic("cur", 1.2);
  const r = M.navegar("nv", 1.2, "estudio-luna.app/reservas", { sale: "#pg1", entra: "#pg2", titulo: "Reservas · Estudio Luna",
    favicon: '<span style="width:16px;height:16px;border-radius:50%;background:#5b3fd9;color:#fff;font:700 10px var(--ui);display:grid;place-items:center">L</span>' });
  M.cam("cam", r.cargada + 0.1, 1.3, pt.form, 0.8);
  const t1 = r.cargada + 0.5;
  M.curTo("cur", t1, pt.nombre, 0.6);
  M.clic("cur", t1 + 0.7);
  const f1 = M.campo("#rf-nombre", t1 + 0.7);
  M.curTo("cur", f1 + 0.4, pt.correo, 0.5);
  M.clic("cur", f1 + 1.0);
  const f2 = M.campo("#rf-correo", f1 + 1.0);
  M.curTo("cur", f2 + 0.35, pt.btn, 0.5);
  M.mano("cur", f2 + 0.75);
  M.clic("cur", f2 + 1.0);
  M.desenfocar(f2 + 1.0);
  const ok = M.enviar("rf", f2 + 1.0, { espera: 1.0 });
  M.camReset("cam", ok + 0.5, 0.8);
});
