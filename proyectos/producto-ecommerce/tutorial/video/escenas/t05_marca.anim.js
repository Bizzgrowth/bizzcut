Motor.iniciar("escena", (M) => {
  // Ahora, a lo que vinimos: convertirla en otra tienda. Digamos que vendes zapatos y tu negocio se llama Calzado Rivera.
  // Le pedimos a Claude: «Cambia la marca a Calzado Rivera, con este logo y estos colores. Las tallas van del treinta y
  // cinco al cuarenta y dos, sin colores de ropa». En un par de minutos el panel ya tiene tu nombre, tu logo y tus tallas.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // «convertirla en otra tienda»: de Safari (Nativa Moda) a VS Code, con el logo de la marca abierto
  const tV = w("vinimos") + 0.25;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", tV + 0.4, w("Cambia"));
  // «tu negocio se llama Calzado Rivera»: el logo, de cerca
  // de cerca, sin cortar el explorador: el borde izquierdo del plano es el del editor
  const lg = M.medir({ p: ["#lg img", 0.5, 0.5], ed: ["#lg", 0, 0.5] });
  const sL = 1.42;
  M.camL("cam", w("Digamos") - 0.1, sL, lg.ed.x + 4 + 36 / (1.25 * sL), lg.p.y, 1.3);
  M.camReset("cam", w("Le") - 0.2, 1.0);
  // el pedido, al ritmo de la voz
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = w("Cambia") - 0.15;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const f1 = M.type("#tw-p", t0, (wf("ropa") - 0.05 - t0) / largo);
  const e1 = f1 + 0.12;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, w("panel") + 0.4);
  const paso = (id, tt, d = 0.22) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  // «En un par de minutos…»: los archivos que cambia de verdad
  paso("r1", e1 + 0.1, 0.15);
  paso("e1", Math.max(e1 + 0.22, w("par") + 0.0), 0.18);
  paso("e2", w("minutos") + 0.0, 0.18);
  paso("e3", w("el", 1) - 0.05, 0.15);
  paso("w1", w("el", 1) + 0.12, 0.15);
  paso("b1", w("panel") + 0.0, 0.2);
  M.off("#t-spin", w("panel") + 0.25);
  M.respuesta("#x1", w("panel") + 0.25); M.exito(w("panel") + 0.25);
  // «el panel ya tiene tu nombre, tu logo…»: el inicio de sesión de Calzado Rivera → Inicio con su día
  const A = AY(M), pg = A.pagina("sf");
  const Q = (k) => ({ x: pg.x + POS[k][0] + POS[k][2] / 2, y: pg.y + POS[k][1] + POS[k][3] / 2 });
  const tS = w("nombre") - 0.25;
  A.volverApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  tl.set("#n0", { opacity: 0 }, tS); tl.set("#r1", { opacity: 1 }, tS);
  tl.set("#sf-addr .sf-fav img", { attr: { src: "assets/fav-rivera.svg" } }, tS);
  const entrar = { x: pg.x + 791 + 300, y: pg.y + 527 + 35 };
  M.curIn("cur", tS + 0.2, { x: entrar.x + 120, y: entrar.y + 150 });
  M.curTo("cur", tS + 0.22, entrar, 0.35);
  const tE = w("logo", 2) - 0.25;
  M.clic("cur", tE);
  M.cargar("sf", tE + 0.05, 0.25);
  A.capa("#r2", tE + 0.12, "#r1");
  // «y tus tallas»: Calzado e inventario › Tallas y colores, las tallas 35 a 42 de cada referencia
  M.curTo("cur", tE + 0.15, { x: pg.x + 170, y: pg.y + 402 }, 0.35);
  const tT = w("tallas", 2) - 0.25;
  M.clic("cur", tT);
  A.capa("#r3", tT + 0.1, "#r2");
  W.scroll("#r3-s", tT + 0.2, 380 * 1.25, 0.45);            // del título «(35 a 42)» a la columna de tallas
  M.curTo("cur", tT + 0.15, { x: pg.x + 1250, y: pg.y + 640 }, 0.4);
  W.resalte("#hl-talla", tT + 0.55);
});
