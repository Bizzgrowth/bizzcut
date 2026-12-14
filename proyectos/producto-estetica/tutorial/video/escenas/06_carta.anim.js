Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  // «Ahora tu carta de servicios»: VS Code con la foto de la carta
  const tV = 0.3;
  M.cambiarApp(tV, { menubar: "#mb-s", app: "#sf-app" }, { menubar: "#mb-v", app: "#a-vs" }, 0.3);
  W.rotulo("#rot", 0.6, w("pasas") - 0.4);
  // zoom del visor de imágenes de VS Code (dentro del editor: no corta la barra lateral ni ningún texto de la ventana)
  const zi = (t, k, fx, fy, d = 0.6) => { M.sonido(t + d * 0.5, "zoom_suave");
    return tl.to("#vi-carta > div", { scale: k, x: 300 - k * fx, y: 225 - k * fy, transformOrigin: "0 0", duration: d, ease: "power2.inOut" }, t); };
  zi(w("carta") + 0.1, 1.3, 300, 225, 0.9);
  // «masajes, faciales, manicure…»
  W.resalte("#hc-mas", w("masajes") - 0.15, w("faciales") - 0.1); zi(w("masajes") - 0.2, 1.6, 221, 169);
  W.resalte("#hc-fac", w("faciales") - 0.1, w("manicure") - 0.1); zi(w("faciales") - 0.2, 1.6, 219, 231);
  W.resalte("#hc-man", w("manicure") - 0.1, w("precio") - 0.2); zi(w("manicure") - 0.2, 1.6, 380, 167);
  // «cada uno con su precio, su duración y sus paquetes»
  zi(w("cada") - 0.1, 1.6, 240, 172);
  W.resalte("#hc-pre", w("precio") - 0.1, w("duracion") - 0.1);
  W.resalte("#hc-dur", w("duracion") - 0.1, w("paquetes") - 0.15);
  W.resalte("#hc-paq", w("paquetes") - 0.15, w("pasas") - 0.2); zi(w("paquetes") - 0.3, 1.5, 298, 326);
  // «Se la pasas a Claude como la tengas»: la terminal crece y se escribe el pedido con la foto adjunta
  zi(w("pasas") - 0.45, 1, 300, 225, 0.5);
  tl.to("#v-panel", { height: 330, duration: 0.35, ease: "power2.inOut" }, w("pasas") - 0.15);
  const tP = w("claude") - 0.05;
  M.off("#in-vacio", tP); M.on("#in-tx", tP);
  const largo = document.querySelector("#tw-p").textContent.length;
  M.type("#tw-p", tP, (w("excel", 1, true) - tP) / largo);
  const tE = w("excel", 1, true) + 0.06;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u6", tE);
  ["#r6", "#w6", "#b6"].forEach((p, i) => { const t = tE + 0.05 + i * 0.12; M.on(p, t); M.clase(p + "-d", t + 0.06, "dot ok"); M.on(p + "-r", t + 0.06); });
  M.respuesta("#x6", w("carga") - 0.35);
  // «y la carga»: Servicios en el panel
  const tS = w("carga") + 0.2;
  M.sonido(tS + 0.15, "cambiar_app");
  tl.set("#mb-v", { opacity: 0 }, tS); tl.set("#mb-s", { opacity: 1 }, tS);
  tl.to("#a-vs", { opacity: 0, duration: 0.3 }, tS);
  tl.to("#sf-app", { opacity: 1, scale: 1, duration: 0.3 }, tS);
  tl.set("#c0", { opacity: 0 }, tS); tl.set("#c1", { opacity: 1 }, tS);
  W.resalte("#hs-pre", tS + 0.3, w("quien") - 0.1);
  // «También le dices quién atiende y en qué horarios»: el horario de cada profesional
  const tH = w("quien") - 0.1;
  M.cargar("sf", tH, 0.3);
  tl.set("#c2", { opacity: 1 }, tH + 0.25); tl.set("#c1", { opacity: 0 }, tH + 0.3);
  W.resalte("#hh-1", w("atiende") - 0.05, w("horarios") - 0.15);
  W.resalte("#hh-2", w("horarios") - 0.15);
});
