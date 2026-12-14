Motor.iniciar("escena", (M) => {
  // Y lo probamos ahí mismo, desde la pestaña de inteligencia artificial: «¿Tienen los tenis blancos en talla
  // cuarenta?». El agente consulta el inventario de verdad y responde.
  const A = AY(M), W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // Claude termina lo pedido en la 07 (el pedido ya escrito): escribe y corre scripts/ia-rivera.mjs
  M.off("#in-vacio", 0); M.on("#in-tx", 0);
  M.type("#tw-p", 0, 0.0001);
  const e1 = 0.08;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, w("mismo"));
  const paso = (id, tt, d = 0.2) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("w2", 0.25);
  paso("b2", w("probamos") + 0.05, 0.3);
  M.off("#t-spin", w("ahi") + 0.1);
  M.respuesta("#x2", w("ahi") + 0.1); M.exito(w("ahi") + 0.1);
  // «desde la pestaña de inteligencia artificial»: Safari › Inteligencia artificial › Probar y revisar
  const tS = w("desde") - 0.1;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.25);
  W.rotulo("#rot", tS + 0.3, DUR - 0.2);
  const pg = A.pagina("sf");
  const Q = (k, dy = 0) => ({ x: pg.x + POS[k][0] + POS[k][2] / 2, y: pg.y + POS[k][1] + POS[k][3] / 2 - dy });
  M.curIn("cur", tS + 0.2, { x: pg.x + 900, y: pg.y + 560 });
  M.curTo("cur", tS + 0.25, Q("m-probar"), 0.55);
  M.clic("cur", w("inteligencia") - 0.05);
  M.cargar("sf", w("inteligencia"), 0.25);
  A.capa("#c1", w("inteligencia") + 0.05, "#c0");
  // baja hasta el campo «Mensaje como cliente» (todas las capas de Probar a la vez, como una sola página)
  const DY = 300;
  const capas = ["#c1-s", ...Array.from({ length: NP }, (_, i) => `#p${i + 1}-s`), "#c9-s"].join(",");
  W.scroll(capas, w("artificial") - 0.1, DY, 0.6);
  M.curTo("cur", w("artificial") + 0.1, Q("in-texto", DY), 0.45);
  M.clic("cur", w("Tienen") - 0.2);
  { const q = Q("in-texto", DY); M.curTo("cur", w("Tienen") - 0.05, { x: q.x + 150, y: q.y + 60 }, 0.35); }   // el puntero se aparta del texto
  // «¿Tienen los tenis blancos en talla cuarenta?»: el campo real, palabra a palabra al ritmo de la voz
  const PAL = ["Tienen", "los", "tenis", "blancos", "en", "talla", "cuarenta"];
  let antes = "#c1";
  PAL.forEach((p, i) => { const id = `#p${i + 1}`; tl.set(id, { opacity: 1 }, w(p) + 0.05); tl.set(antes, { opacity: 0 }, w(p) + 0.08); antes = id; });
  // Enviar → la respuesta de Lina y su traza
  M.curTo("cur", w("cuarenta") + 0.15, Q("b-enviar", DY), 0.35);
  const tE = w("El", 1) + 0.0;
  M.clic("cur", tE);
  A.capa("#c9", tE + 0.3, antes);
  M.curTo("cur", tE + 0.4, { x: pg.x + 1330, y: pg.y + 560 }, 0.6);
  // «consulta el inventario de verdad»: consultar_stock con lo que hay en bodega
  W.resalte("#hl-stock", w("consulta") - 0.05, w("y", 2) - 0.05);
  // «y responde»
  W.resalte("#hl-resp", w("responde") - 0.15);
});
