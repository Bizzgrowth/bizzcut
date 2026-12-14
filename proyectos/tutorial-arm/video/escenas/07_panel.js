Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#ld", "#em", "#ia0", "#ia1", "#ia2"], 0);
  const ir = (t, sale, entra) => { M.clic("cur", t); M.cargar("sf", t + 0.05, 0.45); tl.set(sale, { opacity: 0 }, t + 0.3); tl.set(entra, { opacity: 1 }, t + 0.3); };
  // 1 · Dashboard: leads, citas y conversión de un vistazo
  M.curIn("cur", 0.1, { x: 1000, y: 300 });
  M.curTo("cur", w("panel") - 0.2, { x: 1100, y: 250 }, 0.8);
  marcar(tl, "#h-kpi", w("leads") - 0.2, w("vistazo") + 0.5);
  // 2 · Leads: llegan calificados, con lo que buscan y su presupuesto
  M.curTo("cur", w("vistazo") + 0.1, { x: 92, y: 401 }, 0.6);
  ir(w("Los") - 0.1, "#dash", "#ld");
  M.curTo("cur", w("leads", 2) + 0.2, { x: 1000, y: 560 }, 0.6);
  pista(tl, "#ld-c", "y", 0, [[w("leads", 2) + 0.2, 1.0, -450, "sine.inOut"]]);
  marcar(tl, "#h-lead", w("calificados") - 0.1, w("presupuesto") + 0.8);
  // 3 · Empleado IA: el flujo editable, sin programar (un acercamiento moderado al flujo)
  M.curTo("cur", w("presupuesto") + 0.3, { x: 120, y: 710 }, 0.6);
  ir(w("empleado") - 0.2, "#ld", "#em");
  M.curTo("cur", w("empleado") + 0.3, { x: 1000, y: 600 }, 0.6);
  const S = 480;
  pista(tl, "#em-c, #em-z, #em-z3", "y", 0, [[w("empleado") + 0.4, 1.1, -S, "sine.inOut"]]);
  // acercar el flujo con el «+» del propio lienzo (React Flow), sin zoom de cámara
  const tZ = w("configuras") - 0.1;
  M.curTo("cur", tZ - 1.0, { x: 1442, y: 76 + 588 - S }, 0.55);
  M.clic("cur", tZ - 0.45);
  tl.to("#em-z", { opacity: 1, duration: 0.25, ease: "power1.inOut" }, tZ - 0.37);
  M.clic("cur", tZ);
  tl.to("#em-z3", { opacity: 1, duration: 0.25, ease: "power1.inOut" }, tZ + 0.08);
  M.curTo("cur", tZ + 0.35, { x: 1300, y: 76 + 640 - S + 120 }, 0.6);
  // nodos del flujo acercado (coordenadas de la página tras el scroll)
  const nd = (sel, x0, y0, x1, y1) => tl.set(sel, { left: x0 / 1.25 - 4, top: y0 / 1.25 - S - 4, width: (x1 - x0) / 1.25 + 8, height: (y1 - y0) / 1.25 + 8 }, 0);
  nd("#h-reg", 466, 806, 806, 1034); nd("#h-ton", 1246, 806, 1586, 982); nd("#h-age", 1504, 1110, 1844, 1316);
  marcar(tl, "#h-reg", w("reglas") - 0.1, w("tono") - 0.15);
  marcar(tl, "#h-ton", w("tono") - 0.05, w("agenda") - 0.1);
  marcar(tl, "#h-age", w("agenda"), w("mensajes") + 0.5);
  // 4 · Proveedor de IA: se escribe la dirección, pega la clave y queda conectado
  rot(tl, "#r6", w("Por") - 0.1, w("activas") + 0.2);
  M.curTo("cur", w("Por") - 0.2, { x: 760, y: 50 }, 0.5);
  M.clic("cur", w("Por") + 0.35);
  const nv = M.navegar("sf", w("Por") + 0.4, "localhost:5280/plataforma/ia", { dominio: "localhost", velocidad: 0.028 });
  tl.set("#em", { opacity: 0 }, nv.cambio); tl.set("#ia0", { opacity: 1 }, nv.cambio);
  M.curTo("cur", nv.cambio + 0.05, { x: 640, y: 520 }, 0.55);
  M.clic("cur", nv.cambio + 0.65);
  const tP = Math.max(nv.cambio + 0.9, w("pegamos"));
  M.sonido(tP, "atajo");
  tl.set("#ia0", { opacity: 0 }, tP); tl.set("#ia1", { opacity: 1 }, tP);
  M.curTo("cur", tP + 0.15, { x: 482, y: 634 }, 0.5);
  const tV = tP + 0.75;
  M.clic("cur", tV);
  tl.set("#ia1", { opacity: 0 }, tV + 0.45); tl.set("#ia2", { opacity: 1 }, tV + 0.45);
  M.exito(tV + 0.45);
  M.curTo("cur", tV + 0.6, { x: 900, y: 600 }, 0.6);
  marcar(tl, "#h-ok", Math.max(tV + 0.6, w("respuestas") - 0.1), DUR);
});
