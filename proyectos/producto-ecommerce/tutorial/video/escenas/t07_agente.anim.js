Motor.iniciar("escena", (M) => {
  // Falta enseñarle al agente cómo es tu tienda. Le pedimos a Claude que le escriba las políticas de cambio, los tiempos
  // de envío por ciudad y cómo recomendar la talla.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // el calzado ya cargado (Tallas y colores): los pares de cada talla
  W.resalte("#hl-existencias", 0.2, w("Le") - 0.2);
  const tV = w("Le") - 0.15;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", tV + 0.3, DUR - 0.3);
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = w("escriba") - 0.2;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  M.type("#tw-p", t0, (wf("talla") - 0.1 - t0) / largo);
});
