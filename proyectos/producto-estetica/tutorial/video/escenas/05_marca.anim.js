Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  const m = M.medir({ inp: ["#in-vacio", 0.3, 0.5], tt: ["#tb-tonos", 0.5, 0.5] }, { mostrar: ["#a-vs", "#tb-tonos"] });
  // «Pero tú no tienes una clínica que se llame Aura»
  W.resalte("#ha", w("aura") - 0.2, w("convertirla") - 0.3);
  // se mantiene el acercamiento leve (barra lateral y tarjetas enteras) y vuelve al plano antes de cambiar de app
  tl.set("#cam", { scale: 1.1, x: 0, y: 0 }, 0);   // sigue el encuadre con que terminó el paso 4
  W.plano(w("convertirla") - 0.75, 0.6);
  // «vamos a convertirla» → VS Code, con la carpeta marca-serena y el logo abierto
  const tV = w("convertirla") + 0.1;
  M.cambiarApp(tV, { menubar: "#mb-s", app: "#sf-app" }, { menubar: "#mb-v", app: "#a-vs" }, 0.3);
  W.rotulo("#rot", tV + 0.3, w("cambia") - 0.3);
  // «Le pedimos a Claude»: clic en la caja del prompt
  M.curIn("cur", w("pedimos") - 0.5, { x: m.inp.x + 260, y: m.inp.y - 120 });
  M.curTo("cur", w("pedimos") - 0.45, m.inp, 0.5);
  M.clic("cur", w("claude") - 0.05);
  M.fout("#cur", w("claude") + 0.25, 0.2);
  const t1 = w("cambia") - 0.05;
  M.off("#in-vacio", t1); M.on("#in-tx", t1);
  const s1 = document.querySelector("#tw-p1").textContent.length;
  const f1 = M.type("#tw-p1", t1, (w("tonos", 1, true) - t1) / s1);
  // «estos tonos»: la pestaña de los tonos
  tl.set("#tb-tonos", { display: "flex" }, w("estos"));
  M.clase("#tb-logo", w("estos"), "v-tab");
  M.clase("#tb-tonos", w("estos"), "v-tab on");
  M.off("#vi-logo", w("estos")); tl.set("#vi-tonos", { opacity: 1 }, w("estos"));
  M.sonido(w("estos"), "clic");
  // los dos adjuntos se completan solos (@)
  const f2 = M.type("#tw-p2", Math.max(f1 + 0.02, w("tonos", 1, true) - 0.05), 0.006);
  const t3 = Math.max(f2 + 0.02, w("donde") - 0.05);
  const s3 = document.querySelector("#tw-p3").textContent.length;
  M.type("#tw-p3", t3, (w("usar", 1, true) - 0.05 - t3) / s3);
  const tE = w("usar", 1, true) + 0.02;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u5", tE);
  // lo que cambia Claude, rápido y en orden, y el resumen en «Listo»
  const pasos = ["#r5", "#e51", "#e52", "#e53", "#w5", "#e54", "#b5"];
  pasos.forEach((p, k) => {
    const t = tE + 0.04 + k * 0.035;
    M.on(p, t); M.clase(p + "-d", t + 0.03, "dot ok"); M.on(p + "-r", t + 0.03);
  });
  M.respuesta("#x5", w("listo") - 0.05);
  // «El panel ya habla como tu spa»: Safari con el panel reconstruido
  const tS = w("ya") + 0.05;
  // (sin fromTo: #sf-app ya tuvo su propio cambio de app al principio)
  M.sonido(tS + 0.15, "cambiar_app");
  tl.set("#mb-v", { opacity: 0 }, tS); tl.set("#mb-s", { opacity: 1 }, tS);
  tl.to("#a-vs", { opacity: 0, duration: 0.3 }, tS);
  tl.to("#sf-app", { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, tS);
  M.off("#c1", tS); tl.set("#c2", { opacity: 1 }, tS); M.off("#fv1", tS); M.on("#fv2", tS, "inline");
  W.resalte("#hs1", w("habla") + 0.05);
});
