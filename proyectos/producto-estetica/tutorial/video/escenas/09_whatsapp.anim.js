Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  tl.set("#c0-s", { y: -SCR.c0 }, 0);
  // continúa el acercamiento con que terminó la prueba y vuelve al plano
  tl.set("#cam", { scale: 1.12, x: 0, y: -129.6 }, 0);
  W.plano(0.35, 0.6);
  const aVS = (t) => { M.sonido(t + 0.15, "cambiar_app"); tl.set("#mb-s", { opacity: 0 }, t); tl.set("#mb-v", { opacity: 1 }, t);
    tl.to("#sf-app", { opacity: 0, duration: 0.3 }, t); tl.to("#a-vs", { opacity: 1, scale: 1, duration: 0.3 }, t); };
  const aSF = (t) => { M.sonido(t + 0.15, "cambiar_app"); tl.set("#mb-v", { opacity: 0 }, t); tl.set("#mb-s", { opacity: 1 }, t);
    tl.to("#a-vs", { opacity: 0, duration: 0.3 }, t); tl.to("#sf-app", { opacity: 1, scale: 1, duration: 0.3 }, t); };
  // «le pides a Claude que conecte tu WhatsApp…»
  aVS(w("pides") - 0.2);
  W.rotulo("#rot", w("pides") + 0.2, DUR - 0.3);
  const tP = w("claude") - 0.1;
  M.off("#in-vacio", tP); M.on("#in-tx", tP);
  M.type("#tw-p", tP, 0.004); M.sonido(tP, "atajo");
  const tE = w("conecte") + 0.2;
  M.enter(tE); M.off("#in-tx", tE); M.on("#in-vacio", tE); M.on("#u9", tE);
  [["#b91", tE + 0.1, tE + 0.35], ["#b92", tE + 0.45, tE + 0.65], ["#b93", tE + 0.75, w("codigo") - 0.05]].forEach(([p, a, b]) => {
    M.on(p, a); M.clase(p + "-d", b, "dot ok"); M.on(p + "-r", b); });
  // «por código QR»: el QR real se abre en VS Code
  const tQ = w("codigo") - 0.05;
  tl.set("#x-ms-qr", { display: "flex" }, tQ - 0.3);
  M.clase("#x-ms-carta", tQ, "ex-r f1"); M.clase("#x-ms-qr", tQ, "ex-r f1 act");
  M.on("#tb-qr", tQ, "flex"); M.clase("#tb-carta", tQ, "v-tab"); M.clase("#tb-qr", tQ, "v-tab on");
  tl.set("#vi-carta", { opacity: 0 }, tQ); tl.set("#vi-qr", { opacity: 1 }, tQ); M.sonido(tQ, "clic");
  // «o con la API oficial de Meta»: CRM › Conexiones
  const tM = w("api") - 0.2;
  aSF(tM); M.cargar("sf", tM - 0.05, 0.25);
  tl.set("#c1", { opacity: 1 }, tM); tl.set("#c0", { opacity: 0 }, tM + 0.05);
  W.resalte("#h-meta", w("oficial") - 0.1, w("active") - 0.1);
  // «y que active el modelo de IA con tu clave»: IA › Proveedores y claves
  const tK = w("modelo") - 0.2;
  M.cargar("sf", tK - 0.25, 0.25);
  tl.set("#c2", { opacity: 1 }, tK); tl.set("#c1", { opacity: 0 }, tK + 0.05);
  tl.set("#c2-s", { y: -SCR.clave }, 0);
  W.resalte("#h-clave", w("clave") - 0.25, w("hazlo") - 0.1);
  // «Hazlo sobre una base nueva»: el resumen de Claude
  aVS(w("hazlo") - 0.15);
  M.respuesta("#x9", w("hazlo") - 0.1);
  M.camL("cam", w("base") + 0.2, 1.3, 440, 660, 1.2);
});
