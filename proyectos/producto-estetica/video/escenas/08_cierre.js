Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.2, pt(1180, 600));
  // responde · agenda · cobra la seña: el recorrido de la clienta en el pipeline
  M.curTo("cur", w("responde,") - 0.4, pt(270, 205), 0.8);
  marcar(tl, "#p1", w("responde,") - 0.1, DUR + 1);
  M.curTo("cur", w("agenda") - 0.2, pt(590, 205), 0.6);
  marcar(tl, "#p2", w("agenda") - 0.05, DUR + 1);
  M.curTo("cur", w("cobra") - 0.2, pt(910, 205), 0.6);
  marcar(tl, "#p3", w("cobra") - 0.05, DUR + 1);
  // de vuelta al README del repo, en el mismo Safari: el nombre del producto y su lema hasta el final
  const tN = w("seña,") + 0.15;
  M.curTo("cur", tN - 0.55, { x: 760, y: 48 }, 0.5);
  M.clic("cur", tN);
  const nv = M.navegar("sf", tN, "github.com/Bizzgrowth/bizzgrowth-estetica#readme",
    { dominio: "github.com/Bizzgrowth/bizzgrowth-estetica", pegar: true, espera: 0.25, carga: 0.7 });
  ["#p1", "#p2", "#p3"].forEach((h) => tl.set(h, { opacity: 0 }, nv.cambio));
  tl.set("#c1", { opacity: 0 }, nv.cambio); tl.set("#g1", { opacity: 1 }, nv.cambio);
  tl.set("#sf-addr .sf-fav", { innerHTML: window.GH_FAV }, nv.cambio);
  marcar(tl, "#gT", nv.cambio + 0.25, DUR + 1);
  marcar(tl, "#gL", nv.cambio + 0.6, DUR + 1);
  M.cam("cam", nv.cambio + 0.2, 1.16, { x: 600, y: 330 }, DUR - nv.cambio - 0.4);
});
