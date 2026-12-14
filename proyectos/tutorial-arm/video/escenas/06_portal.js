Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const p = M.medir({ rl: "#sf-addr > svg", t2: "#tb2" });
  /** Recarga: barra de carga de Safari y fundido cruzado antes → después. */
  const recargar = (t, sale, entra, i) => {
    M.clic("cur", t);
    M.cargar("sf", t + 0.05, 0.5);
    // fundido cruzado directo: la página vieja sigue hasta que la nueva está pintada (sin cuadros en blanco)
    tl.fromTo(entra, { opacity: 0 }, { opacity: 1, duration: 0.2, ease: "power1.inOut", immediateRender: false }, t + 0.25);
    tl.set(sale, { opacity: 0 }, t + 0.45);
    tl.set([`#t${i}a`, `#f${i}a`], { display: "none" }, t + 0.25); tl.set([`#t${i}d`, `#f${i}d`], { display: "inline" }, t + 0.25);
    tl.set("#ra", { opacity: 0 }, t + 0.25); tl.set("#rd", { opacity: 1 }, t + 0.25);
  };
  M.ocultar(["#p1d", "#c1d", "#p2d", "#c2d"], 0);
  // 1 · el portal como sale del repo (Andina Propiedades, tema azul) → recarga → Ceiba Propiedades
  rot(tl, "#ra", 0, null);
  M.curIn("cur", 0.1, { x: 900, y: 430 });
  M.curTo("cur", 0.15, { x: p.rl.x, y: p.rl.y }, 0.6);
  recargar(0.9, ["#p1a", "#c1a"], ["#p1d", "#c1d"], 1);
  // con tu nombre: la cabecera con el logo nuevo (un resaltado), tus colores: el hero verde y dorado
  marcar(tl, "#h-nom", w("nombre") - 0.45, w("colores") - 0.15);
  M.curTo("cur", w("con") - 0.3, { x: 1150, y: 560 }, 0.8);
  // tus inmuebles: scroll corto a los filtros por municipio y barrio y al catálogo (la cabecera queda fija arriba)
  pista(tl, "#p1", "y", 0, [[w("colores") - 0.15, 1.25, -900, "sine.inOut"]]);
  // 2 · la ficha (segunda pestaña): como sale del repo → recarga → con la marca de Ceiba
  const tT = w("Cada") + 0.05;
  M.curTo("cur", tT - 0.45, { x: p.t2.x, y: p.t2.y }, 0.45);
  M.clic("cur", tT);
  tl.set("#vp1", { display: "none" }, tT + 0.05); tl.set("#vp2", { display: "block" }, tT + 0.05);
  M.clase("#tb1", tT + 0.05, "tab"); M.clase("#tb2", tT + 0.05, "tab on");
  tl.set("#rd", { opacity: 0 }, tT + 0.05); tl.set("#ra", { opacity: 1 }, tT + 0.05);
  const Y2 = -560;
  tl.set("#p2", { y: Y2 }, 0);
  M.curTo("cur", tT + 0.2, { x: p.rl.x, y: p.rl.y }, 0.6);
  const tR2 = w("ficha") - 0.05;
  recargar(tR2, ["#p2a", "#c2a"], ["#p2d", "#c2d"], 2);
  // la franja de la marca en la tarjeta de contacto, y el botón para agendar por WhatsApp
  tl.set("#h-band", { top: 254 }, 0); tl.set("#h-wa", { top: 569 }, 0);
  marcar(tl, "#h-band", tR2 + 0.45, w("botón") - 0.35);
  M.curTo("cur", w("botón") - 0.4, { x: 1235, y: 76 + 602 }, 0.7);
  marcar(tl, "#h-wa", w("botón") - 0.1, DUR);
});
