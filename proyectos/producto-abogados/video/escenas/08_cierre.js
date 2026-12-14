Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.0, pt(1350, 700));
  // de vuelta al README del repo, en el mismo Safari: el nombre del producto y su lema hasta el final
  const tN = 0.3;
  M.curTo("cur", 0.0, { x: 760, y: 48 }, 0.3);
  M.clic("cur", tN);
  const nv = M.navegar("sf", tN, "github.com/Bizzgrowth/bizzgrowth-abogados#readme",
    { dominio: "github.com/Bizzgrowth/bizzgrowth-abogados", pegar: true, espera: 0.2, carga: 0.5 });
  tl.set("#c1", { opacity: 0 }, nv.cambio); tl.set("#g1", { opacity: 1 }, nv.cambio);
  tl.set("#sf-addr .sf-fav", { innerHTML: window.GH_FAV }, nv.cambio);
  marcar(tl, "#gT", nv.cambio + 0.2, DUR + 1);
  marcar(tl, "#gL", w("cada") - 0.2, DUR + 1);
  M.curTo("cur", nv.cambio + 0.2, pt(1230, 360), 1.0);
  M.cam("cam", nv.cambio + 0.2, 1.16, { x: 600, y: 330 }, DUR - nv.cambio - 0.4);
});
