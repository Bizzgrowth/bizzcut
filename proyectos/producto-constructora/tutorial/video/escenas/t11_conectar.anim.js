Motor.iniciar("escena", (M) => {
  // «Cuando estés conforme, le pides que conecte tu WhatsApp real y la clave del modelo de IA. Mejor sobre una base
  //  limpia, sin los datos de ejemplo.»
  const A = AY(M), W = V3(M), { tl } = M;
  JS_PREV_AQUI;
  tl.set("#v-panel", { height: "330px" }, 0);
  tl.set("#c0-s", { y: -1450 }, 0);
  M.ocultar("#cur", 0);
  // a VS Code: el pedido
  // estado inicial explícito: los fromTo posteriores sobre las mismas ventanas se pintan al construirse
  tl.set("#sf-app", { opacity: 1, scale: 1 }, 0); tl.set("#a-vs", { opacity: 0 }, 0);
  M.cambiarApp(0.05, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", 0.3, 4.2);
  M.off("#in-vacio", 0.3); M.on("#in-tx", 0.3);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", 0.35, (w("conecte") - 0.2 - 0.35) / largo);
  const tE = fp + 0.1;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u-conectar", tE);
  M.spin("sp", tE + 0.05, w("Mejor") + 0.1);
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  // «tu WhatsApp real»: Evolution crea la instancia y el QR real se abre grande en el editor
  paso("c-b1", tE + 0.08, 0.2);
  paso("c-b2", tE + 0.3, 0.2);
  const tQ = Math.max(tE + 0.5, w("WhatsApp") - 0.15);
  tl.set("#tb-qr", { display: "" }, tQ);
  tl.set("#tb-svg", { className: "v-tab prev" }, tQ);
  tl.set("#iq", { display: "block" }, tQ);
  tl.fromTo("#iq img", { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power2.out" }, tQ);
  M.respuesta("#c-x0", tQ + 0.25);
  // el QR, grande: acerca el editor y vuelve al cambiar de app
  const iqEl = document.querySelector("#iq"); iqEl.style.display = "block";
  const qr = document.querySelector("#iq img").getBoundingClientRect(); iqEl.style.display = "none";
  W.zoom(tQ + 0.05, 1.4, { x: (qr.left + qr.width / 2) / 1.25, y: (qr.top + qr.height / 2) / 1.25 }, 0.5);
  // «y la clave del modelo de IA»: Safari, Inteligencia artificial › Modelo y claves, con DeepSeek elegido
  const tS = w("clave") - 0.3;
  W.plano(tS - 0.1, 0.4);
  A.capa("#c1", tS - 0.05, "#c0");
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  const pg = A.pagina("sf");
  M.curIn("cur", tS + 0.1, { x: pg.x + 1150, y: pg.y + 720 });
  M.curTo("cur", tS + 0.15, { x: pg.x + 1240, y: pg.y + 604 }, 0.6);
  W.resalte("#hm1", tS + 0.2, null);
  // «Mejor sobre una base limpia, sin los datos de ejemplo»: Claude lo recomienda y deja la clave en .env, enmascarada
  const tV = w("Mejor") - 0.15;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  M.fout("#cur", tV, 0.15);
  M.respuesta("#c-x1", tV + 0.25);
  paso("c-e1", w("sin") + 0.1, 0.3);
  M.respuesta("#c-x2", Math.min(w("ejemplo") + 0.3, DUR - 0.5));
});
