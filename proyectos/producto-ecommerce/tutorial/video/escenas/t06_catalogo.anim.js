Motor.iniciar("escena", (M) => {
  // ¿Y el catálogo? Si lo tienes en un Excel, se lo pasas a Claude y le pides que cree cada referencia con su precio
  // y sus existencias por talla. Él lo carga en el sistema.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // «¿Y el catálogo? Si lo tienes en un Excel»: VS Code, el Excel de la tienda en datos-rivera/
  W.rotulo("#rot", 0.3, w("cree"));
  const xl = M.medir({ p: ["#x-catalogo-calzado-rivera", 0.35, 0.5] }).p;
  M.curIn("cur", w("tienes"), { x: xl.x + 220, y: xl.y + 160 });
  M.curTo("cur", w("tienes") + 0.05, xl, 0.4);
  M.clic("cur", w("Excel"));
  M.clase("#x-catalogo-calzado-rivera", w("Excel") + 0.05, "ex-r f1 act");
  M.fout("#cur", w("Excel") + 0.4, 0.2);
  // «se lo pasas a Claude y le pides que cree cada referencia con su precio y sus existencias por talla»
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = w("se") - 0.05;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const f1 = M.type("#tw-p", t0, (wf("talla") - 0.05 - t0) / largo);
  const e1 = f1 + 0.1;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, w("sistema"));
  const paso = (id, tt, d = 0.2) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("r1", e1 + 0.1);
  paso("w1", w("carga") - 0.55);
  paso("b1", w("lo", 3) + 0.0, 0.3);
  M.off("#t-spin", w("en", 2) - 0.05);
  M.respuesta("#x1", w("en", 2) - 0.05); M.exito(w("en", 2) - 0.05);
  // «en el sistema»: la tienda ya tiene su calzado
  const tS = w("sistema") - 0.05;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.25);

});
