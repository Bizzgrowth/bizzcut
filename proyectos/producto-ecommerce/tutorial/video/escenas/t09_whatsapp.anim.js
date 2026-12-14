Motor.iniciar("escena", (M) => {
  // Cuando todo está como lo quieres, el último paso: le pides a Claude que conecte tu número de WhatsApp, por código QR
  // o con la API oficial de Meta, y que active el modelo de IA con tu clave. Eso sí, en una base limpia, sin los datos
  // de la tienda de ejemplo.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // como acabó la 08: la respuesta de Lina en Probar (misma página, ya desplazada)
  tl.set("#c9-s", { y: -DY }, 0);
  tl.set("#hl-resp", { opacity: 1 }, 0); tl.to("#hl-resp", { opacity: 0, duration: 0.3 }, w("todo"));
  // lo de la 07 y la 08 ya hecho en el panel de Claude Code
  ["#u1", "#w2", "#w2-r", "#b2", "#b2-r", "#x2"].forEach((s) => M.on(s, 0));
  M.clase("#w2-d", 0, "dot ok"); M.clase("#b2-d", 0, "dot ok");
  // «el último paso: le pides a Claude…»
  const tV = w("le") - 0.15;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", tV + 0.3, w("sin") - 0.3);
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = w("pides") - 0.05;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const f1 = M.type("#tw-p", t0, (wf("clave") - 0.05 - t0) / largo);
  const e1 = f1 + 0.1;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u3", "#t-spin"], e1); M.spin("sp", e1, w("si") + 0.05);
  const paso = (id, tt, d = 0.2) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("e1", e1 + 0.12);
  paso("b1", w("Eso") - 0.05, 0.25);
  M.off("#t-spin", w("si") + 0.05);
  M.respuesta("#x1", w("si") + 0.05); M.exito(w("si") + 0.05);
  // «en una base limpia, sin los datos de la tienda de ejemplo»: Chatwoot de Calzado Rivera, vacío, con el QR real
  const tQ = w("sin") - 0.1;
  AY(M).volverApp(tQ, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.25);
  tl.set("#q0", { opacity: 1 }, tQ); tl.set("#c9", { opacity: 0 }, tQ);
  tl.set(["#fvA", "#dA"], { display: "none" }, tQ); tl.set(["#fvD", "#dD"], { display: "" }, tQ);
  W.resalte("#hl-qr", tQ + 0.45);
});
